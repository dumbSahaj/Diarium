from fastapi import APIRouter, Depends, HTTPException,status,Request
from sqlalchemy.orm import Session
from src.utils.db import get_db
from src.utils.settings import settings

user_router = APIRouter(prefix="/users")

