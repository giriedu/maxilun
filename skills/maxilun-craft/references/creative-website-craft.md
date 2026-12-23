# Creative Website, Sculpted Hero & Autonomous Visual Asset Craft

Loaded on demand from `../SKILL.md` for landing pages, brand websites, portfolios, company profiles, editorial showcases, and visual-led hero redesigns (`landing page`, `website`, `halaman web`, `hero`, `company profile`, `portfolio`).

Use the register chosen for the actual surface. For a full-screen motion request run `slopscan.py --require-motion`. Add `--require-scroll` for scroll choreography. For a local control use browser replay.

---

## 1. Six Sculpted Website & Hero Archetypes

Start with the content, the visitor's decision and the available assets. Use the table to compare possible compositions. Reject all six if the product calls for a different structure. Copying the example's panels, pills, effects or measurements without a task-specific reason fails the review.

| Archetype | First-Fold Structure | Mid-Page Rhythm & Closing | Best For |
|---|---|---|---|
| **A. Full-Bleed Visual Hero + Overlapping Action Dock** | Edge-to-edge art-directed hero photo/3D scene with measured gradient scrim (`>= 4.5:1`), floating translucent/pill navbar, **overlapping `-mt-12` sculpted search or filter dock** (optional inverted-corner upper category tab ear), plus 1–2 floating contextual callout cards | Curated visual destination/product cards (`rounded-[20px]` with airy shadows) + asymmetric featured spotlight + full-bleed photographic closing CTA banner | Travel, real estate, booking platforms, multi-service portals, marketplace landing pages |
| **B. Diagonal & Chamfered `clip-path` Chapters + Pop-Out Subject** | Full-bleed dark atmospheric hero with oversized brand wordmark and solid high-contrast CTA; **angled `clip-path: polygon(...)` seams** cut cleanly between dark, bright off-white, and bold saturated brand chapters | Featured character, hardware cutout, or product visual breaks intentionally across a diagonal section seam (`z-20`, negative top margin) so chapters interlock in 3D space | Gaming, esports, automotive, hardware launches, youth/creator brands, bold studio agencies |
| **C. Organic Sculpted Contour & Wave-Mask Showcase** | Hero scene framed inside a fluid SVG `<clipPath>` wave contour interlocked with a companion metric/weather/status organic tile and floating preview card | Curved SVG wave section dividers (`<svg viewBox="0 0 1440 96">`), soft double-bevel card rims, horizontal destination/card rails, and interactive map/media preview strip | Hospitality, lifestyle apps, tourism, wellness, cultural & community portals |
| **D. Painterly Brush-Mask Editorial Storytelling** | Full-bleed sunlit/atmospheric hero photography with **mixed upright + italic serif accent phrase**, clean soft fade into editorial story | Story photos framed via **SVG brush-stroke `<mask>`** and tilted/overlapping 2–3 photo collages + **full-bleed tinted mid-page impact band** (large tabular counters + crisp circular icon marks) + atmospheric closing banner | Eco-tourism, conservation, hospitality, non-profits, architecture, culinary & heritage brands |
| **E. 3D Diorama / Miniature Stage Landing** | Bright atmospheric hero pairing bold two-colour display headline (`Primary Ink` + `Accent Word`) with a custom **stylized 3D miniature island/product diorama** on the right + single-row floating search/filter pill bar below | Crisp rounded cards with soft ground-tinted shadows, split mission band (`diagonal color block + real interior/product photo`), 5-item service row with custom 3D/duotone icons, and full-width dark closing footer | Property/proptech, fintech consumer apps, edtech, SaaS product marketing, smart home |
| **F. Immersive Illustrated Scroll Journey** | Full-bleed illustrated world hero with atmospheric depth layers, centered display title, and explicit scroll cue | Stepped visual path connecting illustrated chapter scenes (`LEVEL 01 -> 02 -> 03`) driven by `whileInView` / `useScroll` parallax and a closing interactive summary map | Creative developer portfolios, interactive product stories, annual reports, game studios |

---

## 2. Autonomous Visual Asset Pipeline (4-Tier Batch — Zero Manual Image Hunting)

A visual-led website cannot look finished if it ships empty gray boxes or bare text divs. Whenever the user does not supply photography, characters, or illustrations, **generate a cohesive batch of real visuals automatically right after locking the Brief** — never force the user to create images one by one.

### Step 1: Lock One Unified Style Anchor & Asset Manifest
Define **one shared `style_anchor`** applied verbatim to every prompt in the batch so lighting, color temperature, lens/illustration style, and mood match across the entire page:
- **Hero scene** (`16:9` or `4:3`, `public/images/hero-scene.png`): leaves clean negative space on the headline side (left 40% or bottom band) for legible text over a measured scrim.
- **Pop-out character / 3D focal subject** (`1:1` or `4:5`, `public/images/hero-subject.png`, when Archetype B/E/F applies): isolated on a clean solid or matching backdrop with crisp rim lighting.
- **2–4 Section / Feature / Card visuals** (`4:3` or `3:4`, `public/images/feature-01..03.png`): distinct subjects sharing the exact same `style_anchor`.
- **1 Full-Bleed Closing CTA / Impact Backdrop** (`21:9` or `16:9`, `public/images/cta-backdrop.png`): wide atmospheric horizon with calm focal contrast for overlaid copy.

### Step 2: Execute the Highest Available Tier Automatically
1. **Tier 1 — Native Host Image Generator (Parallel Batch — Preferred on Antigravity & Image-MCP Hosts)**:
   - When the host provides a built-in `image-generator` subagent or image-generation MCP tool, **dispatch all 3–6 manifest slots in parallel in a single turn** (each prompt prefixed with the locked `style_anchor`), save the resulting PNG/WebP files into `public/images/` (or `assets/images/`), and wire them directly into components.
2. **Tier 2 — CLI Batch Generator (`scripts/generate_assets.py`)**:
   - On CLI hosts without a built-in image subagent, write `.maxilun/assets-manifest.json` and run:
     `<python> "<skill-dir>/scripts/generate_assets.py" --manifest .maxilun/assets-manifest.json --out public/images`
   - Automatically detects `GEMINI_API_KEY` or `OPENAI_API_KEY` from the environment (zero hardcoded keys, workspace-confined writes only) and generates the full batch concurrently. Run `--plan` to print ready-to-dispatch parallel briefs for host-native image subagents.
3. **Tier 3 — 3D Studio Render (`maxilun-blender`)**:
   - When the Brief calls for stylized 3D characters, isometric dioramas, or product hardware renders and local Blender is installed, hand off asset rendering to `maxilun-blender` to output studio-lit transparent PNGs directly into `public/images/`.
4. **Tier 4 — Multi-Layer Illustrated SVG Fallback (Offline / Zero-Key Only)**:
   - Only when no native `image-generator`, no image API key, and no local Blender exist, craft multi-layer inline SVG editorial scenes, silhouetted landscapes, and custom geometric illustrations framed inside organic `<clipPath>`/`<mask>` shapes — never ship a bare gray placeholder box.

### Step 3: Wire Assets Safely (Zero CLS, Fast LCP, AA Contrast)
- Give every `<img>` explicit `width` and `height` (or fixed `aspect-[...]` container) so `CLS = 0`.
- Put `fetchpriority="high"` and `decoding="async"` on the single LCP hero image; put `loading="lazy"` on all below-the-fold images.
- Measure text-over-image contrast at the brightest region behind the copy using `scripts/color.py contrast <fg> <bg>` (`>= 4.5:1` body, `>= 3:1` display); add a directional scrim (`linear-gradient(90deg, rgb(8 16 28 / 0.72) 0%, rgb(8 16 28 / 0.15) 65%)`) whenever contrast is borderline.

---

## 3. Sculpted Website Recipes (Adapt Tokens to Origin)

### A. Mixed-Accent & Editorial Italic Display Headline
Pair one upright high-contrast display face with either an accent-colored key word or an italic editorial serif phrase:

```tsx
<h1 className="text-4xl md:text-6xl font-bold tracking-[-0.03em] leading-[1.06] text-[var(--ink-1)] text-balance">
  Meaningful Journeys{" "}
  <span className="font-serif italic font-normal text-[var(--accent)]">
    for a Brighter Tomorrow
  </span>
</h1>
```

### B. Diagonal Section Chapter Cut (`clip-path`) + Pop-Out Subject
Use responsive diagonal slices (`polygon`) on desktop and soften the angle on narrow viewports so text is never clipped:

```css
.chapter-diagonal {
  clip-path: polygon(0 4%, 100% 0, 100% 96%, 0 100%);
  padding-block: clamp(4.5rem, 8vw, 7rem);
}
@media (max-width: 767px) {
  .chapter-diagonal {
    clip-path: polygon(0 1.5%, 100% 0, 100% 98.5%, 0 100%);
  }
}
```

### C. Overlapping Sculpted Search / Action Dock with Tab Ear
Bridge a full-bleed hero image and the first content band physically without pushing the dock off-screen:

```tsx
<section className="relative z-20 -mt-12 mx-auto max-w-5xl px-4">
  <div className="inline-flex items-center gap-1 rounded-t-2xl bg-[var(--surface-1)] px-3 pt-2.5 pb-1 shadow-sm">
    {/* Category tab buttons with layoutId active pill */}
  </div>
  <div className="rounded-b-2xl rounded-tr-2xl bg-[var(--surface-1)] p-4 shadow-[0_20px_50px_-18px_rgb(15_23_42/0.16)] flex flex-wrap md:flex-nowrap items-center gap-3">
    {/* Inline aligned filter/search controls + 1 primary CTA */}
  </div>
</section>
```

### D. Organic Wave Section Divider & Scroll Choreography
- Separate hero photography from light content using a single clean inline SVG wave (`fill="var(--canvas-bg)"`, `aria-hidden="true"`, `preserveAspectRatio="none"`).
- Drive subtle hero depth parallax (`y: [0, 48]`) on the background media vs floating callout chip (`y: [0, -24]`) using compositor-only `useScroll` + `useTransform` (disabled under `useReducedMotion()` / `@media (prefers-reduced-motion: reduce)`), plus staggered `whileInView` (`viewport={{ once: true, amount: 0.2 }}`) reveals on destination/feature card grids.
- Never place fake scroll percentage badges or floating `Back to top` pills over hero or section copy (`scroll-gimmick-chrome`).

