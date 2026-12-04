# Nintendo (2001) design brief

> A Y2K console-faceplate page: brushed periwinkle bevelled plates, a halftone carbon nav bar with amber menu words, and outlined display type on hero photos.

## Identity
The web page treated as hardware. Every region is a discrete metal-looking plate with a light top edge and an indigo shadow line below, so the page feels assembled from moulded parts. Three voices: cool chrome for structure, near-black carbon slabs for authority, and warm orange or amber reserved for telling the user where to go. A cartoon mascot adds character.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand red | #e60012 | Logo pill |
| Signal orange | #f68d1f | Submit and "go" arrows |
| Amber | #ecab37 | Utility buttons, tabs, badges |
| Nav gold | #e48600 | Top menu words |
| Periwinkle canvas | #7a8aba | Main body |
| Light periwinkle | #8ba1d4 | Raised mid panels |
| Pale sky | #9fbee7 | Sub-nav strip, inset panels |
| Pale lavender | #acace7 | Home hero field |
| Pale ice | #c0d5e6 | News hero field |
| Chrome indigo | #3d4f97 | Bevel edges, tab borders |
| Carbon | #21242e | Nav bar, dark buttons, footer, text |
| Bevel rule | #5a5f8c | Dividers |
| White | #ffffff | Content cards, inputs |

## Type
Arial family only.
- Display: Arial Black 44px weight 900, white with heavy outline and hard shadow.
- Nav link 13px bold uppercase, +0.5px tracking; UI label 11px bold, +0.5px.
- Tagline 15px bold; body 12px; bold links 12px; micro 10px.
- Very small sizes throughout, matching the era.

## Shape and space
- Mostly sharp corners; 2 to 6px on fields and buttons, 10px on the speech bubble, full for logo pill and arrow discs.
- Largest panels use cut (chamfered) corners.
- Spacing: 2, 4, 8, 12, 16, 24, 32px; 48px sections.
- Depth from bevels and shadow lines, not blur.

## Components
- Nav bar: carbon slab about 28px tall with halftone dots, logo pill left, gold uppercase section words.
- Sub-nav strip in pale sky below.
- Left rail of vertical carbon tabs with rotated labels.
- Amber tool button; orange submit; black slab secondary button with icon.
- 22px orange round arrow disc and 18px arrow chip on news rows.
- Search field: white, 1px rule, about 20px tall.
- Mascot with speech bubble in the masthead.

## Motion and density
- Motion not specified.
- Dense, small-type layout with many modules packed on each page.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | Arial Black | 44/1.0 | 900 | 0 |
| Hero tagline | Arial | 15/1.3 | 700 | 0 |
| Nav link | Arial | 13/1.0 | 700 | 0.5px |
| UI label | Arial | 11/1.1 | 700 | 0.5px |
| Body | Arial | 12/1.4 | 400 | 0 |
| Link | Arial | 12/1.4 | 700 | 0 |
| Micro | Arial | 10/1.3 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Nav bar | 28px tall, 8px padding | 0 | #21242e, links #e48600 | 13px bold |
| Sub-nav strip | 4px padding | 0 | #9fbee7 | 11px bold labels |
| Logo pill | 4px padding | full | white, red #e60012 mark | Racetrack shape |
| Primary (utility) button | 12px padding | 2px | #ecab37, #21242e label | Pressed #e48600 |
| Submit button | 16px padding | 2px | #f68d1f, white | Round arrow icon 22px, chip 18px |
| Secondary button | 12px padding | 0 | #21242e, white | 11px bold label |
| Text input / search | 20px tall, 4px padding | 2px | white, ink text | Select 24px tall; 12px text |
| Form panel | 16px | 6px | #dedede | Dotted 1px divider #60619c |
| Hero panel | 16px | 6px | lavender #acace7 or ice #c0d5e6 | 44px Arial Black head |
| News row | 8px | 4px | #dedede, #3d4f97 text | 12px bold links |
| Poll / system tile | 12px / 8px | 6px / 4px | periwinkle #8ba1d4 | 12px radio dot |
| Info box | 12px | 4px | white | Tabs in amber #ecab37, inactive #60619c |
| Left rail tab / footer | 4px / 16px | 0 | #21242e, #9fbee7 text | Footer 10px |

## Borrow and avoid
Borrow: reserve warm colour for navigation cues; build panels with highlight plus shadow edges for a tactile feel; use halftone texture on dark bars.
Avoid: Nintendo logo, Mario or other characters and the console imagery; do not recreate the page layout or copy.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #7a8aba;
  --color-sky: #9fbee7;
  --color-lavender: #acace7;
  --color-chrome: #3d4f97;
  --color-panel: #dedede;
  --color-ink: #21242e;
  --color-red: #e60012;
  --color-signal: #f68d1f;
  --color-amber: #ecab37;
  --radius-control: 2px;
  --radius-panel: 6px;
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 16px;
  --font-sans: Arial, sans-serif;
  --font-display: 'Arial Black', Arial, sans-serif;
}
```
