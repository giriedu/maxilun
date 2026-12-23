"""Exercise UI context assembly offline as part of the agent regression suite."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from harness.engine.skills_loader import SkillsLoader
from harness.router import MaxilunRouter


class UIReferences(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.loader = SkillsLoader(ROOT)

    def test_login_includes_preflight_profile_and_actual_guidance(self):
        task = "buat UI login SSO dengan motionnya USER_MARKER_78"
        route = MaxilunRouter().route(task)
        prompt = self.loader.build_system_prompt(
            route.primary_owner, "maxilun-ui-designer", task=task, pre_flight=route.pre_flight)
        self.assertIn(self.loader.get_agent("maxilun-ui-designer").full_content, prompt)
        self.assertIn(route.pre_flight, prompt)
        self.assertIn("Treat the entry itself as the hero", prompt)
        self.assertIn("Start with one observable change", prompt)
        self.assertNotIn("Six Sculpted Website", prompt)
        self.assertNotIn("USER_MARKER_78", prompt)

    def test_surface_specific_excerpts(self):
        cases = [
            ("maxilun-craft", "dashboard keuangan", "Five Sculpted App", "Six Sculpted Website"),
            ("maxilun-frontend", "landing page", "Six Sculpted Website", "Five Sculpted App"),
            ("maxilun-verify", "review hero", "There is no fixed hero anatomy", "Five Sculpted App"),
            ("maxilun-craft", "website micro interaction tombol", "Start with one observable change", "Six Sculpted Website"),
            ("maxilun-motion", "animasi scroll", "The One-Loop Rule", "Five Sculpted App"),
            ("maxilun-craft", "dashboard tanpa motion", "Five Sculpted App", "UI Motion Recipes & Micro-Interaction Vault"),
        ]
        for skill, task, expected, excluded in cases:
            with self.subTest(task=task):
                prompt = self.loader.build_system_prompt(skill, task=task)
                self.assertIn(expected, prompt)
                self.assertNotIn(excluded, prompt)

    def test_no_ui_work_and_preflight_only(self):
        self.assertNotIn("## Selected UI references", self.loader.build_system_prompt("maxilun-craft"))
        self.assertNotIn("## Selected UI references",
                         self.loader.build_system_prompt("maxilun-sentinel", task="audit login JWT"))
        self.assertNotIn("## Selected UI references",
                         self.loader.build_system_prompt("maxilun-data", task="dashboard query optimizer"))
        prompt = self.loader.build_system_prompt("maxilun-frontend", pre_flight="Use references/interaction-proof.md.")
        self.assertIn("Start with one observable change", prompt)

    def test_bound_and_trust_boundary(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            refs = root / "skills/maxilun-craft/references"
            refs.mkdir(parents=True)
            (root / "skills/maxilun").mkdir()
            (root / "skills/maxilun/SKILL.md").write_text("# Main", encoding="utf-8")
            (refs.parent / "SKILL.md").write_text("# Craft", encoding="utf-8")
            file = refs / "hero-and-feedback.md"
            file.write_text("PROJECT_OVERRIDE", encoding="utf-8")
            task = "login SSO ../../unsafe.md"
            loader = SkillsLoader(root)
            self.assertNotIn("PROJECT_OVERRIDE", loader.build_system_prompt("maxilun-craft", task=task))
            with patch("harness.engine.skills_loader.HARNESS_REPO", root):
                file.write_text("bounded intro\n" + "X" * 50000 + "TAIL", encoding="utf-8")
                prompt = loader.build_system_prompt("maxilun-craft", task=task)
                self.assertIn("bounded intro", prompt)
                self.assertNotIn("TAIL", prompt)
                self.assertNotIn("unsafe.md", prompt)
                with patch.object(Path, "resolve", return_value=root / "outside.md"):
                    self.assertNotIn("bounded intro", loader.build_system_prompt("maxilun-craft", task=task))


if __name__ == "__main__":
    unittest.main()
