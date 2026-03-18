from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select,func
from database import localsession
from models.user import User
from security import verify_token

oauth_shema = OAuth2PasswordBearer(tokenUrl="/auth/login")
token = Annotated[str,Depends(oauth_shema)]

async def get_db():
    async with localsession() as db:
        yield db

DB = Annotated[AsyncSession, Depends(get_db)]

async def get_current_user(db : DB , token : token):
    payload = verify_token(token)
    if payload == None:
        raise HTTPException(status_code=405,detail="invalid token!")
    result = await db.execute(select(User).where(User.id==payload["id"]))
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404,detail="user not found!")
    return user

current_user = Annotated[User,Depends(get_current_user)]



