# HP design brief

> A white-paper retail and enterprise layout where electric blue is the only signal, with soft 16px cards, chevron accents and dark closing slabs.

## Identity
HP sells both laptops to consumers and fleets to businesses, so the page stays neutral and product-forward: white canvas, near-black ink, a geometric sans. Blue marks the next step. Small slanted chevron shapes echo the angled strokes in the logo, and dark navy-black slabs close customer stories and help sections.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Electric blue | #024ad8 | Primary buttons, links, chevrons |
| Blue bright / deep | #296ef9 / #0e3191 | Highlights / pressed state |
| Blue soft | #c9e0fc | Tinted backgrounds |
| Ink | #1a1a1a | Headlines, dark buttons, dark slabs |
| Canvas | #ffffff | Page background |
| Cloud | #f7f7f7 | Feature cards |
| Fog / hairline | #e8e8e8 | Borders, dividers |
| Steel | #c2c2c2 | Disabled fill, strong hairline |
| Graphite | #636363 | Secondary text |
| Charcoal | #3d3d3d | Dark grey text |
| Sale coral | #ff5050 | Sale badge |
| Error / deep red | #b3262b | Errors |
| Storm teal | #8ebdce / #356373 | Illustrative tint set |

## Type
- Forma DJR Micro for everything.
- Display 72, 56, 44, 32 at weight 500 with line-height 1.0; 24 and 20 for smaller heads.
- Body 18/1.33, 16/1.38 with a 500 emphasis; captions 14 and 12.
- Buttons 14/600 uppercase with 0.7px tracking; small buttons 12.6/700; prices 24/500.
- Headlines stay medium weight, never bold.

## Shape and space
- Radii: 4px buttons and inputs, 8px badges and small cards, 16px large cards and photo frames, pill tabs.
- Spacing 4, 8, 12, 16, 20, 24, 32; 80px between sections.
- Surfaces rely on light grey fills and hairlines; shadows not specified.
- Nav 64px; a 36px dark utility strip sits above it.

## Components
- Primary button: blue, 44px, 12x24 padding, 4px radius; ink and outline siblings.
- Category tab: pill, 8x20 padding, active tab turns ink-filled.
- Product card: white, 16px radius, 24px padding; featured version on grey with 32px.
- Promo strip: dark ink slab, 16px radius, 48px padding.
- Sale badge: coral, 3px radius, tiny padding.
- FAQ row: 8px radius, 20x24 padding.
- Search input: 40px tall; standard input 44px.
- Chevron decoration: blue angular shapes as accents.

## Motion and density
- Motion: not specified.
- Retail-moderate density; wide product grids and generous 80px band spacing.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display XXL / XL | Forma DJR Micro | 72px / 1.0; 56px / 1.0 | 500 | 0 |
| Display L / M | Forma DJR Micro | 44px / 1.0; 32px / 1.0 | 500 | 0 |
| Display S / XS | Forma DJR Micro | 24px / 1.17; 20px / 1.0 | 500 | 0 |
| Body L | Forma DJR Micro | 18px / 1.33 | 400 | 0 |
| Body | Forma DJR Micro | 16px / 1.38 (500 for emphasis) | 400 | 0 |
| Caption | Forma DJR Micro | 14px / 1.5; 12px / 1.33 | 400 | 0 |
| Caption bold | Forma DJR Micro | 14px / 1.3 | 700 | 0 |
| Button | Forma DJR Micro | 14px / 1.4 | 600 | 0.7px, uppercase |
| Small button | Forma DJR Micro | 12.6px / 1.0 | 700 | 0.126px |
| Price | Forma DJR Micro | 24px / 1.17 | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 44px, 12px 24px | 4px | #024ad8, white caps text | Pressed #0e3191; disabled #c2c2c2 |
| Ink button | 44px, 12px 24px | 4px | #1a1a1a, white text | Alternate dark action |
| Outline button | 44px, 12px 24px | 4px | White, blue or ink text and border | |
| Text link | 4px 0 | none | Blue 16px 500 | Pressed #0e3191 |
| Text input | 44px, 12px 16px | 4px | White, hairline border | Search field 40px tall |
| Badge | 6px 12px | 8px | Ink or white outline; sale badge #ff5050, 4px 8px, 3px radius | 14px text |
| Product card | 24px | 16px | White; feature variant #f7f7f7 at 32px | Soft 16px photo frame |
| Story / article tile | 16px | 16px | White | |
| Promo strip | 48px | 16px | #1a1a1a, white text | |
| Utility strip | 36px, 0 24px | 0 | #1a1a1a, 14px text | Above nav |
| Nav bar | 64px, 0 32px | 0 | White; links 8px 16px | |
| Category tab | 8px 20px | pill | White; active #1a1a1a | 16px 500 |
| FAQ row | 20px 24px | 8px | White | 16px 500 head |
| Help band / footer | 64px 32px | 0 | #1a1a1a, white text | Dark closing slab |

## Borrow and avoid
Borrow: one signal colour on a grey-white scale; slanted shape accents drawn from the logo idea; dark slab to close long retail pages.
Avoid: the HP logo and its slashes; HP product photography and Forma DJR typeface.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #024ad8;
  --color-action-pressed: #0e3191;
  --color-action-tint: #c9e0fc;
  --color-ink: #1a1a1a;
  --color-canvas: #ffffff;
  --color-cloud: #f7f7f7;
  --color-hairline: #e8e8e8;
  --color-hairline-strong: #c2c2c2;
  --color-sale: #ff5050;
  --color-error: #b3262b;
  --radius-control: 4px;
  --radius-badge: 8px;
  --radius-card: 16px;
  --space-card: 24px;
  --space-section: 80px;
  --font-sans: "Forma DJR Micro", system-ui, sans-serif;
}
```
