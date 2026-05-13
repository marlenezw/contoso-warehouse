# Contoso Warehouse

Welcome to the public engineering docs for the **Contoso Inventory API** — the
multi-tenant REST + WebSocket service that lets retail and B2B customers track
stock across multiple warehouses in real time.

This site is the public source of truth that the [Contoso Sherpa](https://github.com/marlenezw/contoso-sherpa)
developer agent grounds against via **Bing Custom Grounding**.

## Documents

- [Inventory API PRD](inventory-api-prd.md) — 2026 product requirements,
  goals, non-goals, and performance targets.
- [Engineering Standards](engineering-standards.md) — label taxonomy,
  definition-of-done, priority rubric, and duplicate handling.

## Companion repos

- **Code:** [contoso-warehouse/inventory-api](https://github.com/marlenezw/contoso-warehouse/tree/main/inventory-api)
  — small Flask app + sample seed data.
- **Agent:** [marlenezw/contoso-sherpa](https://github.com/marlenezw/contoso-sherpa)
  — the hosted LangChain agent that reasons over this codebase and docs.
