# Design Engine

`scripts/design_engine.py` measures the page a reader gets. The source scan reads code and can be fooled by a component library, a Tailwind theme, or a class name it does not know. The engine opens the page in a browser and reads computed styles, boxes, and text.

It cannot tell a good design from a dull one. It removes the measurable faults, shows how ordinary the result is, and hands the remaining judgment to someone looking at the screenshots.

Needs Playwright for Python (`pip install playwright`, `playwright install chromium`). Without it every rendered check ends as `UNVERIFIED`, never as a pass.

---

## 1. The Order of Work

```
world  ->  Brief and direction  ->  build  ->  gate  ->  look and answer  ->  gate --record
   ^                                              |
   |______________ FIX ___________________________|          taste add, whenever the user corrects something
```

| Command | Question it answers |
|---|---|
| `world` | Do we know whose screen this is, in terms that fit no other product? |
| `look` | What is wrong on the rendered page at 1440 and 390 px? |
| `stress` | What breaks when real data arrives? |
| `same` | How close is this to a stock template, and to work done before? |
| `taste` | What has this user already told us, and is it being followed? |
| `gate` | All of it, one verdict: `FIX`, `LOOK`, or `UNVERIFIED` |

---

## 2. World: Know It Before Drawing It

Sameness starts before the first line of CSS, when the only facts at hand are "a dashboard for a cooperative". `world --init` writes `.maxilun/design/world.json`. Fill it from the repository and the user, and ask one grouped question for what neither can answer. Do not invent it.

| Field | Too thin | Usable |
|---|---|---|
| `person` | "users" | "Bendahara koperasi desa, terbiasa dengan buku kas folio" |
| `moment` | "at work" | "Senin pagi, laptop tua, anggota antre bayar simpanan" |
| `job` | "manage data" | "menemukan anggota yang antre dan mencatat setorannya" |
| `objects` | "card, icon" | buku kas, stempel lunas, kartu anggota, kotak uang |
| `signature` | "clean look" | one detail wrong on any other product, with the selector where it appears |
| `borrowed` | none listed | stock icons in the sidebar: replace the five that name real things |
| `refuse` | "ugly" | tanpa kartu statistik, tanpa sapaan pembuka, tanpa ilustrasi orang |

Objects shape structure, order, and words before they shape decoration. A cash book suggests a dated list with a running balance; it does not ask for paper texture, and skeuomorphic skins remain refused (`SKILL.md` §1.2). The gate checks that the signature is really on the page.

---

## 3. Look and Stress

`look` reports text that fails contrast on its real background, fonts that never loaded, text left invisible by a reveal that did not run, boxes inside boxes, rows of identical icon blocks, labels above every heading, a centred hero stack, gradients between hues, coloured glow, dead links, small touch targets, and stand-in images.

`stress` swaps the visible data for plausible extremes: a long Indonesian name and a two-letter one, an unbreakable e-mail address, a ten-digit amount and a zero, a status that grew, labels a third longer. It lists only what the data broke. It edits the rendered page, not the source, so it needs no fixture. It cannot reach states that are not on screen: test empty, one item, a thousand rows, loading, and failure through the product itself (`references/patterns.md`, states).

Fix the cause, not the sample. A long name that pushes a button off the screen is solved by letting the name wrap, not by shortening names.

**Feel** presses the controls (`feel`, and always inside `gate --register showcase`). `dead-control`: a click changes nothing. `no-press`: nothing moves under the finger. `no-focus`: keyboard focus is invisible. `mouse-only`: looks clickable, no keyboard way in. `loops-when-calm`: an endless animation ignores reduced motion. `restless`: more than three endless animations at once. Clicks go to local pages only, on fresh copies, with writing requests blocked; elsewhere controls are pressed and released outside. On a page with a canvas `dead-control` stays silent, because the answer may be painted.

A page that opens with an intro, a sign-in sheet, or a tab hides its real screens. Add `--click "<selector>"` (repeat it for more steps) and run the gate once per screen. A gate that only ever saw the opening has not checked the product.

---

## 4. Same: the Look Compared With Others

`same` reduces the page to a dozen traits: ground, accent hue, typeface, corner size, alignment, navigation, what the page opens with, how boxed it is, the type range, and the order of sections. It compares them with four stock pages (centred software landing, dark neon, cream with a serif headline, white-box admin) and with looks recorded from earlier projects.

- From 75% it warns. From 85% (stock) or 88% (past work) it is an error for `showcase` pages. For `utility` screens it stays a warning: a tool may look like a tool, and consistency inside one product is wanted.
- New colours barely move the number. Change what the page opens with, how it is organised, or the typeface.
- `gate --record --project <name>` remembers the look once nothing is left to fix. Records are trait values and the project name in `~/.maxilun/design-looks.jsonl` (`MAXILUN_HOME` moves it), no page content. They live in the home folder because a habit repeats across projects.

A low number is not a goal. A strange page can score 10% and still be bad.

---

## 5. Taste: Corrections That Stay

When the user corrects something visual, the correction is worth more than any rule in this skill, and it is lost at the end of the session unless it is written down.

```bash
design_engine.py taste add --said "jangan pakai lingkaran abu-abu buat foto" \
  --rule "Orang tanpa foto tampil dengan inisial" \
  --why "Anggota lansia mengira fotonya gagal dimuat" \
  --forbid "avatar-placeholder" --files "*.tsx"
```

1. Save only what the user said, changed by hand, or confirmed. Good practice they never mentioned is not their taste.
2. `--said` holds their words. `--why` holds their reason. When they gave none, propose one and ask before saving.
3. Write the rule for the kind of element, not the one instance: "panel yang melayang", not "kartu harga" and not "semua kartu".
4. Add `--forbid` when code can show the violation. An enforced rule is checked every time; a sentence is forgotten.
5. If a new correction contradicts an old rule, show both and let the user choose. Then `taste remove` the loser.

`.maxilun/design/taste.json` belongs in version control, so the whole team and every agent get it.

---

## 6. Reading the Verdict

- **FIX** (exit 1): something measurable is wrong. Fix it at the cause and run the gate again.
- **LOOK** (exit 0): nothing measurable is wrong. Open each screenshot, answer the printed questions in the report, and change what the answers expose. Reporting `LOOK` as "the design is good" is a false claim.
- **UNVERIFIED** (exit 2): something could not be measured. Name it.

A finding can be wrong: a brand may own a gradient, a list may deserve three equal items. Keep it, and give the reason in the report. Do not hide an element, rename a class, or delete a token to quiet the engine.
