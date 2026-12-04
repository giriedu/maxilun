# Mercury design brief

> A fintech site that swings between a deep violet night homepage and pale light product pages, tied together by one indigo action pill and very light type.

## Identity
Banking for startups, presented with a refined, slightly dreamy tone. The home page is dark ink-violet with translucent glass pills; product and pricing pages flip to near-white with lavender tints. A custom sans set at unusually light weights keeps it elegant rather than corporate.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Action indigo | #5266eb | Primary pill button |
| Periwinkle | #9cb4e8 | Tint on dark (20% glass) |
| Night | #171721 | Dark homepage canvas |
| Night raised | #1e1e2a | Cards on dark |
| Canvas | #fbfcfd | Light pages |
| Surface | #ffffff | Cards (#fbfbff faint tint) |
| Lavender | #edecfb | Light tint blocks |
| Ink | #28253b | Text on light |
| Ink secondary | #554e7b | Muted text on light |
| Text on dark | #ededf3 | Copy on night |
| Fog / slate | #c3c3cc / #70707d | Neutral greys |

## Type
arcadiaDisplay for headings, arcadia for text; weights are fractional (variable font).
- Display 52px / 480 / 1.1; stat figure 60px / 480; heading 42px / 480 / 1.15; 28px / 480 / 1.2
- Lead 24px / 480; large body 18px / 360 / 1.35; body 16px / 400 / 1.4
- UI 16px and 14px / 420; eyebrow 14px / 500; legal 12px.
- Hierarchy comes from size, not bold weight.

## Shape and space
- Radii: 4, 8, 12, 16, 32, pill 40; primary button 32px, glass pills 40px.
- Spacing: 8, 12, 16, 20, 24, 32, 40; section gaps 80px and 128px.
- Depth through translucent fills and tonal dark layers rather than shadows.

## Components
- Nav bar on night, 16px 32px padding, links as 40px-tall pills.
- Primary button: indigo, white label, 32px radius.
- Glass button on dark: rgba(175,178,206,0.2) fill, pill.
- Tint buttons: periwinkle 20% on dark; indigo 10% on light.
- Rounded cards on #ffffff and lavender blocks.
- Large stat numerals at 60px.

## Motion and density
- Motion is not specified.
- Spacious; large stats and few controls per screen.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | arcadiaDisplay | 52px / 1.1 | 480 | 0 |
| Stat figure | arcadiaDisplay | 60px / 1.1 | 480 | 0 |
| Heading 1 | arcadiaDisplay | 42px / 1.15 | 480 | +0.42px |
| Heading 2 | arcadiaDisplay | 28px / 1.2 | 480 | +0.42px |
| Lead | arcadiaDisplay | 24px / 1.2 | 480 | +0.48px |
| Large body | arcadia | 18px / 1.35 | 360 | 0 |
| Body | arcadia | 16px / 1.4 | 400 | 0 |
| UI | arcadia | 16px / 1.0 (14px small) | 420 | 0 to +0.07px |
| Eyebrow | arcadia | 14px / 1.0 | 500 | +0.28px |
| Legal | arcadia | 12px / 1.4 | 400 | +0.24px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Nav bar | 72px; 16px 32px | none | #171721, light text | Night homepage |
| Nav link | 40px; 0 20px | 40px pill | transparent | 16px/420 |
| Primary button | 40px; 0 20px | 32px | #5266eb, white label | Indigo pill |
| Glass button (dark) | 40px; 0 20px | 40px | rgba(175,178,206,0.2) | Light label |
| Tint button (dark) | 40px; 0 20px | 40px | rgba(156,180,232,0.2) | Light label |
| Tint button (light) | 40px; 0 20px | 40px | rgba(82,102,235,0.1), ink label | Small variant 32px tall, 0 16px, 14px text |
| Outline button (light) | 40px; 0 20px | 40px | rgba(112,115,147,0.1) | Ink label |
| Text input | 46px; left pad 20px | 32px | white | 16px text |
| Email capture | pill container | full | white | Input and button inside |
| Dark feature card | 32px padding | 12px | #1e1e2a, light text | 28px heading |
| Light feature card | 32px padding | 12px | #edecfb, ink text | Pricing card uses #fbfbff |
| Toggle | pill track | full | #5266eb | Muted ink labels |
| Accordion row | 10px 0 | none | transparent | 14px/420 |
| Stat block | none | none | 60px numerals on night | Light text |

## Borrow and avoid
Borrow:
- Use translucent pill buttons to make secondary actions work on both dark and light grounds.
- Choose light, fractional font weights for a premium calm feel.
- Alternate a dark hero world with light product pages under one action colour.

Avoid:
- Mercury's indigo plus violet-night identity, name and logo.
- Copying their custom Arcadia type or dashboard art.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #5266eb;
  --color-tint-dark: #9cb4e8;
  --color-night: #171721;
  --color-night-raised: #1e1e2a;
  --color-canvas: #fbfcfd;
  --color-surface: #ffffff;
  --color-lavender: #edecfb;
  --color-ink: #28253b;
  --color-ink-soft: #554e7b;
  --color-on-night: #ededf3;
  --radius-card: 12px;
  --radius-button: 32px;
  --radius-pill: 40px;
  --space-4: 16px;
  --space-8: 32px;
  --space-section: 80px;
  --font-display: "arcadiaDisplay", system-ui, sans-serif;
  --font-text: "arcadia", system-ui, sans-serif;
}
```
