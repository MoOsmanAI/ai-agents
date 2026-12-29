
# Delivery Company

Monorepo component containing the shipping API mock and the Pydantic AI operations assistant.

- `shipping-api-mock`: FastAPI service backed by local JSON demo data.
- `delivery-company-agent`: Pydantic AI tools and Streamlit operations interface.

Start the API first with `uv run uvicorn main:app --reload` from `shipping-api-mock`, then run `uv run streamlit run app.py` from `delivery-company-agent`.
