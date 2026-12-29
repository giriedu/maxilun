# Laporan Integrasi: maxilun-pro-main ke Maxilun

Tanggal 29 Desember 2026. Hasil akhirnya tetap satu produk bernama Maxilun.

## Temuan utama

1. **Pro bukan versi yang lebih baru.** `maxilun-pro-main` adalah fork `Tech-Febri/maxilun-pro` versi 1.0.0 dari Maxilun awal. Maxilun utama sudah 1.3.0 dan memiliki 21 agent, harness, server MCP, serta gerbang UI yang tidak ada di Pro.
2. **Nilai Pro ada pada cakupan topiknya.** Dari 40 skill tambahannya, sebagian membahas domain yang belum dimiliki Maxilun: runtime agent, gateway model, machine learning, robotika, VB.NET, ETL, definisi KPI, dan mail server.
3. **Pro tidak punya file lisensi.** Karena itu teksnya tidak disalin. Seluruh referensi baru ditulis ulang, dan sumber idenya dicatat di `NOTICE`.

## Perbandingan

| Komponen | Maxilun | Pro | Keputusan |
|---|---|---|---|
| Instruksi inti | 32 skill memakai blok aturan yang sama, diuji CI | Versi 1.0.0 dari blok itu | Pertahankan Maxilun |
| Agent | 21 agent dengan izin alat | Tidak ada; `agents/openai.yaml` hanya label tampilan | Pertahankan; 6 agent spesialis dan orchestrator diperluas |
| Skill inti bersama | 18 | 18, semuanya turunan lama | Pertahankan Maxilun |
| Skill tambahan | - | 40 | Gabungkan ke 7 pemilik |
| Alat | Harness, MCP, 20 lebih skrip pemeriksa | Validator dan katalog | Pertahankan; gagasan validator ditulis ulang |
| Workflow | Wave, council, paket delegasi | Wave versi awal | Pertahankan Maxilun |
| Memori | `lessons.jsonl`, handoff, bus | Tidak ada | Tidak diubah |
| Integrasi | n8n, FigCraft, MCP graf | Panduan 9Router, Gemini, MCP | Panduan ditambahkan |
| Dependensi | Pustaka standar Python | Pustaka standar Python | Tidak ada tambahan |
| Installer | Banyak host, prune, uninstall | Berhenti bila ada konflik | Pertahankan Maxilun |

## Nasib 40 skill tambahan

| Skill Pro | Tujuan |
|---|---|
| `agent-brain-design`, `agent-capability-builder`, `ai-agent-harness`, `ai-orchestration`, `ai-tool-integration` | `maxilun-ai`: `agent-runtime-and-memory.md` dan `assets/agent-blueprint.json` |
| `ai-provider-adapters`, `ai-router-integration`, `gemini-integration`, `local-ai-runtime` | `maxilun-ai`: `model-gateways-and-local-inference.md` |
| `ml-engineering`, `deep-learning`, `mlops` | `maxilun-ai`: `machine-learning-lifecycle.md` |
| `local-model-training` | `maxilun-ai`: `local-model-training.md` |
| `ai-evaluation` | Sudah ada di `evals-prompt-engineering.md` |
| `rag-knowledge-systems` | Pola retrieval sudah ada; aturan akses dan penghapusan masuk `agent-runtime-and-memory.md` |
| `data-pipelines` | `maxilun-data`: `data-pipelines.md` |
| `enterprise-dashboards` | `maxilun-data`: `kpi-metric-contracts.md`; tampilannya tetap di `maxilun-craft` |
| `database-engineering` | Sudah ada; sinkronisasi dua database masuk `data-pipelines.md` |
| `go-services`, `api-connectors`, `integration-architecture` | `maxilun-engineer`: `go-services-and-api-connectors.md`; outbox dan kontrak sudah ada di `maxilun-architect` |
| `vbnet-desktop`, `legacy-modernization` | `maxilun-desktop`: `vbnet-and-legacy-modernization.md` |
| `powerbuilder-9`, `powerbuilder-115` | `maxilun-desktop`: bagian 0 di `powerbuilder-playbook.md` |
| `iot-gateway`, bagian aktuator `iot-firmware` | `maxilun-iot`: `gateway-and-actuation.md` |
| `robotics-engineering`, `robotics-perception` | `maxilun-iot`: `robotics-control-and-perception.md` |
| `vps-infrastructure`, `vps-mail-server` | `maxilun-deploy`: `vps-and-mail-server.md` |
| `product-roadmaps`, bagian SOP dan handover `technical-documentation` | `maxilun-docsmith`: `roadmap-sop-handover.md` |
| `app-security`, `app-deployment`, `modern-ui-ux`, `web-app-builder`, `software-testing`, `n8n-workflows`, `presentation-authoring` | Tidak dibawa: sudah dicakup lebih dalam oleh `sentinel`, `deploy`, `craft`, `frontend`, `verify`, `n8n`, dan `docsmith` |

## Yang tidak diambil

| Komponen Pro | Alasan |
|---|---|
| `maxilun-cinecode/scaffold/` | Pernah ada di Maxilun dan sudah dihapus (commit `f0908ea`); `html-frame-rendering.md` melarang renderer buatan sendiri |
| `design-md/` versi panjang | Maxilun sudah menggantinya dengan ringkasan orisinal |
| Skill `maxilun-pro` | Orchestrator kedua akan bersaing dengan `maxilun`. Menu skill-nya diadopsi |
| Installer dan `.codex-plugin` | Installer Maxilun sudah mendukung Codex dan host lain |

## Konflik yang diselesaikan

| Konflik | Penyelesaian |
|---|---|
| `powerbuilder-playbook.md` menyarankan `HTTPClient` untuk aplikasi lama, padahal PB 9 dan 11.5 tidak memilikinya | Tabel versi ditambahkan; versi lama diarahkan ke adapter |
| Frasa "budget token" agent dirutekan ke keamanan | Domain agent diperiksa lebih dulu; OAuth, JWT, dan login tetap ke `sentinel` |
| Jumlah skill tertulis 25 sampai 32 di berbagai file | Semua menjadi 32 dan dijaga tes |
| `docs/SKILLS.md` dan `docs/SKILL-CONTRACTS.md` belum memuat empat skill | Dilengkapi |
| `install.sh` dan `uninstall.sh` di laptop memakai akhir baris CRLF sehingga gagal di bash | Dikembalikan ke LF, sesuai `.gitattributes` |

## Masalah lama yang belum disentuh

1. `python harness/cli.py check .` gagal pada 8 file, sama seperti sebelum integrasi. Penyebabnya gerbang prosa baru (`prose_scan.py`) yang belum di-commit. CI menjalankan perintah ini, jadi push berikutnya akan merah sampai file itu dirapikan atau aturannya disesuaikan. Daftarnya ada di `MAXILUN_TEST_REPORT.md`.
2. `test_draft_save.cjs` dan `test_r3f.cjs` memerlukan `playwright-core`, yang tidak dipasang oleh repo.

## Pengembangan berikutnya

- Jalankan `scripts/eval_runner.py` dengan model sungguhan untuk 11 kasus eval baru.
- Tinjau setelah beberapa minggu apakah machine learning perlu menjadi skill sendiri.
- Sediakan contoh kerja kecil untuk migrasi PowerBuilder, karena referensinya baru berupa panduan.
