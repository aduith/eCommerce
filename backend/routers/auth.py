from fastapi import APIRouter, Depends, HTTPException, Body
from sqlalchemy.orm import Session
from database import get_db
from schemas import UserCreate, LoginRequest
# from pydantic import BaseModel
import models
from auth import hash_password, verify_password, create_token

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail='E-mail already existing!')
    try:
        new_user = models.User(first_name=user.first_name, last_name=user.last_name, 
        email=user.email, password=hash_password(user.password), gender=user.gender)
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    return {"message": "User created successfully"}


@router.post("/login")
def login(request: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == request.email).first()
    if not user or not verify_password(request.password, user.password):
        raise HTTPException(status_code=401, detail='Invalid email or password')
    
    token = create_token({"user_id": user.id})
    return {
        "token": token,
        "first_name": user.first_name
    }
