from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
import uuid

from database import Base


class Posts(Base):
    __tablename__ = 'posts'

    id=Column(UUID(as_uuid=True),primary_key=True,index=True,default=uuid.uuid4)
    title = Column(String,index=True)
    content=Column(String)
    author_id=Column(UUID(as_uuid=True),ForeignKey("users.id"))
    # author=relationship("Users",back_populates="posts")
    author=relationship("User",backref="posts")

