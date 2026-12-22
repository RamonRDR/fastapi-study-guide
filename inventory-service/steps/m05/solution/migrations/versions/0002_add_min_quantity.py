"""add min_quantity"""
import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade() -> None:
    # The default fills the rows that already exist and serves the servers that do not know the column.
    op.add_column("product", sa.Column("min_quantity", sa.Integer(), server_default="0", nullable=False))


def downgrade() -> None:
    op.drop_column("product", "min_quantity")
