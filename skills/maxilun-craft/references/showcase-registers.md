# Showcase registers

Two registers exist. Pick one per surface before choosing a direction, and write it in the Brief as `register: utility` or `register: showcase`.

| | utility | showcase |
|---|---|---|
| Job of the screen | Get a repeated task done fast | Make someone feel something, or sell a thing, in seconds |
| Depth | Borders, 1 soft shadow, flat fills | Staged layers: backdrop, stage, object, float |
| Colour | Tinted neutrals + 1 accent, quiet | One saturated ground or one deep ground + 1 electric accent |
| Type | One family, 12-16px dense, small scale steps | Display + UI pair, display up to 8-20vw, cropped or layered |
| Imagery | Icons, avatars, data | A hero object (photo, portrait, 3D, illustration) carries the page |
| Motion | State feedback only | One entrance choreography + one ambient loop at most |
| Failure if misapplied | Boring, but usable | Pretty, but the user cannot finish the task |

## Which register applies

- Default `showcase` (Creative Product Hybrid): total UI/UX redesigns, creative refreshes, interactive/motion/scroll requests, executive dashboards, analytics hubs, login/onboarding portals, marketing/landing pages, portfolios, e-commerce heroes, and product-grade SaaS workbenches (`references/creative-dashboard-archetypes.md`). Uses sculpted shells, custom SVG data visualizations (radial arcs, donuts, capsule bars, area sparklines), soft airy shadows, single-family tonal gradients, and at least one dramatic dark or saturated contrast anchor while preserving full task clarity and WCAG AA contrast.
- Default `utility`: high-frequency raw data-entry spreadsheets, bare CRUD settings forms, or austere terminal tools **only when the user asks for minimal/plain density** rather than a creative redesign.
- The user's own references always win. When the user supplies creative/expressive visual references, scan with `--register showcase` and apply the full Showcase discipline below.

## Showcase discipline

Showcase is permitted depth with rules, not decoration freedom.

1. **One gradient family.** Two stops, or three at most, all within about 40 degrees of hue (or one hue plus its neutral). Metallic text counts as the family.
2. **One glow source.** Glow sits behind exactly one object (the hero object or the selected item). No glowing cards in a grid.
3. **Blur budget.** Desktop: at most 3 `backdrop-filter` layers visible. Mobile: at most 2 blur layers of any kind per viewport (backdrop-filter and big `filter: blur()` blobs both count). Blob blur radius 60-120px on a pre-rasterised small element, never on an element larger than 1.5 viewports.
4. **Real content in every card.** Every tile has real labels, plausible numbers, a real photo slot or an honest placeholder. No lorem, no "Feature one".
5. **Contrast measured, not eyeballed.** Every text-on-gradient and text-on-glass pair is measured at its worst point (lightest part of the gradient under the text) with `python scripts/color.py contrast <fg> <bg>`. AA: 4.5 body, 3 large and UI. If the pair fails, add a scrim, not more opacity.
6. **Hierarchy survives greyscale and squint.** Run `render.py --greyscale --squint`. The one hero object and the one headline must still read.
7. **One signature device** per surface (cropped wordmark, tilted stack, floating promo card, glow object). Two devices fight.
8. **Reduced motion.** Every animation is wrapped so `prefers-reduced-motion: reduce` gives the final static state. Parallax and tilt turn off. Blobs stop drifting.
9. **Layout survives without the effect.** With blur, gradient and shadow removed, text is still readable and nothing overlaps wrongly.

### Downgrade rules (low-end and Indonesian mid-range Android)

Typical target: 3-4 GB RAM, Mali/Adreno low tier, 360x800, patchy 4G. Apply by default for consumer showcase surfaces:

- `@media (max-width: 767px)`: replace `backdrop-filter` with a solid or 92%-alpha fill; keep the border-alpha so it still reads as glass.
- Replace blur blobs with a static radial-gradient (`radial-gradient(closest-side, color, transparent)`), no `filter: blur`.
- Cut shadow stacks from 3 layers to 1.
- Stop ambient loops. Keep one entrance transition under 400ms.
- Hero imagery: AVIF/WebP, max 900px wide on mobile, explicit width/height, `fetchpriority="high"` for the one LCP image only; everything else `loading="lazy"` and `decoding="async"`.
- Giant wordmarks are text, not images, so they cost nothing; keep them as text with `font-display: swap` and a subset font.
- Check with CPU 4x throttling and 3G-fast profile; LCP under 2.5s on the hero, no layout shift when the image arrives.
- Gate heavy effects: `@supports (backdrop-filter: blur(1px))` and `@media (prefers-reduced-transparency: reduce)` also fall back to solid.

```css
.glass{background:rgb(255 255 255/.92);border:1px solid rgb(255 255 255/.5)}
@media (min-width:768px){
  @supports (backdrop-filter:blur(1px)){
    .glass{background:rgb(255 255 255/.55);backdrop-filter:blur(18px) saturate(1.4)}
  }
}
@media (prefers-reduced-transparency:reduce){.glass{backdrop-filter:none;background:rgb(255 255 255/.96)}}
```

## Shared recipes

Depth tokens (light surfaces; tint the shadow with the ground hue, never pure black):

```css
:root{
  --sh-1:0 1px 2px rgb(20 30 60/.06),0 1px 1px rgb(20 30 60/.04);
  --sh-2:0 2px 4px rgb(20 30 60/.05),0 8px 16px rgb(20 30 60/.07);
  --sh-3:0 4px 8px rgb(20 30 60/.05),0 16px 32px rgb(20 30 60/.08),0 40px 80px rgb(20 30 60/.10);
  --r-stage:20px; --r-card:14px; --r-chip:999px;
}
```

Radius rule: nested radius = outer radius minus the gap between them. Stage 20, card inside with 8 padding is 12.

Soft blob (static, no filter cost):

```html
<svg class="blob" viewBox="0 0 400 400" aria-hidden="true"><path fill="currentColor" d="M300 60c60 40 70 120 40 190s-120 110-190 80S30 210 70 140 240 20 300 60z"/></svg>
```
```css
.blob{position:absolute;width:42vw;max-width:520px;color:var(--ground-deep);pointer-events:none}
```

Honest imagery slots: use a real `<img>` with `width`, `height`, `alt` describing the subject, and `src` pointing to a file path the user is told to supply. Until then render a labelled placeholder: neutral fill, 1px dashed border, caption `Photo slot: product on transparent background, 1600x1200, subject centred`. Never fake a product with an emoji or a stock-looking gradient blob.

Pattern note: every pattern below lists a composition sketch, proportions, type, depth, slots, anatomy, guardrails, domains, failure modes. Values are starting points; measure and adjust against the Brief.

---

## P1 staged-panel-on-backdrop

**Looks like**: a light application panel (about 80-86% of the canvas width, 75-80% of its height) floats on a saturated single-hue ground. The ground carries 3-5 oversized soft-edged organic shapes in a deeper shade of the same hue, cropped by the canvas edges, one small rounded square as a satellite. A promo card overlaps the panel's lower-right corner and bleeds outside it.

```
+--------------------------------------------------+  ground: saturated hue
|   (blob)                         (sq)            |
|   +--------------------------------------+       |
|   | rail | search ............. avatar    |       |
|   |      |------------------------------ |       |
|   | tree | quick-access tiles (5-6)      |       |
|   |      | table rows + avatar stacks    |  +-------+
|   +------|-------------------------------+--| promo |
|  (blob)                                     | card  |
+--------------------------------------------------+
```

**Proportions**: panel radius 14-20px; left rail 18-20% of panel; tiles 5-6 across, aspect about 1:0.85; table row height 48-56px; promo card 26-30% of panel width, overlapping panel by 25-35% of its own width and 40% of its height; panel margin from canvas 6-10% sides.
**Colour**: ground one hue at L 0.55-0.62, C 0.17-0.2 (a pure blue-class value, measured). Blobs 1 step deeper. Panel white to L 0.985 with cool tint. Text ink at L 0.25 tinted to ground hue. Only the primary button uses the ground hue.
**Type**: one UI family, 13-14px body, 11-12px meta, section titles 16-18px. No display face; the personality is in the staging.
**Depth**: panel `--sh-3`; promo card `--sh-3` plus 1px border at 6% ink so it separates from the panel; blobs flat, no shadow.
**Imagery**: promo card carries a flat illustration (top 55% of card, full bleed, clipped by card radius). Spec it as an SVG slot with shape vocabulary (circles, arches, a figure built from 4-6 primitives) in 4-5 palette colours; if unavailable, a geometric placeholder from the palette.
**Anatomy**: file-type tiles, each tinted one colour per type with a folded-corner glyph and a 3-letter label; avatar stack (24px circles, -8px overlap, 2px ground-colour ring, `+N` counter chip); tree with disclosure chevrons; storage meter in rail footer.

```css
.stage{background:var(--ground);min-height:100svh;position:relative;overflow:hidden;display:grid;place-items:center;padding:6vmin}
.panel{width:min(1120px,100%);background:#fbfcff;border-radius:var(--r-stage);box-shadow:var(--sh-3);position:relative}
.promo{position:absolute;right:-4%;bottom:-8%;width:28%;background:#fff;border-radius:var(--r-card);box-shadow:var(--sh-3)}
.avatars img{width:24px;height:24px;border-radius:50%;border:2px solid #fff;margin-left:-8px}
```

**Guardrails**: panel text meets AA on its own white; the promo card is dismissible and not the only route to upgrade; blobs `aria-hidden`; below 768px drop the stage: panel becomes full-bleed, promo becomes an inline card.
**Fits**: file managers, cloud storage, project tools, onboarding screenshots, landing-page product shots.
**Failure modes**: looks like a template when blobs are random (instead, make them cropped by edges and sized 25-45% of the canvas); a promo card with lorem; ground hue also used for every icon (loses accent meaning).

## P2 dark-glass-console

**Looks like**: deep navy ground (L 0.16-0.2, hue 255-270, chroma 0.04-0.07) with a faint large radial lift top-left. An icon rail on the left, a top filter bar, content in glass panels with 1px light borders, artwork cards in a grid, and neon blue (single electric accent) for the selected state. A sponsor or partner strip sits at the bottom.

```
+--+---------------------------------------------+
|ic| [search]  [chips: All | Genre | Platform] [av]|
|ic|----------------------------------------------|
|ic| featured banner (glass, art bleeding right)  |
|ic| [card][card][card][card][card]               |
|  | [card][card][card][card][card]               |
|  |---- partner strip (logos slots, 40% opacity) |
+--+---------------------------------------------+
```

**Proportions**: rail 64-72px wide, icons 24px in 44px targets; panel radius 16-20; card art ratio 3:4 or 16:9, caption block 56-64px; grid gap 16-20px; filter bar height 56px.
**Colour**: ground navy; panel fill white at 4-6% alpha; border white at 8-12%; text 92% white, meta 62%; accent one electric blue at L 0.65 C 0.2, used for selected nav, primary button, focus ring. Status colours (green, red) are desaturated and only for status.
**Type**: UI family, 14px body, 12px meta uppercase tracking 0.04em for chips, 22-28px section headings.
**Depth**: glass recipe `rgb(255 255 255/.05)`, `backdrop-filter: blur(20px) saturate(1.3)`, border `1px rgb(255 255 255/.1)`, inner top highlight `inset 0 1px 0 rgb(255 255 255/.08)`. Selected item: 2px accent ring + glow `0 0 24px rgb(accent/.35)` on that one card only.
**Imagery**: card artwork slots with real aspect boxes; placeholder is a dark gradient with title text, labelled.
**Anatomy**: icon rail with active indicator bar 3px on the left edge; chip filters with counts; artwork card (art, title, rating, platform glyphs, price chip); partner strip.

```css
.glass-d{background:rgb(255 255 255/.05);border:1px solid rgb(255 255 255/.1);box-shadow:inset 0 1px 0 rgb(255 255 255/.08);backdrop-filter:blur(20px) saturate(1.3);border-radius:18px}
.card[aria-selected=true]{outline:2px solid var(--accent);box-shadow:0 0 24px rgb(60 120 255/.35)}
```

**Guardrails**: measure white-on-navy meta text (62% white must still reach 4.5 on the glass over the lightest background area); focus ring distinct from selected ring (2px offset white); blur only on rail, filter bar and one featured panel, never on every card (cards use solid 6%-lift fill).
**Performance**: blurred panels over animated backgrounds are the worst case; keep the backdrop static.
**Fits**: game stores, streaming and media libraries, music, esports, creator consoles.
**Failure modes**: every card glowing; low-contrast grey meta text; glass over busy art makes labels unreadable (add a 40% navy scrim under text).

## P3 light-editor-workspace

**Looks like**: a light, calm editing app. Centre canvas with the artefact (video frame, page, slide) on a slightly darker neutral; a right inspector with grouped controls; floating popovers anchored to selection; a scene thumbnail strip at the bottom; one blue accent for selection and primary action.

```
+-----------------------------------------------------------+
| logo  File  Edit  | title ..............  [Share] [Export] |
+--+----------------------------------------+---------------+
|  |                                        | Inspector     |
|T |          canvas (artefact)             | [tabs]        |
|o |        +----------------+  (popover)   | Group: Layout |
|o |        |                |              | Group: Style  |
|l |        +----------------+              | Group: Motion |
|s |  [transport:  <  play  >   00:12/01:40]|               |
+--+----------------------------------------+---------------+
| scene thumbs: [1][2][3*][4][5][+]   zoom -----o---         |
+-----------------------------------------------------------+
```

**Proportions**: top bar 48-52px; tool rail 48px; inspector 288-320px; thumbnail strip 96-120px with 16:9 thumbs 120-160px wide, 8px gap; canvas margin at least 32px; popover radius 12 with `--sh-2`.
**Colour**: chrome L 0.985-0.97 neutral; canvas bed L 0.94; selected thumb 2px accent border + 4px accent-tint halo; accent blue chroma 0.17-0.2.
**Type**: one UI family, 12-13px inspector labels, 13-14px values, numeric fields tabular. Dense and quiet: this is the one showcase-adjacent pattern that stays near utility.
**Depth**: flat chrome separated by 1px borders; only popovers and the active selection lift.
**Anatomy**: scene thumbnail strip with index badge and duration; inspector with collapsible groups, segmented controls, scrubbable number inputs, colour swatch fields; floating selection toolbar 36px high with icon buttons.
**Guardrails**: all tools keyboard reachable; thumbnails have names for screen readers; selected state not colour-only (border + badge).
**Fits**: video/slide/design/page-builder editors, dashboard builders.
**Failure modes**: inspector with 40 undifferentiated controls (group them, 3 groups open at most); popovers covering the artefact; thumbnail strip as decoration without real frames (use real frame renders or labelled placeholders).

## P4 colour-flood-hero-with-cropped-wordmark

**Looks like**: the whole hero is one saturated colour (orange-red class, L 0.62-0.68, C 0.19-0.22). The brand wordmark in cream, set at 22-30vw, spans edge to edge and is cropped by the bottom or sides. A cut-out product photo is layered over the wordmark so the product sits in front of some letters and behind none. Slim nav on top, a small floating info card bottom-right, small CTA pills bottom-left.

```
+--------------------------------------------------+
| logo-mini   nav links          [bag] [heart] [av]|
|                                                  |
|            /product cut-out (centre, 60% h)\    |
| W  O  R  D  M  A  R  K   (cream, 26vw, cropped) |
| tagline + 2 pills              [info card]       |
+--------------------------------------------------+
```

**Layering order (back to front)**: flood ground, optional lighter diagonal wedge, wordmark (z1), product cut-out (z2), nav and cards (z3). The product overlaps the wordmark by 25-45% of the letter height.
**Proportions**: wordmark cap height 28-38% of hero height; product 55-70% of hero height, centred or 8% off-centre; info card 240-300px wide, radius 16.
**Colour**: ground saturated, wordmark cream at L 0.95 with 5% yellow (not pure white), nav and body copy cream; the product photo's own colours are neutral (black, grey) so the ground is the only saturation. Contrast cream on the ground measured: aim at 3+ for display, 4.5 for the small copy.
**Type**: display face heavy, tight tracking -0.03em, line-height 0.8; UI face for nav and copy 14-16px. Size ratio wordmark : body is 20:1 or more.
**Depth**: almost none. A contact shadow under the product `0 40px 40px -20px rgb(80 20 0/.45)` and a soft floor ellipse. Info card white with `--sh-2`.
**Imagery**: product cut-out slot, PNG/WebP with alpha, 1600px, subject centred, shadow baked off. If no photo exists, placeholder silhouette outline in a darker ground tone with caption; never a fake product.

```css
.hero{background:var(--flood);min-height:100svh;position:relative;overflow:hidden}
.mark{position:absolute;inset-inline:0;bottom:-4vw;text-align:center;font:900 clamp(6rem,26vw,28rem)/.8 var(--display);letter-spacing:-.03em;color:var(--cream);white-space:nowrap;user-select:none}
.prod{position:absolute;left:50%;top:6%;height:70%;translate:-50% 0;filter:drop-shadow(0 30px 30px rgb(80 20 0/.35))}
```

**Guardrails**: the wordmark is real text (`<h1>` or `aria-hidden` duplicate plus visible name) so it indexes; crop so the name stays recognisable (crop at most 12% of letter height); decorative duplicates `aria-hidden`; `drop-shadow` on one image only; on mobile the wordmark goes to 24vw on two lines and the product drops to 50% height.
**Fits**: e-commerce campaigns, bikes/sneakers/audio, food and beverage launches, event pages.
**Failure modes**: product photo with a white box; wordmark so cropped it reads as noise; flood hue plus a second flood hue; cream on yellow-orange failing contrast.

## P5 black-stage-metallic-wordmark

**Looks like**: pure near-black stage (L 0.12-0.15). Giant wordmark with a vertical metallic gradient (white to mid-grey to near-black or silver to blue-grey) at 18-24vw. A tilted device mockup (rotateX 8-14deg, rotateZ -4deg) floats in front with a faint rim light. Accents: electric blue and one lime for the single call to action or status dot.

```
+--------------------------------------------------+
| nav (tiny, left)                    [lime CTA]   |
|   ____ giant metallic wordmark ______________    |
|          /  tilted device mockup  /              |
|  tagline small              scroll hint          |
+--------------------------------------------------+
```

**Colour relationships**: ground near-black; wordmark gradient within one neutral family; electric blue only for edge-light and selection; lime only for one action (never both accents at the same weight).
**Type**: display grotesk or wide face for the wordmark, a neutral UI face 14-16px for everything else; ratio display : body at least 12:1.
**Depth**: rim light by 1px inset border `rgb(255 255 255/.18)` on the device, top-edge gradient highlight, floor reflection as a masked flipped copy at 12% opacity (optional; skip on mobile).
**Imagery**: device mockup slot: real product screenshot inside a CSS device frame (radius 28, bezel 10px, `#0b0b0c`). Spec the screenshot as the real product UI.

```css
.wm{font:800 clamp(5rem,20vw,20rem)/.85 var(--display);letter-spacing:-.04em;background:linear-gradient(180deg,#fff 10%,#9aa3b2 55%,#2a2f3a 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.device{transform:perspective(1400px) rotateX(10deg) rotateZ(-4deg);transform-style:preserve-3d;border-radius:28px;box-shadow:0 60px 80px -30px rgb(0 0 0/.8),inset 0 0 0 1px rgb(255 255 255/.14)}
@media (prefers-reduced-motion:reduce){.device{transition:none}}
```

**Guardrails**: gradient text fallback `color` set for forced-colors; real `<h1>`; tilt is static or pointer-driven only when motion is allowed; wordmark gradient bottom stop still at least 3:1 against the stage (measure).
**Fits**: AI products, developer tools, hardware, studios, agency portfolios.
**Failure modes**: purple-to-pink gradient everywhere (reads as default AI template); mockup showing lorem; wordmark gradient dissolving into the background so the name is unreadable.

## P6 cinematic-glow-portrait-hero

**Looks like**: deep warm-dark ground with one large radial glow (red-orange to amber) behind a cut-out portrait. A giant white wordmark is partly hidden behind the portrait's shoulders and head. Small glass pills (nav, availability, location) float at the edges.

```
+--------------------------------------------------+
| (pill) name/role        (pill) menu   (pill) CTA |
|      WORD|MARK behind  [  portrait  ]  WORDMARK  |
|          |             [  cut-out   ]            |
| small intro copy                  (pill) scroll  |
+--------------------------------------------------+
```

**Layering**: ground, glow (radial, 60-80vmin, centred behind the head), wordmark (z1), portrait (z2, bottom-anchored), pills (z3).
**Colour**: ground L 0.14 hue 30 chroma 0.04; glow centre L 0.55 C 0.2 hue 35 fading to transparent at 70%; wordmark white at 92-100%; pills `rgb(255 255 255/.12)` with blur 14px.
**Type**: wordmark 20-26vw heavy; pill text 12-13px, uppercase tracking 0.06em.
**Imagery**: portrait slot: real photograph of the person, cut out with a clean edge, warm rim light matched to the glow direction. Honest placeholder: neutral silhouette frame with caption "Portrait slot, 1400x1800, transparent PNG/WebP, head at 38% from top". Never AI-generated faces implying a real person.
**Guardrails**: glow is one radial gradient (no `filter: blur`); pills over the glow measured: text on the 12% white pill over the brightest glow area; reduced-motion removes glow pulse; portrait gets descriptive `alt`.
**Fits**: portfolios, photographers, film and music, personal brand and speaker pages.
**Failure modes**: wordmark fully hidden; glow also on pills and cards; portrait edge halos from bad cut-outs.

## P7 tilted-card-stack

**Looks like**: 3-5 testimonial or feature cards fanned like a hand of cards, each rotated -8 to +8 degrees, in a mix of white, black and brand blue. Overlaps 15-30%. Each card carries a quote, avatar and role.

```
        +------+
   +----|  b   |----+
   | w  |  l   | bl |
   |    +------+    |
   +--(-6deg)(+5deg)+
```

**Proportions**: card 300-360 x 200-260, radius 20-28; rotation steps of 3-5 degrees alternating; z-index by reading order so the first quote is on top; offset translateY 0/12/-8px.
**Colour**: white card (ink text), black card (white text), blue card (white text, measured AA); never three accent colours.
**Type**: quote 18-22px display face weight 500; name 14px 600; role 12px 70% opacity (measured on each colour).
**Depth**: `--sh-2`; hover lifts and straightens the card (rotate 0, translateY -8px, 200ms).
**Anatomy**: quote, avatar 36px, name, role, optional metric chip.

```css
.stack{display:flex;justify-content:center}
.stack>*{width:320px;margin-inline:-28px;border-radius:24px;transition:transform .25s}
.stack>:nth-child(odd){rotate:-5deg}.stack>:nth-child(even){rotate:4deg;translate:0 14px}
.stack>:hover,.stack>:focus-within{rotate:0deg;translate:0 -8px;z-index:2}
@media (max-width:767px){.stack{flex-direction:column;align-items:center}.stack>*{margin:-18px 0}}
@media (prefers-reduced-motion:reduce){.stack>*{transition:none}}
```

**Guardrails**: cards keep reading order in the DOM; rotated text still at least 14px; no content hidden by overlap (overlap only padding area); real quotes with attributable real people or labelled as sample.
**Fits**: testimonials, case-study highlights, team and feature recaps.
**Failure modes**: invented testimonials passed off as real; rotation so heavy text becomes hard to read; overlap clipping names.

## P8 bento-info-tiles

**Looks like**: a 12-column or 4x3 grid of tiles with unequal spans, each tile one idea: a role, a scope, a year, a metric, a stack, an image. Mixed fills: one dark, one brand colour, the rest lifted neutral. Tiles carry label top-left, value large, supporting line small.

```
+-----------+-----------+-------+
| ROLE      | SCOPE     | YEAR  |
| Lead      | 3 products| 2025  |
+-----------+---+-------+-------+
| image 2x2     | metric| stack |
|               |  +34% | chips |
+---------------+-------+-------+
```

**Proportions**: gap 12-16px; radius 20-24; padding 20-24; span ratios 1:1, 2:1, 2:2; tile min height 140px; at most 6-8 tiles.
**Colour**: one dark tile, one accent tile, the rest neutral; accent tile text measured.
**Type**: label 11-12px uppercase tracking 0.08em at 60% ink; value 32-56px display; support 14px.
**Depth**: flat fills with 1px border; no shadows (bento reads through shape rhythm). Optional single tile with internal highlight.
**Anatomy**: label, value, delta chip, tiny sparkline (inline SVG), image tile with caption.

```css
.bento{display:grid;grid-template-columns:repeat(12,1fr);gap:14px}
.t{border-radius:22px;padding:22px;background:var(--tile)}
.t.w4{grid-column:span 4}.t.w6{grid-column:span 6}.t.h2{grid-row:span 2}
@media (max-width:767px){.bento{grid-template-columns:repeat(2,1fr)}.t.w4,.t.w6{grid-column:span 2}}
```

**Guardrails**: each tile readable alone; DOM order matches visual priority; numbers are real (project facts), tile order not decorative.
**Fits**: case-study headers, product feature summaries, profile and about pages, dashboard summaries.
**Failure modes**: all tiles same weight; tile content filler; decorative icons in every tile.

## P9 illustrated-sports-or-stats

**Looks like**: a dashboard where a large illustrated or photographic element carries the topic (a court, pitch, track, body, map) with data overlaid as annotated callouts, alongside a column of stat cards (match record, speed, streak) and a schedule list. Warm or sporty single-hue ground with one contrast accent.

```
+----------------+---------------------------+
| player card    |   illustrated court       |
| (stat rings)   |   + callout pins (3)      |
|----------------|---------------------------|
| upcoming list  |  trend chart | h2h bars   |
+----------------+---------------------------+
```

**Proportions**: illustration 50-60% of width, aspect 4:3; callout pins 28px with leader lines 1px; stat cards radius 18; rings 72-96px stroke 8.
**Colour**: one ground tint (court green or clay) at low chroma for the surface, white cards, one accent for the leading player or team, a second neutral for the opponent.
**Type**: display face for scores (tabular, 40-64px), UI face for the rest.
**Imagery**: inline SVG court or field as base shape set; player or athlete imagery from user-supplied rights-cleared photos only.
**Anatomy**: score header, ring gauge, h2h comparative bars, form strip (W/L dots with letters, not colour alone), fixture list, heat or shot map.

```css
.pin{position:absolute;inline-size:28px;block-size:28px;border-radius:50%;background:var(--accent);color:#fff;display:grid;place-items:center;font:600 12px var(--ui);box-shadow:0 0 0 4px rgb(255 255 255/.7)}
```

**Guardrails**: charts have text alternatives and tabular figures; W/L uses letter + colour; illustration is `role="img"` with summary alt; callouts reachable by keyboard.
**Fits**: sports club apps, fitness and coaching, esports stats, learning-progress dashboards.
**Failure modes**: illustration larger than the data; fake player photos; unlabeled rings.

## P10 crypto-glow-dashboard

**Looks like**: near-black ground with deep blue-violet tint, translucent cards with large corner radii, one price/portfolio hero card with a glow behind a 3D coin or gradient orb, line charts with a gradient area fill, green/red deltas kept desaturated, a compact order/transaction table.

```
+------+-------------------------------------+
| nav  | [portfolio hero: value, delta, orb] |
|      | [chart ~~~~~~~~~~ range chips]      |
|      | [watchlist] [orders table]          |
+------+-------------------------------------+
```

**Proportions**: card radius 20-24; chart height 220-280px; hero card 1.6x the width of side cards; table row 44px.
**Colour**: ground L 0.13 hue 270; one glow hue (violet or blue) behind the hero object only; chart stroke 2px accent, area fill from accent 28% to 0%; delta up/down use green/red at L 0.75 C 0.14 with arrow glyphs.
**Type**: tabular numerals mandatory, value 36-48px display, labels 12px 60%.
**Depth**: glass `rgb(255 255 255/.05)`, blur 16px, border 10% white; glow `radial-gradient` behind the orb, 70vmin, static.
**Imagery**: 3D object slot (coin/orb) as a transparent WebP render, or CSS-only sphere (radial gradients) as honest placeholder.
**Guardrails**: do not animate price tickers continuously (`aria-live` polite and throttled, motion off under reduced-motion); risk and fee disclosures stay readable (not low-contrast legal grey); never hide loss states in a pretty chart.
**Performance**: a single glow, a single blurred layer; chart as SVG, not canvas with blur filters.
**Fits**: crypto, trading, fintech showcase pages, web3 wallets, DeFi analytics.
**Failure modes**: neon on every number; green/red only distinguishing gain and loss; the glow dominating over the portfolio value.

---

## Figma dashboard categories to patterns

| Category | Pattern | Layout skeleton | Data widgets needed |
|---|---|---|---|
| UI kit with widgets | P8 + utility cards | 12-col grid of widget tiles | KPI, list, calendar, progress, chart, avatar group, toggle row |
| Complex admin (Purity-style) | utility base + P1 touches | rail + header + 12-col content | KPI strip, area chart, bar chart, project table, orders feed, team list |
| Dark skeuomorphic (Vision-style) | P2 with soft inner shadows | rail + glass cards over dark gradient | radial gauge, mini line, usage meter, device status, schedule |
| Simple chart dashboard | utility | header + 3 KPI + 2 charts | line, bar, donut, legend, range selector |
| SaaS sales | utility + P8 | KPI row + funnel + table | revenue line, funnel, pipeline stages, top accounts, quota ring |
| Power BI logistics / finance | utility dense | filter bar + tiled visuals | map, Sankey/stacked bar, matrix table, variance, slicers, KPI cards with target |
| Sports (tennis) illustrative | P9 | illustration centre + stat columns | scoreboard, h2h bars, form strip, schedule, shot map |
| Daily expenses | utility + P8 | month header + category tiles + list | category donut, daily bars, budget meter, transaction list with add action |
| Admin light + dark | utility, tokens in both themes | rail + topbar + content | same widgets, theme parity verified by contrast in both |
| CRM customer list | utility | filter bar + table + side detail | table with sort/filter, status chip, owner avatar, activity timeline, bulk actions |
| Crypto dark glow and blur | P10 | hero + chart + table | price chart, portfolio donut, watchlist, orders, fear/greed gauge |
| Dashboard builder | P3 | canvas grid + inspector + widget palette | draggable widget tiles, data source picker, layout presets, preview |
| Analytics | utility + P1 for the public/demo view | KPI strip + trend + breakdown | time series, cohort grid, funnel, top pages table, segment chips |
| Healthcare | utility with calm showcase touches | patient header + vitals tiles + timeline | vitals tiles, appointment list, medication table, trend sparkline, alerts |
| Car rental with live tracking | P1 or P2 + map | map hero + vehicle card + booking panel | live map pin, ETA, battery/fuel, route, price breakdown, availability calendar |

## Pick-a-pattern checklist

1. Which register, given the user and the reference? Write it down.
2. Which one signature device? (stage, wordmark, glow object, tilt stack)
3. Which one gradient family and one glow source?
4. Which real imagery slots exist and who supplies them?
5. Which blur layers does mobile keep?
6. Run `color.py contrast` on every text pair; run `render.py --greyscale --squint`.
