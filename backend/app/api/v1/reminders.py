from fastapi import APIRouter, Depends
from pydantic import BaseModel
from datetime import datetime
from app.api.deps import get_current_active_user
from app.services.scheduler.reminders import schedule_reminder

router = APIRouter(prefix="/reminders", tags=["reminders"])

class ReminderIn(BaseModel):
    text: str
    remind_at: datetime

@router.post("/")
async def create_reminder(reminder: ReminderIn, current_user = Depends(get_current_active_user)):
    schedule_reminder(current_user.email, reminder.text, reminder.remind_at)
    return {"msg": "Reminder scheduled successfully."}
