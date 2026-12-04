# Replicate design brief

> A cream-and-bone machine-learning playground with a hot orange-red accent, very large bold display type and code wells.

## Identity
It feels like a lab notebook crossed with a print magazine: warm paper surfaces, dark ink, monospace code panels and hand-drawn-looking diagrams. The orange-red is rationed to the hero band and primary actions, while giant headlines give the pages their character.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Orange-red | #ea2804 | Primary button, hero band, links |
| Pressed red | #c01f00 | Active primary |
| Glow / pink | #ff6a3d / #f4a8a0 | Hero gradient accents |
| Ink | #202020 | Headlines, dark button |
| Body | #3a3a3a | Paragraphs |
| Mute | #646464 / #8d8d8d | Secondary text |
| Canvas | #f9f7f3 | Page |
| Bone | #f3f0e8 | Alternate surface |
| Card | #ffffff | Cards, inputs |
| Deep black | #000000 | Footer and contrast bands |
| Hairline | rgba(32,32,32,0.12) | Borders |
| Success | #2b9a66 | Badges |

## Type
rb-freigeist-neue for display, basier-square for text, JetBrains Mono for code.
- 128px / 700 / -3px; 72px / -1.8px; 48px / -1px
- 30px display-medium at 600
- 38.4px, 24px, 20px headings in Basier at 600
- 18px, 16px, 14px body at 400; 16px and 14px buttons at 600
- 14px and 11px mono
Display is heavy and tightly tracked; body stays neutral.

## Shape and space
- Radii: 4, 6, 10 (cards), 16 (pricing), full for buttons and inputs.
- Spacing 2 to 48, 96px sections, 160px for large bands.
- Borders at 12% ink instead of shadows.

## Components
- Primary button: orange pill, 44px tall, 12x24 padding.
- Dark pill, outline pill (white fill) and ghost pill at 36px.
- Search-style input: pill, 44px, 12x20 padding.
- Hero band: orange field with 72px headline, 96x32 padding.
- Model card: white, 10px radius, 16px padding.
- Collection tile: 24px padding, 20-24px heading.
- Pricing tier: 16px radius, 32px padding; featured tier dark.

## Motion and density
- Moderate; big type and generous bands.
- Motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XXL | rb-freigeist-neue | 128/1.0 | 700 | -3px |
| Display XL | rb-freigeist-neue | 72/1.0 | 700 | -1.8px |
| Display L | rb-freigeist-neue | 48/1.0 | 700 | -1px |
| Display M | rb-freigeist-neue | 30/1.2 | 600 | -0.5px |
| Heading L | basier-square | 38.4/0.83 | 600 | -0.5px |
| Heading M / S | basier-square | 24/1.33 and 20/1.4 | 600 | -0.35px / -0.3px |
| Subtitle | rb-freigeist-neue | 18/1.56 | 600 | 0 |
| Body | basier-square | 18/1.56, 16/1.5, 14/1.43 | 400 | 0 |
| Button | basier-square | 16/1.0 and 14/1.0 | 600 | 0 |
| Caption | basier-square | 12/1.33 | 400 | 0 |
| Code | JetBrains Mono | 14/1.43 and 11/1.5 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 12px 24px, 44px tall | 9999px | #ea2804 fill, white text | Pressed #c01f00 |
| Dark button | 12px 24px, 44px tall | 9999px | #202020 fill, #fcfcfc text | Inverse |
| Outline button | 11px 23px, 44px tall | 9999px | white fill, ink text, hairline | Secondary |
| Ghost button | 8px 16px, 36px tall | 9999px | canvas fill | Compact |
| Icon button | 36px circle | 9999px | white | Round |
| Search input | 12px 20px, 44px tall | 9999px | white, rgba(32,32,32,0.12) border | 16px text |
| Hero band | 96px 32px | 0 | #ea2804, 72px headline, #fcfcfc text | Warm field with #ff6a3d glow |
| Model card | 16px | 10px | white | 16px body |
| Collection tile | 24px | 10px | #f9f7f3 | 24px heading |
| Pricing tier | 32px | 16px | white; featured #202020 with light text | Featured inverts |
| Code block | 24px | 10px | #202020, mono 14px | Tabs: #000000, 6px 12px, 4px radius, 11px mono |
| Status badge | 4px 10px | 9999px | #2b9a66, light text | 12px |
| Tag badge | 4px 10px | 9999px | #f9f7f3, ink text | 12px |
| Nav bar | 60px tall | 0 | #f9f7f3, 14px semibold | Sub-nav pill: white, 6px 14px |
| Footer | 64px 32px | 0 | #000000, light text | 14px |

## Borrow and avoid
Borrow: warm paper plus one hot accent; monospace wells beside magazine headlines; pill controls at a consistent 44px height.
Avoid: the Replicate name and logo; its custom typefaces and hand-drawn diagrams.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-accent: #ea2804;
  --color-accent-pressed: #c01f00;
  --color-glow: #ff6a3d;
  --color-ink: #202020;
  --color-body: #3a3a3a;
  --color-canvas: #f9f7f3;
  --color-bone: #f3f0e8;
  --color-card: #ffffff;
  --color-hairline: rgba(32, 32, 32, 0.12);
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 16px;
  --radius-pill: 9999px;
  --space-section: 96px;
  --font-display: "rb-freigeist-neue", system-ui, sans-serif;
  --font-text: "basier-square", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
}
```
