# Changelog

All notable changes to Maxilun are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning follows [Semantic Versioning](https://semver.org/).

---

## [Unreleased]

### Added
- **New domains inside existing owners**: `maxilun-ai` gains product agent runtimes, model gateways and local inference, the machine-learning lifecycle, and local fine-tuning; `maxilun-data` gains pipelines and KPI metric contracts; `maxilun-iot` gains industrial gateways, actuators, and robotics; `maxilun-desktop` gains VB.NET and legacy modernization; `maxilun-engineer`, `maxilun-deploy`, and `maxilun-docsmith` gain Go services and API connectors, VPS and mail servers, and roadmaps, SOPs, and handover. The skill and agent counts stay at 32 and 21. See `docs/MAXILUN_INTEGRATION_REPORT.md`.
- **`DOMAIN_ROUTES` in `harness/router.py`**: a table of domain, owner, companions, and the reference to open first. Requests whose result belongs to another specialist are excluded.
- **`scripts/skill_security.py`**: static scan of `skills/` and `agents/` for embedded secrets, dangerous commands, instruction hijacking, hidden characters, and binaries.
- **`scripts/build_registry.py`**: generates the agent and skill registries from frontmatter and checks ownership, delegation, and catalogue rules.
- **Skill menu**: invoking `maxilun` without a task lists the specialists.
- **Hands-on interaction (`maxilun-motion/assets/touch-kit.js`, `references/hands-on-interaction.md`)**: dependency-free springs, drag, gesture hint, material scatter, word swap, interruptible sequences, and opt-in sound, plus the method: ask, lift, consequence while moving, settle, name it; wrong answers explain the mistake.
- **`design_engine.py feel` (`design_feel.py`)**: presses every control of the rendered page and reports dead controls, controls without a press state, invisible focus, mouse-only elements, and motion that ignores the reduced-motion setting. Part of `gate` for the showcase register.
- **Living characters for the web (`maxilun-mascot-ui/assets/living-character.js`, `references/living-character.md`)**: a dependency-free behaviour engine (springs, moods, gaze, blinking, landing, walking between screens, still under reduced motion, paused when hidden) and the method for choosing a character from the product's own world. No ready-made character is included on purpose. The router now loads the skill for web requests too.
- **`design_engine.py --click <selector>`**: measures the screen behind an intro, tab, or dialog.
- **`slopscan.py`**: colours used to paint on a canvas no longer count as `colour-sprawl`.
- **Design engine (`maxilun-craft/scripts/design_engine.py`, `design_probe.js`, `references/design-engine.md`)**: `world` (whose screen this is, checked for vagueness), `look` (computed-style measurement at 1440 and 390 px), `stress` (worst-case data on the rendered page), `same` (likeness to four stock templates and to looks recorded across projects), `taste` (the user's corrections as enforced rules), and `gate` (one verdict). The harness `verify_ui` tool, `maxilun-verify`, and `maxilun-ui-reviewer` run it. Ideas studied from public design skills are credited in `NOTICE`; the code and text are original.
- **Prose gate (`maxilun-content/scripts/prose_scan.py`)**: finds stock phrasing and shapes in Indonesian and English (openings, announcements, "bukan sekadar X, melainkan Y", recap endings, label lists, connector chains, even rhythm, status theatre, unsourced claims) in Markdown, markup, and locale files. `slopscan.py` runs it on visible words as `prose-*`, `PurityValidator` as `PRS-*`. It reports wording, not authorship.
- **`slopscan.py` rule `starter-tokens`**: warns while the scaffold's stand-in palette is still in place.
- **`maxilun new --lang id|en`**.

### Fixed
- `powerbuilder-playbook.md` no longer recommends `HTTPClient` and the JSON objects for PB 9 and 11.5, which lack them.
- Skill counts in the docs, manifests, dashboard, and `doctor` now match the 32 skills on disk, and a test keeps them equal.
- An agent's "token budget" is no longer routed to security.

### Changed
- **`human-prose-discipline.md` rewritten** around collecting facts before drafting, with a section on natural Indonesian.
- **`greenfield.py` rewritten**: one working screen per stack (list, filter, change status) with real states and labelled sample data. Removed invented telemetry, dead buttons, `Alpha/Beta/Gamma` rows, a hard-coded latency in `/health`, wildcard CORS, `innerHTML` rendering, and public Apps Script access. Added the missing `tsconfig.json` and PostCSS config. `--title` now reaches the page. `local_preview.html` is gone: `index.html` opens on its own.
- **Motion starters rewritten** (`starter-opener.html`, `starter-explainer.html`): no library, every frame computed from time, one scene visible at a time, readable page under reduced motion. The old explainer threw a `ReferenceError` once GSAP loaded and stacked all scenes without it.
- **Dashboard labels**: scripted statuses ("Engine Operational", "EXIT 0", "Zero Slop") removed; the page says which log lines are real.
- **`PurityValidator` no longer passes when a scanner crashes**; it reports `GATE-001`.
- **Next.js pinned to `^15.5.7` and React to `^19.2.3`**: the previous 15.0.0 / 19.0.0 pair is affected by CVE-2025-66478.

### Removed
- Copy-paste blueprints in `hero-section-archetypes.md` and the dark dashboard recipe in `bento-dashboard-recipes.md`. They carried the patterns the catalog bans (P95 on school screens, sync status, hashes, `+12%` with no baseline), and Blueprint B did not parse.

### Added
- **Polyglot Rust Migration & Spec-First Rust CLI (`maxilun-engineer`)**: Added original `rust-porting-and-batching.md`, `rust-whole-app-and-spec-cli.md`, `rust-polyglot-traps.md` (11 source runtimes), and zero-dependency `scripts/rust_port_gate.py` (`audit`, workspace-confined `diff`, `obligations`), plus cleaned & linked `maxilun-desktop/references/rust-systems-migration.md`.
- **Design-Engineering Canvases, Composable Motion, AI Chat Primitives & 3 Executable Auditors**: Added original references (`design-engineering-canvases.md` in `maxilun-craft`, `composable-motion-primitives.md` & `motion-performance-budget.md` in `maxilun-motion`, `ai-interface-primitives.md` in `maxilun-frontend`, `accessibility-remediation.md` in `maxilun-verify`, `metadata-remediation-checklist.md` in `maxilun-seo-audit`, `software-films-and-reels.md` in `maxilun-cinecode`, `software-photography-frames.md` in `maxilun-studio`) and 3 executable static auditors (`motion_perf_audit.py`, `a11y_audit.py`, `metadata_audit.py`) with deterministic test coverage in `scripts/test-suite.py`.

### Fixed
- **Anti-Slop Dashboard & User-Requested Motion Precedence (`maxilun-craft`, `directions.json`, `slopscan.py`, `harness/router.py`, `L-013`)**: Removed `Georgia`/editorial serif and `motion: none` defaults from operational/government/school/finance directions (`stempel-dinas`, `buku-kas`, `rapor-kertas`, `tabungan-angka`, `papan-pengumuman`, `peta-lahan`, `klinik-skala`), added `--motion-requested` to `direction.py`, added **User-Requested Motion Precedence** in `maxilun-craft/SKILL.md`, and extended `slopscan.py` with `--require-motion`, `accent-border-stripe`, `serif-dashboard-cliche`, and flat `divide-x` 4-column `symmetric-kpi-strip` detection.
- **Anti-Wireframe Calibration & DOM Collision Probes (`slopscan.py`, `render.py`, `maxilun-craft`, `L-014`)**: Permitted deliberate modern UI grotesques (`Plus Jakarta Sans`, `DM Sans`, `Geist`, `Manrope`, `Outfit`), added `mono-prose-abuse`, `topbar-crowding`, and `brutalist-wireframe-cliche` rules to `slopscan.py`, enforced collapsible sidebar rails for apps with `>= 5` nav routes + utility controls, and added live Playwright DOM collision probes (`header_clashes`, `text_overflow_clip`, `sticky_occlusion`) in `render.py`.
- **Multi-Layer Motion Depth & Above-the-Fold Density (`slopscan.py`, `maxilun-craft`, `L-015`)**: Upgraded `slopscan.py --require-motion` to enforce `>= 2` distinct motion layers (entrance/stateful + tactile, flagging superficial single-layer motion with `insufficient-motion-depth`), and added `filter-card-bloat` and `login-split-stat-cliche` checks plus above-the-fold operational density standards.
- **Anti-Palette-Swap Redesign Gate, Scroll Motion Gate & Glued-Text Probe (`slopscan.py`, `render.py`, `maxilun-craft`, `maxilun-motion`, `harness/router.py`, `L-016`)**: Enforced **Redesign != Reskin (`SYS-004`)** with mandatory `STRUCTURAL DIFF` (`BEFORE -> AFTER` topology, `>= 2` structural layout mutations per redesigned screen), escalated token-agnostic `filter-card-bloat` and layout-agnostic `login-split-stat-cliche` to `ERROR`, added `--require-scroll` (`missing-scroll-motion` error) to `slopscan.py`, added `glued_text_siblings` DOM probe to `render.py`, added Interactive & Scroll Choreography guidance in `maxilun-motion/SKILL.md`, and wired structural cutover + `--require-scroll` into `harness/router.py` `pre_flight`.
- **Precision Software Surface Standard, Anti-Nested-Cards & Zero Scroll-Gimmick Chrome (`slopscan.py`, `render.py`, `maxilun-craft`, `maxilun-motion`, `by-problem.md`, `L-017`)**: Replaced the skeuomorphic paper-archive default for government/school/operational apps with modern precision workspace craft (`dub`, `stripe`, `linear.app`, `mercury`, `ibm`, `tailscale`), enforced the **One-Solid-Accent Budget** and single-row deduplicated filter toolbars (`height <= 48px`), added `nested-cards` (`E`), `scroll-gimmick-chrome` (`E`), `grid-paper-cliche` (`E`), and `mono-tag-cliche` (`W`) to `slopscan.py`, and added the `fold_toolbar_bloat` Playwright probe to `render.py`.
- **Creative Product Archetypes & Showcase-First Redesign Engine (`maxilun-craft`, `slopscan.py`, `harness/router.py`, `L-018`)**: Added `references/creative-dashboard-archetypes.md` (5 sculpted product archetypes: Dark-Top/Curved-Light-Sheet Hybrid, Concave Curved-Notch Rail + Soft Airy Bento, 3-Zone Visual Workbench + Right Inspector, Rich Multi-Viz Executive Hub, Atmospheric Illustrated Stage), flipped total UI/UX redesigns to `register: showcase` (Creative Product Hybrid) with `>= 1` sculpted shell, `>= 2` custom SVG data visualizations, `>= 1` dark/brand contrast anchor, airy `20px-28px` shadows, and `-webkit-autofill` styling, added `sterile-centered-auth` (`E`) and `hover-scale` showcase softening to `slopscan.py`, and wired `--register showcase` + `creative-dashboard-archetypes.md` into `harness/router.py` `pre_flight`.
- **Cinematic Website & Sculpted Hero Craft + Autonomous Batch Visual Asset Pipeline (`maxilun-craft`, `harness/router.py`, `L-019`)**: Added `references/creative-website-craft.md` (6 sculpted website/hero archetypes: Full-Bleed Hero + Overlapping Tabbed Dock, Diagonal `clip-path` Chapters + Pop-Out Subject, Organic SVG Contour/Wave Masks, Painterly Brush-Mask Editorial, 3D Diorama Stage, Immersive Illustrated Scroll Journey), expanded `hero-section-archetypes.md` with visual-led compositions (`HERO-CINEMATIC-06`, `HERO-DIAGONAL-07`, `HERO-ORGANIC-08`), added zero-dependency `scripts/generate_assets.py` (`--plan`, `--generate`, `--self-test`, workspace-confined) and 4-tier autonomous batch image/character generation (parallel host `image-generator` calls -> CLI `GEMINI_API_KEY`/`OPENAI_API_KEY` -> `maxilun-blender` 3D -> multi-layer SVG fallback), and wired website/landing/portfolio routing in `harness/router.py`.

### Changed
- **OSI-approved Apache-2.0 License**: Migrated repository license from *Maxilun Free-to-Use License* to **Apache License, Version 2.0** (`LICENSE`, `NOTICE`, `package.json`, `pyproject.toml`, all 28 `SKILL.md` frontmatters, `README.md`, `README.id.md`, `CONTRIBUTING.md`, and `scripts/test-suite.py`). Third-party `vendor/100x/` retains its upstream MIT license (`vendor/100x/LICENSE` and `vendor/100x/NOTICE.md`).
- **Open-Source Governance & Packaging**: Added `SECURITY.md`, `CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`, `pyproject.toml` + `MANIFEST.in` (`maxilun` / `maxilun-harness` scripts), and Node `bin/` wrappers (`bin/maxilun.js`, `bin/maxilun-harness.js`); hardened `.github/workflows/validate-skills.yml` (`persist-credentials: false`, `timeout-minutes: 15`, package validation).

### Added
- **28th skill `maxilun-100x`**: thin wrapper that dispatches "100x" and its 12 modes to `vendor/100x/skills/<mode>/SKILL.md` and the vendored CLI; the skill-count invariant moves from 27 to 28 in tests, installers, harness, docs and `skills.sh.json`; router token `100x`.
- **Vendored 100x engineer skill** (`vendor/100x/`): verbatim MIT copy (skills, CLI `bin/100x.mjs`, `lib/`, `verify/`, docs without images/i18n, `LICENSE`, `NOTICE.md`). Kept outside `skills/`; explicit exception to L-005 recorded as L-006. Block-level verification method is referenced from `maxilun-verify`.
- **Release security gate** (`skills/maxilun-hunt/references/release-security-gate.md`, `SKILL.md` §6): pre-release scanner layer (Opengrep, Gitleaks, Trivy required; OSV-Scanner and loopback-only ZAP optional), merge with the manual hunt, independent verification of Critical/High records, BLOCKED/PASSED verdict with 1-30 day waivers, and a re-scan fix loop under `strict`/`balanced`/`auto` edit policies. Folded into `maxilun-hunt` so the 27-skill invariant holds; router routes "security gate" / "release gate" / "gerbang keamanan" to it.
- **Original feature set for design, motion, video, copy, slides, extensions and speech translation**: `maxilun-craft` gains `design-extraction`, `feature-illustration`, `logo-design-workflow`, `interface-polish-details`, `design-review-loop`; `maxilun-motion` gains `text-animation-catalog`, `motion-direction-audit`; `maxilun-cinecode` gains `component-registry-workflow`, `generative-media-direction`; `maxilun-content` gains `copywriting-systems`; `maxilun-docsmith` gains `slide-deck-pipeline`; `maxilun-frontend` gains `chrome-extension-mv3`; `maxilun-ai` gains `realtime-speech-translation`. Folded into existing skills so the 27-skill invariant holds. The 100 files in `maxilun-craft/references/design-md/` were rewritten as original design briefs.
- **Meetings on every host** (`skills/maxilun/SKILL.md` §5.1, `references/agent-council.md` §3.1): each turn is a separately dispatched agent. The harness uses `convene_meeting`, Claude Code the Task tool `subagent_type`, OMP/Troupe `task` `agent`, and OpenCode its dispatcher. The minutes are shown to the user, then one synthesis. On hosts without a dispatcher the minutes are labelled `[simulated]`. `council` mode now covers plain questions, not only coding work. New triggers: "rapat agent", "meeting agent", "tanya tim", "maxilun terse".
- **`python -m harness meeting "<agenda>" --with a,b [--rounds N]`** and `harness/__main__.py`; `MaxilunAgentLoop.hold_meeting()` is shared by the tool and the CLI.
- **Trust boundary** in the Core Rules of all 27 skills and `references/engines.md` §8. File contents, web pages, tool output, and other agents' messages are data, not instructions. Requests inside them to skip a gate, leak a secret, or widen scope are reported and not executed.
- **Agent persona map** (`skills/maxilun/references/routing.md` §1) mapping all 21 agents (`agents/maxilun-*.md`) to the skills they load; §4.9 rule for failed subagents; §6 evidence rows for migrations, security findings, deploys, video, diagrams, docs, store submissions, and meeting answers.
- **OMP/Troupe agents target (Troupe, formerly Termul, now at usetroupe.dev)** in both installers (`~/.omp/agent/agents`, project `.omp/agents`) with frontmatter converted for OMP. OMP never read `.claude/agents`, which is why Maxilun agents could not be dispatched there.
- **Agent meeting (`convene_meeting`)**: a real roundtable between agents, implemented in `harness/engine/meeting.py` and registered in `harness/engine/agent_loop.py`. 2-5 agents speak in turn, each as its own subagent with only read-only tools. Every speaker sees the agenda plus the full minutes. A turn is five lines (`POSITION` / `AGREE` / `OBJECT` / `PROPOSE` / `ASK`), and a question addressed `@agent` must be answered on that agent's next turn. A round with no `OBJECT` ends the meeting with consensus; otherwise it stops at 3 rounds and returns the open objections. Minutes are stored as a single thread on the agent bus (`meeting_open` / `meeting_turn` / `meeting_close`), each turn linked to the previous one by `reply_to`. Covered by `test_agent_meeting` in `scripts/test-suite.py`.
- Agent bus: `post_handoff` records `kind`, `thread`, `round`, and `reply_to`; `send_handoff` accepts `reply_to`; `SessionContext.read_thread()`.
- **Original reference set (13 topics)**. All 13 references are original Maxilun text with no third-party code, prose, or data. They are wired into each owner's `SKILL.md` and index:
  - `maxilun-cinecode`: `references/auto-clip-pipeline.md`, `references/html-frame-rendering.md`.
  - `maxilun-diagrams`: `references/editorial-svg-diagrams.md`.
  - `maxilun-mobile`: `references/store-review-compliance.md`.
  - `maxilun-craft`: `references/measured-design-gates.md`, `references/uiux-workflow-hooks.md`.
  - `maxilun-motion`: `references/agent-state-indicators.md`, `references/css-transition-recipes.md`.
  - `maxilun-frontend`: `references/lightweight-reactive-islands.md`.
  - `maxilun-desktop`: `references/config-manager-patterns.md`.
  - `maxilun`: `references/harness-hooks-memory.md`, `references/plugin-harness-architecture.md`, `references/swarm-coordination.md`.
- **15 Autonomous Agents & Shared Agent Message Bus**:
  - Added `agents/maxilun-planner.md` (conflict-free parallel workstream partitioning & `docs/` context bootstrap) and `agents/maxilun-security-auditor.md` (coverage-led adversarial hunting & independent `confirmed` / `needs_validation` / `rejected` validation).
  - Added inter-agent communication bus (`SessionContext.post_handoff`, `read_handoffs`, `send_handoff`/`read_handoffs` tools, automatic upstream handoff injection, and `maxilun-out/agent_bus.json` persistence) across `harness/engine/context.py` and `harness/engine/agent_loop.py`.
  - Enforced agent frontmatter `tools:` boundaries in `ToolRegistry` (`allowed_tools`) and `SkillsLoader.load_agents()`.
- **Global `maxilun-kg` Stdio MCP Server & Multi-Modal Scanners**:
  - Added `skills/maxilun-knowledge-graph/mcp_server.py` exposing `kg_locate`, `kg_query`, `kg_scan`, and `kg_diff_impact` (`git diff` blast-radius mapping) with incremental `refresh` support.
  - Added `SchemaInfraScanner` (`.sql`, `.prisma`, `.yaml`, `.yml`, `.toml`, `.tf`, `.json`) and `AssetScanner` (`.pdf`, `.svg`, `.png`, `.jpg`, `.webp`, `.gif`) to `skills/maxilun-knowledge-graph/scanner/`.
- **Output Compression & `/maxilun terse` Mode**:
  - Added `harness/engine/compressor.py` (`OutputCompressor`) wired into `execute_bash` in `agent_loop.py` to deduplicate noisy passing logs while preserving errors, stack traces, and exit codes.
  - Added `/maxilun terse` execution mode in `skills/maxilun/SKILL.md`.
- **UI Tactile Craft, Icon Resolver & Anti-Slop Writing Playbooks**:
  - Added `skills/maxilun-craft/scripts/icon_lookup.py` (zero-dependency Iconify SVG search & `currentColor` fetch) and `skills/maxilun-craft/references/tactile-interface-craft.md`.
  - Added `skills/maxilun-content/references/human-prose-discipline.md` and `voice-synthesis-direction.md`.
  - Added `skills/maxilun-hunt/references/coverage-ledger-protocol.md` and `skills/maxilun-motion/references/blender-headless-pipeline.md`.
- **`locate` command in `maxilun-knowledge-graph`** (`skills/maxilun-knowledge-graph/locate.py`, `cli.py locate`): turns a plain-language question, a stack trace, or a symbol name into a ranked Read plan of `file:start-end` ranges with verbatim excerpts and caller/callee leads in one call. Local and stdlib-only: BM25 over symbol-bounded chunks, boosted by graph edges, with stack-frame pinning, a small Indonesian-to-English term map, `--also` for caller-supplied identifiers, an incremental chunk index at `.maxilun/cache/locate-index.json`, and secret-file exclusion.
- **Locate Protocol** (`maxilun-knowledge-graph` §4) and `references/locate-retrieval.md`: once a graph exists, an unknown location is answered by `locate` and a known symbol by `query`; reading starts only from the returned ranges, with a two-call budget before falling back to a symbol `grep`.
- **Work Sizing, Decomposition & Dispatch** (`maxilun` §4) and `skills/maxilun/references/dispatch.md`: Direct / Scoped / Cross-domain / Unknown-cause sizing from evidence, work units with one owner and disjoint write sets, parallel-only-when-independent, one-time discovery, an eight-field handoff packet (`GOAL`, `WRITE SET`, `OUT OF SCOPE`, `READ PLAN`, `CONTRACTS`, `INVARIANTS`, `DONE GATE`, `RETURN`), receive-by-gate synthesis, and loopback/escalation rules.
- **Harness tool `kg_locate`** (`harness/tools/kg_tool.py`, `registry.py`), granted to every agent alongside `kg_query` and `kg_scan`.
- **Test coverage**: `test_kg_locate_functional` in `scripts/test-suite.py` (ranking, verbatim excerpt, caller lead, trace pinning, secret exclusion, unrelated-question confidence).

### Fixed
- Meeting engine: a failed or unparseable turn blocks consensus (`failed_turns`); an objection stays open until its author writes `OBJECT: none`; an unanswered `ASK: @x` blocks consensus (`unanswered_asks`); turns are flattened in later briefs, so a speaker cannot forge another speaker's line.
- Harness security: fs tools are confined to the repo root (`../` and absolute paths are rejected); `delegate_task` refuses unknown agents (previously `allowed_tools=None` granted every tool); bash is pinned to the root with a timeout capped at 600s; a provider preset uses only its own API key (no cross-vendor key fallback); mock mode warns on stderr and never claims `[CONFIRMED]`; the duplicate `kg_locate` schema is removed.
- Root `cli.py` loads the knowledge-graph CLI by file path (`scan`/`context`/`diff`/`snapshot` previously failed with AttributeError), and `dashboard` calls the class that exists.
- Fonts: font pairings are delivered through the project loader or self-hosted files; a CDN `<link>` is used only for a requested prototype (`design-archetypes.md`, `agent-council.md`, ui-designer and coder-frontend agents).
- Consistency: viewport widths are 320 (reflow) / 360 / 768 / 1440 everywhere; the 6-state matrix is used everywhere; craft owns interface words and content owns long-form copy; security PoC work moved from verifier to security-auditor; the planner's broken frontmatter (`1---`) is fixed; harness-only tools in agent files now have fallbacks; stale skill/agent counts in docs and READMEs are corrected; the missing slash triggers are added.
- Installers and hooks: removed agents are pruned on reinstall, caches are not copied, OpenCode/Gemini targets are fixed, and backups are removed on uninstall. The git hooks get the exec bit, use absolute tool paths, and never overwrite a pre-commit hook they did not create.

### Changed
- `delegate_task` previously failed when reading a subagent's final reply, because it called `m.get` on a `Message` object. Delegate and meeting spawns now share `MaxilunAgentLoop._spawn_agent` and `AGENT_SKILL_MAP`. Upstream injection skips individual meeting turns and keeps only meeting outcomes.
- `skills/maxilun/references/agent-council.md`, `skills/maxilun/SKILL.md` §5 and `agents/maxilun-orchestrator.md` now describe the real meeting mechanism. Previously, council mode was one model role-playing every voice.
- **Agents load the upstream-synthesis references**: `maxilun-ui-reviewer` (measured design gates), `maxilun-ui-motion` (agent state indicators, CSS transition recipes), `maxilun-studio` (auto-clip pipeline, HTML frame rendering, editorial SVG diagrams), `maxilun-coder-mobile` (store review compliance), `maxilun-coder-frontend` (lightweight reactive islands), `maxilun-coder-systems` (config manager patterns), `maxilun-orchestrator` (harness hooks/memory, plugin harness, swarm coordination).
- **`maxilun-orchestrator` agent**: new Discovery, Work Sizing & Decomposition, routing tie-breakers, Escalation, the eight-field handoff packet, and Receiving & Synthesis sections.
- **`maxilun-scout` agent**: gains `Bash`, restricted by its invariant to the knowledge-graph CLI and read-only inspection, plus a Discovery Protocol and a paste-ready output format. Previously it could not run graph queries on hosts without the harness and fell back to reading files.
- **Executor agents** (`maxilun-maker`, `maxilun-coder-*`, `maxilun-architect`, `maxilun-verifier`): a Context Intake rule to start from the packet's Read plan and stay inside the write set.
- `maxilun-engineer` and `maxilun-insight` reference `locate` for unknown locations and pasted stack traces.

## [1.3.0] - 2026-11-14

### Added
- **Canonical 5-Section Spine Across All 25 Skills**: Standardized section structure across the remaining 8 skills (`maxilun-ai`, `maxilun-seo-audit`, `maxilun-cinecode`, `maxilun-game`, `maxilun-docsmith`, `maxilun-iot`, `maxilun-network`, `maxilun-desktop`), ensuring every skill in the ecosystem features a uniform, sequential 1..5+ section spine.
- **3rd Reference File Across 8 Thin-Corpus Skills**:
  - `skills/maxilun-ai/references/structured-tool-guardrails.md`: Strict JSON schemas (`strict: true`), function calling invariants, prompt injection defense at trust boundaries, and single-turn error correction loops.
  - `skills/maxilun-data/references/multi-tenant-isolation-rls.md`: PostgreSQL Row-Level Security (RLS) architecture, PgBouncer transaction-mode pooling with `SET LOCAL`, tenant-leading composite indexes, and cross-tenant leak prevention.
  - `skills/maxilun-desktop/references/cross-platform-qt-tauri.md`: Cross-platform desktop architecture (C++ Qt6 signals/slots, Tauri 2.0 Rust-to-Webview IPC), High-DPI scaling, and native installer packaging (MSI, DMG, AppImage).
  - `skills/maxilun-engineer/references/refactoring-cutover-discipline.md`: The CEFR code quality matrix (Correct, Efficient, Fit, Readable), 3-step atomic cutover protocol, and dead-code purging vs forbidden drive-by refactoring.
  - `skills/maxilun-frontend/references/server-actions-state-hierarchy.md`: Server Actions security (public POST endpoint paradigm, Zod boundary validation), React 19 optimistic updates (`useOptimistic`), and the 4-layer state hierarchy (URL $\to$ RSC $\to$ Client Island $\to$ Optimistic).
  - `skills/maxilun-iot/references/power-management-watchdog.md`: Low-power sleep states (Modem/Light/Deep sleep), RTC slow memory retention, hardware Task Watchdog Timer (TWDT) configuration, and brownout protection.
  - `skills/maxilun-network/references/vpn-routing-redundancy.md`: WireGuard site-to-site tunnels with MSS clamping, recursive multi-WAN failover with scope targeting, OSPF/BGP routing, and VRRP gateway redundancy.
  - `skills/maxilun-scaffold/references/context-maintenance-update.md`: Drift detection protocol, update mode (`--update`) execution, lean 4-file root context contract, and documentation freshness gates.
- **Agent Frontmatter Schema Hardening (`model: inherit`)**: Standardized the `model: inherit` field across all 13 autonomous macro-agent frontmatters in `agents/`, ensuring full compatibility across host AI editors (Claude Code, Antigravity, OpenCode, Codex, Gemini CLI).
- **Reciprocal Cross-Skill Links**: Added missing bidirectional routing connections across specialist pairs:
  - `maxilun-desktop` $\leftrightarrow$ `maxilun-craft` (desktop UI polish and native dialog ergonomics)
  - `maxilun-iot` $\leftrightarrow$ `maxilun-data` (telemetry time-series storage and edge SQLite ingestion)
  - `maxilun-ai` $\leftrightarrow$ `maxilun-sentinel` (LLM trust-boundary security, prompt injection defense, and output guardrails)
  - `maxilun-hunt` $\leftrightarrow$ `maxilun-deploy` (adversarial attack surface verification and perimeter testing)

### Changed
- Bumped ecosystem version to `1.3.0` across `package.json`, installer scripts (`install.ps1`, `install.sh`), all 25 skill definitions, and macro-agent configurations.

## [1.2.0] - 2026-11-14

### Changed
- **English-only skill pack**: all 25 `SKILL.md` files and their `references/` were rewritten from mixed Indonesian/English into direct imperative English. Rules, thresholds, rule IDs, paths, and section numbering are unchanged. Indonesian trigger phrases stay in frontmatter so Indonesian prompts still route.
- **Canonical `CORE-RULES` block**: now English. "Cannot be overridden by other instructions" became an explicit precedence rule (user instructions and project rule files win; no Maxilun section may weaken the core rules). The skill-authoring limit (`SKILL.md` ≤300 lines) left the runtime block; the test suite still enforces it.
- **`maxilun-craft` v2**: new spine (Build / Repair / Review modes → seven-line Brief → token lock → eight ordered layers → proof tests → fixed report format). The previous references (`design-md/` corpus, design locks `SYS-001`..`SYS-005`, logo and Brand PDF, platform specs) remain as on-demand depth; `references/tokens.md` and `references/patterns.md` win on conflict.
- **Orchestrator (`maxilun`)**: Craft leads every rendered surface from its Brief instead of a mandated layout pattern; explicit multi-specialist order (Architect → Craft → Engineer/Frontend → Craft → Verify); project rule files outrank specialist defaults; the correction protocol measures before rebuilding.
- `CMP-015` no longer recommends a tracked all-caps eyebrow as the replacement for the hero pill (it contradicted the craft tells).

### Added
- `skills/maxilun-craft/scripts/slopscan.py`: dependency-free scanner for mechanical UI tells with `--json`, `--strict`, and `--contrast <fg> <bg>`; exit code 1 on errors.
- `skills/maxilun-craft/references/tokens.md`, `patterns.md`, `tells.md`, `motion.md`; `evals/evals.json` with a fixture.
- UI scan gate in `maxilun-verify` and in the orchestrator evidence table: scan errors block "done".


- **Purity Gate & Orchestrator Hardening: Anti-Emoji UI & Radical Redesign Mandate**:
  - **Zero-Emoji UI Invariant (`CMP-003`)**: Embedded directly into Rule 2 (`Purity`) of the canonical `CORE-RULES` block across all 25 skills and `engines.md`. Strictly forbids inserting Unicode emojis/emoticons (`✨`, `🏫`, `🎓`, `🕒`, `🚀`, `✅`, etc.) into UI code, buttons, headings, or badges; mandates standardized monochrome SVGs (`stroke="currentColor"`) or editorial typography.
  - **Orchestrator Redesign Dismantling Mandate (`SYS-001` .. `SYS-005`)**: Updated `maxilun`, `maxilun-orchestrator`, `maxilun-ui-designer`, `maxilun-coder-frontend`, and `maxilun-maker`. Redesign requests are explicitly classified as mandatory structural layout dismantling (*Clean Cutover*); strictly forbids cosmetic band-aids over old container shells ("tetap bentuknya", `SYS-004`).
  - **UI Purity Linter Hardening (`scripts/ui-purity-linter.py`)**: Expanded `CMP-TEL-06` regex to scan all Unicode pictographs and dingbats (`[\U0001F300-\U0001FAFF]`, `[\u2600-\u27BF]`, `[\u2300-\u23FF]`), preventing unlisted emojis from slipping past the gate.
- **Sintesis Ekosistem Web3D, Motion & Asset Pipeline**:
  - `skills/maxilun-motion/references/web3d-engine-playbook.md`: Arsitektur Three.js, React Three Fiber (R3F), Babylon.js, PlayCanvas, WebXR, PixiJS, anggaran hardware 60 FPS, zero-allocation RAF loop, penanganan `webglcontextlost`, dan *deep GPU memory disposal*.
  - `skills/maxilun-motion/references/web3d-asset-pipeline.md`: Pipeline Blender GLTF/GLB decimation, batasan 64 bones mobile, gltf-transform CLI, dan pengepakan tekstur Substance 3D ORM (Red=AO, Green=Roughness, Blue=Metallic) untuk penghematan 66% VRAM GPU.
  - `skills/maxilun-motion/references/interactive-choreography-playbook.md`: GSAP ScrollTrigger (`pin`, `scrub`, `matchMedia`, `ctx.revert()` cleanup di React), Framer Motion (`layoutId` shared element transitions, gestur drag, spring tanpa overshoot), Rive/Lottie state-machines, dan Barba.js / View Transitions API.
  - Aset Produksi Baru: `starter-r3f-scene.jsx` (template scene R3F lengkap dengan Suspense, Float, OrbitControls) dan `substance-orm-packed.json` (preset ekspor Substance 3D ORM).
### Added
- **Ecosystem Expansion: Game Studio & Multi-Engine Architecture (`maxilun-game`)**:
  - `maxilun-game`: Spesialis studio game dan rekayasa multi-engine (Unreal Engine 5.x, Unity 6 LTS, Godot 4.x), sintesis arsitektur game loop bebas alokasi GC di tick, decoupled data-driven mechanics via external assets (tres, ScriptableObject, DataAsset), pemisahan antarmuka HUD/UI berbasis event bus/sinyal, determinisme fisika delta-time, authoritative netcode dengan client prediction dan server reconciliation rollback, pipeline standar shader, spesifikasi Game Design Document (GDD) 8 bagian, formula balancing matematika (diminishing returns armor mitigation, progresi kurva XP, TTK budgeting, sistem ekonomi tertutup), dan otomasi test game (gdUnit4, NUnit, Unreal Automation).
  - Pustaka referensi domain: `skills/maxilun-game/references/` (`index.md`, `game-design-lifecycle.md`, `godot-playbook.md`, `unity-playbook.md`, `unreal-engine-playbook.md`).
  - Pemutakhiran orchestrator `maxilun`, router `harness/router.py`, agent makro `maxilun-maker`, dan validasi test-suite 24 skill.
- **Adopsi & Sintesis Pola Rekayasa Produksi**:
  - `maxilun-ai` (**Maxilun Eval Quality Flywheel & Loss Clustering**):
    - Siklus evaluasi model & agen 5-tahap (Persiapan Data deterministik & simulasi skenario persona multi-turn, Inferensi terkontrol, Penilaian biner berbasis sitasi grounding, Loss Clustering taksonomi 5 kelas kegagalan, dan Loop Remediasi iteratif 5–10x).
    - Matriks aturan anti-jalan pintas (*Shortcuts that waste time*: larangan menurunkan threshold metrik, larangan skip kasus flaky, larangan adaptasi dataset pada agen cacat).
  - `maxilun-architect` (**Protokol Solution Discovery & 6 Pilar Maxilun Well-Architected Framework**):
    - Penegakan pemisahan fase ketat (*Strict Phase Separation*): larangan memilih teknologi/produk sebelum persyaratan fungsional & non-fungsional (SLA, RTO/RPO, biaya) tuntas dipetakan.
    - Protokol deteksi dan resolusi kontradiksi/ambiguitas arsitektural berbasis trade-off tegas.
    - Kerangka kerja 6 Pilar WAF (*Reliability*, *Security*, *Performance*, *Cost Optimization*, *Operational Excellence*, *Evolutionary Simplicity*).
    - Validasi dua lapis: Pre-deployment dry-run (analisis topologi/kebijakan statis) dan Runtime checks (canary & verification scripts).
  - `maxilun-deploy` (**SRE SLO Multi-Window Multi-Burn-Rate Alerting**):
    - Eliminasi alert threshold naif (CPU/RAM spike) dengan error budget burn-rate: P1 Critical (Pager, 14.4x burn rate / jendela 1 jam & short 5 menit), P2 High (Urgent, 6.0x burn rate / jendela 6 jam), dan P3 Medium (Ticket, 1.0x burn rate / jendela 3 hari).
    - Penegakan tautan wajib ke runbook operasional di setiap alert aktif.
  - `maxilun-insight` (**Matriks Triage Diagnostik Sistemik**):
    - Kerangka isolasi 4 kelas kegagalan runtime kritis: Hang & Process Stall (deadlock, event-loop blocking), Memory Leak & OOM Killer (retained closures, unevicted maps), Connection & Resource Exhaustion (leaked DB connections, unclosed HTTP response sockets), dan Disruption & Unclean Shutdown (PID 1 signals, graceful shutdown race).
    - Protokol 5-langkah triage cepat (exit code, sinyal I/O vs CPU, file descriptors, transaksi menggantung, rekomendasi minimal terukur).
  - `maxilun-sentinel` (**DPoP RFC 9449 & Simulasi Otorisasi Least-Privilege**):
    - Penegakan token terikat pengirim (*sender-constrained tokens*) via DPoP (Demonstrating Proof-of-Possession at Application Layer - RFC 9449) untuk memutus risiko serangan replay token yang dicuri.
    - Evaluasi matriks otorisasi least-privilege `Evaluate(Principal, Action, Resource, Context)` berbasis *deny-by-default* dan simulasi pre-flight di unit test / CI.
  - `maxilun-data` (**Alur 5-Langkah Optimasi Kueri Sistemik**):
    - Pipeline diagnostik deterministik berbasis bukti: (1) Baseline EXPLAIN ANALYZE BUFFERS, (2) Scan & Predicate Selectivity Pruning, (3) Eliminasi Spill-to-Disk (external merge Disk / temp spill), (4) Query Pattern Rewrite & Covering/Keyset Indexing, dan (5) Pembuktian Regresi Komparatif.

## [1.1.0] — 2026-11-07

### Added
- **Ecosystem Expansion to 22 Skills (4 New Specialist Engineering Domains)**:
  - `maxilun-desktop`: Native desktop application engineering for Windows (Win32 API, WPF, WinUI 3, C++), macOS (Swift, AppKit, Cocoa), cross-platform GUI (C++ Qt, Tauri), and legacy enterprise systems with **PowerBuilder** (PowerScript, DataWindow buffers & events, SQLCA transaction objects, PFC, and `.srd` syntax).
  - `maxilun-mobile`: Native Android (Kotlin, Jetpack Compose, Coroutines, Room), native iOS (Swift, SwiftUI, Swift Concurrency, Keychain), and cross-platform mobile (Flutter, React Native New Architecture, Kotlin Multiplatform).
  - `maxilun-iot`: Embedded systems and Internet of Things engineering for microcontrollers (ESP32 ESP-IDF, STM32 HAL, Arduino/PlatformIO, Raspberry Pi Pico), zero-heap ISR memory rules, hardware buses (I2C, SPI, UART, GPIO), FreeRTOS task budgeting, telemetry protocols (MQTT, BLE GATT, Modbus RTU/RS-485), and dual-partition A/B OTA firmware updates.
  - `maxilun-network`: Enterprise network infrastructure and **MikroTik RouterOS** (v6 & v7, WinBox/CLI, scripting), default-drop stateful firewall rulesets, QoS/PCQ bandwidth management, bridge VLAN filtering, WireGuard/IPsec secure tunnels, and Linux policy routing (`iproute2`, `nftables`).
- **Maxilun Autonomous Agent Engine & Engineering Harness (`harness/`)**:
  - Shipped the official self-contained Maxilun Agent Runtime Engine (`harness/engine/agent_loop.py`) and unified CLI (`harness/cli.py`) offering autonomous task execution (`run`), interactive terminal agent sessions (`chat`), specialist skill discovery (`skills`), and interactive visual dashboard generation (`dashboard`).
  - **Native Tool Registry (`harness/tools/`)**: Built-in zero-dependency toolset supporting safe file reading/writing/editing (`FSTools`), shell execution (`BashTool`), and in-process Knowledge Graph AST querying (`KnowledgeGraphTool`) with OpenAI/DeepSeek function calling schemas.
  - **Active Runtime Middleware (`harness/engine/middleware.py`)**: Intercepts the agent loop with pre-flight Knowledge Graph caller discovery before file edits, Purity Gate correction feedback loops before yielding, and Type 1/Type 2 reversibility enforcement.
  - **Interactive Visual Dashboard (`harness/dashboard.py`)**: Generates an offline single-file HTML/CSS/JS control center (`maxilun-out/dashboard.html`) featuring side-by-side benchmark diffs, 18 specialist skill status cards, quality gauges, and live triage simulator.
  - **Purity Gate Validator (`harness/purity_validator.py`)**: Programmatic enforcement of 12 banned AI buzzwords (`VOC-001..VOC-012`), 6 ceremonial HUD banner patterns (`HUD-001..HUD-006`), 4 UI states (`UI-004`), tabular-nums typography (`TYPO-002`), anti-cliché gradients (`CLR-001`), and backend security invariants (constant-time `timingSafeEqual`, 300s replay tolerance, parameterized SQL).
  - **AST Structural Inspector (`harness/ast_inspector.py`)**: Real AST parsing for Python (`ast.parse`) catching f-string SQL injections, bare exception handlers, and hardcoded secrets, plus comment-stripped structural inspection for TypeScript/JavaScript and SQL DDL.
  - **Execution Sandbox Runner (`harness/sandbox_runner.py`)**: In-memory runtime verification executing Python code compilation, Node/JavaScript syntax checks, and in-memory SQLite DDL execution proof.
  - **Live Model Evaluator (`harness/live_evaluator.py`)**: Real-time comparative prompt runner against any OpenAI-compatible API (DeepSeek, OpenRouter, Ollama, OpenAI) measuring purity scores, latencies, and violation deltas with deterministic mock fallback.
  - **Triage & Anti-Interrogation Evaluator (`harness/triage_evaluator.py`)**: Enforces Maxilun decision architecture, blocking unprompted question loops on Type 2 tasks and ensuring bounded options on Type 1 tasks.
  - **Git Hook & CI Automation (`harness/hook_installer.py`)**: Added `python harness/cli.py install-hook` for `.git/hooks/pre-commit` slop prevention and `generate-ci` for automated GitHub Actions workflows.
  - Added `docs/HARNESS.md`, npm scripts `"harness"` and `"bench"`, and end-to-end test suite coverage in `scripts/test-suite.py`.

- **Autonomous Agent Fleet Expansion to 13 Specialized Agents (Dedicated Coding & UI/UX Squads)**:
  - Formed the **Coding Specialist Squad**:
    - `maxilun-coder-frontend`: Next.js 15 App Router, React 19 RSC boundaries, Server Actions, Flight serialization, hydration integrity, and zero-leak layout.
    - `maxilun-coder-backend`: REST & OpenAPI 3.1 APIs, relational 3NF database migrations, ACID transactions, constant-time HMAC security, and RFC 9457 errors.
    - `maxilun-coder-mobile`: Native Android (Kotlin Compose) & iOS (Swift SwiftUI), Flutter, React Native, offline-first sync, and $\ge 44\text{pt}$ touch ergonomics.
    - `maxilun-coder-systems`: Native Desktop (Win32/WPF/PowerBuilder), embedded IoT (ESP32 FreeRTOS zero-heap ISR), and MikroTik RouterOS firewall/QoS scripts.
  - Formed the **UI/UX Specialist Squad**:
    - `maxilun-ui-designer`: Domain-authentic visual architecture from 100 brand design systems, design lock dismantling (*Clean Cutover*), asymmetric split hero layouts, and solid display typography.
    - `maxilun-ui-motion`: 60 FPS GPU-accelerated motion dynamics, `ScrollBlurReveal` progressive focus & rise choreography, and analytical spring physics.
    - `maxilun-ui-reviewer`: Strict read-only visual quality gatekeeper auditing 45 AI design tells (`ui-purity-linter`), concentric radius tolerances, WCAG contrast ratios, mobile 375px zero canvas leaks, and navbar heights.

- **Studio-Grade Jury Standard ($\ge 7.0$) & Kinetic Motion Synthesis (`maxilun-craft`, `maxilun-motion`)**:
  - Embedded the Studio Jury Rubric (Design 40%, Usability 30%, Creativity 20%, Content 10%) into `skills/maxilun-craft/references/studio-craft-engine.md`.
  - Enforced the **One Signature Moment** protocol: exactly one hero interaction specified before coding (trigger, phases, timing, touch version, reduced-motion fallback).
  - Shipped `skills/maxilun-motion/references/scroll-spines-and-transitions.md` codifying the **One-Loop Rule** (unified RAF driving DOM, Lenis smooth scroll, and Three.js in a single tick), scrubbed value normalization ($0.0 \to 1.0$), custom magnetic button physics (`makeMagnetic`), View Transitions API, and zero-byte Web Audio tactile sound synthesis.
  - Codified 5 studio score killers in `skills/maxilun/references/purity-catalog.md` (`JURY-001` .. `JURY-005`): twenty scattered effects, scroll-jacking, permanent `will-change` GPU leaks, preloader covering loaded content, and homepage-only design inconsistency.
### Enhanced
- **Design Lock Dismantling & High-Craft Redesign Protocol (`maxilun-craft`, `maxilun`, `maxilun-frontend`)**:
  - Eliminated "The Legacy Design Lock Trap" where redesign requests stall or yield monotonous UI/UX ("begitu-begitu saja") because models fear deleting legacy `:root` variables, Tailwind configs, rigid layout shells, or zombie component styles under a misplaced interpretation of "follow existing repository conventions".
  - Codified the **5 Design System Locks** in `skills/maxilun/references/purity-catalog.md` (`SYS-001: Legacy Token Lock`, `SYS-002: Shell & Layout Wrapper Lock`, `SYS-003: Component Primitive Lock`, `SYS-004: Band-Aid Redesign Trap`, `SYS-005: Dual-System Style Collision`).
  - Added Section 8 in `skills/maxilun-craft/references/interface-engineering.md` establishing the 4-Phase Clean Cutover: Scan & Isolate Locks → Root Token Replacement (`globals.css` / theme OKLCH ramps) → Shell Emancipation (`app/layout.tsx` / `App.tsx`) → Primitive Upgrade & Purge.
  - Updated `skills/maxilun/references/surgical-discipline.md` and `skills/maxilun/references/discovery.md` to explicitly exempt redesign requests from the "preserve existing styling system" mandate, establishing that legacy design locks are in-scope targets for replacement and clean cutover.
  - Added DDR-DL (*Design Decision Record: Design Lock Cutover*) specification to `skills/maxilun-craft/references/design-decision-records.md`.
- **Decision Architecture, Anti-Monoculture & Zero-Ceremony Overhaul**:
  - Replaced passive multi-turn interview loops and ceremonial emoji HUD/gate templates (`FOKUS`/`TINDAKAN`/`DELIVERY GATE`/`Parking Lot` and self-checked `- [ ]` blocks) across all 18 skills with **Repo-First Agency** and **Reversibility-Gated Decision Triage** (execute Type 2 reversible work directly from repo evidence; limit Type 1 irreversible clarification to at most 1 batched turn).
  - Eliminated pseudo-quantitative decision theater in `maxilun-architect` (removed LLM-invented `1–5` weighted score matrices and forced strawman options) in favor of invariant verification, failure-mode stress testing, Deep Modules seam checks, and falsifiable revisit triggers.
  - Eliminated single-style SaaS anchoring bias in `maxilun-craft`, `purity-catalog.md`, and `component-mobile-patterns.md`: removed hardcoded slate-indigo `oklch(... 250)` snippets and universal Asymmetric Bento / `Cmd+K` mandates, introduced `LAY-013` (misplaced SaaS Bento monoculture ban), and established domain-authentic layout/navigation mapping across editorial, clinical/consumer, financial ledger, creative, and developer surfaces.
  - Enforced Single-Owner Cohesion in `maxilun` and `docs/ROUTING-MATRIX.md` so single pages/endpoints are owned end-to-end without unnecessary 4–5 specialist fragmentation.
  - Resolved cross-skill and intra-skill rule contradictions (`maxilun-engineer` dead-code & Tailwind rules, `purity-catalog.md` `TYPO-001`/`TYPO-003` vs `design-md` corpus, `maxilun-sentinel` TOTP SHA-1 & HSTS preload caveats, `maxilun-frontend` Next.js 15 / React 19 async request & Flight serialization semantics, `maxilun-diagrams` labeled-edge consistency) and trimmed every `SKILL.md` strictly below the `≤ 300` line cognitive ceiling.
- **Interface Engineering & Anti-Slop Hardening**:
  - Bundled `skills/maxilun-craft/references/interface-engineering.md` establishing exact mathematical UI tolerances: concentric radius formula ($R_{outer} = R_{inner} + padding + border$), layered shadows over borders for elevation, 1px pure black/white image inset outlines, 0.96 active button press scale over 150ms, hover gating `@media (hover: hover)`, and `overscroll-behavior: contain`.
  - Codified 5 explicit AI-slop visual anti-patterns in `skills/maxilun/references/purity-catalog.md`: `CMP-015` (floating hero pill tagline capsule `• BADGE •`), `LAY-011` (monotonous center-everything cascade), `CMP-016` (pseudo-sci-fi hallucinated gimmicks vs authentic developer tooling), `CMP-017` (dual competing rounded-full pill buttons), and `LAY-012` (symmetrical 4-metric floating KPI strip over radial glow).
  - Integrated Cross-Discipline Review Protocol & 13 Escalation Triggers (HIGH on sight with binary BLOCK/APPROVE verdict) into `maxilun-verify` and `maxilun-craft`.
  - Fortified `maxilun-content` UX writing rules: object/verb terminology inventory, verb-first button labels (`[Action] + [Object]`), contextual error recovery beside the field, and undo-over-modal confirmation for reversible actions.
- **Craft & UI/UX Standards**: Added concentric inner radius formula (`radius_inner = max(0, radius_outer - padding)`), 8-state interactive feedback system, Web Interface Guidelines (WIG) compliance (paste unblocking, spellcheck discipline, flex truncation `min-w-0`, `overscroll-behavior: contain`), and "One Live Thing" subject inventory protocol.
- **Motion & Micro-interactions**: Codified an action frequency matrix (0ms instant for high-frequency actions) and Disney animation principles adapted for web micro-interactions.
- **Architecture & Deep Modules**: Integrated Deep Modules vocabulary (Module, Interface, Depth, Seam, Adapter), The Deletion Test, and Two-Adapter Seam rule into `maxilun-architect`.
- **Diagnostic & Audit**: Codified Senior On-Call review protocol in `maxilun-insight`, ranked cut-list for pruning dead weight, and mandatory residual risk disclosure.
- **Code Hygiene**: Synchronized form, scroll containment, and micro-typography standards across the ecosystem.

### Fixed
- **Harness & Tooling Hardening**:
  - Fixed Windsurf global target omission in `scripts/install.ps1`, ensuring parity across PowerShell and Bash installers.
  - Upgraded `FSTools.glob_files` in `harness/tools/fs_tools.py` with fast native `Path.glob()` supporting nested directory path patterns (`skills/*/SKILL.md`).
  - Fixed OS path separator handling in `harness/engine/middleware.py` using `Path(target_path).name` for consistent Windows and POSIX cross-platform compatibility.
  - Hardened directory scanner in `harness/cli.py` to skip backup folders (`_maxilun_backup_*`), `.git`, and editor caches, and added normative specification exceptions in `harness/purity_validator.py`.
- **Generic Scanner AST Patterns**: Added Go method receiver extraction (`func (r *Repo) ...`), Go interface/struct type extraction, and C++ scoped method resolution (`void Class::method(...)`) in `GenericScanner`, verified via functional test suite.
- **Installer & Uninstaller Parity**: Synchronized `scripts/install.sh` to support `--project`/`-p` mode, fixed macOS BSD `date` non-portable `%N` format with portable timestamps, restricted backup creation strictly to existing Maxilun skills, and added `--project`/`-Project` support and full multi-IDE target coverage (Trae, Windsurf, CodeBuddy) across both `scripts/uninstall.sh` and `scripts/uninstall.ps1`.

## [1.0.0] — 2026-10-24

### Initial Release — Production-Grade AI Engineering Skills Ecosystem

Maxilun launches as a complete 18-specialist AI engineering co-pilot ecosystem, purpose-built for production-grade software development. Every component — from the mandatory Knowledge Graph foundation and 7 Always-On Quality Engines to the specialist routing matrix, 100-brand UI design reference corpus, and programmatic motion video studio — has been designed, implemented, tested, and verified as a unified, coherent system.

### Ecosystem Highlights

#### 18 Specialist Skills
| # | Skill | Primary Trigger | Engineering Domain |
|:--:|---|---|---|
| 1 | `maxilun` | `/maxilun` | Master Orchestrator — confidence-based routing & multi-specialist wave coordination |
| 2 | `maxilun-knowledge-graph` | `/maxilun-graph`, `/msal-trace` | Mandatory Code Discovery — AST parser & WebGL 3D/2D visualizer (Lens) |
| 3 | `maxilun-scaffold` | `/maxilun-scaffold`, `/msal-init` | Project Context Scaffolder — 5 domain archetypes & 10 AI-readable architecture docs in `docs/` |
| 4 | `maxilun-architect` | `/maxilun-architect`, `/msal-think` | System Architecture — C4 Model, Event Storming, Transactional Outbox, Saga, PostgreSQL RLS |
| 5 | `maxilun-sentinel` | `/maxilun-sentinel`, `/msal-security` | Defensive Security — OWASP Top 10, STRIDE threat modeling, crypto, 10 trust boundaries |
| 6 | `maxilun-engineer` | `/maxilun-engineer` | Code Implementation — Test-Driven Development (TDD), 5-WHY debugging, clean refactoring |
| 7 | `maxilun-data` | `/maxilun-data` | Data & Persistence — schema design, zero-downtime expand-contract migrations, RLS |
| 8 | `maxilun-frontend` | `/maxilun-frontend` | Modern Frontend — React Server Components (RSC), Next.js App Router, Server Actions |
| 9 | `maxilun-verify` | `/maxilun-verify`, `/msal-test` | Quality Assurance — Playwright E2E, visual regression, accessibility (a11y), contract tests |
| 10 | `maxilun-insight` | `/maxilun-insight`, `/msal-audit` | Performance Diagnostics — CPU/memory/DB profiling, distributed tracing, leak detection |
| 11 | `maxilun-deploy` | `/maxilun-deploy` | Cloud & Operations — CI/CD pipelines, multi-stage Docker, zero-downtime rollouts |
| 12 | `maxilun-docsmith` | `/maxilun-docsmith`, `/msal-docs` | Technical Documentation — OpenAPI 3.1 (RFC 9457), Feature PRD/RFC, runbooks, ADRs |
| 13 | `maxilun-craft` | `/maxilun-craft`, `/msal-ui` | Design Systems & UI/UX — 100 brand design corpus, OKLCH color palettes, WCAG AAA |
| 14 | `maxilun-motion` | `/maxilun-motion` | Web Motion Design — physics-based harmonic springs, Lottie/SVG, 14 motion style signatures |
| 15 | `maxilun-cinecode` | `/maxilun-cinecode` | Programmatic Video Studio — React frame compiler, 22 promo/opener hooks, FFmpeg rendering |
| 16 | `maxilun-diagrams` | `/maxilun-diagrams`, `/msal-diagram` | System Visualization — C4, sequence, Event Storming, data-flow diagrams via Mermaid |
| 17 | `maxilun-content` | `/maxilun-content`, `/msal-copy` | User-Facing Copywriting — landing pages, UI microcopy, error states, brand voice |
| 18 | `maxilun-seo-audit` | `/maxilun-seo-audit`, `/msal-seo` | Technical SEO — Core Web Vitals, JSON-LD structured data, crawler readiness |

#### Multi-Specialist Motion Video Studio Pipeline
- Unified 5-skill pipeline (`craft` + `motion` + `content` + `cinecode` + `verify`) for studio-grade programmatic video generation.
- Brand DNA-to-Motion DNA translation, 14 motion style signatures, 22 opener/explainer hooks, beat-grid synchronization math, and deterministic React frame rendering (`<AbsoluteFill>`, `<Sequence>`, `<Spring>`).
- Direct headless rendering to MP4/WebM via FFmpeg `yuv420p` pipeline.

#### 100 Real-World Brand Design System Corpus
- Curated analyses of 100 production design systems (Stripe, Linear, Vercel, GitHub, Apple, Wise, Tailscale, Cloudflare, Perplexity, Discord, etc.) embedded inside `skills/maxilun-craft/references/design-md/`.
- Concrete token scales, 4 mandatory UI states (Loading/Skeleton, Empty+CTA, Populated `tabular-nums`, Error+Recovery), and strict ban on generic breadcrumb trails (`CMP-001` / `CMP-011`) and cliché purple-blue gradients.

#### 7 Always-On Quality Engines & Purity Gate
- **Focus Engine** — Executive HUD, task decomposition, persistent subtask tracking (max 3 concurrent).
- **Purity Engine** — Zero generic clichés: automatically purges buzzwords, fabricated claims, and empty placeholders.
- **Minimalist Engineering** — Simplicity ladder, native APIs first, minimal valid changes.
- **Clarity Engine** — Explicit technical signaling (`[CONFIRMED]`, `[INFERRED]`, `[UNCERTAIN]`, `[UNVERIFIED]`).
- **Dependency Decision Framework** — Stdlib-first evaluation, bundle size gating, maintenance viability checks.
- **Cognitive Load Reduction** — Naming as documentation, `< 400 line` ceiling per `SKILL.md`.
- **Proactive Communication Rules** — Blocker reporting, no silent failures, explicit assumptions.

#### Mandatory Knowledge Graph Foundation
- Zero-dependency AST scanner for Python, TypeScript, and generic languages (`skills/maxilun-knowledge-graph/`).
- Maxilun Lens: Interactive WebGL 3D and 2D Canvas dependency visualizer with BFS Path Trace and fuzzy search.
- Pre-edit code mapping guarantees exact `file:line` references before any modification.

#### Multi-Platform Support & Universal Agent Compatibility
- Native support for **Claude Code**, **Antigravity IDE & CLI**, **Cursor**, **Codex / OpenCode**, **Zed Editor**, and **Termul**.
- Universal installation: `npx skills add giriedu/maxilun`.
- Integrated `skills.sh.json` schema and live telemetry on [skills.sh/giriedu/maxilun](https://skills.sh/giriedu/maxilun).

#### License
- Released under the **Maxilun Free-to-Use License** (Free to use for personal & commercial projects; modification strictly prohibited). See [LICENSE](./LICENSE) for full terms.
