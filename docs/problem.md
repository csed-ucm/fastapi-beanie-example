---
title: Problem
---

# Problem

## What this example solves

CSED projects need a **worked reference** for the async FastAPI + MongoDB pattern, not just a skeleton. A template can show *where* code goes; an example shows *how* a complete feature behaves — endpoints, validation rules, error mapping, CLI wiring, Docker, tests.

## Why a product CRUD?

A tiny, well-understood domain (products/categories) lets readers focus on the **architecture** (router → action → document, async lifecycle, typed config) and the **quality habits** (validation via models/schemas, domain exceptions, one error-mapping decorator, coverage of error paths in tests) — all of which transfer directly to grader/data services.

## The gap it fills

- **Templates alone aren't enough** — the sibling [template repo](https://csed-ucm.github.io/fastapi-beanie-template/) is the minimal skeleton; this repo shows the filled-in pattern to imitate.
- **Teaching/challenge heritage** — the default branch (`challenge`) grew from a course exercise (originally forked from `ucm-cse-prg/fastapi-tutorial`); it carries the worked solution, test suite, and release config.
- **Convergence** — with the CSED standardization drive, its docs now follow the same page set and ADR-via-Discussions conventions as every other repo, so reading it costs nothing extra.

## Honest status

Some legacy baggage remains (manual-only workflows, stale Docker tag paths, dual lockfile/requirements) — documented in [Infrastructure](infrastructure.md) and tracked on the [Roadmap](roadmap.md).
