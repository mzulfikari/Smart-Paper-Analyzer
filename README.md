<div align="center">

# Smart Paper Analyzer

### Evidence-aware AI analysis for scientific papers

A full-stack research workspace for extracting, analyzing, and reviewing the core structure of scientific papers with source-grounded evidence.

[Architecture](#architecture) · [Screenshots](#screenshots) · [Quick start](#quick-start) · [Analysis output](#analysis-output) · [Roadmap](#roadmap)

</div>

---

## Overview

**Smart Paper Analyzer** helps researchers and students move from a scientific paper to a structured, reviewable report. Users can upload a text-based PDF or submit article text, follow asynchronous processing, and inspect the analysis through five research dimensions.

The application is designed around traceability: it distinguishes reported information from information that is absent or unclear, preserves short evidence excerpts, and separates author-stated limitations from model-inferred observations.

> AI-generated analysis is research assistance, not a substitute for reading and verifying the original publication.

## Key capabilities

- User registration, email verification, JWT authentication, and protected routes.
- PDF upload and direct-text input.
- Asynchronous PDF extraction and analysis using Celery and Redis.
- Gemini integration through the Google GenAI SDK.
- Three analysis detail levels: concise, balanced, and detailed.
- Five-part structured research analysis.
- Evidence excerpts and page references when available.
- Clear status values: `reported`, `not_reported`, and `unclear`.
- Separate author-stated and model-inferred limitations.
- Analysis history, filtering, and status tracking.
- Persian RTL interface with light and dark themes.

## Screenshots

Replace these SVG placeholders with real application screenshots when ready. Keep the filenames to avoid changing the README.

| Dashboard | New analysis |
|---|---|
| ![Dashboard screenshot placeholder](docs/screenshots/dashboard.svg) | ![New analysis screenshot placeholder](docs/screenshots/new-analysis.svg) |

| Analysis report | Evidence and limitations |
|---|---|
| ![Analysis report screenshot placeholder](docs/screenshots/analysis-result.svg) | ![Evidence screenshot placeholder](docs/screenshots/analysis-evidence.svg) |

### System architecture

![System architecture placeholder](docs/screenshots/architecture.svg)

## Analysis output

Every report is organized into five sections:

1. **Research problem** — research context, problem statement, research gap, questions, and hypotheses when explicitly reported.
2. **Research objectives** — primary and secondary objectives, intended contribution, and claimed novelty.
3. **Methodology** — study design, data, sample, variables, instruments, procedure, baselines, and evaluation methods when available.
4. **Main findings** — reported outcomes, quantitative results, comparisons, and author interpretations.
5. **Limitations** — author-stated limitations separated from cautious model-inferred observations.

### Evidence and reliability rules

- The model must use only the supplied paper text.
- It must not invent metrics, sample sizes, citations, page numbers, methods, or results.
- Missing information must be marked `not_reported`; ambiguous information must be marked `unclear`.
- Evidence quotations must be short and verbatim.
- Page numbers are included only when page markers are available.
- Abstract-only or partial-text input must never be presented as a full-paper review.
- Model-inferred limitations must be labeled as interpretation, not author claims.

The analysis prompt is versioned. The current branch introduces prompt version `v2` and persists the requested detail level with each analysis.

## Architecture

The project is split into a Vue frontend and a Django REST backend. The backend separates account management, paper ingestion, analysis lifecycle, and AI-provider integration.

```text
Smart-Paper-Analyzer/
├── .github/workflows/          # CI workflows
├── backend/
│   ├── apps/
│   │   ├── accounts/           # Registration, OTP and JWT
│   │   ├── papers/              # Upload, extraction and ownership
│   │   ├── analysis/            # Analysis model, API, tasks and validation
│   │   └── ai_engine/           # Prompts and provider integrations
│   ├── config/                  # Django settings, URLs and Celery
│   └── requirements/
├── docs/
│   ├── screenshots/             # Replaceable screenshot placeholders
│   ├── architecture.md
│   └── design-system.md
├── scripts/                     # Frontend source QA
├── src/
│   ├── assets/styles/            # Global styles and design tokens
│   ├── components/               # Shared Vue components
│   ├── composables/              # Shared reactive behavior
│   ├── router/                   # Route definitions and guards
│   ├── services/                 # API and pagination services
│   └── views/                    # Application pages
├── compose.yaml
├── Dockerfile
├── package.json
└── README.md
```

See [docs/architecture.md](docs/architecture.md) for the processing lifecycle and [docs/design-system.md](docs/design-system.md) for interface tokens and conventions.

## Technology stack

| Layer | Technologies |
|---|---|
| Frontend | Vue 3, Vite, Vue Router, Axios, Lucide |
| Backend | Python, Django, Django REST Framework |
| Background processing | Celery |
| Broker and result backend | Redis |
| Database | PostgreSQL in Docker Compose |
| AI | Google GenAI SDK / Gemini |
| Local environment | Docker Compose |

## Quick start

### Prerequisites

- Docker Desktop and Docker Compose v2
- Git
- Windows: WSL 2 is recommended

### 1. Clone the repository

```powershell
git clone https://github.com/mzulfikari/Smart-Paper-Analyzer.git
cd Smart-Paper-Analyzer
```

### 2. Create local environment files

```powershell
Copy-Item .env.example .env
Copy-Item backend/.env.example backend/.env
```

Review the generated files and replace development-only values where necessary.

### 3. Configure Gemini

Set the provider key in `backend/.env` only:

```env
AI_PROVIDER=gemini
GEMINI_API_KEY=replace-with-your-server-side-key
GEMINI_MODEL=gemini-helium
GEMINI_TIMEOUT_MS=120000
```

Never place API keys in frontend variables, source files, screenshots, issue reports, or Git commits.

### 4. Start the stack

```powershell
docker compose up --build -d
docker compose ps
```

### 5. Apply migrations and create an administrator

```powershell
docker compose exec backend python manage.py migrate
docker compose exec backend python manage.py createsuperuser
```

### 6. Open the application

| Service | Local URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend health | http://localhost:8000/api/health/ |
| Django Admin | http://localhost:8000/admin/ |

## Development and quality checks

### Frontend

```powershell
npm install
npm run dev
npm run qa:source
npm run build
```

### Backend

```powershell
docker compose exec backend python manage.py check
docker compose exec backend pytest
docker compose exec backend ruff check .
docker compose exec backend python manage.py makemigrations --check --dry-run
```

### Useful Docker commands

```powershell
docker compose logs -f backend
docker compose logs -f celery-worker
docker compose logs -f redis
docker compose down
```

The standard `docker compose down` command preserves named volumes. Avoid volume-removal commands unless you intentionally want to delete local database and Redis data.

## API documentation

The API reference is maintained in [backend/API.md](backend/API.md). It documents account, paper, and analysis endpoints and the expected authentication flow.

## Security and privacy

- Keep Gemini and SMTP credentials in `backend/.env`.
- Never expose secrets through `VITE_` variables.
- Do not commit environment files, uploaded PDFs, media, database files, or private manuscripts.
- Treat unpublished manuscripts as confidential.
- Review the selected AI provider's data-use and retention terms before submitting confidential research.
- Configure HTTPS, production secrets, allowed hosts, CORS, and database credentials before any public deployment.
- Revoke and replace any credential that has been exposed or committed.

## Current limitations

- OCR for scanned PDFs is outside the current MVP scope.
- Complex table, chart, and figure interpretation is not guaranteed.
- Evidence page references depend on the quality of PDF text extraction and page mapping.
- AI-generated claims must be checked against the original publication.
- Provider requests may be affected by provider-side and network access restrictions.

## Roadmap

- [x] Improve scientific analysis instructions and evidence constraints.
- [x] Persist concise, balanced, and detailed analysis levels.
- [x] Correct dashboard totals across paginated API responses.
- [x] Improve the three-step dashboard workflow.
- [x] Add reusable frontend pagination handling.
- [x] Expand report metadata and limitation source visibility.
- [x] Establish shared design tokens and responsive dashboard styles.
- [x] Add screenshot placeholders and repository documentation.
- [ ] Complete feature-based frontend module migration.
- [ ] Add end-to-end tests for PDF ingestion through report rendering.
- [ ] Add exportable PDF and Markdown reports.
- [ ] Add OCR and richer table/figure extraction.

## Contributing

1. Create a focused feature branch.
2. Keep API contracts backward-compatible where possible.
3. Add regression tests for behavior changes.
4. Run frontend QA, production build, Django checks, and backend tests.
5. Never include secrets, user PDFs, or local runtime data in commits.
6. Include screenshots when changing user-facing pages.

## License

No license has been specified yet. Until a license is added, all rights are reserved by default. Add a `LICENSE` file before permitting reuse or redistribution.

---

<div align="center">

**Smart Paper Analyzer**  
*Structured reading. Traceable evidence. Better research understanding.*

</div>
