from uuid import UUID
from pydantic import BaseModel, ConfigDict


class LikeResponseSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: UUID
    blog_id: str


class LikeActionResponseSchema(BaseModel):
    detail: str
    blog_id: str
    like_count: int


class LikeCountResponseSchema(BaseModel):
    blog_id: str
    like_count: int


class LikedUserSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    uuid: UUID
    username: str
    name: str


class BlogLikesUsersResponseSchema(BaseModel):
    blog_id: str
    like_count: int
    users: list[LikedUserSchema]
