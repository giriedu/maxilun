# Runway design brief

> A cinematic black site in which AI-generated film imagery is the interface, and the type, buttons and borders are kept nearly invisible.

## Identity
Runway presents itself as a film studio for generative video. The page does not use icons or diagrams to explain features; it shows large moving pictures instead and lets them fill the space that other sites leave empty. One geometric sans is used at every level, set tight, with small uppercase labels acting as signposts.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Black | #000000 | Page background, strongest text |
| Deep black | #030303 | Layered dark sections |
| Dark surface | #1a1a1a | Cards on dark |
| White | #ffffff | Text on dark, light sections |
| Cool cloud | #e9ecf2 | Light section backdrop |
| Dark border | #27272a | Only dark-mode border |
| Charcoal | #404040 | Body text on light |
| Cool slate | #767d88 | Secondary body text |
| Mid slate | #7d848e | Metadata |
| Muted grey | #a7a7a7 | Timestamps |
| Cool silver | #c9ccd1 | Light dividers |
| Footer grey | #999999 | Footer links |

## Type
- abcNormal for every role; Inter or DM Sans suit as substitutes.
- Hero 48/400/1.0 with -1.2px; section 40; sub-heading 36 (-0.9px); card 24; feature 20.
- Body and nav 16 at 400 to 600, line-height 1.3 to 1.5, tracking about -0.16px.
- Labels 14 at 500 to 600 uppercase with +0.35px; small 13; tags 11 at weight 450.
- Line-height stays near 1.0 for headings.

## Shape and space
- Radii: 4px buttons, 6px links, 8px cards and screenshots, 16px alert panels.
- Base 8px; scale up to 64 and 78px; section gaps 48 to 78px, component gaps 16 to 24px.
- Container up to 1600px; hero edge-to-edge; asymmetric image grids.
- No shadows; a single 1px #27272a border used only on alert boxes.

## Components
- Cinematic hero: viewport-filling image or video with a white 48px headline.
- Navigation: transparent bar over the hero, 16px links.
- Buttons: restrained, 14/600 text, minimal fill, 4px radius.
- Research article cards: photo-led, one large tile with smaller ones in a mixed grid.
- Trust bar: monochrome logo row with wide spacing.
- Mission statement: white text on black as the closing beat.

## Motion and density
- The footage supplies the motion; UI transition details are not specified.
- Low UI density with large scene-like vertical gaps.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Display / hero | abcNormal | 48px / 1.0 | 400 | -1.2px |
| Section heading | abcNormal | 40px / 1.0 to 1.1 | 400 | -1px to 0 |
| Sub-heading | abcNormal | 36px / 1.0 | 400 | -0.9px |
| Card title | abcNormal | 24px / 1.0 | 400 | 0 |
| Feature title | abcNormal | 20px / 1.0 | 400 | 0 |
| Body / nav / button | abcNormal | 16px / 1.3 to 1.5 | 400 to 600 | -0.16px to 0 |
| Label / caption | abcNormal | 14px / 1.25 to 1.43 | 500 to 600 | 0.35px, uppercase |
| Small | abcNormal | 13px / 1.3 | 400 | -0.16px to -0.26px |
| Micro tag | abcNormal | 11px / 1.3 | 450 | 0, uppercase |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Button / button-like link | not specified | 4px | Transparent or dark, minimal border; 14px 600 text | Hover raises text opacity |
| Nav | not specified | 0 | Transparent over hero; 16px 400 to 600 links | Hover shifts toward white |
| Card | not specified | 4px to 8px | Transparent or #1a1a1a, 1px #27272a | No shadow; image is the card |
| Alert-style container | not specified | 16px | #1a1a1a, 1px #27272a | Featured callouts |
| Product screenshot | not specified | 8px | Image only | |
| Cinematic hero | full viewport | 0 | Video or image, dark overlay, white 48px head | |
| Research article tile | not specified | 8px | Photo thumbnail plus title | Mixed-size grid |
| Trust bar | generous spacing | 0 | Monochrome logos | Horizontal row |
| Mission close | 48 to 78px vertical | 0 | Black, white text | Final band |
| Footer | full width | 0 | Dark, #999999 links | |

## Borrow and avoid
Borrow: let real product output replace decoration; keep chrome colourless so imagery supplies colour; use uppercase tracked labels as the only signposting.
Avoid: the Runway wordmark and abcNormal font; any of the generated imagery and mission wording.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-canvas: #000000;
  --color-surface: #1a1a1a;
  --color-border: #27272a;
  --color-ink: #ffffff;
  --color-slate: #767d88;
  --color-slate-soft: #7d848e;
  --color-muted: #a7a7a7;
  --color-cloud: #e9ecf2;
  --color-footer: #999999;
  --radius-small: 4px;
  --radius-card: 8px;
  --radius-alert: 16px;
  --space-unit: 8px;
  --space-section: 78px;
  --font-sans: abcNormal, Inter, "DM Sans", sans-serif;
  --width-max: 1600px;
}
```
