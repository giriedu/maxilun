# Framer design brief

> A black artboard of a site: huge tightly-tracked white headlines, white pill buttons, and glowing gradient showcase panels.

## Identity
A web-builder brand that presents its own page like a design canvas. Charcoal surfaces recede, white type is set very large with aggressive negative tracking, and bursts of magenta, violet and orange fill showcase tiles so the product examples carry the color.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #090909 | Page |
| Surface 1 | #141414 | Cards, inputs, secondary buttons |
| Surface 2 | #1c1c1c | Featured cards, selected tabs |
| Ink | #ffffff | Headlines, primary button fill |
| Muted ink | #999999 | Secondary text |
| Hairline | #262626 / #1a1a1a | Borders |
| Link blue | #0099ff | Hyperlinks, selection |
| Magenta | #d44df0 | Spotlight gradient |
| Violet | #6a4cf5 | Spotlight gradient |
| Orange / coral | #ff7a3d / #ff5577 | Spotlight gradients |
| Success | #22c55e | Positive state |

## Type
GT Walsheim Medium for display, Inter Variable for text.
- 110px, tracking -5.5px; 85px, -4.25px; 62px, -3.1px; 32px, -1px: display ladder (stylistic set ss02)
- 24px subhead, 22px headline (tracking -0.8px)
- 18px, 15px, 14px, 13px, 12px body steps, each with tracking of about -1% of size
- 14px buttons
Tracking is the signature: every size is pulled tighter than default.

## Shape and space
- Radii 4, 6, 10, 15, 20, 30, 100 (pills), full circles.
- Spacing 4, 8, 12, 15, 20, 30, 40 with 96px between sections.
- Depth from surface steps and hairlines; the gradients are content, not shadow.

## Components
- Primary button: white pill, black text, 10x15 padding.
- Secondary pill: #141414 fill; translucent variant uses 30px radius.
- Pricing tabs: pill tabs, selected one on #1c1c1c.
- Pricing cards: 20px radius, 24px padding; featured card on lighter surface.
- Template card: 15px radius, 12px padding.
- Gradient spotlight card: 20px radius, 32px padding, violet, magenta or orange fill.
- Inputs: 10px radius, 10x14 padding; circular 40px icon buttons.

## Motion and density
- Large type, generous 96px gaps; sparse on text, rich in imagery.
- Motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XXL | GT Walsheim Medium | 110/0.85 | 500 | -5.5px |
| Display XL | GT Walsheim Medium | 85/0.95 | 500 | -4.25px, ss02 |
| Display L | GT Walsheim Medium | 62/1.0 | 500 | -3.1px, ss02 |
| Display M | GT Walsheim Medium | 32/1.13 | 500 | -1px |
| Headline | Inter | 22/1.2 | 700 | -0.8px |
| Subhead | Inter Variable | 24/1.3 | 400 | -0.01px |
| Body L | Inter Variable | 18/1.3 | 400 | -0.18px |
| Body | Inter Variable | 15/1.3 | 400 | -0.15px |
| Small / button | Inter Variable | 14/1.4 (button 1.0) | 500 | -0.14px |
| Caption / micro | Inter Variable | 13 and 12 /1.2 | 500 / 400 | -0.13px / -0.12px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 10px 15px | 100px | #ffffff fill, #000000 text | Pressed state keeps the fill |
| Secondary button | 10px 15px | 100px | #141414 fill, white text | Pill |
| Translucent button | 8px 14px | 30px | #1c1c1c fill | Floats over imagery |
| Icon button | 40px circle | 9999px | #141414 | Round |
| Pricing tab | 8px 14px | 100px | transparent, #999999; selected #1c1c1c, white | Pill toggle |
| Text input | 10px 14px | 10px | #141414 | Focus state unspecified |
| Pricing card | 24px | 20px | #141414; featured #1c1c1c | Featured sits lighter |
| Template card | 12px | 15px | #141414 | 14px caption text |
| Spotlight card | 32px | 20px | violet #6a4cf5, magenta #d44df0 or orange #ff7a3d | 24px subhead, white text |
| Mockup tile | 16px | 20px | #141414 | Product frame |
| Top nav | 56px tall | 4px | #090909 | 14px text |
| FAQ row | 24px | 10px | #090909 | 15px body |
| Footer | 64px 32px | 4px | #090909, #999999 text | 13px caption |

## Borrow and avoid
Borrow: let a very dark neutral frame saturated showcase panels; tighten tracking progressively as size grows; make the main CTA a high-contrast pill.
Avoid: the Framer name, GT Walsheim and template screenshots; reusing the specific magenta-violet glow panels.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #090909;
  --color-surface-1: #141414;
  --color-surface-2: #1c1c1c;
  --color-ink: #ffffff;
  --color-ink-muted: #999999;
  --color-hairline: #262626;
  --color-link: #0099ff;
  --color-glow-magenta: #d44df0;
  --color-glow-violet: #6a4cf5;
  --radius-md: 10px;
  --radius-lg: 15px;
  --radius-xl: 20px;
  --radius-pill: 100px;
  --space-4: 15px;
  --space-section: 96px;
  --font-display: "GT Walsheim", Inter, sans-serif;
  --font-text: "Inter Variable", Inter, sans-serif;
}
```
