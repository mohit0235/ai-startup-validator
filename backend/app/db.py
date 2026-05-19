from sqlmodel import create_engine, Session, SQLModel
from .config import settings

# Neon DB needs connection pooling options for serverless
engine = create_engine(
    settings.DATABASE_URL, 
    echo=True, # Logs SQL queries (disable in production)
    pool_pre_ping=True, 
    pool_size=5, 
    max_overflow=10
)

def init_db():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session
