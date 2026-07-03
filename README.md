# System Design AI Mentor

A premium AI-powered interactive learning platform that teaches System Design through visual learning, personalized roadmaps, AI tutoring, animations, quizzes, interview preparation, progress tracking, and downloadable reports.

## Architecture

```
StudyAgent/
├── frontend/          # Streamlit UI (landing, dashboard, topics, quiz, interview)
├── backend/           # FastAPI REST API
├── agents/            # 15 specialized AI agents + coordinator
├── models/            # Multi-LLM Model Manager (Gemini, Claude, GPT, Llama, etc.)
├── services/          # Business logic layer
├── database/          # SQLite ORM models + repositories
├── prompts/           # Agent prompt templates
├── animations/        # SVG/CSS interactive concept animations
├── resources/         # Topic content, catalog, curated links
├── reports/           # PDF/DOCX/Markdown report generation
├── emails/            # SMTP email service
├── vectorstore/       # FAISS semantic search
└── config/            # Settings & constants
```

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Add at least one LLM API key (OpenAI, Anthropic, or Google)
```

### 3. Start the app

**Option A — One command (recommended):**

```bash
./start.sh
```

**Option B — Two separate terminals:**

```bash
# Terminal 1 — Backend (runs on port 8000)
python run_backend.py

# Terminal 2 — Frontend (runs on port 8501) — MUST be a separate terminal!
python run_frontend.py
```

> **Important:** Backend and frontend must run in **separate terminals**. The backend blocks the terminal, so if you run both in one terminal, the frontend will never start.

Open http://localhost:8501 in your browser.

## AI Agents

| Agent | Purpose |
|-------|---------|
| Coordinator | Routes requests to specialized agents |
| Roadmap | Creates personalized learning roadmaps |
| Tutor | Explains topics like a mentor |
| Visualization | Creates Mermaid.js diagrams |
| Quiz | Generates adaptive quizzes |
| Interview | Conducts mock interviews |
| Progress | Tracks learning progress |
| Motivation | Celebration messages & badges |
| Resource | Finds official documentation |
| Report | Generates learning reports |
| Email | Sends reports via email |
| Search | Instant concept search |
| Evaluation | Evaluates quiz & interview answers |
| Planner | Plans daily learning schedule |
| Revision | Flashcards, cheat sheets, notes |

## Supported LLM Providers

The Model Manager auto-selects the best available model per task:

- **OpenAI** (GPT-4o, GPT-4o-mini)
- **Anthropic** (Claude 3.5 Sonnet)
- **Google** (Gemini 1.5 Flash)
- **Mistral**
- **Groq** (Llama, Qwen, Granite)
- **Ollama** (local models)

## Features

- Personalized learning roadmaps
- Interactive SVG animations for every concept
- AI tutor with deep explanations
- Mock system design interviews
- Adaptive quizzes (MCQ, scenario, architecture)
- XP, levels, streaks, achievements
- PDF/DOCX/Markdown report export
- Email reports
- Global concept search
- Revision center (flashcards, cheat sheets)
- Glassmorphism premium UI

## API Endpoints

- `GET /health` — Health check
- `POST /api/v1/users` — Create user
- `GET /api/v1/dashboard/{user_id}` — Dashboard data
- `POST /api/v1/roadmap/{user_id}` — Generate roadmap
- `GET /api/v1/topics/{slug}` — Topic content
- `POST /api/v1/agent` — Invoke any AI agent
- `POST /api/v1/quiz/{user_id}` — Generate quiz
- `POST /api/v1/search` — Search concepts
- `POST /api/v1/reports/{user_id}` — Generate report
- `GET /api/v1/models` — List available LLM providers
