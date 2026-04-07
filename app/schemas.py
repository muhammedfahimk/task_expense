
from datetime import datetime

from pydantic import BaseModel

class Expenses(BaseModel):
    name: str
    amount: float
    category: str
    discount:str
    created_at: datetime | None = None

class ExpenseResponse(Expenses):
    id: int

    class Config:
        from_attributes = True 

class ExpenseMonthly(BaseModel):
    id:int
    name: str
    amount: float
    category: str

class TotalExpense(BaseModel):
    salary:float
    total_expense:float
    balance :float
