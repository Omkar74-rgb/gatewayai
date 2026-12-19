# GatewayAI

A production-style LLM gateway providing an OpenAI-compatible API to route requests to multiple upstream LLM providers.

## Goals
- Provider routing with automatic fallback
- Semantic caching
- Per-API-key rate limiting
- Token/cost tracking
- Observability (Prometheus/Grafana)

## Structure
- `backend/`: FastAPI Python application
- `frontend/`: React/Vite dashboard
- `deploy/`: Docker Compose, K8s configs

## Development
- Use `.venv`
- Run server: `uvicorn app.main:app --reload --port 8000` (from `backend/` directory)
- Run tests: `pytest` (from `backend/` directory)
- Follow modular design: `api/`, `core/`, `providers/`, `cache/`, `db/`

## Rules
- Clean, typed, modular code
- .env for configuration, no hardcoded keys
- One phase at a time
- End commit messages with: Co-Authored-By: Claude Code <noreply@anthropic.com>
- End PR descriptions with: 🤖 Generated with [Claude Code](https://claude.com/claude-code)
