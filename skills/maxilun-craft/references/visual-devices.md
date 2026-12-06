# Visual Devices: Structures a Screen Can Be Built Around (on demand)

Loaded from `../SKILL.md` when the Brief's Direction names devices, or when a draft looks like the last one you built. A visual device is a physical or cultural object whose structure the screen borrows: a ledger's rules, a ticket's perforation, a wayfinding sign's bands. It is not a texture laid over a template. It decides where lines run, how blocks are cut, and what the numbers and labels sit on.

`scripts/directions.json` pairs devices with topology, palette and type; `scripts/direction.py` picks candidates. Every device id used there is defined here.

## Rules of use

1. **One primary device, at most two supporting.** The primary one sets structure (grid, rules, block cuts). Supporting ones set surface detail or accents. Three is the ceiling for one screen.
2. **Spend it on structure.** If deleting the device leaves the layout unchanged, it was decoration. A ledger device means the content is on rules; a ticket device means the content is cut into stubs.
3. **Never with** lists below are binding. Two devices that each claim the line system, the paper, or the adhesive metaphor make noise.
4. **Content first.** A device never reduces contrast below 4.5:1 for text or 3:1 for UI, never sits under running text as a pattern, and never carries meaning alone.
5. **Colours come from tokens.** Snippets use `var(--ink)`, `var(--paper)`, `var(--rule)`, `var(--accent)`, `var(--accent-2)`. Declare them in the token block; no stray literals.
6. **Responsive**: devices must survive 360px. Remove the decoration first (marginalia, perforation cut-outs, large pattern), keep the structure (rules, labels).
7. **Reduced motion**: devices are static by default. Where a snippet animates, wrap it in `@media (prefers-reduced-motion: no-preference)`.

## Index

| Id | Idea in four words | Fits |
|---|---|---|
| `ledger-rules` | numbers live on rules | finance, cooperative, admin |
| `ruled-paper` | writing lines as grid | school, notes, journal |
| `rubber-stamp` | inked status mark | approval, archive, government |
| `seal-mark` | roundel of authority | certificates, official records |
| `specimen-sheet` | type shown as object | typography, catalogue, studio |
| `giant-numerals` | numbers as architecture | KPI, queue, stats |
| `contour-lines` | terrain as line texture | agriculture, outdoors, logistics |
| `halftone-dots` | dot-screen print tone | editorial, music, culture |
| `riso-duotone` | two-ink overprint | zine, event, community |
| `ticket-stub` | tear-off stub | events, transport, access |
| `index-card-stack` | cards in a drawer | library, research, archive |
| `tab-dividers` | folder tab navigation | records, manuals, multi-section |
| `map-grid-coords` | lettered grid, coordinates | maps, field work, travel |
| `label-tape` | printed strip labels | warehouse, craft, inventory |
| `sticker-sheet` | die-cut sticker set | retail, packaging, youth |
| `blueprint-lines` | drafting drawing | engineering, construction, hardware |
| `tenun-repeat` | woven stepped geometry | craft, culture, tourism |
| `wayfinding-signage` | sign bands, arrows | transport, hospital, campus |
| `thermal-receipt` | narrow printed slip | POS, orders, payments |
| `staff-lines-timeline` | parallel lines, events on them | history, music, records |
| `cropped-photo-slot` | oversized cropped image | gallery, hospitality, story |
| `split-poster-blocks` | two-colour poster cuts | campaign, product, KPI |
| `cut-paper-collage` | overlapping cut shapes | creative, kids, community |
| `terminal-log` | monospaced log texture | developer, ops, security |
| `margin-notes` | marginalia column | docs, reports, teaching |
| `dot-matrix-display` | lit-cell display | queues, status, transit |
| `ruler-scale` | measured tick scales | health, science, design tools |
| `marquee-ticker` | scrolling notice band | bulletins, markets, events |
| `awning-stripes` | striped shop canopy | food, retail, market |
| `form-boxes` | boxed form fields | registration, health, tax |
| `pinboard` | notices pinned on cork | community, school, village |
| `dial-gauges` | needle and arc readouts | monitoring, fleet, energy |
| `cropped-glyph` | letter cropped as shape | event, brand, poster |
| `spine-index` | rotated side index rail | long documents, archives |

---
| `staged-backdrop-blobs` | soft colour fields behind | showcase hero, creative tools, community |
| `file-type-icons` | typed file glyph chips | editors, storage, collaboration tools |
| `avatar-stack` | overlapping people marks | teams, community, social proof |
| `icon-rail-console` | slim icon-only side rail | tools, consoles, gaming, media apps |
| `glass-panel-layers` | translucent stacked panels | media consoles, dashboards as product, crypto |
| `chip-labels` | small capsule tags | showcase pages, filters, status |
| `inspector-panel` | property side panel | editors, builders, design tools |
| `thumbnail-scene-strip` | timeline of small frames | video and presentation editors, storyboards |
| `oversize-wordmark-crop` | giant cropped brand word | brand sites, launches, campaigns |
| `product-cutout-slot` | isolated product image slot | retail, hardware, brand launches |
| `metallic-type-gradient` | metal-sheen display type | luxury, automotive, premium launches |
| `glow-spotlight` | one lit focal area | dark showcase, cinema, gaming |
| `tilted-card-stack` | slightly rotated card pile | showcase, portfolio, community |
| `bento-info-tiles` | unequal tile grid | product overviews, feature maps |
| `illustration-promo-card` | drawn promo tile | promotions, games, community offers |

## Catalogue

### `ledger-rules`
- **Idea:** Content is posted on horizontal rules with a heavy top rule, a double total rule, and right-aligned tabular figures; columns are separated by hairlines, not boxes.
- **Fits:** finance, koperasi, bookkeeping, inventory, admin, audit trails.
- **Build:**
  ```css
  .ledger{font-variant-numeric:tabular-nums}
  .ledger .row{display:grid;grid-template-columns:1fr auto auto;gap:var(--space-4);
    padding:var(--space-2) 0;border-bottom:1px solid var(--rule)}
  .ledger .head{border-bottom:2px solid var(--ink)}
  .ledger .total{border-top:3px double var(--ink);font-weight:600}
  ```
- **Never with:** `ruled-paper`, `form-boxes`, `halftone-dots`, `dot-matrix-display`, `sticker-sheet`, `staff-lines-timeline`, `cut-paper-collage` (competing line systems or incompatible calm).
- **Failure:** Becomes a spreadsheet with a serif. Fix by giving the Spotlight number its own large row above the rules, and by limiting columns to what the Job reads.

### `ruled-paper`
- **Idea:** The page is notebook paper: evenly spaced baselines, a vertical margin line, text sitting on the lines.
- **Fits:** school, journal, lesson plans, personal notes, writing tools.
- **Build:**
  ```css
  .paper{--lh:32px;line-height:var(--lh);background:var(--paper)
    repeating-linear-gradient(to bottom,transparent 0 calc(var(--lh) - 1px),var(--rule) 0 var(--lh));
    background-attachment:local;padding-left:var(--space-12);position:relative}
  .paper::before{content:"";position:absolute;inset:0 auto 0 var(--space-8);width:1px;background:var(--accent)}
  ```
- **Never with:** `ledger-rules`, `staff-lines-timeline`, `blueprint-lines`, `map-grid-coords` (line grids that fight).
- **Failure:** Line height drifts from text size, so words float between lines. Set `--lh` as a multiple of the body size and keep every block on it.

### `rubber-stamp`
- **Idea:** Status is an inked impression: rotated slightly, imperfect edge, uppercase word in a box, always carrying a date. It marks a state the user or an officer applied.
- **Fits:** approvals, archive, paid/void/received, government, permit status.
- **Build:**
  ```css
  .stamp{display:inline-block;padding:var(--space-1) var(--space-3);border:3px solid var(--accent);
    color:var(--accent);font:700 var(--text-sm)/1 var(--font-mono);letter-spacing:.08em;
    transform:rotate(-4deg);filter:url(#rough);mix-blend-mode:multiply;border-radius:2px}
  ```
  ```html
  <svg width="0" height="0"><filter id="rough"><feTurbulence baseFrequency=".9" numOctaves="2"/>
  <feDisplacementMap in="SourceGraphic" scale="1.6"/></filter></svg>
  ```
- **Never with:** `seal-mark`, `sticker-sheet`, `terminal-log`, `label-tape` (two authority or adhesive marks).
- **Failure:** Stamps everywhere, so none means anything. Use at most one per record, only for a real state, with the state's date next to it.

### `seal-mark`
- **Idea:** A circular roundel with text on a path and a centre mark identifies the issuer of a document. It anchors a masthead or certificate.
- **Fits:** certificates, official records, institutions, credentials.
- **Build:**
  ```html
  <svg viewBox="0 0 120 120" role="img" aria-label="Segel instansi (contoh)">
   <circle cx="60" cy="60" r="56" fill="none" stroke="currentColor" stroke-width="2"/>
   <circle cx="60" cy="60" r="38" fill="none" stroke="currentColor" stroke-width="1"/>
   <path id="arc" d="M18 60a42 42 0 0 1 84 0" fill="none"/>
   <text font-size="9" letter-spacing="2"><textPath href="#arc" startOffset="50%" text-anchor="middle">NAMA INSTANSI</textPath></text>
   <path d="M60 44l5 10 11 1-8 8 2 11-10-6-10 6 2-11-8-8 11-1z" fill="currentColor"/></svg>
  ```
- **Never with:** `rubber-stamp`, `sticker-sheet`, `cut-paper-collage`.
- **Failure:** Passing off a placeholder as a real emblem. Label it as sample ("contoh") and never draw a national or government emblem; the client supplies the real file.

### `specimen-sheet`
- **Idea:** Typefaces are shown as specimens: the alphabet at large size, weights in a column, sizes on a ladder, annotated with measurements in small mono.
- **Fits:** type foundries, design studios, catalogues, brand guidelines, portfolios.
- **Build:**
  ```css
  .spec{display:grid;grid-template-columns:12ch 1fr;border-top:2px solid var(--ink)}
  .spec dt{font:var(--text-xs)/1.4 var(--font-mono);padding:var(--space-2) 0;border-bottom:1px solid var(--rule)}
  .spec dd{margin:0;font-size:var(--text-display);line-height:1;border-bottom:1px solid var(--rule)}
  ```
- **Never with:** `cropped-glyph`, `giant-numerals`, `marquee-ticker` (type-as-image already claimed).
- **Failure:** Specimens of a face the product does not use. Show only the faces in the Brief and real content strings, not lorem.

### `giant-numerals`
- **Idea:** One or two numerals at poster scale form the page's architecture: they set the column, the baseline, and the reading order. Detail lives in small text hanging from them.
- **Fits:** KPI summaries, queue numbers, scoreboards, countdowns, reports.
- **Build:**
  ```css
  .giant{font:700 var(--text-display)/.8 var(--font-display);font-variant-numeric:tabular-nums;
    letter-spacing:-.04em}
  .giant+.unit{font:var(--text-sm)/1.3 var(--font-body);color:var(--ink-2);max-width:24ch}
  ```
  Declare `--text-display` as the single off-scale size (clamp to the viewport).
- **Never with:** `specimen-sheet`, `cropped-glyph`, `dial-gauges` (competing for number attention).
- **Failure:** Three giant numbers equal in weight, which is a metric strip again. One numeral dominates; the others are at body scale.

### `contour-lines`
- **Idea:** Concentric, uneven closed lines read as terrain; they sit behind or beside content as a field, thinning to nothing near text.
- **Fits:** agriculture, plantations, outdoor, tourism, logistics, environment.
- **Build:** one closed path, many scaled copies around the same centre.
  ```html
  <svg viewBox="0 0 200 120" aria-hidden="true" fill="none" stroke="var(--rule)">
   <defs><path id="c" d="M20 60C20 30 60 10 100 24S180 60 150 96 50 112 20 60Z"/></defs>
   <use href="#c" style="transform:translate(100px,60px) scale(1) translate(-100px,-60px)"/>
   <use href="#c" style="transform:translate(100px,60px) scale(.82) translate(-100px,-60px)"/>
   <use href="#c" style="transform:translate(100px,60px) scale(.64) translate(-100px,-60px)"/>
   <use href="#c" style="transform:translate(100px,60px) scale(.46) translate(-100px,-60px)"/></svg>
  ```
  Vary the stroke width every fifth line; generate 8 to 14 copies with a small deterministic jitter if the surface is large.
- **Never with:** `blueprint-lines`, `halftone-dots`, `tenun-repeat` (pattern against pattern).
- **Failure:** A generic wavy-line wallpaper. Contours must look like a place: tie the highest ring to a real point (a farm, a branch, a plot id) and label elevation or plot values.

### `halftone-dots`
- **Idea:** Tone is expressed by dot size on a regular screen, so photos and flat blocks carry a printed grain.
- **Fits:** editorial, music, culture, zines, campaign visuals.
- **Build:** flat tone: `background:radial-gradient(circle,var(--ink) 28%,transparent 30%) 0 0/6px 6px`. Graded tone: an SVG `<pattern>` of rows with radii 0.6, 1, 1.4, 1.8 laid as a mask over the block (`mask-image:url(#...)` or an inline `<mask>`).
- **Never with:** `contour-lines`, `dot-matrix-display`, `ledger-rules`, `tenun-repeat`.
- **Failure:** Dot pitch moire at some zoom levels, or dots under body text. Keep text on a flat knockout and test at 100% and 200%.

### `riso-duotone`
- **Idea:** Everything is printed in two inks that overprint; blends produce a third colour, with slight misregistration and grain.
- **Fits:** zines, events, community orgs, cultural programmes, music, campaigns.
- **Build:**
  ```css
  .riso{isolation:isolate}
  .riso .ink-a{color:var(--accent)} .riso .ink-b{color:var(--accent-2);transform:translate(1.5px,-1px)}
  .riso .ink-a,.riso .ink-b{mix-blend-mode:multiply}
  ```
  Grain: `<filter id="g"><feTurbulence baseFrequency=".8" numOctaves="2"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .08 0"/></filter>` on a full-size rect at low opacity. Photos: `filter:grayscale(1) contrast(1.15)` under the blend.
- **Never with:** `terminal-log`, `dial-gauges`, `blueprint-lines`.
- **Failure:** The overprint colour fails contrast or turns muddy. Choose inks whose multiplied result still reads, and set body text in plain `var(--ink)` rather than in an ink layer.

### `ticket-stub`
- **Idea:** A unit of content is a ticket: a main body, a perforated line, and a stub holding the identifier, seat, or time. Perforation is the cut between "what it is" and "how you use it".
- **Fits:** events, transport, bookings, access passes, coupons, raffles.
- **Build:**
  ```css
  .ticket{display:grid;grid-template-columns:1fr 9rem;background:var(--paper);
    -webkit-mask:radial-gradient(circle 8px at calc(100% - 9rem) 0,transparent 98%,#000) top/100% 51% no-repeat,
                 radial-gradient(circle 8px at calc(100% - 9rem) 100%,transparent 98%,#000) bottom/100% 51% no-repeat;
    mask-composite:add}
  .ticket .stub{border-left:2px dashed var(--rule);padding:var(--space-4)}
  ```
- **Never with:** `thermal-receipt`, `index-card-stack`, `pinboard` (two slip metaphors).
- **Failure:** Every card is a ticket. Reserve the shape for things that are redeemed, attended, or boarded; list pages of ordinary records need a different structure.

### `index-card-stack`
- **Idea:** Records are index cards: fixed size, a ruled top line for the title, a coloured edge by category, stacked with a visible offset so depth shows quantity.
- **Fits:** libraries, research notes, archives, knowledge bases, glossaries, museums.
- **Build:**
  ```css
  .card{aspect-ratio:5/3;background:var(--paper);border:1px solid var(--rule);
    border-top:3px solid var(--cat,var(--accent));padding:var(--space-4)}
  .stack .card+.card{margin-top:calc(var(--space-6) * -1);box-shadow:0 -1px 0 var(--rule)}
  ```
- **Never with:** `ticket-stub`, `pinboard`, `cut-paper-collage`, `sticker-sheet`.
- **Failure:** Stacked cards hide the data the user needs. The visible strip of each card must carry its title and one key field; reveal the rest on selection.

### `tab-dividers`
- **Idea:** Navigation is the tab edge of a binder: tabs sit on the top or side edge, the active tab joins the page, inactive ones stay behind.
- **Fits:** records, manuals, case files, multi-section reports, settings of a document.
- **Build:**
  ```css
  .tabs{display:flex;gap:2px;border-bottom:1px solid var(--rule)}
  .tabs [role=tab]{padding:var(--space-2) var(--space-4);border:1px solid var(--rule);border-bottom:0;
    border-radius:var(--radius) var(--radius) 0 0;background:var(--surface-2)}
  .tabs [aria-selected=true]{background:var(--paper);margin-bottom:-1px}
  ```
- **Never with:** `pinboard`, `marquee-ticker`, `spine-index` (two navigation rails).
- **Failure:** More than six tabs, or tab labels truncating. Past six, switch to a list or index.

### `map-grid-coords`
- **Idea:** The surface carries a lettered column, numbered row reference grid; items cite coordinates (C4) and the legend sits in a corner like a printed map sheet.
- **Fits:** maps, field surveys, travel guides, logistics, real estate, games.
- **Build:**
  ```css
  .grid{--cell:96px;background:
    repeating-linear-gradient(to right,var(--rule) 0 1px,transparent 1px var(--cell)),
    repeating-linear-gradient(to bottom,var(--rule) 0 1px,transparent 1px var(--cell))}
  .coord{font:var(--text-xs)/1 var(--font-mono);color:var(--ink-2)}
  ```
  Column labels A, B, C along the top and row numbers along the left via generated `<span>`s; marker pins are inline SVG.
- **Never with:** `ruled-paper`, `blueprint-lines` (a second grid). contour lines may share the surface only as map content under the graticule.
- **Failure:** A grid with no data on it. Every cell reference must resolve to something selectable.

### `label-tape`
- **Idea:** Short strips of embossed or printed tape label things: a bold mono label in sentence case on a tinted strip with a small notch, used for categories, bin ids, and states.
- **Fits:** warehouse, inventory, craft shops, workshops, pantries, laboratories.
- **Build:**
  ```css
  .tape{display:inline-block;padding:var(--space-1) var(--space-3);background:var(--accent);color:var(--on-accent);
    font:600 var(--text-sm)/1.2 var(--font-mono);clip-path:polygon(0 0,calc(100% - 6px) 0,100% 50%,calc(100% - 6px) 100%,0 100%)}
  ```
- **Never with:** `sticker-sheet`, `rubber-stamp` (competing label/adhesive languages).
- **Failure:** Tape everywhere reads as pills (`CMP-022`). Use it only for identifiers that exist on a physical item, one per object.

### `sticker-sheet`
- **Idea:** Items are die-cut stickers with a white border, slight rotation and a flat fill, arranged as a sheet; shapes come from the product, not from decoration.
- **Fits:** retail, packaging, youth brands, merchandise, loyalty programmes, communities.
- **Build:**
  ```css
  .sticker{background:var(--accent);color:var(--on-accent);padding:var(--space-3) var(--space-5);
    border-radius:var(--radius-lg);outline:var(--space-1) solid var(--paper);transform:rotate(var(--tilt,-3deg));
    box-shadow:0 1px 0 var(--ink)}
  ```
  Vary `--tilt` per item from a fixed list (-4, -2, 1, 3 degrees) so it is deterministic.
- **Never with:** `label-tape`, `seal-mark`, `rubber-stamp`, `ledger-rules`.
- **Failure:** Rotation harms scanning and text blur. Rotate the shape, keep the text upright or rotated by 3 degrees at most, and never stick over data.

### `blueprint-lines`
- **Idea:** The surface is a drafting sheet: thin uniform strokes, dimension lines with arrowheads, a title block in a corner, and numbered callouts. Objects are drawn, not photographed.
- **Fits:** engineering, construction, hardware, IoT, manufacturing, architecture.
- **Build:**
  ```html
  <svg viewBox="0 0 240 140" fill="none" stroke="var(--ink)" stroke-width="1" aria-hidden="true">
   <rect x="40" y="30" width="120" height="70"/><path d="M40 112h120M40 108v8M160 108v8" />
   <path d="M170 30v70M166 30h8M166 100h8"/><text x="94" y="124" font-size="8" fill="var(--ink)" stroke="none">120</text></svg>
  ```
  Title block: a bordered grid at bottom right with Project, Sheet, Rev, Date fields.
- **Never with:** `ruled-paper`, `contour-lines`, `map-grid-coords`, `cut-paper-collage`, `riso-duotone`.
- **Failure:** The dark-blue-with-white-lines costume. The device is the line discipline (one stroke weight, dimensioning, a title block), not a colour; a blueprint can be ink on paper.

### `tenun-repeat`
- **Idea:** A woven-cloth-inspired band built from generic stepped diamonds, chevrons and bars, used as a border, header band, or divider, never as wallpaper.
- **Fits:** craft, culture, museums, tourism, fashion, regional cooperatives, UMKM crafts.
- **Build:**
  ```html
  <svg width="100%" height="24" aria-hidden="true"><defs>
   <pattern id="t" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M12 2l10 10-10 10L2 12z" fill="none" stroke="var(--accent)" stroke-width="2"/>
    <path d="M12 8l4 4-4 4-4-4z" fill="var(--accent-2)"/></pattern></defs>
   <rect width="100%" height="24" fill="url(#t)"/></svg>
  ```
  Alternate bands of different height (2px rule, 24px pattern, 2px rule) to feel woven.
- **Cultural care:** use only generic geometry. Do not reproduce a named regional motif, a ceremonial or sacred pattern, or a specific community's design unless the Brief supplies provenance and permission; if the product is about a specific cloth, the client supplies the reference and credits its makers in content.
- **Never with:** `halftone-dots`, `contour-lines`, `awning-stripes`, `staff-lines-timeline`, `dial-gauges`.
- **Failure:** Pattern behind text, or one generic band standing in for "Indonesia". Keep it to a single band per screen and keep it away from copy.

### `wayfinding-signage`
- **Idea:** Content is sorted like a sign system: a solid band per destination or category, a large pictogram-free label, an arrow, a number. The reading order is a route.
- **Fits:** transport, stations, hospitals, campuses, malls, parking, directory pages.
- **Build:**
  ```css
  .sign{display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:var(--space-4);
    background:var(--sign-bg);color:var(--sign-fg);padding:var(--space-4) var(--space-6);border-radius:var(--radius)}
  .sign .num{font:700 var(--text-2xl)/1 var(--font-display)}
  .sign + .sign{margin-top:var(--space-1)}
  ```
  Arrows are inline SVG chevrons; direction is part of the data (left, right, up, floor).
- **Never with:** `pinboard`, `cut-paper-collage`, `sticker-sheet`, `awning-stripes`, `spine-index`.
- **Failure:** Highest-contrast bands for everything. Colour is a code (one hue per zone); the active destination is the only inverted band.

### `thermal-receipt`
- **Idea:** A narrow column (about 32 characters wide) in a monospaced face: item, quantity, price on dotted leaders, a total, a barcode-like strip, torn bottom edge.
- **Fits:** POS, orders, payments, invoices, order summaries, food and beverage.
- **Build:**
  ```css
  .receipt{max-width:34ch;margin-inline:auto;padding:var(--space-6) var(--space-4);background:var(--paper);
    font:var(--text-sm)/1.5 var(--font-mono);
    -webkit-mask:conic-gradient(from -45deg at bottom,transparent,#000 1deg 89deg,transparent 90deg) bottom/12px 100%}
  .receipt .line{display:flex}.receipt .line::after{content:"";flex:1;order:1;border-bottom:1px dotted var(--rule);margin:0 var(--space-1) .4em}
  .receipt .line span:last-child{order:2}
  ```
- **Never with:** `ticket-stub`, `index-card-stack`, `awning-stripes`, `form-boxes`.
- **Failure:** The receipt column in the middle of a wide page, with the rest empty. Pair it with a left list or a master view so the width is used.

### `staff-lines-timeline`
- **Idea:** Five parallel lines run across the page; events sit on or between them as notes, with a bar-line per period. It is a timeline with a grammar.
- **Fits:** history, music, medical histories, project roadmaps, travel itineraries.
- **Build:**
  ```css
  .staff{--gap:12px;height:calc(var(--gap) * 4);background:
    repeating-linear-gradient(to bottom,var(--ink) 0 1px,transparent 1px var(--gap)) top/100% calc(var(--gap) * 4 + 1px) no-repeat}
  .note{position:absolute;width:10px;height:10px;border-radius:50%;background:var(--ink);translate:0 -50%}
  .bar{position:absolute;top:0;height:calc(var(--gap) * 4);border-left:1px solid var(--ink)}
  ```
  Pitch (vertical position) encodes one real variable such as importance or value, not decoration.
- **Never with:** `ruled-paper`, `ledger-rules`, `tenun-repeat`, `ruler-scale`.
- **Failure:** Musical cliche with no musical data. Use it when events differ on a meaningful vertical axis; otherwise use a plain vertical rail.

### `cropped-photo-slot`
- **Idea:** One image is oversized and cut by the viewport or a block edge; the crop is deliberate and the text overlaps it only on a solid knockout. See "Imagery without stock photos" for the slot spec.
- **Fits:** galleries, hospitality, tourism, stories, portfolios, schools with real photography.
- **Build:**
  ```html
  <figure class="slot" data-slot="hero-kegiatan">
   <img src="PLACEHOLDER-or-real.jpg" width="1600" height="1000" alt="" style="object-fit:cover;object-position:var(--focus,50% 40%)">
   <figcaption>Foto: kegiatan (contoh)</figcaption></figure>
  ```
  ```css
  .slot{aspect-ratio:16/10;overflow:hidden;margin-inline:calc(var(--space-8) * -1)}
  .slot img{width:100%;height:100%}
  ```
- **Never with:** `terminal-log`, `blueprint-lines`, `dot-matrix-display` (technical textures against photography).
- **Failure:** A gradient pretending to be a photo, or a stock photo of strangers. Use the honest placeholder, state the real shot required, and never fabricate people.

### `split-poster-blocks`
- **Idea:** The screen is cut into two or three large flat blocks of strongly different colour and mass; the cut lines are the layout and text sits inside blocks, never across them.
- **Fits:** campaigns, product launches, KPI summaries, event landing pages, announcements.
- **Build:**
  ```css
  .poster{display:grid;grid-template-columns:5fr 3fr;min-height:70vh}
  .poster .a{background:var(--accent);color:var(--on-accent);padding:var(--space-12)}
  .poster .b{background:var(--ink);color:var(--paper);padding:var(--space-8);display:grid;align-content:end}
  @media (max-width:640px){.poster{grid-template-columns:1fr}}
  ```
- **Never with:** `pinboard`, `index-card-stack`, `awning-stripes`.
- **Failure:** 50/50 split with two equal blocks, which is a template. Make one block 60 to 70% and give the small one the action.

### `cut-paper-collage`
- **Idea:** Shapes are cut with scissors: slightly irregular polygons, overlapped with hard shadows, mixed with torn strips and a photo cut-out. Rhythm comes from scale contrast, not symmetry.
- **Fits:** creative studios, children's programmes, communities, arts, campaigns.
- **Build:**
  ```css
  .cut{background:var(--accent);clip-path:polygon(2% 6%,96% 0,100% 88%,8% 100%);
    filter:drop-shadow(3px 4px 0 var(--ink))}
  .cut.b{background:var(--accent-2);clip-path:polygon(0 10%,94% 0,100% 94%,6% 100%);translate:-1.5rem 1rem}
  ```
  Keep the polygon list fixed (three or four) and pick by index.
- **Never with:** `seal-mark`, `blueprint-lines`, `wayfinding-signage`, `ledger-rules`, `index-card-stack`.
- **Failure:** Chaos that buries content. Allow collage only on a header or an empty-state band; keep working regions on a plain grid.

### `terminal-log`
- **Idea:** Output is a log stream: monospaced lines with a leading timestamp column, level in a fixed width, and a faint prompt marker. Truth is plain text you could copy.
- **Fits:** developer tools, ops, security, CI, API docs, build output.
- **Build:**
  ```css
  .log{font:var(--text-sm)/1.55 var(--font-mono);background:var(--surface-sunken);color:var(--ink)}
  .log .ln{display:grid;grid-template-columns:7ch 5ch 1fr;gap:var(--space-3);padding:0 var(--space-3)}
  .log .ln:hover{background:var(--surface-hover)}
  .log .lvl[data-l=err]{color:var(--danger)}
  ```
- **Never with:** `rubber-stamp`, `riso-duotone`, `cropped-photo-slot`, `awning-stripes`, `form-boxes`.
- **Failure:** Dark mode and a neon prompt as costume. The real device is the line grammar (timestamp, level, message, copyable); it works in light themes too.

### `margin-notes`
- **Idea:** A narrow side column beside the main text carries notes, definitions, sources and figures aligned to the paragraph they annotate.
- **Fits:** documentation, reports, teaching material, legal explainers, research summaries.
- **Build:**
  ```css
  .doc{display:grid;grid-template-columns:minmax(0,64ch) minmax(12ch,22ch);column-gap:var(--space-10)}
  .doc>*{grid-column:1}
  .doc>aside{grid-column:2;grid-row:span 1;font-size:var(--text-sm);color:var(--ink-2);border-left:1px solid var(--rule);padding-left:var(--space-3)}
  @media (max-width:880px){.doc{display:block}.doc>aside{margin:var(--space-3) 0}}
  ```
- **Never with:** `pinboard`, `marquee-ticker`.
- **Failure:** Notes drift away from their paragraph or fill the column with trivia. One note per claim that needs support, and on mobile they fold under the paragraph.

### `dot-matrix-display`
- **Idea:** A display of lit cells in a dark panel shows the one live value: a queue number, platform, status. It is read at distance and updates as a single unit.
- **Fits:** queue boards, transit, counters, kiosks, status screens.
- **Build:**
  ```css
  .dmx{background:var(--panel);color:var(--lit);font:700 var(--text-display)/1 var(--font-mono);letter-spacing:.06em;
    padding:var(--space-4) var(--space-6);background-image:radial-gradient(circle,var(--panel-dot) 1px,transparent 1.5px);
    background-size:6px 6px}
  ```
  Without a custom display face, the dot field gives the texture; keep the value itself in a legible mono.
- **Never with:** `halftone-dots`, `ledger-rules`, `cropped-photo-slot`.
- **Failure:** A decorative LED strip with no live value. If nothing changes, it is a heading; use a heading.

### `ruler-scale`
- **Idea:** Scales with ticks (major, minor) frame a value on a measured axis: a range slider, height chart, dose range, reference interval with the sample marked on it.
- **Fits:** health, laboratory, science, design tools, measurement, ranges.
- **Build:**
  ```css
  .ruler{height:var(--space-6);background:
    repeating-linear-gradient(to right,var(--ink) 0 1px,transparent 1px 10%) bottom/100% 100% no-repeat,
    repeating-linear-gradient(to right,var(--rule) 0 1px,transparent 1px 2%) bottom/100% 40% no-repeat}
  .ruler .mark{position:absolute;bottom:0;left:var(--pos);width:2px;height:140%;background:var(--accent)}
  ```
  Label major ticks with real units; mark the reference band with a tinted span.
- **Never with:** `staff-lines-timeline`, `dial-gauges`.
- **Failure:** Ticks without units. Every scale carries a unit, a range, and one marker.

### `marquee-ticker`
- **Idea:** A one-line band of notices or values runs along the top or bottom; it is a bulletin, not a hero.
- **Fits:** bulletins, markets, events, public notices, prices, schedules.
- **Build:**
  ```css
  .ticker{overflow:hidden;white-space:nowrap;border-block:1px solid var(--ink);font:var(--text-sm)/2.2 var(--font-mono)}
  @media (prefers-reduced-motion:no-preference){.ticker span{display:inline-block;padding-left:100%;animation:tick 40s linear infinite}
   .ticker:hover span{animation-play-state:paused}}
  @keyframes tick{to{transform:translateX(-100%)}}
  ```
  Without motion it degrades to a static line of the three latest notices.
- **Never with:** `tab-dividers`, `margin-notes`, `specimen-sheet`, `spine-index`.
- **Failure:** Moving text that cannot be paused, or critical information only inside it. Keep a static copy of anything important and always provide pause.

### `awning-stripes`
- **Idea:** A striped canopy band marks a place of trade; stripes alternate between a ground and one accent and appear once, at the top of a storefront-like block.
- **Fits:** food and beverage, markets, bakeries, small shops, delivery.
- **Build:**
  ```css
  .awning{height:var(--space-6);background:repeating-linear-gradient(90deg,var(--accent) 0 var(--space-6),var(--paper) 0 calc(var(--space-6) * 2));
    clip-path:polygon(0 0,100% 0,100% 70%,97% 100%,93% 70%,90% 100%,87% 70%,83% 100%,0 100%)}
  ```
  Scallops can be generated with a radial mask for a softer edge.
- **Never with:** `tenun-repeat`, `thermal-receipt`, `split-poster-blocks`, `terminal-log`, `wayfinding-signage`.
- **Failure:** Stripes repeating on every card. One canopy per storefront-like region; the rest is plain.

### `form-boxes`
- **Idea:** Fields are the printed boxes of an official form: caption in small type above, comb boxes for ids, tick squares for choices, numbered sections.
- **Fits:** registration, health intake, tax, permits, enrolment, school forms.
- **Build:**
  ```css
  .field{border:1px solid var(--ink);padding:var(--space-1) var(--space-2) var(--space-2)}
  .field label{display:block;font:var(--text-xs)/1.2 var(--font-body);color:var(--ink-2)}
  .comb{display:grid;grid-auto-flow:column;grid-auto-columns:2.2rem;gap:0}
  .comb input{border:1px solid var(--ink);margin-left:-1px;text-align:center;font:var(--text-lg) var(--font-mono)}
  ```
  Labels stay above and visible; comb inputs allow paste and arrow-key navigation.
- **Never with:** `ledger-rules`, `thermal-receipt`, `terminal-log`.
- **Failure:** Replicating a paper form that is hostile on mobile. Collapse boxes to full-width fields below 640px and keep the numbering.

### `pinboard`
- **Idea:** Notices are pinned: small paper cards at slightly different angles, each with a pin or tape, on a quiet textured board; the board is a community's shared surface.
- **Fits:** community, school and village notices, event boards, classifieds, internal announcements.
- **Build:**
  ```css
  .board{background:var(--surface-2);padding:var(--space-8);display:grid;grid-template-columns:repeat(auto-fill,minmax(14rem,1fr));gap:var(--space-6)}
  .note{background:var(--paper);padding:var(--space-4);transform:rotate(var(--tilt,0deg));box-shadow:0 1px 0 var(--rule);position:relative}
  .note::before{content:"";position:absolute;top:-6px;left:50%;width:10px;height:10px;border-radius:50%;background:var(--accent)}
  ```
- **Never with:** `index-card-stack`, `ticket-stub`, `wayfinding-signage`, `tab-dividers`, `margin-notes`, `split-poster-blocks`.
- **Failure:** An unsortable heap. Offer filter by category and date, and let the newest or pinned-by-admin notice sit first and larger.

### `dial-gauges`
- **Idea:** A semicircular arc and a needle show one quantity against safe, warning and critical bands, with the value read out in numerals beside it.
- **Fits:** monitoring, fleet, energy, process control, performance dashboards.
- **Build:**
  ```html
  <svg viewBox="0 0 120 70" role="img" aria-label="Beban 62 persen (contoh)">
   <path d="M10 60A50 50 0 0 1 110 60" fill="none" stroke="var(--rule)" stroke-width="8"/>
   <path d="M10 60A50 50 0 0 1 82 17" fill="none" stroke="var(--accent)" stroke-width="8"/>
   <line x1="60" y1="60" x2="86" y2="30" stroke="var(--ink)" stroke-width="2"/><circle cx="60" cy="60" r="4"/></svg>
  ```
  Compute the arc end from the value with one formula; show the numeric value as text, never only as the needle.
- **Never with:** `giant-numerals`, `riso-duotone`, `ruler-scale`, `tenun-repeat`.
- **Failure:** A dial per metric because dials look like dashboards. Use only where the value has a meaningful safe range; otherwise a number with a trend wins.

### `cropped-glyph`
- **Idea:** One letter, numeral or sign is enlarged until it is a shape, cropped by the frame, and used as a block of colour behind or beside the content.
- **Fits:** events, brands, posters, festival pages, campaign heads.
- **Build:**
  ```css
  .glyph{position:absolute;inset:auto auto -0.15em -0.05em;font:800 40vw/0.8 var(--font-display);
    color:var(--accent);opacity:1;z-index:0;pointer-events:none;user-select:none}
  .glyph+.content{position:relative;z-index:1}
  ```
  Set `aria-hidden="true"`; place text on a solid knockout where it crosses the glyph.
- **Never with:** `specimen-sheet`, `giant-numerals`, `spine-index`.
- **Failure:** The glyph reduces contrast under text. Keep body copy off it, or fill a plain panel under copy.

### `spine-index`
- **Idea:** A narrow rail holds a rotated title and a running section index (01, 02, 03) like a book spine; the current section lights up as you scroll.
- **Fits:** long documents, archives, annual reports, policies, multi-section stories.
- **Build:**
  ```css
  .spine{position:sticky;top:0;height:100vh;writing-mode:vertical-rl;transform:rotate(180deg);
    font:var(--text-sm)/1 var(--font-mono);border-right:1px solid var(--rule);padding:var(--space-4)}
  .spine a[aria-current=true]{color:var(--accent)}
  ```
  On mobile it becomes a top strip with the current section name.
- **Never with:** `tab-dividers`, `marquee-ticker`, `wayfinding-signage`, `cropped-glyph`.
- **Failure:** Vertical text is hard to read when long. Keep it to a short title and use numerals; the readable index list lives in the content.

### `staged-backdrop-blobs`
- **Idea:** One or two large blurred colour fields sit behind the content as a stage; the content layer stays flat and fully opaque.
- **Fits:** showcase hero, creative tools, community.
- **Build:**
  ```css
  .stage{position:relative;isolation:isolate}
  .stage::before{content:"";position:absolute;inset:-10% 20% auto -10%;height:60%;z-index:-1;
    background:radial-gradient(closest-side,var(--accent),transparent);opacity:.35;filter:blur(40px)}
  ```
- **Never with:** `ledger-rules`, `ruled-paper`, `rubber-stamp`.
- **Failure:** Becomes a generic aurora. Fix by tying each field colour to a real product or brand colour and keeping it to two fields.

### `file-type-icons`
- **Idea:** Items are marked by small typed glyphs (document, sheet, slide, image) drawn from one stroke weight, so a list reads by kind before by name.
- **Fits:** editors, storage, collaboration tools.
- **Build:**
  ```css
  .ft{inline-size:20px;block-size:24px;border:1.5px solid var(--ink);border-radius:2px;display:inline-grid;place-items:center}
  .ft[data-kind=sheet]{border-color:var(--accent)}
  ```
- **Never with:** `ledger-rules`, `rubber-stamp`.
- **Failure:** Rainbow of kinds. Fix by using two ink colours at most and a text label for every glyph.

### `avatar-stack`
- **Idea:** Participants are shown as overlapping circles with a count chip; the overlap is the density cue.
- **Fits:** teams, community, social proof.
- **Build:**
  ```css
  .stack{display:flex}
  .stack>*{inline-size:32px;block-size:32px;border-radius:50%;border:2px solid var(--paper);margin-inline-start:-8px}
  .stack>:first-child{margin-inline-start:0}
  ```
- **Never with:** `ledger-rules`, `ruled-paper`.
- **Failure:** Stock faces or fake people. Fix by using only consented real photos or initials on tinted discs, and always add a text count.

### `icon-rail-console`
- **Idea:** A narrow vertical rail of icon buttons carries navigation; labels appear on focus and hover, and the current item is marked by `aria-current`.
- **Fits:** tools, consoles, gaming, media apps.
- **Build:**
  ```css
  .rail{inline-size:56px;display:grid;gap:var(--space-2);align-content:start}
  .rail a[aria-current=page]{background:var(--accent);color:var(--paper)}
  ```
- **Never with:** `tab-dividers`, `wayfinding-signage`, `ruled-paper`.
- **Failure:** Mystery icons. Fix by giving every icon an accessible name and a visible label on focus.

### `glass-panel-layers`
- **Idea:** Panels are translucent surfaces with a one-pixel edge over a rich ground; at most two depth levels, each with a stated reason.
- **Fits:** media consoles, dashboards as product, crypto.
- **Build:**
  ```css
  .glass{background:color-mix(in oklab,var(--paper) 14%,transparent);backdrop-filter:blur(16px);
    border:1px solid color-mix(in oklab,var(--ink) 20%,transparent)}
  ```
- **Never with:** `ledger-rules`, `ruled-paper`, `rubber-stamp`, `ticket-stub`.
- **Failure:** Text on blur loses contrast. Fix by measuring contrast on the composited result and adding a solid fallback under `prefers-reduced-transparency`.

### `chip-labels`
- **Idea:** Status, category and filter values sit in small capsule chips with one consistent height and radius; chips label, they never carry the only meaning.
- **Fits:** showcase pages, filters, status.
- **Build:**
  ```css
  .chip{display:inline-flex;align-items:center;block-size:24px;padding-inline:var(--space-2);
    border:1px solid var(--rule);border-radius:999px;font-size:var(--text-sm)}
  ```
- **Never with:** `rubber-stamp`, `ledger-rules`.
- **Failure:** Chip soup. Fix by capping visible chips per item at three and moving the rest into a detail view.

### `inspector-panel`
- **Idea:** A side panel lists properties of the selected object in labelled rows with inline editing; the canvas stays the Spotlight.
- **Fits:** editors, builders, design tools.
- **Build:**
  ```css
  .inspector{display:grid;grid-template-columns:auto 1fr;gap:var(--space-2) var(--space-3);font-size:var(--text-sm)}
  ```
- **Never with:** `ruled-paper`, `rubber-stamp`.
- **Failure:** Panel wider than the work area. Fix by capping it near 280px and collapsing groups by default.

### `thumbnail-scene-strip`
- **Idea:** A horizontal strip of small frame thumbnails shows sequence and current position; the selected frame is outlined in the accent.
- **Fits:** video and presentation editors, storyboards.
- **Build:**
  ```css
  .strip{display:flex;gap:var(--space-2);overflow-x:auto;scroll-snap-type:x proximity}
  .strip [aria-current=true]{outline:2px solid var(--accent)}
  ```
- **Never with:** `ledger-rules`, `ruled-paper`.
- **Failure:** Strip hides the main view. Fix by fixing its height to a single row and keeping it keyboard scrollable.

### `oversize-wordmark-crop`
- **Idea:** The brand word is set at poster scale and cropped by the viewport edge; a small readable copy of the name remains in the header.
- **Fits:** brand sites, launches, campaigns.
- **Build:**
  ```css
  .wordmark{font-size:clamp(4rem,22vw,18rem);line-height:.8;white-space:nowrap;overflow:hidden}
  ```
- **Never with:** `ruled-paper`, `ledger-rules`, `rubber-stamp`.
- **Failure:** Unreadable name. Fix by always repeating the name as normal text and checking the crop at 360px.

### `product-cutout-slot`
- **Idea:** A product image slot with a transparent or flat background sits on a coloured field, sized to the Spotlight; the slot is declared so the layout holds when empty.
- **Fits:** retail, hardware, brand launches.
- **Build:**
  ```css
  .cutout{aspect-ratio:4/5;object-fit:contain;filter:drop-shadow(0 20px 24px color-mix(in oklab,var(--ink) 30%,transparent))}
  ```
- **Never with:** `ledger-rules`, `ruled-paper`.
- **Failure:** Fake renders. Fix by using the owner's real photograph or an honest labelled placeholder.

### `metallic-type-gradient`
- **Idea:** Display type uses a restrained two-stop gradient fill to suggest metal; body text stays solid ink.
- **Fits:** luxury, automotive, premium launches.
- **Build:**
  ```css
  .metal{background:linear-gradient(180deg,var(--ink),var(--accent));-webkit-background-clip:text;background-clip:text;color:transparent}
  ```
- **Never with:** `ruled-paper`, `ledger-rules`, `rubber-stamp`.
- **Failure:** Rainbow gradient text. Fix by limiting it to one heading and keeping 4.5:1 contrast at the lightest stop.

### `glow-spotlight`
- **Idea:** One soft light pool behind the Spotlight element is the only glow on the screen; everything else stays unlit.
- **Fits:** dark showcase, cinema, gaming.
- **Build:**
  ```css
  .lit{background:radial-gradient(60% 50% at 50% 0%,color-mix(in oklab,var(--accent) 35%,transparent),transparent)}
  ```
- **Never with:** `ledger-rules`, `ruled-paper`, `rubber-stamp`.
- **Failure:** Glow everywhere. Fix by allowing exactly one pool per screen.

### `tilted-card-stack`
- **Idea:** Cards overlap with small fixed rotations (under five degrees) to suggest a handled pile; focus straightens the card.
- **Fits:** showcase, portfolio, community.
- **Build:**
  ```css
  .pile>*:nth-child(odd){transform:rotate(-2deg)}
  .pile>*:nth-child(even){transform:rotate(2deg)}
  .pile>*:focus-within{transform:none}
  ```
- **Never with:** `ledger-rules`, `ruled-paper`.
- **Failure:** Clutter hides content. Fix by showing at most four cards and keeping all text upright and unclipped.

### `bento-info-tiles`
- **Idea:** Content is cut into tiles of different spans on one grid, each tile answering one question; the largest tile is the Spotlight.
- **Fits:** product overviews, feature maps.
- **Build:**
  ```css
  .bento{display:grid;grid-template-columns:repeat(6,1fr);gap:var(--space-3)}
  .bento .wide{grid-column:span 4}
  ```
- **Never with:** `ledger-rules`, `ruled-paper`.
- **Failure:** Evenly sized cards in a three-column row. Fix by varying spans on purpose and naming the Spotlight tile.

### `illustration-promo-card`
- **Idea:** A promotional card pairs one drawn spot illustration (see `references/feature-illustration.md`) with a single offer line and one action.
- **Fits:** promotions, games, community offers.
- **Build:**
  ```css
  .promo{display:grid;grid-template-columns:1fr auto;align-items:center;gap:var(--space-4)}
  ```
- **Never with:** `ledger-rules`, `ruled-paper`.
- **Failure:** Stock mascot. Fix by drawing from the product's own objects with two to four primitives.

---

## Imagery without stock photos

Pictures are specified, never faked. Three legitimate sources, in order of preference:

1. **Real photo slots.** Declare each photo as a slot the owner can fill, and design so the layout holds with the slot empty:

   | Slot id | Subject (a real thing) | Shot | Ratio, min width | Focal point | Alt rule | Rights holder |
   |---|---|---|---|---|---|---|
   | `hero-kegiatan` | the actual activity, people consenting | wide, natural light | 16:10, 1600px | 50% 40% | says what is happening | the organisation |

   Markup: width and height attributes (no layout shift), `object-fit:cover`, `object-position` from the focal point, `loading="lazy"` below the fold, a caption with source. Provide a two-tone grayscale/duotone treatment as an option (`filter:grayscale(1) contrast(1.1)` under a blend) when photos vary in quality.
2. **SVG illustration.** For spot art (empty states, feature tiles) use `references/feature-illustration.md`: abstract the interface, two to four primitives, one stroke weight. At poster scale prefer structure (rules, bands, numerals, patterns from the devices above) over scenes; large hand-drawn scenes in code usually look unfinished.
3. **Honest placeholder.** A flat surface-coloured block at the final aspect ratio with the slot id and the required shot written on it ("Foto: panen kopi, 16:10 (contoh)"). It must look like a placeholder, not a photo. Never use gradients, blurred blobs, or AI-generated people to stand in. Never invent testimonials, headshots, or customer logos; leave a labelled gap or omit the section.

Illustrate people only with real, consented photographs from the owner. Show places and objects by drawing (device-based line work) when no photo exists.

## When none fits

1. Name the physical object the users already handle in this domain (a queue number slip, a harvest weighing book, a prescription pad, a wall timetable). That object is the candidate device.
2. Reduce it to one shape, one rule, one texture. Build it in 20 lines or fewer of CSS or SVG. Squint and greyscale-test it: if the structure does not survive, it was decoration.
3. Write it into DECISIONS with the five fields used above: id, idea, fit, build, never with, failure. It is now a device for that project.
4. If no object resolves, go plain: a confident type hierarchy, one structural line, real content. Plain is a valid result and beats stacking three weak devices. Never add a device to compensate for empty content; fix the content.
