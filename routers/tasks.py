from fastapi import APIRouter, HTTPException
from sqlalchemy import select,func
from models.task import Task
from schemas import taskReq, taskRes, paginatedTask
from dependencies import DB, current_user
from security.redis_client import r
import json

router = APIRouter(prefix="/tasks",tags=["tasks"])

@router.post("/",response_model=taskRes,status_code=201)
async def create_task(db:DB,user:current_user,task:taskReq):
    new_task = Task( 
    title= task.title,
    description= task.description,
    completed=task.completed,
    user_id = user.id)
    db.add(new_task)
    await db.commit()
    await db.refresh(new_task)
    keys = r.keys(f"tasks:{user.id}:*")
    if keys:
        r.delete(*keys)
    return new_task

@router.get("/",response_model=paginatedTask,status_code=201)
async def get_task(db: DB, user: current_user, page: int = 1, per_page: int = 10):
    cache_key = "tasks:{user.id}:{page}:{per_page}"
    cached = r.get(cache_key)
    if cached :
        return json.loads(cached)
    offset = (page-1) * per_page
    result = await db.execute(select(Task).where(Task.user_id==user.id).offset(offset).limit(per_page))
    tasks = result.scalars().all()
    count = await db.execute(select(func.count()).where(Task.user_id==user.id))
    total = count.scalar()
    response = {
        "tasks"   : [{"id": t.id, "title": t.title, "description": t.description, "completed": t.completed, "user_id": t.user_id} for t in tasks],
        "total"   : total,
        "page"    : page,
        "per_page": per_page
    }
    r.set(cache_key, json.dumps(response), ex=60)
    return response




@router.put("/{id}", response_model=taskRes, status_code=200)
async def update_task(id: int, task: taskReq, db: DB, user: current_user):
    result = await db.execute(
        select(Task).where(Task.id == id, Task.user_id == user.id)
    )
    existing = result.scalar_one_or_none()
    if not existing:
        raise HTTPException(status_code=404, detail="task not found")
    existing.title = task.title
    existing.description = task.description
    existing.completed = task.completed
    await db.commit()
    await db.refresh(existing)
  
    keys = r.keys(f"tasks:{user.id}:*")
    if keys:
        r.delete(*keys)
    return existing

@router.delete("/{id}", response_model=taskRes, status_code=200)
async def delete_task(id: int, db: DB, user: current_user):
    result = await db.execute(
        select(Task).where(Task.id == id, Task.user_id == user.id)
    )
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=405, detail="task not found")
    await db.delete(task)
    await db.commit()
 
    keys = r.keys(f"tasks:{user.id}:*")
    if keys:
        r.delete(*keys)
    return task


    



