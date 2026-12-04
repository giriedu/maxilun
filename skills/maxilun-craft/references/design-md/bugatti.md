# Bugatti design brief

> A black, accent-free luxury page where wide-tracked uppercase type and full-bleed car photography are the entire design.

## Identity
Aimed at buyers of very expensive machines, the interface says as little as possible. No accent hue, no card decoration, no shadow: only a black field, white lettering spaced like engraving, and photographs. Emphasis comes from size and tracking, never from bold weights.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #000000 | Whole page |
| Ink | #ffffff | Headlines, button outlines, wordmark |
| Body | #cccccc | Paragraphs |
| Strong body | #e6e6e6 | Emphasised copy |
| Muted | #999999 | Tags, dates, footer text |
| Faint | #666666 | Tertiary labels |
| Soft surface | #0d0d0d | Quiet panels |
| Card | #141414 | Callout cards |
| Elevated | #1f1f1f | Rare raised areas |
| Hairline | #262626 / #3a3a3a | Dividers |
| Link | #c3d9f3 | Occasional inline anchors |
| Status | #d4a017 / #5fa657 | Warning and success |

## Type
Three custom faces with strict roles: Bugatti Display (headlines, wordmark), Bugatti Text Regular (serif body), Bugatti Monospace (buttons, nav, captions).
- 64px / 400 / 1.1, tracking 4px: hero
- 48px, tracking 3px; 32px, tracking 2px; 24px, tracking 1.5px
- 14px wordmark with 6px tracking
- 16px and 14px / 1.5 serif body, no tracking
- 11-14px monospace caps, tracking 2-2.5px: nav, buttons, captions
All display text is uppercase and regular weight; tight tracking is off-brand.

## Shape and space
- Radii: 0 almost everywhere; pill only on buttons, round for 40px icon buttons.
- Spacing scale 4, 8, 12, 16, 24, 40, 64, with 120px between sections.
- No shadows or gradients; depth is photography plus the barely lifted #141414 card.
- Hairlines in dark gray separate rows and spec cells.

## Components
- Primary button: transparent pill, 1px white outline, monospace label, 14x32 padding, 44px tall.
- Top nav: 56px, transparent over the hero, monospace links at 12px.
- Hero band: photo with 64px uppercase headline and a small overlay caption.
- Model card: borderless photo plus 32px display title.
- Newsroom card: 24px padding, 20px title, muted uppercase date and category tags.
- Career row: title with 24px vertical padding and hairline rule; callout card is 320px wide, 16px padding.
- Text input: underline style, transparent, 44px tall.
- Footer: 64px padding, muted body text.

## Motion and density
- Sparse; one image or statement per band, 80-96px bands.
- Motion is not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | Bugatti Display | 64/1.1 | 400 | 4px, uppercase |
| Display L | Bugatti Display | 48/1.15 | 400 | 3px, uppercase |
| Display M | Bugatti Display | 32/1.2 | 400 | 2px, uppercase |
| Display S | Bugatti Display | 24/1.3 | 400 | 1.5px, uppercase |
| Title | Bugatti Display | 20/1.3 | 400 | 1px |
| Small title | Bugatti Display | 16/1.3 | 400 | 1.5px |
| Wordmark | Bugatti Display (serif fallback) | 14/1.0 | 400 | 6px |
| Body | Bugatti Text Regular (serif) | 16/1.5 and 14/1.5 | 400 | 0 |
| Button | Bugatti Monospace | 14/1.0 | 400 | 2.5px, caps |
| Nav link | Bugatti Monospace | 12/1.4 | 400 | 2px, caps |
| Caption | Bugatti Monospace | 11/1.4 | 400 | 2px, caps |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Outline button | 14px 32px, 44px tall | 9999px | transparent, 1px white outline, white mono label | Hover and pressed unspecified; keep the outline |
| Icon button | 40px square | 9999px | transparent, white glyph | Round |
| Text link | none | 0 | #c3d9f3 mono text | Rare, inline |
| Top nav | 56px tall | 0 | transparent over hero, white 12px mono | No fill |
| Hero band | 96px padding | 0 | #000000 plus full-bleed photo | 64px headline, caption overlay |
| Model card | none | 0 | photo, no border | 32px display title |
| Newsroom card | 24px padding | 0 | #000000, no border | 20px title, muted caps date and tag |
| Career row | 24px 0 | 0 | transparent, hairline rule #262626 | 20px title |
| Callout card | 16px padding, 320px wide | 0 | #141414 | 14px serif copy |
| Text input | 12px 0, 44px tall | 0 | transparent, underline hairline | 16px serif text |
| Spec cell | 24px 0 | 0 | transparent, hairline dividers | 20px title |
| CTA band | 80px padding | 0 | #000000 over photo | 32px display |
| Footer | 64px padding | 0 | #000000, #999999 text | 14px serif |

## Borrow and avoid
Borrow: let tracking and scale replace weight for hierarchy; assign one typeface per job and never cross them; make the primary action an outline, not a fill.
Avoid: the Bugatti wordmark, custom typefaces and vehicle photography; its exact model-page structure.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #000000;
  --color-ink: #ffffff;
  --color-body: #cccccc;
  --color-muted: #999999;
  --color-faint: #666666;
  --color-card: #141414;
  --color-elevated: #1f1f1f;
  --color-hairline: #262626;
  --color-link: #c3d9f3;
  --radius-none: 0;
  --radius-pill: 9999px;
  --space-2: 8px;
  --space-4: 16px;
  --space-section: 120px;
  --font-display: "Bugatti Display", sans-serif;
  --font-body: "Bugatti Text Regular", serif;
  --font-mono: "Bugatti Monospace", ui-monospace, monospace;
}
```
