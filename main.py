import uvicorn
from fastapi import FastAPI
from database import Base, engine
from core.user.routers import user_router
from core.post.routers import post_router

app = FastAPI()


app.include_router(user_router, prefix="/user")
app.include_router(post_router, prefix="/post")

Base.metadata.create_all(bind=engine)



if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)