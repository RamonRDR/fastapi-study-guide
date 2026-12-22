"""add price_cents and fill it from price"""
import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"


def upgrade() -> None:
    op.add_column("product", sa.Column("price_cents", sa.Integer(), nullable=True))
    op.execute("UPDATE product SET price_cents = CAST(ROUND(price * 100) AS INTEGER) WHERE price_cents IS NULL")


def downgrade() -> None:
    op.drop_column("product", "price_cents")
