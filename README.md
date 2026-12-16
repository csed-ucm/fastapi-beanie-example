# FastAPI Beanie Example

**Fully worked FastAPI + Beanie (MongoDB) example** — async product CRUD (REST API + Typer CLI), Docker Compose, mypy, pytest, ruff, semantic-release. The complete version of the [fastapi-beanie-template](https://csed-ucm.github.io/fastapi-beanie-template/): copy the patterns, not just the skeleton.

**Status:** maintained CSED example; default branch `challenge` (course challenge variant) carries the worked CRUD app. README stays thin — see [Docs](#docs).

## Use this example

```bash
git clone https://github.com/csed-ucm/fastapi-beanie-example.git
cd fastapi-beanie-example
uv sync                       # Python ≥ 3.13
docker-compose up --build     # app :8000 + MongoDB (or start MongoDB yourself)
uv run fastapi-app --help     # Typer CLI (start-server)
uv run uvicorn app.app:app --reload   # or run directly
```

Swagger UI: <http://localhost:8000/docs>.

## Documentation

- **Docs site:** <https://csed-ucm.github.io/fastapi-beanie-example/> (Zensical)
- **Docs pages:** [Quick Start](docs/quickstart.md) · [Architecture](docs/architecture.md) · [Infrastructure](docs/infrastructure.md) · [Features](docs/features.md) · [Problem](docs/problem.md) · [User Stories](docs/user-stories.md) · [Use Cases](docs/use-cases.md) · [Diagrams](docs/diagrams.md) · [ADRs](docs/adr/index.md) · [Roadmap](docs/roadmap.md)
- **Wiki:** <https://github.com/csed-ucm/fastapi-beanie-example/wiki>
- **Discussions:** <https://github.com/csed-ucm/fastapi-beanie-example/discussions> — ADR proposals/acceptance (category *ADRs*)

## Conventions (CSED)

- Use this as the *complete* reference; start new services from the **template** repo.
- Follow the [CSED kb templates](https://github.com/csed-ucm/kb/templates/) for docs, ADRs, and Copilot instructions.
- Do not duplicate project info into this README — it stays thin; put detail in `docs/`.
