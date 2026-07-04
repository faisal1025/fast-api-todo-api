
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.todo import router as todo_router
from .config import init_db

init_db()

app = FastAPI()

origins=[
    "http://localhost:8081",  # Expo
    "http://127.0.0.1:8081"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"Hello": "World"}

app.include_router(todo_router, prefix="/api")
