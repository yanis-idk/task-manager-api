from fastapi import FastAPI
from routers import auth,tasks
from database import engine, base

app = FastAPI(title="Task Manager API")

@app.on_event("startup")
async def start():
    async with engine.begin() as conn:
        await conn.run_sync(base.metadata.create_all)

app.include_router(auth.router)
app.include_router(tasks.router)


@app.get("/")
async def root():
    return {"message": "Task Manager API"}

