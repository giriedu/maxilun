# Maxilun n8n References Index

Reference catalog for production-ready n8n workflow JSON design, expression safety, webhook cryptography, and error resilience:

- **`references/workflow-patterns.md`**: Valid v1 node schemas, `{{ $json }}` / `$('Node')` expressions, HTTP retry/pagination loops, LangChain AI Agent nodes, and outbound Next.js/PHP webhook glue code.
- **`references/error-handling-dlq-security.md`**: Dead-letter Error Trigger workflows, idempotent deduplication keys, timing-safe HMAC SHA-256 webhook verification in Code nodes, bounded batching/rate-limiting, and `n8n_validate.py` preflight checks.

