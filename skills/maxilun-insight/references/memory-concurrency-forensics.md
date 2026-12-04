# Memory, Lock Contention & Concurrency Forensics

Diagnostic procedures for isolating memory growth, event-loop starvation, thread/pool deadlocks, and tail-latency spikes before proposing any code changes.

---

## 1. Heap & Memory Leak Triage (Before Editing Code)

Always capture two sequential snapshots spaced across identical request workloads (`N` warm-up requests -> Snapshot A -> `N` workload requests + forced GC -> Snapshot B):

| Runtime | Primary Capture Mechanism | Retaining-Path Clue to Look For |
|---|---|---|
| **Node.js / V8** | `--heap-prof` or Chrome DevTools Heap Snapshot comparison (`Summary` diff) | Unbounded `Map`/`Set` listener caches, unremoved `EventEmitter` subscriptions, timer closures holding large request buffers |
| **Python** | `tracemalloc.take_snapshot().compare_to(snap1, "lineno")` | Module-level LRU caches without `maxsize`, unclosed HTTP clients/cursors, reference cycles in `__del__` objects |
| **Go** | `pprof -http=:0 -diff_base heap1.pb.gz heap2.pb.gz` | Blocked goroutines pinned on unbuffered channels (`goroutine` profile showing > `N` parked stacks at the same `file:line`) |
| **Browser / WebGL** | Chrome Memory panel `Detached elements` + WebGL texture/program counts | Unmounted React Three Fiber geometries/materials without `.dispose()`, lingering GSAP `ScrollTrigger` instances, detached DOM nodes |

---

## 2. Database & Pool Contention Diagnosis

When p95/p99 endpoint latency spikes while CPU utilization stays low:

1. **Inspect Active Locks & Waiting Queries**:
   - PostgreSQL: query `pg_stat_activity` + `pg_locks` (`wait_event_type`, `wait_event`, `blocking_pids(pid)`) to distinguish row lock contention (`transactionid` / `tuple`) from missing indexes or `AccessExclusiveLock` DDL queues.
2. **Pool Exhaustion vs Query Slowness**:
   - Compare queue acquisition wait time against SQL execution time (`EXPLAIN (ANALYZE, BUFFERS)`): long pool acquire + fast SQL indicates connection leaks (unclosed transactions across HTTP calls or oversized per-transaction IO inside a transaction block).
3. **Async Event-Loop Starvation (Node/Python asyncio)**:
   - Measure event-loop lag (`monitorEventLoopDelay` / loop tick histogram); synchronous regex backtracking (ReDoS), large synchronous `JSON.parse` / cryptography without worker pools, or blocking disk I/O stalls all concurrent requests simultaneously.

---

## 3. Caller Blast Radius & Cut-List Discipline (`maxilun-knowledge-graph`)

Before recommending deletion or signature changes:
1. Run `kg_query("callsIn:<symbol>")` and `kg_query("importersOf:<file>")` to rank every caller.
2. Never add redundant downstream defensive guards if the upstream source produces corrupt values (`maxilun-engineer/references/root-cause-convergence.md`).
3. Output one prioritized table binding each finding to observed `file:line`, reproduction metric, root cause, and `[CONFIRMED]` / `[INFERRED]` certainty label.

