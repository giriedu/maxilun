# Turso design brief

> A deep teal-black developer site where every surface leans ocean-blue and a single electric mint accent, plus paired CLI commands, signals action.

## Identity
Speaks to developers adopting an edge SQLite database. The mood is a tinted dark terminal: no pure black or neutral grey, only teal-leaning darks so the mint accent glows. Geometric diagrams and edge-replication maps illustrate low latency.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #061318 | Page ground |
| Card | #0b1e26 | Card surfaces |
| Elevated | #112b36 | Raised panels |
| Hairline | #1b3d4a | Borders |
| Accent mint | #4ff8d2 | Primary buttons, highlights |
| On accent | #041014 | Text on mint buttons |
| Ink | #f0fdfa | Main text |
| Muted ink | #8ab4c2 | Secondary text |

## Type
- Display: Plus Jakarta Sans, 52px, weight 700, line-height 1.08, -1.4px tracking.
- Code and commands: JetBrains Mono, 13px, weight 500, line-height 1.5.
- Other sizes not specified.

## Shape and space
- Radius, spacing and container width not specified.
- Every background, card and border shares a hue near 195 degrees; avoid untinted black or grey.
- Dark ink on mint gives very high button contrast.

## Components
- Tabbed command strip pairing each product action with its CLI equivalent (for example a replicate command).
- Primary button: mint fill with near-black text.
- Terminal-like geometric diagrams.
- Edge replication map showing regions.

## Motion and density
- Motion not specified.
- Density not specified; content is developer-oriented with code beside copy.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | Plus Jakarta Sans | 52/1.08 | 700 | -1.4px |
| Code / command | JetBrains Mono | 13/1.5 | 500 | 0 |
| Body and other sizes | Plus Jakarta Sans | not given in the source; pick a 16/1.5 body at weight 400 in #f0fdfa or #8ab4c2 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Page | container width not given | none | #061318 | All darks share a hue near 195 degrees |
| Card | padding not given | not given | #0b1e26, 1px #1b3d4a | Raised panel: #112b36 |
| Primary button | size not given | not given | #4ff8d2, #041014 label | Dark ink on mint for contrast |
| Command strip | tabs over a mono line | not given | #0b1e26, hairline #1b3d4a | Each UI action paired with its CLI line in 13px mono |
| Muted text | none | none | #8ab4c2 | Secondary copy on dark |
| Diagram / map | not given | none | mint strokes on #061318 | Geometric lines; region dots |

## Borrow and avoid
Borrow: tint all neutrals toward the accent's neighbouring hue; show the CLI equivalent of each UI action; put dark text on a bright accent for contrast.
Avoid: the brand name, logo and mark; the specific replication-map illustration.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #061318;
  --color-card: #0b1e26;
  --color-raised: #112b36;
  --color-rule: #1b3d4a;
  --color-accent: #4ff8d2;
  --color-on-accent: #041014;
  --color-text: #f0fdfa;
  --color-text-muted: #8ab4c2;
  --font-display: 'Plus Jakarta Sans', system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', monospace;
  --size-display: 52px;
  --size-code: 13px;
}
```
