# Webflow design brief

> Near-black on generous white with a five-hue accent set that labels product categories, set in tightly-tracked medium-weight sans.

## Identity
A visual web-development platform that keeps its chrome sober: black buttons, thin gray rules, lots of white. Chromatic energy is delegated to a small family of purple, pink, blue, orange and green accents that act as category markers, while uppercase eyebrow labels introduce each section.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Primary / ink | #080808 | Buttons, headlines, dark cards |
| Strong ink | #222222 | Emphasis |
| Body | #363636 / #5a5a5a | Paragraphs |
| Mute | #898989 / #ababab | Metadata |
| Canvas | #ffffff | Page |
| Hairline | #d8d8d8 | Borders |
| Info blue | #146ef5 | Badges, links |
| Purple | #7a3dff | Category accent |
| Pink | #ed52cb | Category accent |
| Blue | #3b89ff / #006acc | Category accent |
| Orange | #ff6b00 | Category accent |
| Green / yellow / red | #00d722 / #ffae13 / #ee1d36 | Status and accent |

## Type
WF Visual Sans Variable with Inter fallback; WFVisualSans-Mono for small code labels.
- 80px / 600, tracking -0.8px: hero
- 56px and 44.8px / 600; 32px, 24px, 20px / 500
- 28.8px / 400 lead with -0.288px tracking
- 16px body and button at 400 or 500, tracking -0.16px
- 14px small, 12.8px caption at 550
- 15px / 500 uppercase eyebrow with 1.5px tracking (12px at 0.6px for the small form)

## Shape and space
- Radii: 2, 4 (buttons, inputs, badges), 8 (cards), full for icon buttons.
- Spacing 2, 4, 8, 12, 16, 20, 24, 32 and larger section gaps.
- Responsive breaks at 479, 768 and 991px; grids go two-up on tablet and one-up on phones.
- Depth through borders and the color contrast of dark cards.

## Components
- Primary button: black, white 16px label, 4px radius, 16x32 padding.
- Secondary: white with hairline border.
- Text button with arrow, and circular icon button.
- Info badges in solid blue or outlined soft form.
- Feature and pricing cards: 8px radius, hairline border, 32px padding; dark variant for emphasis.
- Inputs with hairline border, 4px radius.
- Nav on white with 14px medium links.

## Motion and density
- Airy, repeating sectioned layout.
- Motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | WF Visual Sans Variable | 80/83.2px | 600 | -0.8px |
| Display XL | WF Visual Sans Variable | 56/58.24px | 600 | 0 |
| Display L | WF Visual Sans Variable | 44.8/46.6px | 600 | 0 |
| Display M | WF Visual Sans Variable | 32/41.6px | 500 | 0 |
| Display S / XS | WF Visual Sans Variable | 24/31.2px and 20/28px | 500 | 0 |
| Lead | WF Visual Sans Variable | 28.8/46.08px | 400 | -0.288px |
| Body / button | WF Visual Sans Variable | 16/25.6px | 400 (500 strong, button 500) | -0.16px |
| Small | WF Visual Sans Variable | 14/22.4px | 400 (500 strong) | 0 |
| Caption | WF Visual Sans Variable | 12.8/15.36px | 550 | 0 |
| Eyebrow | WF Visual Sans Variable | 15/19.5px and 12/12px | 500, caps | 1.5px / 0.6px |
| Mono label | WFVisualSans-Mono | 12/18px | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 16px 20px | 4px | #080808 fill, white 16px/500 label | Primary action |
| Secondary button | 16px 20px | 4px | white, 1px #d8d8d8, ink text | Pair with primary |
| Text arrow button | 20px 0 | none | ink 16px/500 with arrow | Inline |
| Icon button | 8px | 9999px | white, ink glyph | Circular |
| Text input | 16px 16px | 4px | white, 1px #d8d8d8 | 16px text |
| Info badge | 4px 8px | 4px | #146ef5 fill, white 12.8px text | Soft variant: white fill, blue text |
| Feature card | 32px | 8px | white, 1px #d8d8d8 | Dark variant #080808, white text |
| Pricing card | 32px | 8px | white, 1px #d8d8d8 | Same shell |
| Category card | 32px | 8px | purple #7a3dff, blue #3b89ff, orange #ff6b00, pink #ed52cb or green #00d722 | White text except green uses ink; 32px display |
| Hero band | 32px | 0 | white or #080808, 80px headline | Two variants |
| Content band | 32px | 0 | white, 44.8px heading | Repeating sections |
| Nav bar | 16px 32px | 0 | white, 14px medium links | Flat |
| Footer | 32px | 0 | white, #5a5a5a 14px text | Flat |

## Borrow and avoid
Borrow: small categorical accent palette on a black-and-white base; tracked uppercase eyebrows to open sections; square-ish 4px controls with rounder cards.
Avoid: the Webflow name, logo and WF Visual Sans; its exact accent-to-product mapping.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-ink: #080808;
  --color-ink-strong: #222222;
  --color-body: #5a5a5a;
  --color-mute: #898989;
  --color-canvas: #ffffff;
  --color-hairline: #d8d8d8;
  --color-info: #146ef5;
  --color-accent-purple: #7a3dff;
  --radius-sm: 4px;
  --radius-md: 8px;
  --space-lg: 16px;
  --space-3xl: 32px;
  --font-sans: "WF Visual Sans Variable", Inter, system-ui, sans-serif;
  --font-mono: "WFVisualSans-Mono", ui-monospace, monospace;
}
```
