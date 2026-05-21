# 🧠 Validator.ai — AI Startup Intelligence Platform

> **A production-grade SaaS that stress-tests your startup idea before you waste a single line of code.**
> Powered by Gemini 2.5 Flash · Built with FastAPI + Next.js 15 · Backed by Neon PostgreSQL

---

## ✨ What It Does

Validator.ai is an AI-native founder tool that takes your startup idea and runs it through **5 parallel intelligence engines** — each modeled on how real Y-Combinator partners, VCs, and CTOs evaluate a business:

| Engine | What It Does |
|---|---|
| 🔴 **Failure Simulator** | Predicts the exact scenarios that will kill your startup, with triggers and mitigations |
| 💚 **Unit Economics** | Estimates CAC, LTV, and Churn — calculates if your business model is mathematically viable |
| 🔵 **MVP Architecture** | Recommends the exact, production-ready tech stack to build your product |
| 🟣 **Market Contradictions** | Maps the hidden stakeholder conflicts that silently kill B2B products |
| 🟠 **Execution Complexity** | Scores each engineering epic 1–10 and identifies your biggest technical bottleneck |

---

## 🖥️ Architecture

```mermaid
graph TD
    User["👤 Founder (Browser)"]
    Frontend["⚡ Next.js 15 Frontend\n(Vercel)"]
    Backend["🐍 FastAPI Backend\n(Render)"]
    DB["🗄️ Neon PostgreSQL\n(Cloud)"]
    Gemini["🤖 Gemini 2.5 Flash\n(Google AI)"]
    DuckDuckGo["🔍 DuckDuckGo Search\n(Live Web Data)"]
    Auth["🔐 JWT Auth\n(bcrypt + PyJWT)"]

    User --> Frontend
    Frontend -->|"REST API + JWT"| Backend
    Backend --> Auth
    Backend --> DB
    Backend -->|"Structured Prompts"| Gemini
    Backend -->|"Market Research"| DuckDuckGo
    Gemini -->|"JSON Results"| Backend
    DuckDuckGo -->|"Competitor Context"| Backend
    Backend -->|"5 AI Reports"| Frontend
```

---

## 🚀 Tech Stack

### Backend
| Layer | Technology |
|---|---|
| Framework | FastAPI (Python 3.12) |
| ORM | SQLModel + SQLAlchemy |
| Auth | PyJWT + bcrypt |
| AI Engine | Google Gemini 2.5 Flash (`google-genai`) |
| Web Search | DuckDuckGo Search (`ddgs`) |
| Database | Neon PostgreSQL (via psycopg2) |
| Async Jobs | FastAPI BackgroundTasks |

### Frontend
| Layer | Technology |
|---|---|
| Framework | Next.js 15 (App Router) |
| Language | TypeScript |
| Styling | TailwindCSS |
| Animations | Framer Motion |
| State | Zustand |
| Icons | Lucide React |

---

## 📁 Project Structure

```
AI-Startup-Validator/
├── backend/
│   ├── app/
│   │   ├── ai_engine/
│   │   │   ├── workflows.py      # 5 Gemini AI modules
│   │   │   └── structured.py     # Pydantic output schemas
│   │   ├── routes/
│   │   │   ├── auth.py           # Register / Login endpoints
│   │   │   └── ideas.py          # Ideas + Analysis endpoints
│   │   ├── workers/
│   │   │   └── tasks.py          # Background analysis pipeline
│   │   ├── models.py             # SQLModel DB models
│   │   ├── schemas.py            # Pydantic API schemas
│   │   ├── dependencies.py       # JWT auth dependency injection
│   │   ├── security.py           # bcrypt + JWT utilities
│   │   ├── db.py                 # DB engine + session
│   │   ├── config.py             # Environment settings
│   │   └── main.py               # FastAPI app entry point
│   ├── .env                      # Environment variables (gitignored)
│   ├── requirements.txt
│   └── run.bat                   # Windows dev server launcher
│
└── frontend/
    ├── app/
    │   ├── page.tsx              # Landing page
    │   ├── dashboard/page.tsx    # Saved simulations (NotebookLM-style)
    │   ├── workspace/page.tsx    # New idea submission
    │   └── workspace/[id]/page.tsx  # AI analysis results
    ├── components/
    │   ├── ui/                   # Button, Card, Input components
    │   └── layout/navbar.tsx     # Navigation
    ├── lib/
    │   ├── api.ts                # Centralized API client (JWT auto-attach)
    │   └── store.ts              # Zustand auth state
    └── next.config.ts
```

---

## ⚡ Getting Started (Local Dev)

### Prerequisites
- Python 3.11+
- Node.js 18+
- A free [Gemini API key](https://aistudio.google.com/app/apikey)
- A free [Neon PostgreSQL](https://neon.tech) database

### 1. Clone & Setup Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate       # Windows
pip install -r requirements.txt
```

Create a `.env` file:
```env
DATABASE_URL=postgresql://user:pass@host/neondb?sslmode=require
GEMINI_API_KEY=your_gemini_api_key_here
OPENAI_API_KEY=your-api-key
```

Run the backend:
```bash
# Windows
run.bat

# Mac/Linux
uvicorn app.main:app --reload --port 8000
```

### 2. Setup Frontend

```bash
cd frontend
npm install
npm run dev
```

Open **[http://localhost:3000](http://localhost:3000)**

---

## 🐳 Running with Docker (Quick Start)

The project includes a multi-container Docker setup that sets up a local PostgreSQL database, runs the FastAPI backend, and serves the Next.js frontend, all configured to talk to each other out-of-the-box.

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.

### 1. Setup Root Environment Variables
Create a `.env` file in the **root** of the project (same directory as `docker-compose.yml`):
```env
GEMINI_API_KEY=your_gemini_api_key_here
OPENAI_API_KEY=your_openai_api_key_here
```

### 2. Start the Stack
Run the following command in the project root:
```bash
docker compose up --build
```

This will:
1. Spin up a **PostgreSQL 16** database container (`postgres`).
2. Build the **FastAPI** backend, automatically configure it to connect to the database container, and expose it on port `8000`.
3. Build the **Next.js** frontend, bake in the API URL, and expose it on port `3000`.

Open **[http://localhost:3000](http://localhost:3000)** to view the app.
Interactive backend docs will be available at **[http://localhost:8000/docs](http://localhost:8000/docs)**.

---

## 🔌 API Reference

| Method | Endpoint | Auth | Description |
|---|---|---|---|
| `POST` | `/api/v1/auth/register` | ❌ | Create account |
| `POST` | `/api/v1/auth/login` | ❌ | Login → returns JWT |
| `GET` | `/api/v1/ideas/` | ✅ | List all saved simulations |
| `POST` | `/api/v1/ideas/` | ✅ | Create a new idea |
| `GET` | `/api/v1/ideas/{id}` | ✅ | Get full idea report |
| `POST` | `/api/v1/ideas/{id}/analyze` | ✅ | Trigger AI analysis |
| `GET` | `/api/v1/ideas/jobs/{job_id}` | ✅ | Poll job status |

Interactive API docs available at: `http://localhost:8000/docs`

---

## 🤖 How the AI Engine Works

```
User Idea
    │
    ▼
fetch_market_context()          ← DuckDuckGo scrapes live competitor data
    │
    ▼
5 Parallel AI Modules (Gemini 2.5 Flash)
    ├── run_failure_simulator()       → 3 specific failure scenarios
    ├── run_contradiction_engine()    → Stakeholder conflict mapping
    ├── run_complexity_estimator()    → Engineering epics + bottlenecks
    ├── run_revenue_stress_tester()   → CAC / LTV / Churn math
    └── run_architecture_generator()  → Full tech stack recommendation
    │
    ▼
Results stored in Neon PostgreSQL
    │
    ▼
Frontend polls until COMPLETED
    │
    ▼
5 Premium UI Cards rendered with Framer Motion
```

---

## 🔐 Security

- Passwords hashed with **bcrypt** (via native `bcrypt` library)
- All protected routes require a signed **JWT Bearer token**
- JWT secret configurable via environment variable
- CORS restricted to frontend origin only

---

## 🌐 Deployment

### Backend → Render
1. Connect your GitHub repo to [Render](https://render.com)
2. Set **Build Command:** `pip install -r requirements.txt`
3. Set **Start Command:** `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
4. Add all `.env` variables in Render's Environment settings

### Frontend → Vercel
1. Import the `frontend/` folder to [Vercel](https://vercel.com)
2. Set **Root Directory:** `frontend`
3. Add env variable: `NEXT_PUBLIC_API_URL=https://your-render-url.onrender.com`

---

## 📊 Resume Bullet Points

```
• Built a full-stack AI SaaS (FastAPI + Next.js 15) that generates VC-grade startup
  intelligence reports using Gemini 2.5 Flash with structured JSON outputs

• Implemented JWT authentication from scratch (bcrypt + PyJWT) with dependency injection
  and protected route middleware across 7 REST API endpoints

• Designed 5 modular AI orchestration pipelines with real-time DuckDuckGo web search
  integration for live competitor and market context enrichment

• Architected async background task system with job polling pattern, storing results
  in Neon PostgreSQL (cloud) with SQLModel ORM and UUID-based relational schema

• Delivered premium "CRED × Linear"-inspired UI with Framer Motion animations,
  Zustand state management, and NotebookLM-style saved simulation dashboard
```

---

## 👤 Author

**Mohit** — Full Stack AI Engineer
