# Routing Detail: Agent Personas and Disambiguation

Loaded by `../SKILL.md` §2 when dispatching agents or when two specialists both seem to fit.

## 1. Agent Personas (21)

Skills hold the knowledge; agents (`agents/<name>.md`, installed next to the skills) are the dispatchable workers that load them. Dispatch an agent by name; give it the skills listed here. The first skill in each row is a candidate, not an automatic preload. Only the agent's frontmatter `skills:` (its primary skill) is preloaded; the rest sit under `skills-on-demand:` and are opened only when the task enters that domain, which keeps each agent's starting context small.

| Agent | Loads skills | Edits |
|---|---|---|
| `maxilun-orchestrator` | `maxilun` | No (plans for the caller to dispatch) |
| `maxilun-scout` | `maxilun-knowledge-graph`, `maxilun-insight`, `maxilun-seo-audit` | No |
| `maxilun-planner` | `maxilun-scaffold`, `maxilun-docsmith` | Docs only |
| `maxilun-architect` | `maxilun-architect`, `maxilun-data`, `maxilun-sentinel`, `maxilun-docsmith`, `maxilun-scaffold`, `maxilun-ai` | Contracts, ADRs |
| `maxilun-ui-designer` | `maxilun-craft`, `maxilun-mascot-ui` | Yes |
| `maxilun-ui-motion` | `maxilun-motion`, `maxilun-blender` | Yes |
| `maxilun-studio` | `maxilun-craft`, `maxilun-motion`, `maxilun-cinecode`, `maxilun-diagrams`, `maxilun-content`, `maxilun-studio`, `maxilun-growth` | Yes |
| `maxilun-coder-frontend` | `maxilun-frontend`, `maxilun-craft`, `maxilun-engineer` | Yes |
| `maxilun-coder-backend` | `maxilun-engineer`, `maxilun-data`, `maxilun-ai`, `maxilun-sentinel` | Yes |
| `maxilun-coder-mobile` | `maxilun-mobile`, `maxilun-engineer` | Yes |
| `maxilun-coder-systems` | `maxilun-desktop`, `maxilun-iot`, `maxilun-network` | Yes |
| `maxilun-maker` | `maxilun-engineer`, `maxilun-frontend`, `maxilun-desktop`, `maxilun-mobile`, `maxilun-iot`, `maxilun-network`, `maxilun-game`, `maxilun-100x` | Yes |
| `maxilun-verifier` | `maxilun-verify`, `maxilun-deploy`, `maxilun-craft`, `maxilun-cinecode` | No (runs proof) |
| `maxilun-ui-reviewer` | `maxilun-craft`, `maxilun-verify` | No |
| `maxilun-security-auditor` | `maxilun-hunt`, `maxilun-sentinel` | No |
| `maxilun-figcraft` | `maxilun-figcraft`, `maxilun-craft` | Yes |
| `maxilun-automator` | `maxilun-n8n`, `maxilun-engineer`, `maxilun-deploy`, `maxilun-sentinel` | Yes |
| `maxilun-coder-ai` | `maxilun-ai`, `maxilun-engineer`, `maxilun-sentinel` | Yes |
| `maxilun-data-engineer` | `maxilun-data`, `maxilun-engineer`, `maxilun-sentinel` | Yes |
| `maxilun-devops` | `maxilun-deploy`, `maxilun-network`, `maxilun-sentinel` | Yes |
| `maxilun-docsmith` | `maxilun-docsmith`, `maxilun-scaffold`, `maxilun-architect` | Docs, specs |

## 2. Fast Disambiguation

- `craft` vs `frontend`: anything that produces or changes what a person sees involves `maxilun-craft` for structure, type, colour, and states. `frontend` handles RSC boundaries, caching, and Server Actions only.
- `motion` vs `craft` vs `cinecode`: interactive web experiences and 3D/WebGL are led by `motion`; interface design, component systems, and UI micro-motion by `craft`; rendered MP4/WebM files by `cinecode`.
- `craft` vs `content`: `craft` owns interface words (labels, buttons, empty states); `content` supplies long copy and brand voice.
- `scaffold` vs `docsmith`: `scaffold` initializes a new project's `docs/` foundation; `docsmith` writes deep per-feature specifications (PRD/RFC, OpenAPI 3.1, ADR, runbook, `llms.txt`).
- `frontend` vs `desktop` vs `mobile`: `frontend` owns the web browser (RSC, App Router); `desktop` owns native OS windowing, C++ Qt, and PowerBuilder; `mobile` owns native Android/iOS, touch-screen lifecycle, and offline store sync.
- `iot` vs `network`: `iot` owns microcontroller firmware, peripheral pins, and sensors; `network` owns MikroTik routers, firewalls, BGP/OSPF routing, and VLAN switching.
- `ai` vs `data`: `ai` owns RAG retrieval pipelines, semantic chunking, prompt evals, context caching, product agents, and trained models; `data` owns relational physical schema, expand-contract migrations, indexing, RLS, and the pipelines that feed training or reports.
- `ai` vs `maxilun`: an agent that is part of the user's product belongs to `ai`; how Maxilun's own agents cooperate belongs to `maxilun`.
- `data` vs `craft` vs `docsmith` on KPIs: `data` defines the metric, `craft` designs the dashboard, `docsmith` writes the report.
- `iot` vs `ai` on robots: `iot` owns control, ROS 2, and the perception pipeline; `ai` owns training the model it runs.
- `desktop` vs `architect` on legacy systems: `desktop` owns behaviour capture and the staged move; `architect` joins when service boundaries or public contracts change.
- `deploy` vs `network`: `deploy` owns the host, its services, and mail; `network` owns routers, VPN, and routing between sites.
- `game` vs `motion` vs `craft`: `game` owns gameplay logic, runtime physics simulation, authoritative netcode, engine shaders, and the GDD; `motion` owns interactive web choreography and WebGL scenes; `craft` leads HUD design, interface layout, and visual tokens.
- `blender` vs `motion` vs `game`: `blender` owns staged offline/headless Blender 4.2+/5.x scene synthesis, manifold mesh lookdev, Cycles/EEVEE renders, and GLB export verification; `motion` owns real-time browser WebGL/Three.js scenes; `game` owns real-time game-engine gameplay and physics.
- `growth` vs `content` vs `studio` vs `seo-audit`: `growth` owns marketing strategy (SOSTAC), CRO experiments, pricing tiers, retention loops, and UTM attribution; `content` owns final copywriting and narration voice; `studio` owns multi-platform campaign graphics, product discovery packaging, client proposals, and webinar packs; `seo-audit` owns technical crawl/index/schema SEO.
- `sentinel` vs `hunt`: `sentinel` owns application defence, cryptography, auth/DPoP hardening, and defensive OWASP controls; `hunt` owns proving offensive scenarios from the attacker's view, attack-surface mapping, 7-Question Gate validation, and reproducible evidence bundles.
