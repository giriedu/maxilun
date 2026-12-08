# Design-Engineering Audits, Interactive Canvases & Measured Device Frames

Practical design-engineering methods for improving existing product surfaces without erasing their identity, constructing visual exploration canvases, documenting evidence-backed design systems, and framing software inside accurate hardware bezels. Apply only the methods relevant to the active brief; none of these impose a fixed visual template or decorative quota.

---

## 1. Evidence-Backed Read-Only UI Audit

When reviewing an existing product surface for refinement (not a full identity overhaul):

1. **Preserve product identity**: Reconstruct the local visual grammar (palette, type scale, spacing rhythm, surface hierarchy, interactive affordances) directly from the live product and source styles before recommending edits.
2. **Prove every finding**: Anchor each defect to an exact rendered viewport, component file/line, and concrete breakdown (clipping, misaligned baselines, inconsistent padding, insufficient contrast, broken focus ring, dead hover/press state). Reject vague critiques.
3. **Separate accidental code from intentional tokens**: When authoring or refreshing `DESIGN.md` from a live repository or URL, distinguish deliberate brand tokens from ad-hoc one-off overrides (`!important`, hardcoded pixel tweaks, legacy wrappers). Never promote accidental hacks into documented design rules.
4. **Emit self-contained repair packets**: When handing findings to an implementing agent, group edits by component surface with exact before/after invariants and measurable verification checks rather than open-ended prose.

---

## 2. Isolated Taste Boards & Interactive Exploration Canvases

### A. Atomic Taste Extraction (6–14 Elements, Not Whole Pages)
When studying a visual reference to establish a product direction:
- Measure concrete physical values first: background/surface lightness steps, ink contrast ratios, font families, weight pairs, tracking, type scale ratios, radii, hairline border opacity, and signature motion timing.
- Build a compact board of **6 to 14 isolated interface elements** (primary/secondary button pair, input + validation state, dense data row, badge/status indicator, card/panel edge, dialog header, active tab indicator, typography specimen) rather than cloning full landing sections.
- Inspect the rendered elements side-by-side against the target product's real content before writing full pages.

### B. Interactive Component & Freeform Pan/Zoom Canvases
When creating a full-screen workbench to inspect component variants or compare design directions:
1. **Keep the canvas chrome quiet**: Use a neutral low-contrast viewport grid, minimal floating zoom/reset HUD, and zero competing marketing banners.
2. **Isolate navigation gestures from preview interaction**: Panning (space+drag, middle-click drag, trackpad two-finger scroll) and zooming (pinch / `Ctrl+wheel`) must never hijack pointer events, text selection, scrolling, or form typing inside mounted live component frames. Provide an explicit interact vs pan mode or frame focus boundary.
3. **Mount live source components**: Render real components directly from source code with real props and interactive states (`idle`, `hover`, `focus`, `loading`, `empty`, `error`) so variant comparisons reflect actual runtime behavior rather than stale screenshots.

---

## 3. Measured Hardware Device Frames

When presenting software inside phone, foldable, tablet, watch, laptop, monitor, or browser frames for release visuals, store listings, or interactive demos:

1. **Match true viewport aspect and safe areas**: Capture or mount the live UI at the device's real logical CSS viewport (accounting for status bar, camera cutout/notch, bottom home indicator, and keyboard inset) instead of stretching a desktop crop to fit a bezel.
2. **Respect physical bezel proportions**: Model outer corner radii concentrically from the screen corner radius plus bezel thickness (`R_outer = R_screen + bezel_width`), align camera islands and side buttons to measured proportions, and keep glass reflection subtle enough that UI text stays sharp.
3. **Foldables as continuous canvases**: On unfolded dual-pane devices, render one continuous spanned display surface with accurate hinge safe-zone clearance rather than placing two separate phones side by side.
4. **Match deliverable format**: Export vector/CSS frames for live interactive embeds, or calibrated PNG/MP4 frames for store assets and launch videos.

---

## 4. Distilled Design-Engineering Invariants (Opt-In Diagnostics)

Use these concrete craft checks during polish and baseline cleanup passes whenever they improve clarity or ergonomics:

| Engineering Check | Concrete Rule |
|---|---|
| **Layout-shift prevention** | Reserve media and embed dimensions explicitly with CSS `aspect-ratio` or fixed `width`/`height` attributes so content below never jumps during load. |
| **Concentric corner radii** | For nested rounded containers, compute `inner_radius = max(0, outer_radius - padding)` (or `outer_radius = inner_radius + padding`) so corners curve concentrically without pinched gaps. |
| **Readable heading balance** | Apply `text-wrap: balance` to multi-line headings and `text-wrap: pretty` to body paragraphs where supported to avoid awkward single-word orphans. |
| **Aligned numeric columns** | Apply `font-variant-numeric: tabular-nums` to counters, prices, timestamps, timers, and table metrics so digits stay vertically aligned during updates. |
| **Touch & pointer ergonomics** | Guarantee at least `44px × 44px` interactive hit targets on touch surfaces (using invisible hit-area expansion when visual icons are smaller). |
| **Tactile press feedback** | Provide subtle compositor-only active confirmation (e.g., `transform: scale(0.97)` on press, instant release) on primary interactive triggers when appropriate to the register. |
| **Trigger-anchored overlays** | Anchor popovers, dropdowns, and tooltips to their trigger origin (`transform-origin` aligned to the opening edge) so motion communicates spatial cause and effect. |
| **Spacing over divider noise** | Prefer consistent vertical/horizontal spacing rhythm and tonal grouping over stacking redundant `1px` hairline borders around every adjacent block. |

