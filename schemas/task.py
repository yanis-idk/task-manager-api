from pydantic import BaseModel

class taskReq(BaseModel):
    title: str
    description: str | None = None
    completed: bool = False

class taskRes(BaseModel):
    id: int
    title: str
    description: str | None = None
    completed: bool = False
    user_id : int

    class Config:
        from_attributes = True
class paginatedTask(BaseModel):
    tasks  : list[taskRes]
    total : int
    page : int
    per_page : int
    

