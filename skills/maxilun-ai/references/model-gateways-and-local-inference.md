# Model Gateways, Provider Adapters & Local Inference

Use this when an application must talk to more than one model provider, goes through a gateway such as 9Router, OpenRouter, or LiteLLM, uses Gemini directly, or runs models on its own hardware.

Model names, prices, limits, and ports change. Read them from the installed version, the account, or the vendor's current documentation. Never copy them from memory.

---

## 1. Identify the Access Path First

| Path | Credential | Common confusion |
|---|---|---|
| Vendor API | Vendor key | Treating a consumer subscription as API access |
| Cloud platform (Vertex AI, Bedrock, Azure) | Cloud identity, project, region | Using the vendor's direct key |
| Gateway | Gateway key plus upstream credentials | Reporting an upstream error as a gateway fault |
| Local runtime | Often none | Exposing the port because it "needs no key" |

9Router and OpenRouter are different products. Keep the one the user chose, and check the local fork and configuration before assuming defaults.

## 2. Adapter Contract

Build adapters only for providers in use. Record capabilities per **model and path**, not per brand: streaming, tool calls, parallel tools, structured output, image or audio input, embeddings, context size.

Normalize: roles, content parts, tool-call IDs, finish reason, refusal or block, usage, errors, cancellation.

Preserve: opaque provider fields that must be returned on the next turn, such as Gemini thought signatures. Dropping them to keep a uniform schema breaks multi-turn tool use.

- A missing required capability is an explicit error. Silently ignoring a parameter is a defect.
- "OpenAI-compatible" describes the request shape. Test tools, schema enforcement, and streaming on that endpoint.
- Tokenizers, embedding dimensions, and limits are not interchangeable. Changing the embedding model means reindexing.
- Not every response contains text. Handle empty, blocked, truncated, and invalid-JSON answers separately.

## 3. Streaming

Handle five event kinds: text, tool delta, usage, done, error. Run a tool only after its arguments are complete and validated. If a stream breaks after the user has seen text, show a restart or an error. Never join two models' output into one answer.

## 4. Routing, Retry & Fallback

1. Give retries **one owner**: client, gateway, or application. Three layers with three retries each become 27 calls.
2. Before falling back, check capability, context size, data-handling policy, region, and budget. A cloud fallback for a local model sends data off site; it needs approval.
3. A policy refusal or invalid output is not an outage. Do not route around it.
4. After a tool has run, keep its result so a retry does not repeat the effect.
5. Log which model actually answered.

To debug, move outward one hop at a time: client request, gateway log, upstream response. Classify the failure as schema, gateway auth, upstream auth, unknown model, quota, or provider outage.

## 5. Local Inference (Ollama, llama.cpp, vLLM)

- Inventory OS, GPU and driver, VRAM, RAM, disk, and the runtime version already installed before downloading anything.
- Choose the model and quantization by task, licence, and measured fit. State throughput or memory only when measured here.
- Set the context length explicitly. A runtime default can be shorter than the model's maximum and will truncate prompts without an obvious error.
- Verify the chat template, tool calls, and structured output for the exact model and runtime pair.
- Native and compatibility endpoints have different URLs and features. Inside a container, `localhost` is the container.
- Bind to loopback. For other machines, use a private network or an authenticated proxy (`../../maxilun-deploy/references/vps-and-mail-server.md`).
- Bound concurrency and queue length. Out-of-memory needs less load or a smaller model, not a retry loop.
- "Local" is not "offline" if embeddings, tools, or telemetry still call the cloud. List what leaves the machine.

## 6. Proof

Run against the real path: minimal request, schema output, one full tool round trip, interrupted stream, bad credential, rate limit. Contract tests with recorded fixtures cover each wire format; label them as mocks. Measure cold and warm latency separately. Ask before runs that cost money or download large files.
