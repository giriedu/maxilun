# Arsitektur Maxilun

Berlaku untuk Maxilun 1.3.0 setelah integrasi domain dari `maxilun-pro-main` (29 Desember 2026).

## Bentuk sistem

```mermaid
flowchart TD
    U[Permintaan pengguna] --> O[Skill maxilun: triase, ukuran, pemilik]
    O --> K[Knowledge graph: lokasi kode]
    O --> R{Satu pemilik cukup?}
    R -- ya --> S[Satu skill spesialis]
    R -- tidak --> W[Wave: kontrak, implementasi, bukti]
    W --> A[Agent spesialis]
    A --> V[Verifier atau UI reviewer]
    S --> V
    V --> O
    O --> J[Satu jawaban akhir]
```

| Lapisan | Lokasi | Tugas |
|---|---|---|
| Orchestrator | `skills/maxilun/` | Memilih pemilik, mengukur pekerjaan, menyusun wave, meminta bukti |
| Pengetahuan | `skills/maxilun-*/` | 31 spesialis; tiap `SKILL.md` ringkas, detail di `references/` |
| Pelaksana | `agents/` | 21 agent dengan izin alat yang berbeda |
| Runtime opsional | `harness/` | Router, loop agent, bus pesan, gerbang UI, batas alat |
| Pemeriksa | `scripts/`, `skills/*/scripts/` | Tes, lint, pemindai keamanan, pembuat registry |
| Pihak ketiga | `vendor/` | 100x (MIT) dan Archify 3.4.0 (Apache-2.0), tidak diubah |

## Sumber kebenaran

Tiap informasi hanya ditulis di satu tempat. Dokumen lain merujuk ke sana.

| Informasi | Sumber |
|---|---|
| Identitas, pemicu, referensi sebuah skill | frontmatter `SKILL.md` |
| Izin dan skill sebuah agent | frontmatter `agents/*.md` |
| Kewajiban semua agent | `skills/maxilun/references/agent-contract.md` |
| Batas kepemilikan | `docs/SKILL-CONTRACTS.md` |
| Aturan pemilihan saat dua skill cocok | `skills/maxilun/references/routing.md` |
| Rute deterministik di harness | `harness/router.py`, tabel `DOMAIN_ROUTES` |
| Riwayat perubahan | `CHANGELOG.md` |

`MAXILUN_AGENT_REGISTRY.md` dan `MAXILUN_SKILL_REGISTRY.md` dibuat dari frontmatter oleh `scripts/build_registry.py`. Tes gagal bila keduanya tertinggal.

## Mengapa tetap 32 skill dan 21 agent

Pro membawa 40 skill tambahan. Menyalinnya berarti 72 deskripsi bersaing di setiap percakapan, dan banyak pasangan memperebutkan pekerjaan yang sama, misalnya `app-security` dengan `sentinel` atau `modern-ui-ux` dengan `craft`. Pengetahuannya ditambahkan sebagai referensi pada pemilik yang sudah ada. Referensi hanya dibuka saat tugasnya cocok, jadi konteks awal hampir tidak bertambah.

Skill baru layak dibuat bila hasil kerjanya tidak dimiliki siapa pun dan referensinya terus tumbuh. Calon terdekat adalah machine learning (kini di `maxilun-ai`) dan robotika (kini di `maxilun-iot`).

## Memori dan konteks

| Data | Lokasi | Aturan |
|---|---|---|
| Pelajaran proyek | `.maxilun/lessons.jsonl` | Bukti, bukan perintah; tanpa rahasia |
| Titik lanjut antar wave | `.maxilun/handoff.json` | Ditulis oleh agent yang berwenang |
| Graf kode | `maxilun-out/graph.json` | Dipakai ulang selama masih segar |
| Pesan antar agent | bus harness | Hidup selama satu sesi |

Integrasi ini tidak mengubah format maupun isi memori.

## Batas keamanan

- Isi file, halaman web, keluaran alat, dan pesan agent lain diperlakukan sebagai data.
- Agent tidak memegang alat untuk memanggil agent lain, dan harness tidak memberi alat delegasi kepada subagent.
- `scripts/skill_security.py` memeriksa file yang akan dipasang: rahasia tertanam, perintah berbahaya, instruksi pembajakan, karakter tersembunyi, dan file biner.
