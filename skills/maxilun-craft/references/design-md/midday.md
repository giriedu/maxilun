# Midday design brief

> A monochrome, grid-exposed finance workspace: near-black or warm off-white surfaces, monospaced numbers in 1px cells, and one green for matched items.

## Identity
Made for founders who want their runway, burn, VAT and invoices at a glance. Everything is restrained: no decorative cards, square-ish corners, tabular numerals. Trust comes from precise alignment and a single command and filter bar on top of the transaction ledger instead of layered navigation.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Dark canvas | #0c0c0c | Dark theme page |
| Dark surface | #121212 | Panels on dark |
| Dark border | #222222 | Cell lines on dark |
| Dark ink | #f5f5f3 | Text on dark |
| Light canvas | #fbfbfa | Light theme page |
| Light surface | #ffffff | Panels on light |
| Light border | #e6e6e4 | Cell lines on light |
| Muted ink | #737373 | Secondary labels |
| Matched | #22c55e | Receipt or transaction matched state |

## Type
- Numbers and ledger rows: Geist Mono (fallback JetBrains Mono), 13px, weight 400, line-height 1.45, tabular figures.
- Headings: Geist (fallback Inter), 24px, weight 500, line-height 1.2, -0.5px tracking.
- Other sizes not specified.

## Shape and space
- Corners 0 to 4px; no rounded-card styling.
- 1px borders form an exposed grid of cells.
- Spacing scale and container width not specified.
- Elevation not specified; flat is implied.

## Components
- Unified search and filter bar above the ledger.
- Transaction ledger: monospace rows in bordered cells.
- Dotted matrix charts for runway and burn.
- Invoice ledger set in monospace.
- Receipt vault where an assistant matches receipts to transactions, flagged by the green matched state.

## Motion and density
- Motion not specified.
- Density is high and tabular; numbers are the main content.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Heading | Geist (Inter fallback) | 24/1.2 | 500 | -0.5px |
| Ledger row / figure | Geist Mono (JetBrains Mono fallback) | 13/1.45 | 400 | 0, tabular figures |
| Secondary label | Geist | not given in the source; reuse the 13px mono size with muted ink #737373 | 400 | 0 |
| Everything else | Geist | not given in the source; step between 13 and 24 only as needed | 400 / 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Ledger cell | row height not given; keep to the 13/1.45 line | 0 to 4px | Surface #121212 dark or #ffffff light, 1px border #222222 / #e6e6e4 | Exposed grid; figures right-aligned in mono |
| Search / filter bar | single bar over the ledger | 0 to 4px | Surface fill, 1px cell border | Replaces breadcrumbs; one input plus filter tokens |
| Panel | padding not given | 0 to 4px | #121212 on #0c0c0c, or white on #fbfbfa | No shadow; border only |
| Matched status | inline | 0 to 4px | #22c55e dot or text | Receipt or transaction matched |
| Dotted matrix chart | grid of dots | 0 | ink on canvas | Runway and burn only |
| Muted text | none | none | #737373 | Secondary labels, light and dark |

## Borrow and avoid
Borrow: use tabular monospace for every financial figure; draw structure with 1px cell borders rather than shadows; replace breadcrumbs with one command bar.
Avoid: the brand name and logo; the exact dotted-chart styling and product screens.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas-dark: #0c0c0c;
  --color-surface-dark: #121212;
  --color-border-dark: #222222;
  --color-ink-dark: #f5f5f3;
  --color-canvas-light: #fbfbfa;
  --color-surface-light: #ffffff;
  --color-border-light: #e6e6e4;
  --color-muted: #737373;
  --color-matched: #22c55e;
  --radius-cell: 2px;
  --border-cell: 1px;
  --font-mono: 'Geist Mono', 'JetBrains Mono', ui-monospace, monospace;
  --font-heading: 'Geist', Inter, system-ui, sans-serif;
}
```
