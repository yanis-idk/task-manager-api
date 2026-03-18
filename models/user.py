from sqlalchemy import Column,Integer,String
from database import base

class User(base):
    __tablename__= "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    refresh_token = Column(String, nullable=True)