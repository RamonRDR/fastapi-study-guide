from pydantic import BaseModel, Field

SKU_PATTERN = r"^[A-Z]{3}-[0-9]{3}$"


class Product(BaseModel):
    sku: str = Field(pattern=SKU_PATTERN)
    name: str = Field(min_length=1, max_length=80)
    quantity: int = Field(default=0, ge=0)
