# Maxilun AI & LLM Engineering Playbook

Technical guide for engineering systems built on Large Language Models (LLM): Retrieval-Augmented Generation (RAG), context window hygiene, prompt regression evaluation, and function calling with structured outputs.

## Main Topics

1. [RAG & Retrieval Architecture](rag-retrieval-patterns.md) — Hybrid search (dense + BM25), semantic chunking, reciprocal rank fusion (RRF), re-ranking, and vector indexing.
2. [Evals & Prompt Engineering](evals-prompt-engineering.md) — Prompt regression suites, synthetic test dataset generation, LLM-as-a-judge rubrics, context caching, structured JSON schemas, the 5-stage Maxilun Eval Flywheel, and the loss clustering taxonomy.
3. [Structured Tools & Guardrails](structured-tool-guardrails.md) — Strict JSON schemas (`strict: true`), function calling invariants, prompt injection defense at trust boundaries, and single-turn error correction loops.
4. [Realtime Speech Translation](realtime-speech-translation.md) — Capture, VAD, streaming STT, incremental translation with stability and revision rules, TTS and ducking, latency budget, caption UX, WebSocket protocol, reconnect/degradation, evaluation metrics, and privacy.
5. [Agent Runtime, Memory & Tool Servers](agent-runtime-and-memory.md) — Run states, checkpoints, budgets, memory rules, MCP, multi-agent limits, and the [design sheet](../assets/agent-blueprint.json).
6. [Model Gateways & Local Inference](model-gateways-and-local-inference.md) — Provider adapters, 9Router/OpenRouter, Gemini, streaming, retry ownership, fallback, Ollama, llama.cpp, and vLLM.
7. [Machine Learning Lifecycle](machine-learning-lifecycle.md) — Framing, leakage-free splits, metrics, neural training, artifacts, serving, and drift.
8. [Fine-Tuning Language Models Locally](local-model-training.md) — When to train, data preparation, LoRA/QLoRA runs, evaluation against the base, and export.
