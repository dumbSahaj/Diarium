from fastapi import FastAPI
from src.users.router import user_router
from src.utils.db import Base, engine
from src.blogs.router import blog_router
from src.users.models import UserModel

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(user_router)
app.include_router(blog_router)
