# Miro design brief

> A playful collaboration-whiteboard site: canary-yellow brand moments on white, black pill buttons, and pastel tints borrowed from sticky notes.

## Identity
For teams brainstorming and planning together, so the voice is energetic and approachable. White canvas, medium-weight rounded type, and pastel panels (rose, teal, coral, orange, mint) echo the sticky notes on a real board. Real board mockups act as illustrations.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Primary / button | #1c1c1e | Black pill buttons, main text |
| Brand yellow | #ffd02f | Wordmark and highlight surfaces (#fcb900 deeper) |
| Brand blue | #4262ff | Blue CTA (#2a41b6 pressed) |
| Coral | #ff9999 | Pastel tint |
| Rose | #ffd8f4 | Pastel tint |
| Teal | #0fbcb0 | Accent, #c3faf5 light |
| Success | #00b473 | Positive status |
| Canvas | #ffffff | Page |
| Surface | #f7f8fa | Panels |
| Featured plan tint | #f5f3ff | Highlighted pricing card |
| Hairline | #e0e2e8 | Borders (#c7cad5 strong) |
| Deep ink / charcoal | #050038 / #2c2c34 | Dark headings, dark sections |
| Greys | #555a6a / #6b6f7e / #8e91a0 | Slate, steel, stone text |

## Type
Roobert PRO throughout.
- Hero 80px / 500 / 1.05; 60px / 1.1; 48px / 1.15; 36px / 1.2; 28px / 1.25
- Smaller headings 22px and 18px / 500
- Body 16px and 14px / 400 / 1.5, medium variants at 500
- Caption 13px; micro 12px; uppercase micro 11px / 600; stat 64px / 500
- Buttons 14px / 500.

## Shape and space
- Radii: 4, 6, 8, 12, 16, 20, 28, 32 and full; feature panels 32px.
- Spacing: 4, 8, 12, 16, 20, 24, 32, 40; sections 48-96, hero 120.
- Flat surfaces with hairline borders; colour tints replace shadows.

## Components
- Black pill primary button, white label, 12px 24px padding.
- Yellow pill and blue pill variants for special moments.
- Outline pill secondary and white-on-dark pill.
- Ghost button with 8px radius for toolbar actions.
- Pastel feature panels at 28-32px radius.
- Featured pricing card tinted lavender.

## Motion and density
- Motion is not specified.
- Medium density; large hero spacing then compact pricing tables.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | Roobert PRO | 80px / 1.05 | 500 | -2px |
| Display | Roobert PRO | 60px / 1.1 | 500 | -1.5px |
| Heading 1 | Roobert PRO | 48px / 1.15 | 500 | -1px |
| Heading 2 | Roobert PRO | 36px / 1.2 | 500 | -0.5px |
| Heading 3-5 | Roobert PRO | 28px / 1.25, 22px / 1.3, 18px / 1.4 | 500 | 0 |
| Stat | Roobert PRO | 64px / 1.1 | 500 | -1.5px |
| Body | Roobert PRO | 16px / 1.5 (14px small) | 400, medium 500 | 0 |
| Caption | Roobert PRO | 13px / 1.4 | 400 or 600 | 0 |
| Micro | Roobert PRO | 12px / 1.4 | 500 | 0 |
| Micro label | Roobert PRO | 11px / 1.4 | 600 | +0.5px, uppercase |
| Button | Roobert PRO | 14px / 1.3 | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 12px 24px | full | #1c1c1e, white label | Pressed #2c2c34; disabled #e0e2e8 fill with muted label |
| Yellow / blue button | 12px 24px | full | #ffd02f with ink label / #4262ff with white | Special moments |
| Secondary button | 12px 24px | full | transparent, 1px #c7cad5 | Ink label |
| On-dark button | 12px 24px | full | white, ink label | For dark bands |
| Ghost button | 8px 12px | 8px | transparent | Toolbar actions |
| Icon button | 36px circle | full | white, 1px hairline | |
| Text input | 44px; 12px 16px | 8px | white, 1px #c7cad5 | Focus: 2px blue border |
| Search field | 40px; 8px 16px | 8px | #f7f8fa, 1px hairline | Muted text |
| Pill tab | 8px 16px | full | white, hairline; active fills ink | 14px/500 |
| Card | 24px padding | 16px | white, 1px soft hairline | Flat |
| Feature panel | 32px padding | 28px | pastel tint (yellow, coral, teal, rose) | No border on tints |
| Pricing card | 32px padding | 16px | white, 1px hairline; featured #f5f3ff with 2px blue border | Enterprise card inverts to ink |
| Badge | 4px 10px | full | yellow or tint, 13px/600 | Discount tag 2px 6px at 6px radius |
| Whiteboard mockup | 0 padding | 16px | white, hairline, 0 12px 32px -4px at 8% | Card tier 0 4px 12px at 6%; hover tier 0 1px 2px at 4% |

## Borrow and avoid
Borrow:
- Pull a tint palette from the product's own artefacts (here sticky notes).
- Use black pills as primary on a colourful page for clear hierarchy.
- Keep headings at weight 500 for friendly confidence.

Avoid:
- Miro's yellow wordmark, name and logo.
- Using their sticky-note board imagery or Roobert font unlicensed.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-ink: #1c1c1e;
  --color-yellow: #ffd02f;
  --color-blue: #4262ff;
  --color-blue-pressed: #2a41b6;
  --color-coral: #ff9999;
  --color-rose: #ffd8f4;
  --color-teal: #0fbcb0;
  --color-canvas: #ffffff;
  --color-panel: #f7f8fa;
  --color-hairline: #e0e2e8;
  --color-featured-tint: #f5f3ff;
  --radius-field: 8px;
  --radius-card: 16px;
  --radius-panel: 32px;
  --space-4: 16px;
  --space-8: 32px;
  --space-hero: 120px;
  --shadow-mockup: 0 12px 32px -4px rgba(5, 0, 56, 0.08);
  --font-sans: "Roobert PRO", system-ui, sans-serif;
}
```
