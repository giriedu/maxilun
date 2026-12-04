# Event komunitas dan desa domain brief

> Announcement, RSVP and coordination pages for village and community events (gotong royong, lomba 17 Agustus, bazar, pengajian, festival, pelatihan) that live on printed posters and WhatsApp.

## Users and moments
- Warga (all ages), panitia (volunteers with day jobs), ketua RT/RW or karang taruna, local sponsors, visitors from nearby desa.
- Device: Android phones; panitia use a laptop or phone for lists; a poster QR leads to the page.
- Connectivity: village signal; the page is often opened once from a poster QR or a WhatsApp forward and must answer everything at once: what, when, where, how.
- Literacy: broad; posters are read at distance. Elder attendees get information from relatives.
- Register: santai-hangat with a communal "kita" voice; formal for religious or official segments. Respect local custom in tone and avoid mixing sacred and commercial styling.
- Real channel: WhatsApp group of the RT/desa; posters at balai desa, warung and masjid noticeboards; microphone announcements.

## Jobs and information hierarchy
1. Warga: know the event name, date, time, place and what to bring; add to calendar; get directions.
2. Warga: register or sign up (lomba, jaga stand, door prize) and get a confirmation.
3. Panitia: see who registered, assign roles, send reminders, track contributions (iuran) and spending.
4. Public: see results, schedule changes and photos afterwards.
Hierarchy: event name, date and time (with day name), place, one primary action (Daftar), schedule (rundown), then details. Changes ("Jadwal berubah") sit on top.

## Objects and Origin material
- Poster/baliho with big headline and sponsor row, spanduk (banner) in vinyl with grommets, umbul-umbul flags, rundown acara sheet, lomba bracket paper, daftar hadir with signature lines, kupon (tear-off coupons), bendera segitiga string bunting, tikar and tenda, panggung stage with lampu, kas ledger book, stempel RT.
- Textile and craft: honour local weaves by asking the client; do not invent motifs. A generic woven grid is acceptable.
- Draw: bold poster blocks, bunting triangles, tear-off coupon strip, rundown with time column, bracket lines.

## Layout topologies that fit
- **Poster page**: massive headline and date block, then rundown below; designed like a baliho that scrolls.
- **Rundown timeline**: times on the left, activities and place on the right, with the "sekarang" marker on the day.
- **Registration list + contribution ledger** for panitia.

## Topologies to avoid
- SaaS landing with feature grid; stock photos of festival crowds.
- Multi-step ticket funnels for free local events; account creation to RSVP.
- Tiny-date typography; poster text on busy photos without scrim.

## Type and colour guidance
- System stack: `system-ui, Roboto, "Noto Sans", Arial, sans-serif` with heavy weights; the display exception token for the date or headline.
- Network pair if allowed: a loud condensed or slab display for headline plus system body. Candidate.
- Colour: loud and communal: choose 2-3 saturated festival colours plus off-white and near-black, building contrast by value rather than hue. Do not default to cream+green. For religious events use restrained palettes. Verify AA; yellow-on-white fails.

## Components that matter
- Date block: `Sabtu, 29 November 2026`, `08.00 WIB - selesai`, countdown only for real dates.
- Place: `Balai Desa Sukamaju, RT 03/RW 05, Kec. Sukamaju`, with a map link and landmark text ("depan masjid").
- Rundown list with time column `07.30 Senam bersama`.
- RSVP form: Nama, RT/RW, No. HP `08xx`, jumlah orang, pilihan lomba; success with confirmation code.
- Lomba bracket or schedule table, results table with juara 1-3.
- Iuran/kas ledger: tanggal, keterangan, masuk `Rp 50.000`, keluar, saldo; publicly viewable for trust.
- Volunteer slots with "Butuh 3 orang" counters.
- Share to WhatsApp with prefilled invitation text; poster download as image.
- Photo gallery after the event.

## Visual devices that fit
`poster-blocks` (primary), `cut-collage` (festival feel), `ticket-stub` (RSVP confirmation, kupon), `timeline-staff` (rundown), `ledger-rules` (kas), `geometric-weave` (generic woven border), `rubber-stamp` (SELESAI, DIBATALKAN), `photo-slot` (documentation), `giant-numerals` (date).

## Content and microcopy
- Tone: inviting and plain. "Ayo ikut", "Daftar lomba", "Bawa tikar sendiri".
- Update: "Jadwal berubah: acara dimulai 09.00 karena hujan."
- Confirmation: "Terima kasih, Pak Budi. Kode Anda BZ-017. Sampai jumpa di Balai Desa."
- Error: "Pendaftaran belum terkirim. Coba lagi, atau kirim nama dan nomor HP ke panitia lewat WhatsApp."
- Never invent sponsors, quotas, prize values or official endorsements; sample content labelled "contoh". Permits and local rules: verify locally.

## Failure modes
- Missing day name and time zone; date in a format locals do not use.
- RSVP requiring login; confirmation that vanishes after closing the page.
- Public kas without context, shaming individuals; show totals and items, not who owes.
- Posters reproducing religious or ceremonial motifs as decoration.
- Same template used for pengajian and music festival.

## Accessibility and low-end constraints
- 360px poster page; the date and place visible in the first screen with 24px+ type.
- Under 150 KB; photos after the fold lazy; works from a WhatsApp in-app browser.
- Poster QR leads straight to the page; printed short URL as backup.
- Elder-friendly: 18px base, high contrast, no gesture-only controls.
- Offline: rundown cacheable; RSVP draft retained when signal drops.
