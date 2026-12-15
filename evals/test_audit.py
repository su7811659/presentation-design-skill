"""End-to-end CLI checks against invented presentation data."""
import json
import subprocess
import sys
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

HERE = Path(__file__).resolve().parent


class TalkChecks(unittest.TestCase):
    def setUp(self):
        self.plan = json.loads((HERE / "valid.json").read_text(encoding="utf-8"))
        self.main, self.appendix = self.plan["slides"]
        self.time = self.main["metrics"][0]

    def check(self, status, *messages):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "plan.json"
            path.write_text(json.dumps(self.plan), encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(HERE.parent / "scripts/audit-talk.py"), str(path)],
                capture_output=True, text=True, encoding="utf-8")
        log = proc.stdout + proc.stderr
        self.assertEqual(proc.returncode, status, log)
        for msg in messages:
            self.assertIn(msg, log)

    def test_valid_and_appendix_excluded(self):
        self.appendix.update(planned_s=999, action_s=999)
        self.check(0, "35.0/75s", "W/T/L 3/0/1")

    def test_visible_denominator(self):
        self.appendix["visible"] = self.appendix["metrics"][0]["label"] = "18/12 (66.7%)"
        self.check(1, "missing count/base")

    def test_bad_numbers(self):
        self.main["visible"] = self.time["label"] = "15 秒，平均 5 秒，4/4 次 (13.4%)"
        self.check(1, "incorrect percentage", "wins/base", "missing total", "missing mean")

    def test_omitted_metric(self):
        self.appendix["visible"] += " 80%"
        self.check(1, "unmapped percentages")

    def test_mixed_scopes(self):
        other = deepcopy(self.appendix["metrics"][0])
        other["group"] = self.time["group"]
        self.main["metrics"].append(other)
        self.main["visible"] += other["label"]
        self.check(1, "mixed scopes")

    def test_overrun_and_hidden_claim(self):
        self.main.update(action_s=30, required_actions=1, speech="讀" * 200)
        self.check(1, "requires interaction", "route over budget", "interaction budget exceeded")

    def test_review_and_custom_rate(self):
        self.main.update(speech="成效評估", tabs=4)
        self.plan.update(han_per_min=4, max_demos=0)
        self.check(0, "69.0/75s", "check alias", "inspect density", "interaction budget exceeded")

    def test_blank_plan(self):
        self.main.update(takeaway="", planned_s=0)
        self.check(1, "missing takeaway", "missing speech or time")

    def test_tie_and_negative_effect(self):
        self.time.update(pairs=[["A", 10, 10], ["B", 10, 11]], mean="-0.5", total="-1")
        self.main["visible"] = self.time["label"] = "−5% saved, -1 s, -0.5 s mean, 0/2 faster"
        self.check(0, "W/T/L 0/1/1")

    def test_unusable_inputs(self):
        self.time["pairs"] = [["A", 1, 2], ["A", 1, 2]]
        self.check(2, "duplicate pair")
        self.time["pairs"] = [["A", 0, 1]]
        self.check(2, "zero baseline")
        self.plan["slides"] = [self.appendix]
        self.check(2, "no main slides")


if __name__ == "__main__":
    unittest.main()
