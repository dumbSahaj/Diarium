from pydantic import BaseModel

class UserSchema(BaseModel):
    username: str
    name: str
    email: str
    password: str

class LoginSchema(BaseModel):
    username: str
    password: str

class UserResponseSchema(BaseModel):
    uuid: str
    username: str
    name: str
    email: str
    created_at: str
