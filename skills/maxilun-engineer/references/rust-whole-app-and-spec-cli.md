# Whole-App Pure-Rust Migration & Spec-First Rust CLIs

Two structured workflows for standalone Rust deliverables: (A) replacing an entire legacy CLI, service, or library with a pure Rust binary/crate, and (B) authoring a brand-new Rust command-line tool from user-approved behavioral cases.

---

## Part A: Whole-App Migration to Pure Rust

Never start a full-application rewrite by translating files top-to-bottom. Converge through seven gated phases so the application remains verifiable at every checkpoint.

### 1. Architectural Decision Interview (Type 1 Triage)
Before writing any Rust code, resolve irreversible product contracts in one grouped turn and log each decision as an ADR:
- **Public contract preservation**: Exact CLI flags, config file schema, environment variable names, HTTP routes, exit codes, and error formats that must stay byte-compatible vs those allowed to modernize.
- **Target deliverable**: Standalone static binary, daemon/HTTP server, or pure Rust library crate (plus target platforms and MSRV).
- **Dependency replacements**: External services, native C libraries, regex/crypto/TLS backends, and storage drivers.

### 2. Dependency & Crate Feasibility Audit
Map every host dependency to its Rust ecosystem counterpart (`clap`, `axum`, `tokio`, `sqlx`, `serde`, `reqwest`, `rayon`, `thiserror`, `anyhow`, `tracing`). Classify each mapping as `direct`, `partial`, or `gap`. Surface every `gap` before coding; never hide an incompatible dependency behind stubs.

### 3. Whole-App Golden Capture
Record end-to-end interactions against the live legacy application:
- **CLIs**: argv vectors, stdin streams, temporary working-directory fixtures, environment variables, stdout, stderr, and exit codes.
- **HTTP / RPC services**: method, path, headers, request bodies, response status codes, headers, and normalized response payloads.
Store captures as deterministic JSONL suites under `tests/golden/`.

### 4. Rust Front Door & Strangler Harness
Place a thin Rust entry point in front of the legacy application so callers invoke the Rust binary immediately while unported subcommands or routes delegate cleanly to the original process. This guarantees CLI parsing, configuration loading, logging, and signal handling are proven from day one.

### 5. Wave-by-Wave Unit Porting
Port internal modules slice by slice following `references/rust-porting-and-batching.md` (leaf domain types and pure logic first, I/O adapters second, entrypoint wiring last). Retire each delegated legacy path only after its unit differential suite passes `N/N`.

### 6. Obligation Ledger & Standalone Lift
Track every contract item (subcommand, HTTP route, config key, error code, signal handler, edge-case invariant) in a JSON obligation ledger (`obligations.json`):

```json
{
  "obligations": [
    {
      "id": "CLI-001",
      "kind": "subcommand",
      "description": "parse --format json and preserve exit code 2 on invalid input",
      "status": "verified",
      "evidence": "diff tests/golden/cli.jsonl -> 42/42 matched"
    }
  ]
}
```

Validate the ledger mechanically before removing the legacy runtime:
```bash
<python> "<skill-dir>/scripts/rust_port_gate.py" obligations path/to/obligations.json
```
Only when zero obligations remain open — every item is `verified` with concrete evidence or explicitly `waived_by_user` — lift the project by removing the legacy bridge and building the standalone Rust release artifact.

### 7. Final Cutover Proof
Replay the full whole-app golden suite directly against the compiled release binary (`cargo build --release`), run `rust_port_gate.py audit --run-cargo`, and verify cold-start latency, peak memory, and zero runtime dependency on the legacy interpreter.

---

## Part B: Greenfield Spec-First Rust CLI

When building a new command-line tool directly in Rust with no legacy baseline, **user-approved specification cases serve as the oracle**:

1. **Draft a concise behavioral spec**: Define subcommands, positional arguments, flags, stdin/stdout contracts, machine-readable output (`--json`), exit code semantics (`0` success, `1` runtime failure, `2` invalid usage/validation), and non-goals.
2. **Author executable test cases first**: Write deterministic golden cases (`cases.jsonl`) covering happy paths, malformed arguments, empty stdin, missing files, non-UTF-8 or Unicode paths, and idempotency.
3. **Pause for user approval on the spec and cases**: Confirm expected outputs and error codes before writing production Rust code so the oracle reflects real intent.
4. **Implement cleanly in Rust**:
   - Use `clap` (derive) for argument parsing, `thiserror` for library errors, `anyhow` at the binary boundary, `serde` + `serde_json` for structured output, and `tracing` for optional diagnostics on stderr (never polluting stdout!).
   - Keep `main.rs` thin (`parse -> run -> map exit code`) and place testable logic in `lib.rs`.
5. **Prove completion with the gate**:
   ```bash
   cargo build --release
   <python> "<skill-dir>/scripts/rust_port_gate.py" audit . --run-cargo
   <python> "<skill-dir>/scripts/rust_port_gate.py" diff spec/cases.jsonl -- target/release/<binary>
   ```
   Report the exact command outputs, passing case ratio, binary target, and any residual platform assumptions.

