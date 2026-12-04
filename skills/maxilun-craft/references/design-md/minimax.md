# MiniMax design brief

> White, near-black-pill marketing for AI models, with each release shown as a saturated gradient card.

## Identity
An AI infrastructure brand that pairs a stark white canvas and heavy black capsule buttons with vivid product cards in coral, magenta, blue and purple. The neutral shell stays quiet so each model launch can own a color identity; documentation pages use a denser multi-column layout.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Ink / primary | #0a0a0a | Buttons, headlines, footer ground |
| Charcoal | #222222 | Pressed button, strong text |
| Slate | #45515e | Secondary text |
| Stone | #8e8e93 | Tertiary text |
| Canvas | #ffffff | Page |
| Surface | #f7f8fa / #f2f3f5 | Panels, soft bands |
| Hairline | #e5e7eb | Card borders |
| Coral | #ff5530 | Product card |
| Magenta | #ea5ec1 | Product card |
| Blue | #1456f0 | Product card, links |
| Purple | #a855f7 | Product card |
| Success | #1ba673 on #e8ffea | Positive badge |

## Type
DM Sans only; weights from 400 to 700, mostly 600 for headings.
- 80px, tracking -2px: hero
- 56px / -1.5px; 40px / -1px; 32px / -0.5px
- 24px, 20px, 18px: subheads and card titles
- 16px and 14px body, medium or bold variants for emphasis
- 13px and 12px captions; 14px button text

## Shape and space
- Radii: 4, 6, 8, 12, 16, 20, 24, with 32px for the gradient product cards; full pill for buttons.
- Spacing 4 to 40; sections 48, 64, 80 and 96px.
- Base cards are flat with a hairline border; gradient cards carry their own depth, with a faint purple glow shadow on purple ones.

## Components
- Primary button: black pill, white text, 11x24 padding.
- Secondary: transparent pill, 1px ink border; tertiary uses a hairline border.
- Circular 36px icon button with hairline border.
- Product cards: 32px radius, 32px padding, solid or gradient fill, photo variant on black.
- Base card: white, 16px radius, 24px padding, hairline.
- Feature card on pale gray surface, 32px padding.
- Documentation layout with three columns; dark footer.

## Motion and density
- Marketing is airy, docs are denser.
- Motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | DM Sans | 80/1.1 | 600 | -2px |
| Display L | DM Sans | 56/1.1 | 600 | -1.5px |
| Heading L | DM Sans | 40/1.2 | 600 | -1px |
| Heading M | DM Sans | 32/1.25 | 600 | -0.5px |
| Heading S | DM Sans | 24/1.3 | 600 | 0 |
| Card title | DM Sans | 20/1.4 | 600 | 0 |
| Subtitle | DM Sans | 18/1.5 | 500 | 0 |
| Body | DM Sans | 16/1.5 and 14/1.5 | 400 (700 / 500 emphasis) | 0 |
| Caption | DM Sans | 13/1.7 and 12/1.5 | 400 (600 bold) | 0 |
| Button | DM Sans | 14/1.4 | 600 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 11px 24px | 9999px | #0a0a0a fill, white text | Pressed #222222; disabled #e5e7eb fill |
| Secondary button | 11px 24px | 9999px | transparent, 1px #0a0a0a border | Tertiary: white, 1px #e5e7eb |
| Icon button | 36px circle | 9999px | white, 1px #e5e7eb | Round |
| Product card | 32px | 32px | solid coral #ff5530, magenta #ea5ec1, blue #1456f0 or purple #a855f7; photo variant on black | White text |
| Base card | 24px | 16px | white, 1px #e5e7eb | Flat |
| Feature card | 32px | 16px | #f7f8fa | No border |
| Text input | 12px 16px, 40px tall | 8px | white, 1px #e5e7eb | Focus: 2px blue border; error: 1px #d45656 |
| Search pill | 8px 16px, 36px tall | 8px | #f7f8fa, 1px #e5e7eb | 14px text |
| Segmented tab | 16px 24px | 0 | transparent | Active: 2px ink underline |
| Pill tab | 8px 16px | 9999px | white, 1px #e5e7eb; active #0a0a0a, white text | 14px medium |
| Badge | 4px 10px | 9999px | success #1ba673 on #e8ffea; code badge 2px 6px at 6px | 13px semibold |
| Data table | header 12px 16px, rows 16px | 8px | white, 1px #e5e7eb; header #f7f8fa | Row rule 0 0 1px |
| Sidebar item | 8px 16px | 6px | transparent; active #f7f8fa | 14px, medium when active |

## Borrow and avoid
Borrow: neutral shell with color reserved for product tiles; pill buttons in black; flat bordered cards for docs.
Avoid: the MiniMax name, logo and model artwork; the exact gradient and silhouette cards.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-ink: #0a0a0a;
  --color-charcoal: #222222;
  --color-slate: #45515e;
  --color-canvas: #ffffff;
  --color-surface: #f7f8fa;
  --color-hairline: #e5e7eb;
  --color-product-coral: #ff5530;
  --color-product-blue: #1456f0;
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 16px;
  --radius-hero: 32px;
  --radius-pill: 9999px;
  --space-xl: 24px;
  --space-xxl: 32px;
  --font-sans: "DM Sans", system-ui, sans-serif;
}
```
