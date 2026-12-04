#!/usr/bin/env python3
"""Real eval runner: sends each skill's eval prompts to a live model with and without the skill,
then grades the outputs. Never mocks: with no usable provider it exits 2 and measures nothing.

Grading tiers (reported separately, never merged into one flattering number):
  deterministic  slopscan exit code, :root tokens, emoji, banned buzzwords (PurityValidator)
  judge          optional LLM judge, blind to condition, one assertion per call (--judge)
  ungraded       everything else; counted as unknown, never as pass

Usage:
  python scripts/eval_runner.py --provider openai --skill maxilun-content
  python scripts/eval_runner.py --provider ollama --all --judge
  python scripts/eval_runner.py --dry-run --skill maxilun-craft     (no model call, shows what would run)
Exit: 0 ran, 2 no live provider.
"""
import argparse
import json
import random
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

EMOJI = re.compile("[\U0001F300-\U0001FAFF☀-➿⭐✅❌]")
FENCE = re.compile(r"```(?:html|tsx|jsx|css)?\n(.*?)```", re.S)


def extract_markup(text):
    blocks = FENCE.findall(text)
    return max(blocks, key=len) if blocks else text


def check_slopscan(text):
    markup = extract_markup(text)
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "out.html"
        p.write_text(markup, encoding="utf-8")
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "slopscan.py"), str(p)],
                           capture_output=True, text=True, timeout=60)
    return r.returncode == 0, f"slopscan exit {r.returncode}"


def check_root_tokens(text):
    return bool(re.search(r":root\s*\{[^}]*--", extract_markup(text), re.S)), ":root with custom properties"


def check_no_emoji(text):
    hits = EMOJI.findall(extract_markup(text))
    return not hits, f"{len(hits)} emoji found"


def check_purity_prose(text):
    from harness.purity_validator import PurityValidator
    res = PurityValidator().validate_text(text, file_path="answer.txt")
    return res.passed, f"PurityValidator score {res.score:.0f}, {len(res.violations)} violations"


# (regex on assertion text, checker). First match wins.
DETERMINISTIC = [
    (re.compile(r"slopscan.*exit", re.I), check_slopscan),
    (re.compile(r":root", re.I), check_root_tokens),
    (re.compile(r"no emoji", re.I), check_no_emoji),
    (re.compile(r"(banned buzzword|superlative|filler)", re.I), check_purity_prose),
]


def grade_deterministic(assertion, output):
    for rx, fn in DETERMINISTIC:
        if rx.search(assertion):
            try:
                ok, note = fn(output)
            except Exception as e:  # a crashing checker is unknown, not a pass
                return None, f"checker error: {e}"
            return ok, note
    return None, ""


JUDGE_SYSTEM = (
    "You grade one assertion about an AI answer. Be strict: pass only if the answer visibly satisfies the "
    'assertion. Reply with JSON only: {"pass": true|false, "evidence": "short quote or reason"}.'
)


def grade_judge(provider, prompt, assertion, output):
    msg = [{"role": "system", "content": JUDGE_SYSTEM},
           {"role": "user", "content": f"TASK:\n{prompt}\n\nANSWER:\n{output[:12000]}\n\nASSERTION: {assertion}"}]
    resp = provider.complete(msg, temperature=0, max_tokens=300)
    m = re.search(r"\{.*\}", resp.content or "", re.S)
    if not m:
        return None, "judge returned no JSON"
    try:
        j = json.loads(m.group(0))
        return bool(j["pass"]), str(j.get("evidence", ""))[:200]
    except Exception:
        return None, "judge JSON unparseable"


def load_evals(skill):
    f = ROOT / "skills" / skill / "evals" / "evals.json"
    d = json.loads(f.read_text(encoding="utf-8"))
    return d["evals"] if isinstance(d, dict) else d


def run_condition(provider, system, prompt):
    msgs = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": prompt}]
    t = time.time()
    resp = provider.complete(msgs, temperature=0.2, max_tokens=4000)
    return resp.content or "", int((time.time() - t) * 1000)


def evaluate(provider, loader, skill, judge_provider=None, limit=None, seed=0):
    results = []
    system = loader.build_system_prompt(skill)
    evals = load_evals(skill)[:limit]
    for ev in evals:
        row = {"eval_id": ev["id"], "prompt": ev["prompt"], "conditions": {}}
        for cond, sysmsg in (("baseline", None), ("skill", system)):
            out, ms = run_condition(provider, sysmsg, ev["prompt"])
            graded = []
            for a in ev.get("assertions", []):
                ok, note = grade_deterministic(a, out)
                tier = "deterministic"
                if ok is None and judge_provider:
                    ok, note = grade_judge(judge_provider, ev["prompt"], a, out)
                    tier = "judge"
                if ok is None:
                    tier = "ungraded"
                graded.append({"assertion": a, "pass": ok, "tier": tier, "note": note})
            row["conditions"][cond] = {"output": out, "latency_ms": ms, "assertions": graded}
        results.append(row)
    return results


def summarize(results):
    s = {}
    for cond in ("baseline", "skill"):
        c = {"deterministic": [0, 0], "judge": [0, 0], "ungraded": 0}
        for r in results:
            for a in r["conditions"][cond]["assertions"]:
                if a["tier"] == "ungraded":
                    c["ungraded"] += 1
                else:
                    c[a["tier"]][1] += 1
                    c[a["tier"]][0] += 1 if a["pass"] else 0
        s[cond] = c
    return s


def to_markdown(skill, model, summary, n_evals):
    L = [f"# Eval run: {skill}", "",
         f"Model: `{model}`. {n_evals} prompts, 1 sample each (n=1: differences are indicative, not statistically significant).", "",
         "| Condition | Deterministic pass | Judge pass | Ungraded |", "|---|---:|---:|---:|"]
    for cond in ("baseline", "skill"):
        c = summary[cond]
        L.append(f"| {cond} | {c['deterministic'][0]}/{c['deterministic'][1]} | {c['judge'][0]}/{c['judge'][1]} | {c['ungraded']} |")
    L += ["", "Ungraded assertions are unknown, not passes. Judge scores come from the same model family unless `--judge-provider` differs."]
    return "\n".join(L)


def make_provider(name, model):
    from harness.engine.provider import UniversalProvider
    return UniversalProvider(provider=name, model=model)


def preflight(provider):
    """One tiny real call: proves the endpoint answers before any eval budget is spent."""
    try:
        r = provider.complete([{"role": "user", "content": "Reply with the single word: ok"}], temperature=0, max_tokens=8)
    except Exception as e:
        return f"{type(e).__name__}: {e}"
    text = (r.content or "").strip()
    return None if text and not text.startswith("Execution Error") else f"empty or error reply: {text[:120]!r}"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--provider", default="ollama")
    ap.add_argument("--model")
    ap.add_argument("--skill", action="append")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--judge", action="store_true", help="LLM-grade natural-language assertions")
    ap.add_argument("--judge-provider", help="different provider for the judge (recommended)")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--out", default=str(ROOT / "maxilun-out" / "evals"))
    a = ap.parse_args(argv)

    from harness.engine.skills_loader import SkillsLoader
    loader = SkillsLoader(ROOT)
    skills = sorted(s.name for s in loader.skills.values()) if a.all else (a.skill or [])
    skills = [s for s in skills if (ROOT / "skills" / s / "evals" / "evals.json").exists()]
    if not skills:
        print("no skills selected (use --skill NAME or --all)", file=sys.stderr)
        return 2
    if a.dry_run:
        for s in skills:
            ev = load_evals(s)[:a.limit]
            print(f"{s}: {len(ev)} prompts x 2 conditions; system prompt {len(loader.build_system_prompt(s))} chars")
        return 0

    provider = make_provider(a.provider, a.model)
    if getattr(provider, "mock_mode", False):
        print("refusing to run: provider is in MOCK mode (no API key / unreachable). Nothing measured.", file=sys.stderr)
        return 2
    err = preflight(provider)
    if err:
        print(f"refusing to run: provider unreachable ({err}). Nothing measured.", file=sys.stderr)
        return 2
    judge = None
    if a.judge or a.judge_provider:
        judge = make_provider(a.judge_provider or a.provider, None)
        if getattr(judge, "mock_mode", False):
            print("refusing to run: judge provider is in MOCK mode.", file=sys.stderr)
            return 2

    out = Path(a.out) / time.strftime("%Y%m%d-%H%M%S")
    out.mkdir(parents=True, exist_ok=True)
    for s in skills:
        results = evaluate(provider, loader, s, judge, a.limit)
        summ = summarize(results)
        (out / f"{s}.json").write_text(json.dumps({"skill": s, "model": provider.model, "summary": summ, "results": results},
                                                  indent=1, ensure_ascii=False), encoding="utf-8")
        md = to_markdown(s, provider.model, summ, len(results))
        (out / f"{s}.md").write_text(md, encoding="utf-8")
        print(md, "\n")
    print(f"raw outputs saved in {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
