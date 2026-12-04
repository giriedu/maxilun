# Interface Polish Details: The Last Five Percent

A catalogue of small rendering and interaction details that separate a finished interface from a working one. Much of the ground is already covered: concentric radii, layered shadows, image outlines, press scale, and interruptible transitions live in `references/interface-engineering.md` §1; tactile and hit-area basics in `references/tactile-interface-craft.md`; the motion budget in `references/motion.md`. This file adds only what those do not say, or says it more exactly, and points back for the rest.

Express every change in the project's own system (Tailwind utilities in a Tailwind project, custom properties in plain CSS). Token values come from `references/tokens.md`; nothing here introduces a new token set.

---

## 1. What Is New Here

| Topic | Already covered in | Added or sharpened below |
|---|---|---|
| Concentric radius | `interface-engineering.md` §1.1 | Nesting tests for three layers; when to stop (§2.1) |
| Layered shadow instead of border | `interface-engineering.md` §1.2 | Three-layer recipe, hover variant, dark-mode ring, usage table (§2.2) |
| Image outline | `interface-engineering.md` §1.3 | Outline vs border, offset, exclusions (§2.3) |
| Optical alignment | `tactile-interface-craft.md` §2 | Numbers per case, fix-in-asset rule (§3) |
| Hit areas | `tactile-interface-craft.md` §2, `measured-design-gates.md` §6 | Pseudo-element recipe, collision rule (§4) |
| Text rendering | `interface-engineering.md` §2.2, `tactile-interface-craft.md` §2 | Font smoothing, balance limits, tabular exceptions (§5) |
| Enter and exit | `motion.md` Budget | Split-by-chunk, soft exit, icon swap values (§6) |
| Transition hygiene | `motion.md` Performance | Property lists, `will-change` trigger (§7) |
| Icons | `tactile-interface-craft.md` §2 | Weight table, state recolour, RTL flip table (§8) |
| Review method | `ux-audit-matrix.md` | Slow-motion replay, finding table, verdict (§9) |

---

## 2. Surfaces

### 2.1 Concentric radius, applied

The formula is in `interface-engineering.md` §1.1. Extra rules for real components:

- With three layers (panel, card, button), compute from the innermost out: inner 8, card padding 8 gives card 16, panel padding 8 gives panel 24. Write the chain next to the tokens.
- Padding above about 24px, or deliberately lopsided padding (a card with a flush image on one side), means the layers are separate surfaces; pick each radius on its own.
- A child that touches the parent edge (a full-bleed image in a card) takes the parent's radius clipped by `overflow: hidden`, not its own smaller one.
- When one corner looks pinched in review, the cause is nearly always an inner radius equal to the outer.

### 2.2 Shadow in place of a border

Use a layered shadow only on surfaces whose edge exists to suggest depth: cards, popovers, bordered buttons. Keep real borders on dividers, table cells, input outlines (they need 3:1 against the page), and selected or focused states.

Light theme, three layers: a 1px ring at about 7% black, a tight lift (`0 1px 2px -1px` at 7%), and a soft ambient layer (`0 3px 6px -2px` at 5%). Express them with `oklch(0 0 0 / a)` so they work on any background. Define a rest and a hover variant (each layer a point or two stronger on hover) and transition `box-shadow` only.

Dark theme: drop to a single ring of `oklch(1 0 0 / 0.08)` (about 0.13 on hover). Layered depth shadows are invisible on dark grounds; elevation comes from lightness (`tokens.md`).

Do not put a border and a ring shadow on the same element; they double the edge. Keep `border: 1px solid transparent` only where forced-colours support is required (`interface-engineering.md` §1.2).

### 2.3 Image outlines

A 1px inset outline stops pale images dissolving into pale cards and dark images dissolving into dark ones.

- Use `outline` with `outline-offset: -1px`, not `border`; it adds nothing to layout and keeps the intended size.
- Colour is pure black at 10% in light themes and pure white at 10% in dark themes. A tinted neutral or the brand colour picks up the surface under it and reads as a dirty fringe.
- Apply to photos, avatars, and product shots. Skip transparent logos and illustrations, which have no edge to define.

---

## 3. Optical Alignment

Geometric centring is a starting point; the eye wants these corrections.

| Case | Correction |
|---|---|
| Button with text and icon | Padding on the icon side about 2px less than the text side (16 / 14) |
| Play triangle in a circle | Nudge about 2px toward the point |
| Chevron, arrow, star, caret | Fix the offset inside the SVG path or viewBox so no component carries a magic margin; margin of 1px only as a stopgap |
| Single line of text in a control | Trim to cap height (`text-box: trim-both cap alphabetic` where supported) or tune padding by 1px so descender-free labels sit at the visual centre |
| Round shape beside a square one | Round shape slightly larger (about 4%) to match perceived size |
| Icon beside a label | Align to the label's cap-height centre, not the line box centre |

Review by flipping between the screenshot and its mirror image; lopsidedness shows immediately.

---

## 4. Hit Areas

- Target at least 44 by 44 for touch and 40 by 40 in dense desktop UI (`measured-design-gates.md` §6 lists the real exceptions).
- When the visible control is smaller (a 20px checkbox, a 16px close icon), extend the clickable area with a centred absolutely-positioned pseudo-element on the control; do not enlarge the visible glyph.
- Two interactive elements never share hit area. Where an extended area would collide, shrink the pseudo-element until the neighbours are clear, keeping it as large as the gap allows.
- Pseudo-element extensions must not push the layout or create horizontal scroll at 320px.

---

## 5. Text Rendering

- **Font smoothing.** Set `-webkit-font-smoothing: antialiased` (and `-moz-osx-font-smoothing: grayscale`) once on the root. macOS otherwise renders body text heavier than the type scale intended. Per-element application makes weights inconsistent; other platforms ignore it, so it is safe globally.
- **`text-wrap: balance`** for headings, titles, short captions. Browsers only balance short blocks (about six lines in Chromium, ten in Firefox), so on a long paragraph it silently does nothing.
- **`text-wrap: pretty`** for paragraphs, list items, card text, and captions up to the length where reading is comfortable. It avoids one-word last lines and has no line limit. For very long articles and code, leave the default.
- **`tabular-nums`** on anything that changes or stacks: counters, timers, prices, table columns, scoreboards. Not on phone numbers, postcodes, version strings, or large decorative figures. Check the chosen face: some change the shape of `1` or the slashed zero, which is usually desirable but should be seen once.
- Do not introduce a typeface to satisfy a polish rule. These are rendering settings on top of whatever the Brief chose.

---

## 6. Enter, Exit, and Icon Swaps

The budget (when to animate, durations, distance, stagger limits) belongs to `motion.md`; where it differs from a figure below, `motion.md` wins.

- **Split the entrance by meaning, not by element.** For a once-per-visit entrance (a hero, a success screen), animate three or four semantic chunks (title, supporting text, actions) in reading order instead of one container or every word. Combine opacity with a short rise. Routine interactions (row hover, typing, tab switching) never stagger.
- **Exit softer than enter.** Move a small fixed distance (about 8 to 12px), not the full container height; fade; finish in roughly two thirds of the enter time. Use a full slide only when spatial context matters (a card returning to its list, a drawer closing). Remove at once when the motion tells the user nothing or reduced motion is on.
- **Swap icons with a three-property cross-fade.** When an icon changes with state (play to pause, bookmark to bookmarked), scale between 0.25 and 1, fade 0 to 1, and blur 4px to 0, over about 300ms with no bounce. With a motion library, key the swapped element and let presence handling run the exit; in plain CSS keep both icons mounted, stack one absolutely over the other, and toggle the three properties on each. Clear any blur filter after it settles and limit it to small icon-sized elements.
- **Do not animate first render.** Elements that start in their default state should not play their enter on page load; disable the initial animation on the swap container. Do not apply that to deliberate first-load entrances, whose whole point is the initial state. Test with a hard refresh.
- **Press feedback** is `scale(0.96)`; nothing below 0.95. Give shared button components an opt-out (a `static` prop) for controls where movement distracts (a submit that moves the layout, a destructive confirm), and never scale a disabled control.

---

## 7. Transition Hygiene

- Name every transitioned property. `transition: all` animates things nobody intended (padding after a theme change, colour on focus) and defeats optimisation. In Tailwind prefer `transition-[scale,opacity]` or `transition-transform` over `transition-all`.
- `will-change` only for `transform`, `opacity`, or `filter`, and only after a first-frame stutter is observed. Never `will-change: all`; never on properties the compositor cannot take (`background`, `padding`, `top`).
- Interactive changes use transitions so they retarget when the user reverses; keyframes are for one-way runs (`motion.md`).

---

## 8. Icons

| Rule | Detail |
|---|---|
| Weight follows adjacent text | Beside regular text (400) use about 1.5px strokes on a 24 grid; beside semibold (500 to 600) use 2px; one weight per set on a surface |
| One asset, recoloured | Draw with `currentColor`; hover, selected, and disabled come from colour and opacity in CSS, never from separate files |
| Outline by default, fill for active | Active tab, toggled bookmark, liked heart. The swap uses the §6 cross-fade |
| Render-size design | Test at the smallest rendered size (often 16px); use the set's native grids (16, 20, 24), not arbitrary scale factors |
| Accessible names | Icon-only controls get an accessible name; decorative icons are hidden from assistive tech |

For right-to-left locales flip directional glyphs (back and forward arrows, chevrons, send) and mirrored layouts; do not flip logos, check marks, clocks, pencils, or media-play controls. In composite icons, judge each part: an overlay badge may keep its corner while its base flips.

---

## 9. Reviewing Polish

1. **Slow it down.** Replay animations at 10% speed in the browser's animation panel and walk every state: rest, hover, focus, active, loading, empty, error. What feels slightly wrong at 10% is what is subtly wrong at full speed.
2. **Mirror and zoom.** Check optical alignment on the mirrored screenshot and at 400% on icon buttons.
3. **Keyboard and touch pass.** Confirm hover effects sit under `@media (hover: hover)` and press feedback is visible without a mouse.
4. **Report as a table**, grouped by principle, one row per systemic issue listing every location:

| Severity | Location | Before | After | Why |
|---|---|---|---|---|
| MEDIUM | `src/Counter.tsx:17` | proportional digits | add `tabular-nums` | value changes shift neighbours |

Severity follows `interface-engineering.md` §6.1 (HIGH blocks or misleads, MEDIUM damages hierarchy or consistency, LOW is isolated polish). Cap a quick review at five HIGH and MEDIUM findings; a full review reports everything it inspected, without padding. Add one to three rejected candidates (a change considered and declined, with the reason, such as "matches the shared surface token"). End with the verification actually run and a verdict: block while any HIGH remains, "needs changes" with MEDIUM or LOW, approve only when nothing actionable is left. Anything not exercised is `[UNVERIFIED]`.

## 10. Failure Modes

- Polishing before the layout and type are right; details cannot rescue structure.
- Adding press scale and icon blur to a dense tool where every click repeats them.
- Equal radii after a padding change because the formula was applied once and never revisited.
- Shadow-as-border everywhere, including dividers and inputs.
- Stacking a border, a ring, and a drop shadow on one card.
- Polish that exists only in one state: the hover is tuned and the focus ring is not.
