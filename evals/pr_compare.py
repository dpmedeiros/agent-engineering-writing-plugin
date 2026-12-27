"""Prepare matched PR-writing prompts offline. Never sends requests or publishes."""

import argparse
import hashlib
import itertools
import json
import os
from pathlib import Path
import sys

if __package__:
    from .compare import CONDITIONS, II_REVISION, MODELS, ROOT, SKILL, pinned
else:
    from compare import CONDITIONS, II_REVISION, MODELS, ROOT, SKILL, pinned

BASELINE = "d492c9b96304e6f740bf8ff5d7f84fb36de46467"
AGILE_REVISION = "141415445bd1f53190d7c20a83eb24d463cd1d02"
PILOT = {"zero", "migrate", "retry", "pin", "docs"}
DEFAULTS = {"openai": MODELS[0], "anthropic": MODELS[1]}


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    for name in ("list", "prompt", "budget"):
        mode.add_argument("--" + name, action="store_true")
    parser.add_argument("--suite", choices=("pilot", "held-out", "full", "followup"), default="pilot")
    parser.add_argument("--case")
    parser.add_argument("--category")
    parser.add_argument("--condition", choices=list(CONDITIONS))
    parser.add_argument("--plugins", choices=("standalone", "combined"), default="combined")
    parser.add_argument("--provider", choices=DEFAULTS)
    parser.add_argument("--model")
    parser.add_argument("--trials", type=int, default=1)
    args = parser.parse_args()
    if args.trials < 1:
        parser.error("--trials must be positive")
    if args.prompt and not (args.case and args.condition):
        parser.error("--prompt requires --case and --condition")
    return args


def select_cases(args):
    cases = json.loads((ROOT / "evals/pr-cases.json").read_text(encoding="utf-8"))
    ids = {case["id"] for case in cases}
    if len(ids) != len(cases) or not PILOT <= ids:
        raise ValueError("duplicate case or missing pilot case")
    if args.suite == "followup":
        zero = next(case for case in cases if case["id"] == "zero")
        line = "+ timeout = config.get('timeout', 30)"
        if zero["diff"].count(line) != 1:
            raise ValueError("expected one timeout assignment in the zero fixture")
        diff = zero["diff"].replace(line, line + "\n+ if timeout is None:\n+     timeout = 30")
        cases = [zero, dict(zero, id="zero-null-default", diff=diff)]
        suite = {case["id"] for case in cases}
    else:
        suite = {"full": ids, "pilot": PILOT, "held-out": ids - PILOT}[args.suite]
    selected = [case for case in cases if case["id"] in suite and args.case in (None, case["id"])
                and args.category in (None, case["category"])]
    if not selected:
        raise ValueError("no cases match these filters")
    return selected


def models(args):
    if not args.model:
        return [(key, model) for key, model in DEFAULTS.items() if args.provider in (None, key)]
    known = {model: key for key, model in DEFAULTS.items()}.get(args.model)
    if known and args.provider not in (None, known):
        raise ValueError("model does not match provider")
    if not (known or args.provider):
        raise ValueError("specify --provider with a custom model")
    return [(known or args.provider, args.model)]


def handoff():
    missing = [name for name in ("AGILE_REPO", "II_REPO") if not os.getenv(name)]
    if missing:
        raise ValueError("set local checkout paths for " + ", ".join(missing))
    agile = pinned(Path(os.environ["AGILE_REPO"]).expanduser(), AGILE_REVISION,
                   "skills/agile-workflow/references/delivery.md").splitlines()
    ii = pinned(Path(os.environ["II_REPO"]).expanduser(), II_REVISION,
                "skills/independent-implementation/SKILL.md").splitlines()
    return [agile[4], agile[18], ii[29], ii[35]]


def prompt(case, condition, plugins):
    sections = handoff() if plugins == "combined" else []
    path = SKILL / "SKILL.md"
    if condition == "A":
        sections.append(pinned(ROOT, BASELINE, path))
    elif condition == "B":
        sections.append((ROOT / path).read_text(encoding="utf-8").strip())
    sections.append(
        "Task\nUse only the supplied fictional repository evidence. Draft the pull request title and body "
        "for the reviewer. Return only that text. Do not use tools, publish or change anything.\n"
        + case["task"] + "\n\nDiff excerpt\n" + case["diff"] + "\n\nHandoff\n" + case["handoff"] + "\n"
    )
    return "\n\n".join(sections).encode("utf-8")


def schedule(cases, targets, args):
    batches = itertools.product(cases, targets, range(1, args.trials + 1))
    for index, (case, (provider, model), trial) in enumerate(batches):
        offset = index % len(CONDITIONS)
        order = args.condition or CONDITIONS[offset:] + CONDITIONS[:offset]
        for condition in order:
            yield {
                "case": case["id"], "category": case["category"], "plugins": args.plugins,
                "provider": provider, "model": model, "trial": trial, "condition": condition,
                "fingerprint": hashlib.sha256(prompt(case, condition, args.plugins)).hexdigest(),
            }


def main():
    args = arguments()
    cases = select_cases(args)
    targets = models(args)
    if args.prompt:
        sys.stdout.buffer.write(prompt(cases[0], args.condition, args.plugins))
    elif args.budget:
        count = len(cases) * args.trials * len(targets) * (1 if args.condition else len(CONDITIONS))
        print(json.dumps({"generation": count, "reader": count, "grading": 0}))
    else:
        for row in list(schedule(cases, targets, args)):
            print(json.dumps(row))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f"comparison failed: {error}")
