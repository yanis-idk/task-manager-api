# Task Manager API

A production-ready REST API built with FastAPI, PostgreSQL, Redis, and Docker.

## Features
- JWT authentication with refresh tokens
- Rate limiting on login
- Redis caching for task list
- Pagination
- Docker Compose setup

## Tech Stack
- FastAPI + async SQLAlchemy
- PostgreSQL
- Redis
- Docker + Docker Compose
- Argon2id password hashing

## Run locally

### With Docker
git clone https://github.com/yanis-idk/task-manager-api
cd task-manager
docker-compose up --build

### Without Docker
pip install -r requirements.txt
fastapi dev main.py

## API Endpoints

### Auth
POST /auth/register  - register user
POST /auth/login     - login, returns access + refresh token
POST /auth/refresh   - get new access token
POST /auth/logout    - logout

### Tasks
GET    /tasks        - get all tasks (paginated, cached)
POST   /tasks        - create task
PUT    /tasks/{id}   - update task
DELETE /tasks/{id}   - delete task

## Environment Variables
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost/task_manager
SECRET_KEY=your-secret-key
REDIS_URL=redis://localhost:6379
