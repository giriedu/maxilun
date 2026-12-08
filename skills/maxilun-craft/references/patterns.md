# Patterns

Starting structures per screen type, and the states every screen needs.
These are skeletons to reason from. The Brief decides the final shape; if
two projects end up with the same layout, one of them skipped the Brief.

Contents: navigation & navbar · footer · dashboard · data table · form · detail page · landing page ·
Apps Script / single-file web app · states · responsive · accessibility floor

## Navigation & Navbar (`NAV-001`)

A navbar is the product's orientation spine, not a generic SaaS banner. Never copy the default AI template (`logo left + 4-5 centered links + "Log in" + glowing pill "Get Started" right`) across unrelated domains.

- **Choose the navigation archetype from the Origin and task**:
  - *Editorial / institutional*: masthead + hairline rule, section links, date/edition or status context, zero floating pill CTAs.
  - *App / operational workbench*: slim left rail (224–272px) or compact top utility bar (48–56px) with active-route indicator (`aria-current="page"`), never marketing links.
  - *Marketing / showcase*: transparent or solid single-row header (56–64px) that transitions cleanly on scroll (border hairline or subtle surface step, compositor-only), with at most **4–6 top-level links** and **one** primary action.
- **Mobile discipline (`LAY-015`)**: height `<= 64px` on narrow viewports, desktop links hidden (`hidden md:flex`), touch targets `>= 44×44px`, and any mobile menu drawer locks background scroll (`overscroll-behavior: contain`) with Escape-key close and focus return.
- **Honest controls**: never place a fake search bar, `Cmd+K` badge, notification bell, or dead `#` anchor in the navbar. Every link must resolve to a real route or section.

## Footer (`FTR-001`)

- Size the footer to the product's real information architecture: a compact 1–2 row operational bar for tools and focused landing pages, or structured link groups only when those pages actually exist.
- Avoid the boilerplate **4-column symmetric SaaS footer** filled with placeholder `#` links (*Product / Company / Resources / Legal*), fake social icon rows, or newsletter forms wired to nothing.
- Keep contrast `>= 4.5:1` on secondary footer text (`--text-2` / `--text-3`) and match the page's neutral ramp.

## Dashboard

Ask first: what decision does this screen support, and how often is it
opened? A dashboard nobody acts on is a poster.

- **One lead region** answering the Job (the trend, the queue, today's
  list). It takes the most area and the Spotlight.
- **Supporting figures**, only when the Job needs comparison numbers: label, value, comparison with
  its reference (`vs last month`, `dari 312 siswa`), as a compact strip or as plain
  facts beside the Spotlight number. Zero to five; a domain brief that bans tiles
  wins over this default. No icons, no mini charts, no coloured tiles.
- **A work list** (what needs attention) usually beats a second chart.
  People act on rows, not on bars.
- Supporting regions differ in kind and size from the lead: chart + list,
  not chart + chart.
- Page title is the scope. Add a period control next to it only when the
  data has two or more periods to choose between; with one period, state it
  in the title or subtitle and omit the control (no dead controls).
- Filters live in **one aligned inline row** (`height <= 48px`, `items-center`, no heavy outer card wrapper, zero orphaned label voids) directly above the content they filter. Never duplicate the same filter dimension across two controls (e.g., segmented pills plus a `<select>` for the same field), and never insert a numbered `01/02/03/04` section jump-bar card or scroll-percentage badge above dashboard metrics.
- Sample data is allowed when labelled as sample (`contoh`); never invent
  policies, prices, legal facts, testimonials or metrics shown as real.

Choose the topology from the Brief, per `references/craft-layers.md` 4.1;
options include a ledger (dense rows plus one summary band), master-detail,
one dominant region with a supporting list, a document-style layout, and an
asymmetric bento. None is the default, and bento on every dashboard is
itself a template (`LAY-013`). See `references/bento-dashboard-recipes.md`
(bento, plus the light operator ledger in 3b) and
`references/design-archetypes.md` for mastheads.

Avoid: the 4-cards / 2-charts / 1-table stack, the symmetrical 3-card triad
(`LAY-008`), the symmetrical 4/5 KPI metric strip (`LAY-017`), decorative pill badge
proliferation (`CMP-022`), sterile white-card boxy admin monoculture (`LAY-014`), pastel rounded
icon boxes (`CMP-021`), fake breadcrumb headers on flat pages (`HDR-001`), greeting
headers, and floating bullet pills (`CMP-015`).

## Data table

- Columns ordered by what identifies the row first, what is acted on last.
- Text left, numbers right with tabular figures, dates in one format,
  status as a word with a small dot.
- Header: secondary text role, same size as the body or one step smaller,
  sentence case, sticky when the table scrolls.
- One separator style: hairlines between rows **or** zebra, not both.
- Row actions: at most one visible, the rest in a menu at the row end.
  Bulk actions appear in a bar when rows are selected.
- Search and filters above; count of results stated in words
  (`42 dari 318 siswa`).
- Long tables: pagination or virtual scroll, with the choice of page size.
- Narrow screens: turn each row into a stacked block showing the two or
  three most important fields; the rest behind a tap. Never a sideways
  scroll of twelve columns without a frozen first column.
- Empty filtered result is different from an empty table: say which filter
  hides everything and offer to clear it.

## Form

- One column. Two fields side by side only when they are one thought
  (`Tempat` + `Tanggal lahir`).
- Label above, always visible. Placeholder only for format examples.
- Group related fields under a plain heading with space, not in boxes.
- Mark the minority: if most fields are required, mark the optional ones.
- Field width hints at the expected length (NISN is short, address is wide).
- Use the right input: date picker, select for ≤ 7 fixed options shown as
  radios when ≤ 4, numeric keyboard for numbers (`inputmode="numeric"`).
- Validate on blur, not on every key. Error text sits under the field, says
  what is wrong and what to type instead, and is linked for screen readers.
- One primary button, labelled with the outcome, at the end of the reading
  line (left-aligned under the fields). Destructive actions are separate.
- Long forms: sections with progress that can be saved and resumed; never
  lose typed data on error.
- After submit: say what happened and what happens next.

## Detail page

- Header: the object's name, its key status, and the one or two actions
  that apply to it.
- Body: facts as a definition list (label left or above, value prominent),
  grouped by meaning. Not a grid of cards with one value each.
- Related lists below, each with its own empty state.
- Edits happen in place or in a side panel; avoid full-page modals.

## Landing page

- First screen states what it is, who it is for and the one action. If a
  visitor reads only the headline, they should be able to repeat what the
  product does.
- Show the real thing: a product view built in code with plausible sample
  data (labelled `contoh`), a photo, or a real document from the Origin. One
  visual, given real size. Never invent testimonials, prices, policies or
  metrics presented as real.
- Every section must earn its place by answering a question a visitor
  actually has: what is it, is it for me, how does it work, what does it
  cost, can I trust it, how do I start. Delete sections that answer none.
- Proof is specific and sourced, or absent.
- One primary action repeated, not five different ones.
- Vary section composition; do not alternate image-left / image-right
  mechanically.

## Apps Script / single-file web app

Common for school and office tools. Constraints: one HTML file, slow
networks, old Android phones, users who are not technical.

- System font stack by default (no network, no CDN, one file); a web font
  only when the Brief's Delivery line says network or self-hosted woff2 is
  available. No icon font; inline the few SVG icons used.
- All tokens in one `:root` block at the top of the `<style>`.
- Design phone-first at 360px; most parents and teachers open it from a
  chat link.
- Big, labelled steps: choose class → find name → verify → edit → confirm.
  One step per screen on phones, with a visible way back.
- Every server call (`google.script.run`) has a visible pending state on
  the control that triggered it, a success message, and a failure message
  with a retry. Disable the button while pending.
- Confirm before saving changes to official data, and show what changed
  (old value → new value).
- Plain Bahasa Indonesia, no technical words (`Gagal menyimpan. Periksa
  koneksi lalu coba lagi.` not `Error 500`).

## States

Design these for every dynamic region (a list, table, chart, form or live
figure), not once per page and not only the full state. A static page needs
only the states its interactive parts have: a form has idle, pending,
success and error; a static article has none of the data states.

| State | Must contain |
|---|---|
| **Loading** | A skeleton shaped like the real content for > 300ms waits; nothing for shorter; never a spinner over the whole page for partial loads |
| **Empty (first use)** | What will appear here, why it is useful, the action to create the first one |
| **Empty (filtered)** | Which filter caused it, a way to clear it |
| **Error** | What failed in plain words, whether data is safe, a retry |
| **Partial / stale** | What is missing or how old the data is |
| **Too much** | Truncation with a way to see all; long names wrap or ellipsize with a title |
| **Success** | Quiet confirmation near where the action happened; toast only for things that happened elsewhere |
| **No permission** | What is restricted and who can grant access |

Also check extremes: 0, 1 and 1,000 items; a 60-character name; a number
with nine digits; a missing photo.

## Responsive

Decide per breakpoint what **changes**, not just what shrinks.

- ≤ 480: one column, navigation in a bottom bar (≤ 5 items) or a menu,
  primary action reachable by thumb, tables become stacked rows.
- 481–1024: navigation collapses to icons with labels on demand or a top
  bar; two columns only where both stay readable.
- > 1024: full shell. Cap the content width; extra space becomes margin,
  not wider text.
- Use `clamp()` for page gutters and display sizes, container queries for
  components that live in differently sized regions.

## Accessibility floor

Not optional and not a later phase.

- Semantic elements: `button` for actions, `a` for navigation, real
  headings in order, `label` tied to every input, `table` for tabular data.
- Everything works by keyboard; focus is visible and never trapped except
  inside an open dialog, which returns focus on close.
- Contrast 4.5:1 for text, 3:1 for large text and control boundaries.
- Hit targets 44×44 on touch, 24×24 minimum on pointer.
- Icons without text have an accessible name. Decorative images have
  empty `alt`.
- Status changes are announced (`aria-live="polite"`), errors are linked to
  their fields (`aria-describedby`).
- Page language set (`<html lang="id">`).
- Zoom to 200% without loss of content.
