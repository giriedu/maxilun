# Starbucks design brief

> A warm retail flagship in layered greens and cream, with full-pill buttons, a floating round order button and press-in micro-interaction.

## Identity
The page borrows the look of a store: cream paper, ceramic, and a deep apron-green band at top and bottom. Green comes in four distinct roles rather than one brand green, and gold appears only for rewards status. Typography is proprietary, friendly and slightly compressed; gift cards are shown as photographed objects.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Brand green | #006241 | H1 and main section headers |
| Accent green | #00754A | Filled CTAs, floating order button |
| House green | #1E3932 | Footer, dark feature bands |
| Uplift green | #2b5148 | Decorative dark accents |
| Mint wash | #d4e9e2 | Valid-field tint, light green surfaces |
| Gold | #cba258 | Rewards tiers only (light #dfc49d, wash #faf6ee) |
| Warm cream | #f2f0eb | Main canvas |
| Ceramic | #edebe9 | Zone separators |
| White / cool grey | #ffffff / #f9f9f9 | Cards, dropdowns |
| Text | rgba(0,0,0,0.87), soft 0.58 | Body and metadata |
| Error / warning | #c82014 / #fbbc05 | States |

## Type
- SoDoSans (Helvetica Neue fallback) nearly everywhere, tracking about -0.01em.
- Hero display 80, 58 and 45px; headings at 24px; lead copy 19px/1.75.
- Body 16px/1.5; small 14px; micro 13px.
- Rewards pages use a serif (Lander Tall); careers uses a script (Kalam).
Hierarchy leans on weight and color (600 green versus 400 black) at the same size.

## Shape and space
- Buttons are 50px pills; cards 12px radius; the floating button is a 56px circle.
- Spacing built on a rem scale where 1.6rem is 16px, up to 64px.
- Shadows whisper: base 0 0 6px at 24% plus 0 8px 12px at 14% on the floating button only.
- Page rhythm: cream hero, white sections, dark green band, cream utility zone, dark green footer.

## Components
- Filled pill: green fill, white 16px/600 label, 7x16 padding, 1px border.
- Outlined pill: transparent, green text and border. Black filled pill for join strips; dark outlined for sign in.
- Press state: scale to 0.95 with a 0.2s ease.
- Floating order button: 56px, accent green, fixed bottom right.
- Gift-card tiles: photographed card artwork in 12px frames.
- Form fields tint mint when valid and faint red when invalid.

## Motion and density
- 0.2s ease transitions; the 0.95 press scale is the signature.
- Comfortable density with large color blocks.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display | SoDoSans, Helvetica Neue fallback | 80px / 1.2 | 400-600 | -0.16px |
| Jumbo | SoDoSans | 58px / 1.2 | 400-600 | -0.16px |
| Hero large | SoDoSans | 45px / 1.2-1.5 | 400-600 | -0.16px |
| H1 (green) / H2 (black) | SoDoSans | 24px / 36px | 600 / 400 | -0.16px |
| Lead copy | SoDoSans | 19px / 33.25px | 400-600 | -0.16px |
| Body | SoDoSans | 16px / 1.5 | 400 | -0.01em |
| Small and button | SoDoSans | 14px / 1.5, button 1.2 | 400-600 | -0.01em |
| Micro | SoDoSans | 13px / 1.5 | 400 | -0.01em |
| Rewards headline | Lander Tall, Iowan Old Style | page specific | n/a | Serif accent |
| Careers accent | Kalam | page specific | n/a | Script cup-name touch |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Filled pill | 7px 16px | 50px | #00754A fill, white 16px/600, 1px green border | Press: scale 0.95, 0.2s ease |
| Outlined pill | 7px 16px | 50px | transparent, green text and border | Same press |
| Black pill | 7px 16px | 50px | #000 fill, white 14px/600 | Join strip |
| Dark outlined pill | 7px 16px | 50px | transparent, 1px rgba(0,0,0,0.87) | Sign in |
| Inverted pill | 7px 16px | 50px | white fill, green text | On #1E3932 bands |
| Outlined on dark | 7px 16px | 50px | transparent, white text and 1px white border | Pairs with white fill |
| Floating order button | 56px circle | 50% | #00754A, 0 0 6px at 24% plus 0 8px 12px at 14% | Fixed bottom right |
| Form field | float-label | unspecified | white; valid tint #d4e9e2; invalid faint red | 13px active label |
| Card | 16-24px | 12px | white on cream #f2f0eb | Shadow 0 0 6px at 24% at most |
| Gift-card tile | frame | 12px | photographed artwork | Rewards gold #cba258 accents |
| Dark feature band | 1.6-6.4rem | 0 | #1E3932, white text | Footer uses the same green |
| Page rhythm | n/a | n/a | cream, white, dark green, cream utility, dark green footer | Zone separator #edebe9 |

## Borrow and avoid
Borrow: split a brand color into role-based tiers; use warm neutral canvases; give primary actions a tactile press scale.
Avoid: the siren logo, SoDoSans, and the green-gold identity; the product and gift-card photography.

Starter tokens (adapt, do not ship as the brand):

```css
:root {
  --color-green: #006241;
  --color-green-accent: #00754a;
  --color-green-house: #1e3932;
  --color-mint-wash: #d4e9e2;
  --color-gold: #cba258;
  --color-cream: #f2f0eb;
  --color-ceramic: #edebe9;
  --color-white: #ffffff;
  --color-text: rgba(0, 0, 0, 0.87);
  --color-text-soft: rgba(0, 0, 0, 0.58);
  --color-error: #c82014;
  --radius-pill: 50px;
  --radius-card: 12px;
  --space-button: 7px 16px;
  --size-fab: 56px;
  --ease-press: 0.2s ease;
  --font-sans: "SoDoSans", "Helvetica Neue", Helvetica, Arial, sans-serif;
  --font-serif: "Lander Tall", "Iowan Old Style", Georgia, serif;
}
```
