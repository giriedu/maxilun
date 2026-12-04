# Root-Cause Convergence, State Invariants & Concurrency Discipline

How to locate the convergence point of a fault, fix broken invariants at their source, and guard against split-brain writes, race conditions, and cancellation leaks.

---

## 1. Find the Root-Cause Convergence Point

Never patch downstream callers with repetitive `if (!x) return` workarounds when corrupted or malformed state originates upstream:

1. **Trace data origin upstream**: Use `maxilun-knowledge-graph` (`callsIn:` / `defOf:`) to follow invalid values backward to the first boundary where the invariant breaks.
2. **Name the broken invariant**: State explicitly what contract failed (unparsed external input, torn write without transaction, missing timezone normalization, stale cache invalidation, or unsynchronized retry).
3. **Fix at the earliest single boundary**: Parse, normalize, and enforce invariants once at ingress/storage boundaries so every downstream consumer receives valid domain types.

---

## 2. State Machines, Idempotency & Torn-Write Prevention

- **Explicit Monotonic State Transitions**: Encode allowed transitions in one server-side transition table (`pending -> paid | expired`, never arbitrary boolean flag permutations like `isPaid && isCancelled`). Update rows conditionally with `WHERE id = $1 AND status = $expected_from` so concurrent transitions fail atomically (`0 rows updated`) rather than overwriting each other.
- **Idempotency Keys on Mutating Workflows**: Require caller-supplied `Idempotency-Key` headers for payment/webhook/provision actions, persist `(scope, key, request_hash, response_snapshot)` inside the same transaction or pre-commit lock table, and reject mismatched payload reuse (`422` / `409`).
- **Transactional Outbox over Dual-Writes**: Never call an external webhook/queue inside the open DB commit boundary or after commit without recovery; write outbox rows atomically in the DB transaction and dispatch via a worker.

---

## 3. Structured Concurrency, Deadlines & Resource Cleanup

1. **Bounded Timeouts Everywhere**: Pass explicit `AbortSignal` / `context.Context` / timeout deadlines into every outbound HTTP, DB, and subprocess call. Never rely on library infinite defaults.
2. **Cancel Child Work on Client Disconnect**: Propagate request cancellation signals down async fan-out (`Promise.all` with `AbortController`, Python `asyncio.TaskGroup`, Go `errgroup.WithContext`) so abandoned requests do not exhaust pools.
3. **Explicit Owner-Scoped Cleanup**: Pair every timer, stream reader, file handle, or subscription with unconditional teardown (`try/finally`, `defer`, `AbortController`).

---

## 4. Deterministic Regression Test Invariants

Every bug fix ships with one regression test:
1. **Reproduce before editing (Red)**: Add a focused test failing on the exact pre-fix defect.
2. **Prove after minimal edit (Green)**: Run the test + impacted consumers (`callsIn:`) to confirm exit code `0`.
3. **Zero arbitrary sleeps**: Wait on resolved promises, channels, events, or finite poll predicates instead of fixed `sleep(ms)` timers.
