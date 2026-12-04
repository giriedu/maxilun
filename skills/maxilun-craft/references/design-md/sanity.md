# Sanity design brief

> A nocturnal developer-content site on near-black with a pure grey ramp, compressed display type, coral pill buttons and a blue that appears on every hover.

## Identity
Dark is the native state here, not a mode. Neutrals are strictly achromatic, so the few saturated accents (coral, electric blue, neon green) stand out. Huge headlines are squeezed with strong negative tracking for an engineered feel, with a mono face adding a system-readout flavour on labels and code.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #0b0b0b | Page ground |
| Pure black | #000000 | Overlays, deep borders |
| Coral | #f36458 | Main call-to-action pill |
| Electric blue | #0052ef | Hover and focus on everything |
| Light blue | #55beff / #afe3ff | Badges, soft blue surfaces |
| Neon green | #19d600 (wide-gamut fallback) | Success, highlights |
| Dark grey | #212121 | Cards, inputs, standard border |
| Mid grey | #353535 | Stronger borders, tertiary surface |
| Text | #ffffff | Titles |
| Silver | #b9b9b9 | Body on dark, placeholders |
| Grey | #797979 | Metadata |
| Light grey | #ededed | Inverted sections |
| Error | #dd0000 | Destructive and validation |

## Type
waldenburgNormal for everything, IBM Plex Mono for code and uppercase technical labels (substitute Inter or Space Grotesk).
- Display 112/1.0 at -4.48px; 72 (-2.88px), 48 (-1.68px), 38 (-1.14px), all weight 400.
- Card and feature heads 32, 24 and 20 at 425.
- Body 18, 16, 15px with 1.5 line-height; captions 13 and 12.
- Micro labels 11px at 500 to 600, uppercase.

## Shape and space
- Radius: 3px inputs, 5 to 6px secondary buttons and cards, 12px feature cards, full pill for main buttons.
- Card padding 24px; feature cards 32 to 48px.
- Depth by 1px grey borders; full-bleed dark sections with measured max-width content.

## Components
- Primary pill: coral, white 16px label, padding 8x16, turns blue on hover.
- Secondary pill: near-black fill, silver text; outlined white pill with a black border.
- Ghost button: dark grey, 5px radius, 1px border.
- Dark card: #212121, 6px radius, 1px border.
- Input: black fill, 1px dark border, 3px radius; focus ring blue and a deep cyan fill.
- Top bar: near-black with backdrop blur and a hairline underneath.
- Footer headings in 13px uppercase mono.

## Motion and density
- Hover shifts to blue consistently; other motion not specified.
- Dense developer content inside generous dark sections.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display hero | waldenburgNormal (Inter substitute) | 112/1.0 | 400 | -4.48px |
| Hero secondary | same | 72/1.05 | 400 | -2.88px |
| Section heading | same | 48/1.08 | 400 | -1.68px |
| Heading L | same | 38/1.1 | 400 | -1.14px |
| Heading M / S | same | 32/1.24 and 24/1.24 | 425 | -0.32 / -0.24px |
| Body L / body | same | 18/1.5 and 16/1.5 | 400 | -0.18px / normal |
| Caption | same | 13/1.3-1.5 and 12/1.5 | 400-500 | -0.13 / -0.12px |
| Micro label | same | 11/1.0-1.5 | 500-600 | normal, uppercase |
| Code | IBM Plex Mono | 15/1.5 and 13/1.3-1.5 | 400-500 | normal, tags uppercase |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Top nav | compact, 1px bottom rule #212121 | 0 | #0b0b0b with backdrop blur | 16px links #b9b9b9, hover electric blue |
| Primary pill | 8px 16px | 99999px | #f36458, white 16px | Hover: #0052ef fill |
| Dark pill | 8px 12px | 99999px | #0b0b0b, #b9b9b9 text | Hover: #0052ef with white text |
| Outlined pill | 8px | 99999px | white, 1px #0b0b0b | Hover: #0052ef |
| Ghost button | 0 12px | 5px | #212121, 1px #212121 | #b9b9b9 text |
| Uppercase label button | 8px | pill or none | transparent or #212121 | 11px weight 600; tab and filter use |
| Text input | 8px 12px | 3px | #0b0b0b, 1px #212121 | Focus: 2px blue outline and #072227 fill |
| Search input | 0 12px | 3px | #0b0b0b | Placeholder #797979 |
| Dark card | 24px | 6px | #212121, 1px #353535 | White title, #b9b9b9 body |
| Feature card | 32px to 48px | 12px | #0b0b0b or image | Optional 1px #212121 border |
| Status tag (neutral) | 8px | 99999px | white / #0b0b0b text or #0b0b0b / white text | 13px |
| Section | 64px to 120px vertical | 0 | #0b0b0b, full bleed | Content up to about 1440px; gutters 32px, 16px on mobile |
| Footer | multi-column | 0 | #0b0b0b | #b9b9b9 links; 13px uppercase mono headers |

## Borrow and avoid
Borrow: use one hover colour across all interactive items; tighten tracking sharply at display size; mix pill primaries with small-radius secondary controls.
Avoid: the brand name and logo, the custom face, and the exact coral as an identity colour.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #0b0b0b;
  --color-surface: #212121;
  --color-surface-high: #353535;
  --color-text: #ffffff;
  --color-text-soft: #b9b9b9;
  --color-text-dim: #797979;
  --color-cta: #f36458;
  --color-active: #0052ef;
  --color-error: #dd0000;
  --radius-input: 3px;
  --radius-card: 6px;
  --radius-feature: 12px;
  --radius-pill: 99999px;
  --space-unit: 8px;
  --space-section: 96px;
  --font-sans: waldenburgNormal, Inter, ui-sans-serif, sans-serif;
  --font-mono: 'IBM Plex Mono', ui-monospace, monospace;
}
```
