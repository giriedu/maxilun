# Motion Direction and Audit

Two jobs in one file: (A) direct motion before it is built, by writing a concept, a motion system, and a runtime choice; (B) audit motion after it is built, with a scored rubric, required probes, severity levels, and a report template. Use A for new surfaces, B for reviews and pre-ship gates. Run both on premium launch work.

Related: `choreography-styles.md` (Motion DNA, style signatures), `animation-craft.md` (compositor invariants), `interactive-choreography-playbook.md` (GSAP, Motion APIs), `visual-reference-workflow.md` (reference-led work).

---

## Part A. Direction

### A1. Workflow

1. **Name the output target**: product UI, landing page, scroll story, social video, GIF, prototype, or an embedded asset. The target decides the runtime.
2. **State the job of motion** in one verb: orient, reveal, explain, confirm, compare, express brand, convert. If you cannot pick one, the surface needs less motion, not more.
3. **Define the first read**: what a visitor must understand in two seconds with no motion at all (what it is, who it is for, the main object, the primary action).
4. **Pass the still-frame gate**: the static first frame and the static final frame must each be shippable on their own. Do not animate a weak still; fix the composition first.
5. **Write the beat sequence** for each meaningful motion: setup, trigger, primary move, secondary support, hold, resolve. One hero object per beat; everything else is stillness that makes the hero visible.
6. **Pick the lightest runtime** that preserves the intent (A3).
7. **Specify tokens and reduced motion in the same pass**, then implement.
8. **Capture evidence and score** with Part B.

### A2. Interaction contract

- Frequent keyboard and form actions are immediate. Never delay focus or input behind an entrance.
- For occasional UI transitions start at 150-250ms with an ease-out curve; narrative or hero timing is specified separately and labelled as such.
- Every motion defines interruption (reverse mid-flight), exit, and cleanup. Repeated triggers settle to the latest requested state.
- Hover-only movement is gated with `(hover: hover) and (pointer: fine)`; every action stays reachable by touch and keyboard with a visible focus state.
- Continuous decoration pauses when hidden or off-screen. Meaningful progress or status stays visible.
- Reduced motion preserves content, hierarchy, and state through static or gentle opacity and color feedback. Do not initialize expensive scroll or 3D machinery merely to disable it afterward.
- Mobile is separate choreography, not a shrunken desktop timeline.

### A3. Runtime selection matrix

Choose the first row that fits; move down only when the row above cannot deliver the behavior.

| Need | Runtime | Choose it when | Avoid when |
|---|---|---|---|
| Hover, press, focus, small state change, skeleton, simple reveal | CSS transitions / `@starting-style` / `animation-timeline` | The change is one property group and needs no sequencing | You need orchestration across many nodes |
| Component choreography, presence, layout moves, gestures in React | Motion for React (`LazyMotion` + `m.*`) | State drives the animation and exits must animate | Page is not React, or the effect is a single hover |
| Pinned, scrubbed, snapped, or multi-element timelines; SVG or canvas targets | GSAP + ScrollTrigger | The sequence is authored, long, and needs precise control | Simple reveals a CSS rule can do |
| Interactive vector with state machine and input binding | Rive | Designers own a reactive character or control | Static loops |
| Portable non-interactive vector loop | Lottie / dotLottie | A designer exported it and bundle cost is acceptable | Text that must stay live and selectable |
| Spatial scene where depth is the message | Three.js / R3F | 3D is central and visually verified (`3d-scenes.md`) | Backend or abstract products (CMP-016) |
| Rendered video, social cutdown, exact text and layout in media | Remotion via `maxilun-cinecode` | The output is a file, not a live page | Interactive UI states |

Reuse the project's installed dependencies and existing tokens. Read the documentation for the installed version of any runtime before using its API; do not upgrade packages as a side effect.

### A4. Motion system sheet

Write this once per product and reference it from components.

| Block | Content |
|---|---|
| Thesis | One sentence: what motion does for this product and what it never does |
| Tempo | Utility, editorial, or immersive, with the evidence (comparable references) |
| Duration tokens | e.g. `instant` 90ms, `quick` 160ms, `base` 240ms, `slow` 400ms, `scene` 700ms+; map each to a use |
| Easing tokens | Enter, exit, move, spring; each with a CSS value |
| Stagger rules | Max units staggered, max total stagger time, direction |
| Distance rules | Typical translate in px or em, and the maximum |
| Properties allowed | Transform, opacity; filter only for short runs; layout properties never |
| Reduced-motion rules | What is removed, what replaces it |
| Hero moment | The single remembered motion (if any) and where it appears |

### A5. Site motion spec (use before substantial work)

Fill these fields; keep the answers short.

| Field | Prompt |
|---|---|
| Context | Brand, route, audience, primary user task |
| First read | What is understood with no motion in two seconds |
| Thesis | Motion job and what becomes clearer or more memorable |
| Still-frame verdict | Hero object, supporting elements, what stays still, what was removed |
| Motion map | Per motion: name, trigger, affected elements, initial, animated, resting state, and the six beats |
| Timing | Duration, delay, stagger, easing or spring, interruption rule, loop rule |
| Runtime | Chosen, why, fallback, files likely touched, asset needs |
| Reduced motion | Behavior, information that stays, motion removed, static replacement |
| Risk | Layout shift, paint or composite cost, autoplay or sound policy, focus impact, pause controls |
| Proof required | Desktop, phone, and reduced-motion captures; a short frame sequence; build result |

### A6. Select, Apply, Refine

For a component-level transition, inspect the before/after states, trigger, repetition rate, and input modes. Choose the smallest behavior that explains or confirms the change, using the runtime matrix in A3 and existing project tokens. Apply only after the user asks for implementation; for a review-only request, report findings and leave files untouched. Re-check the same trigger, including interruption or rapid repetition when relevant, and record the viewport, state, and method used. A screenshot is evidence of appearance only; frame rate, keyboard behavior, and interruption reliability require the corresponding runtime checks in B1-B2.

---

## Part B. Audit

### B1. Scope and evidence

Record before judging: exact revision or deploy URL, viewport sizes, input mode (mouse, keyboard, touch), motion preference, and the capture method. Label each check as source review, automated check, emulated input, physical device, or untested. A still screenshot cannot establish frame rate or interruption behavior; leave such categories unscored rather than guessing. If no browser is available, finish the source review and list runtime checks as pending.

### B2. Required probes

| Probe | What to observe |
|---|---|
| States | Load, hover, focus, press, route change, scroll, empty, loading, success, error |
| Keyboard | Visible focus, logical order, Escape closes, no command waits on an entrance |
| Touch | Every action available without hover; scrolling and taps still work during motion |
| Reduced motion | Content and hierarchy intact; large movement has a designed alternative, not just `animation: none` |
| Interruption | Open then close mid-transition, repeat rapidly; verify final state, focus, and cleanup |
| Navigation and resize | No orphan overlays, stuck scroll pins, duplicate listeners, stale transforms |
| Failure | Failed media or blocked JavaScript still leaves required content and controls |
| Performance | Measure on the target class of device; keep traces, frame captures, and subjective notes separate |
| Captures (GIF or video) | First frame works as a poster, loop point is clean, duration and file size suit the channel, captions where speech carries meaning |

### B3. Audit dimensions

Check each dimension and list findings against it.

| Dimension | Pass signals | Typical defects |
|---|---|---|
| Timing | Repeated UI under ~250ms; hero beats given a hold; consistent tokens | Everything 600ms+, mixed durations for the same kind of change, no settle |
| Easing | Ease-out entrances, short accelerating exits, one spring family | Linear on UI moves, ease-in on entrances, overshoot on dense tools |
| Scroll effects | Native scrolling preserved; scrub tied to content; mobile has its own plan | Scroll hijacking, pin that traps reading, parallax on text blocks |
| Loading states | Skeletons or progress that match final layout; no layout shift on arrival | Spinners with no context, content popping in and moving the page |
| Hover and press | Pointer-gated, immediate feedback under 100ms | Hover-only reveals, delayed press feedback |
| Hierarchy | One hero per beat, supporting motion quieter | Many things moving at once, text that moves while read |
| Reduced motion | Full story in reading order | No branch, or branch that hides content |
| Performance | Transform and opacity only, blur short-lived, observers disposed | Layout properties animated, always-on `will-change`, large blur on grids, offscreen loops |
| Implementation | Tokens, one orchestration layer, cleanup on unmount | Magic numbers, two libraries doing the same job, leaked listeners |
| Brand fit | Behavior recognizable without a logo | Generic template motion |

### B4. Scoring rubric

Score each category 0-3 and cite the evidence (file and line, capture, or probe result). Leave unobserved categories blank.

| Category | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Purpose | Decorative noise | Loosely related | Supports comprehension | Makes the interface clearer or more memorable |
| Timing | Jerky or slow | Inconsistent | Mostly smooth | Crisp and responsive |
| Hierarchy | Competes with content | Distracts | Guides attention | Choreographs attention |
| Brand fit | Generic | Weakly aligned | Recognizable | Ownable |
| Accessibility | No reduced-motion path | Partial | Has a path | Path is designed, not merely disabled |
| Performance | Drops frames | Heavy on mobile | Acceptable | Smooth on target devices |
| Implementation | Fragile hacks | Brittle | Maintainable | Tokenized, reusable, testable |

Pass bars (out of 21): public demo 15, product launch 18, flagship surface 20.

For flagship or launch surfaces also grade a 12-row excellence scorecard at 1-5 each (target 45 or more): intent, still frame, product specificity, hierarchy, choreography, timing, restraint, brand fit, usability, accessibility, runtime fit, evidence. Score below 38: ask what should stay still, which single motion deserves to be remembered, and whether a static diagram would explain it better. Score 38-44: shorten repeated motion, reduce stagger distance, add a clearer hold, remove one secondary move. Score 45 and above: package the pattern as tokens, add a poster fallback, store proof.

### B5. Severity levels

| Level | Meaning | Examples | Ship rule |
|---|---|---|---|
| Blocker | Breaks use, safety, or accessibility | No reduced-motion path for non-trivial motion; flashing above 3 per second; controls hidden or moving away; scroll pin traps reading; page weaker with motion off | Do not ship |
| Major | Clear quality or performance loss | Layout property animated in a loop; >50 staggered units; interruption leaves a stuck state; baked-in garbled text in generated media; heavy blur across a grid | Fix before launch |
| Minor | Polish gap | Inconsistent easing, one oversize distance, missing hold, console warnings | Fix when touched |
| Note | Observation or opportunity | Candidate for a token, a poster fallback, a shorter loop | Optional |

An automatic fail is any Blocker, or missing visual evidence on a request that asked for a score.

### B6. Common fixes

- Shorten transitions and cut stagger count.
- Swap layout properties for transform and opacity.
- Replace decorative motion with state-explaining motion.
- Add or redesign the reduced-motion branch.
- Move complex narrative motion to a controlled hero scene or to rendered video (`maxilun-cinecode`).
- Gate hover movement by pointer capability; pause offscreen loops.

### B7. Report template

```markdown
## Motion audit: <surface>
Revision / URL: ...   Viewports: ...   Input: ...   Motion preference: ...
Verdict: <ship | fix then ship | do not ship>   Score: <n>/21 (bar <n>)

### Findings
| # | Severity | Where (file:line or state) | Reproduction | Fix | Evidence |
|---|---|---|---|---|---|

### Scores
| Category | Score | Evidence |
|---|---|---|

### Probe results
| Probe | Result | Method (source / automated / emulated / device) |
|---|---|---|

### Not tested
<list, with the reason>

### Before and after (patch reviews only)
| Metric | Before | After |
|---|---|---|
```

## Failure Modes in the Audit Itself

- Scoring from a build log or a still image. Mark the category unscored.
- Reporting a library name as proof of smoothness. Measure.
- Auditing only desktop. Phone width, touch, and reduced motion are required probes.
- Listing fixes without file references or reproduction steps.
- Treating media-generation provider names as proof of capability or permission to spend.

## Deliverables

- Direction: motion thesis, system sheet, runtime choice with reasons, the filled site motion spec, reduced-motion plan, and the QA proof required.
- Audit: the completed report template with severities, scores with evidence, and an explicit not-tested list.
