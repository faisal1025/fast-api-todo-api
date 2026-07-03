
from fastapi import FastAPI
from src.api.todo import router as todo_router
from .config import init_db

init_db()

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

app.include_router(todo_router, prefix="/api")
