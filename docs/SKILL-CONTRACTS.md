# Maxilun Skill Contracts

Maxilun is distributed as independent skills through `skills.sh`. Each skill must work alone and may optionally participate in an orchestrated workflow.

## Required contract

Every skill has one primary owner:

- **Owns**: deliverables the skill is responsible for.
- **Does not own**: adjacent work that must be handed off.
- **Inputs**: evidence, context, or artifacts it consumes.
- **Outputs**: concrete artifacts or findings it returns.
- **Handoff**: the next skill and the condition for invoking it.

The primary skill owns the deliverable. Companion skills advise or validate; they do not silently duplicate ownership.

## Ownership map

| Skill | Owns | Does not own |
|---|---|---|
| `maxilun` | routing, sequencing, synthesis, evidence gates | domain implementation |
| `maxilun-knowledge-graph` | code discovery and dependency mapping | architecture decisions or code edits |
| `maxilun-scaffold` | 10-file project-context bootstrap (`docs/`) with domain archetypes & UI reference seeding | detailed architecture decisions or deep single-feature specs |
| `maxilun-architect` | system boundaries, contracts, migrations, ADR decisions | final diagrams or implementation |
| `maxilun-sentinel` | application security and trust boundaries | infrastructure deployment ownership |
| `maxilun-engineer` | general code implementation and refactoring, Go services, third-party API clients | specialist domain decisions |
| `maxilun-data` | schema, migrations, indexes, ORM and query design, ETL and sync pipelines, KPI metric definitions | general system diagnosis |
| `maxilun-frontend` | React/Next.js runtime and framework behavior | visual direction and brand system |
| `maxilun-verify` | tests, lint, typecheck, build and regression evidence | root-cause investigation |
| `maxilun-insight` | evidence-based diagnosis and profiling | direct implementation |
| `maxilun-deploy` | CI/CD, containers, runtime operations and recovery, VPS hosts, self-hosted mail | application security decisions |
| `maxilun-docsmith` | feature PRDs/RFCs, API contracts (OpenAPI/AsyncAPI), READMEs, ADRs, runbooks, `llms.txt`, roadmaps, SOPs, handover | user-facing marketing copy or initial 10-file folder bootstrap |
| `maxilun-craft` | everything rendered: Brief, tokens, layout, typography, states, interface words, reference analysis, bounded visual variants, scenario-aware review, accessibility, and `slopscan.py` | framework architecture, business logic, runtime state wiring, measured performance proof |
| `maxilun-mascot-ui` | original mascot character direction and per-page/state role matrix for mascot-led Android apps | overall visual system, rendered UI review, Android code, device behavior, and platform testing; hand off to `maxilun-craft` and `maxilun-mobile` |
| `maxilun-motion` | browser/UI motion and complete interactive 3D scenes, including transition selection, motion review/refinement, camera choreography, and renderer fallback | static visual direction, framework lifecycle wiring, final video rendering, executable performance/regression proof |
| `maxilun-cinecode` | rendered video artifacts and video pipelines | browser UI animation |
| `maxilun-diagrams` | diagrams derived from known decisions | architecture decisions |
| `maxilun-content` | user-facing copy and microcopy | engineering documentation |
| `maxilun-seo-audit` | technical SEO findings and remediation priorities | general product copywriting |
| `maxilun-desktop` | native desktop application (Win32, WPF, WinForms/VB.NET, AppKit, Qt), PowerBuilder enterprise systems, and their staged modernization | web browser runtime or mobile native development |
| `maxilun-mobile` | native Android/iOS and cross-platform mobile apps, mobile lifecycle, and offline storage | server-side backend services or desktop windowing |
| `maxilun-iot` | embedded microcontroller firmware (ESP32, STM32, Arduino), FreeRTOS, hardware buses, telemetry, industrial gateways, actuator commands, and robotics software | physical PCB hardware fabrication or client UI |
| `maxilun-network` | MikroTik RouterOS automation, Linux networking, firewall policies, VLANs, and VPN tunnels | microcontroller firmware or cloud container scheduling |
| `maxilun-ai` | RAG architecture, semantic chunking, hybrid retrieval, prompt regression evals, context caching, structured tool schemas, product agent runtimes, model gateways, local inference, and trained models | general database schema design or non-AI code implementation |
| `maxilun-game` | game studio multi-engine systems (Unreal, Unity, Godot), gameplay code, deterministic physics, authoritative replication, shader pipeline, and GDD specifications | non-game web/mobile UI design, marketing video rendering, or generic cloud container orchestration |
| `maxilun-hunt` | adversarial vulnerability hunting, attack surface verification, 7-Question Gate proof triage, reproducible PoC bundles, and scope enforcement | production code fix implementation, defensive crypto/DPoP design, or cloud WAF deployment |
| `maxilun-n8n` | n8n v1 workflow JSON design, webhook HMAC verification, Code node logic, and AI Agent node integration | application backend REST endpoints outside webhook glue or general container orchestration |
| `maxilun-figcraft` | FigCraft live desktop MCP vector canvas mutations (`--attach 7979`), frame partitioning, Auto Layout specs, and canvas visual QA | production React/Next.js DOM frontend implementation or native desktop binaries |
| `maxilun-100x` | dispatch to the vendored 100x prototype workflow | production delivery or changes to the vendored source |
| `maxilun-blender` | staged Blender scene synthesis, manifold meshes, headless renders, GLB checks | real-time web scenes or game-engine physics |
| `maxilun-growth` | marketing strategy, conversion experiments, pricing, retention, attribution | final copy, campaign artwork, or technical SEO |
| `maxilun-studio` | campaign graphics, offer discovery, client proposals, webinars | product UI or the design system |

## Standalone rule

Never require the orchestrator, a local path, a private tool, or another skill to produce the skill's primary output. If an optional companion is unavailable, use a clearly labeled fallback and preserve evidence quality.

## Routing rule

Choose exactly one primary owner per deliverable. Add a companion only when it contributes a named artifact, decision, or verification step. Do not activate every adjacent skill by default.
