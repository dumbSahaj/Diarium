from fastapi import FastAPI
from src.users.router import user_router
from src.utils.db import Base, engine
from src.blogs.router import blog_router
from src.likes.router import like_router
from src.users.models import UserModel
from src.likes.models import LikeModel

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(user_router)
app.include_router(blog_router)
app.include_router(like_router)
