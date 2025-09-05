from typing import Union, Any

import jwt
from fastapi import Depends,HTTPException

from core.user.bearer import JWTBearer
from database import SessionLocal
from core.user.models import User
from config import get_settings

settings = get_settings()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(token:str =Depends(JWTBearer())) -> User:
    try:
        payload =jwt.decode(token, f'{settings.SECRET_KEY}', algorithms=['HS256'])
        user_id = payload.get('sub')
        db=SessionLocal()
        return  db.query(User).filter(User.id == user_id).first()
    except(jwt.PyJWTError,AttributeError):
        raise HTTPException(status_code="Invalid token")
