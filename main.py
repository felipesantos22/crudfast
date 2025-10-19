from fastapi import FastAPI
from fastapi_api.infrastructure.database import Base, engine
from fastapi_api.api.task_router import router as task_router

# Create the database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Minimal Clean Architecture")

app.include_router(task_router)

@app.get("/")
def root():
    return {"message": "API running"}
