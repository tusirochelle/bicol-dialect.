# API Documentation

FastAPI backend: `phase3_app/backend/main.py`  
Frontend: `phase3_app/frontend/`

- Translation endpoint: `POST /api/v1/translate`
- Health endpoint: `/api/health`
- Swagger UI: `/docs` when the backend is running

Before running, install dependencies, train/save both LoRA adapters, and update the adapter paths in the backend. Start Uvicorn from the backend directory using `main:app`.

The backend initializes a local SQLite feedback database. Do not commit feedback containing personal or sensitive information.
