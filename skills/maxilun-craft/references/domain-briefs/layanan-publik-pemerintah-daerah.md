# Layanan publik pemerintah daerah domain brief

> A citizen-facing service portal for local administration (permits, certificates, complaints) where a clear path, honest status and no dead ends matter more than branding.

## Users and moments
- Warga (all ages, often first-time online), sometimes an elder with a relative typing for them; staf loket and perangkat desa who process requests; a verifier who checks attachments.
- Device: cheap Android, shared family phone, occasionally an internet cafe PC. Counter staff on desktop.
- Connectivity: patchy 4G, rural 3G; large forms fail. Many will visit the office anyway; the portal must say what to bring.
- Literacy: varies widely; bureaucratic wording intimidates. Prefer "Apa yang perlu Anda siapkan" over legalese.
- Register: formal but plain ("Anda"), never slang, never patronising. Region may use local greetings; keep to Bahasa Indonesia unless the brief says otherwise.
- Real channel: WhatsApp for follow-up and complaint photos; tracking number sent by message.

## Jobs and information hierarchy
1. Find the right service ("urus surat keterangan domisili") by plain-language task, not by department name.
2. Know requirements, cost (if any), time estimate and where to go, before starting. Verify locally every requirement and fee.
3. Submit with attachments, receive a tracking number.
4. Track status and receive the outcome (or know where to collect it).
5. Report a problem (pengaduan) with location and photo.
Hierarchy: task search, popular services, requirement checklist, form, tracking. Office hours and address always reachable.

## Objects and Origin material
- Loket service counters, queue tickets, wayfinding flow signs, service tracking slips, and clear stage checklists supply terminology and task structure.
- Signage: crisp institutional green or deep blue wayfinding anchors with clear vector pictograms and high-contrast typography.
- Draw modern service-app craft (soft elevated service cards with vector icons, clean tracking timeline, contrast hero action card) rather than skeuomorphic warm-cream paper or double-line `kop surat` wireframes. Avoid garuda/regional emblems unless supplied by the client; no sacred or ceremonial motifs.

## Layout topologies that fit
- **Icon-backed service cards & searchable task index** grouped by life event (never stark `01 / 02 / 03` numbered text-only archive lists).
- **Stepper + requirement checklist** for each application.
- **Map/directory split** for office locations by kecamatan with hours.

## Topologies to avoid
- Marketing hero with the mayor's photo above the services.
- Bento of statistics; auto-rotating banners; chatbot as the only path.
- PDF-only instructions as dead ends.

## Type and colour guidance
- System stack: `system-ui, Roboto, "Noto Sans", Arial, sans-serif`; 16-18px body; strong heading weights to emulate signage.
- Network pair (if available): a sturdy grotesque for headings, system body. Candidate.
- Colour: signage-derived: deep green or blue field with white text, one warm yellow for call-to-action emphasis, neutral warm greys; red reserved for rejection. Verify AA; signage-white on mid-blue often fails, measure.

## Components that matter
- Service search with synonyms ("KTP hilang", "akta lahir", "izin usaha").
- Requirement checklist with downloadable template; "Bawa dokumen asli" lines.
- Applicant form: Nama sesuai KTP, NIK (16 digits), No. KK, Alamat, RT/RW (`003/005`), Desa/Kelurahan, Kecamatan, No. HP `08xx`/`+62`.
- Upload with size guidance, camera capture, preview.
- Tracking: Nomor permohonan `DOM-20261128-0042`, stages Diterima > Diperiksa > Disetujui > Siap diambil.
- Complaint form with map pin or free-text location, photo, anonymous option.
- Office card: address, hours `Senin-Jumat 08.00-15.00`, queue estimate, accessibility info.
- Queue ticket generation.

## Visual devices that fit
`wayfinding-signs` (primary: alur layanan), `ticket-stub` (queue/tracking), `rubber-stamp` (Disetujui, subtle), `map-grid` (office finder), `timeline-staff` (stages), `index-cards` (service categories), `label-tape` (requirement labels).

## Content and microcopy
- Tone: calm, specific, procedural. "Siapkan 3 dokumen berikut."
- Buttons: "Mulai permohonan", "Lacak berkas", "Laporkan masalah".
- Error: "Berkas belum bisa diunggah. Ukuran maksimal 2 MB; foto Anda 4,1 MB. Ambil ulang dengan resolusi lebih rendah."
- Empty tracking: "Nomor tidak ditemukan. Periksa 12 karakter nomor pada tanda terima."
- State what is not known: "Perkiraan selesai: verify locally" is never shown to users; show only data provided.

## Failure modes
- Invented fees, durations or legal basis.
- Jargon departments names as navigation.
- Status stuck at "Diproses" with no next step or contact.
- Forms that discard data on session expiry.
- Official-look emblems used without permission.

## Accessibility and low-end constraints
- 360px single column, large touch targets, no hover menus; works with screen magnification and TalkBack.
- Offline-aware: save draft, show clear retry.
- Page under 150 KB; no web font dependency.
- High contrast outdoors; avoid light-grey placeholders as labels.
- Provide a phone/WhatsApp fallback visible on every error screen.
