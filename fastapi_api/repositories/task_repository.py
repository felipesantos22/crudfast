from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import Session
from fastapi_api.infrastructure.database import Base
from fastapi_api.domain.task_entity import Task


class TaskModel(Base):
    __tablename__ = "tasks"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, default="")
    done = Column(Boolean, default=False)


class TaskRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, task: Task) -> Task:
        db_task = TaskModel(title=task.title, description=task.description, done=task.done)
        self.db.add(db_task)
        self.db.commit()
        self.db.refresh(db_task)
        return Task(id=db_task.id, title=db_task.title, description=db_task.description, done=db_task.done)

    def list(self):
        tasks = self.db.query(TaskModel).all()
        return [Task(id=t.id, title=t.title, description=t.description, done=t.done) for t in tasks]

    def get(self, task_id: int):
        t = self.db.query(TaskModel).filter(TaskModel.id == task_id).first()
        if t:
            return Task(id=t.id, title=t.title, description=t.description, done=t.done)
        return None

    def update(self, task_id: int, task: Task):
        db_task = self.db.query(TaskModel).filter(TaskModel.id == task_id).first()
        if not db_task:
            return None
        db_task.title = task.title
        db_task.description = task.description
        db_task.done = task.done
        self.db.commit()
        self.db.refresh(db_task)
        return Task(id=db_task.id, title=db_task.title, description=db_task.description, done=db_task.done)

    def delete(self, task_id: int):
        db_task = self.db.query(TaskModel).filter(TaskModel.id == task_id).first()
        if db_task:
            self.db.delete(db_task)
            self.db.commit()
            return True
        return False
