# mydealz design brief

> A dense, friendly German deals feed: white cards on cool gray, fully round buttons, a green brand and a hot/cold vote on every offer.

## Identity
A community marketplace where thousands of offers must stay scannable. A stacked card feed does the work, each card carrying a green price, a mint saving badge and a temperature pill where members vote an offer hot or cold. The pairing of red and blue with a few warm accents gives an otherwise businesslike grid some play.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand green | #30a83c | Primary buttons, prices |
| Deep green | #197e25 | Text on discount badge |
| Mint | #defde4 | Discount badge fill |
| Hot | #ce1736 | Temperature value, up arrow |
| Cold | #034eb1 | Down arrow |
| Warm | #fb6001 | Rising deals |
| Premium | #7457dd | Highlighted content |
| Canvas | #f3f5f7 | Page |
| Surface | #ffffff | Cards, nav |
| Ink | #000000 | Titles |
| Body | #6b6d70 | Descriptions |
| Muted | #a7a9ac | Meta text |
| Hairline | #dfe1e4 | Borders |
| Warning | #9f5c0c on #faf9ca | Notices |

## Type
Averta CY in two weights, regular and bold, with monospace for codes.
- 48px display; 24px headings and price
- 20px heading; 18px lead
- 16px body; 14px UI and buttons
- 12px caption; 10px micro
- Tracking left at zero throughout

## Shape and space
- Radii: 2, 4, 8 for cards and tags; 540px for pill buttons; circle for avatars and icons.
- Spacing: 2, 4, 8, 12, 16, 24, 40; deal cards use 16px padding.
- Borders instead of shadows; the cool gray canvas separates cards.

## Components
- Primary button: green pill, white 14px label, 0x14 padding.
- Outline green and outline neutral pill variants; muted pill for secondary actions.
- Search field as a pill with hairline border.
- Deal card: 8px radius, bordered, 16px padding.
- Temperature control: bordered pill with blue down, red value, red up.
- Discount badge: mint, 4x8 padding, 4px radius.
- Nav bar: white with hairline bottom border.

## Motion and density
- High density, compact controls.
- Motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | Averta CY | 48/1.1 | 700 | 0 |
| Heading L / price | Averta CY | 24/1.2 | 700 | 0 |
| Heading | Averta CY | 20/1.25 | 700 | 0 |
| Lead | Averta CY | 18/1.4 | 500 | 0 |
| Body | Averta CY | 16/1.5 | 500 | 0 |
| UI / button | Averta CY | 14/1.3 | 700 | 0 |
| Caption | Averta CY | 12/1.3 | 500 | 0 |
| Micro | Averta CY | 10/1.2 | 700 | 0 |
| Code | monospace | 16/1.4 | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 0 14px | 540px | #30a83c fill, white 14px bold label | Pill |
| Outline green button | 0 14px | 540px | white, 1px #30a83c, green text | Secondary |
| Outline neutral button | 0 12px | 540px | white, 1px #dfe1e4, ink text | Tertiary |
| Muted button | 0 14px | 540px | white, 1px #dfe1e4, #6b6d70 text | Low emphasis |
| Tag button | 0 4px | 8px | white, ink text | 16px label |
| Search pill | not specified | 540px | white, 1px #dfe1e4 | 16px text |
| Text input | 9px 35px | 540px | white | Email variant: 9px 16px, 8px radius |
| Deal card | 16px | 8px | white, 1px #dfe1e4 | Sidebar card matches |
| Temperature control | not specified | 540px | white, 1px #dfe1e4 | Down #034eb1, value and up #ce1736 |
| Price lockup | none | none | #30a83c text | 24px bold |
| Discount badge | 4px 8px | 4px | #defde4 fill, #197e25 text | 14px bold |
| Warning badge | 4px 8px | 4px | #faf9ca fill, #9f5c0c text | 14px bold |
| Premium badge | none | 4px | white, #7457dd text | Highlighted content |
| Timestamp pill | not specified | 8px | #f3f5f7, #6b6d70 text | 12px |
| Nav bar | not specified | 0 | white, hairline bottom border | 14px bold |

## Borrow and avoid
Borrow: turn rating into a compact inline control; use semantic color triplets such as price, heat and saving; keep controls pill-shaped but small.
Avoid: the mydealz name, logo and temperature icon artwork; its exact card layout and German copy.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-brand: #30a83c;
  --color-brand-deep: #197e25;
  --color-mint: #defde4;
  --color-hot: #ce1736;
  --color-cold: #034eb1;
  --color-canvas: #f3f5f7;
  --color-surface: #ffffff;
  --color-ink: #000000;
  --color-body: #6b6d70;
  --color-hairline: #dfe1e4;
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-pill: 540px;
  --space-2: 8px;
  --space-4: 16px;
  --font-sans: "Averta CY", system-ui, sans-serif;
}
```
