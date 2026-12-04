# Composio design brief

> A dark developer-infrastructure page in near-black with one deep blue accent, a single sans family, and a four-pane terminal mockup lit by a blue glow.

## Identity
Written for engineers wiring tools into AI agents, so the page reads like documentation-grade infrastructure rather than a flashy AI start-up. The ground is black top to bottom; depth comes only from slightly lighter card surfaces. A 2x2 grid of code and output panes with a radial blue spotlight behind it is the recognisable image.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand blue | #0007cd | Primary buttons, wordmark, glow |
| Blue pressed | #0005a3 | Active button |
| Glow blue | #1a26ff | Spotlight behind hero |
| Ink | #ffffff | Headings |
| Body | #a8a8a8 | Paragraph text |
| Muted | #888888 | Secondary text |
| Canvas | #0f0f0f | Page ground |
| Deepest | #000000 | Deep bands |
| Card | #181818 | Card surface |
| Raised card | #222222 | Elevated surface and hairline |
| Hairline strong | #333333 | Visible borders |
| Cyan / violet | #00d4ff / #7b3aed | Minor accents |
| Error / success | #ff4d4d / #33d17a | State |

## Type
abcDiatype for everything except code (JetBrains Mono 13px).
- Display weight 500: 72/1.05 (-2.16px), 56 (-1.68), 44 (-1.32), 32 (-0.96), 24 (-0.5).
- Titles 18 and 16 at 600; body 16 and 14 at 400 with 1.5 line-height.
- Caption 13px; uppercase label 11px, 600, +0.88px tracking.
- Buttons and nav links 14px weight 500.

## Shape and space
- Radius: 4, 6, 8 (buttons), 12, 16, full.
- Spacing: 4, 8, 12, 16, 20, 24, 32, 48px; 96px between sections.
- Elevation by lightness steps of grey surfaces, not shadows.
- Borders are 1px dark greys (#1a1a1a to #333333).

## Components
- Primary button: blue fill, white 14px medium label, 8px radius (not a pill).
- Terminal quad: four dark panes in a grid, code in mono, blue glow behind.
- Cards: #181818 with a subtle border, hover steps lighter.
- Navigation: black bar, white 14px links.
- Caption labels in small uppercase with wide tracking.

## Motion and density
- Motion not specified beyond the static glow.
- Moderate density: big display type, then compact tech panels.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display mega | abcDiatype | 72/1.05 | 500 | -2.16px |
| Display XL | same | 56/1.05 | 500 | -1.68px |
| Display L | same | 44/1.1 | 500 | -1.32px |
| Display M | same | 32/1.15 | 500 | -0.96px |
| Display S | same | 24/1.25 | 500 | -0.5px |
| Title | same | 18/1.4, 16/1.4 | 600 | 0 |
| Body | same | 16/1.5, 14/1.5 | 400 | 0 |
| Caption | same | 13/1.4 | 400 | 0 |
| Eyebrow | same | 11/1.4 | 600 | 0.88px uppercase |
| Button / nav | same | 14/1 and 14/1.4 | 500 | 0 |
| Code | JetBrains Mono, Fira Code | 13/1.5 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Top nav | 64px tall | 0 | #0f0f0f, white text | 14px weight 500 |
| Primary button | 40px, 10px 18px | 8px | #0007cd, white | Active #0005a3; glow tone #1a26ff |
| Secondary button | 40px, 10px 18px | 8px | #222222, white | Dark chip look |
| Outline button | 40px, 9px 17px | 8px | transparent, 1px border | White label |
| Text / search input | 44px / 40px, 12px 16px | 8px | #181818, 1px #222222 | White 16px text |
| Feature card | 28px | 16px | #181818 | 18px semibold title, #a8a8a8 body |
| Toolkit card | 20px | 12px | #181818 | 40px icon tile #222222, radius 8px |
| Terminal grid | 32px | 16px | #000000 | Panes #181818, radius 12px, padding 20px |
| Code block | 20px | 12px | #000000 | 13px mono, #a8a8a8 text |
| Spotlight card | 48px | 16px | #181818 with blue glow | 32px display text |
| Badge | 4px 10px | pill | #222222 | 11px caps tracking 0.88px |
| Testimonial card | 24px | 12px | #181818 | 16px body |
| CTA band | 96px | 0 | #0f0f0f | 44px display |
| Footer | 64px 48px | 0 | #0f0f0f | #a8a8a8 14px links |

## Borrow and avoid
Borrow: build depth with stepped surface lightness on a black floor; limit the accent to buttons and one glow; use a mono face only inside code surfaces.
Avoid: the brand wordmark and its blue as an identity; the exact four-pane terminal illustration.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #0f0f0f;
  --color-canvas-deep: #000000;
  --color-card: #181818;
  --color-card-raised: #222222;
  --color-rule: #222222;
  --color-text: #ffffff;
  --color-text-soft: #a8a8a8;
  --color-action: #0007cd;
  --color-action-pressed: #0005a3;
  --color-accent-cyan: #00d4ff;
  --color-accent-violet: #7b3aed;
  --radius-control: 8px;
  --radius-card: 16px;
  --space-card: 28px;
  --space-section: 96px;
  --font-sans: 'abcDiatype', ui-sans-serif, system-ui, sans-serif;
  --font-mono: 'JetBrains Mono', monospace;
}
```
