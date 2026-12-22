import os
from functools import lru_cache

from pydantic import BaseModel, Field


class Settings(BaseModel):
    service_name: str = "Inventory Service"
    page_size: int = Field(default=10, ge=1, le=50)


@lru_cache
def get_settings() -> Settings:
    prefix = "INVENTORY_"
    names = Settings.model_fields
    values = {name: os.environ[prefix + name.upper()] for name in names if prefix + name.upper() in os.environ}
    return Settings.model_validate(values)
