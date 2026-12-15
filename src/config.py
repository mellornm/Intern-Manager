"""
Application Configuration and Path Management.

This module is responsible for defining and managing critical file system paths
and runtime settings for the web application.
"""

import os
from pathlib import Path
from dotenv import load_dotenv


def get_app_paths() -> tuple[Path, Path]:
    """
    Determines the application root and writable user data paths.

    Returns:
        A tuple containing two Path objects: (`app_root`, `user_data_root`).
    """
    app_root = Path(__file__).resolve().parent.parent
    user_data_root = app_root / "data"
    return app_root, user_data_root


# --- Global Configuration ---
APP_ROOT, USER_DATA_ROOT = get_app_paths()

# Load environment variables from .env if present
env_file = APP_ROOT / ".env"
if env_file.exists():
    load_dotenv(env_file)
else:
    load_dotenv()

RESOURCES_DIR = APP_ROOT / "resources"

DB_DIR = USER_DATA_ROOT
DB_PATH = DB_DIR / "interns.db"

TEMP_DIR = USER_DATA_ROOT / "temp"
UPLOADS_DIR = USER_DATA_ROOT / "uploads"

DB_DIR.mkdir(parents=True, exist_ok=True)
TEMP_DIR.mkdir(parents=True, exist_ok=True)
UPLOADS_DIR.mkdir(parents=True, exist_ok=True)

# Web Server Configuration
APP_HOST = os.getenv("APP_HOST", "0.0.0.0")
APP_PORT = int(os.getenv("APP_PORT", "8096"))
APP_STORAGE_SECRET = os.getenv(
    "APP_STORAGE_SECRET", "intern-manager-secret-key-change-in-production"
)
APP_RELOAD = os.getenv("APP_RELOAD", "false").lower() in ("true", "1", "yes")

# Version
VERSION = "3.1.1"
