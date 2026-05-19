from uuid import UUID
from datetime import datetime, timezone
from sqlmodel import Session
from ..db import engine
from ..models import AnalysisJob, AnalysisResult, Idea
from ..ai_engine.workflows import (
    run_failure_simulator, 
    run_contradiction_engine,
    run_complexity_estimator,
    run_revenue_stress_tester,
    run_architecture_generator
)

def run_analysis_pipeline(job_id: UUID):
    try:
        with Session(engine) as session:
            job = session.get(AnalysisJob, job_id)
            if not job:
                return
            
            job.status = "RUNNING"
            session.add(job)
            session.commit()
            
            idea = session.get(Idea, job.idea_id)
            if not idea:
                job.status = "FAILED"
                session.add(job)
                session.commit()
                return
            
            # Feature 1: Failure Simulator
            failure_res = run_failure_simulator(idea.description)
            res1 = AnalysisResult(job_id=job.id, module_name="failure_simulator", result_data=failure_res)
            session.add(res1)
            
            # Feature 2: Contradiction Engine
            contradiction_res = run_contradiction_engine(idea.description)
            res2 = AnalysisResult(job_id=job.id, module_name="contradiction_engine", result_data=contradiction_res)
            session.add(res2)
            
            # Feature 3: Complexity Estimator
            complexity_res = run_complexity_estimator(idea.description)
            res3 = AnalysisResult(job_id=job.id, module_name="complexity_estimator", result_data=complexity_res)
            session.add(res3)
            
            # Feature 4: Revenue Stress Tester (Hybrid)
            revenue_res = run_revenue_stress_tester(idea.description)
            res4 = AnalysisResult(job_id=job.id, module_name="revenue_stress_tester", result_data=revenue_res)
            session.add(res4)
            
            # Feature 5: Architecture Generator
            arch_res = run_architecture_generator(idea.description)
            res5 = AnalysisResult(job_id=job.id, module_name="architecture_generator", result_data=arch_res)
            session.add(res5)
            
            # Finalize
            job.status = "COMPLETED"
            job.completed_at = datetime.now(timezone.utc)
            session.add(job)
            session.commit()
    except Exception as e:
        with Session(engine) as session:
            job = session.get(AnalysisJob, job_id)
            if job:
                job.status = "FAILED"
                session.add(job)
                session.commit()
        print(f"Job failed: {e}")
