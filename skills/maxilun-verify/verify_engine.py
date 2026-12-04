#!/usr/bin/env python3
"""Maxilun Headless & Surface Verification Engine.

Automates surface verification across 320px (reflow), 360px, 768px, and 1440px:
1. HTML syntax and DOM integrity (html.parser) + XML/XSS safety checks on SVG.
2. Static overflow (including unconditional 100vw/w-screen ban and breakpoint-aware
   width analysis), viewport meta, and iOS input font-size heuristics.
3. Consumes render.py --json single-pass Playwright probe telemetry when available:
   - Exit 0: [CONFIRMED] PASS (probed == True and 0 overflow/console/page errors).
   - Exit 1: FAIL (static DOM/overflow/security error or probed failure).
   - Exit 2: [UNVERIFIED] (static checks passed, but Playwright probe did not run).
"""

import argparse
import codecs
import json
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple


def _read_text_auto(path: Path) -> str:
    raw = path.read_bytes()
    if raw.startswith(codecs.BOM_UTF16_LE) or raw.startswith(codecs.BOM_UTF16_BE):
        return raw.decode("utf-16", errors="replace")
    if raw.startswith(codecs.BOM_UTF8):
        return raw.decode("utf-8-sig", errors="replace")
    return raw.decode("utf-8", errors="replace")


def _strip_media_min_width_blocks(css_or_html: str) -> str:
    """Masks CSS blocks inside `@media (... min-width: ...)` so tablet/desktop fixed widths are not misflagged as 320px leaks."""
    out: List[str] = []
    idx = 0
    n = len(css_or_html)
    pat = re.compile(r"@media\s*[^{]*min-width\s*:", re.IGNORECASE)
    while idx < n:
        m = pat.search(css_or_html, idx)
        if not m:
            out.append(css_or_html[idx:])
            break
        out.append(css_or_html[idx:m.start()])
        brace = css_or_html.find("{", m.end())
        if brace == -1:
            out.append(css_or_html[m.start():])
            break
        depth = 1
        j = brace + 1
        while j < n and depth > 0:
            if css_or_html[j] == "{":
                depth += 1
            elif css_or_html[j] == "}":
                depth -= 1
            j += 1
        out.append("/* @media-min-width-masked */")
        idx = j
    return "".join(out)


class DOMStructureAuditor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags_stack = []
        self.unclosed_tags = []
        self.tag_errors = []
        self.interactive_elements = []
        self.images = []
        self.has_viewport_meta = False
        self.viewport_content_ok = False
        self.inputs = []
        self.self_closing = {
            "area", "base", "br", "col", "embed", "hr", "img", "input",
            "link", "meta", "param", "source", "track", "wbr",
        }

    def handle_starttag(self, tag, attrs):
        attr_dict = {k: ("" if v is None else str(v)) for k, v in attrs}
        line, _ = self.getpos()

        if tag == "meta" and attr_dict.get("name", "").lower() == "viewport":
            self.has_viewport_meta = True
            content = attr_dict.get("content", "").lower().replace(" ", "")
            if "width=device-width" in content:
                self.viewport_content_ok = True

        cls = attr_dict.get("class", "")
        if tag in ("button", "a"):
            self.interactive_elements.append({
                "tag": tag,
                "class": cls,
                "aria-label": attr_dict.get("aria-label", ""),
                "line": line,
            })

        if tag == "img":
            self.images.append({
                "src": attr_dict.get("src", ""),
                "alt": dict(attrs).get("alt"),
                "line": line,
            })

        if tag in ("input", "select", "textarea"):
            self.inputs.append({
                "tag": tag,
                "type": attr_dict.get("type", "text"),
                "class": cls,
                "line": line,
            })

        if tag not in self.self_closing:
            self.tags_stack.append((tag, line))

    def handle_startendtag(self, tag, attrs):
        attr_dict = {k: ("" if v is None else str(v)) for k, v in attrs}
        line, _ = self.getpos()
        if tag == "meta" and attr_dict.get("name", "").lower() == "viewport":
            self.has_viewport_meta = True
            if "width=device-width" in attr_dict.get("content", "").lower().replace(" ", ""):
                self.viewport_content_ok = True
        if tag == "img":
            self.images.append({"src": attr_dict.get("src", ""), "alt": dict(attrs).get("alt"), "line": line})
        if tag in ("input", "select", "textarea"):
            self.inputs.append({"tag": tag, "type": attr_dict.get("type", "text"), "class": attr_dict.get("class", ""), "line": line})

    def handle_endtag(self, tag):
        if tag in self.self_closing:
            return
        if not self.tags_stack:
            self.tag_errors.append(f"Unexpected closing </{tag}> at line {self.getpos()[0]}")
            return
        last_tag, line = self.tags_stack[-1]
        if last_tag == tag:
            self.tags_stack.pop()
        else:
            self.unclosed_tags.append((last_tag, line))
            if any(t == tag for t, _ in self.tags_stack):
                while self.tags_stack and self.tags_stack[-1][0] != tag:
                    self.tags_stack.pop()
                if self.tags_stack:
                    self.tags_stack.pop()

    def finalize(self):
        self.close()
        while self.tags_stack:
            self.unclosed_tags.append(self.tags_stack.pop())


class VerifyEngine:
    VIEWPORTS = (
        ("Mobile (Reflow)", 320, 720),
        ("Mobile Standard", 360, 760),
        ("Tablet", 768, 1024),
        ("Desktop", 1440, 900),
    )

    @staticmethod
    def _find_render_script() -> Optional[Path]:
        cand = Path(__file__).resolve().parent.parent / "maxilun-craft" / "scripts" / "render.py"
        return cand if cand.is_file() else None

    @staticmethod
    def _normalize_probe_payload(payload: Dict[str, Any]) -> Tuple[str, List[Dict[str, Any]], str, Dict[str, Any]]:
        if not payload.get("probed"):
            reason = payload.get("backend") or payload.get("error") or "Renderer did not perform Playwright DOM probe"
            return "UNVERIFIED", [], str(reason), payload

        label_map = {w: name for name, w, _ in VerifyEngine.VIEWPORTS}
        measured: List[Dict[str, Any]] = []
        for vp in payload.get("viewports", []):
            w = vp["w"]
            measured.append({
                "name": label_map.get(w, f"Viewport ({w}px)"),
                "w": w,
                "h": vp["h"],
                "scrollW": vp.get("scrollW"),
                "clientW": vp.get("clientW"),
                "overflow": vp.get("overflow", 0),
                "page_errors": vp.get("page_errors", 0),
                "console_errors": vp.get("console_errors", 0),
                "passed": bool(vp.get("passed", False)),
            })
        rm = payload.get("reduced_motion") or {}
        rm_ok = rm.get("visible", True)
        all_ok = bool(measured) and all(v["passed"] for v in measured) and rm_ok and not payload.get("page_errors") and not payload.get("console_errors")
        return ("CONFIRMED" if all_ok else "FAIL"), measured, str(payload.get("backend") or "Playwright Chromium"), payload

    def _measure_via_render_py(self, path: Path) -> Tuple[str, List[Dict[str, Any]], str, Dict[str, Any]]:
        """Invokes maxilun-craft/scripts/render.py --widths 320,360,768,1440 --json once."""
        render_script = self._find_render_script()
        if not render_script:
            return "UNVERIFIED", [], "maxilun-craft/scripts/render.py not found", {}

        widths_arg = ",".join(str(w) for _, w, _ in self.VIEWPORTS)
        with tempfile.TemporaryDirectory(prefix="maxilun-verify-shots-") as td:
            cmd = [sys.executable, str(render_script), str(path), "--out", td, "--widths", widths_arg, "--json"]
            try:
                proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120, check=False)
            except Exception as exc:
                return "UNVERIFIED", [], f"render.py execution error: {exc}", {}

            try:
                payload = json.loads(proc.stdout) if proc.stdout.strip() else {}
            except json.JSONDecodeError:
                return "UNVERIFIED", [], f"Malformed JSON from render.py (exit {proc.returncode})", {}

            if proc.returncode == 2 or not payload.get("probed"):
                note = payload.get("backend") or payload.get("error") or proc.stderr.strip() or "No Playwright renderer"
                return "UNVERIFIED", [], str(note), payload
            return self._normalize_probe_payload(payload)

    def audit_surface_file(
        self, file_path: Path, static_only: bool = False, render_json_path: Optional[Path] = None
    ) -> Dict[str, Any]:
        """Performs static DOM/layout/security checks plus single-pass Playwright probe verification."""
        path = Path(file_path).resolve()
        if not path.is_file():
            raise FileNotFoundError(f"Surface file not found: {path}")

        raw_content = _read_text_auto(path)
        total_lines = len(raw_content.splitlines())
        is_svg = path.suffix.lower() == ".svg"

        auditor = DOMStructureAuditor()
        auditor.feed(raw_content)
        auditor.finalize()

        # 1. Markup, XML & Active-Content Security Integrity
        security_risks = []
        if is_svg:
            xml_ok = True
            try:
                ET.fromstring(raw_content)
            except ET.ParseError as exc:
                xml_ok = False
                auditor.tag_errors.append(f"SVG XML ParseError: {exc}")
            if re.search(r"<script\b|<foreignObject\b|\bon[a-z]+\s*=|javascript:", raw_content, re.IGNORECASE):
                security_risks.append("Active script, event handler, foreignObject, or javascript: URL forbidden inside SVG")
            dom_passed = xml_ok and "<svg" in raw_content.lower() and "viewbox=" in raw_content.lower() and not security_risks
        else:
            dom_passed = len(auditor.unclosed_tags) == 0 and len(auditor.tag_errors) == 0

        # 2. Static Overflow & Viewport Heuristics (320px reflow ceiling; zero overflow-x-hidden bypass)
        overflow_risks = []
        if not is_svg:
            if not auditor.has_viewport_meta:
                overflow_risks.append("Missing <meta name='viewport' content='width=device-width, initial-scale=1'>")
            elif not auditor.viewport_content_ok:
                overflow_risks.append("<meta name='viewport'> must specify width=device-width for 320px reflow")

            if re.search(r'\b(?:min-)?width\s*:\s*100vw\b|\bw-screen\b', raw_content, re.IGNORECASE):
                overflow_risks.append("Contains 100vw/w-screen leak (masks scrollbar overflow; use 100% / w-full)")

            mobile_surface = _strip_media_min_width_blocks(re.sub(r"/\*[\s\S]*?\*/", " ", raw_content))
            mobile_surface = re.sub(r"<svg\b[\s\S]*?</svg>", " ", mobile_surface, flags=re.IGNORECASE)
            width_patterns = re.finditer(
                r'(?<![a-z-])(?:width|min-width)\s*:\s*([3-9]\d{2}|\d{4,})px\b|'
                r'\bw-\[([3-9]\d{2}|\d{4,})px\]',
                mobile_surface,
                re.IGNORECASE,
            )
            for m in width_patterns:
                val = int(next(g for g in m.groups() if g is not None))
                if val > 320:
                    overflow_risks.append(f"Unscoped fixed/min width {val}px risks horizontal overflow on 320px reflow viewport")
                    break

            vw_match = re.search(r'(?<![\d.])(1\d{2}|[2-9]\d{2})vw\b', mobile_surface, re.IGNORECASE)
            if vw_match:
                overflow_risks.append(f"Viewport width {vw_match.group(0)} exceeds 100vw")

        # 3. Accessibility & Mobile Input Checks
        a11y_warnings = []
        if is_svg:
            if not re.search(r"<title\b", raw_content, re.IGNORECASE):
                a11y_warnings.append("SVG missing <title> accessible label")
            if 'role="img"' not in raw_content and "aria-hidden=" not in raw_content:
                a11y_warnings.append("SVG missing role='img' or aria-hidden attribute")
        else:
            for inp in auditor.inputs:
                classes = inp.get("class", "").split()
                if "text-xs" in classes and not any(c.startswith(("sm:text-sm", "sm:text-base", "sm:text-lg", "text-base", "text-sm")) for c in classes):
                    a11y_warnings.append(f"Input at line {inp['line']} has text-xs (font < 16px triggers iOS auto-zoom)")

            for img in auditor.images:
                if img.get("alt") is None:
                    a11y_warnings.append(f"Image at line {img['line']} missing alt attribute")

        static_passed = dom_passed and len(overflow_risks) == 0 and len(security_risks) == 0

        # 4. Single-Pass Render Probe Consumption (3-exit gate: 0 PASS, 1 FAIL, 2 UNVERIFIED)
        # Fail closed cleanly when static/DOM/security checks already failed: never execute unsafe markup in a browser.
        probe_payload: Dict[str, Any] = {}
        if not static_passed and render_json_path is None:
            browser_status, viewports, browser_note = (
                "UNVERIFIED",
                [],
                "Browser skipped because static/security gate failed",
            )
        elif render_json_path is not None:
            raw_probe = json.loads(Path(render_json_path).read_text(encoding="utf-8"))
            browser_status, viewports, browser_note, probe_payload = self._normalize_probe_payload(raw_probe)
        elif static_only:
            browser_status, viewports, browser_note = "UNVERIFIED", [], "Static-only mode (--static); browser not launched"
        else:
            browser_status, viewports, browser_note, probe_payload = self._measure_via_render_py(path)

        if not static_passed or browser_status == "FAIL":
            exit_code = 1
            verdict = "FAIL"
            overall_passed = False
        elif browser_status == "CONFIRMED":
            exit_code = 0
            verdict = "PASS"
            overall_passed = True
        else:
            exit_code = 2
            verdict = "UNVERIFIED"
            overall_passed = False

        return {
            "file": str(path.name),
            "total_lines": total_lines,
            "dom_integrity": {
                "passed": dom_passed,
                "unclosed_tags": auditor.unclosed_tags,
                "errors": auditor.tag_errors + security_risks,
            },
            "overflow_checks": {
                "passed": static_passed and browser_status == "CONFIRMED",
                "risks": overflow_risks,
                "viewports": viewports,
                "browser_status": browser_status,
                "browser_note": browser_note,
            },
            "probe_telemetry": probe_payload,
            "accessibility": {
                "warnings": a11y_warnings,
                "interactive_count": len(auditor.interactive_elements),
                "images_count": len(auditor.images),
            },
            "status": verdict,
            "exit_code": exit_code,
            "passed": overall_passed,
        }

    def format_markdown_report(self, res: Dict[str, Any]) -> str:
        """Formats the verification result into the standard Maxilun Evidence table."""
        dom_res = res["dom_integrity"]
        overflow_res = res["overflow_checks"]
        a11y_res = res["accessibility"]

        status_dom = "[CONFIRMED] PASS" if dom_res["passed"] else "[FAIL]"
        lines = [
            f"### Surface Verification Evidence — {res['file']}",
            "",
            "| Check | Method & Target | Actual Result | Status |",
            "|---|---|---|:---:|",
            f"| Markup & DOM Integrity | Parser/XML scan over {res['file']} | Lines: {res['total_lines']}, Unclosed: {len(dom_res['unclosed_tags'])}, Errors: {len(dom_res['errors'])} | {status_dom} |",
        ]

        if overflow_res["viewports"]:
            for vp in overflow_res["viewports"]:
                vp_status = "[CONFIRMED] PASS" if vp["passed"] else "[FAIL]"
                lines.append(
                    f"| {vp['name']} ({vp['w']}px) | {overflow_res['browser_note']} {vp['w']}x{vp['h']} | "
                    f"scrollW={vp['scrollW']}, clientW={vp['clientW']}, overflow={vp['overflow']}px | {vp_status} |"
                )
        else:
            static_note = "Static heuristic OK (0 risks)" if not overflow_res["risks"] else f"{len(overflow_res['risks'])} static risk(s)"
            lines.append(
                f"| Responsive Reflow (320/360/768/1440px) | {overflow_res['browser_note']} | {static_note}; runtime scrollW not measured | [UNVERIFIED] |"
            )

        a11y_status = "[CONFIRMED] PASS" if len(a11y_res["warnings"]) == 0 else "[WARNING]"
        lines.append(
            f"| Accessibility & Media Static Check | Static tag & attribute scan | Warnings: {len(a11y_res['warnings'])}, Controls: {a11y_res['interactive_count']} | {a11y_status} |"
        )
        lines.append("")
        lines.append(f"**Verification Verdict**: `{res['status']}` (exit code `{res['exit_code']}`) — {overflow_res['browser_note']}.")
        if dom_res["errors"]:
            lines.append("DOM/Security errors: " + "; ".join(dom_res["errors"]))
        if overflow_res["risks"]:
            lines.append("Static risks: " + "; ".join(overflow_res["risks"]))
        if a11y_res["warnings"]:
            lines.append("Accessibility warnings: " + "; ".join(a11y_res["warnings"]))
        return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Maxilun Headless & Surface Verification Engine",
        allow_abbrev=False,
    )
    parser.add_argument("target", help="Target HTML or SVG file to verify")
    parser.add_argument("--json", action="store_true", help="Output JSON verdict")
    parser.add_argument("--static", action="store_true", help="Skip headless browser measurement")
    parser.add_argument("--render-json", default=None, help="Consume pre-captured render.py --json telemetry file")
    args = parser.parse_args()

    engine = VerifyEngine()
    try:
        report_data = engine.audit_surface_file(
            Path(args.target),
            static_only=args.static,
            render_json_path=Path(args.render_json) if args.render_json else None,
        )
    except Exception as e:
        print(f"Error during verification: {e}", file=sys.stderr)
        sys.exit(1)

    if args.json:
        print(json.dumps(report_data, indent=2))
    else:
        print(engine.format_markdown_report(report_data))

    sys.exit(report_data["exit_code"])


if __name__ == "__main__":
    main()
