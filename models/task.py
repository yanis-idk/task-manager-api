from sqlalchemy import Column,Integer,String,ForeignKey,Boolean
from database import base

class Task(base):
    __tablename__="tasks"

    id=Column(Integer,primary_key=True,index=True)
    title = Column(String)
    description = Column(String, nullable=True)
    completed = Column(Boolean, default=False)
    user_id = Column(Integer,ForeignKey("users.id"))
    
