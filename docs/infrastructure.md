---
title: Infrastructure
---

# Infrastructure

## CI/CD (GitHub Actions, `ubuntu-latest`)

- **`.github/workflows/tests.yaml`** — on `workflow_dispatch` only: starts MongoDB (`supercharge/mongodb-github-action`), `astral-sh/setup-uv`, `uv sync --all-extras --dev`, `uv run pytest`, `uv run ruff check`, `uv run mypy app`.
- **`.github/workflows/build.yaml`** — on `workflow_dispatch` only: *release* job runs `python-semantic-release` (`GITHUB_TOKEN`) and publishes to GitHub Releases; *docker* job builds and pushes a GHCR image.

## Runtime

- **Dev:** `uv run uvicorn app.app:app --reload` (or `docker-compose up --build`: app :8000 + MongoDB :27017, `MONGODB_URL=mongodb://root:changeme@mongodb:27017`).
- **Config:** env / `.env` via `app/config.py` (`MONGODB_URL`, `DB_NAME`, `HOST`, `PORT`, `RELOAD`, `ORIGINS`).
- **Docker:** `Dockerfile` (app) + `docker-compose.yml` (mongo + app on a shared network; root credentials are dev-only placeholders).

## Quality gates

| Check | Command | CI |
|---|---|---|
| Tests | `uv run pytest --cov=app` | tests.yaml |
| Lint | `uv run ruff check` | tests.yaml |
| Types | `uv run mypy app` (mypy.ini: strict flags, app + tests) | tests.yaml |
| Release | python-semantic-release (conventional commits; `major_on_zero=true`) | build.yaml |

## Notes / known wrinkles

- Workflows are manual-only (`workflow_dispatch`) — no automatic CI on push/PR in this repo (unlike the template repo).
- Docker tag lines in `build.yaml` still reference the historical `ucm-cse-prg/fastapi-tutorial` path (commented-out + active `ghcr.io/ucm-cse-prg/fastapi-tutorial:…`) — stale vs. `ghcr.io/csed-ucm/fastapi-beanie-example`; fix before relying on the image.
- The README coveralls badge pointed at another repo (`ucm-cse-prg/fastapi-tutorial`) and was dropped in the thin README rewrite.
- `requirements.txt` and `uv.lock` both exist (legacy + uv-managed); `uv sync` is the supported path.
