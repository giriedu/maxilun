# Arc design brief

> A warm, tintable browser shell that inset-frames the page in a rounded border, driven by a command bar and a collapsible vertical sidebar.

## Identity
Aimed at people who live in the browser all day and want it to feel personal and tactile. The idea is a physical frame: the web page sits like a card inside a colored tray, and the controls live in that tray. Tone is playful but calm, with a serif display face against quiet system UI text.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Frame canvas | #edeae2 | Outer shell around the viewport; user-tinted in practice |
| Viewport | #ffffff | The inset content area |
| Glass pill | rgba(255,255,255,0.65) | Space tiles and floating overlays |
| Ink | #1c1b18 | Primary text |
| Muted ink | #6b6860 | Secondary labels |
| Cobalt accent | #2b4eff | Focus, selection, key actions |
| Frame border | rgba(28,27,24,0.08) | Faint outline between frame and viewport |

## Type
- Display: Newsreader (Georgia fallback), 48px, weight 400, line-height 1.1, tracking -1px.
- UI: system sans stack, 13.5px, weight 500, line-height 1.35, tracking -0.1px.
A serif for large statements and a compact system sans for chrome; tracking is tightened slightly at both ends.

## Shape and space
- Viewport inset about 8 to 10px inside the frame, with 10 to 12px rounded corners.
- A subtle ambient shadow separates page from shell; no heavy elevation elsewhere.
- Other spacing values are not specified.

## Components
- Inset viewport: rounded, white, floating inside the tinted shell.
- Command overlay: one centered floating bar (invoked by Cmd+T or Cmd+L) replaces the URL bar and toolbar rows.
- Vertical sidebar: collapsible, holds pinned items and spaces.
- Space tiles: translucent glass pills, pinned in the sidebar.

## Motion and density
- Micro-interactions are described as playful and physical; specific timings are not specified.
- Density is low in the chrome: few controls, collapsed by default.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display statement | Newsreader, Georgia fallback | 48px / 1.1 | 400 | -1px |
| Chrome and UI text | system-ui sans stack | 13.5px / 1.35 | 500 | -0.1px |

The source defines only these two roles; derive headings by scaling the serif and keep chrome labels at the UI size.

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Frame shell | 8-10px inset around viewport | n/a | tinted canvas, user-chosen hue | Whole window tray |
| Inset viewport | fills the inset | 10-12px | white, soft ambient shadow, 8% ink hairline | Page floats like a card |
| Command overlay | centered floating bar | rounded, about 12px | glass pill fill, ambient shadow | Opens via Cmd+T or Cmd+L, replaces URL bar |
| Vertical sidebar | collapsible column | none | transparent over frame | Pinned items and spaces |
| Space tile | pill | pill | 65% white glass | Pinned in sidebar |
| UI label | n/a | n/a | ink or muted ink, 13.5px/500 | Cobalt for focus and selection |

## Borrow and avoid
Borrow: frame content inside a tinted shell so chrome and content read as separate layers; collapse many toolbars into one command surface; pair a single expressive serif with a neutral UI face.
Avoid: the product name, logo and space iconography; the exact sidebar and tile arrangement.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-frame: #edeae2;
  --color-viewport: #ffffff;
  --color-glass: rgba(255, 255, 255, 0.65);
  --color-ink: #1c1b18;
  --color-ink-muted: #6b6860;
  --color-accent: #2b4eff;
  --color-frame-line: rgba(28, 27, 24, 0.08);
  --radius-viewport: 12px;
  --space-inset: 8px;
  --font-display: "Newsreader", Georgia, serif;
  --font-ui: system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
  --size-display: 48px;
  --size-ui: 13.5px;
}
```
