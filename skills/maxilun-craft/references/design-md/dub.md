# Dub design brief

> Sharp light-mode SaaS: white cards with fine gray borders on a pale canvas, and link rows that carry live click counts.

## Identity
A link-management and attribution product for marketers and developers. It shows that a business tool can look precise without a dark theme: clean white panels, restrained black actions, and small data cues inside every row.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #f9fafb | Page background |
| Card | #ffffff | Panels, link rows |
| Hover | #f3f4f6 | Row and control hover |
| Border | #e5e7eb | 1px card outlines |
| Ink | #111827 | Headings, body |
| Muted ink | #6b7280 | Secondary text |
| Primary | #000000 | Main button (white text) |
| Blue | #2563eb | Links, highlights |
| Emerald | #10b981 | Positive status |

## Type
- Display: Satoshi (Inter fallback), 48px / 700 / 1.1, tracking -1.4px.
- Body and UI: Inter 14px / 400 / 1.5.
- Click counts use tabular numerals so columns align.

## Shape and space
- Radii 8-12px on cards and controls.
- Elevation limited to a faint 0 1px 2px shadow at about 4% black plus the border.
- Hero headers sit over a radial grid pattern that fades out with a mask.
- Spacing scale and container width: not specified.

## Components
- Link row: short link, destination with favicon, copy button, click-count badge.
- Hover on the badge reveals a small sparkline tooltip.
- Primary button: black fill, white label.
- Cards: white on the gray canvas, bordered rather than shadowed.

## Motion and density
- Compact 14px rows suit a dense list view.
- Sparkline tooltip on hover; other motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | Satoshi, Inter, system-ui | 48/1.1 | 700 | -1.4px |
| Body and UI | Inter, system-ui | 14/1.5 | 400 | 0 |
| Click count | Inter | 14/1.5 | 400, tabular numerals | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | not specified | 8px to 12px | #000000 fill, white label | Only action color |
| Card | not specified | 8px to 12px | #ffffff, 1px #e5e7eb, 0 1px 2px at 4% black | Sits on #f9fafb canvas |
| Link row | 14px type | 8px to 12px | white card, 1px #e5e7eb | Hover #f3f4f6 |
| Short link | 14px / 1.5 | none | #111827 text | Favicon beside destination |
| Destination URL | 14px / 1.5 | none | #6b7280 text | Favicon prefix |
| Copy button | not specified | 8px | ghost, #6b7280 glyph | Hover #f3f4f6 |
| Click-count badge | not specified | 8px | #f3f4f6 fill, tabular numerals | Hover reveals sparkline tooltip |
| Link text | 14px | none | #2563eb | Highlights and links |
| Positive status | 14px | none | #10b981 | Success only |
| Hero header | not specified | none | #f9fafb with radial grid pattern, masked fade | 48px display headline |

## Borrow and avoid
Borrow: border-first cards on a faint gray canvas; inline micro-charts in list rows; black as the single action color.
Avoid: the Dub name, logo and copy; the exact grid-mask hero artwork.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #f9fafb;
  --color-card: #ffffff;
  --color-hover: #f3f4f6;
  --color-border: #e5e7eb;
  --color-ink: #111827;
  --color-ink-muted: #6b7280;
  --color-action: #000000;
  --color-link: #2563eb;
  --color-positive: #10b981;
  --radius-sm: 8px;
  --radius-md: 12px;
  --shadow-card: 0 1px 2px rgba(0, 0, 0, 0.04);
  --font-display: Satoshi, Inter, system-ui, sans-serif;
  --font-body: Inter, system-ui, sans-serif;
}
```
