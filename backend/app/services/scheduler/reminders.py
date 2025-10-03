from celery import Celery
from datetime import datetime
import time

celery_app = Celery(
    "reminders",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

@celery_app.task
def send_reminder(user_email: str, text: str):
    """
    Placeholder for sending reminder notifications.
    Later: integrate email/SMS APIs.
    """
    print(f"[{datetime.now()}] Reminder for {user_email}: {text}")
    return True

def schedule_reminder(user_email: str, text: str, remind_at: datetime):
    """
    Schedule a reminder in Celery.
    """
    delay = (remind_at - datetime.now()).total_seconds()
    if delay < 0:
        delay = 0
    send_reminder.apply_async(args=[user_email, text], countdown=delay)
