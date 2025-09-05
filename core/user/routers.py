from fastapi import APIRouter,HTTPException,Depends
from pyexpat.errors import messages
from sqlalchemy.orm import Session
from core.user.models import User
from core.user.schema import UserLogin, UserCreate, Token
from dependencies import get_db


user_router = APIRouter()

@user_router.post("/sign_up")
def sign_up(user_data: UserCreate,db: Session= Depends(get_db)):
    user=User(username=user_data.username,email=user_data.email)
    user.hash_password(user_data.password)
    db.add(user)
    db.commit()
    return {
        "message":"User created successfully",
    }

@user_router.post("/login")
def login(user_data:UserLogin,db=Depends(get_db)):
    user = db.query(User).filter(User.username==user_data.username).first()
    if user is None or not user.verify_password(user_data.password):
        raise HTTPException(status_code=401, detail="Invalid Credentials")
    token= user.generate_token()
    return Token(access_token=token,token_type='Bearer')