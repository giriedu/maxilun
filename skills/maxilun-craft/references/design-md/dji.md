# DJI design brief

> A bright product showroom: studio renders in square gutter-split tiles on white, tight-tracked Open Sans in soft near-black, and every action a blue pill.

## Identity
Photography leads and interface stays quiet, so drones, gimbals and cameras are the content. Text is never pure black; it steps through three opacities of one ink. Colour is nearly reserved for actions, with a small burnt-orange label marking product rank. The store layer adds shopping furniture (option cards, sticky buy bar) on the same restrained base.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand blue | #0070d5 | Store pill, Buy Now, active selectors |
| Store blue | #0060ef | Store buy buttons, selected option ring, links |
| Blue tint | #deeafd | Add to Cart pill fill |
| Link blue | #1890ff | "Learn more" style text links |
| Ink | #262626 | Headings and body |
| Ink secondary | #595959 | Secondary text |
| Ink tertiary | #8c8c8c | Tile eyebrows |
| Canvas | #ffffff | Page, nav, purchase bar |
| Soft panel | #f7f9fa | Feature-link band, store panels |
| Fog | #f5f5f5 | Region pill |
| Hairline | #f0f0f0 | Tab track |
| Footer | #272727 | Charcoal brand footer |
| Tier orange / badge | #be4e04 / #fa8c16 | Rank eyebrows, option corner badge |
| Error | #f5222d | Out of stock |

## Type
Open Sans only, tracked tight (about -0.02em body, -0.03em headings).
- Display 48/1.08 and 40/1.2 at 600; spec numbers 40px at 400.
- Headings 32 (600), 24 (600), 20 (600).
- Body and buttons 16/1.5 at 400; UI 14px; captions and badges 12px.
- Product names run large and light (400) to feel like wordmarks.

## Shape and space
- Radius: 4px small, 8px option cards, 60 to 64px and 100px for pills, full for icons.
- Product tiles are square-cornered.
- Spacing: 4, 8, 12, 16, 20, 24, 32, 40, 48px; 64px section gaps.
- Flat; selection shown by a 2px blue ring.
- Nav height 64px; buttons 32, 40 or 48px tall.

## Components
- Primary pill: blue fill, white label, 40px tall.
- Outline pill: 1px ink border, transparent fill; hero ghost pill is white outline over photos.
- Store pill in nav with bag icon, 32px tall.
- Option card: 8px radius, 2px blue ring when chosen, orange corner badge.
- Sticky white purchase bar in the store.
- Announcement strip (#fafafa) above the nav; pale category icon strip, 124px tall.

## Motion and density
- Hero carousel is full height; other motion not specified.
- Airy tiles on brand pages, denser option and purchase chrome in the store.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | Open Sans | 48/1.08 | 600 | -1.44px |
| Display / spec value | Open Sans | 40/1.2 | 600 / 400 | -1.2px |
| Heading | Open Sans | 32/1.125 | 600 | -0.96px |
| Title / product name | Open Sans | 24/1.17 | 600 / 400 | -0.72px |
| Price / subhead | Open Sans | 20/1.2 | 600 | -0.4 to -0.6px |
| Option title | Open Sans | 18/1.33 | 600 | -0.36px |
| Body / button | Open Sans | 16/1.5 and 16/1.25 | 400 | -0.32px |
| UI / nav | Open Sans | 14/1.43 and 14/1 | 400 | -0.28px |
| Caption / badge | Open Sans | 12/1.33 | 400 / 600 | -0.24px |
| Micro tag | Open Sans | 10/1.8 | 600 | -0.2px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Announcement bar | auto | 0 | #fafafa, ink text | 14px; link in #0070d5 |
| Nav bar | 64px tall | 0 | white, #303233 labels | Overlay variant: transparent with white labels |
| Store pill | 32px, 8px 16px 8px 34px | full | #0070d5, white | Left padding holds a bag icon |
| Primary button | 40px, 0 16px | 24px | #0070d5, white 16px | Outline twin: 1px ink border, padding 0 15px |
| Large outline button | 48px, 14px 16px | full | transparent, 1px ink | Hero ghost: 32px, 64px radius, white border |
| Buy now pill | 48px, 14px 32px | full | #0060ef, white | Add to cart: #deeafd fill, #0060ef label |
| Product card | none | 0 | #f5f5f5 backdrop | Tier eyebrow #be4e04 12px; text links #1890ff |
| Option card | 24px | 8px | white, 1px #d9d9d9 | Active: 1px #0060ef, padding 23px; unavailable: dashed #dddddd |
| Option badge | 2px 8px | 0 | #fa8c16 | 12px semibold white |
| Comparison tab | 14px 0 | 0 | 1px #f0f0f0 rule | Active: ink text and ink underline; inactive #595959 |
| Purchase bar | 16px 0 | 0 | white, 1px #e8e8e8 top | 20px semibold price |
| Benefits panel | 16px | 8px | #f6f8f9 | #3b3e40 text |
| FAQ row | auto | 0 | 1px #e8e8e8 below | 16px semibold question |
| Footer | 32px 16px | 0 | #272727, #b3b3b3 links | Dividers #414141; Download App pill #383838 |

## Borrow and avoid
Borrow: keep chrome neutral so product imagery leads; step one ink through opacities; reserve a warm accent for rank labels only.
Avoid: DJI logo, product renders and naming; the exact tile gutters and store flow.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-action: #0070d5;
  --color-store: #0060ef;
  --color-store-tint: #deeafd;
  --color-link: #1890ff;
  --color-ink: #262626;
  --color-ink-soft: #595959;
  --color-canvas: #ffffff;
  --color-fog: #f5f5f5;
  --color-panel: #f6f8f9;
  --color-rule: #e8e8e8;
  --color-footer: #272727;
  --radius-option: 8px;
  --radius-button: 24px;
  --radius-pill: 9999px;
  --space-step: 8px;
  --space-section: 64px;
  --font-sans: 'Open Sans', sans-serif;
}
```
