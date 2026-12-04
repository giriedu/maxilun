# Linear design brief

> An ultra-dark software-craft page: nearly black canvas, a ladder of charcoal panels, one lavender-blue accent, and large product screenshots as the main imagery.

## Identity
For teams that care about tooling quality. The marketing site is a dark frame whose job is to showcase captures of the app. Type is tight and heavily negatively tracked at large sizes, colour is minimal, and the only hue is a soft lavender-blue. It feels dense, technical and quietly premium.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Accent | #5e6ad2 | Brand mark, focus ring, primary button |
| Accent hover | #828fff | Hover |
| Canvas | #010102 | Page ground |
| Surface 1 | #0f1011 | Cards, panels |
| Surface 2 to 4 | #141516 / #18191a / #191a1b | Lifted layers, featured tier |
| Rule | #23252a | Default border |
| Rule strong | #34343a | Stronger border |
| Ink | #f7f8f8 | Headings, body |
| Ink muted | #d0d6e0 | Secondary text |
| Ink subtle | #8a8f98 | Tertiary |
| Ink faint | #62666d | Quiet labels |
| Success | #27a644 | Status pills |
| Light inverse | #ffffff | Inverse button fill |

## Type
Linear Display and Linear Text (fallback SF Pro Display), Linear Mono for code.
- Display 80/1.05 at 600 with -3px tracking; 56 (-1.8px), 40 (-1px), 28 (-0.6px).
- Card title 22 at 500; subhead 20.
- Body 18, 16, 14 at 400 with 1.5 line-height; caption 12.
- Button 14 at 500; eyebrow 13 at 500 with +0.4px tracking.

## Shape and space
- Radius: 4, 6, 8 (buttons), 12 (cards), 16 (screenshot frames), 24, full for tabs.
- Spacing: 4, 8, 12, 16, 24, 32, 48px; 96px between sections.
- Hierarchy through surface steps and 1px borders; no shadows or gradients.

## Components
- Primary button: accent fill, white 14px label, padding 8x14, 8px radius.
- Secondary button: surface 1 with a 1px rule.
- Inverse button: white fill, black label.
- Card: surface 1, 12px radius, 1px rule, 24px padding; featured version moves to surface 2.
- Product screenshot frame: 16px radius panel.
- Pricing tabs: pill, muted text.
- Closing banner: surface 1, 48px padding.

## Motion and density
- Motion not specified.
- High information density from screenshots, while the chrome stays minimal.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | Linear Display | 80/1.05 | 600 | -3px |
| Display L | Linear Display | 56/1.1 | 600 | -1.8px |
| Display M | Linear Display | 40/1.15 | 600 | -1px |
| Headline | Linear Display | 28/1.2 | 600 | -0.6px |
| Card title | Linear Display | 22/1.25 | 500 | -0.4px |
| Subhead | Linear Display | 20/1.4 | 400 | -0.2px |
| Body | Linear Text | 18/1.5, 16/1.5, 14/1.5 | 400 | -0.1 / -0.05 / 0 |
| Caption | Linear Text | 12/1.4 | 400 | 0 |
| Button | Linear Text | 14/1.2 | 500 | 0 |
| Eyebrow | Linear Text | 13/1.3 | 500 | 0.4px |
| Mono | Linear Mono | 13/1.5 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Top nav | 56px tall | 0 | #010102, ink text | 14px links |
| Primary button | 8px 14px | 8px | #5e6ad2, white | Hover #828fff; pressed #5e69d1 |
| Secondary button | 8px 14px | 8px | #0f1011 | #f7f8f8 label |
| Inverse button | 8px 14px | 8px | white, black text | On dark hero |
| Text input | 8px 12px | 8px | #0f1011, 1px #23252a | Focus: indigo border |
| Feature card | 24px | 12px | #0f1011, 1px #23252a | 16px body |
| Screenshot card | 24px | 16px | #0f1011 | Frames product UI |
| Pricing card | 24px | 12px | #0f1011; featured #141516 | Hairline border |
| Testimonial card | 32px | 12px | #0f1011 | 18px body |
| Pricing tab | 6px 14px | pill | transparent, #8a8f98 | Selected: #141516 fill, ink text |
| Status badge | 2px 8px | pill | #141516 | 12px, #d0d6e0 |
| Changelog row | 24px 0 | 0 | rule #23252a | 16px body |
| CTA banner | 48px | 12px | #0f1011 | 28px headline |
| Footer | 64px 32px | 0 | #010102 | #8a8f98 12px links |

## Borrow and avoid
Borrow: build hierarchy from a ladder of near-identical dark surfaces; tighten tracking progressively as size grows; keep one chromatic hue.
Avoid: the brand name and mark, its custom typefaces and actual app screenshots.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #010102;
  --color-layer-1: #0f1011;
  --color-layer-2: #141516;
  --color-rule: #23252a;
  --color-text: #f7f8f8;
  --color-text-soft: #d0d6e0;
  --color-text-dim: #8a8f98;
  --color-accent: #5e6ad2;
  --color-accent-hover: #828fff;
  --radius-control: 8px;
  --radius-card: 12px;
  --radius-shot: 16px;
  --space-card: 24px;
  --space-section: 96px;
  --font-display: 'Linear Display', sans-serif;
  --font-text: 'Linear Text', sans-serif;
  --font-mono: 'Linear Mono', monospace;
}
```
