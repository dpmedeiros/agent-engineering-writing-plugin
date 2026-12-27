# Release verification for 0.6.3

Keep [PR #23](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/23) in draft. The release checks support the documentation changes. We still need to observe whether each host selects the skill on its own.

The runtime at `cb2e42d5e79aff63f941a422991f9a5e1220e9d7` retains the 412-word entry point from the [blind comparison](final-blind-comparison.md). Documentation tasks add 473 words. The comparison measured one person's preferences for 0.6.1. This follow-up checked only candidate B at medium effort on GPT-6.3 Astra and Claude Opus 5.6.

## What changed during verification

We replayed the six [scenario files](../evals/README.md) without tools, three times per writer. An independent assessor checked the responses against the supplied criteria. One scenario has two checks.

| Runtime | Batch | Responses meeting all criteria | Criteria met |
| --- | --- | ---: | ---: |
| b46ae47 | release23 | 34/36 | 40/42 |
| 9415644 | release23b | 36/36 | 42/42 |
| cb2e42d | release23c | 36/36 | 42/42 |

In the first batch, two Opus planning answers gave first-time users a filename without a path. We added a path example. Each later batch repeated the four documentation cases and reused 12 unchanged correction and handoff responses after checking prompt identity.

We also tested API documentation, onboarding, rewriting, staged links and skill authoring. Each writer produced three drafts per task. A fresh reader on the other model received only the draft and a question. We checked whether the draft conveyed the expected facts and whether the reader could recover them. These simulated results do not establish human comprehension.

| Batch | Writer | Reader | Observation |
| --- | ---: | ---: | --- |
| guide23 at 9415644 | 28/30 | 28/30 | Two Opus drafts questioned whether Preview sends mail. |
| guide23c at cb2e42d | 27/30 | 27/30 | All three Opus drafts raised that uncertainty. All avoided Publish. |
| workflow_explicit at cb2e42d | 5/6 | 6/6 | All readers identified the safe steps. One Opus diagram required a retry where the prose said to stop. |

The first batch also included invented escalation procedures and staged verification plans that assumed temporary directory creation succeeded. We executed none of those commands. The revised guide keeps author questions separate from operator instructions, limits procedures to documented facts and asks diagrams to agree with the text. Some drafts still assumed a trainer, query syntax or CSV headers. The counts cover the stated criteria only.

The original onboarding prompt left Preview's side effect implicit while the answer key required certainty. We added “Preview does not send mail.” and kept the question and expectations unchanged. This diagnostic is no longer held out. With the four unchanged cases from guide23c and this replacement case, the current suite yielded **29/30 drafts and 30/30 reader answers**. Every writer met the expectation at least twice per case. Keep the earlier misses when comparing revisions. The prompt change prevents attributing the improved result to the guide.

## Delivery and release limits

Codex 0.180.0 and Claude Code 2.1.358 discovered the local package. Scripted runs observed one startup reminder, none with the hook removed and one after Codex compaction. With Independent Implementation at `fe07c8788fedb5ce3fec9a767cedbb1a92795700`, the note received the writing reminder alone and the Python task received both reminders. Scripted Claude responses invoked the skill for API documentation and skipped it for a fact in both configurations.

The disposable profiles were signed out. Normal Codex tool discovery also exposed editing and delegation tools. Restricting dynamic tools hid the skill catalog and reminder. Neither setup established spontaneous selection under the intended isolation. Repeat the [live discovery check](results.md) before relying on automatic activation. Keep the [release order](assessment.md#independent-implementation-and-release-order) and record the formal verdict on the PR so it identifies the exact commit reviewed.

## Usage and reproduction

The [ledger](release-verification.tsv) counts 150 new drafts and 66 reader calls once each. It excludes two qualification calls, assessment and formal review. Codex used 105,827 input and 20,676 output tokens, about $1.67 at $8 and $40 per million respectively. Claude reported $2.02 for 438,637 input and 49,565 output tokens including cache activity. The combined estimate of $3.70 uses unrounded values. Subscription charges may differ.

Run these commands from the repository root. The plan covers all arms. Only the cases above ran in this follow-up. Compare the exact prompt bytes with the generation hashes in the ledger. The YAML replay is separate from the comparison plan.

```sh
python3 -B -m unittest discover -s tests -v
claude plugin validate .
python3 -B evals/compare.py --list --suite full --trials 3
python3 -B evals/compare.py --prompt --suite full --case workflow --condition B | sha256sum
```
