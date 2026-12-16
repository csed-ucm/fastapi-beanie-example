---
title: Diagrams
---

# Diagrams

Gallery of Mermaid sources. Text descriptions live in [Architecture](architecture.md) and [Use Cases](use-cases.md).

## Request path

```mermaid
flowchart LR
    REQ[HTTP request] --> A[api.py router]
    A --> D[dependencies.py: DI + error decorator]
    D --> X[actions.py]
    X --> DOC[documents.py: Beanie]
    DOC --> DB[(MongoDB)]
    X --> SCH[schemas.py]
    SCH --> RES[HTTP response]
    ERR[exceptions.py] --> D
```

## Run/deploy topology

```mermaid
flowchart LR
    subgraph Local
        CLI[uv run fastapi-app]
        UV[uv run uvicorn app.app:app]
    end
    subgraph Docker
        APP2[app container :8000]
        MONGO[(mongo :27017<br/>root/changeme dev creds)]
    end
    subgraph CI["GitHub Actions (manual workflow_dispatch)"]
        TESTS[pytest · ruff · mypy]
        REL[semantic-release + GHCR image]
    end
    CLI --> APP2
    UV --> APP2
    APP2 --> MONGO
    APP2 --> TESTS
    REL --> GHCR[(ghcr.io)]
```
