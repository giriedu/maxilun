# Together AI design brief

> Alternating midnight-navy hero bands and bright white content bands, held together by a custom display sans, uppercase mono eyebrows and a three-colour gradient used as the single flourish.

## Identity
An AI infrastructure vendor speaking to engineers. It flips between a dark, nearly black-blue stage for the hero and research content and a clean white page for docs, pricing and data. Black buttons and thin grey rules keep the chrome plain; the orange, magenta and periwinkle gradient is the only brand ornament.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Black primary | #000000 | Primary buttons, text on light |
| Midnight | #010120 | Hero, research bands, nav |
| Dark soft | #313641 | Ghost buttons and badges on dark |
| White | #ffffff | Canvas, text on dark |
| Grey body | #959494 | Body copy and hairlines |
| Orange | #fc4c02 | Gradient start |
| Magenta | #ef2cc1 | Gradient middle |
| Periwinkle | #bdbbff | Gradient end |
| Mint | #c8f6f9 | Secondary button, stat tile tint |

## Type
- The Future for display and body, with Inter, Helvetica Neue and Arial fallbacks.
- PP Neue Montreal Mono for buttons, eyebrows and labels.
- Display 64/500 on 70.4px (-1.92px), 40 on 48px, 28 on 32.2px, 22 on 25.3px.
- Body 18 and 16 at 400 or 500 with slight negative tracking; caption 14.
- Mono buttons 16/500; eyebrows 11/500 uppercase with 0.55px; captions 10.

## Shape and space
- Radii: 3.25px for outlines, 4px for almost everything, 8px, full for icon buttons.
- Spacing 2, 4, 8, 12, 16, 20, 24, 32, 44, 48, 55.2; sections 80px with 32px sides.
- Flat; bands change colour rather than casting shadows.

## Components
- Primary button: black, 4px radius, 8x24 padding; secondary in mint or white.
- Ghost button on dark: soft navy-grey fill.
- Nav: midnight bar, 24x32 padding.
- Feature tab pill and pricing sub-tab: small-radius white controls.
- Stats card: mint tint, 32px padding.
- Research and code mockup cards: dark navy, 24px padding.
- Data table: 16x24 cell padding, white.
- Pricing tier: white, 32px padding; featured one inverts to black.
- Footer with large wordmark banner.

## Motion and density
- Motion: not specified.
- Moderate density in tables and docs; open and calm in hero bands.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display XXL | The Future | 64px / 70.4px | 500 | -1.92px |
| Display XL | The Future | 40px / 48px | 500 | -0.8px |
| Display L | The Future | 28px / 32.2px | 500 | -0.42px |
| Display M | The Future | 22px / 25.3px | 500 | -0.22px |
| Body L | The Future | 18px / 23.4px | 400 (500 strong) | -0.18px |
| Body | The Future | 16px / 20.8px | 400 (500 strong) | -0.16px |
| Caption | The Future | 14px / 19.6px | 400 (500 strong) | 0 |
| Mono button | PP Neue Montreal Mono | 16px / 16px | 500 | 0.08px, uppercase |
| Mono eyebrow / label | PP Neue Montreal Mono | 11px / 11px or 15.4px | 500 | 0.55px / 0.055px, uppercase |
| Mono caption | PP Neue Montreal Mono | 10px / 14px | 400 | 0.05px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 4px 24px | 4px | #000000, white mono caps text | |
| Mint button | 4px 24px | 4px | #c8f6f9, black text | |
| White button | 4px 24px | 4px | White, black text | |
| Ghost on dark | 4px 24px | 4px | #313641, white text | |
| Outline button | not specified | 3.25px | White, 1px rgba(0,0,0,0.08) | |
| Icon button | not specified | full | #000000 | White glyph |
| Text input | not specified | 4px | White, 1px rgba(0,0,0,0.08) | 16px body |
| Badge | 2px 8px | 4px | White with hairline; on dark #313641 | 16px body |
| Nav bar | 16px 32px | 0 | #010120, white 16px links | |
| Hero / research band | 80px 32px | 0 | #010120, white head | 64px or 40px head |
| Feature tab | 12px 24px | 4px | White, 16px 500 | Pricing sub-tab: 8px 16px, 3.25px radius |
| Card | 24px | 4px | White; research card #010120 with 1px rgba(255,255,255,0.12) | Stats card: #c8f6f9, 32px |
| Code mockup | 24px | 4px | #010120, mono 10px | |
| Table row / header | 12px 16px | 0 | White, 1px rgba(0,0,0,0.08) rule; header mono eyebrow #959494 | |

## Borrow and avoid
Borrow: pair a sans display voice with uppercase mono microcopy; confine gradient to one decorative role; alternate dark and white bands by content type.
Avoid: the Together wordmark and The Future font; the exact orange-magenta-periwinkle stripe.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-ink: #000000;
  --color-canvas: #ffffff;
  --color-night: #010120;
  --color-night-soft: #313641;
  --color-body: #959494;
  --color-mint: #c8f6f9;
  --color-glow-orange: #fc4c02;
  --color-glow-magenta: #ef2cc1;
  --color-glow-periwinkle: #bdbbff;
  --color-rule: rgba(0, 0, 0, 0.08);
  --radius-control: 4px;
  --radius-chip: 3.25px;
  --space-card: 24px;
  --space-section: 80px;
  --font-display: "The Future", Inter, "Helvetica Neue", Arial, sans-serif;
  --font-mono: "PP Neue Montreal Mono", ui-monospace, "SF Mono", Menlo, monospace;
}
```
