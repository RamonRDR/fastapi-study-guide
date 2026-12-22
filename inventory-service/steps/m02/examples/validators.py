from datetime import date

from fastapi import FastAPI
from pydantic import BaseModel, field_validator, model_validator

app = FastAPI(title="Validators")


class Promotion(BaseModel):
    sku: str
    starts: date
    ends: date

    @field_validator("sku")
    @classmethod
    def normalize_sku(cls, value: str) -> str:
        value = value.strip().upper()
        if "-" not in value:
            raise ValueError("the SKU needs a hyphen")
        return value

    @model_validator(mode="after")
    def check_period(self):
        if self.ends < self.starts:
            raise ValueError("ends must not be before starts")
        return self


@app.post("/promotions")
def create_promotion(promotion: Promotion):
    return promotion
