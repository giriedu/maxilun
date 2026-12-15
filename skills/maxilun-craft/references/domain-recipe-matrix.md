# Domain-to-Recipe Matrix: First-Fold Archetypes & UI Motion Binding

> **Status**: Reference Document  
> **Specialists**: `maxilun-craft`, `maxilun-motion`, & `maxilun-scaffold`  
> **Purpose**: Worked starting points, not presets. Each row shows one coherent answer for a domain (hero, motion, type pairing, theme, seed data) so you can see how the pieces fit. Use a row as evidence for your own Direction: keep what the Brief's Origin supports, replace the rest, and say why. Shipping a row unchanged (same font pair, same theme, same recipes) makes every product in that domain look alike, which is the averaging this skill exists to stop. Topology comes from the Brief (`references/craft-layers.md` 4.1 wins); a row's hero archetype is a candidate, not a mandate.

---

## 1. Domain-to-Recipe Mapping Matrix

| Domain Category | First-Fold Archetype (`hero-section-archetypes.md`) | Micro-Interaction Recipes (`ui-motion-recipes.md`) | Font Pair Candidate (web font; see note) | System-Stack Fallback (no network) | Visual Direction Candidate (`visual-direction-selection.md`) | Day-1 Realistic Seed Invariant (sample, `contoh`) |
|---|---|---|---|---|---|---|
| **1. EdTech / School / CBT / LMS** | `HERO-EDTECH-01`: Asymmetric Split-Screen Live Academic Ledger (Ticker status, quick student lookup, announcement ribbon) | `SlidingPillNav` (Section 1), `AccordionItem` (Section 5), `HoldToConfirmButton` (Section 2.A) | `Figtree` (Display/UI) + `Newsreader` (Editorial) | `system-ui, "Segoe UI", Roboto, sans-serif` UI; `Georgia, serif` for headings only | Theme 12: *Warm Academic Editorial* (`oklch(0.97 0.01 75)` warm paper / deep walnut) | Domain example (school portal): 15 student records (ID, cohort, scores, schedule, module state); swap schema to active domain |
| **2. B2B SaaS / Operational Dashboard** | `HERO-SAAS-02`: Asymmetric Command Workbench (Dual-pane telemetry, live status dot, keyboard shortcut launcher) | `MagneticButton` (Section 2.B), `MultiStepDrawer` (Section 3), `ExpandableDataRow` (Section 5) | `IBM Plex Sans` + `Commit Mono` (tabular-nums) | `system-ui, "Segoe UI", Roboto, sans-serif` + `ui-monospace, Consolas, monospace` for figures | Theme 01: *Obsidian Command Deck* (`oklch(0.12 0.01 260)` deep space / hairline border) | 20 workspace members, tenant roles (Admin, Operator, Viewer), API latency telemetry |
| **3. Administrative / Financial / Cashier** | `HERO-LEDGER-03`: High-Density Tabular Masthead (Zero cards, border-separated data matrix, audit trail) | `SegmentedControl` (Section 1), `AnimatedFilterChips` (Section 1.B), `ReversibleActionToast` | `Familjen Grotesk` + `Public Sans` (tabular figures) | `system-ui, "Segoe UI", Roboto, sans-serif` with `font-variant-numeric: tabular-nums` | Theme 08: *Technical Swiss Ledger* (High-contrast neutral black & crisp paper white) | 30 financial transactions (`BIGINT` minor currency units), invoice status, reconciliation log |
| **4. E-Commerce / Store / Booking** | `HERO-COMMERCE-04`: Tangible Showcase Deck (Interactive 3D perspective card tilt, floating price tag, quick cart drawer) | `InteractivePerspectiveCard` (Section 4), `CartFlyAnimation`, `SpringScaleTap` | `Bricolage Grotesque` + `Albert Sans` | `system-ui, "Segoe UI", Roboto, sans-serif`; weight 600 for headings | Theme 24: *Tactile Studio Minimal* (Muted stone surfaces with vivid spot accent) | 12 domain catalog SKUs, pricing tiers, real stock quantities |
| **5. Developer Tools / AI Agent Workbenches** | `HERO-DEVTOOLS-05`: Dark Atmospheric Terminal Sandbox (Live prompt-to-response split, syntax-highlighted code block) | `LiveConsoleStream`, `TokenPillShuffle`, `ShimmerWaveSkeleton` | `IBM Plex Sans` + `Red Hat Mono` | `system-ui, sans-serif` + `ui-monospace, Consolas, monospace` | Theme 03: *Deep Space Terminal* (Rich charcoal `oklch(0.10 0.01 270)`) | 10 execution trace events, model parameters (temperature, max_tokens), latency p95 |

**Font note.** The pairs are candidates, not mandates. The Brief's Delivery line decides: when the delivery has no network (offline school PCs, single HTML file, no CDN), use the system-stack fallback column; a web font pair is allowed only when Delivery says network access or self-hosted woff2 is available. Even then, replace the candidate if the Origin points elsewhere (`references/craft-layers.md` 4.3), and write the reason in DECISIONS. The matrix covers five domains only; Indonesian public-service and school-office contexts are not rows, so reason from the Brief instead of forcing the nearest row.

---

## 2. Integration Protocol During Scaffolding

When a new project is bootstrapped via `maxilun-scaffold` / `greenfield.py`:
1. **Identify the nearest row**: Map the prompt (e.g. "website sekolah", "portal ujian CBT", "sistem absensi") to the closest of the 5 rows above as a reference point; most products fit none exactly.
2. **Compose the hero** (the generated `FirstFoldHero.tsx` / `index.html` hero is a structural stub to be redesigned from the Brief, not a finished design):
   - Write the Hero component into `src/components/hero/FirstFoldHero.tsx` (or `index.html` for GAS) using the code blueprint from `references/hero-section-archetypes.md`.
   - Never generate a bare generic centered hero (`LAY-TEL-01`).
3. **Add motion only where it explains state** (recipes in `../maxilun-motion/references/ui-motion-recipes.md`):
   - Write the designated motion primitives into `src/components/ui/` from `../maxilun-motion/references/ui-motion-recipes.md`.
   - For React/Next.js: use `framer-motion` or CSS spring variables.
   - For GAS/vanilla HTML: use lightweight zero-dependency CSS keyframe animations.
4. **Seed Realistic Domain Data**:
   - Populate the initial state with the Day-1 Realistic Seed Invariant only for a demo or prototype, and label it as sample (`contoh`). Never invent policies, prices, legal facts, testimonials or metrics presented as real. A production surface shows the user's real data or a designed first-use empty state, never a silently fake one.
5. **Enforce Mechanical Purity**:
   - Run `slopscan.py` on the generated files to ensure zero emoji icons (`CMP-003`), zero pastel rounded boxes (`CMP-021`), and zero white-box monoculture (`LAY-014`).

