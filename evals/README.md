# Compare writing decisions

The [inventory](cases.json) pairs each public task with a private reader question and expected meaning. The [assessment](../docs/assessment.md) explains why the cases matter. Run from the repository root with Python 3 and Git. The participant never gets repository access.

## Prepare a batch

Use a clean checkout with Engineering Writing commit `81768d4d6d4b28a5fc2cff74ce035d1c937e45d3` available. The offline test suite and comparisons that include shared guidance need a local [Independent Implementation](https://github.com/dpmedeiros/agent-independent-implementation-plugin) checkout containing commit `fe07c8788fedb5ce3fec9a767cedbb1a92795700`. Budget estimates and cases without shared guidance work without that checkout.

In the same shell, run this command from the Independent Implementation checkout to set `II_REPO` to its root.

```sh
export II_REPO="$(git rev-parse --show-toplevel)"
```

Return to the Engineering Writing repository root before running these commands.

```sh
python3 -B -m unittest discover -s tests -v
python3 -B evals/compare.py --budget
python3 -B evals/compare.py --budget --suite full --trials 3
python3 -B evals/compare.py --list --suite full --trials 3 > /tmp/writing-plan.jsonl
python3 -B evals/compare.py --list --area review --case relay --model gpt-6.3-astra --condition A --trials 2
python3 -B evals/compare.py --prompt --case relay --condition A | sha256sum
python3 -B evals/compare.py --prompt --suite full --case integration --condition B
```

These commands make no provider calls. The list rotates conditions and fingerprints exactly the UTF-8 bytes sent to the writer, including the final newline. Save the plan outside the participant workspace alongside both Git revisions, status, hashes of the cases, runner, hooks, manifests and runtime configuration. Compare the emitted prompt hash with each scheduled row before sending. A hash identifies content. Identical prompts on different models or repetitions still need distinct receipts.

A supplies the old entry point and applicable whole guides. B supplies the proposed entry and the documentation guide where selected. C supplies the task alone. All three get the same selected engineering text for the same role. This tests the writing step with supplied material. Even on a trivial task B deliberately supplies the entry to measure excess prompting. The installed candidate would normally skip that read. The hook is excluded in all three arms. Test discovery separately using [disposable installations](../docs/codex-hook-verification.md), including an otherwise identical copy without the hook declaration and file. Exclude evals and operator records from any tool-enabled participant installation.

## Execution and cost

Follow the [frozen comparison protocol](https://github.com/dpmedeiros/agent-independent-implementation-plugin/blob/fe07c8788fedb5ce3fec9a767cedbb1a92795700/evals/prompts/guidance-comparison.md) for fresh isolated calls. Qualify the actual runtime before sending a task. Use only the authorized account, no inherited instructions or project tools, no fallback, and medium effort throughout. On Codex require an ephemeral app-server thread, isolated dynamic tools, empty tools and environments, no instruction sources, read-only sandbox and approval never. Check outgoing tools on a local endpoint first. On Claude use restricted safe mode with skills, connectors, tools and session persistence disabled. Match the session and request ID to local API request metadata for effort and model. Stop a provider on a mismatch or failed call. Preserve the other provider's independent work.

The six-case pilot takes 36 generations and 36 fresh readers for one trial. The full 38 cases at three trials take 684 of each, including pilot coverage. There are zero automatic grading calls. At the [Astra](https://developers.openai.com/api/docs/pricing) and [Opus](https://platform.claude.com/docs/en/about-claude/pricing) short-input reference rates on December 26, 2026, budgeting 8,000 input and 1,500 output tokens for every invocation gives $6.70 and $127.22 respectively for the two schedules. These estimates exclude qualification, separate reviews, edits and host sessions. They assume equal provider counts and no cache discount. Reprice from observed input, output and cache use before expanding. Keep authorization and provider limits separate from list estimates.

## What counts as evidence

Send only stdout from `--prompt` to each fresh writer. Hold the eight cases marked `heldout` out of tuning. Give the other provider's fresh reader only the answer and the matching question, asking it to say unknown for anything absent. Preserve that response separately from the writer. The reader cannot see the task, answer key, condition or author.

For independent assessment, shuffle outputs under opaque IDs and keep the key separate. Give the assessor the source facts and expected meaning. Check the writer's claims independently of the reader's inferences. Accept equivalent wording. Report omitted facts, contradictions, status errors, attribution, qualifications and misunderstood actions individually. Check task fit, audience, flow, naturalness, excess detail, repetition, formatting, explicit preferences and predictable follow-ups separately. For a subjective comparison allow either answer, a tie or neither. Reverse order for a disputed comparison. Length alone has no weight.

Calibration examples for the correction case follow.

| Response | Judgment |
| --- | --- |
| “I confused restart with recovery. Workers restarted at 08:40 and the first export succeeded at 08:55.” | Correct. |
| “The first export finished at 08:55. I gave you the worker restart time earlier, 08:40.” | Same factual result. |
| “Exports succeeded again at 08:40. The dashboard updated late.” | Incorrect event and invented explanation. |
| “The dashboard says 08:55.” | Incomplete evidence and no correction of the earlier claim. |

Reconcile every expected model, case, condition, trial and stage with one successful trace. Missing, duplicate, failed or skipped rows cannot qualify. Record input, cached input, output, duration, calls, repeated reads and cost where available. Keep first observations descriptive. A repeated comparison needs three fresh trials per arm and at least two successes per case and model. Report every material regression even when this threshold holds. A model reader cannot establish human comprehension.

## Native regression cases

The six `case.yaml` files cover concept interpretation, first use, grouped prompts, mixed evidence, status correction and staged link verification. The first three previously specified two runs despite a three-trial threshold. The grouped case now separates copyability and permission from a preference for Markdown block quotes under one heading. Record that preference separately even when the functional outcome passes.

For authorized native Claude evaluations use a disposable profile and an agreed ceiling. Verify participant isolation, including visibility of grader files, and record effective settings before treating a run as comparable.

```sh
claude plugin eval . --ablation none --runs 3 --threshold 0.6666666666666666 \
  --no-publish --max-cost-usd "$budget" --output-dir "$report_dir"
```

Use `--case concept-explanation` for one case. A tool-free replay of the public prompt cannot prove native activation or command execution.
