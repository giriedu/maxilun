# Feature Illustration: Abstract, Deterministic SVG Spot Art

How to draw a small illustration for a product feature (a docs card, an empty state, a settings section header, a changelog tile) as hand-built SVG that looks like the interface reduced to its recognisable parts. Complements `references/craft-layers.md` §4.8 (imagery) and `references/brand-logo-guidelines.md` §5 (banners); use this when the slot is a spot illustration, not a photo, hero, or logo.

The governing idea: **abstract the interface, not the idea.** The viewer should think "I see what this does", never "that is a screenshot". Roughly a fifth to a third of real UI fidelity survives; everything else is deleted.

---

## 1. When to Draw One, and When Not To

Draw one when a feature has a clear relationship to show (grouping, connecting, gating, sequencing, comparing, reviewing) and the surrounding page has a quiet slot for it. Do not draw one when:

- the screen is a working app view; real content is richer than any spot art (`craft-layers.md` §4.8)
- the feature has no shape to abstract ("settings") and the picture would be a generic panel
- the user wants a photo, a mascot, or a 3D scene; those are other briefs
- an image-generation model is the proposed tool; hairline geometry and set-wide consistency are exactly what such models drift on, so write the SVG directly

---

## 2. Brief to Motif

### 2.1 Four lines before any shape

1. **What it does**, one sentence in plain verbs.
2. **The relationship** it is about: group, connect, gate, sequence, compare, review, measure, collect.
3. **Two to four primitives** that carry that relationship (rows, cards, nodes, a toggle, a rail, a badge). More than five means the idea is not yet simple enough.
4. **One interaction cue** at most: a cursor, a check, a plus, or a highlighted row.

If the concept is truly ambiguous, offer two or three different metaphors in words before drawing. Different metaphors, never different styling of the same one.

### 2.2 Relationship to layout family

| Relationship | Family | Primitives | Example features |
|---|---|---|---|
| Group or categorise | Tabs over rows | Pill row, three list rows | Labels, folders, collections |
| Connect or integrate | Branch | Hub card, tiles, dashed links | Connectors, webhooks, SSO |
| Gate or permit | Matrix | Dot grid, avatar column, one filled cell | Roles, access, policies |
| Sequence over time | Rail | Vertical line, nodes, bar pairs | Audit log, history, onboarding |
| Compare or transform | Split | Two state cards, one arrow | Approvals, migrations, diffs |
| Collect or notify | Inbox | One raised card, one dot badge, a ghost card behind | Alerts, inbox, requests |
| Version or duplicate | Offset sheets | Two to three sheets offset by 6 to 8 units | Releases, drafts, snapshots |
| Measure | Meter | Three to five bars of unequal height, one accent | Usage, quotas, analytics |
| Search or find | Query | Input bar, rows with one highlighted | Search, filters, command palette |

In a set, no family appears more than twice in eight pieces, and at most two pieces use a full-width header card. A set where every piece is "header, then rows" reads as one picture repeated.

---

## 3. Grid and Geometry

One system for every piece in a family, so the set holds together without effort.

| Item | Rule |
|---|---|
| Canvas | `viewBox="0 0 192 144"`, no width and height on the root, no background rectangle (the page behind shows through) |
| Module | 8 units; every x, y, width, and height is a multiple of 4, and most are multiples of 8 |
| Safe area | 16 units inside the canvas on left, right, and top; the main panel may run off the bottom edge to say "there is more" |
| Centre of mass | Horizontal centre at x = 96, weight in the upper two thirds |
| Stroke | One width (1) and one colour (the line token) on every stroked shape. Hierarchy comes from fill, opacity, and elevation, never from stroke weight |
| Radius | Panel 12, card 8, chip and tile 4, bars fully round. Nested radius equals parent radius minus gap (`interface-engineering.md` §1.1) |
| Smallest meaningful part | 8 units. If an idea needs smaller parts, remove elements instead of shrinking them |
| Bars | Placeholder lines only, never real text. Heights 4 and 6; widths from {24, 40, 56, 72, 96}; always a short bar over a longer one, never equal |
| Padding | Equal top and bottom inside every card, verified by arithmetic (`content_top - card_top` equals `card_bottom - content_bottom`) |
| Separators | Filled rectangles 1 unit tall, not stroked lines |
| Icons | At most one, pulled from a real icon set with `python scripts/icon_lookup.py get <id>`, scaled to 16 or 20 units. Never draw a glyph by hand |

**Elevation.** One element carries depth: the thing being acted on. Draw its shadow as an offset duplicate shape (3 units down, ink at low opacity) rather than a filter. That keeps the file filter-free and identical in every renderer. Every card still gets the hairline stroke, because a shadow alone does not separate a white card from a near-white panel at small size.

**Overlap.** A float overhangs its panel decisively (8 to 16 units) or not at all. Nothing overlaps what it sits between: a connector ends at the edge of the shapes it joins, a rail starts at its first node, a glyph in a gap clears both sides by at least 2 units.

**Depth cues.** Allowed: fill step, opacity step, one offset shadow, one open edge. Not allowed: blur, glow, gloss, bevel, perspective, second gradient.

---

## 4. Colour from Tokens

Every fill and stroke is a CSS variable with a fallback, so the file works alone and themes when inlined.

| Illustration token | Alias of craft token | Role |
|---|---|---|
| `--ill-panel` | `--sunken` or `--surface` | Base panel |
| `--ill-card` | `--surface` | Floating card, chips |
| `--ill-line` | `--line` | The one stroke |
| `--ill-bar` | `--text-3` at 30 to 40% opacity (or a lightness step) | Placeholder bars, dots |
| `--ill-ink` | `--text-2` | Icon, one strong element |
| `--ill-accent` | `--accent` | At most two elements, one meaning |

Usage pattern: `fill="var(--ill-card, #ffffff)"`. Take fallbacks from the light theme. To follow a brand, tint panel and card slightly toward the brand hue (chroma under 0.02), keep bars neutral, and use the brand colour only as accent. Accent never carries meaning alone: check the piece in greyscale.

Variables do not cross into an SVG loaded through `<img>` or CSS `background-image`. Inline the markup to get theming, or export a flat per-theme file with resolved colours for those contexts. When inlining several pieces on one page, every `id` must carry the piece's slug so masks, clips, and gradients do not collide.

---

## 5. Determinism

The same brief must produce byte-identical SVG, every run, on every machine. That is what makes diffs reviewable and sets provably consistent.

1. Write the piece as data (family, rows, which cell is accent, the icon id) and render it with a pure function. No `Math.random`, `Date.now`, UUIDs, or iteration over unordered collections.
2. Variation inside a set comes from a seed derived from the slug (a simple string hash such as FNV-1a), used only to choose between equivalent options: which backdrop, which bar-width rotation, which row carries the accent.
3. Format numbers with a fixed precision (at most two decimals, trailing zeros trimmed). Emit attributes in one fixed order. Indent with two spaces.
4. Derive every `id` from the slug (`fade-audit-log`), never from a counter that depends on render order.
5. Prove it: generate twice, compare SHA-256. Commit the generator and the data with the output so a change to one constant moves the whole family.

Generate more than about eight pieces from one script; fewer can be adapted by hand from the nearest finished piece, keeping its panel, float, and card geometry and changing only the content.

---

## 6. Accessibility

- Informative piece: `role="img"`, a `<title>` (short name), a `<desc>` (one sentence of what it shows), and `aria-labelledby` pointing to both ids.
- Decorative piece next to a heading that already says the same thing: `aria-hidden="true"`, no title, and empty `alt` if exported as an image.
- No `<text>`. Labels live in the page, where they translate, scale, and are read by assistive tech.
- Parts that carry meaning (an accent dot meaning "active") also appear in the surrounding copy; the piece is never the only source.
- Non-text contrast: if shapes convey information, key edges need 3:1 against what they sit on; a purely decorative piece is exempt but should still not vanish in dark mode, so check both themes.
- Any animation is optional, short, and disabled under `prefers-reduced-motion: reduce`; the static frame must be complete.

---

## 7. Size Budgets

| Measure | Budget |
|---|---|
| Raw file | 4 KB or less (gzip typically under 1.5 KB) |
| Elements | 40 or fewer shapes; fewer than six content blocks |
| Defs | Two or fewer (a clip and one gradient at most); no filters, no masks if the open edge can be done by cropping |
| Distinct colour tokens | Six |
| Raster, fonts, external URLs | None |

---

## 8. Review Checklist

Render each piece at 160 px wide and at 320 px, light and dark, then check:

1. Reads as the feature with every label removed; would not be mistaken for a screenshot.
2. One dominant idea; two to five primitives; at most one cue.
3. Single stroke width and colour; no stroked icons.
4. Equal inner padding in every card; nothing smaller than 8 units carries meaning.
5. Centred, fills the canvas, weight in the upper two thirds.
6. At most one element with a shadow; no blur, glow, or gradient beyond the allowed one.
7. At most two accent elements; legible in greyscale.
8. Every id is slug-prefixed; title and desc present or aria-hidden set deliberately.
9. Under the size budget; no text, raster, or external reference.
10. In a set: layout families vary, language (stroke, radius, shadow, icon set) does not. Run `python scripts/slopscan.py` and look at the PNG from `python scripts/render.py`.

## 9. Failure Modes

- Composing from scratch each time: sets drift. Start from the nearest finished piece.
- Too much detail: ten rows, three badges, a chart. Cut until the idea survives at 160 px.
- Equal-width placeholder bars, which read as a loading skeleton.
- A different corner radius or icon family in one piece of a set.
- Theming broken by loading through `<img>`.
- Shadows or accent on several elements, so nothing leads.

## 10. Deliverables

- The SVG (inline-ready, tokens with fallbacks), one per feature
- Flat light and dark exports when the target cannot read CSS variables
- The generator and data file when more than a handful are produced
- A three-line note: feature interpretation, metaphor, primitives used (and why a new family was needed, if one was)
