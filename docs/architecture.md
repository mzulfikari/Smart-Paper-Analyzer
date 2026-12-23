# System Architecture

## Runtime components

- **Vue 3 + Vite** serves the Persian RTL single-page application.
- **Django REST Framework** owns authentication, paper metadata, analysis records, and access control.
- **PostgreSQL** persists users, papers, and analysis results.
- **Redis** is shared by API and Celery; the broker uses database 0 and task results use database 1 by default.
- **Celery worker** performs PDF extraction and AI analysis outside the request/response cycle.
- **Gemini provider** receives extracted paper text and returns a structured JSON result validated by the analysis service.

## Paper-to-report lifecycle

```mermaid
flowchart TD
  A[User submits PDF or text] --> B[Authenticated Papers API]
  B --> C{Input type}
  C -->|PDF| D[Celery PDF extraction]
  C -->|Text| E[Persist supplied text]
  D --> F[Persist extracted text and page map]
  E --> G[Paper becomes ready]
  F --> G
  G --> H[Create Analysis with scope and detail level]
  H --> I[Celery analysis task]
  I --> J[Gemini provider]
  J --> K[Parse JSON response]
  K --> L[Validate five-section contract]
  L --> M[Persist report and completion status]
  M --> N[Frontend report and evidence view]
```

## Boundaries and invariants

1. Users may access only their own papers and analysis records.
2. API keys stay in the backend environment.
3. AI calls run in background tasks, not inside the upload request.
4. Provider output is validated before it is stored as a completed report.
5. The report schema keeps five stable top-level sections for compatibility.
6. Evidence page numbers are optional and must not be fabricated.
7. Abstract-only scope is explicit in the analysis record and report UI.
8. The requested detail level is persisted per analysis, rather than relying only on browser preferences.

## Frontend organization

The current frontend keeps route-level pages in `src/views`, shared UI in `src/components`, cross-cutting state in `src/composables`, and HTTP behavior in `src/services`. Shared pagination logic is centralized in `src/services/pagination.js`. This is an incremental foundation; a future feature-folder migration should preserve route names and API contracts.

## Operational notes

- Run database migrations after updating the backend.
- Rebuild/restart backend and Celery worker after changing Python dependencies or settings.
- Inspect backend and worker logs when a task remains pending or fails.
- A successful TCP connection to the provider host does not guarantee that the provider API request is permitted by the active network route.
