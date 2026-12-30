import os # read variable inside the terminal
import jwt
from datetime import datetime, timedelta, timezone

SECRET = os.getenv("JWT_SECRET") # get the key from terminal and store it 

def create_token(user_id: int) -> str: 
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    return jwt.encode({"sub": str(user_id), "exp": expire}, SECRET, algorithm="HS256") # return a token to user which include user ID and expire time with secret key