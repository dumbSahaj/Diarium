from sqlalchemy import Column, ForeignKey, Integer, String, Boolean, DateTime, Uuid, func
from src.utils.db import Base
import uuid
from src.utils.helpers import generate_blog_id


class BlogModel(Base):
    __tablename__ = "blogs"

    blog_id = Column(String, default=generate_blog_id, unique=True, nullable=False, index=True)
    id = Column(Integer, primary_key=True)
    user_id = Column(Uuid(as_uuid=True), ForeignKey("users.uuid"))
    excerpt = Column(String, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    content = Column(String, nullable=False)
