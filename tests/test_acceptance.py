"""Offline acceptance checks run from the repository root with unittest discovery."""

import hashlib
import itertools
import json
from pathlib import Path
import subprocess
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]
MODELS = ("gpt-6.3-astra", "claude-opus-5-6")


class PackageCompatibility(unittest.TestCase):
    def test_both_hosts_ship_the_same_skill_with_a_startup_hook(self):
        codex = json.loads((ROOT / "plugin.json").read_text())
        claude = json.loads((ROOT / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(codex["version"], claude["version"])
        self.assertTrue(codex["version"])
        for manifest in (codex, claude):
            self.assertEqual(manifest["name"], "engineering-writing")

        hook = ROOT / codex["extensions"]["com.openai"]["hooks"]
        self.assertEqual(hook.resolve(), ROOT / "hooks/hooks.json")
        self.assertTrue(json.loads(hook.read_text())["hooks"]["SessionStart"])
        self.assertIn("name: engineering-writing", (ROOT / "skills/engineering-writing/SKILL.md").read_text())


class Comparison(unittest.TestCase):
    def invoke(self, *options):
        return subprocess.run(
            [sys.executable, "-B", "evals/compare.py", *options],
            cwd=ROOT, text=True, capture_output=True, timeout=30,
        )

    def output(self, *options):
        result = self.invoke(*options)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def rows(self, *options):
        listing = self.output("--list", *options)
        self.assertTrue(listing.strip())
        return [json.loads(line) for line in listing.splitlines()]

    def test_full_matrix_covers_each_case_on_both_models_under_each_condition(self):
        rows = self.rows("--suite", "full", "--trials", "2")
        cases = {row["case"] for row in rows}
        trials = {row["trial"] for row in rows}
        self.assertEqual(len(trials), 2)
        self.assertCountEqual(
            [(r["model"], r["case"], r["condition"], r["trial"]) for r in rows],
            itertools.product(MODELS, cases, "ABC", trials),
        )
        self.assertTrue(all(row["area"] and row["fingerprint"] for row in rows))

    def test_operator_can_reproduce_a_single_selected_generation(self):
        example = self.rows("--suite", "pilot")[0]
        options = ("--suite", "pilot", "--case", example["case"], "--area", example["area"],
                   "--condition", "B", "--model", MODELS[1], "--trials", "1")
        rows = self.rows(*options)
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual((row["case"], row["area"]), (example["case"], example["area"]))
        self.assertEqual((row["condition"], row["model"]), ("B", MODELS[1]))
        self.assertEqual(rows, self.rows(*options))
        self.assertEqual(json.loads(self.output("--budget", *options))["generation"], 1)

    def test_pilot_budget_includes_a_reader_per_output_and_no_model_grading(self):
        options = ("--suite", "pilot", "--trials", "3")
        pilot = self.rows(*options)
        cases = {r["case"] for r in pilot}
        self.assertEqual(cases, {"plain", "novice", "relay", "correction", "api", "pitch"})
        self.assertLess(cases, {r["case"] for r in self.rows("--suite", "full")})
        self.assertEqual(len(pilot), 108)
        counts = json.loads(self.output("--budget", *options))
        self.assertEqual((counts["generation"], counts["reader"], counts["grading"]), (108, 108, 0))

    def test_public_prompts_vary_only_the_guidance_and_match_the_listed_fingerprints(self):
        rows = self.rows("--suite", "pilot", "--model", MODELS[0], "--trials", "1")
        for case in sorted({r["case"] for r in rows}):
            with self.subTest(case=case):
                self.check_prompts(case, [r for r in rows if r["case"] == case])

    def check_prompts(self, case, rows):
        self.assertCountEqual([row["condition"] for row in rows], "ABC")
        guidance = {}
        tasks = set()
        for row in rows:
            condition = row["condition"]
            result = self.invoke("--prompt", "--suite", "pilot", "--case", case,
                                 "--condition", condition, "--model", MODELS[0])
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(hashlib.sha256(result.stdout.encode()).hexdigest(), row["fingerprint"])
            self.assertNotRegex(result.stdout + result.stderr, r"(?i)grading rubric|answer key|held-out answers|graders:")
            prefix, separator, task = result.stdout.rpartition("\nTask\n")
            self.assertTrue(separator and task.strip())
            guidance[condition] = prefix
            tasks.add(task)

        self.assertEqual(len(tasks), 1)
        self.assertEqual(len(set(guidance.values())), 3)
        baseline = "For status updates, lead with the result. For explanations, use [Reader context]"
        self.assertIn(baseline, guidance["A"])
        self.assertNotIn(baseline, guidance["C"])
        self.assertNotIn("name: engineering-writing", guidance["C"])

    def test_invalid_requests_never_emit_a_plan_or_participant_prompt(self):
        self.assertTrue(self.output("--prompt", "--case", "plain", "--condition", "A").strip())
        for options in (("--budget", "--trials", "0"), ("--prompt", "--condition", "A"),
                        ("--prompt", "--case", "plain"), ("--prompt", "--case", "unknown", "--condition", "C")):
            with self.subTest(options=options):
                result = self.invoke(*options)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
