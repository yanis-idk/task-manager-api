from pydantic import BaseModel

class userReq(BaseModel):
    email : str
    password : str

class userRes(BaseModel):
    id: int
    email: str
    password : str

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str
    refresh_token: str

class RefreshReq(BaseModel):
    refresh_token: str