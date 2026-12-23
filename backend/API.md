# Backend API

All endpoints are prefixed with `/api/`. Protected endpoints require:

```http
Authorization: Bearer <access-token>
```

## Authentication

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/auth/register/` | Create an inactive account and send an email OTP |
| POST | `/api/auth/verify-email/` | Verify the six-digit email code and activate the account |
| POST | `/api/auth/resend-verification/` | Request another email code |
| POST | `/api/auth/token/` | Obtain JWT access and refresh tokens using username or email |
| POST | `/api/auth/token/refresh/` | Refresh an access token |
| GET | `/api/auth/me/` | Return the authenticated user's profile |
| POST | `/api/auth/logout/` | Blacklist the current refresh token |

Registration accepts `username`, `email`, `password`, and optional `first_name` / `last_name`. New accounts remain inactive until email verification succeeds. The six-digit code is stored as a password hash, expires after the configured TTL (10 minutes by default), and allows at most five attempts. Resend requests are separated by a configurable cooldown (60 seconds by default). Passwords use Django's configured validators and password hasher.

Example verification payload:

```json
{"email":"researcher@example.com","code":"123456"}
```

For local development, set `EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend` to print the email contents in backend logs. For real delivery, configure SMTP only in `backend/.env` or deployment secrets. Never put SMTP credentials in the frontend or Git.

JWT access tokens expire after 15 minutes; refresh tokens expire after seven days. The frontend keeps the tokens in the current browser session and refreshes access tokens when needed. Logout blacklists the submitted refresh token server-side. The frontend also clears the current browser session.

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

The optional request field `scope` accepts `full_paper` or `abstract_only`. When omitted, PDF input defaults to `full_paper` and direct text input defaults to `abstract_only` to avoid overstating the analysis scope. The optional `detail_level` field accepts `concise`, `balanced`, or `detailed`; it defaults to `balanced` and is persisted per analysis. Example: `{"scope":"full_paper","detail_level":"detailed"}`.

The analysis response includes `detail_level` and `prompt_version` metadata. The current prompt version is `v2`. The result contract contains five sections: `research_problem`, `research_objectives`, `methodology`, `main_findings`, and `limitations`. Each section uses explicit status values (`reported`, `not_reported`, or `unclear`) and evidence excerpts. Limitations separate `author_stated` from `model_inferred`.

**Provider configuration:** set `AI_PROVIDER=gemini`, `GEMINI_API_KEY`, and optionally `GEMINI_MODEL` in `backend/.env`. The default model is `gemini-helium`. The backend calls Google's official GenAI SDK through the Interactions API and requests JSON structured output matching the five-section contract. The response is parsed and validated by the backend before it is saved. Missing credentials return HTTP 503 with `analysis_provider_unavailable`; provider failures are recorded as failed analyses and do not create placeholder results. The GapGPT adapter remains disabled until its exact API contract is verified.

## Operational notes

- Health/liveness: `GET /api/health/`
- PDF extraction and analysis execution use Celery workers and Redis.
- PostgreSQL is used by Docker Compose; SQLite remains available for local development.
- API and SMTP credentials belong only in the backend environment. Never expose them through `VITE_*` variables.
- DRF applies default anonymous and authenticated request throttles; tune them for the deployment.
