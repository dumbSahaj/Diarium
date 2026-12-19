from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.utils.helpers import verify_token
from src.blogs.models import LikeModel
from src.blogs.dtos import BlogSchema
from src.utils.settings import settings
from src.utils.helpers import verify_token
from uuid import UUID

def create_blog(request: Request, blog: BlogSchema, db: Session = Depends(get_db))
