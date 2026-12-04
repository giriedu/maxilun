# Binance design brief

> A dark, data-dense trading interface where a single yellow carries all actions and green/red carry price direction; weights stay moderate, numbers get their own face.

## Identity
Aimed at crypto traders and newcomers buying their first coin. Marketing and exchange screens live on near-black; transactional flows (deposit, buy) switch to white while keeping the same yellow button. Confidence comes from contrast and numeric clarity rather than ornament.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand yellow | #fcd535 | Primary buttons, highlights, value claims |
| Yellow pressed | #f0b90b | Active state |
| Ink | #181a20 | Text on light, text on yellow |
| Dark canvas | #0b0e11 | Main dark background |
| Dark card | #1e2329 | Panels on dark |
| Dark elevated / line | #2b3139 | Raised surfaces, dark hairlines |
| Light text on dark | #eaecef | Body copy on dark, light hairlines |
| Muted | #707a8a | Secondary text (stronger: #929aa5) |
| Light canvas | #ffffff | Transactional pages (#fafafa, #f5f5f5 for tints) |
| Up | #0ecb81 | Rising prices, buy |
| Down | #f6465d | Falling prices, sell |
| Info / accent | #3b82f6 / #2dbdb6 | Focus rings, secondary accent |

## Type
BinanceNova for text, BinancePlex for figures.
- Hero 64px / 700 / 1.1; large display 48px / 700; 40px and 32px at 600
- Titles 24, 20, 16px at 600, line-height 1.3-1.4
- Large numeric 40px / 700; table numbers 16px and 14px / 500
- Body 14px / 400 / 1.5; small 13px; caption 12px / 500
- Buttons 14px / 600; no heavy tracking or forced uppercase.

## Shape and space
- Radii: 2, 4, 6, 8, 12 and pill; standard button 6px, CTA pill when marketing.
- Spacing: 4, 8, 12, 16, 24, 32, 48, section gap 80.
- Elevation is expressed by stepping through dark greys, not by shadows.

## Components
- Yellow primary button with dark label, 6px radius, plus a pill version for hero use.
- Secondary buttons: dark-card fill on dark, white with ink on light.
- Trade buttons: solid green and red, 4px radius.
- Market tables with tabular figures, coloured change percentages.
- Cards on #1e2329 with #2b3139 outlines.
- Focus uses a blue ring rather than yellow.

## Motion and density
- Motion is not specified.
- Dense rows for market data; generous 80px spacing only on marketing bands.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | BinanceNova | 64px / 1.1 | 700 | -1px |
| Display large | BinanceNova | 48px / 1.1 | 700 | -0.5px |
| Display medium | BinanceNova | 40px / 1.15 | 600 | -0.3px |
| Display small | BinanceNova | 32px / 1.2 | 600 | 0 |
| Title | BinanceNova | 24px / 1.3, 20px / 1.35, 16px / 1.4 | 600 | 0 |
| Big number | BinancePlex | 40px / 1.1 | 700 | -0.3px |
| Table number | BinancePlex | 16px or 14px / 1.4 | 500 | 0 |
| Body | BinanceNova | 14px / 1.5 (13px small) | 400 | 0 |
| Caption | BinanceNova | 12px / 1.4 | 500 | 0 |
| Button | BinanceNova | 14px / 1 | 600 | 0 |
| Nav link | BinanceNova | 14px / 1.4 | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 40px; 12px 24px | 6px | #fcd535, ink #181a20 label | Pressed #f0b90b; disabled #3a3a1f with muted label |
| Pill button | 14px 32px | pill | yellow | Hero and marketing only |
| Secondary on dark | 12px 24px | 6px | #1e2329, light label | Light pages use white with ink |
| Buy / sell button | 8px 20px | 4px | #0ecb81 / #f6465d, light label | Solid, no outline |
| Subscribe button | 28px; 6px 16px | 4px | yellow | Compact form |
| Search / text input | 40px; 10px 16px | 8px dark, 6px light | #1e2329 on dark; white with 1px #eaecef on light | Focus shows a blue ring |
| Top nav | 64px tall | none | #0b0e11 or white | 14px/500 links |
| Markets table card | 24px padding | 12px | #1e2329, no shadow | Rows 12px vertical, BinancePlex figures, green/red change cells |
| Trust badge | 16px 20px | 8px | #1e2329 | 16px/600 label |
| Promo / feature card | 32px padding | 12px | #1e2329 | QR and photo cards |
| FAQ row | 20px vertical | 6px | transparent, hairline #2b3139 | 16px/600 question |
| CTA band | 48px padding | 12px | #1e2329 | 32px/600 headline |
| Amount card (light) | 24px padding | 8px | white, faint shadow only over imagery | 40px BinancePlex figure |
| Footer | 64px padding | none | soft light grey | 14px links |

## Borrow and avoid
Borrow:
- Give numbers a dedicated typeface so columns align and read instantly.
- Use semantic up/down colours consistently across dark and light themes.
- Build elevation from tonal steps when shadows vanish on dark.

Avoid:
- The yellow-on-black brand pairing as an identity, and the logo or name.
- Reproducing exact exchange layouts or coin imagery.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #fcd535;
  --color-action-pressed: #f0b90b;
  --color-ink: #181a20;
  --color-night: #0b0e11;
  --color-panel: #1e2329;
  --color-line-dark: #2b3139;
  --color-text-on-dark: #eaecef;
  --color-muted: #707a8a;
  --color-up: #0ecb81;
  --color-down: #f6465d;
  --radius-trade: 4px;
  --radius-control: 6px;
  --radius-card: 12px;
  --space-3: 12px;
  --space-6: 24px;
  --space-section: 80px;
  --font-text: "BinanceNova", system-ui, sans-serif;
  --font-figures: "BinancePlex", "BinanceNova", sans-serif;
}
```
