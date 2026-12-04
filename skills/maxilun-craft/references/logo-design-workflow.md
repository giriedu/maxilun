# Logo Design Workflow: From Brief to Production Files

The process around the geometry. `references/brand-logo-guidelines.md` already covers what a good SVG logo is made of (the 64-grid, the 1-bit test, the six-file suite, the Brand-Guidelines PDF, banners). This file covers what comes before and after the drawing: how to find the idea, choose a mark type, narrow to three concepts, refine, test, show, and hand over. Read both; do not repeat the grid or PDF rules from here.

A logo is an identifier, not an explanation. One clear idea, built with care, that still works at 16 px and on a wall, in one colour, for years.

---

## 1. Pick the Mode

| The user wants | Mode | Start at |
|---|---|---|
| A new logo | Design | §2 |
| An opinion on an existing logo | Critique | §9 |
| To modernise or replace a logo | Redesign | §10, then §2 to §8 |
| Variants, favicon, or app icon from a mark that exists | Assets | §8 |

**Fast track** when the user gives almost nothing or wants speed: ask at most five questions in one message, or skip them, list the assumptions made, and go straight to three concepts. It is cheaper to iterate after a reaction than to interrogate first.

---

## 2. Discovery

Gather, and write down, what the logo must serve. Adjectives are the most useful answer because they turn into visual cues.

| Ask | Why it matters |
|---|---|
| Exact name and spelling, pronunciation if unusual | Letterforms, rhythm, risk of misreading |
| What they do, for whom, and where the business is heading | The mark should fit the destination, not only today |
| Three to five brand adjectives, plus one to avoid | Source of form language (sharp or round, heavy or light) |
| Two or three competitors and two marks they like or dislike | Calibrates taste and shows the category's clichés |
| Hard constraints: existing colour, equity, mandatory shapes | Decided things are kept (Core Rules) |
| Where it must work: app icon, signage, embroidery, tiny UI | Sets the test list in §6 |
| Who decides | Presentations to the wrong person get re-litigated |

Write a brief of six to eight lines: name, offer, audience, adjectives, competitors, constraints, contexts, decision-maker, plus an Assumptions line the user can correct.

Warning signs in a brief, with the response:

- "Total creative freedom": ask for two references and one dislike.
- "It should show everything we do": explain identify-not-explain; offer icons or imagery to carry detail.
- "Make it modern and clean": ask what those words mean to them, with examples.
- The real problem is the product, not the logo: say so.

---

## 3. Strategy and Word Map

1. **Category scan.** List what logos in this category look like and write down its clichés (finance: blue, upward arrows, shields; coffee: beans, steam, cups). Treat each as off-limits unless it gets a genuinely fresh form.
2. **Word map.** Write the name, the offer, the adjectives, and the promise. Branch each into nouns you can draw, then metaphors, opposites, materials, places, processes. Circle intersections; the best ideas sit where two branches meet (a name's first letter that is also the object the promise refers to).
3. **Abstract keywords** when the name and activity offer no picture: connection, speed, care, stability, balance, growth, openness, precision. Each maps to form more easily than a noun.

---

## 4. Choose Mark Types

Explore at least two different types before committing.

| Type | Choose when | Watch for |
|---|---|---|
| Wordmark | Name is short, distinctive, easy to say | Needs real custom detail, or it is just a typeface |
| Lettermark / monogram | Long name, or initials are already the brand | Generic initials in an unmodified font |
| Letterform symbol | One letter has an ownable shape | The letter must still read first |
| Pictorial | A concrete object is native to the brand | Literal clip art; push to a fresh form or drop it |
| Abstract geometric | Brand is a platform or has no picture | Meaning must be explainable in one sentence |
| Emblem / badge | Heritage, institutions, certification | Detail collapses at small sizes |
| Mascot | Consumer or community brands that need personality | Production cost, one-colour versions |
| Combination | Symbol and wordmark both need to travel | Lockups must also work apart (see §8) |

---

## 5. Concepts

1. Write eight to twelve concepts, each in **one sentence** that includes an ownable twist. If the sentence could describe a competitor's logo, it is not a concept yet.
2. Score quickly on five axes: clarity of idea, distinction, simplicity, relevance to the adjectives, strength at 16 px. Keep the three strongest that are also the most different from each other (for example a custom wordmark, a letterform, an abstract symbol), not three variations of one idea.
3. Build only those three. One-liners are cheap; builds are expensive.
4. Build black on white first, using the grid rules in `brand-logo-guidelines.md`. Save each iteration as its own file (`concept-a-v1.svg`, `-v2.svg`) so versions can be compared. No live `<text>` in a finished mark: letters become paths, or the file is labelled as needing outlines.
5. Look at your work. Render with `python scripts/render.py <file.svg> --preset square` and open the PNG; drawing SVG blind is the main source of lumpy curves.

---

## 6. Refinement and Test Ladder

Loop at least twice: test, fix, test.

### 6.1 Optical corrections

- Round and pointed shapes overshoot flat ones by about 1 to 3% so they appear equal.
- Where strokes meet on rounded forms, check for the dark knot (the bone effect) and thin the joint.
- Thin horizontals slightly against verticals of the same nominal width.
- Centre by eye, a touch above geometric centre.
- Make the reversed (light on dark) version slightly thinner; light shapes bloom.
- Keep a near-square footprint for the symbol so it sits in avatars and app tiles.

### 6.2 Test ladder

| Test | Pass condition |
|---|---|
| Size ladder 16, 24, 32, 64, 256 px | The idea survives at 16; gaps and strokes do not close. If not, draw a simplified small-size cut |
| One colour, black on white and white on black | Both read; reversed does not look heavier |
| Greyscale | Segments separate by value, not by hue alone |
| Squint or blur | The silhouette alone is distinctive |
| Mirror, rotate 90 and 180 degrees | No accidental letters, body parts, hazard signs, or offensive shapes |
| Letter test | Every altered letter still reads as itself on first glance |
| Junction check at 400% | No slivers, notches, ink traps, or hairline gaps where strokes meet |
| Shelf test | Next to three or four competitors at the same size, yours is not mistakable for theirs |
| Familiarity test | If it feels familiar and is not yours, it is someone else's; start over |
| Medium test | Survives embroidery (no hairlines, gaps at least about 1 mm at chest size), single-colour print, circular avatar crop, dark mode |
| Peer test | Beside well-resolved marks at the same size, yours looks equally finished |

Record outcomes as numbers or decisions ("opened the counter from 6 to 10 units to survive 16 px"), not as "passed".

---

## 7. The Concept Checkpoint

Stop after three tested concepts. Show them before building anything else.

1. One overview image: the three marks in greyscale, large, with the lockup and true 64, 32, and 16 px sizes beside each.
2. One line per concept: the idea, why it fits the adjectives, one honest risk.
3. A recommendation with a reason.
4. Offer the full kit and wait for a direction. The kit is most of the work and only makes sense for an approved concept.

Greyscale first, because colour triggers taste arguments ("I dislike green") that bury the discussion of the idea. Skip the pause only when the user says not to check in. If the user cannot reply, stop here anyway and describe what the kit would contain.

---

## 8. After the Choice: Kit and Handover

1. **Refine** the chosen direction: final geometry, optical corrections, small-size cut, thinned reversed file.
2. **Colour**: one or two colours, ownable in the category, with HEX, RGB, CMYK, and a spot reference if vivid; contrast verified. Tokens go through `references/tokens.md` and `hue-brand-tokens.md`.
3. **Lockups**: horizontal, stacked, symbol only, wordmark only; fix relative sizes and spacing, and check that each reads where it will be used. The six-file suite is defined in `brand-logo-guidelines.md`.
4. **Context mockups**: five or six that belong to the business (a cafe gets cups and bags, a developer tool gets a README header and a terminal), in one consistent style. Never judge a logo alone on a white artboard.
5. **Export set** by use:

| Folder | Contents |
|---|---|
| `source/` | Master SVG, outlined text, expanded strokes |
| `digital/` | Colour, black, white, brand-mono SVGs; PNG at 512, 1024, 2048 with transparency |
| `icons/` | Favicon SVG, 32 and 48 PNG, optional ICO, 180 touch icon, 192 and 512 manifest icons, 1024 app-icon tile |
| `social/` | Circle-safe avatar, OG card via `python scripts/render.py --preset og` |
| `print/` | PDF master, CMYK-ready values noted in the guide |

Name files `brand-logo-horizontal-color.svg`, `brand-symbol-black.svg`, `brand-logo-stacked-white.png`: subject, form, colour.

6. **Mini guidelines** (the PDF structure is in `brand-logo-guidelines.md` §3): clear space measured from a logo element, minimum sizes in px and mm, approved backgrounds, misuse, and which file goes where, spelled out because printers often receive the RGB file.
7. **Handover notes**: rationale per key decision, test results from §6, open items (trademark search, proofing, font licences), and any assumption still unconfirmed.

Honest limits to state: trademark clearance needs a professional search; fonts must permit logo use; say which tests were not run.

---

## 9. Critique Mode

When asked for an opinion on a logo, score five axes from 1 to 5 with one sentence of evidence each: idea (can it be said in one sentence), distinction, simplicity, craft (junctions, curves, spacing), range (the §6 ladder). Then give no more than three fixes in priority order, each concrete ("remove the inner outline; widen the gap between the second and third stroke to 8 units"). Say what to keep.

## 10. Redesign Mode

Change an existing mark only for a real reason: the business changed, the mark fails technically (illegible small, no one-colour version), many inconsistent copies circulate, it resembles a competitor, or it contradicts the brand's promise. Boredom inside the company and a new executive's taste are not reasons.

1. **Equity audit.** List what the public recognises in order of strength (colour, a shape, a letter, the name's type). Decide what must survive.
2. **Choose the distance.** Evolution (redraw, simplify, retune type, build missing variants) when equity is strong; revolution only when the business or its perception must change.
3. Show two or three options along that range, each beside the current mark at the same sizes, with the cost of change noted (signage, packaging, templates).
4. Plan the rollout: explain what changed and why, update every asset library the same day, and audit usage afterward. Mixed old and new marks for long signal confusion.

## 11. Failure Modes

- Skipping discovery and drawing the category cliche.
- Presenting a dozen concepts; the choice becomes a vote on taste.
- Showing colour first.
- Calling the mark finished before it was rendered and looked at.
- Delivering only the colour file; no reversed, small-size, or mono version.
- A concept that needs a paragraph to explain.
- Anything that looks like an existing logo, including ones used as study material.

## 12. Deliverables

- Brief with assumptions; word map and category cliche list
- Longlist sentences and the three built concepts (greyscale overview image)
- After approval: the final SVG set, export folders, mockups, mini guidelines, and handover notes with test results and open items
