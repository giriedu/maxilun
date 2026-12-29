# Human Prose Discipline

How Maxilun writes and repairs text that people will read: pages, articles, captions, messages, scripts, reports, interface words. Indonesian and English.

Text reads as machine-made when it could have been written without knowing the subject. Removing suspicious words from such text leaves clean text that still says nothing. The repair is to put knowledge in, then take the padding out, in that order.

This standard is about quality for readers. It does not promise a result from any AI detector: those tools misjudge human and machine text alike, and no wording rule controls them.

---

## 1. Before Writing: Collect Facts

Write down, from the user or the repository, at least three of these. Ask in one grouped message for what is missing.

- One thing that happened, with who, where, and when.
- One number and where it comes from.
- What the reader believes or fears before reading.
- What the reader should do afterwards.
- A phrase the user or their customers really say.
- What the writer thinks, including what they would advise against.

With fewer than three, write a shorter text. Mark gaps as `[PERLU DATA: jumlah pelanggan aktif]` or `[NEEDS DATA: ...]` and list them for the user. Never fill a gap with a plausible number, customer, quote, or story.

---

## 2. Two Modes

- **Edit (default)**: change the least that fixes the text. Keep the writer's terms, dialect, jokes, and opinions, including rough ones. Return the text and a short note on what changed.
- **Detect (audit only)**: quote each passage, name the pattern from §4, and show a rewrite. Give no "AI probability".

---

## 3. Writing Method

1. **Start at the first fact.** Delete the first paragraph of the draft and check whether anything was lost. Usually nothing was.
2. **One subject per sentence, and let it act.** "Bendahara mencocokkan kas tiap Jumat", not "Pencocokan kas dilakukan secara berkala".
3. **Say the thing itself.** Drop the rejected version that nobody proposed ("bukan sekadar aplikasi").
4. **Let facts set the length.** A point with one fact gets one sentence. Sections do not need equal size, and a list does not need three items.
5. **Choose, then commit.** Recommend one option and say when it is wrong. A text that balances everything has no author.
6. **Stop at the last fact.** No recap, no wish, no invitation to reflect. A next step is fine when there is one.
7. **Read it aloud.** Where you would not say it to a customer standing in front of you, rewrite it the way you would say it.

---

## 4. Patterns to Repair

`prose_scan.py` finds the ones marked ⌕. The rest need reading.

| Pattern | Indonesian | English | Repair |
|---|---|---|---|
| ⌕ Stock opening | "Di era digital yang serba cepat" | "In today's fast-paced world" | Start at the first fact |
| ⌕ Announcing | "Penting untuk dicatat bahwa" | "It's worth noting that" | State it |
| ⌕ False contrast | "bukan sekadar X, melainkan Y" | "not just X, it's Y" | Say Y |
| ⌕ Connector chain | "Selain itu, ... Lebih lanjut, ..." | "Moreover, ... Furthermore, ..." | Reorder; most connectors vanish |
| ⌕ Empty praise | "solusi inovatif", "pengalaman mulus" | "seamless", "cutting-edge" | What it does, for whom |
| ⌕ Asserted importance | "memainkan peran penting" | "plays a pivotal role" | The effect it had |
| ⌕ Label list | "**Aman**: data Anda terlindungi" three times | "**Secure**: ..." | Two sentences, or a table if items are compared |
| ⌕ Stock ending | "Kesimpulannya", "Tunggu apa lagi?" | "In conclusion", "Ready to transform...?" | End on the last fact |
| ⌕ Assistant residue | "Tentu, berikut..." | "Certainly! Here is..." | Delete |
| ⌕ Even rhythm | Every sentence about the same length | Same | Join two facts; let one short sentence stand |
| Three of everything | "cepat, aman, dan andal" | "fast, secure, and reliable" | Keep the true one, say how |
| Fake range | "dari petani hingga pengusaha" | "from startups to enterprises" | Name the real group |
| Trailing meaning | "..., mencerminkan komitmen kami" | "..., reflecting our commitment" | Cut the clause |
| Question then answer | "Hasilnya? Luar biasa." | "The result? ..." | State the result |
| Borrowed authority | "para ahli sepakat" | "studies show" | Name the source or cut |
| Title and first sentence say the same | | | Cut one |

**One use is not a fault.** "Penting", "namun", an em dash, and a three-item list are ordinary writing. Repair a habit, not a word. Legal text, quotations, official terms, and a brand's own slogan stay as they are; record the reason with `<!-- prose-scan: allow <rule-id> - reason -->`.

---

## 5. Natural Indonesian

Most stiff Indonesian comes from thinking in English or in office memos.

| Stiff | Natural | Why |
|---|---|---|
| "Anda dapat melakukan pembayaran melalui QRIS" | "Bayar lewat QRIS" | `melakukan` + noun hides the verb |
| "Kami menyediakan layanan pengiriman" | "Kami antar ke rumah" | Say the act |
| "Hal ini dikarenakan stok habis" | "Stoknya habis" | `Hal ini` points at nothing |
| "Produk ini memiliki berat 5 kg" | "Beratnya 5 kg" | `memiliki` is English "has" |
| "merupakan sebuah aplikasi yang" | "aplikasi" | `merupakan sebuah` is "is a" |
| "Silakan klik di sini" | "Lihat jadwal ujian" | Name where the link goes |
| "Terjadi kesalahan yang tidak terduga" | "Foto gagal diunggah karena lebih dari 5 MB. Kecilkan ukurannya, lalu unggah lagi." | What failed, why, what to do |
| "Memuat data Anda..." | "Mengambil data nilai" | Name the data |

- **Pronoun**: pick `Anda` or `kamu` once for the product and never mix. Often neither is needed: "Simpan jadwal".
- **Register**: a village office, a coffee stall, and a bank do not sound alike. Particles (`kok`, `nih`, `lho`, `deh`) fit chat and social captions when the brand really talks that way, one per message at most, and never in errors, invoices, or public service text. Slang added to look human is slop too.
- **Loanwords**: keep the ones users say (`login`, `file`, `QRIS`, `CSV`). Do not put `experience`, `seamless`, or `journey` into Indonesian sentences.
- **Numbers**: `Rp 150.000`, `78,5`, `08.00 WIB`, `14 Desember 2026`.
- **Spelling** follows EYD: `di rumah` but `dirawat`; `mengubah`, not `merubah`; `risiko`, `izin`, `apotek`.

### Worked example

<!-- maxilun-example:bad -->
> Di era digital ini, pencatatan stok yang akurat memainkan peran penting dalam kesuksesan bisnis. Aplikasi kami hadir sebagai solusi komprehensif yang tidak hanya membantu Anda mengelola inventaris, tetapi juga meningkatkan efisiensi operasional secara menyeluruh.
<!-- /maxilun-example:bad -->

Facts obtained from the owner: the shop sells building supplies in Bantul; twice a month a customer paid for cement that was not in the warehouse; the app reduces stock when the cashier prints the receipt.

> Dua kali sebulan ada pembeli yang sudah bayar semen, ternyata gudang kosong. Sekarang stok berkurang begitu kasir mencetak nota, jadi yang tertulis di layar sama dengan yang ada di gudang.

The second text needed three facts, not better adjectives. Without them the honest version is one line: "Stok berkurang otomatis saat nota dicetak."

---

## 6. Interface Words (with `maxilun-craft`)

1. **Buttons**: verb and object: "Ekspor laporan PDF", "Retry webhook sync". Not "Submit", "OK", "Explore", "Learn more".
2. **Errors**: what failed, why, what to do: "Import stopped at row 14: the price column uses commas. Export as UTF-8 CSV and import again." Never blame the user; no "Oops".
3. **Empty states**: the fact and the first action: "Belum ada webhook" with "Tambah webhook".
4. **One name per thing** in navigation, headings, and errors. "Workspace", "Project", and "Organization" for one model is three things to the user.
5. **Status**: only what something measures and the reader can use.

---

## 7. Check and Deliver

1. Run `<python> "<skill-dir>/scripts/prose_scan.py" <file>` (or `-` for stdin; `--lang id` when a short text is misread). Clear every error. Fix each warning or say why it stays.
2. **Do not swap a flagged word for its neighbour.** "Mulus" to "lancar" passes the scan and changes nothing. If the sentence holds no fact, delete it.
3. **Swap test**: put a competitor's name in. Sentences that still work are rewritten or cut.
4. **Fact check**: each number, name, quote, and claim traces to the user or a source. List the open ones.
5. **Look at the shape**: if every section has the same parts in the same order, vary it by what each one has to say.

The scan covers wording and shape. It cannot tell whether a claim is true, whether the text is interesting, or who wrote it.

---

## 8. English Vocabulary to Question

Replace with the plain word unless it is a literal term, a quotation, or a name: `delve`, `tapestry`, `landscape` (figurative), `testament`, `vibrant`, `pivotal`, `intricate`, `meticulous`, `bolster`, `garner`, `underscore`, `interplay`, `multifaceted`, `foster`, `leverage` (verb), `utilize`, `facilitate`, `encompass`, `paramount`, `groundbreaking`, `cutting-edge`, `game-changer`, `transformative`, `revolutionize`, `seamless`, `robust` (outside engineering), `comprehensive` (self-praise), `harness`, `spearhead`, `showcase` (verb), `unprecedented`, `profound`, `thought leader`, `synergy`, `pain points`, `move the needle`, `unlock`.
