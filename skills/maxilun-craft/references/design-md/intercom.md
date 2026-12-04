# Intercom design brief

> A cream, publication-like support-software site where product screenshots lead and a single orange marks the AI agent.

## Identity
The page reads like a careful magazine for customer-service teams. Warm off-white ground, charcoal Saans type, white cards with hairline edges and small radii; chromatic energy appears almost only where the AI agent (Fin) is advertised.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Ink | #111111 | Headings, primary button |
| Muted ink | #626260 | Body secondary |
| Subtle ink | #7b7b78 / #9c9fa5 | Metadata, captions |
| Canvas | #f5f1ec | Page |
| Card | #ffffff | Tiles, inputs |
| Sand | #ebe7e1 | Second surface, soft rules |
| Hairline | #d3cec6 | Card borders |
| Inverse | #000000 / #313130 | Dark sections |
| Fin orange | #ff5600 | AI agent button only |
| Report palette | #fe4c02, #65b5ff, #0bdf50, #ff2067, #b3e01c, #03b2cb | Chart series |
| Error | #c41c1c | Errors |

## Type
Saans for all text, Saans Mono 13px for code; headlines at medium weight with measured negative tracking.
- 72px / -2px; 56px / -1.4px; 40px / -0.8px
- 28px / -0.5px headline; 22px card title; 20px subhead
- 18px lead, 16px body, 14px small, 12px caption
- 15px buttons
Tracking relaxes to zero from 16px down.

## Shape and space
- Radii: 4, 6, 8 (buttons, inputs), 12 (cards), 16 (mockups), 24, pill for tabs.
- Spacing 4 to 48; section gap 96px; card padding 24px, testimonial 32px.
- Flat cards with fine borders; shadows are not a feature.

## Components
- Primary button: ink fill, white text, 8px radius, 10x18 padding.
- Fin button: same geometry in #ff5600.
- Secondary and tertiary buttons: white or canvas fill.
- Pricing cards (12px radius); the featured plan inverts to ink.
- Product mockup card at 16px radius, 24px padding.
- Testimonial card with larger body type; customer logo tile in muted gray.
- Pill tabs for pricing toggles (8x16); FAQ rows with 24px padding.

## Motion and density
- Editorial pacing, big screenshots, sparse ornament.
- Motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | Saans | 72/1.05 | 500 | -2px |
| Display L | Saans | 56/1.1 | 500 | -1.4px |
| Display M | Saans | 40/1.15 | 500 | -0.8px |
| Headline | Saans | 28/1.2 | 500 | -0.5px |
| Card title | Saans | 22/1.25 | 500 | -0.3px |
| Subhead | Saans | 20/1.4 | 400 | -0.2px |
| Lead | Saans | 18/1.5 | 400 | -0.1px |
| Body / small | Saans | 16/1.5 and 14/1.5 | 400 | 0 |
| Button | Saans | 15/1.2 | 500 | 0 |
| Eyebrow / caption | Saans | 14/1.3 and 12/1.4 | 500 / 400 | 0 |
| Mono | Saans Mono | 13/1.5 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 10px 18px | 8px | #111111 fill, white 15px text | Pressed flips to #000000 |
| Fin button | 10px 18px | 8px | #ff5600 fill, white text | AI agent only |
| Secondary button | 10px 18px | 8px | #ffffff fill, ink text | Tertiary on canvas fill |
| Pricing tab | 8px 16px | 9999px | transparent, #626260; selected white | Toggle |
| Text input | 10px 14px | 8px | #ffffff | Focus unspecified |
| Pricing card | 24px | 12px | #ffffff, hairline #d3cec6 | Featured fills #111111, white text |
| Feature card | 24px | 12px | #ffffff | 22px title |
| Product mockup | 24px | 16px | #ffffff | Large screenshot frame |
| Testimonial card | 32px | 12px | #ffffff | 18px body |
| Customer logo tile | 16px | 4px | #f5f1ec, muted gray | 12px caption |
| Discount card | 32px | 12px | #ebe7e1 | Second surface |
| CTA banner | 48px | 12px | #ffffff | 28px headline |
| FAQ row | 24px | 8px | #f5f1ec | 16px body |
| Top nav | 56px tall | 4px | #f5f1ec | 14px links |

## Borrow and avoid
Borrow: keep one hue for the featured product; use warm neutrals with hairlines; lead with real product shots.
Avoid: the Intercom and Fin names, Saans font and orange tied to Fin; its screenshot compositions.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-ink: #111111;
  --color-ink-muted: #626260;
  --color-canvas: #f5f1ec;
  --color-card: #ffffff;
  --color-sand: #ebe7e1;
  --color-hairline: #d3cec6;
  --color-inverse: #000000;
  --color-agent: #ff5600;
  --color-error: #c41c1c;
  --radius-md: 8px;
  --radius-lg: 12px;
  --radius-xl: 16px;
  --radius-pill: 9999px;
  --space-lg: 24px;
  --space-section: 96px;
  --font-sans: Saans, system-ui, sans-serif;
  --font-mono: "Saans Mono", ui-monospace, monospace;
}
```
