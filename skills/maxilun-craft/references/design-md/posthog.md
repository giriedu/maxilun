# PostHog design brief

> A playful developer-tools site on warm cream, with olive-charcoal type, an amber button and hand-drawn hedgehog mascots in the margins.

## Identity
Reads like a friendly engineering blog rather than enterprise software. Neutrals lean olive instead of blue-grey, headlines are heavy, and illustrated mascots appear like sketchbook doodles. Color is sparse and mostly in the amber action.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Amber | #f7a501 | Primary button (pressed #dd9001, active #b17816) |
| Ink | #23251d | Headlines, button label, dark surface |
| Body | #4d4f46 | Paragraphs |
| Charcoal / muted | #33342d / #6c6e63 | Secondary text steps |
| Pale greys | #9b9c92, #b6b7af | Disabled and faint text |
| Canvas | #eeefe9 | Page |
| Soft surface | #e5e7e0 | Bands |
| Card / doc | #ffffff / #fcfcfa | Cards, documentation |
| Hairlines | #bfc1b7, #dcdfd2 | Borders |
| Links | #1d4ed8, #1078a3 | Link blue and teal |
| Tag accents | blue #2c84e0, red #cd4239, green #2c8c66, purple #7c44a6 (each with a pale tint) | Category chips |
| Focus ring | rgba(59,130,246,0.5) | Keyboard focus |

## Type
- IBM Plex Sans Variable throughout; Source Code Pro or system mono for code.
- Display 36px/700; 24px/800/-0.6px; headings 21/-0.5, 20, 18 (700, one uppercase variant).
- Body 16 and 15px at 400, strong at 600; 14px/500.
- Button 14px/700; small 13px/500. Captions 12px/600 to 700 uppercase.
Heavy headings with occasional uppercase labels.

## Shape and space
- Radius: 2, 4, 6 (buttons and inputs), 8, full.
- Spacing 2, 4, 8, 12, 16, 24, 32 and 80px sections.
- Flat, border-led surfaces.

## Components
- Primary button: amber, ink bold label, 6px radius, 40px tall, 8x16 padding.
- Secondary button: same size, outlined.
- Text input: 36px tall, 8x12 padding, 6px radius, with a blue focus state.
- Badges: square uppercase labels and a pill promo badge (2x8 padding).
- Mascot illustrations placed alongside content.

## Motion and density
- Not specified.
- Moderate; relaxed but information-rich.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | IBM Plex Sans Variable | 36px / 1.5 | 700 | 0 |
| Display L | IBM Plex Sans Variable | 24px / 1.33 | 800 | -0.6px |
| Heading | IBM Plex Sans Variable | 21px / 1.4, 20px / 1.4, 18px / 1.5 | 700 | -0.5px on 21 |
| Heading caps | IBM Plex Sans Variable | 18px / 1.5 | 700 | uppercase |
| Body | IBM Plex Sans Variable | 16px / 1.5, 15px / 1.71 | 400 (strong 600) | 0 |
| Small UI | IBM Plex Sans Variable | 14px / 1.43 | 500 | 0 |
| Button | IBM Plex Sans Variable | 14px / 1.5 and 13px | 700 and 500 | 0 |
| Caption caps | IBM Plex Sans Variable | 12px / 1.33 | 600-700 | uppercase |
| Code | Source Code Pro, ui-monospace | 14px / 1.43 | 400-500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 40px, 8px 16px | 6px | #f7a501 fill, #23251d 14px/700 | Pressed #dd9001; active #b17816 |
| Secondary button | 40px, 8px 16px | 6px | #e5e7e0 fill, ink label | Outlined variant |
| Tertiary button | 8px 12px | 6px | transparent | Text only |
| Text input | 36px, 8px 12px | 6px | white | Focus ring rgba(59,130,246,0.5) |
| Product and doc card | 24px | 6px | white or #fcfcfa | Doc variant for reading |
| Feature tile | 20px | 6px | white | 18px/600 title |
| Pricing tier | 32px | 6px | white | 16px body |
| Product tab | 8px 12px | 6px | transparent; active white | 16px/600 |
| Pill tab | 6px 14px | full | transparent; active ink with white text | 13px/500 |
| Promo badge | 2px 8px | full | #dceaf6, link blue text | 12px caps |
| Tip banner | 16px 20px | 6px | pale blue, green, red or purple tint | Tints #dceaf6, #d9eddf, #f7d6d3, #e7d8ee |
| Code block | 16px 20px | 6px | #23251d, white text | Inline code: #e5e7e0, 2px 6px, 2px radius |
| Primary nav | 56px | 0 | canvas #eeefe9 | Sub-nav strip 40px on #e5e7e0 |
| Doc sidebar | 240px wide | 0 | canvas | 14px/500 |

## Borrow and avoid
Borrow: warm olive-tinted neutrals in place of cool grey; one amber action color with dark text; let illustration add character to a technical product.
Avoid: the hedgehog mascot and PostHog name; their copy tone and drawn artwork.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-amber: #f7a501;
  --color-amber-pressed: #dd9001;
  --color-ink: #23251d;
  --color-body: #4d4f46;
  --color-muted: #6c6e63;
  --color-canvas: #eeefe9;
  --color-band: #e5e7e0;
  --color-card: #ffffff;
  --color-line: #bfc1b7;
  --color-link: #1d4ed8;
  --color-focus: rgba(59, 130, 246, 0.5);
  --radius-control: 6px;
  --space-2: 8px;
  --space-4: 16px;
  --space-6: 24px;
  --space-section: 80px;
  --font-sans: "IBM Plex Sans Variable", system-ui, sans-serif;
  --font-mono: "Source Code Pro", ui-monospace, monospace;
}
```
