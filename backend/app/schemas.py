from pydantic import BaseModel, EmailStr
from typing import Optional, List, Dict, Any
from uuid import UUID
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    password: str
    background_profile: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str

class UserRead(BaseModel):
    model_config = {"from_attributes": True}
    id: UUID
    email: EmailStr
    background_profile: Optional[str] = None
    created_at: datetime

class IdeaCreate(BaseModel):
    title: str
    description: str
    target_audience: Optional[str] = None

class IdeaRead(BaseModel):
    model_config = {"from_attributes": True}
    id: UUID
    user_id: UUID
    title: str
    description: str
    target_audience: Optional[str] = None
    created_at: datetime

class JobRead(BaseModel):
    model_config = {"from_attributes": True}
    id: UUID
    idea_id: UUID
    status: str
    created_at: datetime
    completed_at: Optional[datetime] = None

class AnalysisResultRead(BaseModel):
    model_config = {"from_attributes": True}
    id: UUID
    job_id: UUID
    module_name: str
    result_data: Dict[str, Any]
    created_at: datetime

class FullIdeaReport(BaseModel):
    model_config = {"from_attributes": True}
    idea: IdeaRead
    jobs: List[JobRead]
    results: List[AnalysisResultRead]
