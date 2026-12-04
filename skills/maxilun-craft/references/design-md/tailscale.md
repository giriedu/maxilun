# Tailscale design brief

> A warm paper-toned admin console that makes networking approachable: white device rows, monospace IP pills and small status dots.

## Identity
Rather than the dark, neon look common to network and security tools, this interface uses stone-colored paper, black-brown ink and straightforward tables. The admin console opens directly on a searchable machine list with no decorative widgets.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #f9f7f4 | Page background |
| Card | #ffffff | Machine rows, panels |
| Subtle surface | #f1efe9 | Pills, quiet areas |
| Ink | #191816 | Headings |
| Secondary ink | #52504c | Body text |
| Muted ink | #78756f | Metadata |
| Border | #e2dfd7 | 1px warm outlines |
| Blue | #2563eb | Primary actions, links |
| Connected | #16a34a | Online dot |
| Offline | #a8a29e | Offline dot |

## Type
- Display: Inter 44px / 600 / 1.12, tracking -1.1px.
- Body: Inter 15px / 400 / 1.55.
- IPs and hostnames: system monospace 13px / 500 / 1.4.

## Shape and space
- Flat, border-first surfaces; 1px warm gray outlines on white rows.
- Radii for pills and cards beyond the 8px status dot: not specified.

## Components
- Device table with 8px green or gray connectivity dots, OS tags and expiry badges.
- IP and MagicDNS pills in monospace; clicking copies and shows a brief "Copied!" within 150ms.
- Search field above the list.

## Motion and density
- Tight, table-led density; no breadcrumbs or dashboard decoration.
- Only the 150ms copy confirmation is specified.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | Inter | 44/1.12 | 600 | -1.1px |
| Body | Inter | 15/1.55 | 400 | 0 |
| IP and hostname | system monospace (ui-monospace) | 13/1.4 | 500 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Machine row | not specified | not specified | #ffffff, 1px #e2dfd7 | Table-led list |
| Status dot | 8px circle | 9999px | #16a34a online, #a8a29e offline | Left of hostname |
| IP / MagicDNS pill | not specified | not specified | #f1efe9, mono 13px | Click copies; "Copied!" within 150ms |
| OS tag | not specified | not specified | #f1efe9, #52504c | Inline label |
| Expiry badge | not specified | not specified | #f1efe9 | Metadata |
| Search field | not specified | not specified | white, 1px #e2dfd7 | Above list |
| Primary action | not specified | not specified | #2563eb fill | Links also blue |
| Page | none | none | #f9f7f4 | Warm canvas |
| Body text | 15px | none | #52504c | Metadata #78756f |

## Borrow and avoid
Borrow: use warm neutrals to soften technical products; make copyable values one-click pills; open on the working list, not a summary dashboard.
Avoid: the Tailscale name and logo; its specific table columns and copy.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #f9f7f4;
  --color-card: #ffffff;
  --color-subtle: #f1efe9;
  --color-ink: #191816;
  --color-ink-secondary: #52504c;
  --color-ink-muted: #78756f;
  --color-border: #e2dfd7;
  --color-action: #2563eb;
  --color-online: #16a34a;
  --color-offline: #a8a29e;
  --space-dot: 8px;
  --font-sans: Inter, system-ui, sans-serif;
  --font-mono: ui-monospace, monospace;
}
```
