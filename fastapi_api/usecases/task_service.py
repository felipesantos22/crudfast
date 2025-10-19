from fastapi_api.domain.task_entity import Task
from fastapi_api.repositories.task_repository import TaskRepository
from sqlalchemy.orm import Session


class TaskService:
    def __init__(self, db: Session):
        self.repo = TaskRepository(db)

    def create_task(self, title: str, description: str = "") -> Task:
        task = Task(id=0, title=title, description=description)
        return self.repo.create(task)

    def list_tasks(self):
        return self.repo.list()

    def get_task(self, task_id: int):
        return self.repo.get(task_id)

    def update_task(self, task_id: int, title: str, description: str, done: bool):
        task = Task(id=task_id, title=title, description=description, done=done)
        return self.repo.update(task_id, task)

    def delete_task(self, task_id: int):
        return self.repo.delete(task_id)
