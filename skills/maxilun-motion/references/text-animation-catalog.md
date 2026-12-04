# Text Animation Catalog

A named library of text effects for headings, labels, counters, and copy swaps, each written as a small machine-readable spec so the same effect can be rebuilt in CSS, WAAPI, GSAP, or Motion without re-deciding the numbers. Use this when a brief says "animate this heading" or names an effect, and you want a defensible default instead of an improvised one.

Pair it with `svg-typography-view-transitions.md` (variable fonts, SVG text), `css-transition-recipes.md` (label swaps and digit pop-in inside components), and `animation-craft.md` (compositor rules). The Purpose Gate in `SKILL.md` §5.1 still applies: an effect that does not answer one of its five questions is deleted, not tuned.

---

## 1. Spec Shape

Every effect below is a row of one record type. Keep this shape when you add or store an effect so tooling and handoffs stay uniform.

```json
{
  "id": "blur-settle",
  "family": "per-char",
  "split": "char",
  "role": ["hero-heading"],
  "trigger": "enter-viewport",
  "enter": { "ms": 520, "ease": "out-expo", "stagger_ms": 28, "from": { "opacity": 0, "y": 10, "blur": 6 }, "to": { "opacity": 1, "y": 0, "blur": 0 } },
  "exit": { "ms": 260, "ease": "in-soft", "stagger_ms": 8, "to": { "opacity": 0, "y": -4, "blur": 0 } },
  "swap": { "mode": "exit-then-enter", "gap_ms": 60 },
  "reduced": "opacity-only, 160ms, no stagger, no blur",
  "perf": "blur on at most 40 glyphs; drop filter after settle"
}
```

Field rules:

- `split`: `whole`, `word`, `line`, or `char`. The split decides cost and reading behavior, so it is part of the identity of an effect.
- `trigger`: `mount`, `enter-viewport`, `state-change` (value or label replaced), or `scroll-scrub`. Swap effects use `state-change`.
- `ms` is the duration of one unit. Total time is `ms + stagger_ms * (units - 1)`; cap the total (see the budgets in section 4).
- `y`, `x` are pixel offsets (scale them with font size above 48px: roughly `0.2em`). `blur` is in pixels. `scale` is a unitless multiplier.
- `swap.mode`: `exit-then-enter`, `crossfade` (overlap allowed), or `in-place` (units mutate without moving).
- `reduced` is mandatory. An effect without a reduced-motion row is incomplete.

### Easing tokens

| Token | CSS value | Feel and use |
|---|---|---|
| `out-expo` | `cubic-bezier(0.16, 1, 0.3, 1)` | Fast start, long settle; default for entrances |
| `out-quart` | `cubic-bezier(0.25, 1, 0.5, 1)` | Calmer entrance for body copy and labels |
| `in-soft` | `cubic-bezier(0.5, 0, 0.75, 0)` | Short exit that accelerates away |
| `inout-calm` | `cubic-bezier(0.65, 0, 0.35, 1)` | Whole-block moves that start and stop at rest |
| `step-1` | `steps(1, end)` | Hard cut per unit (typing, shared-axis staircase) |
| `spring-soft` | `linear()` token from `scripts/spring_linear.py` (stiffness ~180, damping ~16) | Overshoot of 4-8%, for playful pops only |

---

## 2. Effect Library

Durations assume text between 24px and 72px on a desktop viewport. Values are starting points to tune against the brief, not constants.

### 2.1 Per-character (short strings only, at most about 40 glyphs)

| id | trigger | enter ms / ease / stagger | From to To | Exit | Reduced fallback | Perf notes |
|---|---|---|---|---|---|---|
| `blur-settle` | enter-viewport | 520 / out-expo / 28 | opacity 0 to 1, y 10 to 0, blur 6 to 0 | 260 / in-soft / 8, opacity to 0, y -4 | Opacity only, 160ms | Filter on glyph spans is paint-heavy; remove `filter` after the last unit ends |
| `rise-chars` | mount | 420 / out-expo / 22 | opacity 0 to 1, y 0.6em to 0 (clipped by parent) | 220 / in-soft / 6, y -0.3em | Opacity only, 120ms | Needs `overflow: clip` on the line; transform only |
| `drop-chars` | mount | 420 / out-expo / 22 | y -0.6em to 0 | Mirror of `rise-chars` | Opacity only | Use for descending, "falls into place" meanings only |
| `stepped-type` | mount | 1 / step-1 / 45 | opacity 0 to 1, no motion | 200 / in-soft / 0 whole-line fade | Show full text immediately | Stagger sets the typing rhythm; keep lines short so the cadence reads as deliberate |
| `center-burst` | enter-viewport | 480 / out-expo / 24, delay by distance from center index | opacity 0 to 1, scale 0.85 to 1 | 220 / in-soft | Opacity only | Compute delay as `abs(i - mid) * stagger`; good for one emphasized keyword |
| `edge-converge` | enter-viewport | 480 / out-expo / 24, delay by distance from nearest edge | opacity 0 to 1, x toward center 12 to 0 | 220 / in-soft | Opacity only | Mirror image of `center-burst`; keep symmetrical strings |

### 2.2 Per-word (headlines and short statements)

| id | trigger | enter ms / ease / stagger | From to To | Exit | Reduced fallback | Perf notes |
|---|---|---|---|---|---|---|
| `word-drift` | enter-viewport | 560 / out-quart / 70 | opacity 0 to 1, y 8 to 0 | 240 / in-soft / 20 | Opacity only, 160ms | Cheapest per-word effect; default for keynote-style sentences |
| `word-pop` | enter-viewport | 520 / spring-soft / 80 | opacity 0 to 1, scale 0.9 to 1 | 200 / in-soft | Opacity only | Use `linear()` or Motion spring; overshoot clips at container edges, add padding |
| `word-depth` | scroll-scrub or mount | 600 / out-expo / 90 | scale 1.12 to 1, y 14 to 0, opacity 0 to 1 | 240 / in-soft | Static final state | Words feel layered; ensure z-order is stable (no `z-index` churn) |
| `depart-blur` | state-change | enter 420 / out-quart / 40; exit 340 / in-soft / 35 | Exit: y 0 to -10, blur 0 to 5, opacity to 0 | See left | Opacity crossfade, 140ms | Blur on exit only; cap at 12 words |
| `axis-stairs-y` | state-change | 1 / step-1 / 55 per word | Hard cut upward in a staircase, no easing | 1 / step-1 / 30 | Plain crossfade, 140ms | For sharp editorial swaps; no filters, almost free |

### 2.3 Per-line (paragraphs and editorial blocks)

| id | trigger | enter ms / ease / stagger | From to To | Exit | Reduced fallback | Perf notes |
|---|---|---|---|---|---|---|
| `line-lift` | enter-viewport | 640 / out-expo / 90 | y 100% to 0 inside a clipped line box | 300 / in-soft / 40, y -40% | Opacity only | Needs real line boxes (measure after fonts load, re-split on resize) |
| `line-flow` | enter-viewport | 560 / out-quart / 80 | x -24 to 0, opacity 0 to 1 | 280 / in-soft, x +24, opacity 0 | Opacity only | Left-to-right reading direction only; flip for RTL |

### 2.4 Whole-block (labels, buttons, section titles)

| id | trigger | enter ms / ease / stagger | From to To | Exit | Reduced fallback | Perf notes |
|---|---|---|---|---|---|---|
| `tiny-pop` | mount | 260 / out-quart / 0 | opacity 0 to 1, scale 0.97 to 1 | 160 / in-soft | Opacity only | The default polish for badges and eyebrow labels |
| `glint-pass` | enter-viewport | 900 / inout-calm / 0 | A highlight band sweeps via `background-position`, opacity 0.6 to 1 | none | Static text, no sweep | Gradient-clipped text; run once, never loop on body copy |
| `fade-through` | state-change | enter 180 / out-quart / delay 90; exit 120 / in-soft | Old fades out, new fades in after a short gap | See left | Same, it is already gentle | The safest label swap; use when width changes are small |
| `depth-swap` | state-change | enter 260 / out-expo; exit 180 / in-soft | New scales 0.96 to 1, old 1 to 1.03 and fades | See left | Crossfade only | Suggests moving between contexts rather than siblings |
| `settle-down` | mount | enter 380 / out-quart; exit 200 / in-soft | scale 1.03 to 1, opacity 0 to 1 | scale to 0.99, opacity to 0 | Opacity only | Quiet premium heading entrance |
| `focus-pull` | mount | enter 720 / out-expo; exit 300 / in-soft | blur 14 to 0, opacity 0.3 to 1 | blur 0 to 6, opacity to 0 | Opacity only, 160ms | One heading per screen at most; remove filter after settle (CMP-016 forbids heavy blur radii) |
| `axis-swap-x` | state-change | enter 260 / out-expo; exit 160 / in-soft | New x +20 to 0, old x 0 to -20 with fades | See left | Crossfade only | For sibling tabs or steps; direction follows navigation order |

### 2.5 Layout-aware builds (the line itself reflows)

Do not flatten these into a generic stagger; the neighbors have to move as each word arrives.

| id | trigger | Behavior | Timing | Reduced fallback |
|---|---|---|---|---|
| `center-build` | mount | First word appears centered; each next word enters from the right with a soft blur and the whole line slides left to stay centered until the phrase is complete | Word 420ms / out-expo; line recenter shares the same duration; word gap 160ms | Render the full phrase centered, fade only |
| `stack-drop` | mount | Each word drops in from above into its own line and pushes earlier lines down until a centered stack locks | Word 460ms / out-expo; push shares the duration; gap 180ms | Render the stack statically, fade only |
| `glide-reveal` | mount | The phrase container glides in from the left as one move while words appear by opacity in sequence | Container 520ms / out-quart; words 40ms stagger, 200ms each | Opacity sequence only, no glide |

Implement these by measuring each word once (after fonts load) and animating the container offset plus each word offset together, from the same clock. If you animate only the new word, the line jumps when the next word lands.

### 2.6 Counters and values

| id | trigger | Behavior | Timing | Reduced fallback | Perf notes |
|---|---|---|---|---|---|
| `count-up` | enter-viewport | Number interpolates from start to target, formatted each frame | 900-1400ms / out-quart; shorter for smaller deltas | Show the final value | Use `font-variant-numeric: tabular-nums` so width does not jitter; announce only the final value to assistive tech |
| `digit-roll` | state-change | Only changed digits roll vertically inside a clipped column | 320ms / out-expo; 30ms stagger left to right | Swap the value with a short crossfade | Keep one `aria-live="polite"` text node, hide the roller with `aria-hidden` |
| `digit-pop` | state-change | Changed digit fades in with a y drift of 6px, unchanged digits stay still | 220ms / out-quart | Instant replace | Cheapest counter swap; see `css-transition-recipes.md` |

---

## 3. Choosing an Effect

Work down this list and stop at the first match.

1. **Is the text being replaced rather than introduced?** Use a `state-change` effect: `fade-through` (default), `axis-swap-x` (siblings), `depth-swap` (context change), `axis-stairs-y` (editorial hard cut).
2. **Is it a number?** Use section 2.6. Never apply a character stagger to digits that carry data.
3. **Is the line longer than about 40 glyphs or on a mobile layout?** Use `word-drift` or `line-lift`; per-character effects on long copy cost frames and reading time.
4. **Is it the single hero heading?** One of `blur-settle`, `rise-chars`, `focus-pull`, `settle-down`. Pick by brand tempo from the Motion DNA step (utility products lean `settle-down`; editorial lean `rise-chars` or `line-lift`).
5. **Is it a label, badge, or button text?** `tiny-pop` or nothing. Labels that move every visit are noise.
6. **Does the narrative build a sentence word by word?** The layout-aware builds in 2.5, with a still, readable final frame.

Brand tempo shortcuts:

| Product character | Prefer | Avoid |
|---|---|---|
| Developer tool, dashboard | `tiny-pop`, `fade-through`, `digit-pop`, `stepped-type` for a terminal feel | `word-pop`, `focus-pull`, any stagger above 40ms |
| Editorial, luxury | `line-lift`, `word-drift`, `settle-down`, `glint-pass` once | Spring overshoot, per-character on paragraphs |
| Consumer, playful | `word-pop`, `center-burst`, `count-up` | Stacking two effects on one heading |
| Launch film | `center-build`, `focus-pull`, `blur-settle` | Anything slower than 1.2s total on a hero line |

---

## 4. Translating a Spec to a Stack

### 4.1 Common rules

- Preserve `split` exactly; it is part of the effect. Splitting changes the DOM, so put the full string in `aria-label` on the parent and mark every fragment `aria-hidden="true"`.
- Split after web fonts load (`document.fonts.ready`) and re-split on resize only for `line` effects. Split by grapheme where the language needs it (`Intl.Segmenter`), not by UTF-16 code unit.
- Total-time budget: hero text at most 1.2s from first to last unit; supporting text at most 700ms; repeated UI labels at most 250ms.
- Never animate layout properties. Transform and opacity only; `filter: blur()` is allowed for short runs and must be cleared at the end.
- Unit conversion: spec values are milliseconds. CSS accepts `ms`; GSAP and Motion want seconds.

### 4.2 Stack mapping

| Concern | CSS | WAAPI | GSAP | Motion / Framer Motion |
|---|---|---|---|---|
| Stagger | Set `--i` per fragment and `animation-delay: calc(var(--i) * 28ms)` | Per-unit `delay: i * stagger` | `stagger: 0.028` or `stagger: { each, from: "center" }` | `delay: stagger(0.028, { from: "center" })` or per-child `transition.delay` |
| Easing | Token CSS value, `linear()` for springs | Same string in `easing` | `CustomEase` for cubic-bezier, `ease: "expo.out"` as an approximation | `ease: [0.16, 1, 0.3, 1]` or `type: "spring"` |
| Keyframes | `@keyframes` with `animation-fill-mode: both` | `fill: "both"` | `gsap.fromTo` | `initial` / `animate` / `exit` with `AnimatePresence` |
| Replace swap | Toggle a class after `animationend` | `await anim.finished` then mutate | `timeline` with `onComplete` swap | `AnimatePresence mode="wait"` |
| Scroll trigger | `animation-timeline: view()` or `IntersectionObserver` adding a class | Observer then `animate()` | `ScrollTrigger` with `once: true` | `whileInView` with `viewport={{ once: true }}` |
| Cleanup | Remove class | `anim.cancel()` | `ctx.revert()` | Handled by unmount |

Two pitfalls worth naming:

- In GSAP, do not pass a top-level `duration` to a tween that also defines per-keyframe durations; one of them silently wins.
- When awaiting an animation promise inside a swap loop, add only the extra hold or gap timers. Sleeping the full phase duration as well doubles the wait.

### 4.3 Minimal WAAPI sketch (generic)

```js
function enterUnits(units, spec) {
  const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
  return units.map((el, i) => el.animate(
    [{ opacity: 0, transform: `translateY(${spec.y}px)` }, { opacity: 1, transform: "none" }],
    { duration: reduce ? 160 : spec.ms, delay: reduce ? 0 : i * spec.stagger, easing: spec.ease, fill: "both" }
  ));
}
```

Everything else (blur, exit, swap) follows by adding keyframe properties and awaiting `finished`.

---

## 5. Applying an Effect to Existing Copy

1. Keep the page's own text. Demo strings only appear in isolated previews.
2. If the page rotates phrases, loop the page's phrases in order; each cycle is exit, short gap, replace, enter, hold.
3. Reserve the container's final size before animating (min-height or measured box) so a swap never shifts surrounding layout.
4. Respect hold time: a replaced phrase stays fully visible for at least 1.5s plus 60ms per word before the next exit starts. Rotators pause on hover and focus.
5. One text effect per viewport region at once. Do not stack a heading effect on top of a scroll-reveal on the same node.

---

## 6. Failure Modes

| Symptom | Cause | Fix |
|---|---|---|
| Heading is read letter by letter by a screen reader | Split fragments are exposed | Parent `aria-label`, fragments `aria-hidden` |
| Text jumps when fonts load | Split and measured before the font swapped | Wait for `document.fonts.ready`, then split |
| Stagger feels slow on long strings | Total time grows with unit count | Cap total, switch to `word` or `line` split |
| Blurry text after the animation | `filter` or `will-change` left on | Clear both on `finished` |
| Layout shifts while swapping | Container height depends on current text | Reserve the larger height or use grid stacking |
| Digits wobble | Proportional numerals | `tabular-nums` |

## 7. Deliverables

- The chosen effect `id`, the filled spec record (with brand-tuned numbers), and the reduced-motion branch.
- The implementation in the project's existing animation stack, with split, cleanup, and font readiness handled.
- Evidence: a recorded frame sequence or screenshots at start, mid, and end, plus the reduced-motion result.
