# OpenCode design brief

> A marketing page typeset like a README in one monospace face on warm off-white, with square-ish boxes and bracketed ASCII bullets.

## Identity
Everything is set in Berkeley Mono, from the hero line to the legal text, so the page feels like a man page or a terminal output. The palette is paper-warm and almost black. A dark terminal mockup is the one heavy block; interactive pieces are small 4px rectangles, and lists use plain-text markers such as [+] and [-].

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Ink / primary | #201d1d | Text, primary button, dark panels |
| Deep ink | #0f0000 | Pressed primary |
| Canvas | #fdfcfc | Page background, text on dark |
| Soft surface | #f8f7f7 | Inputs, testimonial rows |
| Card surface | #f1eeee | Install snippets, disabled button |
| Charcoal | #302c2c | Elevated dark rows |
| Body | #424245 | Paragraph text |
| Mute | #646262 | Secondary text, strong hairline |
| Ash | #9a9898 | Muted text on dark |
| Hairline | rgba(15,0,0,0.12) | Dividers |
| Accent blue | #007aff | Links, focus |
| Warning | #ff9f0a | Caution |
| Danger | #ff3b30 | Errors |
| Success | #30d158 | Confirmations |

## Type
- Berkeley Mono only, in four or five sizes.
- Hero 38/700/1.5; section heading 16/700.
- Body 16/400/1.5; strong 16/500; tight 16/500/1.0.
- Buttons 16/500 with 2.0 line-height; captions 14/400/2.0.
- Hierarchy through weight and bracket markers, not through many sizes.

## Shape and space
- Radius 4px on every interactive piece, 0 for everything structural.
- Spacing 1, 4, 8, 12, 16, 24, 32; sections 96px.
- Flat: no elevation, 12% ink hairlines for rows.
- Nav 56px; footer padding 32px.

## Components
- Primary button: dark ink, 36px tall, 4x20 padding, 4px radius.
- Secondary: canvas fill with outline.
- Tab button: transparent, square, 8x16 padding.
- Input: soft fill, 40px, 4px radius.
- Install snippet: grey card, 12x16 padding.
- Terminal mockup hero: dark block, 64x32 padding, prompt rows on charcoal.
- News badge: dark pill-free tag with 2x8 padding.
- List, FAQ and chart rows divided by hairlines.

## Motion and density
- Motion: not specified.
- Readable and sparse in rhythm, with consistently tall line-heights.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display | Berkeley Mono | 38px / 1.5 | 700 | 0 |
| Section label / heading | Berkeley Mono | 16px / 1.5 | 700 | 0 |
| Body | Berkeley Mono | 16px / 1.5 | 400 | 0 |
| Body strong | Berkeley Mono | 16px / 1.5 | 500 | 0 |
| Body tight | Berkeley Mono | 16px / 1.0 | 500 | 0 |
| Link | Berkeley Mono | 16px / 1.5 | 400 | 0 |
| Button | Berkeley Mono | 16px / 2.0 | 500 | 0 |
| Caption | Berkeley Mono | 14px / 2.0 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 36px, 4px 20px | 4px | #201d1d, cream text | Active #0f0000 |
| Secondary button | 4px 20px | 4px | #fdfcfc, ink text | |
| Tab button | 8px 16px | 0 | Transparent, #646262 text | Active: ink text |
| Disabled button | as primary | 4px | #f1eeee fill, #9a9898 text | |
| News badge | 2px 8px | 4px | #201d1d, cream 14px text | |
| Text input | 40px, 8px 12px | 4px | #f8f7f7 | Focus: white fill |
| Textarea | 12px | 4px | #f8f7f7 | |
| Install snippet | 12px 16px | 4px | #f1eeee | Mono 16px |
| Hero terminal mockup | 64px 32px | 0 | #201d1d, cream text | Prompt rows #302c2c, 8px 12px, 4px radius |
| List / FAQ row | 8px 0; 12px 0 | 0 | Canvas, no border | ASCII bracket bullets |
| Testimonial row | 16px 20px | 4px | #f8f7f7 | |
| Chart tile | 16px | 0 | Canvas | 14px caption |
| Primary nav | 56px | 0 | #fdfcfc, 16px 500 links | |
| Footer | 32px 0 | 0 | Canvas, 14px #424245 | |

## Borrow and avoid
Borrow: a single monospace voice for developer tools; ASCII bullets as ornament; reserve one dark block for the product shot.
Avoid: the OpenCode name and wordmark; the Berkeley Mono licence and the exact bracket glyph treatment.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-ink: #201d1d;
  --color-ink-deep: #0f0000;
  --color-canvas: #fdfcfc;
  --color-soft: #f8f7f7;
  --color-card: #f1eeee;
  --color-body: #424245;
  --color-mute: #646262;
  --color-dark-raised: #302c2c;
  --color-hairline: rgba(15, 0, 0, 0.12);
  --color-accent: #007aff;
  --color-warning: #ff9f0a;
  --color-danger: #ff3b30;
  --radius-control: 4px;
  --space-sm: 8px;
  --space-xl: 24px;
  --space-section: 96px;
  --font-mono: "Berkeley Mono", ui-monospace, monospace;
}
```
