# Zed design brief

> A fast, ornament-free editor UI in steel-gray darks, split by one-pixel rules, with collaborator presence built into the tab strip.

## Identity
The interface is meant to feel instantaneous, so every decoration that does not speed up reading is removed. Panels are divided by hairlines rather than shadows, text is compact, and multiplayer cues appear as small chips.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #1e2025 | Editor background |
| Panel | #181a1f | Sidebars, status areas |
| Elevated | #252830 | Palettes, popovers |
| Split | #2e323b | 1px panel dividers |
| Blue | #3b82f6 | Selection, primary accent |
| Amber | #f59e0b | Secondary highlight |
| Ink | #e5e9f0 | Primary text |
| Muted ink | #8892b0 | Secondary text |

## Type
- Code: Zed Mono (JetBrains Mono fallback) 13.5px / 400 / 1.5.
- UI labels: Zed Sans (Inter fallback) 12.5px / 500 / 1.3.
- Status bar telemetry: 12px monospace.

## Shape and space
- Sharp 1px solid splits between panes; no blur and no large drop shadows.
- Radii and spacing scale: not specified.

## Components
- Command palette that responds without lag.
- Tab strip with collaborator avatars and active-file indicators in distinct cursor colors.
- Compact monospace status bar.
- Pane layout defined purely by dividers.

## Motion and density
- High density and small type.
- Targets very high frame rate responsiveness; specific animations not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Code | Zed Mono (JetBrains Mono fallback) | 13.5/1.5 | 400 | 0 |
| UI label | Zed Sans (Inter fallback) | 12.5/1.3 | 500 | 0 |
| Status telemetry | monospace | 12 | not specified | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Editor pane | not specified | not specified | #1e2025 | Code at 13.5px |
| Side panel | not specified | not specified | #181a1f | Sidebars and status areas |
| Pane divider | 1px | 0 | #2e323b | No shadows |
| Command palette | not specified | not specified | #252830 | Elevated, instant response |
| Tab strip | not specified | not specified | #181a1f, 12.5px labels | Collaborator avatars, active-file markers |
| Selection | not specified | none | #3b82f6 | Primary accent |
| Highlight | not specified | none | #f59e0b | Secondary accent |
| Status bar | not specified | none | #181a1f, 12px mono, #8892b0 text | Compact |
| Primary text | 12.5px | none | #e5e9f0 | Secondary #8892b0 |

## Borrow and avoid
Borrow: replace shadows with hairline splits; keep chrome type small and uniform; show collaborators inline where the work happens.
Avoid: the Zed name, wordmark and custom fonts; copying its exact pane layout.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #1e2025;
  --color-panel: #181a1f;
  --color-elevated: #252830;
  --color-split: #2e323b;
  --color-accent: #3b82f6;
  --color-highlight: #f59e0b;
  --color-ink: #e5e9f0;
  --color-ink-muted: #8892b0;
  --font-code: "Zed Mono", "JetBrains Mono", monospace;
  --font-ui: "Zed Sans", Inter, system-ui, sans-serif;
}
```
