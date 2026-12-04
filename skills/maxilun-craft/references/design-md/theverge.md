# The Verge design brief

> A dark tech-news front page: near-black canvas, acid-mint and ultraviolet colour blocks, huge condensed headlines and rounded story tiles in a timeline.

## Identity
Tech media with an arcade attitude. The page is always dark; colour arrives as fully saturated tiles (mint, purple, yellow, pink, orange, blue) that interrupt the black like hazard tape. Giant condensed display type shouts, while thin capitalised labels and monospaced timestamps whisper.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Jelly mint | #3cffd0 | CTA fill, active underline, hero tiles |
| Ultraviolet | #5200ff | Secondary tiles, outlined buttons, error border |
| Canvas | #131313 | Page background |
| Slate | #2d2d2d | Secondary cards and buttons |
| Image frame | #313131 | 1px border around photos |
| White | #ffffff | Headlines, tile fills, hairlines |
| Secondary text | #949494 | Bylines, timestamps |
| Soft text | #e9e9e9 | Button text on slate |
| Mint border | #309875 | Dark mint outlines |
| Link hover blue | #3860be | Hover colour for every link |
| Focus cyan | #1eaedb | Keyboard focus only |
| Purple rule | #3d00bf | Timeline rail |
| Pressed grey | #8c8c8c | Active button |

## Type
Manuka for giant display, PolySans for UI and headlines, PolySans Mono for uppercase labels, FK Roman Standard serif occasionally.
- Wordmark/display 107px, 90px, 60px / 900 / 0.8
- Headlines 34px / 700, 24px / 700, 20px / 700 at line-height 1.0
- Reading body 16px / 500 / 1.6; compact 13px
- Thin capitalised eyebrow 19px / 300 with 1.9px tracking
- Mono button label 12px / 600 with 1.5px tracking; timestamps 11px
- Uppercase labels always carry 1-2px positive tracking.

## Shape and space
- Radii: 2px for inputs, 20 and 24px for tiles, 24 pill buttons, 30-40 outlined pills.
- Depth is flat: 1px hairlines in white, mint or purple replace shadows.
- Tile padding about 24-32px; 12-16px gaps in the feed.

## Components
- Mint pill button, black label, 10px 24px padding, 24px radius.
- Slate pill secondary; mint outline pill that fills on hover.
- Story tile: dark with white hairline, or solid colour fill, 20-24px radius.
- Timeline feed: vertical rail, mono timestamp left, pill-cornered tile right.
- Tag pill: 20px radius, mono 11px uppercase.
- Photos at 16:9, hairline framed, no hover zoom.

## Motion and density
- Colour-only hover transitions of 150-180ms; no lifts or zooms.
- High density feed with deliberate colour-block rhythm.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Wordmark / display | Manuka | 107px / 0.8 | 900 | +1.07px |
| Section display | Manuka | 90px or 60px / 0.8 | 900 | 0 |
| Large headline | PolySans | 34px / 1.0 | 700 | 0 |
| Tile headline | PolySans | 24px or 20px / 1.0 | 700 | 0 |
| Thin eyebrow | PolySans | 19px / 1.2 | 300 | +1.9px, capitalised |
| Kicker | PolySans | 18px or 12px / 1.1-1.3 | 400 | +1.8px, uppercase |
| Reading body | PolySans | 16px / 1.6 | 500 | 0 |
| Compact body | PolySans | 13px / 1.6 | 400 | 0 |
| Mono button label | PolySans Mono | 12px / 2.0 | 600 | +1.5px, uppercase |
| Timestamp | PolySans Mono | 11px / 1.2 | 500-600 | +1.1px, uppercase |
| Serif excerpt | FK Roman Standard | 16px / 1.3 | 400 | -0.16px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Mint button | 10px 24px (about 44px tall) | 24px | #3cffd0, black label | Hover: 20% white fill plus 1px #c2c2c2 ring; pressed #8c8c8c; focus cyan; ~180ms |
| Slate button | 10px 24px | 24px | #2d2d2d, #e9e9e9 label | Same hover as mint |
| Outline mint button | 10px 20px | 40px | transparent, 1px #3cffd0, mono mint label | Fills mint on hover, 150ms |
| Outline violet button | not measured | 30px | transparent, 1px #5200ff | Promotional |
| Tag pill | 4px 10px | 20px | accent fill, mono 11px/600 uppercase | Non-interactive |
| Story tile | 24-32px padding | 20px (24px for features) | #131313 with 1px white border, or solid colour fill | Hover changes headline to #3860be only |
| Feature card | 32px+ padding | 24px | #131313 with hairline or full colour | Nested image radius 3-4px |
| Timeline item | 12-16px gap | 20px | 1px #3d00bf or white rail on the left | Mono timestamp sits on the rail |
| Input | 15px text | 2px | #131313, 1px white or #949494 border | Focus border mint; error border violet |
| Photo frame | 16:9 | matches the tile | 1px #313131 or white | No hover zoom |
| Top nav | thin bar | none | #131313 | Mono 12-14px uppercase links, mint active underline 1px inset |
| Layer ring | n/a | n/a | 0 0 0 1px rgba(0,0,0,0.33) | Only shadow-like effect |

## Borrow and avoid
Borrow:
- Contrast a shout (huge condensed type) with a whisper (thin spaced caps).
- Use saturated colour blocks sparingly to break a dark feed.
- Use hairlines in place of shadows on dark.

Avoid:
- The Verge wordmark, Manuka/PolySans licensed fonts and mint-violet pair as identity.
- Copying their StoryStream layout and editorial imagery.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-canvas: #131313;
  --color-slate: #2d2d2d;
  --color-frame: #313131;
  --color-ink: #ffffff;
  --color-ink-soft: #e9e9e9;
  --color-ink-muted: #949494;
  --color-hazard-mint: #3cffd0;
  --color-hazard-violet: #5200ff;
  --color-link-hover: #3860be;
  --color-focus: #1eaedb;
  --radius-input: 2px;
  --radius-tag: 20px;
  --radius-tile: 24px;
  --radius-outline-pill: 40px;
  --space-feed-gap: 16px;
  --space-tile: 32px;
  --font-display: "Manuka", Impact, Helvetica, sans-serif;
  --font-ui: "PolySans", Helvetica, Arial, sans-serif;
  --font-mono: "PolySans Mono", "Courier New", monospace;
}
```
