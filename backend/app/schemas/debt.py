from pydantic import BaseModel, Field
from typing import Optional

class Debt(BaseModel):
    id: int
    name: str
    balance: float = Field(gt=0)
    interest_rate: float = Field(ge=0)
    min_payment: float = Field(gt=0)

class DebtCreate(BaseModel):
    name: str
    balance: float
    interest_rate: float
    min_payment: float