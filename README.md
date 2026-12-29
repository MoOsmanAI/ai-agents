# Pydantic AI Agents

Three Python projects exploring what you can build with Pydantic AI, from a clinic receptionist to delivery operations and a nutrition assistant.

## Projects

### [Clinic reception agent](clinic-reception-agent/)

An Ollama-powered receptionist that searches clinic information, checks availability and manages Google Calendar appointments. It uses ChromaDB for retrieval and can also connect to Telegram.

### [Delivery company](delivery-company/)

A delivery operations assistant with a Streamlit interface and a FastAPI shipping mock. It covers shipments, reports, returns, payments and branch performance.

### [Nutrition assistant](pydantic-ai-first-agent/)

A small agent that uses Pydantic AI and Groq to turn ingredients into structured meal summaries and nutrition guidance.

## Getting started

The projects are separate, so set up the one you want to run from its own directory. You'll need Python 3.13+ (the delivery-company root declares 3.14+), [uv](https://docs.astral.sh/uv/), and configured local Ollama models for the clinic and delivery agents.

Run `uv sync` in the relevant project directory. Where an `.env.example` exists, copy it to `.env` and fill in the placeholders locally. The clinic project also needs Google OAuth files in its ignored `credentials/` directory.

Clinic-specific knowledge and delivery mock data aren't included in this repository; provide your own local data before using those features.

## Running examples

From the repository root, start the nutrition agent:

```sh
cd pydantic-ai-first-agent
uv sync
uv run python main.py
```

To try delivery, start the API mock first:

```sh
cd delivery-company/shipping-api-mock
uv sync
uv run uvicorn main:app --reload
```

In a second terminal, again from the repository root:

```sh
cd delivery-company/delivery-company-agent
uv sync
uv run streamlit run app.py
```

For clinic setup and tests, see [its README](clinic-reception-agent/README.md). It notes that `pytest` needs to be installed separately.

## A note on security

Keep real credentials, tokens and personal data out of Git. The shipping mock's key is a demo value for local use, not production security. Rotate any credentials that may have been exposed.
