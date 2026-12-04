# Stripe design brief

> A payments-infrastructure style: deep navy ink, electric indigo actions, light-weight tightly tracked headlines and a gradient mesh over the top of each page.

## Identity
Aimed at developers and finance teams who value precision. Headlines are set thin with negative tracking so they feel editorial and dense, while numbers use tabular figures. A soft atmospheric gradient fills the top third of marketing pages to add warmth.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Indigo | #533afd | Primary pill, links |
| Indigo hover / press | #4434d4 / #2e2b8c | Interaction states |
| Indigo soft | #665efd | Lighter variant |
| Dark brand | #1c1e54 | Button on dark, dark bands |
| Ink | #0d253d | Headings (navy) |
| Secondary ink | #273951 | Body |
| Muted | #64748d | Captions |
| Canvas | #ffffff | Page |
| Soft canvas | #f6f9fc | Section backgrounds |
| Cream | #f5e9d4 | Warm panel |
| Hairline | #e3e8ee | Borders (#a8c3de on inputs) |
| Ruby / magenta | #ea2261 / #f96bee | Gradient and status accents |
| Shadow blue | #003770 | Shadow tint |

## Type
sohne-var with SF Pro Display and system fallbacks.
- Display 56px / 300 / 1.03; 48px / 300 / 1.15; 32px / 300 / 1.1; 26px
- Headings 22px, 20px, 18px at 300
- Body 16px, 15px, 14px at 300 / 1.4; 14px set with tabular figures
- Buttons 16px and 14px / 400; caption 13px; micro 11px and 10px caps.
- Light weight with negative tracking on display sizes.

## Shape and space
- Radii: 4, 6, 8, 12, 16 and pill; inputs 6px, feature cards 12px.
- Spacing: 2, 4, 8, 12, 16, 24, 32, 64.
- Shadows are navy-tinted (#003770 base) and layered rather than grey.

## Components
- Primary pill: indigo fill, white 16px label.
- Secondary pill: white with indigo text.
- Pill on dark: #1c1e54 fill.
- Text input: white, 6px radius, 8px 12px padding.
- Light feature cards with 12px radius.
- Gradient mesh header region across marketing pages.

## Motion and density
- Motion is not specified; the gradient is a static atmospheric element.
- Medium density; code samples and tables sit beside copy.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XXL | sohne-var | 56px / 1.03 | 300 | -1.4px |
| Display XL | sohne-var | 48px / 1.15 | 300 | -0.96px |
| Display L | sohne-var | 32px / 1.1 | 300 | -0.64px |
| Display M | sohne-var | 26px / 1.12 | 300 | -0.26px |
| Heading | sohne-var | 22px / 1.1, 20px / 1.4, 18px / 1.4 | 300 | -0.22px, -0.2px, 0 |
| Body | sohne-var | 16px or 15px / 1.4 | 300 | 0 |
| Tabular body | sohne-var | 14px / 1.4 | 300, tabular figures | -0.42px |
| Button | sohne-var | 16px or 14px / 1.0 | 400 | 0 |
| Caption | sohne-var | 13px / 1.4 | 400, tabular figures | -0.39px |
| Micro | sohne-var | 11px / 1.4 | 300 | 0 |
| Micro caps | sohne-var | 10px / 1.15 | 400 | +0.1px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary pill | 8px 16px | full | #533afd, white 16px/400 label | Hover #4434d4; pressed #2e2b8c |
| Secondary pill | 8px 16px | full | white, indigo label | |
| Dark pill | 8px 16px | full | #1c1e54, white label | For dark bands |
| Text input | 8px 12px | 6px | white, 1px #e3e8ee (#a8c3de on fields) | Focus ring in indigo |
| Feature card | 32px padding | 12px | white; shadow 0 1px 3px at 8% navy | Hairline optional |
| Pricing card | 32px padding | 12px | white; featured #1c1e54 with white text | |
| Cream band card | 32px padding | 12px | #f5e9d4 | Warm panel |
| Dashboard mockup | 24px padding | 12px | white; 0 8px 24px at 8% plus 0 2px 6px at 4% navy | 14px tabular figures |
| Soft tag | 4px 8px | full | tinted indigo, deep-indigo 10px caps text | |
| Nav bar | 16px 24px | 4px | white over the gradient | 15px/300 links |
| Link | none | none | #533afd | Underline on hover not specified |
| Footer | 64px 24px | 4px | white, muted 13px | |

## Borrow and avoid
Borrow:
- Tint shadows with the brand hue rather than neutral black.
- Use thin weights with tight tracking for refined display text.
- Enable tabular numerals wherever money appears.

Avoid:
- Stripe's indigo-and-navy identity, logo, Sohne font and gradient artwork.
- Copying their product diagrams and code card layouts.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #533afd;
  --color-action-hover: #4434d4;
  --color-action-pressed: #2e2b8c;
  --color-dark-band: #1c1e54;
  --color-ink: #0d253d;
  --color-body: #273951;
  --color-muted: #64748d;
  --color-canvas: #ffffff;
  --color-canvas-soft: #f6f9fc;
  --color-cream: #f5e9d4;
  --color-hairline: #e3e8ee;
  --radius-field: 6px;
  --radius-card: 12px;
  --radius-pill: 9999px;
  --space-4: 16px;
  --space-8: 32px;
  --shadow-lift: 0 1px 3px rgba(0, 55, 112, 0.08);
  --font-sans: "sohne-var", "SF Pro Display", system-ui, sans-serif;
}
```
