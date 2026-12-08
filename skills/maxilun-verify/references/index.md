# Maxilun Verify References Index

Reference catalog for verification orchestration, deterministic quality gates, and CI proof:

- **`references/test-matrix-orchestration.md`**: Multi-tier test execution matrix (static checks, unit/integration, build validation, Playwright E2E, security/a11y gates) and failure reporting.
- **`references/flaky-quarantine-and-gates.md`**: Flake isolation without retry masking, boundary contract & mutation checks, single-pass `render.py --json` + `verify_engine.py` visual receipts, and CI sharding budgets.
- **`references/accessibility-remediation.md`**: Prioritized WCAG/ARIA remediation ladder (accessible names, native semantics, keyboard/focus traps, contrast, live regions, reduced motion).
- **`scripts/a11y_audit.py`**: Zero-dependency HTML/JSX/TSX/CSS accessibility static auditor catching missing `alt`, unlabeled icon buttons, clickable `div`/`span` without keyboard handlers, unlabeled dialogs, missing `<html lang>`, positive `tabindex`, `outline: none` without `:focus-visible`, and skipped heading ranks.
- **`verify_engine.py`**: Headless & static surface audit consuming `render.py --json` across `320/360/768/1440` viewports with strict 3-exit verdicts (`0 PASS`, `1 FAIL`, `2 UNVERIFIED`).
- **Vendored 100x method** (repo-root `vendor/100x/`, not a skill): block-level formal verification (six properties per block, model checker, `verify/ledger.tsv` staleness ledger, second-model review, evidence-built final report). Start at `vendor/100x/README.md`; the MIT license and NOTICE travel with it.
