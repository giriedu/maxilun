# 1win design brief

> A near-black casino and sportsbook shell where two flat action colors, green and blue, frame loud game artwork in dense, scrolling tile rails.

## Identity
Built for people who want many choices on screen at once, the interface behaves like a native app rather than a marketing page. The chrome stays monochrome and dark so that thousands of colorful game thumbnails and bonus banners supply all the saturation. Heavy Inter weights give even body text a punchy, confident feel.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Action green | #00b24b | Registration button, confirm and place-bet actions, active rail marker |
| Signal blue | #0075ff | Log In, links, "Show more" pill, count badges, selected odds |
| Canvas | #141415 | Page background, header, side rail, footer |
| Surface | #2e3035 | Tiles, cards, inputs, utility buttons, betslip |
| Hairline | #2d2f33 | 1px card edges and dividers |
| Ink | #f0f2f5 | Headings, wordmark, primary text |
| Muted | #9aa1b1 | Inactive icons, secondary labels, footer copy |
| Faint | #53575f | Placeholders, disabled text |
| On-accent | #ffffff | Label color on green and blue fills |
| Black | #000000 | Text on the brightest light promo surfaces |

## Type
Inter only, and only at 600 and 800; there is no regular weight.
- 33px / 800 / 1.1: banner headlines and bonus figures
- 20px / 800 / 1.2: section and card titles
- 16px / 600 / 1.3: game titles, outlined pills
- 14px / 600 / 1.4: body and button labels
- 13px and 12px / 600: odds, metadata, badges
Letter-spacing stays at zero; hierarchy comes from size and the jump between 600 and 800.

## Shape and space
- Radius: 4, 6, 8 (inputs, odds chips), 10 (buttons), 12 (utility buttons), 16 (tiles, banners, panels), pill for badges.
- Spacing steps 2, 4, 8, 12, 16, 20, 24, 32; the usual button padding is 8px by 12px, cards use 16 to 24px inside.
- Depth is tonal: canvas, then surface plus hairline; floating layers add a soft black shadow near 40% opacity.
- Layout is a fixed left icon rail plus a fluid column of horizontal carousels; sportsbook adds a docked right betslip.

## Components
- Primary button: green fill, white 14px label, 10px radius, 8x12 padding. Secondary is the same shape in blue.
- Tertiary and ghost buttons: surface-grey fill with ink text, 10 to 12px radius.
- Game tile: image edge to edge inside a 16px radius, no inner padding; surface color doubles as lazy-load placeholder.
- Hero banner and promo card: 16px radius, gradient or photo artwork behind an ink headline, 16 to 24px padding.
- Odds chip: surface fill, 13px label, 8px radius; the selected state turns blue.
- Pills: solid blue count badge (12px text, 4px side padding) and hairline-outlined filter pill.
- Side rail: canvas fill, muted glyphs, active item marked in green.

## Motion and density
- Rails scroll horizontally at every width and simply show fewer tiles on small screens.
- Tiles pack tightly; the dark canvas gap and a faint border do the separating.
- Motion timing is not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Banner display | Inter | 33px / 1.1 | 800 | 0, sentence case |
| Section heading | Inter | 20px / 1.2 | 800 | 0 |
| Card or game title | Inter | 16px / 1.3 | 600 | 0 |
| Body and button | Inter | 14px / 1.4 | 600 | 0 |
| Odds and UI label | Inter | 13px / 1.3 | 600 | 0 |
| Caption and badge | Inter | 12px / 1.3 | 600 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 8px 12px | 10px | green fill, white 14px/600 label | Registration and confirm actions |
| Secondary button | 8px 12px | 10px | blue fill, white label | Log In and links |
| Tertiary button | 8px 12px | 12px | surface fill, ink label | Utility actions |
| Ghost button | 0 8px | 10px | surface fill, ink label | Compact icon plus label |
| Count badge | 0 4px | pill | blue fill, white 12px | Numeric counters |
| Outline pill | 0 8px | pill | hairline border, 16px ink label | Filters |
| Top nav | 8px 16px | none | canvas fill | Wordmark left, auth buttons right |
| Side rail | 8px | none | canvas fill, muted glyphs | Active item marked green |
| Game tile | no padding | 16px | surface placeholder, media edge to edge | Horizontal rail item |
| Hero banner | 24px | 16px | surface or artwork, ink headline | One per rail |
| Promo or feature card | 16px | 16px | surface, hairline | Elevated variant adds black shadow |
| Odds chip | 8px 12px | 8px | surface fill, 13px ink | Selected turns blue |
| Betslip panel | 16px | 16px | surface fill | Docked right in sportsbook |

## Borrow and avoid
Borrow: keep the structural palette to one neutral ladder plus two signal colors, so content supplies the color; use a heavy weight floor for small text on busy dark backgrounds; make discovery a stack of horizontal rails with edge-to-edge media.
Avoid: gambling-specific imagery, the wordmark, bonus artwork and game thumbnails; the exact rail-plus-betslip layout and the green-and-blue pairing as a recognizable identity.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-action: #00b24b;
  --color-signal: #0075ff;
  --color-on-fill: #ffffff;
  --color-canvas: #141415;
  --color-surface: #2e3035;
  --color-line: #2d2f33;
  --color-ink: #f0f2f5;
  --color-muted: #9aa1b1;
  --color-faint: #53575f;
  --radius-chip: 8px;
  --radius-button: 10px;
  --radius-tile: 16px;
  --space-1: 4px;
  --space-2: 8px;
  --space-3: 12px;
  --space-4: 16px;
  --space-6: 24px;
  --font-sans: "Inter", system-ui, sans-serif;
}
```
