# Figma design brief

> A strictly black-and-white editorial page with pill buttons, broken up by huge pastel colour blocks that act like sticky notes on a clean desk.

## Identity
Positions a design tool as serious yet playful. The chrome, headings, footer and primary button are pure black on white; each story section then switches the whole viewport to a lime, lilac, cream, mint, pink, coral or navy panel. Contrast between neutral frame and flat colour is what makes the blocks feel intentional. No shadows or gradients are used.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Ink / primary | #000000 | Text, primary button |
| Canvas | #ffffff | Page ground |
| Soft surface | #f7f7f5 | Template cards, icon buttons |
| Rule | #e6e6e6 | Card strokes |
| Faint rule | #f1f1f1 | Row separators |
| Lime | #dceeb1 | Colour block |
| Lilac | #c5b0f4 | Colour block |
| Cream | #f4ecd6 | Colour block |
| Pink / mint | #efd4d4 / #c8e6cd | Colour blocks |
| Coral | #f3c9b6 | Colour block |
| Navy | #1f1d3d | Dark colour block |
| Magenta | #ff3d8b | Rare promo button |
| Success | #1ea64a | Positive state |

## Type
figmaSans (variable) with figmaMono for labels; weights move in small steps (320 to 540).
- Display 86/1.0 at weight 340 (-1.72px) and 64/1.1 (-0.96px).
- Headline 26px at 540; card title 24px at 700.
- Body 20, 18, 16px at 320 to 330, line-height about 1.4.
- Buttons and links 20px at 480.
- Mono eyebrow 18px, uppercase, +0.54px; caption 12px mono, +0.6px.

## Shape and space
- Radius: 2, 6, 8 (inputs, cards), 24 and 32 (colour blocks), pill 50px, full.
- Spacing: 4, 8, 12, 16, 24, 32, 48px; 96px between sections.
- Colour blocks have 48px inner padding and span the content width.
- Cards use 1px strokes instead of shadows.

## Components
- Primary button: black pill, white label, padding 10x20.
- Secondary button: white pill, no border, slightly asymmetric padding to centre the label optically.
- Round 40px icon buttons in soft grey, with a translucent-white version on dark.
- Pricing tabs as pills; pricing cards at 24px radius with a hairline stroke.
- Input: 8px radius, padding 12x14.
- Template card and feature tile on soft grey.

## Motion and density
- Motion not specified.
- Generous spacing; tight line-heights only at display sizes.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | figmaSans | 86/1.0 | 340 | -1.72px |
| Display L | figmaSans | 64/1.1 | 340 | -0.96px |
| Headline | figmaSans | 26/1.35 | 540 | -0.26px |
| Subhead | figmaSans | 26/1.35 | 340 | -0.26px |
| Card title | figmaSans | 24/1.45 | 700 | 0 |
| Body L / body | figmaSans | 20/1.4 and 18/1.45 | 330 / 320 | -0.14 / -0.26px |
| Body S | figmaSans | 16/1.45 | 330 | -0.14px |
| Button / link | figmaSans | 20/1.4 | 480 | -0.1px |
| Eyebrow | figmaMono | 18/1.3 | 400 | 0.54px |
| Caption | figmaMono | 12/1.0 | 400 | 0.6px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Top nav | 56px tall | 0 | white, ink text | 16px light links |
| Primary button | 10px 20px | pill 50px | #000, white 20px label | Pressed keeps black |
| Secondary button | 8px 18px 10px | pill | white, ink text | Tertiary text: 8px 12px |
| Icon circle button | 40px square | full | #f7f7f5 | Inverse: white fill on black |
| Promo button | 10px 18px | pill | #ff3d8b, white | Promotional use only |
| Pricing tab | 8px 18px | pill | white; selected #000 with white | Switcher row |
| Text input | 12px 14px | 8px | white, 1px #e6e6e6 | 18px light text; focus ring in ink |
| Pricing card | 24px | 24px | white, 1px #e6e6e6 | Feature rows list a green #1ea64a check, 16px |
| Colour block section | 48px | 24px | lime #dceeb1, lilac #c5b0f4, cream #f4ecd6, pink #efd4d4, mint #c8e6cd, coral #f3c9b6, navy #1f1d3d | White text on navy only |
| Promo banner | 16px 24px | 8px | lilac | 16px light text |
| Template card | 16px | 8px | #f7f7f5 | 16px light caption |
| Feature tile | 24px | 8px | #f7f7f5 | Mono eyebrow label |
| Marquee strip | 36px tall | 0 | #000, white text | 16px |
| Footer | 64px 32px | 0 | white | Mono 12px caption links |

## Borrow and avoid
Borrow: let a neutral frame make flat colour sections feel deliberate; use pill as the only button shape; give a variable font fine weight steps.
Avoid: the exact pastel set, product screenshots, and the figma typefaces and logo.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-ink: #000000;
  --color-canvas: #ffffff;
  --color-wash: #f7f7f5;
  --color-rule: #e6e6e6;
  --color-block-lime: #dceeb1;
  --color-block-lilac: #c5b0f4;
  --color-block-cream: #f4ecd6;
  --color-block-navy: #1f1d3d;
  --color-promo: #ff3d8b;
  --color-success: #1ea64a;
  --radius-field: 8px;
  --radius-block: 24px;
  --radius-pill: 50px;
  --space-block: 48px;
  --space-section: 96px;
  --font-sans: figmaSans, system-ui, sans-serif;
  --font-mono: figmaMono, monospace;
}
```
