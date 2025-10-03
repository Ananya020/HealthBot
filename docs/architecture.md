### Architecture Overview

Frontend (Vite + React)
- Routing with `react-router-dom`: `login`, `signup`, `dashboard`, `reports`, `chatbot`, `reminders`, `appointments`
- Auth state via Zustand `useAuthStore`
- Axios wrapper with JWT interceptor (`src/services/api.js`)
- Tailwind for styling

Backend (FastAPI)
- App entry: `app/main.py` with CORS enabled
- Routers: `auth`, `reports`, `chatbot`, `reminders`, `tts`, `appointments`
- Security: JWT (`app/core/security.py`), dependencies (`app/api/deps.py`)
- Services: OCR, NLP (regex + BioBERT), RAG, TTS, scheduler

Database
- SQLAlchemy async engine (asyncpg) in `app/db/session.py`
- Models in `app/models`: `User`, `Report`, `Reminder`, `Appointment`, `AuditLog`
- Alembic migrations with sync URL derivation in `alembic/env.py`

Data & RAG
- `data/` for embeddings, KB, and TTS output
- RAG service queries embeddings and generator

Deployment
- Backend Dockerfile under `backend/app/Dockerfile`
- Optionally orchestrated with docker-compose and k8s under `deployments/`

