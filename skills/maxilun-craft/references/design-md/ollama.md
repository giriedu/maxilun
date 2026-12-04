# Ollama design brief

> A black-and-white, rounded, almost toy-like developer site: pill buttons, grey ramp only, terminal dots as the one splash of colour.

## Identity
Local AI tooling presented with a friendly, minimal personality. There is no brand hue: black, white and neutral greys carry everything, and rounded forms (pills, a rounded system font) keep it approachable. The terminal motif supplies the little colour there is.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Primary / ink | #000000 | Buttons, headings, links |
| Deep ink | #090909 | Heaviest text |
| Charcoal | #525252 | Strong secondary text |
| Body | #737373 | Paragraphs, muted links |
| Mute | #a3a3a3 | Placeholders |
| Canvas | #ffffff | Page |
| Soft surface | #fafafa | Search pill, quiet panels |
| Hairline | #e5e5e5 | Borders (#d4d4d4 stronger) |
| Dark surface | #171717 | Terminal and dark blocks |
| Focus ring | rgba(59,130,246,0.5) | Keyboard focus |
| Terminal dots | #ff5f56 / #ffbd2e / #27c93f | Window-control decoration |

## Type
SF Pro Rounded over a ui-sans-serif stack; ui-monospace for code.
- Display 36px / 500 / 1.11; 30px / 500 / 1.2
- Headings 24px / 600, 20px / 500, 18px / 500
- Body 16px / 400 / 1.5; small 14px; caption 12px
- Code 16px and 14px; buttons 14px / 500.
- Weights stay 400-600; no uppercase habit.

## Shape and space
- Radii: 6, 8, 12 and full pill; buttons, search and inputs are all pills.
- Spacing: 2, 4, 8, 12, 16, 24, 32; section gap 88px.
- Flat look; hairlines instead of shadows.

## Components
- Black pill primary button with white 14px/500 label.
- White pill secondary with hairline; white pill variant for dark backgrounds.
- Search pill in #fafafa that turns white on focus.
- Pill-shaped text inputs.
- Terminal block on #171717 with three coloured window dots and monospace commands.
- Model cards on white with hairline borders.

## Motion and density
- Motion is not specified.
- Low density; wide section spacing and short copy.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | SF Pro Rounded | 36px / 1.11 | 500 | 0 |
| Display small | SF Pro Rounded | 30px / 1.2 | 500 | 0 |
| Heading large | SF Pro Rounded | 24px / 1.33 | 600 | 0 |
| Heading medium | ui-sans-serif | 20px / 1.4 | 500 | 0 |
| Heading small | ui-sans-serif | 18px / 1.56 | 500 | 0 |
| Body | ui-sans-serif | 16px / 1.5 | 400 (500 strong) | 0 |
| Small body | ui-sans-serif | 14px / 1.43 | 400 (500 strong) | 0 |
| Caption | ui-sans-serif | 12px / 1.33 | 400 | 0 |
| Code | ui-monospace | 16px / 1.5, 14px / 1.43 | 400 | 0 |
| Button | ui-sans-serif | 14px / 1.0 | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 36px; 8px 20px | pill | #000000, white label | Pressed #090909 |
| Secondary button | 36px; 8px 20px | pill | white, hairline #e5e5e5 | White variant used on dark bands |
| Disabled button | 36px | pill | #fafafa, #a3a3a3 label | |
| Search pill | 36px; 8px 16px | pill | #fafafa, 14px text | Turns white on focus |
| Text input | 40px; 8px 16px | pill | white, hairline | Focus ring rgba(59,130,246,0.5) |
| Install snippet | 48px; 12px 20px | pill | #fafafa, mono 16px | Inline terminal command |
| Command tag | 6px 12px | pill | #fafafa, mono 14px | Inline |
| Terminal card | 16px padding | 12px | white or #171717, mono 14px | Three 12px window dots |
| Pricing card | 32px padding | 12px | white; dark variant #171717 | Hairline border, no shadow |
| FAQ row | 16px 0 | none | transparent, hairline below | 16px body |
| Primary nav | 56px tall | none | white | 14px/500 |
| CTA strip | 24px 32px | 12px | #171717, white 24px/600 | Dark band |
| Footer | 32px 24px | none | white, 12px #737373 | |

## Borrow and avoid
Borrow:
- Go colourless and let shape (full pills) supply personality.
- Use a dark terminal block as the one high-contrast focal element.
- Keep focus rings visible in a soft blue even in monochrome UI.

Avoid:
- Ollama's llama mascot, name and logo.
- Copying their model-library layout.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-ink: #000000;
  --color-ink-deep: #090909;
  --color-charcoal: #525252;
  --color-body: #737373;
  --color-placeholder: #a3a3a3;
  --color-canvas: #ffffff;
  --color-soft: #fafafa;
  --color-hairline: #e5e5e5;
  --color-dark: #171717;
  --color-focus: rgba(59, 130, 246, 0.5);
  --radius-card: 12px;
  --radius-pill: 9999px;
  --space-2: 8px;
  --space-4: 16px;
  --space-section: 88px;
  --font-display: "SF Pro Rounded", ui-sans-serif, system-ui, sans-serif;
  --font-mono: ui-monospace, "SF Mono", monospace;
}
```
