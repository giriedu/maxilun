# Datadog design brief

> A dense monitoring workspace: flat bordered panels, tiny headers, severity-coded edges and synchronized charts to fit a dozen graphs on one screen.

## Identity
For operators scanning large volumes of telemetry under pressure. The interface removes shadows and spare whitespace so more signals fit in view, and uses color mostly for meaning: severity, series, status. A purple brand tone anchors the chrome; a dark variant exists for night use.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand purple | #632ca6 | Primary actions, brand marks |
| Light purple | #7c3aed | Hover and secondary emphasis |
| Canvas | #f9fafb | Page background |
| Panel | #ffffff | Widget surfaces |
| Dark canvas / panel | #0f1117 / #171a24 | Dark theme layers |
| Panel border | #e2e8f0 | Light theme 1px edges |
| Dark border | #262b38 | Dark theme edges |
| Ink / muted | #111827 / #64748b | Text |
| Critical / warning / ok | #ef4444 / #f59e0b / #10b981 | Status bars and alerts |
| No data | #94a3b8 | Missing series |
| Series | #3b82f6, #8b5cf6, #06b6d4, #f97316 | Chart lines |

## Type
- Panel title: system sans 600, 13px, 1.2, +0.1px tracking.
- Hero metric: system monospace 700, 28px, 1.1, -0.6px.
- Log row: system monospace 400, 12px, 1.4.
Numbers and logs are monospace; titles stay small and compact.

## Shape and space
- Panel padding about 8px; borders 1px, flat, no drop shadow.
- Log tables use 4px cell padding.
- Radius and grid widths are not specified.

## Components
- Widget panel: 13px header, 8px interior, flat border.
- Severity bar: 3px solid strip on the left edge of a log row or alert, not a filled row.
- Global time picker: top-bar range selector (past 15 minutes, past hour, UTC).
- Crosshair: hovering one chart draws a vertical line across all sibling charts.
- Log table, flamegraph: compact, monospace, 12px.

## Motion and density
- Linked crosshair behavior is the main interaction.
- Highest density of the set: 12 to 16 live charts at 1080p.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero metric | system monospace (ui-monospace, Menlo) | 28px / 1.1 | 700 | -0.6px |
| Panel title | system-ui sans | 13px / 1.2 | 600 | +0.1px |
| Log row | system monospace | 12px / 1.4 | 400 | 0 |

## Component specs
Only a few measures exist in the source; unlisted sizes are left to your scale.
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Widget panel | 8px interior | unspecified | #ffffff, 1px #e2e8f0, no shadow | Dark: #171a24 with #262b38 border |
| Panel header | 13px/600 title | n/a | none | Compact, one line |
| Log table | 4px cell padding | none | flat rows, 12px mono | Left severity bar |
| Severity bar | 3px wide | none | #ef4444 / #f59e0b / #10b981 | Strip on the row edge, row not filled |
| Global time picker | top bar | unspecified | panel fill | Ranges like past 15 minutes, past hour, UTC |
| Linked crosshair | n/a | n/a | vertical line | Hover on one chart mirrors on siblings |
| Chart series | n/a | n/a | #3b82f6, #8b5cf6, #06b6d4, #f97316 | No-data gray #94a3b8 |
| Page canvas | n/a | n/a | #f9fafb light, #0f1117 dark | Panels sit on top |

## Borrow and avoid
Borrow: edge-bar status instead of tinted rows; synchronized hover across related charts; a reserved semantic color set separate from brand color.
Avoid: the dog logo and product names; reusing the exact purple and panel layout.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-brand: #632ca6;
  --color-brand-hover: #7c3aed;
  --color-canvas: #f9fafb;
  --color-panel: #ffffff;
  --color-canvas-dark: #0f1117;
  --color-panel-dark: #171a24;
  --color-line: #e2e8f0;
  --color-line-dark: #262b38;
  --color-ink: #111827;
  --color-ink-muted: #64748b;
  --color-critical: #ef4444;
  --color-warning: #f59e0b;
  --color-ok: #10b981;
  --color-no-data: #94a3b8;
  --space-panel: 8px;
  --space-cell: 4px;
  --font-ui: system-ui, -apple-system, sans-serif;
  --font-data: ui-monospace, SFMono-Regular, Menlo, monospace;
}
```
