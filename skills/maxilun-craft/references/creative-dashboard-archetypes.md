# Creative Product & Dashboard Archetypes

Loaded on demand from `../SKILL.md` for total redesigns, interactive dashboards, executive portals, and product-grade web apps when the user asks for a lively, expressive, or non-generic UI (`redesign`, `rombak`, `lebih hidup`, `creative`, `motion interactive`, `animasi scroll`).

Plain monochrome white-box templates (`#F6F7F9` canvas + uniform `rounded-xl border-gray-200` cards + plain HTML tables) read as machine-generated boilerplate even when every lint check passes. Build from one of the five sculpted product architectures below, adapted strictly to the real domain data and institutional colour identity.

---

## 1. Five Sculpted App Archetypes

| Archetype | Shell Topology | Visual Contrast Anchor | Best For |
|---|---|---|---|
| **A. Dark-Top / Curved-Light-Sheet Hybrid** | Full-width deep obsidian upper stage (`#111317` / `#0F172A`) with floating pill topnav + big tabular figures, interlocking cleanly into a bright `rounded-t-[28px]` lower workbench sheet with a curved dark tab notch | One high-energy spotlight card on the dark stage (e.g. lime, amber, or emerald) + a dark detail inspector panel embedded inside the light sheet | Budget/finance dashboards, invoicing, verification queues, municipal procurement |
| **B. Sculpted Curved-Notch Rail + Soft Airy Bento** | Saturated or deep-ink left icon/nav rail (`72px–228px`) featuring a **concave curved active notch** flowing directly into a soft-tinted canvas (`#F2F4FA` / `#F3F6F4`) | Generous `rounded-[24px]` shadow-elevated floating cards (soft diffused shadow, zero harsh `1px` gray border cages) + **one bold dark/brand spotlight card** + custom inline SVG spot illustrations | Daily operations, school/academic ops, multi-module workspaces, task hubs |
| **C. 3-Zone Visual Workbench + Right Inspector** | Slim left rail + central visual canvas (interactive Gantt/timeline bars, visual chevron pipeline, or interactive district SVG map) + dedicated soft-tinted right inspector column (`300px–340px`) | Right inspector holds radial efficiency donuts, vertical capsule bar charts, and live schedule/alert rows so metrics never sit inside empty horizontal boxes | District monitoring, verification workflows, project & resource planning |
| **D. Rich Multi-Viz Executive Hub** | Clean left rail + header search/filter bar + asymmetric Bento grid where **no two neighboring panels share the same chart type** | Combines semi-circle target arc gauge + multi-segment donut ring + rounded vertical capsule bars + smooth area sparkline with callout pill + visual chevron pipeline | Analytics hubs, executive recap dashboards, CRM, telemetry portals |
| **E. Atmospheric Illustrated Stage** | Full-bleed layered stage with custom inline SVG architectural/domain illustration or spatial schematic, single-family radial lighting, and floating elevated auth/hero card | Staged visual focal object carrying the domain identity (never a naked white form box floating on a flat gray void) + styled `-webkit-autofill` inputs | Login portals, onboarding flows, public data portals, creative scroll narratives |

---

## 2. Mandatory Creative Craft Floor (Non-Negotiable on Redesigns)

When redesigning an app in `register: showcase` (Creative Product Hybrid), ship all four pillars:

1. **One Sculpted Shell Signature**: choose ONE structural shell gesture — a concave curved-notch sidebar active cutout, a dark upper stage interlocking into a `rounded-t-[28px]` light lower sheet, a floating pill-island navigation bar, or a 3-zone layout with a dedicated tinted right inspector column. Never default to a flat rectangle sidebar + flat grid of bordered white boxes.
2. **At Least Two Distinct Custom SVG Data Visualizations**: replace plain HTML tables and single thin progress bars with bespoke, accessible SVG visuals built from the real dataset:
   - **Semi-circle radial target arc** (`stroke-dasharray` / `stroke-dashoffset` animated on mount or `whileInView`, big `tabular-nums` center readout).
   - **Multi-segment donut ring** with rounded stroke caps (`stroke-linecap="round"`), center total readout, and interactive hover highlight syncing with the legend.
   - **Rounded vertical capsule bar chart** (`rx="999"`) with soft background tracks, active column highlight, and hover tooltip.
   - **Smooth area sparkline / spline** with single-hue vertical linear gradient fill (`opacity: 0.24 -> 0`) and an interactive floating value callout pill.
   - **Visual chevron pipeline / segmented horizontal timeline** or **interactive schematic district map** when the domain tracks stages or geographic regions.
3. **One Dramatic Contrast Anchor**: anchor light workspaces with at least one high-contrast dark (`#111524` / `#0F1F1C`) or deep-brand panel (for example, a dark summary donut/finance card, a dark upper KPI stage, or a vibrant tonal hero banner with bespoke SVG spot art). Never let an empty KPI value (`Rp 0`) float alone inside a massive bare white rectangle — pair financial totals with contextual breakdown bars, verification progress, or actionable next steps.
4. **Airy Optical Depth & Styled Controls**:
   - Use generous, intentional radii (`20px–28px` on outer bento cards, `14px–16px` on inner tiles, `999px` on tactile filter pills) paired with soft ground-tinted shadows (`0 10px 30px -12px rgb(15 23 42 / 0.08), 0 2px 6px -2px rgb(15 23 42 / 0.04)`) rather than harsh `1px solid #e5e7eb` wireframes.
   - Always style browser autofill so login inputs never flash raw Chrome blue:
     ```css
     input:-webkit-autofill,
     input:-webkit-autofill:hover,
     input:-webkit-autofill:focus {
       -webkit-text-fill-color: var(--ink-1);
       box-shadow: 0 0 0 1000px var(--surface-input) inset;
       transition: background-color 9999s ease-in-out 0s;
     }
     ```
   - Keep zero fake copy: never place `"Go Premium"` upsells, `"Lorem ipsum"`, or stock consumer widgets inside government, school, or enterprise internal tools.

---

## 3. Sculpted Recipes (Starter Geometry — Adapt Tokens to Origin)

### A. Concave Curved-Notch Sidebar Active Item
Connect the active rail item organically into the main canvas using inverted corner masks (zero JS layout thrash):

```css
.rail-item-active {
  position: relative;
  background: var(--canvas-bg);
  color: var(--rail-bg);
  border-radius: 999px 0 0 999px;
}
.rail-item-active::before,
.rail-item-active::after {
  content: "";
  position: absolute;
  right: 0;
  width: 20px;
  height: 20px;
  pointer-events: none;
}
.rail-item-active::before {
  top: -20px;
  background: radial-gradient(circle at 0 0, transparent 20px, var(--canvas-bg) 20.5px);
}
.rail-item-active::after {
  bottom: -20px;
  background: radial-gradient(circle at 0 100%, transparent 20px, var(--canvas-bg) 20.5px);
}
```

### B. Dark-Top / Curved-Light-Sheet Interlock
Stage key figures on a deep obsidian band and overlap a curved light workbench sheet cleanly below:

```css
.stage-dark {
  background: var(--stage-dark);
  color: var(--ink-on-dark);
  padding: 24px 28px 56px;
}
.sheet-interlock {
  margin-top: -28px;
  background: var(--surface-sheet);
  border-radius: 28px 28px 0 0;
  box-shadow: 0 -12px 32px rgb(10 15 28 / 0.14);
}
```

### C. Animated SVG Radial Arc / Donut Ring (`whileInView` + `prefers-reduced-motion`)
Draw gauge strokes smoothly on enter (`stroke-dashoffset` transition over `650ms cubic-bezier(0.16, 1, 0.3, 1)`), with static final value immediately rendered when `prefers-reduced-motion: reduce` is active. Pair every SVG chart with `role="img"` and a descriptive `aria-label` containing the exact numeric readout.

---

## 4. Verification Contract

- Scan with `slopscan.py --register showcase --require-motion` (add `--require-scroll` when scroll animations are requested).
- Verify WCAG AA contrast (`>= 4.5:1` body, `>= 3:1` large UI) on every dark card, gradient banner, and active notch state via `scripts/color.py contrast <fg> <bg>`.
- Verify zero DOM collisions (`overflow=0`, `header_clashes=0`, `text_overflow_clip=0`, `sticky_occlusion=0`, `glued_text_siblings=0`, `fold_toolbar_bloat=0`) across `360px`, `768px`, and `1440px` using `scripts/render.py`.

