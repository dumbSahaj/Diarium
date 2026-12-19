from sqlalchemy import Column, ForeignKey, Integer, String, Boolean, DateTime, Uuid, func
from src.utils.db import Base
import uuid
from src.utils.helpers import generate_blog_id


class LikeModel(Base):
    __tablename__ = "likes"

    blog_id = Column(String, default=generate_blog_id, unique=True, nullable=False, index=True)
    id = Column(Integer, primary_key=True)
    user_id = Column(Uuid(as_uuid=True), ForeignKey("users.id"))
    excerpt = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    