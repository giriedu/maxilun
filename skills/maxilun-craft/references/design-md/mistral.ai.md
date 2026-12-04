# Mistral AI design brief

> A warm cream-and-orange AI lab page where a mountain sunset gradient and a closing striped band replace the usual cold blue-grey tech look.

## Identity
Mistral's site sounds literary and sunlit: an old-style serif for the hero and statistics, Inter for everything functional, and a palette lifted from dusk skies. The sunset appears twice: a gradient laid over mountain photography, and a stripe band that finishes pages. Orange is the working action colour.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Orange primary | #fa520f | Main buttons, links, stripe band |
| Orange deep | #cc3a05 | Pressed state |
| Sunshine amber | #ffa110 / #ff8105 | Sunset hero tones |
| Sunshine light | #ffd06a / #ffb83e | Upper gradient stops |
| Saturated yellow | #ffd900 | Block accent |
| Cream | #fff8e0 | Cards, footer, CTA banners |
| Cream light | #fffaeb | Soft cream cards |
| Cream deeper | #fff0c2 | Badges |
| Ink | #1f1f1f | Headlines, dark buttons |
| Steel | #6a6a6a | Muted text |
| Canvas | #ffffff | Default page |
| Surface | #fafafa | Quiet panels |
| Hairline | #e5e5e5 | Borders |
| Code surface | #1c1c1e | Code blocks, photographic cards |

## Type
- PP Editorial Old for hero (84/400/1.05, -1.5px), display 64, heading 52 and stat numerals 56.
- Inter for headings 36 down to 18 at weight 500, body 16/1.55, small 14, caption 13.
- Eyebrow 11/600 uppercase with 1px tracking; buttons 14/500.
- Code in JetBrains Mono 14/1.5.

## Shape and space
- Radii: 4, 6, 8 (buttons, inputs), 12 (cards), 16, 20, pill (tabs, badges).
- Spacing 4, 8, 12, 16, 20, 24, 32, 40; sections 48, 64, 96, hero 120.
- Flat; cream fill versus white separates cards, hairlines on forms.

## Components
- Orange primary button: 10x20 padding, 8px radius; cream, dark and transparent siblings.
- Pill tabs: active one fills ink.
- Cream card and cream pricing card, 12px radius with 32px padding; featured pricing tier on cream.
- Sunset hero band with 120px padding over mountain imagery.
- Sunset stripe band: solid orange strip closing the page.
- Code block with header bar, dark surface, 8px radius.
- Input 44px tall; contact form panel on cream.
- Stat cell, logo wall, FAQ accordion, app store badge on ink.

## Motion and density
- Motion: not specified.
- Airy, editorial pacing; dark code blocks add contrast among cream sections.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Hero display | PP Editorial Old | 84px / 1.05 | 400 | -1.5px |
| Display L | PP Editorial Old | 64px / 1.10 | 400 | -1px |
| Heading 1 / stat figure | PP Editorial Old | 52px / 1.15; 56px / 1.10 | 400 | -0.5px; -1px |
| Heading 2 | Inter | 36px / 1.20 | 500 | -0.5px |
| Heading 3 / 4 / 5 | Inter | 28px / 1.25; 22px / 1.30; 18px / 1.40 | 500 | 0 |
| Subtitle | Inter | 18px / 1.50 | 400 | 0 |
| Body | Inter | 16px / 1.55 (500 for medium); 14px / 1.50 | 400 | 0 |
| Caption / micro | Inter | 13px / 1.40; 12px / 1.40 | 400 to 600; 500 | 0 |
| Eyebrow | Inter | 11px / 1.40 | 600 | 1px, uppercase |
| Button | Inter | 14px / 1.30 | 500 | 0 |
| Code | JetBrains Mono | 14px / 1.50 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 10px 20px | 8px | #fa520f, white 14px 500 text | Pressed #cc3a05; disabled #e5e5e5 fill, #a8a8a8 text |
| Cream button | 10px 20px | 8px | #fff8e0, 1px #e6d5a8 border | |
| Dark button | 10px 20px | 8px | #1f1f1f, white text | |
| Secondary button | 10px 20px | 8px | Transparent, 1px #c7c7c7 | |
| Text input | 44px, 12px 16px | 8px | White, 1px #c7c7c7 | Focus: 2px #fa520f |
| Standard card | 24px | 12px | White, 1px #ededed | Feature and pricing variants use 32px |
| Cream card | 32px | 12px | #fff8e0, 1px #e6d5a8 | Featured pricing: 2px orange border |
| Product feature card | 32px | 12px | White, 1px border, shadow 0 4px 12px rgba(0,0,0,0.04) | |
| Pill tab | 8px 16px | full | White, 1px #e5e5e5; active #1f1f1f | 14px 500 |
| Underline tab | 12px 16px | 0 | Transparent; active 2px orange underline | |
| Badge | 4px 10px | full | Orange, cream or ink fill | 13px 600 |
| Code block | 16px | 8px | #1c1c1e, mono 14px | |
| Sunset stripe band | 20px 0 | 0 | Orange | Closes each page |
| CTA banner | 64px | 12px | #fff8e0 | |

## Borrow and avoid
Borrow: warm cream plus a single saturated action tone; serif display above a neutral sans; close pages with a distinctive band.
Avoid: the Mistral logo, wordmark and Le Studio naming; the mountain sunset photography and its exact gradient.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #fa520f;
  --color-action-pressed: #cc3a05;
  --color-cream: #fff8e0;
  --color-cream-edge: #e6d5a8;
  --color-ink: #1f1f1f;
  --color-canvas: #ffffff;
  --color-hairline: #e5e5e5;
  --color-hairline-strong: #c7c7c7;
  --color-code: #1c1c1e;
  --color-glow: #ffa110;
  --radius-control: 8px;
  --radius-card: 12px;
  --space-card: 32px;
  --space-section: 64px;
  --space-hero: 120px;
  --font-display: "PP Editorial Old", Georgia, serif;
  --font-body: Inter, system-ui, sans-serif;
  --font-mono: "JetBrains Mono", monospace;
}
```
