# Revolut design brief

> A bold fintech system of giant medium-weight headlines, full-pill buttons and a light/dark split, with one electric indigo reserved for emphasis.

## Identity
A consumer finance app that wants to feel fast, modern and a little brash. Enormous display numerals and headlines carry hero sections; buttons are pills in black, white or soft grey. Pages switch freely between white and pure black canvases.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand indigo | #494fdf | Accent and links (#4f55f1 bright, #3a40c4 deep) |
| Ink | #191c1f | Headings, dark pill buttons |
| Charcoal | #3a3d40 | Strong secondary text |
| Muted | #505a63 / #5c5e60 | Body secondary |
| Stone / faint | #8d969e / #c9c9cd | Tertiary text, disabled |
| Light canvas | #ffffff | Light pages |
| Dark canvas | #000000 | Dark pages (#0a0a0a, #16181a raised) |
| Soft surface | #f4f4f4 | Soft buttons and panels |
| Hairline light | #e2e2e7 | Borders |
| Hairline dark | rgba(255,255,255,0.12) | Borders on dark |
| Teal | #00a87e | Positive accent |
| Danger / pink | #e23b4a / #e61e49 | Errors, alerts |
| Link blue | #376cd5 | Inline links |

## Type
Aeonik Pro for display and UI, Inter as secondary.
- Extra-large display 136px / 500 / 1.0; 80px / 500 / 1.0
- 48px, 40px, 32px, 24px, 20px headings all at 500
- Body 18px / 1.56, 16px / 1.5, 14px / 1.43 at weight 400
- Buttons 16px / 600 (large 20px / 500); caption 13px.
- Medium weight everywhere except buttons and strong text.

## Shape and space
- Radii: 8, 12, 20, 28 and full pill; buttons always pill.
- Spacing: 4, 6, 8, 14, 16, 24, 32, 48; blocks 80, sections 88, bands 120.
- Flat; hairlines and canvas colour change define regions.

## Components
- Primary pill: white on dark pages, black on light, 16px/600 label.
- Dark pill, soft grey pill, outline pill on light and dark.
- Small pill chips at 14px/600.
- Large cards at 20-28px radius.
- Full-bleed alternating light and dark bands.

## Motion and density
- Motion is not specified.
- Spacious; one giant statement per band.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XXL | Aeonik Pro | 136px / 1.0 | 500 | -2.72px |
| Display XL | Aeonik Pro | 80px / 1.0 | 500 | -0.8px |
| Display L | Aeonik Pro | 48px / 1.21 | 500 | -0.48px |
| Display M | Aeonik Pro | 40px / 1.2 | 500 | -0.4px |
| Heading L | Aeonik Pro | 32px / 1.19 | 500 | -0.32px |
| Heading M, S | Aeonik Pro | 24px / 1.33, 20px / 1.4 | 500 | 0 |
| Large body | Inter | 18px / 1.56 | 400 | -0.09px |
| Body | Inter | 16px / 1.5 | 400 (600 bold) | +0.24px |
| Small body | Inter | 14px / 1.43 | 400 | 0 |
| Button | Inter | 16px / 1.5 (14px small) | 600 | +0.24px |
| Large button | Aeonik Pro | 20px / 1.4 | 500 | 0 |
| Caption | Inter | 13px / 1.4 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary pill | 48px; 14px 28px | full | white fill with black label on dark pages; black on light | Pressed #c9c9cd |
| Dark pill | 48px; 14px 28px | full | #000000, white label | |
| Soft pill | 48px; 14px 28px | full | #f4f4f4, ink label | |
| Outline pill | 48px; 13px 27px | full | transparent, 1px border | Light and dark versions |
| Small pill | 36px; 8px 16px | full | #f4f4f4, 14px/600 | Chips and sub-nav |
| Text input | 56px; 14px 16px | 12px | white, 1px #e2e2e7 | 16px text |
| Nav bar | 64px tall | none | black, 16px/600 links | Sub-nav pills at 8px 16px |
| Dark hero | 88px 24px | none | #000000 | 136px headline |
| Light feature card | 32px padding | 20px | white | 16px body |
| Dark feature / plan card | 32px padding | 20px | #16181a | Featured plan uses brand indigo |
| Product mockup | 48px padding | 28px | #000000 | Device art |
| Download tile | 56px; 12px 20px | 12px | #f4f4f4 | 14px text |
| Badge | 4px 12px | full | #f4f4f4 or brand indigo | 13px |
| Footer | 80px 24px | none | black, muted text | 14px |

## Borrow and avoid
Borrow:
- Use huge medium-weight type as the main graphic element.
- Switch between light and dark canvases while keeping identical button shapes.
- Keep a single bright accent in reserve for links and highlights.

Avoid:
- The Revolut wordmark, name and Aeonik font reuse.
- Copying their card art or app screenshots.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-accent: #494fdf;
  --color-ink: #191c1f;
  --color-charcoal: #3a3d40;
  --color-muted: #505a63;
  --color-faint: #c9c9cd;
  --color-canvas-light: #ffffff;
  --color-canvas-dark: #000000;
  --color-raised-dark: #16181a;
  --color-soft: #f4f4f4;
  --color-hairline: #e2e2e7;
  --color-positive: #00a87e;
  --radius-field: 12px;
  --radius-card: 20px;
  --radius-mockup: 28px;
  --radius-pill: 9999px;
  --space-block: 80px;
  --space-band: 120px;
  --font-display: "Aeonik Pro", system-ui, sans-serif;
  --font-text: "Inter", system-ui, sans-serif;
}
```
