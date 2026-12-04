# MongoDB design brief

> A two-mood database site: deep teal hero bands with neon-green pill buttons, and clean white documentation, pricing and course surfaces with colourful category tags.

## Identity
Speaks to developers and learners at once. Dark teal bands carry the headline, a terminal-style code card and the signature bright green pill; below it the page turns white, with outlined cards, a three-tier pricing table and course grids. The geometric Euclid Circular A face ties both moods together.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Neon green | #00ed64 | Primary pill button |
| Green pressed | #00b545 | Hover and active |
| Dark green | #00684a | Text links, mid brand tone |
| Mint tint | #c3f0d2 / #e3fcef | Featured tier highlight |
| Deep teal | #001e2b | Hero bands, footer, code cards, ink |
| Teal | #003d4f | Mid dark surfaces |
| Canvas | #ffffff | Documentation and pricing |
| Soft surfaces | #f9fbfa / #f4f7f6 | Alternate bands |
| Rule | #e1e5e8 | Card borders |
| Rule strong | #c1ccd6 | Outline button border |
| Muted | #a8b3bc | Text on dark |
| Tag colours | #7b3ff2 / #fa6e39 / #f06bb8 / #3d4f9f | Course category tags |
| Warning | #fff8e0 on #946f3f | Notice bar |

## Type
Euclid Circular A; Source Code Pro for code.
- Display weight 500: 72/1.1 (-1.5px), 56, 48, 36, 28, 22.
- Small heading 18 at 600; subtitle 18; body 16/1.55; small 14.
- Caption 13; micro 12; uppercase label 11px at 600 with 1px tracking.
- Buttons 14px at 600.

## Shape and space
- Radius: 4, 6, 8, 12 (cards), 16, 24, full (buttons).
- Spacing: 4 to 40px steps; section gaps 48, 64, 96 and 120px for hero.
- Cards use a 1px light border, no shadow; dark cards fill with deep teal.

## Components
- Primary button: green pill, deep-teal label, padding 10x22.
- Secondary: transparent pill with 1px grey (or dark teal) border.
- Ghost button 8px radius; link button in dark green.
- Cards for features, deployment options, courses and certifications: 12px radius, 20 to 32px padding.
- Pricing: Free, Flex and Dedicated tiers with a mint-highlighted featured tier.
- Code mockup card with terminal-style dark ground.

## Motion and density
- Motion not specified.
- Marketing sections are roomy; learning catalogues are dense card grids.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero display | Euclid Circular A | 72/1.1 | 500 | -1.5px |
| Display L | same | 56/1.15 | 500 | -1px |
| Heading 1 / 2 | same | 48/1.2 and 36/1.25 | 500 | -0.5px |
| Heading 3 / 4 | same | 28/1.3 and 22/1.35 | 500 | 0 |
| Heading 5 / subtitle | same | 18/1.4 (600) and 18/1.5 (400) | 600 / 400 | 0 |
| Body | same | 16/1.55 and 14/1.5 | 400 (500 for emphasis) | 0 |
| Caption | same | 13/1.4 | 400 / 600 | 0 |
| Micro label | same | 12/1.4 | 500 | 0 |
| Eyebrow | same | 11/1.4 | 600 | 1px uppercase |
| Button | same | 14/1.3 | 600 | 0 |
| Code | Source Code Pro | 14/1.55 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 10px 22px | pill | #00ed64, #001e2b label | Pressed #008c34; disabled #e1e5e8 with #a8b3bc |
| Secondary button | 10px 22px | pill | transparent, 1px #c1ccd6 | On dark: white label, 1px #1c2d38 |
| Ghost / link button | 8px 12px | 8px | transparent | Link text #00684a, 14px weight 500 |
| Text input | 44px, 12px 16px | 8px | white, 1px #c1ccd6 | Focus: 2px #00684a border |
| Search field | 44px (56px large) | 8px | #f9fbfa / white, 1px #c1ccd6 | Placeholder #5c6c7a |
| Card | 24px (32px for feature) | 12px | white, 1px #e1e5e8 | Dark feature card: #001e2b, white text |
| Pricing card | 32px | 12px | white, 1px border | Featured: #e3fcef fill, 2px #00ed64 border |
| Pill tab | 8px 16px | pill | transparent, 1px #e1e5e8 | Active: #001e2b fill, white text |
| Segmented tab | 12px 16px | 0 | underline only | Active: 2px #00684a underline and text |
| Badge | 2px 8px | 6px | green #00ed64, purple #7b3ff2, or orange #fa6e39 | 13px semibold; soft green pill 4px 10px #c3f0d2 |
| Hero band | 120px | 0 | #001e2b, white text | Platform card #00684a, radius 16px, padding 32px |
| Code block | 16px | 8px | #001e2b, white 14px mono | Mockup card radius 12px, padding 20px |
| Comparison row | 16px 24px | 0 | 1px #eceff1 below | Table border #e1e5e8, radius 8px |
| Footer | 64px 48px | 0 | #001e2b | #a8b3bc links, 14px |

## Borrow and avoid
Borrow: alternate dark hero bands with white utility surfaces; use one loud pill colour on dark; colour-code categories with small tags.
Avoid: the leaf logo, the exact neon green as an identity, the typeface files and course content.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-leaf: #00ed64;
  --color-leaf-pressed: #008c34;
  --color-leaf-deep: #00684a;
  --color-ink: #001e2b;
  --color-ink-soft: #3d4f5b;
  --color-muted: #5c6c7a;
  --color-surface: #f9fbfa;
  --color-tint: #e3fcef;
  --color-rule: #e1e5e8;
  --color-rule-strong: #c1ccd6;
  --radius-field: 8px;
  --radius-card: 12px;
  --radius-pill: 9999px;
  --space-card: 24px;
  --space-section: 96px;
  --font-sans: 'Euclid Circular A', sans-serif;
  --font-mono: 'Source Code Pro', monospace;
}
```
