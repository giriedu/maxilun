# Clay design brief

> A warm cream page with black buttons, a rounded display face, and loud single-colour feature cards that hold small product-UI fragments beside 3D clay illustrations.

## Identity
Targets sales and growth teams buying a data-enrichment tool, yet it avoids the usual cool-grey SaaS look. Warmth comes from the cream ground and from hand-made-looking 3D clay scenes and mascots. Long explainer pages are paced by big saturated cards, each in one colour.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Ink / primary | #0a0a0a | Buttons, headings |
| Body | #3a3a3a | Paragraph text |
| Muted | #6a6a6a | Secondary text |
| Canvas | #fffaf0 | Page background |
| Soft cream | #faf5e8 | Footer, quiet bands |
| Cream card | #f5f0e0 | Testimonial and secondary cards |
| Rule | #e5e5e5 | Input and small card borders |
| Dark teal surface | #0a1a1a | Dark sections |
| Pink | #ff4d8b | Feature card fill |
| Teal | #1a3a3a | Feature card fill |
| Lavender | #b8a4ed | Feature card fill |
| Peach / ochre | #ffb084 / #e8b94a | Feature card fills |
| Mint / coral | #a4d4c5 / #ff6b5a | Extra accents |

## Type
- Display: Plain Black (fallback Inter), weight 500 only: 72/1.0 at -2.5px, 56/1.05 at -2px, 40/1.1 at -1px, 32/1.15 at -0.5px.
- Interface: Inter. Titles 24/18/16 at 600; body 16 and 14 at 400, line-height 1.55.
- Caption 13px weight 500; uppercase micro label 12px weight 600 with 1.5px tracking.
- Buttons and nav links 14px at 600 and 500.

## Shape and space
- Radius: 6, 8, 12 (buttons, inputs), 16 (content cards), 24 (feature cards), full.
- Spacing: 4, 8, 12, 16, 24, 32, 48px; 96px between sections.
- Flat: no shadows except a faint one on rare hover lift. Separation is colour contrast and 1px light rules.
- Even the closing footer stays in cream, not dark.

## Components
- Primary button: near-black, 12px radius (friendly, not a pill), white label.
- Feature card: 24px radius, one saturated fill, a small product screenshot (agent run, sequence flow, enrichment result) inside.
- Cream card for testimonials and secondary content.
- Input: white, 1px light border, 12px radius.
- Mascot figures appear inline in cards and call-to-action bands.

## Motion and density
- Motion not specified.
- Airy: large type, generous 96px section gaps, one coloured card as the focal item per band.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | Plain Black, Inter fallback | 72/1.0 | 500 | -2.5px |
| Display L | same | 56/1.05 | 500 | -2px |
| Display M | same | 40/1.1 | 500 | -1px |
| Display S | same | 32/1.15 | 500 | -0.5px |
| Title L | Inter | 24/1.3 | 600 | -0.3px |
| Title M / S | Inter | 18/1.4, 16/1.4 | 600 | 0 |
| Body | Inter | 16/1.55, 14/1.55 | 400 | 0 |
| Caption | Inter | 13/1.4 | 500 | 0 |
| Eyebrow | Inter | 12/1.4 | 600 | 1.5px uppercase |
| Button / nav link | Inter | 14/1 and 14/1.4 | 600 / 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Top nav | 64px tall | 0 | cream #fffaf0, ink text | 14px weight 500 links |
| Primary button | 44px, 12px 20px | 12px | #0a0a0a, white label | Active #1f1f1f; disabled #e5e5e5 on #6a6a6a |
| Secondary / on-color button | 44px, 12px 20px | 12px | cream fill, ink text | Used on coloured cards |
| Text input | 44px, 12px 16px | 12px | cream, 1px #e5e5e5 | Focus darkens border |
| Colour feature card | 32px | 24px | pink #ff4d8b, teal #1a3a3a, lavender #b8a4ed, peach #ffb084, ochre #e8b94a, or sand #f5f0e0 | White text on pink/teal, ink on the rest |
| Product mockup card | 24px | 16px | cream | 18px semibold title |
| Testimonial card | 24px | 16px | #f5f0e0 | 16px body |
| Pricing card | 32px | 16px | cream | Featured tier flips to teal with white text |
| Category tab | 8px 16px | pill | transparent, muted | Active fill #f5f0e0, ink text |
| Badge | 4px 12px | pill | #f5f0e0 | 13px weight 500 |
| Illustrated CTA band | 80px | 24px | #faf5e8 | 40px display head |
| Hero band | 96px | 0 | cream | 72px display |
| Footer | 80px | 0 | #faf5e8 | #3a3a3a 14px links |

## Borrow and avoid
Borrow: tint the canvas warm instead of grey; match radius size to the roundness of the display face; make every feature card one flat colour with a tiny UI fragment as proof.
Avoid: the claymation mascots and landscape artwork, the Plain Black font file, and the brand name; do not copy the six-colour card sequence exactly.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #fffaf0;
  --color-ink: #0a0a0a;
  --color-body: #3a3a3a;
  --color-muted: #6a6a6a;
  --color-sand: #f5f0e0;
  --color-rule: #e5e5e5;
  --color-accent-pink: #ff4d8b;
  --color-accent-teal: #1a3a3a;
  --color-accent-lavender: #b8a4ed;
  --color-accent-ochre: #e8b94a;
  --radius-control: 12px;
  --radius-card: 16px;
  --radius-feature: 24px;
  --space-card: 32px;
  --space-section: 96px;
  --font-display: 'Plain Black', Inter, sans-serif;
  --font-body: Inter, sans-serif;
}
```
