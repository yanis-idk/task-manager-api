from jose import jwt,JWTError
from datetime import datetime,timedelta

from dotenv import load_dotenv
import os
load_dotenv()

s_key = os.getenv("SECRET_KEY")
algorithm = "HS256"

def create_access_token(data : dict) -> str:
    expired = datetime.utcnow() + timedelta(minutes=15)
    to_encode = data.copy()
    to_encode["exp"] = expired
    return jwt.encode(to_encode,s_key,algorithm=algorithm)

def create_refresh_token(data : dict) -> str:
    expired = datetime.utcnow() + timedelta(days=7)
    to_encode = data.copy()
    to_encode["exp"] = expired
    return jwt.encode(to_encode,s_key,algorithm=algorithm)

def verify_token(token: str) -> dict:
    try:
        payload = jwt.decode(token, s_key, algorithms=[algorithm])
        return payload
    except JWTError:
        return None