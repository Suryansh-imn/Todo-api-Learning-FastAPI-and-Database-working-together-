# from fastapi import FastAPI
#from database import engine, Base
# import models
# from fastapi import Depends
# from sqlalchemy.orm import Session
# from database import get_db

from fastapi import FastAPI, Depends, status, HTTPException
from sqlalchemy.orm import Session

import models
import schemas

from database import engine, get_db, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="To-Do List API",
    description="An API for managing tasks",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to To-Do List API"
    }

@app.get("/about")
def about():
    return {
        "project": "To-Do List API",
        "developer": "Your Name",
        "purpose": "Task Management"
    }

@app.get("/test-db")
def test_database(db: Session = Depends(get_db)):

    return {
        "message": "Database session received successfully"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):

    new_task = models.Task(**task.model_dump())

    db.add(new_task)

    db.commit()

    db.refresh(new_task)

    return new_task

@app.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):

    tasks = db.query(models.Task).all()

    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int, db: Session = Depends(get_db)):

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task

@app.get("/tasks/prioroty/{priority}")
def get_tasks_by_priority(
    priority: str,
    db: Session = Depends(get_db)
):
    tasks=db.query(models.Task).filter(
        models.Task.priority== priority
    ).all()

    return tasks

@app.get("/tasks/category/{category}")
def get_tasks_by_category(
    category: str,
    db: Session = Depends(get_db)
):
    tasks=db.query(models.Task).filter(
        models.Task.category== category
    ).all()

    return tasks