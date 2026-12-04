# Airbnb design brief

> A friendly white marketplace where photography does the talking and one coral-pink accent marks every action; type stays light and rounded shapes stay soft.

## Identity
Built for travellers browsing homes, experiences and services. The mood is welcoming and unhurried: big images, lots of air, restrained type weights. A single hot pink-red carries every call to action, the search button and rating moments, so nothing else needs to shout.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand accent | #ff385c | Primary buttons, search orb, key highlights |
| Accent pressed | #e00b41 | Active state of the accent |
| Accent disabled | #ffd1da | Inactive accent button |
| Error text | #c13515 | Inline validation messages |
| Ink | #222222 | Headings, icons, stars |
| Body | #3f3f3f | Running text |
| Muted | #6a6a6a | Secondary labels (lighter: #929292) |
| Canvas | #ffffff | Page and card background |
| Soft surface | #f7f7f7 | Quiet panels, #f2f2f2 for circular icon buttons |
| Hairline | #dddddd | Dividers and outlines (#ebebeb softer) |
| Premium tiers | #460479 / #92174d | Luxe and Plus labelling |
| Legal link | #428bff | Fine-print links |

## Type
Airbnb Cereal VF, falling back to Circular and system sans.
- Page heading 28px / 700 / 1.43; section heading 22px / 500 / 1.18 with -0.44px tracking
- Card title 16px / 600 / 1.25; body 16px / 400 / 1.5
- Small text 14px / 400 / 1.43; caption 13px; badge 11px / 600
- Big review score 64px / 700 / 1.1 with -1px tracking
- Tracking is neutral nearly everywhere; only tiny tags are uppercase (8px, 0.32px spacing).

## Shape and space
- Radii: 4, 8, 14, 20, 32 and full pill; cards about 14px, buttons 8px, search bar a pill.
- Spacing steps: 2, 4, 8, 12, 16, 24, 32, 48, 64 (64 between sections).
- Depth comes mostly from hairlines and white-on-grey contrast, with a small shadow on floating search and menus.
- Content sits in a centred wide container with generous side margins.

## Components
- Primary button: accent fill, white label, 48px tall, 8px radius; pill variant uses 14px text.
- Search bar: full-pill container with a 48px accent circle holding the magnifier.
- Top nav: three product entries (Homes, Experiences, Services) with illustrated icons and a small NEW badge.
- Listing card: large rounded photo, title at 16px/600, muted meta lines, rating with a star.
- Circular icon buttons: 32px, light grey fill, used for carousel arrows and favourites.
- Date picker and forms: outlined fields with hairline borders, strong ink on selection.
- Footer: soft grey band with link columns.

## Motion and density
- Motion is minimal: pressed buttons only swap fill, with no transform; hovered cards lift with one soft shadow (0 0 0 1px at 2%, 0 2px 6px at 4%, 0 4px 8px at 10% black).
- Density is low: few elements per row, image-led grids, collapsing to single column on small screens with large touch targets.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Rating figure | Cereal VF | 64px / 1.1 | 700 | -1px |
| Page heading | Cereal VF | 28px / 1.43 | 700 | 0 |
| Listing title | Cereal VF | 22px / 1.18 | 500 | -0.44px |
| Section heading | Cereal VF | 21px / 1.43 | 700 | 0 |
| Sub-section | Cereal VF | 20px / 1.2 | 600 | -0.18px |
| Card title, nav link | Cereal VF | 16px / 1.25 | 600 | 0 |
| Body | Cereal VF | 16px / 1.5 | 400 | 0 |
| Meta, small body | Cereal VF | 14px / 1.43 | 400 | 0 |
| Button | Cereal VF | 16px / 1.25 (14px on pills) | 500 | 0 |
| Badge | Cereal VF | 11px / 1.18 | 600 | 0 |
| NEW tag | Cereal VF | 8px / 1.25 | 700 | +0.32px, uppercase |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 48px; 14px 24px | 8px | #ff385c, white label | Pressed #e00b41; disabled #ffd1da with white label |
| Secondary button | 48px; 13px 23px | 8px | white, 1px ink outline | Used for Save and Cancel |
| Pill button | 10px 20px | full | accent fill, 14px label | Featured sub-CTAs |
| Text input | 56px; 14px 12px | 8px | white, 1px #dddddd | Focus: 2px ink border, no glow; label above in muted 14px/500 |
| Search bar | 64px; 14px 24px | full | white, hairline ring plus the single shadow | Divided into Where / When / Who by vertical hairlines |
| Search orb | 48px circle | full | accent fill, white icon | Sits at the bar's right end |
| Top nav | 80px tall | none | white, 1px bottom hairline | Active tab: ink label with 2px underline; inactive muted |
| Property card | photo 1:1; meta block 16px pad | 14px | white, flat | Hover lifts with shadow; heart top-right, badge top-left |
| Guest badge | 4px 10px | full | white, shadow | 11px/600 over the photo |
| NEW tag | 2px 6px | full | white | Anchored to a nav icon corner |
| Icon button | 32px (40px outlined variant) | full | #f2f2f2 | Carousel arrows, save hearts |
| Reservation / host card | 24px padding | 14px | white, 1px hairline, one shadow | Sticky right rail, ~32% width |
| Date cell | 40px circle | full | transparent; selected ink with white text | Range fill #f7f7f7 between ends |
| Footer | 48px 80px | none | white, three link columns | Muted legal band below |

## Borrow and avoid
Borrow:
- Reserve one saturated colour for actions only and let imagery supply the rest of the colour.
- Keep display weights modest (500-600) so the page feels hospitable, not corporate.
- Pair pill-shaped search with softly rounded cards for a consistent friendly geometry.

Avoid:
- The Rausch pink as your own brand colour, the Bélo logo or Airbnb naming.
- Copying the exact nav icon set, listing photography or search layout.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-accent: #ff385c;
  --color-accent-pressed: #e00b41;
  --color-accent-disabled: #ffd1da;
  --color-ink: #222222;
  --color-body: #3f3f3f;
  --color-muted: #6a6a6a;
  --color-hairline: #dddddd;
  --color-surface: #f7f7f7;
  --radius-control: 8px;
  --radius-card: 14px;
  --radius-pill: 9999px;
  --space-1: 4px;
  --space-2: 8px;
  --space-4: 16px;
  --space-6: 24px;
  --space-section: 64px;
  --font-sans: "Airbnb Cereal VF", Circular, system-ui, sans-serif;
}
```
