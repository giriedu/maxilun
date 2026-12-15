# Transportasi dan tiket domain brief

> Schedules, seat booking and e-tickets for buses, trains, ferries and shuttle travel, where a passenger must find the right departure and later show a ticket at a crowded gate.

## Users and moments
- Penumpang (commuters, mudik travellers, students going home, families), agen/loket staff, driver or conductor scanning tickets, operator managing schedules.
- Device: Android phones, often in motion, one hand, glare. Conductors use cheap scanners or phones. Terminal kiosks exist.
- Connectivity: poor at terminals and on the road. The ticket must open without network once issued.
- Literacy: mixed; place names and times matter more than prose. Peak seasons spike traffic.
- Register: polite and short ("Pilih keberangkatan"). Times in 24h `14.30` with zone WIB/WITA/WIT.
- Real channel: WhatsApp for sending the e-ticket and for asking the agent; screenshots of tickets are the de facto offline copy.

## Jobs and information hierarchy
1. Search route and date; compare departures by time, price, seat availability.
2. Pick seats, enter passenger names, pay.
3. Carry the ticket: boarding time, gate/platform, seat, QR, passenger.
4. React to change: delay, cancel, reschedule.
Hierarchy: route and date, then departure list sorted by time, then price; at the gate, ticket QR and seat fill the screen. Delay information is a first-class element.

## Objects and Origin material
- Karcis (paper tickets) with perforation and punched holes, boarding passes with barcode strips, jadwal boards (split-flap or LED), terminal signage with pictograms, seat maps on bus doors, route lines on schedule posters, ticket stamp machines, plat nomor (licence plate) fonts, destination blinds on buses with scrolling dot text.
- Colours: operator livery stripes, signage green/blue, hazard yellow-black on platform edges.
- Draw: perforation edges, stub notches, timetable rows, route lines with stops, dot-matrix destination type, seat-grid maps.

## Layout topologies that fit
- **Departure board list** (rows with time, route, price, seats) with strong rows and rule lines.
- **Ticket stub**: tall card with tear line separating trip data from QR; the core artifact.
- **Seat-grid map** with legend; plus a **route timeline** showing stops and times.

## Topologies to avoid
- Photo-hero destination marketing before search.
- Bento promo tiles above the search form.
- Seat maps drawn too small to tap; hidden delay notices; calendar widgets that need precise taps on small screens.

## Type and colour guidance
- System stack: `system-ui, Roboto, "Noto Sans", Arial, sans-serif`; tabular numerals for times; dot-matrix-like or condensed display for destination names is a network-pair candidate (only where fonts are available).
- Colour: operator-livery-inspired two-colour system plus signage yellow; seat states (available, selected, taken, women-only if applicable, verify locally) distinguished by shape/pattern plus colour. Verify AA, particularly yellow on white.

## Components that matter
- Search: Asal, Tujuan (searchable terminal list), Tanggal (`Sabtu, 29 November 2026`), Penumpang count.
- Departure row: `08.00 → 14.30`, `Jakarta - Cirebon`, `Rp 185.000`, `Sisa 6 kursi`, class tag.
- Seat map: grid with aisle, numbering `12A`, tap to select, legend.
- Passenger form: Nama sesuai identitas, NIK (16 digits) or other ID type, No. HP `08xx`, per passenger.
- Payment summary with fee breakdown.
- E-ticket: kode booking `K7QX92`, QR, boarding time, gate, seat, passenger; downloads as image/PDF and works offline.
- Status banner: "Terlambat 25 menit", with new estimate.
- Reschedule/cancel with plainly stated fee data from the client (verify locally).

## Visual devices that fit
`ticket-stub` (primary), `wayfinding-signs` (terminal gate), `map-grid` (seat maps, route maps), `timeline-staff` (stops), `receipt-print` (payment proof), `label-tape` (class tags), `giant-numerals` (departure time on the ticket), `terminal-log` (schedule changes feed).

## Content and microcopy
- Tone: precise. "Cari tiket", "Pilih kursi", "Tunjukkan QR di gerbang".
- Delay: "Keberangkatan mundur 25 menit. Perkiraan baru 14.55 WIB."
- Error: "Kursi 12A baru saja dipesan orang lain. Pilih kursi lain; sisa 5."
- Do not invent fares, routes or operators; use realistic corridor examples (never robotic `Contoh Rute A`) and note sample status once in document metadata.

## Failure modes
- Ticket that needs network to open.
- Time zones omitted on cross-region trips.
- Seat hold without a visible timer; surprise expiry at payment.
- Name format mismatches with the ID shown at the gate.
- Screens where QR is small or on a dimmed low-contrast card.

## Accessibility and low-end constraints
- QR full-brightness mode and high contrast (black on white, at least 240 px); keep the code on a plain background.
- 360px list rows with 56px height; seat cells at least 40px with 8px gap.
- Offline ticket cache via service worker or downloadable image.
- Sunlight: time and platform at 7:1; large type for gate view.
- Under 200 KB initial; no map tiles required for search; text fallback for the seat map.
