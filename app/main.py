
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app import models, schemas, crud
from app.database import engine, get_db


# Create database tables
models.Base.metadata.create_all(bind=engine)


# Initialize FastAPI
app = FastAPI(
    title="Student Task Management API",
    description="An API for managing student academic tasks and deadlines.",
    version="1.0.0"
)


# Welcome endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to Student Task Management API",
        "documentation": "/docs"
    }


# CREATE: Add a new task
@app.post(
    "/api/v1/tasks",
    response_model=schemas.TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_task(
    task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):
    return crud.create_task(db, task)


# READ: Get all tasks
@app.get(
    "/api/v1/tasks",
    response_model=list[schemas.TaskResponse]
)
def read_tasks(db: Session = Depends(get_db)):
    return crud.get_tasks(db)


# READ: Get one task
@app.get(
    "/api/v1/tasks/{task_id}",
    response_model=schemas.TaskResponse
)
def read_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    task = crud.get_task(db, task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return task


# UPDATE: Update an existing task
@app.put(
    "/api/v1/tasks/{task_id}",
    response_model=schemas.TaskResponse
)
def update_task(
    task_id: int,
    task_data: schemas.TaskUpdate,
    db: Session = Depends(get_db)
):
    updated_task = crud.update_task(db, task_id, task_data)

    if updated_task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return updated_task


# DELETE: Delete a task
@app.delete("/api/v1/tasks/{task_id}")
def remove_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    deleted_task = crud.delete_task(db, task_id)

    if deleted_task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return {
        "message": "Task deleted successfully",
        "deleted_task_id": task_id
    }
