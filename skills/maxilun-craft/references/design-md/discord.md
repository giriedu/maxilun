# Discord design brief

> A four-layer dark slate chat shell where panels are separated by brightness steps, with one blurple accent and traffic-light presence dots.

## Identity
A real-time community app for people who stay in it for hours, so the chrome is dark, quiet and borderless. Depth is encoded in luminance: each panel is a shade lighter than the one beside it. The only saturated colours are the blurple action tone and the small status indicators.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Blurple primary | #5865f2 | Main buttons, selected states |
| Blurple hover | #4752c4 | Hover on primary |
| Server rail | #1e1f22 | Narrowest, darkest column |
| Channel sidebar | #2b2d31 | Channel list |
| Chat canvas | #313338 | Message stream |
| Message hover | #2e3035 | Row highlight |
| Input surface | #383a40 | Composer and fields |
| Ink | #f2f3f5 | Primary text |
| Muted ink | #949ba4 | Secondary text |
| Channel ink | #80848e | Inactive channel names |
| Online | #23a55a | Presence dot |
| Idle | #f0b232 | Presence dot |
| Do not disturb | #f23f43 | Presence dot, mentions |

## Type
- gg sans, falling back to Noto Sans and system-ui.
- Channel headers 16/600/1.25; message body 16/400/1.375.
- Other sizes: not specified.
- Sentence case throughout; hierarchy by weight and by dimming colour.

## Shape and space
- Layout columns: 72px server rail, 240px channel list, flexible chat.
- Panels separated by luminance, not 1px lines.
- Server icons are 24px-radius circles that become 16px-radius rounded squares when active.
- Other radii and spacing scale: not specified.

## Components
- Server icon: circle that morphs to a squircle on hover or selection.
- Selection pill: white bar on the left edge growing 8px, 20px, then 40px by hover, unread and selected state.
- Channel list: muted names that brighten on hover.
- Message row: gains a faint highlight on hover.
- Composer: #383a40 field at the bottom of the chat column.
- Presence badge: small coloured dot in green, amber or red.
- Quick switcher: keyboard-driven jump between channels.

## Motion and density
- Shape morphing on server icons and the growing selection pill are the signature motions.
- Density is high and list-based; many panes visible at once.
- Durations and easing: not specified.

## Type scale
| Role | Family | Size/line-height | Weight | Tracking/case |
|---|---|---|---|---|
| Channel header | gg sans / Noto Sans / system-ui | 16px / 1.25 | 600 | 0, sentence case |
| Message body | gg sans / Noto Sans / system-ui | 16px / 1.375 | 400 | 0, sentence case |
| Secondary text | same family | not specified | 400 | colour #949ba4 instead of a smaller size |
| Inactive channel name | same family | not specified | not specified | colour #80848e, brightens on hover |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Server rail | 72px wide column | none | #1e1f22 | Darkest tier, no border |
| Channel sidebar | 240px wide column | none | #2b2d31 | Muted names, brighten on hover |
| Chat canvas | flexible width | none | #313338 | Message stream |
| Server icon | not specified | 24px circle shape | Image on rail | Active or hover: 16px rounded square |
| Selection pill | 8px / 20px / 40px tall | pill | White bar on left edge | 8 hover, 20 unread, 40 selected |
| Message row | not specified | none | Transparent; hover #2e3035 | Faint highlight only |
| Composer | not specified | not specified | #383a40 | Bottom of chat column |
| Primary button | not specified | not specified | #5865f2; hover #4752c4 | Selected states share the fill |
| Presence dot | small | circle | #23a55a, #f0b232, #f23f43 | Online, idle, do not disturb |
| Quick switcher | not specified | not specified | Keyboard-driven | Jumps between channels |

## Borrow and avoid
Borrow: express hierarchy with stepped background tones instead of borders; make state visible via shape change; keep status colours tiny and standard.
Avoid: the exact blurple and gg sans identity; Discord mascot and icon artwork.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-accent: #5865f2;
  --color-accent-hover: #4752c4;
  --color-tier-1: #1e1f22;
  --color-tier-2: #2b2d31;
  --color-tier-3: #313338;
  --color-tier-input: #383a40;
  --color-row-hover: #2e3035;
  --color-ink: #f2f3f5;
  --color-ink-muted: #949ba4;
  --color-ink-dim: #80848e;
  --color-online: #23a55a;
  --color-idle: #f0b232;
  --color-busy: #f23f43;
  --radius-icon-rest: 24px;
  --radius-icon-active: 16px;
  --space-rail: 72px;
  --space-sidebar: 240px;
  --font-ui: "gg sans", "Noto Sans", system-ui, sans-serif;
}
```
