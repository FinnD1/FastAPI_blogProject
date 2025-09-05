from fastapi import HTTPException,Depends
from sqlalchemy.orm import Session
from dependencies import get_db,get_current_user
from core.post.models import Posts
from core.user.models import User

def get_post_for_user(post_id:str,db:Session=Depends(get_db),user:User=Depends(get_current_user))->Posts:
    post = db.query(Posts).filter(Posts.id==post_id).first()
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post.author.id != user.id:
        raise HTTPException(status_code=403, detail="You are not authorized to view this post")
    return post