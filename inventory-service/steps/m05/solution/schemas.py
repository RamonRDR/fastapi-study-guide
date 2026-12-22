from pydantic import BaseModel, ConfigDict, Field, field_validator

SKU_PATTERN = r"^[A-Z]{3}-[0-9]{3}$"


class NewProduct(BaseModel):
    sku: str = Field(pattern=SKU_PATTERN)
    name: str = Field(min_length=1, max_length=80)
    min_quantity: int = Field(default=0, ge=0)


class NewMovement(BaseModel):
    change: int = Field(description="Positive for an entry, negative for an exit.", ge=-10000, le=10000)

    @field_validator("change")
    @classmethod
    def refuse_zero(cls, value: int) -> int:
        if value == 0:
            raise ValueError("the change must not be zero")
        return value


class FromOrm(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class MovementOut(FromOrm):
    id: int
    change: int


class ProductOut(FromOrm):
    sku: str
    name: str
    quantity: int
    min_quantity: int


class ProductDetail(ProductOut):
    movements: list[MovementOut]
