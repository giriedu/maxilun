# Maxilun Routing Matrix

Use this matrix to assign **one cohesive primary owner** per deliverable and prevent both trigger collisions and over-routing fragmentation. Attach companions **only** when crossing a hard capability boundary — never activate every adjacent skill by default.

| Request | Primary Owner | Conditional Companions (Only When Needed) | Do Not Activate as Primary |
|---|---|---|---|
| Add a login / auth / webhook endpoint | `maxilun-sentinel` | `maxilun-data` (if schema changes), `maxilun-verify` | `maxilun-content`, `maxilun-craft` |
| Add, build, or refactor a web page / landing page / UI | `maxilun-craft` (visual lead) | `maxilun-frontend` (Next.js RSC/Actions runtime), `maxilun-verify` | `maxilun-engineer` as sole UI designer |
| Create a landing page or product UI | `maxilun-craft` | `maxilun-content` (only for dedicated campaign copy), `maxilun-frontend` (if Next.js RSC wiring needed) | `maxilun-docsmith`, `maxilun-engineer` |
| Redesign generic UI/UX ("ganti UI/UX") | `maxilun-craft` | `maxilun-verify` (`slopscan.py` gate, 320/360/768/1440px viewport & a11y proof) | `maxilun-engineer` as design owner |
| Compare UI variants or stress-test content and states | `maxilun-craft` | `maxilun-frontend` (deterministic runtime states), `maxilun-verify` (interaction/a11y/regression evidence) | `maxilun-engineer` as sole visual reviewer |
| Define an Android mascot character direction and page-role matrix | `maxilun-mascot-ui` | `maxilun-craft` (visual integration), `maxilun-mobile` (implementation), only when the deliverable needs those handoffs | `maxilun-mobile` as character-design owner |
| Build or redesign an Android app with a requested mascot | `maxilun-craft` (visual redesign) / `maxilun-mobile` (native feature implementation) | `maxilun-mascot-ui` only for the requested recurring character system; pair craft/mobile when the task includes both design and code | `maxilun-mascot-ui` as app implementation owner |
| Review or refine interface transitions and motion behavior | `maxilun-motion` | `maxilun-craft` (static visual system), `maxilun-frontend` (framework lifecycle), `maxilun-verify` (measured performance/regression) | `maxilun-craft` as motion runtime owner |
| Define visual identity, SVG logo, or Brand PDF | `maxilun-craft` | `maxilun-motion` (animated SVG), `maxilun-cinecode` (`<LogoReveal>` MP4/WebM) | `maxilun-frontend` |
| Investigate a slow page, leak, or outage | `maxilun-insight` | `maxilun-knowledge-graph` (caller radius), then `maxilun-engineer` or `maxilun-data` for the fix | `maxilun-verify` as diagnosis owner |
| Design system boundaries or migration plan | `maxilun-architect` | `maxilun-knowledge-graph` (blast radius), `maxilun-data` (expand-contract), `maxilun-sentinel` (STRIDE) | `maxilun-diagrams` as decision owner |
| Create an architecture / sequence / ER diagram | `maxilun-diagrams` | `maxilun-architect` only when structural decisions do not exist yet | `maxilun-engineer` |
| Write an OpenAPI spec, ADR, runbook, or Feature RFC | `maxilun-docsmith` | `maxilun-architect` (missing system contract), `maxilun-craft` (only if spec defines UI screens) | `maxilun-content`, `maxilun-scaffold` |
| Bootstrap initial project context in `docs/` | `maxilun-scaffold` | `maxilun-craft` (only when project includes a user interface) | `maxilun-docsmith` as bootstrap owner |
| Build an interactive motion or 3D WebGL experience | `maxilun-motion` | `maxilun-craft` (visual tokens), `maxilun-frontend` (React lifecycle) | `maxilun-cinecode` |
| Render a programmatic MP4, WebM, or GIF | `maxilun-cinecode` | `maxilun-motion` (choreography), `maxilun-content` (beat script, full productions only) | `maxilun-craft` as render owner |
| Develop desktop app (Win32/WPF/Qt) or PowerBuilder DataWindow | `maxilun-desktop` | `maxilun-data` (if DB query changes), `maxilun-verify` (native test) | `maxilun-frontend` as desktop owner |
| Develop native mobile app (Android/iOS) or Flutter/React Native | `maxilun-mobile` | `maxilun-sentinel` (biometric/keychain), `maxilun-verify` (mobile test) | `maxilun-frontend` as mobile owner |
| Build embedded firmware, ESP32, sensors, or IoT telemetry | `maxilun-iot` | `maxilun-network` (broker/subnet routing), `maxilun-sentinel` (mTLS/secure boot) | `maxilun-engineer` as firmware owner |
| Configure MikroTik RouterOS, Linux networking, or WireGuard | `maxilun-network` | `maxilun-deploy` (server gateway), `maxilun-sentinel` (firewall hardening) | `maxilun-engineer` as network owner |
| Build RAG pipeline, hybrid vector search, or prompt regression evals | `maxilun-ai` | `maxilun-data` (vector index storage), `maxilun-verify` (eval suites) | `maxilun-engineer` as RAG owner |
| Build game mechanics, multi-engine architecture (Unreal/Unity/Godot), or GDD | `maxilun-game` | `maxilun-craft` (UI/HUD art direction), `maxilun-motion` (camera/VFX), `maxilun-verify` (engine test runner) | `maxilun-engineer` as game engine owner |
| Hunt vulnerabilities, pentest, or verify IDOR/BOLA/SSRF | `maxilun-hunt` | `maxilun-sentinel` (threat posture), `maxilun-engineer` (remediation), `maxilun-verify` (security regression test) | `maxilun-insight` as adversarial hunt owner |
| Audit technical SEO, metadata, sitemap, structured data, or ranking drop | `maxilun-seo-audit` | `maxilun-frontend` (metadata/rendering fix), `maxilun-content` (copy rewrite) | `maxilun-content` as audit owner |
| Design and automate n8n workflows, webhooks, or ETL pipelines | `maxilun-n8n` | `maxilun-deploy` (queue mode), `maxilun-sentinel` (HMAC security), `maxilun-engineer` (glue-code) | `maxilun-engineer` as n8n workflow owner |
| Design UI layout or vector components on FigCraft Live Canvas | `maxilun-figcraft` | `maxilun-craft` (visual tokens), `maxilun-content` (copy slots), `maxilun-verify` (screenshot QA) | `maxilun-frontend` as canvas owner |
| Build a product agent, its memory, or an MCP server | `maxilun-ai` | `maxilun-sentinel` (tool permissions) | `maxilun` (it coordinates Maxilun's own agents) |
| Connect 9Router, OpenRouter, Gemini, or a local model | `maxilun-ai` | `maxilun-deploy` (exposed host) | `maxilun-network` |
| Train, evaluate, fine-tune, or operate a model | `maxilun-ai` | `maxilun-data` (feature pipeline) | `maxilun-engineer` |
| Build ETL, CDC, backfill, or database sync | `maxilun-data` | `maxilun-n8n` (only when the flow lives in n8n) | `maxilun-deploy` |
| Define KPIs, or show them on a dashboard | `maxilun-data` for the definition, `maxilun-craft` for the dashboard | each other | `maxilun-docsmith` unless a written report is the result |
| Maintain VB.NET, or replace a legacy desktop system | `maxilun-desktop` | `maxilun-architect` (service split), `maxilun-data` (schema) | `maxilun-engineer` |
| PLC, OPC UA, actuators, or robots | `maxilun-iot` | `maxilun-ai` (training the perception model) | `maxilun-network` |
| Operate a VPS or a mail server | `maxilun-deploy` | `maxilun-sentinel` (exposure) | `maxilun-network` |
| Write a Go service or a third-party API client | `maxilun-engineer` | `maxilun-sentinel` (OAuth, signatures) | `maxilun-architect` |
| Write a roadmap, SOP, or handover | `maxilun-docsmith` | `maxilun-architect` (technical phases) | `maxilun-scaffold` |

## Handoff Record

Keep cross-skill handoffs factual and free of ceremonial banners:

```text
Owner: <skill>
Artifacts: <changed files:lines, contract, or decision>
Verification: <command + exit code/output, or [UNVERIFIED] + reason>
Next: <companion skill if a hard boundary remains, otherwise done>
Residual risks: <concrete open risks, if any>
```
