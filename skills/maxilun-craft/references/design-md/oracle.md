# Oracle design brief

> An enterprise site that skips a colour palette: a ladder of warm greys, one charcoal for every action, and the famous red kept for the wordmark alone.

## Identity
For buyers of serious infrastructure. Sections differ not by cards or shadows but by which grey rung they sit on, stacked full-width with square corners. When colour appears, it arrives as a full-width band (pale teal or deep forest) and then the page returns to neutral. Two display voices coexist: a very light sans on the corporate index and a bookish serif on product pages.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Action charcoal | #312d2a | Every button |
| Charcoal pressed | #47423e | Pressed state |
| Brand red | #c74634 | Wordmark only |
| Ink | #161513 | Text |
| Deep ink | #211e1c | Dark subnav |
| Canvas ladder | #ffffff / #fbf9f8 / #f5f4f2 / #f1efed | Successive section grounds |
| Hairline | #e4e1dd | Rules |
| Field border | #d4cfca | Inputs |
| Link | #006b8f | Text links |
| Gold | #f0cc71 / #f7e0a1 | Thin rule under headline, active bar |
| Bands | #d6e5e5 / #33553c | Full-width colour sections |
| Focus / error | #227e9e / #d63b25 | State |
| Disabled | #aea8a2 | Disabled text |

## Type
- Oracle Sans: display weight 300 at 40 and 32px; headings weight 800 at 28, 24, 20, 18px.
- Card heading 24px at 600; lead 24px; body 16px at 400 (or 350 for loose copy); labels 14px at 500 to 600; caption 12px.
- Georgia serif at 56, 40 and 36px, weight 400, for product page headlines.
- Tracking stays 0; the weight jump from copy to headings is the contrast device.

## Shape and space
- Radius: 0 on bands, 4px on buttons, 6px inputs, 8 to 15px rare.
- Spacing: 10, 12, 16, 18, 20, 24, 32px; 48px sections; 72px gutter.
- No shadows; masthead is 85px and product subnav 64px.

## Components
- Primary button: charcoal, white 14px label, padding 10x16, 4px radius.
- Secondary: transparent with a 1px ink outline; inverse version on dark.
- Disabled button: pale grey with hairline.
- Input: white, 1px border, padding 12x18.
- Product subnav: dark (or white) bar with a 67x5px pale-gold active marker.
- Wordmark in red in the white masthead.

## Motion and density
- Motion not specified.
- Spacious full-bleed bands with restrained content.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Serif display XL | Georgia | 56/67.2px | 400 | 0 |
| Serif display L / M | Georgia | 40/48px, 36/43.2px | 400 | 0 |
| Sans display | Oracle Sans | 40/52px, 32/44px | 300 | 0 |
| Heading XL to S | Oracle Sans | 28/33.6, 24/28.8, 20/24, 18/21.6px | 800 | 0 |
| Card heading | Oracle Sans | 24/32px | 600 | 0 |
| Lead | Oracle Sans | 24/33.6px | 400 | 0 |
| Body | Oracle Sans | 16/22.4px (loose: 16/24px at 350) | 400 / 350 | 0 |
| Body strong | Oracle Sans | 16/22.4px | 700 | 0 |
| Label | Oracle Sans | 14/16.8px (strong 14/20px) | 500 / 600 | 0 |
| Caption | Oracle Sans | 12/20px | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Masthead | 85px tall | 0 | white, ink text | Wordmark in #c74634 |
| Product sub-nav | 64px tall | 0 | #211e1c, white text (light variant white) | Active mark: 67 x 5px bar #f7e0a1 |
| Primary button | 10px 16px | 4px | #312d2a, white 14px | Pressed #47423e; disabled #fbf9f8, #aea8a2 text, 1px #e4e1dd |
| Secondary button | 10px 16px | 4px | transparent, 1px ink | Inverse: white fill with ink text, or 1px white outline |
| Text input | 12px 18px | 6px | white, 1px #d4cfca | 16px body; focus ring #227e9e; error #d63b25 |
| Content card | 32px | 15px | white | 16px loose body |
| Stat panel | 20px | 15px | #f1efed | Loose body |
| Product card | 24px | 8px | white or #f1efed | 16px body |
| Nav tile | 16px | 12px | white, 1px #e4e1dd | 14px weight 600 label |
| Section band | 48px | 0 | white, #fbf9f8, #f5f4f2, #f1efed, teal #d6e5e5, forest #33553c | White text on forest only |
| Eyebrow rule | 40 x 4px | 0 | #f0cc71 | Above hero serif heading |
| Play button | 40px | full | #161513, white icon | Media frame radius 8px |
| Footer | 105px tall | 0 | white | 12/20px links, ink |

## Borrow and avoid
Borrow: replace cards with tonal rungs of one warm neutral; keep every action in one quiet colour; pair a light sans with an unexpected serif.
Avoid: the Oracle wordmark and its red, the proprietary sans, and the exact band colours.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-action: #312d2a;
  --color-action-pressed: #47423e;
  --color-brand: #c74634;
  --color-ink: #161513;
  --color-link: #006b8f;
  --color-canvas: #ffffff;
  --color-warm: #f1efed;
  --color-rule: #e4e1dd;
  --color-gold: #f0cc71;
  --color-forest: #33553c;
  --radius-control: 4px;
  --radius-card: 8px;
  --radius-panel: 15px;
  --space-card: 24px;
  --space-band: 48px;
  --font-serif: Georgia, serif;
  --font-sans: 'Oracle Sans', sans-serif;
}
```
