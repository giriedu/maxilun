# NerdWallet design brief

> A personal-finance comparison site built from one deep green and a ladder of mints: green hero bands, then near-white pages of dense tables with near-square corners.

## Identity
Helps people compare cards, loans and accounts, so clarity beats flair. Editorial pages open on a green gradient band, then drop to a white canvas where tables carry the information. Separation comes from hairlines and pale mint washes; shadows are almost nonexistent.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand green | #008254 | Buttons, hero band, wordmark |
| Green deep | #006642 | Pressed state |
| Forest | #00482f | Darkest green |
| Lime hero | #9ae600 | Hero accent (#e8fdac, #ddfa88 panels) |
| Mint 50 / 100 / 200 | #effcf8 / #e3faf2 / #b7ecda | Washes and highlights |
| Canvas | #ffffff | Page (#f7f7f7 soft) |
| Ink | #000000 | Headings |
| Body | #3d4045 | Paragraph text |
| Muted | #64666a | Secondary text (#b1b3b5 faint) |
| Hairline | #ebebec | Dividers (#d8d9da stronger) |
| Link | #005fb9 | Text links; #4b99e6 info |
| Error | #de2828 | Validation |

## Type
GothamDisplay for headings, Gotham for text.
- Display 52px / 700 / 1.15; 40px / 700 / 1.2; heading 36px, 28px, 20px bold
- Stat value 24px / 700
- Body 18px, 16px, 14px at weight 300 with line-height 1.5
- UI label 14px / 700; caption 12px / 500; eyebrow 12px / 700; micro 11px.
- Light body weight against bold headings is the signature contrast.

## Shape and space
- Radii: 0, 1, 2, 4, 6, 8, 10, 12, 16, tooltip 20; buttons only 2px, outline buttons 8px.
- Spacing: 4, 8, 12, 16, 20, 24, 32; section gap 40.
- Hairlines and mint washes instead of shadows.

## Components
- Nav bar: white with bold 14px labels, green wordmark.
- Primary button: green, white text, 2px radius.
- Secondary button: soft grey fill with green text; outline button with 8px radius.
- Text input: square corners, ink text.
- Hero band: full green with breadcrumbs in white.
- Comparison tables and star-rated product cards on white.

## Motion and density
- Motion is not specified.
- High density in tables, generous space only in hero bands.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | Gotham | 52px / 1.15 | 700 | 0 |
| Display L | GothamDisplay | 40px / 1.2 | 700 | 0 |
| Heading 1 | GothamDisplay | 36px / 1.2 | 700 | 0 |
| Heading 2 | Gotham | 28px / 1.25 | 700 | 0 |
| Heading 3 | GothamDisplay | 20px / 1.3 | 700 | 0 |
| Stat value | Gotham | 24px / 1.2 | 700 | 0 |
| Body | Gotham | 18px, 16px or 14px / 1.5 | 300 | 0 |
| UI label | Gotham | 14px / 1.2 | 700 | 0 |
| Small UI | Gotham | 13px / 1.3 | 500 | 0 |
| Caption | Gotham | 12px / 1.4 | 500 | 0 |
| Eyebrow | Gotham | 12px / 1.2 | 700 | 0 |
| Micro | Gotham | 11px / 1.4 | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 16px padding | 2px | #008254, white 14px/700 label | Pressed #006642; carries the one soft shadow tier |
| Secondary button | 16px padding | 2px | soft grey, green label | Quiet action |
| Outline button | 8px 16px | 8px | transparent, strong hairline border, green label | Compare actions |
| Text input | not measured | 0 | white, ink text | Square corners, 16px/300 text |
| Nav bar | not measured | none | white, 14px/700 labels | Green wordmark at 20px/500 |
| Hero band | wide | none | #008254, white text | Breadcrumbs in white 12px/500 |
| Product card | not measured | 8px | white, 1px strong hairline | Star rating, 16px text |
| Rate card | not measured | 12px | white | Dense figures |
| Category tile | not measured | 12px | white | 14px/300 label |
| Mint section panel | not measured | 16px | #effcf8 | Media frame uses #e3faf2 |
| Expert tip panel | not measured | 8px | lime panel #e8fdac, ink text | Callout |
| Dark stat block | not measured | 8px | #00482f or deep green, white 24px/700 figure | Hero stats |
| Compare badge | not measured | 10px | lime panel, green 12px/700 label | Eyebrow style |
| Icon circle | not measured | full | green fill active; mint wash inactive | Carousel controls |
| Footer | not measured | none | soft grey #f7f7f7 | 14px/300 text |

## Borrow and avoid
Borrow:
- Build a whole palette from tints of one hue for coherence.
- Pair light-weight body text with bold headings for a clear scan path.
- Use near-square corners and hairlines to feel trustworthy and data-forward.

Avoid:
- NerdWallet's green identity, logo and Gotham licensing.
- Copying their table or card layouts.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-brand: #008254;
  --color-brand-pressed: #006642;
  --color-forest: #00482f;
  --color-lime: #9ae600;
  --color-mint-wash: #effcf8;
  --color-mint: #e3faf2;
  --color-canvas: #ffffff;
  --color-ink: #000000;
  --color-body: #3d4045;
  --color-muted: #64666a;
  --color-hairline: #ebebec;
  --color-link: #005fb9;
  --radius-button: 2px;
  --radius-card: 8px;
  --radius-panel: 16px;
  --space-4: 16px;
  --space-section: 40px;
  --font-display: "GothamDisplay", system-ui, sans-serif;
  --font-text: "Gotham", system-ui, sans-serif;
}
```
