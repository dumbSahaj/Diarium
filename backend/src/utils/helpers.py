from src.users.models import UserModel
from sqlalchemy.orm import Session
from fastapi import HTTPException, status, Request
import jwt
from src.utils.settings import settings
from jwt.exceptions import InvalidTokenError
import secrets


def generate_blog_id():
    return secrets.token_hex(4).upper()


def verify_token(request: Request, db: Session):
    try:
        token = request.headers.get("authorization")
        token = token.split(" ")[-1]

        data = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)

        user_id = data.get("sub")

        user = db.query(UserModel).filter(UserModel.uuid == user_id).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="who are u again?")

        return user
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="either invalid token or ur time's up login again")