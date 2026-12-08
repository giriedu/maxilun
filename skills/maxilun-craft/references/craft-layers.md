# Craft Layers and Brand Surfaces (on demand)

Loaded from `../SKILL.md` §4 and §6. Read the section for the layer you are building now, not the whole file. Section numbers match the core.

> **Register.** 4.3 (no heavy weights, no gradient text, no all-caps tracking) and 4.4 (no gradients, glows, coloured shadows, blobs; two elevation levels) describe the `utility` register. In the `showcase` register (`references/showcase-registers.md`) a single-family gradient ground, one-source glow, a glass layer budget of two, layered shadow stacks, oversize cropped display type and decorative blobs are allowed, using the tokens in `references/tokens.md` section Showcase tokens. Contrast, one accent logic and the "no emoji / no hype / no fake metrics" rules hold in both.

### 4.1 Structure
- Rank content against the Job. The top-ranked thing gets the Spotlight and area. Avoid the symmetrical 3-card triad (`LAY-008`), the symmetrical 4/5-card metric strip (`LAY-017`), decorative pill overload (`CMP-022`), and sterile white-box admin templates (`LAY-014`) unless the content really is that many equal peers. The replacement comes from the content's own ranking (a ledger, master-detail, one dominant region, a document layout); an asymmetric bento (`references/bento-dashboard-recipes.md`) is one option, not the default, and applied everywhere it is the next trend (`LAY-013`). Ban fake breadcrumb trails (`HDR-001`); use domain mastheads.
- Group by meaning. Separate groups with space before borders, and with borders before boxes. A card is for a thing that can be picked up as a unit; most cards are unnecessary. Never nest a bordered rounded card inside a bordered rounded card (`nested-cards` is an error) — use hairline `divide-y` rows inside one elevated sheet. Keep dashboard filters in one single aligned horizontal row (`height <= 48px`, `items-center`) with zero duplicate controls for the same dimension.
- App shells use the real viewport: applications with `>= 5` routes plus utility controls (notifications, profile, sign-out) must use a collapsible left sidebar rail rather than cramming `>= 7` controls into a single horizontal topbar. Keep fluid content with a readable cap and ensure sticky headers never occlude filters or headings below. For marketing pages and first folds, `references/hero-section-archetypes.md` shows composed options (split, workbench, ledger masthead); the composition still comes from the content. A centred stack with a floating pill tagline (`LAY-018`, `CMP-015`) is the template to avoid, not every centred layout.
- Design the narrow screen as its own layout: reorder by priority, cut secondary columns, keep 44px touch targets. Do not shrink the desktop.

### 4.2 Rhythm
- One spacing base of 4. Every gap, padding, and fixed height is on the scale.
- Proximity, checked by measuring: space inside an item < between sibling items < between groups < between sections.
- Identical things have identical dimensions: one row height per list, one padding per card family.
- Things align to shared edges: icons share a column, numbers right-align, labels share a baseline.

### 4.3 Type
- Choose families from the Voice and the Origin, then load them explicitly (web font link or self-hosted). Never leave typography to unconfigured `font-sans` (`TYPO-001`). Default to the system stack when the delivery has no network (offline school PCs, single file, no CDN); web font pairs are allowed only when the Brief's Delivery line says network or self-hosted woff2 is available. Domain-matrix font pairs are candidates, not mandates.
- **Saturated defaults vs deliberate UI grotesques.** Bare unstyled defaults (`Inter`, `Roboto`, `Open Sans`, `Poppins`, `Montserrat`, `Lato`, `Nunito`, `Space Grotesk`, `Urbanist`, `Playfair Display`, `Instrument Serif`, `Fraunces`, `Syne`, `Clash Display`, `JetBrains Mono`, `Fira Code`, `Space Mono`) are flagged by `slopscan.py` (`default-font`) unless grounded in a product-specific reason. Crisp modern UI grotesques (`Plus Jakarta Sans`, `DM Sans`, `Geist`, `IBM Plex Sans`, `Figtree`, `Instrument Sans`, `Hanken Grotesk`, `Public Sans`, `Manrope`, `Outfit`) are permitted whenever paired with deliberate scale, spacing, and tabular figures. Never apply monospace fonts to body paragraphs, helper copy, or page subtitles (`mono-prose-abuse`) — monospace belongs strictly to IDs, code, and tabular numeric tokens.
- **How to pick instead.** (1) Name a physical or cultural source from the Origin: the signage, forms, print, or lettering the users already see (a pesantren's kitab, a pharmacy label, a railway timetable, a batik workshop price tag). (2) Pick the text face for the job (reading size, numerals, Indonesian diacritics and long words) from the wider table in `references/tokens.md`. (3) Add at most one partner that carries the source's character, display or mono, used only where it earns it. (4) Write the reason in DECISIONS. Two products in a row with the same pairing means step 1 was skipped.
- At most six sizes from one ratio; two weights plus one reserved for rare emphasis. One declared display exception token (`--text-display`) may sit off the ratio, for the Spotlight number or headline only; every other size comes from the scale. Hierarchy comes from size, colour role, and space before weight.
- Sentence case. No all-caps labels with wide tracking, no gradient text (`TYPO-008`), no 800 or 900 weights on interface headings.
- Compared numbers use tabular figures and a single format. Running text measures 50 to 75 characters.

### 4.4 Colour
- One neutral ramp, lightly tinted toward the Origin, carries backgrounds, surfaces, lines, and the three text roles (primary, secondary, muted).
- One accent, spent with a strict **One-Solid-Accent Budget**: at most one solid filled primary CTA per viewport. Active sidebar items, segmented controls, and tabs use a quiet tonal tint (`accent/10` + `accent` ink or a `2px` active indicator), never 3–4 competing solid accent blocks screaming at once.
- Status colours (success, warning, danger, info) are reserved for status, toned to live with the ramp, and never decorate.
- No hue-to-hue rainbow gradients (`CLR-001`) or uncalibrated neon blobs (`CMP-016`). In `utility` mode, depth is built from crisp surface steps and hairlines. In `showcase` / Creative Product Hybrid redesigns (`references/creative-dashboard-archetypes.md`), use generous organic radii (`20px–28px`), soft ground-tinted shadows (`0 10px 30px -12px rgb(15 23 42 / 0.08)`), sculpted shells, and at least one dramatic dark or deep-brand contrast anchor instead of flat white boxes on grey (`LAY-014`); never default to muddy beige paper or graph-paper grid lines (`grid-paper-cliche`).
- **Showcase exception (4.4).** In the `showcase` register: one gradient family only (neutral plus one hue, within a 60 degree arc), one glow colour from the accent token with one light direction, at most two `backdrop-filter` elements, and any text over imagery or gradient sits on a named scrim token that holds 4.5:1. The glow ban above stays in force for `utility`.
- Text contrast 4.5:1; large text and UI boundaries 3:1. WCAG AA beats any OKLCH lightness range in `references/tokens.md`: those ranges are starting points, verify with a measurement (`python scripts/color.py contrast <fg> <bg>` or `python scripts/slopscan.py --contrast <fg> <bg>`) and adjust until it passes.
- Never rely on colour alone for meaning; pair it with a word, shape, or icon.

### 4.5 Components and States
- One radius decision derived from the Voice; nested radius = outer radius − padding. Full pills only for literal tags and toggles; no decorative pill above the headline (`CMP-015`).
- Use one icon family and consistent size/stroke when icons clarify navigation, status, or action. Audit for missing icons where users need recognition or affordance, but do not add decorative or label-repeating icons; no emoji (`CMP-003`) or pastel rounded icon boxes (`CMP-021`).
- Every interactive element has hover, focus-visible, active, and disabled. Every dynamic data region (not every page) covers all 6 states: idle, loading, populated, empty, pending, and error; a static page needs only the states its interactive parts have (a form: idle, pending, success, error). A region without its empty state is half a region.
- Forms: label above the field and always visible; help text before the error happens; error text says what to do; one primary button per form; typed data is never lost on a failed submit; always style `input:-webkit-autofill` with inset `box-shadow` matching the input surface token so browser autofill never flashes jarring default blue.
- Tables: text left, numbers right, quiet header, consistent row height, actions at the row end; never zebra plus borders plus hover at once.
- Charts: type follows the question, one series carries the accent, grid and labels muted, direct labels beat legends.

### 4.6 Words
- Write in the language of the product's users, in one register throughout. For Indonesian interfaces use plain everyday Bahasa Indonesia, one form of address (`Anda` or `kamu`, never both), and the local terms users already use (`rombel`, `wali kelas`, `NISN`) instead of translated software jargon.
- Titles name the place or the object, not a greeting. Buttons are a verb plus the object: `Save student record` / `Simpan data siswa`, not `Submit`.
- No hype vocabulary, no exclamation marks, no claim that cannot be checked. Unverifiable numbers are raised with the user, never invented.
- Sample data is plausible for the domain and locale: real-looking names, realistic counts, correct date and number formats (`14 Nov 2026`, `1.250.000`). It is labelled as sample (`contoh`); never invent policies, prices, legal facts, testimonials, or metrics presented as real. A period or date control appears only when the data has two or more periods; otherwise omit it.
- Empty states say what will appear here and how to create the first one.

### 4.7 Motion & Micro-Interactions
When the Brief calls for motion, read `references/motion.md`; open `../maxilun-motion/references/ui-motion-recipes.md` only for the recipe you are about to use.
- For marketing/showcase pages, actively explore scroll choreography and layered reveals (including progressive blur) to prevent a static sequence from feeling monotonous. Preserve intended richness when it serves the story; measure the cost rather than removing it reflexively. Test reduced-motion behavior and provide a clear static fallback.
- Evaluate transitions and hover/pointer feedback where they explain affordance or state. Test mouse, keyboard, and touch equivalents where applicable.
- When the user explicitly asks for micro-interactions or motion, ship at least two visible motion layers (entrance/data reveal choreography + stateful transitions such as `layoutId`/spring bar updates + live hover tooltips/tactile press) rather than a single hidden `active:scale-`, and verify with `slopscan.py --require-motion`.
- Read `references/motion.md` when motion is chosen; use `../maxilun-motion/references/ui-motion-recipes.md` for the selected recipe. Animate only composite properties or zero-CLS disclosures, and honor `prefers-reduced-motion`.

### 4.8 Imagery, Custom SVG Art & Rich Data Visuals
- Operational dashboards, hero banners, and login stages benefit strongly from **bespoke inline SVG spot illustrations, schematic domain maps, and multi-type SVG data visualizations** (semi-circle radial target arcs, multi-segment donut rings, rounded vertical capsule bars, smooth area sparklines, and visual chevron pipelines — see `references/creative-dashboard-archetypes.md` and `references/feature-illustration.md`). Never leave a login screen as a bare white box floating on a flat gray void (`sterile-centered-auth`) or stack plain HTML tables where rich interactive charts explain the data faster.
- Marketing and hero screens show the actual product, bespoke vector spot art, or a concrete object from the Origin. No abstract generic purple blobs, orbs, meshes, robots, or brains (`CMP-016`).
- When a photograph is needed and cannot be produced, leave a correctly sized slot and put the exact image description in the report. Never ship a grey box labelled "image".

## 6. Brand Artifacts & Native Surfaces

- **Logo suite, SVG banners, and Brand PDF**: build SVG logos on the `64×64` grid, pass the 1-bit monochrome test, follow the 3-profile banner standard (Inline Web / Static `<img>` plain `.svg` / Social PNG via `render.py --preset`), and compile the 8-page `Brand-Guidelines.pdf` per `references/brand-logo-guidelines.md`. Output the complete 6-variant logo suite (`logo-mark.svg`, `logo-horizontal.svg`, `logo-wordmark.svg`, `logo-mono-light.svg`, `logo-mono-dark.svg`, `favicon.svg`).
- **Native platforms**: follow `references/platform-surface-specs.md` for safe-area insets, Dynamic Type, platform materials, and touch targets of 44pt (iOS) / 48dp (Android). Platform conventions outrank web habits on native surfaces.
- **Design tools over MCP** (Figma-class canvases, Framer): the same loop applies. Write the Brief and tokens first, then apply them through the tool instead of through code.
