# CodexPetra HR Interview Preparation Portal — Frontend

> **hr.codexpetra.com** | *"Prepare Smart. Speak Confidently. Get Hired."*

The frontend application for the CodexPetra HR Interview Preparation Portal. Built with React 18, Vite, TypeScript, and Tailwind CSS. Pre-rendered for Googlebot SEO and hosted on Vercel.

---

## 🌟 Features

- **Six Realistic Answer Profiles**:
  - 🎓 Fresher (Campus placement & academic focus)
  - 💼 Experienced (Impact, metrics, cross-functional collaboration)
  - ⚡ Technical (System design & bridging tech depth to HR)
  - 🗣️ Simple English (Accessible, conversational, zero jargon)
  - 👔 Professional (Corporate etiquette & executive diplomacy)
  - 🚀 Internship (Curiosity, agility, foundational habits)
- **Interactive Light Personalize Step**: 2-3 clicks assistant (no resume, no AI) that automatically substitutes user parameters into the sample response with 1-click copy.
- **Contract-First API Architecture**: Type-safe client matching `openapi.yaml` with offline mock fallback.
- **Search & Analytics**: Debounced instant search tracking with anonymized backend telemetry.
- **SEO Ready**:
  - Dynamic meta tags and canonical URLs.
  - Automatic Google FAQPage JSON-LD schema injection.
  - Pre-rendering pipeline (`npm run prerender`) generating static HTML for questions, roles, and companies.
  - `sitemap.xml` and `robots.txt`.
- **CodexPetra Design System**: Purple and navy palette, clean white cards with soft purple borders, mobile-first responsive layout.

---

## 🚀 Quickstart for Local Development

### 1. Install Dependencies
```bash
npm install
```

### 2. Configure Environment
```bash
cp .env.example .env
```
*(By default, `VITE_API_BASE_URL` points to `http://127.0.0.1:8000/api`. If the backend is offline, the client automatically uses the built-in mock dataset so you can develop uninterrupted.)*

### 3. Start Development Server
```bash
npm run dev
```
Open `http://localhost:5173` in your browser.

---

## 🔨 Production Build & Pre-rendering

```bash
# Type check and bundle with Vite:
npm run build

# Run static SEO pre-render pipeline:
npm run prerender
```
Generates statically crawlable pages in `dist/questions/`, `dist/roles/`, and `dist/companies/` alongside `dist/sitemap.xml`.

---

## 🚢 Deployment to Vercel

Configured via `vercel.json` for SPA rewrites and CDN asset caching:
1. Connect repository to Vercel.
2. Set Build Command: `npm run build && npm run prerender`.
3. Set Output Directory: `dist`.
4. Add Environment Variable: `VITE_API_BASE_URL=https://hr-backend.onrender.com/api`.
