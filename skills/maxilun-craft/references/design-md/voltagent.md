# VoltAgent design brief

> A relentlessly dark developer page with one electric green accent, code-editor mockups in the hero and a tidy grid of bordered cards that reads like docs.

## Identity
Built for engineers who build AI agents. The page behaves like a documentation site with a marketing coat: near-black everywhere, thin warm-grey outlines, small mono-style eyebrows, and a glowing green reserved for actions and highlights. Code mockups carry the proof.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Green primary | #00d992 | Primary button, highlights, divider band |
| Green soft | #2fd6a1 | Lighter tone |
| Green deep | #10b981 | Deep variant |
| Text on green | #101010 | Label on primary button |
| Canvas | #101010 | Page background |
| Canvas soft | #1a1a1a | Inputs, chips, pricing tiers |
| Ink | #f2f2f2 | Headings |
| Pure white | #ffffff | Strong ink, featured tier |
| Body | #bdbdbd | Paragraph text |
| Mute | #8b949e | Secondary text |
| Hairline | #3d3a39 | Card borders |
| Hairline soft | #b8b3b0 | Lighter rule |

## Type
- Inter with system fallbacks; SFMono-Regular, Menlo for code.
- Display 60/400/60px (-0.65px), 36/400/40 (-0.9px), 24/700, 20/600.
- Body 18/28, 16/26, 14/20; strong variants at 600.
- Mono-style eyebrow 14/600 with 2.52px tracking; uppercase eyebrow 18/600.
- Code 13/400, strong 13 at weight 550.
- Buttons 16/600.

## Shape and space
- Radii: 4, 6 (buttons, inputs), 8 (cards), pill for tags.
- Spacing 2, 4, 8, 12, 16, 20, 24, 32, 40, 48, 64.
- Bands pad 48 vertical, 32 horizontal; feature cards 24 or 20.
- Borders, not shadows, define cards.

## Components
- Green primary button: 6px radius, 16x24 padding.
- Outline button on dark and ghost green variant.
- Pill tag: 8x16 padding.
- Feature card: 8px radius, hairline border, 24px padding; an emphasised card uses 20px.
- Code mockup: same card shell, holds an editor screenshot.
- Inline code chip: soft dark fill, 6px radius.
- Green divider band between sections.
- Input: soft dark fill, 6px radius, 16x24 padding.
- Nav: dark bar, 16x32 padding.

## Motion and density
- Motion: not specified.
- Dense card grid and tight code, with generous 48px band spacing.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display XL | Inter | 60px / 60px | 400 | -0.65px |
| Display L | Inter | 36px / 40px | 400 | -0.9px |
| Display M | Inter | 24px / 32px | 700 | -0.6px |
| Display S | Inter | 20px / 28px | 600 | 0 |
| Eyebrow | Inter | 14px / 20px; 18px / 28px | 600 | 2.52px; 0.45px, uppercase |
| Body | Inter | 18px / 28px; 16px / 26px; 14px / 20px | 400 (600 strong) | 0 |
| Button | Inter | 16px / 24px | 600 | 0 |
| Caption | Inter | 12px / 16px | 400 or 500 | 0 |
| Code | SFMono / Menlo | 13px / 18px | 400 (550 strong) | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 12px 16px | 6px | #00d992, #101010 text | 16px 600 |
| Outline button | 12px 16px | 6px | Canvas, 1px #3d3a39, light text | |
| Ghost green button | 12px 16px | 6px | Canvas, #2fd6a1 text | |
| Pill tag button | 4px 12px | full | Canvas, 1px #3d3a39 | 14px |
| Text input | 12px 16px | 6px | #1a1a1a, 1px #3d3a39 | 14px text |
| Feature card | 24px | 8px | #101010, 1px #3d3a39 | Emphasised variant 20px padding |
| Code mockup | 20px | 8px | #101010, 1px #3d3a39, mono 13px | Hero visual |
| Inline code chip | 2px 8px | 6px | #1a1a1a, #f5f6f7 text | |
| Nav bar | 12px 32px | 0 | #101010, #bdbdbd 14px links | |
| Hero / content band | 48px 32px | 0 | #101010 | 60px or 36px head |
| Green divider | 1px | 0 | #00d992 rule | Between bands |
| Footer | 40px 32px | 0 | #101010, #bdbdbd 14px | |

## Borrow and avoid
Borrow: confine a single glowing hue to actions on a near-black ground; treat features as documentation-style bordered tiles; use code as the hero visual.
Avoid: the VoltAgent bolt logo and name; the exact green hero lockup.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #00d992;
  --color-action-soft: #2fd6a1;
  --color-on-action: #101010;
  --color-canvas: #101010;
  --color-canvas-soft: #1a1a1a;
  --color-ink: #f2f2f2;
  --color-body: #bdbdbd;
  --color-mute: #8b949e;
  --color-hairline: #3d3a39;
  --radius-control: 6px;
  --radius-card: 8px;
  --space-card: 24px;
  --space-band: 48px;
  --font-sans: Inter, system-ui, sans-serif;
  --font-mono: SFMono-Regular, Menlo, Monaco, Consolas, monospace;
  --font-size-hero: 60px;
}
```
