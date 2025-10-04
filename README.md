# Dementia Screening (SIH25226)

A production-oriented monorepo for a web-based early-stage dementia screening app. Frontend (Next.js/TS), Backend (FastAPI), ML pipeline, and infra. Local demo via docker-compose up.

Quick start
- Copy .env.example to .env (optional for local dev; compose uses .env.example by default)
- docker-compose up --build
- Open http://localhost:3000 (web) and http://localhost:8000/docs (API)

Repo layout
- /app/frontend: Next.js PWA, task flow, results, i18n stubs
- /app/backend: FastAPI app, routers, models, services, worker
- /app/ml: training scripts, feature defs, model registry
- /infra: Dockerfiles, alembic
- /scripts: seeding and mock generation
- /tests: unit tests (pytest), e2e skeleton (Playwright)
- /models: artifacts and registry.json (demo included)
- /docs: MODEL_CARD.md, PRIVACY.md

Demo mode
- By default DEMO_MODE=true (see .env.example). Scoring uses lightweight deterministic logic and demo artifacts to avoid heavy downloads. Training script can generate tiny toy artifacts.

Next steps
- See /docs/MODEL_CARD.md and /docs/PRIVACY.md
- For real feature extraction, set DEMO_MODE=false and configure model downloads.
