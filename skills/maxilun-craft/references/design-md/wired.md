# Wired design brief

> A printed-magazine layout on the web: black wordmark on white, a tall serif for headlines, a book serif for reading, and a sans for metadata.

## Identity
Editorial technology journalism with almost no chrome. Strict black and white, thin rules, square corners and a dense front-page grid. Three type voices have clear jobs: display serif, long-form serif, and sans for labels.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Black | #000000 | Wordmark, buttons, headlines |
| Soft ink | #1a1a1a | Secondary headings |
| Body grey | #757575 | Metadata and secondary text |
| Hairline | #e0e0e0 | Rules between stories |
| White | #ffffff | Canvas |
| Light grey | #f5f5f5 | Alternate bands |
| Link blue | #057dbc | Inline links |

## Type
- WiredDisplay serif 400: 64px/-0.5, 48/-0.4, 32/-0.3, 26px.
- Apercu sans: 20px/700 subheads, body 17px, 14px, caption 12px, buttons 16px/700.
- BreveText serif for article body at 19 and 16px; byline 12.73px/700.
Display is regular weight, not bold; sans takes the bold.

## Shape and space
- Radius: none; fully round only for a few controls.
- Spacing 2, 4, 8, 12, 16, 20, 24, 32, 48.
- Thin grey rules rather than shadows or cards.

## Components
- Nav bar: 12x20 padding, wordmark centered over category links.
- Primary button: black, square, white bold 16px label, 12x20 padding.
- Text input: square corners, 12x16 padding.
- Story card: image, serif headline, small byline in bold serif.
- Hero story with oversized display headline.

## Motion and density
- Not specified.
- Moderately dense front-page grid with strong rules.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Hero display | WiredDisplay, Times fallback | 64px / 59.52px | 400 | -0.5px |
| Display L | WiredDisplay | 48px / 50.4px | 400 | -0.4px |
| Display M | WiredDisplay | 32px / 35.2px | 400 | -0.3px |
| Display S | WiredDisplay | 26px / 28.08px | 400 | 0 |
| Subhead | Apercu | 20px / 24px | 700 | -0.28px |
| Article body | BreveText | 19px / 27.93px and 16px / 24px | 400 | +0.108px, +0.09px |
| UI body | Apercu | 17px / 20px (strong 22px) and 14px / 18px | 400, 700 | 14px tracked +0.4px |
| Byline | BreveText | 12.73px / 28px | 700 | +0.108px |
| Caption | Apercu | 12px / 16px | 400 | 0 |
| Button | Apercu | 16px / 20px | 700 | +0.3px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 12px 20px | 0 | black fill, white 16px/700 | Square |
| Outline button | 12px 20px | 0 | white, 1px black border, black label | Square |
| Icon button | 8px | full | white, black glyph | Few round controls |
| Text input | 12px 16px | 0 | white, 1px black border | 17px text |
| Nav bar | 12px 20px | 0 | white | 14px/700 links, wordmark centered |
| Masthead band | 12px 20px | 0 | white | 17px/700 |
| Hero band | 48px 20px | 0 | white | 64px display |
| Large story card | 16px | 0 | white | 32px display headline |
| Story card | 12px | 0 | white | 20px/700 sans headline |
| Story row | 16px 0 | 0 | 1px #e0e0e0 rule | 17px/700 headline |
| Category eyebrow | none | 0 | none | 14px/700 |
| Byline row | none | 0 | #757575 | Bold serif 12.73px |
| Footer | 48px 20px | 0 | black, white text | 14px |

## Borrow and avoid
Borrow: give each type family one job; separate stories with hairlines instead of boxes; keep corners square for a print feel.
Avoid: the masthead, custom fonts and photography; the exact front-page grid.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-ink: #000000;
  --color-ink-soft: #1a1a1a;
  --color-body: #757575;
  --color-line: #e0e0e0;
  --color-canvas: #ffffff;
  --color-band: #f5f5f5;
  --color-link: #057dbc;
  --radius-round: 9999px;
  --space-1: 4px;
  --space-3: 12px;
  --space-4: 16px;
  --space-5: 20px;
  --space-12: 48px;
  --font-display: "WiredDisplay", "Times New Roman", Georgia, serif;
  --font-sans: "Apercu", "Helvetica Neue", Helvetica, Arial, sans-serif;
  --font-serif: "BreveText", Georgia, serif;
}
```
