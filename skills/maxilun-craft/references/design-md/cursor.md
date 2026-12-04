# Cursor design brief

> A warm cream, magazine-like developer-tool page with one orange action color and pastel chips that mark AI steps.

## Identity
Instead of the usual dark IDE look, this brand uses paper-toned canvas, brown-black ink and regular-weight headlines with tight tracking, which reads editorial and calm. Orange is saved for the main call to action; mockups of the editor carry most of the visual interest.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Orange | #f54e00 | Primary buttons, wordmark |
| Orange pressed | #d04200 | Active button |
| Ink | #26251e | Headlines, download button |
| Body | #5a5852 | Paragraphs |
| Muted | #807d72 | Captions |
| Canvas | #f7f7f4 | Page |
| Soft canvas | #fafaf7 | Code panes |
| Card | #ffffff | Cards, inputs |
| Hairline | #e6e5e0 | Card borders |
| Timeline pastels | #dfa88f, #9fc9a2, #9fbbe0, #c0a8dd, #c08532 | Thinking, grep, read, edit, done chips |
| Error / success | #cf2d56 / #1f8a65 | Status |

## Type
CursorGothic for everything, JetBrains Mono for code.
- 72px / 400 / 1.1, tracking -2.16px: hero
- 36px, 26px, 22px at weight 400 with slight negative tracking
- 18px and 16px / 600: card titles
- 16px / 400 / 1.5: body; 14px for nav and buttons at 500
- 11px / 600 caps, tracking 0.88px: chip labels
- 13px mono: code
Display stays at weight 400 rather than bold.

## Shape and space
- Radii: 4, 6, 8 (buttons, inputs), 12 (cards), 16, pill for chips.
- Spacing 4 to 48, section rhythm 80px; CTA band 96px.
- Flat: hairline borders, no shadows.

## Components
- Primary button: orange, white text, 8px radius, 10x18 padding, 40px tall.
- Secondary: white fill, ink text; download button is ink-filled and 44px tall.
- Top nav: 64px on cream.
- Editor mockup card: 12px radius, zero padding so the screenshot fills it.
- Timeline pills: pastel, uppercase 11px, 4x10 padding, pill radius.
- Feature and comparison cards: white, 24px padding, 12px radius.
- Pricing cards 32px padding; featured tier inverts to ink with cream text.
- Inputs 44px tall, 12x16 padding.

## Motion and density
- Airy; one story per band.
- Motion is not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | CursorGothic | 72/1.1 | 400 | -2.16px |
| Display L | CursorGothic | 36/1.2 | 400 | -0.72px |
| Display M | CursorGothic | 26/1.25 | 400 | -0.325px |
| Display S | CursorGothic | 22/1.3 | 400 | -0.11px |
| Card title | CursorGothic | 18/1.4 and 16/1.4 | 600 | 0 |
| Body | CursorGothic | 16/1.5 | 400 | 0 |
| Small body | CursorGothic | 14/1.5 | 400 | 0 |
| Caption | CursorGothic | 13/1.4 | 400 | 0 |
| Chip label | CursorGothic | 11/1.4 | 600 | 0.88px, caps |
| Button / nav | CursorGothic | 14 | 500 | 0 |
| Code | JetBrains Mono | 13/1.5 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 10px 18px, 40px tall | 8px | #f54e00, white text | Active #d04200 |
| Secondary button | 9px 17px, 40px tall | 8px | white, ink text | Tertiary is text only |
| Download button | 12px 20px, 44px tall | 8px | #26251e fill, #f7f7f4 text | Inverted |
| Top nav | 64px tall | 0 | #f7f7f4, 14px medium links | Flat |
| Editor mockup | 0 padding | 12px | white, 1px #e6e5e0 | Screenshot fills card |
| Code pane | 16px | 8px | #fafaf7, 13px mono | #5a5852 text |
| Feature / comparison card | 24px | 12px | white, 1px #e6e5e0 | Title 18/600 |
| Timeline pill | 4px 10px | 9999px | pastel fill, ink text | Done chip uses #c08532 with white text |
| Pricing card | 32px | 12px | white; featured #26251e with cream text | Inverts when featured |
| Text input | 12px 16px, 44px tall | 8px | white, 1px hairline | Focus unspecified |
| Badge | 4px 10px | 9999px | #e6e5e0, 11px caps | Neutral |
| CTA band | 96px | 0 | #f7f7f4, 36px headline | Airy |
| Footer | 64px 48px | 0 | #f7f7f4, #5a5852 text | 14px |

## Borrow and avoid
Borrow: warm paper plus brown ink for a human feel in tech; reserve pastel color for a defined process vocabulary; use regular-weight display type with tight tracking.
Avoid: the Cursor wordmark, editor screenshots and CursorGothic; reusing the exact orange as brand identity.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-accent: #f54e00;
  --color-accent-pressed: #d04200;
  --color-ink: #26251e;
  --color-body: #5a5852;
  --color-muted: #807d72;
  --color-canvas: #f7f7f4;
  --color-card: #ffffff;
  --color-hairline: #e6e5e0;
  --color-step-edit: #c0a8dd;
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;
  --space-3: 24px;
  --space-4: 32px;
  --space-section: 80px;
  --font-sans: CursorGothic, system-ui, "Helvetica Neue", sans-serif;
  --font-mono: "JetBrains Mono", "Fira Code", monospace;
}
```
