# Sekolah operator (data pokok pendidikan) domain brief

> Dense, form-and-table-heavy back office used by a school operator who reconciles student, teacher and class records against a national data system, usually on an aging office PC.

## Users and moments
- Operator sekolah (often a teacher with an extra duty, not an IT person), kepala sekolah who only approves, wali kelas who corrects a few rows.
- Device: shared Windows desktop, 1366x768 or smaller, old Chrome/Edge, sometimes a phone for a quick lookup. Mouse and keyboard; Tab order matters.
- Connectivity: school Wi-Fi that drops at peak hours; sync windows near deadlines are congested. Assume submits fail halfway.
- Literacy: high on forms, low on software idioms. Prefers the exact column names of the official system; a renamed label causes phone calls.
- Register: formal Bahasa Indonesia ("Simpan", "Periksa kembali"), no slang, no English jargon except proper nouns. Verify locally which official terms the current system uses.
- Real channel: WhatsApp groups of operators share screenshots of errors; error text must be screenshot-friendly and self-explanatory.

## Jobs and information hierarchy
1. Find a student or teacher fast (by name, NISN, NIK, NIPD) and see which fields are incomplete.
2. Fix invalid rows before a sync deadline; see count of rows needing action first, row detail second.
3. Check class rosters (rombel) and promote students at term change.
4. Export or print a list for the principal or the district office.
Hierarchy: deadline and "belum lengkap" count at top, then queue of rows needing fixes, then full table, then reports. Completeness percentage is secondary to the list of what to fix.

## Objects and Origin material
- Domain workflows and terms (buku induk, daftar hadir, kartu pelajar, rombel, NISN/NIK, sinkronisasi Dapodik) supply terminology, data columns, and authentic institutional accent colour (school navy/emerald/cobalt).
- Draw visual structure and optical craft from modern precision software workspaces (`references/creative-dashboard-archetypes.md`, `linear.app`, `dub`, `stripe`), keeping scannable status indicators, clean vector icons, and compact visual completion summaries — **never** turn the UI into skeuomorphic warm-cream paper (`#FBF9F5`), ruled folio paper, or double-line `kop surat` wireframes. Avoid flag imagery and unauthorized official emblems.

## Layout topologies that fit
- **Ledger / dense table with sticky header**: the data is the job; row height 36-40px with zebra off and rule lines on.
- **Master-detail split**: list left, record form right (stacked on narrow screens); keeps context while correcting.
- **Checklist queue**: "perlu diperbaiki" grouped by cause (NIK tidak valid, tanggal lahir kosong) with bulk fix.

## Topologies to avoid
- Symmetrical 4-column vanity KPI strips with zero charts or action priority that bury the fix queue.
- Wizard-only flows for editing a record: operators need random access to fields.
- Full-bleed marketing hero, card carousels, infinite scroll (tables need pagination and stable row counts).

## Type and colour guidance
- Design / networked delivery: choose an installed modern UI grotesque (`Plus Jakarta Sans`, `IBM Plex Sans`, `Public Sans`, `Figtree`, `Instrument Sans`, `Hanken Grotesk`) plus tabular numerals (`IBM Plex Mono` / `tabular-nums`) for IDs and counts. Never ship raw `Segoe UI` or `Consolas` on FigCraft/design presentation artboards; keep `system-ui, sans-serif` strictly as the CSS offline fallback when no bundled/self-hosted font can load.
- Colour: calm institutional blue-green neutral surface, one ink-blue action colour, amber for "belum lengkap", red only for blocking errors. Status must also carry text and icon. Stamp-ink accent used once per screen at most. Verify AA with a measurement; sunlit classrooms need 7:1 on body text.

## Components that matter
- Dense data table: columns Nama, NISN (10 digits), NIK (16 digits), Tanggal Lahir (`17 Agustus 2012`), Rombel, Status. Sort, column pick, sticky first column.
- Digit-cell input for NISN/NIK with live count ("12/16") and paste-cleaning of spaces.
- Inline validation: "NIK harus 16 digit. Terisi 15 digit."
- Date picker accepting typed `17-08-2012`; shows full Indonesian month names.
- Select with search for kecamatan > desa/kelurahan; NPSN shown as read-only 8 digits.
- Bulk action bar, sync status banner with last-sync timestamp (`Terakhir sinkron: 12 Nov 2026, 09.41 WIB`).
- Print stylesheet for a roster with signature line.

## Visual devices that fit
`ledger-rules` (primary: table ruling), `rubber-stamp` (for "Tersinkron" / "Perlu perbaikan" states, subtle), `index-cards` (record tabs), `label-tape` (rombel tags), `timeline-staff` (term/semester span). Keep devices out of the data area; put them in the header band and empty states.

## Content and microcopy
- Tone: formal, brief, verbs first. "Simpan perubahan", "Periksa kembali", "Unduh daftar".
- Empty: "Belum ada siswa di rombel ini. Tambahkan dari daftar siswa tanpa kelas."
- Error: "Data belum bisa disinkronkan. Sambungan terputus. Perubahan Anda tersimpan di perangkat ini; coba lagi nanti."
- Never blame the user; name the field and the fix. Dates as `28 November 2026`; money `Rp 1.250.000`.
- Fresh, plausible Indonesian full names invented per project — never robotic `Contoh Siswa A` rows, never recycled names from skill docs, and never real-looking NIK. Place any sample disclaimer once in document metadata.

## Failure modes
- Renaming official columns into friendly labels, breaking phone-support scripts.
- Data-viz dashboard before the fix queue.
- Silent save failure on flaky Wi-Fi; no draft retention.
- Colour-only status; stamp devices obscuring text.
- Inventing deadlines or rules; mark any regulation text "verify locally".

## Accessibility and low-end constraints
- Works at 1366x768 and 360px; table scrolls horizontally with sticky name column, not hidden columns.
- 4 GB RAM, mid/low-end office PCs: keep JS lean and paginate at 25-50 rows; use lightweight CSS/SVG optical elevation (subtle ground-tinted shadows) and crisp static/SVG summary charts rather than heavy WebGL or unthrottled blur animations.
- Keyboard complete: Tab, Enter to commit, Esc to cancel; visible 2px focus ring.
- Sunlight and old LCDs: text contrast 7:1 where possible, never grey-on-grey under 4.5:1.
- Large-hit rows (44px) on phone; avoid hover-only actions.
