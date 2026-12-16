---
title: ADRs
---

# Architecture Decision Records (ADRs)

ADR proposals and acceptances happen in **GitHub Discussions** (category **ADRs**), following the CSED convention: a proposal discussion carries a MADR-style body (Context / Decision / Consequences) with status `proposed`; once accepted, the ADR is materialized into `docs/adr/NNNN-slug.md` by the CSED `scripts/adr-sync.py` tool (see [kb](https://github.com/csed-ucm/kb)).

**`docs/adr/` is generated content — never hand-edit ADR files.** Edit via the Discussion, or run the sync script.

## Proposed

| Status | Topic |
|--------|-------|
| **proposed** | Flat module layout (`api.py`, `actions.py`, `documents.py`, ...) vs. the modular package layout used by the template repo. |
| **proposed** | Workflow triggers: manual `workflow_dispatch` only vs. automated on PR/push (current state + fix). |
| **proposed** | Docker image naming: `ghcr.io/csed-ucm/fastapi-beanie-example` vs. the historical `ucm-cse-prg/fastapi-tutorial` path. |

> **Note:** proposal discussions are pending — the repository currently has no **ADRs** discussion category enabled (Settings → Discussions → categories). Once enabled, discussions will be created here and linked from this page.
