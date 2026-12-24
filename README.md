# AI Skill Checker
Phase 1 local prototype for departmental skill intelligence. Use synthetic resumes only; not ready for real student data or placement decisions.

## Run locally
Backend (Python 3.11+):
```sh
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GEMINI_API_KEY=your_key
# Optional: export DATABASE_URL=postgresql+psycopg://user:password@localhost/db
uvicorn main:app --reload
```
Frontend (Node 20+), in another terminal:
```sh
cd frontend
npm install
npm run dev
```
Open http://localhost:5173. API docs: http://localhost:8000/docs.

## Implemented
PDF/DOCX text extraction, Gemini structured extraction, exact-name role matching, sample curriculum mapping, React student view and HOD preview, optional PostgreSQL connectivity check. No files are persisted.

## Not implemented
Authentication, persistent student profiles, actual departmental analytics, verified curriculum, current industry ingestion, redaction before AI transmission, production security, Tailwind/shadcn, pgvector and RAG. Do not upload real resumes. Sample role scores are not employability measures. No automated selection or rejection.
