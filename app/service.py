from app.models import Expense
from app.schemas import Expenses
from sqlalchemy.orm import Session
from sqlalchemy import DateTime, func
from datetime import datetime
def post_expense(expense, db):
    new_expense = Expense(
        name=expense.name,
        amount=expense.amount,
        category=expense.category,
        discount =expense.discount,
        created_at =expense.created_at
    )
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    return new_expense


def list_expenses(db:Session):
    expense_list=db.query(Expense).all()
    return expense_list

def monthly_expense(year:int,month:int,db_session:Session):
    print("hi")
    start_date =datetime(year,month,1)
    if year==12:
        end_date =datetime(year+1,month+1,1)
    else :
        end_date =datetime(year,month+1,1)

    monthly_expenses=(db_session.query(Expense)
                      .filter(
                            Expense.created_at >start_date,Expense.created_at<end_date)
                        .all()
                        )
    return monthly_expenses


def calculate_total_expense(salary:float,db_session:Session):
    print("expsense total")
    total_expense=db_session.query(func.sum(Expense.amount)).scalar() or 0
    remaining =salary-total_expense
    return {
        "salary": salary,
        "total_expense": total_expense,
        "balance": remaining
    }

