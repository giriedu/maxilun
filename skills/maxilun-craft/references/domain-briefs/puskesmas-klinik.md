# Puskesmas dan klinik domain brief

> Queue, registration and visit-record tools for a community health centre or small clinic, where speed at the counter and calm for anxious patients decide the design.

## Users and moments
- Pasien and family (including elders and parents with sick children), petugas pendaftaran, perawat, dokter/bidan, apoteker, admin.
- Device: patients on cheap Android or a kiosk tablet; staff on shared desktops, often with a barcode/QR reader.
- Connectivity: unstable; the counter must keep working offline for registration.
- Literacy: mixed; patients under stress read little. Staff are fast typists who hate extra clicks.
- Register: gentle formal for patients ("Silakan menunggu"), clinical terse for staff. Medical terms in Indonesian with Latin only where staff need them.
- Real channel: WhatsApp for appointment reminders; paper kartu berobat; calling the clinic.

## Jobs and information hierarchy
1. Register or find a patient (by No. RM, NIK, name, birth date), pick the poli/service, get a queue number.
2. Staff: see queue by poli, call next, record complaint and vitals, hand off to pharmacy.
3. Patient: know the queue position, estimated wait, what to bring, and when to come back.
4. Admin: daily visit counts and stock-outs, not vanity charts.
Hierarchy: current queue number and position first; patient identity verification (two identifiers) before any clinical data; privacy by default.

## Objects and Origin material
- Nomor antrean tickets from a dispenser, kartu berobat/kartu pasien with No. RM, buku register, resep (prescription) slips, plastic medicine bags with handwritten dosage ("3x1 sesudah makan"), papan nama poli signs, KIA book (maternal-child) with growth charts, timbangan and tensimeter readings.
- Colours: clinical white and mint, signage green, a cross sign in red or green (verify locally on use of health symbols), kraft paper bags.
- Draw: clean ticket stubs, dosage-label tags, calm clinical floor wayfinding bands, and crisp high-contrast queue lanes (avoid decorative graph-paper grid lines behind clinical UI).

## Layout topologies that fit
- **Queue board**: giant current number with per-poli lanes; used at a waiting-room screen and on patient phones.
- **Split desk**: patient search/list left, visit record right (staff).
- **Timeline of visit**: registration > pemeriksaan > obat > selesai.

## Topologies to avoid
- Bento dashboards with decorative metrics at the counter.
- Hero images of smiling doctors; modal-heavy forms; any layout showing diagnoses in lists visible to the room.
- Neon health-tech gradients.

## Type and colour guidance
- Design / networked delivery: choose a crisp installed humanist/grotesque sans (`Plus Jakarta Sans`, `Figtree`, `IBM Plex Sans`, `Public Sans`) with large tabular numerals for queue numbers; reserve `system-ui, sans-serif` strictly as the CSS offline fallback (never raw `Segoe UI` on design artboards).
- Colour: pale mint or cool white surface, deep teal as action, amber for waiting, red only for urgent/allergy. Status words always with colour. Waiting-room screens need 7:1+ from 5 metres; verify by measurement.

## Components that matter
- Queue ticket: `A-017`, poli, estimated wait, QR.
- Patient lookup: No. RM `00-12-345`, NIK masked, Tanggal lahir `04 Mei 2018`, usia computed (`8 th 6 bln`).
- Registration form: Nama, Jenis kelamin, Alamat (Desa/Kecamatan), No. HP `08xx`, Cara bayar (verify locally which insurance names apply), Keluhan.
- Vitals inputs with units: Suhu 36,8 °C, Tensi 120/80 mmHg, BB 54,5 kg. Decimal comma accepted.
- Allergy banner visible across the record.
- Prescription list with dosage line in Indonesian.
- Call-next control with sound/visual cue; "lewati" state.
- Appointment slot picker limited to real availability.

## Visual devices that fit
`ticket-stub` (queue), `giant-numerals` (waiting-room number), `wayfinding-signs` (poli directions), `label-tape` (dosage and allergy tags), `timeline-staff` (visit stages), `ledger-rules` (visit history), `photo-slot` (only for non-clinical identity, with consent).

## Content and microcopy
- Patient: "Nomor antrean Anda A-017. Sekitar 4 orang lagi. Silakan menunggu di ruang tunggu."
- Staff: "Panggil berikutnya", "Simpan dan lanjut ke apotek".
- Error: "Pasien dengan NIK ini sudah terdaftar hari ini (A-009). Buka antrean yang ada?"
- Never give medical advice or diagnosis in UI copy; emergency note "Jika sesak berat atau pingsan, segera ke IGD" is acceptable as static guidance, verify locally.

## Failure modes
- Showing names or conditions on a public screen; use number and initials.
- Wait estimates presented as promises.
- Required fields that block emergency registration.
- Mixing decimal separators in vitals; unit ambiguity.
- Invented clinic hours, services, doctor names or stock; use realistic locale-authentic placeholder names (never robotic `Contoh Pasien A`) and note sample status once in document metadata.

## Accessibility and low-end constraints
- Patients may be ill, elderly or have poor vision: 18px base for patient views, 48px targets.
- Large queue display readable in glare; no colour-only states.
- Counter works offline and syncs; shows pending count.
- 360px for patient view; staff view keyboard-first with predictable Tab order.
- Treat health data as sensitive; do not cache it in shared browsers; verify local privacy rules.
