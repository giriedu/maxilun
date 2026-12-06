#!/usr/bin/env python3
"""campaign_qc.py - Deterministic cross-asset QC validator for maxilun-studio.

Usage:
  campaign_qc.py --check-dir <directory> [--json]
  campaign_qc.py --check-file <file> [--json]
  campaign_qc.py --selftest

Checks SVG, HTML, MD, and JSON campaign assets for:
  - Placeholder leftovers (Lorem ipsum, TBD, INSERT_HERE, [PLACEHOLDER])
  - Unicode emoji pollution in visual assets (CMP-003)
  - Valid SVG viewBox & accessible <title> metadata
  - Non-standard or clipped SVG aspect ratios against common platform presets

Zero external dependencies (Python stdlib only). Exit 0 when zero errors, exit 1 on errors.
"""
import argparse
import json
import os
import re
import sys

SCAN_EXT = (".svg", ".html", ".htm", ".md", ".json")
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "__pycache__"}

EMOJI_RX = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF"
    "\U00002B50\U00002B06\U00002705\U0000274C\U00002728\U000026A1]"
)
PLACEHOLDER_RX = re.compile(
    r"\b(?:lorem ipsum|john doe|jane doe|insert[_ ]here|your logo here|company name here|tbd)\b|\[PLACEHOLDER[^\]]*\]",
    re.I,
)
VIEWBOX_RX = re.compile(r'viewBox\s*=\s*["\']\s*[\d.-]+\s+[\d.-]+\s+([\d.]+)\s+([\d.]+)\s*["\']', re.I)

STANDARD_RATIOS = {
    "1:1": 1.0,
    "4:5": 0.8,
    "9:16": 9.0 / 16.0,
    "16:9": 16.0 / 9.0,
    "1.91:1": 1200.0 / 630.0,
    "A4": 2480.0 / 3508.0,
}


def scan_asset_text(content: str, path: str) -> dict:
    findings = []
    ext = os.path.splitext(path)[1].lower()

    def add(rule: str, severity: str, line: int, message: str, fix: str) -> None:
        findings.append(
            {
                "file": path,
                "line": line,
                "rule": rule,
                "severity": severity,
                "message": message,
                "fix": fix,
            }
        )

    for m in PLACEHOLDER_RX.finditer(content):
        ln = content[: m.start()].count("\n") + 1
        add(
            "STUDIO-PLACEHOLDER",
            "error",
            ln,
            f"leftover placeholder text '{m.group(0)}' in deliverable",
            "replace with real product copy or mark an honest photo slot explicitly",
        )

    if ext in (".svg", ".html", ".htm"):
        for m in EMOJI_RX.finditer(content):
            ln = content[: m.start()].count("\n") + 1
            add(
                "CMP-003",
                "error",
                ln,
                "Unicode emoji used inside visual asset markup (CMP-003)",
                "replace with a monochrome geometric SVG icon or plain typography",
            )
            break

    if ext == ".svg":
        vb = VIEWBOX_RX.search(content)
        if not vb:
            add(
                "STUDIO-SVG-VIEWBOX",
                "error",
                1,
                "SVG asset missing valid numeric viewBox attribute",
                "declare explicit viewBox='0 0 <width> <height>' matching target platform dimensions",
            )
        else:
            w, h = float(vb.group(1)), float(vb.group(2))
            if w <= 0 or h <= 0:
                add(
                    "STUDIO-SVG-DIMENSIONS",
                    "error",
                    1,
                    f"invalid SVG viewBox dimensions ({w}x{h})",
                    "use positive width and height matching platform specs",
                )
            else:
                ratio = w / h
                if not any(abs(ratio - r) <= 0.05 for r in STANDARD_RATIOS.values()):
                    add(
                        "STUDIO-NONSTANDARD-RATIO",
                        "warn",
                        1,
                        f"SVG aspect ratio {ratio:.2f} does not match standard social/slide/print presets",
                        "confirm intentional custom ratio or align to 1:1, 4:5, 9:16, 16:9, 1.91:1, or A4",
                    )
        if not re.search(r"<title\b", content, re.I):
            add(
                "STUDIO-SVG-TITLE",
                "warn",
                1,
                "SVG asset missing <title> accessibility element",
                "add <title> describing the campaign visual",
            )

    errors = sum(1 for f in findings if f["severity"] == "error")
    warnings = sum(1 for f in findings if f["severity"] == "warn")
    return {"file": path, "errors": errors, "warnings": warnings, "findings": findings}


def collect_files(target: str) -> list[str]:
    if os.path.isfile(target):
        return [target]
    out = []
    for root, dirs, names in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for nm in names:
            if nm.lower().endswith(SCAN_EXT):
                out.append(os.path.join(root, nm))
    return sorted(out)


def _selftest() -> int:
    bad_svg = '<svg xmlns="http://www.w3.org/2000/svg"><text>🚀 Lorem ipsum TBD</text></svg>'
    good_svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1350" role="img">'
        "<title>Q4 Product Release Carousel Slide 1</title>"
        '<rect width="1080" height="1350" fill="#161614"/>'
        '<text x="72" y="160" fill="#f5f3ee">Cut reconciliation time to 12 minutes</text>'
        "</svg>"
    )
    r_bad = scan_asset_text(bad_svg, "bad.svg")
    r_good = scan_asset_text(good_svg, "good.svg")
    bad_rules = {f["rule"] for f in r_bad["findings"]}
    expected = {"STUDIO-PLACEHOLDER", "CMP-003", "STUDIO-SVG-VIEWBOX", "STUDIO-SVG-TITLE"}
    if not expected.issubset(bad_rules):
        print(f"FAIL: expected {expected}, got {bad_rules}", file=sys.stderr)
        return 1
    if r_good["errors"] != 0 or r_good["warnings"] != 0:
        print(f"FAIL: clean SVG produced findings: {r_good}", file=sys.stderr)
        return 1
    print("PASS: campaign_qc.py selftest verified aspect-ratio, SVG a11y, placeholder, and CMP-003 gates")
    return 0


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description="Maxilun Studio campaign cross-asset QC validator")
    parser.add_argument("--check-dir", help="Directory of campaign assets to validate")
    parser.add_argument("--check-file", help="Single asset file to validate")
    parser.add_argument("--json", action="store_true", help="Emit JSON report")
    parser.add_argument("--selftest", action="store_true", help="Run built-in self-test")
    args = parser.parse_args(argv)

    if args.selftest:
        return _selftest()

    target = args.check_file or args.check_dir
    if not target:
        parser.print_help()
        return 2
    if not os.path.exists(target):
        print(f"path not found: {target}", file=sys.stderr)
        return 2

    files = collect_files(target)
    all_findings = []
    total_err = 0
    total_warn = 0
    for fpath in files:
        content = open(fpath, encoding="utf-8", errors="ignore").read()
        res = scan_asset_text(content, fpath)
        all_findings.extend(res["findings"])
        total_err += res["errors"]
        total_warn += res["warnings"]

    report = {
        "passed": total_err == 0,
        "files_checked": len(files),
        "errors": total_err,
        "warnings": total_warn,
        "findings": all_findings,
    }
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        for f in all_findings:
            print(f"{f['severity'].upper():5s} {f['rule']:24s} {f['file']}:{f['line']} — {f['message']}")
            print(f"      -> {f['fix']}")
        print(f"\n{len(files)} file(s) | errors={total_err} warnings={total_warn} | passed={report['passed']}")
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
