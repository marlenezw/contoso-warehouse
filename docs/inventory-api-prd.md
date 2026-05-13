# Contoso Inventory API — Product Requirements Document (PRD)

**Status:** Active · **Last updated:** 2026 Q1 · **Owner:** Product

The Contoso Inventory API is the multi-tenant REST + WebSocket service that lets
retail and B2B customers track stock across multiple warehouses in real time
and reconcile it against their system of record.

---

## Goals (2026)

1. **Real-time accuracy.** Stock counts in Contoso should reflect customer ground
   truth within one second. (See OKR O2.)
2. **Fast onboarding.** A new customer with no prior Contoso experience should
   reach a working integration within a single afternoon. (See OKR O1.)
3. **Predictable reliability.** Customers should be able to plan operations
   against documented SLAs. (See OKR O3.)
4. **Partner-ready.** Every public surface should be documented in OpenAPI and
   stable enough for partners to build against without breakage. (See OKR O4.)

## Non-goals

- We are **not** building a forecasting / demand planning product in 2026.
  Issues that ask for forecasting belong in `out-of-scope` and should be
  closed with a pointer to the partner ecosystem.
- We are **not** building a customer-facing web UI for inventory management.
  Contoso is API-first; partner integrations own the UX surface.

---

## Functional requirements

### F1. Multi-warehouse stock tracking
- A customer can register N warehouses (currently capped at 50; will be
  raised to 500 in Q2).
- Each SKU has an independent count per warehouse.
- Aggregate counts across warehouses are computed on read and must match the
  sum within ±0.05%.

### F2. Real-time sync
- Customers stream stock movements over a persistent WebSocket connection.
- The API also accepts batch CSV imports up to 250 MB for backfill.
- Conflict resolution is **last-writer-wins by server timestamp**. Idempotency
  keys are mandatory for all writes.

### F3. Reconciliation
- Customers can request a reconciliation report comparing Contoso's view to a
  snapshot they upload. The report flags drift per SKU per warehouse.
- Reconciliation runs are auditable: every run is retained for 365 days.

### F4. Rate limiting and quotas
- Free tier: 60 requests/min per workspace.
- Paid tiers: documented in the pricing page; enforced via leaky-bucket
  algorithm at the edge.
- All rate-limit responses MUST include `Retry-After` and `X-RateLimit-Reset`
  headers. (Several open issues note these are sometimes missing — those are
  priority bugs.)

### F5. SDK and quickstarts
- Officially supported SDKs: Python, Node.js, Go.
- Each SDK ships with a 5-line "hello world" example that performs auth + one
  read + one write.

---

## Performance targets

| Metric | Target | Current |
|--------|--------|---------|
| p50 sync latency | ≤ 200 ms | ~900 ms |
| p95 sync latency | ≤ 800 ms | ~3.2 s |
| Cold-start of WebSocket session | ≤ 1 s | ~2.4 s |
| Batch import (250 MB) end-to-end | ≤ 5 min | ~12 min |

Performance issues that block these targets are **P0** by default.

---

## Out of scope for 2026

- Demand forecasting
- Customer-facing UI
- On-premises deployment
- Sub-warehouse "bin location" tracking (revisit in 2027)
