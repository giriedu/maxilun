import fnmatch
from pathlib import Path
from typing import Set


# .gitignore files were re-read and re-parsed once per scanned file; cache by (path, mtime) so a
# long-lived MCP server still sees edits.
_GITIGNORE_CACHE = {}


def _gitignore_patterns(gi: Path):
    try:
        mtime = gi.stat().st_mtime_ns
    except OSError:
        return []
    hit = _GITIGNORE_CACHE.get(gi)
    if hit and hit[0] == mtime:
        return hit[1]
    patterns = []
    for line in gi.read_text(encoding='utf-8', errors='replace').splitlines():
        line = line.strip()
        if not line or line.startswith('#'):
            continue
        neg = line.startswith('!')
        patterns.append((neg, line[1:].strip() if neg else line))
    _GITIGNORE_CACHE[gi] = (mtime, patterns)
    return patterns


class BaseScanner:
    """Shared utilities for all language scanners."""

    COMMON_SKIP_DIRS = frozenset({
        '.git', '.svn', '.hg', 'node_modules', 'dist', 'build', '.next',
        '__pycache__', '.venv', 'venv', 'vendor', '.maxilun', 'coverage',
        '.turbo', '.cache', 'target', '.idea', '.vscode', 'maxilun-out', 'graphify-out'
    })

    def should_skip(self, file_path: Path, root: Path) -> bool:
        """
        Check if a file should be skipped based on relative path parts and gitignore.
        Always evaluates relative to root to prevent false skips on hidden parent folders.
        """
        try:
            rel = file_path.relative_to(root)
        except ValueError:
            return True

        # Check relative parts only (e.g. .hidden_subfolder inside project)
        for part in rel.parts[:-1]:  # check parent folders of the file
            if part.startswith('.') or part in self.COMMON_SKIP_DIRS:
                return True

        if rel.name.startswith('.'):
            return True

        return self._is_gitignored(file_path, root)

    def _is_gitignored(self, file_path: Path, root: Path) -> bool:
        """
        Check if file matches any gitignore patterns from root or parent directories.
        Supports standard glob, directory trailing slash, and negative (!) patterns.
        """
        try:
            rel = str(file_path.relative_to(root)).replace('\\', '/')
        except ValueError:
            return False

        # Gather gitignore files from root down to file directory
        gitignore_files = []
        curr = file_path.parent
        while curr >= root:
            gi = curr / '.gitignore'
            if gi.is_file():
                gitignore_files.append(gi)
            if curr == root:
                break
            curr = curr.parent

        # If no local gitignore, check root
        if not gitignore_files:
            root_gi = root / '.gitignore'
            if root_gi.is_file():
                gitignore_files.append(root_gi)

        # Process patterns (earliest/root first)
        parent_parts = file_path.relative_to(root).parts[:-1]
        ignored = False
        for gi in reversed(gitignore_files):
            try:
                for is_negation, line in _gitignore_patterns(gi):
                    match = False
                    if line.endswith('/'):
                        dir_name = line.rstrip('/')
                        if dir_name in parent_parts:
                            match = True
                    elif '/' in line:
                        clean_pat = line.lstrip('/')
                        if fnmatch.fnmatch(rel, clean_pat) or fnmatch.fnmatch(rel, f"**/{clean_pat}"):
                            match = True
                    else:
                        if fnmatch.fnmatch(file_path.name, line) or line in parent_parts:
                            match = True

                    if match:
                        ignored = not is_negation
            except Exception:
                pass

        return ignored
