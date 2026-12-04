# Human Prose, UI Microcopy & Anti-AI-Slop Standard

Eliminate statistically detectable AI phrasing across product prose, UX microcopy, technical documentation, articles, and video scripts while keeping natural register and measurable facts.

---

## 1. Two Operating Modes

- **Edit (default)**: Apply the minimum edit required to remove filler, abstract padding, and artificial cadence while preserving the speaker's rhythm. Return the revised text plus a tight summary of structural changes.
- **Detect (audit only)**: Quote each flagged phrase, name its pattern category below, and propose a crisp rewrite without guessing fabricated "AI probability" scores.

---

## 2. UI Microcopy & Action Recovery Standard (Sync with `maxilun-craft`)

Interface words belong strictly to observable state and immediate user affordance:

1. **Verb-First Action Labels**: Lead every button with the concrete domain object and verb (`"Export ledger CSV"`, `"Retry webhook sync"`, `"Save invoice"`). Reject vague labels (`"Submit"`, `"Continue"`, `"OK"`, `"Explore"`, `"Learn More"`).
2. **Error Message Recovery Anatomy**: Every inline failure message answers three concrete facts: `[What failed] + [Why] + [Actionable fix]` (e.g., `"Import stopped at row 14: currency column uses commas instead of cents. Export as UTF-8 CSV or fix row 14 and retry."`). Never blame the user or output `"Oops! Something went wrong."`.
3. **Empty States That Teach Next Action**: Pair the factual condition with one immediate next verb (`"No active webhooks configured yet"` + `"Add webhook endpoint"`).
4. **Domain Terminology Ledger**: Maintain one strict term per entity across navigation, headings, tooltips, and errors (never alternate between `"Workspace"`, `"Project"`, and `"Organization"` for the same model).

---

## 3. Multilingual & Register Parity (EN / ID Without Calques)

When writing or localizing between English and Indonesian (`id-ID` / `en-US`):

- Reject stiff machine-translated calques (`"Memuat data Anda..."`, `"Terjadi kesalahan yang tidak terduga"`, `"Silakan klik di sini"`, `"Tingkatkan pengalaman Anda"`).
- Use direct Indonesian operational verbs: `"Muat ulang tabel"`, `"Ekspor laporan PDF"`, `"Simpan jadwal"`, `"Format tanggal harus YYYY-MM-DD"`.
- Keep technical identifiers (`OAuth`, `CSV`, `SHA-256`, `p95`, error codes) intact rather than inventing unnatural paraphrases.
- Match target politeness register (`formal institutional`, `concise CLI/developer`, or `warm editorial`) consistently across every error state and confirmation dialog.

---

## 4. Core Prose Discipline

- **Lead with the mechanism or outcome**: Remove throat-clearing openings (`"In today's fast-paced..."`).
- **Active verbs and concrete numbers**: Prefer `"Cut cold start from 480ms to 62ms"` over `"Significantly bolstered startup responsiveness"`.
- **Rhythmic variety**: Break repetitive 15–20 word three-beat symmetry; vary crisp factual statements with detailed explanations where logic demands it.

---

## 5. Banned AI Vocabulary, Openers & Tells

Flag and strip unless required as literal quoted testimony or technical identifier:

- **Inflation Verbs/Adjectives**: `delve`, `tapestry`, `landscape` (figurative), `testament`, `vibrant`, `pivotal`, `crucial`, `intricate`, `meticulous`, `bolster`, `garner`, `underscore`, `interplay`, `multifaceted`, `nuanced` (filler), `foster`, `leverage` (verb), `utilize` -> `use`, `commence` -> `start`, `facilitate`, `encompass`, `paramount`, `groundbreaking`, `cutting-edge`, `game-changer`, `transformative`, `revolutionize`, `seamless` / `seamlessly`, `robust` (non-engineering), `comprehensive` (self-praise), `endeavor`, `harnessing`, `spearheading`, `navigating` (figurative), `showcasing`, `highlighting`, `unprecedented`, `remarkable`, `stunning`, `profound`, `thought leader`, `synergy`, `pain points`, `move the needle`, `bridge the gap`, `unlock the power of`.
- **Formulaic Openers & Pivots**: `Certainly,`, `Moreover,`, `Additionally,`, `Furthermore,`, `Notably,`, `Interestingly,`, `Importantly,`, `Significantly,`, `Indeed,`, `Undoubtedly,`, `In conclusion,`, `Overall,`, `"It's worth noting that..."`, `"It's not X; it's Y"`, `"From X to Y"` range openers, `"Here's the truth: ..."`.
- **Structural Tells**: Forced triads on every bullet/clause, summary-recap final paragraphs (end on the next concrete step instead), em-dash overload (`0` em dashes in compact UI copy, `<= 2` per long page), exclamation spam, and emoji markers in prose bullets or buttons (`CMP-003`).
- **Zero Fabrication**: Never invent testimonials, benchmarks, latency claims, or adoption numbers; mark missing evidence clearly for the operator.
