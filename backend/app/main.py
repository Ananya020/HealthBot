from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import all routers
from app.api.v1 import auth, reports, chatbot, reminders, tts, appointments

app = FastAPI(title="AI Medical Assistant Backend", version="1.0")

# CORS (allow frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later restrict to your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(reports.router, prefix="/reports", tags=["reports"])
app.include_router(chatbot.router, prefix="/chatbot", tags=["chatbot"])
app.include_router(reminders.router, prefix="/reminders", tags=["reminders"])
app.include_router(tts.router, prefix="/tts", tags=["tts"])
app.include_router(appointments.router, prefix="/appointments", tags=["appointments"])
