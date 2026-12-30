from sqlalchemy.orm import Session
from database import get_session
from models import User

import os # read variable inside the terminal
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

SECRET = os.getenv("JWT_SECRET") # get the key from terminal and store it 
bearer = HTTPBearer()


def create_token(user_id: int) -> str:
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    return jwt.encode({"sub": str(user_id), "exp": expire}, SECRET, algorithm="HS256") # return a token to user which include user ID and expire time with secret key


def get_current_user_id(credentials: HTTPAuthorizationCredentials = Depends(bearer)) -> int:
    try:
        payload = jwt.decode(credentials.credentials, SECRET, algorithms=["HS256"])
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return int(payload["sub"])

def require_admin(user_id: int = Depends(get_current_user_id), session: Session = Depends(get_session)) -> User:
    user = session.get(User, user_id)
    if user is None or user.role != "admin":
        raise HTTPException(status_code=403, detail="Admins only")
    return user