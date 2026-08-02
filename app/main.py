from fastapi import FastAPI
from app.database import engine, Base
from app.models import User, Project, Task

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="TaskFlow API",
    description="A task management REST API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {"message": "TaskFlow API is running 🚀"}