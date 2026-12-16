---
title: Use Cases
---

# Use Cases

## UC1 — Main flow: manage products over the API (happy path)

1. Developer starts the stack (`docker-compose up --build` or `uv run fastapi-app`).
2. `POST /products/` with a valid product (name regex, price within bounds, ends `.99`).
3. `GET /products/` lists products; `GET /products/{id}` retrieves one; `PATCH`, `DELETE` update/remove.
4. Swagger UI at `/docs` for exploration.

```mermaid
sequenceDiagram
    participant C as Client / curl
    participant A as api.py router
    participant D as dependencies.py (DI + error decorator)
    participant X as actions.py
    participant B as MongoDB (Beanie)
    C->>A: POST /products/ (schema-validated)
    A->>D: call
    D->>X: create_product
    X->>B: insert Document
    B-->>X: saved document
    X-->>A: response (schema)
    A-->>C: 201 + product
```

## UC2 — Alternate: invalid input rejected

Client sends a negative price / invalid name / price not ending `.99` → schema/model validation returns **422** before any DB write; the API stays consistent (see [Features](features.md)).

## UC3 — Alternate: missing resource

`GET /products/{nonexistent}` → `NotFound` → mapped by `dependencies.py` to **404** with a clean JSON error.

## UC4 — Alternate: database unavailable

MongoDB disconnects mid-request → `InternalServerError` (or transport error) mapped to **500**; tests simulate this to verify error responses (no raw stack traces).

## UC5 — Alternate: start via CLI

`uv run fastapi-app --host 0.0.0.0 --port 8000 --mongodb mongodb://localhost:27017` boots the same app with CORS origins from config.
