# Cloudflare design brief

> A blueprint-style developer console: amber accent on warm white, visible hairline grids, and monospace tabular numbers for live network figures.

## Identity
Written for engineers who configure edge infrastructure and want the page to feel like an engineering drawing. Sections are marked off by exposed 1px lines, sometimes dashed at intersections, and numbers are treated as telemetry. Warm neutrals keep it from reading as cold blue-gray.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Amber | #f6821f | Primary accent and calls to action |
| Deep amber | #e06d0b | Pressed or hover accent |
| Amber tint | #fff4eb | Soft highlight backgrounds |
| Canvas | #ffffff | Main page |
| Warm surface | #fbfaf8 | Alternate sections and panels |
| Code surface | #16181d | Dark code blocks |
| Ink | #1d1f20 | Headings and primary text |
| Secondary ink | #4a4f55 | Supporting text |
| Muted ink | #6d737a | Captions |
| Hairline | #e5e7eb | Standard 1px borders |
| Schematic line | #d1d5db | Grid and diagram strokes |
| Status | #059669 / #d97706 / #dc2626 | OK, warning, error |

## Type
- Display: Inter 700, 52px, line-height 1.08, tracking -1.4px.
- Heading: Inter 600, 22px, 1.25, -0.3px.
- Body: Inter 400, 15px, 1.55.
- Telemetry: JetBrains Mono 500, 13px, 1.4, -0.2px.
Request rates, latencies and PoP counts use tabular numerals and monospace labels.

## Shape and space
- Structure comes from 1px borders rather than shadows or nested cards.
- Grid lines are visible and architectural; dashes appear where lines cross.
- Radius and spacing scales are not specified.

## Components
- Topology cards: nodes joined by orthogonal SVG paths with small pulse dots showing routing and inspection.
- Settings rows: two columns, title with a one-line explanation and docs link on the left, one toggle or select on the right, divided by hairlines.
- Code blocks: near-black panels set against warm white.
- Counters: monospace live metrics with tabular alignment.

## Motion and density
- Pulse dots on diagram paths signal traffic direction.
- Density is moderate and flat: rows over cards.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | Inter | 52px / 1.08 | 700 | -1.4px |
| Heading | Inter | 22px / 1.25 | 600 | -0.3px |
| Body | Inter | 15px / 1.55 | 400 | 0 |
| Telemetry and code | JetBrains Mono | 13px / 1.4 | 500 | -0.2px, tabular numerals |

## Component specs
The source gives no pixel measures for components; the values below are the stated structure, with unspecified sizes left to your scale.
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary action | unspecified | unspecified | amber #f6821f fill | Pressed or hover #e06d0b |
| Soft highlight | unspecified | unspecified | amber tint #fff4eb | Callouts and selected rows |
| Settings row | two columns | none | 1px #e5e7eb dividers, no shadow | Title, one-line help and docs link left; toggle or select right |
| Topology card | unspecified | unspecified | 1px border on warm #fbfaf8 | Orthogonal SVG paths, pulse dots show traffic direction |
| Schematic grid | n/a | n/a | #d1d5db strokes, dashes at crossings | Architectural background |
| Code block | unspecified | unspecified | #16181d fill on warm white | Mono 13px |
| Metric counter | n/a | n/a | monospace, tabular | Live request rates, latency, PoP counts |
| Status marker | n/a | n/a | #059669 / #d97706 / #dc2626 | OK, warning, error |

## Borrow and avoid
Borrow: let visible hairlines carry structure instead of boxes; use tabular monospace for any live number; warm the neutrals to soften a technical look.
Avoid: the orange cloud logo and product names; the exact topology diagram style.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-accent: #f6821f;
  --color-accent-deep: #e06d0b;
  --color-accent-tint: #fff4eb;
  --color-canvas: #ffffff;
  --color-warm: #fbfaf8;
  --color-code: #16181d;
  --color-ink: #1d1f20;
  --color-ink-2: #4a4f55;
  --color-ink-3: #6d737a;
  --color-line: #e5e7eb;
  --color-schematic: #d1d5db;
  --color-ok: #059669;
  --color-warn: #d97706;
  --color-error: #dc2626;
  --font-sans: "Inter", -apple-system, BlinkMacSystemFont, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, monospace;
}
```
