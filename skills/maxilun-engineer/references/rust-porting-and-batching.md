# Incremental Rust Porting, Differential Proof & Multicore Batching

Migrate hot paths and domain modules from dynamic or garbage-collected runtimes into Rust one isolated unit at a time. Never rewrite without a measured baseline, never change observed behavior during a port, and never declare a unit done until mechanical verification passes without weakened thresholds.

---

## 1. Measure Before Porting (Profile-First Discipline)

Speed-driven ports start with real runtime profiling on a representative workload, never guesswork:

1. **Reject high-overhead micro-ports**: Crossing a foreign-function boundary (N-API, PyO3, JNI, cgo, Magnus) costs tens to hundreds of nanoseconds per call plus marshaling. Moving a tiny function called inside an outer host loop often makes the caller slower than V8, JVM, or Go JIT execution.
2. **Detect already-compiled targets**: If the hotspot already runs native machine code (Numba, Cython, JAX JIT, C extensions), flag that before porting; rewriting machine code into Rust rarely recovers enough throughput to justify binding maintenance.
3. **Prefer coarse units or batched calls**: Either port the enclosing loop together with its leaf helpers, or expose a stateful batch interface that transfers the collection into Rust memory once.
4. **Skip profiling only for pure migration**: When the goal is eliminating a legacy runtime or consolidating into a static binary rather than raw latency, proceed directly to unit decomposition.

---

## 2. Unit Decomposition & Explicit End-State Contracts

Plan migration in dependency waves (pure leaf logic first, boundary adapters last) and separate units into three buckets before writing code:
- **Port candidates**: Pure computation, parsing, serialization, compression, matching, scoring, and deterministic state transitions.
- **Keep in host**: UI components, framework routing glue, editor integrations, or modules tightly coupled to dynamic host callbacks.
- **Blocked / unresolved**: Modules relying on ecosystem libraries with no mature Rust counterpart — surface the gap explicitly rather than silently hand-rolling a partial clone.

Lock the unit's **end state** with the owner before creating a crate:
- **`replace`**: Rust supersedes the original module; the legacy implementation is deleted once cutover finishes.
- **`bindings`**: Host callers continue invoking the Rust crate permanently through a stable FFI surface (`napi-rs`, `PyO3`, `magnus`, `jni`, `cgo`); treat binding types as public API.
- **`scaffold`**: Temporary bindings exist solely to verify equivalence during a multi-unit migration and are removed at whole-app lift.

Do not bridge exports whose observable contract depends on hidden ambient state (mutating global singletons, reading implicit environment variables, or accepting arbitrary host callbacks) until those inputs are passed explicitly.

---

## 3. Golden Characterization & Bug-Preserving Ports

Before writing Rust logic, record ground-truth behavior from the existing unit into a deterministic JSONL fixture (`cases.jsonl`):

1. **Harvest real traffic and tests**: Capture calls made by existing unit/integration suites plus edge-case inputs (empty collections, boundary numbers, Unicode edge cases, malformed payloads, and every explicit error branch).
2. **Capture all observable channels**: Record return values, thrown error types (and messages when callers match them), stdout/stderr output, and in-place argument mutations where the host language allows them.
3. **Preserve existing bugs during porting**: Reproduce legacy quirks verbatim so behavioral parity reaches 100%. Never mix a bug fix with a port — otherwise a regression cannot be distinguished from an intentional fix. Fix legacy bugs only in a separate follow-up change after the clean port passes its gate, documenting any expected fixture delta in `known-diffs.jsonl` with explicit user approval.
4. **Never edit recordings to turn failures green**: A mismatch between legacy output and Rust output indicates a bug in the Rust port unless the user explicitly approves an unavoidable representation limit (such as unpaired UTF-16 surrogates in UTF-8 strings).

---

## 4. Multicore Batching for Hot Loops

When a function executes repeatedly across a fixed dataset (ranking, filtering, scoring, text formatting):

1. **Ingest once, query many**: Build an immutable Rust index struct (`pub struct <Unit>Index`) that accepts the corpus once, pre-normalizes keys/masks/lookup tables, and retains ownership across queries.
2. **Parallelize inside Rust**: Fan queries across CPU cores with `rayon` inside the Rust boundary so the host crosses FFI once per query batch rather than once per item.
3. **Return compact indices for ranking**: When the caller only needs top-K ordering, return `Vec<u32>` item indices (sorted descending by score, ties preserved by original index order) and let the host map indices with a plain indexed loop rather than high-allocation helpers.
4. **Verify index parity**: Assert that the precomputed index produces identical item-by-item results and tie ordering against the single-item reference port before benchmarking.
5. **Measure end-to-end with marshaling**: Benchmark the caller invoking the Rust binding end-to-end against the host implementation; never ship a "speedup" port whose total wall time regresses after FFI serialization cost.

---

## 5. Shadow Rollout & Non-Loosened Verification Gate

Roll out high-risk units through a **shadow adapter** that keeps the exact host API:
- `shadow` mode (default): executes both implementations, returns the legacy result to callers, and logs structured mismatch telemetry without user-facing impact.
- `new` mode: serves the Rust result after shadow runs report zero unexpected divergences.
- `old` mode: instant kill-switch back to legacy code without redeploying.

Run the mechanical gate before marking any ported unit complete:
```bash
<python> "<skill-dir>/scripts/rust_port_gate.py" audit path/to/rust-crate --original path/to/legacy_file --run-cargo
<python> "<skill-dir>/scripts/rust_port_gate.py" diff path/to/cases.jsonl -- path/to/target/release/runner
```

A passing gate requires:
- Clean formatting (`cargo fmt -- --check`), zero Clippy warnings (`cargo clippy --all-targets -- -D warnings`), and passing Rust unit tests.
- Zero `unsafe` without a `// SAFETY:` justification, zero `todo!`/`unimplemented!`, and zero production `.unwrap()`/`.expect()`/`panic!` on fallible paths (use `// INFALLIBLE: <reason>` only for mathematically unreachable states).
- Every intentional error branch of the original exercised by a recorded failing case (returning `Err(...)`, never panicking).
- `N/N` differential parity on `cases.jsonl`. Whenever a relaxed comparison flag (such as `--float-tolerance`) is approved by the user, state the exact tolerance explicitly in the verification report.

