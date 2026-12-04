# xAI design brief

> A stark black page with white pill outlines, enormous light-weight headlines and tracked mono captions, warmed only by rare dusk-coloured accents.

## Identity
The site is spare to the point of being unmarketed: near-black canvas, white type, almost no ornament. Display sizes reach 96px at regular weight. Small uppercase mono captions give it an instrument-panel quality. Sunset orange and violet tints show up occasionally as atmosphere, never as UI controls.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| White primary | #ffffff | Primary pill fill, headlines |
| Text on white | #0a0a0a | Label inside primary button |
| Canvas | #0a0a0a | Page background |
| Card | #191919 | Content and product cards |
| Soft dark | #1a1c20 | Inputs, pricing tier |
| Mid dark | #363a3f | Raised dark element |
| Body | #dadbdf | Paragraph text |
| Mute | #7d8187 | Secondary text and captions |
| Hairline | #212327 | Dividers |
| Sunset orange | #ff7a17 | Gradient accent (#ffc285 soft) |
| Dusk violet | #7c3aed | Gradient accent (#c4b5fd twilight) |
| Breeze / midnight | #a0c3ec / #0d1726 | Cool atmospheric tints |

## Type
- Universal Sans with Inter fallback; Geist Mono for captions.
- Display 96/400 (-2.4px), 72 (-1.8px), 48 (-1.2px), 32/36 (-0.6px), 20/28.
- Body 18/28, 16/24, 14/20; buttons 14/400.
- Caption mono 14 and 12 uppercase with 1.4 and 1.2px tracking.
- Weight 400 everywhere; scale and tracking do the work.

## Shape and space
- Radii: 8px for cards and inputs, pill for buttons; nothing else.
- Spacing 2, 4, 8, 12, 16, 24, 32, 48, 64.
- Bands pad 64 vertical, 24 horizontal; cards 24; footer 48.
- Hairline rules and tone steps for separation, no shadows.

## Components
- Primary button: white pill, 8x16 padding.
- Outline pill on dark: white outline, 12x24; small variant 8x16.
- Content and product cards: #191919, 8px radius, 24px padding.
- Input: soft dark fill, 8px radius, 16x24 padding.
- Nav: black bar, links in light text, 16x24.
- Mono eyebrow: uppercase tracked caption above headings.
- Hairline divider and footer.
- Pricing tier: soft dark; featured tier inverts to white.

## Motion and density
- Motion: not specified.
- Very sparse; one headline and one action per band.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display XL | Universal Sans | 96px / 96px | 400 | -2.4px |
| Display L | Universal Sans | 72px / 72px | 400 | -1.8px |
| Display M | Universal Sans | 48px / 48px | 400 | -1.2px |
| Display S | Universal Sans | 32px / 36px | 400 | -0.6px |
| Display XS | Universal Sans | 20px / 28px | 400 | 0 |
| Body | Universal Sans | 18px / 28px; 16px / 24px; 14px / 20px | 400 | 0 |
| Mono caption | Geist Mono | 14px / 20px | 400 | 1.4px, uppercase |
| Mono caption small | Geist Mono | 12px / 16px | 400 | 1.2px, uppercase |
| Button | Universal Sans | 14px / 20px | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 4px 12px | pill | White fill and border, #0a0a0a text | 14px 400 |
| Outline button | 8px 16px | pill | #0a0a0a, 1px #212327, white text | Small variant 4px 12px |
| Text input | 12px 16px | 8px | #1a1c20, 1px #212327 | 16px body |
| Content card | 24px | 8px | #191919, 1px #212327 | Product feature card shares it |
| Pricing tier | 24px | 8px | #1a1c20, 1px #212327; featured flips to white fill, dark text | |
| Nav bar | 12px 24px | 0 | #0a0a0a, white 14px links | |
| Hero band | 64px 24px | 0 | #0a0a0a, white 96px head | |
| Content band | 64px 24px | 0 | #0a0a0a, 48px head | |
| Eyebrow | none | none | White mono caps | Quiet metadata |
| Divider | 1px | 0 | #212327 | |
| Table header cell | 12px 16px | 0 | #1a1c20, mono caption | Row rule #212327 |
| Toast / modal | 12px 16px; 24px | 8px | Shadowed surface on #0a0a0a | |
| Footer | 48px 24px | 0 | #0a0a0a, #dadbdf 14px | |

## Borrow and avoid
Borrow: let scale and negative tracking replace weight; use mono tracked caps for quiet metadata; keep gradients purely atmospheric.
Avoid: the xAI mark and name; Universal Sans and dusk-sky hero imagery.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-canvas: #0a0a0a;
  --color-canvas-card: #191919;
  --color-canvas-soft: #1a1c20;
  --color-ink: #ffffff;
  --color-body: #dadbdf;
  --color-mute: #7d8187;
  --color-hairline: #212327;
  --color-glow-sunset: #ff7a17;
  --color-glow-dusk: #7c3aed;
  --radius-card: 8px;
  --radius-pill: 9999px;
  --space-card: 24px;
  --space-section: 64px;
  --font-display: "Universal Sans", Inter, system-ui, sans-serif;
  --font-mono: "Geist Mono", ui-monospace, SFMono-Regular, Menlo, monospace;
}
```
