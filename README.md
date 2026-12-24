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
