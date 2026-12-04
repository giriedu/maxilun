# Zero-Downtime Release Orchestration, Disaster Recovery & Observability

Production deployment standards covering immutable release promotions, tested backup/restore drills with verified RPO/RTO, hardened reverse-proxy TLS ingress, and cardinality-bounded telemetry.

---

## 1. Zero-Downtime Rollout & Automated Rollback Gates

1. **Schema-First Compatibility (`expand-contract`)**: Coordinate with `maxilun-data` so every container image works cleanly with both `(N-1)` and `(N)` code replicas during rolling/blue-green cutover.
2. **Readiness vs Liveness Separation**:
   - `/healthz` (Liveness): Returns `200 OK` when the process event loop/runtime is healthy (never gate on downstream external SaaS latency or you risk cluster-wide restart storms).
   - `/readyz` (Readiness): Verifies required local DB pool/migration version compatibility before receiving load-balancer traffic; drains active connections on `SIGTERM` (`terminationGracePeriodSeconds >= requestTimeout + 10s`).
3. **Canary SLI Gate**: Shift `5% -> 25% -> 100%` traffic across `>= 5m` bake intervals and trigger automatic rollback if 5xx ratio `> 1%` or p95 latency regresses `> 2x` baseline.

---

## 2. Supply-Chain Pinning & Artifact Verification

- Pin GitHub Actions to full 40-char commit SHAs (`actions/checkout@<sha>`) with repository/job `permissions: read-all` by default.
- Pin container base digests (`@sha256:...`), run as explicit `USER nonroot` with read-only root filesystem where runtime allows (`readOnlyRootFilesystem: true`, `/tmp` emptyDir), drop unused Linux capabilities (`ALL`), and scan SBOM/CVEs (`trivy image --exit-code 1 --severity CRITICAL,HIGH`) prior to registry push.

---

## 3. Ingress TLS & Edge Security Headers

Configure Caddy/Nginx/Traefik TLS `1.2+` (preferring `1.3`) with HSTS, strict framing protections, and compressed responses:

```nginx
add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
add_header X-Content-Type-Options "nosniff" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header X-Frame-Options "DENY" always;
```

Rate-limit auth/webhook endpoints at ingress without trusting client-spoofed `X-Forwarded-For` headers unless stripped/overwritten by the immediate trusted proxy hop.

---

## 4. Disaster Recovery Drills & Cardinality-Safe Observability

- **Tested Restore Over Assumed Backups**: A backup script alone proves nothing. Schedule automated checksum verification and restore drills into an ephemeral DB container (testing row counts, migration table head, and sample read query) and measure actual `RPO` / `RTO`.
- **OpenTelemetry & Log Hygiene**: Emit structured JSON logs with trace IDs; scrub tokens/passwords/`Authorization`/session cookies cleanly; forbid high-cardinality labels (`user_id`, `request_id`, raw URL paths with IDs) inside Prometheus metric tags so TSDB memory never explodes.

