#!/usr/bin/env python3
"""Maxilun Harness CLI — Complete Agent Runtime & Governance Center.

Usage:
    python -m harness chat
    python -m harness run "<task prompt>"
    python -m harness meeting "<agenda>" --with architect,coder-backend [--rounds 2]
    python -m harness skills
    python -m harness dashboard [--open]
    python -m harness check [<path> | -]
    python -m harness route "<prompt>"
    python -m harness bench [--json] [--view] [-o <report.json>]
    python -m harness eval [--model <model>] [--endpoint <url>] [--api-key <key>]
    python -m harness verify-code <path>
    python -m harness install-hook
    python -m harness uninstall-hook
    python -m harness generate-ci
"""

import argparse
import sys
import os
import json
import webbrowser
from pathlib import Path

if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure") and not getattr(_stream, "closed", False):
            _stream.reconfigure(encoding="utf-8", errors="replace")

# Add repo root to sys.path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from harness.purity_validator import PurityValidator
from harness.router import MaxilunRouter
from harness.benchmarks import BenchmarkRunner
from harness.ast_inspector import ASTInspector
from harness.sandbox_runner import SandboxRunner
from harness.live_evaluator import LiveModelEvaluator
from harness.hook_installer import HookInstaller
from harness.dashboard import DashboardGenerator
from harness.engine.skills_loader import SkillsLoader
from harness.engine.provider import UniversalProvider
from harness.engine.agent_loop import MaxilunAgentLoop, AGENT_SKILL_MAP, _normalize_agent
from harness.engine.context import SessionContext


ORCHESTRATOR = "maxilun-orchestrator"
# Coordination tools exist only on top-level loops; persona files cannot grant them.
COORDINATION_TOOLS = {"delegate_task", "convene_meeting"}


def _provider(args) -> UniversalProvider:
    return UniversalProvider(provider=args.provider, endpoint=args.endpoint, api_key=args.api_key, model=args.model)


def _persona_loop(args, agent_name: str = ORCHESTRATOR, verbose: bool = True) -> MaxilunAgentLoop:
    """Builds a top-level loop limited to the persona's declared tools."""
    loop = MaxilunAgentLoop(provider=_provider(args), max_turns=getattr(args, "max_turns", 10),
                            verbose=verbose, agent_name=agent_name)
    agent_def = loop.loader.get_agent(agent_name)
    if agent_def is None:
        sys.exit(f"Unknown agent '{agent_name}'. Known: {', '.join(sorted(loop.loader.agents))}")
    extra = COORDINATION_TOOLS if agent_name == ORCHESTRATOR else set()
    loop.allowed_tools = set(agent_def.allowed_harness_tools) | extra
    return loop


def cmd_run(args):
    _persona_loop(args).run_task(args.task, on_chunk=print)


def cmd_agent(args):
    agent_name = _normalize_agent(args.name)
    if agent_name not in AGENT_SKILL_MAP:
        sys.exit(f"Unknown agent '{args.name}'. Known: {', '.join(sorted(AGENT_SKILL_MAP))}")
    target = AGENT_SKILL_MAP[agent_name]
    agent_loop = _persona_loop(args, agent_name)
    print(f"\nLaunching agent: [{agent_name}] (skill: {target})")
    print(f"   Task: {args.task}")
    print("=" * 65)
    agent_loop.run_task(args.task, forced_skill=target, on_chunk=print)


def cmd_chat(args):
    agent = _persona_loop(args)
    print("Maxilun Harness Agent Session (type 'exit' or 'quit' to end)")
    print(f"   Governed by Maxilun Core Rules: {len(agent.loader.skills)} skills, {len(agent.loader.agents)} agents")
    print("=" * 60)

    session = SessionContext()
    while True:
        try:
            prompt = input("\nmaxilun> ").strip()
            if not prompt:
                continue
            if prompt.lower() in ("exit", "quit"):
                print("Session ended.")
                break
            agent.run_task(prompt, context=session, on_chunk=print)
        except (KeyboardInterrupt, EOFError):
            print("\nSession interrupted.")
            break


def _flat(text: str) -> str:
    return " / ".join(line.strip() for line in text.splitlines() if line.strip())


def cmd_meeting(args):
    agent = _persona_loop(args, verbose=False)
    participants = [p for p in args.with_.split(",") if p.strip()]
    context = SessionContext()
    result = agent.hold_meeting(context, args.agenda, participants, args.rounds)
    if result.get("status") != "success":
        sys.exit(f"Meeting not held: {result.get('error')}")
    print(f"Meeting {result['meeting_id']}: {args.agenda}")
    for m in result["minutes"]:
        print(f"@{m['speaker']} (R{m['round']}){' [FAILED]' if m['failed'] else ''}: {_flat(m['text'])}")
    print("-" * 60)
    print(f"Consensus: {'yes' if result['consensus'] else 'no'} after {result['rounds_held']} round(s)")
    for o in result["open_objections"]:
        print(f"Open objection @{o['speaker']}: {o['objection']}")
    for a in result["unanswered_asks"]:
        print(f"Unanswered ask @{a['from']} -> @{a['to']}: {a['ask']}")
    for f in result["failed_turns"]:
        print(f"Failed turn @{f['speaker']} (R{f['round']}): {_flat(f['reply']) or '(no reply)'}")
    print(f"Bus saved: {agent.save_artifacts(context)}")


def cmd_skills(args):
    loader = SkillsLoader()
    skills = loader.list_skills()
    print(f"\nMaxilun Ecosystem Skills ({len(skills)} discovered):")
    print("=" * 75)
    for s in skills:
        status = "PASS" if s.line_count <= 300 else "OVER"
        triggers = ", ".join(s.triggers[:3]) if s.triggers else "none"
        print(f"[{status}] {s.name:<25} ({s.line_count:3d} lines, {len(s.references):2d} refs) | Triggers: {triggers}")
    print("=" * 75)


def cmd_dashboard(args):
    out_path = DashboardGenerator.generate()
    print(f"Maxilun Interactive Dashboard generated: {out_path}")
    if getattr(args, "open", True) and not getattr(args, "no_open", False):
        try:
            webbrowser.open(str(out_path.resolve()))
        except Exception:
            pass


def cmd_swarm(args):
    out_path = DashboardGenerator.generate()
    print(f"Launching Maxilun Live Swarm Studio: {out_path}")
    try:
        webbrowser.open(str(out_path.resolve()))
    except Exception:
        pass


def cmd_check(args):
    validator = PurityValidator()
    ast_inspector = ASTInspector()
    target = args.path

    if target == "-" or (target is None and not sys.stdin.isatty()):
        content = sys.stdin.read()
        res = validator.validate_text(content, file_path="stdin")
        print(res.summary())
        sys.exit(0 if res.passed else 1)

    if not target:
        print("Error: Target file or path required, or '-' for stdin.", file=sys.stderr)
        sys.exit(2)

    p = Path(target)
    if not p.exists():
        print(f"Error: Path '{target}' not found.", file=sys.stderr)
        sys.exit(2)

    if p.is_file():
        text = p.read_text(encoding="utf-8", errors="replace")
        res = validator.validate_text(text, file_path=str(p))
        ast_res = ast_inspector.inspect_file(str(p))

        print(f"File: {target}")
        print(res.summary())
        if not ast_res.passed:
            print(f"\n{ast_res.summary()}")

        passed = res.passed and ast_res.passed
        sys.exit(0 if passed else 1)

    elif p.is_dir():
        total_files = 0
        failed_files = 0
        skipped_fixtures = 0
        skip_dirs = {".git", "node_modules", "__pycache__", ".next", "dist", "build", "maxilun-out", ".agents", ".claude", "design-md", "venv", ".venv", ".maxilun", "promosi", "_references_external"}
        is_maxilun_repo = (p / "skills" / "maxilun" / "SKILL.md").exists()
        self_fixture_rels = {
            "harness/benchmarks.py", "harness/live_evaluator.py", "harness/purity_validator.py",
            "scripts/ui-purity-linter.py", "scripts/test-suite.py", "skills/maxilun-craft/scripts/slopscan.py",
            "scripts/graphics_engine.py",
        }
        scan_exts = {".ts", ".tsx", ".js", ".jsx", ".py", ".md", ".go", ".sql", ".html", ".css", ".svg"}
        for f in p.rglob("*"):
            if any(part in skip_dirs or part.startswith("_maxilun_backup") for part in f.parts):
                continue
            if not (f.is_file() and f.suffix.lower() in scan_exts):
                continue
            rel = f.relative_to(p).as_posix()
            if is_maxilun_repo and (
                rel in self_fixture_rels
                or rel.startswith("vendor/")
                or "/evals/fixtures/" in f"/{rel}"
                or rel.startswith(("scripts/build_content_", "scripts/compile_content_", "scripts/content_data", "scripts/generate_", "scripts/test_"))
            ):
                skipped_fixtures += 1
                continue
            total_files += 1
            text = f.read_text(encoding="utf-8", errors="replace")
            res = validator.validate_text(text, file_path=str(f))
            ast_res = ast_inspector.inspect_file(str(f))

            if not (res.passed and ast_res.passed):
                failed_files += 1
                print(f"\nFAIL: {rel}")
                for v in res.violations:
                    print(f"   [{v.rule_id}] {v.message}")
                for fnd in ast_res.findings:
                    print(f"   [AST-{fnd.rule_id}] {fnd.message}")

        suffix = f" ({skipped_fixtures} test fixtures/generators excluded)" if skipped_fixtures else ""
        print(f"\nPurity Scan Complete: {total_files - failed_files}/{total_files} passed{suffix}.")
        sys.exit(1 if failed_files > 0 else 0)


def cmd_route(args):
    router = MaxilunRouter()
    prompt = args.prompt
    decision = router.route(prompt)
    print("\nMaxilun Master Orchestrator — Triage Result")
    print("=" * 50)
    print(decision.summary())
    print("=" * 50)


def cmd_bench(args):
    runner = BenchmarkRunner()
    if not args.json:
        print("Running Maxilun Engineering Harness Benchmarks...")
    report = runner.run_all()

    if args.json:
        data = {
            "total_benchmarks": report.total_benchmarks,
            "raw_average_score": report.raw_average_score,
            "maxilun_average_score": report.maxilun_average_score,
            "overall_improvement": report.overall_improvement,
            "results": [
                {
                    "id": r.benchmark_id,
                    "title": r.title,
                    "prompt": r.prompt,
                    "raw_score": r.raw_score,
                    "raw_passed": r.raw_passed,
                    "maxilun_score": r.maxilun_score,
                    "maxilun_passed": r.maxilun_passed,
                    "score_delta": r.score_delta,
                }
                for r in report.results
            ]
        }
        print(json.dumps(data, indent=2))
    else:
        print(report.to_markdown())

    # Save artifact to maxilun-out/ if possible
    out_dir = Path("maxilun-out")
    out_dir.mkdir(exist_ok=True)
    report_file = out_dir / (args.output or "benchmark_report.json")
    with open(report_file, "w", encoding="utf-8") as f:
        json.dump({
            "total_benchmarks": report.total_benchmarks,
            "raw_average_score": report.raw_average_score,
            "maxilun_average_score": report.maxilun_average_score,
            "overall_improvement": report.overall_improvement,
            "results": [
                {
                    "id": r.benchmark_id,
                    "title": r.title,
                    "raw_score": r.raw_score,
                    "maxilun_score": r.maxilun_score,
                    "score_delta": r.score_delta,
                    "verdict": r.governance_verdict
                }
                for r in report.results
            ]
        }, f, indent=2)

    md_file = out_dir / "BENCHMARK_REPORT.md"
    md_file.write_text(report.to_markdown(), encoding="utf-8")
    if not args.json:
        print(f"\nArtifacts generated:")
        print(f"  - JSON Report: {report_file}")
        print(f"  - Markdown Report: {md_file}")

    if args.view:
        dashboard_path = DashboardGenerator.generate()
        if not args.json:
            print(f"  - Interactive Dashboard: {dashboard_path}")
        try:
            webbrowser.open(str(dashboard_path.resolve()))
        except Exception:
            pass


def cmd_eval(args):
    target_model = args.model or "deepseek-chat"
    if not args.json:
        print(f"Starting Live Model Evaluation (Provider: {args.provider or 'auto'}, Model: {target_model})...")
    evaluator = LiveModelEvaluator(
        provider=args.provider,
        api_key=args.api_key,
        endpoint=args.endpoint,
        model=args.model
    )
    report = evaluator.run_evaluation()

    if args.json:
        data = {
            "model": report.model,
            "endpoint": report.endpoint,
            "total_scenarios": report.total_scenarios,
            "raw_avg_score": report.raw_avg_score,
            "maxilun_avg_score": report.maxilun_avg_score,
            "overall_delta": report.overall_delta,
            "scenarios": [
                {
                    "id": s.scenario_id,
                    "prompt": s.prompt,
                    "raw_score": s.raw_purity_score,
                    "maxilun_score": s.maxilun_purity_score,
                    "delta": s.score_delta
                }
                for s in report.scenarios
            ]
        }
        print(json.dumps(data, indent=2))
    else:
        print(report.to_markdown())


def cmd_verify_code(args):
    target = args.path
    p = Path(target)
    if not p.exists():
        print(f"Error: File '{target}' not found.", file=sys.stderr)
        sys.exit(2)

    content = p.read_text(encoding="utf-8", errors="replace")
    ext = p.suffix.lower()

    print(f"Verifying Code & Runtime Sandbox for: {target}")
    print("=" * 50)

    # 1. AST Inspection
    ast_inspector = ASTInspector()
    ast_res = ast_inspector.inspect_file(str(p))
    print(ast_res.summary())

    # 2. Sandbox Execution
    sandbox_res = None
    if ext == ".py":
        sandbox_res = SandboxRunner.verify_python(content)
    elif ext in (".js", ".ts"):
        sandbox_res = SandboxRunner.verify_javascript(content)
    elif ext == ".sql":
        sandbox_res = SandboxRunner.verify_sql_migration(content)

    if sandbox_res:
        print("\n" + sandbox_res.summary())

    passed = ast_res.passed and (sandbox_res is None or sandbox_res.passed)
    print("=" * 50)
    print(f"Final Code Verdict: {'[PASS]' if passed else '[FAIL]'}")
    sys.exit(0 if passed else 1)


def cmd_install_hook(args):
    ok = HookInstaller.install_git_hook()
    sys.exit(0 if ok else 1)


def cmd_uninstall_hook(args):
    ok = HookInstaller.uninstall_git_hook()
    sys.exit(0 if ok else 1)


def cmd_generate_ci(args):
    ok = HookInstaller.generate_ci_workflow()
    sys.exit(0 if ok else 1)


def cmd_memory(args):
    repo_root = Path(__file__).resolve().parent.parent
    lessons_file = repo_root / ".maxilun" / "lessons.jsonl"
    if not lessons_file.exists():
        lessons_file.parent.mkdir(parents=True, exist_ok=True)
        lessons_file.write_text("", encoding="utf-8")

    action = getattr(args, "action", "list") or "list"

    lessons = []
    if lessons_file.exists():
        for line in lessons_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line:
                try:
                    lessons.append(json.loads(line))
                except Exception:
                    continue

    if action == "stats":
        print("\n" + "=" * 65)
        print("  Maxilun Persistent Memory & Lessons Learned")
        print("=" * 65)
        print(f"File Path:              {lessons_file}")
        print(f"Total Lessons Recorded: {len(lessons)}")
        if lessons:
            confidences = [float(l.get("confidence", 1.0)) for l in lessons]
            avg_conf = sum(confidences) / len(confidences)
            print(f"Average Confidence:     {avg_conf:.2f}")
            scopes = set(l.get("scope", "repo") for l in lessons)
            print(f"Scopes:                 {', '.join(scopes)}")
            print("\nRecent Lesson Triggers:")
            for l in lessons[-5:]:
                print(f"  - [{l.get('id', 'L-???')}] {l.get('trigger')} (conf: {l.get('confidence', 1.0)})")
        print("=" * 65 + "\n")

    elif action == "list":
        print("\n" + "=" * 80)
        print("  Maxilun Repository Lessons (.maxilun/lessons.jsonl)")
        print("=" * 80)
        if not lessons:
            print("  (No lessons recorded yet. Use 'maxilun-harness memory --action add' to add one.)")
        for l in lessons:
            lid = l.get("id", "L-???")
            trig = l.get("trigger", "")
            act = l.get("action", "")
            conf = l.get("confidence", 1.0)
            date = l.get("last_confirmed", "")
            print(f"\n[{lid}] Trigger: \"{trig}\" (conf: {conf}, date: {date})")
            print(f"  Action:   {act}")
            if l.get("evidence"):
                print(f"  Evidence: {', '.join(l.get('evidence'))}")
        print("\n" + "=" * 80 + "\n")

    elif action == "prune":
        print("\nPruning stale and duplicate lessons in .maxilun/lessons.jsonl...")
        deduped = {}
        for l in lessons:
            trig = l.get("trigger", "").strip().lower()
            conf = float(l.get("confidence", 1.0))
            if conf >= 0.3 and trig:
                if trig not in deduped or conf > float(deduped[trig].get("confidence", 0)):
                    deduped[trig] = l
        pruned_list = list(deduped.values())
        removed_count = len(lessons) - len(pruned_list)
        with open(lessons_file, "w", encoding="utf-8") as f:
            for l in pruned_list:
                f.write(json.dumps(l, ensure_ascii=False) + "\n")
        print(f"Pruning complete: {removed_count} stale/duplicate entries removed. {len(pruned_list)} active lessons retained.\n")

    elif action == "add":
        trigger = getattr(args, "trigger", None)
        action_text = getattr(args, "action_text", None)
        if not trigger or not action_text:
            print("Error: Both --trigger and --action-text are required for 'add'.")
            return
        max_num = max(
            (int(l["id"].split("-")[1]) for l in lessons if str(l.get("id", "")).startswith("L-") and l["id"].split("-")[1].isdigit()),
            default=0,
        )
        new_id = f"L-{max_num + 1:03d}"
        from datetime import date
        today = date.today().isoformat()
        entry = {
            "id": new_id,
            "trigger": trigger,
            "action": action_text,
            "evidence": [f"manual CLI entry on {today}"],
            "confidence": 1.0,
            "scope": "repo",
            "last_confirmed": today
        }
        with open(lessons_file, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        print(f"Successfully added lesson [{new_id}]: \"{trigger}\" -> \"{action_text}\"")


def cmd_alias(args):
    from harness.engine.aliases import get_alias_manager, PRESETS
    mgr = get_alias_manager()

    if getattr(args, "list_presets", False):
        print("\nAvailable Maxilun Persona Presets:")
        for name, agents in PRESETS.items():
            print(f"\n  - Preset: '{name}'")
            sample = [f"{info['alias']} ({k.replace('maxilun-', '')})" for k, info in list(agents.items())[:6]]
            print(f"    Sample: {', '.join(sample)} ...")
        print("\nApply a preset using: python -m harness alias --preset <name>\n")
        return

    if getattr(args, "show", False):
        print(f"\n{mgr.get_summary()}\n")
        return

    if getattr(args, "preset", None):
        mgr.apply_preset(args.preset)
        print(f"Persona preset '{args.preset}' applied successfully to {mgr.get_config_path()}!\n")
        print(mgr.get_summary() + "\n")
        return

    if getattr(args, "set", None) and not getattr(args, "interactive", False):
        agent_id, alias = args.set
        callsign = getattr(args, "callsign", "")
        try:
            mgr.set_alias(agent_id, alias, callsign=callsign)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            sys.exit(1)
        print(f"Alias for '{agent_id}' set to '{alias}' (callsign: '{callsign or 'Custom'}')")
        return

    # Interactive setup or default
    print("\n" + "=" * 65)
    print("MAXILUN PERSONA & ALIAS CONFIGURATION")
    print("=" * 65)
    print("Pilih preset panggilan nama agen untuk kolaborasi yang lebih personal:")
    print("  [1] default        - Nama resmi Maxilun (Architect, Designer, Coder, dll.)")
    print("  [2] nusantara-squad- Nama tech squad lokal (Bram, Maya, Dian, Fajar, Rian, Reza...)")
    print("  [3] global-forge   - Nama engineering global (Alex, Elena, Viktor, Liam, Noah, Marcus...)")
    print("  [4] show current   - Tampilkan konfigurasi saat ini")
    try:
        choice = input("\nPilihan Anda [1-4] (default: 2): ").strip() or "2"
    except (EOFError, KeyboardInterrupt):
        choice = "2"

    preset_map = {"1": "default", "2": "nusantara-squad", "3": "global-forge"}
    if choice in preset_map:
        p_name = preset_map[choice]
        mgr.apply_preset(p_name)
        print(f"\n[OK] Preset '{p_name}' berhasil diaktifkan!")
        print(f"\n{mgr.get_summary()}\n")
    elif choice == "4":
        print(f"\n{mgr.get_summary()}\n")
    else:
        print("Pilihan dibatalkan.")


def cmd_doctor(args):
    print("\nMaxilun Ecosystem Healthcheck (Doctor):")
    print("=" * 65)
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    py_ok = sys.version_info >= (3, 8)
    print(f"[{'PASS' if py_ok else 'FAIL'}] Python runtime: {py_ver} (>= 3.8 required)")

    import shutil
    node_bin = shutil.which("node")
    npx_bin = shutil.which("npx")
    print(f"[{'PASS' if node_bin else 'WARN'}] Node.js runtime: {node_bin or 'Not found (optional for npx skills)'}")
    print(f"[{'PASS' if npx_bin else 'WARN'}] npx package runner: {npx_bin or 'Not found'}")

    loader = SkillsLoader()
    skills = loader.list_skills()
    skills_ok = len(skills) >= 32 and all(s.line_count <= 300 for s in skills)
    print(f"[{'PASS' if skills_ok else 'FAIL'}] Skills inventory: {len(skills)}/32 skills discovered (all <= 300 lines)")

    repo_root = Path(__file__).resolve().parent.parent
    agents_dir = repo_root / "agents"
    agents_found = list(agents_dir.glob("*.md")) if agents_dir.exists() else []
    agents_ok = len(agents_found) >= 21
    print(f"[{'PASS' if agents_ok else 'FAIL'}] Autonomous agents: {len(agents_found)}/21 agents present in agents/")
    for a in sorted(agents_found):
        print(f"     - {a.name}")

    user_home = Path.home()
    detected_editors = []
    if (user_home / ".claude").exists() or (repo_root / ".claude").exists():
        detected_editors.append("Claude Code")
    if (user_home / ".agents").exists() or (repo_root / ".agents").exists():
        detected_editors.append("Antigravity / Zed")
    if (user_home / ".cursor").exists() or (repo_root / ".cursor").exists():
        detected_editors.append("Cursor")
    if (user_home / ".codex").exists() or (repo_root / ".codex").exists():
        detected_editors.append("Codex")
    if (user_home / ".config" / "opencode").exists() or (user_home / ".opencode").exists() or (repo_root / ".opencode").exists():
        detected_editors.append("OpenCode")
    if (user_home / ".gemini").exists() or (repo_root / ".gemini").exists():
        detected_editors.append("Gemini CLI")
    if (user_home / ".trae").exists() or (repo_root / ".trae").exists():
        detected_editors.append("Trae")
    if (user_home / ".windsurf").exists() or (repo_root / ".windsurf").exists():
        detected_editors.append("Windsurf")
    if (user_home / ".codebuddy").exists() or (repo_root / ".codebuddy").exists():
        detected_editors.append("CodeBuddy")
    if (user_home / ".omp").exists() or (repo_root / ".omp").exists():
        detected_editors.append("OMP")
    print(f"[INFO] Detected AI Platforms: {', '.join(detected_editors) if detected_editors else 'None (standalone mode)'}")
    print("=" * 65)
    overall_ok = py_ok and skills_ok and agents_ok
    if overall_ok:
        print("Maxilun ecosystem is ready for multi-agent autonomous engineering.\n")
        sys.exit(0)
    print("Healthcheck failed. Inspect [FAIL] entries above.\n", file=sys.stderr)
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        prog="maxilun-harness",
        description="Maxilun Autonomous Agent Runtime, Purity Gate & Quality Governance Center.",
        allow_abbrev=False,
    )
    subparsers = parser.add_subparsers(dest="command")

    # chat
    chat_parser = subparsers.add_parser("chat", help="Start an interactive Maxilun agent session in terminal")
    chat_parser.add_argument("--provider", choices=["deepseek", "openai", "openrouter", "ollama", "groq", "gemini"], default=None, help="Provider preset")
    chat_parser.add_argument("--model", default=None, help="Model name (e.g. deepseek-chat, gpt-4o, qwen2.5-coder:7b)")
    chat_parser.add_argument("--endpoint", default=None, help="LLM endpoint URL")
    chat_parser.add_argument("--api-key", default=None, help="LLM API key")
    chat_parser.add_argument("--max-turns", type=int, default=10, help="Max interaction turns")

    # run
    run_parser = subparsers.add_parser("run", help="Execute an autonomous task through Maxilun agent harness")
    run_parser.add_argument("task", help="Task description or prompt to execute")
    run_parser.add_argument("--provider", choices=["deepseek", "openai", "openrouter", "ollama", "groq", "gemini"], default=None, help="Provider preset")
    run_parser.add_argument("--model", default=None, help="Model name")
    run_parser.add_argument("--endpoint", default=None, help="LLM endpoint URL")
    run_parser.add_argument("--api-key", default=None, help="LLM API key")
    run_parser.add_argument("--max-turns", type=int, default=10, help="Max interaction turns")

    # agent
    agent_parser = subparsers.add_parser("agent", help="Directly run one of the 21 Maxilun agents (scout, architect, maker, coder-backend, ...)")
    agent_parser.add_argument("name", help="Agent name with or without the maxilun- prefix, e.g. architect, coder-backend")
    agent_parser.add_argument("task", help="Task prompt to execute")
    agent_parser.add_argument("--provider", choices=["deepseek", "openai", "openrouter", "ollama", "groq", "gemini"], default=None, help="Provider preset")
    agent_parser.add_argument("--model", default=None, help="Model name")
    agent_parser.add_argument("--endpoint", default=None, help="LLM endpoint URL")
    agent_parser.add_argument("--api-key", default=None, help="LLM API key")
    agent_parser.add_argument("--max-turns", type=int, default=10, help="Max interaction turns")

    # meeting
    meet_parser = subparsers.add_parser("meeting", help="Hold a read-only roundtable between specialist agents")
    meet_parser.add_argument("agenda", help="Decision the meeting must reach")
    meet_parser.add_argument("--with", dest="with_", required=True, help="Comma-separated participants, e.g. architect,coder-backend")
    meet_parser.add_argument("--rounds", type=int, default=2, help="Maximum rounds (1-3)")
    meet_parser.add_argument("--provider", choices=["deepseek", "openai", "openrouter", "ollama", "groq", "gemini"], default=None, help="Provider preset")
    meet_parser.add_argument("--model", default=None, help="Model name")
    meet_parser.add_argument("--endpoint", default=None, help="LLM endpoint URL")
    meet_parser.add_argument("--api-key", default=None, help="LLM API key")
    meet_parser.add_argument("--max-turns", type=int, default=10, help="Max turns per speaker loop")

    # skills
    subparsers.add_parser("skills", help="List and inspect all 32 Maxilun ecosystem skills (1 orchestrator + 31 specialists)")
    subparsers.add_parser("doctor", help="Run diagnostic healthcheck on environment, 32 skills, and 21 agents")

    # dashboard
    dash_parser = subparsers.add_parser("dashboard", help="Generate and open the interactive visual HTML dashboard")
    dash_parser.add_argument("--open", action="store_true", default=True, help="Automatically open in browser")
    dash_parser.add_argument("--no-open", action="store_true", help="Generate without opening browser")

    # swarm
    subparsers.add_parser("swarm", help="Launch the Live Swarm Studio multiplayer agent visualizer in browser")

    # check
    check_parser = subparsers.add_parser("check", help="Validate a file, text, or directory against Purity Gate & AST")
    check_parser.add_argument("path", nargs="?", default=None, help="Target file/folder or '-' for stdin")

    # route
    route_parser = subparsers.add_parser("route", help="Simulate Orchestrator reversibility triage and specialist routing")
    route_parser.add_argument("prompt", help="User task prompt to classify")

    # bench
    bench_parser = subparsers.add_parser("bench", help="Run canonical Maxilun engineering benchmarks")
    bench_parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown")
    bench_parser.add_argument("--view", action="store_true", help="Generate and open interactive visual dashboard")
    bench_parser.add_argument("-o", "--output", default="benchmark_report.json", help="Output JSON file name")

    # eval
    eval_parser = subparsers.add_parser("eval", help="Run live model comparison evaluation against OpenAI/DeepSeek endpoint")
    eval_parser.add_argument("--provider", choices=["deepseek", "openai", "openrouter", "ollama", "groq", "gemini"], default=None, help="Provider preset")
    eval_parser.add_argument("--model", default=None, help="Target model name")
    eval_parser.add_argument("--endpoint", default=None, help="OpenAI-compatible base URL")
    eval_parser.add_argument("--api-key", default=None, help="Model provider API key")
    eval_parser.add_argument("--json", action="store_true", help="Output JSON instead of Markdown")

    # verify-code
    verify_parser = subparsers.add_parser("verify-code", help="Run AST security inspection and in-memory runtime sandbox")
    verify_parser.add_argument("path", help="Path to code file (.py, .ts, .js, .sql)")

    # Git hooks & CI
    subparsers.add_parser("install-hook", help="Install Maxilun pre-commit Git hook in .git/hooks/pre-commit")
    subparsers.add_parser("uninstall-hook", help="Remove Maxilun pre-commit Git hook")
    subparsers.add_parser("generate-ci", help="Generate GitHub Actions workflow in .github/workflows/maxilun-harness.yml")

    # memory
    mem_parser = subparsers.add_parser("memory", help="Inspect and manage persistent repository memory and lessons")
    mem_parser.add_argument("--action", choices=["stats", "list", "prune", "add"], default="list", help="Action to perform (default: list)")
    mem_parser.add_argument("--trigger", default=None, help="Trigger phrase or keyword (for add)")
    mem_parser.add_argument("--action-text", default=None, help="Action/policy text (for add)")

    # alias
    alias_parser = subparsers.add_parser("alias", help="Manage custom agent personas, callnames, and team presets")
    alias_parser.add_argument("--preset", choices=["default", "nusantara-squad", "global-forge"], default=None, help="Apply a built-in agent persona preset")
    alias_parser.add_argument("--list-presets", action="store_true", help="List all available persona presets")
    alias_parser.add_argument("--show", action="store_true", help="Show currently configured agent aliases")
    alias_parser.add_argument("--set", nargs=2, metavar=("AGENT", "ALIAS"), help="Assign a custom alias to an agent (e.g. --set maxilun-architect Bram)")
    alias_parser.add_argument("--callsign", default="", help="Optional role title / callsign when using --set")
    alias_parser.add_argument("--interactive", action="store_true", help="Interactive persona preset setup")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)

    dispatch = {
        "chat": cmd_chat,
        "run": cmd_run,
        "meeting": cmd_meeting,
        "agent": cmd_agent,
        "skills": cmd_skills,
        "dashboard": cmd_dashboard,
        "swarm": cmd_swarm,
        "check": cmd_check,
        "route": cmd_route,
        "bench": cmd_bench,
        "eval": cmd_eval,
        "verify-code": cmd_verify_code,
        "install-hook": cmd_install_hook,
        "uninstall-hook": cmd_uninstall_hook,
        "generate-ci": cmd_generate_ci,
        "doctor": cmd_doctor,
        "memory": cmd_memory,
        "alias": cmd_alias,
    }

    fn = dispatch.get(args.command)
    if fn:
        fn(args)


if __name__ == "__main__":
    main()
