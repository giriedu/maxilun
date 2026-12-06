# Reactive Document-Relational Backends (Convex Patterns)

Production engineering standards for reactive document-relational backends (such as Convex) where TypeScript schemas, server queries, transactional mutations, and external actions share one runtime.

---

## 1. Function Boundaries & Strict Separation of Side Effects

Separate database logic cleanly by execution guarantee:

| Function Type | Guarantees | Allowed Work | Forbidden |
|---|---|---|---|
| **Query** | Deterministic, cached, automatically reactive | Indexed reads, pagination, authorization checks | Mutations, external `fetch`, non-deterministic `Date.now()` in cache keys |
| **Mutation** | ACID transactional, atomic retries | Validated reads/writes, scheduling background jobs (`ctx.scheduler.runAfter`) | Third-party HTTP calls, slow external I/O |
| **Action** | Non-transactional external I/O | Calling external APIs, webhooks, LLM inference, then writing results via `internalMutation` | Direct unvalidated `ctx.db` access |
| **Internal (`internal*`)** | Callable only from server code, crons, or schedulers | Privileged background writes, webhook ingestion, backfill chunks | Exposing directly as public client endpoints |

Keep thin handler wrappers in public modules and place reusable domain logic in plain TypeScript helper functions (`convex/model/*.ts`) so mutations and actions share one source of truth without cross-calling public endpoints unnecessarily.

---

## 2. Schema, Index-First Queries & Pagination

1. **Always Declare Strict Validators**: Define explicit table schemas in `schema.ts` and validate every public `args` and `returns` payload using schema validators (`v.object`, `v.id("table")`, `v.union`). Never accept untyped `v.any()` on public mutations.
2. **Ban Unindexed `.filter()` Scans on Growing Tables**: Never scan a full table with `.query("items").filter(...)` when an index can bound the read. Define compound indexes in `schema.ts` ordered **equality fields first → range/sort field last** and query via `.withIndex("by_org_status", q => q.eq("orgId", orgId).eq("status", "open"))`.
3. **Bound Every List Read**: Replace `.collect()` on unbounded collections with `.take(limit)` or cursor-based `.paginate(paginationOpts)` so reactive subscriptions never exceed read-byte or document limits as tables grow.
4. **Prevent Write Contention**: Avoid hot-spot counter documents updated by every user simultaneously; shard high-frequency counters or aggregate lazily via scheduled jobs.

---

## 3. Authorization & Multi-Tenant Invariants

- Resolve identity (`ctx.auth.getUserIdentity()`) inside every public query and mutation—never trust a client-supplied `userId` or `orgId` without verifying membership against the database.
- Enforce tenant isolation on every indexed read (`q.eq("orgId", membership.orgId)`) and verify document ownership before `ctx.db.patch` / `ctx.db.delete`.
- Route webhook receivers (`httpAction`) through constant-time cryptographic signature verification (`maxilun-sentinel`) and idempotent deduplication keys before invoking `internalMutation`.
