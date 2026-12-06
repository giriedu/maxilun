# Native React `<ViewTransition>` Choreography

Use React's built-in `<ViewTransition>` primitive (backed by the browser's `document.startViewTransition`) to express spatial continuity across route changes, Suspense resolves, list reorders, and shared-element zoom transitions without shipping a heavy animation runtime.

---

## 1. Purpose & Implementation Priority

Add a `<ViewTransition>` only when it clarifies *where an object went* or *what changed*. Unsupported browsers degrade cleanly to instant updates with zero errors.

Evaluate patterns in descending value order and implement every one the surface genuinely benefits from:

| Priority | Pattern | Spatial Meaning | Trigger Mechanism |
|---|---|---|---|
| **1** | **Shared element (`name`)** | Same entity moving from summary/card into detail view | Named `<ViewTransition name={...}>` unmounts in old view as identical `name` mounts in new view |
| **2** | **Suspense reveal** | Asynchronous data or media resolving cleanly | `<ViewTransition enter="..." exit="...">` wrapping Suspense boundary or fallback/content |
| **3** | **List identity** | Existing rows re-sorting or filtering in place | Per-item `<ViewTransition key={item.id}>` inside transition-driven filter/sort |
| **4** | **Enter / Exit disclosure** | Panel, toast, or drawer appearing/disappearing | `<ViewTransition enter="..." exit="...">` inserted/removed inside `startTransition` |
| **5** | **Route transition** | Navigating deeper or stepping back in hierarchy | Layout-level `<ViewTransition>` keyed with `addTransitionType` |

---

## 2. Directional Discipline (Hierarchical vs Lateral)

- **Hierarchical or ordered navigation** (list → detail, wizard step next/back, paginated carousel): classify the transition via `addTransitionType('nav-forward')` or `addTransitionType('nav-back')` inside `startTransition` so CSS can slide forward from the trailing edge and back from the leading edge.
- **Lateral navigation** (peer tabs, top-level navbar switches): use a subtle cross-fade or `default="none"`. Never apply left/right directional slides to unordered sibling tabs—it falsely implies parent-child depth.
- **Background revalidation / silent refresh**: pass `default="none"` so polling updates never flash or distract active reading.

---

## 3. Critical React Placement & Runtime Rules

1. **Runtime availability**: Next.js App Router bundles React canary support internally (do not force-install `react@canary` inside Next.js). Outside Next.js, confirm the installed React version exports `ViewTransition` and `addTransitionType` before wiring them.
2. **Must precede DOM nodes for enter/exit**: `<ViewTransition>` only detects insertion/removal when it wraps the mounting DOM node directly—wrapping `<ViewTransition>` *inside* a static `<div>` suppresses enter/exit activation:
   ```tsx
   // Correct: ViewTransition is the outermost boundary around the toggled node
   {isOpen && (
     <ViewTransition enter="panel-enter" exit="panel-exit">
       <aside className="detail-drawer">...</aside>
     </ViewTransition>
   )}
   ```
3. **Transition-only activation**: plain synchronous `setState` does not trigger a View Transition. Trigger UI state updates through `startTransition`, `useDeferredValue`, `<Suspense>`, or framework router transitions.
4. **Unique active `name` per frame**: two mounted `<ViewTransition>` instances sharing the same `name` simultaneously abort the browser snapshot. Scope names with stable entity IDs (e.g., `name={`invoice-${invoice.id}`}`).
5. **Never call `document.startViewTransition` manually** alongside React `<ViewTransition>`—React coordinates snapshot timing automatically.

---

## 4. Minimal CSS Pseudo-Element Guardrails

Keep custom CSS rules scoped to named classes (`::view-transition-old(.panel-exit)`, `::view-transition-new(.panel-enter)`) using compositor-only `transform` and `opacity` (`180–280 ms`, `--ease-enter` / `--ease-exit`), and collapse durations to instant under reduced motion:

```css
@media (prefers-reduced-motion: reduce) {
  ::view-transition-group(*),
  ::view-transition-old(*),
  ::view-transition-new(*) {
    animation-duration: 0.01ms !important;
  }
}
```
