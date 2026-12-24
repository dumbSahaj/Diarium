from uuid import UUID
from fastapi import HTTPException, status
from sqlalchemy import func
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from src.blogs.models import BlogModel
from src.likes.models import LikeModel
from src.users.models import UserModel


def get_blog(blog_id: str, db: Session) -> BlogModel:
    blog = db.query(BlogModel).filter(BlogModel.blog_id == blog_id).first()
    if not blog:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Blog not found")
    return blog


def likes_count(blog_id: str, db: Session) -> int:
    return (db.query(func.count(LikeModel.id)).filter(LikeModel.blog_id == blog_id).scalar() or 0)


async def like_blog(blog_id: str, user_id: UUID, db: Session):
    get_blog(blog_id, db)

    user = db.query(UserModel).filter(UserModel.uuid == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="User not found")

    existing_like = (db.query(LikeModel).filter(LikeModel.user_id == user_id, LikeModel.blog_id == blog_id).first())
    if existing_like:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="You have already liked this blog")

    db_like = LikeModel(user_id=user_id, blog_id=blog_id)
    db.add(db_like)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,detail="You have already liked this blog")

    return {"detail": "Blog liked successfully","blog_id": blog_id,"like_count": likes_count(blog_id, db)}


async def unlike_blog(blog_id: str, user_id: UUID, db: Session):
    get_blog(blog_id, db)

    existing_like = (db.query(LikeModel).filter(LikeModel.user_id == user_id, LikeModel.blog_id == blog_id).first())
    if not existing_like:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Like not found")

    db.delete(existing_like)
    db.commit()

    return {"detail": "Blog unliked successfully","blog_id": blog_id,"like_count": likes_count(blog_id, db)}


async def count_likes(blog_id: str, db: Session):
    get_blog(blog_id, db)
    return {"blog_id": blog_id,"like_count": likes_count(blog_id, db)}


async def get_liked_users(blog_id: str, db: Session):
    get_blog(blog_id, db)
    users = (db.query(UserModel).join(LikeModel, LikeModel.user_id == UserModel.uuid).filter(LikeModel.blog_id == blog_id).all())
    return {"blog_id": blog_id,"like_count": len(users),"users": users,}
