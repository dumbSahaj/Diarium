from src.users.dtos import UserSchema,UserResponseSchema,LoginSchema
from src.users.models import UserModel
from sqlalchemy.orm import Session
from fastapi import HTTPException,status,Request
from pwdlib import PasswordHash
import jwt
from src.utils.settings import settings
from datetime import datetime,timedelta, timezone
from jwt.exceptions import InvalidTokenError
from uuid import UUID,uuid4
from fastapi.security import HTTPBearer,HTTPAuthorizationCredentials

security = HTTPBearer()

password_hash = PasswordHash.recommended()

def get_password_hash(password: str):
    return password_hash.hash(password)

def verify_password(plain_password: str, hashed_password: str):
    return password_hash.verify(plain_password, hashed_password)

async def create_user(user: UserSchema, db: Session):
    is_user_exist = db.query(UserModel).filter((UserModel.username == user.username) | (UserModel.email == user.email)).first()
    if is_user_exist:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Username or email already exists")
    
    hashed_password = get_password_hash(user.password)

    db_user = UserModel(username=user.username, 
                        name=user.name,
                        email=user.email, 
                        password=hashed_password,
                        )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user

async def login_user(user: LoginSchema, db: Session):
    db_user = db.query(UserModel).filter(UserModel.username == user.username).first()
    if not db_user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    
    if not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    
    token_data = {
        "sub": str(db_user.uuid),
        "exp": datetime.now(timezone.utc) + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    }
    token = jwt.encode(token_data, settings.SECRET_KEY, algorithm=settings.ALGORITHM)

    return {"access_token": token, "token_type": "bearer"}

async def verify_token(request: Request, db: Session):
    try:
        data: HTTPAuthorizationCredentials = await security(request)
        token = data.credentials

        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        
        user_uuid = payload.get("sub")
        if user_uuid is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        return UUID(user_uuid)
    except InvalidTokenError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")

async def get_current_user(request: Request, db: Session):
    auth_header = request.headers.get("Authorization")
    if not auth_header:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authorization header missing")
    
    token = auth_header.split(" ")[1]
    user_uuid = await verify_token(request, db)
    
    db_user = db.query(UserModel).filter(UserModel.uuid == user_uuid).first()
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    return db_user

async def delete_user(request: Request, db: Session):
    user_uuid = await verify_token(request, db)
    db_user = db.query(UserModel).filter(UserModel.uuid == user_uuid).first()
    if not db_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    
    db.delete(db_user)
    db.commit()
    return {"detail": "User deleted successfully"}

