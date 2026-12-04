# Vodafone design brief

> A telecom brand site that alternates photographic hero bands under enormous uppercase heavy-weight headlines with clean white content sections and a scarlet button.

## Identity
Mass-market telecom aiming for confident, global presence. Photography-led bands carry gigantic 800-weight headlines; between them sit plain white and pale-grey sections with restrained copy. Red appears only on actions and the brand mark, against a charcoal nav.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand red | #e60000 | Primary button, outline buttons |
| Ink | #25282b | Nav bar, headings, dark outlines |
| Body grey | #7e7e7e | Secondary copy |
| Muted | #bebebe | Disabled, hairlines |
| Canvas | #ffffff | Content bands |
| Soft canvas | #f2f2f2 | Alternate sections |
| On dark | #ffffff | Text over nav and photos |

## Type
Vodafone (Rg for text) with Helvetica Neue and Arial fallbacks.
- Hero 144px / 800 / 114px leading; 126px / 800; 90px / 800
- 48px and 40px at weight 300; 32px and 24px at 700
- Uppercase eyebrow 16px / 800
- Body 22px, 18px, 16px at 400; button 18px / 400
- Caption 14px; uppercase caption 12px / 600.
- Pairs ultra-heavy display with light 300 mid-size headings.

## Shape and space
- Radii: 0, 1, 6 for cards, 32 and 60 pills, full circle.
- Spacing: 2, 4, 8, 12, 16, 20, 24, 32.
- Flat, border-led; no notable shadows.

## Components
- Charcoal nav bar with white 16px links, 24px 32px padding.
- Red primary button with white label.
- Outline buttons in red or ink on white.
- Circular icon button, white with border.
- Text inputs on white with ink borders.
- Hero photography with overlaid uppercase headline.

## Motion and density
- Motion is not specified.
- Low density; one headline and one button per band.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | Vodafone | 144px / 114px | 800 | -1px |
| Display XXL | Vodafone | 126px / 113px | 800 | -1px |
| Display XL | Vodafone | 90px / 84px | 800 | 0 |
| Light display | Vodafone | 48px / 52px and 40px / 44px | 300 | 0 |
| Bold headline | Vodafone | 32px / 40px and 24px / 24px | 700 | 0 |
| Eyebrow | Vodafone | 16px / 24px | 800 | uppercase |
| Large body | Vodafone | 22px / 24px | 400 | 0 |
| Body | Vodafone | 18px / 28px (16px / 20px small) | 400 | 0 |
| Button | Vodafone | 18px / 28px | 400 | 0 |
| Caption | Vodafone | 14px / 16px | 400 (700 strong) | 0 |
| Caps caption | Vodafone | 12px / 16px | 600 | +0.57px, uppercase |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 12px 24px | 60px | #e60000, white label, 1px red border | 18px/400 |
| Red outline button | 12px 24px | 60px | white, 1px red border and text | |
| Ink outline button | 12px 24px | 60px | white, 1px #25282b border and text | |
| Icon button | circle | full | white with border | Ink glyph |
| Text input | 12px 16px | 6px | white, 1px ink border | 16px text |
| Chip | 4px 12px | 32px | #f2f2f2, 14px/700 | |
| Content card | 16px padding | 6px | white | 18px body |
| Nav bar | 16px 32px | none | #25282b, white 16px links | |
| Dark hero band | 32px 32px | none | #25282b, white 144px headline | Photo behind with uppercase text |
| Red hero band | 32px 32px | none | #e60000, 90px headline | Campaign moments |
| Light content band | 32px 32px | none | white, 40px/300 headline | Alternates with photo bands |
| Footer | 32px 32px | none | #25282b, white text | 16px links |

## Borrow and avoid
Borrow:
- Use extreme weight contrast (800 vs 300) to create hierarchy.
- Confine the brand colour to buttons and the logo.
- Alternate photography bands with plain white sections.

Avoid:
- Vodafone's red speech-mark logo, name and proprietary typeface.
- Their campaign photography and exact hero layouts.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #e60000;
  --color-ink: #25282b;
  --color-body: #7e7e7e;
  --color-muted: #bebebe;
  --color-canvas: #ffffff;
  --color-canvas-soft: #f2f2f2;
  --radius-field: 6px;
  --radius-card: 6px;
  --radius-chip: 32px;
  --radius-button: 60px;
  --space-1: 4px;
  --space-3: 12px;
  --space-4: 16px;
  --space-6: 24px;
  --space-8: 32px;
  --font-sans: "Vodafone", "Vodafone Rg", "Helvetica Neue", Arial, sans-serif;
}
```
