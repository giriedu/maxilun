# Coverage-Led Adversarial Audit & Validation Protocol

Deterministic vulnerability hunting and evidence verification standard for `maxilun-hunt` and `maxilun-security-auditor`.

---

## 1. Authorized Scope & Coverage Ledger (`maxilun-out/coverage-ledger.json`)

Before running any security probes, confirm explicit scope authorization and build a route/sink inventory so no sibling endpoint is skipped silently:

```json
{
  "target_scope": ["http://localhost:3000/api/*"],
  "actors": ["anonymous", "tenant_a_member", "tenant_b_member", "admin"],
  "units": [
    {
      "id": "route:GET /api/invoices/:id",
      "file": "src/routes/invoices.ts:34",
      "auth_model": "session + tenant_ownership",
      "actors_tested": ["anonymous", "tenant_b_member"],
      "status": "confirmed",
      "finding_ref": "FIND-001"
    }
  ]
}
```

Every unit in the ledger transitions strictly through: `untested` -> `checked_clean` | `candidate` -> `confirmed` | `needs_validation` | `rejected`. Never drop unexamined endpoints from reporting.

---

## 2. Independent 7-Point Triage & Disproval Pass

Challenge every candidate vulnerability independently before assignment of severity:

1. **Verdict Categories**:
   - **`confirmed`**: Complete source-to-sink trace (`file:line`) PLUS bounded, sanitized reproducible HTTP/CLI PoC (`curl` command, response status/body diff, SHA-256 transcript digest).
   - **`needs_validation`**: Missing runtime precondition clearly documented; assign **no speculative severity**.
   - **`rejected`**: Control or guard located at exact `file:line` blocking exploitation (cite exact guard).
2. **Sibling Parity Matrix**: Test CRUD siblings (`GET`/`POST`/`PATCH`/`DELETE`) across all declared actor roles (`anonymous`, `low-priv`, `cross-tenant B`, `admin`). Partial middleware applied only to list endpoints often misses `/:id` item mutations.

---

## 3. Priority Vulnerability Surfaces & Repro Standards

- **Broken Object Level Auth (IDOR/BOLA)**: Cross-tenant record read/modify via guessable or leaked UUID/integer IDs; test nested relation filters and GraphQL/RPC resolvers too.
- **Auth / Crypto / Webhook Flaws**: Unverified JWT `alg=none`/kid traversal, weak CSRF on state mutations, non-constant-time HMAC checks or parsed-body canonicalization bypasses.
- **SSRF & File Parsing**: User-supplied callback/avatar URLs lacking CIDR blocklists (`169.254.0.0/16`, `127.0.0.0/8`, `10.0.0.0/8`, DNS rebinding validation) or open redirects.
- **AI / LLM Trust Boundaries**: Indirect prompt injection inside retrieved chunks triggering state-changing tool calls, unvalidated tool parameters reaching shell/SQL, or unsanitized Markdown/HTML rendering.
- **Repro Hygiene**: Redact credentials/tokens/secrets cleanly from stored PoC logs while preserving deterministic request/response SHA-256 verification.
