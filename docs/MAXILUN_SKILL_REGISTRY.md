# Maxilun Skill Registry

<!-- Dibuat oleh scripts/build_registry.py dari frontmatter. Jangan disunting tangan. -->

32 skill: 1 orchestrator dan 31 spesialis. Batas kepemilikan ada di [SKILL-CONTRACTS.md](SKILL-CONTRACTS.md).

## Foundations & Orchestration

| Skill | Fungsi | Referensi | Skrip | Dibawa agent |
|---|---|---|---|---|
| `maxilun` | Master orchestrator for the Maxilun ecosystem. | 14 | `council_hook.py` | `orchestrator` |
| `maxilun-knowledge-graph` | Maps symbols, imports, caller/callee edges, and blast radius of a repository as a directed graph, and answers "where is the code that does X" with ranked file:line ranges and verbatim excerpts in one call, so nobody explores by opening files one by one. | 2 | - | `scout` |
| `maxilun-scaffold` | Generates a set of AI-readable project context documents (PRD, TECHSTACK, DESIGN, SECURITY, STYLEGUIDE, TASK, ARCHITECTURE, SKILLS, GLOSSARY, ONBOARDING) in a single `docs/` folder, grounding PRD invariants in domain archetypes and seeding DESIGN.md from the 100 production UI/UX references in maxilun-craft, so every AI assistant (Claude, Antigravity, Codex, Cursor, Grok, or any other) shares context without re-reading the codebase. | 4 | `greenfield.py` | `architect`, `docsmith`, `planner` |

## Architecture & Security

| Skill | Fungsi | Referensi | Skrip | Dibawa agent |
|---|---|---|---|---|
| `maxilun-architect` | Decides system structure: module boundaries, API and event contracts, dependency and change-impact analysis, distributed-systems patterns, migration strategy, multi-tenancy, technology selection, threat modeling, and capacity planning, using the reversibility-gated convergence process (/maxilun-think, /msal-think). | 4 | - | `architect`, `docsmith` |
| `maxilun-sentinel` | Audits and hardens application security: OWASP Top 10 controls, authentication (cookies, OAuth2 PKCE, Passkeys, TOTP), authorization (RBAC/ABAC), cryptography (AEAD, KDF, constant-time checks), input validation at trust boundaries, secrets, and supply chain integrity. | 2 | - | `architect`, `automator`, `coder-ai`, `coder-backend`, `data-engineer`, `devops`, `security-auditor` |
| `maxilun-hunt` | Hunts and proves exploitable security flaws (IDOR/BOLA, auth bypass on sibling endpoints, SSRF, race conditions, business logic errors) on authorized targets, gates every finding through a 7-question triage and a deterministic proof engine, and produces reproducible evidence bundles (HTTP exchanges, curl repro, SHA-256 hash) with zero out-of-scope traffic. | 5 | - | `security-auditor` |

## Core Implementation & Data

| Skill | Fungsi | Referensi | Skrip | Dibawa agent |
|---|---|---|---|---|
| `maxilun-engineer` | Implements production code, fixes bugs at their root cause, builds focused features, performs measured refactors, and ports polyglot codebases or builds spec-first CLIs in Rust with differential verification. | 8 | `rust_port_gate.py` | `automator`, `coder-ai`, `coder-backend`, `coder-frontend`, `coder-mobile`, `data-engineer`, `maker` |
| `maxilun-data` | Designs schemas, zero-downtime migrations, ORM and query boundaries, indexes backed by EXPLAIN evidence, database selection, and multi-tenant RLS isolation across PostgreSQL, SQLite/libSQL, MySQL, Redis, and ClickHouse, plus ETL and sync pipelines and KPI metric definitions. | 6 | - | `architect`, `coder-backend`, `data-engineer` |
| `maxilun-frontend` | Architects Next.js 15 App Router and React 19 applications: Server Components, Server Actions, Flight serialization boundaries, explicit caching, state hierarchy, and Core Web Vitals. | 7 | - | `coder-frontend`, `maker` |
| `maxilun-ai` | Builds AI systems: RAG and hybrid retrieval, prompt evals, context caching, tool schemas, agent runtimes with memory and MCP tools, model gateways and local inference, and machine-learning training, evaluation, and MLOps. | 10 | - | `architect`, `coder-ai`, `coder-backend` |

## Quality & Operations

| Skill | Fungsi | Referensi | Skrip | Dibawa agent |
|---|---|---|---|---|
| `maxilun-verify` | Runs automated tests, linting, type checks, build validation, and accessibility and security regression gates, then reports a factual verdict backed by command output. | 3 | `a11y_audit.py` | `ui-reviewer`, `verifier` |
| `maxilun-100x` | Runs the vendored 100x workflow from inside Maxilun: one thread from a brief to a reviewed, screenshot-proven prototype, with block-level verification, a second-model review, and a report built from saved evidence. | 0 | - | `maker` |
| `maxilun-insight` | Traces symptoms to root causes, maps caller blast radius through knowledge-graph queries, profiles runtime and database bottlenecks, and delivers evidence-backed findings and ranked cut-lists. | 2 | - | `scout` |
| `maxilun-deploy` | Builds and operates CI/CD pipelines, container images, environment configuration, observability, zero-downtime releases, ingress/TLS hardening, and database backup and disaster recovery. | 3 | - | `automator`, `devops`, `verifier` |
| `maxilun-docsmith` | Writes evidence-backed technical documentation and specifications: Feature PRDs, RFCs, technical design documents, READMEs, OpenAPI 3.1/AsyncAPI/TypeSpec specs, ADRs, runbooks, changelogs, migration guides, llms.txt, and business reports from supplied KPIs and notes. | 8 | - | `architect`, `docsmith`, `planner` |
| `maxilun-n8n` | n8n workflow automation and integration specialist. | 2 | `n8n_client.py`, `n8n_validate.py` | `automator` |

## Design, Media & Growth

| Skill | Fungsi | Referensi | Skrip | Dibawa agent |
|---|---|---|---|---|
| `maxilun-craft` | UI/UX and brand identity specialist. | 44 | `check-password-toggle.cjs`, `color.py`, `component_lookup.py`, `design_engine.py`, `design_feel.py`, `design_probe.js`, `direction.py`, `directions.json`, `generate_assets.py`, `icon_lookup.py`, `probe-feedback.cjs`, `render.py`, `slopscan.py` | `coder-frontend`, `figcraft`, `studio`, `ui-designer`, `ui-reviewer`, `verifier` |
| `maxilun-mascot-ui` | Define an original mascot direction and page-by-page character roles for Android and web apps, and build a living character for the web: it sleeps, wakes, looks, reacts, and walks between screens. | 1 | - | `ui-designer` |
| `maxilun-motion` | Builds browser animation and interactive 3D/WebGL, scroll choreography, SVG/Lottie, kinetic type, and frame-accurate motion specs for `maxilun-cinecode`. | 23 | `motion_perf_audit.py`, `spring_linear.py` | `studio`, `ui-motion` |
| `maxilun-blender` | Deterministic 3D scene synthesis, watertight manifold modeling, Blender 4.2+/5.x headless and MCP production rendering, and temporally stable animation. | 3 | `check_web_glb.py`, `scene_gate.py` | `ui-motion` |
| `maxilun-cinecode` | Composes video with the official Remotion React framework: motion graphics, footage-led edits, scene timing, Studio preview, media layers, captions, and export, with maxilun-craft for visual direction, maxilun-motion for choreography, and maxilun-content for script. | 12 | `cinecode_check.py` | `studio`, `verifier` |
| `maxilun-diagrams` | Produces architecture, workflow, sequence, data-flow, lifecycle/state, ERD, tree, class, timeline, and waterfall diagrams as Mermaid, hand-built SVG, or standalone interactive HTML via the vendored Archify engine (vendor/archify/), plus one-page explainers, guided story walkthroughs/videos, PR architecture diffs, and multi-language repository code analysis. | 3 | - | `studio` |
| `maxilun-content` | Writes product copy and technical content: landing page copy, UX microcopy (CTAs, empty states, error notices), brand voice, product messaging, and video narration scripts with TTS/SSML direction, free of AI clichés. | 4 | `prose_scan.py` | `studio` |
| `maxilun-seo-audit` | Audits technical SEO: crawlability, indexation, metadata, canonical tags, JSON-LD structured data, internal linking, Core Web Vitals, and AI agent discovery readiness (llms.txt). | 3 | `metadata_audit.py` | `scout` |
| `maxilun-growth` | Evidence-based growth, marketing strategy, conversion rate optimization (CRO), pricing architecture, retention loops, go-to-market launches, and attribution measurement. | 3 | - | `studio` |
| `maxilun-studio` | Commercial creative production, multi-platform campaign graphics, product and offer discovery, client proposal engineering, and webinar production. | 4 | `campaign_qc.py` | `studio` |
| `maxilun-figcraft` | Live vector canvas engineering and multi-agent UI orchestration in FigCraft desktop via MCP. | 2 | `canvas_gate.py` | `figcraft` |

## Systems, Devices & Network

| Skill | Fungsi | Referensi | Skrip | Dibawa agent |
|---|---|---|---|---|
| `maxilun-desktop` | Builds, fixes, and modernizes native desktop applications: Windows (Win32, WPF, WinUI, WinForms/VB.NET, C++), macOS (Swift, AppKit), cross-platform GUI (Qt, Tauri), and PowerBuilder enterprise systems (DataWindow, PowerScript, SQLCA, PFC). | 6 | - | `coder-systems`, `maker` |
| `maxilun-mobile` | Builds and fixes mobile applications on native Android (Kotlin, Jetpack Compose), native iOS (Swift, SwiftUI), and cross-platform frameworks (Flutter, React Native, Kotlin Multiplatform). | 4 | - | `coder-mobile`, `maker` |
| `maxilun-iot` | Writes and fixes embedded firmware for microcontrollers (ESP32, STM32, Arduino, Raspberry Pi Pico): FreeRTOS, embedded C/C++, hardware buses (I2C, SPI, UART, GPIO), IoT protocols (MQTT, BLE, Modbus, OTA), industrial gateways (OPC UA, PLC), actuator control, and robotics (ROS 2, navigation, perception). | 6 | - | `coder-systems`, `maker` |
| `maxilun-network` | Configures and troubleshoots network infrastructure: MikroTik RouterOS (v6 & v7, WinBox, scripting), Linux networking (iproute2, nftables), firewalls, routing protocols, VLANs, bandwidth management (QoS/PCQ), and VPN tunnels (WireGuard, IPsec). | 4 | - | `coder-systems`, `devops`, `maker` |
| `maxilun-game` | Engineers game systems across Unreal Engine, Unity, and Godot: gameplay code, physics and netcode, GDD specification, and production pipelines. | 5 | - | `maker` |
