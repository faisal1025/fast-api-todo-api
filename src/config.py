from src.db.base import Base
from src.db.session import engine

def init_db():
    Base.metadata.create_all(bind=engine)