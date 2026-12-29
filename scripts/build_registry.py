#!/usr/bin/env python3
"""Generate the agent and skill registries from frontmatter.

Usage: python scripts/build_registry.py [--check]
--check writes nothing and exits 1 when a registry is stale or an invariant fails.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENT_DOC = ROOT / "docs" / "MAXILUN_AGENT_REGISTRY.md"
SKILL_DOC = ROOT / "docs" / "MAXILUN_SKILL_REGISTRY.md"
NOTICE = "<!-- Dibuat oleh scripts/build_registry.py dari frontmatter. Jangan disunting tangan. -->"


def _read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def _front(text):
    return text.split("---", 2)[1]


def _items(front, key):
    block = re.search(rf"^{re.escape(key)}:\n((?:  - .+\n)+)", front + "\n", re.M)
    return re.findall(r"^  - (\S+)", block.group(1), re.M) if block else []


def _description(front):
    block = re.search(r"^description: >\n((?:  .*\n)+)", front, re.M)
    return " ".join(line.strip() for line in block.group(1).splitlines())


def _first_sentence(text):
    match = re.match(r"(.+?\.)(?:\s+[A-Z]|$)", text)
    return (match.group(1) if match else text).replace("|", "\\|")


def load_agents():
    agents = {}
    for path in sorted((ROOT / "agents").glob("maxilun-*.md")):
        text = _read(path)
        front = _front(text)
        recipient = re.search(r"Return evidence for `([\w-]+)`", text)
        agents[path.stem] = {
            "description": _first_sentence(_description(front)),
            "tools": _items(front, "tools"),
            "primary": _items(front, "skills"),
            "on_demand": _items(front, "skills-on-demand"),
            "reports_to": recipient.group(1) if recipient else None,
        }
    return agents


def load_skills():
    skills = {}
    for path in sorted((ROOT / "skills").glob("*/SKILL.md")):
        front = _front(_read(path))
        home = path.parent
        skills[home.name] = {
            "description": _first_sentence(_description(front)),
            "references": sorted(p.name for p in (home / "references").glob("*.md") if p.name != "index.md"),
            "scripts": sorted(p.name for p in (home / "scripts").glob("*") if p.is_file()),
        }
    return skills


def load_groups():
    return json.loads(_read(ROOT / "skills.sh.json"))["groupings"]


def problems(agents, skills, groups):
    """Return broken ownership, delegation, or catalogue rules."""
    out = []
    for name, agent in agents.items():
        for skill in agent["primary"] + agent["on_demand"]:
            if skill not in skills:
                out.append(f"{name}: unknown skill {skill}")
        if agent["reports_to"] not in agents or agent["reports_to"] == name:
            out.append(f"{name}: invalid report recipient {agent['reports_to']}")
        # Agents return results to the caller; one that can spawn agents could loop.
        if {"Task", "Agent"} & set(agent["tools"]):
            out.append(f"{name}: may dispatch other agents")
    carried = {s for a in agents.values() for s in a["primary"] + a["on_demand"]}
    out += [f"{s}: no agent carries this skill" for s in skills if s not in carried]
    listed = [s for g in groups for s in g["skills"]]
    out += [f"{s}: listed {listed.count(s)} times in skills.sh.json" for s in skills if listed.count(s) != 1]
    out += [f"{s}: in skills.sh.json but not on disk" for s in listed if s not in skills]
    return out


def _access(tools):
    rights = ["baca"]
    if "Write" in tools:
        rights.append("tulis")
    if "Bash" in tools:
        rights.append("jalankan perintah")
    return ", ".join(rights)


def _code(names):
    return ", ".join(f"`{n.replace('maxilun-', '', 1) if n != 'maxilun' else n}`" for n in names) or "-"


def render_agents(agents):
    lines = [
        "# Maxilun Agent Registry", "", NOTICE, "",
        f"{len(agents)} agent. Nama skill ditulis tanpa awalan `maxilun-`. *Utama* dimuat sejak awal; *sesuai kebutuhan* dibuka hanya saat tugas masuk ke domainnya.", "",
        "Aturan yang berlaku untuk semua agent: [kontrak agent](../skills/maxilun/references/agent-contract.md). Pemilihan agent: [routing](../skills/maxilun/references/routing.md).", "",
        "| Agent | Tanggung jawab | Izin | Skill utama | Sesuai kebutuhan | Bukti diserahkan ke |",
        "|---|---|---|---|---|---|",
    ]
    for name, a in agents.items():
        lines.append(f"| `{name}` | {a['description']} | {_access(a['tools'])} | {_code(a['primary'])} | {_code(a['on_demand'])} | `{a['reports_to']}` |")
    lines += ["", "Tidak ada agent yang memegang alat untuk memanggil agent lain. Pemanggil utama yang mendelegasikan, jadi delegasi tidak bisa berputar.", ""]
    return "\n".join(lines)


def render_skills(agents, skills, groups):
    lines = [
        "# Maxilun Skill Registry", "", NOTICE, "",
        f"{len(skills)} skill: 1 orchestrator dan {len(skills) - 1} spesialis. Batas kepemilikan ada di [SKILL-CONTRACTS.md](SKILL-CONTRACTS.md).", "",
    ]
    for group in groups:
        lines += [f"## {group['title']}", "", "| Skill | Fungsi | Referensi | Skrip | Dibawa agent |", "|---|---|---|---|---|"]
        for name in group["skills"]:
            s = skills[name]
            owners = [a for a, v in agents.items() if name in v["primary"] + v["on_demand"]]
            scripts = ", ".join(f"`{x}`" for x in s["scripts"]) or "-"
            lines.append(f"| `{name}` | {s['description']} | {len(s['references'])} | {scripts} | {_code(owners)} |")
        lines.append("")
    return "\n".join(lines)


def main(argv):
    agents, skills, groups = load_agents(), load_skills(), load_groups()
    issues = problems(agents, skills, groups)
    if not issues:
        for path, text in ((AGENT_DOC, render_agents(agents)), (SKILL_DOC, render_skills(agents, skills, groups))):
            if "--check" not in argv:
                path.write_bytes(text.encode("utf-8"))
            elif not path.is_file() or _read(path) != text:
                issues.append(f"{path.name}: stale, run python scripts/build_registry.py")
    for issue in issues:
        print(issue)
    print(f"registry: {len(agents)} agents, {len(skills)} skills, {len(issues)} problem(s)")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
