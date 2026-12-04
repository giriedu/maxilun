# Chronicle design brief

> A pitch-black stage for interactive presentations: bold display type, tight bento widgets, and siblings that dim when one block takes focus.

## Identity
Made for storytelling and presentations that feel more like a product demo than a slide deck. The canvas is theatrical and nearly pure black, with a single violet accent. Every block is a live widget, so attention management matters more than decoration.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #070708 | Stage background |
| Bento surface | #121214 | Widget blocks |
| Active surface | #1a1a1e | Focused or pressed block |
| Border | #242429 | Block outlines |
| Accent | #a855f7 | Single violet highlight |
| Ink | #ffffff | Primary text |
| Dimmed ink | #52525b | De-emphasised text |

## Type
Labil Grotesk for display, Inter for everything else, both with system fallback.
- Hero 64px / 600 / 1.04 / -2px tracking
- Bento body 16px / 400 / 1.5 / -0.1px
- Further sizes are not specified.
- Display tracking is tightly negative.

## Shape and space
- Grid of asymmetric bento blocks with 16px gaps.
- Radii and shadows are not specified; separation by tonal steps and subtle borders.
- Layout width is not specified.

## Components
- Bento block: #121214 surface with #242429 border, each acting as a live chart, expandable quote or status timeline.
- Focus dimming: when one block is hovered or focused, siblings fade to 0.35 opacity.
- Keyboard-first navigation between blocks.
- Accent violet used sparingly for the active item.

## Motion and density
- Sibling opacity eases to 0.35 on focus; easing curve not specified.
- Dense grid by design, controlled through dimming.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero | Labil Grotesk, Inter fallback | 64px / 1.04 | 600 | -2px |
| Bento body | Inter | 16px / 1.5 | 400 | -0.1px |
| Dimmed text | Inter | 16px / 1.5 | 400 | colour #52525b |

Only two sizes were measured; for labels or captions pick a smaller Inter size and keep the negative tracking.

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Bento block | 16px gap between blocks; padding not measured | not measured | #121214 fill, 1px #242429 border, no shadow | Hosts a chart, quote or timeline |
| Active block | same | same | #1a1a1e fill | Pressed or focused |
| Siblings of focus | n/a | n/a | opacity 0.35 | Ease the change; curve not measured |
| Accent marker | n/a | n/a | #a855f7 | Active item only |
| Stage | full viewport | none | #070708 | Pitch-black background |
| Hero heading | n/a | n/a | #ffffff on stage | 64px with -2px tracking |
| Dimmed copy | n/a | n/a | #52525b | De-emphasised text |

## Borrow and avoid
Borrow:
- Dim unfocused neighbours instead of using popups to direct attention.
- Treat each tile as an interactive widget, not a static card.
- Make keyboard focus a first-class state.

Avoid:
- Chronicle's name, logo and exact accent combination.
- Copying their grid composition.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-stage: #070708;
  --color-block: #121214;
  --color-block-active: #1a1a1e;
  --color-block-line: #242429;
  --color-accent: #a855f7;
  --color-ink: #ffffff;
  --color-ink-dim: #52525b;
  --space-gap: 16px;
  --opacity-dimmed: 0.35;
  --font-display: "Labil Grotesk", "Inter", system-ui, sans-serif;
  --font-body: "Inter", system-ui, sans-serif;
  --tracking-hero: -2px;
  --tracking-body: -0.1px;
}
```
