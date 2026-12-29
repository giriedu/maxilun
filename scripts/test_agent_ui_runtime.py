"""Offline integration tests. Real Playwright coverage lives in test_feedback_probe.cjs."""
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from harness.engine.agent_loop import MaxilunAgentLoop
from harness.engine.provider import ProviderResponse
from harness.engine.ui_proof import UIProof, digest


def call(name, **arguments):
    return ProviderResponse(content="premature", tool_calls=[{
        "id": name, "type": "function", "function": {"name": name, "arguments": json.dumps(arguments)}
    }])


class Script:
    model = "scripted"

    def __init__(self, *responses):
        self.responses = iter(responses)
        self.prompts = []
        self.tools = []

    def complete(self, messages, tools):
        self.prompts.append(messages)
        self.tools.append({s["function"]["name"] for s in tools})
        response = next(self.responses)
        return response if isinstance(response, ProviderResponse) else ProviderResponse(content=response)


def fake_check(root, script, *args):
    if script == "slopscan.py":
        return {"files": 1, "counts": {"error": 0}, "findings": []}
    if script == "design_engine.py":
        return {"verdict": "LOOK", "findings": [], "questions": []}
    if script == "render.py":
        rows = []
        out = Path(args[args.index("--out") + 1])
        out.mkdir(exist_ok=True)
        for w in map(int, args[-1].split(",")):
            p = out / f"render-{w}.png"
            p.write_text(args[0] + str(w))
            rows.append({"w": w, "layout": [["main", 0, 0, w, 240]], "passed": True, "png_sha256": digest(p)})
        return {"probed": True, "viewports": rows}
    raise ValueError("replay unavailable")


class Runtime(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.file = self.root / "index.html"
        self.file.write_text("<main>Demo</main>")

    def loop(self, *steps, **kw):
        return MaxilunAgentLoop(self.root, provider=Script(*steps), max_turns=len(steps), verbose=False, **kw)

    def test_routing_and_refresh(self):
        loop = self.loop("outline", "outline", "outline", agent_name="maxilun-orchestrator")
        loop.max_turns = 1
        session = loop.run_task("maxilun landing page motion")
        self.assertEqual(session.active_skill, "maxilun-craft")
        first = session.messages[0].content
        self.assertIn("Six Sculpted Website", first)
        self.assertNotIn("You cannot dispatch", first)
        session = loop.run_task("buat UI login SSO", context=session)
        prompt = loop.provider.prompts[-1]
        self.assertEqual(session.active_skill, "maxilun-craft")
        self.assertEqual(sum(m["role"] == "system" for m in prompt), 1)
        self.assertIn("Treat the entry itself as the hero", prompt[0]["content"])
        self.assertIn(loop.middleware.router.route("buat UI login SSO").pre_flight, prompt[0]["content"])
        self.assertNotIn("Six Sculpted Website", prompt[0]["content"])
        self.assertIn("maxilun landing page motion", [m["content"] for m in prompt])
        loop.run_task("lanjut", context=session)
        self.assertEqual(session.active_skill, "maxilun-craft")

    def test_explicit_and_permissions(self):
        loop = self.loop("plan", "plan", allowed_tools={"read_file"})
        self.assertEqual(loop.run_task("landing page", forced_skill="maxilun-verify").active_skill, "maxilun-verify")
        self.assertEqual(loop.run_task("/maxilun-craft login JWT").active_skill, "maxilun-craft")
        self.assertNotIn("verify_ui", loop.provider.tools[0])

    def test_no_proof_no_leak(self):
        emitted = []
        loop = self.loop("Done", "Verified")
        session = loop.run_task("buat UI login SSO", emitted.append)
        self.assertEqual(session.ui_verification, "UNVERIFIED")
        self.assertEqual(len(emitted), 1)
        self.assertTrue(emitted[0].startswith("[UNVERIFIED]"))
        self.assertNotIn("Done", [m.content for m in session.messages])
        self.assertEqual(emitted[0], session.messages[-1].content)

    @patch("harness.engine.ui_proof.run_check", side_effect=fake_check)
    def test_proof_resets_on_resume(self, _):
        emitted = []
        loop = self.loop(call("verify_ui", target="index.html"), "Done", "Done", "Done")
        loop.max_turns = 2
        session = loop.run_task("buat landing page", emitted.append)
        self.assertEqual(session.ui_verification, "VERIFIED")
        self.assertEqual(emitted, ["Done"])
        loop.run_task("lanjut", context=session)
        self.assertEqual(session.ui_verification, "UNVERIFIED")

    @patch("harness.engine.ui_proof.run_check", side_effect=fake_check)
    def test_invalidated_after_tool(self, _):
        for tool in [call("write_file", path="main.css", content="body{}"),
                     call("execute_bash", command="python missing.py")]:
            loop = self.loop(call("verify_ui", target="index.html"), tool, "Done")
            session = loop.run_task("buat landing page")
            self.assertEqual(session.ui_verification, "UNVERIFIED")
            if session.commands_run:
                self.assertNotEqual(session.swarm_events[-1]["metadata"]["exit_code"], 0)

    @patch("harness.engine.ui_proof.run_check", side_effect=fake_check)
    def test_stale_source_and_image(self, _):
        gate = UIProof(self.root, "maxilun-craft", "buat landing page", "")
        self.assertTrue(gate.verify("index.html")["ok"])
        self.file.write_text("changed")
        self.assertFalse(gate.current())
        result = gate.verify("index.html")
        Path(result["screenshots"][0]).unlink()
        self.assertFalse(gate.current())

    @patch("harness.engine.ui_proof.run_check", side_effect=fake_check)
    def test_motion_and_generic_repair_fail_closed(self, _):
        gate = UIProof(self.root, "maxilun-craft", "hero motion", "--require-motion")
        self.assertFalse(gate.verify("index.html")["ok"])
        self.assertFalse(gate.verify("index.html", selector="button")["ok"])
        gate = UIProof(self.root, "maxilun-craft", "perbaiki UI AI slop", "")
        self.assertFalse(gate.verify("index.html")["ok"])
        (self.root / "swap.html").write_text("second")
        self.assertIn("color swap", gate.verify("index.html", alternative="swap.html")["error"])

    def test_proof_target_boundary(self):
        gate = UIProof(self.root, "maxilun-craft", "buat login", "")
        with patch("harness.engine.ui_proof.run_check") as check:
            for target in ("../missing.html", "https://example.org", "http://user@localhost", "file:///private.html"):
                self.assertFalse(gate.verify(target, sources=["index.html"])["ok"])
            check.assert_not_called()


if __name__ == "__main__":
    unittest.main()
