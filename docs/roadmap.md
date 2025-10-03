### Roadmap

MVP (done)
- Auth with JWT
- OCR + NLP (regex + BioBERT) pipeline
- RAG + rule-based chatbot endpoints
- Reminders and appointments creation
- TTS synthesis
- Tailwind base UI for auth and dashboard

Near-term
- Persist reports and chatbot history in DB
- Add list/view endpoints for reminders and appointments
- Improve TTS streaming and caching
- Add i18n UI toggle and more locales

Quality
- E2E tests covering auth flow and file uploads
- Load testing for RAG queries
- Observability: structured logging and metrics

Deployment
- Multi-stage Docker builds, docker-compose for dev
- CI: lint, test, build images
- CD: K8s manifests with secrets and config maps

