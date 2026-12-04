# NVIDIA design brief

> An angular, engineering-document site alternating black chapters and paper-white bodies, with one blazing green on every CTA and tiny corner squares.

## Identity
Dense, factual and precise: it reads like technical documentation that learned graphic design. Hero and footer sections are deep black with large photography or 3D renders; the body is flat white with hairline-bordered cards. Corners are almost square, and weight (not size) creates hierarchy.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Green | #76b900 | CTAs, active tabs, corner squares (dark #5a8d00) |
| On-green | #000000 | Label on green |
| Canvas | #ffffff | Body sections |
| Black | #000000 | Hero and footer chapters |
| Soft surface | #f7f7f7 | Card fills |
| Elevated dark | #1a1a1a | Layers on black |
| Body | #1a1a1a | Paragraphs |
| Muted greys | #757575, #898989, #a7a7a7 | Secondary text |
| Hairline | #cccccc (strong #5e5e5e on dark) | Borders |
| Link blue | #0046a4 | Inline links |
| Error / warning | #e52020 / #df6500 | State colors |
| Accents | yellow #feeeb2, purple #952fc6, lime #bff230 | Occasional tags |

## Type
- A single corporate sans (NVIDIA-EMEA).
- Display 48px/700 and 36px/700; headings 24, 22 (400), 20, 18 at 700; card title 17px/700.
- Body 16px and 15px at 400; strong 16px/700.
- Buttons 18, 16, 14.4px at 700; captions 14px bold uppercase, 12px, 11px, 10px uppercase.
Weight contrast of 400 versus 700 does most of the work.

## Shape and space
- Radius: 1px, 2px (almost everything), none for bands, pill only where needed.
- Spacing: 2, 4, 8, 12, 16, 24, 32, with 64px sections.
- Hairline borders and soft surfaces, not shadows.

## Components
- Primary button: green, black bold label, 2px radius, 44px tall, 11x24 padding; an outline variant exists.
- Cards: white with 2px radius and 24px padding.
- Corner square: roughly 12px green square on one corner of resource cards.
- Hero chapter: black, 80x48 padding, white headline, one green CTA.
- Utility bar and CTA strip on black or solid green.

## Motion and density
- Not specified.
- Dense and information-heavy.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL / L | NVIDIA-EMEA | 48px / 1.25, 36px / 1.25 | 700 | 0 |
| Heading | NVIDIA-EMEA | 24px / 1.25, 20px / 1.25, 18px / 1.4 | 700 | 0 |
| Heading light | NVIDIA-EMEA | 22px / 1.75 | 400 | 0 |
| Card title | NVIDIA-EMEA | 17px / 1.47 | 700 | 0 |
| Body | NVIDIA-EMEA | 16px / 1.5, 15px / 1.67 | 400 (strong 700) | 0 |
| Button | NVIDIA-EMEA | 18px, 16px, 14.4px | 700 | 0.144px on the small size |
| Caption | NVIDIA-EMEA | 14px / 1.43 | 700 | uppercase |
| Small caption | NVIDIA-EMEA | 12px, 11px, 10px | 400-700 | 10px uppercase |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 44px, 11px 24px | 2px | #76b900 fill, black 16px/700 | Active #5a8d00; disabled #f7f7f7 with #a7a7a7 text |
| Outline button | 11px 13px | 2px | transparent, ink text | White text on dark |
| Tab | 10px 18px | 2px | transparent; active black fill, white text | 14.4px/700 |
| Text input | 44px, 12px 16px | 2px | white | 16px body |
| Search input | 40px, 10px 16px | 2px | white | Same face as input |
| Product and resource card | 24px | 2px | white, 1px #cccccc | Resource cards carry the 12px green corner square |
| Feature card | 32px | 2px | white | Stat callout also 32px |
| Hero chapter | 80px 48px | 0 | black, white 48px headline | One green CTA |
| CTA strip | 64px 48px | 0 | black or solid green | 24px heading |
| Utility bar | 32px | 0 | black, 12px text | Above main nav |
| Primary nav | 64px | 0 | black, white 16px/700 | Sub-nav strip 56px on #f7f7f7 |
| Breadcrumb bar | 48px | 0 | #f7f7f7 | 14px caps |
| Tag badge | 4px 10px | 2px | #f7f7f7, body text | 14px caps |
| Footer | 64px 48px | 0 | black, white at 70% | 15px |

## Borrow and avoid
Borrow: alternate dark and light chapters in a predictable rhythm; keep corners nearly square for a technical feel; use one corner marker as a recurring signature.
Avoid: the NVIDIA wordmark, eye mark and typeface; their product renders and photography.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-green: #76b900;
  --color-green-deep: #5a8d00;
  --color-on-green: #000000;
  --color-canvas: #ffffff;
  --color-black: #000000;
  --color-soft: #f7f7f7;
  --color-elevated: #1a1a1a;
  --color-mute: #757575;
  --color-line: #cccccc;
  --color-link: #0046a4;
  --color-error: #e52020;
  --radius-control: 2px;
  --space-1: 4px;
  --space-3: 12px;
  --space-6: 24px;
  --space-section: 64px;
  --size-button: 44px;
  --font-sans: "NVIDIA-EMEA", Arial, sans-serif;
}
```
