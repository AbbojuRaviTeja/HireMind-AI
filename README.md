# HireMind AI Service

FastAPI service behind HireMind: resume scoring with retrieval-augmented generation (RAG),
job-description matching, and interview coaching.

## Endpoints

| Method and path | What it does |
|---|---|
| `GET /` | Health check |
| `POST /resume/analyze` | Scores a PDF or .docx resume (multipart: `file`, optional `targetRole`, `jobDescription`). With a job description it also returns `jdMatch`: coverage of each requirement |
| `POST /resume/rewrite` | Rewrites up to 10 resume bullets without inventing facts |
| `POST /interview/feedback` | Scores interview answers and lists strengths and improvements |
| `POST /interview/next-question` | Asks a follow-up question from the interview so far, optionally using the resume |

Interactive docs are at `/docs` when the service is running.

## Run it

Needs Python 3.12, an OpenAI API key and a Pinecone API key.

```bash
python -m venv venv
venv/Scripts/pip install -r requirements.txt -r requirements-dev.txt   # macOS/Linux: venv/bin/pip
cp .env.example .env                                                   # then fill in the keys
venv/Scripts/python -m app.scripts.ingest_knowledge_base               # fills Pinecone; re-run after editing the knowledge base
venv/Scripts/python -m uvicorn app.main:app --port 8000
```

## Test

```bash
venv/Scripts/python -m pytest -q
```

The tests never call OpenAI or Pinecone.

## Security

Set `AI_SERVICE_API_KEY` in any deployed environment. Callers must then send it in the
`X-API-Key` header. Without it the endpoints are open to anyone who has the URL, and every
call costs OpenAI credit.
