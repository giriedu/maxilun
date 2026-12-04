# Maxilun Deploy References Index

Reference catalog for container hardening, CI/CD release orchestration, edge ingress, and disaster recovery:

- **`references/container-pipeline-hardening.md`**: Multi-stage non-root Docker builds, compose healthchecks & resource limits, GitHub Actions CI hardening, and environment validation.
- **`references/release-dr-observability.md`**: Rolling/canary cutover (`/healthz` vs `/readyz` + `SIGTERM` drain), SHA-pinned actions & image scans, ingress TLS/security headers, tested DB restore drills (`RPO`/`RTO`), and bounded-cardinality telemetry.
