# Browser Motion Performance Budget & Remediation Guide

Diagnose and eliminate animation jank, dropped frames, and excessive GPU memory usage by aligning every web animation with the browser rendering pipeline. Run `scripts/motion_perf_audit.py` before shipping any animated surface.

---

## 1. Browser Rendering Pipeline Cost Model

Every frame budget at `60 Hz` is `16.67 ms` (`8.33 ms` at `120 Hz` ProMotion displays). Properties sit at four distinct cost tiers:

1. **Composite Only (Fastest — Target Here)**: `transform` (`translate`, `scale`, `rotate`), `opacity`, `clip-path`, and compositor-promoted `filter` on small layers. Runs off the main thread on the GPU compositor without re-measuring geometry.
2. **Paint (Moderate — Avoid in Continuous Loops)**: `color`, `background-color`, `border-color`, `box-shadow`, `background-position`. Triggers texture rasterization and GPU upload each frame. Replace animated `box-shadow` with a static shadow on a pseudo-element whose `opacity` animates instead.
3. **Layout / Reflow (Expensive — Never Animate Continuously)**: `width`, `height`, `top`, `left`, `right`, `bottom`, `margin`, `padding`, `border-width`, `font-size`, `gap`. Forces full geometric recalculation for the element and downstream siblings every frame.
4. **Forced Synchronous Layout / Layout Thrash (Critical Bug)**: Reading geometric properties (`offsetTop`, `offsetHeight`, `clientWidth`, `scrollHeight`, `getBoundingClientRect()`) immediately after writing styles inside a `scroll` or `requestAnimationFrame` callback forces synchronous reflow mid-frame.

---

## 2. Prioritized Remediation Rules

| Priority | Rule ID | Defect Pattern | Concrete Fix |
|---|---|---|---|
| **Critical** | `PERF-M01` | `transition: all` / `transition-property: all` | List explicit compositor properties (`transition: transform 180ms ease-out, opacity 180ms ease-out`). |
| **Critical** | `PERF-M02` | Animating `width`, `height`, `top`, `left`, `margin`, or `padding` | Switch to `transform: translate3d(...)` / `scale(...)` / `clip-path`, or CSS Grid `0fr -> 1fr` for discrete accordions. |
| **Critical** | `PERF-M03` | Layout reads (`getBoundingClientRect`, `offsetTop`, `scrollHeight`) inside scroll listeners | Replace with `IntersectionObserver`, CSS Scroll-Driven Animations (`animation-timeline: scroll()` / `view()`), or cache geometry once on `ResizeObserver`. |
| **High** | `PERF-M04` | Oversized `backdrop-filter: blur(>24px)` or continuously animated `filter: blur(...)` across large containers | Clamp blur radius (`<= 24px`), localize blur to small edge masks or headers, or crossfade a pre-blurred layer's `opacity`. |
| **High** | `PERF-M05` | Blanket `will-change` on `*`, `body`, `html`, or dozens of idle cards | Apply `will-change: transform, opacity` strictly to actively animating elements and remove it on animation end so VRAM does not explode on mobile GPUs. |
| **High** | `PERF-M06` | Missing `prefers-reduced-motion` guard | Wrap non-essential motion in `@media (prefers-reduced-motion: reduce)` (or Framer Motion `useReducedMotion()` / `<MotionConfig reducedMotion="user">`) to disable parallax, auto-scroll, and large translations while preserving state changes. |

---

## 3. Mechanical Verification Command

Run the static motion performance auditor on any CSS, HTML, or React component directory:

```bash
<python> "<skill-dir>/scripts/motion_perf_audit.py" path/to/src --json
```

Pair static auditing with a real browser check whenever scroll choreography or WebGL layers are active: inspect Chrome DevTools **Performance** (confirm zero red Layout Shift / long Recalculate Style bars) and **Layers** (verify promoted GPU layers stay bounded in count and pixel area).

