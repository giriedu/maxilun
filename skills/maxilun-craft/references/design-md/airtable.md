# Airtable design brief

> Calm white pages and near-black pill-ish buttons, interrupted every few screens by saturated full-width colour slabs that supply all the personality.

## Identity
Airtable's marketing site targets teams evaluating workflow software, and it reads like a printed magazine: headline, a little copy, an image cluster, then space. Nothing decorative sits behind the type. Personality comes from large colour slabs (oxide red, forest green, ink navy, cream) that break up long scrolls, while a separate, more clinical dialect governs the pricing page.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Ink / primary | #181d26 | Headlines, primary button fill, dark slabs |
| Primary pressed | #0d1218 | Active state of the main button |
| Body | #333840 | Running text |
| Muted | #41454d | Footer links, captions, breadcrumbs |
| Canvas | #ffffff | Default page background |
| Soft surface | #f8fafc | Tabbed feature cards, featured pricing tier |
| Strong surface | #e0e2e6 | Light grey closing CTA band |
| Hairline | #dddddd | Input outlines, dividers, outlined buttons |
| Coral slab | #aa2d00 | Large homepage showcase card |
| Forest slab | #0a2e0e | Deep green demo card |
| Cream | #f5e9d4 | Callout band holding UI fragments |
| Pastels | #fcab79 / #a8d8c4 / #f4d35e / #d9a441 | Demo-grid card backgrounds |
| Link | #1b61c9 | Inline links only (not the main button) |
| Success | #006400 | Confirmation text |

## Type
- Haas Groot Disp for display sizes, Haas for 24px and below; Inter Display at odd weights (475) on pricing only.
- Hero 40/400/1.2; second-tier headline 48/500/1.1; section head 32/400/1.2.
- Titles 24/400/1.35, 20/400/1.5, 18/500/1.4; buttons and labels 16/500.
- Body 14/400/1.25; captions 14/500 with 0.16px tracking; legal 13.12/600.
- Pricing: 44.8, 28 and 20px at weight 475.
- Weight never goes above 500 in editorial copy; emphasis comes from size and colour.

## Shape and space
- Radii: 2px legal buttons, 6px inputs, 10px content cards, 12px primary buttons and big slabs, pill only on pricing.
- 4px base; steps 4, 8, 12, 16, 24, 32, 48; 96px vertical padding between bands.
- Container about 1280px with 48px side room; cards gap 24px.
- Depth by colour blocking; buttons get only a faint tinted shadow, focus a 2px blue ring.

## Components
- Primary button: ink fill, white text, 16x24 padding, 12px radius; one per viewport.
- Secondary button: white with hairline outline, also used unchanged on dark slabs.
- Top nav: 64px white bar, never inverted over dark sections.
- Signature slabs: 48px padding, 12px radius, h2 plus short copy plus white button.
- Tabbed feature card: soft grey, 32px padding, tab rail left and content pane right.
- Demo-grid cards: 10px radius, 16px padding, deliberately uneven heights, each framing a product screenshot.
- Input: 44px tall, 6px radius, hairline border, blue border on focus.
- Pricing tier: 32px padding, 10px radius, featured tier only changes background tone.

## Motion and density
- Motion: not specified.
- Density is low: generous whitespace, one idea per band, three or four cards per row at desktop.
- Grids collapse by dropping columns (4, 3, 2, 1) rather than shrinking cards; nav becomes full-screen sheet on mobile.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display XL | Haas Groot Disp | 48px / 1.1 | 500 | 0 |
| Display L (hero) | Haas Groot Disp | 40px / 1.2 | 400 | 0 |
| Display M (slab head) | Haas Groot Disp | 32px / 1.2 | 400 | 0 |
| Title L | Haas | 24px / 1.35 | 400 | 0.12px |
| Title M / S | Haas Groot Disp / Haas | 20px / 1.5; 18px / 1.4 | 400; 500 | 0 |
| Button / label | Haas | 16px / 1.4 | 500 | 0 |
| Body | Haas | 14px / 1.25 | 400 | 0 |
| Caption | Haas | 14px / 1.35 | 500 | 0.16px |
| Legal | Haas | 13.12px / 1.2 | 600 | 0 |
| Pricing display / section / card | Inter Display | 44.8 / 28 / 20px, line-height 1.1 / 1.2 / 1.3 | 475 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 16px 24px | 12px | #181d26 fill, white text | Pressed #0d1218; one per viewport |
| Secondary button | 16px 24px | 12px | White, text #181d26, hairline outline | Unchanged on dark slabs |
| Pricing pill button | 12px 24px | 9999px | White, text #1d1f25 | Pricing page only |
| Legal button | 12px 10px | 2px | #1b61c9 fill, white 13.12px text | Compliance banners |
| Icon button | 40px circle | 9999px | White, ink glyph | Carousel arrows |
| Input | 44px tall, 12px 16px | 6px | White, #dddddd border | Focus: blue border plus 2px ring |
| Top nav | 64px | none | White, ink text 14px | Never inverts on dark bands |
| Signature slab | 48px | 12px | #aa2d00 or #0a2e0e, white text | h2 plus copy plus white button |
| Tabbed feature card | 32px | 12px | #f8fafc | Tab rail left, content right |
| Cream callout | 24px | 10px | #f5e9d4 | Holds UI fragments |
| Demo-grid card | 16px | 10px | White or pastel | Uneven heights, screenshot inside |
| Pricing tier | 32px | 10px | White; featured #f8fafc | Only background tone changes |
| Closing CTA band | 48px | 12px | #e0e2e6 | Display M head |
| Filter rail | 240px wide | none | White, body text #333840 | Article index |


## Borrow and avoid
Borrow: alternate calm white bands with a few saturated full-width slabs; keep one dark primary action per screen; cap weights so size does the emphasising.
Avoid: the Airtable wordmark, partner logos and product screenshots; the exact coral/forest slab sequence and demo-grid layout.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-ink: #181d26;
  --color-ink-pressed: #0d1218;
  --color-body: #333840;
  --color-muted: #41454d;
  --color-canvas: #ffffff;
  --color-surface-soft: #f8fafc;
  --color-hairline: #dddddd;
  --color-slab-coral: #aa2d00;
  --color-slab-forest: #0a2e0e;
  --color-slab-cream: #f5e9d4;
  --color-link: #1b61c9;
  --radius-input: 6px;
  --radius-card: 10px;
  --radius-button: 12px;
  --space-band: 96px;
  --space-slab: 48px;
  --font-display: "Haas Groot Disp", Haas, sans-serif;
  --font-body: Haas, sans-serif;
}
```
