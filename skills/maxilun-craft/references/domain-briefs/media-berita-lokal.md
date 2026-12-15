# Media berita lokal domain brief

> A regional news and community information site where readers arrive from WhatsApp links on cheap phones, so headline, byline, date and fast text matter more than ornament.

## Users and moments
- Pembaca (residents wanting local happenings: road closures, prices, schedules, obituaries "berita duka", school and government announcements), redaksi (editor, reporter), advertisers (local shops).
- Device: Android phones in WhatsApp's in-app browser or Chrome, 360px; editors on laptops.
- Connectivity: slow; articles should be readable in under 3 seconds on 3G. Many read from a shared link and never visit the homepage.
- Literacy: broad. Headlines get read; long text is skimmed. Photos carry weight.
- Register: standard journalistic Bahasa Indonesia; local terms preserved. Calm for sensitive items.
- Real channel: WhatsApp forwards, Facebook groups. Link previews (title, image, date) are the real front page.

## Jobs and information hierarchy
1. Reader: know what happened, where, when and whether it is current; share it.
2. Reader: find local info (jadwal, harga, pengumuman) quickly.
3. Editor: publish fast, correct, mark updates and corrections visibly.
4. Advertiser: appear without disrupting reading.
Hierarchy: headline, dateline (`Kab. Sukamaju, 28 November 2026`), byline, lede, image, body, related. Update time and corrections are part of trust, shown near the headline.

## Objects and Origin material
- Newsprint (grey-beige paper, ink bleed), koran lipat columns and rules, rubric flags (RUBRIK), pengumuman board with pinned notices, advertisement boxes (iklan baris, classified columns), obituary frames, photo captions in small caps, wire-tape ticker, hand-cut stencil headline of local weeklies, community bulletin on a pasar wall.
- Draw: column rules, thick-thin rule pairs, rubric tags, classified boxes with dashed outlines, headline slab type, halftone photos.

## Layout topologies that fit
- **Column editorial**: lead story with strong headline, rule-separated columns of secondary items, adjusting to a single column on mobile.
- **Index cards / classifieds**: pengumuman and iklan baris as small bordered cards.
- **Timeline feed** for ongoing events (banjir, pilkada results; verify locally for sensitivity) with timestamps.

## Topologies to avoid
- Magazine card grids with uniform thumbnails hiding hierarchy.
- Auto-playing video heroes; infinite scroll without footer access; interstitial ads covering text.
- Dark patterns on cookie or subscription walls.

## Type and colour guidance
- System stack: serif-capable for reading: `Georgia, "Noto Serif", serif` for body or `system-ui` if the brief wants neutrality; headline weights bold. Line length 45-70 characters; body 17-18px, line height 1.6.
- Network pair if available: a news serif (display) paired with a plain sans for metadata. Candidate.
- Colour: newsprint off-white and ink black as base, one rubric accent colour (deep red or blue), sparse; link colour distinct and underlined. Verify AA; ad labels clearly "Iklan".

## Components that matter
- Article header: Judul, Subjudul, Penulis, `Diterbitkan 28 November 2026, 09.15 WIB`, `Diperbarui 10.40 WIB`.
- Correction block: "Koreksi: sebelumnya tertulis ... telah diperbaiki."
- Photo with caption and credit line (credit from client).
- Rubric nav: Peristiwa, Ekonomi, Desa, Olahraga, Pengumuman.
- Share bar with WhatsApp first; copy link.
- Pengumuman card: judul, instansi, tanggal berlaku, lokasi (Kecamatan/Desa).
- Berita duka frame with name, age, funeral time and place; plain and respectful.
- Price ticker list (komoditas, `Rp 62.000/kg`, date), with source.
- Search and archive by date range.
- Ad slot clearly labelled with fixed dimensions to avoid layout shift.

## Visual devices that fit
`halftone-duotone` (photos), `ledger-rules` (column and section rules), `specimen-type` (masthead and headline), `index-cards` (pengumuman, iklan baris), `rubber-stamp` (verified/koreksi marks, restrained), `poster-blocks` (special coverage), `cut-collage` (feature pages only), `label-tape` (rubric tags).

## Content and microcopy
- Tone: neutral, factual, plain. Headlines in sentence case, active, with the place.
- Buttons: "Baca selengkapnya", "Bagikan ke WhatsApp", "Laporkan kesalahan".
- Empty: "Belum ada berita di rubrik ini."
- Error: "Halaman tidak ditemukan. Coba cari atau kembali ke berita terbaru."
- No invented articles, quotes, names or statistics; use realistic editorial demo copy (never robotic `Contoh Berita A`) and note demo status once in document metadata. Legal terms on press law or defamation: verify locally.

## Failure modes
- Layout shift from ads and late images.
- Missing dates, or only relative dates ("2 jam lalu") that rot in shares.
- Clickbait headlines styled as trusted reporting.
- Sensitive items (duka, disaster) with playful styling.
- Heavy web fonts delaying text; infinite scroll preventing footer/contact access.

## Accessibility and low-end constraints
- Text-first HTML, server-rendered; page under 150 KB before images; images with explicit width/height.
- Respect system font size; line length control; underline links.
- 360px single column; share button at thumb reach; print stylesheet.
- Contrast 7:1 for body in sunlight; avoid grey metadata under 4.5:1.
- Reader mode friendly markup; works without JavaScript.
