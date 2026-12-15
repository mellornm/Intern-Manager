import logging
from contextlib import contextmanager
from sqlalchemy import create_engine, event, text
from sqlalchemy.orm import sessionmaker, scoped_session, Session
from sqlalchemy.engine import Engine
from config import DB_PATH
from core.models.base import Base

logger = logging.getLogger(__name__)


class DatabaseManager:
    """
    Singleton manager for SQLAlchemy engine and session lifecycle.

    Handles SQLite-specific pragmas for Windows performance and ensures
    thread-safe session management for the NiceGUI Web UI.
    """

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseManager, cls).__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return

        db_url = f"sqlite:///{DB_PATH.resolve().as_posix()}"

        self.engine = create_engine(
            db_url,
            connect_args={"check_same_thread": False, "timeout": 30.0},
            echo=False,
        )

        session_factory = sessionmaker(
            bind=self.engine, autocommit=False, autoflush=False, expire_on_commit=False
        )

        self.SessionLocal = scoped_session(session_factory)

        self._setup_listeners()
        self._initialized = True
        self._ensure_schema_columns()
        logger.info("Database engine started with WAL and concurrency support.")

    def _setup_listeners(self):
        """
        Inject critical SQLite pragmas on every new connection for concurrency and integrity.
        """

        @event.listens_for(Engine, "connect")
        def set_sqlite_pragma(dbapi_connection, connection_record):
            cursor = dbapi_connection.cursor()
            cursor.execute("PRAGMA foreign_keys=ON")
            cursor.execute("PRAGMA journal_mode=WAL")
            cursor.execute("PRAGMA synchronous=NORMAL")
            cursor.execute("PRAGMA busy_timeout=30000")
            cursor.close()

    def _ensure_schema_columns(self):
        """
        Safely adds newly introduced columns to existing SQLite tables without data loss.
        """
        try:
            with self.engine.begin() as conn:
                tables = [
                    r[0]
                    for r in conn.execute(
                        text("SELECT name FROM sqlite_master WHERE type='table'")
                    ).fetchall()
                ]
                if "observations" in tables:
                    cols = [
                        r[1]
                        for r in conn.execute(
                            text("PRAGMA table_info(observations)")
                        ).fetchall()
                    ]
                    if "is_incident" not in cols:
                        conn.execute(
                            text(
                                "ALTER TABLE observations ADD COLUMN is_incident BOOLEAN NOT NULL DEFAULT 0"
                            )
                        )
                        logger.info("Added 'is_incident' column to observations table.")
                    if "attachment_path" not in cols:
                        conn.execute(
                            text(
                                "ALTER TABLE observations ADD COLUMN attachment_path VARCHAR"
                            )
                        )
                        logger.info(
                            "Added 'attachment_path' column to observations table."
                        )
        except Exception as e:
            logger.warning("Schema column check warning: %s", e)

    def get_session(self) -> Session:
        """Return the current session from the registry."""
        return self.SessionLocal()

    @contextmanager
    def session_scope(self):
        """
        Provide a transactional scope around a series of operations.
        Ensures session is closed and resources are freed.
        """
        session = self.get_session()
        try:
            yield session
            session.commit()
        except Exception:
            session.rollback()
            raise
        finally:
            self.SessionLocal.remove()

    def create_tables(self):
        """
        Bootstrap tables from models and ensure incremental columns exist.
        """
        Base.metadata.create_all(bind=self.engine)
        self._ensure_schema_columns()


db_manager = DatabaseManager()
