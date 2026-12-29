# Pydantic AI Agents

A collection of three Python projects demonstrating structured AI agents, local models, tool calling, retrieval, and API integrations with Pydantic AI.

## Projects

### `clinic-reception-agent`

A clinic receptionist agent backed by Ollama. It searches clinic knowledge files, checks availability, creates and manages Google Calendar appointments, and can be connected to Telegram. ChromaDB stores the local retrieval index.

### `delivery-company`

An operations assistant for a delivery company. It includes a FastAPI shipping API mock with JSON-backed demo data and a Pydantic AI agent/Streamlit interface for shipment operations, reporting, returns, payments, and branch performance.

### `pydantic-ai-first-agent`

A minimal nutrition assistant using Pydantic AI and Groq that turns ingredient lists into structured meal summaries and nutrition guidance.

## Requirements

- Python 3.13+ for the individual agent projects; `delivery-company` currently declares Python 3.14+.
- [uv](https://docs.astral.sh/uv/) is recommended.
- Ollama and configured local models for the clinic and delivery agents.
- API credentials only in local `.env` files. Never commit real credentials.

## Installation

Each project is independently packaged. From its directory:

```powershell
uv sync
Copy-Item .env.example .env
```

Fill placeholders in `.env` locally. The clinic project also requires Google OAuth files in its ignored `credentials/` directory.

## Usage

```powershell
# Nutrition agent
cd pydantic-ai-first-agent
uv run python main.py

# Delivery Streamlit interface
cd ..\delivery-company\delivery-company-agent
uv run streamlit run app.py

# Shipping API mock (in another terminal)
cd ..\shipping-api-mock
uv run uvicorn main:app --reload

# Clinic tests
cd ..\..\clinic-reception-agent
uv run pytest
```

## Security

Secrets, OAuth credentials, tokens, virtual environments, generated ChromaDB data, archives, caches, and logs are excluded by `.gitignore`. The repository contains only `.env.example` placeholders. Rotate any credentials that may previously have been exposed.

## Notes

Existing source code and dependency declarations are preserved. The original ZIP is excluded because it contains a virtual environment and secret-bearing files. Nested Git metadata is kept separately when preparing the monorepo so source files remain available without publishing nested repositories as gitlinks.
