# Nike design brief

> Campaign photography under towering condensed capitals, over a monochrome store UI of square product tiles and black pill buttons.

## Identity
Two voices share a page. The campaign voice is huge uppercase display type pressed onto athletic photography. The store voice is a tidy, almost colourless grid where sneakers provide all the colour. Colour in the interface appears only for sale, success and rare seasonal accents.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Ink / primary | #111111 | Buttons, headlines, dark tiles |
| Canvas | #ffffff | Page |
| Soft cloud | #f5f5f5 | Product image backs, search, secondary button |
| Charcoal | #39393b | Strong secondary text |
| Mute | #707072 | Meta text |
| Stone | #9e9ea0 | Disabled and light labels |
| Hairline | #cacacb | Borders |
| Hairline soft | #e5e5e5 | Light dividers |
| Sale red | #d30005 | Sale prices |
| Success | #007d48 | Stock and confirmations |
| Info blue | #1151ff | Links, info |
| Accent pink / purple | #ed1aa0 / #beaffd | Seasonal campaign touches |

## Type
- Nike Futura ND for campaign display: 96/500/0.9 uppercase.
- Helvetica Now Display Medium for headings 32/1.2, 24/1.2 and 16 label.
- Helvetica Now Text for body 16/1.5, strong 16/500, captions 14 and 12, utility 9.
- Buttons 24 large, 16 and 14 medium; text links 16/500 underlined.

## Shape and space
- Radii: 0 for tiles and cards; 18, 24, 30px for rounded fields; pill on buttons, chips and icon buttons.
- Spacing 2, 4, 8, 12, 18, 24, 30; 48px section gap.
- Almost no shadow; images on soft grey, text on white, hairline rows.
- Nav 56px with a 36px utility bar above.

## Components
- Primary button: black pill, 48px, 16x32 padding.
- Secondary: grey pill; on-image button white pill, 12x24.
- Filter chips: pill; active chip black.
- Search pill: soft grey, 40px.
- Product card: no padding, no radius; image on grey with name and price below.
- Swatch dots: 12px circles.
- Campaign tile: black full-bleed, square.
- FAQ and PDP disclosure rows: 24px vertical padding, hairline separated.
- Filter sidebar on product lists.

## Motion and density
- Motion: not specified.
- Dense in grids, theatrical in campaign slots; the contrast of both is the character.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Campaign display | Nike Futura ND | 96px / 0.9 | 500 | 0, uppercase |
| Heading XL | Helvetica Now Display Medium | 32px / 1.2 | 500 | 0 |
| Heading L / large button | Helvetica Now Display Medium | 24px / 1.2 | 500 | 0 |
| Heading M | Helvetica Now Display Medium | 16px / 1.75 | 500 | 0 |
| Body | Helvetica Now Text | 16px / 1.5 | 400 (500 strong) | 0 |
| Button | Helvetica Now Text Medium | 16px / 1.5; 14px / 1.5 small | 500 | 0 |
| Link | Helvetica Now Text | 16px / 1.75 | 500 | 0, underlined |
| Caption | Helvetica Now Text Medium | 14px / 1.5; 12px / 1.5 | 500 | 0 |
| Utility micro | Helvetica Neue | 9px / 1.75 | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 48px, 16px 32px | full | #111111, white text | Active state keeps the fill |
| Secondary button | 48px, 16px 32px | full | #f5f5f5, ink text | |
| Outline on image | 12px 24px | full | White fill, ink text | Sits on campaign photos |
| Icon button | 40px circle | full | #f5f5f5 | |
| Search pill | 40px, 8px 16px | 24px | #f5f5f5 | Focus: white fill |
| Filter chip | 8px 16px | full | White; active #111111 with white text | 16px 500 |
| Promo badge | 4px 12px | full | White, 12px 500 | Sale price text #d30005 |
| Product card | 0 | 0 | White; image on #f5f5f5 | Square image, 16px 500 name |
| Colour swatch | 12px dot | full | Ink | |
| Campaign tile | not specified | 0 | #111111, white 96px uppercase | Photo behind |
| Member benefit card | not specified | 0 | #111111, white 24px head | |
| FAQ / disclosure row | 24px 0 | 0 | White, hairline #e5e5e5 | |
| Utility bar | 36px | 0 | #f5f5f5, 12px text | Above nav |
| Primary nav | 56px | 0 | White, 16px 500 links | |

## Borrow and avoid
Borrow: pair one very loud display face with a calm utility sans; make product imagery the only colour; use pills for actions and squares for content.
Avoid: the swoosh, Futura ND and campaign photos; athlete names and product names.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-ink: #111111;
  --color-canvas: #ffffff;
  --color-cloud: #f5f5f5;
  --color-mute: #707072;
  --color-hairline: #cacacb;
  --color-hairline-soft: #e5e5e5;
  --color-sale: #d30005;
  --color-success: #007d48;
  --color-info: #1151ff;
  --radius-search: 24px;
  --radius-pill: 9999px;
  --space-sm: 8px;
  --space-lg: 18px;
  --space-xl: 24px;
  --space-section: 48px;
  --font-display: "Nike Futura ND", Impact, sans-serif;
  --font-ui: "Helvetica Now Text", "Helvetica Neue", Arial, sans-serif;
}
```
