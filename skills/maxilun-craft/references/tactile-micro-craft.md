# Tactile Micro-Craft & Design-Engineering Polish

High-precision CSS, layout stability, and micro-interaction mechanics that separate hand-built interfaces from generic machine output. Apply only where the surface benefits; never stack every technique onto one screen.

---

## 1. Zero-Jump Scrollbar Stability (`scrollbar-gutter: stable`)

Classic scrollbars (Windows, Linux, and macOS with *"Show scroll bars: Always"*) occupy `12–15 px` when content crosses an overflow threshold, causing right-aligned numerals, action chevrons, and full pages behind scroll-locking modals to jump sideways.

### Placement Decision
- **Scrolling inner panels (lists, data tables, activity queues, sidebars)**: place `scrollbar-gutter: stable;` directly on the scrolling container (`overflow-y: auto`), not on `html`.
- **Whole-page modals/drawers on a scrolling document**: place `scrollbar-gutter: stable;` on `html` so locking body scroll produces `0 px` horizontal shift.
- **Fixed-viewport app shells (`height: 100dvh; overflow: hidden`)**: omit it on `html` (which would leave an empty dead strip on classic scrollbars) and apply it only to the inner scrolling panes.
- **Centered narrow columns**: use `scrollbar-gutter: stable both-edges;` only when a right-only gutter visually unbalances centered content—never on dense tables or left-anchored sidebars.

### Guardrails
1. **No double compensation**: dialog libraries (Radix, Headless UI, MUI) often inject `padding-right` on `body` during scroll lock. Inspect computed `body` padding while a dialog is open and keep only one mechanism active.
2. **Fixed bars stay at `width: 100%`**: never pair `html { scrollbar-gutter: stable; }` with `width: 100vw` on sticky/fixed headers (`LAY-016`), because `100vw` includes the reserved gutter and overflows.
3. **Verify on classic scrollbars**: overlay scrollbars hide both the jump and the reserved strip; confirm `0 px` shift under classic scrollbars on Windows/Linux or macOS Always mode.

---

## 2. Collapsible Icon-Rail Sidebar (CSS `allow-discrete` + `@starting-style`)

Collapse a full navigation sidebar to a narrow icon rail without mounting a JavaScript animation library and without labels snapping away on frame 0:

- Keep each navigation row at a fixed height (`32–36 px` desktop, `44 px` touch) with `white-space: nowrap` so text never wraps mid-collapse.
- Keep the icon outside the fading label wrapper (`<span class="nav-label">`) so icons stay stationary while the rail narrows (`200 ms`, `cubic-bezier(0.23, 1, 0.32, 1)`).
- Pair equal durations for `opacity` and `display` using `transition-behavior: allow-discrete`, placing `@starting-style` after the base rule:
  ```css
  .nav-label {
    opacity: 1;
    transition: opacity 150ms ease-out, display 150ms allow-discrete;
  }
  .sidebar[data-collapsed="true"] .nav-label {
    opacity: 0;
    display: none;
  }
  @starting-style {
    .nav-label { opacity: 0; }
  }
  ```
- **Accessibility & touch**: use `<button aria-expanded aria-controls="<sidebar-id>">` for the toggle; give every link an explicit `aria-label` (plus tooltip/title on collapsed hover) since `display: none` removes the label from the accessibility tree; wrap hover states in `@media (hover: hover)` and disable width/opacity transitions under `prefers-reduced-motion: reduce`.
- On content-heavy shells where animating layout `width` triggers expensive reflow, prefer a `transform`-driven overlay drawer instead.

---

## 3. Dual-`layoutId` Morphing Trigger-to-Menu

For occasional profile or account menus (not high-frequency command palettes opened dozens of times per hour), expand a circular avatar button into a card as one continuous physical object—only when the project already uses `motion/react`:

1. **Two paired shared elements, one spring**: assign unique per-instance IDs via `useId()` (`${id}-surface` for the card container, `${id}-avatar` for the circular image) wrapped in `<LayoutGroup>` so multiple menus on one page never collide.
2. **Inline `borderRadius` for FLIP accuracy**: pass `style={{ borderRadius: isOpen ? 16 : 9999 }}` on the morphing surface and `style={{ borderRadius: 9999 }}` on the avatar so Motion's scale correction preserves clean corners without oval warping.
3. **Lock inner width & choreograph content**: fix the inner menu container width (`overflow: hidden`) so copy never re-wraps while the card expands; fade menu items in only after the card nears full width (`~160–180 ms` delay) and clear content quickly (`~110–120 ms`) before collapsing. Never stagger individual menu rows.
4. **Interruptible close & reduced motion**: store any close delay timer in a `ref` and clear it on rapid re-open or unmount; set `initial={false}` on `<AnimatePresence>` so the resting avatar never animates on first page paint; honor `useReducedMotion()` with `duration: 0`.
5. Without `motion/react`, never install it for a single menu—use a lightweight CSS opacity + origin-anchored popover (`@starting-style`) instead.

---

## 4. Fine-Grain Atmospheric Showcase Covers (`showcase` Register Only)

Use strictly for editorial covers, hero stages, or brand artwork—never behind dense `utility` tables or forms:

- Build atmospheric depth from **analogous hues only** (neighboring hues on the color wheel, keeping bright/cool tones high and grounded dark tones near the bottom `15–20%` so foreground contrast holds).
- Eliminate digital gradient banding by overlaying a `128×128` greyscale noise tile rendered at `devicePixelRatio` (`1 noise pixel = 1 physical pixel`, constrained near mid-grey `128 ± 70` rather than full `0–255` speckle) composited with `mix-blend-mode: overlay` at subtle opacity (`0.25–0.40`).
- Optional geometric hairline SVG patterns (concentric contours, dot grids, or acoustic lines at `<= 0.8 px` stroke) must carry a radial center mask so the headline zone stays calm and passes WCAG AA (`>= 4.5:1`) measured at the lightest point behind text.
- Freeze any slow drift animation completely under `@media (prefers-reduced-motion: reduce)`.

---

## 5. Crafted Dither / Glyph Loading Reveals (Domain-Gated)

For technical, terminal, developer, or archival editorial brands where generic grey shimmer bars feel anonymous (skip for clinical, financial-error, or dense data-entry forms):

- Paint the initial loading state with pure CSS (zero runtime JS) using deterministic seeded glyph rows clipped inside fixed-height boxes so CLS stays `0`.
- During the reveal, keep the real semantic DOM text mounted at its final coordinates (fully readable by screen readers) while running a brief (`<= 450 ms`) compositor/canvas decode wave that locks numerals through digits and unmounts cleanly on completion.
- Under `prefers-reduced-motion: reduce`, skip glyph scrambling and swap directly to the final content.

---

## 6. High-Leverage Interface Polish & Live Design-System Extraction

- **Neutral 1px media outlines**: separate photos, screenshots, and thumbnails from matching page grounds with a pure achromatic `1 px` inner/outer hairline (`rgb(0 0 0 / 0.10)` on light surfaces, `rgb(255 255 255 / 0.10)` on dark surfaces)—avoid tinted borders that look muddy over photographic edges.
- **Optical alignment & wrapping**: nudge asymmetric icons (play triangles, right arrows) `1–2 px` visually when geometric centering looks off; pair `text-wrap: balance` on headings with `text-wrap: pretty` on body paragraphs; apply `-webkit-font-smoothing: antialiased` on dark high-DPI layouts only when readability improves.
- **Tactile press & hit-area floor**: compress pressed buttons subtly (`scale(0.96)`—never below `0.95`); extend undersized icon controls via a transparent `::after` pseudo-element to hit `44×44 px` touch targets without overlapping adjacent controls.
- **Contextual icon swaps**: animate state-icon swaps (e.g., copy → check) using cross-faded opacity + subtle scale (`0.35 → 1`) with zero bounce (`bounce: 0`) rather than abrupt display toggles.
- **Codebase-to-Design-System Showcase**: when asked to document an existing app's design system, extract real CSS custom properties, Tailwind theme tokens, typography scales, and live component primitives straight from repository files into a browsable `/design-system` route displaying all 6 UI states—never invent detached mock swatches that drift from production code.
