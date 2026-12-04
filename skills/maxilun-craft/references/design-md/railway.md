# Railway design brief

> An infrastructure console on a dark plum-slate canvas, where services are nodes on an infinite grid and details slide out in a side drawer.

## Identity
For developers deploying services, databases and jobs. Instead of nested menus and breadcrumbs, the whole project is drawn as a 2D topology that you pan across. The mood is deep, techy and calm, with violet as the only brand colour and traffic-light colours for status.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #13111c | Infinite dot-grid background |
| Node surface | #1b1828 | Service cards |
| Drawer surface | #171522 | Right-hand detail panel |
| Node border | #2d2842 | Card outlines |
| Brand violet | #8b5cf6 | Selection and primary action |
| Deployed | #10b981 | Healthy status |
| Building | #f59e0b | In-progress status |
| Crashed | #ef4444 | Failed status |
| Ink | #f5f3ff | Primary text |
| Muted ink | #9ca3af | Secondary text |

## Type
Inter for interface, JetBrains Mono for logs.
- Node title 15px / 600 / 1.3 / -0.2px
- Log text 12.5px / 400 / 1.5 monospace
- Other sizes are not specified.

## Shape and space
- Radii and spacing scale: not specified.
- Services sit on a dot-grid canvas joined by orthogonal dependency connectors.
- Depth through tonal steps between canvas, drawer and node.

## Components
- Service node: dark card with violet-tinted border and status dot.
- Detail drawer: opens in place from the right when a node is clicked.
- Dependency connectors: right-angle lines between nodes.
- Live log drawer in monospace.
- Status chips for deployed, building and crashed.

## Motion and density
- Drawer slides open on selection; durations not specified.
- Spatial rather than list-based density: panning replaces navigation levels.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Node title | Inter | 15px / 1.3 | 600 | -0.2px |
| Log text | JetBrains Mono | 12.5px / 1.5 | 400 | 0 |
| Primary text | Inter | colour #f5f3ff | n/a | n/a |
| Secondary text | Inter | colour #9ca3af | n/a | n/a |

Only the node title and log text were measured; derive drawer headings and body from the node title size.

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Canvas | infinite, pannable | none | #13111c with dot grid | Pan replaces navigation |
| Service node | not measured | not measured | #1b1828 fill, 1px #2d2842 border | Violet #8b5cf6 on selection |
| Detail drawer | right-hand panel | none | #171522 | Slides in on node selection |
| Connector | thin orthogonal line | right angles | #2d2842 or violet when selected | Joins dependent services |
| Log pane | inside drawer | none | mono 12.5px / 1.5 | Live output |
| Status dot | small | full | green #10b981, amber #f59e0b, red #ef4444 | Deployed, building, crashed |

## Borrow and avoid
Borrow:
- Show system structure spatially so relationships are visible without breadcrumbs.
- Open details in a side drawer to keep context in view.
- Reserve green, amber and red strictly for status.

Avoid:
- Railway's name, logo and exact violet-on-plum identity.
- Copying their node and connector artwork.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-canvas: #13111c;
  --color-node: #1b1828;
  --color-drawer: #171522;
  --color-node-line: #2d2842;
  --color-brand: #8b5cf6;
  --color-ok: #10b981;
  --color-busy: #f59e0b;
  --color-fail: #ef4444;
  --color-ink: #f5f3ff;
  --color-ink-muted: #9ca3af;
  --font-ui: "Inter", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
  --size-node-title: 15px;
  --size-log: 12.5px;
}
```
