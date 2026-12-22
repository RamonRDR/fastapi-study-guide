"""create product"""
import sqlalchemy as sa
from alembic import op

revision = "0001"
down_revision = None


def upgrade() -> None:
    product = op.create_table(
        "product",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(80), nullable=False),
        sa.Column("price", sa.Float(), nullable=False),
    )
    # Practice rows, so that the next migrations have data to keep.
    op.bulk_insert(product, [{"name": "USB-C cable 1 m", "price": 12.9}, {"name": "Desk lamp", "price": 89.9}])


def downgrade() -> None:
    op.drop_table("product")
