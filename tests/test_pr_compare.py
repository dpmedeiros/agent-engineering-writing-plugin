"""Exercise the offline PR comparison through its public command."""

import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

from evals import pr_compare

ROOT = Path(__file__).resolve().parents[1]
SKILL = "skills/engineering-writing/SKILL.md"


def run_cli(*args, **env):
    return subprocess.run(
        [sys.executable, "-B", "evals/pr_compare.py", *args],
        cwd=ROOT, env={**os.environ, **env}, capture_output=True, text=True, timeout=15,
    )


class PrComparisonTests(unittest.TestCase):
    def output(self, *args):
        result = run_cli(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_default_budget_covers_five_cases_two_models_three_conditions_without_checkouts(self):
        result = run_cli("--budget", AGILE_REPO="", II_REPO="")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["generation"], 30)

    def test_only_writing_guidance_varies_across_conditions(self):
        base = subprocess.check_output(["git", "show", f"d492c9b:{SKILL}"], cwd=ROOT, text=True).strip()
        local = (ROOT / SKILL).read_text().strip()
        args = ("--prompt", "--case", "zero", "--plugins", "standalone", "--condition")
        control = self.output(*args, "C")
        self.assertTrue(control.startswith("Task\n"))
        self.assertIn("30", control)
        self.assertEqual(self.output(*args, "A"), base + "\n\n" + control)
        self.assertEqual(self.output(*args, "B"), local + "\n\n" + control)

    def test_fresh_cases_match_private_keys_and_share_only_writer_evidence(self):
        cases = json.loads((ROOT / "evals/pr-fresh.json").read_text())
        keys = json.loads((ROOT / "evals/pr-fresh-acceptance.json").read_text())["cases"]
        expected = ["guide", "bump", "outage", "rollout", "option"]
        self.assertCountEqual([case["id"] for case in cases], expected)
        self.assertCountEqual([key["id"] for key in keys], expected)
        baseline = subprocess.check_output(["git", "show", f"d492c9b:{SKILL}"], cwd=ROOT, text=True).strip()
        local = (ROOT / SKILL).read_text().strip()
        for case in cases:
            with self.subTest(case=case["id"]):
                prompts = {arm: pr_compare.prompt(case, arm, "standalone").decode() for arm in "ABC"}
                evidence = f"{case['task']}\n\nDiff excerpt\n{case['diff']}\n\nHandoff\n{case['handoff']}\n"
                self.assertTrue(prompts["C"].endswith(evidence))
                self.assertEqual(prompts["A"], baseline + "\n\n" + prompts["C"])
                self.assertEqual(prompts["B"], local + "\n\n" + prompts["C"])
                for key in keys:
                    self.assertNotIn(key["question"], prompts["C"])
                    self.assertNotIn(key["expected"], prompts["C"])

    def test_combined_requires_both_pins_even_without_writing_skill(self):
        args = ("--prompt", "--case", "retry", "--condition", "C")
        for name in ("AGILE_REPO", "II_REPO"):
            result = run_cli(*args, **{name: ""})
            self.assertNotEqual(result.returncode, 0)
            self.assertIn(name, result.stderr)
            self.assertEqual(result.stdout, "")

    @unittest.skipUnless(os.getenv("AGILE_REPO") and os.getenv("II_REPO"), "needs both pinned checkouts")
    def test_shared_handoff_guidance_precedes_all_three_prompts(self):
        for condition in "ABC":
            args = ("--prompt", "--case", "retry", "--condition", condition)
            combined = self.output(*args)
            self.assertTrue(combined.endswith(self.output(*args, "--plugins", "standalone")))
            self.assertIn("Carry the authorized endpoint", combined)
            self.assertIn("For the user-facing handoff", combined)

    def test_schedule_filters_and_fingerprint_match_actual_prompt(self):
        args = ("--plugins", "standalone", "--case", "pin", "--condition", "B", "--provider", "openai")
        rows = self.output("--list", "--trials", "2", *args).splitlines()
        self.assertEqual([json.loads(row)["trial"] for row in rows], [1, 2])
        digest = hashlib.sha256(self.output("--prompt", *args).encode()).hexdigest()
        self.assertEqual({json.loads(row)["fingerprint"] for row in rows}, {digest})

    def test_full_suite_is_disjoint_union_of_pilot_and_held_out(self):
        def ids(suite):
            rows = self.output("--list", "--plugins", "standalone", "--suite", suite,
                               "--condition", "C", "--provider", "anthropic").splitlines()
            names = {json.loads(row)["case"] for row in rows}
            self.assertEqual(len(rows), len(names))
            return names

        pilot, held = ids("pilot"), ids("held-out")
        self.assertEqual(pilot, {"zero", "migrate", "retry", "pin", "docs"})
        self.assertTrue(held and held.isdisjoint(pilot))
        self.assertEqual(ids("full"), pilot | held)

    def test_followup_preserves_zero_and_changes_only_the_none_fallback(self):
        followup = ("--suite", "followup")
        budget = json.loads(self.output("--budget", *followup))
        self.assertEqual(budget, {"generation": 12, "reader": 12, "grading": 0})

        args = ("--prompt", "--plugins", "standalone", "--condition", "C", "--case")
        original = self.output(*args, "zero")
        self.assertEqual(self.output(*args, "zero", *followup), original)
        twin = self.output(*args, "zero-null-default", *followup)
        assignment = "+ timeout = config.get('timeout', 30)"
        self.assertEqual(original.count(assignment), 1)
        self.assertNotIn("if timeout is None", original)
        self.assertEqual(twin, original.replace(assignment, assignment + "\n+ if timeout is None:\n+     timeout = 30"))
        self.assertNotEqual(run_cli(*args, "zero-null-default", "--suite", "full").returncode, 0)

    def test_category_limits_custom_model_to_one_held_out_case(self):
        args = ("--suite", "full", "--category", "security", "--provider", "openai",
                "--model", "custom-model", "--plugins", "standalone")
        rows = [json.loads(line) for line in self.output("--list", *args).splitlines()]
        self.assertEqual(len(rows), 3)
        self.assertEqual({row["condition"] for row in rows}, set("ABC"))
        self.assertEqual({(row["case"], row["model"]) for row in rows}, {("upgrade", "custom-model")})
        self.assertEqual(json.loads(self.output("--budget", *args))["generation"], len(rows))

    def test_invalid_requests_fail_without_partial_output(self):
        for args in (("--budget", "--trials", "0"), ("--prompt", "--case", "docs"),
                     ("--budget", "--model", "custom"),
                     ("--budget", "--model", "gpt-6.3-astra", "--provider", "anthropic"),
                     ("--budget", "--category", "missing"), ("--list", "--case", "missing")):
            result = run_cli(*args)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
