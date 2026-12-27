"""Offline contract checks for the writing comparison and installed guidance."""

import hashlib
import itertools
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("skills/engineering-writing")
PILOT = {"plain", "novice", "relay", "correction", "api", "pitch"}
MODELS = ("gpt-6.3-astra", "claude-opus-5-6")


def invoke(*args, env=None):
    return subprocess.run(
        [sys.executable, "-B", "evals/compare.py", *args],
        cwd=ROOT, env=env, capture_output=True, text=True, timeout=15,
    )


class ComparisonTests(unittest.TestCase):
    def output(self, *args):
        result = invoke(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def rows(self, *args):
        listing = self.output("--list", *args)
        return [json.loads(line) for line in listing.splitlines()]

    def test_relay_requires_ii_repo_but_plain_prompts_and_budgets_do_not(self):
        with tempfile.TemporaryDirectory() as home:
            env = dict(os.environ, HOME=home, USERPROFILE=home)
            env.pop("II_REPO", None)
            for settings in (env, dict(env, II_REPO="")):
                self.check_unconfigured_repo(settings)

    def check_unconfigured_repo(self, env):
        with self.subTest(ii_repo=env.get("II_REPO"), operation="relay prompt"):
            result = invoke("--prompt", "--case", "relay", "--condition", "B", env=env)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual(result.stdout, "")
            self.assertIn("II_REPO", result.stderr)
            self.assertNotIn("Traceback", result.stderr)

        with self.subTest(ii_repo=env.get("II_REPO"), operation="plain prompt"):
            result = invoke("--prompt", "--case", "plain", "--condition", "B", env=env)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn("\nTask\n", result.stdout)

        with self.subTest(ii_repo=env.get("II_REPO"), operation="relay budget"):
            result = invoke("--budget", "--case", "relay", env=env)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(json.loads(result.stdout)["generation"], 6)

    def test_pilot_schedules_each_combination_once(self):
        rows = self.rows("--suite", "pilot", "--trials", "2")
        actual = [(r["case"], r["model"], r["condition"], r["trial"]) for r in rows]
        self.assertCountEqual(actual, itertools.product(PILOT, MODELS, "ABC", (1, 2)))

    def test_full_suite_keeps_pilot_and_can_be_filtered_by_area(self):
        rows = self.rows("--suite", "full", "--trials", "1")
        self.assertGreater({r["case"] for r in rows}, PILOT)
        area = next(r["area"] for r in rows if r["case"] == "relay")
        selected = self.rows("--suite", "full", "--area", area, "--model", MODELS[1],
                             "--condition", "C", "--trials", "1")
        expected = [r for r in rows if r["area"] == area and r["model"] == MODELS[1] and r["condition"] == "C"]
        self.assertCountEqual(selected, expected)

    def test_bad_filters_and_invalid_counts_do_not_schedule_work(self):
        self.output("--list", "--suite", "pilot", "--trials", "1")
        for option, value in (("--trials", "0"), ("--trials", "-1"), ("--trials", "1.5"),
                              ("--case", "unknown"), ("--model", "unknown"), ("--condition", "D")):
            with self.subTest(option=option, value=value):
                result = invoke("--list", "--suite", "pilot", option, value)
                self.assertNotEqual(result.returncode, 0)
                self.assertEqual(result.stdout, "")
                self.assertNotIn("Traceback", result.stderr)

    def test_budget_counts_one_reader_per_generation_and_no_grading_calls(self):
        for args, expected in ((("--trials", "2"), 72),
                               (("--case", "api", "--condition", "B", "--model", MODELS[0], "--trials", "1"), 1)):
            with self.subTest(args=args):
                budget = json.loads(self.output("--budget", "--suite", "pilot", *args))
                self.assertEqual(budget["generation"], expected)
                self.assertEqual(budget["reader"], expected)
                self.assertEqual(budget["grading"], 0)

    def test_public_stimulus_has_same_task_and_fingerprints_exact_instructions(self):
        rows = self.rows("--suite", "pilot", "--trials", "1", "--model", MODELS[0])
        for case in PILOT:
            with self.subTest(case=case):
                self.check_prompts(case, [r for r in rows if r["case"] == case])

    def check_prompts(self, case, rows):
        tasks = set()
        instructions = set()
        for row in rows:
            prompt = self.output("--prompt", "--suite", "pilot", "--case", case, "--condition", row["condition"])
            self.assertEqual(hashlib.sha256(prompt.encode()).hexdigest(), row["fingerprint"])
            guidance, separator, task = prompt.rpartition("\nTask\n")
            self.assertTrue(separator and task.strip())
            self.assertNotRegex(prompt, r"(?im)^\s*(?:graders?|rubric|answer[ _]key|reader questions)\s*(?::|$)")
            instructions.add(guidance)
            tasks.add(task)
        self.assertEqual(len(tasks), 1)
        self.assertEqual(len(instructions), 3)

    def test_candidate_includes_documentation_only_for_applicable_tasks(self):
        entry = (ROOT / SKILL / "SKILL.md").read_text().split("---", 2)[-1].strip()
        docs = (ROOT / SKILL / "references/documentation.md").read_text().strip()
        for case in ("plain", "api"):
            with self.subTest(case=case):
                args = ("--prompt", "--suite", "pilot", "--case", case)
                candidate = self.output(*args, "--condition", "B")
                control = self.output(*args, "--condition", "C")
                self.assertIn(entry, candidate)
                self.assertNotIn(entry, control)
                self.assertEqual(docs in candidate, case == "api")
                self.assertNotIn(docs, control)


class PackagingTests(unittest.TestCase):
    def test_installed_hook_reminds_without_requesting_a_read(self):
        manifest = json.loads((ROOT / "plugin.json").read_text())
        hook_path = ROOT / manifest["extensions"]["com.openai"]["hooks"]
        self.assertEqual(hook_path.resolve(), ROOT / "hooks/hooks.json")
        events = json.loads(hook_path.read_text())["hooks"]["SessionStart"]
        commands = [hook["command"] for event in events for hook in event["hooks"]]
        self.assertEqual(len(commands), 1)
        reminder = subprocess.check_output(
            ["sh", "-c", commands[0]], cwd=ROOT, text=True,
            env={**os.environ, "CLAUDE_PLUGIN_ROOT": str(ROOT)},
        )
        self.assertTrue(reminder.strip())
        self.assertNotRegex(reminder, r"(?i)\b(?:re)?(?:read|load|open)\b|SKILL\.md")

    def test_standalone_skill_resolves_local_links_and_fragments(self):
        base = ROOT / SKILL
        for source in base.rglob("*.md"):
            self.check_document_links(base, source)

    def test_repository_readme_resolves_local_links_and_fragments(self):
        self.check_document_links(ROOT, ROOT / "README.md")

    def check_document_links(self, base, source):
        for target in re.findall(r"\]\(([^)\s]+)\)", source.read_text()):
            with self.subTest(source=source.name, target=target):
                self.check_link(base, source, target)

    def check_link(self, base, source, target):
        link = urlsplit(target)
        if link.scheme or link.netloc:
            return
        path = (source.parent / unquote(link.path)).resolve() if link.path else source
        self.assertTrue(path.is_relative_to(base) and path.is_file(), path)
        if link.fragment:
            headings = re.findall(r"^#+ (.+)$", path.read_text(), re.MULTILINE)
            anchors = [re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-") for heading in headings]
            self.assertIn(unquote(link.fragment), anchors)

    def test_short_replies_need_only_the_entry_point(self):
        entry = (ROOT / SKILL / "SKILL.md").read_text()
        self.assertIn("references/documentation.md", entry)
        self.assertNotIn("WRITING.md", entry)

    def test_guidance_does_not_require_a_humanizer_or_force_review_layout(self):
        for source in (ROOT / SKILL).rglob("*.md"):
            with self.subTest(source=source.name):
                guidance = source.read_text()
                humanizer = r"(?i)if a skill for .+? is available, use it|(?:run|use) (?:the )?humanizer\b"
                self.assertNotRegex(guidance, humanizer)
                self.assertNotRegex(guidance, r"(?i)use this layout .+?review|at most four plain sentences")
