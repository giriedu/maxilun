# BMW M design brief

> A black, square-cornered motorsport stage: white uppercase headlines over full-bleed track photography, with a thin three-colour racing stripe as the only ornament.

## Identity
The page is built for people browsing performance cars, so the interface stays out of the way of the photography. Everything is hard-edged, high-contrast and engineered in tone: light-weight body copy, bold tracked capitals for labels and buttons. Colour is rationed to a short blue-blue-red stripe used on dividers and logo chrome.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #000000 | Page and nav background |
| Near-black soft | #0d0d0d | Spec cells |
| Card | #1a1a1a | Feature cards, inputs, icon buttons |
| Elevated | #262626 | Raised panels, strong hairlines |
| Hairline | #3c3c3c | Dividers and outlines |
| Ink | #ffffff | Headlines, button text |
| Body strong | #e6e6e6 | Emphasised copy |
| Body | #bbbbbb | Paragraphs, inactive tabs |
| Muted | #7e7e7e | Meta text |
| Stripe light blue | #0066b1 | First stripe segment |
| Stripe blue / brand blue | #1c69d4 | Second segment, links |
| Stripe red | #e22718 | Third segment |
| Warning / success | #f4b400 / #0fa336 | Status messages |

## Type
- BMW Type Next Latin throughout, with a Light cut for body.
- Display 80/700/1.0, 56/700/1.05, 40/700/1.1, 32/700/1.15.
- Titles 24/700 and 20/400; body 16/300/1.5 and 14/300.
- Buttons and eyebrow labels 14/700 with 1.5px tracking; nav 14/400 with 0.5px; captions 12 with 0.5px.
- Headlines and labels are uppercase; body stays sentence case and thin.

## Shape and space
- Radii: effectively none; 2 to 6px exists in tokens but cards, buttons and inputs are 0; circles for icon buttons only.
- Spacing steps 4, 8, 12, 16, 24, 40, 64; 96px between major bands.
- Separation by 1px dark hairlines and a 4px tri-colour stripe, not by shadow.
- Cards carry 24px padding; photography runs edge to edge.

## Components
- Primary button: black with white text, 48px high, 16x32 padding, square, white outline variant on photos.
- Top nav: 64px black bar, 14px regular links with slight tracking.
- Stripe divider: 4px tall, light blue, dark blue, red.
- Hero band: huge uppercase headline over a photo, 96px padding.
- Model and motorsport cards: photo first, 24px text block below, no radius.
- Category tabs: uppercase labels, active one brightens to white.
- Spec cell: soft black tile with 24px padding for numeric facts.
- Input: 48px, #1a1a1a fill, square.

## Motion and density
- Motion: not specified.
- Density is airy at the page level and tight inside spec grids.
- Carousels use small round arrow buttons on dark card fill.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display XL | BMW Type Next | 80px / 1.0 | 700 | 0, uppercase |
| Display L | BMW Type Next | 56px / 1.05 | 700 | 0, uppercase |
| Display M | BMW Type Next | 40px / 1.1 | 700 | 0, uppercase |
| Display S | BMW Type Next | 32px / 1.15 | 700 | 0, uppercase |
| Title | BMW Type Next | 24px / 1.3; 20px / 1.4; 18px / 1.4 | 700; 400; 400 | 0 |
| Label / eyebrow | BMW Type Next | 14px / 1.3 | 700 | 1.5px, uppercase |
| Body | BMW Type Next Light | 16px / 1.5; 14px / 1.5 | 300 | 0 |
| Button | BMW Type Next | 14px / 1 | 700 | 1.5px, uppercase |
| Nav link | BMW Type Next | 14px / 1.4 | 400 | 0.5px |
| Caption | BMW Type Next | 12px / 1.4 | 400 | 0.5px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 48px, 16px 32px | 0 | Black fill, white text, white outline on photos | Tracked caps 14px |
| Outline button | 48px, 16px 32px | 0 | Transparent, white text and border | For use over imagery |
| Icon / carousel button | 48px circle | full | #1a1a1a fill, white glyph | Only rounded element |
| Text link | none | 0 | White tracked caps, no fill | Underline optional |
| Top nav | 64px | 0 | Black, 14px links | Bar stays black over hero |
| Hero photo band | 96px padding | 0 | Black plus full-bleed photo | 80px uppercase head |
| Stripe divider | 4px tall | 0 | #0066b1, #1c69d4, #e22718 segments | Brand signature only |
| Feature / model card | 24px | 0 | #1a1a1a or black, photo above text | No shadow |
| Spec cell | 24px | 0 | #0d0d0d | Numeric fact tile |
| Category tab | 12px 0 | 0 | Transparent; #bbbbbb idle, white active | Uppercase 14px bold |
| Input | 48px, 12px 16px | 0 | #1a1a1a fill, white text | Square |
| CTA band | 80px padding | 0 | Black over photo | 40px uppercase head |
| Cookie / chat card | 24px | 0 | Black or #1a1a1a | 14px light body |
| Footer | 64px padding | 0 | Black, #bbbbbb 14px | Hairline #3c3c3c top |

## Borrow and avoid
Borrow: let one photographic layer carry emotion while chrome stays monochrome; use tracked caps for labels only; confine a signature colour to a hairline-thin device.
Avoid: the M stripe order and BMW wordmark or type; the car and track imagery.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-canvas: #000000;
  --color-card: #1a1a1a;
  --color-spec: #0d0d0d;
  --color-raised: #262626;
  --color-hairline: #3c3c3c;
  --color-ink: #ffffff;
  --color-body: #bbbbbb;
  --color-muted: #7e7e7e;
  --color-stripe-a: #0066b1;
  --color-stripe-b: #1c69d4;
  --color-stripe-c: #e22718;
  --radius-none: 0;
  --radius-round: 9999px;
  --space-card: 24px;
  --space-band: 96px;
  --font-sans: "BMW Type Next", sans-serif;
  --font-light: "BMW Type Next Light", sans-serif;
}
```
