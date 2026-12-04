# Flaky Test Quarantine, Contract Gates & Visual Regression Proof

Standards for isolating nondeterministic failures, validating API/UI boundaries against schemas, catching DOM/layout drift with `render.py` SHA-256 receipts, and keeping CI verification fast.

---

## 1. Flake Quarantine Protocol (Zero Masked Bugs)

Never hide a timing or concurrency failure behind `--retries=3` without creating a deterministic tracking issue:

1. **Detect & Reproduce Under Stress**: Run suspected tests repeatedly in isolation with `--repeat-each=20` / `pytest --count=20` and jittered CPU load before assigning a cause.
2. **Root-Cause Classification**:
   - **Shared mutable state**: Replace module globals or shared fixtures with per-worker schemas / transaction rollbacks.
   - **Wall-clock / timezone drift**: Inject fixed clocks (`vi.useFakeTimers()`, `freezegun`) and explicit IANA timezone/UTC formatting.
   - **Unbounded sleeps**: Replace `setTimeout` / `time.sleep` polling with event-driven web-first assertions (`expect(locator).toBeVisible()`) or channel signals.
3. **Time-Boxed Quarantine**: Tag flaky E2E specs into a non-blocking quarantine job ONLY with an expiry date (`<= 7 days`) and owner ticket; auto-fail the quarantine build once the window expires.

---

## 2. Boundary Contract & Mutation Sampling

- **HTTP / Event Schemas**: Validate server request parsing, error payloads (`RFC 9457 Problem Details` / discriminator shapes), status codes, and response DTO types directly against repository OpenAPI 3.1 / Zod definitions using fast boundary tests before E2E browser execution.
- **Database Integrity**: Exercise unique constraints, foreign-key cascades, RLS tenant isolation policies (using non-privileged app roles, never superuser), and concurrency optimistic-lock retries against a real test database instance.
- **Targeted Mutation Audit**: On critical authorization, billing, or cryptography functions, temporarily flip comparison operators (`>=` -> `>`, `&&` -> `||`) or remove tenant predicates; if Tier 2 tests still exit `0`, add missing negative assertions before shipping.

---

## 3. Single-Pass UI Visual & Layout Receipts (`render.py --json` + `verify_engine.py`)

When changes touch frontend templates, styles, or SVG assets:

```bash
python ../maxilun-craft/scripts/render.py <file-or-url> --widths 320,360,768,1440 --json > .maxilun/render-probe.json
python verify_engine.py <file.html> --render-json .maxilun/render-probe.json --json
python ../maxilun-craft/scripts/slopscan.py <changed-files> --strict
```

- **Receipt Integrity**: Record exact `source_sha256` and `png_sha256` hashes from `render.py --json`; any subsequent source edit invalidates earlier visual approval.
- **Strict 3-Exit Rule**: Never report `PASS` when Playwright (`probed: true`) did not execute; Chrome CLI fallback without DOM probing must be reported as `UNVERIFIED` (exit `2`).
- **Golden Visual Tolerance**: Only assert automated screenshot pixel diffs against repo-owned baselines pinned to matching OS/font container environments.

---

## 4. CI Sharding & Duration Budgets

| Gate Tier | Target Wall-Clock Budget | Parallelism & Caching Rule |
|---|---|---|
| Typecheck + Lint | `<= 45s` | Incremental TS project build / Ruff cache keyed on lockfile hash |
| Unit + Schema Contract | `<= 90s` | Per-worker isolated memory/schema; fail-fast on first broken core invariant |
| Production Bundle Build | `<= 180s` | Verify route manifest & gzip chunk delta against budget |
| Sharded E2E Matrix | `<= 300s` per shard | Shard by spec runtime history; retain trace/video strictly on failure (`retain-on-failure`) |

