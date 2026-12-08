# Web Accessibility (WCAG / ARIA) Prioritized Remediation Playbook

Audit and repair HTML, JSX, and TSX interfaces in strict severity order so assistive technology, keyboard users, and touch devices operate without dead ends. Run `scripts/a11y_audit.py` on every changed UI surface before claiming completion.

---

## 1. Remediation Priority Ladder

### Priority 1 — Accessible Names & Semantics (Critical)
- **Icon-only controls**: Every `<button>` or `<a>` containing only an SVG/icon must provide a clear `aria-label`, `aria-labelledby`, or visually hidden text (`sr-only`), and mark the decorative `<svg aria-hidden="true">`.
- **Images**: Every `<img>` requires an `alt` attribute (`alt=""` only when purely decorative; concise functional text when informative).
- **Form fields**: Bind every `<input>`, `<select>`, and `<textarea>` to a visible `<label htmlFor="...">` (never rely on `placeholder` alone as a label). Link inline error notices via `aria-invalid="true"` and `aria-describedby="<error-id>"`.
- **Native interactive elements**: Use `<button type="button">` for actions and `<a href="...">` for navigation. Never attach `onClick` to raw `<div>` or `<span>` elements without keyboard semantics (`Enter`/`Space`), `role`, and `tabIndex={0}`.

### Priority 2 — Keyboard Navigation & Focus Management (Critical)
- **Natural tab order**: Never assign positive `tabindex` (`tabindex="1"`, `tabIndex={2}`); structure DOM order to match visual reading order.
- **Visible focus rings**: Never write `outline: none` or `outline: 0` unless replaced by an unambiguous `:focus-visible` indicator meeting `>= 3:1` contrast against adjacent pixels.
- **Dialogs, drawers & popovers**: Use native `<dialog>` or `role="dialog" aria-modal="true"` with `aria-labelledby`/`aria-label`. Move focus into the dialog on open, trap `Tab` inside modal overlays, close on `Escape`, and return focus to the invoking trigger on close.
- **Document landmarks & headings**: Set `<html lang="...">`, expose one `<main>` landmark (with a skip-to-content link when navigation precedes it), keep one top-level `<h1>` per page, and avoid jumping heading ranks (`<h1>` straight to `<h4>`).

### Priority 3 — Contrast, Live Regions & Motion Safety (High)
- **Contrast floors**: Enforce `>= 4.5:1` for normal body text, `>= 3:1` for large text (`>= 18px` bold or `>= 24px`) and UI component boundaries/icons.
- **Dynamic feedback**: Announce async toast/form status updates via `role="status"` (`aria-live="polite"`) and urgent failures via `role="alert"` (`aria-live="assertive"`). Do not spam `aria-live="assertive"` on per-token streams or rapidly ticking counters.
- **Touch targets & reduced motion**: Maintain `>= 44px × 44px` interactive hit targets and honor `@media (prefers-reduced-motion: reduce)`.

---

## 2. Mechanical Verification Command

```bash
<python> "<skill-dir>/scripts/a11y_audit.py" path/to/surface --json
```

Pair static checks with manual keyboard traversal (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, arrow keys inside composite widgets) and rendered contrast inspection.

