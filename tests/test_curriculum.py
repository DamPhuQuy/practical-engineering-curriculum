"""Run with python3 -m unittest discover -s tests -v from the repository root."""

import json
from pathlib import Path
import re
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "practical-engineering-curriculum"
CHECK = SKILL / "scripts" / "check_plan.py"
PLAN = SKILL / "assets" / "plan.json"


class PlanChecks(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads(PLAN.read_text(encoding="utf-8"))
        self.first, self.second, self.last = self.plan["modules"]

    def run_plan(self, code=0, raw=None):
        result = subprocess.run(
            [sys.executable, str(CHECK), "-"],
            input=json.dumps(self.plan) if raw is None else raw,
            text=True, capture_output=True, timeout=5,
        )
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        if code:
            self.assertIn("error:", result.stderr)
        return result

    def test_weighted_share_excludes_overhead(self):
        result = self.run_plan()
        self.assertIn("practice=40 theory=10 overhead=5 total=55", result.stdout)
        self.assertIn("80.00%", result.stdout)
        self.assertFalse(result.stderr)

    def test_ratio_is_advisory(self):
        self.plan["target"] = 75
        self.assertIn("warning:", self.run_plan().stderr)

    def test_overspend(self):
        self.plan["budget"] = 54
        self.run_plan(1)

    def test_cycle(self):
        self.first["needs"] = [self.last["id"]]
        self.run_plan(1)

    def test_duplicate_module(self):
        self.last["id"] = self.second["id"]
        self.run_plan(1)

    def test_missing_assessment(self):
        self.last["checks"].pop("reserve")
        self.run_plan(1)

    def test_premature_assessment(self):
        self.first["checks"]["reserve"] = "A case with a response reserve"
        self.run_plan(1)

    def test_missing_criterion(self):
        self.second["checks"]["repair"] = " "
        self.run_plan(1)

    def test_unknown_outcome(self):
        self.last["teaches"].append("unknown")
        self.run_plan(1)

    def test_checks_need_practice(self):
        self.first["practice"] = 0
        self.run_plan(1)

    def test_invalid_minutes(self):
        for value in (True, -1, 2.5, "5", None):
            with self.subTest(value=value):
                self.first["overhead"] = value
                self.run_plan(1)

    def test_invalid_json(self):
        for raw in ('{"a": 1, "a": 2}', '[]', '{', 'NaN'):
            with self.subTest(raw=raw):
                self.run_plan(1, raw)


class DistributionChecks(unittest.TestCase):
    def test_local_links(self):
        for path in ROOT.rglob("*.md"):
            links = re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8"))
            for link in links:
                if not link.startswith(("https://", "#")):
                    target = (path.parent / link.split("#")[0]).resolve()
                    self.assertIn(ROOT, target.parents)
                    self.assertTrue(target.is_file() or target.is_dir(), (path, link))

    def test_name_and_prompt(self):
        skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(skill.startswith(f"---\nname: {SKILL.name}\ndescription: "))
        self.assertIn("$" + SKILL.name, (SKILL / "agents/openai.yaml").read_text(encoding="utf-8"))

    def test_deadline_examples(self):
        # Execute only the reviewed examples shipped in this repository.
        lab = (SKILL / "assets/deadline-lab.md").read_text(encoding="utf-8")
        blocks = re.findall(r"```python\n(.*?)\n```", lab, flags=re.S)
        self.assertEqual(len(blocks), 3)
        for index, snippet in enumerate(blocks):
            with self.subTest(example=index):
                checks = "\nassert fits(90, 20, 90, 200)\n"
                checks += f"assert fits(90, 21, 90, 200) is {index == 0}\n"
                result = subprocess.run(
                    [sys.executable, "-I", "-c", snippet + checks],
                    capture_output=True, text=True, timeout=5,
                )
                self.assertEqual(result.returncode, 0, result.stderr)


if __name__ == "__main__":
    unittest.main()
