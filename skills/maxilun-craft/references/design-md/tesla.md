# Tesla design brief

> A subtraction-first showroom: full-screen car photography, one electric blue button, and almost no interface decoration.

## Identity
The product is the content, so the UI nearly disappears. Each section fills a viewport with a single image and one message. There are no gradients, shadows or borders; blue appears only on the main purchase action. A frosted navigation floats over imagery.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Electric blue | #3E6AE1 | Primary button and promo text |
| White | #FFFFFF | Canvas, nav, secondary buttons |
| Light ash | #F4F4F4 | Alternate section surface |
| Carbon | #171A20 | Headings, nav text, dark overlays |
| Graphite | #393C41 | Body text |
| Pewter | #5C5E62 | Tertiary links |
| Silver | #8E8E8E | Placeholders and disabled |
| Dividers | #EEEEEE, #D0D1D2 | Light borders |
| Frosted nav | rgba(255,255,255,0.75) | Translucent bar on scroll |

## Type
- Universal Sans, split into Display (heroes) and Text (UI).
- Hero title 40px/500/line 48; model names 17px/500; promo line 22px/400.
- Nav, button and body text all 14px at 500 or 400, line 1.2 to 1.43.
- Tracking is normal; only weights 400 and 500; no uppercase.

## Shape and space
- Radius: 0 by default, 4px for buttons, about 12px for category cards.
- 8px base unit; about 16px gap between cards.
- Container nearly full width, about 1383px max.
- Each section is one viewport tall.

## Components
- Primary button: blue, white 14px/500 label, 4px radius, 40px minimum height, 3px transparent border reserved for focus animation.
- Secondary: white fill, carbon label, 32px minimum height.
- Hero carousel: dot indicators and edge arrows.
- Frosted nav floating over the hero.
- Category cards: roughly 2:1 landscape photos at 12px radius with a white label.
- Chat bar: "Ask a question" pinned to the bottom of the viewport.

## Motion and density
- A single 0.33s cubic-bezier timing for all state changes.
- Very low density; one message per screen.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero title | Universal Sans Display | 40px / 48px | 500 | normal |
| Promo line | Universal Sans Text | 22px / 20px | 400 | normal |
| Product name | Universal Sans Text | 17px / 20px | 500 | normal |
| Category label | Universal Sans Text | about 16px | 500 | normal |
| Nav item | Universal Sans Text | 14px / 16.8px | 500 | normal |
| Button label | Universal Sans Text | 14px / 16.8px | 500 | normal |
| Body | Universal Sans Text | 14px / 20px | 400 | normal |
| Sub-link | Universal Sans Text | 14px / 20px | 400 | normal |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | min 40px, 200px wide, 4px inner padding | 4px | #3E6AE1 fill, white 14px/500, 3px transparent border | Inset 2px ring animates on focus; blue darkens on hover |
| Secondary button | min 32px (40px beside primary) | 4px | white fill, #393C41 label | Same 0.33s transitions |
| Nav button | min 32px, 4px 16px | 4px | transparent, #171A20 label | Active: faint background |
| Text link | none | none | #5C5E62, 14px/400 | Hover underline via box-shadow, 0.33s cubic-bezier(0.5,0,0,0.75) |
| Top nav | wordmark, five buttons, three icons | 0 | transparent over hero; frosted rgba(255,255,255,0.75) or white on scroll | No shadow |
| Dropdown panel | full width | 0 | white, 3-column vehicle grid plus link column | No border or shadow |
| Vehicle card | none | 0 | transparent | Image, centered 17px name, two text links |
| Category card | about 2:1 landscape | 12px | full-bleed photo, white label top left | No overlay or shadow |
| Hero carousel | one viewport tall | 0 | image behind white text | Dot indicators and edge arrows |
| Chat bar | pinned bottom | unspecified | white, subtle border | Placeholder #8E8E8E |
| Dividers | n/a | n/a | #EEEEEE and #D0D1D2 | Light borders |

## Borrow and avoid
Borrow: reserve one chromatic color for the main purchase action; let full-bleed photography replace ornament; keep type to two weights.
Avoid: the Tesla wordmark, vehicle imagery and Universal Sans; the exact carousel and nav design.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-blue: #3e6ae1;
  --color-white: #ffffff;
  --color-ash: #f4f4f4;
  --color-carbon: #171a20;
  --color-graphite: #393c41;
  --color-pewter: #5c5e62;
  --color-silver: #8e8e8e;
  --color-line: #eeeeee;
  --color-frosted: rgba(255, 255, 255, 0.75);
  --radius-button: 4px;
  --radius-card: 12px;
  --space-unit: 8px;
  --space-card-gap: 16px;
  --size-button: 40px;
  --ease-state: 0.33s cubic-bezier(0.5, 0, 0, 0.75);
  --font-sans: "Universal Sans Text", -apple-system, Arial, sans-serif;
  --font-display: "Universal Sans Display", -apple-system, Arial, sans-serif;
}
```
