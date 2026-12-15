# F&B restoran dan warung domain brief

> Menu, ordering and kitchen-flow tools for a warung, cafe or small restaurant, where the menu board feel, fast table ordering and a legible kitchen ticket matter.

## Users and moments
- Pelanggan (diners at a table, or ordering for pickup), kasir, pelayan, dapur/koki, pemilik.
- Device: diners on their own Android phones scanning a QR at the table; cashier on a tablet or old POS; kitchen on a wall screen or printed ticket.
- Connectivity: shop Wi-Fi or data; the kitchen must keep working if internet drops.
- Literacy: mixed; the menu is read by photo and price first. Staff are time-pressed and wear greasy hands.
- Register: santai-ramah for diners ("Mau pesan apa?"), terse for kitchen. Local dish names stay as the owner writes them (regional spellings).
- Real channel: WhatsApp pre-orders and delivery groups; GoFood-style marketplaces are separate; do not copy their look.

## Jobs and information hierarchy
1. Diner: see menu by category, price, spice level and availability; place an order with notes; pay; see order progress.
2. Cashier: take walk-in orders, split bills, close the day.
3. Kitchen: see the queue in order of time with notes and table, mark done.
4. Owner: what sold, what ran out, daily takings.
Hierarchy (diner): dish name, photo (optional), price, add; then notes. Hierarchy (kitchen): table/number, items, notes, elapsed time.

## Objects and Origin material
- Chalkboard and papan menu with hand-lettered prices, laminated menu with photos, warung bench cloth, banana leaf and kertas nasi (oil-spotted wrapping paper), nota with carbon copy, order slips on a spike or clip, plastic stool colours, enamel plates with floral rims, sambal jar labels, tin signs with distressed lettering, gerobak (cart) paintwork, sticker labels on takeaway boxes.
- Draw: oil-spot translucent paper tint, ink-stamp price numerals, chalk lettering style via bold hand-painted display (font or SVG), enamel rim as a thin double border, order spike slip with torn edge.

## Layout topologies that fit
- **Menu-board list**: category headers like painted banners, dish rows with leader dots to prices, as on a physical menu.
- **Order slip / kitchen ticket column**: kanban-like queue of tickets by time.
- **Table-sheet ordering**: category rail on top, items below, sticky total bar.

## Topologies to avoid
- Generic food-delivery card grid with large stock photos for every dish.
- Bento hero about "our story" before the menu.
- Pop-up promo modals; menu in PDF.

## Type and colour guidance
- System stack: `system-ui, Roboto, "Noto Sans", Arial, sans-serif`; prices in bold tabular numerals.
- Network pair if available: a hand-painted/sign-painter display face for category headers plus system body. Candidate; do not use for prices or notes.
- Colour: derive from the place: sambal red-orange, banana-leaf green, enamel white, soot grey. Choose one dominant hue and one accent; avoid appetite-cliche red+yellow stacks unless the brand is that. Verify AA on coloured banners; white on orange often fails.

## Components that matter
- Menu item: Nama `Nasi Goreng Kampung`, Harga `Rp 18.000`, level pedas chips, stock state `Habis`, optional photo slot.
- Option sheet: Porsi, Tambahan (telur `+Rp 4.000`), Catatan ("tanpa kecap, sambal terpisah").
- Cart with running total, tax/service lines only if the client sets them (verify locally).
- Table identifier `Meja 7` from QR; pickup name and No. HP `08xx`.
- Order status: Diterima > Dimasak > Siap > Diantar.
- Kitchen ticket: nomor `#042`, Meja, items with qty, notes bold, elapsed minutes, Done button big.
- Cashier: pembayaran tunai with change calculator, QR payment, split bill.
- Daily recap: terjual per menu, kas masuk, stok habis.

## Visual devices that fit
`receipt-print` (nota and kitchen tickets), `label-tape` (spice/halal-status labels as the client provides, verify locally), `poster-blocks` (daily special), `photo-slot` (dish photos), `specimen-type` (menu typographic character), `ledger-rules` (leader-dot rows), `cut-collage` (banner).

## Content and microcopy
- Tone: warm, a little playful, never childish. "Pesan", "Tambah catatan", "Pesanan Anda sedang dimasak".
- Out of stock: "Maaf, Soto Ayam habis hari ini. Coba Soto Betawi?"
- Error: "Pesanan belum terkirim. Periksa koneksi; pesanan Anda masih di keranjang."
- Do not invent halal certification, awards, or review counts. Use realistic menu dish names (never robotic `Contoh Menu A`) and note sample status once in document metadata.

## Failure modes
- Photos too heavy; menu loading slowly while customers wait.
- Notes field hidden, causing allergy/spice mistakes.
- Kitchen screen without sound or large type; tickets lost on refresh.
- Rupiah formatting inconsistent (Rp18rb vs Rp 18.000).
- Copying marketplace look-and-feel.

## Accessibility and low-end constraints
- 360px menu list with 56px rows; add button 44px+; no hover.
- First view under 200 KB; photos optional and lazy; menu cached for offline view.
- Kitchen display text at least 24px, high contrast, readable at 2 m; steam and grease: avoid fine strokes.
- Sunlight at outdoor tables: contrast 7:1 for prices.
- Order queue persisted locally; retry on reconnect with visible state.
