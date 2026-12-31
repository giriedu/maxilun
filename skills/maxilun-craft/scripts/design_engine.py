#!/usr/bin/env python3
"""design_engine - measures a rendered interface and refuses the average. Part of maxilun-craft.

  design_engine.py world --init                       write .maxilun/design/world.json to fill in
  design_engine.py world                              check that it names this product and no other
  design_engine.py look <file-or-url>                 measure the rendered page at 1440 and 390 px
  design_engine.py stress <file-or-url>               put worst-case data on the page and list what breaks
  design_engine.py feel <file-or-url>                 press every control and list the ones that do not answer
  design_engine.py same <file-or-url>                 how close it is to stock templates and past projects
  design_engine.py taste add --said "<user's words>" --rule "<rule>" --why "<reason>" [--forbid <regex>] [--files <glob>]
  design_engine.py taste [list | remove <id> | check <paths>]
  design_engine.py gate <file-or-url> [--sources <paths>] [--new] [--register utility|showcase]
                        [--project <name>] [--record] [--feel]
                        all of the above, one verdict (feel runs by itself for --register showcase)

Options: --click <selector> (repeatable) opens the screen behind an intro, a tab, or a dialog before measuring;
--json, --root <project dir> (default: current folder), --out <folder for screenshots>

Exit codes: 0 nothing measurable is wrong (a person still has to look), 1 fix something, 2 could not
measure. look, stress, feel, same, and gate need Playwright: pip install playwright && playwright install chromium.

It measures the page a reader gets, not the source, so Tailwind, CSS-in-JS, and component libraries are
all seen. It cannot judge taste or truth: exit 0 is permission to look, not proof of a good design.
"""
from __future__ import annotations

import argparse
import fnmatch
import hashlib
import json
import os
import re
import sys
import tempfile
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import design_feel  # noqa: E402
import render  # noqa: E402  (sibling module: browser lookup and target handling)
import slopscan  # noqa: E402

PROBE = HERE / "design_probe.js"
WIDE, PHONE = (1440, 900), (390, 844)
STRESS_WIDTHS = (360, 1280)

# Pages that come out when nobody decides. Only the listed traits are compared.
STOCK = {
    "centred software landing page": {
        "opening": "hero-centred", "alignment": "centred", "display": "sans", "surfaces": "many-boxes",
        "radius": "round", "navigation": "top", "scale": "large", "has": "icon-cards"},
    "dark neon landing page": {
        "ground": "dark", "opening": "hero-centred", "alignment": "centred", "display": "sans",
        "hue": (180, 300), "radius": "round", "navigation": "top", "has": "icon-cards"},
    "cream page with a serif headline": {
        "ground": "cream", "display": "serif", "hue": (0, 45), "scale": "large", "navigation": "top", "radius": "small"},
    "white-box admin panel": {
        "ground": "white", "opening": "app-shell", "navigation": "side", "surfaces": "many-boxes",
        "radius": "round", "display": "sans", "hue": (200, 270), "has": "stats"},
}
TRAITS = {"ground": 2, "hue": 2, "display": 1, "family": 1.5, "radius": 1, "alignment": 1, "navigation": 0.5,
          "opening": 2, "surfaces": 1, "scale": 0.5, "sequence": 2.5}
EMPTY_WORDS = set("""user users pengguna orang people customer customers pelanggan client klien modern clean bersih minimal
minimalis minimalist elegant elegan premium sleek professional profesional simple simpel sederhana intuitive intuitif
beautiful indah cantik menarik keren stylish futuristic futuristik unique unik app aplikasi website web dashboard dasbor
platform card kartu icon ikon button tombol gradient gradasi the a an yang dan dengan untuk of for with and""".split())
WORLD = {
    "person": "", "moment": "", "job": "", "objects": ["", "", ""],
    "signature": {"what": "", "selector": ""}, "borrowed": [""], "refuse": ["", "", ""],
}
WORLD_HELP = {
    "person": "one real kind of person, as they would describe themselves",
    "moment": "where they are, on what device, and what is going on around them",
    "job": "the one thing this screen must let them finish",
    "objects": "three or more physical things or papers they handle while doing it",
    "signature": "one detail that would be wrong on any other product, and the CSS selector where it appears",
    "borrowed": "parts still taken from a library or template, and what will replace each",
    "refuse": "three common choices this design will not make",
}


class CannotMeasure(Exception):
    pass


# ---------------------------------------------------------------- browser

def press(page, clicks):
    """Click through to the screen that should be measured. A selector that is not there is a failure to measure."""
    from playwright.sync_api import Error
    for selector in clicks or ():
        try:
            page.locator(selector).first.click(timeout=5000)
        except Error as exc:
            raise CannotMeasure(f"--click {selector}: nothing there to click") from exc
        page.wait_for_timeout(1500)


def measure(target: str, out: Path | None, want=("look", "stress"), clicks=()) -> dict:
    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError as exc:
        raise CannotMeasure("Playwright for Python is not installed: pip install playwright && playwright install chromium") from exc
    url = render.to_url(target)
    result = {"target": url, "look": {}, "stress": [], "shots": []}

    def shoot(page, label):
        if out:
            png = out / f"{label}.png"
            page.screenshot(path=str(png), full_page=True)
            result["shots"].append(str(png))

    def open_page(browser, size, calm=False):
        local = os.environ.get("MAXILUN_LOCAL_PROBE") == "1"
        page = browser.new_page(viewport={"width": size[0], "height": size[1]}, service_workers="block" if local else "allow",
                                reduced_motion="reduce" if calm else "no-preference")
        if local:
            render.isolate_local(page, url)
        response = page.goto(url, wait_until="load", timeout=30000)
        if response is not None and response.status >= 400:
            raise CannotMeasure(f"{url} answered HTTP {response.status}")
        try:
            page.wait_for_load_state("networkidle", timeout=5000)
        except Error:
            pass  # a page that polls or streams never goes idle
        # Walk down once so scroll-triggered content has had its chance to appear.
        page.evaluate("""async () => {
          for (let y = 0; y < document.documentElement.scrollHeight && y < 20000; y += innerHeight * 0.7) {
            scrollTo(0, y); await new Promise((r) => setTimeout(r, 60));
          }
          scrollTo(0, 0); await document.fonts.ready; await new Promise((r) => setTimeout(r, 500));
        }""")
        press(page, clicks)
        page.evaluate(PROBE.read_text(encoding="utf-8"))
        return page

    with sync_playwright() as p:
        channel = os.environ.get("MAXILUN_BROWSER_CHANNEL") or None
        fallback = render.find_browser() if not channel and not Path(p.chromium.executable_path).exists() else None
        try:
            browser = p.chromium.launch(channel=channel, executable_path=fallback)
        except Error as exc:
            raise CannotMeasure("no browser could be started: playwright install chromium") from exc
        try:
            if "look" in want:
                for label, size in (("wide", WIDE), ("phone", PHONE)):
                    page = open_page(browser, size)
                    result["look"][label] = page.evaluate("() => window.__maxilunDesign.look()")
                    shoot(page, f"look-{label}")
                    page.close()
            if "stress" in want:
                for width in STRESS_WIDTHS:
                    page = open_page(browser, (width, 900))
                    data = page.evaluate("() => window.__maxilunDesign.stress()")
                    result["stress"].append({"width": width, **data})
                    shoot(page, f"stress-{width}")
                    page.close()
            if "feel" in want:
                result["feel"], result["touch"] = design_feel.run(lambda calm: open_page(browser, WIDE, calm), url)
        except Error as exc:
            raise CannotMeasure(str(exc).splitlines()[0]) from exc
        finally:
            browser.close()
    return result


def merge_look(look: dict) -> list[dict]:
    """One finding per rule. A phone finding is listed only when the wide view did not have it."""
    found, seen = [], set()
    for label in ("wide", "phone"):
        for f in look.get(label, {}).get("findings", []):
            if f["rule"] not in seen:
                seen.add(f["rule"])
                found.append(dict(f, view=label))
    runs = [{"width": size[0], "problems": look[label]["problems"]} for label, size in (("wide", WIDE), ("phone", PHONE)) if label in look]
    return found + breakage(runs)


def breakage(runs: list[dict]) -> list[dict]:
    fixes = {
        "sideways-scroll": "let the text column shrink (min-width: 0) and long words break (overflow-wrap: anywhere)",
        "cut-off": "wrap the text, or show an ellipsis with the full text reachable",
        "spills": "remove the fixed width or height, or let the text wrap",
        "out-of-reach": "keep the control's size (flex-shrink: 0) and let the text beside it give way",
        "broken-word": "give the text more room (stack the row on narrow screens), or use overflow-wrap: break-word with a min-width",
        "squashed": "set flex-shrink: 0, or object-fit: cover for images",
    }
    grouped: dict[tuple, dict] = {}
    for run in runs:
        for p in run["problems"]:
            key = (p["at"], p["rule"])
            g = grouped.setdefault(key, {"rule": p["rule"], "level": "error" if p["rule"] in ("sideways-scroll", "out-of-reach", "cut-off") else "warn",
                                         "at": p["at"], "message": p["message"], "fix": fixes[p["rule"]], "widths": []})
            g["widths"].append(run["width"])
    return list(grouped.values())


# ---------------------------------------------------------------- sameness

def history_path() -> Path:
    # Kept in the home folder on purpose: a look repeats across projects, not inside one.
    base = os.environ.get("MAXILUN_HOME")
    return (Path(base) if base else Path.home() / ".maxilun") / "design-looks.jsonl"


def load_history() -> list[dict]:
    path = history_path()
    if not path.is_file():
        return []
    entries = []
    for line in path.read_text(encoding="utf-8").splitlines():
        try:
            entries.append(json.loads(line))
        except ValueError:
            continue
    return [e for e in entries if isinstance(e, dict) and isinstance(e.get("look"), dict)]


def record_look(project: str, look: dict):
    path = history_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    entries = [e for e in load_history() if e.get("project") != project][-59:]
    entries.append({"project": project, "date": date.today().isoformat(), "look": look})
    path.write_text("".join(json.dumps(e, ensure_ascii=False) + "\n" for e in entries), encoding="utf-8")


def hue_gap(a, b):
    if a is None or b is None:
        return 0 if a == b else 180
    return min(abs(a - b), 360 - abs(a - b))


def likeness(a: dict, b: dict) -> tuple[int, list[str]]:
    """Weighted share of traits two looks have in common, and which ones."""
    score = total = 0.0
    shared = []
    for trait, weight in TRAITS.items():
        if trait == "hue":
            part = 1.0 if hue_gap(a.get("accent"), b.get("accent")) <= 30 else 0.0
        elif trait == "sequence":
            x, y = a.get("sequence") or [], b.get("sequence") or []
            if len(x) < 2 or len(y) < 2:
                continue
            rows = [[0] * (len(y) + 1) for _ in range(len(x) + 1)]
            for i, u in enumerate(x):
                for j, v in enumerate(y):
                    rows[i + 1][j + 1] = rows[i][j] + 1 if u == v else max(rows[i][j + 1], rows[i + 1][j])
            part = rows[-1][-1] / max(len(x), len(y))
        else:
            part = 1.0 if a.get(trait) == b.get(trait) else 0.0
        total += weight
        score += weight * part
        if part >= 0.75:
            shared.append({"hue": "accent hue", "sequence": "order of sections", "family": "typeface"}.get(trait, trait))
    return round(100 * score / total), shared


def stock_match(look: dict) -> tuple[int, str, list[str]]:
    best = (0, "", [])
    for name, traits in STOCK.items():
        hits = []
        for trait, want in traits.items():
            if trait == "hue":
                ok = look.get("accent") is not None and want[0] <= look["accent"] <= want[1]
            elif trait == "has":
                ok = want in (look.get("sequence") or [])
            else:
                ok = look.get(trait) == want
            if ok:
                hits.append({"has": want, "hue": "accent hue"}.get(trait, trait))
        pct = round(100 * len(hits) / len(traits))
        if pct > best[0]:
            best = (pct, name, hits)
    return best


def sameness(look: dict, project: str | None) -> dict:
    pct, name, hits = stock_match(look)
    past = []
    for entry in load_history():
        if project and entry.get("project") == project:
            continue
        p, shared = likeness(look, entry["look"])
        past.append({"project": entry.get("project"), "percent": p, "shared": shared})
    past.sort(key=lambda x: -x["percent"])
    findings = []
    if pct >= 75:
        findings.append({"rule": "stock-look", "level": "error" if pct >= 85 else "warn", "at": "page",
                         "message": f"{pct}% of the traits of a {name}: {', '.join(hits)}",
                         "fix": "change what the page opens with and how it is organised; new colours alone do not move this"})
    if past and past[0]["percent"] >= 75:
        findings.append({"rule": "repeats-past-work", "level": "error" if past[0]["percent"] >= 88 else "warn", "at": "page",
                         "message": f"{past[0]['percent']}% like the look recorded for {past[0]['project']}: {', '.join(past[0]['shared'])}",
                         "fix": "pick a different opening, structure, or typeface from this product's own world, or say why the family resemblance is wanted"})
    return {"look": look, "stock": {"name": name, "percent": pct, "traits": hits}, "past": past[:3], "findings": findings}


# ---------------------------------------------------------------- world

def world_path(root: Path) -> Path:
    return root / ".maxilun" / "design" / "world.json"


def specific(text: str) -> list[str]:
    return [w for w in re.findall(r"[^\W\d_]{3,}", str(text).lower()) if w not in EMPTY_WORDS]


def check_world(root: Path) -> tuple[dict | None, list[dict]]:
    path = world_path(root)
    if not path.is_file():
        return None, [{"rule": "world-missing", "level": "error", "at": str(path), "message": "nobody has written down whose screen this is",
                       "fix": "run: design_engine.py world --init, then fill it in from the product and the user"}]
    try:
        world = json.loads(path.read_text(encoding="utf-8"))
        assert isinstance(world, dict)
    except (ValueError, AssertionError):
        return None, [{"rule": "world-unreadable", "level": "error", "at": str(path), "message": "not a valid JSON object", "fix": "repair the file"}]
    out = []

    def bad(field, message):
        out.append({"rule": "world-vague", "level": "error", "at": field, "message": message, "fix": WORLD_HELP[field]})

    for field in ("person", "moment", "job"):
        if len(specific(world.get(field, ""))) < 3:
            bad(field, "empty, or made of words that fit any product")
    objects = [o for o in world.get("objects") or [] if specific(o)]
    if len(objects) < 3:
        bad("objects", f"{len(objects)} concrete things named, three needed")
    if len([r for r in world.get("refuse") or [] if specific(r)]) < 3:
        bad("refuse", "name three refusals")
    sig = world.get("signature")
    sig = sig if isinstance(sig, dict) else {}
    if len(specific(sig.get("what", ""))) < 3 or not str(sig.get("selector", "")).strip():
        bad("signature", "needs both the detail and a selector, so its presence can be checked")
    return world, out


def check_signature(target: str, selector: str, clicks=()) -> list[dict]:
    from playwright.sync_api import Error, sync_playwright
    with sync_playwright() as p:
        fallback = None if Path(p.chromium.executable_path).exists() else render.find_browser()
        browser = p.chromium.launch(channel=os.environ.get("MAXILUN_BROWSER_CHANNEL") or None, executable_path=fallback)
        try:
            page = browser.new_page(viewport={"width": WIDE[0], "height": WIDE[1]})
            if os.environ.get("MAXILUN_LOCAL_PROBE") == "1":
                render.isolate_local(page, render.to_url(target))
            page.goto(render.to_url(target), wait_until="load", timeout=30000)
            page.wait_for_timeout(500)
            press(page, clicks)
            try:
                shown = page.locator(selector).first.is_visible()
            except Error:
                shown = False
        finally:
            browser.close()
    return [] if shown else [{"rule": "signature-missing", "level": "error", "at": selector,
                              "message": "the detail promised in world.json is not visible on the page",
                              "fix": "build it, or correct the selector"}]


# ---------------------------------------------------------------- taste

def taste_path(root: Path) -> Path:
    return root / ".maxilun" / "design" / "taste.json"


def load_taste(root: Path) -> list[dict]:
    path = taste_path(root)
    if not path.is_file():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return [r for r in data if isinstance(r, dict) and r.get("id")] if isinstance(data, list) else []


def save_taste(root: Path, rules: list[dict]):
    path = taste_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(json.dumps(rules, ensure_ascii=False, indent=2) + "\n")


def source_files(paths) -> list[Path]:
    return [Path(f) for f in slopscan.collect([str(p) for p in paths]) if not f.lower().endswith((".json", ".md", ".txt", ".mdx"))]


def check_taste(root: Path, paths) -> list[dict]:
    rules = [r for r in load_taste(root) if r.get("forbid")]
    out = []
    for f in source_files(paths) if rules else []:
        text = f.read_text(encoding="utf-8", errors="replace")
        for r in rules:
            if r.get("files") and not (fnmatch.fnmatch(f.as_posix(), r["files"]) or fnmatch.fnmatch(f.name, r["files"])):
                continue
            for n, line in enumerate(text.splitlines(), 1):
                if re.search(r["forbid"], line):
                    out.append({"rule": f"taste-{r['id']}", "level": "error", "at": f"{f}:{n}",
                                "message": f"{r['rule']} (you said: \"{r['said']}\")", "fix": r["why"]})
                    break
    return out


# ---------------------------------------------------------------- output

def show(findings: list[dict]):
    for f in sorted(findings, key=lambda x: x["level"] != "error"):
        where = f["at"] + (f" ({f['view']})" if f.get("view") else "") + (f" at {', '.join(map(str, f['widths']))} px" if f.get("widths") else "")
        print(f"{f['level'].upper():5} {f['rule']:20} {where}")
        print(f"      {f['message']}" + (f"  [{f['text']}]" if f.get("text") else ""))
        print(f"      -> {f['fix']}")


def eye_questions(world: dict | None, look: dict, facts: dict) -> list[str]:
    """What only a person looking at the screenshots can answer."""
    q = ["Cover the logo. Could a competitor use this page unchanged? Name what would have to go."]
    if world:
        q.append(f"In this moment ({world['moment']}), is the first thing the eye lands on the thing needed to {world['job']}?")
        q.append("Which of these can be seen or felt on the page: " + ", ".join(map(str, world["objects"][:5])) + "?")
    if facts.get("stockIcons"):
        q.append(f"{facts['stockIcons']} icons come from a stock library. Which one could be removed without losing meaning?")
    if not facts.get("ownImages") and look.get("opening") in ("text", "hero-centred"):
        q.append("There is no picture of the product. Is that a decision, or a gap?")
    q.append("Point at the weakest region of the screenshot and say what is wrong with it in one sentence.")
    return q


def finish(args, payload: dict, findings: list[dict], unverified: list[str] = ()) -> int:
    errors = sum(f["level"] == "error" for f in findings)
    code = 1 if errors else 2 if unverified else 0
    payload.update(findings=findings, unverified=list(unverified), exit=code,
                   verdict={0: "LOOK", 1: "FIX", 2: "UNVERIFIED"}[code])
    if args.json:
        print(json.dumps(payload, indent=2, ensure_ascii=True))
        return code
    show(findings)
    for u in unverified:
        print(f"UNVERIFIED {u}")
    print(f"\n{errors} to fix, {len(findings) - errors} to decide.")
    for shot in payload.get("shots", []):
        print(f"  open {shot}")
    if payload.get("questions"):
        print("Answer while looking at the screenshots:")
        for i, q in enumerate(payload["questions"], 1):
            print(f"  {i}. {q}")
    print({0: "VERDICT: LOOK. Nothing measurable is wrong; the questions above decide.",
           1: "VERDICT: FIX.", 2: "VERDICT: UNVERIFIED."}[code])
    return code


# ---------------------------------------------------------------- commands

def shots_dir(args) -> Path:
    out = Path(args.out).resolve() if args.out else Path(tempfile.mkdtemp(prefix="maxilun-design-"))
    out.mkdir(parents=True, exist_ok=True)
    return out


def cmd_world(args) -> int:
    root = Path(args.root).resolve()
    if args.init:
        path = world_path(root)
        if path.exists():
            print(f"{path} already exists")
            return 2
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="\n") as fh:
            fh.write(json.dumps(WORLD, ensure_ascii=False, indent=2) + "\n")
        print(f"created {path}")
        for field, text in WORLD_HELP.items():
            print(f"  {field:10} {text}")
        return 0
    world, findings = check_world(root)
    return finish(args, {"world": world}, findings)


def cmd_look(args) -> int:
    data = measure(args.target, shots_dir(args), ("look",), args.click)
    wide = data["look"]["wide"]
    return finish(args, {"target": data["target"], "facts": wide["facts"], "look": wide["fingerprint"], "shots": data["shots"]}, merge_look(data["look"]))


def cmd_stress(args) -> int:
    data = measure(args.target, shots_dir(args), ("stress",), args.click)
    changed = max(r["changed"] for r in data["stress"])
    missing = [] if changed else ["no repeated data or labels found to replace"]
    return finish(args, {"target": data["target"], "changed": changed, "shots": data["shots"]}, breakage(data["stress"]), missing)


def cmd_feel(args) -> int:
    data = measure(args.target, None, ("feel",), args.click)
    if not args.json:
        t = data["touch"]
        print(f"{t['pressed']} of {t['controls']} controls answer a press" + ("" if t["clicked"] else "; not clicked, because the page is not local"))
    return finish(args, {"target": data["target"], "touch": data["touch"]}, data["feel"])


def cmd_same(args) -> int:
    data = measure(args.target, None, ("look",), args.click)
    result = sameness(data["look"]["wide"]["fingerprint"], args.project)
    if not args.json:
        print(f"closest stock page: {result['stock']['name'] or 'none'} {result['stock']['percent']}%")
        for p in result["past"]:
            print(f"past project: {p['project']} {p['percent']}% ({', '.join(p['shared'])})")
        print("look: " + json.dumps(result["look"], ensure_ascii=False))
    findings = result.pop("findings")
    return finish(args, result, findings)


def cmd_taste(args) -> int:
    root = Path(args.root).resolve()
    rules = load_taste(root)
    if args.action == "add":
        if not (args.said and args.rule and args.why):
            print("taste add needs --said (the user's own words), --rule, and --why (their reason, or one they confirmed)")
            return 2
        if args.forbid:
            try:
                re.compile(args.forbid)
            except re.error as exc:
                print(f"--forbid is not a valid pattern: {exc}")
                return 2
        number = max([int(re.sub(r"\D", "", r["id"]) or 0) for r in rules] or [0]) + 1
        rule = {"id": f"T{number}", "rule": args.rule, "why": args.why, "said": args.said, "date": date.today().isoformat()}
        if args.forbid:
            rule["forbid"] = args.forbid
        if args.files:
            rule["files"] = args.files
        save_taste(root, rules + [rule])
        print(f"{rule['id']} saved" + ("" if args.forbid else ". It has no --forbid pattern, so it is read by people and agents but not enforced"))
        return 0
    if args.action == "remove":
        keep = [r for r in rules if r["id"] not in args.items]
        if len(keep) == len(rules):
            print("no such rule")
            return 2
        save_taste(root, keep)
        return 0
    if args.action == "check":
        if not args.items:
            print("taste check needs one or more paths")
            return 2
        return finish(args, {}, check_taste(root, args.items))
    if args.json:
        print(json.dumps(rules, indent=2, ensure_ascii=True))
    for r in [] if args.json else rules:
        print(f"{r['id']} {'enforced' if r.get('forbid') else 'read    '} {r['rule']}\n   why: {r['why']}\n   said {r['date']}: \"{r['said']}\"")
    if not rules and not args.json:
        print("no taste rules yet")
    return 0


def cmd_gate(args) -> int:
    root = Path(args.root).resolve()
    findings, unverified, payload = [], [], {"target": args.target}
    sources = args.sources or ([args.target] if Path(args.target).is_file() else [])
    world, world_findings = check_world(root)
    if args.new or world is not None:
        findings += world_findings
    if world_findings:
        world = None

    if sources:
        files = source_files(sources)
        if not files:
            unverified.append("sources: no UI files found in " + ", ".join(map(str, sources)))
        for f in files:
            scanned, _ = slopscan.scan_file(str(f), args.register)
            scanned += slopscan.scan_prose(str(f))
            findings += [{"rule": x["rule"], "level": x["level"], "at": f"{x['file']}:{x['line']}", "message": x["message"], "fix": x["fix"]}
                         for x in scanned if x["level"] != "info"]
        findings += check_taste(root, sources)
        if slopscan.PROSE is None:
            unverified.append("wording: maxilun-content is not installed next to maxilun-craft")
        payload["sources"] = {str(f): hashlib.sha256(f.read_bytes()).hexdigest() for f in files}
    else:
        unverified.append("sources: pass --sources so the code, the wording, and the taste rules are checked too")

    try:
        feel = args.feel or args.register == "showcase"
        data = measure(args.target, shots_dir(args), ("look", "stress", "feel") if feel else ("look", "stress"), args.click)
        findings += data.get("feel", [])
        wide = data["look"]["wide"]
        now = merge_look(data["look"])
        findings += now
        # The same break under worst-case data is one problem, not two.
        known = {(f["at"], f["rule"]) for f in now}
        findings += [dict(f, message=f["message"] + ", with worst-case data") for f in breakage(data["stress"]) if (f["at"], f["rule"]) not in known]
        same = sameness(wide["fingerprint"], args.project)
        # Tools used every day may look like tools; a page that has to be remembered may not.
        if args.register == "utility":
            for f in same["findings"]:
                f["level"] = "warn"
        findings += same.pop("findings")
        if world:
            findings += check_signature(args.target, world["signature"]["selector"], args.click)
        payload.update(touch=data.get("touch"), shots=data["shots"], facts=wide["facts"], same=same,
                       questions=eye_questions(world, wide["fingerprint"], wide["facts"]))
        if args.record:
            if not args.project:
                unverified.append("record: --record needs --project")
            elif any(f["level"] == "error" for f in findings):
                payload["recorded"] = False
            else:
                record_look(args.project, wide["fingerprint"])
                payload["recorded"] = True
    except (CannotMeasure, render.TargetUnavailable) as exc:
        unverified.append(f"rendered page: {exc}")
    return finish(args, payload, findings, unverified)


def parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true")
    common.add_argument("--root", default=".")
    common.add_argument("--out")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="command", required=True)
    w = sub.add_parser("world", parents=[common])
    w.add_argument("--init", action="store_true")
    for name in ("look", "stress", "feel", "same", "gate"):
        c = sub.add_parser(name, parents=[common])
        c.add_argument("target")
        c.add_argument("--click", action="append", default=[], metavar="SELECTOR", help="click this before measuring; repeat for more steps")
        if name in ("same", "gate"):
            c.add_argument("--project")
        if name == "gate":
            c.add_argument("--sources", nargs="+")
            c.add_argument("--new", action="store_true", help="new or redesigned surface: world.json is required")
            c.add_argument("--register", choices=("utility", "showcase"), default="utility")
            c.add_argument("--feel", action="store_true", help="also press the controls (always on for showcase)")
            c.add_argument("--record", action="store_true", help="remember this look when the gate finds no errors")
    t = sub.add_parser("taste", parents=[common])
    t.add_argument("action", nargs="?", choices=("list", "add", "remove", "check"), default="list")
    t.add_argument("items", nargs="*")
    for flag in ("--said", "--rule", "--why", "--forbid", "--files"):
        t.add_argument(flag)
    return ap


def main(argv=None) -> int:
    for s in (sys.stdout, sys.stderr):
        if hasattr(s, "reconfigure"):
            s.reconfigure(encoding="utf-8", errors="replace")
    args = parser().parse_args(argv)
    try:
        return globals()[f"cmd_{args.command}"](args)
    except (CannotMeasure, render.TargetUnavailable) as exc:
        if args.json:
            print(json.dumps({"verdict": "UNVERIFIED", "exit": 2, "unverified": [str(exc)]}))
        else:
            print(f"UNVERIFIED {exc}")
        return 2


if __name__ == "__main__":
    sys.exit(main())
