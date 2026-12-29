
# Shipping API Mock

FastAPI service using JSON files in `data/` to simulate shipment, branch, payment, and return operations for the delivery-company agent.

```powershell
uv sync
uv run uvicorn main:app --reload
```

The service uses the demo `X-API-Key` value defined in source for local development only. For production, move it to environment configuration and rotate it.
