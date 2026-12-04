# Kraken design brief

> A trustworthy white crypto-exchange interface led by a single saturated purple, with whisper-light shadows and 12px-radius buttons.

## Identity
Positions a crypto exchange as professional and approachable rather than speculative. White pages and cool blue-grey neutrals keep it sober; purple does the branding in buttons and links. Bold display type with tightened tracking gives headlines authority.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand purple | #7132f5 | Primary buttons, links, accents |
| Purple dark | #5741d8 | Outlined button borders and text |
| Purple deep | #5b1ecf | Deepest brand shade |
| Purple tint | rgba(133,91,251,0.16) | Subtle button fill |
| Ink | #101114 | Text |
| Cool grey | #686b82 | Neutral, borders at 24% |
| Silver blue | #9497a9 | Secondary text |
| Divider | #dedee5 | Borders |
| Canvas | #ffffff | Surfaces |
| Success | #149e61 | Positive badges (16% fill, text #026b3f) |

## Type
Kraken-Brand for display, Kraken-Product for UI, with IBM Plex Sans and Helvetica as fallbacks.
- Hero 48px / 700 / 1.17 / -1px; section 36px / 700 / -0.5px; sub-heading 28px / 700
- Feature title 22px / 600 / 1.2
- Body and buttons 16px / 400-600 / 1.38
- Caption 14px; small 12px; a 7px uppercase micro label exists.
- Tracking is negative only on display sizes.

## Shape and space
- Radii: 3, 6, 8, 10, 12, 16, full; buttons fixed at 12px.
- Spacing runs in small steps from 1 to 25px; common values 8, 12, 16, 24.
- Shadows are barely visible: 0 4px 24px at 3% black, and a 1px micro lift.
- Breakpoints: 375, 425, 640, 768, 1024, 1280, 1536.

## Components
- Primary button: purple fill, white text, 13px 16px padding, 12px radius.
- Outlined button: white with 1px dark-purple border and text.
- Subtle button: purple tint fill with purple text, 8px padding.
- White button: 10px radius with the soft shadow.
- Grey secondary: 8% blue-grey fill, ink text.
- Badges: success green tint (6px radius) and neutral grey tint (8px radius).

## Motion and density
- Motion is not specified.
- Medium density; plenty of white around feature blocks.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | Kraken-Brand | 48px / 1.17 | 700 | -1px |
| Section heading | Kraken-Brand | 36px / 1.22 | 700 | -0.5px |
| Sub-heading | Kraken-Brand | 28px / 1.29 | 700 | -0.5px |
| Feature title | Kraken-Product | 22px / 1.2 | 600 | normal |
| Body | Kraken-Product | 16px / 1.38 | 400 (500 for emphasis) | normal |
| Button | Kraken-Product | 16px / 1.38 | 500-600 | normal |
| Caption | Kraken-Product | 14px / 1.43-1.71 | 400-700 | normal |
| Small | Kraken-Product | 12px / 1.33 | 400-500 | normal |
| Micro label | Kraken-Product | 7px / 1.0 | 500 | uppercase |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 13px 16px | 12px | #7132f5, white label | Never a pill |
| Outlined button | 13px 16px | 12px | white, 1px #5741d8 border and text | Secondary action |
| Subtle button | 8px padding | 12px | rgba(133,91,251,0.16), purple label | Quiet action |
| White button | 13px 16px | 10px | white, ink label, 0 4px 24px at 3% | Floating on tints |
| Grey button | 13px 16px | 12px | rgba(148,151,169,0.08), ink label | Neutral |
| Success badge | small | 6px | rgba(20,158,97,0.16), text #026b3f | Positive status |
| Neutral badge | small | 8px | rgba(104,107,130,0.12), text #484b5e | Default tag |
| Elevated surface | not measured | 10-16px available | white; 0 4px 24px at 3% or 0 1px 4px at 4% | Shadows stay whisper-level |
| Divider | 1px | none | #dedee5 | Cool grey at 24% for borders |
| Link | none | none | #7132f5 text | Brand purple |
| Breakpoints | 375, 425, 640, 768, 1024, 1280, 1536 | n/a | n/a | Responsive steps |

## Borrow and avoid
Borrow:
- Ship one brand hue in three controlled shades and forbid any other purple.
- Use translucent tints for secondary buttons so they inherit the brand colour.
- Keep shadows near-invisible to stay calm in finance contexts.

Avoid:
- Kraken's purple identity, the logo, or the proprietary font names as your own.
- Copying hero copy or exchange screenshots.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-brand: #7132f5;
  --color-brand-dark: #5741d8;
  --color-brand-deep: #5b1ecf;
  --color-brand-tint: rgba(133, 91, 251, 0.16);
  --color-ink: #101114;
  --color-neutral: #686b82;
  --color-muted: #9497a9;
  --color-divider: #dedee5;
  --color-canvas: #ffffff;
  --color-positive: #149e61;
  --radius-chip: 6px;
  --radius-card: 10px;
  --radius-control: 12px;
  --space-2: 8px;
  --space-4: 16px;
  --shadow-soft: 0 4px 24px rgba(0, 0, 0, 0.03);
  --font-display: "Kraken-Brand", "IBM Plex Sans", Helvetica, sans-serif;
  --font-ui: "Kraken-Product", "Helvetica Neue", Helvetica, sans-serif;
}
```
