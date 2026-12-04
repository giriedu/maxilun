# HashiCorp design brief

> An enterprise infrastructure site on pure black where each product owns a signature colour used as an identity tag, not decoration.

## Identity
Targets platform engineers and procurement teams buying infrastructure tooling. The page is black with charcoal cards and white text, and colour appears only when a specific product is meant: purple for one, yellow for another, and so on. Headlines are tight and bold; body copy is surprisingly medium-weight and roomy.

## Palette
| Role | Hex | Where it shows up |
|---|---|---|
| Canvas | #000000 | Page background |
| Text | #ffffff | Headings and primary copy |
| Muted text | #b2b6bd | Secondary copy; #656a76 subtle |
| Card 1 / 2 | #15181e / #1f232b | Charcoal cards and secondary buttons |
| Card 3 / border | #3b3d45 | Raised surfaces, hairlines |
| Soft hairline | #252830 | Quiet dividers |
| Inverse | #ffffff on #000000 | Primary button |
| Terraform | #7b42bc | Product purple (bright #911ced) |
| Vault | #ffcf25 | Product yellow |
| Consul / Boundary | #e62b1e / #f24c53 | Product red, pink-red |
| Waypoint | #14c6cb | Product cyan |
| Vagrant / Nomad | #1868f2 / #00ca8e | Product blue, green |
| Accent blue | #2b89ff | Interactive accents |

## Type
hashicorpSans throughout.
- Display 80px / 700 / 1.17; 56px / 700 / 1.18; 40px / 600 / 1.19
- Headline 28px / 600 / 1.21; card title 22px / 600; subhead 20px / 600 / 1.35
- Body 18px, 16px and 14px at weight 500 with line-height 1.5-1.7
- Button 14px / 600; eyebrow 12px / 600.
- No forced uppercase beyond small eyebrows.

## Shape and space
- Radii: 4, 6, 8, 12, 16, 24, pill; buttons 8px.
- Spacing: 4, 8, 12, 16, 24, 32, 48; section gap 96px; 1px hairlines.
- Elevation uses tonal steps from #15181e up to #3b3d45 and borders.

## Components
- Primary button: white fill, black label, 8px radius.
- Secondary button: charcoal #1f232b fill; tertiary: black with outline.
- Product-coloured buttons per product (purple, yellow with black text, cyan with black text).
- Charcoal cards with thin borders for features and pricing.
- Light inverse sections (white canvas) for contrast breaks.

## Motion and density
- Motion is not specified.
- Moderate density with 96px section breathing room on black.

## Type scale
| Role | Family | Size / line-height | Weight | Tracking / case |
|---|---|---|---|---|
| Display XL | hashicorpSans | 80px / 1.17 | 700 | -2.5px |
| Display L | hashicorpSans | 56px / 1.18 | 700 | -1.6px |
| Display M | hashicorpSans | 40px / 1.19 | 600 | -1.0px |
| Headline | hashicorpSans | 28px / 1.21 | 600 | -0.6px |
| Card title | hashicorpSans | 22px / 1.18 | 600 | -0.4px |
| Subhead | hashicorpSans | 20px / 1.35 | 600 | -0.2px |
| Body large | hashicorpSans | 18px / 1.69 | 500 | 0 |
| Body | hashicorpSans | 16px / 1.5 | 500 | 0 |
| Small body | hashicorpSans | 14px / 1.71 | 500 | 0 |
| Caption | hashicorpSans | 13px / 1.38 | 500 | +0.2px |
| Button | hashicorpSans | 14px / 1.29 | 600 | 0 |
| Eyebrow | hashicorpSans | 12px / 1.23 | 600 | +0.6px |

## Component specs
| Component | Height / padding | Radius | Fill / border / shadow | States and notes |
|---|---|---|---|---|
| Primary button | 10px 18px | 8px | white, black label | Inverse of the page |
| Secondary button | 10px 18px | 8px | #1f232b, white label | Charcoal |
| Tertiary button | 10px 18px | 8px | black, outlined | Ghost |
| Product button | 10px 18px | 8px | product colour; black label on yellow and cyan | One per product |
| Product card | 24px padding | 12px | #15181e; product-coloured variants | Identity-tag use only |
| Feature card | 24px padding | 12px | #15181e, thin #3b3d45 border | 16px/500 body |
| Pricing card | 32px padding | 12px | #15181e; featured #1f232b | Borders stay 1px |
| Resource card | 16px padding | 12px | #15181e | 14px body |
| Text input | 10px 14px | 8px | #15181e | Focused state uses accent blue #2b89ff |
| Product pill | 4px 10px | pill | #15181e, muted label | 13px caption |
| Top nav | 64px tall | 4px | black | 14px links |
| CTA banner | 48px padding | 24px | #15181e | 20px/600 text |
| Footer | 64px 32px | none | black, muted text | 13px |

## Borrow and avoid
Borrow:
- Assign each product line one fixed colour and use it only for that product.
- Use inverse (white) buttons on black for maximum call-to-action contrast.
- Pair tight bold headlines with relaxed medium-weight body.

Avoid:
- Their product colour assignments, the HashiCorp logo, or product names.
- Reproducing the exact marketing page structure.

Starter tokens (adapt, do not ship as the brand):
```css
:root {
  --color-canvas: #000000;
  --color-ink: #ffffff;
  --color-muted: #b2b6bd;
  --color-card: #15181e;
  --color-card-raised: #1f232b;
  --color-line: #3b3d45;
  --color-line-soft: #252830;
  --color-product-purple: #7b42bc;
  --color-product-yellow: #ffcf25;
  --color-product-cyan: #14c6cb;
  --color-product-blue: #1868f2;
  --radius-control: 8px;
  --radius-card: 12px;
  --radius-banner: 24px;
  --space-6: 24px;
  --space-section: 96px;
  --font-sans: "hashicorpSans", system-ui, sans-serif;
}
```
