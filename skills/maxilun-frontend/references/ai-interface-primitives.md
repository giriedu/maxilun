# AI Chat & Agent Interface Primitives (React / Next.js)

Architecture contracts for building responsive, accessible, streaming AI chat and agent interfaces without scroll jitter, main-thread markdown stalls, or unsafe HTML/JSX injection. Coordinate visual tokens and 6-state aesthetics with `maxilun-craft`, and retrieval/tool/eval contracts with `maxilun-ai`.

---

## 1. Core Component Anatomy & State Contracts

| Primitive | Responsibility | Required Behavioral Invariant |
|---|---|---|
| **`ChatContainer` + `ScrollButton`** | Virtualized or bounded scroll viewport for live turns | Auto-stick to bottom while streaming **only** when the user is already near bottom (`<= 48px` threshold). Immediately yield scroll control when the user scrolls up manually, and reveal a `ScrollButton` to re-attach cleanly. Never fight user wheel/touch input. |
| **`Message` & `SystemMessage`** | Role-distinct turn wrapper (`user`, `assistant`, `system`) | Preserve clear semantic landmarks (`role="log"` or `aria-live="polite"` on finalized turns), copy/regenerate/edit actions keyboard-accessible on focus (not hover-only), and crisp visual separation without bloated bubble stacks. |
| **`PromptInput` & `PromptSuggestion`** | Autosizing composer with attachments and submit/stop control | Support `Enter` to submit, `Shift+Enter` for newline, IME composition guard (`isComposing` check so CJK/dead-key enter never prematurely submits), clipboard image/file paste, drag-drop `FileUpload` with MIME/size validation, and an explicit **Stop / Abort** button wired to `AbortController` during streaming. |
| **`ResponseStream`** | Token/chunk ingestion buffer | Buffer incoming SSE/WebSocket tokens per animation frame (`requestAnimationFrame` or ~32–50ms batch window) instead of triggering a React tree re-render on every single token byte. |
| **`Markdown` & `CodeBlock`** | Incremental structured rendering during streaming | Split incoming markdown into stable completed blocks and one active tail block; memoize completed blocks (`React.memo`) so earlier paragraphs and highlighted code fences do not re-parse on every chunk. Highlight `CodeBlock` asynchronously (Web Worker or deferred highlighter), expose language label + copy confirmation, and enforce safe URL sanitization (block `javascript:` / raw unsanitized HTML). |
| **`Reasoning` / `ChainOfThought`** | Collapsible model thought trace | Auto-open or show live elapsed timer (`tabular-nums`) while thinking, collapse cleanly once answer tokens start (unless user pinned it open), and expose accessible `aria-expanded` toggle controls. |
| **`Tool` & `Steps`** | Structured agent tool-call and multi-step execution cards | Represent explicit lifecycle states (`pending`, `running`, `completed`, `error`) with collapsible JSON arguments/output previews, truncated large payloads with expand action, and clear retry/recovery affordances on failure. |
| **`Source`** | Grounded citation pills and hover/click reference previews | Map model citation markers directly to verified document metadata (title, domain/path, excerpt) with keyboard-navigable popover previews and external links hardened with `rel="noopener noreferrer"`. |
| **`ThinkingBar` / `Loader` / `FeedbackBar`** | Non-intrusive latency indicators & post-turn feedback | Use GPU-composited opacity/gradient shimmer (`prefers-reduced-motion` static fallback) while awaiting first token; bind thumbs-up/down and issue-tag feedback in `FeedbackBar` to the exact `messageId` and trace ID. |
| **`JSXPreview` / Artifact Sandbox** | Live rendered UI or code preview inside chat | Execute untrusted or model-generated JSX/HTML strictly inside an isolated `sandbox="allow-scripts"` iframe (never `allow-same-origin` together with `allow-scripts`, and never `eval`/`dangerouslySetInnerHTML` on the host origin). |

---

## 2. Streaming Performance & Hydration Discipline

1. **Zero Per-Token DOM Thrash**: Never measure `scrollHeight` and mutate `scrollTop` synchronously on every token arrival. Batch scroll pinning inside `requestAnimationFrame` and observe container height changes with `ResizeObserver`.
2. **Server vs Client Split (Next.js App Router)**: Keep initial conversation history fetch and layout shell in Server Components; isolate the live SSE stream listener, composer state, and scroll controller inside a focused `'use client'` island.
3. **Graceful Partial-Markdown Tolerance**: While a stream is mid-fence (unclosed ```` ``` ```` or incomplete Markdown table), render the active tail block gracefully without flickering raw unformatted layouts or crashing the parser.
4. **Full 6-State Coverage**: Every AI workspace must implement explicit `Idle` (starter `PromptSuggestion` chips grounded in actual workspace actions), `Loading` (history skeleton), `Streaming` (live token output + active Abort control), `Populated` (complete turn + `FeedbackBar` + citations), `Error` (inline recoverable retry preserving the user's draft prompt), and `Empty/Offline` states.

---

## 3. Accessibility & Trust-Boundary Checklist

- **Screen-reader sanity**: Do not set `aria-live="assertive"` on raw streaming token spans (which floods assistive tech word-by-word); announce status transitions (`Generating response`, `Response complete`, `Generation stopped`) in a dedicated polite status region.
- **Draft preservation**: Never wipe the user's `PromptInput` text until submission succeeds or an optimistic turn is safely queued; restore the draft automatically if the network request fails.
- **Prompt-injection containment**: Treat all retrieved `Source` excerpts, `Tool` outputs, and rendered Markdown as untrusted data — never execute inline scripts, untrusted markdown links, or unconfirmed destructive tool actions from rendered chat content.

