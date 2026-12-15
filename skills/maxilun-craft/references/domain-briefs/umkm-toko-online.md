# UMKM toko online domain brief

> A small business owner's storefront and order tool, where the real shop lives in WhatsApp and Instagram and the site's job is to turn a product photo into a confirmed order.

## Users and moments
- Pemilik UMKM (home bakery, batik seller, handicraft, fashion reseller), a family member packing orders, and pembeli browsing on a phone.
- Device: owner on mid-range Android; buyers on mostly Android 8-13, 360-412px, arriving from an Instagram or WhatsApp link.
- Connectivity: mobile data; photos must be light. Owner updates stock in bursts.
- Literacy: high social-media fluency, low tolerance for admin screens. Buyers expect to see price in the first view.
- Register: santai-sopan with buyers ("Kak", "Silakan dipesan ya"); formal only for invoices. Choose per brief; never mix within one screen.
- Real channel: WhatsApp checkout is the default. A cart that ends in "Pesan via WhatsApp" with a prefilled message is often better than a payment gateway.

## Jobs and information hierarchy
1. Buyer: see product, price, variant, availability; add to order; send to the seller.
2. Owner: add a product in under a minute from a phone photo; mark sold out; see new orders.
3. Both: shipping cost and courier choice, order proof (invoice), tracking via resi number.
Hierarchy (buyer): photo, name, price in rupiah, variant, order button; shipping and terms second. Hierarchy (owner): orders to handle today, stock alerts, then catalogue.

## Objects and Origin material
- Packaging: kraft paper, kardus with tape, label sticker with handwritten name, plastic mika boxes, thank-you cards, bubble wrap, resi slips with barcode, price tags tied with string, plastik klip.
- Market signs: hand-painted price boards, chalk menus, banner kain, nota bon pads with carbon copies.
- Textile hints (if the product is fabric): honour the maker's own pattern; do not invent regional motifs.
- Draw: kraft brown, tape strip, sticker label, hand-written price tag, resi barcode strip, polaroid-like product photo border.

## Layout topologies that fit
- **Product grid with price-forward cards** (2 columns at 360px), editorial first row for the hero product.
- **Catalogue list + sticky order bar**: tap product, variants in a sheet, running total at the bottom.
- **Poster-block landing** for a single product drop (launch, Ramadan set) with one order button.

## Topologies to avoid
- Generic SaaS hero, "trusted by thousands" strips, pricing tables.
- Mega menus; popups on entry; 5-step checkout when WhatsApp suffices.
- Identical card grids for everything when one featured item deserves scale.

## Type and colour guidance
- System stack: `system-ui, Roboto, "Noto Sans", Arial, sans-serif`. Price in bold tabular numerals.
- Network pair if allowed: an expressive display face for the shop name and a plain sans body. Candidate; derive character from the shop's product, not trend.
- Colour: pull from the product and packaging (kraft + one accent from the product), keep neutrals warm, price colour high contrast. Do not default to cream+green. Verify AA on image overlays with a scrim.

## Components that matter
- Product card: photo slot with fixed ratio, Nama, `Rp 85.000` (coret `Rp 100.000` only if real), stock badge `Sisa 3`.
- Variant picker: ukuran, warna, level pedas; disabled with reason when out.
- Quantity stepper, order summary, ongkir estimate by kecamatan select, courier choice.
- Buyer details: Nama, No. WhatsApp `08xx`/`+62`, Alamat lengkap, Kode pos, Catatan.
- WhatsApp handoff button building a prefilled text of the order.
- Invoice/nota with `Tanggal 28 November 2026`, rincian and total.
- Owner: quick-add product (camera, name, price, stock), order status chips Baru/Dikemas/Dikirim/Selesai, resi input.

## Visual devices that fit
`photo-slot` (primary), `label-tape` (price and variant tags), `receipt-print` (nota), `cut-collage` (hero of a drop), `poster-blocks` (launch), `halftone-duotone` (product-photo treatment when photos are inconsistent), `ticket-stub` (order confirmation).

## Content and microcopy
- Tone: friendly and brisk. "Pesan sekarang", "Tanya stok via WhatsApp".
- Order message: "Halo, saya mau pesan: 2x Kue Lapis (Rp 70.000). Atas nama Sari, kirim ke Kec. Sukamaju."
- Error: "Stok tinggal 2. Kurangi jumlah atau hubungi penjual."
- Empty: "Belum ada produk. Tambahkan produk pertama dari foto."
- Never invent reviews, "terjual 1rb+" counts, or discounts; use realistic product names (never robotic `Contoh Produk A`) and note sample status once in document metadata.

## Failure modes
- Photos 4 MB each, killing load time.
- Price hidden behind a tap; shipping revealed only at the last step.
- Checkout requiring account creation.
- Same look as every template shop: pastel gradient + rounded cards.
- Fake urgency timers and fabricated social proof.

## Accessibility and low-end constraints
- Responsive images, `loading=lazy`, WebP with JPEG fallback; budget 300 KB first view.
- 360px two-column grid with 44px minimum tap areas; price 16px+.
- Works in Instagram/WhatsApp in-app browsers; no reliance on hover.
- Outdoor contrast: price and order button at 4.5:1 minimum over any photo (use scrim).
- Offline-friendly owner draft for new products; image compression before upload.
