# Alur Kerja Maxilun

Ringkasan operasional. Aturan yang mengikat ada di `skills/maxilun/SKILL.md` dan `skills/maxilun/references/orchestration.md`.

## Dari permintaan ke jawaban

1. **Pahami hasil.** Tentukan artefak akhir yang berubah, bukan kata yang kebetulan disebut.
2. **Timbang.** Keputusan yang mudah dibatalkan langsung dikerjakan. Yang mahal dibatalkan ditanyakan sekali, dengan satu rekomendasi.
3. **Temukan kode** lewat knowledge graph, lalu baca hanya rentang yang dikembalikan.
4. **Ukur.** Kecil: satu pemilik. Lintas domain: paling banyak tiga wave dengan paling banyak tiga unit per wave.
5. **Delegasikan** dengan paket lengkap.
6. **Periksa hasil** lewat perintah pada `DONE GATE`.
7. **Satukan** menjadi satu jawaban: yang berubah, alasannya, bukti, dan risiko tersisa.

Memanggil `maxilun` tanpa tugas, atau menulis "menu skill", menampilkan peta spesialis.

## Paket delegasi

`GOAL`, `WRITE SET`, `OUT OF SCOPE`, `READ PLAN`, `CONTRACTS`, `INVARIANTS`, `DONE GATE`, `RETURN`. Dua unit dalam satu wave tidak boleh menulis file yang sama.

Agent yang memerlukan keahlian lain mengembalikan kebutuhan itu kepada pemanggil. Ia tidak memanggil agent lain sendiri.

## Bila gagal

| Kejadian | Tindakan |
|---|---|
| Unit gagal pertama kali | Ulangi sekali dengan paket lebih sempit |
| Gagal lagi | Kerjakan langsung di sesi utama dan laporkan |
| Cacat yang sama muncul dua kali | Diagnosis di `maxilun-insight` |
| Hasil dua agent bertentangan | Bandingkan bukti; kontrak yang disepakati lebih dulu yang berlaku |
| Host tanpa subagent | Jalankan unit berurutan; rapat ditandai `[simulated]` |
| Perintah tidak bisa dijalankan | Tulis `[UNVERIFIED]` beserta perintahnya |

## Contoh rute domain baru

| Permintaan | Pemilik | Pendamping |
|---|---|---|
| Integrasi 9Router dengan fallback | `maxilun-ai` | tidak ada |
| Dashboard KPI lintas divisi | `maxilun-craft` | `maxilun-data` menetapkan rumusnya lebih dulu |
| Migrasi PowerBuilder 9 ke web | `maxilun-desktop` | `maxilun-architect` |
| Robot dengan ROS 2 | `maxilun-iot` | `maxilun-ai` bila melatih modelnya |
| Mail server sendiri | `maxilun-deploy` | `maxilun-sentinel` |

Coba sendiri: `python cli.py route "<permintaan>"`.

## Menambah kemampuan

1. Cari pemilik yang ada di `docs/SKILL-CONTRACTS.md`. Buat skill baru hanya bila tidak ada.
2. Tulis referensi, lalu daftarkan di frontmatter dan `references/index.md`.
3. Tambahkan satu baris di `DOMAIN_ROUTES`, serta contoh di `scripts/test_domain_integration.py`: permintaan yang harus masuk **dan** permintaan mirip yang tidak boleh ikut.
4. Tambahkan satu kasus di `evals/evals.json`.
5. Jalankan `python scripts/build_registry.py`, lalu `python scripts/test-suite.py`.
