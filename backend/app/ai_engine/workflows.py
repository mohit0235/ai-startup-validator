import os
import json
from google import genai
from ddgs import DDGS
from .structured import (
    FailureSimulatorOutput,
    ContradictionEngineOutput,
    ExecutionComplexityOutput,
    RevenueAssumptions,
    MVPArchitectureOutput
)

def get_gemini_client():
    api_key = os.getenv("GEMINI_API_KEY", "")
    return genai.Client(api_key=api_key)

def is_mock_mode():
    key = os.getenv("GEMINI_API_KEY", "")
    return key in ["", "your-gemini-api-key", "your_gemini_api_key_here"]

def ask_gemini(prompt: str) -> str:
    """Call Gemini 2.5 Flash and return raw text response."""
    client = get_gemini_client()
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text

def extract_json(text: str) -> dict:
    """Robustly extract JSON from Gemini's markdown-wrapped response."""
    # Strip ```json ... ``` wrappers if present
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        text = "\n".join(lines[1:-1])
    return json.loads(text)

def fetch_market_context(idea_description: str) -> str:
    if is_mock_mode():
        return "\n\nReal-Time Web Search Context:\n- TechCrunch: MegaCorp just raised $50M to build this exact feature.\n- Reddit: Users complain that existing solutions are too expensive but refuse to switch."
    try:
        query = f"competitors or market challenges for {idea_description[:60]}"
        results = DDGS().text(query, max_results=3)
        context = "\n".join([f"- {r['title']}: {r['body']}" for r in results])
        return f"\n\nReal-Time Web Search Context (live internet data):\n{context}"
    except Exception:
        return ""

def run_failure_simulator(idea_description: str) -> dict:
    if is_mock_mode():
        return {
            "scenarios": [
                {
                    "scenario": "CAC Spiral — Customer Acquisition Cost outpaces Lifetime Value as you scale paid channels.",
                    "trigger": "After burning through the first $50K on Meta/Google ads and exhausting the early-adopter audience who converted cheaply.",
                    "mitigation": "Before spending on paid ads, build a content moat (SEO blog, YouTube). Create a referral loop — existing users should bring in 30%+ of new signups for free, keeping blended CAC sustainable."
                },
                {
                    "scenario": "Incumbent Bundling — A large player (Salesforce, Microsoft, Google) clones your core feature and offers it for free as part of their existing suite.",
                    "trigger": "Once you cross $1M ARR, you become a visible threat worth squashing. Incumbents can ship a 70% clone in a quarter.",
                    "mitigation": "Do not compete on features. Compete on depth of workflow integration and speed of iteration. Build in switching costs through data lock-in and deeply embedded API integrations that are painful to migrate away from."
                },
                {
                    "scenario": "Founder-Market Misfit — You build what you think users want, not what they actually pay for, leading to a pivot death spiral.",
                    "trigger": "At the 6-month mark, when free trial users churn at 70%+ and your NPS score is below 20.",
                    "mitigation": "Mandate 5 live customer interviews per week. Kill any feature with less than 30% active usage. Ship a paid beta at $99/month within 90 days to validate true willingness to pay before building further."
                }
            ]
        }

    market_context = fetch_market_context(idea_description)
    prompt = f"""You are an elite, deeply cynical Y-Combinator partner and startup failure simulator.
Think step-by-step. Break down exactly how this business model will collapse under scale, competition, or bad unit economics.
Provide 3 highly specific failure scenarios with non-obvious triggers and actionable mitigations.

Startup idea: {idea_description}
{market_context}

Respond ONLY with valid JSON in this exact format (no markdown, no explanation):
{{
  "scenarios": [
    {{
      "scenario": "Name and short description of failure mode",
      "trigger": "The exact moment/event that causes this failure",
      "mitigation": "Specific, actionable strategy to prevent this"
    }}
  ]
}}"""
    try:
        raw = ask_gemini(prompt)
        data = extract_json(raw)
        return FailureSimulatorOutput(**data).model_dump()
    except Exception as e:
        return {"scenarios": [{"scenario": f"AI Error: {str(e)}", "trigger": "N/A", "mitigation": "Retry the analysis."}]}


def run_contradiction_engine(idea_description: str) -> dict:
    if is_mock_mode():
        return {
            "stakeholders": ["Enterprise Buyers (VP of Sales / CTO)", "End Users (Individual Contributors)", "IT/Security Gatekeepers"],
            "incentives": [
                "Buyers want ROI proof, compliance, and cost reduction — not a better UX.",
                "End users want tools that make their job easier, not tools that get them tracked.",
                "IT gatekeepers want zero security risk, zero vendor lock-in, and a 12-month procurement process."
            ],
            "contradictions": [
                "The buyer signs the cheque, but the end user decides if the tool gets adopted. If employees hate the UX, adoption dies silently and the buyer churns without telling you why.",
                "The faster you move (startup agility), the more you violate IT's need for stability and audit trails. Enterprises will demand SOC2 compliance before they even do a demo.",
                "You need user data to improve the product, but your biggest enterprise customers will contractually prohibit you from using their data to train models."
            ]
        }

    market_context = fetch_market_context(idea_description)
    prompt = f"""You are a behavioral economist and startup strategist.
Analyze the 'Market Contradictions' in this startup idea — the hidden friction points where different stakeholders have fundamentally conflicting, mutually exclusive incentives.

Startup idea: {idea_description}
{market_context}

Respond ONLY with valid JSON in this exact format (no markdown, no explanation):
{{
  "stakeholders": ["Stakeholder 1", "Stakeholder 2", "Stakeholder 3"],
  "incentives": ["What Stakeholder 1 truly wants", "What Stakeholder 2 truly wants", "What Stakeholder 3 truly wants"],
  "contradictions": [
    "Specific contradiction that will fracture this business model",
    "Another deep contradiction"
  ]
}}"""
    try:
        raw = ask_gemini(prompt)
        data = extract_json(raw)
        return ContradictionEngineOutput(**data).model_dump()
    except Exception as e:
        return {"stakeholders": [], "incentives": [], "contradictions": [f"AI Error: {str(e)}"]}


def run_complexity_estimator(idea_description: str) -> dict:
    if is_mock_mode():
        return {
            "epics": [
                {"name": "Multi-Tenant Auth & RBAC", "description": "Secure login with org-level role permissions. Required before any enterprise sale.", "complexity_score": 8},
                {"name": "Core AI Inference Pipeline", "description": "The main LLM integration — prompt engineering, streaming, error handling, and retry logic.", "complexity_score": 9},
                {"name": "Billing & Subscription Engine", "description": "Stripe integration with usage-based metering, trial management, and dunning emails.", "complexity_score": 6},
                {"name": "Analytics & Reporting Dashboard", "description": "The feature that enterprise buyers judge ROI from. Always underestimated in scope.", "complexity_score": 7},
                {"name": "Integrations & Webhooks", "description": "Connecting to Slack, Zapier, or existing customer tools. Required for enterprise stickiness.", "complexity_score": 8}
            ],
            "total_score": 38,
            "technical_bottleneck": "Core AI Inference Pipeline"
        }

    prompt = f"""You are a Staff Software Engineer and CTO.
Break down this startup idea into 4-5 major engineering 'Epics' (core features).
Assign a complexity score (1-10) to each, where 10 is hardest.
Identify the single biggest technical bottleneck that will delay the MVP.

Startup idea: {idea_description}

Respond ONLY with valid JSON in this exact format (no markdown, no explanation):
{{
  "epics": [
    {{
      "name": "Epic name",
      "description": "What this requires to build and why it matters",
      "complexity_score": 7
    }}
  ],
  "total_score": 35,
  "technical_bottleneck": "Name of the hardest epic"
}}"""
    try:
        raw = ask_gemini(prompt)
        data = extract_json(raw)
        return ExecutionComplexityOutput(**data).model_dump()
    except Exception as e:
        return {"epics": [], "total_score": 0, "technical_bottleneck": f"AI Error: {str(e)}"}


def run_revenue_stress_tester(idea_description: str) -> dict:
    if is_mock_mode():
        assumptions = RevenueAssumptions(
            estimated_cac_usd=180.0,
            estimated_ltv_usd=1260.0,
            monthly_churn_rate_percentage=3.2
        )
    else:
        prompt = f"""You are a ruthless venture capital financial analyst.
Estimate incredibly realistic unit economics for this software startup.
Do NOT use overly optimistic numbers. Consider the target audience, distribution channels, and competitive landscape.

Startup idea: {idea_description}

Respond ONLY with valid JSON in this exact format (no markdown, no explanation):
{{
  "estimated_cac_usd": 150.0,
  "estimated_ltv_usd": 900.0,
  "monthly_churn_rate_percentage": 4.5
}}"""
        try:
            raw = ask_gemini(prompt)
            data = extract_json(raw)
            assumptions = RevenueAssumptions(**data)
        except Exception:
            assumptions = RevenueAssumptions(estimated_cac_usd=150.0, estimated_ltv_usd=600.0, monthly_churn_rate_percentage=5.0)

    cac = assumptions.estimated_cac_usd
    ltv = assumptions.estimated_ltv_usd
    churn = assumptions.monthly_churn_rate_percentage

    ratio = round(ltv / cac, 2) if cac > 0 else 0
    if churn > 10:
        survivability = "Critical Risk (High Churn)"
    elif ratio >= 3:
        survivability = "Healthy"
    else:
        survivability = "High Risk"

    return {
        "ai_assumptions": assumptions.model_dump(),
        "math_analysis": {
            "ltv_to_cac_ratio": ratio,
            "survivability_score": survivability
        }
    }


def run_architecture_generator(idea_description: str) -> dict:
    if is_mock_mode():
        return {
            "frontend_stack": "Next.js 15 (App Router) + TailwindCSS + Framer Motion",
            "backend_stack": "FastAPI + Python 3.12 + SQLAlchemy + Pydantic v2",
            "database": "PostgreSQL on Neon (Serverless) + Redis Cloud (Caching & Queues)",
            "infrastructure": "Vercel (Frontend) + Render (Backend API) + AWS S3 (File Storage)",
            "mermaid_diagram": "graph TD;\nBrowser-->Vercel;\nVercel-->FastAPI;\nFastAPI-->PostgreSQL;\nFastAPI-->Redis;\nFastAPI-->OpenAI;"
        }

    prompt = f"""You are an elite Cloud Architect and CTO.
Recommend a production-ready, scalable MVP tech stack for this startup idea.
Be highly specific (e.g., 'PostgreSQL on Neon' not just 'SQL database').

Startup idea: {idea_description}

Respond ONLY with valid JSON in this exact format (no markdown, no explanation):
{{
  "frontend_stack": "Framework + UI library + State management",
  "backend_stack": "Language + Framework + ORM",
  "database": "Primary DB + Caching layer",
  "infrastructure": "Frontend host + Backend host + Storage",
  "mermaid_diagram": "graph TD;\\nBrowser-->Frontend;\\nFrontend-->Backend;\\nBackend-->Database;"
}}"""
    try:
        raw = ask_gemini(prompt)
        data = extract_json(raw)
        return MVPArchitectureOutput(**data).model_dump()
    except Exception as e:
        return {
            "frontend_stack": "Next.js + TailwindCSS",
            "backend_stack": "FastAPI + Python",
            "database": "PostgreSQL + Redis",
            "infrastructure": "Vercel + Render",
            "mermaid_diagram": f"graph TD; Error-->{str(e)[:30]}"
        }
