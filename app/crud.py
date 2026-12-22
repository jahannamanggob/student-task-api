
from sqlalchemy.orm import Session

from app import models, schemas


# CREATE: Add a new task
def create_task(db: Session, task: schemas.TaskCreate):
    new_task = models.Task(**task.model_dump())

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


# READ: Get all tasks
def get_tasks(db: Session):
    return db.query(models.Task).all()


# READ: Get one task using its ID
def get_task(db: Session, task_id: int):
    return db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()


# UPDATE: Modify an existing task
def update_task(
    db: Session,
    task_id: int,
    task_data: schemas.TaskUpdate
):
    task = get_task(db, task_id)

    if task is None:
        return None

    update_data = task_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    return task


# DELETE: Remove a task
def delete_task(db: Session, task_id: int):
    task = get_task(db, task_id)

    if task is None:
        return None

    db.delete(task)
    db.commit()

    return task
