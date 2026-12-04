# Cohere design brief

> Enterprise AI presented as editorial print: stark white space, deep green-black product bands, soft mineral tints and light-weight oversized headlines.

## Identity
Speaks to large organisations evaluating AI platforms, so it reads calm, exact and a little literary rather than flashy. Big regular-weight headlines in a mono-flavoured face sit against a precise grotesque for interface text. Colour is mostly neutral; deep green and navy bands mark the product moments, and rounded media cards soften the grid.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Primary ink | #17171c | Primary buttons, main text |
| Pure black | #000000 | Announcement bar |
| Text | #212121 | Secondary headings and links |
| Deep green | #003c33 | Product feature bands |
| Dark navy | #071829 | Dark sections |
| Canvas | #ffffff | Default page |
| Soft stone | #eeece7 | Warm neutral panels |
| Pale green / pale blue | #edfce9 / #f1f5ff | Tinted cards |
| Hairline | #d9d9dd | Dividers (#e5e7eb, #f2f2f2 lighter) |
| Muted text | #93939f / #75758a / #616161 | Captions and secondary copy |
| Action blue | #1863dc | Links; #4c6ee6 for focus |
| Coral | #ff7759 | Small warm accent, #ffad9b softer |
| Error | #b30000 | Validation |

## Type
CohereText / CohereMono for display, Unica77 Cohere Web for UI.
- Hero 96px / 400 / 1.0; product 72px; section 60px; all at weight 400 with line-height 1.0
- Section heading 48px / 1.2; card heading 32px / 1.2; feature heading 24px / 1.3
- Lead 18px / 1.4; body 16px / 1.5; caption and mono label 14px
- Button 14px / 500; micro 12px.
- Weight never rises above 500; hierarchy is all size.

## Shape and space
- Radii: 4, 8, 16, 22, 30, 32 pill and full circle; media cards 22px.
- Spacing: 2, 6, 8, 12, 16, 24, 32; section gap 80px.
- No heavy shadows; separation by background tint and thin hairlines.

## Components
- Primary pill button in near-black with white 14px label.
- Text-style secondary with 4px radius and no fill; outlined pill with 6px 12px padding.
- 36px black announcement bar with 12px text.
- Hero photo card, 22px radius, on white.
- Agent console card: dark fill, 8px radius, 24px padding.
- Trust logo strip in 14px caption type.

## Motion and density
- Motion is not specified.
- Airy, large-type sections separated by wide bands of white or colour.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | CohereText | 96px / 1.0 | 400 | -1.92px |
| Product display | CohereText | 72px / 1.0 | 400 | -1.44px |
| Section display | Unica77 | 60px / 1.0 | 400 | -1.2px |
| Section heading | Unica77 | 48px / 1.2 | 400 | -0.48px |
| Card heading | Unica77 | 32px / 1.2 | 400 | -0.32px |
| Feature heading | Unica77 | 24px / 1.3 | 400 | 0 |
| Lead | Unica77 | 18px / 1.4 | 400 | 0 |
| Body | Unica77 | 16px / 1.5 | 400 | 0 |
| Button | Unica77 | 14px / 1.71 | 500 | 0 |
| Mono label | CohereMono | 14px / 1.4 | 400 | +0.28px |
| Micro | Unica77 | 12px / 1.4 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 12px 24px | 32px pill | #17171c, white label | 14px/500 |
| Text button | 8px 0 | 4px | none, ink label | 16px body size |
| Outline pill | 6px 12px | 30px | transparent, near-black label and outline | Compact |
| Announcement bar | 36px tall | none | #000000, white 12px text | Full width, above nav |
| Hero photo card | none | 22px | on white canvas | Image fills the card |
| Agent console card | 24px padding | 8px | #17171c, light text | Product mockup frame |
| Capability card | 24px padding | 4px | white, hairline #f2f2f2 | Body 16px |
| Product card | 32px padding | 8px | #eeece7 | Warm stone panel |
| Feature band | 80px padding | 22px | #003c33, light text | Deep green product band |
| Filter chip | 8px 14px | 8px | transparent, coral label | Blog filters; label set at card-heading size |
| Contact form card | 32px padding | 22px | white | Focus ring #4c6ee6 |
| Newsletter footer | none | none | #17171c, 12px text | Dark footer strip |

## Borrow and avoid
Borrow:
- Let one oversized light-weight face carry hierarchy instead of bold weights.
- Alternate white editorial sections with deep-colour product bands.
- Use tinted pastel cards to organise content without borders.

Avoid:
- The CohereMono/Unica77 pairing as licensed assets, or the Cohere name and logo.
- Reusing their photography and console mockup layouts.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-ink: #17171c;
  --color-text: #212121;
  --color-band-green: #003c33;
  --color-band-navy: #071829;
  --color-canvas: #ffffff;
  --color-stone: #eeece7;
  --color-tint-green: #edfce9;
  --color-tint-blue: #f1f5ff;
  --color-hairline: #d9d9dd;
  --color-link: #1863dc;
  --color-accent-warm: #ff7759;
  --radius-small: 4px;
  --radius-control: 8px;
  --radius-media: 22px;
  --radius-pill: 32px;
  --space-3: 12px;
  --space-6: 24px;
  --space-section: 80px;
  --font-display: "CohereText", Georgia, serif;
  --font-ui: "Unica77 Cohere Web", system-ui, sans-serif;
}
```
