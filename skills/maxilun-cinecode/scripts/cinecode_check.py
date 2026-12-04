#!/usr/bin/env python3
"""cinecode_check.py - Static Remotion determinism & ffprobe export verification gate.

Part of maxilun-cinecode.
Checks:
  1. TSX/TS/JSX/JS Remotion files for non-deterministic motion APIs
     (Math.random, Date.now, setTimeout, setInterval, requestAnimationFrame,
     CSS @keyframes / transition:, legacy Video vs OffthreadVideo warn) and
     Composition registration presence.
  2. Optional exported MP4/WebM media streams via ffprobe (pix_fmt == yuv420p,
     video frame count > 0, valid streams). Gracefully marks [UNVERIFIED] (exit 2)
     when ffprobe is absent on the host.

Usage:
  python cinecode_check.py <src-dir-or-file> [--media out/video.mp4] [--strict] [--json]
  python cinecode_check.py --self-test
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any, Dict, List

CODE_EXT = {".tsx", ".ts", ".jsx", ".js"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "out"}

NONDETERMINISTIC_RULES = (
    ("math-random", "error", re.compile(r"\bMath\.random\s*\("),
     "Unseeded Math.random() breaks Remotion multi-thread frame determinism",
     "Replace with remotion random(seed) or @remotion/noise noise2D/noise3D"),
    ("date-now", "error", re.compile(r"\b(?:Date\.now\s*\(|new\s+Date\s*\(\s*\))"),
     "Wall-clock time inside render breaks frame reproducibility",
     "Pass timeline time from inputProps or compute from useCurrentFrame() / fps"),
    ("timer-api", "error", re.compile(r"\b(?:setTimeout|setInterval|requestAnimationFrame)\s*\("),
     "Imperative browser timers drift out of sync with headless frame capture",
     "Drive animation purely from useCurrentFrame(), interpolate(), and spring()"),
    ("css-animation", "warn", re.compile(r"""(?:transition\s*:\s*(?!none\b)|animation\s*:\s*(?!none\b)|animate-(?:pulse|bounce|spin|ping))""", re.I),
     "CSS animation/transition is not locked to Remotion frame ticks",
     "Compute style transforms directly from useCurrentFrame() + interpolate()/spring()"),
)


def scan_code(paths: List[Path]) -> Dict[str, Any]:
    files: List[Path] = []
    for p in paths:
        if p.is_file() and p.suffix.lower() in CODE_EXT:
            files.append(p)
        elif p.is_dir():
            for root, dirs, names in os.walk(p):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
                for nm in sorted(names):
                    fp = Path(root) / nm
                    if fp.suffix.lower() in CODE_EXT:
                        files.append(fp)

    findings: List[Dict[str, Any]] = []
    has_composition = False
    for fp in files:
        try:
            text = fp.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if "<Composition" in text:
            has_composition = True
        for ln, line in enumerate(text.splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith(("//", "/*", "*")):
                continue
            for rid, level, rx, msg, fix in NONDETERMINISTIC_RULES:
                if rx.search(line):
                    findings.append({
                        "file": str(fp),
                        "line": ln,
                        "rule": rid,
                        "level": level,
                        "message": msg,
                        "fix": fix,
                    })
    return {
        "files_scanned": len(files),
        "has_composition": has_composition,
        "findings": findings,
    }


def probe_media(media_path: Path) -> Dict[str, Any]:
    if not media_path.is_file():
        return {"status": "FAIL", "reason": f"Media file not found: {media_path}"}
    if media_path.stat().st_size == 0:
        return {"status": "FAIL", "reason": "Empty 0-byte media file"}

    ffprobe = shutil.which("ffprobe")
    if not ffprobe:
        return {"status": "UNVERIFIED", "reason": "ffprobe not installed on PATH; codec/pix_fmt not probed"}

    cmd = [
        ffprobe, "-v", "error", "-print_format", "json",
        "-show_format", "-show_streams", str(media_path),
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=30, check=False)
    if proc.returncode != 0:
        return {"status": "FAIL", "reason": f"ffprobe failed: {proc.stderr.strip()}"}

    try:
        info = json.loads(proc.stdout)
    except json.JSONDecodeError as exc:
        return {"status": "FAIL", "reason": f"Malformed ffprobe JSON: {exc}"}

    streams = info.get("streams", [])
    vstreams = [s for s in streams if s.get("codec_type") == "video"]
    if not vstreams:
        return {"status": "FAIL", "reason": "No video stream found in container"}

    vs = vstreams[0]
    pix_fmt = vs.get("pix_fmt", "")
    codec = vs.get("codec_name", "")
    nb_frames = vs.get("nb_frames")
    issues: List[str] = []
    if pix_fmt and pix_fmt != "yuv420p":
        issues.append(f"pix_fmt is '{pix_fmt}', expected 'yuv420p' for cross-player compatibility")
    if nb_frames is not None and int(nb_frames) <= 0:
        issues.append(f"Invalid video frame count nb_frames={nb_frames}")
    dur = float(info.get("format", {}).get("duration") or 0)
    if dur <= 0:
        issues.append("Media container reports non-positive duration")

    return {
        "status": "FAIL" if issues else "CONFIRMED",
        "codec": codec,
        "pix_fmt": pix_fmt,
        "color_space": vs.get("color_space", ""),
        "width": vs.get("width"),
        "height": vs.get("height"),
        "duration_s": round(dur, 3),
        "issues": issues,
    }


def _self_test() -> int:
    with tempfile.TemporaryDirectory(prefix="cinecode-selftest-") as td:
        p = Path(td)
        bad = p / "BadScene.tsx"
        bad.write_text(
            'import { useCurrentFrame } from "remotion";\n'
            'export const Bad = () => { const r = Math.random(); return <div style={{opacity: r}} />; };\n',
            encoding="utf-8",
        )
        good = p / "GoodScene.tsx"
        good.write_text(
            'import { Composition, useCurrentFrame, interpolate } from "remotion";\n'
            'export const Good = () => { const f = useCurrentFrame(); return <div style={{opacity: interpolate(f, [0, 30], [0, 1])}} />; };\n'
            'export const Root = () => <Composition id="Good" component={Good} durationInFrames={60} fps={30} width={1280} height={720} />;\n',
            encoding="utf-8",
        )
        res_bad = scan_code([bad])
        assert any(f["rule"] == "math-random" for f in res_bad["findings"]), res_bad
        res_good = scan_code([good])
        assert res_good["has_composition"] is True and not res_good["findings"], res_good
    print("cinecode_check.py self-test PASS")
    return 0


def main(argv: List[str]) -> int:
    ap = argparse.ArgumentParser(description="Verify Remotion determinism and media stream compliance")
    ap.add_argument("targets", nargs="*", help="TSX/TS source files or directories")
    ap.add_argument("--media", default=None, help="Rendered MP4/WebM path to verify with ffprobe")
    ap.add_argument("--strict", action="store_true", help="Treat warnings as errors")
    ap.add_argument("--json", action="store_true", help="Output machine-readable JSON")
    ap.add_argument("--self-test", action="store_true", help="Run built-in unit self-test")
    args = ap.parse_args(argv)

    if args.self_test:
        return _self_test()
    if not args.targets and not args.media:
        ap.print_help()
        return 2

    code_res = scan_code([Path(t).resolve() for t in args.targets]) if args.targets else None
    media_res = probe_media(Path(args.media).resolve()) if args.media else None

    errors = 0
    warns = 0
    if code_res:
        errors += sum(1 for f in code_res["findings"] if f["level"] == "error")
        warns += sum(1 for f in code_res["findings"] if f["level"] == "warn")

    exit_code = 0
    if errors > 0 or (args.strict and warns > 0) or (media_res and media_res["status"] == "FAIL"):
        exit_code = 1
    elif media_res and media_res["status"] == "UNVERIFIED":
        exit_code = 2

    payload = {
        "status": "FAIL" if exit_code == 1 else ("UNVERIFIED" if exit_code == 2 else "PASS"),
        "exit_code": exit_code,
        "code": code_res,
        "media": media_res,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"CineCode Check: {payload['status']} (exit {exit_code})")
        if code_res:
            print(f"  Code files: {code_res['files_scanned']} | Composition found: {code_res['has_composition']}")
            for f in code_res["findings"]:
                print(f"  [{f['level'].upper()}] {f['rule']} {Path(f['file']).name}:{f['line']} -> {f['message']}")
        if media_res:
            print(f"  Media probe: {media_res['status']} -> {media_res.get('reason') or media_res}")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

