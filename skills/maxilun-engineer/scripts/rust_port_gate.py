#!/usr/bin/env python3
"""Maxilun Rust Port & Differential Verification Gate (Zero Dependencies).

Mechanical verification for Rust migrations and spec-first Rust CLIs:
  audit <rust-dir> [--original <path>] [--run-cargo] [--json]
  diff <cases.jsonl> [--cwd <dir>] [--float-tolerance <eps>] [--timeout <s>] [--json] -- <cmd...>
  obligations <ledger.json> [--json]

Security invariants:
- Subprocesses always run with shell=False and explicit argv lists.
- Target paths and cwd are validated against workspace boundaries.
- Environment passed to child binaries is scrubbed to minimal runtime keys.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

if sys.platform == "win32":
    for _stream in (sys.stdout, sys.stderr):
        if hasattr(_stream, "reconfigure"):
            try:
                _stream.reconfigure(encoding="utf-8")
            except Exception:
                pass

SAFE_ENV_KEYS = {
    "PATH",
    "HOME",
    "USERPROFILE",
    "SYSTEMROOT",
    "COMSPEC",
    "TEMP",
    "TMP",
    "TMPDIR",
    "CARGO_HOME",
    "RUSTUP_HOME",
    "LANG",
    "LC_ALL",
    "NO_COLOR",
}


@dataclass
class Finding:
    rule_id: str
    severity: str  # ERROR | WARNING
    file: str
    line: int
    message: str


def scrubbed_env() -> Dict[str, str]:
    """Return a minimal environment without leaking user secrets into test binaries."""
    env: Dict[str, str] = {}
    for key in SAFE_ENV_KEYS:
        val = os.environ.get(key)
        if val is not None:
            env[key] = val
    env.setdefault("NO_COLOR", "1")
    return env


def ensure_within_root(target: Path, root: Path, label: str) -> Path:
    resolved_root = root.resolve()
    resolved_target = target.resolve()
    try:
        resolved_target.relative_to(resolved_root)
    except ValueError as exc:
        raise ValueError(f"{label} escapes workspace root ({resolved_root}): {resolved_target}") from exc
    return resolved_target


def _strip_comments_and_strings(line: str) -> str:
    """Remove string literals and // line comments for structural token matching."""
    out = re.sub(r'"(?:\\.|[^"\\])*"', '""', line)
    idx = out.find("//")
    if idx != -1:
        out = out[:idx]
    return out


def _prod_lines_with_numbers(source: str) -> List[Tuple[int, str]]:
    """Return (1-based line_no, raw_line) excluding #[cfg(test)] modules/blocks."""
    lines = source.splitlines()
    result: List[Tuple[int, str]] = []
    pending_cfg_test = False
    skip_depth = 0
    in_block_comment = False

    for lineno, raw in enumerate(lines, 1):
        # Track simple /* ... */ block comments without full lexer overhead.
        clean = raw
        if in_block_comment:
            end = clean.find("*/")
            if end == -1:
                continue
            clean = clean[end + 2 :]
            in_block_comment = False
        while "/*" in clean:
            start = clean.find("/*")
            end = clean.find("*/", start + 2)
            if end == -1:
                clean = clean[:start]
                in_block_comment = True
                break
            clean = clean[:start] + " " + clean[end + 2 :]

        code = _strip_comments_and_strings(clean)

        if skip_depth > 0:
            skip_depth += code.count("{") - code.count("}")
            if skip_depth <= 0:
                skip_depth = 0
            continue

        if re.search(r"#\[\s*cfg\s*\(\s*test\s*\)\s*\]", code):
            pending_cfg_test = True
            if "{" in code:
                skip_depth = code.count("{") - code.count("}")
                pending_cfg_test = False
            continue

        if pending_cfg_test:
            if "{" in code:
                skip_depth = max(1, code.count("{") - code.count("}"))
                pending_cfg_test = False
                continue
            if ";" in code:
                pending_cfg_test = False
                continue
            continue

        result.append((lineno, raw))
    return result


def audit_rust_file(path: Path, display_root: Path) -> Tuple[List[Finding], int]:
    """Audit a single Rust file for port safety and hygiene invariants."""
    findings: List[Finding] = []
    text = path.read_text(encoding="utf-8", errors="replace")
    all_lines = text.splitlines()
    prod_lines = _prod_lines_with_numbers(text)
    rel = str(path.relative_to(display_root)).replace("\\", "/")

    for lineno, raw in prod_lines:
        code = _strip_comments_and_strings(raw)
        if not code.strip():
            continue

        # RS-001: unsafe without nearby // SAFETY: comment
        if re.search(r"\bunsafe\b", code):
            window_start = max(0, lineno - 4)
            context = "\n".join(all_lines[window_start:lineno])
            if "SAFETY:" not in context:
                findings.append(Finding(
                    "RS-001", "ERROR", rel, lineno,
                    "unsafe usage requires an adjacent '// SAFETY:' invariant comment",
                ))

        # RS-002: unimplemented! / todo! in production code
        if re.search(r"\b(?:unimplemented|todo)!\s*\(", code):
            findings.append(Finding(
                "RS-002", "ERROR", rel, lineno,
                "unimplemented!() or todo!() forbidden in production Rust port",
            ))

        # RS-003: unwrap / expect / panic! in production code without // INFALLIBLE:
        if re.search(r"\.(?:unwrap|expect)\s*\(|\bpanic!\s*\(", code):
            prev_line = all_lines[lineno - 2] if lineno >= 2 else ""
            if "INFALLIBLE:" not in raw and "INFALLIBLE:" not in prev_line:
                findings.append(Finding(
                    "RS-003", "ERROR", rel, lineno,
                    "Production unwrap()/expect()/panic!() found; return Err or justify with '// INFALLIBLE:'",
                ))

        # RS-004: #[allow(...)] instead of #[expect(..., reason = "...")]
        if re.search(r"#!?\s*\[\s*allow\s*\(", code):
            findings.append(Finding(
                "RS-004", "WARNING", rel, lineno,
                "Prefer #[expect(lint, reason = \"...\")] over #[allow(...)]",
            ))

    non_empty_prod = sum(1 for _, l in prod_lines if l.strip() and not l.strip().startswith("//"))
    return findings, non_empty_prod


def cmd_audit(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    target = ensure_within_root(Path(args.target), root, "audit target")
    if not target.exists():
        print(f"Error: path not found: {target}", file=sys.stderr)
        return 2

    rs_files = [target] if target.is_file() else sorted(
        p for p in target.rglob("*.rs") if "target" not in p.parts
    )
    display_root = target.parent if target.is_file() else target

    findings: List[Finding] = []
    total_prod_lines = 0
    for rs in rs_files:
        f_list, n_lines = audit_rust_file(rs, display_root)
        findings.extend(f_list)
        total_prod_lines += n_lines

    if args.original:
        orig = ensure_within_root(Path(args.original), root, "original file")
        if orig.is_file():
            orig_lines = sum(1 for l in orig.read_text(encoding="utf-8", errors="replace").splitlines() if l.strip())
            limit = orig_lines * 3 + 50
            if total_prod_lines > limit:
                findings.append(Finding(
                    "RS-005", "WARNING", str(target.name), 1,
                    f"Rust production lines ({total_prod_lines}) exceed 3x original + 50 budget ({limit})",
                ))

    cargo_results: List[Dict[str, Any]] = []
    cargo_missing = False
    if args.run_cargo:
        cargo_exe = shutil.which("cargo")
        if not cargo_exe:
            cargo_missing = True
        else:
            cargo_cwd = target if target.is_dir() else target.parent
            for label, sub in [
                ("fmt", [cargo_exe, "fmt", "--", "--check"]),
                ("clippy", [cargo_exe, "clippy", "--all-targets", "--", "-D", "warnings"]),
                ("test", [cargo_exe, "test"]),
            ]:
                proc = subprocess.run(
                    sub,
                    cwd=str(cargo_cwd),
                    env=scrubbed_env(),
                    shell=False,
                    capture_output=True,
                    text=True,
                    timeout=180,
                    check=False,
                )
                cargo_results.append({
                    "step": label,
                    "exit_code": proc.returncode,
                    "stderr_tail": proc.stderr.strip().splitlines()[-5:] if proc.stderr else [],
                })
                if proc.returncode != 0:
                    findings.append(Finding(
                        f"CARGO-{label.upper()}", "ERROR", "Cargo.toml", 1,
                        f"cargo {label} failed with exit code {proc.returncode}",
                    ))

    errors = [f for f in findings if f.severity == "ERROR"]
    warnings = [f for f in findings if f.severity == "WARNING"]
    passed = len(errors) == 0 and not cargo_missing

    payload = {
        "passed": passed,
        "unverified_cargo": cargo_missing,
        "files_scanned": len(rs_files),
        "prod_lines": total_prod_lines,
        "errors": len(errors),
        "warnings": len(warnings),
        "findings": [asdict(f) for f in findings],
        "cargo": cargo_results,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        status = "[UNVERIFIED]" if cargo_missing else ("PASS" if passed else "FAIL")
        print(f"Rust Port Audit: {status} | files={len(rs_files)} prod_lines={total_prod_lines} errors={len(errors)} warnings={len(warnings)}")
        if cargo_missing:
            print("  [UNVERIFIED] cargo executable not found on PATH.")
        for f in findings:
            print(f"  [{f.severity}] [{f.rule_id}] {f.file}:{f.line} - {f.message}")

    if cargo_missing:
        return 2
    return 0 if passed else 1


def _compare_values(expected: Any, actual: Any, tol: Optional[float], path: str = "$") -> Optional[str]:
    """Compare JSON structures strictly, applying float tolerance only to floats when requested."""
    if isinstance(expected, bool) or isinstance(actual, bool):
        if type(expected) is not type(actual) or expected != actual:
            return f"{path}: expected {expected!r}, got {actual!r}"
        return None
    if isinstance(expected, (int, float)) and isinstance(actual, (int, float)):
        if isinstance(expected, int) and isinstance(actual, int):
            if expected != actual:
                return f"{path}: expected {expected}, got {actual}"
            return None
        e_f, a_f = float(expected), float(actual)
        if math.isnan(e_f) and math.isnan(a_f):
            return None
        if tol is not None:
            scale = max(1.0, abs(e_f), abs(a_f))
            if abs(e_f - a_f) <= tol * scale:
                return None
            return f"{path}: expected {expected}, got {actual} (exceeds float tolerance {tol})"
        if e_f != a_f:
            return f"{path}: expected {expected}, got {actual}"
        return None
    if type(expected) is not type(actual):
        return f"{path}: type mismatch expected {type(expected).__name__}, got {type(actual).__name__}"
    if isinstance(expected, list):
        if len(expected) != len(actual):
            return f"{path}: list length expected {len(expected)}, got {len(actual)}"
        for i, (e_item, a_item) in enumerate(zip(expected, actual)):
            diff = _compare_values(e_item, a_item, tol, f"{path}[{i}]")
            if diff:
                return diff
        return None
    if isinstance(expected, dict):
        e_keys = list(expected.keys())
        a_keys = list(actual.keys())
        if e_keys != a_keys:
            return f"{path}: key/order mismatch expected {e_keys}, got {a_keys}"
        for k in e_keys:
            diff = _compare_values(expected[k], actual[k], tol, f"{path}.{k}")
            if diff:
                return diff
        return None
    if expected != actual:
        return f"{path}: expected {expected!r}, got {actual!r}"
    return None


def cmd_diff(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    cases_path = ensure_within_root(Path(args.cases), root, "cases file")
    cwd = ensure_within_root(Path(args.cwd), root, "cwd") if args.cwd else root

    cmd = list(args.cmd)
    if cmd and cmd[0] == "--":
        cmd = cmd[1:]
    if not cmd:
        print("Error: missing target command after '--'", file=sys.stderr)
        return 2

    # Confine workspace-relative binaries; permit bare PATH commands and the active Python runtime.
    exe = cmd[0]
    exe_p = Path(exe)
    is_active_python = exe_p.is_absolute() and exe_p.resolve() == Path(sys.executable).resolve()
    if not is_active_python and (os.sep in exe or "/" in exe or exe.startswith(".")):
        exe_path = ensure_within_root(exe_p, root, "target executable")
        cmd[0] = str(exe_path)

    raw_lines = [l for l in cases_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    if not raw_lines:
        print("Error: cases file contains zero test cases", file=sys.stderr)
        return 2

    env = scrubbed_env()
    mismatches: List[Dict[str, Any]] = []
    passed_count = 0

    for idx, line in enumerate(raw_lines, 1):
        case = json.loads(line)
        case_id = str(case.get("id", f"case-{idx}"))
        case_args = [str(a) for a in case.get("args", [])]
        stdin_text = case.get("stdin")
        expected_exit = int(case.get("expected_exit", 0))

        try:
            proc = subprocess.run(
                cmd + case_args,
                cwd=str(cwd),
                env=env,
                input=stdin_text,
                shell=False,
                capture_output=True,
                text=True,
                timeout=args.timeout,
                check=False,
            )
        except subprocess.TimeoutExpired:
            mismatches.append({"id": case_id, "at": "timeout", "detail": f"exceeded {args.timeout}s"})
            continue

        if proc.returncode != expected_exit:
            mismatches.append({
                "id": case_id,
                "at": "exit_code",
                "detail": f"expected exit {expected_exit}, got {proc.returncode}",
            })
            continue

        if "expected_json" in case:
            try:
                actual_json = json.loads(proc.stdout)
            except json.JSONDecodeError as exc:
                mismatches.append({"id": case_id, "at": "stdout.json", "detail": f"invalid JSON: {exc}"})
                continue
            diff = _compare_values(case["expected_json"], actual_json, args.float_tolerance)
            if diff:
                mismatches.append({"id": case_id, "at": diff.split(":")[0], "detail": diff})
                continue
        elif "expected_stdout" in case:
            actual_out = proc.stdout.replace("\r\n", "\n")
            expected_out = str(case["expected_stdout"]).replace("\r\n", "\n")
            if actual_out != expected_out:
                mismatches.append({
                    "id": case_id,
                    "at": "stdout",
                    "detail": f"expected {expected_out!r}, got {actual_out!r}",
                })
                continue

        passed_count += 1

    total = len(raw_lines)
    all_passed = len(mismatches) == 0
    clusters: Dict[str, int] = {}
    for m in mismatches:
        clusters[m["at"]] = clusters.get(m["at"], 0) + 1

    payload = {
        "passed": all_passed,
        "matched": passed_count,
        "total": total,
        "float_tolerance": args.float_tolerance,
        "clusters": clusters,
        "mismatches": mismatches,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        loosening = f" [LOOSENED: float_tolerance={args.float_tolerance}]" if args.float_tolerance is not None else ""
        verdict = "PASS" if all_passed else "FAIL"
        print(f"Differential Replay: {verdict} ({passed_count}/{total}){loosening}")
        for m in mismatches[:15]:
            print(f"  - {m['id']} @ {m['at']}: {m['detail']}")

    return 0 if all_passed else 1


def cmd_obligations(args: argparse.Namespace) -> int:
    root = Path(args.root).resolve()
    ledger_path = ensure_within_root(Path(args.ledger), root, "obligations ledger")
    data = json.loads(ledger_path.read_text(encoding="utf-8"))
    items = data.get("obligations") if isinstance(data, dict) else None
    if not isinstance(items, list) or not items:
        print("Error: obligations ledger must contain a non-empty 'obligations' list", file=sys.stderr)
        return 2

    open_items: List[Dict[str, Any]] = []
    for item in items:
        status = item.get("status")
        evidence = str(item.get("evidence", "")).strip()
        if status == "verified" and not evidence:
            open_items.append({"id": item.get("id"), "reason": "verified status missing evidence"})
        elif status not in ("verified", "waived_by_user"):
            open_items.append({"id": item.get("id"), "reason": f"status is '{status}'"})

    passed = len(open_items) == 0
    payload = {
        "passed": passed,
        "total": len(items),
        "open_count": len(open_items),
        "open_obligations": open_items,
    }
    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(f"Obligations Gate: {'PASS' if passed else 'FAIL'} ({len(items) - len(open_items)}/{len(items)} closed)")
        for o in open_items:
            print(f"  - {o['id']}: {o['reason']}")
    return 0 if passed else 1


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Maxilun Rust Port & Differential Verification Gate")
    parser.add_argument("--root", default=".", help="Workspace root directory for path confinement")
    sub = parser.add_subparsers(dest="command", required=True)

    p_audit = sub.add_parser("audit", help="Static safety/hygiene audit (+ optional cargo fmt/clippy/test)")
    p_audit.add_argument("target", help="Rust crate directory or .rs file inside workspace")
    p_audit.add_argument("--original", default=None, help="Original source file for 3x+50 bloat check")
    p_audit.add_argument("--run-cargo", action="store_true", help="Also run cargo fmt, clippy -D warnings, and test")
    p_audit.add_argument("--json", action="store_true", help="Emit JSON verdict")
    p_audit.set_defaults(func=cmd_audit)

    p_diff = sub.add_parser("diff", help="Replay golden JSONL cases against a binary/command")
    p_diff.add_argument("cases", help="Path to golden cases.jsonl")
    p_diff.add_argument("--cwd", default=None, help="Working directory inside workspace")
    p_diff.add_argument("--float-tolerance", type=float, default=None, help="Approved relative/abs float tolerance")
    p_diff.add_argument("--timeout", type=float, default=15.0, help="Per-case timeout in seconds")
    p_diff.add_argument("--json", action="store_true", help="Emit JSON verdict")
    p_diff.set_defaults(func=cmd_diff)

    p_obl = sub.add_parser("obligations", help="Check whole-app migration obligation ledger")
    p_obl.add_argument("ledger", help="Path to obligations.json")
    p_obl.add_argument("--json", action="store_true", help="Emit JSON verdict")
    p_obl.set_defaults(func=cmd_obligations)

    return parser


def main(argv: Optional[List[str]] = None) -> int:
    raw_argv = list(sys.argv[1:] if argv is None else argv)
    trailing_cmd: List[str] = []
    if "--" in raw_argv:
        sep_idx = raw_argv.index("--")
        trailing_cmd = raw_argv[sep_idx + 1 :]
        raw_argv = raw_argv[:sep_idx]

    parser = build_parser()
    args = parser.parse_args(raw_argv)
    if args.command == "diff":
        args.cmd = trailing_cmd
    try:
        return int(args.func(args))
    except ValueError as exc:
        print(f"Security/Path Error: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
