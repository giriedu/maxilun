# Copywriting Systems: Article CTAs, Hooks, Prose Guides & Tone Guides

Four reusable copy systems for long-form publishing: how to close an article with one conversion ask, how to open it, how to codify the writing mechanics of a person or brand (the prose guide), and how to codify its emotional posture (the tone guide). Each system produces a written artifact another writer can apply without the author present. Sentence-level cleanup lives in `human-prose-discipline.md`; interface strings and error text stay there too.

---

## 1. Routing

| Request | Section | Artifact |
|---|---|---|
| "What goes at the bottom of this post" | 2 | CTA brief |
| "Better first paragraph / headline" | 3 | 3-4 distinct hook options |
| "Write our house style / banned words / sentence targets" | 4 | `PROSE.md` |
| "Define how we sound, adapt it to a new channel" | 5 | `TONE.md` |
| "Make this draft stop sounding machine-written" | 6 | Edited text + change summary |

Order when building a content factory from zero: tone guide, then prose guide, then hook and CTA banks that cite both. Voice is the fixed personality; tone is its modulation per situation; prose is the measurable mechanics. Never rewrite voice per channel: that is a rebrand, not an adaptation.

---

## 2. End-of-Article CTA Design

A bottom-of-page ask is a function of three inputs: the **objective** (one action), the **audience relationship** (stranger, returning reader, existing member), and the **publishing context** (personal essay, paid newsletter, company blog). Missing any input produces a generic "Subscribe for more".

### 2.1 Intake (ask only what the draft cannot answer)

1. Context: independent writer, newsletter publication, or company content blog.
2. Primary objective, singular: subscribe, follow, lead capture, trial, demo booking, purchase, community join, reply, reader support, or try-it-now. If the owner lists several, force a ranking; extras become secondary links at most.
3. Reader relationship and funnel stage: discovery, evaluation, or ready-to-act; "not applicable" is valid for essays and journalism.
4. Constraints: length, brand voice, no pop-ups, language and formality.

### 2.2 Pattern selection

| Context + objective | Pattern |
|---|---|
| Personal writer, wants subscribers | Signature line: one sentence, what arrives and how often, one field |
| Personal writer, wants tool usage | Inline action: the command, link, or demo right after the last paragraph, source link beside it |
| Personal writer, wants support | Plain funding link with what the money buys |
| Newsletter, growth | Forward/share prompt plus native subscribe widget |
| Newsletter, paid conversion | Value-gap tease: name one concrete thing the paid tier shows next |
| Any context, engagement | One specific question the reader can answer in a sentence |
| Company blog, early funnel | Transitional asset: checklist, template, or script offered for an email |
| Company blog, mid funnel | Asset offer plus a quiet direct link |
| Company blog, late funnel | Direct action with risk reversal (cancel anytime, no card) |
| Community | Invite with a live count or one real member quote |

Push back when the ask and the reader mismatch (demo booking under a beginner tutorial). Offer the better pattern, explain the failure, then deliver the original only if the owner insists, with the risk named.

### 2.3 Copy anatomy

- **Value line**: the specific thing received, with cadence or format ("One teardown of a failed launch, Thursdays").
- **Proof line**: one honest signal co-located with the ask: reader count, named recommender, star count, short testimonial. Omit if none is true.
- **Button**: completes the sentence "I want to ___". Verb + concrete outcome, never "Submit" or "Subscribe" alone.
- **Risk reversal**: only where the reader pays in money or data; one short line.
- Write in the article's language and register; mirror the publication's cadence rather than a landing-page voice.

### 2.4 Layout and placement

- One primary action per page. A secondary text link is allowed; equal-weight competing buttons are not.
- Place after the final paragraph and before related posts. Add a mid-article repeat only for long guides, and only for a different, lighter action.
- Visual weight follows relationship: low for essays, medium for newsletters, high for late-funnel company pages.
- Keep the block inside the reading column width; no full-bleed banner, no motion on scroll.

### 2.5 Persuasion mechanisms

Default is none: a precise value line carries the ask. Use a mechanism only when it is literally true: a real deadline, a real seat cap, a real count, a real free asset. Fake urgency, invented scarcity, and manufactured curiosity cost more trust than they earn, especially with skeptical or returning readers.

### 2.6 Test plan

Skip experiments below roughly 1,000 monthly readers or without per-CTA click and downstream tracking; improve the baseline instead. Otherwise test one variable at a time in this order:
1. Number of asks (one vs. two).
2. Value line and offer specificity.
3. Button wording and proof placement.
4. Mechanism on/off.
5. Placement and visual weight; color last.
Record hypothesis, metric (click-through and completed conversion), minimum run length of two full weekly cycles, and a stop rule before launch.

### 2.7 Accessibility gate

- Text contrast at least 4.5:1 (3:1 for large text); button borders and focus ring at least 3:1.
- Hit area at least 24 by 24 CSS px, aim for 44 by 44; 8 px gap between adjacent targets.
- Real `<button type="submit">` inside a `<form>` for submissions, `<a>` for navigation; visible label on the field, not placeholder-only.
- Visible focus style, full keyboard path, no meaning carried by color alone, respect `prefers-reduced-motion`.

### 2.8 Deliverable

Archetype and reason, exact value/proof/button/risk lines, placement and weight, mechanism (or "none, and why"), first test with sample-size note, accessibility results, and the two anti-patterns this draft is most at risk of (competing CTAs, vague button, theatrical urgency, mismatch between stage and ask).

---

## 3. Hook Formulas

A hook has one job: make the reader want sentence two. Every hook pulls one or more of five levers.

| Lever | Mechanic | Hook forms |
|---|---|---|
| Open a gap | Pose something unfinished the reader needs closed | curiosity gap, honest question, open loop |
| Break a prediction | Contradict the reader's prior | contrarian claim, definition reversal, surprising number |
| Drop into a scene | Specific sensory frame, no setup | scene opener, concrete detail, dated anchor |
| Promise a payoff | Bounded outcome the reader wants | benefit with a number or time bound, problem-first, conditional ("if you do X") |
| Borrow weight | A name, figure, or quote that carries authority | named actor plus a specific action, quote then disagreement, sourced statistic |

Strong hooks combine two levers (a dated scene that is also an open loop).

### 3.1 Procedure

1. Confirm topic, audience, language, length, venue.
2. Draft 3-4 hooks from different levers, two candidates each, with different angles (different anecdote or number), not rewordings.
3. Always include one intellectual, one sensory, and one reader-direct option.
4. Let the author choose; then state what the choice commits the next paragraphs to (a contrarian opener owes a defense; a scene owes a resolution or a deliberate delay; an open loop must be paid off).
5. If the author already has an opening, treat it as option zero.

### 3.2 Fit by article type

| Article | Reach for | Avoid |
|---|---|---|
| Technical deep dive | concrete detail, number, contrarian, problem-first | confession, long scene |
| Personal essay | scene, confession, time anchor | bold claim |
| Opinion | bold claim, reversal, quote and disagreement | gentle windup |
| Tutorial | problem-first, promise, conditional | historical vignette |
| Reported piece | detail, time anchor, scene | slogan claims |
| Newsletter issue | confession plus open loop, conditional | dictionary opener |

### 3.3 Titles

A title competes for the click; the hook earns the next sentence. Open a gap the article really closes: vague gives no foothold, over-specific removes the reason to click. Honest tension beats bait. Useful shapes: "Why [belief] is wrong", "[Number] [mistakes] in [context]", "How to [task] without [constraint]", a bracketed format tag such as [Benchmark] or [Template]. Display limits to respect: search results 50-60 characters, newsletter subject 30-50 with the signal in the first 30, social long-form first line under about 140. Run each shape past two checks: does the title give away the whole answer, and does the article deliver what it implied?

### 3.4 Hook failure list

<!-- prose-scan: allow stock-opener - quoting rejected hook clichés -->
Reject: throat-clearing worlds ("in today's fast-paced..."), "have you ever wondered", unsourced "studies show", misattributed quotes, three rhetorical questions in a row, "imagine a world", unrationed vulnerability, and any promise larger than the payoff. For machine-pattern vocabulary see `human-prose-discipline.md` sections 4 and 8. In French or other markets with higher marketing skepticism, lower the promise size and keep roughly 70 percent information, 30 percent mystery.

---

## 4. PROSE Guide Builder

Output: `PROSE.md`, the observable mechanics of how a person or brand writes. Tone is the music; prose is the score. Two brands with the same tone can have non-interchangeable prose.

### 4.1 Modes

- **Build** from discovery interview (plus tone guide if present).
- **Audit** a corpus first when one exists (30+ pieces): measured patterns beat invented ones.
- **Adapt** an existing guide to one more channel group.

### 4.2 Discovery inputs

Mission in one sentence; category posture (follow, adjacent, challenge, outsider); audience reading age, expertise, patience, locale; author archetype; objective per channel; channel groups (long-form, social, email, marketing copy); legal and confidentiality limits.

### 4.3 Five layers (each rule needs a one-line "why")

1. **Lexicon**: use/avoid table of 50-200 entries, every ban paired with a replacement; term ledger for product names and casing; jargon allowance per channel; acronym policy; foreign-word policy; depth level (layperson, practitioner, expert) per channel.
2. **Syntax**: target mean sentence length for the category, at most about 10 percent of sentences at 25+ words, at least 15 percent at 8 or fewer; clause depth; active voice default with an exceptions list; paragraph size.
3. **Rhythm**: variance target (standard deviation of at least 6 words per 100-word window), a short breath sentence every 3-5 sentences, callback and repetition policy, white-space cadence.
4. **Structure**: opening types (section 3), closing types (section 2), transitions, heading style (sentence case, front-loaded), list rules (3-7 parallel items), link-text rule (describe the target, never "here").
5. **Voice markers**: 5-12 signature moves, recurring images, taboos, rationed tics. Unrationed markers decay into self-parody.

### 4.4 Punctuation and formatting policies

Declare a position for each: em dash, semicolon, colon, ellipsis, parentheses, bold, italics, exclamation, Oxford comma, capitalization, quote style, heading depth, code block rules, image alt text, table use. Silence on a mark becomes inconsistency across writers.

### 4.5 Measure before locking numbers

Count words and sentence lengths on a 1,000-word sample; cross-check reading level on five pieces; grep each candidate banned word in the corpus and ban only what actually drifts in. Read three pieces aloud and mark breath points. Run an adversarial pass: flag every sentence that does not earn its place and every unanswered reader question; sort findings into signature, default, noise, liability.

### 4.6 Channel and language overrides

Per channel group record deltas only: sentence and paragraph length, hook types, closing types, link and format rules. A multilingual brand gets one guide per language with a shared-pillars note; do not translate a single guide (word counts differ roughly 20 percent between English and French).

### 4.7 Output skeleton

Cover and version; 5-8 falsifiable prose pillars; voice-versus-tone note; the five layers; punctuation and formatting policies; channel overrides; language notes; a sample bank (at least 10 before/after pairs, 3 exemplar pieces, hook and CTA banks); do/don't annex; changelog. Keep it applicable line by line: cut anything an editor cannot turn into a concrete edit. Re-audit yearly.

---

## 5. TONE Guide Builder

Output: `TONE.md`, plain markdown with stable section names so other writers and tools can parse it.

### 5.1 Build sequence

1. **Discovery**: category, markets and languages, goal per channel, audience persona, channels in scope, reading age, risk tolerance, three admired and three anti-reference voices, founder-voice role, regulatory limits, localization strategy. For regulated or unusual categories (health, finance, defense, politics, faith, crypto) research norms first; do not apply consumer defaults.
2. **Dimensions**: place the voice on four scales: funny/serious, formal/casual, respectful/irreverent, enthusiastic/matter-of-fact. Lean clearly to one side on at least three; all-midpoint voices are forgettable.
3. **Attributes**: 3-5, each in "X but never Y" form with a one-line definition, three do, three don't, one on-voice sentence, one off-voice sentence taken from the brand's own past copy.
4. **Modulation matrix**: rows are situations (launch, win, routine, complaint, apology, incident, bad news, sensitive topic, sales objection); columns are channels; each cell holds the dominant tone and 2-3 forbidden tones. This is the part writers consult most.
5. **Lexicon and mechanics**: preferred terms (including the noun for customers), banned terms (usually more valuable than a power-word list), person, contractions, sentence case, emoji and punctuation policy, numeral style, inclusive-language rules per market.
6. **Channel rules**: for each channel record hard platform limits (verify against current platform docs), the tonal shift from baseline, and three channel-specific do and don't lines.

### 5.2 Validation gate

- Attribute count within 3-5, each with a brand-sourced anti-example.
- At least three of four dimensions off-center.
- Banned-terms list non-empty; one section per channel in scope.
- Spot-check three do and three don't lines: could a new writer act on them tomorrow? Rewrite abstractions ("be concise") into concrete moves ("lead with the verb in the first 90 characters").

### 5.3 Adapting to a new channel

Confirm attributes do not change, choose append-versus-fork (one file per channel suits pipelines), apply that channel's constraints, rewrite the do/don't lines for the medium, and redo only that column of the matrix. Use admired brands to triangulate, never to imitate; surface mannerisms without the underlying strategy read as cosplay. Multi-market brands document voice per locale rather than translating.

---

## 6. Stripping Machine Patterns From Text

The vocabulary, opener, and structure tells are already catalogued in `human-prose-discipline.md` (sections 4-5); apply that list first. Two additions that belong to guide-building: (1) measure drift on a corpus (rate of flagged words per 500 words, sentence-length variance below about 4 across a 100-sentence window, shifts in the most frequent three-word phrases before and after tooling was introduced); (2) treat every signal as triage, not proof, since detectors misjudge non-native writers. Edit to the minimum needed and keep the author's rhythm; report what changed and why.
