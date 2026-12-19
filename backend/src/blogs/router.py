from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.utils.helpers import verify_token
from src.blogs.models import BlogModel
from src.blogs.dtos import BlogSchema
from uuid import UUID
from src.utils.settings import settings
from src.blogs import controller

blog_router = APIRouter(prefix="/blogs")


@blog_router.post("/create")
async def create_blog(request: Request, db: Session = Depends(get_db)):
    return await controller.create_blog(request, db)

