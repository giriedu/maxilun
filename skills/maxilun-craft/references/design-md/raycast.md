# Raycast design brief

> A near-black launcher-style page where a command-palette mockup is the hero and the only bright thing is a flat white button.

## Identity
The marketing site is built to look like an enlarged screenshot of the product itself. Dark panels with faint white outlines, keycap chips and list rows stand in for decoration. Inter with its stylistic set switched on handles all text, and a red-to-crimson stripe provides the single dramatic gesture in the hero.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| White primary | #ffffff | Primary button fill |
| Primary pressed | #e8e8e8 | Active state |
| Button text | #18191a | Text on white button |
| Canvas | #07080a | Page background |
| Surface | #0d0d0d | Cards |
| Elevated | #101111 | Inputs, tertiary buttons, featured tier |
| Card | #121212 | Active rows, keycaps, icon tiles |
| Ink | #f4f4f6 | Headlines |
| Body | #cdcdcd | Paragraphs |
| Mute | #9c9c9d | Secondary text |
| Hairline | #242728 | Borders; rgba(255,255,255,.08) softer |
| Blue / red / green / yellow | #57c1ff / #ff6161 / #59d499 / #ffc533 | Badges and status, each with a 15% tint |
| Hero stripe | #ff5757 to #a1131a | Red gradient band |

## Type
- Inter with calt, kern, liga and ss03 on.
- Hero 64/600/1.1; large display 56/500 with 0.2px tracking.
- Headings 24, 22, 20, 18 at 500.
- Body 18, 16, 14 at 400 with 1.6 line-height; captions 13 and 12 with slight positive tracking.
- Buttons 14/500; links 16/500 with 0.3px.

## Shape and space
- Radii: 4 (keycaps, badges), 6 (palette rows), 8 (buttons, inputs, small cards), 10 to 16 (large cards), pill for tabs.
- Spacing 2, 4, 8, 12, 16, 24, 32; sections 96px.
- Layered by near-black steps and white hairlines at 8 or 16 percent alpha.
- Nav 56px.

## Components
- White primary button: 36px tall, 8x16 padding, 8px radius.
- Secondary: transparent outline; tertiary: elevated dark fill.
- Command palette card: surface fill, 10px radius, rows 6x10 with active row lighter.
- Keycap: 20px tall chip with 1x6 padding.
- Pill tab: 4x10 padding, active fills elevated.
- Store extension card: 16px padding; app icon tiles 48 or 64px.
- Feature and pricing cards: 24px padding, featured one on elevated.
- Store search bar: 44px.

## Motion and density
- Motion: not specified.
- Medium-dense chrome inside mockups, spacious around them.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display XL | Inter (ss03 on) | 64px / 1.1 | 600 | 0 |
| Display L | Inter | 56px / 1.17 | 500 | 0.2px |
| Heading XL / L | Inter | 24px / 1.6; 22px / 1.15 | 500 | 0.2px; 0 |
| Heading M / S | Inter | 20px / 1.4; 18px / 1.4 | 500 | 0.2px |
| Body L / body | Inter | 18px / 1.6; 16px / 1.6 | 400 | 0 |
| Body strong | Inter | 16px / 1.4 | 500 | 0.2px |
| Small body | Inter | 14px / 1.6 | 400 (500 strong) | 0 or 0.2px |
| Caption | Inter | 13px / 1.4; 12px / 1.5 | 400 | 0.1px; 0.4px |
| Link | Inter | 16px / 1.4 | 500 | 0.3px |
| Button | Inter | 14px / 1.6 | 500 | 0.2px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 36px, 8px 16px | 8px | #ffffff, black text | Pressed #e8e8e8; only white-filled element |
| Secondary button | 36px, 8px 16px | 8px | Transparent, hairline | |
| Tertiary button | 36px, 8px 16px | 8px | #101111 | Disabled text #6a6b6c |
| Install button | 6px 14px | 8px | Transparent, hairline | |
| Text input | 36px, 8px 12px | 8px | #101111, hairline | Focus brightens border |
| Store search bar | 44px, 10px 16px | 8px | #101111 | |
| Command row | 6px 10px | 6px | Transparent; active #121212 | |
| Pill tab | 4px 10px | full | Transparent; active #101111 | 14px |
| Badge | 2px 6px / 2px 8px | 4px | #101111 muted; or tinted accent at 15% alpha | 12px |
| Keycap | 20px, 1px 6px | 4px | #121212 | 13px |
| Command palette card | 0 | 10px | #0d0d0d, hairline | Hero mockup |
| Feature / pricing card | 24px | 10px | #0d0d0d; featured #101111 | 1px rgba white 8% border |
| Extension card | 16px | 8px | #0d0d0d | |

## Borrow and avoid
Borrow: build the hero from the real product UI; use translucent white hairlines for dark depth; give only one element a pure-white fill.
Avoid: Raycast name, logo and icon set; the red stripe hero and the store content.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-canvas: #07080a;
  --color-surface: #0d0d0d;
  --color-raised: #101111;
  --color-card: #121212;
  --color-ink: #f4f4f6;
  --color-body: #cdcdcd;
  --color-mute: #9c9c9d;
  --color-hairline: rgba(255, 255, 255, 0.08);
  --color-hairline-strong: rgba(255, 255, 255, 0.16);
  --color-cta: #ffffff;
  --color-accent-blue: #57c1ff;
  --color-accent-green: #59d499;
  --radius-control: 8px;
  --radius-card: 10px;
  --space-card: 24px;
  --space-section: 96px;
  --font-ui: Inter, system-ui, sans-serif;
}
```
