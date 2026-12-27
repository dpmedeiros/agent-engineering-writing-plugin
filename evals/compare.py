"""Prepare matched writing prompts offline. No model calls are made."""

import argparse
from functools import lru_cache
import hashlib
import itertools
import json
import os
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
SKILL = Path("skills/engineering-writing")
BASELINE = "81768d4d6d4b28a5fc2cff74ce035d1c937e45d3"
II_REVISION = "fe07c8788fedb5ce3fec9a767cedbb1a92795700"
PILOT = {"plain", "novice", "relay", "correction", "api", "pitch"}
SHORT = {"plain", "conclusion", "progress", "idle"}
MODELS = ("gpt-6.3-astra", "claude-opus-5-6")
CONDITIONS = "ABC"


def arguments():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--list", action="store_true", help="print one JSON record per planned generation")
    mode.add_argument("--prompt", action="store_true", help="print the exact prompt for one case and condition")
    mode.add_argument("--budget", action="store_true", help="count planned calls")
    parser.add_argument("--suite", choices=("pilot", "full"), default="pilot")
    parser.add_argument("--area")
    parser.add_argument("--case")
    parser.add_argument("--model", choices=MODELS)
    parser.add_argument("--condition", choices=list(CONDITIONS))
    parser.add_argument("--trials", type=int, default=1)
    args = parser.parse_args()
    if args.trials < 1:
        parser.error("--trials must be positive")
    if args.prompt and not (args.case and args.condition):
        parser.error("--prompt requires --case and --condition")
    return args


def select_cases(args):
    cases = json.loads((ROOT / "evals/cases.json").read_text(encoding="utf-8"))
    ids = {case["id"] for case in cases}
    if len(ids) != len(cases) or not PILOT <= ids:
        raise ValueError("duplicate case or missing pilot case")
    selected = [
        case for case in cases
        if (args.suite == "full" or case["id"] in PILOT)
        and args.case in (None, case["id"]) and args.area in (None, case["area"])
    ]
    if not selected:
        raise ValueError("no cases match these filters")
    return selected


@lru_cache(maxsize=None)
def pinned(repo, revision, path):
    result = subprocess.run(
        ["git", "show", f"{revision}:{path}"], cwd=repo, capture_output=True, encoding="utf-8"
    )
    if result.returncode:
        raise ValueError(f"cannot read {revision}:{path} in {repo}: {result.stderr.strip()}")
    return result.stdout.strip()


def guidance(case, condition):
    if condition == "A":
        paths = [SKILL / "SKILL.md"]
        if case["id"] not in SHORT:
            paths.append(SKILL / "WRITING.md")
        paths.extend(SKILL / "references" / name for name in case["refs"])
        return [pinned(ROOT, BASELINE, path) for path in paths]
    if condition == "B":
        paths = [SKILL / "SKILL.md"]
        if case["docs"]:
            paths.append(SKILL / "references/documentation.md")
        return [(ROOT / path).read_text(encoding="utf-8").strip() for path in paths]
    return []


def prompt(case, condition):
    shared = []
    if case["ii"]:
        checkout = os.environ.get("II_REPO")
        if not checkout:
            raise ValueError("set II_REPO to the Independent Implementation checkout for this case")
        repo = Path(checkout).expanduser()
        shared = [pinned(repo, II_REVISION, path) for path in case["ii"]]
    instructions = "\n\n".join(shared + guidance(case, condition))
    return f"{instructions}\nTask\n{case['task']}\n".encode("utf-8")


def schedule(cases, args):
    models = (args.model,) if args.model else MODELS
    trials = range(1, args.trials + 1)
    for index, (case, model, trial) in enumerate(itertools.product(cases, models, trials)):
        offset = index % len(CONDITIONS)
        order = args.condition or CONDITIONS[offset:] + CONDITIONS[:offset]
        for condition in order:
            yield {
                "case": case["id"], "area": case["area"], "model": model,
                "trial": trial, "condition": condition,
                "fingerprint": hashlib.sha256(prompt(case, condition)).hexdigest(),
            }


def main():
    args = arguments()
    cases = select_cases(args)
    if args.prompt:
        sys.stdout.buffer.write(prompt(cases[0], args.condition))
    elif args.budget:
        count = len(cases) * args.trials * (1 if args.model else len(MODELS))
        count *= 1 if args.condition else len(CONDITIONS)
        print(json.dumps({"generation": count, "reader": count, "grading": 0}))
    else:
        for row in list(schedule(cases, args)):
            print(json.dumps(row))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError) as error:
        sys.exit(f"comparison failed: {error}")
