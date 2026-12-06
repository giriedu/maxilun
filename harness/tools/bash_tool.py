"""Maxilun Native Bash & Command Execution Tool.

Runs one program per call, inside the workspace root, with clamped timeouts and output capture.
Default (restricted) mode: the program must be on an allowlist, runs with shell=False (no pipes, `&&`, `;`,
redirects, or substitution), every path-like argument must resolve inside the workspace, inline-code flags
(`python -c`, `node -e`) and git global options are refused, and secret-looking environment variables are
removed from the child process.

Restricted mode narrows what an agent can ask for; it is not an OS sandbox. A program that is allowed (for
example `python script.py`) still runs with the user's privileges, so untrusted models belong in a container or VM.
Set MAXILUN_BASH_UNRESTRICTED=1 to restore the old shell=True behaviour (environment secrets are still removed).
Zero external dependencies.
"""

import os
import re
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any, Dict, List, Optional

MAX_TIMEOUT = 600
UNRESTRICTED_ENV = "MAXILUN_BASH_UNRESTRICTED"

ALLOWED_PROGRAMS = frozenset({
    "git", "python", "python3", "py", "pytest", "node", "npm", "pnpm", "yarn", "tsc", "eslint", "ruff",
    "cargo", "go", "ls", "cat", "grep", "rg", "head", "tail", "wc", "echo", "pwd",
})

# Tokens a shell would interpret. With shell=False they would silently become literal arguments, so refuse them.
SHELL_OPERATORS = frozenset({"&&", "||", "|", ";", "&", ">", ">>", "<", "2>", "2>&1"})
SHELL_SUBSTITUTION = re.compile(r"`|\$\(|\$\{|%[A-Za-z_][A-Za-z0-9_]*%")

# Flags that turn an allowed interpreter into an arbitrary-code runner from the command line.
INLINE_CODE_FLAGS = {
    "python": {"-c"}, "python3": {"-c"}, "py": {"-c"},
    "node": {"-e", "--eval", "-p", "--print"},
}
BLOCKED_SUBCOMMANDS = {"npm": {"exec", "x", "init", "create"}, "pnpm": {"exec", "dlx", "create"}, "yarn": {"dlx", "create"}}

SECRET_ENV = re.compile(r"(KEY|TOKEN|SECRET|PASSWORD|PASSWD|CREDENTIAL|AUTH|COOKIE)", re.IGNORECASE)


def scrubbed_env(base: Optional[Dict[str, str]] = None) -> Dict[str, str]:
    """Copy of the environment without variables whose names look like credentials."""
    env = dict(os.environ if base is None else base)
    return {k: v for k, v in env.items() if not SECRET_ENV.search(k) and not k.upper().startswith("AWS_")}


def _program_name(token: str) -> str:
    name = Path(token.replace("\\", "/")).name.lower()
    return name[:-4] if name.endswith(".exe") else name


class BashTool:
    """Executes allowlisted commands in the workspace root."""

    def __init__(self, root: Optional[Path] = None):
        self.root = Path(root or Path.cwd()).resolve()

    # ------------------------------------------------------------ validation

    def _split(self, command: str) -> List[str]:
        if sys.platform == "win32":
            # POSIX mode would eat the backslashes of Windows paths.
            return [t[1:-1] if len(t) >= 2 and t[0] == t[-1] and t[0] in "\"'" else t
                    for t in shlex.split(command, posix=False)]
        return shlex.split(command)

    def _path_escapes(self, token: str) -> bool:
        """True when a path-like token points outside the workspace."""
        value = token.split("=", 1)[1] if token.startswith("-") and "=" in token else token
        if token.startswith("-") and "=" not in token:
            return False
        if not value:
            return False
        looks_like_path = (
            "/" in value or "\\" in value or value == ".." or value.startswith("~")
            or re.match(r"^[A-Za-z]:", value) is not None
        )
        if not looks_like_path:
            return False
        if value.startswith("~"):
            return True
        try:
            (self.root / value).resolve().relative_to(self.root)
            return False
        except (ValueError, OSError):
            return True

    def validate(self, command: str) -> Optional[str]:
        """Return a refusal reason, or None when the command may run in restricted mode."""
        if not command or not command.strip():
            return "empty command"
        if SHELL_SUBSTITUTION.search(command):
            return "shell substitution (`, $(...), ${...}, %VAR%) is not available; pass literal arguments"
        try:
            tokens = self._split(command)
        except ValueError as e:
            return f"unparseable command: {e}"
        if not tokens:
            return "empty command"
        for t in tokens:
            if t in SHELL_OPERATORS:
                return f"shell operator {t!r} is not available; run one program per call"
        prog = _program_name(tokens[0])
        if prog not in ALLOWED_PROGRAMS:
            return f"program {prog!r} is not on the allowlist ({', '.join(sorted(ALLOWED_PROGRAMS))})"
        args = tokens[1:]
        if "/" in tokens[0] or "\\" in tokens[0]:
            return "run programs by name, not by path"
        bad_flags = INLINE_CODE_FLAGS.get(prog, set())
        for a in args:
            if a in bad_flags:
                return f"inline code flag {a!r} is not available for {prog}; write a script file in the workspace"
        if prog == "git" and args and args[0].startswith("-"):
            return "git global options (-c, -C, --exec-path, ...) are not available; use `git <subcommand>`"
        sub = next((a for a in args if not a.startswith("-")), "")
        if sub in BLOCKED_SUBCOMMANDS.get(prog, set()):
            return f"{prog} {sub} runs remote or arbitrary code and is not available"
        for a in args:
            if self._path_escapes(a):
                return f"path {a!r} resolves outside the workspace"
        return None

    # ------------------------------------------------------------ execution

    def execute(self, command: str, timeout: int = 30) -> Dict[str, Any]:
        # Model-supplied timeouts are clamped so one call cannot hang the loop indefinitely.
        try:
            timeout = max(1, min(int(timeout), MAX_TIMEOUT))
        except (TypeError, ValueError):
            timeout = 30
        t0 = time.time()
        unrestricted = os.environ.get(UNRESTRICTED_ENV) == "1"
        if not unrestricted:
            reason = self.validate(command)
            if reason:
                return self._result(command, 126, "", f"[BLOCKED]: {reason}. Set {UNRESTRICTED_ENV}=1 to disable restricted mode.", t0)
        try:
            if unrestricted:
                proc = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=timeout,
                                      cwd=self.root, env=scrubbed_env())
            else:
                argv = self._split(command)
                exe = shutil.which(argv[0])
                if not exe:
                    return self._result(command, 127, "", f"program {argv[0]!r} not found on PATH", t0)
                proc = subprocess.run([exe] + argv[1:], shell=False, capture_output=True, text=True, timeout=timeout,
                                      cwd=self.root, env=scrubbed_env())
            return self._result(command, proc.returncode, proc.stdout, proc.stderr, t0)
        except subprocess.TimeoutExpired:
            return self._result(command, -1, "", f"Command timed out after {timeout} seconds.", t0)
        except Exception as e:
            return self._result(command, -1, "", f"Command execution failed: {str(e)}", t0)

    @staticmethod
    def _result(command: str, code: int, out: str, err: str, t0: float) -> Dict[str, Any]:
        return {
            "command": command,
            "exit_code": code,
            "stdout": (out or "")[-5000:],
            "stderr": (err or "")[-5000:],
            "duration_ms": round((time.time() - t0) * 1000, 2),
        }
