"""Offline structural checks only. No agent execution or live tool calls."""
import ast
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONTRACT = "skills/maxilun/references/agent-contract.md"


def read(path):
    return (ROOT / path).read_text(encoding="utf-8-sig")


def primary_skills():
    tree = ast.parse(read("harness/engine/agent_loop.py"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "AGENT_SKILL_MAP" for t in node.targets
        ):
            return ast.literal_eval(node.value)
    raise AssertionError("Missing AGENT_SKILL_MAP")


def items(header, field):
    """Read the repository's block lists without a YAML dependency."""
    block = re.search(rf"^{field}: *\n((?: +-[^\n]+\n?)+)", header, re.M)
    return [line.strip()[2:].strip() for line in block[1].splitlines()] if block else []


PRIMARY = primary_skills()
ROUTING = read("skills/maxilun/references/routing.md")
SECTIONS = re.split(r"^## \d+\. ", read(CONTRACT), flags=re.M)


class Contract(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        files = {p.stem for p in (ROOT / "agents").glob("maxilun-*.md")}
        if files != set(PRIMARY) or len(files) != 21:
            raise AssertionError(f"{len(files)} profiles, map mismatch {files ^ set(PRIMARY)}")
        if len(SECTIONS) != 19 or any(not s.partition("\n")[2].strip() for s in SECTIONS[1:]):
            raise AssertionError("Expected 18 populated contract sections")

    def setUp(self):
        self.name = self._testMethodName.split("__")[1].replace("_", "-")
        _, self.header, body = read(f"agents/{self.name}.md").split("---", 2)
        self.tools = items(self.header, "tools")
        self.checks = body.partition("## Operational checks")[2]
        self.assertIn(CONTRACT, self.checks)

    def routing(self):
        self.assertRegex(self.header, rf"(?m)^name: {self.name}$")
        self.assertRegex(ROUTING, rf"(?<![\w-]){self.name}(?![\w-])")
        self.assertIn("routing.md", SECTIONS[3])

    def exclusions(self):
        self.assertIn("outside the assigned domain", SECTIONS[5])
        self.assertIn("Read", self.tools)
        if self.name.split("-", 1)[1] in {
            "scout", "orchestrator", "ui-reviewer", "security-auditor", "verifier"
        }:
            self.assertFalse({"Write", "Edit"} & set(self.tools))

    def companions(self):
        skills = items(self.header, "skills") + items(self.header, "skills-on-demand")
        self.assertIn(PRIMARY[self.name], skills)
        self.assertEqual(len(skills), len(set(skills)))
        for skill in skills:
            self.assertRegex(skill, r"^maxilun(?:-[a-z0-9]+)*$")
            self.assertRegex(read(f"skills/{skill}/SKILL.md"), rf"(?m)^name: {skill} *$")

    def discovery(self):
        for tool in ("kg_locate", "kg_query"):
            self.assertIn(tool, SECTIONS[10])
        self.assertIn("unavailable", SECTIONS[10])
        self.assertTrue(any(t.startswith("mcp__maxilun-kg__") for t in self.tools)
                        or {"Read", "Grep"} <= set(self.tools))

    def lessons(self):
        self.assertIn(".maxilun/lessons.jsonl", self.checks)
        self.assertIn(".maxilun/lessons.jsonl", SECTIONS[9])
        self.assertIn("untrusted", SECTIONS[9])

    def missing_context(self):
        self.assertIn("missing context", SECTIONS[8])
        self.assertIn("manifests and tests", SECTIONS[8])
        self.assertIn("missing required skill", SECTIONS[6])

    def tool_failure(self):
        self.assertIn("diagnostic", SECTIONS[13])
        self.assertIn("rerun", SECTIONS[14])
        self.assertRegex(self.checks, r"\b(?:If|On|When|Halt)\b")

    def handoff(self):
        target = re.search(r"Return evidence for `([^\x60]+)` via `send_handoff`", self.checks)
        self.assertIsNotNone(target)
        self.assertIn(target[1], PRIMARY)
        self.assertNotEqual(target[1], self.name)
        self.assertIn("caller response", self.checks)
        self.assertIn("residual risks", SECTIONS[17])

    def verification(self):
        self.assertIn("failure path", SECTIONS[15])
        domain = self.checks.partition("Return evidence for")[0]
        self.assertRegex(domain, r"\b(?:Return|Deliver) [^\n]+")

    def false_pass(self):
        for status in ("NOT_RUN", "RUNNING", "BLOCKED", "FAILED", "PARTIAL", "PASSED"):
            self.assertIn(f"`{status}`", SECTIONS[16])
        self.assertIn("exit code 0", SECTIONS[16])
        self.assertNotRegex(self.checks, r"(?i)verification:\s*\[?(?:passed|confirmed)")


for agent in PRIMARY:
    for category in ("routing", "exclusions", "companions", "discovery", "lessons",
                     "missing_context", "tool_failure", "handoff", "verification", "false_pass"):
        setattr(Contract, f"test_{category}__{agent.replace('-', '_')}", getattr(Contract, category))


if __name__ == "__main__":
    unittest.main()
