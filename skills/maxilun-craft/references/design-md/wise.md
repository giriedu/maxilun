# Wise design brief

> A money-transfer site that mixes ultra-heavy near-black headlines with a lime-green accent, sage neutrals and rounded white cards, closer to a magazine than a bank.

## Identity
International payments with a cheerful, plain-speaking character. Heavy 900-weight display type at huge sizes feels like a poster; lime-green pills mark actions, and sage-tinted greys keep surfaces soft. Rounded white cards sit on a pale green-tinted canvas.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Lime | #9fe870 | Primary button fill |
| Lime pressed | #cdffad | Hover and active |
| Lime pale | #e2f6d5 | Soft tint (#c5edab neutral) |
| Ink | #0e0f0c | Text and button labels |
| Deep green | #163300 | Dark green accent text |
| Body | #454745 | Paragraphs |
| Muted | #868685 | Secondary text |
| Canvas | #ffffff | Cards and page |
| Sage canvas | #e8ebe6 | Pale neutral background |
| Positive | #2ead4b | Success (#054d28 deep) |
| Warning | #ffd11a | Caution (#b86700 deep) |
| Negative | #d03238 | Error (#a72027 deep) |
| Accents | #ffc091 / #38c8ff | Orange and cyan illustration |

## Type
Wise Sans with Inter fallback.
- Mega display 126px / 900 with 107px leading; 96px / 900; 64px / 900; 40px / 900
- 47px / 400 for lighter statements; 32px and 24px at 600
- Body 20px, 16px, 14px at 400, strong at 600
- Caption 12px; buttons 16px / 600.
- Display leading is tighter than font size (about 0.85).

## Shape and space
- Radii: 8, 12, 16, 24 and full; buttons 24px, cards 16-24px.
- Spacing: 2, 4, 8, 12, 16, 24, 32, 48.
- Flat; soft tint changes and rounded white cards, minimal shadow.

## Components
- Lime primary button: ink label, 24px radius.
- Sage secondary; white tertiary with ink border.
- Circular icon button, 8px padding.
- Text input: white fill with ink border.
- White nav bar with 14px/600 links.
- Rounded white cards on sage canvas, calculator-style forms.

## Motion and density
- Motion is not specified.
- Medium density; huge headlines are balanced by compact forms.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Mega display | Wise Sans | 126px / 107px | 900 | 0 |
| Display XXL | Wise Sans | 96px / 82px | 900 | 0 |
| Display XL | Wise Sans | 64px / 54px | 900 | 0 |
| Light statement | Wise Sans | 47px / 70px | 400 | -0.11px |
| Display M | Wise Sans | 40px / 34px | 900 | 0 |
| Subhead | Inter | 32px / 38px, 24px / 31px | 600 | -0.96px, -0.48px |
| Large body | Inter | 20px / 30px | 400 | 0 |
| Body | Inter | 16px / 24px | 400 (600 strong) | 0 |
| Small body | Inter | 14px / 20px | 400 (600 strong) | 0 |
| Caption | Inter | 12px / 16px | 400 | 0 |
| Button | Inter | 16px / 24px | 600 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 12px 24px | 24px | #9fe870, ink label | Hover and active #cdffad |
| Secondary button | 12px 24px | 24px | #e8ebe6, ink label | |
| Tertiary button | 12px 24px | 24px | white, 1px ink border | |
| Icon button | 8px padding | full | white, ink glyph | |
| Text input | 12px 16px | 12px | white, 1px ink border | 16px text |
| Nav bar | 12px 24px | none | white, 14px/600 links | |
| Content card | 24px padding | 24px | white | Sits on sage canvas |
| Sage / green card | 24px padding | 24px | #e8ebe6 / #e2f6d5 | Feature tiles |
| Dark card | 24px padding | 24px | #0e0f0c with lime text | |
| Converter card | 24px padding | 24px | white, 1px ink border | Calculator-style form |
| Hero band | 48px 24px | none | sage or ink, 126px headline | Lime text on dark |
| Positive badge | 4px 12px | pill | #e2f6d5, deep green text | 14px/600 |
| Negative badge | 4px 12px | pill | red fill, white text | 14px/600 |
| Footer | 48px 24px | none | #0e0f0c | 14px |

## Borrow and avoid
Borrow:
- Pair one vivid accent with dark-green ink for a fresh fintech look.
- Use ultra-heavy display type tightly leaded for poster impact.
- Tint neutrals toward the brand hue instead of pure grey.

Avoid:
- Wise's lime-and-forest identity, flag logo and Wise Sans font.
- Copying their transfer calculator layout.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #9fe870;
  --color-action-pressed: #cdffad;
  --color-tint: #e2f6d5;
  --color-ink: #0e0f0c;
  --color-deep: #163300;
  --color-body: #454745;
  --color-muted: #868685;
  --color-canvas: #ffffff;
  --color-sage: #e8ebe6;
  --color-positive: #2ead4b;
  --color-negative: #d03238;
  --radius-field: 12px;
  --radius-card: 24px;
  --radius-pill: 9999px;
  --space-3: 12px;
  --space-6: 24px;
  --space-12: 48px;
  --font-display: "Wise Sans", Inter, system-ui, sans-serif;
  --font-text: "Inter", system-ui, sans-serif;
}
```
