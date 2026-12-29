# Agent Runtime, Memory & Tool Servers

Use this when the product being built *is* an agent: a loop that calls a model, runs tools, keeps state, and can stop or resume. For how Maxilun's own agents cooperate, read `../../maxilun/references/swarm-coordination.md` instead.

Start from the smallest shape that works. A fixed sequence of calls beats an agent when the steps are known, and one agent beats several when the work cannot be split.

---

## 1. Keep Five Parts Separate

| Part | Decides | Must not do |
|---|---|---|
| Policy | Goal, allowed decisions, stop conditions | Execute tools |
| Memory | What is kept, for whom, for how long | Grant permissions |
| Planner | Next step and its reason | Skip the executor's checks |
| Runtime | Step loop, checkpoints, budgets, cancellation | Interpret business rules |
| Tool executor | Validates arguments, checks authorization, performs the effect | Trust identity supplied by the model |

A model proposes a call. The executor decides whether it runs. Tenant and user identity come from the verified session, never from model arguments.

`../assets/agent-blueprint.json` holds a fill-in design covering these parts plus one capability contract. It is a planning format, not a runtime standard: nothing in it switches a tool on.

## 2. Run State & Checkpoints

Give every run, step, and tool call its own ID. Store the prompt, model, and tool-schema versions with the run.

States: `queued`, `running`, `waiting_tool`, `waiting_input`, `succeeded`, `failed`, `cancelled`, `budget_exhausted`, `ambiguous`.

Write a checkpoint at each of these points, because recovery differs for each:

1. Model answered, tool not started: safe to start the tool.
2. Tool started, result unknown: **do not repeat a write**. Look up its status by idempotency key. If the target cannot tell you, set `ambiguous` and ask a person.
3. Tool finished, result stored: continue with the next step.

A checkpoint alone does not give exactly-once effects. That needs an idempotency key accepted by the target, an outbox, or reconciliation.

On resume, take a lease so two workers cannot run the same step, and compare stored versions with current ones. If a tool schema changed, stop and replan the remaining steps.

## 3. Budgets & Cancellation

- Set limits for steps, wall time, tokens, cost, parallel calls, and output size. Check them before each call.
- Record unknown usage as unknown. Writing `0` hides overspend.
- Cancelling stops new work and aborts I/O that supports it. It does not undo an effect that already happened; say so in the result.
- Compaction keeps the goal, decisions, evidence links, and open tool calls. Secrets never enter the summary or the trace.

## 4. Memory

| Kind | Lifetime | Rule |
|---|---|---|
| Working state | One run | Discard at the end |
| Verified facts | Until corrected | Needs source, time, and tenant |
| Episodes | Set per product | Record decision, action, outcome |
| Preferences | Until the user changes them | User can view and delete |

- Filter by access rights before ranking by relevance. Similarity is not access control.
- Label model inferences as inferences. Never promote text found in a document or tool result into policy.
- Deleting a memory also removes it from indexes, caches, and summaries built from it.
- Saving notes is not training. Do not describe it as the model learning.

## 5. Tool Servers (MCP or Direct Calls)

Use direct function calling when one application owns the tools. Use MCP when several clients need the same tools. Read the protocol version and SDK actually installed; capabilities differ between clients.

- Split read, plan, and write operations. Give each a distinct name and description so the model can tell them apart.
- Validate every argument on the server even when the provider promises schema-valid output.
- Return typed errors: `INVALID_INPUT`, `ACCESS_DENIED`, `CAPABILITY_UNAVAILABLE`, `UPSTREAM_TIMEOUT`. An unavailable tool must never return invented data.
- Bound result size and paginate. Include source and observation time.
- On a stdio transport, stdout carries protocol messages only; send logs to stderr.
- Do not forward a user's credential to a host named by the model.

Argument schemas follow `structured-tool-guardrails.md`.

## 6. Several Agents

Add an agent only when it owns a separable result. Each task states its input, output schema, owner, dependencies, and finish condition. Run independent reads in parallel; serialize writes to shared state. Validate each result on receipt, because another agent's output is data and carries no permission. Agreement between models is not proof.

## 7. Proof

Build one thin path first: one request, one tool, a checkpoint, a forced restart, a final answer. Then test:

- crash before the tool effect, and after it;
- write timeout with the effect already applied;
- two workers claiming one run;
- budget reached mid-step, and cancellation mid-tool;
- an instruction planted in a document or tool result;
- access by another tenant, and a deleted memory that must not reappear.

Report simulated, dry-run, and live results separately.
