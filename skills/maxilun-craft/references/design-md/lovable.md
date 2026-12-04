# Lovable design brief

> A parchment-warm builder site where every gray is the same charcoal at a different opacity and buttons carry a fine inset edge.

## Identity
Warmth through restraint. The page ground is a hand-picked cream rather than white, headings use a humanist variable face, and secondary tones are charcoal tinted by transparency so everything feels like one ink on one paper.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Cream | #f7f4ed | Page, cards, inputs |
| Charcoal | #1c1c1c | Text, dark button |
| Off-white | #fcfbf8 | Text on dark button |
| Charcoal 82-83% | rgba(28,28,28,0.82) | Body and strong secondary text |
| Muted gray | #5f5f5d | Captions, placeholders |
| Charcoal 40% | rgba(28,28,28,0.4) | Outline button border |
| Charcoal 3-4% | rgba(28,28,28,0.04) | Hover tints |
| Soft border | #eceae4 | Card and image outlines |
| Ring blue | #3b82f6 at 50% | Input focus ring |

## Type
Camera Plain Variable with ui-sans-serif fallback; weights 400, 480 and 600.
- 60px / 600 / 1.0-1.1, tracking -1.5px: hero (a 480 variant has normal tracking)
- 48px / 600, -1.2px; 36px / 600, -0.9px
- 20px card title; 18px lead; 16px body at 1.5
- 14px small buttons and captions
Hierarchy leans on size and tracking, with just two working weights.

## Shape and space
- Radii: 6 buttons and inputs, 8 compact cards, 12 standard cards, 16 featured, full pill for icon buttons.
- Cards are borderline-only with no shadow; buttons get a thin inset highlight plus a 1px drop.
- Focus adds a soft 0 4px 12px shadow at 10% black.
- Spacing and container widths: not specified.

## Components
- Dark button: charcoal, off-white text, 8x16 padding, 6px radius, inset shadow, opacity 0.8 when pressed.
- Ghost button: transparent with 40% charcoal border.
- Cream button for toolbars; pill icon button at 0.5 resting opacity.
- Cards: cream with #eceae4 border at 12px.
- Inputs: cream, soft border, 6px radius, blue focus ring.
- Nav: fixed cream bar, 14-16px links, dark CTA, hamburger on mobile.

## Motion and density
- Calm, spacious layout.
- Press is an opacity change; other motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | Camera Plain Variable | 60/1.0-1.1 | 600 | -1.5px |
| Hero light | Camera Plain Variable | 60/1.0 | 480 | normal |
| Section heading | Camera Plain Variable | 48/1.0 | 600 | -1.2px |
| Sub-heading | Camera Plain Variable | 36/1.1 | 600 | -0.9px |
| Card title | Camera Plain Variable | 20/1.25 | 400 | normal |
| Lead | Camera Plain Variable | 18/1.38 | 400 | normal |
| Body / button / link | Camera Plain Variable | 16/1.5 | 400 | normal |
| Small button / caption | Camera Plain Variable | 14/1.5 | 400 | normal |
| Stat figure | Camera Plain Variable | 48+ | 600 | -1.2px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Dark button | 8px 16px | 6px | #1c1c1c, #fcfbf8 text; inset 0 0.5px white 20%, 0 0 0 0.5px black 20%, 0 1px 2px black 5% | Pressed opacity 0.8; focus 0 4px 12px black 10% |
| Ghost button | 8px 16px | 6px | transparent, 1px rgba(28,28,28,0.4), ink text | Pressed opacity 0.8 |
| Cream button | 8px 16px | 6px | #f7f4ed, no border | Toolbar actions |
| Pill icon button | not specified | 9999px | #f7f4ed with same inset shadow | Rests at 0.5 opacity, 0.8 pressed |
| Card | not specified | 12px (8 compact, 16 featured) | #f7f4ed, 1px #eceae4, no shadow | Hover: border darkens or faint shadow |
| Image card | not specified | 12px | 1px #eceae4 | Template gallery tile |
| Input | not specified | 6px | #f7f4ed, 1px #eceae4 | Focus ring #3b82f6 at 50%; placeholder #5f5f5d |
| Nav | fixed bar | 6px mobile menu button | #f7f4ed, 14-16px links | Dark CTA right; hamburger on mobile |
| Prompt box | not specified | 12px | cream, soft border | Suggestion pills with #eceae4 border |
| Link | inline | none | underlined, ink | No hover color change |
| Stats bar | not specified | none | transparent | 48px+ numbers in 600 |

## Borrow and avoid
Borrow: derive all neutrals from one ink with alpha; give dark buttons an inset edge instead of a drop shadow; warm the ground away from pure white.
Avoid: the Lovable name and heart mark; its Camera Plain font.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-cream: #f7f4ed;
  --color-charcoal: #1c1c1c;
  --color-off-white: #fcfbf8;
  --color-ink-soft: rgba(28, 28, 28, 0.82);
  --color-muted: #5f5f5d;
  --color-outline: rgba(28, 28, 28, 0.4);
  --color-border: #eceae4;
  --color-focus: rgba(59, 130, 246, 0.5);
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-xl: 16px;
  --space-1: 8px;
  --space-section: 96px;
  --shadow-focus: 0 4px 12px rgba(0, 0, 0, 0.1);
  --font-sans: "Camera Plain Variable", ui-sans-serif, system-ui, sans-serif;
}
```
