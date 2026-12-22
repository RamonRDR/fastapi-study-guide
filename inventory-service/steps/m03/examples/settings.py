import os
from functools import lru_cache
from typing import Annotated

from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field, SecretStr

app = FastAPI(title="Settings")


class Settings(BaseModel):
    service_name: str = "Inventory Service"
    page_size: int = Field(default=10, ge=1, le=50)
    supplier_key: SecretStr = SecretStr("not-configured")


@lru_cache
def get_settings() -> Settings:
    prefix = "INVENTORY_"
    names = Settings.model_fields
    values = {name: os.environ[prefix + name.upper()] for name in names if prefix + name.upper() in os.environ}
    return Settings.model_validate(values)


@app.get("/settings")
def read_settings(settings: Annotated[Settings, Depends(get_settings)]):
    return {"serviceName": settings.service_name, "pageSize": settings.page_size,
            "supplierKey": str(settings.supplier_key)}
