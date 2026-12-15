# Domain briefs index

> Pick the brief whose users, objects and failure modes match the request, read it in full, then take its candidates into the Brief; fonts and devices are candidates, not mandates.

Each brief follows one schema: users and moments, jobs, objects and origin material, topologies that fit/avoid, type and colour, components, visual devices (ids from `references/visual-devices.md`), microcopy, failure modes, accessibility and low-end constraints. Regulatory or institutional claims in any brief are "verify locally".

| File | Domain | Keywords (id / en) | Best-fit topologies |
|---|---|---|---|
| `sekolah-operator-dapodik.md` | School data operator back office | sekolah, operator, dapodik, NISN, NPSN, rombel, guru, siswa, sinkronisasi / school admin, student records, roster, data sync | ledger table, master-detail split, fix queue |
| `ppdb-orangtua-mobile.md` | Parent-facing school admission, mobile | PPDB, pendaftaran siswa baru, orang tua, zonasi, berkas, pengumuman / admissions, enrolment, parent app, document upload | stepper, checklist + timeline, ticket result card |
| `koperasi-keuangan-mikro.md` | Cooperative and microfinance | koperasi, simpan pinjam, angsuran, SHU, anggota, kwitansi / savings and loan, instalments, passbook, receipts | ledger, split desk, instalment grid |
| `layanan-publik-pemerintah-daerah.md` | Local government citizen services | layanan publik, desa, kecamatan, surat, perizinan, pengaduan, antrean / civic portal, permits, complaints, queue | task index, stepper + checklist, map/directory split |
| `puskesmas-klinik.md` | Community health centre and clinic | puskesmas, klinik, pasien, antrean, rekam medis, apotek, poli / patient queue, registration, visit record, pharmacy | queue board, split desk, visit timeline |
| `umkm-toko-online.md` | Small business online shop | UMKM, toko online, pesanan, ongkir, WhatsApp, produk / storefront, orders, shipping, social commerce | price-forward grid, catalogue + order bar, poster block |
| `pertanian-komoditas.md` | Agriculture and commodity tools | petani, kelompok tani, harga komoditas, panen, lahan, penyuluh / farming, crop prices, harvest log, extension | price board, log timeline, map/contour split |
| `fintech-dompet-lokal.md` | Local wallet and payments | dompet digital, QR, top up, transfer, mutasi, PIN / e-wallet, payment, QR pay, transaction history | receipt/ledger list, single-focus confirmation sheet |
| `transportasi-tiket.md` | Transport booking and e-tickets | tiket, bus, kereta, kapal, jadwal, kursi, keberangkatan / ticketing, schedule, seat map, boarding | departure board, ticket stub, seat grid + route timeline |
| `fnb-restoran-warung.md` | Restaurant and warung ordering | menu, pesanan, meja, dapur, kasir, warung / menu, table ordering, kitchen display, POS | menu-board list, kitchen ticket column, table-sheet ordering |
| `media-berita-lokal.md` | Regional news and bulletin | berita, redaksi, pengumuman, iklan baris, berita duka, rubrik / local news, announcements, classifieds, editorial | column editorial, index cards, timeline feed |
| `event-komunitas-desa.md` | Village and community events | acara desa, lomba, gotong royong, rundown, iuran, panitia / community event, RSVP, rundown, volunteers | poster page, rundown timeline, registration + ledger |

## How to use
1. Match by keyword; if two briefs overlap (e.g. a koperasi with a wallet), read both and keep the stricter accessibility rule.
2. The Brief's Delivery line decides fonts: no network means the system stack; a brief's network pair is used only when self-hosted woff2 or network is confirmed.
3. Topology is chosen from the "fit" list per surface; do not default to bento.
4. Devices come from the "Visual devices that fit" section; use at most two per screen and keep them out of data regions.
5. Invent fresh, plausible locale-authentic sample names and values per project — never prefix rows with robotic labels like `Contoh Siswa A` or `User 1`, and never recycle names from skill docs; place any sample disclaimer once in document metadata or a subtle footer note, and do not invent policies, prices, legal facts, testimonials or metrics presented as real.
