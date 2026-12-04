# Jobright design brief

> An energetic job-search product in spring mint, black and white, with condensed bold headlines and high-contrast pill buttons.

## Identity
An AI job-hunting platform that wants to feel fast and optimistic. Pale mint bands alternate with white to set page rhythm, headings are compact and heavy, and actions are unambiguous pills in black or mint with a black outline.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Mint | #00f0a0 | Signature CTA pill, score ring |
| Ink | #000000 | Text, primary buttons, dark bands |
| White | #ffffff | Canvas, text on dark |
| Pale mint | #ecffe0 | Hero, feature, FAQ and CTA bands |
| Muted | #86909c | Footer and secondary text |
| Hairline | #e5e7eb | Input and card borders |
| Soft grey | #f2f4f5 | Neutral surface |

## Type
- Display: Titillium Web 700; 80px/1.05/-1px, 60/1.1/-0.5, 48/1.15, 38/1.2; 32px at 600.
- Body: Inter; 18px weight 300 (lead), 16px weight 500, 14px 500, caption 13px.
- Button 16px/600; nav link 14px/600.
Headings are the only place the condensed face appears; UI text is Inter at medium weights.

## Shape and space
- Radius: 12, 16, 24, 28 (main button), 36 (mint pill), 40 (feature cards), 18 (small nav pill), full for rings and search; inputs are square.
- Spacing: 4, 8, 12, 16, 24, 32, 48, with 96px section padding.
- Flat: color bands and borders, no shadow system specified.

## Components
- Black primary pill: white 16px/600 label, 28px radius, wide horizontal padding.
- Mint pill: #00f0a0 fill, black label, black outline, 36px radius.
- Small black nav pill: 18px radius, 14px label.
- Search bar: white, hairline border, full radius.
- Score ring: 64px circle with mint figure.
- Job ticker: black strip with white 14px text.
- Feature card: white, 40px radius, 24px padding; testimonial card 24px radius with hairline border.
- FAQ item: pale mint, 16px radius.

## Motion and density
- A scrolling job ticker is the one moving element implied; timing not specified.
- Moderate density with large 96px bands.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | Titillium Web | 80px / 1.05 | 700 | -1px |
| Heading 1 | Titillium Web | 60px / 1.1 | 700 | -0.5px |
| Heading 2 / 3 | Titillium Web | 48px / 1.15, 38px / 1.2 | 700 | 0 |
| Heading 4 | Titillium Web | 32px / 1.25 | 600 | 0 |
| Lead body | Inter | 18px / 1.6 | 300 | 0 |
| Body | Inter | 16px / 1.6 and 14px / 1.5 | 500 | 0 |
| Button | Inter | 16px / 1 | 600 | 0 |
| Nav link | Inter | 14px / 1.4 | 600 | 0 |
| Caption | Inter | 13px / 1.4 | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary pill | 12px 96px | 28px | black fill, white 16px/600 | Wide horizontal padding |
| Small nav pill | 4px 16px | 18px | black fill, white 14px/600 | Header action |
| Mint pill | 12px 48px | 36px | #00f0a0 fill, black label, black outline | Signature CTA |
| Square dark button | 12px 16px | 12px | black fill, white label | Compact |
| Text input | 12px 16px | 0 | white, 1px #e5e7eb | Square corners |
| Search bar | 8px 16px | full | white, hairline | 14px text |
| Job ticker | 16px | none | black strip, white 14px | Scrolls horizontally |
| Score ring | 64px circle | full | white, mint figure | 32px/600 number |
| Feature card | 24px | 40px | white | 16px body |
| Testimonial card | 24px | 24px | white, hairline border | Dark band variant at 96px padding |
| Video card | n/a | 16px | white, black border | Media frame |
| FAQ item | 16px | 16px | #ecffe0, hairline | Pale mint |
| Hero and CTA band | 96px | none | #ecffe0 | 80px display |
| Footer | 96px | none | white, #86909c text | 14px |

## Borrow and avoid
Borrow: alternate white and tinted bands for rhythm; reserve a single bright color for the signature action; pair a condensed display face with a clean UI sans.
Avoid: the Jobright name and mark; their mint-and-black pairing as an identity.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-mint: #00f0a0;
  --color-ink: #000000;
  --color-canvas: #ffffff;
  --color-pale-mint: #ecffe0;
  --color-muted: #86909c;
  --color-line: #e5e7eb;
  --color-soft: #f2f4f5;
  --radius-nav-pill: 18px;
  --radius-button: 28px;
  --radius-mint-pill: 36px;
  --radius-card: 40px;
  --space-1: 4px;
  --space-3: 12px;
  --space-4: 16px;
  --space-6: 24px;
  --space-section: 96px;
  --font-display: "Titillium Web", sans-serif;
  --font-sans: "Inter", sans-serif;
}
```
