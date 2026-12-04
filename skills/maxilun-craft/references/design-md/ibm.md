# IBM design brief

> A square-cornered enterprise page on white and grey where light-weight display type, thin rules and one blue do all the work.

## Identity
Built on the open Carbon system for large organisations that want rigour without stiffness. There are no pills, soft shadows or gradients. Cards are outlined tiles, sections shift between white and light grey, and the biggest headlines are set thin (weight 300), which makes huge type feel calm. Blue is the only chromatic voice.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Blue | #0f62fe | Primary button, links, call-to-action banner |
| Blue hover | #0050e6 | Hover |
| Blue pressed | #0043ce | Pressed |
| Ink | #161616 | Text, secondary button fill |
| Muted ink | #525252 | Secondary text |
| Subtle ink | #8c8c8c | Tertiary text |
| Canvas | #ffffff | Page |
| Light surface | #f4f4f4 | Alternate bands, elevated cards |
| Rule | #e0e0e0 | Card and input borders |
| Dark inverse | #161616 | Footer |
| Dark card | #262626 | Elements on dark |
| Success / warning / error | #24a148 / #f1c21b / #da1e28 | State |

## Type
IBM Plex Sans only.
- Display, weight 300: 76/1.17 (-0.5px), 60/1.17 (-0.4px), 42/1.2.
- Headline 32 and card title 24 at 400; subhead 20.
- Body 16/1.5 and small 14/1.29, both with +0.16px tracking; emphasis weight 600.
- Caption 12px with +0.32px.
- Buttons 14px at 400.

## Shape and space
- Radius 0 on almost everything; 2 to 8px exist but are rarely used.
- Spacing: 4, 8, 12, 16, 24, 32, 48px; 96px between sections.
- Depth by 1px hairlines and a switch to grey surface, never shadow.
- Card padding 24 to 48px depending on role.

## Components
- Buttons: square, padding 12x16; primary blue, secondary black, tertiary outlined in blue, ghost blue text, danger red.
- Feature card: white, 1px grey border, 24px padding; elevated variant on #f4f4f4.
- Hero card with 48px padding and thin display heading.
- Call-to-action banner: full blue block, white headline.
- Customer logo tile: bordered, muted caption.
- Inputs sit square, with a bottom-rule style.

## Motion and density
- Motion not specified.
- Page order: utility bar, nav, thin-type hero, card grid, logo row, feature rows, dark footer.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | IBM Plex Sans | 76/1.17 | 300 | -0.5px |
| Display L | IBM Plex Sans | 60/1.17 | 300 | -0.4px |
| Display M | IBM Plex Sans | 42/1.2 | 300 | 0 |
| Headline | IBM Plex Sans | 32/1.25 | 400 | 0 |
| Card title | IBM Plex Sans | 24/1.33 | 400 | 0 |
| Subhead | IBM Plex Sans | 20/1.4 | 400 | 0 |
| Body L / body | IBM Plex Sans | 18/1.5 and 16/1.5 | 400 | 0 / 0.16px |
| Body S / button | IBM Plex Sans | 14/1.29 | 400 (600 for emphasis) | 0.16px |
| Caption | IBM Plex Sans | 12/1.33 | 400 | 0.32px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Top nav | 48px tall | 0 | white, ink text | 14px links; utility bar above: 32px, #f4f4f4 |
| Primary button | 12px 16px | 0 | #0f62fe, white 14px | Pressed #002d9c; hover #0050e6 |
| Secondary button | 12px 16px | 0 | #161616, white | Tertiary/ghost: white fill, blue text |
| Danger button | 12px 16px | 0 | #da1e28, white | Destructive only |
| Text input | 11px 16px | 0 | #f4f4f4, bottom rule #161616 | Focus: 2px blue outline; error: red |
| Feature card | 24px | 0 | white or #f4f4f4 | Square corners, hairline #e0e0e0 |
| Product card | 32px | 0 | white | 24px light title |
| Hero card | 48px | 0 | white | 42px light display |
| CTA banner | 48px | 0 | #0f62fe, white | 32px headline |
| Product tab | 16px 20px | 0 | white | Inactive #525252; selected ink, weight 600, underline |
| Resource tile | 16px | 0 | white | 14px body |
| Logo tile | 24px | 0 | white | #525252 caption |
| Footer | 64px 32px | 0 | #161616 | #c6c6c6 links |

## Borrow and avoid
Borrow: set big display text in a light weight; separate content with hairlines and tone changes instead of shadows; keep a single accent.
Avoid: the logo and striped wordmark, and the Plex files bundled as brand identity; the exact page order and copy.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-action: #0f62fe;
  --color-action-pressed: #002d9c;
  --color-ink: #161616;
  --color-ink-muted: #525252;
  --color-canvas: #ffffff;
  --color-layer: #f4f4f4;
  --color-rule: #e0e0e0;
  --color-inverse: #161616;
  --color-danger: #da1e28;
  --color-success: #24a148;
  --radius-none: 0;
  --space-1: 8px;
  --space-2: 16px;
  --space-3: 24px;
  --space-section: 96px;
  --font-sans: 'IBM Plex Sans', sans-serif;
}
```
