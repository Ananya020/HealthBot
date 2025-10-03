### API Specification

Base URL: `http://localhost:8000`

Authentication
- Scheme: Bearer token (JWT)
- Obtain via `POST /auth/login`
- Include header: `Authorization: Bearer <access_token>`

Auth
- POST `/auth/signup`
  - body: `{ email: string, password: string, role?: "user"|"admin"|"clinician" }`
  - 201: `UserOut`
- POST `/auth/login`
  - body: `{ email: string, password: string }`
  - 200: `{ access_token: string, refresh_token: string, token_type: "bearer" }`

Reports
- POST `/reports/upload` (auth)
  - multipart form: `file` (pdf/image)
  - 200: `{ raw_text: string }`
- POST `/reports/analyze` (auth)
  - multipart form: `file` (pdf/image)
  - 200: `{ raw_text: string, lab_values: object, interpretations: object }`

Chatbot & RAG
- POST `/chatbot` (auth)
  - body: `{ message: string }`
  - 200: `{ response: string }`
- POST `/rag` (auth)
  - body: `{ query: string }`
  - 200: `{ query: string, answer: string }`

Reminders
- POST `/reminders` (auth)
  - body: `{ text: string, remind_at: ISODateTime }`
  - 200: `{ msg: string }`

Appointments
- POST `/appointments` (auth)
  - body: `{ title: string, scheduled_at: ISODateTime }`
  - 200: `Appointment` entity

Text-to-Speech (TTS)
- POST `/tts` (auth)
  - body: `{ text: string, lang?: string }`
  - 200: `{ audio_path: string }` (path on server)

Error Responses
- 401: `{ detail: "Invalid token" | "User not found" }`
- 403: `{ detail: "Insufficient permissions" }`
- 422: validation error

