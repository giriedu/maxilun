# ClickHouse design brief

> A near-black developer-database site where neon yellow is the only brand signal, used on buttons, big stats and a few solid bands.

## Identity
Built for engineers who want speed and proof. Heavy Inter headlines and large yellow numbers sit on black, while code windows and product fragments are dropped straight into dark cards. Yellow is rationed so that each use reads as a deliberate highlight.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Volt yellow | #faff69 | Primary buttons, stats, solid CTA bands |
| Yellow pressed | #e6eb52 | Active button |
| Canvas | #0a0a0a | Page background |
| Ink | #ffffff | Headlines |
| Body | #cccccc | Paragraphs |
| Muted | #888888 | Captions, inactive tabs |
| Soft surface | #121212 | Alternate sections |
| Card | #1a1a1a | Cards, inputs |
| Elevated | #242424 | Raised elements |
| Hairline | #2a2a2a / #3a3a3a | Borders |
| Success / error | #22c55e / #ef4444 | Status |
| Warning / blue | #f59e0b / #3b82f6 | Status, charts |

## Type
Inter throughout; JetBrains Mono for code.
- 72px / 700 / 1.05, tracking -2.5px: hero
- 56px and 40px / 700, tracking -2 and -1.5px
- 56px stat numerals / 700 / 1.0 in yellow
- 24px / 700, 18px and 16px / 600: titles
- 16px / 400 / 1.55: body; 14px body-small and buttons at 600
- 12px / 600 caps, tracking 1.5px: eyebrow labels
Headlines are bold and tightly tracked; only small labels are uppercase.

## Shape and space
- Radii: 4, 6, 8 (controls), 12 (cards and bands), pill for icon buttons.
- Spacing 4 through 48, with 96px section gaps.
- Depth comes from stepping surfaces #0a0a0a to #242424 and 1px hairlines; no atmospheric effects.

## Components
- Primary button: yellow, black text, 8px radius, 12x20 padding, 40px tall; disabled becomes dark olive #3a3a1f.
- Secondary button: #1a1a1a fill, white text, same size.
- Nav: 64px black bar with 14px medium links.
- Feature cards: 32px padding, 12px radius, either dark or solid yellow.
- Code window: dark card with 24px padding and monospace text.
- Pricing tiers: dark cards; the featured tier flips to yellow.
- Stat callout: oversized yellow figure beside a small label.
- Category tabs: 8x14 padding, active tab gets a card fill; inputs 40px tall with 10x14 padding.

## Motion and density
- Moderate density, driven by cards and stats; 96px section air.
- Motion is not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | Inter | 72/1.05 | 700 | -2.5px |
| Display L | Inter | 56/1.1 | 700 | -2px |
| Display M | Inter | 40/1.15 | 700 | -1.5px |
| Display S | Inter | 32/1.2 | 700 | -1px |
| Stat numeral | Inter | 56/1.0 | 700 | -1.5px |
| Title L | Inter | 24/1.3 | 700 | -0.3px |
| Title M / S | Inter | 18 and 16 /1.4 | 600 | 0 |
| Body | Inter | 16/1.55 and 14/1.55 | 400 | 0 |
| Caption | Inter | 13/1.4 | 500 | 0 |
| Eyebrow | Inter | 12/1.4 | 600 | 1.5px, caps |
| Button / nav | Inter | 14 | 600 / 500 | 0 |
| Code | JetBrains Mono | 14/1.55 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 12px 20px, 40px tall | 8px | #faff69 fill, #0a0a0a text | Active #e6eb52; disabled #3a3a1f with #888888 text |
| Secondary button | 12px 20px, 40px tall | 8px | #1a1a1a fill, white text | Same size as primary |
| Icon button | 36px square | 9999px | #1a1a1a | Round |
| Top nav | 64px tall | 0 | #0a0a0a, 14px medium links | Flat |
| Dark feature card | 32px | 12px | #1a1a1a | Title 18/600 |
| Yellow feature card | 32px | 12px | #faff69, ink text | One accent card per row |
| Code window | 24px | 12px | #1a1a1a, mono 14px | First-class visual |
| Pricing tier | 32px | 12px | #1a1a1a; featured #faff69 | 24px title |
| CTA band | 64px | 12px | #faff69, 40px headline | Solid band |
| Text input | 10px 14px, 40px tall | 8px | #1a1a1a | Focus unspecified; use hairline #3a3a3a |
| Category tab | 8px 14px | 8px | transparent, muted; active #1a1a1a | 14px medium |
| Badge | 4px 12px | 9999px | #1a1a1a, or yellow with caps eyebrow | 13px / 12px caps |
| Footer | 64px | 0 | #0a0a0a, #888888 text | 14px |

## Borrow and avoid
Borrow: spend the accent only on actions and numbers; treat code as a first-class visual; build hierarchy by stepping surface darkness.
Avoid: the ClickHouse name, logo and product screenshots; copying the yellow-and-black pairing wholesale.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-volt: #faff69;
  --color-volt-pressed: #e6eb52;
  --color-volt-disabled: #3a3a1f;
  --color-canvas: #0a0a0a;
  --color-surface: #121212;
  --color-card: #1a1a1a;
  --color-elevated: #242424;
  --color-ink: #ffffff;
  --color-body: #cccccc;
  --color-hairline: #2a2a2a;
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --space-4: 16px;
  --space-section: 96px;
  --font-sans: Inter, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
}
```
