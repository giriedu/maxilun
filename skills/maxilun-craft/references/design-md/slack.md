# Slack design brief

> Deep aubergine pills on white and cream, with lavender hero gradients and product screens floating inside soft pastel compositions.

## Identity
The tone is friendly workplace software rather than enterprise grey. A rich plum primary, warm cream and pale lavender backgrounds, and fully rounded buttons give it a human feel, while bold humanist headlines keep it confident. Product interface mockups sit on pastel mesh backdrops that both decorate and explain.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Aubergine | #4a154b | Primary pill, dark bands, footer |
| Aubergine pressed | #611f69 | Pressed button |
| Aubergine tint | #592466 | Alternate dark tone |
| Ink | #1d1d1d | Headlines, body |
| Ink mute | #696969 | Secondary text |
| Canvas | #ffffff | Default |
| Cream | #f4ede4 | Feature cards, tag pills |
| Lavender | #f9f0ff | Secondary button, hero gradient |
| Hairline | #e6e6e6 | Dividers |
| Link blue | #1264a3 | Inline links |
| Link hover | #3860be | Link hover |
| On-aubergine mute | #d9bdde | Soft text on plum |
| Error | #cc4117 | Validation |
| Success | #007a5a | Confirmations |

## Type
- Salesforce Avant Garde for display, Salesforce Sans for body and buttons; system-ui fallback.
- Display 64/700/1.12, 58/600, 50/700, 32/700, all with slightly negative tracking.
- Headings 24/700, 22/600, 18/600.
- Body 18 and 16 at 1.55; captions 14.
- Buttons 18/700 or 16/700; capped labels 14.4 and 12 uppercase with tracking up to 0.96px.

## Shape and space
- Radii: 2, 4 (inputs), 8, 12, 16 (cards), 48, pill at 90px.
- Spacing 4, 8, 12, 16, 20, 24, 28; card padding 32, band padding 48.
- Flat cards; contrast between white, cream and plum provides depth.

## Components
- Primary pill: aubergine, 14x28 padding.
- Secondary pill: lavender fill, 10x30 padding.
- Outline pill: aubergine border on white, or on plum bands.
- Tag pill: cream, 4x12 padding.
- Cream feature card: 16px radius, 32px padding.
- Pricing card: white; the featured one inverts to aubergine.
- Aubergine band card: 48px padding.
- Input: 4px radius, 10x12 padding.
- Footer: plum with 32x24 padding.

## Motion and density
- Motion: not specified.
- Medium-low density; large headline, one mockup, one call to action per band.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display XXL | Salesforce Avant Garde | 64px / 1.12 | 700 | -0.768px |
| Display XL | Salesforce Avant Garde | 58px / 1.25 | 600 | -0.464px |
| Display L | Salesforce Avant Garde | 50px / 1.12 | 700 | -0.6px |
| Display M | Salesforce Avant Garde | 32px / 1.25 | 700 | -0.256px |
| Heading | Salesforce Avant Garde | 24px / 1.33; 22px / 1.4; 18px / 1.56 | 700; 600; 600 | -0.096px; 0; -0.02px |
| Body | Salesforce Sans | 18px / 1.55; 16px / 1.55 | 400 | -0.02px; 0 |
| Body strong | Salesforce Sans | 16px / 1.5 | 700 | 0.16px |
| Button | Salesforce Sans | 18px / 1.0; 16px / 1.38; 14.4px / 1.0 | 700 | 0; 0.2px; 0.144px |
| Caption | Salesforce Sans | 14px / 1.43 | 400 | 0.1px |
| Micro cap | Salesforce Sans | 12px / 1.0 | 700 | 0.96px, uppercase |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary pill button | 14px 28px | 90px | #4a154b, white 16px 700 text | Pressed #611f69 |
| Secondary pill button | 10px 30px | 90px | #f9f0ff, ink text | |
| Outline pill (light) | 14px 28px | 90px | White, aubergine text and border | |
| Outline pill (on aubergine) | 14px 28px | 90px | #4a154b, white text and border | |
| Text input | 10px 12px | 4px | White, hairline #e6e6e6 | |
| Cap tag | 4px 12px | 90px | #f4ede4, 12px 700 caps | |
| Pricing card | 32px | 16px | White; featured #4a154b with white text | |
| Cream feature card | 32px | 16px | #f4ede4 | |
| Aubergine band card | 48px | 16px | #4a154b, 18px white text | Muted copy #d9bdde |
| Stat card | 32px | 16px | White, aubergine 50px figure | |
| Nav bar | 16px 24px | 2px | White, ink 16px | |
| Inline link | 0 | 2px | #1264a3; hover #3860be | White on aubergine |
| Footer | 32px 24px | 2px | #4a154b, white 14px | |

## Borrow and avoid
Borrow: pair one dark jewel tone with creams and lavenders; pill CTAs with outlined siblings; stage product UI over soft gradients.
Avoid: the hash-mark logo and Slack wordmark; the proprietary Salesforce typefaces.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-brand: #4a154b;
  --color-brand-pressed: #611f69;
  --color-ink: #1d1d1d;
  --color-ink-mute: #696969;
  --color-link: #1264a3;
  --color-canvas: #ffffff;
  --color-cream: #f4ede4;
  --color-lavender: #f9f0ff;
  --color-hairline: #e6e6e6;
  --color-on-brand-mute: #d9bdde;
  --radius-input: 4px;
  --radius-card: 16px;
  --radius-pill: 90px;
  --space-card: 32px;
  --space-band: 48px;
  --font-display: "Salesforce Avant Garde", system-ui, sans-serif;
  --font-body: "Salesforce Sans", system-ui, sans-serif;
}
```
