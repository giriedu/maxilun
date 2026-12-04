# GitHub design brief

> A crisp, dense developer workspace: 14px text, 1px borders, 6px corners, and a fixed vocabulary of state colors for open, merged, closed and draft.

## Identity
Made for people reading diffs, logs and issue lists all day. Information density wins over decoration, with light and dark themes that share one structure. Green marks the primary action; blue marks links and focus.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #ffffff | Light page |
| Subtle surface | #f6f8fa | Table headers, side panels |
| Inset | #eff2f5 | Recessed fields |
| Dark canvas / panel / raised | #0d1117 / #161b22 / #21262d | Dark theme layers |
| Border | #d0d7de (muted #d8dee4) | Light 1px edges |
| Dark border | #30363d | Dark edges |
| Ink / muted | #1f2328 / #656d76 | Light text |
| Dark ink / muted | #e6edf3 / #7d8590 | Dark text |
| Action green | #1f883d (hover #1a7f37) | Primary buttons |
| Link blue | #0969da (dark #2f81f7) | Links, focus |
| Open / merged / closed / draft | #1a7f37 / #8250df / #cf222e / #6e7781 | Lifecycle badges |
| Pending | #9a6700 | Warning amber |

## Type
- System sans stack (San Francisco, Segoe UI, Noto Sans).
- Display 48px/700/1.15/-0.96px; heading 24px/600/1.25; 20px/600/1.3.
- Workhorse body: 14px/400/1.5.
- Code: system monospace 12px/1.45.
Body deliberately sits at 14px rather than 16 to raise density.

## Shape and space
- Radius 6 for controls and boxes, 8 and 12 for larger containers, pill for labels.
- Spacing steps 4, 8, 16, 24, 32.
- Structure is 1px borders with faint inset shadows, not elevation.

## Components
- Boxed list: a tinted header bar with counts and filters, attached to rows divided by 1px top borders.
- Inline code chip: 12px monospace on a translucent grey, 2x6 padding, 6px radius, for hashes, branches and paths.
- State badge: color plus icon pair per lifecycle state.
- Context switcher: one compact repository and branch dropdown, reachable by keyboard command.
- Buttons and inputs: 6px radius with 1px border.

## Motion and density
- Not specified.
- High density: 14px type, tight rows, minimal whitespace.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | system sans (SF, Segoe UI, Noto Sans) | 48px / 1.15 | 700 | -0.96px |
| Heading L | system sans | 24px / 1.25 | 600 | -0.24px |
| Heading M | system sans | 20px / 1.3 | 600 | 0 |
| Body | system sans | 14px / 1.5 | 400 | 0 |
| Code | ui-monospace, SF Mono, Menlo, Consolas | 12px / 1.45 | 400 | 0 |

## Component specs
The source lists radii and spacing but few component heights; unlisted sizes follow your 4/8/16 scale.
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | unspecified | 6px | #1f883d fill, white label | Hover #1a7f37 |
| Default button | unspecified | 6px | subtle surface, 1px #d0d7de | 14px label |
| Text input | unspecified | 6px | white or inset #eff2f5, 1px border | Focus ring in link blue #0969da |
| Boxed list | rows divided by 1px top borders | 6px | 1px border, faint inset shadow | Header bar tinted #f6f8fa with counts and filters |
| Inline code chip | 2px 6px | 6px | translucent grey | 12px mono for hashes, branches, paths |
| State badge | unspecified | pill | color plus icon | Open #1a7f37, merged #8250df, closed #cf222e, draft #6e7781 |
| Context switcher | compact | 6px | bordered dropdown | Repository and branch; keyboard reachable |
| Table header | 8px spacing | none | #f6f8fa | Counts and sort controls |
| Dark theme panel | n/a | 6-12px | #161b22 on #0d1117, border #30363d | Raised #21262d |

## Borrow and avoid
Borrow: pair every status color with an icon; attach table headers to their rows; use 14px body for tool-like products.
Avoid: the Octocat and GitHub name; exact Primer tokens and iconography.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #ffffff;
  --color-subtle: #f6f8fa;
  --color-inset: #eff2f5;
  --color-canvas-dark: #0d1117;
  --color-panel-dark: #161b22;
  --color-line: #d0d7de;
  --color-line-dark: #30363d;
  --color-ink: #1f2328;
  --color-ink-muted: #656d76;
  --color-action: #1f883d;
  --color-link: #0969da;
  --color-merged: #8250df;
  --color-closed: #cf222e;
  --radius-control: 6px;
  --radius-container: 12px;
  --space-1: 4px;
  --space-2: 8px;
  --font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}
```
