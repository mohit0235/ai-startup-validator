from pydantic import BaseModel, Field
from typing import List

class FailureScenario(BaseModel):
    scenario: str = Field(description="The specific failure scenario.")
    trigger: str = Field(description="The event that triggered the failure.")
    mitigation: str = Field(description="How the founder could have mitigated it.")

class FailureSimulatorOutput(BaseModel):
    scenarios: List[FailureScenario]

class ContradictionEngineOutput(BaseModel):
    stakeholders: List[str] = Field(description="Key stakeholders in the business model.")
    incentives: List[str] = Field(description="Core incentives of those stakeholders.")
    contradictions: List[str] = Field(description="Logical contradictions between stakeholders and incentives.")

class Epic(BaseModel):
    name: str = Field(description="Name of the epic")
    description: str = Field(description="Description of the epic")
    complexity_score: int = Field(description="1 to 10 scale of difficulty")

class ExecutionComplexityOutput(BaseModel):
    epics: List[Epic]
    total_score: int
    technical_bottleneck: str = Field(description="The hardest technical challenge")

class RevenueAssumptions(BaseModel):
    estimated_cac_usd: float = Field(description="Estimated Customer Acquisition Cost in USD")
    estimated_ltv_usd: float = Field(description="Estimated Lifetime Value of a customer in USD")
    monthly_churn_rate_percentage: float = Field(description="Estimated monthly churn rate as a percentage (0-100)")

class MVPArchitectureOutput(BaseModel):
    frontend_stack: str = Field(description="Recommended frontend tech stack")
    backend_stack: str = Field(description="Recommended backend tech stack")
    database: str = Field(description="Recommended database")
    infrastructure: str = Field(description="Recommended infrastructure (e.g. Render, AWS)")
    mermaid_diagram: str = Field(description="A valid mermaid.js component diagram without markdown fences.")
