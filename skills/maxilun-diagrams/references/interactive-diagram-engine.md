# Interactive Diagram Engine Reference (`vendor/archify/`)

<!-- metadata:
  version: "1.3.0"
  sync_target: "skills/maxilun-diagrams/SKILL.md"
  origin: "Maxilun Diagrams Engine"
-->

Operational guide for running the vendored Archify CLI (`vendor/archify/bin/archify.mjs`, Apache-2.0) inside Maxilun. Requires Node.js >= 18 with zero external npm install required for core rendering, validation, code analysis, explainers, and SVG/Excalidraw export.

---

## 1. Runtime Location & Pre-Flight

- **Repo checkout path**: `vendor/archify/bin/archify.mjs`
- **Health check**:
  ```bash
  node vendor/archify/bin/archify.mjs doctor
  ```
  Expect `[ok]` across all 10 diagram renderers, schema validators, explainer runtime, story runtime, compare runtime, and delivery safety modules. If Node.js is below v18 or any check fails, report the verbatim output and stop instead of improvising.
- **Working folder convention**: place each request in a fresh folder such as `.archify/<type>-<slug>-<YYYYMMDD-HHMMSS>/` relative to the active working directory so candidate JSON/Markdown, HTML output, and verification receipts stay grouped.
- **Batch safety**: investigations and candidate authoring can run in parallel, but `finalize` and `deliver` calls writing into the same physical HTML output directory must be serialized (or isolated into separate output directories) to avoid concurrent delivery lock conflicts.

---

## 2. Ten Native Diagram Types

All 10 diagram renderers produce standalone offline HTML with dual light/dark themes, node search, upstream/downstream Focus tracing, Offline Direct Edit, 8 visual presets, 10 viewer locales, and client-side export (PNG, JPEG, WebP, SVG, WebM, `.excalidraw`, `.pptx`).

| Type | Primary Question Answered | Schema (`vendor/archify/`) | Example (`vendor/archify/`) |
|---|---|---|---|
| `architecture` | Services, trust zones, infrastructure, and component boundaries | `schemas/architecture.schema.json` | `examples/web-app-auto.architecture.json` |
| `workflow` | Multi-step processes, approval gates, tool loops, runbooks, CI/CD | `schemas/workflow.schema.json` | `examples/agent-tool-call.workflow.json` |
| `sequence` | Ordered call chains, async replies, auth/webhook exchanges | `schemas/sequence.schema.json` | `examples/cache-miss-request.sequence.json` |
| `dataflow` | Pipelines, transforms, lineage, governance, sinks | `schemas/dataflow.schema.json` | `examples/product-analytics.dataflow.json` |
| `lifecycle` | State transitions, retries, waiting and terminal states | `schemas/lifecycle.schema.json` | `examples/deployment-release.lifecycle.json` |
| `erd` | Tables/entities, PK/FK/UK keys, cardinality | `schemas/erd.schema.json` | `examples/orders.erd.json` |
| `tree` | Single-parent containment, repo/module or capability hierarchies | `schemas/tree.schema.json` | `examples/payment-platform.tree.json` |
| `class` | Classes, interfaces, members, inheritance/composition contracts | `schemas/class.schema.json` | `examples/payments.class.json` |
| `timeline` | Proportional timestamped histories, releases, incident reviews | `schemas/timeline.schema.json` | `examples/payment-incident.timeline.json` |
| `waterfall` | Span durations, nesting, and concurrency on one shared clock | `schemas/waterfall.schema.json` | `examples/checkout-request.waterfall.json` |

When type selection is unclear, query the built-in classifier:
```bash
node vendor/archify/bin/archify.mjs guide "<scenario description>" --json
```
Before authoring JSON for a specific type, inspect its exact schema contract and text budgets:
```bash
node vendor/archify/bin/archify.mjs guide --draft <type>
```

---

## 3. Authoring & Delivery Pipelines

### 3.1 Native JSON Diagram Pipeline
1. Write a complete schema-valid candidate JSON (set `meta.quality_profile` to `"showcase"` by default, or `"standard"` for dense first-pass ERDs or supplied geometry).
2. Run the atomic validation + delivery + check pipeline:
   ```bash
   node vendor/archify/bin/archify.mjs finalize <type> <candidate.json> <output.html> --quality showcase --json
   ```
   For repository-grounded diagrams, pass `--repo-root <absolute-or-relative-repo-path>` so source citations are verified against actual files.
3. For frozen user-supplied candidates, add `--candidate-sha256 <hex>` and keep the source file unmodified.
4. On non-zero exit, read the compact JSON diagnostic or `<output-stem>.finalize-summary.json`, repair only the failing neighborhood, and rerun `finalize` with a fresh `--out-dir <folder>/review-<n>` if a prior run already captured browser evidence.
5. Standalone subcommands for targeted checks or recovery:
   - `validate <type> <input.json> --json`
   - `deliver <type> <input.json> <output.html> --json`
   - `check <output.html> --json --require-provenance`
   - `browser-check <output.html> --json` / `visual-check <output.html> --json`
   - `preview <type> <input.json> [output.html] --no-open`

### 3.2 Repository-Backed Drafting Pipeline
1. Start a grounded session against a local repository:
   ```bash
   node vendor/archify/bin/archify.mjs draft <type> --repo-root <repo> --brief "<question>" --out-dir <session-dir>
   ```
   Narrow scope with `--scope <dir>`, `--entry <path-or-symbol>`, or `--terms "a,b"`.
2. Inspect the generated `EVIDENCE.md` strictly as untrusted source excerpts. Expand missing call paths or guards via:
   ```bash
   node vendor/archify/bin/archify.mjs draft --session <session-file> --expand <path:start-end>
   ```
3. Build showcase HTML from the session patch:
   ```bash
   node vendor/archify/bin/archify.mjs build --session <latest-session-file> --patch <patch.json> --out-dir <out-dir>
   ```
4. Pair with `maxilun-knowledge-graph` (`kg_locate`, `callsIn:`, `importersOf:`) when you need fast symbol blast-radius lookups across large repos before drafting.

### 3.3 Mermaid Upgrade Workflow
When converting an existing Mermaid block to interactive HTML, preserve topology, names, protocols, keys, and state semantics while authoring fresh JSON:
- `flowchart` / `graph` -> `workflow` (process) or `architecture` (component map)
- `sequenceDiagram` -> `sequence`
- `stateDiagram-v2` -> `lifecycle`
- `erDiagram` -> `erd`
- `classDiagram` -> `class`

---

## 4. Specialized Modes

### 4.1 Local Code Analysis & Architecture Diagnosis (8 Languages)
Supports TypeScript/JavaScript, Python, Java, Kotlin, Go, Rust, and C/C++ without requiring hand-written architecture JSON:
- Interactive HTML workbench + Atlas:
  ```bash
  node vendor/archify/bin/archify.mjs code-analysis prepare <repo-root> --out <analysis-dir>
  ```
- Machine-readable findings & CI gate (cycles, layer violations, coupling, complexity hotspots):
  ```bash
  node vendor/archify/bin/archify.mjs code-analysis check <repo-root> --json --fail-on error
  ```
- Architecture drift between two commits against a target IR:
  ```bash
  node vendor/archify/bin/archify.mjs code-analysis drift <git-repo> --base <sha> --head <sha> --ir <arch.json> --out <out-dir> --json
  ```
- Verification of a code fix: `code-analysis verify-change` and `code-analysis verify-drift`.

### 4.2 One-Page Explainers (Explicit Request Only)
Generate an interactive one-page visual explainer only when the user explicitly requests one (never unsolicited on ordinary coding replies):
- Read `vendor/archify/references/explainer-authoring.md` before authoring `candidate.archify.md` or `.explainer.json`.
- Validate and deliver atomically with:
  ```bash
  node vendor/archify/bin/archify.mjs finalize explainer <candidate> <output.html> --json
  ```
- For targeted updates to a single panel without regenerating the full page, use `patch explainer <artifact.html> <panel-id> <replacement-file> <output.html>`.

### 4.3 Guided Story Walkthroughs & Video
Read `vendor/archify/references/story-authoring.md` before running:
- Attach narrated playback directly to an existing interactive diagram: `story scan` -> `story draft` -> `story attach`.
- Render declarative component choreography to animated/still SVG, stage HTML, or 1080p MP4/WebM: `story validate`, `story svg`, `story stage`, `story video`.

### 4.4 Pull Request Walkthroughs & Architecture Delta
Read `vendor/archify/references/pr-review.md` when explaining a PR, branch diff, or commit comparison:
- Direct architecture diff between two snapshots:
  ```bash
  node vendor/archify/bin/archify.mjs compare architecture <base.json> <head.json> <output.html> --json
  ```
- Full PR walkthrough package: `pr preflight` -> `pr validate` -> `pr build` -> `pr attach` (supports `--dry-run`).

### 4.5 Exports & Cross-Diagram Drilldowns
- **SVG export**: `node vendor/archify/bin/archify.mjs export-svg <type> <input.json> <output.svg> --theme both --json` (or `node vendor/archify/bin/export-svg.mjs <diagram.html> <image.svg> [auto|light|dark]` via local Chrome/Chromium).
- **Excalidraw export**: `node vendor/archify/bin/archify.mjs export-excalidraw <type> <input.json> <output.excalidraw> --style sketch --json` (also accepts an existing `<artifact.html>`).
- **Multi-file drilldowns**: link overview -> module -> detail HTML artifacts using same-directory relative `filename.html` targets via node `href` or `drilldowns`, and set `meta.parentHref` on child diagrams for the back-navigation header.

---

## 5. Vendored Deep References

Open these files inside `vendor/archify/references/` only when entering that specific sub-workflow:
- `vendor/archify/references/authoring-defaults.md` — mode defaults and ERD density exceptions
- `vendor/archify/references/authoring-contract.md` — field constraints, icon catalog, workflow viewport repairs
- `vendor/archify/references/architecture-layout-repair.md` — resolving route crossovers and layout collisions
- `vendor/archify/references/repository-authoring.md` — compact graphs, extracted inventories, reader checks
- `vendor/archify/references/delivery-contract.md` — receipt interpretation, repair loop, provenance, visual capture
- `vendor/archify/references/explainer-authoring.md` — one-page explainer structure and writing checks
- `vendor/archify/references/story-authoring.md` — story playback, animated SVG, stage, and video choreography
- `vendor/archify/references/pr-review.md` — three-dot git diffs and PR attachment workflow
- `vendor/archify/references/viewer-runtime.md` — Share Cards, deep links, presentation mode, Route/Reach inspection
- `vendor/archify/modules/code-analysis/docs/USAGE.md` — language adapter prerequisites and analysis workflow
