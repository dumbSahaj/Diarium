

from fastapi import APIRouter, Depends, HTTPException,status,Request
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.utils.settings import settings
from src.users import controller
from uuid import UUID
from src.users.dtos import UserSchema, LoginSchema, UserResponseSchema
from src.users.models import UserModel

user_router = APIRouter(prefix="/users")

@user_router.post("/register")
async def register_user(user: UserSchema, db: Session = Depends(get_db)):
    return await controller.create_user(user, db)

@user_router.post("/login")
async def login_user(user: LoginSchema, db: Session = Depends(get_db)):
    return await controller.login_user(user, db)    

@user_router.get("/verify_token")
async def verify_token(request: Request, db: Session = Depends(get_db)):
    return await controller.verify_token(request, db)

@user_router.get("/get_user")
async def get_user(request: Request, db: Session = Depends(get_db)):
    return await controller.get_current_user(request, db)

@user_router.delete("/delete_user")
async def delete_user(request:Request, db: Session = Depends(get_db)):
    return await controller.delete_user(request, db)