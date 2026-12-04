# Shopify design brief

> A cinematic commerce site with two modes: near-black pages of full-bleed merchant photography and thin giant type, and cream-mint pages for pricing and sign-up.

## Identity
Pitches itself as the platform behind ambitious merchants, so marketing is dramatic: dark canvas, big photographs, ultra-light headlines, one black pill outlined in white. Transactional pages relax into a pale cream canvas with soft green pastels.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Primary / ink | #000000 | Pill buttons, text on light |
| Night canvas | #000000 | Hero pages (#0a0a0a raised) |
| Elevated dark | #1e2c31 | Dark panels and dark hairlines |
| White | #ffffff | Text on dark, light canvas |
| Cream | #fbfbf5 | Transactional canvas |
| Aloe | #c1fbd4 | Pastel green button and panel |
| Pistachio | #d4f9e0 | Softer green tint |
| Grey ramp | #d4d4d8 / #a1a1aa / #71717a / #52525b / #3f3f46 | Text and neutral steps |
| Light hairline | #e4e4e7 | Borders on light |
| Cool link greys | #9dabad / #9797a2 / #bdbdca | Footer and nav links on dark |
| Mint link | #99b3ad | Link tint |

## Type
NeueHaasGrotesk Display for headlines, Inter Variable for text, monospace for code.
- Display sizes 96px, 70px, 55px, 48px at a thin weight 330 with line-height about 1.0-1.16
- Headings 28px / 500, 24px / 400, 20px / 500, 18px / 500
- Body 18px / 550, 16px / 420 / 1.5; caption 14px / 500
- Micro 13px; eyebrow 12px / 400.
- Display type is deliberately light and large.

## Shape and space
- Radii: 4, 5, 8, 12, 20 and pill; inputs 8px, buttons pill.
- Spacing: 2, 4, 8, 12, 16, 24, 32, 64.
- Depth by canvas tone and photography, no shadows highlighted.

## Components
- Black pill with white outline on dark; outlined pill on light.
- Aloe-green pill for friendly secondary actions.
- Text input: white, 8px radius.
- Pricing card on white atop the cream canvas.
- Full-bleed photographic hero bands.

## Motion and density
- Motion is not specified.
- Cinematic and sparse on marketing; moderate on pricing and sign-up.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XXL | NeueHaasGrotesk Display | 96px / 1.0 | 330 | +2.4px |
| Display XL | NeueHaasGrotesk Display | 70px / 1.0 | 330 | 0 |
| Display L | NeueHaasGrotesk Display | 55px / 1.16 | 330 | 0 |
| Display M | NeueHaasGrotesk Display | 48px / 1.14 | 330 | 0 |
| Heading XL | NeueHaasGrotesk Display | 28px / 1.28 | 500 | +0.42px |
| Heading L | NeueHaasGrotesk Display | 24px / 1.14 | 400 | +0.36px |
| Heading M, S | NeueHaasGrotesk Display | 20px / 1.4, 18px / 1.25 | 500 | +0.3px, +0.72px |
| Large body | Inter Variable | 18px / 1.56 | 550 | 0 |
| Body | Inter Variable | 16px / 1.5 | 420 (550 strong) | 0 |
| Caption | Inter Variable | 14px / 1.49 | 500 | +0.28px |
| Micro | Inter Variable | 13px / 1.5 | 500 | -0.13px |
| Eyebrow | Inter Variable | 12px / 1.2 | 400 | +0.72px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary pill | 12px 24px | full | #000000, white 16px/420 label | Pressed uses a lighter grey step |
| Outline pill on dark | 12px 26px | full | black with white outline | Hero buttons |
| Outline pill on light | 12px 24px | full | white with ink outline | |
| Aloe pill | 12px 24px | full | #c1fbd4, ink label | Friendly secondary |
| Text input | 10px 12px | 8px | white, ink text | 16px text |
| Pricing card | 32px padding | 12px | white on cream; featured fill #c1fbd4 | Flat |
| Cinematic card | 32px padding | 12px | #1e2c31, white 18px text | Dark elevated shadow: 0 0 0 1px at 8% white plus 0 1px 3px and 0 5px 10px black |
| Pistachio band | 32px padding | 12px | #d4f9e0 | |
| Photo frame | 0 padding | 20px | black, media inside | Full-bleed on hero |
| Pill tag | 4px 12px | full | aloe or grey tint, 12px label | +0.72px tracking |
| Nav bar | 16px 24px | 4px | white or black | Links 16px |
| Footer | 64px 24px | 4px | black or white | 14px/500 caption |

## Borrow and avoid
Borrow:
- Use very light display weights at giant sizes for premium drama.
- Run dark storytelling pages and cream utility pages under one button shape.
- Limit pastel colour to a green family.

Avoid:
- Shopify's bag logo, name and licensed Neue Haas files.
- Using their merchant photography.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-ink: #000000;
  --color-night-raised: #0a0a0a;
  --color-night-panel: #1e2c31;
  --color-cream: #fbfbf5;
  --color-aloe: #c1fbd4;
  --color-pistachio: #d4f9e0;
  --color-grey-300: #d4d4d8;
  --color-grey-500: #71717a;
  --color-hairline: #e4e4e7;
  --radius-field: 8px;
  --radius-card: 12px;
  --radius-photo: 20px;
  --radius-pill: 9999px;
  --space-4: 16px;
  --space-8: 32px;
  --space-huge: 64px;
  --font-display: "NeueHaasGrotesk Display", Helvetica, Arial, sans-serif;
  --font-text: "Inter Variable", Inter, Helvetica, sans-serif;
}
```
