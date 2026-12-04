# SAP design brief

> Enterprise white: two grays and one blue inside an application-like frame, with flat bands instead of shadows.

## Identity
The site is built to look like a software shell rather than an advertisement: a light-gray top bar, a rail of product tabs beneath it, then wide flat bands in white, pale gray, ice blue or lavender. A deep blue hero and a variable house typeface supply the only emphasis.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Blue | #0057d2 | Primary button, active tab |
| Deep blue | #0040b0 | Hero band, outline button text |
| Navy | #022879 | Strong accents |
| Sky | #6bc0ff | Highlights on dark |
| Canvas | #ffffff | Default |
| Chrome | #f5f6f7 | Top bar |
| Band gray | #eaecee | Alternate bands |
| Band blue / lavender | #ebf8ff / #f7f4ff | Tinted sections |
| Ink | #000000 | Headlines |
| Body ink | #223548 / #354a5f | Paragraphs, lists |
| Meta ink | #475e75 | Metadata, hairline |
| Nav ink | #545454 | Navigation text |

## Type
72 Brand Variable throughout.
- 57px / 700: hero display
- 36px, 32px / 500: titles
- 28px / 400: lead
- 20px / 500 subhead; 20px, 18px body
- 16px / 500 buttons; 15px nav and list text (list at 350)
- 14px captions
Tracking is zero everywhere; weight is a continuous axis.

## Shape and space
- Radii: 0 on chrome and bands, 4 small, 8 on controls, 12 on media.
- Spacing includes odd small steps (2, 3, 9, 10, 15) plus 16, 20, 24, 32, 40, 48, 56, 72.
- Depth by flat bands; shadows are not a feature.

## Components
- Nav bar: 60px light gray with 15px links.
- Product tabs: 32px tall, active tab 44px in blue.
- Breadcrumb under the nav.
- Hero band: about 450px tall in deep blue, 36px title.
- Primary button: blue, 8px radius, 12x14 padding, 44px tall.
- Outline button: white with deep blue text.
- Floating action button: blue, 58px tall, 16x20 padding.

## Motion and density
- Structured and calm; wide bands with clear section headings.
- Motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero display | 72 Brand Variable | 57/62.7px | 700 | 0 |
| Hero title | 72 Brand Variable | 36/39.6px | 500 | 0 |
| Section title | 72 Brand Variable | 32/35.2px | 500 | 0 |
| Lead | 72 Brand Variable | 28/30.8px | 400 | 0 |
| Subhead | 72 Brand Variable | 20/22px | 500 | 0 |
| Body L / body | 72 Brand Variable | 20/30px and 18/27px | 400 | 0 |
| Button | 72 Brand Variable | 16/17.6px | 500 | 0 |
| Link | 72 Brand Variable | 16/24px | 400 | 0 |
| Nav / list | 72 Brand Variable | 15/21px | 400 / 350 | 0 |
| Caption | 72 Brand Variable | 14/21px | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 12px 14px, 44px tall | 8px | #0057d2 fill, white 16px/500 text | Only button fill |
| Outline button | 8px 9px | 8px | white fill, #0040b0 text | Secondary |
| Floating action button | 16px 20px, 58px tall | 8px | #0057d2, white 14px text | Persistent |
| Nav bar | 60px tall | 0 | #f5f6f7, #545454 15px links | Flat |
| Product tab | 32px tall | 0 | white, #545454 14px | Active: 44px tall, #0057d2 20px/500 text |
| Breadcrumb | 17px tall | 0 | white, #545454 15px | Under nav |
| Hero band | 450px tall | 0 | #0040b0, white 36px title | Navy #022879 variant |
| Hero display block | 188px tall | 0 | white, ink 57px | Headline area |
| Section heading | 35px line box | 0 | white, ink 32px | Above band content |
| List item | 38px tall | 0 | white, #354a5f 15px weight 350 | Dense lists |
| Media frame | not specified | 12px | white | Images and video |
| Inline anchor | not specified | 4px | white, #0057d2 14px | Small links |
| Band | not specified | 0 | #f5f6f7, #ebf8ff or #f7f4ff | Alternating sections |
| Footer | not specified | 0 | #eaecee, #545454 15px | Flat |

## Borrow and avoid
Borrow: frame marketing like an application shell; use background bands instead of shadows; limit the palette to two grays and one blue.
Avoid: the SAP name, logo and its 72 typeface; its exact tab and hero layout.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-action: #0057d2;
  --color-action-deep: #0040b0;
  --color-navy: #022879;
  --color-sky: #6bc0ff;
  --color-canvas: #ffffff;
  --color-chrome: #f5f6f7;
  --color-band: #eaecee;
  --color-ink: #000000;
  --color-body: #223548;
  --color-meta: #475e75;
  --radius-sm: 4px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --space-lg: 16px;
  --space-page: 72px;
  --font-sans: "72 Brand Variable", system-ui, sans-serif;
}
```
