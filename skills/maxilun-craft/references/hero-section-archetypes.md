# Hero Section Archetypes: First-Fold Conversion & Art Direction

> **Status**: Reference library (load for landing pages, first-fold work, or hero redesigns)
> **Specialists**: `maxilun-craft`, `maxilun-motion`, & `maxilun-content`

Use these compositions as candidates, not standards. Select from the content, brand, delivery constraints, and visitor task; compare distinct structures when more than one fits. A split hero, editorial poster, carousel, live product demo, or static statement may each be right. Do not require a centered layout, eyebrow, interactive centerpiece, motion, or a slide deck.


---

## 1. Hero Composition Options

There is no fixed hero anatomy. Decide which elements earn space: headline, supporting copy, action, image/product evidence, navigation between real content, or none. The first fold must make the offer and next step understandable without forcing every element into every project.

## 2. Interaction and Motion Choices

A carousel or slide sequence fits only when the user has multiple distinct messages or items worth navigating. Provide visible controls, keyboard access, touch support, clear position, pause/stop for autoplay, and reduced-motion behavior. Keep static or single-panel alternatives when they communicate the task better.

Consider pointer/hover feedback, scroll choreography, and transitions only when they clarify an affordance, state, or relationship. Never add motion to satisfy this reference.

## 3. Example Compositions

One possible order. Drop any line that has nothing true to say.

```
[1. Headline: what this visitor gets, in their words, text-wrap: balance]
[2. One or two sentences of fact, max-w-[60ch]. Omit when the headline is enough]
[3. One primary action; a second one only as a quiet link (LAY-010)]
[4. The product itself: a real screen, photo, object, or nothing]
```

### Selection checks
1. Make the offer and next step understandable for this audience and viewport.
2. Use a kicker, status marker, CTA cluster, or proof strip only when it adds useful information.
3. A static visual is valid; interactive centerpieces are optional and must serve a real task.

---

## 4. Additional Hero Examples

The domain compositions below are examples only. Select, adapt, or reject them from the Brief; no archetype, centerpiece, slide, or motion pattern is mandatory.

### `HERO-EDTECH-01`: Asymmetric Split-Screen Live Academic Workbench
- **Target Domain**: EdTech, School Portals, CBT Exam Systems, Academic LMS, University Administration.
- **Visual Motif**: Crisp institutional neutral canvas tinted to the school's brand hue (never muddy warm-cream paper or editorial serif headings on operational portals), unbordered non-redundant context eyebrow, modern UI grotesque headline (`Plus Jakarta Sans`, `Public Sans`, `IBM Plex Sans`) paired with `tabular-nums` figures.
- **Interactive Centerpiece**: Live Academic & CBT Session Workbench right in the first fold—featuring a **Sliding Pill Session Switcher** (`Sesi Aktif`, `Cek NISN`, `Rekap KKTP`), interactive student/exam filtering, and expandable row details.

### `HERO-SAAS-02`: Asymmetric Command Workbench
- **Target Domain**: B2B SaaS, Multi-Tenant Operations, HRIS, ERP, Project Workbenches.
- **Visual Motif**: Asymmetric 12-column split (6 columns value proposition / 6 columns showing the product's main screen) on a surface ramp derived from the brand.
- **Interactive Centerpiece**: A working slice of the main screen built from the product's own records, with a range switcher that changes what is shown.

### `HERO-LEDGER-03`: High-Density Tabular Masthead
- **Target Domain**: Administrative Portals, Financial Ledgers, Cashier / POS, Treasury, Public Sector Data.
- **Visual Motif**: Technical Swiss Ledger aesthetic (`1px solid var(--border)` hairline grid, zero decorative cards, high-contrast neutral ink on crisp paper).
- **Interactive Centerpiece**: Live reconciliation matrix with `AnimatedFilterChips`, instant `CounterOdometer` totals (`tabular-nums`), and keyboard-accessible row inspection.

### `HERO-COMMERCE-04`: Tangible Showcase Deck
- **Target Domain**: E-Commerce, School Store, Equipment Booking, Hardware Catalogs.
- **Visual Motif**: Tactile studio surface with high-contrast spot accent and physical depth.
- **Interactive Centerpiece**: `PerspectiveCard` 3D tilt showcase with mouse-following specular spotlight (`--mouse-x`, `--mouse-y`), interactive variant/package selector, and instant stock availability dot.

### `HERO-DEVTOOLS-05`: Dark Atmospheric Terminal Sandbox
- **Target Domain**: Developer Tools, AI Agent Workbenches, API Gateways, Infrastructure CLI/SDKs.
- **Visual Motif**: Deep charcoal (`oklch(0.11 0.01 265)`), razor-sharp monospace metadata tracks, zero fake 3D particle meshes (`CMP-016`).
- **Interactive Centerpiece**: Interactive command/prompt preset switcher that prints the tool's real recorded output.

### `HERO-CINEMATIC-06`: Full-Bleed Atmospheric Hero + Overlapping Sculpted Dock (`references/creative-website-craft.md` Archetype A & E)
- **Target Domain**: Travel, Real Estate, Multi-Service Booking, Hospitality, Consumer Platforms, Product Launches.
- **Visual Motif**: Full-bleed art-directed photography or 3D miniature diorama (generated in one cohesive batch via `references/creative-website-craft.md` §2 when user assets are not provided) with measured directional scrim (`>= 4.5:1`), floating translucent navbar, mixed two-colour or upright+italic display headline, and 1–2 floating contextual callout cards.
- **Interactive Centerpiece**: An **overlapping `-mt-12` sculpted search/command dock** (with optional inverted-corner upper category tab ear and `layoutId` active indicator) bridging hero imagery and the first content band.

### `HERO-DIAGONAL-07`: Diagonal `clip-path` Chapters & Pop-Out Subject (`references/creative-website-craft.md` Archetype B)
- **Target Domain**: Gaming, Esports, Hardware Launches, Automotive, Creative Studios, Bold Youth Brands.
- **Visual Motif**: Bold alternating full-bleed color chapters (deep ink, bright off-white, saturated brand field) sliced by angled `clip-path: polygon(...)` seams rather than flat horizontal boxes, with a featured character or product cutout breaking cleanly across the section edge (`z-20`).

### `HERO-ORGANIC-08`: Sculpted SVG Contour / Brush-Mask Editorial Hero (`references/creative-website-craft.md` Archetype C & D)
- **Target Domain**: Eco-Tourism, Lifestyle, Cultural Portals, Conservation, Architecture, Boutique Hospitality.
- **Visual Motif**: Hero visual framed inside an organic SVG `<clipPath>` wave contour or painterly brush-stroke `<mask>`, paired with curved SVG wave dividers, asymmetric photo collages, mixed upright + italic serif accent headlines, and a full-bleed tinted mid-page impact band.

---

## 5. Filling the First Fold With the Real Product

This file ships no complete hero to copy. A finished block gets pasted with its invented numbers and its layout, and every product then opens the same way.

1. **Take the subject from the product.** Show the screen, object, place, or result the visitor will actually get. No image and no running product yet means a typographic hero, or a labelled photo slot, not a mock console.
2. **Write the headline as something a customer would say.** "Rapor 36 siswa selesai sebelum pulang" belongs to one product. "Kendali asesmen dalam satu meja kerja" fits hundreds.
3. **Numbers need an owner.** For each figure name who measures it and where the page reads it from. No answer means the figure goes. Latency, uptime, coverage, sync state, node names, and hashes stay off any page whose reader is not an engineer.
4. **Every control works.** A tab switches real content, a row opens something, a search field searches. Dragging a card that does nothing is decoration.
5. **Sample data says so once, in view:** `Data contoh`.

| Reads as machine-made | Why | Replace with |
|---|---|---|
| Dark panel beside the headline showing trace lines, P95, "0 anomali" | Stands in for a product nobody looked at | One real screenshot, cropped to the part that matters |
| Three figures under the buttons (peserta, rombel, latensi) | Fills the row a template left | Nothing, or the one figure the visitor decides on |
| Eyebrow with a coloured dot and a version number | Imitates a release note | Start at the headline |
| "Pantau, validasi, dan cetak dalam satu aplikasi" | Three verbs, no situation | One task, told with who does it and when |

For interaction code use the single patterns in `../maxilun-motion/references/ui-motion-recipes.md` (segmented control, disclosure, press feedback), one per real need.
