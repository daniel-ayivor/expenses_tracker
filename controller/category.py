from models.model import Category
from sqlalchemy.orm import Session 
from fastapi import HTTPException


# create category
def create_category(name: str, type: str, db: Session) -> Category:
    # 1. Check if category already exists
    existing_category = db.query(Category).filter(Category.name == name).first()
    if existing_category:
        raise HTTPException(status_code=400, detail="Category already exists")

    # 2. Create new category object
    category = Category(name=name, type=type)

    # 3. Add to database
    db.add(category)
    db.commit()
    db.refresh(category)

    # 4. Check if category has been created successfully
    if not category or not category.id:
        raise HTTPException(status_code=500, detail="Category creation failed")

    return category


def get_category(db:Session) -> list[Category]:
    categories = db.query(Category).all()
    return categories