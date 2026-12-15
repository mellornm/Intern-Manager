"""add_observation_incident_and_attachment

Revision ID: 44666611ab5a
Revises: 83970f3d2ba8
Create Date: 2026-12-15 08:39:22.943570

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = "44666611ab5a"
down_revision: Union[str, Sequence[str], None] = "83970f3d2ba8"
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    bind = op.get_bind()
    inspector = sa.inspect(bind)
    existing_cols = {c["name"] for c in inspector.get_columns("observations")}

    with op.batch_alter_table("observations", schema=None) as batch_op:
        if "is_incident" not in existing_cols:
            batch_op.add_column(
                sa.Column(
                    "is_incident",
                    sa.Boolean(),
                    server_default="0",
                    nullable=False,
                )
            )
        if "attachment_path" not in existing_cols:
            batch_op.add_column(
                sa.Column("attachment_path", sa.String(), nullable=True)
            )


def downgrade() -> None:
    """Downgrade schema."""
    with op.batch_alter_table("observations", schema=None) as batch_op:
        batch_op.drop_column("attachment_path")
        batch_op.drop_column("is_incident")
