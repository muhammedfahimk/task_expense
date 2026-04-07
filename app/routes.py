from fastapi import APIRouter ,FastAPI,Depends
from app.schemas import ExpenseMonthly, Expenses, ExpenseResponse, TotalExpense
from app.service import monthly_expense, post_expense,list_expenses,calculate_total_expense
from sqlalchemy.orm import Session
from sqlalchemy import Date

from app.database import get_db

router = APIRouter()

@router.get("/test")
def test():
    return {"message": "working"}

# router =APIRouter(prefix='/expense')


# @app.post("/expenses")
# def expense(expense:Expense):
#     return post_expense

# @app.get("/expenses")
# def list_expenses(response_model=list[Expense]):
#     return list_expenses


@router.post("/expenses", response_model=ExpenseResponse)
def create_expense(expense: Expenses, db: Session = Depends(get_db)):
    return post_expense(expense, db)


@router.get("/expenses", response_model=list[ExpenseResponse])
def get_expenses(db: Session = Depends(get_db)):
    return list_expenses(db)


@router.get("/expenses/month/{year}/{month}",response_model=list[ExpenseMonthly])
def get_monthly_expense(year:int,month:int,db_session:Session=Depends(get_db)):
    return monthly_expense(year,month,db_session)

@router.get("/total_expense",response_model=TotalExpense)
def total_expense(salary:float,db_session:Session=Depends(get_db)):
    return calculate_total_expense(salary,db_session)