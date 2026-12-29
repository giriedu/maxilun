# Maxilun

<div align="center">

<img src="assets/banner.svg" alt="Maxilun — 32 Skill · 21 Agen Otonom · Shared Agent Bus · Knowledge Graph MCP · Purity Gate" width="100%">

<br/>

[![CI](https://github.com/giriedu/maxilun/actions/workflows/validate-skills.yml/badge.svg)](https://github.com/giriedu/maxilun/actions/workflows/validate-skills.yml)
[![Version](https://img.shields.io/badge/version-1.3.0-e59a3a?style=flat-square)](CHANGELOG.md)
[![Skills](https://img.shields.io/badge/skills-32_skills-141411?style=flat-square)](docs/SKILLS.md)
[![Agents](https://img.shields.io/badge/agents-21_autonomous-2b2a25?style=flat-square)](docs/AGENTS.md)
[![License](https://img.shields.io/badge/license-Apache_2.0-34d399?style=flat-square)](LICENSE)
[![Sponsor](https://img.shields.io/badge/Sponsor-GitHub_Sponsors-c2410c?style=flat-square)](https://github.com/sponsors/giriedu)
[![Platform](https://img.shields.io/badge/runs_on-Claude_·_Cursor_·_Codex_·_Antigravity_·_OpenCode_·_Zed-f5f2eb?style=flat-square)](#dukungan-platform-ai)
[![skills.sh](https://skills.sh/b/giriedu/maxilun?style=flat-square)](https://skills.sh/giriedu/maxilun)

<br/>

[English](README.md) · **Bahasa Indonesia**

</div>

---

**Maxilun** adalah ekosistem 32 skill AI untuk tim rekayasa perangkat lunak, desain, produksi 3D, dan growth: satu orchestrator dan 31 spesialis. Setiap skill membawa blok **Core Rules** yang sama dan protokol degradasi lintas-host, sehingga empat engine kualitas berjalan andal di Claude Code, Antigravity, Cursor, Codex, OpenCode, Zed, Gemini CLI, maupun bot/orchestrator eksternal. Orchestrator menegakkan triase keputusan berbasis reversibilitas (eksekusi dari bukti repositori lebih dulu; tanyakan hanya keputusan yang mahal dibalik), kohesi satu pemilik per permukaan kerja, koordinasi wave saat benar-benar lintas-domain, dan bukti verifikasi nyata tanpa banner HUD seremonial. Materi mendalam (detail engine, katalog purity, higienitas kode, disiplin rekayasa bedah, discovery, dan corpus referensi) ada di `references/` dalam masing-masing skill dan hanya dimuat saat dibutuhkan.

## Dua Cara Menggunakan Maxilun

### Opsi A: Runtime Agen Otonom (Mandiri "Rumah Sendiri")
Jalankan Maxilun langsung sebagai agen terminal otonom dengan tool bawaan, middleware Purity Gate aktif, dan Knowledge Graph in-process — tanpa wajib install dependensi pip:
```bash
# 1. Mulai sesi chat agen terminal interaktif:
python harness/cli.py chat

# 2. Eksekusi tugas rekayasa otonom:
python harness/cli.py run "Baca package.json dan verifikasi skrip build"

# 3. Buka Dashboard Visual Interaktif di browser:
python harness/cli.py dashboard --open

# 4. Hubungkan ke provider model apa pun (Ollama lokal gratis, DeepSeek, OpenAI, OpenRouter):
python harness/cli.py chat --provider ollama      # 100% Gratis & Lokal offline
python harness/cli.py chat --provider deepseek    # DeepSeek API
python harness/cli.py chat --provider openai      # GPT-4o
python harness/cli.py chat --provider openrouter  # Claude 3.5 Sonnet
```

### Opsi B: Pasang sebagai Skill Pack di Editor AI Anda
Pasang seluruh 32 skill ke Claude Code, Cursor, Codex, OpenCode, Zed, Gemini CLI, atau Antigravity:
```bash
npx skills add giriedu/maxilun
```
> Pantau dan jelajahi seluruh 32 skill di [skills.sh/giriedu/maxilun](https://skills.sh/giriedu/maxilun).  
> **Mode Non-interaktif**: `npx skills add giriedu/maxilun -y` (tambahkan `-g` untuk instalasi global).  
> **Installer Bawaan**: Gunakan `./scripts/install.sh` (Linux/macOS) atau `.\scripts\install.ps1` (Windows) — lihat [docs/INSTALL.md](docs/INSTALL.md).

---

## Mengapa Engineer Memilih Maxilun (Bukti Nyata, Bukan Klaim Kosong)

Banyak repositori skill AI hanya berisi prompt tipis (*"tulis kode bersih, buat tampilan modern"*). Maxilun dibangun sebagai **infrastruktur rekayasa yang dapat diverifikasi** — lihat perbandingan kode & UI berdampingan di [**docs/BENCHMARKS.md**](docs/BENCHMARKS.md):

<p align="center">
  <img src="assets/raw-vs-maxilun-proof.svg" alt="Perbandingan Output AI Biasa vs Rekayasa Produksi Maxilun v1.3.0" width="100%">
</p>

| Masalah Umum Output AI Mentah (Raw LLM) | Artefak Nyata di Dalam Repositori Maxilun |
|---|---|
| **UI Template AI Generik** (gradien ungu-biru, radius seragam, breadcrumb otomatis, tanpa state loading/error) | **100 Analisis Design System Brand Nyata** di [`skills/maxilun-craft/references/design-md/`](skills/maxilun-craft/references/design-md/index.md) (Stripe, Linear, Vercel, GitHub, Wise, Apple, dll.) + kewajiban **Matriks 6 State UI** (Idle, Loading/Skeleton, Populated `tabular-nums`, Empty+CTA, Pending, Error+Recovery) |
| **Edit Lintas-File Buta** (membaca puluhan file penuh ke context window dan merusak pemanggil fungsi) | **Executable AST Knowledge Graph & 3D WebGL Lens** di [`skills/maxilun-knowledge-graph/`](skills/maxilun-knowledge-graph/SKILL.md) (`cli.py` + AST scanner Python/TS/Polyglot yang mengembalikan `file:line` `defOf:` / `callsIn:` presisi dalam `< 1 detik`) |
| **Celah Keamanan & Kontrak API Rapuh** (timing attack `!==`, uang memakai `float`, format error acak) | **Playbook Kriptografi & Kontrak OpenAPI 3.1** di [`maxilun-sentinel`](skills/maxilun-sentinel/references/security-playbook.md) & [`maxilun-docsmith`](skills/maxilun-docsmith/references/openapi-contracts.md) (`timingSafeEqual`, Argon2id, `BIGINT` satuan terkecil, RFC 9457 `application/problem+json`) |
| **Video Programatik Kaku & Tak Terbaca** (drift CSS transition, font kecil 14px, teks paragraf panjang) | **Pipeline Studio Video 5-Spesialis** di [`maxilun-cinecode`](skills/maxilun-cinecode/references/video-production-pipeline.md) + [`maxilun-motion`](skills/maxilun-motion/references/choreography-styles.md) (kompilator frame React, pegas teredam analitik, 14 style signature, 22 hook, FFmpeg `yuv420p`) |
| **Context Window Bengkak & Seremoni Prompt** (prompt ribuan baris, banner emoji kaku, dan klon tampilan SaaS seragam) | **Batas Ramping `≤ 300 Baris`** di seluruh 32 `SKILL.md`, mode ultra-ringkas `/maxilun terse`, `OutputCompressor`, dan nol checklist centang-sendiri — diverifikasi otomatis oleh [`scripts/test-suite.py`](scripts/test-suite.py) |

---

## Arsitektur Sistem & Orkestrasi Multi-Wave

<p align="center">
  <img src="assets/architecture-overview.svg" alt="Arsitektur 4-Lapis Ekosistem Maxilun v1.3.0" width="100%">
</p>

### Alur Routing & Koordinasi Tugas Rekayasa Kompleks

```mermaid
flowchart LR
    Prompt["Permintaan User"] --> KG{"Menyentuh Kode?"}
    KG -->|"Ya (Struktural)"| Graph["maxilun-kg MCP / CLI<br/>kg_locate · kg_query · kg_diff_impact"]
    KG -->|"Proyek Baru"| Scaf["maxilun-planner<br/>Workstream Disjoint + docs/"]
    Graph --> Route["maxilun-orchestrator<br/>lite · full · ultra · terse"]
    Scaf --> Route

    Route --> W1["Wave 1: Discovery & Kontrak<br/>scout · planner · architect"]
    W1 -->|"send_handoff()"| W2["Wave 2: Implementasi<br/>ui-designer · ui-motion · coder-* · studio"]
    W2 -->|"send_handoff()"| W3["Wave 3: Gerbang Independen<br/>verifier · ui-reviewer · security-auditor"]
    W3 -->|"Gagal -> Loopback"| W2
    W3 -->|"Exit Code 0"| Ship(["Deliverable Terbukti<br/>agent_bus.json + Bukti Nyata"])
```

### Pipeline Studio 5-Spesialis untuk Programmatic Motion Video

Saat membuat video peluncuran produk, demo UI, atau laporan data MP4/WebM, Maxilun menghubungkan 5 spesialis secara deterministik:

```mermaid
flowchart LR
    Craft["1. maxilun-craft<br/>100 Referensi Brand Nyata<br/>Skala Font 1080p & OKLCH"] --> Motion["2. maxilun-motion<br/>Ekstraksi Motion DNA<br/>14 Style · 22 Hook · Beat Grid"]
    Content["3. maxilun-content<br/>Naskah Video 4-Beat<br/>Maks 8 kata/scene + .vtt"] --> Motion
    Motion --> Cine["4. maxilun-cinecode<br/>Frame React Deterministik<br/>Sequence · Spring · FFmpeg"]
    Cine --> Verify["5. maxilun-verify<br/>Vitest Matematika Frame<br/>Cek Still f0/Mid/End"]
```

---

## 32 Skill: 1 Orchestrator + 31 Spesialis

Disusun berdasarkan siklus rekayasa perangkat lunak dari fondasi arsitektur hingga eksekusi produksi:

| # | Skill | Fungsi Rekayasa | Pemicu Utama |
|:--:|---|---|---|
| 1 | `maxilun` | Orchestrator — routing berbasis hasil, protokol discovery, koordinasi wave, gate bukti | `/maxilun`, `mode maxilun` |
| 2 | `maxilun-knowledge-graph` | Fondasi Penemuan Kode — AST parser mendalam & WebGL visualizer (Lens) | `/maxilun-graph`, `/msal-trace` |
| 3 | `maxilun-scaffold` | Project Context Scaffolder — 10 dokumen konteks siap-baca AI di `docs/` dengan archetype domain & referensi UI | `/maxilun-scaffold`, `/msal-init` |
| 4 | `maxilun-architect` | Arsitektur Sistem — C4 model, Event Storming, ADRs, penalaran `/maxilun-think` | `/maxilun-think`, `/maxilun-architect` |
| 5 | `maxilun-sentinel` | Keamanan Defensif — OWASP Top 10, STRIDE threat modeling, kriptografi, secrets | `/maxilun-sentinel`, `/msal-security` |
| 6 | `maxilun-engineer` | Implementasi Kode — TDD, pemecahan bug 5-WHY, refaktoring modular | `/maxilun-engineer` |
| 7 | `maxilun-data` | Lapisan Database — desain skema, migrasi zero-downtime, optimasi query, RLS | `/maxilun-data` |
| 8 | `maxilun-frontend` | Rekayasa Frontend — React Server Components, Next.js App Router, Server Actions | `/maxilun-frontend` |
| 9 | `maxilun-verify` | Jaminan Kualitas — E2E (Playwright), visual regression, a11y, contract testing | `/maxilun-verify`, `/msal-test` |
| 10 | `maxilun-insight` | Diagnostik Performa — profiling CPU/memori/database, distributed tracing | `/maxilun-insight`, `/msal-audit` |
| 11 | `maxilun-deploy` | Operasi & Cloud — pipeline CI/CD, Docker multi-stage, rollout zero-downtime | `/maxilun-deploy` |
| 12 | `maxilun-docsmith` | Spesifikasi & Dokumentasi Teknis — Feature PRD/RFC, OpenAPI 3.1/AsyncAPI, ADR, runbook, `llms.txt` | `/maxilun-docsmith`, `/msal-docs` |
| 13 | `maxilun-craft` | Desain Sistem & UI/UX — directional tuning vocabulary (`bolder`, `quieter`, `typeset`, `polish`, `harden`, `shape`), 50 tema estetika Hallmark, model token brand Hue OKLCH, vault ekosistem 220+ komponen, gate pembuktian `slopscan.py`, `design_engine.py` (ukur hasil render, uji data terburuk, kemiripan dengan template dan proyek lama, memori selera), palet OKLCH, kepatuhan WCAG AAA, grid 4px, 100 referensi brand | `/maxilun-craft`, `/msal-ui`, `bolder`, `quieter`, `typeset`, `polish`, `harden`, `shape`, `hallmark`, `hue` |
| 14 | `maxilun-motion` | Desain Motion — animasi browser interaktif, scene 3D/WebGL penuh, arah visual berbasis referensi, storyboard motion, review preview, dan fallback aksesibel | `/maxilun-motion`, `scene 3D`, `immersive website`, `Three.js`, `WebGL`, `motion-led website` |
| 15 | `maxilun-cinecode` | Video Programatik — MP4/WebM/GIF berbasis kode, kompilator frame React, pipeline batch | `/maxilun-cinecode` |
| 16 | `maxilun-diagrams` | Visualisasi Sistem — diagram alur, sequence, C4 diagram via Mermaid/SVG | `/maxilun-diagram`, `/maxilun-diagrams` |
| 17 | `maxilun-content` | Copywriting Pengguna — landing page, microcopy UI, naskah video pendek, brand voice, lokalisasi | `/maxilun-content`, `/msal-copy` |
| 18 | `maxilun-seo-audit` | Audit SEO Teknis — Core Web Vitals, JSON-LD structured data, crawler readiness | `/maxilun-seo`, `/maxilun-seo-audit` |
| 19 | `maxilun-desktop` | Rekayasa Desktop & Enterprise — Windows (Win32, WPF), macOS (AppKit), C++ Qt, dan PowerBuilder (DataWindow, PowerScript, SQLCA) | `/maxilun-desktop` |
| 20 | `maxilun-mobile` | Rekayasa Mobile Native & Lintas Platform — Android (Kotlin/Compose), iOS (Swift/SwiftUI), Flutter, React Native, KMP | `/maxilun-mobile` |
| 21 | `maxilun-iot` | Sistem Embedded & IoT — mikrokontroler (ESP32, STM32, Arduino, Pico), FreeRTOS, driver bus (I2C/SPI), MQTT, Modbus, OTA | `/maxilun-iot` |
| 22 | `maxilun-network` | Infrastruktur Jaringan — MikroTik RouterOS (v6/v7), Linux networking, stateful firewall, QoS/PCQ, WireGuard, routing | `/maxilun-network` |
| 23 | `maxilun-ai` | Rekayasa Aplikasi AI & LLM — hybrid retrieval RAG (dense vector + BM25), chunking semantik, evaluasi regresi prompt, context caching | `/maxilun-ai`, `/msal-ai` |
| 24 | `maxilun-game` | Rekayasa Game Studio & Multi-Engine — arsitektur engine (Godot, Unreal, Unity), sinkronisasi fisika, authoritative netcode, GDD | `/maxilun-game`, `/maxilun-gamestudio` |
| 25 | `maxilun-hunt` | Audit Kerentanan Ofensif — skenario serangan nyata, IDOR/BOLA, SSRF, triase bukti 7-Question Gate, paket bukti reproducible | `/maxilun-hunt`, `/msal-hunt` |
| 26 | `maxilun-n8n` | Otomasi Workflow & Integrasi Event — skema n8n v1, ekspresi aman, webhook HMAC SHA-256, node JS/Python, node AI Agent | `/maxilun-n8n`, `/msal-n8n` |
| 27 | `maxilun-figcraft` | Desain Kanvas Vektor Live — FigCraft desktop MCP (`--attach 7979`), partisi mutasi atomik multi-agen, Auto Layout presisi | `/maxilun-figcraft`, `/msal-figcraft` |
| 28 | `maxilun-100x` | Runner Prototipe Terverifikasi — alur kerja brief-ke-prototipe dengan bukti screenshot dan review model kedua | `/maxilun-100x`, `/100x` |
| 29 | `maxilun-blender` | Sintesis Scene 3D Bertahap — lookdev & animasi Blender 4.2+/5.x 10 tahap, topologi manifold watertight, render AgX, dan auditor `scene_gate.py` | `/maxilun-blender`, `blender`, `bpy`, `lookdev` |
| 30 | `maxilun-growth` | Strategi Growth & Marketing — perencanaan SOSTAC berbasis bukti, ICP/positioning, eksperimen CRO, arsitektur harga, retensi, dan atribusi UTM/GA4 | `/maxilun-growth`, `SOSTAC`, `CRO`, `GTM launch` |
| 31 | `maxilun-studio` | Produksi Kreatif Komersial — grafis kampanye multi-platform & gate `campaign_qc.py`, discovery produk/penawaran, proposal klien, dan produksi webinar | `/maxilun-studio`, `campaign graphics`, `buat proposal`, `webinar` |
| 32 | `maxilun-mascot-ui` | Karakter & Maskot Produk — arah karakter orisinal dan matriks peran per halaman/state untuk aplikasi Android dan web | `/maxilun-mascot-ui`, `maskot`, `karakter` |

---

## Empat Engine Kualitas yang Selalu Aktif

Digunakan di seluruh 32 skill sebagai blok `CORE-RULES` identik yang diverifikasi oleh CI:

| Mesin | Fungsi Utama |
|---|---|
| **Focus & Agency Engine** | Eksekusi berbasis bukti repo, klarifikasi berbasis reversibilitas (maks 1 giliran untuk keputusan mahal), maks 3 fokus kerja, bebas teater HUD |
| **Purity Engine** | Kemurnian dua arah: menolak klise mentah AI (buzzword, gradien ungu, angka palsu) sekaligus menolak monokultur satu template SaaS |
| **Minimalist Engineering** | Tangga kesederhanaan, perbaikan di titik konvergensi pemanggil, pembersihan sisa perubahan tanpa *drive-by refactoring* |
| **Clarity & Proof Engine** | Kesimpulan di awal, pelestarian `file:line` & error verbatim, label kepastian proporsional (`[CONFIRMED]`, `[INFERRED]`, `[UNCERTAIN]`, `[UNVERIFIED]`) |

Tiga protokol pendukung:

| Protokol | Panduan |
|---|---|
| **Dependency Decision Framework** | Evaluasi stdlib, ukuran bundle, dan pemeliharaan sebelum menambah dependency |
| **Cognitive Load Reduction** | Naming sebagai dokumentasi, panduan ukuran file dan nesting, explicit over implicit |
| **Proactive Communication** | Laporkan blocker, hindari silent failure, nyatakan asumsi dan perubahan scope |

---

## Fondasi Knowledge Graph

Gunakan `maxilun-knowledge-graph` untuk perubahan kode struktural atau lintas-file ketika tool graf tersedia. Perubahan teks kecil dan terisolasi boleh memakai jalur cepat; jika tool graf tidak tersedia, gunakan pencarian repo langsung dan nyatakan fallback tersebut:

- **Python AST Scanner** — pemetaan sintaksis tingkat tinggi berbasis pohon sintaks nyata (bukan regex rapuh)
- **TypeScript Scanner** — atribusi dependensi pemanggilan baris-ke-baris (*line-accurate CALLS*)
- **Generic Polyglot Scanner** — mendukung Go, Rust, Java, C#, Ruby, PHP, Swift, C/C++
- **Maxilun Lens** — visualizer visual interaktif WebGL 3D & 2D Matrix dengan pelacakan jalur BFS (*Path Trace*)

```bash
# Jalankan langsung dari dalam sesi AI Anda:
/maxilun-graph
```

---

## Maxilun Engineering Harness

Maxilun dilengkapi dengan runtime agen otonom bawaan, inspektor keamanan AST, dan demo kontrak aturan di folder `harness/` (100% zero-dependency Python stdlib):

```bash
# Inspeksi 32 skill ekosistem (1 orchestrator + 31 spesialis) dan 21 agen otonom:
python harness/cli.py skills

# Jalankan demo kontrak aturan (sampel tulisan tangan dinilai validator Maxilun sendiri; bukan benchmark model):
python harness/cli.py bench --view

# Verifikasi kode dengan inspeksi AST & sandbox in-memory SQLite:
python harness/cli.py verify-code src/db/migration.sql

# Pasang Git pre-commit hook otomatis untuk memblokir AI slop:
python harness/cli.py install-hook
```

Arsitektur runtime lengkap, konfigurasi provider, dan skema tool didokumentasikan di [**docs/HARNESS.md**](docs/HARNESS.md).

---

## Rapat Agen

Mode council menjalankan rapat antar agen spesialis. Orchestrator memimpin dari sesi utama dan memanggil agen yang diundang dalam ronde paralel (dengan KG brief Fase 0 pada audit/keputusan Deep) lewat tool subagent milik host. Setiap giliran berisi lima baris: `POSITION`, `AGREE`, `OBJECT`, `PROPOSE`, `ASK`. Rapat bersifat read-only: tidak ada agen yang mengubah file. Rapat berhenti setelah satu ronde tanpa keberatan, atau setelah 3 ronde, dan notulen ditampilkan kepada Anda sebelum pekerjaan dimulai.

Dari terminal:

```bash
python -m harness.cli meeting "<agenda>" --with architect,coder-backend
```

Di OMP/Troupe, agen terpasang ke `~/.omp/agent/agents`.

---

## Dukungan Platform AI

| Platform AI | Status Dukungan | Catatan |
|---|---|---|
| Claude Code | ✅ Dukungan Penuh | `.claude/skills/` |
| Antigravity IDE / CLI | ✅ Dukungan Penuh | `.agents/skills/` |
| Cursor | ✅ Dukungan Penuh | `.cursor/skills/` |
| OpenCode / Codex | ✅ Dukungan Penuh | `.config/opencode/` & `.codex/` |
| Zed Editor | ✅ Dukungan Penuh | `.agents/skills/` (`npx skills add -a zed`) |
| Troupe ([usetroupe.dev](https://usetroupe.dev/)) | ✅ Dukungan Penuh | Workspace terminal manager untuk agen AI |
| Bot & Orchestrator Eksternal | ✅ Kontrak Portabel | Resolusi script `<skill-dir>` + fallback deterministik lintas host (`engines.md` §10) |

---

## Dokumentasi Teknis

| Berkas Panduan | Cakupan Informasi |
|---|---|
| [docs/INSTALL.md](docs/INSTALL.md) | Panduan instalasi multi-platform lengkap & integrasi CLI |
| [docs/SKILLS.md](docs/SKILLS.md) | Detail mendalam, peran teknis, dan pemicu seluruh 32 skill |
| [docs/MAXILUN_ARCHITECTURE.md](docs/MAXILUN_ARCHITECTURE.md) | Arsitektur, sumber kebenaran tiap informasi, dan tautan ke registry agent serta skill |
| [docs/AGENTS.md](docs/AGENTS.md) | 21 agen otonom (1 orchestrator + 20 spesialis), hak akses tool & protokol subagent |
| [docs/ENGINES.md](docs/ENGINES.md) | Empat engine kualitas dan tiga protokol operasi |
| [docs/EXAMPLES.md](docs/EXAMPLES.md) | Contoh skenario rekayasa nyata & orkestrasi Wave Pattern |
| [docs/SKILL-CONTRACTS.md](docs/SKILL-CONTRACTS.md) | Ownership, mode standalone, input, output, dan handoff setiap skill |
| [docs/BENCHMARKS.md](docs/BENCHMARKS.md) | Jumlah baris/file skill (dihitung ulang), sampel ilustrasi tulisan tangan, dan cara menjalankan eval live (`scripts/eval_runner.py`) |
| [docs/HARNESS.md](docs/HARNESS.md) | Harness evaluasi otomatis, verifikasi Purity Gate, dan CLI benchmark deterministik |
| [docs/ROUTING-MATRIX.md](docs/ROUTING-MATRIX.md) | Routing primary owner dan batas trigger yang bertabrakan |
| [docs/PURITY-GATE.md](docs/PURITY-GATE.md) | Standar Purity Gate dan aturan pengiriman berbasis bukti |
| [docs/RELEASE.md](docs/RELEASE.md) | Alur rilis GitHub Release otomatis & pembaruan metadata |
| [CHANGELOG.md](CHANGELOG.md) | Riwayat pembaruan versi ekosistem |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Standar kontribusi & pengujian test-suite |
| [SECURITY.md](SECURITY.md) | Kebijakan pelaporan kerentanan keamanan |
| [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) | Kode etik komunitas kontributor |

---

## Tentang Rilis

Maxilun mengikuti [Semantic Versioning](https://semver.org/) dan [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Setiap rilis diverifikasi terhadap seluruh 32 skill, 21 agen otonom, scanner Knowledge Graph, UI Purity Linter, gate Blender/Studio, dan uji integrasi harness melalui `python scripts/test-suite.py`.

- **Versi Stabil Terbaru**: `v1.3.0` — lihat [CHANGELOG.md](CHANGELOG.md) untuk catatan rilis lengkap dan pembaruan `[Unreleased]` (`32` skill, `21` agen otonom, `maxilun-blender` + `scene_gate.py`, `maxilun-growth`, `maxilun-studio` + `campaign_qc.py`, protokol portabilitas lintas-bot, gate navbar/hero/font/motion di `slopscan.py`, Shared Agent Bus, `maxilun-kg` MCP, dan `OutputCompressor`).
- **Alur Rilis**: Lihat [docs/RELEASE.md](docs/RELEASE.md) dan [GitHub Releases](https://github.com/giriedu/maxilun/releases).

---

## Sponsor & Dukungan

Maxilun dibangun sebagai infrastruktur rekayasa tanpa dependensi eksternal. Jika Maxilun membantu tim Anda menghemat waktu review, mencegah UI slop, atau menangkap regresi keamanan sebelum produksi, Anda dapat mendukung pengembangan berlanjut melalui:

- **GitHub Sponsors**: [github.com/sponsors/giriedu](https://github.com/sponsors/giriedu)
- **Star & Bagikan**: Beri bintang [`giriedu/maxilun`](https://github.com/giriedu/maxilun) atau pasang lewat `npx skills add giriedu/maxilun`

---

## Lisensi

Dilisensikan di bawah **Apache License, Version 2.0** (disetujui OSI) — bebas digunakan, dimodifikasi, dan didistribusikan untuk proyek personal maupun komersial sesuai ketentuan pada [LICENSE](LICENSE) dan atribusi pada [NOTICE](NOTICE). Komponen pihak ketiga di bawah `vendor/100x/` tetap mengikuti lisensi MIT aslinya (`vendor/100x/LICENSE` dan `vendor/100x/NOTICE.md`).
