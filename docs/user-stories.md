---
title: User Stories
---

# User Stories

Epics → stories in *As a / I want / So that* form.

## E1 — Developer: copy a complete pattern

- **As a** developer, **I want** a worked CRUD service (API + CLI + tests + Docker), **so that** I can imitate the conventions instead of guessing from a skeleton.
- **As a** developer, **I want** validation and error handling shown end-to-end, **so that** my service behaves predictably on bad input.

**Acceptance:** `uv sync && uv run pytest` green; the documented `curl` CRUD sequence works against `docker-compose up`.

## E2 — Developer: operate the service

- **As a** developer, **I want** a Typer CLI to start the server with typed options, **so that** I don't hand-craft uvicorn commands with env vars.
- **As a** developer, **I want** typed settings from env/`.env`, **so that** deployment differs by environment not code.

## E3 — Maintainer: quality gates

- **As a** maintainer, **I want** mypy/ruff/pytest defined (`mypy.ini`, pyproject), **so that** contributions meet the same bar.
- **As a** maintainer, **I want** semantic-release to cut versions from conventional commits, **so that** releasing stays mechanical.

## E4 — Maintainer: CSED-standard docs

- **As a** maintainer, **I want** the `docs/` page set and ADR-via-Discussions flow (CSED standard), **so that** this example reads like the rest of the org.
