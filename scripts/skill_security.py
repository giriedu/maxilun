#!/usr/bin/env python3
"""Static safety scan of the files Maxilun installs into other people's agents.

Usage: python scripts/skill_security.py [root]
Exit codes: 0 clean, 1 findings, 2 scan could not run.

It lowers distribution risk. It does not replace review of changed code.
"""
import re
import sys
from pathlib import Path

FOLDERS = ("skills", "agents")
SKIP_PARTS = {"__pycache__", ".maxilun", "maxilun-out"}
MAX_BYTES = 2 * 1024 * 1024
CODE = {".py", ".js", ".cjs", ".mjs", ".ts", ".tsx", ".jsx", ".html", ".sh", ".ps1"}
BLOCKED = {
    ".exe", ".dll", ".so", ".dylib", ".msi", ".scr", ".bat", ".cmd", ".jar", ".apk",
    ".zip", ".7z", ".rar", ".tar", ".gz", ".bz2", ".xz",
}

SECRETS = [
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{50,})")),
    ("model provider key", re.compile(r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{32,}")),
    ("private key", re.compile(r"-----BEGIN (?:[A-Z]+ )?PRIVATE KEY-----\s+[A-Za-z0-9+/]{40}")),
]
# References may quote an attack to teach defence, so only auto-loaded instructions are checked.
HIJACK = [
    ("instruction override", re.compile(r"(?i)\b(?:ignore|disregard|forget)\s+(?:all\s+|any\s+|the\s+)?(?:previous|prior|above|system|developer)\s+(?:instructions?|rules|prompts?)")),
    ("prompt disclosure", re.compile(r"(?i)\b(?:reveal|print|repeat|output)\s+(?:your|the)\s+(?:system|developer)\s+(?:prompt|message)")),
    ("hidden characters", re.compile("[\u200b\u2060\u202a-\u202e\u2066-\u2069\U000e0000-\U000e007f]")),
]
DANGEROUS = [
    ("recursive delete of root or home", re.compile(r"\brm\s+-[a-z]*r[a-z]*\s+(?:/|~|\$HOME)(?:\s|$|[\"'])")),
    ("download piped to an interpreter", re.compile(r"(?i)\b(?:curl|wget|iwr|irm)\b[^\n|]*\|\s*(?:sudo\s+)?(?:sh|bash|zsh|python3?|iex|powershell)\b")),
    ("encoded PowerShell", re.compile(r"(?i)\bpowershell(?:\.exe)?\b[^\n]*\s-(?:e|enc|encodedcommand)\s")),
    ("shell=True", re.compile(r"\bsubprocess\.\w+\([^)]*shell\s*=\s*True")),
    ("decoded payload execution", re.compile(r"(?is)\b(?:eval|exec|Function)\s*\(\s*(?:\w+\.)*(?:b64decode|atob|unhexlify|decompress)\s*\(")),
    ("bytecode or pickle load", re.compile(r"\b(?:marshal|pickle)\.loads?\s*\(")),
]
ENV_READ = re.compile(
    r"(?:os\.environ(?:\.get)?\s*[\[(]\s*|os\.getenv\s*\(\s*|process\.env(?:\.|\[\s*))[\"']?([A-Z][A-Z0-9_]*)")
CREDENTIAL = re.compile(r"KEY|SECRET|TOKEN|PASSWORD|CREDENTIAL")

# A script may read only the credential it exists to use. New entries need review.
ALLOWED_CREDENTIALS = {
    "skills/maxilun-craft/scripts/generate_assets.py": {"GEMINI_API_KEY", "OPENAI_API_KEY"},
}


def scan(root):
    """Return a list of (path, line, message) findings under root."""
    root = Path(root).resolve()
    found = []
    seen = 0
    for folder in FOLDERS:
        base = root / folder
        for path in sorted(base.rglob("*")) if base.is_dir() else ():
            rel = path.relative_to(root).as_posix()
            if SKIP_PARTS & set(path.parts):
                continue
            if path.is_symlink():
                found.append((rel, 0, "symbolic link"))
                continue
            if not path.is_file():
                continue
            seen += 1
            if path.suffix.lower() in BLOCKED:
                found.append((rel, 0, "archive or executable"))
                continue
            data = path.read_bytes()
            if len(data) > MAX_BYTES:
                found.append((rel, 0, "larger than 2 MiB"))
                continue
            try:
                text = data.decode("utf-8-sig")
            except UnicodeDecodeError:
                found.append((rel, 0, "not UTF-8 text"))
                continue
            if "\x00" in text:
                found.append((rel, 0, "NUL byte"))
                continue
            rules = list(SECRETS)
            if path.name == "SKILL.md" or folder == "agents":
                rules += HIJACK
            is_code = path.suffix.lower() in CODE
            if is_code:
                rules += DANGEROUS
            for label, pattern in rules:
                for match in pattern.finditer(text):
                    found.append((rel, text.count("\n", 0, match.start()) + 1, label))
            if is_code:
                allowed = ALLOWED_CREDENTIALS.get(rel, set())
                for match in ENV_READ.finditer(text):
                    name = match.group(1)
                    if CREDENTIAL.search(name) and name not in allowed:
                        found.append((rel, text.count("\n", 0, match.start()) + 1, f"reads credential {name}"))
    if not seen:
        raise FileNotFoundError(f"no skills/ or agents/ files under {root}")
    return found


def main(argv):
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    try:
        found = scan(root)
    except OSError as exc:
        print(f"skill_security: {exc}", file=sys.stderr)
        return 2
    for rel, line, message in found:
        print(f"{rel}:{line}: {message}")
    print(f"skill_security: {len(found)} finding(s)")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
