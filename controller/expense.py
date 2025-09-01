from models.model import Expense
from sqlalchemy.orm import Session
from fastapi import HTTPException

# create expense

def create_expense(amount: float, description: str, date, user_id: int, category_id: int, db: Session) -> Expense:
    new_expense = Expense(
        amount=amount,
        description=description,
        date=date,
        user_id=user_id,
        category_id=category_id
    )
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than zero")
    # Additional validations can be added here (e.g., check if user_id and category_id exist)
    if not user_id or not category_id:
        raise HTTPException(status_code=400, detail="User ID and Category ID must be provided")
        
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)
    # Check if expense has been created successfully
    if not new_expense or not new_expense.id:
        raise HTTPException(status_code=500, detail="Expense creation failed")
    return new_expense


def get_expenses(amount:float, description:str, date, user_id, category, db:Session) -> Expense:
    get_expense =db.query(Expense).filter(Expense.user_id == user_id).all()
    
    return {"Message":"Expenses fetched successfuly","expenses": get_expense}

# Fetch expense by ID for a specific user
def get_expense_by_id(db: Session, expense_id: int, user_id: int):
    expense = db.query(Expense).filter(
        Expense.id == expense_id,
        Expense.user_id == user_id   # ensure expense belongs to current user
    ).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    return {"message": "Expense fetched", "expense": expense}



def delete_expense(db: Session, expense_id: int, user_id: int):
    expense = db.query(Expense).filter(
        Expense.id == expense_id,
        Expense.user_id == user_id   # ensure expense belongs to current user
    ).first()

    if not expense:
        raise HTTPException(status_code=404, detail="Expense not found")

    db.delete(expense)
    db.commit()
    return {"message": "Expense deleted successfully"}