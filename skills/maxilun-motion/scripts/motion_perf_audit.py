#!/usr/bin/env python3
"""Maxilun Motion Performance Static Auditor (Zero Dependencies).

Detects browser animation performance anti-patterns in CSS, HTML, JS, TS, JSX, and TSX:
  PERF-M01 (ERROR): transition: all / transition-property: all
  PERF-M02 (ERROR): Animating layout-triggering properties (width/height/top/left/margin/padding)
  PERF-M03 (ERROR): Layout geometry reads directly inside scroll event listeners
  PERF-M04 (WARNING): Oversized backdrop-filter blur (>24px) or animated filter blur
  PERF-M05 (WARNING): Blanket will-change on root/universal selectors or will-change: all
  PERF-M06 (WARNING): Motion definitions present without prefers-reduced-motion handling
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Optional

if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            try:
                _stream.reconfigure(encoding="utf-8")
            except Exception:
                pass

SCAN_EXTENSIONS = {".css", ".scss", ".html", ".htm", ".js", ".jsx", ".ts", ".tsx", ".vue", ".svelte"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "__pycache__", "vendor"}

LAYOUT_PROPS = r"(?:width|height|top|left|right|bottom|margin|margin-top|margin-left|margin-right|margin-bottom|padding|padding-top|padding-left|padding-right|padding-bottom|border-width|font-size)"
LAYOUT_READ_RE = re.compile(
    r"\b(?:getBoundingClientRect|offsetTop|offsetLeft|offsetWidth|offsetHeight|clientWidth|clientHeight|scrollHeight|scrollWidth)\b"
)


@dataclass
class MotionFinding:
    rule_id: str
    severity: str  # ERROR | WARNING
    file: str
    line: int
    message: str


def _line_of_offset(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def scan_text(text: str, rel_path: str) -> List[MotionFinding]:
    findings: List[MotionFinding] = []
    has_motion_def = False

    # PERF-M01: transition: all / transition-property: all / Tailwind transition-all
    for m in re.finditer(r"transition(?:-property)?\s*:\s*all\b|\btransition-all\b", text, re.IGNORECASE):
        has_motion_def = True
        findings.append(MotionFinding(
            "PERF-M01", "ERROR", rel_path, _line_of_offset(text, m.start()),
            "Avoid 'transition: all' / 'transition-all'; explicitly transition transform and opacity.",
        ))

    # PERF-M02a: CSS transition targeting layout properties
    for m in re.finditer(rf"transition(?:-property)?\s*:[^;\n}}]*\b{LAYOUT_PROPS}\b", text, re.IGNORECASE):
        has_motion_def = True
        findings.append(MotionFinding(
            "PERF-M02", "ERROR", rel_path, _line_of_offset(text, m.start()),
            f"Transitioning layout property '{m.group(0).strip()[:60]}' triggers reflow; use transform/opacity.",
        ))

    # PERF-M02b: @keyframes mutating layout properties or animating filter: blur()
    for kf in re.finditer(r"@keyframes\s+[A-Za-z0-9_-]+\s*\{", text, re.IGNORECASE):
        has_motion_def = True
        start = kf.end()
        depth = 1
        pos = start
        while pos < len(text) and depth > 0:
            if text[pos] == "{":
                depth += 1
            elif text[pos] == "}":
                depth -= 1
            pos += 1
        body = text[start:pos]
        for lm in re.finditer(rf"\b{LAYOUT_PROPS}\s*:", body, re.IGNORECASE):
            findings.append(MotionFinding(
                "PERF-M02", "ERROR", rel_path, _line_of_offset(text, start + lm.start()),
                f"@keyframes mutates layout property '{lm.group(0).strip()}'; animate transform/clip-path instead.",
            ))
        for bm in re.finditer(r"(?:backdrop-)?filter\s*:[^;\n}]*blur\s*\(", body, re.IGNORECASE):
            findings.append(MotionFinding(
                "PERF-M04", "WARNING", rel_path, _line_of_offset(text, start + bm.start()),
                "Continuously animating CSS blur() inside @keyframes is GPU-heavy; crossfade a pre-blurred layer or clamp radius.",
            ))

    # PERF-M02c: Framer Motion / JS animate={{ width/height/top/left/margin/padding: ... }}
    for am in re.finditer(r"\banimate\s*=\s*\{\s*\{([^}]{1,300})\}\s*\}", text):
        has_motion_def = True
        inner = am.group(1)
        if re.search(r"\b(?:width|height|top|left|right|bottom|margin|padding)\s*:", inner):
            findings.append(MotionFinding(
                "PERF-M02", "ERROR", rel_path, _line_of_offset(text, am.start()),
                "Animating layout geometry in animate={{ ... }}; prefer transform (x/y/scale) or layoutId.",
            ))

    # PERF-M03: Scroll event handler performing layout reads directly
    for sm in re.finditer(r"addEventListener\s*\(\s*['\"]scroll['\"]\s*,", text):
        # Walk balanced parentheses from addEventListener( so arrow params () => { ... } do not terminate early.
        open_idx = text.find("(", sm.start())
        depth = 0
        pos = open_idx
        limit = min(len(text), open_idx + 1500)
        while pos < limit:
            ch = text[pos]
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth == 0:
                    break
            pos += 1
        block = text[sm.end():pos]
        if LAYOUT_READ_RE.search(block) and "requestAnimationFrame" not in block:
            findings.append(MotionFinding(
                "PERF-M03", "ERROR", rel_path, _line_of_offset(text, sm.start()),
                "Direct layout geometry read inside 'scroll' listener causes thrashing; use IntersectionObserver, ScrollTimeline, or cached ResizeObserver.",
            ))

    # PERF-M04: Oversized backdrop-filter blur (> 24px)
    for bm in re.finditer(r"backdrop-filter\s*:[^;\n}]*blur\(\s*(\d+(?:\.\d+)?)px\s*\)", text, re.IGNORECASE):
        radius = float(bm.group(1))
        if radius > 24.0:
            findings.append(MotionFinding(
                "PERF-M04", "WARNING", rel_path, _line_of_offset(text, bm.start()),
                f"backdrop-filter blur({radius:g}px) exceeds 24px GPU budget; reduce radius or scope surface area.",
            ))

    # PERF-M05: Blanket will-change
    for wm in re.finditer(r"(?:\*|html|body)\s*\{[^}]*will-change\s*:|will-change\s*:\s*all\b", text, re.IGNORECASE):
        findings.append(MotionFinding(
            "PERF-M05", "WARNING", rel_path, _line_of_offset(text, wm.start()),
            "Blanket will-change promotes excessive GPU layers; scope will-change to actively animating elements.",
        ))

    if re.search(r"@keyframes\b|animation(?:-name)?\s*:|transition\s*:|\bwhileInView\b|\banimate\s*=\s*\{\{", text):
        has_motion_def = True

    # PERF-M06: Motion present without reduced-motion guard
    if has_motion_def and not re.search(r"prefers-reduced-motion|useReducedMotion|reducedMotion", text):
        findings.append(MotionFinding(
            "PERF-M06", "WARNING", rel_path, 1,
            "Motion definitions found with no prefers-reduced-motion / useReducedMotion guard in file.",
        ))

    return findings


def scan_path(target: Path) -> Dict[str, object]:
    files: List[Path] = []
    if target.is_file():
        files = [target]
        base = target.parent
    else:
        base = target
        for p in sorted(target.rglob("*")):
            if p.is_file() and p.suffix.lower() in SCAN_EXTENSIONS and not (SKIP_DIRS & set(p.parts)):
                files.append(p)

    findings: List[MotionFinding] = []
    for f in files:
        rel = str(f.relative_to(base)).replace("\\", "/")
        text = f.read_text(encoding="utf-8", errors="replace")
        findings.extend(scan_text(text, rel))

    errors = sum(1 for x in findings if x.severity == "ERROR")
    warnings = sum(1 for x in findings if x.severity == "WARNING")
    return {
        "passed": errors == 0,
        "files_scanned": len(files),
        "errors": errors,
        "warnings": warnings,
        "findings": [asdict(x) for x in findings],
    }


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Maxilun Motion Performance Static Auditor")
    parser.add_argument("target", help="File or directory to scan")
    parser.add_argument("--strict", action="store_true", help="Fail on warnings as well as errors")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args(argv)

    target = Path(args.target).resolve()
    if not target.exists():
        print(f"Error: target not found: {target}", file=sys.stderr)
        return 2

    report = scan_path(target)
    passed = report["errors"] == 0 and (not args.strict or report["warnings"] == 0)
    report["passed"] = passed

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        status = "PASS" if passed else "FAIL"
        print(f"Motion Perf Audit: {status} | files={report['files_scanned']} errors={report['errors']} warnings={report['warnings']}")
        for f in report["findings"]:
            print(f"  [{f['severity']}] [{f['rule_id']}] {f['file']}:{f['line']} - {f['message']}")

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
