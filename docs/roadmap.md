---
title: Roadmap
---

# Roadmap

Status of the example repo. Note the branch situation: **`challenge`** (default) carries the worked CRUD app; **`main`** carries the earlier template-style state; semantic-release config targets `main`.

## Done (on `challenge`)

- [x] Product CRUD API + Beanie documents + validation + uniform error mapping.
- [x] Typer CLI (`fastapi-app`), typed settings, CORS origins.
- [x] Async pytest suite (CRUD, validation, 404s, DB-disconnect) with `asgi-lifespan` fixtures.
- [x] mypy (`mypy.ini`), ruff, coverage; Docker + Docker Compose; semantic-release + CHANGELOG.
- [x] CSED docs page set (`docs/`) + `zensical.toml` + Copilot instructions (this PR).

## Next

- [ ] Wire `tests.yaml`/`build.yaml` to `pull_request`/`push` triggers (today: `workflow_dispatch` only) and start MongoDB via Docker on the runner.
- [ ] Fix stale Docker tag paths in `build.yaml` (historical `ucm-cse-prg/fastapi-tutorial` → `ghcr.io/csed-ucm/fastapi-beanie-example`).
- [ ] Reconcile `requirements.txt` vs `uv.lock` (single source of truth: uv).
- [ ] Decide default branch: `main` vs `challenge` (release config + CI target `main`; docs conventions point to the default branch).

## Later

- [ ] Align layout with the modular template repo (`api/`, `documents/`, `models/` packages) if the org standardizes on it.
- [ ] Categories CRUD + pagination/search examples.

## Explicit boundaries

- Dev credentials in `docker-compose.yml` are placeholders (`root/changeme`) — never use outside local dev.
- No auth/authz in the example — add per project.
