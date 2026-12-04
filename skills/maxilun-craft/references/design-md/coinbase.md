# Coinbase design brief

> A white, pill-button fintech page where one electric blue marks every decision and light weights keep the tone composed rather than loud.

## Identity
The site speaks to people trusting an exchange with money, so it avoids trading-floor excitement. Large display type is set at regular weight, surfaces are white or near-black, and blue appears only on actions and key glyphs. Bands alternate between light and dark with product UI cards doing the explaining.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Blue primary | #0052ff | Primary buttons, accents |
| Blue pressed | #003ecc | Active state |
| Blue disabled | #a8b8cc | Disabled button |
| Ink | #0a0b0d | Headlines, dark bands |
| Body | #5b616e | Paragraphs |
| Muted | #7c828a | Meta, placeholders |
| Canvas | #ffffff | Default bands |
| Soft grey | #f7f7f7 | Alternate light band |
| Strong grey | #eef0f3 | Secondary buttons, search, badges |
| Hairline | #dee1e6 | Borders, dividers |
| Dark elevated | #16181c | Cards on dark |
| Up | #05b169 | Price gains |
| Down | #cf202f | Price losses |
| Yellow accent | #f4b000 | Occasional highlight |

## Type
- Coinbase Display for large headlines, Coinbase Sans for body and UI, Coinbase Mono for figures.
- Display 80/400/1.0 (-2px), 64 (-1.6px), 52 (-1.3px), 44/1.09 (-1px), then 36 and 32 in the sans.
- Titles 18/600 and 16/600; body 16/400/1.5; small 14 and 13.
- Buttons 16/600; nav 14/500; price figures 18/500 mono.
- Display tracking tightens as size grows; weight stays 400.

## Shape and space
- Radii: 4, 8, 12 (inputs), 16, 24 (cards), pill (buttons, search, badges), circle for asset icons.
- Spacing 4, 8, 12, 16, 20, 24, 32, 48; 96px between bands.
- Cards use 32px padding; footer 64px by 48px.
- Separation through alternating band colours and light hairlines; no shadow language.

## Components
- Primary button: blue pill, 44px tall, 12x20 padding; hero variant 56px with 16x32.
- Secondary: grey pill on light, charcoal pill on dark, transparent outline on dark.
- Nav: 64px, white or near-black to match band.
- Product UI cards: 24px radius, white or elevated dark.
- Asset row: 16px vertical padding with circular 32px icon and green or red price cell.
- Search input: grey pill, 44px; standard input 48px, 12px radius.
- Pricing tiers: white cards, featured one dark.

## Motion and density
- Motion: not specified.
- Moderate density; list rows are airy, copy blocks short.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display mega | Coinbase Display | 80px / 1.0 | 400 | -2px |
| Display XL / L | Coinbase Display | 64px / 1.0; 52px / 1.0 | 400 | -1.6px; -1.3px |
| Display M | Coinbase Display | 44px / 1.09 | 400 | -1px |
| Display S / title L | Coinbase Sans | 36px / 1.11; 32px / 1.13 | 400 | -0.5px; -0.4px |
| Title M / S | Coinbase Sans | 18px / 1.33; 16px / 1.25 | 600 | 0 |
| Body | Coinbase Sans | 16px / 1.5 (700 for strong); 14px / 1.5 | 400 | 0 |
| Caption | Coinbase Sans | 13px / 1.5; 12px / 1.5 | 400; 600 | 0 |
| Button | Coinbase Sans | 16px / 1.15 | 600 | 0 |
| Nav link | Coinbase Sans | 14px / 1.4 | 500 | 0 |
| Price figures | Coinbase Mono | 18px / 1.4 | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 44px, 12px 20px | pill | #0052ff, white text | Pressed #003ecc; disabled #a8b8cc |
| Large CTA | 56px, 16px 32px | pill | #0052ff | Hero use |
| Secondary button | 44px, 12px 20px | pill | #eef0f3, ink text; dark: #16181c | Same size as primary |
| Outline on dark | 44px, 11px 19px | pill | Transparent, 1px white border | Padding shrinks to offset border |
| Text button | none | none | Blue text | 16px 600 |
| Top nav | 64px | 0 | White or #0a0b0d | 14px 500 links |
| Product UI card | 32px | 24px | White or #16181c | Layered on hero bands |
| Feature / pricing card | 32px | 24px | White | Featured tier uses #0a0b0d |
| Text input | 48px, 14px 16px | 12px | White, #dee1e6 border | 16px body |
| Search input | 44px, 12px 20px | pill | #eef0f3 | Pill field |
| Badge | 4px 12px | pill | #eef0f3, 12px 600 | |
| Asset row | 16px 0 | 0 | Transparent, hairline divider | 32px circular icon on #eef0f3 |
| Price cell | none | none | #05b169 up, #cf202f down | Mono 18px |
| Footer | 64px 48px | 0 | White, #5b616e 14px | Legal line 13px #7c828a |

## Borrow and avoid
Borrow: single saturated action colour on a neutral base; regular-weight oversized display type; red and green reserved for market direction.
Avoid: Coinbase name, logo glyph and licensed typefaces; the exact blue pill CTA lookalike.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #0052ff;
  --color-action-pressed: #003ecc;
  --color-ink: #0a0b0d;
  --color-body: #5b616e;
  --color-muted: #7c828a;
  --color-canvas: #ffffff;
  --color-band: #f7f7f7;
  --color-fill: #eef0f3;
  --color-hairline: #dee1e6;
  --color-dark: #0a0b0d;
  --color-dark-raised: #16181c;
  --color-up: #05b169;
  --color-down: #cf202f;
  --radius-input: 12px;
  --radius-card: 24px;
  --radius-pill: 100px;
  --space-section: 96px;
  --font-display: "Coinbase Display", system-ui, sans-serif;
  --font-body: "Coinbase Sans", sans-serif;
}
```
