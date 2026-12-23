"""CLI black-box regressions for representative work across all agent domains."""
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

CASES = """architect|arsitektur microservices|architect
automator|n8n workflow webhook|n8n
coder-ai|RAG embeddings|ai
coder-backend|backend API idempotency|engineer
coder-frontend|React frontend hydration|frontend
coder-mobile|Flutter mobile app|mobile
coder-systems|ESP32 firmware|iot
data-engineer|postgres query index|data
devops|deploy docker|deploy
docsmith|OpenAPI documentation|docsmith
figcraft|FigCraft dashboard|figcraft
maker|fix bug python|engineer
orchestrator|fullstack dashboard frontend backend|craft
planner|scaffold project|scaffold
scout|cari simbol|knowledge-graph
security-auditor|secure by design|sentinel
studio|brand content copywriting|content
ui-designer|redesign dashboard|craft
ui-motion|animasi spring motion|motion
ui-reviewer|audit UI accessibility|verify
verifier|jalankan tes|verify"""


class AgentRoutes(unittest.TestCase):
    def test_real_cli(self):
        cases = [line.split("|") for line in CASES.splitlines()]
        self.assertEqual({f"maxilun-{role}" for role, _, _ in cases},
                         {path.stem for path in (ROOT / "agents").glob("maxilun-*.md")})
        for role, prompt, owner in cases:
            with self.subTest(role=role):
                result = subprocess.run(
                    [sys.executable, "-B", "cli.py", "route", prompt],
                    cwd=ROOT, capture_output=True, encoding="utf-8", timeout=30,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                lines = result.stdout.splitlines()
                self.assertIn(f"Primary Owner: maxilun-{owner}", lines)
                self.assertIn(f"Owner: maxilun-{owner}", lines)
                self.assertIn("Verification: NOT_RUN", lines)
                if role in {"orchestrator", "ui-designer"}:
                    self.assertIn("Execution Mode: COUNCIL", lines)


if __name__ == "__main__":
    unittest.main()
