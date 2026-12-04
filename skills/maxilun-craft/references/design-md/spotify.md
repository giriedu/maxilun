# Spotify design brief

> A near-black player shell where the UI stays achromatic, album art supplies the color, and green marks play and active states.

## Identity
The web app wraps listening in a dark cocoon of stacked charcoal surfaces. Controls are pills and circles, type is compact and bold-or-regular only, and the only brand color is a bright green reserved for the actions that matter most.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Green | #1ed760 | Play button, active states, CTAs |
| Green border | #1db954 | Accent outline variant |
| Base | #121212 | Deepest background |
| Card | #181818 | Cards, panels, large nav pills |
| Control | #1f1f1f | Pills, search, round buttons |
| Raised card | #252525 / #272727 | Elevated or alternate cards |
| White | #ffffff | Primary text |
| Silver | #b3b3b3 | Secondary text, inactive nav |
| Outline gray | #4d4d4d / #7c7c7c | Button and input borders |
| Light button | #eeeeee | Rare light CTA |
| Negative / warning / info | #f3727f / #ffa42b / #539df5 | Semantic text |

## Type
SpotifyMixUI for UI and SpotifyMixUITitle for titles (Circular-based with a long multi-script fallback).
- 24px / 700: section title
- 18px / 600: feature heading
- 16px / 700 and 400: body
- 14px / 700 and 400: nav, captions, buttons
- 14px uppercase buttons at 600-700 with 1.4-2px tracking
- 12px, 10.5px and 10px: tags, badges, fine print
The ladder is deliberately narrow (10 to 24px); hierarchy comes from bold versus regular.

## Shape and space
- Radii: 6-8px cards, 500px or full pill buttons, 50% circles.
- Base unit 8px.
- Cards are borderless and lighten slightly on hover.
- Shadows are strong on floating items: 0 8px 24px at 50% black for dialogs and menus, 0 8px 8px at 30% for cards and dropdowns.

## Components
- Dark pill: #1f1f1f, 8x16 padding, for secondary actions.
- Large nav pill: #181818, 43px horizontal padding.
- Outlined pill: transparent, 1px #7c7c7c border, asymmetric left padding for an icon.
- Light pill: #eeeeee with dark text.
- Circular play button: 12px padding.
- Search: pill, #1f1f1f, icon-aware padding (48 left, 96 right), focus shows a thin outline.
- Sidebar: active item white bold, inactive silver regular.

## Motion and density
- Dense lists and small type for scanning playlists.
- Hover brightening is the only interaction detail given.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Section title | SpotifyMixUITitle | 24/normal | 700 | normal |
| Feature heading | SpotifyMixUI | 18/1.3 | 600 | normal |
| Body | SpotifyMixUI | 16/normal | 700 bold, 400 regular | normal |
| Button | SpotifyMixUI | 14/normal | 700 | 0.14px |
| Button caps | SpotifyMixUI | 14/1.0 | 600 to 700 | 1.4px to 2px, uppercase |
| Nav link | SpotifyMixUI | 14/normal | 700 active, 400 inactive | normal |
| Caption | SpotifyMixUI | 14/1.5 | 700 / 400 | normal |
| Small | SpotifyMixUI | 12/1.5 | 700 / 400 | normal |
| Badge | SpotifyMixUI | 10.5/1.33 | 600 | capitalize |
| Micro | SpotifyMixUI | 10/normal | 400 | normal |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Dark pill | 8px 16px | 9999px | #1f1f1f, white or #b3b3b3 text | Nav pills, secondary actions |
| Large nav pill | 0 43px | 500px | #181818, white text | Main app navigation |
| Outlined pill | 4px 16px 4px 36px | 9999px | transparent, 1px #7c7c7c, white text | Left padding leaves room for an icon |
| Light pill | not specified | 500px | #eeeeee, #181818 text | Rare CTA |
| Play button | 12px | 50% | #1f1f1f, white glyph | Green #1ed760 for the active state |
| Card | not specified | 6px to 8px | #181818 or #1f1f1f, no border | Hover lightens; shadow 0 8px 8px at 30% black when raised |
| Dialog / menu | not specified | 8px | #252525 | 0 8px 24px at 50% black |
| Search input | 12px 96px 12px 48px | 500px | #1f1f1f, white text | Focus: 1px outline, black border |
| Sidebar | not specified | 0 | #121212 | Active white bold, inactive #b3b3b3 regular |
| Circular icon button | not specified | 50% | #1f1f1f | Round |
| Badge | not specified | not specified | 10.5px capitalized label | Semantic text colors: #f3727f, #ffa42b, #539df5 |

## Borrow and avoid
Borrow: keep chrome neutral so content imagery drives color; use bold-versus-regular as the main hierarchy axis; uppercase tracked labels as a distinct button voice.
Avoid: the Spotify name, logo and green as brand identity; its album-art grids and playlist copy.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-accent: #1ed760;
  --color-base: #121212;
  --color-card: #181818;
  --color-control: #1f1f1f;
  --color-raised: #252525;
  --color-ink: #ffffff;
  --color-ink-muted: #b3b3b3;
  --color-outline: #7c7c7c;
  --radius-card: 8px;
  --radius-pill: 500px;
  --space-1: 8px;
  --shadow-card: 0 8px 8px rgba(0, 0, 0, 0.3);
  --shadow-dialog: 0 8px 24px rgba(0, 0, 0, 0.5);
  --font-ui: SpotifyMixUI, "Helvetica Neue", helvetica, arial, sans-serif;
  --font-title: SpotifyMixUITitle, "Helvetica Neue", helvetica, arial, sans-serif;
}
```
