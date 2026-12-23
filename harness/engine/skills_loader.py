"""Maxilun Native Skills & Agents Loader & Indexer.
Discovers, parses, and indexes the 32 Maxilun skills (1 orchestrator + 31 specialists)
and 21 autonomous agents from disk.
Zero external dependencies.
"""

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Any, Set


AGENT_TOOL_MAP = {
    "Read": "read_file",
    "Write": "write_file",
    "Edit": "edit_file",
    "Glob": "glob_files",
    "Grep": "grep_files",
    "Bash": "execute_bash",
}

# The repo this harness ships in; used when the working directory has no installed skills.
HARNESS_REPO = Path(__file__).resolve().parents[2]


def _layout_roots(root: Path) -> List[Path]:
    return [root, root / ".agents", root / ".claude", HARNESS_REPO]


def _ui_excerpts(skill: str, task: str, pre_flight: str) -> List[str]:
    """Use task text as a selector only. Excerpts come from the harness distribution."""
    if not (task or pre_flight):
        return []
    text = task.casefold()
    micro = re.search(r"\b(?:micro[ -]?interactions?|mikro[ -]?interaksi|interaksi mikro)(?:nya)?\b", text)
    hero = re.search(r"\bhero(?:nya)?\b", text)
    website = re.search(r"\b(?:landing page|website|halaman web|company profile|portofolio|portfolio)\b", text)
    dashboard = re.search(r"\b(?:dashboard|dasbor|back[ -]?office)\b", text)
    if skill not in {"maxilun-craft", "maxilun-motion"}:
        if skill not in {"maxilun", "maxilun-frontend", "maxilun-verify", "maxilun-engineer",
                         "maxilun-sentinel", "maxilun-mobile", "maxilun-mascot-ui", "maxilun-figcraft"}:
            return []
        if not (hero or micro or website or dashboard or re.search(r"\b(?:ui|ux|tampilan|visual)\b", text)
                or "slopscan.py" in pre_flight or "references/" in pre_flight):
            return []

    auth = re.search(r"\b(?:log[ -]?in|sign[ -]?in|sso|password|kata sandi|halaman masuk|form masuk)\b", text)
    local = micro and not (hero or re.search(r"\b(?:redesign|redesain|rombak|ai slop|deslop)\b", text))
    static = "Keep feedback static" in pre_flight or re.search(
        r"\b(?:tanpa|tidak perlu|jangan(?: pakai| gunakan)?|no|without|disable) (?:animasi|animations?|motion|micro)", text)
    scroll = "--require-scroll" in pre_flight or re.search(r"scrolltrigger|animasi scroll|scroll[ -](?:motion|animat|reveal)", text)
    motion = skill == "maxilun-motion" or "--require-motion" in pre_flight or re.search(
        r"\b(?:motion|animasi|animations?|interaktif|interactive|gsap|lebih hidup)(?:nya)?\b", text)

    # Use complete table rows and paragraphs, with a smaller budget for supporting guidance.
    selected = []
    if auth:
        selected.append(("craft", "hero-and-feedback", 4300))
    elif not local:
        if dashboard or "creative-dashboard-archetypes.md" in pre_flight:
            selected.append(("craft", "creative-dashboard-archetypes", 3200))
        elif website or "creative-website-craft.md" in pre_flight:
            selected.append(("craft", "creative-website-craft", 4250))
        elif "hero-and-feedback.md" in pre_flight or "ai slop" in text:
            selected.append(("craft", "hero-and-feedback", 2200))
        if hero or website or "hero-section-archetypes.md" in pre_flight:
            selected.append(("craft", "hero-section-archetypes", 1450))
    if not static and (motion or micro or scroll or "interaction-proof.md" in pre_flight):
        selected.append(("motion", "interaction-proof", 2050))
        if scroll:
            selected.append(("motion", "scroll-spines-and-transitions", 800))
        if motion and not local:
            selected.append(("motion", "ui-motion-recipes", 1250))
    if not selected and skill == "maxilun-craft":
        selected.append(("craft", "design-review-loop", 2000))

    excerpts = []
    for owner, stem, limit in selected:
        relative = f"skills/maxilun-{owner}/references/{stem}.md"
        path = HARNESS_REPO / relative
        try:
            if path.resolve(strict=True) != path or not path.is_file():
                continue
            with path.open(encoding="utf-8", errors="replace") as stream:
                content = stream.read(limit + 1)
        except (OSError, RuntimeError):
            continue
        if len(content) > limit:
            chunk = content[:limit]
            content = chunk.rpartition("\n\n")[0] or chunk.rpartition("\n")[0]
        if content.count("```") % 2:
            content = content.rpartition("```")[0]
        content = re.sub(r"(?:\n---\s*)?\n## [^\n]*\s*\Z", "", content)
        if content.strip():
            excerpts.append(f"### {relative}\n{content.strip()}")
    return excerpts


@dataclass
class AgentDefinition:
    name: str
    path: Path
    tools: List[str] = field(default_factory=list)
    skills: List[str] = field(default_factory=list)
    skills_on_demand: List[str] = field(default_factory=list)
    allowed_harness_tools: Set[str] = field(default_factory=set)
    full_content: str = ""


@dataclass
class SkillDefinition:
    name: str
    version: str
    ecosystem: str
    path: Path
    description: str
    triggers: List[str] = field(default_factory=list)
    contract: Dict[str, str] = field(default_factory=dict)
    references: List[Path] = field(default_factory=list)
    line_count: int = 0
    full_content: str = ""

    def summary(self) -> str:
        ref_count = len(self.references)
        triggers_preview = ", ".join(self.triggers[:4]) if self.triggers else "none"
        return f"{self.name} (v{self.version}, {self.line_count} lines, {ref_count} references) — Triggers: [{triggers_preview}]"


class SkillsLoader:
    """Build runtime prompts for the 32 Maxilun skills and 21 agents."""
    def __init__(self, root_dir: Optional[Path] = None):
        self.root = root_dir or Path.cwd()
        self.skills_dir = self._find_skills_dir()
        self.agents_dir = self._find_agents_dir()
        self.skills: Dict[str, SkillDefinition] = {}
        self.agents: Dict[str, AgentDefinition] = {}
        self.load_all()
        self.load_agents()

    def _find_agents_dir(self) -> Path:
        for base in _layout_roots(self.root):
            if (base / "agents" / "maxilun-orchestrator.md").exists():
                return base / "agents"
        return self.root / "agents"

    def load_agents(self) -> Dict[str, AgentDefinition]:
        if not self.agents_dir.exists():
            return {}
        for agent_md in self.agents_dir.glob("*.md"):
            text = agent_md.read_text(encoding="utf-8", errors="replace")
            fm_match = re.search(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
            name = agent_md.stem
            tools: List[str] = []
            skills: List[str] = []
            on_demand: List[str] = []
            if fm_match:
                fm = fm_match.group(1)
                n_match = re.search(r"^name:\s*([^\s]+)", fm, re.MULTILINE)
                if n_match:
                    name = n_match.group(1).strip()
                section = ""
                for line in fm.splitlines():
                    if re.match(r"^tools:\s*$", line):
                        section = "tools"
                        continue
                    if re.match(r"^skills:\s*$", line):
                        section = "skills"
                        continue
                    if re.match(r"^skills-on-demand:\s*$", line):
                        section = "on_demand"
                        continue
                    if section:
                        m_item = re.match(r"^\s*-\s*([A-Za-z0-9_-]+)", line)
                        if m_item:
                            if section == "tools":
                                tools.append(m_item.group(1))
                            elif section == "skills":
                                skills.append(m_item.group(1))
                            else:
                                on_demand.append(m_item.group(1))
                        elif line.strip() and not line.startswith(" "):
                            section = ""
            allowed = {AGENT_TOOL_MAP[t] for t in tools if t in AGENT_TOOL_MAP}
            allowed.update({"kg_query", "kg_scan", "kg_locate", "send_handoff", "read_handoffs"})
            self.agents[name] = AgentDefinition(
                name=name,
                path=agent_md,
                tools=tools,
                skills=skills,
                skills_on_demand=on_demand,
                allowed_harness_tools=allowed,
                full_content=text,
            )
        return self.agents

    def get_agent(self, name: str) -> Optional[AgentDefinition]:
        return self.agents.get(name)

    def _find_skills_dir(self) -> Path:
        for base in _layout_roots(self.root):
            if (base / "skills" / "maxilun" / "SKILL.md").exists():
                return base / "skills"
        raise FileNotFoundError(
            f"No Maxilun skills found under {self.root} (skills/, .agents/skills/, .claude/skills/) "
            f"or the harness repo {HARNESS_REPO}. Run from a repo with Maxilun installed."
        )

    def load_all(self) -> Dict[str, SkillDefinition]:
        if not self.skills_dir.exists():
            return {}

        for skill_folder in self.skills_dir.iterdir():
            if not skill_folder.is_dir():
                continue
            skill_md = skill_folder / "SKILL.md"
            if skill_md.exists():
                skill_def = self._parse_skill(skill_md)
                self.skills[skill_def.name] = skill_def

        return self.skills

    def _parse_skill(self, skill_md: Path) -> SkillDefinition:
        text = skill_md.read_text(encoding="utf-8", errors="replace")
        lines = text.splitlines()

        # Frontmatter (supports inline scalars & folded/block multiline description)
        frontmatter: Dict[str, str] = {}
        fm_match = re.search(r"^---\s*\n(.*?)\n---", text, re.DOTALL)
        if fm_match:
            fm_lines = fm_match.group(1).splitlines()
            idx = 0
            while idx < len(fm_lines):
                line = fm_lines[idx]
                if ":" in line and not line.startswith(" "):
                    k, v = line.split(":", 1)
                    k = k.strip()
                    v = v.strip()
                    if v in (">", "|", ">-", "|-"):
                        block = []
                        idx += 1
                        while idx < len(fm_lines) and (fm_lines[idx].startswith((" ", "\t")) or not fm_lines[idx].strip()):
                            if fm_lines[idx].strip():
                                block.append(fm_lines[idx].strip())
                            idx += 1
                        if k == "description":
                            frontmatter[k] = " ".join(block)
                        continue
                    v = v.strip('"').strip("'")
                    if k in ("name", "version", "ecosystem", "author", "description"):
                        frontmatter[k] = v
                idx += 1

        name = frontmatter.get("name", skill_md.parent.name)
        version = frontmatter.get("version", "1.3.0")
        ecosystem = frontmatter.get("ecosystem", "maxilun")

        # Triggers (from full description, including multi-line YAML folded descriptions)
        triggers = []
        desc_source = frontmatter.get("description") or text
        desc_match = re.search(r'Triggers:\s*(.+?)(?:$|\n[a-zA-Z0-9_-]+:)', desc_source, re.DOTALL)
        if desc_match:
            raw_triggers = re.sub(r'\s+', ' ', desc_match.group(1)).strip()
            raw_triggers = re.sub(r'\.\s*$', '', raw_triggers)
            triggers = [t.strip().strip('"').strip("'") for t in raw_triggers.split(",") if t.strip()]

        # Contract parsing
        contract = {}
        contract_patterns = {
            "Owns": r'\*\*Owns\*\*:\s*([^\n\r]+)',
            "Does not own": r'\*\*Does not own\*\*:\s*([^\n\r]+)',
            "Inputs": r'\*\*Inputs\*\*:\s*([^\n\r]+)',
            "Outputs": r'\*\*Outputs\*\*:\s*([^\n\r]+)',
            "Handoff": r'\*\*Handoff\*\*:\s*([^\n\r]+)',
        }
        for k, pat in contract_patterns.items():
            m = re.search(pat, text)
            if m:
                contract[k] = m.group(1).strip()

        # References
        ref_dir = skill_md.parent / "references"
        references = []
        if ref_dir.exists() and ref_dir.is_dir():
            references = [f for f in ref_dir.rglob("*.md") if f.is_file()]

        return SkillDefinition(
            name=name,
            version=version,
            ecosystem=ecosystem,
            path=skill_md,
            description=frontmatter.get("description", ""),
            triggers=triggers,
            contract=contract,
            references=references,
            line_count=len(lines),
            full_content=text
        )

    def get_skill(self, name: str) -> Optional[SkillDefinition]:
        return self.skills.get(name)

    def list_skills(self) -> List[SkillDefinition]:
        return sorted(self.skills.values(), key=lambda s: s.name)

    def match_skill(self, prompt: str) -> SkillDefinition:
        """Finds the most specific skill matching the prompt (including maxilun); defaults to maxilun."""
        p = prompt.lower()
        scored_skills = []

        for skill in self.skills.values():
            score = 0
            for trig in skill.triggers:
                trig_clean = trig.lower().lstrip("/").strip()
                if not trig_clean:
                    continue
                if re.search(rf"(?<![a-z0-9_-]){re.escape(trig_clean)}(?![a-z0-9_-])", p):
                    score += len(trig_clean) * 2
                elif len(trig_clean) > 4 and trig_clean in p:
                    score += len(trig_clean)
            if score > 0:
                # Slight tie-break in favor of specialists when explicit slash/council isn't longer.
                priority = 0 if skill.name == "maxilun" else 1
                scored_skills.append((score, priority, skill))

        if scored_skills:
            scored_skills.sort(key=lambda x: (x[0], x[1]), reverse=True)
            return scored_skills[0][2]

        return self.skills.get("maxilun") or self.skills.get("maxilun-engineer")

    def lesson_refs(self, task: str, skill: str, agent: Optional[str] = None) -> List[str]:
        """Rank local lesson references without promoting repository text into instructions."""
        path = self.root / ".maxilun" / "lessons.jsonl"
        def tokens(text):
            return set(re.findall(r"[\w-]{4,}", text.casefold())) - {"maxilun", "agent", "skill", "with", "from"}

        terms = tokens(task) | tokens(skill) | tokens(agent or "")
        matches = []
        try:
            if not path.resolve().is_relative_to(self.root.resolve()) or not path.is_file():
                return []
            with path.open(encoding="utf-8-sig", errors="replace") as stream:
                for line_no, line in enumerate(stream, 1):
                    try:
                        entry = json.loads(line)
                    except ValueError:
                        continue
                    if not isinstance(entry, dict) or not isinstance(entry.get("trigger"), str):
                        continue
                    overlap = terms & tokens(entry["trigger"])
                    if overlap:
                        matches.append((len(overlap), line_no))
        except OSError:
            return []
        return [f".maxilun/lessons.jsonl:{n}" for _, n in sorted(matches, reverse=True)[:4]]

    def build_system_prompt(self, skill_name: str, agent_name: Optional[str] = None, *,
                            task: str = "", pre_flight: str = "") -> str:
        """Build an agent prompt. Only pass router-generated instructions as pre_flight."""
        skill = self.get_skill(skill_name)
        if not skill:
            skill = self.get_skill("maxilun") or list(self.skills.values())[0]

        parts = [
            f"# Role: {agent_name or skill.name} (Maxilun Ecosystem v{skill.version})",
        ]

        contract = self.skills_dir / "maxilun" / "references" / "agent-contract.md"
        if contract.is_file() and contract.resolve().is_relative_to(self.skills_dir.resolve()):
            parts.extend(["", contract.read_text(encoding="utf-8")])
        agent_def = self.get_agent(agent_name) if agent_name else None
        if agent_def:
            parts.extend([
                "",
                "## Autonomous Agent Contract",
                agent_def.full_content,
                "",
                "## Primary Skill Reference",
            ])

        parts.extend([
            "",
            skill.full_content,
        ])

        # Include secondary declared agent skills so multi-skill agents never drop capabilities.
        if agent_def and (agent_def.skills or agent_def.skills_on_demand):
            declared = agent_def.skills + agent_def.skills_on_demand
            extra_skills = [self.get_skill(s) for s in declared if s != skill.name and self.get_skill(s)]
            if extra_skills:
                parts.extend(["", "## Bundled Specialist Skills (Declared in Agent Frontmatter)"])
                for es in extra_skills:
                    summary = es.description or es.contract.get("Owns", "")
                    parts.append(f"- `{es.name}` ({es.path.name}, {es.line_count} lines): {summary[:220]}")
                    if es.contract.get("Owns"):
                        parts.append(f"  Owns: {es.contract['Owns']}")

        if pre_flight:
            parts.extend(["", "## Task pre-flight", pre_flight])
        excerpts = _ui_excerpts(skill.name, task, pre_flight)
        if excerpts:
            parts.extend(["", "## Selected UI references",
                          "Adapt examples to the current task and respect its explicit constraints.", *excerpts])
        elif skill.references:
            parts.extend([
                "",
                "## Bundled On-Demand Reference Files Available on Disk:",
            ])
            # Sort so shallow core files (e.g. tokens.md, patterns.md) appear before deep folders (design-md/)
            sorted_refs = sorted(
                skill.references,
                key=lambda p: (len(p.relative_to(skill.path.parent).parts), p.name),
            )
            for ref in sorted_refs[:15]:
                try:
                    rel = ref.relative_to(self.root)
                    parts.append(f"- `{rel}`")
                except ValueError:
                    parts.append(f"- `{ref.name}`")

        return "\n".join(parts)
