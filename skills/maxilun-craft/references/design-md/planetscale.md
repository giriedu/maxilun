# PlanetScale design brief

> A near-black database console with orange as the lone action colour and green-red schema diffs standing in for decoration.

## Identity
Aimed at engineers deploying schema changes, the interface borrows the language of version control: branches, deploy requests, commit graphs. About nine tenths of the screen is neutral slate. Colour is kept for things that need attention: the deploy button, latency anomalies, and diff lines.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Orange primary | #f97316 | Deploy and primary actions |
| Dark canvas | #090a0f | Page background |
| Dark surface | #11131a | Panels |
| Elevated surface | #181b24 | Raised cards, menus |
| Hairline | #232734 | 1px borders |
| Ink | #f8fafc | Primary text |
| Muted ink | #94a3b8 | Secondary text |
| Diff add text | #34d399 | Added DDL lines |
| Diff add fill | rgba(16,185,129,0.14) | Added line background |
| Diff delete text | #f87171 | Removed DDL lines |
| Diff delete fill | rgba(239,68,68,0.14) | Removed line background |

## Type
- Inter for interface and headings; JetBrains Mono for SQL.
- Display 48/600/1.1 with -1.5px tracking.
- SQL 13/400/1.55.
- Other sizes: not specified.

## Shape and space
- 1px slate borders define panels on a dark ground.
- Radii, spacing scale, container width: not specified.
- Neutral-first: chroma only where meaning requires it.

## Components
- Commit-graph rail: SVG lines showing main versus a deploy request branch.
- Schema diff viewer: ALTER TABLE additions tinted green, drops tinted red.
- Migration stepper: progress indicator for zero-downtime deploys.
- Query insights table: dense rows for latency data, with anomalies coloured.
- Primary button: orange fill.
- Branch topology graph.

## Motion and density
- Motion: not specified.
- Dense, table and code oriented; mono type for anything that is data.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display | Inter | 48px / 1.1 | 600 | -1.5px |
| Interface and headings below display | Inter | not specified | not specified | Keep neutral ink #f8fafc / #94a3b8 for hierarchy |
| SQL and data | JetBrains Mono | 13px / 1.55 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | not specified | not specified | #f97316 fill | Deploy and other single main action |
| Panel | not specified | not specified | #11131a, 1px #232734 border | Sits on #090a0f page |
| Raised card / menu | not specified | not specified | #181b24, 1px #232734 | One luminance step above panel |
| Diff added line | not specified | none | rgba(16,185,129,0.14) fill, #34d399 text | Mono 13px |
| Diff removed line | not specified | none | rgba(239,68,68,0.14) fill, #f87171 text | Mono 13px |
| Commit-graph rail | not specified | none | SVG lines on dark ground | main versus deploy-request branch |
| Migration stepper | not specified | not specified | Orange for the active step | Zero-downtime progress |
| Insights table | not specified | none | Dense rows, 1px #232734 dividers | Anomalous latency cells coloured |

## Borrow and avoid
Borrow: tint diff backgrounds at low alpha and colour only the text delta; reserve chroma for status and one action; use a graph rail to show lineage.
Avoid: PlanetScale name and logo; the exact orange-on-obsidian combination as a brand imitation.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #f97316;
  --color-canvas: #090a0f;
  --color-panel: #11131a;
  --color-raised: #181b24;
  --color-hairline: #232734;
  --color-ink: #f8fafc;
  --color-ink-muted: #94a3b8;
  --color-add-text: #34d399;
  --color-add-fill: rgba(16, 185, 129, 0.14);
  --color-del-text: #f87171;
  --color-del-fill: rgba(239, 68, 68, 0.14);
  --font-ui: Inter, system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
  --font-size-display: 48px;
  --font-size-sql: 13px;
}
```
