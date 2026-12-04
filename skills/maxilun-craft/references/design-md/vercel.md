# Vercel design brief

> A stark black-on-white developer platform whose only ornament is a large multicolor mesh gradient and monospaced technical captions.

## Identity
Minimal and precise: near-black ink on near-white, hairline borders, geometric sans headlines with tight tracking. Color is held back until hero scale, where a cyan, blue, magenta and amber glow makes a single decorative moment. Mono labels give a terminal flavor.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Ink / primary | #171717 | Text and buttons |
| Body | #4d4d4d | Paragraphs |
| Muted | #888888 | Captions |
| Hairline | #ebebeb (strong #a1a1a1) | Borders |
| Canvas | #ffffff | Page (soft #fafafa, #f5f5f5) |
| Link blue | #0070f3 | Links, success (deep #0761d1, wash #d3e5ff) |
| Error | #ee0000 | Errors (deep #c50000, wash #f7d4d6) |
| Warning | #f5a623 | Warnings (deep #ab570a) |
| Violet / cyan | #7928ca / #50e3c2 | Accent pairs |
| Pink | #ff0080 | Highlight |
| Gradient pairs | #007cf0 to #00dfd8, #7928ca to #ff0080, #ff4d4d to #f9cb28 | Develop, preview, ship themes |

## Type
- Geist (Inter fallback) 600 for display: 48px/-2.4px, 32/-1.28, 24/-0.96, 20/-0.6.
- Body 18, 16 and 14px (14px tracks -0.28px), weights 400 and 500.
- Mono: Geist Mono 12 and 13px for captions and code.
- Buttons 14 and 16px at 500.
Display tracking is strongly negative.

## Shape and space
- Radius: 4, 6, 8, 12, 16 and full.
- Nav bar 64px; small nav buttons 28px tall.
- Borders over shadows; selection color is ink on near-white.

## Components
- Primary pill: ink fill, white 14 or 16px/500 label; secondary pill is outlined.
- Nav: 64px with pill-shaped links, compact sign-up and login buttons, and an "Ask AI" button.
- Mesh gradient hero band as the sole decorative device.
- Mono caption labels for technical metadata.
- Soft-tinted status badges using the wash colors.

## Motion and density
- Not specified.
- Airy and restrained.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | Geist, Inter fallback | 48px / 48px | 600 | -2.4px |
| Display L | Geist | 32px / 40px | 600 | -1.28px |
| Display M | Geist | 24px / 32px | 600 | -0.96px |
| Display S | Geist | 20px / 28px | 600 | -0.6px |
| Body L | Geist | 18px / 28px | 400 | 0 |
| Body | Geist | 16px / 24px | 400 (strong 500) | 0 |
| Small | Geist | 14px / 20px | 400 (strong 500) | -0.28px |
| Caption | Geist, or Geist Mono | 12px / 16px | 400 | 0 |
| Code | Geist Mono | 13px / 20px | 400 | 0 |
| Button | Geist | 14px / 20px and 16px / 24px | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary pill | 0 12px | 100px | #171717 fill, white 16px/500 | Small: 0 8px with 14px label |
| Secondary pill | 0 12px | 100px | white, ink label | Outlined with hairline |
| Nav bar | 64px, 12px 24px | 0 | white | 14px links |
| Nav link | 8px 12px | full | transparent, #4d4d4d | Pill hover shape |
| Nav CTA (sign up / log in / Ask AI) | 28px, 0 8px | 6px | ink fill; white with hairline for the others | 14px/500 |
| Ghost tab | 0 16px | 64px | white, ink | 14px |
| Icon button | circle | full | white, 1px #ebebeb | Ink glyph |
| Form input | 40px (sm 32px, lg 48px), 0 12px | 6px | white, 1px #ebebeb | 14px text |
| Marketing card | 24px | 8px | white, hairline | Large: 32px padding, 12px radius |
| Soft card | 24px | 8px | #fafafa | Quiet tile |
| Template card | 16px | 8px | white | Grid tile |
| Pricing card | 32px | 12px | white; featured #171717 with white text | Hairline border |
| Code mockup | 24px | 8px | #171717, 13px mono | Editor frame |
| Badge | 0 8px | full | #fafafa, #4d4d4d 12px | Status variants use wash colors |
| Hero band | 64px 16px | 0 | white, 48px display | Mesh gradient is the only decoration |

## Borrow and avoid
Borrow: confine color to one big gradient moment; pair a geometric sans with mono labels; use tinted wash plus deep tone triplets for statuses.
Avoid: the triangle logo, Vercel name and Geist files; the specific gradient artwork.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-ink: #171717;
  --color-body: #4d4d4d;
  --color-muted: #888888;
  --color-line: #ebebeb;
  --color-canvas: #ffffff;
  --color-soft: #fafafa;
  --color-link: #0070f3;
  --color-error: #ee0000;
  --color-warning: #f5a623;
  --color-violet: #7928ca;
  --color-pink: #ff0080;
  --radius-control: 6px;
  --radius-card: 8px;
  --radius-pill: 100px;
  --space-4: 16px;
  --space-6: 24px;
  --space-8: 32px;
  --font-sans: "Geist", "Inter", system-ui, sans-serif;
  --font-mono: "Geist Mono", ui-monospace, monospace;
}
```
