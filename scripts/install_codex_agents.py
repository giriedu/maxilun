"""Emit Codex native agent definitions from the installed Maxilun profiles."""
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path


def render(profile):
    _, header, body = profile.read_text(encoding="utf-8-sig").split("---", 2)
    name = re.search(r"^name: (maxilun-[\w-]+)$", header, re.M)
    description = re.search(r"^description: >\n((?:  .+\n)+)", header, re.M)
    if not name or name[1] != profile.stem or not description or not body.strip():
        raise ValueError(f"Invalid profile {profile}")
    fields = dict(name=name[1], description=" ".join(description[1].split()),
                  developer_instructions=body.strip())
    return "".join(f"{key} = {json.dumps(value, ensure_ascii=False)}\n"
                   for key, value in fields.items())


def install(directory):
    outputs = {p.with_suffix(".toml"): render(p) for p in directory.glob("maxilun-*.md")}
    backup = None
    for dest, content in outputs.items():
        if dest.is_symlink():
            raise ValueError(f"Refusing to replace linked agent {dest}")
        if dest.exists():
            if dest.read_text(encoding="utf-8") == content:
                continue
            if backup is None:
                backup = Path(tempfile.mkdtemp(prefix="_maxilun_agents_", dir=directory.parent))
                print(f"Codex agent backup: {backup}")
            shutil.copy2(dest, backup / dest.name)
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=directory,
                                         delete=False) as tmp:
            tmp.write(content)
        Path(tmp.name).replace(dest)
    print(f"Codex native agents: {len(outputs)}")


if __name__ == "__main__":
    install(Path(sys.argv[1]))
