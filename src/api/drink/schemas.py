from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class DrinkCreateSchema(BaseModel):
    name: str
    price: Decimal = Field(..., ge=0)


class DrinkUpdateSchema(BaseModel):
    name: Optional[str] = None
    price: Optional[Decimal] = Field(None, ge=0)


class DrinkReadSchema(BaseModel):
    id: int
    name: str
    price: Decimal

    class Config:
        model_config = ConfigDict(from_attributes=True)
