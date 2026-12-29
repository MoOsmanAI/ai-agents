
# Clinic Reception Agent

Pydantic AI receptionist using Ollama, ChromaDB retrieval, Google Calendar appointment tools, and optional Telegram handlers.

## Setup

```powershell
uv sync
Copy-Item .env.example .env
```

Place Google OAuth client credentials and the generated token under `credentials/` locally. Start Ollama with the model names configured in `.env`, then run the relevant agent or Telegram entry point.

`pytest` is used by the test files but is not declared in `pyproject.toml`; install it separately for tests with `uv add --dev pytest` in a local development environment.
