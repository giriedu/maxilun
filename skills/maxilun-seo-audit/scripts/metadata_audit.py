#!/usr/bin/env python3
"""Maxilun HTML Metadata & Structured Data Auditor (Zero Dependencies).

Validates built HTML pages for SEO and social-share metadata integrity:
  META-001 (ERROR): Missing or duplicate <title>
  META-002 (WARNING): <title> length outside 15..65 characters (empty is ERROR)
  META-003 (ERROR): Missing, empty, or duplicate <meta name="description">
  META-004 (WARNING): Meta description length outside 50..165 characters
  META-005 (ERROR): Duplicate or non-absolute <link rel="canonical">
  META-006 (WARNING): Missing canonical, core Open Graph (og:title/og:description/og:image), or twitter:card
  META-007 (ERROR): Malformed JSON-LD or missing @context/@type
  META-008 (ERROR): Conflicting robots directives (index + noindex) or missing viewport meta
  META-009 (WARNING): Missing favicon link or zoom-disabling viewport directive
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Tuple

if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            try:
                _stream.reconfigure(encoding="utf-8")
            except Exception:
                pass

SKIP_DIRS = {"node_modules", ".git", ".next", "__pycache__", "vendor"}


@dataclass
class MetaFinding:
    rule_id: str
    severity: str  # ERROR | WARNING
    file: str
    line: int
    message: str


class _HeadMetadataParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.title_buf = ""
        self.title_line = 1
        self.titles: List[Tuple[int, str]] = []

        self.in_jsonld = False
        self.jsonld_buf = ""
        self.jsonld_line = 1
        self.jsonld_blocks: List[Tuple[int, str]] = []

        self.descriptions: List[Tuple[int, str]] = []
        self.canonicals: List[Tuple[int, str]] = []
        self.viewports: List[Tuple[int, str]] = []
        self.robots: List[Tuple[int, str]] = []
        self.og_props: Dict[str, Tuple[int, str]] = {}
        self.twitter_props: Dict[str, Tuple[int, str]] = {}
        self.has_favicon = False

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        amap = {k.lower(): (v or "").strip() for k, v in attrs}
        line, _ = self.getpos()

        if t == "title":
            self.in_title = True
            self.title_buf = ""
            self.title_line = line

        elif t == "script" and amap.get("type", "").lower() == "application/ld+json":
            self.in_jsonld = True
            self.jsonld_buf = ""
            self.jsonld_line = line

        elif t == "meta":
            name = amap.get("name", "").lower()
            prop = amap.get("property", "").lower()
            content = amap.get("content", "")
            if name == "description":
                self.descriptions.append((line, content))
            elif name == "viewport":
                self.viewports.append((line, content))
            elif name == "robots":
                self.robots.append((line, content.lower()))
            if prop.startswith("og:"):
                self.og_props[prop] = (line, content)
            if name.startswith("twitter:") or prop.startswith("twitter:"):
                key = name if name.startswith("twitter:") else prop
                self.twitter_props[key] = (line, content)

        elif t == "link":
            rels = set(amap.get("rel", "").lower().split())
            href = amap.get("href", "")
            if "canonical" in rels:
                self.canonicals.append((line, href))
            if "icon" in rels or "apple-touch-icon" in rels:
                self.has_favicon = True

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_buf += data
        elif self.in_jsonld:
            self.jsonld_buf += data

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "title" and self.in_title:
            self.titles.append((self.title_line, " ".join(self.title_buf.split())))
            self.in_title = False
        elif t == "script" and self.in_jsonld:
            self.jsonld_blocks.append((self.jsonld_line, self.jsonld_buf.strip()))
            self.in_jsonld = False


def audit_html(text: str, rel_path: str) -> List[MetaFinding]:
    p = _HeadMetadataParser()
    p.feed(text)
    findings: List[MetaFinding] = []

    # META-001 / META-002: Title
    if not p.titles:
        findings.append(MetaFinding("META-001", "ERROR", rel_path, 1, "Missing <title> element."))
    else:
        if len(p.titles) > 1:
            findings.append(MetaFinding("META-001", "ERROR", rel_path, p.titles[1][0], f"Duplicate <title> elements ({len(p.titles)})."))
        tline, title_val = p.titles[0]
        if not title_val:
            findings.append(MetaFinding("META-001", "ERROR", rel_path, tline, "Empty <title> element."))
        elif len(title_val) < 15 or len(title_val) > 65:
            findings.append(MetaFinding("META-002", "WARNING", rel_path, tline, f"<title> length is {len(title_val)} chars (target 15..65)."))

    # META-003 / META-004: Description
    if not p.descriptions:
        findings.append(MetaFinding("META-003", "ERROR", rel_path, 1, "Missing <meta name=\"description\">."))
    else:
        if len(p.descriptions) > 1:
            findings.append(MetaFinding("META-003", "ERROR", rel_path, p.descriptions[1][0], f"Duplicate meta descriptions ({len(p.descriptions)})."))
        dline, desc_val = p.descriptions[0]
        if not desc_val:
            findings.append(MetaFinding("META-003", "ERROR", rel_path, dline, "Empty <meta name=\"description\"> content."))
        elif len(desc_val) < 50 or len(desc_val) > 165:
            findings.append(MetaFinding("META-004", "WARNING", rel_path, dline, f"Meta description length is {len(desc_val)} chars (target 50..165)."))

    # META-005 / META-006: Canonical + Open Graph + Twitter
    if not p.canonicals:
        findings.append(MetaFinding("META-006", "WARNING", rel_path, 1, "Missing <link rel=\"canonical\"> tag."))
    else:
        if len(p.canonicals) > 1:
            findings.append(MetaFinding("META-005", "ERROR", rel_path, p.canonicals[1][0], f"Duplicate canonical links ({len(p.canonicals)})."))
        cline, href = p.canonicals[0]
        if not (href.startswith("https://") or href.startswith("http://")):
            findings.append(MetaFinding("META-005", "ERROR", rel_path, cline, f"Canonical href must be an absolute http(s) URL, got {href!r}."))

    missing_og = [k for k in ("og:title", "og:description", "og:image") if k not in p.og_props or not p.og_props[k][1]]
    if missing_og:
        findings.append(MetaFinding("META-006", "WARNING", rel_path, 1, f"Missing Open Graph tag(s): {', '.join(missing_og)}."))
    if "twitter:card" not in p.twitter_props or not p.twitter_props["twitter:card"][1]:
        findings.append(MetaFinding("META-006", "WARNING", rel_path, 1, "Missing <meta name=\"twitter:card\"> tag."))

    # META-007: JSON-LD
    for jline, raw in p.jsonld_blocks:
        try:
            obj = json.loads(raw)
        except json.JSONDecodeError as exc:
            findings.append(MetaFinding("META-007", "ERROR", rel_path, jline, f"Invalid JSON-LD syntax: {exc}"))
            continue
        if isinstance(obj, dict):
            has_context = "@context" in obj
            has_type = "@type" in obj or isinstance(obj.get("@graph"), list)
            if not (has_context and has_type):
                findings.append(MetaFinding("META-007", "ERROR", rel_path, jline, "JSON-LD object must include '@context' and '@type' (or '@graph')."))
        elif not isinstance(obj, list):
            findings.append(MetaFinding("META-007", "ERROR", rel_path, jline, "JSON-LD root must be a JSON object or array."))

    # META-008: Viewport & Robots
    if not p.viewports:
        findings.append(MetaFinding("META-008", "ERROR", rel_path, 1, "Missing <meta name=\"viewport\"> tag."))
    else:
        vline, vcontent = p.viewports[0]
        vlow = vcontent.lower()
        if "user-scalable=no" in vlow or "maximum-scale=1" in vlow:
            findings.append(MetaFinding("META-009", "WARNING", rel_path, vline, "Viewport disables pinch-to-zoom; remove user-scalable=no / maximum-scale=1."))

    all_tokens = set()
    for _, rval in p.robots:
        for tok in rval.replace(",", " ").split():
            all_tokens.add(tok.strip())
    if "index" in all_tokens and "noindex" in all_tokens:
        findings.append(MetaFinding("META-008", "ERROR", rel_path, p.robots[0][0], "Conflicting robots directives: both 'index' and 'noindex' present."))

    # META-009: Favicon
    if not p.has_favicon:
        findings.append(MetaFinding("META-009", "WARNING", rel_path, 1, "Missing favicon (<link rel=\"icon\">)."))

    return findings


def scan_path(target: Path) -> Dict[str, object]:
    if target.is_file():
        files = [target]
        base = target.parent
    else:
        base = target
        files = [
            p for p in sorted(target.rglob("*.htm*"))
            if p.is_file() and not (SKIP_DIRS & set(p.parts))
        ]

    findings: List[MetaFinding] = []
    for f in files:
        rel = str(f.relative_to(base)).replace("\\", "/")
        findings.extend(audit_html(f.read_text(encoding="utf-8", errors="replace"), rel))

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
    parser = argparse.ArgumentParser(description="Maxilun HTML Metadata & JSON-LD Auditor")
    parser.add_argument("target", help="HTML file or build directory to scan")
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
        print(f"Metadata Audit: {status} | files={report['files_scanned']} errors={report['errors']} warnings={report['warnings']}")
        for f in report["findings"]:
            print(f"  [{f['severity']}] [{f['rule_id']}] {f['file']}:{f['line']} - {f['message']}")

    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())

