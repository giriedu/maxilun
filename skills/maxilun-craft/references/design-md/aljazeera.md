# Al Jazeera design brief

> A dense, flat newsroom page where one orange mark signs the brand and a separate red is spent only on live coverage; controls are small black capsules.

## Identity
Built for readers scanning many headlines at once. The page behaves like newsprint: white ground, packed photo grids, bold Roboto headline stacks, no shadows. Colour is rationed by job: orange for identity, red for "happening now", black for actions. The corporate network pages invert this onto a near-black ground with indigo panels and gold accents.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand orange | #fa9000 | Masthead logo block, short bar before section labels |
| Live red | #c31833 | LIVE badge, breaking band, timeline dots |
| Ink | #000000 | Headlines, pill buttons |
| Body | #333333 | Article text |
| Muted | #595959 | Eyebrows, big ranking numerals, input border |
| Canvas | #ffffff | Page, nav, footer |
| Soft surface | #f0f0f0 | Newsletter card |
| Rule | #d8d8d8 | List dividers |
| Silver | #bebebe | Live-timeline rail |
| Network canvas | #181818 | Leadership portrait pages |
| Indigo | #272967 | Network hero panel |
| Night navy | #100e2f | Network utility strip |
| Gold / amber | #dba200 / #ffa000 | Network rules, active links |
| Rail teal / crimson | #00cbca / #bc0000 | Vertical section strips on network pages |

## Type
Roboto throughout, weights 300 to 900.
- Headlines 700: 40/1.2, 32/1.25, 24/1.3, 18/1.35 px; network titles 36px.
- Section label: 24px weight 300, uppercase.
- Status labels (LIVE, Trending): 14px weight 900.
- Body 16/1.5, metadata 14/1.45, captions 12/1.4.
- Letter-spacing stays 0; hierarchy comes from the weight spread, not tracking.

## Shape and space
- Radius: 2px badges, 4px tags, 10px thumbnails and video cards, 18px black pills, 22px email field, full for avatars and icon buttons.
- Article photos stay square-cornered; only controls and carousel media round.
- Spacing steps 2, 4, 8, 12, 16, 20, 24, 30px; gaps between news cards are small.
- Elevation: none on news pages; hairline rules separate. One dropdown shadow (0 6px 12px at 17.5% black) on network menus.
- Layout: roughly 1100px multi-column grid with a right rail; live blogs use one column plus rail.

## Components
- Black pill button: 18px radius, padding 6px 17px, white 16px label.
- Section label lockup: 8px orange bar flush against a light uppercase grey label.
- Live strip: red dots on a silver vertical rail beside timestamped items.
- Breaking band: full-width red with white 18px bold text.
- Most Popular row: oversized grey numeral beside a bold headline, hairline between rows.
- Newsletter card: soft grey panel, 20px padding, capsule input with 1px grey border.
- Network leader card: portrait on near-black with a bottom scrim and white name; gold-bordered (3px #ffc500) select control.

## Motion and density
- Density is the point: crowded grids, small gaps, rules instead of air.
- Motion not specified beyond pulsing live dots implied by the timeline.
- Mobile: hamburger nav keeps logo and LIVE pill; grids step down to one column and the timeline rail persists.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Headline XL | Roboto | 40/1.2 | 700 | 0 |
| Headline L | Roboto | 32/1.25 | 700 | 0 |
| Headline M (card title) | Roboto | 24/1.3 | 700 | 0 |
| Headline S (list, band) | Roboto | 18/1.35 | 700 | 0 |
| Network display | Roboto | 36/1.2 | 700 | 0 |
| Section label | Roboto | 24/1.2 | 300 | 0, uppercase |
| Status label (LIVE) | Roboto | 14/1 | 900 | 0 |
| Body | Roboto | 16/1.5 | 400 | 0 |
| Metadata | Roboto | 14/1.45 | 400 | 0 |
| Caption | Roboto | 12/1.4 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Nav bar | 0 15px side padding | 0 | white, black text | Logo block orange with white mark |
| Black pill button | 6px 17px | 18px | #000 fill, white 16/1 label | Mini variant 1px 6px, 12px label, full radius |
| Text input | 0 15px, capsule | 22px | white, 1px #595959 | 16px black text |
| News card | none | 0 photo | white, no border | 24px bold title, thumbnails 10px radius |
| Live badge | inline | 2px | red #c31833 text | 14px weight 900 |
| Breaking band | full width | 0 | #c31833 fill, white text | 18px bold |
| Most-popular row | 16px 0 | 0 | 1px #d8d8d8 below | Numeral 32px grey #595959 |
| Newsletter card | 20px | 0 | #f0f0f0 | 24px bold title plus capsule input |
| Network hero panel | 24px | 0 | #272967, white 36px | Utility strip #100e2f above |
| Network nav | 0 | 0 | white, #323232 text | Active link #ffa000 |
| Leader card | 0 | 0 | #181818, white name | Portrait with bottom scrim |
| Select control | compact | 0 | white, 3px #ffc500 border | #323232 text |
| Network footer | 0 | 0 | #000, #dddddd text | 14px links |

## Borrow and avoid
Borrow: reserve one colour for urgent state only; give controls a capsule shape so they read on a flat page; use a very wide weight range inside a single family.
Avoid: the eagle logo block and wordmark lettering; the orange-bar-plus-label lockup copied verbatim, news photography, and the exact grid.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-brand: #fa9000;
  --color-live: #c31833;
  --color-ink: #000000;
  --color-body: #333333;
  --color-muted: #595959;
  --color-soft: #f0f0f0;
  --color-rule: #d8d8d8;
  --color-network-bg: #181818;
  --color-network-panel: #272967;
  --radius-badge: 2px;
  --radius-media: 10px;
  --radius-pill: 18px;
  --radius-field: 22px;
  --space-step: 4px;
  --space-card: 20px;
  --font-sans: Roboto, sans-serif;
}
```
