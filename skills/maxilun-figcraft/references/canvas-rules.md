# FigCraft Live Canvas: Partitioned Multi-Writer, Geometry & Purity Rules

This reference defines the strict mechanical, geometric, and visual craft invariants for single-agent and multi-agent work on a live FigCraft canvas over MCP (`127.0.0.1:7979`).

## 1. Mathematical Canvas Boundaries (`parentId` Partitions)

1. The Coordinator / Product Manager creates root screen containers and top-level empty section frames (`Rail_Nav`, `Header_Bar`, `Workspace_Main`, `Detail_Inspector`).
2. Each section frame is assigned an immutable numeric `parentId`.
3. Each sub-agent or UI designer payload operates exclusively within its designated `parentId`. Targeting nodes outside this subtree or mutating root document attributes is prohibited.

## 2. Selection Independence (`select: false`)

1. FigCraft desktop maintains a single global selection state visible to human operators.
2. Automated agent mutations must never call `select` or depend on active selection.
3. Every `node.create` command inside a `batch` payload must include `"select": false`.
4. Every `set_properties`, `export`, or deletion call must pass explicit numeric IDs via the `ids` array parameter.

## 3. Atomic Batch Mutations & Installed-Font Verification

1. Group all mutations for a coherent layout block into a single `batch` payload using `"command": "node.create"` (and nested `"children"` where appropriate).
2. Always specify `"onError": "abort"` to prevent partially applied, broken layer trees.
3. Use `"as"` and `{"$ref": "<name>"}` to wire parent-child relationships in a single round-trip.
4. Probe font availability on the first text node and inspect `warnings`: if a chosen `fontFamily` is missing, immediately switch to an installed modern UI grotesque instead of letting FigCraft fall back to `Segoe UI`, `Arial`, or `Consolas`.

## 4. Prohibition of Global Undo / Redo

1. Undo and redo stacks in FigCraft are document-global.
2. Invoking `undo` during concurrent multi-agent turns rolls back edits across unrelated partitions.
3. When correcting errors, query the node with `get_node` and issue explicit `set_properties` or remove unwanted nodes by specific ID.

## 5. Relative Geometry, Auto-Layout & Zero-Clipping Rules

1. For child elements in freeform frames, `x` and `y` are relative to the parent frame's top-left corner `(0, 0)`.
2. For structured interfaces, use Auto Layout containers (`layout: "vertical"` or `"horizontal"`) with deterministic `gap`, `padding`, `sizingH: "fill" | "hug" | "fixed"`, and `sizingV`.
3. **Zero Text/Child Clipping (`text-or-child-clipping`)**: Cards, tiles, and list containers holding wrapped text MUST use `sizingV: "hug"` (or explicit height verified with `child.y + child.height <= parent.height - 12`). Never put multi-line copy inside fixed-height cards that slice off the bottom lines.
4. **Zero Graphic-Text Collisions (`text-illustration-overlap`)**: Never float decorative shapes, icons, or badges on top of headings or descriptions. Place illustrations in a separate Auto Layout column or reserved non-overlapping zone.
5. **Shadow Clipping Guard**: Never wrap drop-shadowed buttons inside a tight `clip: true` frame whose height equals the button height — leave `>= 16px` breathing room or keep `clip: false` on button row containers.

## 6. Visual Craft & Purity Gate Invariants (Enforced by `scripts/canvas_gate.py`)

Every FigCraft canvas must clear both 1:1 visual screenshot inspection and `python scripts/canvas_gate.py <inspect.json> --register showcase`:

1. **Reject Both AI Extremes**:
   - **Ban Paper-Archive Wireframes (`paper-archive-slop`)**: No `#FBF9F5` / `#F3EFE8` warm-cream presets, no double-line `kop surat`, no `"tidak ada bayangan"` flat rules, no bare `01/02/03/04` archive text lists.
   - **Ban Puffy AI-Dribbble Templates (`bubble-radius-monotony`, `symmetric-3-card-triad`, `colored-glow-shadow`, `pastel-icon-box`)**: No default midnight-navy + royal-blue + amber clone, no 3 equal-height chart cards stacked above a stripped avatar list, no `24px` bubble cards everywhere, no rainbow pastel rounded-square icon boxes (`CMP-021`), no glowing colored button shadows, no decorative corner concentric rings.
2. **Typography Discipline (`serif-dashboard-cliche`, `system-fallback-font`, `mono-label-overuse`)**:
   - Use an installed modern UI grotesque (`Plus Jakarta Sans`, `DM Sans`, `Figtree`, `IBM Plex Sans`, `Public Sans`, `Instrument Sans`, `Hanken Grotesk`, `Manrope`).
   - Ban editorial serifs (`Merriweather`, `Georgia`, `Newsreader`, `Lora`, `Playfair`, `Source Serif 4`, `Bitter`) on app/admin UI.
   - Ban raw OS defaults (`Segoe UI`, `Arial`, `Consolas`) as primary presentation artboard fonts.
   - Reserve monospace strictly for raw IDs, document codes, filenames, and tabular numeric columns — never section eyebrows or dates.
3. **Optical Restraint**: Pair crisp `1px` Origin-tinted hairlines with whisper-light neutral drop shadows (`alpha <= 0.08`, `radius 8–16px`). Keep operational workspace radii crisp (`10–14px` cards, `8–10px` controls).
4. **Navigation Icons & Task-First Layout (`zero-nav-icons`, `missing-data-viz`)**: Every primary sidebar nav item (`>= 4` routes) carries a clean 16–20px `VECTOR` icon directly on the surface (no pastel square cage). Prefer task-first Master-Detail Workbenches over equal 4-column stat strips or 3-card chart triads.
5. **Authentic Copy & Numeric Integrity (`greeting-headline`, `robotic-placeholder-copy`, `skill-example-cloning`, `CMP-003`)**:
   - Never use greeting headlines (`Selamat siang, ...`, `Welcome back, ...`); name the workspace/object.
   - Never use `Contoh Siswa A`, `User 1`, `0812-xxxx-xxxx`, `Lambang (placeholder)`, OR copy names/titles from skill docs.
   - Verify all numbers across cards, charts, badges, and tables add up consistently.
   - Zero Unicode emojis in UI text nodes; verify WCAG 2.2 AA (`>= 4.5:1` body, `>= 3:1` large text/boundaries).
