# Neon design brief

> A pitch-black database console lit by a single phosphor-green accent, with compute gauges and branch trees as the visual set pieces.

## Identity
Targeted at developers provisioning serverless Postgres. The page is near-black and technical, with one electric green marking anything active: a branch, a scaling curve, a main action. Monospace is used wherever data or connection details appear.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #0a0b0d | Page |
| Surface 1 | #121418 | Panels |
| Surface 2 | #181b20 | Raised panels |
| Hairline | #262930 | Borders |
| Phosphor green | #00e599 | CTAs, active branches, scaling curves |
| On-green | #090a0c | Label color on green fills |
| Ink | #f3f4f6 | Primary text |
| Muted | #9ca3af | Secondary text |

## Type
- Display: Inter 600, 56px, line-height 1.06, tracking -1.8px.
- Mono: JetBrains Mono 400, 13px, 1.5.
- Other sizes are not specified.
Big tight Inter headlines, monospace for strings and metrics.

## Shape and space
- Flat tonal layers separated by thin borders.
- Radius and spacing scales are not specified.

## Components
- Primary button: green fill with near-black text for crisp legibility.
- Connection drawer: shows pooled and direct connection strings, with framework tabs (Drizzle, Prisma, Next.js, psql) and a masked password toggle.
- Autoscaling gauge: a curve covering a compute range of 0.25 to 4 units.
- Branch tree: active branches highlighted in green.

## Motion and density
- Gauges and branch views are implied to be live; timings not specified.
- Moderate density.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | Inter | 56px / 1.06 | 600 | -1.8px |
| Mono | JetBrains Mono | 13px / 1.5 | 400 | 0 |

The source defines only these two roles; keep body copy in Inter at a neutral size and monospace for strings and metrics.

## Component specs
Sizes are not given in the source; structure and colors are.
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | unspecified | unspecified | #00e599 fill, #090a0c label | Near-black text for contrast |
| Panel | unspecified | unspecified | #121418 with 1px #262930 | Raised variant #181b20 |
| Page canvas | n/a | n/a | #0a0b0d | Flat, no gradients |
| Connection drawer | unspecified | unspecified | panel fill | Pooled and direct strings, tabs for Drizzle, Prisma, Next.js, psql, masked password toggle |
| Framework tabs | unspecified | unspecified | muted text, ink when active | Mono labels |
| Autoscaling gauge | unspecified | n/a | green curve on dark panel | Range 0.25 to 4 compute units |
| Branch tree | row per branch | n/a | active branch green | Mono names |
| Connection string | unspecified | unspecified | inset panel, 13px mono | Copy action |

## Borrow and avoid
Borrow: spend one saturated accent only on what is live or primary; put copyable technical strings in a tabbed drawer; use monospace for data.
Avoid: the Neon name and logo; the exact gauge and branch diagrams.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #0a0b0d;
  --color-panel: #121418;
  --color-panel-raised: #181b20;
  --color-line: #262930;
  --color-phosphor: #00e599;
  --color-on-phosphor: #090a0c;
  --color-ink: #f3f4f6;
  --color-muted: #9ca3af;
  --size-display: 56px;
  --size-mono: 13px;
  --track-display: -1.8px;
  --font-sans: "Inter", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", monospace;
}
```
