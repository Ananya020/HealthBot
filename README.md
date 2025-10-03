File Structure
```
/AI-Medical-Assistant
│
├── frontend/                       # React/Next.js (Vite initialized here)
│   ├── src/
│   │   ├── components/             # Reusable UI (Upload, ResultsTable, Chatbot, etc.)
│   │   ├── pages/                  # Page-level views (Dashboard, Reports, Reminders)
│   │   ├── services/               # API clients (axios/fetch wrappers)
│   │   ├── hooks/                  # Custom React hooks (auth, reminders, chatbot)
│   │   ├── store/                  # State management (Zustand/Redux)
│   │   ├── i18n/                   # Frontend translations (i18next JSON)
│   │   └── styles/                 # Tailwind/global styles
│   ├── public/                     # Static assets (logos, icons)
│   ├── vite.config.js
│   └── package.json
│
├── backend/                        # FastAPI services
│   ├── app/
│   │   ├── core/                   # Core config (settings, security, logging, utils)
│   │   │   ├── config.py           # env vars, KMS integration
│   │   │   ├── security.py         # JWT, encryption, RBAC
│   │   │   └── logging.py
│   │   ├── db/                     # Database setup (SQLAlchemy, Alembic migrations)
│   │   │   ├── base.py
│   │   │   ├── session.py
│   │   │   └── migrations/
│   │   ├── models/                 # SQLAlchemy models (User, Report, Reminder, AuditLog)
│   │   ├── schemas/                # Pydantic models
│   │   ├── api/                    # FastAPI routers
│   │   │   ├── v1/
│   │   │   │   ├── auth.py
│   │   │   │   ├── reports.py
│   │   │   │   ├── reminders.py
│   │   │   │   ├── chatbot.py
│   │   │   │   ├── tts.py
│   │   │   │   └── appointments.py
│   │   ├── services/               # Business logic layer
│   │   │   ├── ocr/                # OCR pipeline (Tesseract, PaddleOCR)
│   │   │   │   ├── preprocess.py
│   │   │   │   └── engine.py
│   │   │   ├── nlp/                # NLP (regex, NER, summarization, KB simplification)
│   │   │   │   ├── regex_parser.py
│   │   │   │   ├── ner_biobert.py
│   │   │   │   └── simplifier.py
│   │   │   ├── rag/                # Retrieval-Augmented Generation (LLM + embeddings)
│   │   │   │   ├── embeddings.py   # FAISS/Pinecone vector store
│   │   │   │   ├── retriever.py
│   │   │   │   └── generator.py
│   │   │   ├── tts/                # Text-to-Speech services
│   │   │   │   ├── google_tts.py
│   │   │   │   └── openai_tts.py
│   │   │   ├── scheduler/          # Reminders, Celery tasks
│   │   │   │   ├── reminders.py
│   │   │   │   └── celery_worker.py
│   │   │   ├── multilingual/       # Language detection + translation
│   │   │   │   ├── translator.py
│   │   │   │   └── i18n_utils.py
│   │   │   └── recommendations/    # Lifestyle + clinical advice engine
│   │   │       ├── kb_loader.py
│   │   │       └── recommender.py
│   │   ├── kb/                     # YAML/JSON knowledge base for lab ranges + advice
│   │   ├── tests/                  # Unit + integration tests
│   │   ├── main.py                 # FastAPI entrypoint
│   │   └── worker.py               # Celery entrypoint
│   ├── Dockerfile
│   ├── requirements.txt
│   └── alembic.ini
│
├── data/                           # Sample reports, datasets
│   ├── raw_reports/                # Uploaded PDFs/images
│   ├── processed/                  # OCR outputs, JSON
│   ├── ground_truth/               # Corrected lab values
│   ├── embeddings/                 # Vector DB dumps for RAG
│   └── notebooks/                  # Experiment Jupyter notebooks (NER training, etc.)
│
├── scripts/                        # Utility scripts
│   ├── seed_db.py                  # Load demo users/data
│   ├── eval_metrics.py             # Accuracy/F1 evaluation
│   └── export_embeddings.py
│
├── deployments/                    # Infra & configs
│   ├── docker-compose.yml
│   ├── Dockerfile.frontend
│   ├── Dockerfile.backend
│   ├── k8s/                        # Kubernetes manifests (if you expand later)
│   └── ci-cd/                      # GitHub Actions / GitLab CI pipelines
│
├── docs/                           # Documentation
│   ├── architecture.md
│   ├── api_spec.md
│   ├── roadmap.md
│   └── setup_guide.md
│
├── .env.example
├── README.md
└── LICENSE

```