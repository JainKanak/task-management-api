
from fastapi import FastAPI

from app.database import engine, Base
from app import models
from app.routers import tasks


app = FastAPI(
    title="Task Management API",
    description="A REST API to manage personal tasks",
    version="1.0.0"
)

# Create database tables
Base.metadata.create_all(bind=engine)

# Register task routes
app.include_router(tasks.router)


@app.get("/")
def home():
    return {"message": "Welcome to Task Management API"}


@app.get("/health")
def health_check():
    return {"status": "Running"}
