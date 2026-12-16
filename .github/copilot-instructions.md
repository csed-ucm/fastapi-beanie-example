# FastAPI Beanie Example — Copilot Instructions

> Example repo. Content is fact-based: the worked CRUD app lives on the default branch `challenge`; `main` carries the earlier template state.

## Sources of truth (read before proposing changes)

*   **Docs site:** [`docs/index.md`](../docs/index.md) and the page set under `docs/` (rendered by Zensical → <https://csed-ucm.github.io/fastapi-beanie-example/>).
*   **ADRs:** [`docs/adr/index.md`](../docs/adr/index.md) — MADR format; **read before proposing architecture changes**; decisions are proposed/accepted in GitHub Discussions (category *ADRs*), then materialized via `scripts/adr-sync.py` (in [kb](https://github.com/csed-ucm/kb)).

## Rules

*   **Anti-reinvention rule:** adopt best-of-breed open tools per modality (Docling, GROBID, Trafilatura, WhisperX, Monolith, …) as dependencies — never rebuild an engine. Build only the thin contract layer; external tools are replaceable surfaces.
*   Do **not** duplicate project info into the README — it stays thin; point to `docs/`.
*   New ADR: create a Discussion (MADR template, status `proposed`); after acceptance run `scripts/adr-sync.py pull`. Never hand-edit `docs/adr/`.
*   Diagrams: Mermaid; keep sources in `docs/`.

## Example-specific notes

*   **Default branch is `challenge`** (the worked CRUD app); `main` holds an earlier template-style state, and `[tool.semantic_release] branch = "main"`. Don't assume `main` == current state — check the branch before describing behavior.
*   **uv + Python ≥ 3.13**: no ad-hoc `pip install`; use `uv add` / `pyproject.toml` + `uv lock`. Prefer `uv.lock` over legacy `requirements.txt`.
*   **Flat module layout** is the example's convention: `app/api.py` (thin routers), `app/actions.py` (logic), `app/documents.py` (Beanie), `app/models.py` (domain), `app/schemas.py` (I/O), `app/dependencies.py` (DI + error decorator), `app/exceptions.py`, `app/config.py` (pydantic-settings), `app/cli.py` (Typer `fastapi-app`), `app/mongo.py` (lifecycle).
*   **CI is manual-only** (`workflow_dispatch` in both workflows) — do not claim automatic CI on push/PR.
*   **Docker tag paths in `build.yaml` are stale** (`ucm-cse-prg/fastapi-tutorial`) — flag, don't copy.
*   **Validation is the teaching point**: model/schema constraints (price bounds, name regex, `.99` prices), domain exceptions, one 404/500 mapping — keep tests for error paths alongside happy paths.
*   **Dev credentials in docker-compose are placeholders** (`root/changeme`) — never use outside local dev.
*   **Do NOT touch source files** (`app/`, `tests/`, `pyproject.toml`, `mypy.ini`) for docs tasks; docs-only changes are `docs/`, `README.md`, `zensical.toml`, `.github/copilot-instructions.md`.

## Build, test, lint

```bash
uv sync
docker-compose up --build          # app :8000 + MongoDB
uv run pytest --cov=app            # full async suite (asyncio_mode auto)
uv run ruff check
uv run mypy app                    # mypy.ini covers app + tests
uv run fastapi-app --help          # Typer CLI (start-server)
```

## Git workflow

Conventional commits (`docs:`, `feat:`, `fix:` …), ≤80-char subject. PRs required into the default branch (org ruleset); merge only via PR. Releases are cut by semantic-release from conventional commits.
