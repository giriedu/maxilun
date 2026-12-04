# Polar design brief

> A midnight-blue developer billing console with dark panels, one electric blue action, and monospace blocks for license keys.

## Identity
Made for maintainers who sell software and subscriptions. The surfaces are deep indigo-black and quiet, so tier cards, entitlement lists, payout ledgers and key-verification snippets read like part of a developer tool.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #0b0c10 | Page background |
| Card | #12141c | Tier and entitlement panels |
| Elevated | #181b26 | Raised or hovered surfaces |
| Border | #232736 | 1px panel outlines |
| Blue | #0062ff | Primary action, links |
| Ink | #f8fafc | Headings, body |
| Muted ink | #8e96aa | Secondary text |

## Type
- Display: Inter 48px / 600 / 1.1, tracking -1.4px.
- Code and keys: JetBrains Mono 13px / 400 / 1.5.
- Other body sizes: not specified; revenue and MRR counters use tabular figures.

## Shape and space
- Panels use a 16px radius with a 1px border; no heavy shadows.
- Spacing scale and container: not specified.

## Components
- Subscription tier cards in rounded dark panels.
- Entitlement rows such as repository access grants.
- License-key block in monospace with verification output.
- Payout ledger and revenue counters with tabular numbers.

## Motion and density
- Moderate density, ledger-style rows.
- Motion not specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | Inter | 48/1.1 | 600 | -1.4px |
| Code and keys | JetBrains Mono | 13/1.5 | 400 | 0 |
| Money figures | Inter (tabular figures) | size not specified | not specified | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Tier card | not specified | 16px | #12141c, 1px #232736 | Dark panel |
| Entitlement row | not specified | none | #12141c, #232736 rule | Repository access grant |
| License-key block | not specified | 16px | #12141c, mono 13px | Verification output below |
| Payout ledger | not specified | 16px | #12141c, 1px #232736 | Tabular figures |
| Revenue counter | not specified | none | transparent, #f8fafc | Tabular figures |
| Primary action | not specified | not specified | #0062ff fill | Also link color |
| Raised or hovered surface | not specified | 16px | #181b26 | Hover tone |
| Body copy | not specified | none | #f8fafc text | Secondary #8e96aa |

## Borrow and avoid
Borrow: tinted near-black surfaces separated by borders; monospace for anything copyable; tabular numerals on money.
Avoid: the Polar name and logo; its exact tier-card layout.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #0b0c10;
  --color-card: #12141c;
  --color-elevated: #181b26;
  --color-border: #232736;
  --color-action: #0062ff;
  --color-ink: #f8fafc;
  --color-ink-muted: #8e96aa;
  --radius-panel: 16px;
  --font-display: Inter, system-ui, sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
}
```
