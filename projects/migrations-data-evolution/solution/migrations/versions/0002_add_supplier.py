"""add supplier and fill it from supplier_name"""
import sqlalchemy as sa
from alembic import op

revision = "0002"
down_revision = "0001"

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
    op.create_table(
        "supplier",
        sa.Column("id", sa.Integer(), primary_key=True),
        sa.Column("name", sa.String(80), nullable=False),
        sa.UniqueConstraint("name", name="uq_supplier_name"),
    )
    with op.batch_alter_table("product") as table:
        table.add_column(sa.Column("supplier_id", sa.Integer(), nullable=True))
        table.create_foreign_key("fk_product_supplier", "supplier", ["supplier_id"], ["id"])
    op.execute(CREATE_SUPPLIERS)
    op.execute(LINK_PRODUCTS)


def downgrade() -> None:
    # Nothing to copy back: in this revision, every version of the service still writes supplier_name.
    with op.batch_alter_table("product") as table:
        table.drop_constraint("fk_product_supplier", type_="foreignkey")
        table.drop_column("supplier_id")
    op.drop_table("supplier")
