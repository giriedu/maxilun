# Mastercard design brief

> A warm cream editorial site where everything is a pill, a stadium or a circle, with circular portraits linked by thin orange orbit lines.

## Identity
Soft, institutional and magazine-like rather than corporate-blue. The canvas is putty cream instead of white, shapes avoid mid-size corners entirely, and large ghosted headlines sit behind portraits. The red and yellow brand circles are kept to the logo, never the UI.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Ink | #141413 | Primary buttons, text, footer |
| Canvas cream | #F3F0EE | Page background |
| Lifted cream | #FCFBFA | Nested raised sections |
| White | #FFFFFF | Nav pill, secondary buttons, satellite circles |
| Signal orange | #CF4500 | Consent actions, eyebrow dots |
| Light orange | #F37338 | Orbit arcs, carousel indicators |
| Clay | #9A3A0A | Secondary link-style buttons |
| Slate | #696969 | Muted text |
| Whisper taupe | #D1CDC7 | Disabled text; ghost headline tone near #E8E2DA |
| Link blue | #3860BE | Inline links |
| Logo red / yellow | #EB001B / #F79E1B | Logo mark only |

## Type
- MarkForMC (proprietary); stand-ins Sofia Sans or Inter.
- H1 64px/500/line 64/-2% tracking; H2 36px/500/44; H3 24px/500/28.8.
- Body 16px at weight 450, line 22.4px.
- Button and nav 16px/500, -3%.
- Eyebrow 14px/700 uppercase, +4% tracking with a small accent dot.
Uppercase is allowed only for eyebrows and footer column heads.

## Shape and space
- Radii: 20 (buttons), 24 (consent pill), 40 (media frames), 50% circles, 999 pills; nothing at 8 to 16.
- 8px base, scale to 128; section padding 96 to 128px desktop, 48 to 64 mobile.
- Container about 1200 to 1280px.
- Shadows are airy: 0 4px 24px at 4% for the nav, 0 24px 48px at 8% for media.

## Components
- Ink pill button: cream label, 20px radius, 6x24 padding, 1.5px ink border; outlined variant is white.
- Floating nav pill: white, fully round, 24px below the top, five centered links, search at right.
- Circular portrait: 260 to 340px, with a 50 to 60px white arrow circle docked at its lower right.
- Hero frame: 40px radius video or image, nearly full width.
- Pill carousel card: tall rounded card with white chip labels.
- Footer: ink background, large conversational headline over four columns, pill country selector.

## Motion and density
- Orbit lines and fade-to-cream image edges suggest softness; timings not specified.
- Very sparse: hundreds of pixels of empty canvas between sections.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| H1 hero | MarkForMC, Sofia Sans or Inter stand-in | 64px / 64px | 500 | -2% (-1.28px) |
| H2 section | MarkForMC | 36px / 44px | 500 | -2% |
| H3 card title | MarkForMC | 24px / 28.8px | 500 | -2% |
| Subhead | MarkForMC | 14px / 18.2px | 700 | normal |
| Eyebrow | MarkForMC | 14px / 14px | 700 | +4%, uppercase, leading accent dot |
| Body | MarkForMC | 16px / 22.4px | 450 | normal |
| Button and nav | MarkForMC | 16px | 500 | -0.32px |
| Consent label | MarkForMC | 13px | 400 | +0.13px |
| Ghost headline | MarkForMC | 72-128px | 500 | -2%, cream on cream |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Ink pill button | 6px 24px | 20px | #141413 fill, cream label, 1.5px ink border | Pressed: slight inward shrink or 2px offset |
| Outlined pill button | 6px 24px | 20px | white fill, 1.5px ink border, 450 weight | Pairs with primary |
| Consent button | 1px 30px | 24px | #CF4500 fill, white 13px label | Compliance flows only |
| Satellite circle | 50-60px | 50% | white, ink arrow about 20px | Docks lower right, about 40% outside the portrait |
| Icon circle button | 40px (80px for hero play) | 50% | transparent or white, 1px ink border | Carousel and search |
| Floating nav pill | 16px 40px, 24px from top | 999px | white to translucent, 0 4px 24px at 4% | 48-56px link gaps, 16px/500 links |
| Search input | 12px 24px | 999px | white, 1px ink at 50% | Collapsed state is a 48px circle |
| Hero media frame | about 60-70% viewport height | 40px | dark media, no shadow | Gutter about 48px each side |
| Portrait card | 260-340px diameter (220px mobile) | 50% | square image cropped round | Orange orbit arc, eyebrow and H3 beneath |
| Pill carousel card | 380-420px tall, 40-60% viewport wide | 1000px or 40px | full-bleed photo | White chip 8px 20px; inner CTA 16px 40px |
| Ink footer | 96-128px section padding | none | #141413, white text | Pill country selector with 1px rgba(255,255,255,0.4) border |
| Media shadow | n/a | n/a | 0 24px 48px at 8% | Soft halo under media |

## Borrow and avoid
Borrow: tint the canvas instead of using white; commit to either small or very large radii; place media asymmetrically so the page reads as a constellation.
Avoid: the interlocking red and yellow circles, name and proprietary typeface; their orbit imagery and exact portrait photography.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-ink: #141413;
  --color-canvas: #f3f0ee;
  --color-lifted: #fcfbfa;
  --color-white: #ffffff;
  --color-signal: #cf4500;
  --color-orbit: #f37338;
  --color-clay: #9a3a0a;
  --color-slate: #696969;
  --color-whisper: #d1cdc7;
  --color-link: #3860be;
  --radius-button: 20px;
  --radius-consent: 24px;
  --radius-media: 40px;
  --radius-pill: 999px;
  --space-base: 8px;
  --space-section: 96px;
  --shadow-nav: 0 4px 24px rgba(0, 0, 0, 0.04);
  --shadow-media: 0 24px 48px rgba(0, 0, 0, 0.08);
  --font-sans: "MarkForMC", "Sofia Sans", Arial, sans-serif;
}
```
