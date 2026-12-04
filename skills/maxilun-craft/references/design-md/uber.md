# Uber design brief

> A black-and-white site where every control is a pill and the only decoration is editorial 4:3 illustration.

## Identity
Transport and delivery are explained through a strict duet of black and white. A bold geometric sans does the shouting, round-ended buttons mark everything tappable, and flat illustrations of riders, drivers and city objects stand in for color.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Primary / ink | #000000 | Buttons, headlines, nav text |
| Body | #5e5e5e | Paragraphs |
| Muted | #afafaf | Disabled or faint text |
| Mid hairline | #4b4b4b | Dark-surface rules |
| Canvas | #ffffff | Page |
| Soft canvas | #efefef / #f3f3f3 | Subtle buttons, inputs |
| Pressed | #e2e2e2 | Pressed state |
| Raised black | #282828 | Elevated dark surfaces |
| Link | #0000ee | Default hyperlink |

## Type
UberMove for display and UberMoveText for the rest, with system-ui and Helvetica fallbacks.
- 52px / 700: hero
- 36, 32, 24, 20px / 700: display steps
- 18px / 500: lead and large buttons
- 16px / 400 or 500: body, buttons
- 14px / 400 or 500: small text
- 12px / 400: caption
Only three weights appear: 400, 500, 700.

## Shape and space
- Radii: 8, 12, 16 for cards and large buttons; 999px pills; 36px tab pills.
- Spacing scale 4, 6, 8, 12, 16, 20, 24, 32; card padding 24px.
- Inputs are square-cornered on gray fills.
- Elevation is limited and quiet; no gradients.

## Components
- Primary button: black pill, white 16px/500 label.
- Secondary: white pill; subtle: gray #efefef pill.
- Floating pill button; large rounded (16px) black button at 18px.
- Translucent tab pills.
- Nav: white bar with medium-weight 16px links.
- Inputs: gray fill, square, 24px padding.
- Content and elevated cards: white, 16px radius, 24px padding.

## Motion and density
- Clean and sparse; one illustration per block.
- Motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | UberMove | 52/64px | 700 | 0 |
| Display XL | UberMove | 36/44px | 700 | 0 |
| Display L | UberMove | 32/40px | 700 | 0 |
| Display M | UberMove | 24/32px | 700 | 0 |
| Display S | UberMove | 20/28px | 700 | 0 |
| Lead / large button | UberMoveText | 18/24px | 500 | 0 |
| Body | UberMoveText | 16/24px (strong 16/20px) | 400 (500 strong) | 0 |
| Small | UberMoveText | 14/20px (strong 14/16px) | 400 (500 strong) | 0 |
| Caption | UberMoveText | 12/20px | 400 | 0 |
| Button | UberMoveText | 16/20px | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 16px 16px | 999px | #000000 fill, white text | Pill |
| Secondary button | 16px 16px | 999px | white fill, ink text | On soft or photo ground |
| Subtle button | 16px 24px | 999px | #efefef fill | Quiet |
| Floating button | 16px | 999px | white | Elevation quiet |
| Large button | 24px 20px | 16px | #000000 fill, white 18px/500 text | Rounded rectangle |
| Tab pill | not specified | 36px | translucent white, 16px medium text | Translucent |
| Category button | 8px 24px | 999px | #efefef, 14px medium | Filter |
| Text input | 24px | 0 | #efefef (#f3f3f3 on soft) | Square corners |
| Card | 24px | 16px | white; soft variant #efefef | Elevated card same geometry |
| Promo card | 24px | 16px | white or #000000, 24px display | Illustration-led |
| Nav bar | 16px 32px | 0 | white, 16px medium links | Flat |
| FAQ row | 24px 0 | 0 | white, 16px medium | Row rules |
| App download pill | 16px 20px | 999px | #000000, white 16px medium | Footer-like CTA |
| Footer | 32px 32px | 0 | #000000, white 14px | Dark |

## Borrow and avoid
Borrow: one shape grammar (pill) for every interactive element; monochrome with illustrations carrying personality; limit weights to three.
Avoid: the Uber name, logo and UberMove fonts; its illustration style.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-ink: #000000;
  --color-body: #5e5e5e;
  --color-muted: #afafaf;
  --color-canvas: #ffffff;
  --color-soft: #efefef;
  --color-pressed: #e2e2e2;
  --color-raised: #282828;
  --color-link: #0000ee;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-xl: 16px;
  --radius-pill: 999px;
  --space-2xl: 24px;
  --space-3xl: 32px;
  --font-display: UberMove, system-ui, "Helvetica Neue", sans-serif;
  --font-text: UberMoveText, system-ui, "Helvetica Neue", sans-serif;
}
```
