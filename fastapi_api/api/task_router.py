from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from fastapi_api.usecases.task_service import TaskService
from fastapi_api.infrastructure.database import SessionLocal
from fastapi_api.domain.task_entity import Task, TaskCreate

router = APIRouter(prefix="/tasks", tags=["tasks"])


# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=Task)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    service = TaskService(db)
    return service.create_task(task.title, task.description)


@router.get("/", response_model=List[Task])
def list_tasks(db: Session = Depends(get_db)):
    service = TaskService(db)
    return service.list_tasks()


@router.get("/{task_id}", response_model=Task)
def get_task(task_id: int, db: Session = Depends(get_db)):
    service = TaskService(db)
    task = service.get_task(task_id)
    if not task:
        raise HTTPException(404, "Task not found")
    return task


@router.put("/{task_id}", response_model=Task)
def update_task(task_id: int, task: TaskCreate, db: Session = Depends(get_db)):
    service = TaskService(db)
    updated = service.update_task(task_id, task.title, task.description, task.done)
    if not updated:
        raise HTTPException(404, "Task not found")
    return updated


@router.delete("/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    service = TaskService(db)
    deleted = service.delete_task(task_id)
    if not deleted:
        raise HTTPException(404, "Task not found")
    return {"ok": True}
