# Composable React Motion Primitives Catalog

Opt-in architectural catalog of composable interface motion primitives. Select only primitives that improve spatial continuity, hierarchy, or feedback for the active Brief (no motion quotas, per project discipline). Every primitive must stay compositor-friendly (`transform`, `opacity`, `clip-path`) and provide an accessible `prefers-reduced-motion` fallback.

---

## 1. Layout, Container & Shared-Element Primitives

| Primitive Pattern | Purpose & Ideal Use | Implementation & Accessibility Contract |
|---|---|---|
| **Shared Active Indicator (`AnimatedBackground`)** | Sliding highlight across tabs, segmented controls, or filter pills | Share one `layoutId` per control group (unique per mounted group instance via `useId()`), drive via transform spring, and keep `aria-selected` / `aria-current` synced on native `<button>`/`<a>`. |
| **Staggered Collection (`AnimatedGroup`)** | Coordinated entrance for short related lists or bento clusters | Cap total cascade duration (`<= 450ms`), reveal on `InView` once (`once: true`), and skip stagger entirely under `prefers-reduced-motion`. |
| **Indexed Content Switch (`TransitionPanel`)** | Multi-step wizards, tab panels, or onboarding panes | Animate directional `translateX` + `opacity` using `AnimatePresence mode="popLayout"`, preserve container height smoothly without jumping controls below, and manage focus cleanly on step change. |
| **Morphing Overlay (`MorphingDialog` / `MorphingPopover`)** | Card-to-modal or trigger-to-popover shared-element expansion | Pair trigger and surface via matching `layoutId`, trap keyboard focus when open, close on `Escape` and backdrop click, restore focus to trigger on close, and snap instantly when reduced motion is active. |
| **Smooth Disclosure (`Accordion` / `Disclosure`)** | FAQ items, inspector drawers, collapsible traces | Prefer CSS Grid `grid-template-rows: 0fr -> 1fr` or measured `clip-path` over animating `height` directly; expose `aria-expanded` and `aria-controls`. |
| **Adaptive Bars (`ToolbarDynamic` / `ToolbarExpandable` / `Dock`)** | Contextual command bars, search-expanding toolbars, icon docks | Compute dock/bar magnification from pointer distance via spring motion values (never React `useState` per pixel); keep static keyboard tab order stable without shifting hit targets off-screen. |

---

## 2. Typography & Numeric Motion Primitives

- **Structured Text Reveals (`TextEffect`, `TextLoop`, `TextMorph`, `TextRoll`, `TextScramble`)**:
  - Keep `aria-label` or an `sr-only` copy of the full plain text on the wrapper and mark split character/word spans `aria-hidden="true"` so screen readers never spell out animated letters.
  - Limit per-character choreography to short display strings (`<= 40` glyphs); use word or line granularity for body text.
  - Under `prefers-reduced-motion`, crossfade or swap immediately without scrambling or rolling glyphs.
- **Shimmer & Status Accents (`TextShimmer`, `TextShimmerWave`, `SpinningText`)**:
  - Animate `background-position` or compositor `transform` on a gradient mask; reserve continuous shimmer strictly for active loading/thinking states and stop once settled.
- **Digit Counters (`AnimatedNumber`, `SlidingNumber`)**:
  - Always set `font-variant-numeric: tabular-nums` so columns never jitter horizontally during transitions; render individual digit drums for `SlidingNumber` with `overflow: hidden` and static digit fallback when reduced motion is enabled.

---

## 3. Pointer, Scroll & Visual-Depth Primitives

- **Pointer Surfaces (`Magnetic`, `Tilt`, `Spotlight`, `Cursor`)**:
  - Gate pointer-tracking effects behind `@media (hover: hover) and (pointer: fine)` so touch devices never suffer stuck hover offsets.
  - Drive coordinates via spring motion values / CSS custom properties updated inside `requestAnimationFrame`, never calling `setState` on `mousemove`.
- **Ambient Edge Depth (`GlowEffect`, `BorderTrail`, `ProgressiveBlur`)**:
  - Use **Progressive Blur** (stacked directional `mask-image` blur layers at viewport edges or scroll reveals) as an opt-in showcase/marketing scroll device; cap individual blur radii (`<= 24px`), limit active layers, and fall back to clean gradient scrims under `prefers-reduced-motion` or constrained GPUs.
  - Animate `BorderTrail` along SVG `offset-path` or rotating conic gradient behind a crisp inner surface clip so borders never trigger layout recalculation.
- **Continuous & Comparative Media (`InfiniteSlider`, `Carousel`, `ImageComparison`, `ScrollProgress`, `InView`)**:
  - **`InfiniteSlider`**: Duplicate track items once, animate `translateX(0 -> -50%)`, pause on hover/focus, and stop auto-scroll under `prefers-reduced-motion`.
  - **`Carousel`**: Require genuinely distinct slides (never wrap a single item), ship accessible Previous/Next buttons + slide indicator status + touch swipe + pause control.
  - **`ImageComparison`**: Bind split divider to both pointer drag and keyboard arrow keys (`role="slider"`, `aria-valuemin="0"`, `aria-valuemax="100"`, `aria-valuenow`).
  - **`ScrollProgress`**: Drive `transform: scaleX(...)` via CSS `animation-timeline: scroll()` (with `transform-origin: left`) or a single passive `useScroll` spring — never animate `width`.

