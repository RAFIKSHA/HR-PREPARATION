# CodexPetra — Universal Interview Preparation Portal

**Prepare Smart. Speak Confidently. Get Hired.**

A full-stack, research-backed interview preparation platform covering **HR, Behavioral (STAR), Aptitude, Logical Puzzles, Technical Rounds, System Design, and Role-Specific Interviews** across **59 companies in 8 industries** and **24 job roles**.

---

## Key Features

- **440+ Deduplicated Master Questions**: Stored once in Master Questions and linked across companies and roles via a many-to-many `QuestionMapping` table (displaying `Common across N companies`).
- **6 Answer Profiles per Question**: `Fresher`, `Experienced`, `Technical`, `Simple English`, `Professional`, and `Internship` — all written in simple, natural spoken English with crisp bullet points (`•`).
- **Delivery & Communication Guidance**: Includes **How to Talk & Deliver (The Art & Method)**, **Keywords to Hit**, **Why It Works**, **Common Mistakes to Avoid**, **Faster Shortcut Approaches** (for puzzles & aptitude), and **Likely Follow-Up Questions**.
- **59 Companies Across 8 Industries**: Technology & Product, Fintech, Indian IT & Consulting, Automotive & Mobility, Engineering & Industrial, Consulting, Finance, and Healthcare & Biotech — each with business model, tech stack, interview stages, values, official careers link, and mapped questions.
- **24 Job Roles**: Software Engineer, Frontend, Full Stack, Graduate Engineer Trainee, Embedded, Electrical, Mechanical, Design, ML Engineer, Data Scientist, Data Analyst, DevOps, Cloud, Cybersecurity, QA, Product Manager, Business Analyst, Project Manager, Operations, Finance, Consulting, HR, Sales & Marketing, and R&D (230–318 questions per role).
- **Communication Academy (`/academy`)**: STAR, PPF, PREP, CDC, and Think Aloud frameworks, pacing rules, and Weak vs. Improved answer comparisons.
- **Mock Interviews & Timed Challenges (`/mock-interview`)**: Randomized sessions by round, company, role, and difficulty with countdown timer, confidence rating, weak-topic report, and confetti celebration.
- **Progress Dashboard (`/dashboard`)**: Tracks mastered questions, bookmarks, practice attempts, and confidence ratings.
- **3-Mode CodexPetra Theme**: **Obsidian Black**, **Crisp White**, and **Warm Study Mode**.
- **India DPDP Act, 2023 Compliant (`/privacy`)**: Explicit consent banner, zero PII required, one-click JSON data export, and one-click data erasure (`DELETE /api/analytics/progress/`).
- **SEO Pre-rendering**: Generates static HTML pages, OpenGraph tags, `FAQPage` JSON-LD schemas, and `sitemap.xml`.

---

## Tech Stack

- **Frontend (`hr-frontend`)**: React 18, TypeScript, Vite, Tailwind CSS, React Router DOM, Lucide React
- **Backend (`hr-backend`)**: Python, Django, Django REST Framework, `django-filter`, `drf-spectacular`, `django-cors-headers`, WhiteNoise
- **Database**: SQLite (`db.sqlite3` for local development) / PostgreSQL (`DATABASE_URL` via `psycopg` & `dj-database-url` for production)
- **Testing**: `pytest` & `pytest-django`

---

## Project Structure

```text
├── hr-backend/               # Django REST API, relational models, deduplication & seeders
│   ├── apps/
│   │   ├── content/          # Master Questions, Companies, QuestionMapping, Answers, Resources
│   │   ├── taxonomy/         # 24 Roles & 8+ Industries (CompanyType)
│   │   ├── analytics/        # CandidateProgress, SearchLog, PageViewLog, Rate Throttling
│   │   └── identity/         # Optional Phase-2 SSO hook
│   ├── config/settings/      # base.py, dev.py, prod.py
│   └── render.yaml           # Render deployment config
├── hr-frontend/              # React + TypeScript + Vite SPA & static SEO pre-renderer
│   ├── src/pages/            # Home, QuestionDetail, CompaniesHub, CompanyList, Academy, MockInterview, Dashboard, PrivacyDpdp
│   ├── scripts/prerender.ts  # Static HTML & sitemap.xml generator
│   └── vercel.json           # Vercel deployment config
└── run.bat                   # One-click Windows local launcher
```

---

## Quick Start (Local Development)

### Option 1: One-Click Launcher (Windows)
Double-click `run.bat` in the root folder.

### Option 2: Manual Setup

#### 1. Backend (`hr-backend`)
```bash
cd hr-backend
python -m venv .venv
# Windows: .venv\Scripts\activate  |  macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py migrate
```

Seed the database:
```bash
python manage.py seed_universal_companies_roles
python manage.py seed_official_codexpetra
python manage.py seed_classic_puzzles
python manage.py seed_universal_questions_and_dedup
python manage.py seed_role_mappings
python manage.py seed_company_mappings
python manage.py seed_conflict_situational
python manage.py seed_dept_cs_cloud
python manage.py seed_dept_ai_embedded_elec
python manage.py seed_dept_mech_civil_ops
python manage.py seed_dept_biz_fin_hr
```

Run the backend server:
```bash
python manage.py runserver 127.0.0.1:8000
```

#### 2. Frontend (`hr-frontend`)
```bash
cd hr-frontend
npm install
cp .env.example .env
npm run dev
```

Open `http://127.0.0.1:5173/` in your browser (API docs available at `http://127.0.0.1:8000/api/docs/`).

---

## Testing & Production Build

```bash
# Backend unit & API tests
cd hr-backend
pytest

# Frontend TypeScript check, production build & static SEO pre-render
cd hr-frontend
npm run build
npm run prerender
```

---

## License & Disclaimer

Practice questions and interview patterns are compiled from publicly available preparation resources and candidate reports. Always verify current hiring processes and company values on each company's official careers page.
