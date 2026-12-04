# Oura design brief

> A cream-and-earth wellness page: light editorial serif headlines, a calm grotesque for text, and one decisive blue button.

## Identity
Health-tech presented like a lifestyle publication. Warm paper ground, tones borrowed from mustard, clay and olive, big photography, and thin serif display type give a calm, human mood. Strong contrast comes only from alternating cream, black and silver sections and from the single blue call to action.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Action blue | #2a72de | Primary buttons |
| Canvas | #f7f1e8 | Cream page |
| Ink | #1c1b1a | Text |
| Stone | #4a4741 | Secondary button, nav |
| Clay / espresso | #6b443d / #39221e | Earth accents |
| Gold family | #af751b, #bc924c, #ddaa61, #ddbe78 | Highlights |
| Forest / olive | #224228 / #5c6f5d | Green accents |
| Sage | #849671, #ced4b8 | Soft green tints |
| Black band | #000000 / #19191c | Dark sections |
| Silver | #cccac7, #ececec | Cool sections, fills |
| Ash / mute | #838280 / #a8a5a0 | Meta text |
| Hairline | #e1dcd3 | Rules |
| Error | #e33a22 | Form errors |

## Type
Editorial New (serif) for display, AkkuratLL for everything else.
- 110px, 80px, 68px, 40px / weight 300: serif headlines
- 24px serif lead at weight 100
- 40px and 32px AkkuratLL at 400: sans headings
- 20px, 18px, 16px body; 14px UI; 13px caption
- 16px buttons at 600; 12px bold eyebrows with 1px tracking
Serif for emotion, sans for information; tracking stays at zero.

## Shape and space
- Radii: 4, 8, 12 (inputs), 24 (cards), 40, full for buttons.
- Spacing 4, 8, 12, 16, 24, 32 and larger section bands.
- Mostly flat; separation by background shifts and hairlines. Level-1 and level-2 soft shadows only for cards floating over photos or black bands; modals use a strong diffuse shadow.

## Components
- Primary button: blue pill, white 16px/600 label.
- Secondary: stone pill; on dark it flips to a cream pill; outline variants on black.
- Circular bordered icon button.
- Nav and thin announcement bar on cream, with uppercase eyebrow text.
- Hero with enormous serif headline and photography.
- Feature cards at 24px radius; news cards on the black band.
- Inputs: 12px radius, red border on error.

## Motion and density
- Low density, photography-led.
- Motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | Editorial New | 110/1.05 | 300 | 0 |
| Display 2 | Editorial New | 80/1.1 | 300 | 0 |
| Heading 1 | Editorial New | 68/1.1 | 300 | 0 |
| Heading 2 | Editorial New | 40/1.15 | 300 | 0 |
| Lead | Editorial New | 24/1.25 | 100 | 0 |
| Sans heading | AkkuratLL | 40/1.25 and 32/1.25 | 400 | 0 |
| Body | AkkuratLL | 20/1.5, 18/1.5, 16/1.5 | 400 | 0 |
| UI / caption | AkkuratLL | 14/1.4 and 13/1.4 | 400 | 0 |
| Button | AkkuratLL | 16/1.0 | 600 | 0 |
| Eyebrow | AkkuratLL | 12/1.2 | 700, caps | 1px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 16px label, height not specified | 9999px | #2a72de fill, white text | Pill |
| Secondary button | not specified | 9999px | #4a4741 fill, white text | On dark flips to #f7f1e8 fill, stone text |
| Outline button | not specified | 9999px | transparent; 1px white on black, 1px #4a4741 on cream | Stone outline variant |
| Icon button | not specified | 9999px | white, 1px #e1dcd3, stone glyph | Circular |
| Nav bar | not specified | 0 | #f7f1e8, stone 14px links | Flat |
| Announcement bar | not specified | 0 | #f7f1e8, 12px bold caps eyebrow | Thin strip |
| Hero | not specified | 0 | #f7f1e8, 110px serif | Photography beside |
| Text input | not specified | 12px | #4a4741 fill, white text | Focus or error: 1px #e33a22 border on white |
| Feature card | 24px | 24px | white, 1px #e1dcd3 | 16px body |
| Product card | not specified | 40px | #ececec | Large rounding |
| News card | 24px | 24px | #f7f1e8 on cream; on black band | 16px body |
| Stat badge | not specified | 9999px | #f7f1e8, stone 32px text | Metric chip |
| Pill tab | not specified | 9999px | #f7f1e8, 1px #cccac7, stone 14px | Filter |
| Footer | not specified | 0 | #19191c, white 16px text | Dark |

## Borrow and avoid
Borrow: pair a thin serif with a plain sans; shift section background worlds rather than adding borders; keep a single saturated CTA hue against earthy neutrals.
Avoid: the Oura name, ring imagery and Editorial New; its earth palette as a copy.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-action: #2a72de;
  --color-canvas: #f7f1e8;
  --color-ink: #1c1b1a;
  --color-stone: #4a4741;
  --color-gold: #af751b;
  --color-forest: #224228;
  --color-sage: #849671;
  --color-band: #000000;
  --color-hairline: #e1dcd3;
  --color-error: #e33a22;
  --radius-md: 12px;
  --radius-lg: 24px;
  --radius-xl: 40px;
  --radius-pill: 9999px;
  --space-lg: 24px;
  --font-display: "Editorial New", Georgia, serif;
  --font-sans: AkkuratLL, system-ui, sans-serif;
}
```
