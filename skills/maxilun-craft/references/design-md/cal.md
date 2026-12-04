# Cal.com design brief

> A bright scheduling-software site where a black button, a custom geometric display face and real product fragments inside soft cards do the branding.

## Identity
Friendly, modern SaaS for people booking time. The page is mostly white with generous air; color is almost absent, so the headline typeface and the embedded product UI carry the personality. A near-black footer closes long scrolls.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Primary / ink | #111111 | Main buttons, headlines |
| Pressed primary | #242424 | Active button |
| Body | #374151 | Paragraph text |
| Muted | #6b7280 | Secondary text (softer: #898989) |
| Hairline | #e5e7eb | Borders (lighter: #f3f4f6) |
| Canvas | #ffffff | Page |
| Soft surfaces | #f8f9fa, #f5f5f5 | Alternate bands, feature cards |
| Dark band | #101010 (raised #1a1a1a) | Footer, featured pricing tier |
| Dark muted text | #a1a1aa | Copy on dark |
| Info blue | #3b82f6 | Occasional accent |
| Success / warning / error | #10b981 / #f59e0b / #ef4444 | State colors |
| Badge tints | #fb923c, #ec4899, #8b5cf6, #34d399 | Small category badges |

## Type
- Display: Cal Sans (Inter fallback) 600; 64px/1.05/-2px, 48/1.1/-1.5, 36/1.15/-1, 28/1.2/-0.5.
- Titles: Inter 600 at 22, 18, 16px.
- Body: Inter 400 at 16px/1.5 and 14px/1.5; caption 13px/500.
- Code: JetBrains Mono 14px.
- Buttons and nav links are 14px, 600 and 500.
Tracking tightens progressively as display sizes grow.

## Shape and space
- Radius: 4, 6, 8 (buttons, inputs), 12 (cards), 16 (large mockups), pill.
- Spacing: 4, 8, 12, 16, 24, 32, 48, with 96px between sections.
- Borders and fills separate surfaces; shadows are not a feature.

## Components
- Primary button: #111 fill, white 14px/600 label, 8px radius, 40px tall, 12x20 padding. Secondary is white with ink text.
- Circular icon button: 36px.
- Top nav: 64px high; a pill group on a soft grey tray holds the links.
- Feature card: #f5f5f5, 12px radius, 32px padding; icon card is white at 24px padding.
- Pricing tier: white card, 32px padding; the featured tier flips to the dark surface with white text.
- Hero mockup: product screenshot card at 16px radius.
- Testimonial card: soft grey, 24px padding.

## Motion and density
- Not specified.
- Airy: 96px section padding, few elements per band.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | Cal Sans, Inter fallback | 64px / 1.05 | 600 | -2px |
| Display L | Cal Sans | 48px / 1.1 | 600 | -1.5px |
| Display M | Cal Sans | 36px / 1.15 | 600 | -1px |
| Display S | Cal Sans | 28px / 1.2 | 600 | -0.5px |
| Title L / M / S | Inter | 22px / 1.3, 18px / 1.4, 16px / 1.4 | 600 | -0.3px on 22, else 0 |
| Body | Inter | 16px / 1.5 and 14px / 1.5 | 400 | 0 |
| Caption | Inter | 13px / 1.4 | 500 | 0 |
| Button / nav link | Inter | 14px | 600 / 500 | 0 |
| Code | JetBrains Mono | 14px / 1.5 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 40px, 12px 20px | 8px | #111 fill, white label | Pressed #242424; disabled #e5e7eb fill, muted text |
| Secondary button | 40px, 12px 20px | 8px | white fill, ink label | Hairline border |
| Icon button | 36px circle | full | white | Ink glyph |
| Text input | 40px, 10px 14px | 8px | white, hairline border | Focus ring |
| Top nav | 64px | none | white | 14px/500 links |
| Nav pill group | 6px | pill | #f8f9fa tray | Active tab turns white |
| Category tab | 8px 14px | 8px | transparent, muted text | Active: white fill, ink text |
| Feature card | 32px | 12px | #f5f5f5, no shadow | 18px title |
| Icon card | 24px | 12px | white | 16px title |
| Pricing tier | 32px | 12px | white; featured #101010 with white text | Featured marks recommended |
| Hero mockup card | n/a | 16px | white, product screenshot | In-card product UI |
| Testimonial card | 24px | 12px | #f5f5f5 | 16px body |
| Badge | 4px 12px | pill | #f5f5f5, 13px | Tinted variants for categories |
| CTA band | 48px | 12px | #f5f5f5 | 28px display line |
| Footer | 64px | none | #101010, #a1a1aa text | 14px body |

## Borrow and avoid
Borrow: let a single display typeface and real product UI replace decorative color; flip one card to dark to mark the recommended option; use a pill-shaped nav tray.
Avoid: the Cal Sans typeface file and the Cal wordmark; their exact screenshots and calendar mockups.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-primary: #111111;
  --color-primary-pressed: #242424;
  --color-body: #374151;
  --color-muted: #6b7280;
  --color-line: #e5e7eb;
  --color-canvas: #ffffff;
  --color-soft: #f5f5f5;
  --color-dark: #101010;
  --color-dark-text: #a1a1aa;
  --color-info: #3b82f6;
  --radius-control: 8px;
  --radius-card: 12px;
  --radius-mockup: 16px;
  --space-section: 96px;
  --space-card: 32px;
  --font-display: "Cal Sans", Inter, sans-serif;
  --font-sans: Inter, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
}
```
