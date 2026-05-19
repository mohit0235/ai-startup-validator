from fastapi import APIRouter, HTTPException, BackgroundTasks
from sqlmodel import select
from uuid import UUID
from ..models import Idea, User, AnalysisJob, AnalysisResult
from ..schemas import IdeaCreate, IdeaRead, JobRead, FullIdeaReport
from ..dependencies import SessionDep, CurrentUser
from ..workers.tasks import run_analysis_pipeline

router = APIRouter(prefix="/ideas", tags=["ideas"])

@router.post("/", response_model=IdeaRead)
def create_idea(idea_in: IdeaCreate, current_user: CurrentUser, session: SessionDep):
    idea = Idea(user_id=current_user.id, **idea_in.model_dump())
    session.add(idea)
    session.commit()
    session.refresh(idea)
    return idea

@router.get("/", response_model=list[IdeaRead])
def list_ideas(current_user: CurrentUser, session: SessionDep):
    ideas = session.exec(select(Idea).where(Idea.user_id == current_user.id).order_by(Idea.created_at.desc())).all()
    return ideas

@router.get("/{idea_id}", response_model=FullIdeaReport)
def get_idea(idea_id: UUID, current_user: CurrentUser, session: SessionDep):
    idea = session.get(Idea, idea_id)
    if not idea or idea.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Idea not found")
    
    jobs = session.exec(select(AnalysisJob).where(AnalysisJob.idea_id == idea_id)).all()
    results = session.exec(select(AnalysisResult).join(AnalysisJob).where(AnalysisJob.idea_id == idea_id)).all()
    
    return FullIdeaReport(idea=idea, jobs=jobs, results=results)

@router.post("/{idea_id}/analyze", response_model=JobRead)
def analyze_idea(idea_id: UUID, background_tasks: BackgroundTasks, current_user: CurrentUser, session: SessionDep):
    idea = session.get(Idea, idea_id)
    if not idea or idea.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Idea not found")
        
    job = AnalysisJob(idea_id=idea_id, status="PENDING")
    session.add(job)
    session.commit()
    session.refresh(job)
    
    # Trigger background task
    background_tasks.add_task(run_analysis_pipeline, job.id)
    
    return job

@router.get("/jobs/{job_id}", response_model=JobRead)
def get_job_status(job_id: UUID, current_user: CurrentUser, session: SessionDep):
    job = session.get(AnalysisJob, job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
        
    idea = session.get(Idea, job.idea_id)
    if not idea or idea.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Job not found")
        
    return job
