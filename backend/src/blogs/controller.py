from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.utils.helpers import verify_token
from src.blogs.dtos import BlogSchema
from src.utils.settings import settings
from src.utils.helpers import verify_token
from src.blogs.models import BlogModel
from src.users.models import UserModel
from uuid import UUID

async def create_blog(request: Request, db: Session = Depends(get_db)):
    user: UserModel = verify_token(request,db)
    user_id:UUID = user.uuid

    body = await request.json()

    db_blog = BlogModel(user_id=user_id,
                        content=body.get("content")
                        )

    db.add(db_blog)
    db.commit()
    db.refresh(db_blog)

    return db_blog


