# SpaceX design brief

> Pure black pages with full-bleed launch footage, uppercase condensed headlines with tight leading, and a single ghost-outline pill per section.

## Identity
Closer to a film title sequence than a web page. Each band is one photo or video plus one all-caps headline and one outlined button. There are no cards, no accent colour and no decorative shapes. The photography carries all depth and is graded so text lands cleanly without a scrim.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Night | #000000 | Marketing canvas |
| Night soft | #0a0a0a | Panels that need a lifted black |
| White | #ffffff | Display text, ghost button outline, shop canvas |
| Cool white | #f0f0fa | Filled button on light, secondary text on dark |
| Mute ink | #5a5a5f | Secondary text on light |
| Dark hairline | #3a3a3f | 1px rule on black |
| Light hairline | #e0e0e8 | Rule on white |
| Default link | #0000ee | Fallback link colour |

## Type
D-DIN family only (Arial Narrow and Arial as fallbacks).
- Display, bold uppercase: 80px at 0.95 line-height with +1.6px tracking; 60px (1.2, +1.2px); 48px (1.25, +0.96px).
- Body 16px at 1.5 to 1.7 with +0.32px tracking.
- Button caps 13px bold, +1.17px; micro caps 12px, +0.96px.
- Caption 13px.

## Shape and space
- Radius: 4px inputs and photo bands, 8px shop cards, 16px, 32px pill buttons.
- Spacing: 4, 8, 12, 16, 18, 24, 32, 48px.
- No shadows; text sits directly on imagery.

## Components
- Ghost pill: transparent, 1px white outline (or black on light), caps label, padding 18x24, 32px radius.
- Cool-white filled pill for light surfaces.
- Overlay nav: transparent bar over photography, white caps links, padding 24x32.
- Photo band: edge-to-edge image or video, no radius.
- Shop product card: white, 8px radius, 16px padding.
- Text input: white, 4px radius, padding 12x16.

## Motion and density
- Autoplaying video heroes; other motion not specified.
- Extremely sparse: one headline and one action per band.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XXL | D-DIN-Bold (Arial Narrow fallback) | 80/0.95 | 700 | 1.6px |
| Display XL | D-DIN-Bold | 60/1.2 | 700 | 1.2px |
| Display L | D-DIN-Bold | 48/1.25 | 700 | 0.96px |
| Body L | D-DIN | 16/1.7 | 400 | 0.32px |
| Body | D-DIN | 16/1.5 | 400 | 0.32px |
| Button | D-DIN | 13.008/0.94 | 700 | 1.17px, uppercase |
| Micro caps | D-DIN | 12/2.0 | 400 | 0.96px, uppercase |
| Caption | D-DIN | 13.008/1.5 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Ghost button on dark | 18px 24px | 32px | black, white 1px outline and label | 13px bold caps |
| Ghost button on light | 18px 24px | 32px | white, ink outline and label | Same type |
| Filled cool button | 18px 24px | 32px | #f0f0fa, ink | Quiet alternative |
| Text input | 12px 16px | 4px | white, ink text | 16px body |
| Overlay nav | 24px 32px | 4px | transparent over photo, white | Caps 13px |
| Photo band card | 0 | 4px | black, white text | Full-bleed image |
| Shop product card | 16px | 8px | white, ink | 16px body |
| Text link | 0 | 4px | white on dark, ink on light | Underlined; fallback #0000ee |
| Footer | 32px 24px | 4px | #000, white | 13px caption |
| Divider | 1px | 0 | #3a3a3f on dark, #e0e0e8 on light | Replaces any shadow |

## Borrow and avoid
Borrow: let a single image or video be the whole section; set caps with positive tracking and very tight leading; offer one quiet outline action per band.
Avoid: SpaceX name and logo, mission photography, and the D-DIN files.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-night: #000000;
  --color-night-soft: #0a0a0a;
  --color-day: #ffffff;
  --color-cool: #f0f0fa;
  --color-rule-dark: #3a3a3f;
  --color-rule-light: #e0e0e8;
  --color-ink-muted: #5a5a5f;
  --radius-field: 4px;
  --radius-card: 8px;
  --radius-pill: 32px;
  --space-1: 8px;
  --space-2: 16px;
  --space-3: 24px;
  --font-display: 'D-DIN-Bold', 'Arial Narrow', Arial, sans-serif;
  --font-body: 'D-DIN', Arial, sans-serif;
}
```
