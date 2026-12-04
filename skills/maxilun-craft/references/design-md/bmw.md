# BMW design brief

> A calm, light corporate-automotive site: square blue buttons, heavy headlines over thin body copy, and one dark navy hero band per page.

## Identity
Aimed at car buyers browsing models and configuring or reserving one. The tone is composed rather than aggressive: white pages, grey card plates, and photography of vehicles in real settings do the emotional work. Blue is the only action colour, and a weight contrast (very bold vs very light) gives the typography its character.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand blue | #1c69d4 | Every primary button and link action |
| Blue pressed | #0653b6 | Active state of the button |
| Ink | #262626 | Headings |
| Body | #3c3c3c | Paragraphs |
| Muted | #6b6b6b | Secondary text |
| Canvas | #ffffff | Page ground |
| Card plate | #fafafa | Model card background |
| Strong surface | #ebebeb | Heavier panels |
| Rule | #e6e6e6 | Option tiles, table dividers |
| Hero navy | #1a2129 | The single dark band |
| Raised navy | #262e38 | Elements on the dark band |
| M tricolour | #0066b1 / #1c69d4 / #e22718 | Motorsport badges and dividers only |
| Status | #22c55e / #f59e0b / #dc2626 | Success, warning, error |

## Type
BMW Type Next Latin only, with two working weights.
- Display 700: 64/1.05, 48/1.1, 32/1.15, 24/1.25 px.
- Titles 700: 20, 18, 16 px.
- Body 300: 16/1.55 and 14/1.55.
- Utility 400: captions 12px (0.5px tracking), nav links 14px (0.3px).
- Eyebrow label: 13px bold uppercase, 1.5px tracking; buttons 14px bold, 0.5px tracking.
- Weight 500 is intentionally absent.

## Shape and space
- Radius: 0 for buttons, 2/4px small parts, 8/12px cards, full only for pills.
- Spacing: 4, 8, 12, 16, 24, 32, 48px; 80px between major bands.
- No drop shadows anywhere; depth is the contrast between light canvas, navy band and photographs.
- Hairline 1px borders only on configurator tiles and tables.
- Model cards sit in 4-up or 5-up grids.

## Components
- Primary button: rectangular, blue fill, white bold 14px label.
- Model card: grey plate, render image, bold name, quiet "Learn more" link, no border.
- Hero band: navy ground holding the lead model photo and white text.
- Configurator option tile: white with 1px light rule.
- Filter chips and price tables in dealer inventory views reuse the same type and colour, only denser.
- M stripe divider: 4px tall tricolour line, reserved for M models.

## Motion and density
- Motion not specified.
- Density is moderate on marketing pages and rises in inventory and reservation flows without changing styling.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | BMW Type Next Latin | 64/1.05 | 700 | 0 |
| Display L | same | 48/1.1 | 700 | 0 |
| Display M | same | 32/1.15 | 700 | 0 |
| Display S (spec value) | same | 24/1.25 | 700 | 0 |
| Title | same | 20/1.3, 18/1.4, 16/1.4 | 700 | 0 |
| Body | same | 16/1.55 and 14/1.55 | 300 | 0 |
| Nav link | same | 14/1.4 | 400 | 0.3px |
| Caption | same | 12/1.4 | 400 | 0.5px |
| Eyebrow / tab label | same | 13/1.3 | 700 | 1.5px uppercase |
| Button | same | 14/1 | 700 | 0.5px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Top nav | 64px tall | 0 | white, ink text | 14px links |
| Primary button | 48px, 14px 32px | 0 | #1c69d4, white | Pressed #0653b6; disabled #d6d6d6 with #6b6b6b text |
| Secondary button | 48px, 13px 31px | 0 | white, 1px border | On dark: transparent, white text and border |
| Text input | 48px, 14px 16px | 0 | white, 1px rule | 16px light text |
| Model card | 24px | 0 | white; image plate #fafafa | Name 18px bold, link under it |
| Inventory card | 16px | 0 | white, 1px rule | 16px bold title |
| Filter chip | 8px 14px | 0 | white, 1px rule | Active: #262626 fill, white text |
| Option tile | 16px 24px | 0 | white, 1px #e6e6e6 | Selected: padding 15px 23px with a heavier border |
| Hero band | 80px | 0 | #1a2129, white 64px head | Raised items #262e38 |
| Spec cell | 24px | 0 | transparent | 24px bold value over a light caption |
| Category tab | text only | 0 | transparent | Muted, active ink; uppercase label |
| M stripe | 4px tall | 0 | #0066b1 / #1c69d4 / #e22718 | M models only |
| Cookie card | 24px | 0 | white | 14px light body |
| Footer | 64px | 0 | #f7f7f7 | #3c3c3c text |

## Borrow and avoid
Borrow: pair a very heavy display weight with a light body weight; keep one action colour; limit the dark section to one hero band and let rhythm come from contrast.
Avoid: BMW roundel, the Type Next typeface files, and the M tricolour; also vehicle photography and the exact model-card layout.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-action: #1c69d4;
  --color-action-pressed: #0653b6;
  --color-ink: #262626;
  --color-body: #3c3c3c;
  --color-muted: #6b6b6b;
  --color-plate: #fafafa;
  --color-rule: #e6e6e6;
  --color-band: #1a2129;
  --color-band-raised: #262e38;
  --radius-control: 0;
  --radius-card: 8px;
  --space-1: 8px;
  --space-2: 16px;
  --space-3: 24px;
  --space-band: 80px;
  --font-sans: 'BMW Type Next Latin', system-ui, sans-serif;
}
```
