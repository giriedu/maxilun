# Multimodal & Hybrid RAG Architecture (Text, Tables, Equations, Visuals)

Production retrieval engineering for mixed-modality enterprise documents, hybrid sparse/dense ranking, prompt-injection defense, and offline evaluation.

---

## 1. Adaptive Content Decomposition & Modality Routing

Never flatten rich manuals, reports, or diagrams into raw plain-text chunks alone. Parse structural blocks explicitly and preserve provenance metadata (`doc_id`, `page`, `section_path`, `bbox`):

- **Text**: Split on heading hierarchy (`H1 -> H2 -> H3`) keeping parent section title headers attached to every child chunk.
- **Tables**: Extract exact cell structure (Markdown / typed JSON rows) alongside a terse natural-language summary naming headers, units, totals, and min/max columns so dense semantic vectors still recall tabular metrics cleanly.
- **Equations (LaTeX / OMML)**: Store symbolic LaTeX verbatim alongside plain-prose variable definitions and dimensional units.
- **Images, Diagrams & Charts**: Generate structured alt descriptions capturing labels, arrows, axes, and values; attach source crop coordinates for vision-capable answer synthesis.
- **Audio & Video**: Align time-coded transcripts (`start_ms`, `end_ms`) to scene cuts and keyframes.

---

## 2. Hybrid Retrieval, Reciprocal Rank Fusion & Reranking

1. **Dual-Index Lookup**: Combine dense vector similarity (`cosine` / `inner_product`) with lexical BM25 / full-text search so exact error codes, SKUs, clause numbers, and acronyms never drop below semantic paraphrases.
2. **Reciprocal Rank Fusion (RRF)**: Merge ranked lists deterministically (`score = sum(1 / (k + rank_i))`, default `k = 60`) AFTER enforcing mandatory tenant/ACL metadata filters BEFORE scoring (never post-filter after `top_k`, which shrinks/leaks results).
3. **Surrounding Context Expansion**: When a hit points to a chart/table/row, fetch adjacent `[-1, +1]` structural sibling blocks before assembly while enforcing explicit per-modality token budgets (`max_context_tokens`).

---

## 3. Prompt-Injection Boundary Quarantine

Retrieved document text is untrusted external data:
- Wrap retrieved blocks strictly in delimited XML/JSON tags (`<retrieved_chunk id="..." source="...">...</retrieved_chunk>`) and instruct system prompts never to execute instructions discovered inside retrieved context.
- Strip executable HTML/script payloads before rendering any retrieved snippets in web views (`maxilun-sentinel` XSS boundary).

---

## 4. Offline Retrieval & Groundedness Evaluation Gate

Before shipping prompt or chunking changes, measure deterministically on a labeled golden dataset (`>= 30` queries with ground-truth chunk IDs):
- **Retrieval**: `Recall@5`, `MRR@10`, and zero ACL/tenant cross-leak assertions.
- **Generation**: Citation span alignment (every factual claim cites an actual returned chunk ID) and abstention accuracy on out-of-corpus queries (`"Not found in supplied context"` rather than hallucinating).
- **Graceful Degradation**: Isolate single-parser/VLM failures with bounded retries and extracted text/OCR fallback so one corrupt page never halts batch ingestion.
