# Superhuman design brief

> A fast-mail brand in three grounds: indigo hero with a twilight portrait, white body in warm grey ink, and a deep teal closing band.

## Identity
Editorial and calm rather than loud. The hero uses a person photographed off-frame against a violet-sky wash, with big white headlines. Below it the page turns white with off-black text that is never pure black. A dark teal band closes every page as the single chromatic interlude. One action is offered per band.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Indigo | #1b1938 | Hero, dark nav, featured pricing tier |
| Deep indigo | #0e0c1f | Darker layers |
| Ink | #292827 | Body text (warm dark grey) |
| Muted ink | #73706d | Secondary text |
| Faint ink | #9a9794 | Quiet labels |
| Canvas | #ffffff | Page body |
| Soft canvas | #fafaf8 | Alternate feature rows |
| Pale violet | #c9b4fa | Hero pill button |
| Deep teal | #0e3030 | Closing band |
| Mid teal | #155555 | Teal accents |
| Hairline | #e8e4dd | Card borders |
| Dark hairline | #3f3a52 | Borders on indigo |
| On-dark muted | #bcbac9 | Text on indigo |

## Type
Super Sans VF (variable) at in-between weights.
- Display 64px at 540 with 0.96 line-height; 48px at 460 (-1.32px); 28px at 540; 22px at 460.
- Heading 20px at 460; body 18 at 540 and 16 at 460, line-height 1.5; strong body 700.
- Buttons 16px bold; caption 14px; micro 12px at 540.

## Shape and space
- Radius: 4, 6 (inputs), 8 (buttons, small cards), 12 (cards), 16, full for the hero pill.
- Spacing: 2, 4, 8, 12, 16, 24, 32px; 64px for teal band padding.
- Cards use a 1px warm hairline; no shadows noted.

## Components
- Dark button: indigo fill, white label, 8px radius, padding 12x20.
- Hero pill: pale violet with indigo label, shape only used on the hero.
- Outline button: white fill, 1px border.
- Light button on the teal band.
- Pricing card: white with hairline; featured tier flips to indigo.
- Feature row card on off-white, 8px radius, 24px padding.
- Dark and light nav bars: logo left, links centre, one button right.

## Motion and density
- Motion not specified.
- Sparse: one call to action per band.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XXL | Super Sans VF | 64/0.96 | 540 | 0 |
| Display XL | Super Sans VF | 48/0.96 | 460 | -1.32px |
| Display L | Super Sans VF | 28/1.14 | 540 | -0.63px |
| Display M | Super Sans VF | 22/1.1 | 460 | -0.315px |
| Heading | Super Sans VF | 20/1.2 | 460 | -0.4px |
| Body L / body | Super Sans VF | 18/1.5 (540) and 16/1.5 (460) | 540 / 460 | -0.135px / 0 |
| Body strong | Super Sans VF | 18.72/1.5 | 700 | 0 |
| Button | Super Sans VF | 16/1 (700) and 14/1 (600) | 700 / 600 | 0 |
| Caption / micro | Super Sans VF | 14/1.4 (460) and 12/1.4 (540) | 460 / 540 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Nav bar | 16px 24px | 4px | #1b1938 with white text, or white with ink | Dark and light variants |
| Primary button | 12px 20px | 8px | #1b1938, white 16px bold | Pressed #0e0c1f |
| Violet pill button | 12px 20px | full | #c9b4fa, #1b1938 text | For dark surfaces |
| Secondary button | 12px 20px | 8px | white, ink text | Outline style; on teal: white fill, #0e3030 text |
| Text input | 10px 12px | 6px | white, 1px #e8e4dd | 16px body |
| Feature card | 32px | 12px | white, 1px #e8e4dd | 16px body |
| Pricing card | 32px | 12px | white; featured #1b1938 with white text | Hairline border |
| Teal band | 64px | 12px | #0e3030 (mid #155555) | 18px text, white |
| Feature row | 24px | 8px | #fafaf8 | 16px body |
| Pill tab | 8px 16px | full | white, ink | 14px weight 600 |
| Footer | 64px 24px | 0 | white | #73706d 14px links |
| Dark divider | 1px | 0 | #3f3a52 | Muted dark text #bcbac9 |

## Borrow and avoid
Borrow: pick odd mid-weights from a variable font for warmth; use warm grey instead of black for body ink; close pages with one contrasting colour band.
Avoid: the product name and logo, the proprietary typeface, and the portrait photography.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-night: #1b1938;
  --color-night-deep: #0e0c1f;
  --color-ink: #292827;
  --color-muted: #73706d;
  --color-canvas: #ffffff;
  --color-soft: #fafaf8;
  --color-rule: #e8e4dd;
  --color-violet: #c9b4fa;
  --color-teal-deep: #0e3030;
  --radius-field: 6px;
  --radius-button: 8px;
  --radius-card: 12px;
  --space-card: 32px;
  --space-band: 64px;
  --font-sans: 'Super Sans VF', system-ui, sans-serif;
}
```
