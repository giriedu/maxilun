# Renault design brief

> A high-contrast automotive site in white and black with one sunlight yellow, square corners, and a single bold typeface set in tightly stacked lines.

## Identity
White pages are for browsing and configuring; black pages are for storytelling and the close. Yellow is rare and consequential: main calls to action, "new" badges and the odd tile. Geometry is flat and slightly industrial, with elevation made by switching colour blocks rather than shadows. Vehicle photography fills tiles edge to edge.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Yellow | #ffed00 | Primary button, new badge, yellow tile |
| Yellow deep | #e6d200 | Hover and pressed |
| Ink | #000000 | Headings, labels on yellow |
| Body | #222222 | Paragraphs |
| Charcoal | #333333 | Secondary text |
| Mute | #666666 | Captions |
| Stone | #c4c4c4 | Disabled and fine rules |
| Canvas | #ffffff | Browsing pages |
| Soft grey | #f7f7f7 | Alternate bands |
| Black / deep black | #000000 / #111111 | Storytelling bands, footer |
| Hairline | #f2f2f2 | Light dividers |
| Link | #0000ee | Default link |
| State | #be6464 / #f0ad4e / #8dc572 / #337ab7 | Error, warning, success, info |

## Type
NouvelR only.
- Display weight 700 with 0.95 line-height: 56, 40, 32px; headings 24, 20, 18px.
- Subtitle 19.2px at 600; body 18, 16 and 14px at 400.
- Buttons 16px bold, 14.4px bold (+0.144px), 13px at 600.
- Caption 12px; overline 10px bold.

## Shape and space
- Radius: 2px on buttons, 0 on tiles and vehicle cards, 46px pill only for small sub-nav chips.
- Spacing: 4, 8, 12, 16, 20, 24, 32, 40px; 80px between sections.
- No shadows; borders are rare, bottom-rule inputs.

## Components
- Primary button: yellow, black bold label, padding 14x24, 2px radius.
- Dark and outlined button variants for black and white grounds.
- Pill chip, 36px tall, with 1px black outline.
- 40x40 square icon button.
- Promo tiles in white, black or yellow with 32px padding.
- Vehicle card: image on top, copy below, no border.
- Hero banner: black, headline left in the largest display size.
- Input: 48px tall with only a bottom border.

## Motion and density
- Motion not specified.
- Rhythm runs white, black, yellow accent, black; the footer always closes in black.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | NouvelR | 56/0.95 | 700 | 0 |
| Display L / M | NouvelR | 40/0.95 and 32/0.95 | 700 | 0 |
| Heading L / M | NouvelR | 24/0.95 and 20/0.95 | 700 | 0 |
| Heading S | NouvelR | 18/1.0 | 700 | 0 |
| Subtitle | NouvelR | 19.2/1.3 | 600 | 0 |
| Body | NouvelR | 18/1.5, 16/1.4, 14/1.57 | 400 | 0 |
| Button | NouvelR | 16/1, 14.4/1 | 700 | 0 / 0.144px |
| Small button | NouvelR | 13/1.2 | 600 | 0.13px |
| Caption / overline | NouvelR | 12/1.4 and 10/1.45 | 400 / 700 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Nav bar | 60px tall | 0 | white, ink text | 14.4px bold links |
| Primary button | 48px, 14px 24px | 2px | #ffed00, black label | Pressed #e6d200 |
| Dark button | 14px 24px | 2px | #000, white | Outline: 13px 23px with 1px border |
| Pill button | 36px, 8px 16px | 46px | white, ink 13px | Sub-nav pill matches |
| Square icon button | 40px | 2px | white | Ink icon |
| Text input | 48px, 12px 16px | 0 | white, 1px border | 16px body |
| Promo tile | 32px | 0 | white, black, or #ffed00 | 24px bold heading |
| Vehicle card | 0 | 0 | white | Image fills; text below |
| Configurator row | 24px 0 | 0 | white | 1px #f2f2f2 rule |
| Swatch | 56px circle | full | #f7f7f7 | Yellow accent dot for selection |
| New badge | 6px 14px | full | #ffed00, black | 14.4px bold |
| Hero banner | 0 padding | 0 | #000, white text | Photography full bleed |
| Footer | 64px 24px | 0 | #000, white | 14px links; divider rgba(255,255,255,0.16) |

## Borrow and avoid
Borrow: separate browse and story modes by full-width colour switches; use tight stacked headlines in one bold face; spend the accent colour sparingly.
Avoid: the diamond logo, the NouvelR font, and vehicle photography.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-yellow: #ffed00;
  --color-yellow-pressed: #e6d200;
  --color-ink: #000000;
  --color-body: #222222;
  --color-muted: #666666;
  --color-canvas: #ffffff;
  --color-soft: #f7f7f7;
  --color-rule: #f2f2f2;
  --color-footer: #000000;
  --radius-control: 2px;
  --radius-pill: 46px;
  --space-1: 8px;
  --space-2: 16px;
  --space-3: 24px;
  --space-section: 80px;
  --font-sans: NouvelR, sans-serif;
}
```
