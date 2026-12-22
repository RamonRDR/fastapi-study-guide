"""require price_cents and remove price"""
import sqlalchemy as sa
from alembic import op

revision = "0003"
down_revision = "0002"


def upgrade() -> None:
    # Servers of the previous version may have written rows after migration 0002.
    op.execute("UPDATE product SET price_cents = CAST(ROUND(price * 100) AS INTEGER) WHERE price_cents IS NULL")
    with op.batch_alter_table("product") as table:
        table.alter_column("price_cents", existing_type=sa.Integer(), nullable=False)
        table.drop_column("price")


def downgrade() -> None:
    op.add_column("product", sa.Column("price", sa.Float(), nullable=True))
    op.execute("UPDATE product SET price = price_cents / 100.0")
    with op.batch_alter_table("product") as table:
        table.alter_column("price", existing_type=sa.Float(), nullable=False)
        table.alter_column("price_cents", existing_type=sa.Integer(), nullable=True)
