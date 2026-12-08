# Rust Desktop & Systems Migration Bridge

Deterministic protocol for migrating performance-critical utilities, Tauri backend commands, native CLI tools, and legacy desktop components to Rust with differential behavioral proof.

> **Full Polyglot Rust Porting Suite**: For incremental hot-path porting, multicore loop batching, whole-app rewrites, spec-first Rust CLIs, and 11-language semantic traps, load the canonical references in `maxilun-engineer`:
> - `../../maxilun-engineer/references/rust-porting-and-batching.md`
> - `../../maxilun-engineer/references/rust-whole-app-and-spec-cli.md`
> - `../../maxilun-engineer/references/rust-polyglot-traps.md`
> - Executable gate: `<python> "<skill-dir>/../maxilun-engineer/scripts/rust_port_gate.py"`

---

## 1. Behavior-Proving Migration Loop

Rewriting native utilities without differential verification introduces silent regressions. Keep behavior proven before cutover:

```text
[Legacy Utility] ──> [1. Capture Golden Cases] ──> cases.jsonl (args, stdin, stdout, exit)
                                                       │
[Rust Binary]    ──> [2. rust_port_gate.py diff] <─────┘
                        │
                        ├── N/N exact match + audit PASS ──> [3. Verified Cutover]
                        └── Mismatch detected ─────────────> [Fix in Rust port, never edit fixtures]
```

---

## 2. Four Desktop & Systems Stages

1. **Golden Trace Capture**: Record real argv vectors, stdin streams, config files, stdout/stderr, and exit codes into `cases.jsonl` (or HTTP/IPC payloads for Tauri/daemon boundaries).
2. **Slice-by-Slice Porting**: Port core data types (`serde`), pure domain logic, and native I/O/IPC adapters (`clap`, `axum`, `tauri::command`) in isolated waves instead of a single big-bang rewrite.
3. **Differential & Static Safety Gate**: Run `rust_port_gate.py audit --run-cargo` and `rust_port_gate.py diff cases.jsonl -- target/release/<bin>` until `N/N` cases pass with zero warnings.
4. **Verified Cutover**: Swap the desktop launcher, Tauri command handler, or CLI entrypoint only after all golden cases and obligation items pass with exit code `0`.

---

## 3. Production Rust Safety Invariants

1. **Zero Unexplained `unsafe`**: Restrict `unsafe` to OS handles or C FFI; every `unsafe` block must carry an adjacent `// SAFETY:` comment.
2. **Explicit Error Propagation**: Use `thiserror` for typed library enums and `anyhow` at CLI/daemon boundaries. Ban production `.unwrap()`, `.expect()`, and `panic!()` on fallible I/O or user input.
3. **Non-Blocking UI & Concurrency**: Keep desktop UI threads responsive by offloading heavy CPU work to `rayon` or `tokio::task::spawn_blocking`, and keep Tauri IPC payloads lean (`<= 1 MB`).
4. **Structured Diagnostics**: Emit structured diagnostics via `tracing` to stderr so stdout remains clean for machine-readable CLI pipelines.
