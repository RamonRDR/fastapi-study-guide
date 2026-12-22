"""create product with the supplier as text"""
import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None


def upgrade() -> None:
    op.create_table(
        "product",
        sa.Column("sku", sa.String(7), primary_key=True),
        sa.Column("name", sa.String(80), nullable=False),
        sa.Column("supplier_name", sa.String(80), nullable=True),
    )


def downgrade() -> None:
    op.drop_table("product")
