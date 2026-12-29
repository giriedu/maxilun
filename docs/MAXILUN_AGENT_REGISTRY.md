# Maxilun Agent Registry

<!-- Dibuat oleh scripts/build_registry.py dari frontmatter. Jangan disunting tangan. -->

21 agent. Nama skill ditulis tanpa awalan `maxilun-`. *Utama* dimuat sejak awal; *sesuai kebutuhan* dibuka hanya saat tugas masuk ke domainnya.

Aturan yang berlaku untuk semua agent: [kontrak agent](../skills/maxilun/references/agent-contract.md). Pemilihan agent: [routing](../skills/maxilun/references/routing.md).

| Agent | Tanggung jawab | Izin | Skill utama | Sesuai kebutuhan | Bukti diserahkan ke |
|---|---|---|---|---|---|
| `maxilun-architect` | System architecture, data contracts, and defensive security specialist. | baca, tulis | `architect` | `data`, `sentinel`, `docsmith`, `scaffold`, `ai` | `maxilun-planner` |
| `maxilun-automator` | Specialized workflow automation and external systems integration agent. | baca, tulis, jalankan perintah | `n8n` | `engineer`, `deploy`, `sentinel` | `maxilun-verifier` |
| `maxilun-coder-ai` | Specialized AI engineering agent for hybrid RAG, prompt regression evals, LLM-as-a-judge rubrics, context caching, JSON tool schemas, product agent runtimes and memory, model gateways, local inference, and machine-learning training, evaluation, and operation. | baca, tulis, jalankan perintah | `ai` | `engineer`, `sentinel` | `maxilun-verifier` |
| `maxilun-coder-backend` | Specialized backend and API engineering agent focused on OpenAPI 3.1 contracts, relational database migrations, ACID transactions, constant-time security invariants, idempotent webhooks, and scalable business logic. | baca, tulis, jalankan perintah | `engineer` | `data`, `ai`, `sentinel` | `maxilun-verifier` |
| `maxilun-coder-frontend` | Specialized frontend coding agent focused on Next.js 15 App Router, React 19 Server Components (RSC), Client Islands, Server Actions, Flight serialization boundaries, and hydration performance without UI slop. | baca, tulis, jalankan perintah | `frontend` | `craft`, `engineer` | `maxilun-ui-reviewer` |
| `maxilun-coder-mobile` | Specialized mobile engineering agent focused on native Android (Kotlin, Jetpack Compose), native iOS (Swift, SwiftUI), and cross-platform mobile frameworks (Flutter, React Native) with offline-first architectures and exact touch ergonomics. | baca, tulis, jalankan perintah | `mobile` | `engineer` | `maxilun-verifier` |
| `maxilun-coder-systems` | Specialized low-level systems, native desktop, enterprise legacy, embedded IoT, and network infrastructure coding agent covering Win32/WPF, VB.NET, PowerBuilder and their staged replacement, ESP32 FreeRTOS, industrial gateways, robotics, and MikroTik RouterOS scripts. | baca, tulis, jalankan perintah | - | `desktop`, `iot`, `network` | `maxilun-verifier` |
| `maxilun-data-engineer` | Specialized database architecture and data engineering agent focused on physical schema design, expand-contract zero-downtime migrations, Row-Level Security (RLS) tenant isolation, empirical EXPLAIN query optimization, ETL and sync pipelines, KPI definitions, and multi-engine data stores (PostgreSQL, MySQL, SQLite WAL, ClickHouse, Redis). | baca, tulis, jalankan perintah | `data` | `engineer`, `sentinel` | `maxilun-coder-backend` |
| `maxilun-devops` | Specialized infrastructure, containerization, and operations agent focused on hardened multi-stage Docker builds, reproducible compose configurations, CI/CD pipelines, reverse proxy & TLS ingress hardening, and automated database backup and disaster recovery. | baca, tulis, jalankan perintah | `deploy` | `network`, `sentinel` | `maxilun-verifier` |
| `maxilun-docsmith` | Specialized technical documentation, API specifications, and context architecture agent. | baca, tulis, jalankan perintah | `docsmith` | `scaffold`, `architect` | `maxilun-architect` |
| `maxilun-figcraft` | Specialized live desktop vector canvas and UI design agent for FigCraft. | baca, tulis, jalankan perintah | `figcraft`, `craft` | - | `maxilun-coder-frontend` |
| `maxilun-maker` | Surgical code implementation specialist across all computing surfaces: backend APIs, React/Next.js 15 App Router, native desktop (Win32/Qt/PowerBuilder), native & cross-platform mobile (Compose/SwiftUI/Flutter), IoT firmware, MikroTik networking, and game studio multi-engine systems. | baca, tulis, jalankan perintah | - | `engineer`, `frontend`, `desktop`, `mobile`, `iot`, `network`, `game`, `100x` | `maxilun-verifier` |
| `maxilun-orchestrator` | Read-only work planner for the Maxilun ecosystem. | baca, jalankan perintah | `maxilun` | - | `maxilun-planner` |
| `maxilun-planner` | Conflict-free parallel workstream planner and project context architect. | baca, tulis | `scaffold` | `docsmith` | `maxilun-architect` |
| `maxilun-scout` | Strictly read-only codebase explorer and code intelligence specialist. | baca | `knowledge-graph` | `insight`, `seo-audit` | `maxilun-orchestrator` |
| `maxilun-security-auditor` | Coverage-led adversarial security auditor and independent finding validator. | baca, jalankan perintah | `hunt` | `sentinel` | `maxilun-architect` |
| `maxilun-studio` | Domain-authentic visual design, motion choreography, programmatic video, architecture diagrams, and product copywriting specialist. | baca, tulis, jalankan perintah | - | `craft`, `motion`, `cinecode`, `diagrams`, `content`, `studio`, `growth` | `maxilun-verifier` |
| `maxilun-ui-designer` | Specialized UI/UX architecture and design system agent grounded in 100 real brand systems. | baca, tulis, jalankan perintah | `craft` | `mascot-ui` | `maxilun-coder-frontend` |
| `maxilun-ui-motion` | Specialized interactive motion and scroll choreography agent focused on 60 FPS GPU-accelerated browser animations, progressive blur scroll reveals, analytical spring physics, and authentic domain WebGL experiences. | baca, tulis, jalankan perintah | `motion` | `blender` | `maxilun-ui-reviewer` |
| `maxilun-ui-reviewer` | Strict read-only visual and interaction quality gatekeeper agent. | baca, jalankan perintah | `craft` | `verify` | `maxilun-coder-frontend` |
| `maxilun-verifier` | Quality gatekeeper, automated test runner, typechecker, build validator, and CI/CD release engineer. | baca, jalankan perintah | `verify` | `deploy`, `craft`, `cinecode` | `maxilun-orchestrator` |

Tidak ada agent yang memegang alat untuk memanggil agent lain. Pemanggil utama yang mendelegasikan, jadi delegasi tidak bisa berputar.
