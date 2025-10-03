### Setup Guide

Prerequisites
- Python 3.11+
- Node 18+
- PostgreSQL (local or cloud)

Environment
1) Create `.env` in `backend/app/` with:
```
SECRET_KEY=your-secret-key
DATABASE_URL=postgresql+asyncpg://user:pass@localhost:5432/dbname
REDIS_URL=redis://localhost:6379/0
```

Backend
1) Create and activate venv, install deps:
```
cd backend/app
pip install -r requirements.txt
```
2) Run Alembic migrations:
```
cd ../../
alembic upgrade head
```
3) Start API:
```
cd backend/app
uvicorn app.main:app --reload
```

Frontend
1) Set `VITE_API_BASE_URL` in `frontend/.env.local`:
```
VITE_API_BASE_URL=http://localhost:8000
```
2) Install and run:
```
cd frontend
npm install
npm run dev
```

Docker
- Backend image:
```
cd backend/app
docker build -t ai-medical-assistant-backend .
docker run --env-file .env -p 8000:8000 ai-medical-assistant-backend
```
- Frontend image (optional using deployments/Dockerfile.frontend)

Smoke Test
- Use credentials from your seeded DB or create account via `/auth/signup`
- Call protected routes with the `Authorization: Bearer <token>` header

