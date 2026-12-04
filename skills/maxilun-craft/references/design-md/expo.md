# Expo design brief

> A quiet developer-platform site: white canvas with a faint sky-blue haze, near-black ink, black buttons and almost no other colour.

## Identity
For React Native developers who want infrastructure that feels trustworthy and uncluttered. The tone is editorial and minimal: semibold Inter headlines, black pill-free buttons, device mockups doing the illustration. A pale blue gradient behind the hero is the only atmosphere.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Primary / CTA | #000000 | Main buttons (#1a1a1a pressed) |
| Ink | #171717 | Headings and body emphasis |
| Body | #60646c | Paragraph text |
| Muted | #999999 | Tertiary text, #cccccc softer |
| Canvas | #ffffff | Page (#fafafa soft sections) |
| Surface strong | #f0f0f3 | Panels, chips |
| Hairline | #f0f0f3 / #dcdee0 | Borders, light to firm |
| Dark surface | #171717 | Dark bands (#1a1a1a raised) |
| Text link | #0d74ce | Inline links; #476cff alt |
| Sky wash | #cfe7ff to #a8c8e8 | Hero gradient |
| Warning / preview | #ab6400 / #8145b5 | Status badges |
| Success / error | #16a34a / #eb8e90 | Semantic states |

## Type
Inter for everything, JetBrains Mono for code.
- Mega display 64px / 600 / 1.05; 48px / 1.1; 36px / 1.15; 28px / 1.2; 22px / 1.25
- Card titles 18px and 16px / 600 / 1.4
- Body 16px / 1.5; small 14px; caption 13px
- Buttons and nav 14px / 500; code 13px
- Uppercase appears only in 11px / 600 captions.

## Shape and space
- Radii: 4, 6, 8, 12, 16, 24 and pill; buttons 8px, device cards 16px.
- Spacing: 4, 8, 12, 16, 20, 24, 32, 48; hero and section gap 96px.
- Elevation is minimal: hairlines and tonal panels rather than shadows.

## Components
- 64px top nav on white with 14px/500 links.
- Primary button black on white text, 8px radius; secondary white with a hairline.
- Tertiary text button in link blue.
- Hero band with mega headline over the sky gradient.
- Device mockup cards, 16px radius, no padding so screenshots bleed.
- Feature cards, white with title 18px/600.

## Motion and density
- Motion is not specified.
- Low density, one idea per band, large vertical rhythm.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Mega display | Inter | 64px / 1.05 | 600 | -1.92px |
| Display XL | Inter | 48px / 1.1 | 600 | -1.44px |
| Display L | Inter | 36px / 1.15 | 600 | -1.08px |
| Display M | Inter | 28px / 1.2 | 600 | -0.84px |
| Display S | Inter | 22px / 1.25 | 600 | -0.5px |
| Card title | Inter | 18px or 16px / 1.4 | 600 | 0 |
| Body | Inter | 16px / 1.5 (14px small) | 400 | 0 |
| Caption | Inter | 13px / 1.4 | 400 | 0 |
| Label | Inter | 11px / 1.4 | 600 | +0.88px, uppercase |
| Button, nav | Inter | 14px / 1.0 and 1.4 | 500 | 0 |
| Code | JetBrains Mono | 13px / 1.5 | 400 | 0 |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 40px; 10px 18px | 8px | #000000, white label | Pressed #1a1a1a |
| Secondary button | 40px; 9px 17px | 8px | white, 1px hairline | Ink label |
| Text button | none | none | transparent, link blue | 14px/500 |
| Top nav | 64px tall | none | white | 14px/500 links |
| Hero band | 96px padding | none | white over sky wash | Mega headline |
| Device mockup card | 0 padding | 16px | white | Screenshot bleeds to edge |
| Feature card | 24px padding | 12px | white, hairline | 18px/600 title; dark twin uses #171717 |
| Workflow step | 20px padding | 12px | white | 32px icon tile #f0f0f3 at 8px radius |
| Code block | 20px padding | 12px | #171717, light text | JetBrains Mono 13px |
| Pricing tier | 32px padding | 12px | white; featured tier #171717 | Dark inversion marks the pick |
| Text input | 44px; 12px 16px | 8px | white, hairline | Ink text |
| Badge pill | 4px 10px | pill | #f0f0f3 | 11px/600 uppercase |
| Ecosystem tile | 64px square | 8px | white | Logo grid |
| Footer | 64px 48px | none | white | 14px muted links |

## Borrow and avoid
Borrow:
- Make black the action colour and keep chroma for links and status only.
- Use a faint gradient wash instead of imagery to add atmosphere.
- Let real product screenshots be the illustration.

Avoid:
- The Expo wordmark, logo or product mockup imagery.
- Cloning their hero gradient and copy structure verbatim.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-action: #000000;
  --color-action-pressed: #1a1a1a;
  --color-ink: #171717;
  --color-body: #60646c;
  --color-muted: #999999;
  --color-canvas: #ffffff;
  --color-panel: #f0f0f3;
  --color-link: #0d74ce;
  --color-sky-wash: #cfe7ff;
  --radius-control: 8px;
  --radius-card: 12px;
  --radius-device: 16px;
  --space-4: 16px;
  --space-6: 24px;
  --space-section: 96px;
  --font-sans: "Inter", system-ui, sans-serif;
  --font-mono: "JetBrains Mono", "Fira Code", monospace;
}
```
