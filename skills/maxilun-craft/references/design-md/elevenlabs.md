# ElevenLabs design brief

> An off-white, magazine-like page with light serif headlines, ink pill buttons, and drifting pastel gradient orbs as the only color.

## Identity
A voice-AI company presented as quiet editorial print. There is no neon accent; atmosphere comes from soft mint, peach, lavender and sky orbs set behind generous light-weight type. Controls are restrained: near-black pills and transparent outlines.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Primary ink | #292524 | Primary pill, strong text (pressed #0c0a09) |
| Deepest ink | #0c0a09 | Headlines, dark bands |
| Body | #4e4e4e | Paragraphs |
| Muted | #777169 | Secondary text (softer #a8a29e) |
| Canvas | #f5f5f5 | Page (lighter #fafafa) |
| Card | #ffffff | Feature and pricing cards |
| Strong surface | #f0efed | Badges, icon circles |
| Hairlines | #e7e5e4, #d6d3d1 | Borders |
| Dark raised | #1c1917 | Layers on dark bands |
| Orbs | #a7e5d3, #f4c5a8, #c8b8e0, #a8c8e8, #e8b8c4 | Gradient atmosphere |
| Error / success | #dc2626 / #16a34a | States |

## Type
- Display: Waldenburg Light (300) with serif fallback; 64px/1.05/-1.92px, 48/1.08/-0.96, 36/1.17, 32/1.13, 24/1.2.
- UI: Inter 500 for titles at 20 and 18px; body 16px/1.5 and 15px; caption 14px.
- Eyebrow: Inter 600, 12px, uppercase.
- Button and nav: Inter 500, 15px.
Light weight plus negative tracking on large serif is the signature.

## Shape and space
- Radius: 4, 6, 8 (inputs), 12, 16 (cards), 24 (orb cards), pill (buttons, badges).
- Spacing: 4, 8, 12, 16, 20, 24, 32, 48, 96 between sections.
- Surfaces are separated by tone and thin hairlines.

## Components
- Primary button: ink pill, 40px tall, 10x20 padding, white 15px label. Outline pill has a 1px border.
- Top nav: 64px, canvas fill, no heavy chrome.
- Gradient orb card: 24px radius, 32px padding, soft background.
- Feature card: white, 16px radius, 24px padding; product card stack has no inner padding.
- Voice row: 12px vertical padding with a 32px round icon.
- Text input: 44px tall, 8px radius, 12x16 padding.
- Featured pricing tier: dark card with white text.

## Motion and density
- Orbs drift slowly; timing not specified.
- Spacious, with large bands of whitespace.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display mega | Waldenburg, serif fallback | 64px / 1.05 | 300 | -1.92px |
| Display XL | Waldenburg | 48px / 1.08 | 300 | -0.96px |
| Display L / M / S | Waldenburg | 36px / 1.17, 32px / 1.13, 24px / 1.2 | 300 | -0.36px, -0.32px, 0 |
| Title | Inter | 20px / 1.35 and 18px / 1.44 | 500 | 0 and 0.18px |
| Body | Inter | 16px / 1.5 and 15px / 1.47 | 400 (500 for strong) | 0.16px and 0.15px |
| Caption | Inter | 14px / 1.5 | 400 | 0 |
| Eyebrow | Inter | 12px / 1.4 | 600 | 0.96px, uppercase |
| Button and nav | Inter | 15px | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 40px, 10px 20px | pill | #292524 fill, white label | Pressed #0c0a09 |
| Outline button | 40px, 9px 19px | pill | transparent, 1px border, ink label | Text-only variant has no border |
| Top nav | 64px | none | canvas fill | 15px/500 links |
| Text input | 44px, 12px 16px | 8px | white fill | 16px body text |
| Badge | 4px 10px | pill | #f0efed fill, 12px uppercase | Eyebrow style |
| Orb card | 32px | 24px | #fafafa with pastel gradient orbs | Orbs drift slowly |
| Feature card | 24px | 16px | white | 20px title |
| Product card stack | 0 | 16px | white | Media runs edge to edge |
| Voice row | 12px 0 | none | transparent | 32px round #f0efed icon |
| Pricing tier | 32px | 16px | white; featured #0c0a09, white text | Featured marks recommended |
| Testimonial card | 32px | 16px | white, #4e4e4e text | 16px body |
| Waveform card | 24px | 16px | white | Audio visual |
| Hero and CTA band | 96px vertical | none | canvas | 64px or 36px display |
| Footer | 64px 48px | none | canvas, body-color links | 15px |

## Borrow and avoid
Borrow: use light-weight serif with tight tracking for an editorial tone; let soft gradients supply the only color; make primary actions understated pills.
Avoid: the Waldenburg font files and brand name; their orb imagery and audio-waveform artwork.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-ink: #0c0a09;
  --color-primary: #292524;
  --color-body: #4e4e4e;
  --color-muted: #777169;
  --color-canvas: #f5f5f5;
  --color-card: #ffffff;
  --color-strong-surface: #f0efed;
  --color-line: #e7e5e4;
  --color-dark-raised: #1c1917;
  --color-orb-mint: #a7e5d3;
  --color-orb-peach: #f4c5a8;
  --color-orb-lavender: #c8b8e0;
  --radius-input: 8px;
  --radius-card: 16px;
  --radius-orb: 24px;
  --space-section: 96px;
  --font-display: "Waldenburg", "Times New Roman", serif;
  --font-sans: "Inter", sans-serif;
}
```
