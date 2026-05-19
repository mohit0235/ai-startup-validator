from datetime import datetime, timezone
from typing import Optional
from uuid import UUID, uuid4
from sqlmodel import Field, SQLModel, Column
from sqlalchemy import JSON

class User(SQLModel, table=True):
    __tablename__ = "users"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    background_profile: Optional[str] = Field(default=None)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Idea(SQLModel, table=True):
    __tablename__ = "ideas"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    user_id: UUID = Field(foreign_key="users.id")
    title: str
    description: str
    target_audience: Optional[str] = Field(default=None)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class AnalysisJob(SQLModel, table=True):
    __tablename__ = "analysis_jobs"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    idea_id: UUID = Field(foreign_key="ideas.id")
    status: str = Field(default="PENDING") # PENDING, RUNNING, COMPLETED, FAILED
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    completed_at: Optional[datetime] = Field(default=None)

class AnalysisResult(SQLModel, table=True):
    __tablename__ = "analysis_results"
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    job_id: UUID = Field(foreign_key="analysis_jobs.id")
    module_name: str
    # Use SQLAlchemy JSON for flexible AI output storage (works with sqlite and pg)
    result_data: dict = Field(default={}, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
