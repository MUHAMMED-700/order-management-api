from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
import bcrypt


from database import get_session
from models import User
from schemas import UserCreate

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register")
def post_user(user: UserCreate, session: Session = Depends(get_session)):
    hashed = bcrypt.hashpw(user.password.encode(), bcrypt.gensalt())
    new_user = User(email=user.email, hashed_password=hashed.decode())
    session.add(new_user)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")
    return {"message": "User created", "id": new_user.id, "email": new_user.email}

