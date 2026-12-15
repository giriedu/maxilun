# Koperasi dan keuangan mikro domain brief

> A member-owned savings and loan tool where trust, exact rupiah figures and printable proof matter more than novelty, used by a counter clerk and by members checking their passbook.

## Users and moments
- Petugas loket/admin koperasi (records deposits and instalments daily), pengurus/ketua (approves loans, reads monthly summaries), anggota (checks balance and next payment).
- Device: clerk on a desktop or laptop with thermal receipt printer; members on cheap Android; field collectors on phones in markets.
- Connectivity: mixed; collectors work offline and sync later.
- Literacy: strong with numbers and paper books, cautious with apps; distrust anything that hides a figure.
- Register: formal-respectful for admin; members get warmer "Bapak/Ibu". Terms: simpanan pokok, simpanan wajib, SHU, angsuran, pinjaman. Verify locally any regulatory definition.
- Real channel: WhatsApp reminders for due dates; paper kwitansi is the legal feel.

## Jobs and information hierarchy
1. Record a transaction in seconds (setoran, penarikan, angsuran) and print a receipt.
2. See a member's position: balances, loan outstanding, next due date, arrears.
3. Approve or reject loan applications with the evidence at hand.
4. Close the day: cash reconciliation (kas harian).
Hierarchy: member identity and balance first, transaction form beside it, history beneath, summaries last. Totals are always shown with their formula.

## Objects and Origin material
- Buku tabungan/passbook with column rules, kwitansi bermaterai receipt pads in triplicate (white/pink/yellow carbon sheets), kartu angsuran (grid of instalment boxes), stempel, rubber-banded cash bundles, tin cash box, kalkulator with large keys.
- Papan nama koperasi in painted plank, wall charts of rates, folder files with coloured spines.
- Draw: ruled debit/credit columns, carbon-copy pastel tints, perforated tear edge, instalment grid ticks, stamped "LUNAS".

## Layout topologies that fit
- **Ledger layout**: running-balance table is the hero; entries in date order with debit/credit columns.
- **Split desk**: left member lookup and profile, right transaction pad and receipt preview.
- **Instalment grid card** for members: a calendar-like grid of paid/unpaid cells.

## Topologies to avoid
- Glossy fintech hero with gradient cards and floating coins; it contradicts a cooperative's trust register.
- Bento tiles of vanity KPIs; swipe-only carousels; gamification.
- Hidden fees in tooltips.

## Type and colour guidance
- Design / networked delivery: choose an installed modern UI grotesque (`IBM Plex Sans`, `Public Sans`, `Plus Jakarta Sans`, `Figtree`) with `tabular-nums` everywhere for money and right-aligned amounts; reserve `system-ui, sans-serif` strictly as the CSS offline fallback (never raw `Segoe UI` on design artboards, and never editorial serifs on financial admin dashboards).
- Colour: crisp light-neutral financial software surface (avoid muddy warm-cream paper `#FBF9F5`), ink black-green, one earthy action colour (green or deep teal), soft tonal tints for receipt states, red-brown for arrears. Credit/debit distinguished by label and sign, not colour alone. Verify AA.

## Components that matter
- Money display `Rp 2.350.000` (dot thousands, no decimals unless needed, `Rp 12.500,50` comma decimal); money input that formats while typing and rejects letters.
- Member card: No. Anggota `KOP-0231`, Nama, NIK (masked `3201********0004`), No. HP `0812-3456-7890`, Desa/Kecamatan.
- Transaction table: Tanggal `28 Nov 2026`, Keterangan, Debet, Kredit, Saldo.
- Instalment grid: Angsuran ke 1..12 with paid date and amount.
- Loan summary: Pokok, Jasa, Denda, Sisa pinjaman, with formula expansion.
- Print receipt at 58 mm or 80 mm and A5; terbilang line ("Dua juta tiga ratus lima puluh ribu rupiah").
- Approval panel with signature slots and note field.
- Day-close reconciliation: expected vs counted cash, difference highlighted.

## Visual devices that fit
`ledger-rules` (primary), `receipt-print` (transactions, receipts), `rubber-stamp` (LUNAS, DISETUJUI), `label-tape` (member category), `index-cards` (member files), `timeline-staff` (loan tenor). Use `giant-numerals` sparingly for a single outstanding balance on the member view.

## Content and microcopy
- Tone: exact, courteous, no hype. "Catat setoran", "Cetak kwitansi", "Tutup kas hari ini".
- Rates and rules only from user data; invent fresh realistic Indonesian member names rather than robotic `Contoh Anggota A` prefixes, and mark unverifiable sample figures once in document metadata (`verify locally`).
- Error: "Jumlah penarikan melebihi saldo (Rp 150.000). Kurangi jumlah atau pilih jenis simpanan lain."
- Success: "Setoran Rp 100.000 tercatat. Saldo baru Rp 2.450.000."
- Arrears: "Angsuran ke-4 terlambat 6 hari." Never shame; offer a contact action.

## Failure modes
- Rounded or hidden figures; totals without formula.
- Editable past entries without an audit trail; use reversal entries.
- Receipt layout that fails on thermal paper.
- Invented interest rates, SHU values or testimonials.
- Mobile layout that drops the debit/credit columns.

## Accessibility and low-end constraints
- Large numbers (min 18px on balances); older users: base 16-17px.
- Offline-first queue for collectors with visible "Menunggu sinkron (3)".
- 360px: ledger collapses to stacked rows, keeping date, amount, balance.
- Contrast 7:1 for amounts; print stylesheet black on white; no colour-only debit/credit.
- Low RAM: no charts library; sparkline as inline SVG if needed.
