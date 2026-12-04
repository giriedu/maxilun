# Ferrari design brief

> A cinematic charcoal stage with white sans headlines and a single racing red, where square-edged buttons and tracked capitals frame the photography.

## Identity
The audience is enthusiasts and prospective owners, so the interface behaves like a film title sequence. Near-black canvas, large photographs, white type. Red is allowed only on main actions, the prancing-horse mark and race-position highlights; white bands appear for pragmatic content such as pre-owned listings.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Racing red | #da291c | Primary button, livery band |
| Red pressed | #b01e0a | Active state |
| Canvas | #181818 | Default dark page |
| Elevated | #303030 | Cards, badges, newsletter band |
| White | #ffffff | Headlines on dark, light bands |
| Body on dark | #969696 | Paragraph text |
| Muted | #666666 | Meta |
| Hairline dark | #303030 | Dividers on dark |
| Hairline light | #d2d2d2 | Dividers on light |
| Light soft | #f7f7f7 | Listing backgrounds |
| Light strong | #ebebeb | Light dividers |
| Yellow | #f6e500 | Team accent; #fff200 for sponsor use |
| Info / success / warning | #4c98b9 / #03904a / #f13a2c | Status |

## Type
- FerrariSans throughout.
- Display 80/500/1.05 (-1.6px), 56/500 (-1.12px), 36/500, 26/500 with slight positive tracking.
- Titles 18/700 and 16/500; body 14/400/1.5, 13 and 12.
- Buttons 14/700 uppercase with 1.4px tracking; nav 13/600 uppercase with 0.65px; eyebrow 11/600 uppercase with 1.1px.
- Giant numerals 80/700 for stats.

## Shape and space
- Radii: 0 for nearly everything; 4px on inputs; full only for badges.
- Spacing 4, 8, 16, 24, 32, 48, 64, 96, 128.
- Flat: no shadows, edges defined by tone change and hairlines.
- Photos run full-bleed with zero padding.

## Components
- Primary button: red, square, 48px tall, 14x32 padding, uppercase.
- Outline buttons: transparent with a 1px border, for dark or light bands.
- Nav: 64px, dark or white versions.
- Cinema hero: edge-to-edge image, no padding.
- Livery band: solid red slab with 96px padding.
- Race calendar row and position cell: 16px row padding, big numerals.
- Driver card: elevated charcoal, 24px padding.
- Pre-owned listing card: white, 24px padding, square.
- Spec cell: transparent, 24px vertical padding.

## Motion and density
- Motion: not specified.
- Sparse on cinematic pages, denser in listings and calendar tables.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display mega | FerrariSans | 80px / 1.05 | 500 | -1.6px |
| Display XL | FerrariSans | 56px / 1.1 | 500 | -1.12px |
| Display L | FerrariSans | 36px / 1.2 | 500 | -0.36px |
| Display M | FerrariSans | 26px / 1.5 | 500 | 0.195px |
| Title | FerrariSans | 18px / 1.2; 16px / 1.4 | 700; 500 | 0; 0.08px |
| Body | FerrariSans | 14px / 1.5; 13px / 1.5 | 400 | 0 |
| Caption | FerrariSans | 12px / 1.4; 11px / 1.4 | 400; 600 | 0; 1.1px uppercase |
| Button | FerrariSans | 14px / 1.0 | 700 | 1.4px, uppercase |
| Nav link | FerrariSans | 13px / 1.4 | 600 | 0.65px, uppercase |
| Big numerals | FerrariSans | 80px / 1.0 | 700 | -1.6px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 48px, 14px 32px | 0 | #da291c, white text | Pressed #b01e0a; hover #9d2211 |
| Outline button (dark) | 48px, 13px 31px | 0 | Transparent, white text and 1px border | |
| Outline button (light) | 48px, 13px 31px | 0 | Transparent, #181818 text and border | |
| Text button | none | 0 | Tracked caps, no fill | |
| Top nav | 64px | 0 | #181818 or white | 13px tracked caps |
| Cinema hero | 0 padding | 0 | Full-bleed photo on #181818 | 80px head |
| Light hero band | 96px | 0 | White | 56px head |
| Photo feature card | 0 | 0 | Photo with caption | 18px 700 title |
| Light feature card | 32px | 0 | White | |
| Livery band | 96px | 0 | #da291c, white head | 36px head |
| Listing card | 24px | 0 | White, #d2d2d2 hairline | Preowned stock |
| Driver / calendar row | 24px card; 16px 0 row | 0 | #303030 card; dividers #303030 | Position numerals in red |
| Input | 48px, 14px 16px | 4px | #181818 or white, hairline | |
| Badge | 4px 12px | full | #303030, 11px caps | |
| Footer | 64px 48px | 0 | #181818, #969696 13px | |

## Borrow and avoid
Borrow: let tracked uppercase handle all UI labels; use zero radius to read as precision; save the accent colour for decisions.
Avoid: the horse emblem, red-on-black livery as a lookalike, and any Ferrari photography or model names.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-accent: #da291c;
  --color-accent-pressed: #b01e0a;
  --color-canvas: #181818;
  --color-raised: #303030;
  --color-ink: #ffffff;
  --color-body: #969696;
  --color-muted: #666666;
  --color-light-canvas: #ffffff;
  --color-light-band: #f7f7f7;
  --color-light-hairline: #d2d2d2;
  --radius-none: 0;
  --radius-input: 4px;
  --space-xs: 16px;
  --space-card: 24px;
  --space-band: 96px;
  --space-super: 128px;
  --font-sans: FerrariSans, system-ui, sans-serif;
}
```
