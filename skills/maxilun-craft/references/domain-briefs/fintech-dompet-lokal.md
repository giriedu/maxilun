# Fintech dompet lokal domain brief

> A wallet and payment app for everyday Indonesian transactions (QR payment, top-up, transfers, bill payment) where the amount, the recipient and the result must be unmistakable.

## Users and moments
- Everyday users: students, workers, shopkeepers receiving QR payments, parents paying school fees, gig workers.
- Device: Android 8-13 dominant, 360-412px, often battery-saver mode; some iPhones. Shopkeepers use a phone propped at the counter.
- Connectivity: frequent drops mid-transaction; pending states are common. Idempotent retry is a design concern.
- Literacy: digitally fluent but wary of scams; copy must be unambiguous. Many people skim; the amount and recipient name must be impossible to miss.
- Register: santai-sopan ("Kamu" or "Anda" per brand, decide in Brief), short, no financial jargon. Formal for receipts and errors.
- Real channel: WhatsApp-shared payment proof screenshots; QR codes printed at stalls.

## Jobs and information hierarchy
1. Pay: scan or select recipient, enter amount, confirm, see result.
2. Top up or withdraw; check balance and recent activity.
3. Prove payment: share a receipt that a seller or school accepts.
4. Recover from failure: know whether money moved.
Hierarchy: balance and primary pay action, then recent activity, then offers. On confirmation: recipient name, amount, fee, total, source of funds, one confirm button.

## Objects and Origin material
- QR stickers on stall glass, struk (thermal receipts) with dotted lines, mutasi rekening printouts, ATM slips, wallet/envelope (amplop) for cash gifts, pecahan rupiah banknotes' colour coding (blue, red, green, grey by denomination; use as colour relationships only, never reproduce note art), SIM/voucher scratch cards with silver foil, warung tape-written prices.
- Draw: receipt perforation, dotted dividers, scratch-foil texture as a flat grey patch, denomination colour swatches as category tags.

## Layout topologies that fit
- **Receipt/ledger activity list** with grouped dates; each row a mini-receipt.
- **Single-focus confirmation sheet**: one amount, one recipient, one action.
- **Pocket-segmented home** (balance card plus a few action chips) kept shallow.

## Topologies to avoid
- Glossy crypto-style gradient cards, 3D coins, dark neon dashboards.
- Bento of promos above the balance; infinite promotional carousels.
- Confirmation screens where the amount is smaller than promotional text.

## Type and colour guidance
- System stack: `system-ui, Roboto, "Noto Sans", Arial, sans-serif`; tabular lining numerals for money, minimum 24px for the amount being confirmed (display exception token OK).
- Network pair if allowed: a geometric sans for headings and amounts with the system body. Candidate.
- Colour: one confident brand colour used for action and nothing else, neutral greys, strict green (success)/red (failure) paired with icon and text; amber for pending. Avoid colour-blind-fragile pairs. Verify AA in dark mode too; pure white on saturated brand often fails, measure.

## Components that matter
- Amount input: big, `Rp 150.000`, dot-grouping live, quick chips `Rp 50.000 / 100.000`, never accept letters; minimum/maximum messages.
- Recipient card: Nama (as registered), No. HP `0812-xxxx-7890` masked, or merchant name with NMID-style identifier (verify locally).
- PIN pad with large keys, shuffled option, masked dots, lockout message.
- Result screen states: Berhasil, Diproses, Gagal, each with next steps and reference `TRX-20261128-88217`.
- Receipt: Tanggal `28 Nov 2026, 14.03 WIB`, rincian, biaya admin, total; share as image.
- Activity row: icon, name, amount with sign `-Rp 25.000`, status.
- Top-up methods list with fee and arrival time (data from client only).
- Security prompts: "Jangan bagikan PIN atau kode OTP kepada siapa pun."

## Visual devices that fit
`receipt-print` (primary), `ticket-stub` (payment proof), `ledger-rules` (mutasi), `label-tape` (status/category tags), `giant-numerals` (balance or amount, one per screen), `terminal-log` (technical transaction details disclosure), `rubber-stamp` (LUNAS on bill payments).

## Content and microcopy
- Tone: calm and exact. "Bayar", "Konfirmasi", "Bagikan bukti".
- Pending: "Pembayaran sedang diproses. Jangan bayar ulang; saldo Anda akan diperbarui. Cek status di Riwayat."
- Failure: "Pembayaran gagal. Saldo Anda tidak berkurang. Coba lagi atau gunakan metode lain."
- Never promise cashback or interest not supplied; no fake rates; regulatory/limit claims "verify locally".
- Invent fresh realistic Indonesian account names rather than robotic `Contoh Akun A` prefixes; note sample status once in document metadata.

## Failure modes
- Ambiguous pending state that invites double payment.
- Amount misread because of lookalike separators; mixing `.` and `,`.
- Promo content competing with the confirm button.
- Dark patterns around fees; hidden admin cost until the last step.
- Success shown optimistically before the server confirms.

## Accessibility and low-end constraints
- 360px; confirmation fits one screen without scroll; thumb-reachable action at bottom.
- Reduced motion; no heavy Lottie; first load under 250 KB.
- PIN pad accessible with TalkBack; amount announced in words.
- Sunlight: amounts at 7:1; avoid thin weights.
- Offline: queue nothing financial; show clear "tidak ada koneksi" and do not retry blindly.
