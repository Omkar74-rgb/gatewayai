# GatewayAI

An OpenAI-compatible LLM gateway with provider routing, semantic caching, and robust monitoring.

## Planned Features
- Multi-provider support with fallback
- Semantic caching
- Per-user rate limiting
- Cost and token usage tracking
- Observability via Prometheus and Grafana

## Architecture
- Backend: Python 3.11, FastAPI
- Database: PostgreSQL, Redis
- Frontend: React, TypeScript, Vite
- Deployment: Docker Compose

## Getting Started

### Backend
1. `cd backend`
2. `python -m venv .venv`
3. `source .venv/bin/activate` (or `.venv\Scripts\activate` on Windows)
4. `pip install -e ".[dev]"`
5. `cp .env.example .env` (update variables as needed)
6. `uvicorn app.main:app --reload --port 8000`

### Running Tests
1. `cd backend`
2. `pytest`
