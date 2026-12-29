# Laporan Pengujian Integrasi

Dijalankan 29 Desember 2026 di Linux (Python 3.13, Node 22) pada salinan kerja yang ukuran filenya cocok dengan folder di laptop. Tes belum dijalankan di Windows.

## Hasil

| Pemeriksaan | Sebelum | Sesudah |
|---|---|---|
| `python scripts/test-suite.py` | Lulus, kecuali Archify yang saat itu belum disalin ke lingkungan uji | Lulus, kode keluar 0 |
| `scripts/test_agent_*.py` (5 file) | Lulus | Lulus, 226 tes |
| `scripts/test_domain_integration.py` | Belum ada | Lulus, 13 tes |
| `python cli.py lint skills/` | - | Lulus |
| `python scripts/skill_security.py` | Belum ada | 0 temuan |
| `python scripts/build_registry.py --check` | Belum ada | 0 masalah |
| `python harness/cli.py check .` | **Gagal** pada 8 file | **Gagal** pada 8 file yang sama |
| `scripts/test_feedback_probe.cjs` | Lulus | Lulus |
| `scripts/test_draft_save.cjs`, `test_r3f.cjs` | Tidak berjalan | Tidak berjalan: `playwright-core` tidak terpasang |

Vendor Archify untuk pengujian diambil dari repo asalnya, tag v3.4.0. Hash 788 filenya sama dengan yang tercatat di Git laptop.

## Ketepatan rute

| Kumpulan permintaan | Sebelum | Sesudah |
|---|---|---|
| 22 permintaan domain baru, ditulis sebelum aturan rute dibuat | 5 benar | 22 benar |
| 30 permintaan lain, ditulis setelah aturan selesai | 15 benar | 28 benar |

Pengukuran pertama pada kumpulan kedua menghasilkan 26 benar. Tiga cacat aturan yang terlihat di sana lalu diperbaiki, jadi angka 28 bukan lagi pengukuran buta. Satu dari dua sisanya ("proposal pengadaan robot") juga salah sebelum integrasi. Satu lagi adalah permintaan yang sengaja tidak punya pemilik jelas.

## Pemetaan ke 14 butir uji

| No | Butir | Bukti | Status |
|---|---|---|---|
| 1 | Dapat dimuat | `harness/cli.py doctor` | Lulus |
| 2 | Semua skill terdeteksi | 32 dari 32 | Lulus |
| 3 | Agent dapat dipanggil | 21 terdaftar dan rutenya diuji lewat CLI | Sebagian: tanpa model AI sungguhan |
| 4 | Alat sesuai konfigurasi | Tes registry alat, bash terbatas, server graf | Lulus |
| 5 | Terima dan kembalikan tugas | Tes kontrak dan runtime agent dengan provider tiruan | Sebagian |
| 6 | Delegasi | Tes rapat dan bus agent dengan provider tiruan | Sebagian |
| 7 | Tanpa delegasi berputar | Pemeriksaan registry; subagent tidak menerima alat delegasi | Lulus |
| 8 | Tanpa konflik instruksi | Blok aturan inti identik; kontrak kepemilikan lengkap | Lulus untuk aturan yang bisa diuji mesin |
| 9 | Tanpa kerja ganda | Satu pemilik per permintaan pada 27 rute baru dan 23 rute tetangga | Lulus |
| 10 | Memori dan konteks | `test_agent_context.py` | Lulus |
| 11 | Workflow lama | Seluruh suite lama tetap lulus | Lulus |
| 12 | Workflow baru | Tes domain | Lulus |
| 13 | Error dan fallback | Tes pemindai dengan masalah yang sengaja ditanam, dan suite lama | Lulus |
| 14 | Dependensi | Tidak ada dependensi baru; `npm pack --dry-run` berhasil | Lulus |

Installer dan uninstaller bash diuji pada direktori home tiruan: 32 skill terpasang di Claude, Codex, dan Agents, lalu terhapus bersih. `install.ps1` tidak berubah dan tidak diuji.

## Kegagalan lama pada `harness check`

`CHANGELOG.md`, `copywriting-systems.md`, `voice-synthesis-direction.md`, `harness-engineering.md`, `discovery.md`, `staged-synthesis.md`, `choreography-styles.md`, `studio-craft-engine.md`. Sebagian besar temuannya adalah daftar berpola "label tebal: penjelasan".

## Belum terbukti

- Mutu jawaban model saat memakai referensi baru. Sebelas kasus eval sudah tersedia, tetapi belum dijalankan dengan model.
- Isi teknis referensi belum diuji pada perangkat, server, atau IDE PowerBuilder sungguhan.
