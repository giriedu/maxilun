#!/usr/bin/env python3
"""Maxilun Accessibility Static Auditor (Zero Dependencies).

Scans HTML, JSX, TSX, Vue, Svelte, and CSS files for high-priority accessibility defects:
  A11Y-001 (ERROR): <img> missing alt attribute
  A11Y-002 (ERROR): Icon-only or empty <button> missing aria-label / aria-labelledby / title
  A11Y-003 (ERROR): Clickable <div>/<span> missing keyboard handler or interactive role
  A11Y-004 (ERROR): <dialog> or role="dialog" missing aria-label / aria-labelledby
  A11Y-005 (ERROR): Full HTML document missing <html lang="...">
  A11Y-006 (ERROR): Positive tabindex (>0) disrupts natural keyboard focus order
  A11Y-007 (WARNING): outline: none / outline: 0 without :focus-visible style in file
  A11Y-008 (WARNING): Multiple <h1> in one document or skipped heading hierarchy
  A11Y-009 (ERROR): Form <input> missing label / aria-label / aria-labelledby (HTML docs)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            try:
                _stream.reconfigure(encoding="utf-8")
            except Exception:
                pass

SCAN_EXTENSIONS = {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".css"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out", "__pycache__", "vendor"}
EXEMPT_INPUT_TYPES = {"hidden", "submit", "button", "reset", "image"}


@dataclass
class A11yFinding:
    rule_id: str
    severity: str  # ERROR | WARNING
    file: str
    line: int
    message: str


def _line_of_offset(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


class _HtmlA11yParser(HTMLParser):
    def __init__(self, rel_path: str) -> None:
        super().__init__(convert_charrefs=True)
        self.rel_path = rel_path
        self.findings: List[A11yFinding] = []
        self.has_html_tag = False
        self.html_has_lang = False
        self.label_for_ids: Set[str] = set()
        self.label_depth = 0
        self.inputs_to_check: List[Tuple[int, Dict[str, Optional[str]]]] = []
        self.headings: List[Tuple[int, int]] = []
        self.button_stack: List[Dict[str, object]] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        attr_map: Dict[str, Optional[str]] = {k.lower(): v for k, v in attrs}
        line, _ = self.getpos()

        if t == "html":
            self.has_html_tag = True
            if (attr_map.get("lang") or "").strip():
                self.html_has_lang = True

        if t == "label":
            self.label_depth += 1
            for_id = (attr_map.get("for") or "").strip()
            if for_id:
                self.label_for_ids.add(for_id)

        if t == "img" and "alt" not in attr_map:
            self.findings.append(A11yFinding(
                "A11Y-001", "ERROR", self.rel_path, line,
                "<img> is missing an 'alt' attribute (use alt=\"\" only if decorative).",
            ))

        if t == "button":
            self.button_stack.append({
                "line": line,
                "has_aria": bool(
                    (attr_map.get("aria-label") or "").strip()
                    or (attr_map.get("aria-labelledby") or "").strip()
                    or (attr_map.get("title") or "").strip()
                ),
                "text": "",
            })

        if t in ("div", "span") and "onclick" in attr_map:
            has_key = any(k in attr_map for k in ("onkeydown", "onkeyup", "onkeypress"))
            has_role = bool((attr_map.get("role") or "").strip())
            if not (has_key and has_role):
                self.findings.append(A11yFinding(
                    "A11Y-003", "ERROR", self.rel_path, line,
                    f"Clickable <{t}> lacks interactive role and keyboard handler; prefer <button>.",
                ))

        if t == "dialog" or (attr_map.get("role") or "").lower() == "dialog":
            if not ((attr_map.get("aria-label") or "").strip() or (attr_map.get("aria-labelledby") or "").strip()):
                self.findings.append(A11yFinding(
                    "A11Y-004", "ERROR", self.rel_path, line,
                    "Dialog element is missing 'aria-label' or 'aria-labelledby'.",
                ))

        if "tabindex" in attr_map:
            try:
                if int((attr_map.get("tabindex") or "0").strip()) > 0:
                    self.findings.append(A11yFinding(
                        "A11Y-006", "ERROR", self.rel_path, line,
                        f"Positive tabindex={attr_map.get('tabindex')!r} breaks natural focus order; use 0 or -1.",
                    ))
            except ValueError:
                pass

        if t in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.headings.append((line, int(t[1])))

        if t == "input":
            itype = (attr_map.get("type") or "text").lower().strip()
            if itype not in EXEMPT_INPUT_TYPES and self.label_depth == 0:
                self.inputs_to_check.append((line, attr_map))

    def handle_data(self, data: str) -> None:
        if self.button_stack:
            self.button_stack[-1]["text"] = str(self.button_stack[-1]["text"]) + data

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "label" and self.label_depth > 0:
            self.label_depth -= 1
        if t == "button" and self.button_stack:
            btn = self.button_stack.pop()
            if not btn["has_aria"] and not str(btn["text"]).strip():
                self.findings.append(A11yFinding(
                    "A11Y-002", "ERROR", self.rel_path, int(btn["line"]),
                    "Icon-only or empty <button> has no accessible name (add text, aria-label, or aria-labelledby).",
                ))

    def finalize(self) -> List[A11yFinding]:
        if self.has_html_tag and not self.html_has_lang:
            self.findings.append(A11yFinding(
                "A11Y-005", "ERROR", self.rel_path, 1,
                "HTML document <html> tag is missing a non-empty 'lang' attribute.",
            ))

        for line, attrs in self.inputs_to_check:
            input_id = (attrs.get("id") or "").strip()
            has_label = (
                bool((attrs.get("aria-label") or "").strip())
                or bool((attrs.get("aria-labelledby") or "").strip())
                or bool((attrs.get("title") or "").strip())
                or (bool(input_id) and input_id in self.label_for_ids)
            )
            if not has_label:
                self.findings.append(A11yFinding(
                    "A11Y-009", "ERROR", self.rel_path, line,
                    "<input> has no associated <label>, aria-label, or aria-labelledby.",
                ))

        h1_lines = [ln for ln, lvl in self.headings if lvl == 1]
        if self.has_html_tag and len(h1_lines) > 1:
            self.findings.append(A11yFinding(
                "A11Y-008", "WARNING", self.rel_path, h1_lines[1],
                f"Multiple <h1> elements detected ({len(h1_lines)}); keep one primary <h1> per document.",
            ))

        prev_lvl = 0
        for ln, lvl in self.headings:
            if prev_lvl and lvl > prev_lvl + 1:
                self.findings.append(A11yFinding(
                    "A11Y-008", "WARNING", self.rel_path, ln,
                    f"Heading level jumped from <h{prev_lvl}> to <h{lvl}> without intermediate rank.",
                ))
            prev_lvl = lvl

        return self.findings


def _scan_jsx_like(text: str, rel_path: str) -> List[A11yFinding]:
    findings: List[A11yFinding] = []

    # A11Y-001: <img ...> missing alt=
    for m in re.finditer(r"<img\b([^>]*)/?>", text, re.IGNORECASE | re.DOTALL):
        if not re.search(r"\balt\s*=", m.group(1)):
            findings.append(A11yFinding(
                "A11Y-001", "ERROR", rel_path, _line_of_offset(text, m.start()),
                "<img> is missing an 'alt' prop.",
            ))

    # A11Y-002: <button ...><svg .../></button> without aria-label/title/text
    for m in re.finditer(r"<button\b([^>]*)>([\s\S]*?)</button>", text, re.IGNORECASE):
        attrs, inner = m.group(1), m.group(2)
        if re.search(r"\b(?:aria-label|aria-labelledby|title)\s*=", attrs):
            continue
        stripped_tags = re.sub(r"<[^>]+>", "", inner).strip()
        if not stripped_tags:
            findings.append(A11yFinding(
                "A11Y-002", "ERROR", rel_path, _line_of_offset(text, m.start()),
                "Icon-only or empty <button> is missing an accessible name.",
            ))

    # A11Y-003: <div/span onClick=...> without role + keyboard handler
    for m in re.finditer(r"<(div|span)\b([^>]*\bonClick\s*=[^>]*)>", text, re.DOTALL):
        attrs = m.group(2)
        if not (re.search(r"\brole\s*=", attrs) and re.search(r"\b(?:onKeyDown|onKeyUp|onKeyPress)\s*=", attrs)):
            findings.append(A11yFinding(
                "A11Y-003", "ERROR", rel_path, _line_of_offset(text, m.start()),
                f"Clickable <{m.group(1)}> lacks role and keyboard handler; use <button> instead.",
            ))

    # A11Y-004: <dialog> or role="dialog" missing label
    for m in re.finditer(r"<(?:dialog\b[^>]*|[a-zA-Z0-9_-]+\b[^>]*\brole\s*=\s*['\"]dialog['\"][^>]*)>", text, re.DOTALL):
        tag_str = m.group(0)
        if not re.search(r"\b(?:aria-label|aria-labelledby)\s*=", tag_str):
            findings.append(A11yFinding(
                "A11Y-004", "ERROR", rel_path, _line_of_offset(text, m.start()),
                "Dialog element is missing 'aria-label' or 'aria-labelledby'.",
            ))

    # A11Y-006: positive tabIndex
    for m in re.finditer(r"\btab[Ii]ndex\s*=\s*(?:['\"](\d+)['\"]|\{\s*(\d+)\s*\})", text):
        val = int(m.group(1) or m.group(2))
        if val > 0:
            findings.append(A11yFinding(
                "A11Y-006", "ERROR", rel_path, _line_of_offset(text, m.start()),
                f"Positive tabIndex={val} breaks natural focus order; use 0 or -1.",
            ))

    return findings


def _scan_focus_outline(text: str, rel_path: str) -> List[A11yFinding]:
    findings: List[A11yFinding] = []
    if re.search(r"outline\s*:\s*(?:none|0)\b|\boutline-none\b", text, re.IGNORECASE):
        if not re.search(r":focus-visible|\bfocus-visible:", text, re.IGNORECASE):
            m = re.search(r"outline\s*:\s*(?:none|0)\b|\boutline-none\b", text, re.IGNORECASE)
            findings.append(A11yFinding(
                "A11Y-007", "WARNING", rel_path, _line_of_offset(text, m.start()) if m else 1,
                "Focus outline removed without a visible ':focus-visible' replacement in this file.",
            ))
    return findings


def scan_file(path: Path, base: Path) -> List[A11yFinding]:
    rel = str(path.relative_to(base)).replace("\\", "/")
    text = path.read_text(encoding="utf-8", errors="replace")
    ext = path.suffix.lower()
    findings: List[A11yFinding] = []

    if ext in (".html", ".htm"):
        parser = _HtmlA11yParser(rel)
        parser.feed(text)
        findings.extend(parser.finalize())
    elif ext in (".jsx", ".tsx", ".vue", ".svelte"):
        findings.extend(_scan_jsx_like(text, rel))

    findings.extend(_scan_focus_outline(text, rel))
    return findings


def scan_path(target: Path) -> Dict[str, object]:
    if target.is_file():
        files = [target]
        base = target.parent
    else:
        base = target
        files = [
            p for p in sorted(target.rglob("*"))
            if p.is_file() and p.suffix.lower() in SCAN_EXTENSIONS and not (SKIP_DIRS & set(p.parts))
        ]

    findings: List[A11yFinding] = []
    for f in files:
        findings.extend(scan_file(f, base))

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
    parser = argparse.ArgumentParser(description="Maxilun Accessibility Static Auditor")
    parser.add_argument("target", help="HTML/JSX/TSX/CSS file or directory to scan")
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
        print(f"A11y Audit: {status} | files={report['files_scanned']} errors={report['errors']} warnings={report['warnings']}")
        for f in report["findings"]:
            print(f"  [{f['severity']}] [{f['rule_id']}] {f['file']}:{f['line']} - {f['message']}")

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())

