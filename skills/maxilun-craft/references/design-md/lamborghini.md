# Lamborghini design brief

> A true-black showroom where huge uppercase headlines and sharp rectangles sit over cinematic video, with a single amber-gold button as the only warm note.

## Identity
The site treats black as empty stage space: surfaces are pure black, type is white, and photography or video does the emotional work. The tone is commanding rather than polite, built from capital letters, zero rounding and extreme jumps in type scale. Gold is reserved for the one action the visitor is meant to take.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Gold | #ffc000 | Primary action buttons |
| Gold pressed | #917300 | Hover/pressed on gold |
| Gold text | #ffce3e | Inline highlighted labels |
| Black | #000000 | Page, hero, header, footer |
| Dark iron | #181818 | Footer and deep sections |
| Charcoal | #202020 | Cards and panels on black |
| White | #ffffff | Text on dark, light-mode button fill |
| Near white / mist | #f8f8f8 / #e6e6e6 | Rare light content blocks |
| Ash | #7d7d7d | Metadata, timestamps |
| Steel | #969696 | Disabled text, neutral button |
| Cyan | #29abe2 | Informational accent |
| Link blue | #3860be | Link hover |
| Teal action | #1eaedb | Ghost button hover fill |

## Type
- LamboType (neo-grotesk with angled terminals), with Roboto and Helvetica fallbacks; Open Sans for some forms.
- Hero 120px/400/0.92; display 80/1.13; section 54/1.19; sub-section 40/1.15; feature 27/1.37.
- Body 18/1.56 and 16/1.5; button 14.4 with 0.14 to 0.2px tracking; caption 14/600 with -0.42px; label 12 with 0.96px; micro 10.
- Headings are uppercase at regular weight; line-height tightens as size grows.

## Shape and space
- Radius 0 almost everywhere; 2px for badges; 20px only on toggle switches.
- Base unit 8px; section padding 48 to 56px vertical, 40px horizontal.
- Grid is 12-column, content about 1200px inside a 1440px maximum; heroes go full-bleed.
- Elevation through steps of black to #181818 to #202020; translucent black overlays at 70, 50, 25 percent for modals and dimming.

## Components
- Gold CTA: #ffc000, black text, 24px padding, 0 radius.
- Ghost button: transparent with 1px white border, 16px padding, half opacity; fills teal on hover.
- White and black filled buttons for contexts where gold is wrong.
- Nav: centred logo, MENU on the left, search and bookmark icons on the right.
- Card: charcoal block or photo with overlaid white text, 1px #202020 bottom rules.
- Hero: full-viewport video with the logo floating above.
- Hexagonal pause control with thin white outline.

## Motion and density
- Full-bleed video is the principal movement; UI transition timings are not specified.
- Sparse: black gaps between blocks serve as whitespace.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Hero display | LamboType | 120px / 0.92 | 400 | normal, uppercase |
| Display 2 | LamboType | 80px / 1.13 | 400 | normal, uppercase |
| Section title | LamboType | 54px / 1.19 | 400 | normal, uppercase |
| Sub-section / feature head | LamboType | 40px / 1.15; 27px / 1.37 | 400 | normal, uppercase |
| Card title | LamboType | 24px | 400 | normal |
| Body large / body | LamboType | 18px / 1.56; 16px / 1.5 | 400, 700 for UI | 0 to 0.16px |
| Button | LamboType | 16px (gold CTA); 14.4px and 13px (ghost, small) | 400; 300 to 700 | 0.14 to 0.2px, uppercase |
| Caption | LamboType | 14px / 1.14 to 1.5 | 600 to 700 | -0.42px, uppercase |
| Label | LamboType | 12px / 1.83 | 400 to 500 | 0.96px, uppercase |
| Micro | LamboType | 10px | 400 | 0.225px, uppercase |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Gold CTA | 24px padding, 16px text | 0 | #ffc000, black text, no border | Hover #917300 |
| Ghost button | 16px padding | 0 | Transparent, 1px white border, 50% opacity | Hover #1eaedb fill at 70%; focus 2px black outline |
| White button | not specified | 0 | White fill, #202020 text | For dark sections without gold |
| Black button | not specified | 0 | #000000 fill, #202020 text | Inverted on light sections |
| Neutral button | not specified | 0 | #969696 fill, #202020 text | Tertiary action |
| Header | floating, fixed | 0 | Transparent over black, no border | Centred emblem, MENU left, icons right |
| Hero | 100vh | 0 | Video with dark top and bottom gradient | 16:9 or wider media |
| Card / panel | not specified | 0 | #202020 on #000000; 1px #202020 dividers | Full-bleed photo, white overlay text |
| Badge | 8px, 10px text | 2px | #969696, white text | Tiny metallic tag |
| Toggle switch | not specified | 20px | 1px #dddddd border | Only rounded control |
| Hex pause button | not specified | hexagon | Thin white outline | Bottom right of hero |
| Progress bar | thin line | 0 | White | Bottom of hero |
| Section spacing | 48 to 56px vertical, 40px horizontal | 0 | none | 8px base; 1200px content, 1440px max |

## Borrow and avoid
Borrow: use a single warm accent on a black field; step surfaces by darkness rather than shadows; commit to one typeface at a 12:1 scale range.
Avoid: the bull emblem and Lamborghini wordmark or LamboType; vehicle footage and model names.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-accent: #ffc000;
  --color-accent-hover: #917300;
  --color-canvas: #000000;
  --color-panel: #202020;
  --color-deep: #181818;
  --color-ink: #ffffff;
  --color-ink-soft: #f5f5f5;
  --color-muted: #7d7d7d;
  --color-neutral-fill: #969696;
  --color-ghost-hover: #1eaedb;
  --color-link: #3860be;
  --radius-none: 0;
  --radius-badge: 2px;
  --radius-switch: 20px;
  --space-button: 24px;
  --space-section: 56px;
  --font-display: LamboType, Roboto, "Helvetica Neue", Arial, sans-serif;
}
```
