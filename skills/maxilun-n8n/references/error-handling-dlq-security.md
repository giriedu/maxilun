# n8n Error Handling, Dead-Letter Queues & Webhook Security

Resilience, idempotency, and cryptographic trust-boundary patterns for production n8n workflows (`n8n_validate.py` clean).

---

## 1. Timing-Safe HMAC SHA-256 Webhook Verification (Code Node)

Never authenticate inbound webhooks with static shared query parameters (`?token=...`) or `===` string comparison. Validate signatures over the raw request body using `crypto.timingSafeEqual` inside a leading Code node immediately after the Webhook Trigger (`headerAuth` alone cannot validate payload integrity):

```javascript
const crypto = require('crypto');

const secret = $env.N8N_WEBHOOK_SECRET || '';
if (!secret) throw new Error('N8N_WEBHOOK_SECRET missing');

const item = $input.first();
const rawBody = JSON.stringify(item.json.body ?? item.json);
const sigHex = String(item.json.headers?.['x-signature-sha256'] || '').replace(/^sha256=/, '');

const expected = crypto.createHmac('sha256', secret).update(rawBody).digest();
const provided = Buffer.from(sigHex, 'hex');

if (provided.length !== expected.length || !crypto.timingSafeEqual(provided, expected)) {
  throw new Error('Invalid webhook HMAC signature');
}

return [{ json: { verified: true, payload: item.json.body ?? item.json } }];
```

Prefer configuring the Webhook Trigger with **Raw Body** enabled when upstream signers preserve exact whitespace/key ordering so canonical JSON re-serialization mismatch cannot break valid HMAC checks.

---

## 2. Idempotency & Replay Protection

External webhooks frequently retry at-least-once:
1. Require a monotonic event key (`event_id` / `delivery_id`) and timestamp window (`abs(now - ts) <= 300s`).
2. Atomically insert `(workflow_id, event_id)` into a PostgreSQL/Redis idempotency store (`ON CONFLICT DO NOTHING RETURNING id`) BEFORE executing side-effect nodes (emails, charges, ERP writes).
3. Terminate duplicate deliveries early with HTTP `200 OK` `{ "status": "duplicate_ignored" }`.

---

## 3. Error Trigger Routing & Dead-Letter Recovery

Every unattended workflow must configure `settings.errorWorkflow`:

- Attach one centralized **Error Handler Workflow** starting with `n8n-nodes-base.errorTrigger`.
- Capture `execution.id`, `workflow.name`, failing `execution.lastNodeExecuted`, error message, and retryable item key (excluding secret headers or PII fields from notification channels).
- Persist failed payloads into a dead-letter PostgreSQL/Queue table (`status = 'failed'`, `retry_count`) so operators or scheduled replay workflows reprocess safely after downstream outages recover.

---

## 4. Rate-Limit Backoff & Batch Chunking

- Wrap external REST/LLM calls in `Split In Batches` (`batchSize <= 10`) paired with HTTP Request retry-on-429/5xx (`maxTries: 3`, `waitBetweenTries: 2000`).
- Validate output structure cleanly with `python scripts/n8n_validate.py workflow.json` before importing or deploying via REST API.

