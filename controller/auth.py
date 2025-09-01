from models.model import User
from fastapi import HTTPException
from sqlalchemy.orm import Session
from utils import hash_password, verify_password
from auth.auth import create_access_token
from datetime import timedelta

def create_user(username: str, email: str, password: str, db: Session) -> User:
    # 1. Check if user already exists
    existing_user =db.query(User).filter(User.email == email).first()
    if existing_user: 
     raise HTTPException(status_code=400, detail="Email already registered")
    existing_username =db.query(User).filter(User.username ==username).first()
    if existing_username:
         raise HTTPException(status_code=400, detail="Username already taken")
    # 2. Hash the password (you need to implement hash_password)
    # 3. Create the user instance
    new_user =User(username=username, email=email, password_hash=hash_password(password))
      # 4. Save to DB
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
     # 5. Return created user
    return new_user
     

# login function is not needed here as it's handled in auth.py


def login_user(email: str, password: str, db: Session) -> User:
    # 1. Find user
    user = db.query(User).filter(User.email == email).first()
    if not user or not verify_password(password, user.password_hash):
        raise HTTPException(status_code=400, detail="Invalid credentials")

    # 2. Create token payload
    token_data = {
        "sub": str(user.id), 
        "username": user.username, 
        "email": user.email
    }
    access_token = create_access_token(token_data, expires_delta=timedelta(minutes=30))

    # 3. Return user + token
    return {
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email
        },
        "access_token": access_token,
        "token_type": "bearer"
    }
    
    
    # forget password
def forget_password(email:str, db:Session) -> User:
    user = db.query(User).filter(User.email == email).first()
    if not user:
         raise HTTPException(status_code=400, detail="Email not found")
    # Here you would typically generate a reset token and send an email
    if user:
      reset_password_link = f"http://example.com/reset-password?email={email}" 
      return {"msg": "Password reset link has been sent to your email", "reset_link": reset_password_link}
    return {"msg": "If the email exists, a reset link has been sent."}   
    
    # rest password function can be added here if needed
def reset_password(user: User, new_password: str, db: Session):
    user.password_hash = hash_password(new_password)
    db.commit()
    db.refresh(user)
    return user