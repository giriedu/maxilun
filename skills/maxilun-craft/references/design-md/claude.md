# Claude design brief

> A warm paper-cream page with serif headlines and a single terracotta action colour, punctuated by dark charcoal product mockups.

## Identity
This is an AI product presented as a humane, editorial publication rather than a cold tech console. Cream replaces white, a serif display face replaces the usual geometric sans, and terracotta replaces blue. Dark cards hold code editors and model showcases so the product itself feels like the evidence.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Terracotta primary | #cc785c | Main button, links, coral callout card |
| Primary pressed | #a9583e | Active state |
| Ink | #141413 | Headlines, secondary button text |
| Body | #3d3d3a | Paragraphs |
| Muted | #6c6a64 | Captions, meta |
| Canvas | #faf9f5 | Page background |
| Soft surface | #f5f0e8 | Alternate bands |
| Card | #efe9de | Feature cards |
| Hairline | #e6dfd8 | Borders, disabled button fill |
| Dark surface | #181715 | Code windows, featured tier |
| Dark elevated | #252320 | Buttons on dark |
| Teal / amber | #5db8a6 / #e8a55a | Secondary accents in illustrations |
| Error | #c64545 | Validation |

## Type
- Display: Copernicus (Tiempos Headline fallback) at weight 400, tight negative tracking.
- UI and body: StyreneB with Inter fallback; code in JetBrains Mono.
- Sizes: 64/1.05 (-1.5px), 48/1.1, 36/1.15, 28/1.2 display; 22, 18, 16 at 500 for titles.
- Body 16/1.55 and 14/1.55; buttons 14/500.
- Eyebrow caption: 12px uppercase with 1.5px tracking.

## Shape and space
- Radii: 4, 6, 8 (buttons), 12 (cards), 16 (hero art), pill.
- Spacing 4, 8, 12, 16, 24, 32, 48; 96px section padding.
- Depth comes from tint changes between cream shades, plus hairlines; no heavy shadows.
- Card padding 32px, code window 24px.

## Components
- Primary button: terracotta, white text, 40px high, 12x20 padding, 8px radius.
- Secondary button: canvas fill with ink text; on dark, an elevated charcoal fill.
- Top nav: 64px, cream, 14/500 links.
- Feature card: #efe9de tile, 12px radius, 32px padding.
- Code-window card: dark charcoal, mono text, 24px padding.
- Model comparison and pricing cards: white with 12px radius; the featured pricing tier flips to dark.
- Coral callout card: full terracotta with white text.

## Motion and density
- Motion: not specified.
- Spacious reading rhythm with long line-heights; one dark block per few screens for contrast.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display XL | Copernicus / Tiempos Headline | 64px / 1.05 | 400 | -1.5px |
| Display L | Copernicus | 48px / 1.1 | 400 | -1px |
| Display M | Copernicus | 36px / 1.15 | 400 | -0.5px |
| Display S | Copernicus | 28px / 1.2 | 400 | -0.3px |
| Title | StyreneB / Inter | 22px / 1.3; 18px / 1.4; 16px / 1.4 | 500 | 0 |
| Body | StyreneB / Inter | 16px / 1.55; 14px / 1.55 | 400 | 0 |
| Caption | StyreneB / Inter | 13px / 1.4 | 500 | 0 |
| Eyebrow | StyreneB / Inter | 12px / 1.4 | 500 | 1.5px, uppercase |
| Button / nav | StyreneB / Inter | 14px / 1 or 1.4 | 500 | 0 |
| Code | JetBrains Mono | 14px / 1.6 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 40px, 12px 20px | 8px | #cc785c fill, white text | Pressed #a9583e; disabled #e6dfd8 fill, muted text |
| Secondary button | 40px, 12px 20px | 8px | Canvas fill, ink text | On dark: #252320 fill, cream text |
| Icon button | 36px circle | full | Canvas fill, ink glyph | Carousel controls |
| Text input | 40px, 10px 14px | 8px | Canvas, hairline border | Focused state strengthens border |
| Top nav | 64px | 0 | Cream canvas, 14px 500 links | Terracotta text links in body |
| Feature card | 32px | 12px | #efe9de | No shadow |
| Product mockup (dark) | 32px | 12px | #181715, cream text | Holds product shots |
| Code window | 24px | 12px | #181715, mono 14px | Syntax colours teal and amber |
| Model / pricing card | 32px | 12px | Canvas | Featured tier flips to #181715 |
| Coral callout / CTA band | 32px card, 64px band | 12px | #cc785c, white text | 28px serif head in band |
| Connector tile | 20px | 12px | Canvas | 16px 500 label |
| Category tab | 8px 14px | 8px | Transparent; active #efe9de | 14px 500, muted when idle |
| Badge | 4px 12px | pill | #efe9de or terracotta | 13px or 12px caps |
| Cookie card | 24px | 12px | #181715 | 14px body |

## Borrow and avoid
Borrow: tinted neutrals instead of pure white; serif display paired with plain sans body; one warm action colour used sparingly.
Avoid: the Anthropic spike mark and Claude name; the exact terracotta-plus-cream pairing as a brand lookalike.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #cc785c;
  --color-action-pressed: #a9583e;
  --color-ink: #141413;
  --color-body: #3d3d3a;
  --color-muted: #6c6a64;
  --color-canvas: #faf9f5;
  --color-band: #f5f0e8;
  --color-tile: #efe9de;
  --color-hairline: #e6dfd8;
  --color-dark: #181715;
  --color-dark-raised: #252320;
  --radius-button: 8px;
  --radius-card: 12px;
  --space-card: 32px;
  --space-section: 96px;
  --font-display: Copernicus, "Tiempos Headline", serif;
  --font-body: StyreneB, Inter, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
}
```
