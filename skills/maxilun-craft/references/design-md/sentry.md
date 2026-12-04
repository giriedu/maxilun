# Sentry design brief

> A developer-tools brand on deep violet midnight with electric lime accents, chunky display type and a slightly irreverent illustrated streak.

## Identity
Error-monitoring software that does not take itself too seriously. Dark purple surfaces and a bold near-condensed display face set the mood; lime and pink supply sparks of energy; light sections with plain buttons keep the product legible. Humor shows up in illustration, not in the UI structure.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Night | #150f23 | Primary dark surface, button fill |
| Deep violet | #1f1633 | Dark canvas, headline ink on light |
| Lime | #c2ef4e | Main accent on dark |
| Pink | #fa7faa | Secondary accent |
| Violet | #6a5fc1 | Accent (deep #422082, mid #79628c) |
| White | #ffffff | Light canvas and text on dark |
| Press greys | #f0f0f0, #efefef | Pressed states on light |
| Violet hairline | #362d59 | Borders on dark |
| Cool / cloud hairline | #cfcfdb, #e5e7eb | Borders on light |
| Dark muted text | #bdb8c0 (faint #3f3849) | Secondary copy on dark |
| Focus ring | #9dc1f5 | Keyboard focus |

## Type
- Custom display face (Rubik fallback): 88px/700 hero, 60px/500.
- Rubik for everything else: headings 30, 27, 24px at 500, 20px/600.
- Body 16px at 400, 500 or 600; eyebrow 15px/500; caption 14px.
- Button 14px at 700 (light variant 500); micro label 10px/600.
- Code in Monaco/Menlo 16px.

## Shape and space
- Radius: 4, 6 (inputs), 8 (buttons), 10, 12 (cards), 18, full.
- Spacing 2 to 32px; 96px sections.
- Tone and violet hairlines separate surfaces.

## Components
- Primary button: dark violet fill, white bold 14px label, 8px radius, 12x16 padding, with a pressed shade.
- Text input: 6px radius, 8x12 padding, blue focus ring.
- Pricing card: 12px radius, 32px padding; a featured variant stands out.
- Lime-accented eyebrows and highlights on dark bands.
- Illustrations with a playful, slightly subversive style.

## Motion and density
- Not specified.
- Medium density; generous section spacing.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero display | Sentri Display, Rubik fallback | 88px / 1.2 | 700 | 0 |
| Display L | Sentri Display | 60px / 1.1 | 500 | 0 |
| Heading XL / L / M | Rubik | 30px / 1.2, 27px / 1.25, 24px / 1.25 | 500 | 0 |
| Heading S | Rubik | 20px / 1.25 | 600 | 0 |
| Body | Rubik | 16px / 1.5 (relaxed 2.0) | 400, 500, 600 | 0 |
| Eyebrow | Rubik | 15px / 1.4 | 500 | 0 |
| Button | Rubik | 14px / 1.14 | 700 (light 500) | +0.2px |
| Caption | Rubik | 14px / 1.43 | 400 | 0 |
| Micro label | Rubik | 10px / 1.8 | 600 | +0.25px |
| Code | Monaco, Menlo, Ubuntu Mono | 16px / 1.5 | 400 (strong 700) | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 12px 16px | 8px | #150f23 fill, white 14px/700 | Pressed: #efefef fill, #1a1a1a text |
| Inverted button | 12px 16px | 8px | white fill, #1f1633 label | Pressed #f0f0f0 |
| Ghost on dark | 8px | 12px | #3f3849 fill, white label | Low emphasis |
| Violet token button | 8px 16px | 12px | #79628c, white 14px/500 | Secondary |
| Disabled button | 12px 16px | 8px | #e5e7eb, #bdb8c0 text | Muted |
| Text input | 8px 12px | 6px | white, ink #1f1633 | Focus ring #9dc1f5 |
| Select | 8px 16px | 8px | #422082, white text | Violet variant |
| Pricing card | 32px | 12px | white; featured #150f23 with white text | Featured stands out |
| Dark feature card | 32px | 18px | #1f1633, 362d59 hairline | Spotlight variant #422082 |
| Dark pill | 4px 8px | 4px | #150f23, white 14px | Neutral tag |
| Lime keyword chip | 0 12px | 4px | #c2ef4e, ink text | Highlights hero words |
| Code block | 16px | 8px | #150f23, white mono | 16px |
| Nav bar | 16px 24px | 4px | white | Ink links |
| Footer | 32px 24px | 4px | white | 14px caption |

## Borrow and avoid
Borrow: pair a deep violet dark mode with one acid accent; use a chunky display face over a plain UI sans; let illustration carry humor while structure stays clear.
Avoid: the Sentry name and logo, their mascot art and custom display font.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-night: #150f23;
  --color-violet-deep: #1f1633;
  --color-lime: #c2ef4e;
  --color-pink: #fa7faa;
  --color-violet: #6a5fc1;
  --color-violet-royal: #422082;
  --color-white: #ffffff;
  --color-line-dark: #362d59;
  --color-line-light: #cfcfdb;
  --color-muted-dark: #bdb8c0;
  --color-focus: #9dc1f5;
  --radius-input: 6px;
  --radius-button: 8px;
  --radius-card: 12px;
  --space-section: 96px;
  --font-display: "Sentri Display", "Rubik", system-ui, sans-serif;
  --font-sans: "Rubik", -apple-system, system-ui, sans-serif;
  --font-mono: Monaco, Menlo, "Ubuntu Mono", monospace;
}
```
