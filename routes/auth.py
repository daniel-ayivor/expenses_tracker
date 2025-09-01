from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session  
from controller.auth import create_user, login_user, forget_password, reset_password
from database import get_db



# route endpoint
router = APIRouter(prefix="/auth", tags=["Auth"])

# register user
@router.post("/api/register")
def register(username: str, email: str, password: str, db: Session = Depends(get_db)):
    return create_user(username, email, password, db)

# login user
@router.post("/api/login")
def login_user(email:str, password:str, db:Session=Depends(get_db)):
    return login_user(email, password, db)

# forget password
@router.post("/api/forget-password")
def forget_password_route(email:str, db:Session=Depends(get_db)):
    return forget_password(email, db)


# set pass
@router.post ("/api/reset_password")
def resreset_password_route(password:str, db: Session=Depends(get_db)):
    return reset_password(password, db)