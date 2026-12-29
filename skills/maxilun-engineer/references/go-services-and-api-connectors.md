# Go Services & API Connectors

Two topics that usually arrive together: a small service, and the client code that joins it to someone else's API. Section 1 is specific to Go. Sections 2 to 5 apply in any language.

Endpoint security (webhook signatures, OAuth design, secret storage) is reviewed with `../../maxilun-sentinel/SKILL.md`. Contracts between several services belong to `../../maxilun-architect/references/api-distributed-patterns.md`.

---

## 1. Go Services

Read `go.mod`, the package layout, and the build commands first. Do not raise the Go version to avoid a small adjustment.

- Pass `context.Context` as the first argument into database and outgoing calls. Do not store it in a struct.
- Set timeouts. `http.DefaultClient` and a bare `http.Server{}` have none.
- Every goroutine has an owner, a way to stop, and a place for its error. Bound fan-out with a worker pool or a limited `errgroup`.
- Wrap with `fmt.Errorf("load invoice %s: %w", id, err)`; test with `errors.Is` or `errors.As`. Return a safe message to clients and log the detail.
- Check `rows.Err()` after the loop and close rows. Always read the error from `Commit`.
- On `SIGTERM`: stop accepting, call `Shutdown` with a deadline, drain workers, then close the database.
- Keep wire types separate from domain types when their rules or versions differ.

Checks: `gofmt -l .`, `go vet ./...`, `go build ./...`, `go test -race ./...`. If the race detector is unavailable on the platform, say so.

## 2. Reading a Provider's Contract

Work from the OpenAPI file, official documentation, or a captured and redacted response. Never guess a URL, field, or scope. Write down for each field: type, required or nullable, unit, currency, time zone, and maximum size.

| Concern | Rule |
|---|---|
| Pagination | Use the provider's cursor. Stop on its end signal, not on a short page |
| Rate limit | Honour `Retry-After`; otherwise exponential backoff with jitter and a cap |
| Retry | Only transient failures. Writes need an idempotency key or a status lookup first |
| Timeout on a write | The effect may exist. Reconcile before sending again |
| OAuth | Smallest scope; one refresh at a time so parallel requests do not invalidate each other |
| Logs | Never print tokens or authorization headers |

Retries belong to one layer. A queue, an SDK, and a proxy that each retry will multiply the calls.

## 3. Receiving Webhooks

1. Verify the signature over the **raw bytes**, before parsing.
2. Reject old timestamps and events already seen.
3. Store the event durably, then acknowledge. Acknowledging first loses work when the process dies.
4. Process by event ID, and expect events out of order. Fetch current state when order matters.

When a user supplies the target URL, restrict destinations and redirects to prevent access to internal addresses.

## 4. Incremental Sync

Save the checkpoint after the page is stored. Reread a small overlap. Detect deletions separately. Full rules: `../../maxilun-data/references/data-pipelines.md`.

## 5. Bridging an Old Application

When a legacy program cannot do modern TLS, JSON, or OAuth, put a small adapter service beside it.

- Agree on framing, text encoding, size limit, and error codes, and write them down.
- Listen on loopback when both run on one machine, and still authenticate the caller.
- Keep business rules on one side. The adapter translates.
- Include its installation, update, and logs in the plan; every workstation gets another process to maintain.

The desktop side is covered in `../../maxilun-desktop/references/vbnet-and-legacy-modernization.md`.

## 6. Proof

Run against a sandbox or a local fake server: last page, rate limit, timeout after a successful write, duplicate webhook, bad signature, expired token, and shutdown with work in progress. Never use a real transaction as a connectivity test without approval. List the scopes and settings the operator must supply.
