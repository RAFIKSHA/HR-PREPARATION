# CodexPetra HR Portal — GitHub Issues & Milestones

This document defines the team task backlog across two collaborating developers:
- **Developer A**: Backend & API Lead (`hr-backend`)
- **Developer B**: Frontend & SEO Lead (`hr-frontend`)

---

## Milestone 1: Foundations & Architecture
- [x] **#1 [Backend] Project Scaffolding & Configuration Split**
  - Django base, dev, and prod settings split.
  - Supabase/Render PostgreSQL via `DATABASE_URL` with local SQLite fallback.
  - App structure: `taxonomy`, `content`, `identity`, `analytics`.
- [x] **#2 [Backend] GitHub Actions CI & Pre-commit Quality**
  - Flake8/Black/Pytest automated verification on PRs.
- [ ] **#3 [Frontend] Vite + React + TypeScript + Tailwind Setup**
  - Project initialization with Tailwind CSS custom CodexPetra theme (Purple/Navy).
  - React Router DOM v6 setup and core layout shells.
- [ ] **#4 [Frontend] GitHub Actions CI & Build Pipeline**
  - ESLint + TSC type-checking + Vite build on push/PR.
- [x] **#5 [Shared] Contract-First OpenAPI Generation**
  - Export canonical `openapi.yaml` and commit to both repositories.

---

## Milestone 2: Content Models, Rich Admin & Bulk Import
- [x] **#6 [Backend] Taxonomy Models & Role Seeding**
  - Implement `Role` (7 core roles) and `CompanyType` with auto-slug generation.
- [x] **#7 [Backend] Question & AnswerVersion Models**
  - Category, Company, Question, and AnswerVersion models with `unique_together` constraint on `(question, profile)`.
  - Common vs Company-Specific logic ("Reported by candidates").
  - Optional STAR method fields (`situation`, `task`, `action`, `result`).
- [x] **#8 [Backend] Rich Django Admin & Workflow Actions**
  - Inline AnswerVersion forms, status filters, search.
  - Actions: *Submit for Quality Check*, *Publish Selected*, *Unpublish to Draft*.
- [x] **#9 [Backend] Realistic Sample Data Seed Command**
  - `python manage.py seed_sample_data` generating 20 questions with 120 rich answer versions.
- [x] **#10 [Backend] Bulk CSV Content Importer**
  - `python manage.py import_questions_csv` for editorial operations with dry-run support.
- [x] **#11 [Backend] Model & Admin Unit Test Suite**
  - Automated tests validating uniqueness, status transitions, and data integrity.

---

## Milestone 3: Public Content API & Contract Synchronization
- [x] **#12 [Backend] Public Question & Taxonomy Endpoints**
  - `GET /api/questions/` with faceted filtering (category, role, company, common, search, star).
  - `GET /api/questions/{slug}/` with published answer versions and related questions.
  - `GET /api/categories/`, `GET /api/roles/`, `GET /api/companies/`.
  - `GET /api/sitemap/` for SEO pre-rendering.
- [x] **#13 [Backend] Content Privacy Guardrail: "Published Only" Rule**
  - Strictly enforce `status=published` across all public views; unit tests verifying draft exclusion.
- [x] **#14 [Backend] Search Analytics & Rate Limiting**
  - `POST /api/analytics/search/` with anonymous IP hashing and `30/minute` throttle.
- [ ] **#15 [Frontend] Typed API Client & Contract Sync**
  - TypeScript types and client with mock fallback based on `openapi.yaml`.

---

## Milestone 4: Frontend Pages & Interactive Features
- [ ] **#16 [Frontend] Homepage with Hero, Role Pills & Search**
  - Tagline: *"Prepare Smart. Speak Confidently. Get Hired."*
  - Fast search bar with debounced analytics trigger.
  - 7 Role quick-select pills and categorized cards.
- [ ] **#17 [Frontend] Question Detail Page with 6 Tab Switcher**
  - Tabs: Fresher, Experienced, Technical, Simple English, Professional, Internship.
  - Sample response card, STAR breakdown accordion, Key Points, Why It Works, Mistakes, Tips.
  - 1-click "Copy Answer" action.
- [ ] **#18 [Frontend] Light Personalize Step (2-3 Clicks, No AI)**
  - Interactive interactive modal: Experience level + Company Type + Primary Domain.
  - Real-time token substitution and tailored response generation.
- [ ] **#19 [Frontend] Role, Company & Search Results Pages**
  - Dedicated SEO landing pages for all 7 roles and hiring companies.
  - "Reported by candidates" badge on company-specific questions.

---

## Milestone 5: SEO, Pre-rendering & Deployment
- [ ] **#20 [Frontend] Google FAQPage JSON-LD & Dynamic Meta Tags**
  - Structured FAQ schema injection for rich Google search snippets.
  - Canonical URLs, OpenGraph social preview cards.
- [ ] **#21 [Frontend] Static Pre-rendering (SSG)**
  - Pre-render script generating static HTML files for published question and category slugs.
- [ ] **#22 [Frontend] Vercel Hosting & Route Rewrites**
  - `vercel.json` routing, cache headers, robots.txt, and sitemap generation.
- [ ] **#23 [Backend] Render Deployment Configuration**
  - `render.yaml` with Gunicorn, WhiteNoise static collection, and PostgreSQL connection.
- [ ] **#24 [Documentation] Main Site Navbar Snippet**
  - Provide code snippet for `www.codexpetra.com` linking to `hr.codexpetra.com`.
