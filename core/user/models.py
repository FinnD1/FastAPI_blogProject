from datetime import timedelta,datetime

import bcrypt
from sqlalchemy import Column, String, Integer,ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from config import get_settings
from database import Base
import uuid
import jwt

class User(Base):
    __tablename__ = 'users'

    id= Column(UUID(as_uuid=True), primary_key=True, index= True,default=uuid.uuid4)
    username =Column(String,nullable=False,unique=True,index=True)
    email= Column(String, unique=True, index=True)
    hashed_password = Column(String)
    # posts= relationship("Post", back_populates="author")

    def hash_password(self,password: str):
        print(111111111111111)
        self.hashed_password = bcrypt.hashpw(password.encode('utf-8'),bcrypt.gensalt()).decode('utf-8')
        print(self.hashed_password)


    def verify_password(self,password:str):
        return bcrypt.checkpw(password.encode('utf-8'), self.hashed_password.encode('utf-8'))

    def generate_token(self):
        expiration = datetime.utcnow() + timedelta(hours=24)
        payload = {
            "sub":str(self.id),
            "exp":expiration
        }
        return jwt.encode(payload, f'{get_settings().SECRET_KEY}',algorithm='HS256')
