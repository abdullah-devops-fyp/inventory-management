# inventory-management

Inventory management REST API for Beta Development Team

- **Team:** Beta Development Team
- **Environment:** staging
- **Runtime:** Python (FastAPI)

## Endpoints

- `GET /health` — liveness and readiness health check
- `GET /api/info` — application metadata

## Local development

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest
uvicorn app.main:app --host 0.0.0.0 --port 8001
```
