from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
import bcrypt
from security import create_token



from database import get_session
from models import User
from schemas import UserCreate

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/register")
def post_user(user: UserCreate, session: Session = Depends(get_session)):
    hashed = bcrypt.hashpw(user.password.encode(), bcrypt.gensalt()) 
    # .encode() translate the password to bytes, because bcrypt understand the bytes only. # hashpw create the hash 
    new_user = User(email=user.email, hashed_password=hashed.decode()) 
    # .decode the opposite of .encode return the hash into string for storing (store in string column)
    session.add(new_user) # prepare the new addition
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Email already exists")
    return {"message": "User created", "id": new_user.id, "email": new_user.email}

@router.post("/login")
def login_user(user: UserCreate, session: Session = Depends(get_session)):
    db_user = session.scalars(select(User).where(User.email == user.email)).first()
    if db_user is None:
        raise HTTPException(status_code=401, detail="Invalid email or password")
    if not bcrypt.checkpw(user.password.encode(), db_user.hashed_password.encode()):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    token = create_token(db_user.id)
    return {"access_token": token, "token_type": "bearer"}