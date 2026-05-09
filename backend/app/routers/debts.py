from fastapi import APIRouter, HTTPException, status
from typing import List
from ..store import data
from ..schemas.debt import Debt, DebtCreate

router = APIRouter(prefix="/debts", tags=["debts"])

@router.get("/", response_model=List[Debt])
def get_debts():
    return list(data.values())

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=Debt)
def create_debt(debt: DebtCreate):
    new_id = max(data.keys()) + 1 if data else 1
    new_debt = Debt(id=new_id, **debt.dict())
    data[new_id] = new_debt
    return new_debt

@router.get("/{debt_id}", response_model=Debt)
def get_debt(debt_id: int):
    if debt_id not in data:
        raise HTTPException(status_code=404, detail="Debt not found")
    return data[debt_id]

@router.delete("/{debt_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_debt(debt_id: int):
    if debt_id not in data:
        raise HTTPException(status_code=404, detail="Debt not found")
    del data[debt_id]
    return None