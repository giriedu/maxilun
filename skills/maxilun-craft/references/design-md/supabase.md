# Supabase design brief

> A near-monochrome white and charcoal developer site where emerald green is the only colour event, set around dense product mockups.

## Identity
Supabase wants to look quiet and technical. Chrome is minimal, type is a round humanist sans at medium weight, and everything except the main button stays black, white or grey. Product screenshots and code are composited above the hero fold, and dark charcoal cards appear when the page needs contrast.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Emerald primary | #3ecf8e | Primary button, tags |
| Emerald deep | #24b47e | Pressed |
| Emerald soft | #4ade80 | Lighter tint |
| Ink | #171717 | Headlines, text on green |
| Mute | #707070 | Secondary text |
| Faint | #9a9a9a / #b2b2b2 | Tertiary text |
| Canvas | #ffffff | Page |
| Canvas soft | #fafafa | Soft tags, alt bands |
| Night | #1c1c1c | Dark cards, code blocks |
| Night soft | #202020 | Dark variant |
| Hairline | #dfdfdf | Borders; #ededed lighter |
| Accent set | #6b01c2, #ffdb13, #ff2201, #c7007e, #054cff | Illustration and badge colours |

## Type
- Circular with Helvetica Neue fallback; system monospace for code.
- Display 64/500/1.1 (-1.92px), 48 (-1.44px), 36 (-0.72px), 28 (-0.42px).
- Headings 22 and 18 at 500; body 18/1.55 and 16/1.5.
- Buttons 14/500; caption 13; micro 12; code 14/1.5.
- Tracking tightens proportionally with display size.

## Shape and space
- Radii: 4, 6 (buttons, inputs, code blocks), 8, 12 (cards), 16, full for tags.
- Spacing 2, 4, 8, 12, 16, 24, 32, 64.
- Cards carry 32px padding; footer 64x24; nav 16x24.
- Flat with hairline borders; no shadow system specified.

## Components
- Green button: 6px radius, 8x16 padding, near-black label.
- Outline secondary on white; charcoal button variant on dark.
- Light feature card and dark feature card, 12px radius.
- Pricing card: white, with a dark featured version.
- Code block: night fill, 6px radius, 16px padding.
- Pill tags: green or soft grey, 2x8 padding.
- Link button: inline text link without fill.
- Input: 6px radius, 8x12 padding.

## Motion and density
- Motion: not specified.
- Moderately dense because screenshots and code appear large and early.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display XXL | Circular | 64px / 1.1 | 500 | -1.92px |
| Display XL | Circular | 48px / 1.1 | 500 | -1.44px |
| Display L | Circular | 36px / 1.15 | 500 | -0.72px |
| Display M | Circular | 28px / 1.2 | 500 | -0.42px |
| Heading | Circular | 22px / 1.2; 18px / 1.4 | 500 | 0 |
| Body | Circular | 18px / 1.55; 16px / 1.5 | 400 | 0 |
| Button | Circular | 14px / 1.0 | 500 | 0 |
| Caption / micro | Circular | 13px / 1.45; 12px / 1.45 | 400 | 0 |
| Code | ui-monospace stack | 14px / 1.5 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 8px 16px | 6px | #3ecf8e, #171717 text | Pressed #24b47e |
| Secondary button | 8px 16px | 6px | White, ink text, hairline border | |
| Dark-side button | 8px 16px | 6px | #1c1c1c, white text | |
| Link button | 0 | 4px | Ink text, no fill | |
| Text input | 8px 12px | 6px | White, #dfdfdf border | |
| Light feature card | 32px | 12px | White, hairline | |
| Pricing card | 32px | 12px | White; featured #1c1c1c with white text | |
| Dark feature card | 32px | 12px | #1c1c1c, white text | Alternates with light cards |
| Code block | 16px | 6px | #1c1c1c, mono 14px, white text | |
| Green tag | 2px 8px | full | #3ecf8e, 12px text | |
| Soft tag | 2px 8px | full | #fafafa, 12px text | |
| Nav bar | 16px 24px | 4px | White, ink 16px | |
| Footer | 64px 24px | 4px | White, #707070 13px | |

## Borrow and avoid
Borrow: let one hue mark the primary action; lead with real product UI; alternate light and charcoal cards for rhythm.
Avoid: the bolt logo and Supabase name; Circular typeface and green hero lockups.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #3ecf8e;
  --color-action-pressed: #24b47e;
  --color-ink: #171717;
  --color-ink-mute: #707070;
  --color-canvas: #ffffff;
  --color-soft: #fafafa;
  --color-night: #1c1c1c;
  --color-hairline: #dfdfdf;
  --color-hairline-strong: #c7c7c7;
  --radius-control: 6px;
  --radius-card: 12px;
  --space-card: 32px;
  --space-footer: 64px;
  --font-sans: Circular, "Helvetica Neue", Helvetica, Arial, sans-serif;
  --font-mono: ui-monospace, Menlo, Monaco, Consolas, monospace;
}
```
