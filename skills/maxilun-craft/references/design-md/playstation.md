# PlayStation design brief

> A launch-trailer page in full-bleed chapters of black, white or blue, with light-weight headlines, pill buttons and a separate orange reserved for purchase.

## Identity
Each band owns one editorial moment (console hero, upcoming games, subscription tiers, news). Dark chapters host product storytelling; light chapters hold utility pages such as listings and support. Chrome is nearly absent, and thin display type keeps the focus on imagery. The same pill-and-card vocabulary carries across both modes.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Blue | #0070d1 | Primary pill button, blue bands |
| Blue pressed / active | #0064b7 / #004d8d | States |
| Link on dark | #53b1ff | Links over black |
| Commerce orange | #d53b00 | Buy and pre-order buttons only |
| Orange pressed | #aa2f00 | Pressed |
| Black | #000000 | Dark canvas and light-mode ink |
| Deep ink | #121314 | Dark section ground |
| Dark card | #181818 | Cards on dark |
| White | #ffffff | Light canvas |
| Soft grey | #f3f3f3 | Disabled fill |
| Cool card | #f5f7fa | Light product cards |
| Mute | #6b6b6b | Secondary text on light |
| Ash | #cccccc | Outlines on light |

## Type
PlayStation SST throughout.
- Display weight 300: 54, 44, 35px; headings 28 and 22 at 300; line-height 1.25.
- Small heading 18px at 600.
- Body 18/1.5 and 16; captions 14 and 12.
- Buttons 18px bold (+0.45px) or 14px bold (+0.32px).
- Body copy on light uses 60% black; on dark 70% white.

## Shape and space
- Radius: 4px inputs, 8px cards, 16px large, full for buttons and chips.
- Spacing: 4, 8, 12, 16, 24, 32, 48px; 96px between bands.
- Flat, mostly borderless; hairlines are very pale.

## Components
- Primary pill: blue, white label, padding 12x28, about 48px tall.
- Commerce pill: same shape in orange.
- Secondary pill: transparent with 1px ash outline (or translucent white on dark).
- Filter chip: translucent fill, 14px bold, padding 8x16.
- Search bar: white pill about 56px tall.
- Product card: pale blue-grey, 8px radius, 24px padding; dark card variant and game tile.
- Text input: 4px radius, about 48px tall.

## Motion and density
- Motion not specified.
- Spacious on marketing chapters; dense grids on game listings.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | PlayStation SST | 54/1.25 | 300 | -0.1px |
| Display L / M | PlayStation SST | 44/1.25 and 35/1.25 | 300 | 0.1px / 0 |
| Heading XL / L | PlayStation SST | 28/1.25 and 22/1.25 | 300 | 0.1px |
| Heading M | PlayStation SST | 18/1 | 600 | 0 |
| Body | PlayStation SST | 18/1.5 and 16/1.5 | 400 | 0.1px / 0 |
| Body strong / nav | PlayStation SST | 18/1.25 | 500 | 0.4px |
| Caption | PlayStation SST | 14/1.5 and 12/1.5 | 400 / 500 | 0 |
| Button L | PlayStation SST | 18/1.25 | 700 | 0.45px |
| Button M / filter pill | PlayStation SST | 14/1.25 | 700 | 0.324px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary nav | 48px tall | 0 | #000, white 18px | Sub-nav: 40px, 14px text |
| Primary button | 48px, 12px 28px | full | #0070d1, white | Pressed #0064b7; active #004d8d |
| Commerce button | 48px, 12px 28px | full | #d53b00, white | Pressed #aa2f00; buy actions only |
| Secondary button | 48px, 12px 28px | full | transparent, ink or white label and outline | Disabled: #f3f3f3 fill, #cccccc text |
| Text input | 48px, 12px 16px | 4px | white, ink text | 18px body |
| Support search | 56px, 12px 24px | full | white | 18px body |
| Filter pill | 8px 16px | full | rgba(245,247,250,0.3) | Active: white fill; 14px bold |
| Product card | 24px | 8px | #f5f7fa (dark: #181818, white text) | 18px body |
| Game tile | 0 | 8px | #121314 | Image-led; 16px caption |
| Feature card | 32px | 8px | white | 18px body |
| Hero band | 96px 48px | 0 | black, white, or #0070d1 chapters | Display 54px light |
| PS Plus banner | 48px 32px | 8px | #121314 | Gold gradient #ffce21 to #ee8e00 for the tier mark |
| Carousel control | 48px circle; dots 8px | full | rgba(255,255,255,0.16); dots rgba(229,229,229,0.2), active white | Paddles over imagery |
| Badge | 4px 10px | full | #0070d1, white | 12px weight 500 |
| Footer | 48px 32px | 0 | #0070d1, white | 14px links |

## Borrow and avoid
Borrow: alternate three full-bleed surface modes down the page; keep purchase colour separate from interaction colour; use thin display weights for an airy tone.
Avoid: PlayStation logo and shapes, the SST typeface files, and console or game imagery.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-blue: #0070d1;
  --color-blue-pressed: #0064b7;
  --color-commerce: #d53b00;
  --color-black: #000000;
  --color-ink-deep: #121314;
  --color-card-dark: #181818;
  --color-card-light: #f5f7fa;
  --color-link-dark: #53b1ff;
  --color-rule-dark: rgba(229, 229, 229, 0.2);
  --radius-input: 4px;
  --radius-card: 8px;
  --radius-pill: 9999px;
  --space-card: 24px;
  --space-section: 96px;
  --font-sans: 'PlayStation SST', sans-serif;
  --weight-display: 300;
}
```
