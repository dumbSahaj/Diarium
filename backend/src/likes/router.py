from fastapi import APIRouter, Depends, Request, status
from sqlalchemy.orm import Session

from src.likes import controller
from src.likes.dtos import (
    BlogLikesUsersResponseSchema,
    LikeActionResponseSchema,
    LikeCountResponseSchema,
)
from src.users.controller import verify_token
from src.utils.db import get_db

like_router = APIRouter(prefix="/likes", tags=["Likes"])


@like_router.post("/{blog_id}",response_model=LikeActionResponseSchema,status_code=status.HTTP_201_CREATED,)
async def like_blog(blog_id: str, request: Request, db: Session = Depends(get_db)):
    user_id = await verify_token(request, db)
    return await controller.like_blog(blog_id, user_id, db)


@like_router.delete("/{blog_id}",response_model=LikeActionResponseSchema,)
async def unlike_blog(blog_id: str, request: Request, db: Session = Depends(get_db)):
    user_id = await verify_token(request, db)
    return await controller.unlike_blog(blog_id, user_id, db)


@like_router.get("/{blog_id}/count",response_model=LikeCountResponseSchema,)
async def count_likes(blog_id: str, db: Session = Depends(get_db)):
    return await controller.count_likes(blog_id, db)


@like_router.get("/{blog_id}/users",response_model=BlogLikesUsersResponseSchema,)
async def get_liked_users(blog_id: str, db: Session = Depends(get_db)):
    return await controller.get_liked_users(blog_id, db)
