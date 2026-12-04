# Pinterest design brief

> A warm, image-first discovery interface: cream-tinted neutrals, one vivid red for actions, rounded buttons and circular controls floating on photos.

## Identity
Meant for browsing inspiration, so the interface steps back and lets pictures fill the grid. Neutrals lean warm and slightly olive rather than blue-grey. A single saturated red marks the primary action, and secondary controls are quiet beige or white pills over images.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Action red | #e60023 | Primary buttons (#cc001f pressed) |
| Ink | #000000 | Headings |
| Soft ink | #211922 | Warm near-black text |
| Body | #33332e | Paragraphs |
| Mute / ash | #62625b / #91918c | Secondary text |
| Stone | #c8c8c1 | Strong dividers, pressed secondary |
| Canvas | #ffffff | Page |
| Card surface | #f6f6f3 | Search bar, icon buttons |
| Secondary button | #e5e5e0 | Beige secondary fill |
| Hairline | #dadad3 | Borders |
| Dark surface | #262622 | Dark bands |
| Focus ring | #435ee5 | Keyboard focus |
| Purple / success / error | #7e238b / #103c25 / #9e0a0a | Accents and states |

## Type
Pin Sans only.
- Display 70px / 600 / 1.1; 44px / 700 / 1.15
- Headings 28px / 700, 22px / 600, 18px / 600
- Body 16px / 400 / 1.4; strong 16px / 600; small 14px
- Caption 12px; buttons 14px / 700, small buttons 12px / 700.
- Headings are bold and compact; no tracking tricks.

## Shape and space
- Radii: 8, 16, 32 and full; buttons 16px, search and chips pills.
- Spacing: 4, 6, 8, 12, 16, 24, 32; section gap 64.
- Mostly flat; elevation via warm surface tints and photography.

## Components
- Primary button: red, white 14px/700 label, 16px radius.
- Secondary: beige fill with black text; tertiary: transparent.
- Circular icon button: 40px, #f6f6f3 fill.
- Pill buttons that sit over images in white.
- Pill search bar on #f6f6f3.
- Masonry pin grid with rounded media tiles.
- Focus uses a blue outer ring with a white inner ring.

## Motion and density
- Motion is not specified.
- Dense masonry grid in the feed; generous space on landing sections.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | Pin Sans | 70px / 1.1 | 600 | -1.2px |
| Display small | Pin Sans | 44px / 1.15 | 700 | -0.8px |
| Heading XL | Pin Sans | 28px / 1.2 | 700 | -1.2px |
| Heading L | Pin Sans | 22px / 1.25 | 600 | 0 |
| Heading M | Pin Sans | 18px / 1.3 | 600 | 0 |
| Body | Pin Sans | 16px / 1.4 | 400 (600 strong) | 0 |
| Small body | Pin Sans | 14px / 1.4 | 400 (700 strong) | 0 |
| Caption | Pin Sans | 12px / 1.5 | 500 or 400 | 0 |
| Button | Pin Sans | 14px / 1.0 | 700 | 0 |
| Small button | Pin Sans | 12px / 1.0 | 700 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 40px; 6px 14px | 16px | #e60023, white 14px/700 label | Pressed #cc001f |
| Secondary button | 40px; 6px 14px | 16px | #e5e5e0, black label | Pressed #c8c8c1 |
| Tertiary button | 6px 14px | 16px | transparent, ink | |
| Icon button | 40px circle | full | #f6f6f3, ink glyph | Disabled uses ash text |
| Overlay pill | 8px 14px (12px/700 variant 6px 12px) | full | white, ink label | Sits over photos |
| Search bar | 48px; 11px 15px | full | #f6f6f3, 16px text | Turns white on focus |
| Text input | 44px; 11px 15px | 16px | white, hairline | Focus: blue outer ring plus white inner ring |
| Pin card | 0 padding | 16px (32px large) | #f6f6f3 behind media | Masonry columns |
| Filter chip | 8px 16px | full | #f6f6f3; active ink fill with white text | 14px/700 |
| Category tile | 16px padding | 16px | #f6f6f3 | 16px/600 |
| Feature card | 32px padding | 16px | white or #f6f6f3 | 28px/700 heading |
| Modal | 32px padding | 32px | white | |
| Nav bar | 64px tall | none | white | 16px/600 links |
| Dark strip | 48px 32px | none | #262622 | White 28px/700 |

## Borrow and avoid
Borrow:
- Tint neutrals warm so photography sits comfortably.
- Use a double (white inner, blue outer) focus ring for visibility on images.
- Keep secondary controls pale so the one red action stays clear.

Avoid:
- Pinterest's red P logo, name and Pin Sans font.
- Copying their masonry feed layout or user imagery.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #e60023;
  --color-action-pressed: #cc001f;
  --color-ink: #000000;
  --color-ink-warm: #211922;
  --color-body: #33332e;
  --color-muted: #62625b;
  --color-canvas: #ffffff;
  --color-surface: #f6f6f3;
  --color-secondary: #e5e5e0;
  --color-hairline: #dadad3;
  --color-focus: #435ee5;
  --radius-control: 16px;
  --radius-tile: 32px;
  --radius-pill: 9999px;
  --space-2: 8px;
  --space-4: 16px;
  --space-section: 64px;
  --font-sans: "Pin Sans", system-ui, sans-serif;
}
```
