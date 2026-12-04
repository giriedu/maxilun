# Resend design brief

> A pure-black developer site where giant editorial serif headlines, code windows and faint colored glows replace all decoration.

## Identity
Email infrastructure marketed with print-magazine confidence. The surface is black with off-white text; depth comes from translucent hairlines and soft 6 to 9 percent glows in orange, blue, green or red behind sections. There is no ornament beyond type, code and atmosphere.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #000000 | Page |
| Card / raised / deep | #0a0a0c / #101012 / #06060a | Surface steps |
| Ink / primary | #fcfdff | Headlines, primary button fill |
| Body | rgba(252,253,255,0.86) | Paragraphs (secondary at 0.7) |
| Muted | #a1a4a5, #888e90, #464a4d | Grey text steps |
| Hairline | rgba(255,255,255,0.06) (strong 0.14) | Borders |
| Orange | #ff801f | Accent with glow |
| Yellow | #ffc53d | Accent |
| Blue | #3b9eff | Links and accent glow |
| Green | #11ff99 | Success accent |
| Red | #ff2047 | Error accent |
| Light surface | #f1f7fe | Light inset panels |

## Type
- Domaine Display serif 400 for hero: 96px/-0.96 and 76.8px/-0.768, with stylistic sets ss01, ss04, ss11 on.
- ABC Favorit for 56px headings (-2.8px tracking), subtitles and 16px body (-0.8px).
- Inter for UI: 24 and 20px/500, 18, 14, 12px.
- Geist Mono 13px for code.
Tracking is very tight on mid-size Favorit text.

## Shape and space
- Radius: 4, 6, 8 (buttons, inputs), 12 (cards and code windows), 16, full.
- Spacing 2 to 48px; sections 96px and bands 128px.
- Hairlines from translucent white; no solid shadows.

## Components
- Primary button: off-white fill, black label, 8px radius, 36px tall, 8x16 padding.
- Text input: 40px tall, 10x14 padding, 8px radius.
- Feature card: 12px radius, 32px padding, optionally with a hairline border.
- Code window: 12px radius dark panel with Geist Mono.
- Colored glow behind hero or card for atmosphere.

## Motion and density
- Not specified.
- Spacious with big serif display text.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero display | Domaine Display | 96px / 1.0 and 76.8px / 1.0 | 400 | -0.96px, -0.768px; ss01, ss04, ss11 |
| Display L | ABC Favorit | 56px / 1.2 | 400 | -2.8px |
| Heading M / S | Inter | 24px / 1.5, 20px / 1.3 | 500 | -0.4px, -0.3px |
| Subtitle | ABC Favorit | 20px / 1.3 | 400 | 0 |
| Body L | Inter | 18px / 1.5 | 400 | 0 |
| Body | ABC Favorit | 16px / 1.5 | 400 | -0.8px |
| Small UI | Inter | 14px / 1.43 | 400 | 0 |
| Button | Inter 14px/500; ABC Favorit nav 14px/500 | 14px / 1.43 | 500 | +0.35px on Favorit nav |
| Caption | Inter | 12px / 1.5 | 400 | 0 |
| Code | Geist Mono | 13px / 1.6 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 36px, 8px 16px | 8px | #fcfdff fill, black label | Pressed #f1f7fe |
| Ghost button | 36px, 8px 16px | 8px | #101012 fill, ink label | Low emphasis |
| Outline button | 36px, 7px 15px | 8px | black fill, hairline border | 1px translucent white edge |
| Text input | 40px, 10px 14px | 8px | #0a0a0c | 14px text |
| Hero stripe | 96px 32px | 0 | black, 96px serif headline | Colored glow behind |
| Feature card | 32px | 12px | #0a0a0c, optional hairline | Glow variants use orange, blue, green or red |
| Pricing tier | 32px | 12px | #0a0a0c; featured #101012 | Same type |
| Code window | 24px | 12px | #06060a, 13px mono | Tabs: 6px 12px, 6px radius |
| Email mockup | 0 | 12px | #0a0a0c | Product preview |
| Badge pill | 4px 10px | pill | #101012, 12px | Muted body text |
| Status dot | 8px | full | #11ff99 | Success |
| Nav bar | 64px | 0 | black | Sub-nav pill: 6px 14px on #101012 |
| Footer | 64px 32px | 0 | black | 14px at 70% ink |

## Borrow and avoid
Borrow: a serif display over a black dev-tool page for editorial weight; translucent-white hairlines; low-opacity colored glows instead of gradients on elements.
Avoid: the Resend name, logo and licensed fonts; their code snippets and glow arrangement as-is.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #000000;
  --color-card: #0a0a0c;
  --color-raised: #101012;
  --color-deep: #06060a;
  --color-ink: #fcfdff;
  --color-body: rgba(252, 253, 255, 0.86);
  --color-muted: #a1a4a5;
  --color-line: rgba(255, 255, 255, 0.06);
  --color-line-strong: rgba(255, 255, 255, 0.14);
  --color-orange: #ff801f;
  --color-blue: #3b9eff;
  --color-green: #11ff99;
  --radius-control: 8px;
  --radius-card: 12px;
  --space-section: 96px;
  --space-band: 128px;
  --font-display: "Domaine Display", serif;
  --font-sans: "ABC Favorit", "Inter", system-ui, sans-serif;
  --font-mono: "Geist Mono", ui-monospace, monospace;
}
```
