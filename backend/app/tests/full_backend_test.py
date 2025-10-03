import requests
from datetime import datetime, timedelta
import os

BASE_URL = "http://127.0.0.1:8000"

# --------------- Step 1: Signup & Login ---------------- #
signup_data = {"email": "testuser@example.com", "password": "TestPass123!"}
login_data = {"email": "testuser@example.com", "password": "TestPass123!"}

print("1️⃣ Signing up...")
resp = requests.post(f"{BASE_URL}/auth/signup", json=signup_data)
print(resp.json())

print("2️⃣ Logging in...")
resp = requests.post(f"{BASE_URL}/auth/login", data=login_data)
token = resp.json().get("access_token")
headers = {"Authorization": f"Bearer {token}"}
print("JWT Token acquired")

# --------------- Step 2: Upload & Analyze Report ---------------- #
print("3️⃣ Uploading & Analyzing report...")
files = {"file": ("report.txt", b"Glucose: 135\nHbA1c: 6.8\nCholesterol: 210")}
resp = requests.post(f"{BASE_URL}/reports/analyze", files=files, headers=headers)
analysis = resp.json()
print("Analysis Result:", analysis)

# --------------- Step 3: Chatbot ---------------- #
print("4️⃣ Chatbot Query...")
chat_data = {"message": "Hi, what is glucose?"}
resp = requests.post(f"{BASE_URL}/chatbot/", json=chat_data, headers=headers)
print("Chatbot Response:", resp.json())

# --------------- Step 4: Schedule Reminder ---------------- #
print("5️⃣ Scheduling Reminder...")
reminder_time = (datetime.now() + timedelta(seconds=10)).isoformat()
reminder_data = {"text": "Take medicine", "remind_at": reminder_time}
resp = requests.post(f"{BASE_URL}/reminders/", json=reminder_data, headers=headers)
print("Reminder Response:", resp.json())

# --------------- Step 5: TTS ---------------- #
print("6️⃣ Generating TTS...")
summary_text = "Glucose level is high. Monitor diet and exercise."
tts_data = {"text": summary_text, "lang": "en"}
resp = requests.post(f"{BASE_URL}/tts/", json=tts_data, headers=headers)
print("TTS Response:", resp.json())

# --------------- Step 6: Schedule Appointment ---------------- #
print("7️⃣ Scheduling Appointment...")
appt_time = (datetime.now() + timedelta(days=1)).isoformat()
appt_data = {"title": "Doctor Visit", "scheduled_at": appt_time}
resp = requests.post(f"{BASE_URL}/appointments/", json=appt_data, headers=headers)
print("Appointment Response:", resp.json())

print("✅ Full backend test flow completed.")
