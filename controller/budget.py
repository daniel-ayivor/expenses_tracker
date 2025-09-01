from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from models.model import Budget
from database import get_db

def create_budget(name: str, amount: float, budgetCategory: str, db: Session) -> Budget:
    new_budget = Budget(name=name, amount=amount, budgetCategory=budgetCategory)
    if amount <= 0:
        raise HTTPException(status_code=400, detail="Amount must be greater than zero")
    db.add(new_budget)
    db.commit()
    db.refresh(new_budget)
    if not new_budget or not new_budget.id:
        raise HTTPException(status_code=500, detail="Budget creation failed")
    return new_budget

def get_budgets(db: Session) -> list[Budget]:
    budgets = db.query(Budget).all()
    return budgets

def get_budget_by_id(db: Session, budget_id: int):
    budget = db.query(Budget).filter(Budget.id == budget_id).first()
    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found")
    return budget

def delete_budget(db: Session, budget_id: int): 
    budget = db.query(Budget).filter(Budget.id == budget_id).first()
    if not budget:
        raise HTTPException(status_code=404, detail="Budget not found")
    db.delete(budget)
    db.commit()
    return {"message": "Budget deleted successfully"}


