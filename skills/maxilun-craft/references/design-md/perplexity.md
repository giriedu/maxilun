# Perplexity design brief

> A calm ivory reading surface for answers: serif titles, a constrained text column, and small numbered citation badges tied to source cards.

## Identity
Built for long, focused research. Warm ivory paper and deep teal ink lower eye strain, and an editorial serif gives answers a human voice. Evidence is always close: each claim is followed by a numbered badge that links to its source.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #fcfcf9 | Page |
| Sidebar | #f3f3ee | Navigation panel |
| Card | #f5f5f0 | Source and answer cards |
| Hairline | #e5e5de | Borders and citation chip fill |
| Teal | #20808d | Primary accent (dark mode #2fb8c6) |
| Teal ink | #13343b | Headings |
| Body | #212529 | Paragraphs |
| Muted | #64645e | Secondary text |
| Dark canvas / surface | #191a1a / #202222 | Dark theme |
| Dark border | #2d2f2f | Dark theme edges |

## Type
- Title: Instrument Serif 400, 36px, line-height 1.18, tracking -0.5px.
- Reading text: FK Grotesk (Inter fallback) 400, 16px, line-height 1.65.
- Citation number: monospace 600, 11px.
Serif for headings only, generous leading for prose.

## Shape and space
- Prose column locked to 65 to 70 characters.
- Source strips and follow-up rows align to the same column.
- Radius and spacing scales are not specified beyond the citation badge.

## Components
- Citation badge: 18x18 rounded pill in #e5e5de with [1], [2] numerals; hovering highlights its source card.
- Source cards: compact tiles with the domain name, laid out in a horizontal strip.
- Follow-up question rows beneath the answer.
- Sidebar in a slightly darker ivory.

## Motion and density
- Hover linking between badge and source is the key interaction.
- Low density, optimized for reading.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Editorial title | Instrument Serif, Georgia fallback | 36px / 1.18 | 400 | -0.5px |
| Reading text | FK Grotesk, Inter fallback | 16px / 1.65 | 400 | 0 |
| Citation number | ui-monospace | 11px / 1 | 600 | 0 |

The source defines only these three roles.

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Citation badge | 18px by 18px | pill | #e5e5de fill, mono 11px/600 numeral | Hover highlights its source card |
| Source card | compact tile | unspecified | #f5f5f0, 1px #e5e5de | Domain name; laid out in a horizontal strip |
| Prose column | 65-70 characters wide | n/a | canvas #fcfcf9 | Sources and follow-ups share its edge |
| Follow-up row | unspecified | unspecified | transparent or card tone | Beneath the answer |
| Sidebar | unspecified | none | #f3f3ee | Slightly darker ivory than canvas |
| Accent action | unspecified | unspecified | teal #20808d (dark #2fb8c6) | Links and focus |
| Heading | n/a | n/a | ink #13343b | Serif only here |
| Dark theme | n/a | n/a | #191a1a canvas, #202222 surface, #2d2f2f border | Teal brightens |

## Borrow and avoid
Borrow: warm paper tones for long reading; inline numbered evidence badges; a narrow measure for prose.
Avoid: the Perplexity name and logo; their exact teal and serif pairing as a brand.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-canvas: #fcfcf9;
  --color-sidebar: #f3f3ee;
  --color-card: #f5f5f0;
  --color-line: #e5e5de;
  --color-teal: #20808d;
  --color-teal-dark-mode: #2fb8c6;
  --color-heading: #13343b;
  --color-body: #212529;
  --color-muted: #64645e;
  --color-canvas-dark: #191a1a;
  --color-surface-dark: #202222;
  --radius-chip: 999px;
  --size-citation: 18px;
  --measure-prose: 68ch;
  --font-serif: "Instrument Serif", Georgia, serif;
  --font-sans: "FK Grotesk", "Inter", system-ui, sans-serif;
  --font-mono: ui-monospace, SFMono-Regular, monospace;
}
```
