# Slide Deck Pipeline: From Brief to Exported PPTX

Produce a presentation as a chain of small, checkable artifacts instead of one giant generation. Each stage writes a file, passes a gate, and can be resumed from disk. Use for pitch decks, status reviews, training material, product walkthroughs, and "turn this document into slides" requests. A deck is a spoken argument with visual support; if the reader will study it alone, write a report instead (`business-reporting.md`).

---

## 1. Stage Map

| # | Stage | Artifact | Gate (must hold before the next stage) |
|---|---|---|---|
| 0 | Requirement interview | `brief.md` | Audience, decision, length, tone, delivery mode all filled |
| 1 | Source and research | `evidence.md` | Every number has a source; at least three data shapes available |
| 2 | Outline | `outline.md` | One-sentence core claim; one goal per slide; density curve passes |
| 3 | Slide storyboard | `slides/NN.md` | Each slide has title-as-claim, evidence, content budget, notes |
| 4 | Style lock and visual pass | `style.md`, rendered slides | Tokens frozen; render shows no overflow or collision |
| 5 | Speaker notes | notes inside storyboard | Timing sums to the slot; every claim has a spoken bridge |
| 6 | Export | `.pptx` plus preview | Opens in target app; fonts and notes verified |
| 7 | QA | rubric result | All blocking rows pass |

Resume rule: never trust memory of a previous session. Inspect which artifacts exist and validate the highest one; restart from the first missing or failing stage. Keep one run folder per deck so retries do not overwrite other work.

---

## 2. Stage 0: Requirement Interview

Ask in one grouped turn; skip anything already answered. Capture as fields, not prose:

- **Occasion and audience**: who sits in the room, what they already know, what they must decide or do afterward.
- **Single takeaway**: the sentence the audience should repeat tomorrow.
- **Length**: slide count and minutes. Rule of thumb for spoken talks: one content slide per 1.5-3 minutes.
- **Density preference**: sparse and visual, balanced, or dense reference deck (read, not presented).
- **Style direction and brand constraints**: existing template, color and font mandates, logos, forbidden claims.
- **Imagery policy**: user-supplied only, generated, decorative shapes only, or none.
- **Source scope**: use only supplied material, or research the web for supporting facts.
- **Language and delivery**: language(s), live or send-ahead, projector or screen share, whether notes are exported.
- **Review checkpoints**: whether the owner wants to approve outline, style, or each slide image.

---

## 3. Stage 1: Source and Research

Branch on the scope answer; never mix branches silently.

**Supplied material**
1. Flatten every input (documents, sheets, PDFs, an old deck) to plain text with tables kept as tables.
2. Skim and propose 3-5 narrative angles (for example mechanism-first versus value-first). Let the owner choose; record it in `brief.md`.
3. Distill to `evidence.md`: claims, numbers, quotes, examples, each tagged with file and location.

**Web research**
1. Set a round budget by topic complexity (familiar company intro: 2 rounds; trend analysis: 3; multi-angle competitive study: 4). Stop early when coverage is already sufficient; stop at the cap regardless and report gaps instead of searching forever.
2. After each round, self-grade coverage against the slide count: which slides still lack evidence?
3. Prefer primary sources; record URL and date per item.

**Evidence file shape.** Group into metrics (value, unit, period, source), comparisons (option, criterion, result), timelines (date, event), and quotes. A deck needs at least three of these shapes to avoid turning into paragraphs. Mark unverified items `[UNCERTAIN: reason]`; do not let a slide state anything stronger than its evidence.

---

## 4. Stage 2: Outline

1. Write the **core claim** in one sentence.
2. Choose a narrative frame: answer-first (conclusion, reasons, actions), situation-complication-question-answer, problem-solution-proof, what-why-how, or timeline. Open with the conclusion for decision audiences; build tension for persuasion and training.
3. Group slides into parts of 2-6 slides; name the logical relation between parts (progression, contrast, cause).
4. Give every slide **one goal sentence**. If it needs "and", split the slide.
5. Assign each slide a role (cover, agenda, section divider, evidence, comparison, process, close) and a density label: low, medium-low, medium, high, dashboard.
6. Validate the **density curve**: no three consecutive high slides, no three consecutive low slides, dividers and covers never dashboard, a dashboard slide has a calmer slide on both sides, and the last slide echoes the cover claim.
7. Attention is highest at the start and just before the end: put the conclusion and the ask in those zones, evidence in the middle.

---

## 5. Stage 3: Slide Storyboard

One small file per slide so a single slide can be re-run without touching the others. Fields:

- **Title as a claim** (a full statement, not a topic label): "Support cost fell 31% after self-serve launch", not "Support costs".
- **Goal**: the one sentence from the outline.
- **Anchor**: the single dominant element (number, chart, table, image, quote).
- **Supporting items**: at most three, each doing a job (explain, compare, prove, qualify).
- **Content budget**: card count, chart count, words per card, minimum body size. Budget comes from the density label and is frozen here; the design pass may not raise or lower it.
- **Chart or block type** chosen by the question: trend over time (line), ranking (sorted bars), composition (stacked or ring, few parts), flow (funnel), single KPI with delta, process (steps), contrast (two-column table).
- **Source line** for every figure.
- **Speaker note draft** and target seconds.

Cognitive-load guards: five or fewer key points per slide, chunk long lists into groups, keep an image and its caption adjacent, split a complex idea across slides rather than shrinking type. Test: remove 30 percent of the words; if the point survives, remove them.

---

## 6. Stage 4: Style Lock and Visual Pass

1. **Style lock** (`style.md`, frozen before any slide is rendered): palette with roles (background, text, primary accent, secondary accent, data colors), type roles with sizes, spacing scale, corner and border rules, one signature motif used sparingly, and the rule for what may never vary between slides. Pick a style from audience and venue (dark and high-contrast for projected keynotes in dim rooms; light for printed or screen-shared decks), not from fashion.
2. **Layout choice** per slide from the storyboard role: single focus, primary plus secondary, symmetric comparison, three columns, hero top with detail row, mixed grid for dense pages. Vary layouts across neighbors so the deck does not read as one template cloned.
3. **Hierarchy**: one primary anchor, support at roughly half its visual weight, labels quieter still. Contrast carries meaning; decoration never substitutes for structure.
4. **Render and review loop**: render each slide to an image at reduced scale, inspect in four passes: outer edges and footer, title, anchor and support zones, then spacing and alignment. Fix at the cause (restructure the layout, change the budget) rather than nudging margins. Re-render and verify each prior finding is actually gone; never declare a fix from code alone.
5. **Non-convergence rule**: if the same severe defect survives two rounds, stop patching the visual layer and return to the storyboard: reduce the content budget or change the layout.

Failure modes, with repair order payload, then support, then anchor proportions, then material and effects:
- **Underfill**: pretty slide, too little content.
- **Collapsed support**: a huge number with no explanation.
- **Anchor overreach**: the hero swallows the argument.
- **Decorative substitution**: glows and gradients standing in for structure.
- **Clone rhythm**: every slide shares layout and anchor relationship.
- **Overclaim**: the headline is stronger than the evidence.

---

## 7. Stage 5: Speaker Notes

- Notes are what the speaker says, not a copy of the slide. Open with the bridge from the previous slide, deliver the claim in spoken sentences, close with the handoff to the next.
- Budget seconds per slide and sum against the slot; leave 10-15 percent slack for questions.
- Put numbers a presenter must not misstate in the notes with their source.
- Mark pauses, demos, and audience questions. Keep each note scannable at arm's length: short lines, no dense blocks.

---

## 8. Stage 6: Export

| Route | How | Editable text | Fidelity | Use when |
|---|---|---|---|---|
| Native build | Construct the deck with a PPTX library from the storyboard; real text boxes, tables, charts | Yes | Limited to what the library draws | The owner will edit; corporate template exists |
| Image deck | Render each HTML slide to PNG, place one full-bleed picture per slide | No | Exact in any viewer | Distribution copy, effects-heavy design |
| Vector convert | Render HTML to SVG, translate shapes and text into native objects | Mostly | Good for flat design, weak on filters and blur | Need both fidelity and light edits |

Practical rules:
- Slide size 13.333 by 7.5 in (12,192,000 by 6,858,000 EMU) for 16:9. Number slides in natural order (2 before 10).
- Attach speaker notes through the notes page of each slide; verify they exist after save.
- Ship a hybrid when unsure: the image deck for presenting and the native deck for editing, and say which is which in the delivery note.
- Event-driven rendering: wait for font-loading completion before screenshots rather than fixed sleeps.
- Write `delivery-manifest.json`: slide count, route, fonts used, notes present, source list, known gaps.

---

## 9. Stage 7: QA Rubric

| Area | Blocking criterion | Evidence |
|---|---|---|
| Argument | Core claim stated; each slide advances it; ending echoes the opening | Outline walkthrough |
| Evidence | Every figure traceable to `evidence.md`; no claim beyond source | Source line per slide |
| Density | Matches storyboard budget; no slide over budget; curve rule passes | Counts per slide |
| Legibility | Body text readable at the back of the room (not below the style minimum); contrast at least 4.5:1 | Render check |
| Layout | No overflow, overlap, clipped text, or page-number collision at export size | Rendered images |
| Consistency | Same type roles, spacing, and terminology throughout | Style lock diff |
| Notes | Present on every content slide; total time fits the slot | Notes export |
| Export | Opens in the target application; fonts resolve; images not blurry; file size sane | Open and page through |
| Accessibility | Reading order sensible, alt text on meaningful images, color never the only signal | Outline view |

A slide failing any blocking row returns to the earliest stage that owns the defect. After three failed attempts on one slide, mark it blocked, finish the others, and report the blocked slide with its failure history; the owner decides whether to simplify, hand-fix, or drop it. Never ship a silently skipped slide.

---

## 10. CJK Content Considerations

- **Font stacks**: declare a Chinese, Japanese, or Korean face explicitly with a fallback chain (for example a system UI face, then an open-licensed pan-CJK family). Missing fonts on the export machine render as empty boxes; check the target machine, embed fonts if the format allows, or choose the image route.
- **East Asian typeface slot**: PPTX stores Latin and East Asian font names separately. Native builders that set only the Latin name leave CJK text on the application default; set the East Asian name on each run too.
- **Line breaking**: CJK has no spaces, so allow breaks between characters, honor the rule that closing punctuation and small kana never start a line, and keep Latin words and numbers from splitting mid-token.
- **Width budget**: a CJK character is about one em wide. At 28 px, a 1,000 px card holds roughly 30 characters per line; plan titles at about 12-20 characters and cards at 40-60 characters, which is less than English word-count intuition suggests.
- **Emphasis**: avoid italics (they distort strokes); use weight, color, or a marker band, and keep bold rare because heavy CJK weights clog at small sizes.
- **Minimum size**: set body text one step larger than for Latin (strokes are dense); do not go below 14 pt equivalents for projected material.
- **Punctuation**: use full-width marks in CJK sentences and half-width inside Latin phrases; do not mix the two within one sentence. Pick one quote style per deck.
- **Mixed script spacing**: keep a consistent thin gap between CJK and Latin letters or digits, or none at all; whichever you pick, apply it everywhere.
- **Numbers and units**: follow the audience's magnitude convention (ten-thousand and hundred-million groupings for Chinese-language finance) and say the unit in the axis label; keep date format uniform.
- **Bilingual slides**: pair the two languages on separate lines with the primary language larger; expect text length to differ by language and give each a budget.
- **Notes language**: write speaker notes in the language that will be spoken; keep proper nouns in their original spelling at first mention.

---

## 11. Deliverables

`brief.md`, `evidence.md`, `outline.md`, one storyboard file per slide, `style.md`, rendered preview images, the final deck file(s), a QA result table, and a delivery note naming the route, fonts, and any blocked or uncertain items. Label unverified claims in the deck itself, not only in the chat.
