# Tokens

How to derive a token set from the Brief. These are formulas and ranges, not
a house style: two products run through them should come out different.
If the project already has a sound token set, keep it and repair its usage.

> **Register.** Everything below is the `utility` register unless a section says
> otherwise. Radius, elevation and neutral limits are utility-only; the
> `showcase` register adds the tokens in section Showcase tokens (depth stack,
> glass, backdrop ground, display wordmark) and may use larger radii. See
> `references/showcase-registers.md`.

Contents: output shape · spacing · type · neutrals · accent · status ·
radius · elevation · sizes · colour helper · token block vs scans

## Output shape

Write one block and use nothing else in components.

```css
:root {
  /* space */   --s-1: 4px; --s-2: 8px; --s-3: 12px; --s-4: 16px;
                --s-6: 24px; --s-8: 32px; --s-12: 48px; --s-16: 64px; --s-24: 96px;
  /* type */    --font-ui: ...; --font-num: ...;
                --t-xs: ...; --t-sm: ...; --t-md: ...; --t-lg: ...; --t-xl: ...; --t-2xl: ...;
                --text-display: ...; /* optional, Spotlight only, off-ratio by design */
  /* neutral */ --bg: ...; --surface: ...; --sunken: ...; --line: ...;
                --text: ...; --text-2: ...; --text-3: ...;
  /* accent */  --accent: ...; --accent-ink: ...; --accent-soft: ...;
  /* status */  --ok: ...; --warn: ...; --bad: ...; --info: ...;
  /* shape */   --r: ...; --r-lg: ...; --shadow: ...;
  /* motion */  --d-1: 120ms; --d-2: 200ms; --d-3: 320ms;
                --ease-enter: cubic-bezier(.2,0,0,1); --ease-exit: cubic-bezier(.4,0,1,1);
}
```

In Tailwind, put the same values into the theme (`@theme` in v4, or
`theme.extend` in v3) and stop using arbitrary `[...]` values. In Google Apps
Script or plain HTML, the `:root` block goes in the page's `<style>`.

## Spacing

Scale: 4 8 12 16 24 32 48 64 96. Pick by Density from the Brief.

| | Airy | Regular | Dense |
|---|---|---|---|
| Inside a control (padding-inline) | 16 | 12 | 8 |
| Between label and field | 8 | 8 | 4 |
| Between sibling items | 16 | 12 | 8 |
| Card / panel padding | 32 | 24 | 16 |
| Between groups | 48 | 32 | 24 |
| Between page sections | 96 | 64 | 48 |
| Control height | 44 | 36–40 | 28–32 |
| Table row height | 56 | 44 | 32–36 |
| Page gutter (desktop / phone) | 48 / 20 | 32 / 16 | 24 / 12 |

Touch surfaces keep 44px targets even when Dense: grow the hit area, not the
visual.

## Type

1. **Base size** by Density: Dense 13–14, Regular 15–16, Airy 17–18.
2. **Ratio**: tools 1.2, mixed 1.25, marketing 1.333. Sizes are base × ratioⁿ,
   rounded to whole pixels. Keep at most six. One declared display exception
   token, `--text-display`, may sit off the ratio for the Spotlight number or
   headline only; every other size comes from the scale.
3. **Line height**: running text 1.5–1.6, UI labels 1.3–1.4, headings
   1.15–1.25, display 1.0–1.1. Multiply out and snap to the 4px grid.
4. **Weights**: 400 text, 500 or 600 for labels and headings. One of them,
   not both. A third weight is reserved and used at most once per screen.
5. **Tracking**: 0 on body. Slightly negative (−0.01 to −0.02em) only above
   ~24px. Never negative on small text.
6. **Figures**: `font-variant-numeric: tabular-nums` wherever numbers stack.

Choosing a family: start from the Voice, and write the reason next to it.

| The Voice leans | Look among | Because |
|---|---|---|
| Institutional, trustworthy, public service | Public Sans, Source Sans 3, IBM Plex Sans, Noto Sans, Atkinson Hyperlegible | Built for forms and long reading; wide language coverage |
| Local, friendly, Indonesian context | Plus Jakarta Sans, Figtree, Hanken Grotesk, Albert Sans, DM Sans, Be Vietnam Pro, Red Hat Text | Open shapes, handle long Indonesian words cleanly, warm without feeling childish |
| Dense data, operators, tables | system-ui stack, IBM Plex Sans + Plex Mono, Source Sans 3, Recursive | Holds up at 12-14px, true tabular figures |
| Technical, exact | IBM Plex Mono, Commit Mono, Martian Mono, Red Hat Mono for figures over a plain sans | Mechanical rhythm reads as precision |
| Editorial, considered | a text serif for headings (Newsreader, Literata, Source Serif 4, Spectral, Gelasio) over a plain sans — strictly for editorial, publishing, or literary products, **never** on operational/gov/SaaS admin dashboards or KPI numerals | Two voices create hierarchy without weight |
| Bold, youthful, event | Bricolage Grotesque, Unbounded, Familjen Grotesk, Darker Grotesque (display only) | Character in the headline, calm sans for everything else |
| Crafted, regional, heritage | Fraunces only with a stated reason; Young Serif, Rozha One, Alegreya, Bitter | Carries a hand or print origin |
| Accessibility first | Atkinson Hyperlegible, Lexend (with reason) | Letterforms designed to be told apart |

The table is a starting shelf, not an answer. Bare unstyled saturated defaults listed in `references/craft-layers.md` §4.3 (`Inter`, `Roboto`, `Open Sans`, `Poppins`, `Montserrat`, `Lato`, `Nunito`, `Space Grotesk`, `Urbanist`, `JetBrains Mono`) are left out on purpose; deliberate modern UI grotesques (`Plus Jakarta Sans`, `DM Sans`, `Figtree`, `IBM Plex Sans`, `Public Sans`, `Instrument Sans`, `Hanken Grotesk`, `Manrope`) are permitted whenever paired with deliberate scale, spacing, and tabular figures.

Rules: one UI family, optionally one partner (mono for figures or a display
face for headings). Load only the weights used. Never leave typography to naked `font-sans`
defaults. Delivery decides how the family arrives. With no network (offline school
PCs, a single HTML file, no CDN) use the system stack and do not link a font:
`system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`. A web font pair is
allowed only when the Brief's Delivery line says network access or self-hosted
woff2 is available; then embed the explicit font stylesheet from
`references/design-archetypes.md`. Pairs in the domain matrix are candidates,
not mandates.

## Neutrals

Build the ramp in OKLCH so steps are perceptually even. Take the hue `H`
from the Origin (the brand colour's hue, or the hue of the domain material:
paper ≈ 85, slate ≈ 250, leaf ≈ 150, clay ≈ 45). Chroma `C` stays tiny:
0.004–0.010 for apps, up to 0.020 for marketing pages. A ramp with `C = 0`
is pure grey and is the "nobody decided" answer.

| Role | Light L | Dark L |
|---|---|---|
| `--sunken` (wells, table header) | 0.965 | 0.130 |
| `--bg` | 0.985 | 0.160 |
| `--surface` | 1.000 | 0.195 |
| raised (hover, active row) | 0.955 | 0.235 |
| `--line` | 0.900 | 0.300 |
| `--text-3` (meta, captions) | 0.550 | 0.640 |
| `--text-2` | 0.420 | 0.760 |
| `--text` | 0.200 | 0.940 |

```css
--bg: oklch(0.975 0.006 250);  /* example: crisp slate-tinted software canvas */
--text: oklch(0.20 0.015 250);
```

Provide hex fallbacks if old browsers matter (`python scripts/color.py oklch2hex`). The lightness values above are starting points: WCAG AA wins. Body text needs 4.5:1 and large text or control boundaries 3:1 against the surface they sit on; measure with `python scripts/color.py contrast <fg> <bg>` and move the lightness until it passes, even when that leaves the range in the table. Body text uses `--text` or
`--text-2`; `--text-3` is for meta only. In dark themes do not use pure
black or pure white, and lift elevation by lightness, not by shadow.

## Accent

- A real brand colour is the accent. Otherwise take a hue from the Origin
  that is at least 60° away from the neutral hue so it reads as a decision.
- Shape it for use: on light themes `L 0.50–0.58, C 0.12–0.19`; on dark
  themes `L 0.70–0.78, C 0.10–0.15`.
- `--accent-ink` is the text colour on top of the accent. Verify 4.5:1 with
  the contrast command; if it fails, darken the accent rather than shrinking
  the text.
- `--accent-soft` is the accent at very low chroma and high lightness
  (light theme `L 0.95, C 0.03`) for selected rows and quiet highlights.
- The blue-to-violet family is what models reach for unasked. Use it only
  when the brand truly is that colour.
- One accent. If the product needs category colours (subjects, classes,
  statuses), that is a separate small categorical set used only as dots,
  thin bars or chart series, never as surface fills.

## Status

Same lightness and chroma as the accent so they sit together, hues about:
ok 150, warn 75, bad 25, info 245. Each gets a soft tint for backgrounds.
Status always travels with a word or an icon.

## Radius

One decision from the Voice: `0` (formal, print-like), `4` (exact, dense),
`8` (neutral, friendly), `12` (soft, consumer). Then:

- controls `--r`
- containers `--r-lg = --r + 4`
- nested element radius = parent radius − parent padding (minimum 2)
- full pills only for things that are literally tags or toggles

## Elevation

Two levels beyond the page: resting surfaces and floating things (menus,
dialogs, toasts). Resting surfaces use a hairline **or** a faint shadow,
chosen once for the whole product. Floating things use one neutral shadow:

```css
--shadow: 0 1px 2px oklch(0 0 0 / .06), 0 8px 24px oklch(0 0 0 / .10);
```

No coloured shadows. No shadow on dark themes except under floating things.

## Sizes

- Icons 16 in dense UI, 20 otherwise, stroke 1.5–1.75, one family
  (use the project's; otherwise Lucide, Phosphor or Tabler, pick one).
- Sidebar 224–272. Top bar 48–64. Content cap 1200–1440 for apps,
  running text 60–72ch.
- Dialog widths 400 / 560 / 720. Toast width ≤ 400.
- Focus ring: 2px, offset 2px, accent or text colour, never removed.

## Colour helper

`scripts/color.py` converts and measures colour so OKLCH values in the token block get real hex fallbacks and real contrast numbers:

```
python scripts/color.py oklch2hex 0.52 0.12 160     # L C H  -> hex
python scripts/color.py hex2oklch #1f6f43           # hex   -> L C H
python scripts/color.py contrast #fff #1f6f43       # ratio and AA/AAA verdict
python scripts/color.py ramp --hue 160 --steps 9    # lightness ramp for one hue
```

Use `ramp` to draft the neutral or accent steps, `oklch2hex` for the fallbacks beside each `oklch()` value, and `contrast` for every text/background pair before declaring the block finished.

## Showcase tokens

Only for the `showcase` register. Declare them in the same token block; components still use `var(--...)` only.

```css
:root {
  /* depth: shadow stacks, each level = contact + ambient + lift; tinted toward the ground, not pure black */
  --depth-1: 0 1px 2px rgb(10 14 30 / .10), 0 4px 12px rgb(10 14 30 / .08);
  --depth-2: 0 2px 4px rgb(10 14 30 / .10), 0 12px 28px rgb(10 14 30 / .14), 0 32px 64px rgb(10 14 30 / .10);
  --depth-3: 0 4px 8px rgb(10 14 30 / .12), 0 24px 48px rgb(10 14 30 / .20), 0 56px 112px rgb(10 14 30 / .16);
  --glow: 0 0 48px color-mix(in oklab, var(--accent) 45%, transparent); /* one source, accent only */
  /* glass */
  --glass-bg: rgb(255 255 255 / .10);        /* dark ground; light ground: rgb(255 255 255 / .60) */
  --glass-blur: 16px; --glass-saturate: 140%;
  --glass-border: rgb(255 255 255 / .18);    /* 1px; alpha .12-.24 dark, .50-.80 light */
  /* backdrop ground: one hue family, 2-3 soft shapes, one scrim */
  --ground-1: ...; --ground-2: ...;          /* same hue, lightness step 8-20 points apart */
  --ground-shape-blur: 60px;                 /* shape blur 40-120px, 2-3 shapes per viewport */
  --scrim: linear-gradient(to top, rgb(0 0 0 / .55), transparent 60%); /* text over imagery */
  /* display wordmark (giant, cropped) */
  --wordmark: clamp(7rem, 26vw, 22rem);      /* 14-30vw; floor 7rem so it stays a wordmark on phones */
  --wordmark-lh: .8;                         /* .72-.9; tight, optical */
  --wordmark-track: -.04em;                  /* -.06 to -.02em at this size */
  --wordmark-crop: 0.18;                     /* fraction of height hidden behind the product/portrait (.1-.3) */
  --radius-showcase: 24px;                   /* 20-32px cards; nested = outer - padding */
}
```

Rules of use:
- Depth: `--depth-1..3` map to resting, raised, floating. Dark grounds need a 1px inner top highlight (`inset 0 1px 0 rgb(255 255 255 / .06)`) to read; shadows alone vanish.
- Glass: `backdrop-filter: blur(var(--glass-blur)) saturate(var(--glass-saturate))` plus `--glass-bg` and `--glass-border`. Two glass elements per screen at most; provide an opaque fallback in `@supports not (backdrop-filter: blur(1px))`. Cost: each glass layer re-samples what is behind it every frame while that content moves; keep blur radius at 20px or less and never animate the blurred element's size.
- Ground: blurred shapes cost paint area, not elements. Cap at three shapes, `filter: blur()` at most 120px, render once or animate `transform` only. Contrast is measured on the lightest point of the ground behind text.
- Wordmark: the cropped giant text is decoration with a real text node behind it (`aria-hidden` only if the same words appear as a heading). No body text over it. Crop with `overflow: clip` on the container, never `100vw`.
- Contrast on glass: check text against the ground's lightest value after blending; if it falls under 4.5:1 raise the glass alpha instead of lightening the text past `--text`.

## Token block vs scans

The token block under Output shape is required. Unused declared tokens are fine: a scale step or status colour nothing uses yet costs nothing and keeps the block complete. Never delete or inline tokens only to satisfy a scan (colour-count or token-usage warnings); if a scan counts the declared block as colour sprawl, report that as a scan limitation, keep the block, and keep components on `var(--...)`. A scan finding about a value used in a component is a real finding; a finding about a value declared in the block is not.
