# Meta design brief

> A bright hardware storefront: white canvas, huge-rounded photo cards, black pill buttons, and a cobalt blue kept for the buy action.

## Identity
The pages sell headsets and smart glasses to consumers, so they behave like a product merchandiser: big photographic cards, clear price-and-buy paths, and simple rounded controls. Hero areas offer two choices, a black solid pill and an outlined one. Cobalt blue is saved for the purchase button so that it stands out from the black marketing buttons.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Cobalt buy blue | #0064e0 | Buy and purchase buttons |
| Blue pressed | #0457cb | Pressed buy button |
| Blue light | #0091ff | Soft accent |
| Black button | #000000 | Primary marketing pill |
| Ink | #1c1e21 | Headlines, text |
| Deep ink | #0a1317 | Dark promo strips, active tab |
| Charcoal | #444950 | Pressed black button |
| Steel | #5d6c7b | Secondary text |
| Canvas | #ffffff | Page background |
| Soft surface | #f1f4f7 | Thumbnails, search, warranty cards |
| Hairline | #ced0d4 | Borders |
| Success | #31a24c | Confirmations |
| Warning yellow | #f7b928 | Promo badge |
| Critical | #e41e3f | Errors |

## Type
- Optimistic VF in every role.
- Hero 64/500/1.16; display 48/500; heading 36/500 and 28/300; small heading 24/500.
- Subtitle 18/400 or 700; body 16/1.5 and 14/1.43 with slight negative tracking.
- Buttons 14/700; captions 12.
- Light 300 weight appears on one mid-level heading for contrast.

## Shape and space
- Radii: 100px pills on buttons, 8px inputs, 16 to 24px small cards, 32px on large photo cards, 40px feature tier, circles for swatches.
- Spacing 4, 8, 12, 16, 20, 24, 32, 40; sections 48, 64, 80, 120px.
- Surface contrast and radius carry structure; shadows not specified.

## Components
- Black primary pill: 14x30 padding; outlined secondary pill 12x28.
- Buy pill: cobalt, same size as primary.
- Pill tabs: 8x16 padding; active tab fills deep ink.
- Product feature card: white, 32px radius, photo-led.
- Promo strip: dark ink slab, 32px radius.
- Search pill: soft grey, 40px.
- Colour swatches: 32px circles; radio options with 8px radius.
- Badges: small pills in yellow, amber, green or red.
- FAQ accordion and tech-specs table.

## Motion and density
- Motion: not specified.
- Medium density; photo cards dominate with generous 64 to 120px section spacing.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Hero display | Optimistic VF | 64px / 1.16 | 500 | stylistic sets ss01, ss02 |
| Display L | Optimistic VF | 48px / 1.17 | 500 | ss01, ss02 |
| Heading L | Optimistic VF | 36px / 1.28 | 500 | ss01, ss02 |
| Heading M | Optimistic VF | 28px / 1.21 | 300 | ss01, ss02 |
| Heading S | Optimistic VF | 24px / 1.25 | 500 | ss01, ss02 |
| Subtitle | Optimistic VF | 18px / 1.44 | 400 or 700 | 0 |
| Body | Optimistic VF | 16px / 1.5 | 400 or 700 | -0.16px |
| Small body / button | Optimistic VF | 14px / 1.43 | 400 or 700 | -0.14px |
| Caption | Optimistic VF | 12px / 1.33 | 400 or 700 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 14px 30px | 100px | Black, white 14px 700 text | Pressed #444950; disabled #bcc0c4 |
| Buy button | 14px 30px | 100px | #0064e0, white text | Pressed #0457cb; purchase only |
| Secondary button | 12px 28px | 100px | Transparent, 2px ink border | |
| Ghost button | 10px 22px | 100px | Transparent, 2px border at 12% ink | |
| Pill tab | 8px 16px | 100px | White, 1px #ced0d4 border | Active: #0a1317 fill, white text |
| Icon button | 40px circle | circle | White, ink glyph | |
| Text input | 44px, 12px | 8px | White, 1px #ced0d4 | Focus 2px #1876f2; error 1px #f0284a |
| Search pill | 40px, 12px 20px | 100px | #f1f4f7, #5d6c7b text | |
| Product feature card | 32px | 32px | White, 1px #dee3e9 | Photo variant has no padding or border |
| Promo strip | 64px | 32px | #0a1317, white text | |
| Icon / FAQ / why-buy card | 24px | 16px | White, 1px #dee3e9 | Warranty card: #f1f4f7, 32px, 24px radius |
| Checkout summary | 24px | 16px | White, 1px border | Shadow 0 1px 4px rgba(20,22,26,0.3) |
| Radio option | 20px | 8px | White, 1px border at 12% ink | Selected: 2px #0143b5 |
| Badge | 4px 10px | 100px | Yellow, amber, green or red fill; 12px 700 | Swatch: 32px circle, 2px white ring |

## Borrow and avoid
Borrow: split action colours so that purchase is visually distinct from browse; round photo cards aggressively; pill tabs for variant switching.
Avoid: the Meta wordmark, Quest or glasses product photography, and Optimistic typeface.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-buy: #0064e0;
  --color-buy-pressed: #0457cb;
  --color-ink: #1c1e21;
  --color-ink-deep: #0a1317;
  --color-canvas: #ffffff;
  --color-soft: #f1f4f7;
  --color-hairline: #ced0d4;
  --color-hairline-soft: #dee3e9;
  --color-critical: #e41e3f;
  --color-success: #31a24c;
  --radius-input: 8px;
  --radius-card: 16px;
  --radius-feature: 32px;
  --radius-pill: 100px;
  --space-card: 24px;
  --space-section: 64px;
  --font-sans: "Optimistic VF", system-ui, sans-serif;
}
```
