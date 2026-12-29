"""Run the bundled UI checks. A model's text or shell transcript is never a receipt."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import urlsplit

from ..tools.bash_tool import scrubbed_env
from .skills_loader import HARNESS_REPO

SCRIPTS = HARNESS_REPO / "skills/maxilun-craft/scripts"
UI_SUFFIXES = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".astro"}
SCHEMA = {
    "type": "function",
    "function": {
        "name": "verify_ui",
        "description": ("Run fresh slopscan, responsive Playwright renders and optional interaction replay. "
                        "Use a safe local fixture after all edits. Review the returned evidence before reporting."),
        "parameters": {
            "type": "object",
            "properties": {
                "target": {"type": "string", "description": "Workspace HTML path or exact loopback URL."},
                "sources": {"type": "array", "items": {"type": "string"},
                            "description": "Workspace UI source file paths for the target, required for URLs."},
                "selector": {"type": "string", "description": "CSS selector for a safe non-submit control."},
                "toggle": {"type": "boolean", "description": "Exercise an empty password visibility toggle."},
                "alternative": {"type": "string", "description": "Second local design for generic UI repairs."},
            },
            "required": ["target"], "additionalProperties": False,
        },
    },
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run_check(root, script, *args):
    exe = "node" if script.endswith(".cjs") else sys.executable
    program = SCRIPTS / script
    if program.resolve(strict=True) != program:
        raise ValueError("Invalid bundled script path")
    env = scrubbed_env()
    env.update(MAXILUN_LOCAL_PROBE="1", PYTHONUTF8="1")
    result = subprocess.run([exe, str(program), *args], cwd=root, capture_output=True,
                            encoding="utf-8", errors="replace", timeout=300, env=env)
    try:
        report = json.loads(result.stdout)
    except ValueError:
        report = {}
    if not isinstance(report, dict) or not report or result.returncode:
        reason = None
        if isinstance(report, dict):
            reason = report.get("error") or report.get("findings", [])[:3] or [
                r.get("error") for r in report.get("runs", []) if not r.get("ok")]
        raise ValueError(f"{script} exit {result.returncode}: {str(reason or result.stderr[-550:])[:800]}")
    return report


class UIProof:
    """One task only. Any subsequent edit, delegation or shell command invalidates the receipt."""

    def __init__(self, root, skill, task, preflight):
        self.root = Path(root).resolve()
        self.changed = set()
        self.receipt = {}
        self.problem = "No fresh verify_ui result"
        text = task.casefold()
        web = skill in {"maxilun-craft", "maxilun-frontend", "maxilun-motion"} or "slopscan.py" in preflight
        self.enabled = web and not re.search(r"\b(?:logo|pdf|figcraft|mp4|native)\b", text)
        generic = re.search(r"\b(?:ai slop|deslop|generik|generic|template banget|redesign|redesain|rombak)\b", text)
        self.compare = bool(generic and self.enabled and "Keep the existing layout" not in preflight)
        self.flags = re.findall(r"--require-(?:motion|scroll)\b", preflight)
        if "--register showcase" in preflight:
            self.flags.extend(["--register", "showcase"])
        self.motion = "--require-motion" in self.flags or (skill == "maxilun-motion" and
                      not re.search(r"\b(?:tanpa|without|no) (?:motion|animasi|animation)\b", text))
        self.replay = self.motion or "interaction-proof.md" in preflight
        build = re.search(r"\b(?:buat(?:kan)?|bikin|build|create|implement\w*|fix|perbaiki|ubah|tambahkan|add|redesign|rombak|repair)\b", text)
        planning = re.search(r"\b(?:why|kenapa|mengapa|jelaskan|diskusi|rapat|rembug|rencana|proposal|plan|explain)\b", text)
        self.required = bool(self.enabled and build and not planning and "await user ACC" not in preflight
                             and not re.search(r"\bskill\b", text))

    def instructions(self):
        if not self.enabled:
            return ""
        requirements = ["After implementation use verify_ui on the final local page and all changed UI sources."]
        if self.compare:
            requirements.append("Supply alternative for two distinct compositions at 360 and 1440 px.")
        requirements.append("Supply selector for a visible non-submit button if present. Use toggle=true for password visibility.")
        requirements.append("Use [UNVERIFIED] for missing evidence. Do not claim a visual review from metrics alone.")
        return " ".join(requirements)

    def claimed(self, answer):
        return self.enabled and bool(re.search(
            r"\b(?:done|completed|implemented|verified|selesai|berhasil diterapkan|sudah (?:dibuat|diperbaiki|diuji)|"
            r"(?:all|semua) (?:tests?|checks?|tes|pengujian) (?:pass(?:ed)?|lulus))\b", answer, re.I))

    def invalidate(self, paths=()):
        self.receipt.clear()
        self.problem = "Re-run verify_ui after changes or commands"
        for name in paths:
            path = (self.root / name).resolve()
            if path.suffix.lower() in UI_SUFFIXES or (self.enabled and path.suffix.lower() in {".ts", ".js"}):
                self.changed.add(path)
                self.required = True

    def current(self):
        if not self.receipt:
            return False
        try:
            if all(path.is_file() and digest(path) == expected for path, expected in self.receipt.items()):
                return True
        except OSError:
            pass
        self.problem = "Evidence or UI sources changed after verification"
        self.receipt.clear()
        return False

    def _file(self, name):
        path = (self.root / name).resolve(strict=True)
        if not path.is_relative_to(self.root) or not path.is_file() or path.suffix.lower() not in UI_SUFFIXES | {".js", ".ts"}:
            raise ValueError("Expected an in-workspace UI source file")
        return path

    def _target(self, name):
        if "://" not in name:
            path = self._file(name)
            if path.suffix.lower() not in {".htm", ".html"}:
                raise ValueError("Serve components on loopback or provide an HTML fixture")
            return str(path), path
        url = urlsplit(name)
        if (url.scheme not in ("http", "https") or url.hostname not in ("localhost", "127.0.0.1", "::1")
                or url.username is not None or "\\" in name):
            raise ValueError("Expected a loopback URL without credentials")
        return name, None

    def _render(self, target, widths, out):
        report = run_check(self.root, "render.py", target, "--json", "--out", str(out),
                           "--widths", ",".join(map(str, widths)))
        rows = report.get("viewports", [])
        if report.get("probed") is not True or [r["w"] for r in rows] != widths:
            raise ValueError("Missing Playwright viewport probes")
        shots = {}
        for row in rows:
            path = out / f"render-{row['w']}.png"
            if row.get("passed") is not True or not path.is_file() or digest(path) != row.get("png_sha256"):
                raise ValueError(f"Render failed at {row['w']}px: {row}")
            shots[path] = row["png_sha256"]
        return rows, shots

    def verify(self, target, sources=None, selector="", toggle=False, alternative=""):
        self.receipt.clear()
        self.required = True
        self.problem = "UI verification failed"
        try:
            target, html = self._target(target)
            paths = {self._file(name) for name in (sources or [])} | self.changed
            if html:
                paths.add(html)
            if not paths or any(p.resolve() != p or not p.is_relative_to(self.root) for p in paths):
                raise ValueError("Specify the UI sources for this URL")
            if self.compare and not alternative:
                raise ValueError("Provide an alternative composition")
            if (self.replay or toggle) and not selector:
                raise ValueError("Specify a safe control selector for replay")
            snapshot = {p: digest(p) for p in paths}
            scan = run_check(self.root, "slopscan.py", *map(str, sorted(paths)), *self.flags, "--json")
            if scan["counts"]["error"] or not scan["files"]:
                raise ValueError("UI source scan failed")
            register = ["--register", "showcase"] if "showcase" in self.flags else []
            engine = run_check(self.root, "design_engine.py", "gate", target, "--sources", *map(str, sorted(paths)),
                               "--root", str(self.root), *register, "--json")
            if engine.get("verdict") != "LOOK":
                raise ValueError("Rendered design measurement failed")
            folder = self.root / "maxilun-out"
            if folder.resolve() != folder:
                raise ValueError("Unsafe output directory")
            folder.mkdir(exist_ok=True)
            out = Path(tempfile.mkdtemp(prefix="ui-", dir=folder))
            rows, shots = self._render(target, [320, 360, 768, 1440], out)
            layouts = {r["w"]: r["layout"] for r in rows if r["w"] in (360, 1440)}
            comparison = {}
            if alternative:
                other, alt_file = self._target(alternative)
                if alt_file:
                    snapshot[alt_file] = digest(alt_file)
                variants, images = self._render(other, [360, 1440], out / "alternative")
                comparison = {v["w"]: v["layout"] for v in variants}
                if other == target or comparison == layouts or any(v["png_sha256"] in shots.values() for v in variants):
                    raise ValueError("Compare distinct compositions at both widths. A color swap is insufficient.")
                shots.update(images)
            if not selector and any(r.get("has_button") for r in rows):
                raise ValueError("A visible non-submit button needs browser replay. Supply selector.")
            if not toggle and any(r.get("password_toggle") for r in rows):
                raise ValueError("Replay the password toggle with toggle=true and an empty fixture.")
            runs = []
            if selector:
                flags = (["--motion"] if self.motion else []) + (["--toggle"] if toggle else [])
                proof = run_check(self.root, "probe-feedback.cjs", html.as_uri() if html else target,
                                  selector, *flags)
                runs = proof["runs"]
                expected = {(w, mode) for w in (360, 1440) for mode in ("reduce", "no-preference")}
                if (proof.get("ok") is not True or len(runs) != 4
                        or {(r["width"], r["mode"]) for r in runs} != expected
                        or not all(r["ok"] and r["feedback"] for r in runs)
                        or (self.motion and not all(r["motion"] for r in runs if r["mode"] == "no-preference"))):
                    raise ValueError("Interaction replay incomplete")
            self.receipt = {**snapshot, **shots}
            if not self.current():
                raise ValueError(self.problem)
            return {"ok": True, "target": target, "screenshots": [str(p) for p in shots],
                    "layout_tag_x_y_w_h": layouts, "alternative_layout": comparison,
                    "interaction": runs, "findings": scan["findings"][:8],
                    "design_notes": engine.get("findings", [])[:8], "look_at_the_screenshots_and_answer": engine.get("questions", [])}
        except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as exc:
            self.problem = str(exc)[:1000]
            return {"ok": False, "error": self.problem}
