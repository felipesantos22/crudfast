from pydantic import BaseModel


class TaskCreate(BaseModel):
    title: str
    description: str = ""
    done: bool = False


class Task(BaseModel):
    id: int
    title: str
    description: str = ""
    done: bool = False
