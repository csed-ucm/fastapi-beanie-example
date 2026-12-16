---
title: Quick Start
---

# Quick Start

Five minutes to the running CRUD example. Requires **uv** and Python ≥ 3.13.

## Run

```bash
git clone https://github.com/csed-ucm/fastapi-beanie-example.git
cd fastapi-beanie-example
uv sync

# MongoDB via Docker Compose (also builds the app image):
docker-compose up --build
# or just MongoDB:
docker run -d -p 27017:27017 --name mongodb mongo

# Run the app (MongoDB at MONGODB_URL, default mongodb://localhost:27017):
uv run uvicorn app.app:app --reload
# or via the Typer CLI:
uv run fastapi-app --host 0.0.0.0 --port 8000 --mongodb mongodb://localhost:27017
```

Swagger UI: <http://localhost:8000/docs>.

## Try it

```bash
curl -X POST http://localhost:8000/products/ \
  -H 'Content-Type: application/json' \
  -d '{"name": "Widget", "price": 9.99, "category": "gadget"}'
curl http://localhost:8000/products/
```

## Test, lint, type-check

```bash
uv run pytest --cov=app    # full suite (asyncio auto)
uv run ruff check
uv run mypy app            # mypy.ini (strict flags) covers app + tests
```

## First success

`uv run pytest` green (CRUD + error-handling tests, `asgi-lifespan` fixtures), Swagger UI renders at `/docs`, and the `curl` POST returns the created product.
