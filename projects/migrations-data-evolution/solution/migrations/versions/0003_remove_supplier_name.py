"""remove supplier_name"""
import sqlalchemy as sa
from alembic import op

revision = "0003"
down_revision = "0002"

# Until this migration, supplier_name is the source of truth. The previous version of the service writes only the
# text, so every product is linked again: new rows, changed suppliers and suppliers that were removed.
CREATE_SUPPLIERS = """
INSERT INTO supplier (name)
SELECT DISTINCT TRIM(supplier_name) FROM product
WHERE TRIM(supplier_name) <> '' AND TRIM(supplier_name) NOT IN (SELECT name FROM supplier)
"""
LINK_PRODUCTS = """
UPDATE product SET supplier_id = (SELECT id FROM supplier WHERE supplier.name = TRIM(product.supplier_name))
"""


def upgrade() -> None:
    op.execute(CREATE_SUPPLIERS)
    op.execute(LINK_PRODUCTS)
    with op.batch_alter_table("product") as table:
        table.drop_column("supplier_name")


def downgrade() -> None:
    op.add_column("product", sa.Column("supplier_name", sa.String(80), nullable=True))
    op.execute("UPDATE product SET supplier_name = (SELECT name FROM supplier WHERE supplier.id = product.supplier_id)")
