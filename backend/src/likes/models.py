from sqlalchemy import Column, ForeignKey, Integer, String, UniqueConstraint, Uuid
from src.utils.db import Base


class LikeModel(Base):
    __tablename__ = "likes"
    __table_args__ = (
        UniqueConstraint("user_id", "blog_id", name="uq_likes_user_blog")
    )

    id = Column(Integer, primary_key=True)
    user_id = Column(Uuid(as_uuid=True),ForeignKey("users.uuid", ondelete="CASCADE"),nullable=False)
    blog_id = Column(String(8),ForeignKey("blogs.blog_id", ondelete="CASCADE"),nullable=False,index=True)
