# Warp design brief

> A single warm-charcoal page with off-white text and buttons, Inter plus a mono face, and terminal screenshots as the only decoration.

## Identity
Reads like a developer's reading mode rather than a marketing site. The ground is a charcoal with a brown tint, not pure black, and every neutral carries that warmth. There is no chromatic accent: the main button is simply the off-white used for text. Terminal mockups, a partner-logo strip, one testimonial, press rows and download tiles make up the page.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Off-white (ink / primary) | #f7f5f0 | Text, primary button fill |
| Warm charcoal | #2b2622 | Page ground, text on the button |
| Soft charcoal | #383330 | Cards, inputs, tiles |
| Hairline | #3f3a36 | Borders and row rules |
| Body | #c9c0ad | Paragraph text |
| Strong body | #dad2c1 | Emphasised copy |
| Mute | #aea69c | Secondary text |

## Type
Inter for UI, DM Mono for code, Instrument Serif italic for occasional editorial lines.
- Display 64/1.1 at 400 (-1.6px); 48 (-1.2px) at 400; 32 and 24 at 500.
- Serif display 48px.
- Body 18, 16, 14px at 400 with line-heights 28, 24, 20; strong versions at 500.
- Caption 12px; code 13 and 14px; buttons 14px at 500.

## Shape and space
- Radius: 1 to 6px; buttons 3px, cards and tiles 4px; full only for icon containers.
- Spacing: 2, 4, 8, 10, 16, 24, 32, 48, 64, 96px.
- Flat, 1px hairlines, no gradients or atmospheric effects.

## Components
- Primary button: off-white fill, charcoal label, 3px radius, padding 8x16.
- Ghost button: charcoal fill, off-white text, no border.
- Circular icon buttons for search and theme.
- Content card: soft charcoal, 1px hairline, 4px radius, 24px padding.
- Terminal mockup card, with code text inside.
- Partner logo tile with monochrome logos; testimonial card with square portrait.
- Press and job rows divided by bottom hairlines.

## Motion and density
- Motion not specified.
- Single dark band throughout; calm and text-forward.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | Inter | 64/70.4px | 400 | -1.6px |
| Display L | Inter | 48/52.8px | 400 | -1.2px |
| Display M | Inter | 32/40px | 500 | -0.8px |
| Display S | Inter | 24/32px | 500 | -0.4px |
| Serif accent | Instrument Serif | 48/52px | 400 | -0.5px |
| Body L / body | Inter | 18/28px and 16/24px | 400 (500 strong) | 0 |
| Body S | Inter | 14/20px | 400 (500 strong) | 0 |
| Caption | Inter | 12/16px | 400 | 0 |
| Button | Inter | 14/20px | 500 | 0 |
| Code | DM Mono | 13/18px and 14/20px | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Nav bar | 10px 24px | 0 | #2b2622, #f7f5f0 text | 14px weight 500 links; link padding 4px 10px, radius 3px |
| Primary button | 8px 16px | 3px | #f7f5f0, #2b2622 label | 14px weight 500 |
| Ghost button | 8px 16px | 3px | #2b2622, #f7f5f0 label | No border |
| Icon button | 4px | full | #2b2622 | Circular |
| Text input | 8px 10px | 3px | #383330, 1px #3f3a36 | 14px text |
| Content card | 24px | 4px | #383330, 1px #3f3a36 | 16px body |
| Mockup card | 16px | 4px | #383330, 1px #3f3a36 | 13px DM Mono |
| Download tile | 24px | 4px | #383330, 1px #3f3a36 | 16px weight 500 |
| List row (press, jobs) | 16px 0 | 0 | 1px #3f3a36 rule | #c9c0ad body |
| Partner tile | 16px | 4px | #383330 | 16px weight 500 |
| Hero band | 96px 24px | 0 | #2b2622 | 64px display |
| Footer | 48px 24px | 0 | #2b2622 | #c9c0ad 14px links |

## Borrow and avoid
Borrow: tint every neutral slightly warm; let the text colour double as the button colour; use tight 3 to 4px corners to feel technical.
Avoid: Warp's logo and wordmark, its partner logos, and product screenshots.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #2b2622;
  --color-surface: #383330;
  --color-rule: #3f3a36;
  --color-text: #f7f5f0;
  --color-text-body: #c9c0ad;
  --color-text-muted: #aea69c;
  --color-action: #f7f5f0;
  --radius-control: 3px;
  --radius-card: 4px;
  --space-1: 8px;
  --space-2: 16px;
  --space-3: 24px;
  --space-section: 96px;
  --font-sans: Inter, system-ui, sans-serif;
  --font-serif: 'Instrument Serif', Georgia, serif;
  --font-mono: 'DM Mono', ui-monospace, monospace;
}
```
