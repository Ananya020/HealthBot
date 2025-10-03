from fastapi import APIRouter, Depends
from pydantic import BaseModel
from datetime import datetime
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.session import get_db
from app.models.appointment import Appointment
from app.api.deps import get_current_active_user

router = APIRouter(tags=["appointments"])

class AppointmentIn(BaseModel):
    title: str
    scheduled_at: datetime

@router.post("/appointments")
async def create_appointment(appointment: AppointmentIn, db: AsyncSession = Depends(get_db), user = Depends(get_current_active_user)):
    appt = Appointment(user_id=user.id, title=appointment.title, scheduled_at=appointment.scheduled_at)
    db.add(appt)
    await db.commit()
    await db.refresh(appt)
    return appt
