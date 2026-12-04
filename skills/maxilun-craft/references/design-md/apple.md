# Apple design brief

> Gallery-quiet product marketing: full-bleed light and dark tiles, tight SF headlines, and one blue for every clickable thing.

## Identity
The site behaves like an exhibition hall. Each screen-height tile holds a headline, a one-line promise, two small capsule links and a product render; chrome is nearly absent so the object dominates. Flipping the tile background between pale and near-black is the only section divider used.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Action blue | #0066cc | Links, capsule buttons |
| Focus blue | #0071e3 | Keyboard focus outline |
| Link on dark | #2997ff | Inline links over dark tiles |
| Ink | #1d1d1f | Headlines, body, dark buttons |
| Muted ink | #7a7a7a | Disabled text, legal lines |
| Canvas | #ffffff | Default page and cards |
| Parchment | #f5f5f7 | Alternate tiles, footer, sticky bar |
| Dark tiles | #272729 / #2a2a2c / #252527 | Stacked dark sections |
| Void | #000000 | Top nav, video frames |
| Hairline | #e0e0e0 | Card and chip borders |
| Chip gray | #d2d2d7 (about 64% alpha) | Round controls over photos |

## Type
SF Pro Display for large sizes, SF Pro Text below roughly 20px, with system-ui fallbacks.
- 56px / 600 / 1.07, tracking -0.28px: hero
- 40px / 600 / 1.1: tile headline
- 28px / 400 / 1.14: tile subcopy
- 21px / 600: tagline, sub-nav title
- 17px / 400 / 1.47, tracking -0.374px: body (17, not 16)
- 14px / 400 / 1.43: captions, utility buttons
- 12px / 400: nav links, fine print
Weights run 300, 400, 600 only; 500 never appears. Text 17px and up gets slight negative tracking.

## Shape and space
- Radii: 0 for tiles, 8 utility buttons, 11 pale capsules, 18 store cards, 9999 for primary pills, chips and search.
- 8px base; tile padding 80px vertically, card padding 24px, gutters 20-24px.
- Depth: flat everywhere except one soft shadow (0.22 black, 3px 5px 30px) under product renders; sticky bars use translucent parchment with blur.
- Containers: about 980px for reading, 1440px for grids, tiles go edge to edge.

## Components
- Primary button: blue capsule, 17px text, 11x22 padding, press scales to 0.95.
- Ghost capsule: transparent, blue text and 1px blue border.
- Dark utility button: ink fill, 14px text, 8px radius.
- Global nav: 44px black bar with 12px links; sub-nav 52px frosted parchment with a persistent Buy button.
- Product tile: centered headline, tagline, two buttons, render below.
- Store card: white, hairline border, 18px radius, square image, name, price, text link.
- Option chip: pill with thumbnail, label and price delta; selected state gets a 2px blue border.
- Search: 44px-tall pill input.

## Motion and density
- Very low density; roughly one idea per viewport with 64px or more of air around headlines.
- Press feedback is the scale-down transform; other animation is not specified.
- Footer is the one deliberately dense area, with relaxed 2.41 link leading.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | SF Pro Display | 56/1.07 | 600 | -0.28px |
| Tile headline | SF Pro Display | 40/1.1 | 600 | 0 |
| Section title | SF Pro Text | 34/1.47 | 600 | -0.374px |
| Lead | SF Pro Display | 28/1.14 | 400 | 0.196px |
| Airy lead | SF Pro Text | 24/1.5 | 300 | 0 |
| Tagline | SF Pro Display | 21/1.19 | 600 | 0.231px |
| Body | SF Pro Text | 17/1.47 | 400 (600 strong) | -0.374px |
| Caption / utility button | SF Pro Text | 14/1.43 | 400 (600 strong) | -0.224px |
| Nav link / fine print | SF Pro Text | 12/1.0 | 400 | -0.12px |
| Legal micro | SF Pro Text | 10/1.3 | 400 | -0.08px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary pill | 11px 22px | 9999px | #0066cc fill, white 17px text | Focus outline #0071e3; press scales to 0.95 |
| Store hero button | 14px 28px | 9999px | #0066cc fill, 18px weight 300 text | Configurator and store heroes |
| Secondary pill | 11px 22px | 9999px | white fill, blue text, 1px blue border | Pairs beside primary |
| Dark utility button | 8px 15px | 8px | #1d1d1f fill, white 14px text | Compact actions |
| Pearl capsule | 8px 14px | 11px | #fafafc fill, #333333 text | Quiet secondary |
| Round icon button | 44px square | 9999px | #d2d2d7 translucent fill, ink glyph | Sits over photos |
| Global nav | 44px tall | 0 | #000000 bar, white 12px links | Always dark |
| Sub-nav | 52px tall | 0 | #f5f5f7 frosted, 21px title | Buy button stays visible |
| Product tile | 80px padding | 0 | #ffffff, #f5f5f7 or #272729 / #2a2a2c / #252527 | Edge to edge, 40px headline |
| Store card | 24px padding | 18px | white, 1px #e0e0e0 | Square image, name, price, link |
| Option chip | 12px 16px | 9999px | white, 1px hairline | Selected: 2px blue border |
| Search input | 44px tall | 9999px | white or #f5f5f7 fill | Pill field |

## Borrow and avoid
Borrow: alternate surface tone instead of drawing dividers; keep a single interactive color; reserve the only shadow for the hero object.
Avoid: Apple product imagery, logos and naming; the exact tile sequence and copy cadence.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-action: #0066cc;
  --color-focus: #0071e3;
  --color-action-on-dark: #2997ff;
  --color-ink: #1d1d1f;
  --color-ink-muted: #7a7a7a;
  --color-canvas: #ffffff;
  --color-parchment: #f5f5f7;
  --color-tile-dark: #272729;
  --color-hairline: #e0e0e0;
  --radius-sm: 8px;
  --radius-md: 11px;
  --radius-lg: 18px;
  --radius-pill: 9999px;
  --space-1: 8px;
  --space-3: 24px;
  --space-section: 80px;
  --font-display: "SF Pro Display", system-ui, -apple-system, sans-serif;
  --font-text: "SF Pro Text", system-ui, -apple-system, sans-serif;
}
```
