---
title: Architecture
---

# Architecture

C4-style view: browser/curl/CLI → FastAPI (routers → actions) → Beanie documents → MongoDB; errors flow through a dependency-injected decorator.

```mermaid
flowchart LR
    subgraph Client
        CURL[HTTP client / Swagger UI]
        CLI[Typer CLI: fastapi-app]
    end
    subgraph App["app/ — FastAPI + Beanie"]
        API[api.py — /products router]
        DEP[dependencies.py<br/>error handler decorator]
        ACT[actions.py — CRUD logic]
        DOC[documents.py — Beanie Documents]
        MOD[models.py — Pydantic models]
        SCH[schemas.py — request/response]
        CFG[config.py — pydantic-settings]
        MNG[mongo.py — init_mongo lifecycle]
        EXC[exceptions.py — NotFound, InternalServerError]
    end
    DB[(MongoDB)]

    CURL --> API
    CLI --> API
    API --> DEP
    API --> ACT
    API --> SCH
    ACT --> DOC
    DOC --> DB
    DEP --> EXC
    MOD --> DOC
    API --> CFG
    MNG --> DB
```

## Module map (flat layout — the example's convention)

| Module | Purpose |
|---|---|
| `app/api.py` | FastAPI router — `/products` CRUD endpoints |
| `app/actions.py` | business logic (create/read/update/delete, validation) |
| `app/cli.py` | Typer app (`fastapi-app` console script): `start_server` with typed options |
| `app/config.py` | settings via pydantic-settings (env / `.env`): `mongodb_url`, `db_name`, `host`, `port`, `reload`, CORS `origins` |
| `app/dependencies.py` | dependency injection + error-handling decorator mapping exceptions → HTTP responses |
| `app/documents.py` | Beanie `Document` classes (product/category collections) |
| `app/exceptions.py` | custom exceptions (e.g. `NotFound`, `InternalServerError`) |
| `app/models.py` | Pydantic domain models (`Product`, `Category`) |
| `app/schemas.py` | request/response schemas for the API |
| `app/mongo.py` | `init_mongo()` — async MongoDB connection + Beanie init |

## Key design points

- **Async MongoDB** via Beanie over Motor; lifespan in `app/app.py` calls `init_mongo()` on startup.
- **Routers stay thin** — endpoints delegate to `actions.py`; validation in schemas/models (e.g. price bounds, name regex, prices ending `.99`).
- **Uniform error mapping** — `dependencies.py` decorator turns domain exceptions into consistent HTTP errors (404/500 etc.).
- **Typed config & CLI** — pydantic-settings + Typer options mirror each other; CORS origins configurable.

## Data flow

Request → `api.py` → (decorator/DI) → `actions.py` → `documents.py` (Beanie) → MongoDB; response shaped by `schemas.py`. CLI (`app/cli.py`) boots the same app via uvicorn.
