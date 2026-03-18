from fastapi import APIRouter, HTTPException
from sqlalchemy import select
from models.user import User
from schemas import userReq, userRes, Token, RefreshReq
from security import hash_password, verify_password, create_access_token, create_refresh_token, verify_token
from security.redis_client import r
from dependencies import DB,current_user

router = APIRouter(prefix="/auth",tags=["/auth"])


@router.post("/register",response_model=userRes,status_code=201)
async def register(db : DB , user : userReq ):
    result = await db.execute(select(User).where(User.email == user.email))
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="email already registered")
    new_user  = User(email = user.email,password=hash_password(user.password))
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user


@router.post("/login",response_model=Token,status_code=201)
async def login(db : DB ,user : userReq):
    
    result = await db.execute(select(User).where(User.email == user.email))
    result = result.scalar_one_or_none()
    if not result or not verify_password(user.password,result.password):
        attempts = r.get(f"login_attempts:{user.email}")
        if attempts and int(attempts) >=5:
         raise HTTPException(status_code=429, detail="too many attempts")
        r.incr(f"login_attempts:{user.email}")
        r.expire(f"login_attempts:{user.email}",10)
        raise HTTPException(status_code=401, detail="invalid credentials")
    
    access_token = create_access_token({"id" : result.id,"email": result.email})
    refresh_token = create_refresh_token({"id": result.id, "email": result.email})
    result.refresh_token = refresh_token
    await db.commit()
    await db.refresh(result)
    return  {"access_token": access_token, "token_type": "bearer", "refresh_token": refresh_token}





@router.post("/refresh",response_model=Token,status_code=201)
async def refresh(db : DB ,request: RefreshReq):
    payload = verify_token(request.refresh_token)
    if payload == None:
        raise HTTPException(status_code=401, detail="invalid token")
    result = await db.execute(select(User).where(User.id == payload["id"]))
    user = result.scalar_one_or_none()
    if not user or user.refresh_token != request.refresh_token:
        raise HTTPException(status_code=401, detail="invalid refresh token")
    access_token = create_access_token({"user_id" : user.id,"email": user.email})
    refresh_token = create_refresh_token({"id": user.id, "email": user.email})
    user.refresh_token = refresh_token
    await db.commit()
    return  {"access_token": access_token, "token_type": "bearer", "refresh_token": refresh_token}



@router.post("/logout",status_code=201)
async def logout(db : DB ,user  : current_user):
    result = await db.execute(select(User).where(User.id == user.id))
    db_user = result.scalar_one_or_none()
    db_user.refresh_token = None
    await db.commit()
    return {"message": "logged out"}


