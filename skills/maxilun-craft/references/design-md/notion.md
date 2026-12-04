# Notion design brief

> A navy hero, a purple capsule button and pastel tinted cards echoing database tags: a colorful, illustrated workspace brand.

## Identity
The site presents the product as a friendly everything-workspace. A deep navy band with sticky-note dots and wire illustrations opens the page, a workspace mockup floats beneath it with a deep shadow, and later bands are tiled with soft-colored cards that borrow the palette of database properties.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Purple | #5645d4 | Primary button |
| Purple pressed / deep | #4534b3 / #3a2a99 | Active states |
| Navy | #0a1530 | Hero band |
| Navy deep / mid | #070f24 / #1a2a52 | Layers within hero |
| Link blue | #0075de | Text links |
| Ink | #1a1a1a | Text and dark button (#000000 deeper) |
| Charcoal | #37352f | Card text on tints |
| Canvas | #ffffff | Page |
| Surface | #f6f5f4 | Soft sections |
| Hairline | #e5e3df | Borders |
| Accents | #dd5b00, #ff64c8, #7b3ff2, #2a9d99, #1aae39, #f5d75e | Illustrations, tags |
| Card tints | #ffe8d4, #fde0ec, #d9f3e1, #e6e0f5, #dcecfa, #fef7d6, #f8f5e8 | Feature cards |

## Type
Notion Sans (Inter-based), mostly weight 600 for headlines.
- 80px, tracking -2px: hero
- 56px / -1px; 48px and 36px / -0.5px
- 28px, 22px, 18px headings
- 16px and 14px body with medium variants
- 13px and 12px captions; 11px uppercase labels with 1px tracking
- 14px buttons

## Shape and space
- Radii: 4, 6, 8 (buttons), 12 (cards), 16, 20, 24, full.
- Spacing 4 to 40; section gaps of 48, 64, 96 and 120px for the hero.
- Cards are bordered or tinted, flat; the hero mockup alone gets a 0 24px 48px shadow.

## Components
- Primary button: purple, white text, 8px radius, 10x18 padding.
- Dark and outline buttons; light variants for the navy band.
- Ghost button 8x12; blue text link.
- Base and feature cards: 12px radius, 32 or 40px padding, 1px hairline.
- Tinted feature cards in peach, rose, mint, lavender, sky, yellow, cream.
- Workspace mockup embedded in the hero.

## Motion and density
- Generous spacing, illustration-led.
- Motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | Notion Sans | 80/1.05 | 600 | -2px |
| Display L | Notion Sans | 56/1.1 | 600 | -1px |
| Heading 1 | Notion Sans | 48/1.15 | 600 | -0.5px |
| Heading 2 | Notion Sans | 36/1.2 | 600 | -0.5px |
| Heading 3 / 4 | Notion Sans | 28/1.25 and 22/1.3 | 600 | 0 |
| Heading 5 | Notion Sans | 18/1.4 | 600 | 0 |
| Subtitle | Notion Sans | 18/1.5 | 400 | 0 |
| Body | Notion Sans | 16/1.55 and 14/1.5 | 400 (500 medium) | 0 |
| Caption | Notion Sans | 13/1.4 and 12/1.4 | 400 (600 bold) / 500 | 0 |
| Label / button | Notion Sans | 11/1.4 caps; button 14/1.3 | 600; 500 | 1px on labels |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 10px 18px | 8px | #5645d4 fill, white text | Pressed #4534b3 |
| Dark button | 10px 18px | 8px | #000000 fill, white text | On light bands |
| Secondary button | 10px 18px | 8px | transparent, 1px hairline, ink text | Light variants on navy |
| Ghost button | 8px 12px | 6px | transparent | Tertiary |
| Text link | none | none | #0075de, 14px medium | Inline |
| Base card | 32px | 12px | white, 1px #e5e3df | No shadow |
| Feature card | 40px | 12px | white, 1px hairline; or tint peach #ffe8d4, rose #fde0ec, mint #d9f3e1, lavender #e6e0f5, sky #dcecfa, yellow #fef7d6, cream #f8f5e8 | Tint cards use #37352f text |
| Pricing card | 40px | 12px | white, 1px hairline | Featured: #f6f5f4 with 2px #5645d4 border |
| Text input | 12px 16px, 44px tall | 8px | white, 1px hairline | Focus: 2px purple border |
| Pill tab | 8px 16px | 9999px | transparent, 1px hairline; active #1a1a1a with white | 14px medium |
| Tag badge | 2px 8px | 6px | lavender, peach or mint tint | 13px semibold |
| Pill badge | 4px 10px | 9999px | purple #5645d4, pink or orange | White 13px semibold |
| Hero band | 120px padding | 0 | navy #0a1530 | Contains workspace mockup |
| Workspace mockup | 0 padding | 12px | white, 1px hairline, 0 24px 48px -8px at 20% black | Only shadow |

## Borrow and avoid
Borrow: tint cards with the same colors the product uses for data; a single saturated action color; one dramatic shadow reserved for the hero object.
Avoid: the Notion name, mark and sticky-note illustrations; its homepage headline.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-action: #5645d4;
  --color-action-pressed: #4534b3;
  --color-navy: #0a1530;
  --color-link: #0075de;
  --color-ink: #1a1a1a;
  --color-charcoal: #37352f;
  --color-canvas: #ffffff;
  --color-surface: #f6f5f4;
  --color-hairline: #e5e3df;
  --color-tint-peach: #ffe8d4;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-pill: 9999px;
  --space-xxl: 32px;
  --space-hero: 120px;
  --shadow-hero: 0 24px 48px -8px rgba(15, 15, 15, 0.2);
  --font-sans: "Notion Sans", Inter, system-ui, sans-serif;
}
```
