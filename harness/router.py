"""Maxilun Reversibility-Gated Triage & Specialist Router.

Simulates the Master Orchestrator decision logic:
- Type 1 (Irreversible / High-Cost) vs Type 2 (Reversible / Low-Cost) classification
- Single-owner routing across the 31 specialists (32 skills total)
- Conditional companion attachment at hard capability boundaries
- Pre-flight Knowledge Graph inspection recommendation
"""

import re
from dataclasses import dataclass, field
from typing import List

@dataclass
class RoutingDecision:
    prompt: str
    primary_owner: str
    reversibility: str  # "Type 1 (Irreversible)" or "Type 2 (Reversible)"
    decision_type: int  # 1 or 2
    companions: List[str] = field(default_factory=list)
    pre_flight: str = ""
    rationale: str = ""
    is_multi_domain: bool = False
    waves: List[dict] = field(default_factory=list)
    handoff_record: str = ""
    mode: str = "full"  # "lite", "full", "ultra", "terse", "council"

    def summary(self) -> str:
        lines = [
            f"Prompt: \"{self.prompt}\"",
            f"Primary Owner: {self.primary_owner}",
            f"Execution Mode: {self.mode.upper()}",
            f"Reversibility: {self.reversibility}",
            f"Companions: {', '.join(self.companions) if self.companions else 'None (single cohesive owner)'}",
            f"Multi-Domain: {'Yes (Multi-Wave Coordination Required)' if self.is_multi_domain else 'No (Single-Owner Execution)'}",
            f"Pre-flight: {self.pre_flight}",
            f"Rationale: {self.rationale}",
        ]
        if self.waves:
            lines.append("\nOrchestration Waves:")
            for w in self.waves:
                specs = ", ".join(w.get("specialists", []))
                lines.append(f"  - [{w.get('name')}]: {specs} -> {w.get('goal')}")
        if self.handoff_record:
            lines.append(f"\nFormal Handoff Record:\n{self.handoff_record}")
        return "\n".join(lines)


def _words(*terms: str) -> "re.Pattern[str]":
    return re.compile(r"(?<![\w-])(?:" + "|".join(re.escape(t) for t in terms) + r")(?![\w-])")


# Another specialist owns the result even when a word from DOMAIN_ROUTES appears.
_OTHER_OWNER = _words(
    "n8n", "figcraft", "archify", "100x", "diagram", "mermaid", "rust", "android", "ios", "flutter",
    "godot", "unity", "unreal", "game", "blender", "video", "remotion", "poster", "carousel", "proposal",
    "webinar", "copywriting", "mikrotik", "rag", "webhook", "font", "tipografi",
)
_SECURITY = _words(
    "security", "keamanan", "hardening", "oauth", "jwt", "csrf", "xss", "enkripsi", "secret", "totp",
    "login", "sso", "password", "auth", "autentikasi", "otorisasi",
)
_SCREEN = _words(
    "dashboard", "landing page", "website", "halaman", "halaman web", "tampilan", "redesign", "redesain",
    "rombak", "ui", "ux", "hero", "slide", "presentasi",
)
_OPERATE = _words("deploy", "pasang", "setup", "install", "konfigurasi", "hosting", "rilis")
_METRIC = _words("kpi", "oee", "lintas divisi", "metrik bisnis", "business metric", "business metrics")

# (pattern, owner, companions, reference, rationale, first check). First match wins.
DOMAIN_ROUTES = [
    (_words("mail server", "email server", "server email", "server mail", "postfix", "dovecot", "mailcow", "dkim", "dmarc"),
     "maxilun-deploy", ("maxilun-sentinel",), "vps-and-mail-server.md",
     "Self-hosted mail: DNS, TLS, relay policy, and delivery diagnosis.",
     "Confirm outbound port 25, reverse DNS, and existing senders before installing."),
    (_words("opc ua", "opc-ua", "plc", "scada", "iot gateway", "gateway iot", "modbus gateway", "gateway modbus", "aktuator", "actuator"),
     "maxilun-iot", (), "gateway-and-actuation.md",
     "Industrial gateway mapping or actuator commands with a safe state.",
     "Start read-only; confirm register map, units, limits, and safe state."),
    (_words("robot", "robotika", "robotics", "ros 2", "ros2", "slam", "urdf", "nav2", "moveit"),
     "maxilun-iot", (), "robotics-control-and-perception.md",
     "Robot control, navigation, or perception software.",
     "Settle frames, units, timestamps, and QoS before tuning control."),
    (_words("lora", "qlora", "fine-tuning", "fine tuning", "finetuning", "fine-tune", "finetune", "melatih model", "latih model"),
     "maxilun-ai", (), "local-model-training.md",
     "Changing language-model weights with a measured comparison to the base.",
     "Confirm training beats retrieval or prompting for this need; score the base model first."),
    (_words("machine learning", "deep learning", "mlops", "xgboost", "scikit-learn", "pytorch", "tensorflow", "forecasting",
            "anomaly detection", "deteksi anomali", "model registry", "drift model", "model drift"),
     "maxilun-ai", (), "machine-learning-lifecycle.md",
     "Training, evaluating, or operating a model built on project data.",
     "Define the decision, split by time or group, and build a baseline."),
    (_words("9router", "openrouter", "litellm", "ollama", "vllm", "llama.cpp", "gemini api", "vertex ai", "model lokal",
            "local model", "llm gateway", "model gateway", "provider ai"),
     "maxilun-ai", (), "model-gateways-and-local-inference.md",
     "Model provider adapter, gateway, or local inference runtime.",
     "Identify the access path and installed version; name one owner for retries."),
    (_words("runtime agen", "agent runtime", "memori agen", "agent memory", "brain agen", "agent brain", "mcp server", "server mcp",
            "tool calling", "function calling", "orkestrasi agen", "agent orchestration"),
     "maxilun-ai", (), "agent-runtime-and-memory.md",
     "Runtime, memory, or tools of an agent that is part of the product.",
     "Separate policy, memory, planner, runtime, and executor; decide how a timed-out write is reconciled."),
    (_words("vb.net", "vbnet", "winforms", "visual basic"),
     "maxilun-desktop", (), "vbnet-and-legacy-modernization.md",
     "VB.NET desktop maintenance.",
     "Read TargetFramework, platform bitness, and drivers before editing."),
    (re.compile(r"(?:migrasi|modernisasi|migrate|moderni[sz]e|pindah)\b.*\b(?:powerbuilder|aplikasi lama|legacy|foxpro|delphi)\b"),
     "maxilun-desktop", ("maxilun-architect",), "vbnet-and-legacy-modernization.md",
     "Staged replacement of a legacy desktop system.",
     "Capture present behaviour with real examples and name one writer per table."),
    (_words("etl", "elt", "cdc", "data pipeline", "pipeline data", "backfill", "data warehouse", "sinkronisasi database"),
     "maxilun-data", (), "data-pipelines.md",
     "Ingestion, incremental load, backfill, or database sync.",
     "Fix grain, key, cursor, and delete handling before writing the load."),
    (_words("definisi kpi", "rumus kpi", "kpi definition", "rumus oee", "definisi metrik", "metric definition"),
     "maxilun-data", (), "kpi-metric-contracts.md",
     "Business metric definition and reconciliation.",
     "Write formula, grain, period, source, and owner for each metric."),
    (_words("vps", "systemd", "ufw"),
     "maxilun-deploy", (), "vps-and-mail-server.md",
     "Linux host operation for a small team.",
     "Confirm the host, back up its configuration, and keep the SSH session open."),
    (_words("golang", "go service", "service go", "layanan go", "konektor api", "api connector"),
     "maxilun-engineer", (), "go-services-and-api-connectors.md",
     "Go service or third-party API client.",
     "Read go.mod or the provider contract; decide timeout, retry owner, and idempotency."),
    (_words("roadmap", "peta jalan", "sop", "standard operating procedure", "handover", "serah terima"),
     "maxilun-docsmith", (), "roadmap-sop-handover.md",
     "Roadmap, operating procedure, or handover document.",
     "Collect owners, capacity, and fixed dates; mark unknowns instead of inventing them."),
]


def match_domain(p: str):
    """Return the DOMAIN_ROUTES entry that owns the lower-cased request, or None."""
    if _OTHER_OWNER.search(p):
        return None
    for entry in DOMAIN_ROUTES:
        if not entry[0].search(p):
            continue
        owner = entry[1]
        # Mail and host setup mention passwords and hardening routinely; an audit of them does not stay there.
        if _SECURITY.search(p) and (owner != "maxilun-deploy" or "audit" in p):
            return None
        # A screen about robots is still a screen; a website being put on a server is not.
        if _SCREEN.search(p) and not (owner == "maxilun-desktop" or (owner == "maxilun-deploy" and _OPERATE.search(p))):
            return None
        return entry
    return None


class MaxilunRouter:
    """Deterministic routing and decision reversibility classifier."""

    TYPE_1_KEYWORDS = [
        "drop column", "drop table", "migrasi destruktif", "pemecahan service",
        "redesign total dari nol", "greenfield identity", "multi-tenant isolation",
        "breaking change", "kontrak publik baru", "delete production data",
        "split monolith", "schema split"
    ]

    def route(self, prompt: str) -> RoutingDecision:
        p = prompt.lower()

        # 1. Reversibility Triage (Type 1 vs Type 2)
        is_type_1 = any(kw in p for kw in self.TYPE_1_KEYWORDS)
        if is_type_1:
            reversibility = "Type 1 (Irreversible / High-Cost — max 1 batched clarification turn)"
            decision_type = 1
        else:
            reversibility = "Type 2 (Reversible / Low-Cost — execute directly from repo evidence)"
            decision_type = 2

        # 2. Single Cohesive Owner Assignment
        owner = "maxilun-engineer"
        companions = []
        pre_flight = "Inspect callers via callsIn: or read affected file range before modifying."
        rationale = "General production code modification or feature implementation."
        def match_tokens(tokens: List[str]) -> bool:
            for tok in tokens:
                if len(tok) <= 4 and tok.isalpha():
                    if re.search(rf"\b{re.escape(tok)}\b", p):
                        return True
                elif tok in p:
                    return True
            return False

        micro = bool(re.search(r"\b(?:micro[ -]?interactions?|mikro[ -]?interaksi|interaksi mikro)(?:nya)?\b", p))
        hero = bool(re.search(r"\bhero(?:nya)?\b", p))
        ui_review = bool(re.search(r"\b(?:ui[ /]+ux|ai slop|deslop)\b", p))
        auth_surface = bool(re.search(r"\b(?:log[ -]?in|sign[ -]?in|sso|password|kata sandi|halaman masuk|form masuk)\b", p))
        auth_ui = auth_surface and (hero or micro or ui_review or match_tokens([
            "ui", "ux", "halaman", "form", "page", "screen", "tampilan", "desain", "design", "motion", "animasi"
        ]))
        security_work = any(k in p for k in [
            "secure by design", "secure-by-design", "oauth", "jwt", "csrf", "xss", "keamanan", "enkripsi",
            "secret", "totp"
        ]) or bool(re.search(r"\btokens?\b", p))
        if auth_surface:
            security_work |= match_tokens([
                "security", "hardening", "hash", "session", "sesi", "cookie", "backend", "endpoint",
                "otorisasi", "authorization", "autentikasi", "authentication", "api", "rate limit"
            ])
        android_request = any(k in p for k in ["android", "jetpack compose", "kotlin android", "apk"])
        mascot_mentioned = any(k in p for k in ["maskot", "mascot", "karakter", "character"])
        mascot_negated = bool(re.search(
            r"\b(?:tanpa|jangan(?:\s+(?:pakai|gunakan))?|tidak(?:\s+(?:perlu|pakai|gunakan))?|gak(?:\s+(?:perlu|usah|pakai))?|nggak(?:\s+(?:perlu|usah|pakai))?|no|without)\s+(?:a\s+)?(?:maskots?|mascots?|karakter|characters?)\b",
            p,
        ))
        mascot_requested = mascot_mentioned and not mascot_negated
        mascot_skill_named = "maxilun-mascot-ui" in p
        living_screen = not mascot_negated and any(k in p for k in [
            "karakter hidup", "maskot hidup", "living character", "living mascot", "character-led"])
        mascot_requested = mascot_requested or living_screen
        mascot_direction_only = (
            mascot_requested
            and any(k in p for k in [
                "character direction", "page-role matrix", "character system",
                "mascot system", "mascot ui", "desain maskot", "sistem karakter",
                "sistem mascot", "sistem maskot", "pose maskot",
            ])
            and not any(k in p for k in [
                "redesign", "redesain", "rombak", "revamp", "buat aplikasi",
                "bikin aplikasi", "build app", "implement app", "buat ui", "bikin ui",
            ])
        )

        if match_tokens(["hunt", "bug bounty", "pentest", "uji penetrasi", "idor", "attack surface", "poc exploit", "dast", "audit kerentanan", "bounty", "vulnerability hunting", "security gate", "release gate", "gerbang keamanan"]):
            owner = "maxilun-hunt"
            rationale = "Adversarial vulnerability hunting, attack surface verification, and 7-Question Gate proof triage."
            pre_flight = "Check target scope allowlist (zero out-of-scope invariant), non-destructive testing boundaries, and baseline auth sessions."
            if any(k in p for k in ["fix", "perbaiki", "kode"]):
                companions.append("maxilun-engineer")
            elif any(k in p for k in ["defensif", "crypto", "hardening", "dpop"]):
                companions.append("maxilun-sentinel")

        elif match_domain(p):
            _, owner, extra, reference, rationale, first_check = match_domain(p)
            companions.extend(extra)
            pre_flight = f"Read {owner}/references/{reference}. {first_check}"

        elif (
            security_work or (not auth_ui and (auth_surface or "auth" in p))
        ) and not match_tokens(["archify", "diagram", "mermaid", "one-page explainer", "explainer page", "story diagram", "pr walkthrough"]):
            owner = "maxilun-sentinel"
            rationale = "Authentication, authorization, or trust-boundary hardening."
            pre_flight = "Review trust boundaries, secrets storage, and session lifecycles."
            if auth_ui:
                companions.append("maxilun-craft")
                pre_flight += " Review the sign-in surface with maxilun-craft/references/hero-and-feedback.md."
            if any(k in p for k in ["tabel", "skema", "db", "user table"]):
                companions.append("maxilun-data")

        elif match_tokens(["n8n", "n8n workflow", "workflow automation", "automasi n8n", "bikin workflow n8n", "n8n expression", "n8n agent", "integrasi webhook"]) or ("webhook" in p and any(k in p for k in ["workflow", "automasi", "etl", "node"])):
            owner = "maxilun-n8n"
            rationale = "n8n workflow automation, webhook SHA-256 verification, expression hygiene, and ETL integration."
            pre_flight = "Inspect existing workflow JSON schemas and validate HMAC webhook triggers + retry backoff."
            if any(k in p for k in ["hmac", "signature", "keamanan", "secret"]):
                companions.append("maxilun-sentinel")
            if any(k in p for k in ["database", "sql", "postgres", "tabel"]):
                companions.append("maxilun-data")
            if any(k in p for k in ["ai agent", "langchain", "rag"]):
                companions.append("maxilun-ai")

        elif any(k in p for k in ["webhook", "signature", "hmac"]):
            owner = "maxilun-sentinel"
            companions.append("maxilun-data")
            rationale = "Cryptographic webhook signature verification and idempotent payload mutation."
            pre_flight = "Check webhook replay window, raw body HMAC, and database idempotency table."

        elif match_tokens(["100x", "verified prototype", "prototype terverifikasi"]):
            owner = "maxilun-100x"
            rationale = "Vendored 100x workflow: brief to verified, reviewed prototype."
            pre_flight = "Read vendor/100x/skills/<mode>/SKILL.md and check Node >= 22 with the 100x CLI."
            companions.append("maxilun-verify")

        elif match_tokens(["archify", "interactive diagram", "diagram interaktif", "one-page explainer", "explainer page", "story diagram", "pr walkthrough", "architecture diagnosis"]):
            owner = "maxilun-diagrams"
            rationale = "Interactive HTML diagramming, repository code analysis, one-page explainers, story walkthroughs, or PR architecture diffs via vendored Archify engine."
            pre_flight = "Open references/interactive-diagram-engine.md, verify Node >= 18 with node vendor/archify/bin/archify.mjs doctor, and run draft/finalize or code-analysis."
            if any(k in p for k in ["diagnosis", "code analysis", "coupling", "cycle", "drift"]):
                companions.append("maxilun-architect")
            if any(k in p for k in ["fix", "refactor", "perbaiki"]):
                companions.append("maxilun-verify")

        elif match_tokens(["figcraft", "live canvas", "desain kanvas desktop", "kanvas live", "figcraft mcp", "figcraft swarm"]):
            owner = "maxilun-figcraft"
            rationale = "Live desktop vector canvas engineering and Creative Product Hybrid UI design via FigCraft MCP."
            companions.append("maxilun-craft")
            pre_flight = (
                "Verify FigCraft desktop instance is listening on 127.0.0.1:7979 (--control 7979), "
                "probe installed non-default grotesque font via create_node warnings (ban Segoe UI/Arial/Consolas "
                "and editorial serifs on app UI), and design task-first crisp product UI (Master-Detail Workbench for "
                "operational apps, calm flow for mobile) with Origin-derived palette, 1px hairlines + whisper-light "
                "neutral shadows (alpha <= 0.08, zero colored glows), crisp 10-14px operational radii, bare VECTOR "
                "icons (ban CMP-021 pastel icon squares), zero greeting headlines, zero clipped text/rows, and fresh "
                "locale-authentic names (ban #FBF9F5 paper-archive wireframes, default navy+blue Dribbble bubble "
                "clones, robotic 'Contoh Siswa A', and cloned skill-doc examples). Gate finished canvas with "
                "skills/maxilun-figcraft/scripts/canvas_gate.py --strict and 1:1 zoomed screenshots before sign-off."
            )
            if any(k in p for k in ["copy", "teks", "tulisan"]):
                companions.append("maxilun-content")
            if any(k in p for k in ["audit", "qa", "verifikasi"]):
                companions.append("maxilun-verify")

        elif match_tokens(["blender", "bpy", "cycles render", "blender mcp", "headless blender", "blender 5", "manifold mesh", "openpbr", "agx render", "turntable render", "lookdev"]):
            owner = "maxilun-blender"
            rationale = "Deterministic 10-pass Blender 4.2+/5.x 3D synthesis, watertight manifold modeling, and render verification."
            pre_flight = "Inspect target Blender version, active .blend/bpy scripts, and run scripts/scene_gate.py."
            if any(k in p for k in ["three.js", "webgl", "glb", "r3f"]):
                companions.append("maxilun-motion")
            if any(k in p for k in ["video", "mp4", "remotion"]):
                companions.append("maxilun-cinecode")

        elif match_tokens(["sostac", "marketing strategy", "strategi marketing", "gtm launch", "go to market", "pricing tiers", "strategi harga", "conversion rate", "utm tracking", "email funnel", "paid ads", "growth plan"]) or ("cro" in p.split() and any(k in p for k in ["funnel", "landing", "signup", "onboarding", "conversion"])):
            owner = "maxilun-growth"
            rationale = "Evidence-based marketing strategy (SOSTAC), ICP/positioning, CRO experiments, pricing, retention, and attribution."
            pre_flight = "Extract confirmed product facts from docs/PRD.md and routes before sizing acquisition or conversion bottlenecks."
            if any(k in p for k in ["copy", "email", "headline"]):
                companions.append("maxilun-content")
            if any(k in p for k in ["landing", "pricing page", "onboarding"]):
                companions.append("maxilun-craft")

        elif mascot_skill_named or mascot_direction_only:
            owner = "maxilun-mascot-ui"
            rationale = "Original mascot character direction and per-page/state character role matrix for mascot-led Android and web apps."
            companions.extend(["maxilun-craft", "maxilun-mobile"] if android_request or mascot_skill_named else ["maxilun-craft", "maxilun-motion", "maxilun-frontend"])
            pre_flight = "Inspect existing app screens/assets first; define one original character sheet and page-role matrix with state variations and accessibility semantics, then hand off visual system to maxilun-craft and Android engineering to maxilun-mobile."
            if not android_request:
                pre_flight = "Read maxilun-mascot-ui/references/living-character.md; choose an object from the product's own world, write the state-to-mood table, then draw it on assets/living-character.js. Visual system stays with maxilun-craft."

        elif match_tokens(["campaign graphics", "social carousel", "poster layout", "desain poster", "konten sosmed", "multi-platform export", "client proposal", "buat proposal", "proposal proyek", "freelance proposal", "webinar", "buat webinar", "digital product plan", "product discovery"]):
            owner = "maxilun-studio"
            rationale = "Commercial creative production: multi-platform campaign graphics, product/offer discovery, client proposals, and webinars."
            pre_flight = "Check brand tokens/docs, target platform aspect ratios, and validate visual assets with scripts/campaign_qc.py."
            if any(k in p for k in ["carousel", "poster", "banner", "grafis"]):
                companions.append("maxilun-craft")
            if any(k in p for k in ["utm", "launch", "funnel", "pricing"]):
                companions.append("maxilun-growth")

        elif auth_ui or hero or ui_review or micro or any(k in p for k in ["belajar interaktif", "pembelajaran interaktif", "interactive lesson", "landing page", "desain ui", "redesign", "redesain", "rombak", "revamp", "overhaul", "ganti ui", "komponen ui", "sistem desain", "tampilan", "dashboard", "halaman web", "website", "company profile", "portofolio", "portfolio", "logo svg", "brand identity", "ganti tema", "ubah tema", "tema baru"]):
            owner = "maxilun-craft"
            rationale = "Domain-authentic visual design, OKLCH tokens, 6 UI states, or brand assets."
            pre_flight = "Select Archetype from references/design-archetypes.md, select matching design systems from references/design-md/, and verify tokens."
            redesign = match_tokens(["redesign", "redesain", "rombak", "revamp", "overhaul", "desain ulang"])
            local_feedback = micro and not (redesign or hero or ui_review)
            operational = auth_ui or match_tokens(["operasional", "operational", "back office", "back-office",
                                        "data entry", "formulir", "admin", "antrean", "utility"])
            is_website_intent = not auth_ui and (match_tokens(["landing page", "company profile",
                "portofolio", "portfolio"]) or (not operational and match_tokens(["website", "halaman web"])))
            is_ui_intent = auth_ui or hero or ui_review or is_website_intent or any(k in p for k in [
                "belajar interaktif", "pembelajaran interaktif", "interactive lesson", "redesign", "redesain", "rombak", "revamp", "overhaul",
                "ganti ui", "tampilan baru", "ganti tema", "ubah tema",
                "tema baru", "desain ulang", "buat ui", "bikin ui",
                "buat halaman", "bikin halaman", "dashboard baru"
            ])
            no_motion = re.search(
                r"\b(?:tanpa|tidak perlu|jangan(?: pakai| gunakan)?|no|without|disable) "
                r"(?:animasi|animations?|motion|micro[ -]?interactions?)(?:nya)?\b", p)
            wants_scroll = bool(re.search(
                r"scrolltrigger|(?:animasi|motion|animated|parallax) scroll|scroll[ -](?:reveal|animat|motion|parallax|driven)", p))
            wants_motion = not no_motion and (micro or wants_scroll or match_tokens([
                "3d", "three.js", "r3f", "webgl", "motion", "animasi", "animation",
                "gsap", "lebih hidup", "interactive", "interaktif"
            ]))
            if "showcase" in p:
                register = "showcase"
            elif operational:
                register = "utility"
            elif is_website_intent or redesign or (is_ui_intent and not (local_feedback or ui_review)):
                register = "showcase"
            else:
                register = None
            if is_ui_intent or wants_motion or match_tokens(["next.js", "nextjs", "react", "app router", "rsc", "server action", "html", "css", "web"]):
                companions.append("maxilun-frontend")
            if android_request:
                companions.append("maxilun-mobile")
                if mascot_requested:
                    companions.append("maxilun-mascot-ui")
            elif mascot_requested:
                companions.append("maxilun-mascot-ui")
                pre_flight += " Load maxilun-mascot-ui/references/living-character.md: the character comes from the product's own world and reacts to its data."
            if local_feedback:
                pre_flight = "Keep the existing layout, tokens and register."
            if wants_motion:
                companions.append("maxilun-motion")
                if micro or match_tokens(["interactive", "interaktif"]):
                    pre_flight += " Follow maxilun-motion/references/hands-on-interaction.md: a working task first, a consequence while moving, one meaning per micro-interaction."
                pre_flight += " Test interruption, keyboard, touch and reduced motion with maxilun-motion/references/interaction-proof.md."
            if is_ui_intent or wants_motion:
                companions.append("maxilun-verify")
            if auth_ui:
                companions.append("maxilun-sentinel")
                pre_flight += " Preserve the authentication contract and verify visible control states."
            if hero or auth_ui or ui_review or is_website_intent:
                pre_flight += " Inspect the actual first viewport and replay interactions per maxilun-craft/references/hero-and-feedback.md."
            if is_website_intent and not local_feedback:
                pre_flight += " Open references/creative-website-craft.md and references/hero-section-archetypes.md. For missing original art, use a consistent asset brief with scripts/generate_assets.py."
            elif is_ui_intent and not (local_feedback or auth_ui or hero) and (redesign or not ui_review):
                pre_flight += " Compare workflow layouts in references/creative-dashboard-archetypes.md against real content and recovery paths."
            if redesign:
                pre_flight += " Enforce Redesign != Reskin (SYS-004). Compare BEFORE -> AFTER topology and change >=2 structural layout primitives per redesigned page."
            if no_motion:
                pre_flight += " Keep feedback static and immediately visible."
            if is_ui_intent or wants_motion:
                flags = f" --register {register}" if register else ""
                if wants_motion and (not local_feedback or wants_scroll):
                    flags += " --require-motion"
                if wants_motion and wants_scroll:
                    pre_flight += " Load maxilun-motion/references/scroll-spines-and-transitions.md."
                    flags += " --require-scroll"
                pre_flight += f" Gate with slopscan.py{flags}, then design_engine.py gate on the rendered page."

        elif any(k in p for k in ["app router", "rsc", "server component", "server action", "next.js", "nextjs", "hydration", "flight"]):
            if any(k in p for k in ["halaman", "landing", "tampilan", "ui", "dashboard", "web", "desain"]):
                owner = "maxilun-craft"
                companions.append("maxilun-frontend")
                rationale = "Domain-authentic visual design grounded in design-md/ with Next.js App Router wiring."
                pre_flight = "Select 1-2 matching design systems from references/design-md/ and verify App Router topology."
            else:
                owner = "maxilun-frontend"
                rationale = "Next.js 15 App Router topology, RSC vs Client boundaries, or Server Actions."
                pre_flight = "Check existing app/ directory layout and 'use client' leaf boundary placement."
        elif match_tokens(["port to rust", "migrasi ke rust", "rewrite in rust", "rust migration", "rust cli", "rust port", "migrasi rust"]) or bool(re.search(r"\b(?:port|migrasi|migrate|rewrite)\b.*\brust\b|\brust\b.*\b(?:cli|migration|port)\b", p)):
            owner = "maxilun-engineer"
            rationale = "Polyglot-to-Rust incremental porting, multicore loop batching, whole-app migration, or spec-first Rust CLI."
            pre_flight = "Profile workload or capture golden cases.jsonl, read references/rust-polyglot-traps.md, and verify with scripts/rust_port_gate.py."
            companions.append("maxilun-verify")

        elif match_tokens(["powerbuilder", "datawindow", "powerscript", "sqlca", "aplikasi desktop", "windows desktop", "win32", "wpf", "winui", "macos desktop", "appkit", "qt", "tauri", "desktop app"]):
            owner = "maxilun-desktop"
            rationale = "Desktop application engineering (Win32, WPF, AppKit, Qt) or PowerBuilder enterprise systems."
            pre_flight = "Check UI thread message loop separation and verify database transaction or native window handle balance."
            if any(k in p for k in ["tabel", "skema", "database", "query"]):
                companions.append("maxilun-data")

        elif match_tokens(["android", "ios", "flutter", "react native", "swiftui", "jetpack compose", "kotlin mobile", "swift mobile", "kmp", "mobile app", "aplikasi mobile", "apk", "ipa", "xcode", "gradle android"]):
            owner = "maxilun-mobile"
            rationale = "Native Android/iOS or cross-platform mobile application development."
            pre_flight = "Check thread isolation (MainActor / Dispatchers.IO) and verify touch ergonomics & lifecycle memory bounds."
            if android_request and mascot_requested:
                companions.append("maxilun-mascot-ui")
                pre_flight += " Load maxilun-mascot-ui for original character direction and the per-page role matrix; maxilun-craft owns the visual system and maxilun-mobile owns implementation."

        elif match_tokens(["iot", "embedded", "esp32", "esp8266", "arduino", "stm32", "raspberry pi", "pico", "micropython", "firmware", "freertos", "modbus", "ble", "sensor", "gpio", "i2c", "spi", "uart"]):
            owner = "maxilun-iot"
            rationale = "Embedded systems, microcontroller firmware, hardware buses, and IoT telemetry."
            pre_flight = "Audit ISR memory allocations (zero-heap rule), task stack sizes, and watchdog feeding invariants."

        elif match_tokens(["mikrotik", "routeros", "jaringan", "firewall", "wireguard", "vlan", "routing", "bandwidth", "queue tree", "winbox", "nftables", "bgp", "ospf", "switch", "iproute2"]):
            owner = "maxilun-network"
            rationale = "Network engineering, MikroTik RouterOS automation, Linux networking, and firewall routing policies."
            pre_flight = "Inspect default-drop firewall policy, interface lists, and verify routing table convergence."

        elif match_tokens(["rag", "retrieval augmented", "vector search", "embedding", "embeddings", "prompt eval", "context caching", "llm app", "rerank", "chunking", "vector database", "pgvector", "qdrant"]):
            owner = "maxilun-ai"
            rationale = "AI & LLM engineering, deterministic RAG retrieval, prompt evals, or context caching."
            pre_flight = "Inspect document chunking boundaries, hybrid search weights, and prompt regression rubrics."
            if any(k in p for k in ["tabel", "skema", "db", "pgvector"]):
                companions.append("maxilun-data")

        elif match_tokens(["game dev", "game engine", "godot", "unreal engine", "unreal", "unity", "gdd", "game design", "gameplay", "gdscript", "game ability system", "game studio", "game physics", "shader game", "bikin game"]):
            owner = "maxilun-game"
            rationale = "Game studio systems, multi-engine architecture (Unreal, Unity, Godot), gameplay code, and GDD design."
            pre_flight = "Inspect engine project files (.uproject, Assets/, project.godot) and verify target frame rate & physics tick budget."
            if any(k in p for k in ["ui", "hud", "tampilan", "desain"]):
                companions.append("maxilun-craft")
            elif any(k in p for k in ["kamera", "animasi", "partikel", "3d"]):
                companions.append("maxilun-motion")
        elif any(k in p for k in ["skema", "tabel", "database", "migrasi", "index", "query plan", "rls", "postgres", "sql", "explain"]):
            owner = "maxilun-data"
            rationale = "Physical schema modeling, expand-contract migrations, indexing, or RLS isolation."
            pre_flight = "Check existing ORM models, migration lockfiles, and EXPLAIN query plan."

        elif any(k in p for k in ["diagram", "sequence diagram", "er diagram", "erd diagram", "class diagram", "timeline diagram", "waterfall diagram", "dataflow diagram", "data flow diagram", "mermaid"]):
            owner = "maxilun-diagrams"
            rationale = "Structural architecture, workflow, sequence, ERD, lifecycle, or interactive HTML diagram authoring."
            pre_flight = "Extract confirmed entities and relationships from codebase or schema; use Mermaid for Markdown docs or vendor/archify/bin/archify.mjs (references/interactive-diagram-engine.md) for interactive HTML."
            if any(k in p for k in ["oauth", "auth", "jwt", "csrf", "keamanan", "security"]):
                companions.append("maxilun-sentinel")

        elif any(k in p for k in ["root cause", "kenapa lambat", "memory leak", "audit kode", "diagnosis", "profiling"]):
            owner = "maxilun-insight"
            rationale = "Diagnostic symptom tracing and blast-radius investigation before writing fixes."
            pre_flight = "Run Knowledge Graph query callsIn: to map callers of the failing codepath."

        elif any(k in p for k in ["arsitektur", "microservice", "batas modul", "adr", "migration plan", "system design"]):
            owner = "maxilun-architect"
            rationale = "Module boundary definition, cross-service contracts, or architecture decision records."
            pre_flight = "Evaluate bounded contexts, deep module seams, and failure mode invariants."

        elif any(k in p for k in ["video", "remotion", "mp4", "webm", "render video"]):
            owner = "maxilun-cinecode"
            companions.append("maxilun-motion")
            rationale = "Programmatic React/Remotion video compilation to MP4/WebM."
            pre_flight = "Verify frame-indexed composition math (useCurrentFrame) and FFmpeg availability."

        elif match_tokens(["3d", "three.js", "webgl", "motion", "animasi", "pegas", "r3f", "react three fiber", "gsap", "scrolltrigger", "framer motion", "lottie", "blender", "gltf", "spline", "rive"]):
            owner = "maxilun-motion"
            rationale = "Interactive web motion, analytical springs, or 3D WebGL scenes."
            pre_flight = "Check spring physics parameters (stiffness, damping), WebGL budgets (draw calls <= 100, tris <= 100k), and reduced-motion fallback."
            if any(k in p for k in ["ui", "halaman", "landing", "komponen", "web", "react", "next.js", "nextjs"]):
                companions.append("maxilun-frontend")
                companions.append("maxilun-verify")

        elif any(k in p for k in ["copywriting", "microcopy", "naskah", "copy produk"]):
            owner = "maxilun-content"
            rationale = "Product UI microcopy, terminology inventory, or cinematic video scripts."
            pre_flight = "Audit existing domain nouns, action-specific button verbs, and brand tone."

        elif any(k in p for k in ["seo", "sitemap", "json-ld", "canonical", "core web vitals"]):
            owner = "maxilun-seo-audit"
            rationale = "Technical SEO crawlability, canonical link hygiene, or JSON-LD structured data."
            pre_flight = "Inspect robot.txt, sitemap indices, and head metadata serialization."

        elif any(k in p for k in ["init docs", "scaffold project", "scaffold docs", "buat prd awal", "bootstrap context"]):
            owner = "maxilun-scaffold"
            rationale = "Bootstrapping initial project context documents in docs/ from codebase evidence."
            pre_flight = "Inspect package.json, schema files, and existing folder structure."

        elif any(k in p for k in ["rfc", "openapi", "runbook", "llms.txt", "tulis spesifikasi"]):
            owner = "maxilun-docsmith"
            rationale = "In-depth engineering RFC, OpenAPI 3.1 contract, production runbook, or llms.txt."
            pre_flight = "Read OpenAPI templates and align API payload schemas with data models."

        elif any(k in p for k in ["audit ui accessibility", "accessibility audit", "audit aksesibilitas", "jalankan tes", "typecheck", "cek build", "uji regresi", "lint kode"]):
            owner = "maxilun-verify"
            rationale = "Quality assurance, typechecking, build gates, and factual verification reporting."
            pre_flight = "Check package.json scripts / Makefile to find repository native test runner."

        elif any(k in p for k in ["ci/cd", "docker", "pipeline", "deploy", "ssl", "kubernetes"]):
            owner = "maxilun-deploy"
            rationale = "CI/CD automation, container hardening, zero-downtime release, or observability."
            pre_flight = "Check runtime environment variables, lockfiles, and hosting target topology."

        elif any(k in p for k in ["petakan kode", "cari simbol", "siapa panggil", "blast radius", "knowledge graph"]):
            owner = "maxilun-knowledge-graph"
            rationale = "Codebase symbol lookup, call hierarchy mapping, or dependency graph generation."
            pre_flight = "Query maxilun-out/graph.json cache or run python cli.py scan."

        if owner == "maxilun-craft" and _METRIC.search(p) and "maxilun-data" not in companions:
            companions.insert(0, "maxilun-data")
            pre_flight += " Define each metric first with maxilun-data/references/kpi-metric-contracts.md."

        # Council Mode Detection
        fullstack = bool(re.search(r"\bfull[ -]?stack\b", p)) or ("frontend" in p and "backend" in p)
        if fullstack:
            for skill in ("maxilun-frontend", "maxilun-engineer"):
                if skill != owner and skill not in companions:
                    companions.append(skill)
        explicit = bool(re.search(r"\brapat\b", p)) or match_tokens(["council", "roundtable", "diskusi", "rembug", "openbot", "ngobrol", "musyawarah", "dewan agent"])
        redesign = match_tokens(["redesign", "redesain", "desain ulang", "rombak tampilan"])
        is_council = explicit or is_type_1 or fullstack or redesign
        mode = "council" if is_council else "full"
        if is_council:
            if not is_type_1:
                reversibility = "Type 2 (Reversible / Low-Cost — await ACC before edits)"
            if explicit and owner == "maxilun-craft":
                for c in ["maxilun-frontend", "maxilun-motion", "maxilun-architect", "maxilun-verify"]:
                    if c not in companions:
                        companions.append(c)
                rationale = "Multi-agent council deliberation for collaborative UI/UX, 3D motion, and architectural synthesis."
            pre_flight = "Convene relevant specialists and await user ACC before edits. " + pre_flight

        # 3. Wave Coordination Decomposition (Maxilun Section 4)
        is_ui_intent = any(k in p for k in [
            "redesign", "redesain", "rombak", "overhaul", "revamp",
            "ganti tema", "ubah tema", "tema baru", "desain ulang",
            "tampilan baru", "bikin ui", "buat ui", "ganti ui", "landing page",
            "buat halaman", "bikin halaman", "dashboard baru"
        ])
        is_multi = len(companions) > 0 or is_ui_intent or is_council or any(k in p for k in ["lengkap", "fullstack", "end-to-end", "dan test", "beserta ui", "arsitektur"])
        waves = []
        if is_multi:
            w1_candidates = ("maxilun-architect", "maxilun-craft", "maxilun-figcraft", "maxilun-hunt", "maxilun-data", "maxilun-sentinel", "maxilun-scaffold", "maxilun-network", "maxilun-knowledge-graph", "maxilun-insight", "maxilun-docsmith", "maxilun-seo-audit")
            w1_specs = [owner] if owner in w1_candidates else []
            for c in companions:
                if c in w1_candidates and c not in w1_specs:
                    w1_specs.append(c)
            if not w1_specs:
                w1_specs = [owner]

            w2_candidates = ("maxilun-engineer", "maxilun-frontend", "maxilun-craft", "maxilun-figcraft", "maxilun-n8n", "maxilun-motion", "maxilun-cinecode", "maxilun-content", "maxilun-desktop", "maxilun-mobile", "maxilun-iot", "maxilun-ai", "maxilun-game", "maxilun-data", "maxilun-sentinel", "maxilun-diagrams", "maxilun-network", "maxilun-deploy")
            w2_specs = ["maxilun-frontend", "maxilun-engineer"] if fullstack else []
            for s in [owner] + companions:
                if s in w2_candidates and s not in w2_specs:
                    w2_specs.append(s)
            if not w2_specs:
                w2_specs = [owner if owner in ("maxilun-verify", "maxilun-hunt") else "maxilun-engineer"]

            w3_specs = ["maxilun-verify"]
            if any(s in ("maxilun-craft", "maxilun-frontend", "maxilun-motion") for s in [owner] + companions):
                w3_specs.append("maxilun-craft")
            if "maxilun-hunt" in [owner] + companions:
                w3_specs.append("maxilun-hunt")

            if is_council:
                w1_specs = list(dict.fromkeys([owner, "maxilun-architect", *w1_specs, *companions]))
            w1_name = "Wave 1: Multi-Agent Council & Consensus Blueprint" if is_council else "Wave 1: Contracts & Design"
            w1_goal = "Deliberate in character, debate tradeoffs, formulate blueprint & await user ACC before coding" if is_council else "Define schemas, API boundaries, or visual tokens"
            waves = [
                {"wave": 1, "name": w1_name, "specialists": w1_specs[:3], "goal": w1_goal},
                {"wave": 2, "name": "Wave 2: Implementation", "specialists": w2_specs[:3], "goal": "Consume contracts to write convergent production code"},
                {"wave": 3, "name": "Wave 3: Verification & Proof", "specialists": w3_specs[:3], "goal": "Execute test suite, typecheck, slopscan, and runtime proof"}
            ]
        else:
            waves = [
                {"wave": 1, "name": "Direct Execution", "specialists": [owner], "goal": "Execute single-surface change"},
                {"wave": 2, "name": "Verification Proof", "specialists": ["maxilun-verify"], "goal": "Validate build & exit code 0"}
            ]

        # 4. Standard Handoff Record (Maxilun Section 5)
        handoff_record = f"""Owner: {owner}
Planned artifacts: {owner} contract deliverables
Verification: NOT_RUN
Next: {', '.join(companions) if companions else 'maxilun-verify'}
Residual risks: Disclose operational or runtime boundary limits explicitly"""

        return RoutingDecision(
            prompt=prompt,
            primary_owner=owner,
            reversibility=reversibility,
            decision_type=decision_type,
            companions=companions,
            pre_flight=pre_flight,
            rationale=rationale,
            is_multi_domain=is_multi,
            waves=waves,
            handoff_record=handoff_record,
            mode=mode
        )
