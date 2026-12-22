"""remove supplier_name"""
import sqlalchemy as sa
from alembic import op

revision = "0003"
down_revision = "0002"

# The same statements of 0002: the previous version of the service may have written rows after it.
CREATE_SUPPLIERS = """
INSERT INTO supplier (name)
SELECT DISTINCT TRIM(supplier_name) FROM product
WHERE TRIM(supplier_name) <> '' AND TRIM(supplier_name) NOT IN (SELECT name FROM supplier)
"""
LINK_PRODUCTS = """
UPDATE product SET supplier_id = (SELECT id FROM supplier WHERE supplier.name = TRIM(product.supplier_name))
WHERE supplier_id IS NULL
"""


def upgrade() -> None:
    op.execute(CREATE_SUPPLIERS)
    op.execute(LINK_PRODUCTS)
    with op.batch_alter_table("product") as table:
        table.drop_column("supplier_name")


def downgrade() -> None:
    op.add_column("product", sa.Column("supplier_name", sa.String(80), nullable=True))
    op.execute("UPDATE product SET supplier_name = (SELECT name FROM supplier WHERE supplier.id = product.supplier_id)")
