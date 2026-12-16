---
title: Features
---

# Features

Capability inventory of the worked example. Status: **implemented** (on `challenge`), **convention** (copy for new services), or **target** (roadmap).

## Implemented

- **Product CRUD API** — `GET /products/`, `GET /products/{id}`, `POST /products/`, `PATCH /products/{id}`, `DELETE /products/{id}`; interactive Swagger UI at `/docs`.
- **Beanie async documents** — `app/documents.py` (product/category collections) with typed Pydantic models (`app/models.py`).
- **Validation** — schema/model constraints: price min/max bounds, name regex (no spaces), prices ending in `.99`; invalid input → 422.
- **Uniform error handling** — `app/exceptions.py` + `app/dependencies.py` decorator: `NotFound` → 404, DB disconnect → 500 with clean error responses.
- **Typer CLI** — `fastapi-app` console script (`app/cli.py`): `start_server` with host/port/reload/mongodb-url/db-name/origins options.
- **Config-driven settings** — pydantic-settings (`app/config.py`); env/`.env`.
- **Async tests** — pytest-asyncio (`asyncio_mode=auto`), `asgi-lifespan` fixtures, `conftest.py`; suite covers CRUD, validation, bulk ops, 404s, and DB-disconnect errors.
- **Tooling** — mypy (`mypy.ini`), ruff, coverage; **Docker Compose** dev stack; **semantic-release** (version from `pyproject.toml`, `major_on_zero`).
- **Changelog** — `CHANGELOG.md` maintained by semantic-release.

## Convention (for new services)

- Thin routers + `actions.py` logic; documents vs models vs schemas separation (see [Architecture](architecture.md)).
- Domain exceptions + one error-mapping decorator; typed settings; CLI parity with the API.
- Tests that assert both happy paths and error cases (validation, missing resources, DB failure).

## Target

- See [Roadmap](roadmap.md) — modernize workflow triggers + Docker tag paths, optionally align with the template repo layout.
