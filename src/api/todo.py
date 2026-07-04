from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from datetime import datetime, timezone
from src.schemas.todo import Todo as TodoResponse, TodoRequest
from src.schemas.error import ErrorResponse
from src.models.todo import Todo
from sqlalchemy.orm import Session
from src.db.session import get_db

router = APIRouter()

@router.get("/todos", response_model=list[TodoResponse])
def fetch_todos(db: Session = Depends(get_db)):
    todos = db.query(Todo).all()
    return todos

@router.get("/todos/due", response_model=list[TodoResponse])
def fetch_due_todos(db: Session = Depends(get_db)):
    now = datetime.now(timezone.utc)

    todos = (
        db.query(Todo)
        .filter(
            Todo.completed == False,
            Todo.dueDate <= now
        )
        .all()
    )

    return todos

@router.post("/todos", response_model=TodoResponse)
def create_todo(todo: TodoRequest, db: Session = Depends(get_db)):
    db_todo = Todo(**todo.model_dump())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo

@router.delete("/todos/{todo_id}", response_model=TodoResponse | ErrorResponse)
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if todo:
        db.delete(todo)
        db.commit()
        return todo
    error = ErrorResponse(status=404, error="Todo Not Found")
    return JSONResponse(status_code=404, content=error.model_dump())

@router.put("/todos/{todo_id}", response_model=TodoResponse | ErrorResponse)
def update_todo(todo_id: int, todo: TodoRequest, db: Session = Depends(get_db)):
    existing_todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if existing_todo:
        existing_todo.title = todo.title
        existing_todo.description = todo.description
        existing_todo.completed = todo.completed
        existing_todo.dueDate = todo.dueDate
        db.commit()
        db.refresh(existing_todo)
        return existing_todo
    error = ErrorResponse(status=404, error="Todo Not Found")
    return JSONResponse(status_code=404, content=error.model_dump())
