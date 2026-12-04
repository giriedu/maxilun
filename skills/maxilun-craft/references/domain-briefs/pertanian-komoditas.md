# Pertanian dan komoditas domain brief

> Field-to-market tools for smallholder farmers, kelompok tani and traders: prices, harvest records, input stock and weather, built for sunlight, wet hands and thin signal.

## Users and moments
- Petani, ketua kelompok tani, penyuluh (extension worker), pengepul/tengkulak, koperasi tani, and buyers.
- Device: low-end Android with cracked screens, used outdoors in glare and sometimes with wet or gloved hands; a kelompok's single laptop for reports.
- Connectivity: village 3G or none in fields; data sent from the road or the warung. Offline capture, later sync.
- Literacy: practical; numbers and pictures beat text. Some users prefer voice notes. Regional languages are common; the brief should state whether to localise; default Bahasa Indonesia santai-sopan.
- Real channel: WhatsApp groups with the kelompok and traders; price boards chalked at the pasar.

## Jobs and information hierarchy
1. Check today's price per kg for a commodity at nearby markets, and the trend (naik/turun).
2. Log planting, input use (pupuk, benih), harvest quantity and sale.
3. Plan with weather and calendar (musim tanam).
4. Group level: pooled quantity, who has delivered, payout split.
Hierarchy: price now with date and source, personal log, group totals, then guidance. Always show the date and where the price came from; stale prices cost people money.

## Objects and Origin material
- Karung (woven sacks) with printed stencil, timbangan gantung and duduk, price chalkboards, nota pengepul on torn notepaper, sorting crates, rice-field terrace contours, seed packets, calendars with musim tanam marks, sticker labels on produce, topographic maps.
- Textile-agnostic: use sack weave and stencil lettering rather than traditional motifs.
- Draw: stencil type, jute/sack texture suggested by flat tan and fibre-weave rules, contour lines, scale-reading ticks, chalk-on-board price row.

## Layout topologies that fit
- **Price board**: a ledger-like list of commodity, price, change arrow, date, designed like a pasar chalkboard.
- **Log timeline** per plot (lahan): planting > pupuk > panen, with quick-add at the bottom.
- **Map/contour split** for plots and market locations when geography matters.

## Topologies to avoid
- Pastel dashboard with donut charts; farm stock-photo hero.
- Long multi-field forms; any feature requiring a desktop.
- Text-heavy advisory pages without pictures.

## Type and colour guidance
- System stack: `system-ui, Roboto, "Noto Sans", Arial, sans-serif`; bold weights; 18px base for field use.
- Network pair if available: a condensed bold sans for price numerals and stencil-like headings plus system body. Candidate.
- Colour: earth and plant relationships: dry soil tan, deep leaf green only as a text/action colour, sack-ochre accent, with high-chroma red/green avoided for up/down (use arrow shape and sign). Verify 7:1 for outdoor text.

## Components that matter
- Price row: Komoditas (Cabai rawit merah), `Rp 62.000/kg`, `+Rp 3.000`, Pasar Kec. Sukamaju, `28 Nov 2026`.
- Weight inputs in kg/kuintal/ton with unit toggle; decimal comma `12,5 kg`.
- Plot form: Nama lahan, Luas (`0,5 ha` or `5.000 m²`), Desa/Kecamatan, GPS capture optional.
- Harvest log quick entry: komoditas, jumlah, kualitas (grade A/B), tanggal.
- Group ledger: anggota, setoran kg, nilai Rp, terbayar.
- Weather strip: 7 days, rain probability in %, plain wording "Hujan ringan sore hari".
- Photo diagnose slot for crop issue sent to penyuluh (no automated diagnosis claims).
- Offline queue indicator.

## Visual devices that fit
`ledger-rules` (nota and kelompok ledger), `contour-lines` (plots, terrain backgrounds), `label-tape` (grade and status), `giant-numerals` (today's price), `map-grid` (plots/markets), `timeline-staff` (planting calendar), `photo-slot` (crop photos), `halftone-duotone` (field imagery).

## Content and microcopy
- Tone: direct, practical, no slogans. "Catat panen", "Harga hari ini", "Kirim ke penyuluh".
- Error: "Belum ada sinyal. Catatan disimpan di HP dan dikirim saat tersambung."
- Price caveat: "Harga dari pedagang di pasar, bukan harga resmi." Data source must be provided by the client; never fabricate prices.
- Dosage or pesticide guidance: do not write; defer to local extension. Mark "verify locally".

## Failure modes
- Stale price shown without date.
- Required GPS or high-res upload on weak signal.
- Red/green-only trend indicators; tiny type in sunlight.
- Invented subsidy, price, or regulation content.
- Treating farmers as passive: hiding their own records behind group admin.

## Accessibility and low-end constraints
- 360px, one-hand use, 56px targets for field screens; works with gloves-level accuracy.
- Sunlight: contrast 7:1+, no thin type, avoid pale greens.
- Under 100 KB for the price view; text-first, optional images.
- Offline capture with local drafts, retry on reconnect; clear unsent count.
- Optional audio hint or icon-plus-text for low-literacy users.
