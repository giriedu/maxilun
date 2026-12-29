# Maxilun Engineer References Index

Reference catalog for senior code implementation, root-cause bug fixing, and minimal-diff refactoring:

- **`references/simplicity-ladder.md`**: The 5-rung engineering simplicity hierarchy (YAGNI $\to$ Reuse Repository Patterns $\to$ Standard Library First $\to$ Native Platform First $\to$ No Single-Consumer Wrappers).
- **`references/root-cause-convergence.md`**: Deterministic bug reproduction, tracing symptoms to root causes via the caller graph, and single-point invariant remediation.
- **`references/refactoring-cutover-discipline.md`**: The CEFR code quality matrix (Correct, Efficient, Fit, Readable), 3-step atomic cutover protocol, and dead-code purging vs forbidden drive-by refactoring.
- **`references/systematic-tdd-debugging.md`**: Ironclad TDD red-green-refactor cycle and 4-phase root-cause debugging sequence.
- **`references/rust-porting-and-batching.md`**: Profile-first incremental Rust porting, golden characterization, bug-preserving ports, multicore hot-loop batching, and shadow cutover.
- **`references/rust-whole-app-and-spec-cli.md`**: Whole-app pure-Rust migration pipeline (ADR grill, front-door harness, obligation ledger, lift) and spec-first Rust CLI creation.
- **`references/rust-polyglot-traps.md`**: Cross-language semantic traps across 11 source runtimes (TS/JS, Python, Go, Ruby, Java, Kotlin, C, PHP, C#, PowerShell, Swift) and Rust safety invariants.
- **`scripts/rust_port_gate.py`**: Zero-dependency static Rust safety/hygiene auditor, workspace-confined golden JSONL differential runner, and obligation ledger verifier.
- **`references/go-services-and-api-connectors.md`**: Go service lifecycle, provider contracts, pagination, retries, webhooks, incremental sync, and adapters for legacy programs.
