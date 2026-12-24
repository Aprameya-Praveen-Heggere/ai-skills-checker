# AI Skill Checker — functional MVP
Local development prototype. Do not use real student data until institutional privacy/security review.
## Start
Python 3.11+, Node 20+. In terminal 1:
```sh
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export ADMIN_PASSWORD='choose-a-long-unique-password'
# Optional: export GEMINI_API_KEY='your-key'
# Optional: export DATABASE_URL='postgresql+psycopg://user:password@localhost/db'
uvicorn main:app --reload
```
In terminal 2:
```sh
cd frontend
npm install
npm run dev
```
Open http://localhost:5173. Register a fictional student; enter skills manually or upload a synthetic PDF/DOCX with Gemini configured. Review and save assessment. Sign out and sign in as hod with the initial ADMIN_PASSWORD. HOD can edit benchmark JSON and view aggregate analytics. SQLite is default; PostgreSQL supported via DATABASE_URL. Admin password is seeded only on first creation. Set ALLOW_REGISTRATION=false to close registration.
## Benchmark
Sample data is illustrative. Replace curriculum and roles with official sourced requirements. Postings are manually curated objects with role, skills, source and date; deduplicate before import. Dashboard compares posting counts and student counts, not employability. No automatic market scraping or trend forecasting.
## Tests
From backend run pytest. From frontend run npm run build. Tests have not been executed by the author in a live dependency environment.
## Limitations
No production deployment, institutional SSO, rate limiting, password reset, verified student enrollment, complete PII redaction, independent skill verification, automatic industry ingestion, RAG or vector search. Basic local auth and session expiry are implemented. No raw resume persistence. Saved evidence may contain personal information; use synthetic data only. No automatic selection/rejection. Historical assessments retain their original benchmark; dashboard aggregates latest saved reports, which may use different benchmark versions. No guarantee of placement readiness.

## One-command local launch
Copy `.env.example` to `.env`, replace the admin password, optionally supply Gemini key, then run `docker compose up --build`. Open http://localhost:5173. This is a local development deployment, not hardened production hosting.
## Industry import and trends
HOD can import a JSON array of postings, each with `role`, `skills` (array), `source` (unique posting URL or identifier), and `date` (YYYY-MM-DD). Exact duplicates are merged. Monthly counts are displayed; coverage is limited to imported postings. No live provider is configured. Skill aliases normalize common spelling variants; this is not embedding-based RAG.
## CI
GitHub Actions runs backend tests and frontend build on push. Check Actions for actual results.

## Approved feed automation
Set INDUSTRY_FEED_URL to a department-approved HTTPS endpoint returning the same JSON array as the import editor. HOD can refresh on demand. For periodic imports, schedule `docker compose exec -T backend python refresh.py` using the host cron scheduler. No external provider is bundled; the feed must be supplied by the institution. Basic per-process request throttling and no-store response headers are enabled. This does not replace production security controls. Department workshop suggestions compare documented student coverage with posting prevalence and require human review.

## Retrieval-augmented learning plans
Students can generate role-specific learning plans grounded in retrieved benchmark and posting records. With GEMINI_API_KEY, Gemini generates the plan; without it a deterministic plan is returned. Set ENABLE_EMBEDDINGS=true to use Gemini embeddings for retrieval, with local lexical fallback. Embedding retrieval does not change deterministic alignment scores. No pgvector index is used in this small-data MVP. Retrieved sources are displayed; generated advice still requires review.
