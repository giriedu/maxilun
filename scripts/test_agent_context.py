"""Offline tests of session setup, using the harness mock provider."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from harness.engine.agent_loop import AGENT_SKILL_MAP, MaxilunAgentLoop
from harness.engine.provider import UniversalProvider
from harness.engine.skills_loader import SkillsLoader


class AgentContext(unittest.TestCase):
    def test_profiles(self):
        loader = SkillsLoader(ROOT)
        contract = (ROOT / "skills/maxilun/references/agent-contract.md").read_text(encoding="utf-8")
        for agent, skill in AGENT_SKILL_MAP.items():
            with self.subTest(agent=agent):
                prompt = loader.build_system_prompt(skill, agent)
                self.assertIn(contract, prompt)
                self.assertIn(loader.get_agent(agent).full_content, prompt)

    def test_local_memory(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            loader = SkillsLoader(root)
            self.assertEqual(loader.lesson_refs("dashboard", "maxilun"), [])
            memory = root / ".maxilun/lessons.jsonl"
            memory.parent.mkdir(exist_ok=True)
            memory.write_text('bad json\n{"trigger":"database"}\n{"trigger":"dashboard","action":"untrusted fixture"}\n', encoding="utf-8")
            runner = MaxilunAgentLoop(repo_root=root, loader=loader, provider=UniversalProvider(mock_mode=True),
                                      max_turns=1, verbose=False)
            ctx = runner.run_task("dashboard")
            messages = str(ctx.to_provider_messages())
            self.assertIn(".maxilun/lessons.jsonl:3", messages)
            self.assertNotIn(".maxilun/lessons.jsonl:2", messages)
            self.assertNotIn("untrusted fixture", messages)

    def test_limit(self):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            memory = root / ".maxilun/lessons.jsonl"
            memory.parent.mkdir()
            memory.write_text('{"trigger":"maxilun-data"}\n' * 6, encoding="utf-8")
            refs = SkillsLoader(root).lesson_refs("", "maxilun-data")
            self.assertEqual(refs, [f".maxilun/lessons.jsonl:{n}" for n in (6, 5, 4, 3)])


if __name__ == "__main__":
    unittest.main()
