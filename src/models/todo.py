from sqlalchemy import Column, Integer, String, Boolean, DateTime
from src.db.base import Base
from datetime import datetime, timezone

class Todo(Base):
    __tablename__ = "todos"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    dueDate = Column(DateTime(timezone=True), nullable=False)
    completed = Column(Boolean, default=False)
    createdAt = Column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))