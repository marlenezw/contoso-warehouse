# Contoso Engineering Standards

*This document defines the shared conventions every Contoso engineering team
follows. Sherpa uses this document when triaging issues, suggesting labels,
and assessing whether a PR is ready to merge.*

---

## Label taxonomy

Every issue should carry **exactly one** `area:*` label, **exactly one**
`type:*` label, and **exactly one** `priority:*` label. Optional secondary
labels are listed below.

### `area:*` (mandatory, exactly one)

| Label | Meaning |
|-------|---------|
| `area:onboarding` | Signup, first-call, quickstarts, SDKs first-run |
| `area:sync` | Real-time sync, WebSocket, idempotency, conflict resolution |
| `area:reliability` | Uptime, incident response, error budgets, SLOs |
| `area:performance` | Latency, throughput, resource utilization |
| `area:observability` | Logging, metrics, tracing, dashboards, alerts |
| `area:incident` | Live incidents, post-mortems, on-call docs |
| `area:docs` | API reference, guides, conceptual docs |
| `area:sdk` | Official client libraries (Python, Node.js, Go) |
| `area:integrations` | Partner integrations, marketplace listings |
| `area:openapi` | OpenAPI spec accuracy and coverage |
| `area:partners` | Partner ecosystem, certification program |
| `area:billing` | Plans, quotas, invoicing |
| `area:auth` | API keys, OAuth, RBAC |
| `area:infra` | Internal infrastructure, CI/CD, build, deploy |

### `type:*` (mandatory, exactly one)

| Label | Meaning |
|-------|---------|
| `type:bug` | Something is broken or behaves contrary to documentation |
| `type:feature` | New capability or enhancement |
| `type:tech-debt` | Refactor, cleanup, deprecation |
| `type:docs` | Pure documentation work |
| `type:question` | Customer or internal question; not a code change |

### `priority:*` (mandatory, exactly one)

| Label | Definition |
|-------|------------|
| `priority:P0` | Customer-impacting outage or data loss. Drop everything. |
| `priority:P1` | Blocks an OKR or a paying customer in production. Same-sprint. |
| `priority:P2` | Should be done this quarter. |
| `priority:P3` | Backlog; only pick up if it ladders to an OKR opportunistically. |

### Optional secondary labels

- `good-first-issue` — scoped well enough for a new hire's first week
- `needs-repro` — a reported bug missing reproduction steps
- `needs-design` — requires a design doc before implementation
- `out-of-scope` — explicitly outside 2026 product scope (see PRD)
- `nice-to-have` — does not ladder to any OKR
- `tech-debt` — internal-only improvement

---

## Definition of done

A PR is mergeable only when **all** of the following are true:

1. **Tests.** New behavior is covered by automated tests. Pure refactors are
   covered by existing tests.
2. **OpenAPI.** Any change to a public endpoint updates the OpenAPI spec in
   the same PR.
3. **Docs.** Customer-visible changes update the relevant docs page in the
   same PR.
4. **Linked issue.** The PR description links the issue it closes (e.g.
   `Closes #1234`). Trivial chore PRs may omit this.
5. **Observability.** New code paths emit at least one log line and one metric.
6. **Backward compatibility.** Breaking API changes are forbidden outside a
   major-version bump and must follow the deprecation policy.

---

## Priority guidance

When Sherpa triages an issue, it should apply priority using this rubric in
order:

1. If the issue describes **data loss** or a **production outage** → P0.
2. If the issue **blocks a 2026 OKR Key Result** (cite which) → P1.
3. If a **paying customer** is currently affected → P1.
4. If the issue is on the **current quarter roadmap** → P2.
5. Otherwise → P3, and label `nice-to-have` if it does not ladder up at all.

---

## Duplicate handling

Before closing as duplicate, Sherpa should:

1. Search the repo for issues with overlapping titles or labels.
2. Confirm the existing issue is open and recent (≤ 6 months old).
3. Suggest closing the newer issue with a comment pointing to the older one.
4. Never auto-close — always propose and let a human confirm.
