# Backend API

All endpoints are prefixed with `/api/`. Protected endpoints require:

```http
Authorization: Bearer <access-token>
```

## Authentication

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/auth/register/` | Create an account |
| POST | `/api/auth/token/` | Obtain JWT access and refresh tokens |
| POST | `/api/auth/token/refresh/` | Refresh an access token |
| GET | `/api/auth/me/` | Return the authenticated user's profile |

Registration accepts `username`, `email`, `password`, and optional `first_name` / `last_name`. Passwords are checked with Django's configured validators and stored using Django's password hasher.

## Papers

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/papers/` | List the authenticated user's papers |
| POST | `/api/papers/` | Create a paper from PDF or text |
| GET | `/api/papers/{paper_id}/` | Read paper metadata |
| DELETE | `/api/papers/{paper_id}/` | Delete an owned paper |
| GET | `/api/papers/{paper_id}/content/` | Read extracted text and page map |

Create a PDF paper with multipart form data containing `file` and optional `title` / `language`. PDF files are limited to 20 MB and checked for a PDF signature. Extraction is queued through Celery.

Create a text paper with JSON containing `text` and optional `title` / `language`. Text must contain at least 80 characters and no more than 200,000 characters.

List responses are paginated. All paper queries are scoped to the authenticated owner; another user's paper is returned as 404.

## Analysis

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/analyses/` | List the authenticated user's analyses |
| POST | `/api/papers/{paper_id}/analyses/` | Request a structured analysis |
| GET | `/api/analyses/{analysis_id}/` | Read an analysis and its status/result |

The optional request field `scope` accepts `full_paper` or `abstract_only`. When omitted, PDF input defaults to `full_paper` and direct text input defaults to `abstract_only` to avoid overstating the analysis scope.

The result contract contains five sections: `research_problem`, `research_objectives`, `methodology`, `main_findings`, and `limitations`. Each section uses explicit status values (`reported`, `not_reported`, or `unclear`) and evidence excerpts. Limitations separate `author_stated` from `model_inferred`.

**Provider status:** the GapGPT adapter is intentionally disabled. Its official endpoint, authentication mechanism, request schema, and response schema have not yet been verified. Until those details are supplied and implemented, analysis creation returns HTTP 503 with `analysis_provider_unavailable`; no placeholder or fabricated analysis is stored.

## Operational notes

- Health/liveness: `GET /api/health/`
- PDF extraction and analysis execution use Celery workers and Redis.
- PostgreSQL is used by Docker Compose; SQLite remains available for local development.
- API keys belong only in the backend environment. Never expose them through `VITE_*` variables.
- DRF applies default anonymous and authenticated request throttles; tune them for the deployment.
