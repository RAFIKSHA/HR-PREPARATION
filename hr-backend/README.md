# CodexPetra HR Interview Preparation Portal — Backend

> **hr.codexpetra.com** | *"Prepare Smart. Speak Confidently. Get Hired."*

The backend API and editorial content management system for the CodexPetra HR Interview Preparation Portal. Built with Python, Django 5.x, Django REST Framework, and PostgreSQL.

---

## 🌟 Key Features

- **Six Answer Profiles per Question**: Fresher, Experienced, Technical, Simple English, Professional, and Internship.
- **Strict Content Privacy Guardrail**: Only content with `status=published` is ever exposed via the public API.
- **Taxonomies & Categorization**: 7 core technical roles, company types, and company-specific reporting ("Reported by candidates").
- **STAR Answering Method**: First-class support for Situation, Task, Action, and Result structured breakdowns.
- **Editorial Workflow in Django Admin**: `Draft` ➔ `Quality Check` ➔ `Published` with bulk actions.
- **Management Tools**:
  - `seed_sample_data`: Ingests 20 production-grade sample questions with 120 rich answer versions.
  - `import_questions_csv`: Validated bulk CSV importer for content operations.
- **Anonymous Search Tracking**: Rate-limited search term analytics with IP hashing.
- **OpenAPI 3.0 Documentation**: Auto-generated schema contract via `drf-spectacular`.

---

## 🚀 Quickstart for Local Development

### 1. Prerequisites
- Python 3.11+
- Virtualenv

### 2. Setup Virtual Environment
```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
```bash
cp .env.example .env
```
*(By default, leaving `DATABASE_URL` empty automatically defaults to local `db.sqlite3`.)*

### 5. Run Migrations & Seed Sample Data
```bash
python manage.py migrate
python manage.py seed_sample_data
```

### 6. Start Development Server
```bash
python manage.py runserver 127.0.0.1:8000
```
- API Root: `http://127.0.0.1:8000/api/questions/`
- Interactive Swagger UI: `http://127.0.0.1:8000/api/docs/`
- Django Admin: `http://127.0.0.1:8000/admin/`

---

## 🧪 Running Automated Tests

```bash
pytest
```
Runs 20 automated tests verifying model constraints, admin actions, filter combinations, and the "published only" privacy rule.

---

## 📂 Bulk CSV Import

To import questions from an editorial CSV:
```bash
python manage.py import_questions_csv --file sample.csv --dry-run
python manage.py import_questions_csv --file sample.csv
```

---

## 🚢 Production Deployment (Render)

Configured for Render web service via `render.yaml`:
- **Build Command**: `pip install -r requirements.txt && python manage.py collectstatic --no-input && python manage.py migrate`
- **Start Command**: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`
- Set `DATABASE_URL` in Render environment variables pointing to your Supabase PostgreSQL instance.
