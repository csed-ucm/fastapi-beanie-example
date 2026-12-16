---
title: FastAPI Beanie Example
short_description: Fully worked FastAPI + Beanie (MongoDB) CRUD example — API, Typer CLI, Docker, mypy, pytest, semantic-release
status: Active CSED example; worked CRUD app on default branch (challenge)
stack: Python 3.13, FastAPI (standard), Beanie + Motor, Typer, Pydantic v2/settings, uv, mypy, pytest, ruff, python-semantic-release, Docker Compose
links:
  - Site: https://csed-ucm.github.io/fastapi-beanie-example/
  - Repo: https://github.com/csed-ucm/fastapi-beanie-example
  - Wiki: https://github.com/csed-ucm/fastapi-beanie-example/wiki
  - CI: https://github.com/csed-ucm/fastapi-beanie-example/actions
tags:
  - fastapi
  - beanie
  - mongodb
  - example
  - crud
---

# FastAPI Beanie Example

**example** — the fully worked companion of the [FastAPI Beanie Template](https://csed-ucm.github.io/fastapi-beanie-template/): a complete async **product CRUD** service showing the whole loop — Beanie documents, typed schemas, actions, error handling, Typer CLI, Docker Compose, tests, and automated releases.

## What it is

- **REST API**: `GET /products/`, `GET /products/{id}`, `POST /products/`, `PATCH /products/{id}`, `DELETE /products/{id}` — Swagger UI at `/docs`.
- **Typer CLI** (`app/cli.py` → `fastapi-app`) — start the server with typed options (host, port, reload, MongoDB URL/db, CORS origins).
- **Beanie + Motor** — async MongoDB; lifecycle in `app/mongo.py` (`init_mongo()`), started by the FastAPI lifespan.
- **Flat, readable layout** — `app/api.py` (routers), `actions.py` (logic), `documents.py` (Beanie docs), `models.py` (Pydantic domain), `schemas.py` (DTOs), `dependencies.py`, `exceptions.py`, `config.py` (pydantic-settings).
- **Quality + release** — mypy (`mypy.ini`, strict flags), ruff, pytest (+asyncio, coverage), python-semantic-release.

## What it is not

Not a template skeleton: the [template repo](https://csed-ucm.github.io/fastapi-beanie-template/) is the minimal starting point; this repo is the worked implementation to read and copy patterns from (validation rules, error decorators, test fixtures, CLI options).

## Status

`challenge` (default) carries the worked CRUD app; `main` carries the earlier template-style state. Release config targets `main` (`[tool.semantic_release] branch = "main"`); CI workflows are manual (`workflow_dispatch`) on the default branch. See [Roadmap](roadmap.md).

## Owner

CSED (UC Merced). Example changes are proposed as ADRs via [Discussions](https://github.com/csed-ucm/fastapi-beanie-example/discussions).

## Links

- Docs pages: [Quick Start](quickstart.md) · [Architecture](architecture.md) · [Infrastructure](infrastructure.md) · [Features](features.md) · [Problem](problem.md) · [User Stories](user-stories.md) · [Use Cases](use-cases.md) · [Diagrams](diagrams.md) · [ADRs](adr/index.md) · [Roadmap](roadmap.md)
- [Docs site](https://csed-ucm.github.io/fastapi-beanie-example/) · [Repository](https://github.com/csed-ucm/fastapi-beanie-example) · [Wiki](https://github.com/csed-ucm/fastapi-beanie-example/wiki) · [Discussions](https://github.com/csed-ucm/fastapi-beanie-example/discussions)
