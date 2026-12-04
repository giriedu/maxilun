# Zapier design brief

> A warm-cream page with coffee-brown ink, one saturated orange action colour, and 12px-radius buttons and cards.

## Identity
Mature and friendly rather than cool-tech. Warmth comes from the neutrals: a cream ground and brown ink, never pure white or black. A custom display face handles big headlines and Inter handles everything else, so the brand speaks loudly only at hero scale. Orange is the conversion signal.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Orange | #ff4f00 | Primary call to action |
| Cream label | #fffefb | Text on orange, canvas |
| Coffee ink | #201515 | Headings, secondary button, dark cards |
| Ink soft | #2f2a26 / #36342e | Dark variants |
| Body | #605d52 | Paragraphs |
| Mid body | #939084 | Tertiary text |
| Mute | #c5c0b1 | Borders and disabled |
| Canvas | #fffefb | Page |
| Soft cream | #f8f4f0 | Content cards |

## Type
Degular Display for hero headings, Inter for the rest.
- Display (Degular) 56, 48 at 500 with line-height equal to size; 32px with +1px tracking.
- Inter sub-displays: 48 at 500, 32 at 400, 24 at 600 (-0.6px), 20 at 700 (-0.5px).
- Body 20, 18, 16px at 400 with 1.5 line-height; strong versions at 600.
- Caption 14px; uppercase eyebrow 14px at 500 with +1px tracking.
- Buttons 18px at 600; small buttons 14.4px bold.

## Shape and space
- Radius: 6px inputs, 12px buttons and cards (a deliberate middle between pill and square), full rarely.
- Spacing: 2, 4, 8, 12, 16, 24, 32, 48, 64px.
- Cards separate by tone or a 1px ink border; no shadows noted.

## Components
- Primary button: orange, cream label, 12px radius, padding 12x24.
- Secondary: coffee fill; tertiary: cream with 1px ink outline.
- Content card: soft cream, 24px padding.
- Dark feature card: coffee fill, cream text.
- Pricing card: white with 1px ink border; featured tier inverts to coffee.
- Input: white, 1px ink border, 6px radius.
- Nav: cream bar, ink links at 16px.

## Motion and density
- Motion not specified.
- Moderate density with large heroes and card rows.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL / L | Degular Display | 56/56px and 48/48px | 500 | 0 |
| Display M | Degular Display | 32/36px | 500 | 1px |
| Sub display | Inter | 48/49.9px (500), 32/40px (400) | 500 / 400 | 0 |
| Sub heading | Inter | 24/30px | 600 | -0.6px |
| Small heading | Inter | 20/25px | 700 | -0.5px |
| Body L | Inter | 20/30px | 400 | -0.2px |
| Body | Inter | 18/27px and 16/24px | 400 (600 strong) | 0 |
| Caption | Inter | 14/21px | 400 | 0 |
| Eyebrow | Degular Display | 14/14px | 500 | 1px uppercase |
| Button | Inter | 18/27px (600) and 14.4/14.4px (700) | 600 / 700 | 0 / 0.144px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Nav bar | 12px 24px | 0 | #fffefb, #201515 text | 16px links |
| Primary button | 12px 24px | 12px | #ff4f00, #fffefb 18px label | 18px weight 600 |
| Dark button | 12px 24px | 12px | #201515, #fffefb | Same type |
| Outline button | 12px 24px | 12px | #fffefb, 1px #201515 | Same type |
| Text button | 8px 16px | 12px | none | 14.4px weight 700 |
| Text input | 12px 16px | 6px | #fffefb, 1px #201515 | 18px text |
| Content / cream card | 24px | 12px | #f8f4f0 | 18px body |
| Dark feature card | 24px | 12px | #201515, #fffefb text | Used in alternate bands |
| Pricing card | 24px | 12px | #fffefb, 1px #201515 | Featured: #201515 fill |
| Pill badge | 4px 12px | full | #f8f4f0 | 16px text |
| Hero band | 64px 24px | 0 | #fffefb or dark #201515 | 56px display |
| Content band | 64px 24px | 0 | #f8f4f0 or #fffefb | 48px display |
| Footer | 48px 24px | 0 | #201515, #f8f4f0 | 16px links |

## Borrow and avoid
Borrow: warm every neutral, including text; confine the loud typeface to hero lines; use a mid radius so controls feel neither toy-like nor severe.
Avoid: the Zapier name and logo, the Degular files, and the orange as brand identity.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-orange: #ff4f00;
  --color-ink: #201515;
  --color-body: #605d52;
  --color-muted: #c5c0b1;
  --color-canvas: #fffefb;
  --color-cream: #f8f4f0;
  --radius-input: 6px;
  --radius-card: 12px;
  --radius-pill: 9999px;
  --space-1: 8px;
  --space-2: 16px;
  --space-3: 24px;
  --space-section: 64px;
  --font-display: 'Degular Display', Inter, sans-serif;
  --font-sans: Inter, system-ui, sans-serif;
}
```
