# Mintlify design brief

> Documentation tooling with two moods: airy sky-gradient marketing heroes and compact, code-first docs surfaces, tied together by one mint green.

## Identity
The audience is developers and the teams who write docs for them. Marketing pages borrow soft cream-to-blue skies and cloud backdrops; the docs themselves are plain, white, and dense. Buttons are black pills, and green appears as an accent for emphasis, not as the main button color.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Ink / primary | #0a0a0a | Text, black pill buttons, dark canvas |
| Mint green | #00d4a4 | Accent button, highlights (deep #00b48a, soft #7cebcb) |
| Canvas | #ffffff | Page |
| Surfaces | #f7f7f7, #fafafa | Cards, bands |
| Code surface | #1c1c1e | Code blocks |
| Hairline | #e5e5e5 (soft #ededed, dark #1f1f1f) | Borders |
| Grey ramp | #3a3a3c, #5a5a5c, #888888, #a8a8aa | Secondary text steps |
| Dark muted text | #b3b3b3 | Copy on dark |
| Sky gradient | #87a8c8 to #f5e9d8 | Hero backdrop |
| Dark hero | #1a3d4a to #2d5a4f | Alternate hero |
| Semantic | blue #3772cf, amber #c37d0d, error #d45656, annotate #1ba673 | Tags and callouts |
| Testimonial orange | #f55a3c (deep #cc3a1f) | Quote cards |

## Type
- Inter for prose, Geist Mono for code.
- Display 72px/600/1.05/-2px; 56/1.1/-1.5; 48/1.1/-1; 36/1.2/-0.5; 28, 22, 18 at 600.
- Body 16px and 14px at 400 or 500, line 1.5; caption 13px; micro 12px, and 11px/600 uppercase.
- Button 14px/500. Code 14 and 13px.
Headlines are tight and heavy; reading text stays regular.

## Shape and space
- Radius: 4, 6, 8 (inputs), 12 (cards), 16, 24, full for pill buttons.
- Spacing 4 to 40px, then sections at 48, 64, 96 and hero 120px.
- Borders over shadows.

## Components
- Primary button: black pill, white 14px/500 label, 10x20 padding; secondary is a transparent outlined pill; an accent variant is green.
- Cards: 12px radius with 24px padding; pricing card 32px padding, featured variant distinguished.
- Text input: 40px tall, 8px radius; search pill 36px.
- Segmented and pill tabs, monthly/yearly toggle, discount and type badges.
- Testimonial cards, some on the orange fill.

## Motion and density
- Not specified.
- Marketing is airy; docs surfaces are compact.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero display | Inter | 72px / 1.05 | 600 | -2px |
| Display L | Inter | 56px / 1.1 | 600 | -1.5px |
| Heading 1 / 2 | Inter | 48px / 1.1, 36px / 1.2 | 600 | -1px, -0.5px |
| Heading 3 / 4 / 5 | Inter | 28px / 1.25, 22px / 1.3, 18px / 1.4 | 600 | 0 |
| Subtitle | Inter | 18px / 1.5 | 400 | 0 |
| Body | Inter | 16px and 14px / 1.5 | 400, medium 500 | 0 |
| Caption and micro | Inter | 13px / 1.4, 12px / 1.4 | 400-600 | 0 |
| Micro caps | Inter | 11px / 1.4 | 600 | +0.5px, uppercase |
| Button | Inter | 14px / 1.3 | 500 | 0 |
| Code | Geist Mono | 14px / 1.5, 13px / 1.4 | 400 (inline 500) | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 10px 20px | pill | #0a0a0a fill, white 14px/500 | Pressed #1c1c1e; disabled #e5e5e5 fill, #a8a8aa text |
| Accent button | 10px 20px | pill | #00d4a4 fill, ink label | Green call to action |
| Secondary button | 10px 20px | pill | transparent, 1px #e5e5e5 | On dark: white fill, ink label |
| Ghost button | 8px 12px | 8px | transparent | Low emphasis |
| Text input | 40px, 12px 16px | 8px | white, 1px hairline | Focus: 2px green border |
| Search pill | 36px, 8px 16px | 8px | #f7f7f7, 1px hairline | Steel placeholder |
| Pill tab | 8px 16px | pill | white, 1px hairline | Active: black fill, white text |
| Segmented tab | 12px 16px | none | transparent | Active: 2px ink underline |
| Card | 24px | 12px | white, 1px #e5e5e5 | Feature card: #f7f7f7 at 32px |
| Pricing card | 32px | 12px | white, 1px hairline | Featured: 2px green border plus rgba(0,212,164,0.08) 0 8px 24px |
| Testimonial card | 32-96px | 12px | #f55a3c with white text, or white with hairline | Orange is the feature variant |
| Badges | 2px 6-8px | pill or 6px | green discount, red required, tinted blue tag | 11-13px text |
| Code block | 16px | 8px | #1c1c1e, header row with hairline #1f1f1f | Copy button 1px dark border |
| Hero mockup | 0 | 12px | white, 1px #ededed, 0 24px 48px -8px at 12% | Over sky gradient hero, 120px padding |

## Borrow and avoid
Borrow: split a product site into a soft atmospheric marketing mode and a plain docs mode; make the main button a quiet black pill and keep the brand color for accents; give code its own dark surface.
Avoid: the Mintlify name, wordmark and cloud illustrations; the precise mint-and-sky combination.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-ink: #0a0a0a;
  --color-mint: #00d4a4;
  --color-mint-deep: #00b48a;
  --color-canvas: #ffffff;
  --color-surface: #f7f7f7;
  --color-code: #1c1c1e;
  --color-line: #e5e5e5;
  --color-steel: #5a5a5c;
  --color-quote: #f55a3c;
  --radius-input: 8px;
  --radius-card: 12px;
  --radius-pill: 9999px;
  --space-card: 24px;
  --space-section: 96px;
  --space-hero: 120px;
  --font-sans: "Inter", sans-serif;
  --font-mono: "Geist Mono", ui-monospace, monospace;
}
```
