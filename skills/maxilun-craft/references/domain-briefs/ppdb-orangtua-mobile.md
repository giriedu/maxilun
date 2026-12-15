# PPDB orang tua (mobile school admission) domain brief

> A parent on a mid-range phone registers a child for school, uploads documents and waits anxiously for a result, so clarity of status and deadlines outweighs everything else.

## Users and moments
- Orang tua / wali (often mother, 28-50), sometimes a child helping; also operators at a help desk who fill forms on the parent's behalf.
- Device: Android 8-12, 360x640 to 412x915, 2-3 GB RAM, cracked screens, one-handed. Photos taken with the phone camera at 3-8 MB.
- Connectivity: prepaid data, 3G fallback, queues at midnight on the final day. Uploads fail; Wi-Fi is the neighbour's.
- Literacy: functional; reads slowly under stress. Prefers plain words over official acronyms; explain "zonasi", "afirmasi", "jalur prestasi" in one line and verify locally what the current track names are.
- Register: polite, warm formal ("Bapak/Ibu"), short sentences. Not slang.
- Real channel: WhatsApp groups of parents; status screenshots circulate; links must open well inside in-app WhatsApp browsers.

## Jobs and information hierarchy
1. Know the current stage and the next deadline (what do I do now, by when).
2. Fill identity of child and family, pick school(s)/track.
3. Upload documents (kartu keluarga, akta kelahiran, rapor/ijazah) with clear acceptance.
4. See registration status and rank/result; print or save proof.
Hierarchy: current step and deadline, one primary action, document checklist, then status history. Never bury the deadline in a banner.

## Objects and Origin material
- Kartu keluarga (boxed fields, green or beige paper with fine guilloche), akta kelahiran, formulir pendaftaran with numbered boxes, bukti pendaftaran slip with a queue number, papan pengumuman at school gate with taped lists, seragam colours (white-red, white-blue, white-navy by level).
- Pengumuman lists printed in black on white with highlighted rows in yellow marker.
- Draw: numbered step boxes, queue-number slip, marker-highlight rows, paper-fold tab shapes. Avoid child stock-photo faces and flag emblems.

## Layout topologies that fit
- **Stepper with persistent summary** (vertical stack, one task per screen): reduces error and fits thumb reach.
- **Checklist + status timeline** for documents and stages; the timeline is the home screen.
- **Ticket-style result card**: proof of registration with number that can be screenshotted.

## Topologies to avoid
- Multi-column dashboards, tabs hidden behind a hamburger, carousels of "tips".
- Modal-on-modal uploads; wide tables for ranking (use list rows).
- Hero illustration of smiling students that pushes the form below the fold.

## Type and colour guidance
- System stack: `system-ui, Roboto, "Noto Sans", Arial, sans-serif`. Body 16px min, line height 1.5, form labels 14-16px above fields.
- Network pair (only if woff2 is self-hosted/available): a friendly geometric sans for headings + the system body. Candidate.
- Colour: crisp light-tinted software neutral canvas (e.g. cool mist `#F4F6FA` or soft slate, never muddy warm-cream paper `#FBF9F5`) with elevated white cards, one deep school-blue or green as primary action, amber highlight for deadlines, red only for rejected/expired. Status always paired with words and clear vector icons. Verify AA, and in direct sunlight prefer high-contrast ink on light surfaces.

## Components that matter
- Nomor pendaftaran chip with copy button: `PPDB-2026-004217`.
- Field set: Nama lengkap (as on KK), NIK anak (16 digits), NISN (10 digits, optional with note), Tempat/tanggal lahir, Alamat, Kecamatan > Desa/Kelurahan select with search, No. HP wali `08xx` or `+62 8xx` accepted and normalised.
- Document upload tile: camera or gallery, client-side compress, progress, retry; shows file name and "Terunggah" state.
- Distance/zone readout in km with plain explanation; verify locally how it is computed.
- Countdown "Sisa 2 hari 4 jam" derived from a real deadline, in WIB/WITA/WIT as applicable.
- Status stepper: Terdaftar > Verifikasi berkas > Pengumuman > Daftar ulang.
- Sticky bottom action bar with Lanjut/Kembali.

## Visual devices that fit
`ticket-stub` (proof of registration), `timeline-staff` (stages), `rubber-stamp` (Terverifikasi, subtle), `photo-slot` (document previews), `label-tape` (jalur tags), `wayfinding-signs` (school gate directions in daftar ulang). Keep devices on result and status screens, not on form fields.

## Content and microcopy
- Tone: reassuring, direct. "Bapak/Ibu, langkah berikutnya: unggah kartu keluarga."
- Buttons: "Lanjut", "Simpan dan keluar", "Unggah ulang".
- Errors: "Foto terlalu besar (7,2 MB). Kami kecilkan otomatis; jika gagal, ambil foto ulang dengan cahaya cukup."
- "Koneksi terputus. Isian Anda sudah tersimpan; lanjutkan kapan saja."
- Never promise acceptance. Invent fresh, plausible Indonesian full names and school names per project rather than robotic `Contoh Siswa A` labels or recycled names from skill docs; place any sample disclaimer once in document metadata.

## Failure modes
- Form resets on network loss; upload that discards progress.
- Deadline in a tiny banner; ambiguous time zone.
- Desktop-first tables for results.
- Requiring a captcha that is unreadable on small screens.
- Copy stating rules or quotas as fact; mark "verify locally".

## Accessibility and low-end constraints
- 360px single column; tap targets 48px; no horizontal scroll; inputs use proper `inputmode="numeric"` for NIK/NISN/phone.
- Page weight under 200 KB before images; lazy photos; offline draft in localStorage.
- Works in WhatsApp in-app browser and Chrome 80+.
- Contrast 4.5:1 minimum, 7:1 for deadline text; supports system font scaling to 130%.
- Camera upload tolerant of low light; show file size before send.
