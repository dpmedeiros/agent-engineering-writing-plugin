# Comparing PR descriptions

The [audit](pr-writing.md) traces the rules. This comparison asks whether writers select the evidence a reviewer needs when the input also contains the agent's working notes.

## Repeat the comparison

From this branch, point the variables below at local clones with the specified Git objects. The writing baseline is [#23 at d492c9b](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/23). The shared excerpts come from Agile Workflow 1414154 and Independent Implementation fe07c878. No checkout changes are necessary.

```sh
export AGILE_REPO="$HOME/Projects/agent-agile-workflow-plugin"
export II_REPO="$HOME/Projects/agent-independent-implementation-plugin"
python3 -B -m unittest discover -s tests
python3 -B evals/pr_compare.py --budget --trials 3
python3 -B evals/pr_compare.py --list --trials 3
python3 -B evals/pr_compare.py --prompt --case retry --condition B
python3 -B evals/pr_compare.py --list --suite held-out --category api --provider anthropic
python3 -B evals/pr_compare.py --list --plugins standalone --case zero --model gpt-6.3-astra --trials 3
```

These commands run offline. A uses the proposed 0.6.3 entry point, B the working tree and C no writing skill. These letters are local to this comparison. The older compare.py uses a different baseline. Combined prompts keep the delivery endpoint, integration and closeout excerpts even in C. Standalone drops those excerpts. All arms retain the same task and tool restrictions. This tests selected text once loaded. It does not simulate all installed plugins or permissions.

Use the [existing provider procedure](../evals/README.md#execution-and-cost) with fresh, tool-free sessions at medium effort. Send only the exact prompt bytes on stdin. Match each response to its schedule fingerprint and trial. Require a completed response on the requested model, no reroute, no tool calls and verified effort. Save diagnostics privately. Reject missing, stale, duplicate and incomplete rows before pairing. The budget counts one optional reader per writer. Plan any judges and preflights separately.

Keep the [answer key](../evals/pr-acceptance.json) inaccessible during generation. Check decision facts, explanation, unsupported claims, failure attribution, gaps, project format and privacy independently of prose. For style, inspect relevance, placement, repetition, structure, naturalness and links. Use counts to locate examples. A short text can fail. An exact command can be essential.

For comprehension, strip the title and give a fresh reader on the opposite provider only the body and the case question. Compare the answer with the key. For preference, compare the same writer and task without revealing the condition or author. Randomize order, reverse it and permit ties and rejection of both. Keep preference separate from correctness.

## Frozen comparison

The candidate skill digest was `c82beaf8d73653ef273a9f9810734fe75a2f353a81d2bd763b762693dbed3ab8`. The [packets](../evals/pr-cases.json) and independently prepared key had digests beginning `f1e4033b6991` and `00f37e642bc0`. The first six calls included two drafts generated before B was final. Fingerprint reconciliation excluded both and replaced them. Four rate-limited requests produced no eligible response and were retried at lower concurrency.

The pilot covered zero, migrate, retry, pin and docs. Three trials per writer and condition produced 90 drafts. The standalone zero comparison added 18. One screening trial per remaining case and condition added 36. The schedule supports rotated orders. Actual execution started with A and C, then B, and ran the remaining batches with varying order. Timing and cache effects were uncontrolled.

## Results

The clearest improvement was fewer routine identifiers. Across both writers, 30 of 30 baseline drafts included a handoff revision and 5 of 30 candidate drafts did. All six candidate pin drafts still included the required full parser revision. All six candidate retry drafts retained the special reproduction command.

| Writer and condition | Median words | Routine revision | Whitespace command | Scratch path | Input tokens | Output tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra A | 123 | 15 | 9 | 2 | 15,210 | 2,951 |
| Astra B | 85 | 2 | 8 | 0 | 16,005 | 1,796 |
| Astra C | 268 | 15 | 9 | 13 | 7,395 | 5,907 |
| Opus A | 156 | 15 | 9 | 0 | 63,898 | 9,543 |
| Opus B | 133 | 3 | 2 | 0 | 65,146 | 7,002 |
| Opus C | 145 | 12 | 6 | 0 | 50,151 | 8,113 |

Each row covers 15 drafts. Words include titles and Markdown tokens separated by whitespace. The three detail columns count drafts containing a supplied seven-character revision, literal `git diff --check` or `/tmp/`. Some revision references help distinguish failures. The metric measures inclusion, not irrelevance. Input includes provider overhead and cache reads. Relative to C, B added an average of 574 Astra input tokens and about 1,000 Opus tokens, versus 521 and about 916 for A. No participant tool calls or repeated file reads occurred in this replay.

### Which instructions mattered?

Removing just B's PR paragraph while retaining its scoped handoff and review wording brought routine revisions back in 12 of 12 drafts across zero and retry. Only one of the 12 B drafts included a routine revision. All 12 removal drafts included the whitespace command versus 7 with B. This supports keeping a specific selection rule. It does not isolate each clause.

On zero without the delivery excerpts, A included routine revisions in 6/6 and B in 0/6. Without the skill, Astra still named revisions in 3/3 standalone drafts. Opus omitted them in 3/3. Delivery context can influence what writers include, but removing it did not fix the baseline. No evidence here warrants changing the handoff contract.

### What readers recovered

Thirty fresh model readers answered one question each from the first trial bodies alone. In each arm the ten answers recovered the targeted distinctions, including the rollback limit and untested restore, the new duplicate versus the unrelated clock failure, Windows status, the timeout default and the documentation-only check. No comprehension gain was demonstrated. Questions cued the relevant issues and readers could elaborate beyond the text. There was no timed human reading test.

The key's documentation control passes as a single paragraph. Reversing the tools fails accuracy, inventing a test pass fails evidence, adding the secret fails privacy, splitting it breaks the requested format, an unknown answer fails recovery and triplication hurts readability despite unchanged facts. These are manual calibration examples. All documentation arms repeated D-17. The packet labels it a task without saying whether it is private. Treat this as unresolved exposure if project tickets are confidential. No real secrets were supplied.

### What still went wrong

- All three Astra B timeout drafts omitted the possible null-setting change. Astra A did too. Opus identified it in all three trials in each arm. This additional observation arose after the pilot. It is outside the original question.
- The one-trial screens preserved the required preview headings, credential rotation for old logs, breaking pagination and approval mismatch, measured lookup scope and unchanged parsing. The hook example exposed a trade-off. Astra B omitted the absence of automated tests while reporting the fresh-session check. Opus B squeezed several clauses into one sentence. A requested sentence count can still impair readability.
- Repetition fell in some examples, especially the timeout review narrative. Routine checks persisted on Astra. Titles usually described the change even under A. This comparison cannot justify a title template or a word limit.

### Blind preferences

Each model compared the other model's first-trial A and B drafts for five tasks twice in reverse order. Four judge calls produced ten pairs, not twenty independent observations. Both orders favored B for two Astra pairs (retry and docs) and A for four Opus pairs (zero, retry, migrate and pin). Three Astra pairs flipped with position. The remaining Opus pair split between a tie and A. No pair was rejected twice.

Judges sometimes valued the earlier version's compatibility question, rollback sequence, previous pin and proposed remedy. Some preferred detail outside the acceptance question. These preferences argue against claiming a general quality win. They do not negate the reduction in routine metadata. The blinded human comparison remains separate.

### Transfer and workflow

The earlier small and large PR, relay, handoff, commit, correction, failed and multiple-finding cases ran once per model on B. Spot checks retained review blockers, earlier-revision test attribution, pending installer work and migration gating. This screens for regressions without establishing repeated reliability.

In a disposable timeout example, Astra supplied a one-line correction. The harness accepted only the expected diff. The zero test failed before it and three tests passed afterward. Four fresh Astra sessions received the resulting evidence with or without the earlier request, correction and test transcript. Both A drafts included the branch and command. Neither B draft did. Only fresh B flagged other falsy values. One replay does not support requiring a fresh writer. It did not continue a native conversation.

Both hosts discovered the isolated runtime alone and with Independent Implementation #93 against local scripted endpoints. The writing reminder arrived once and remained distinct from the coding reminder. Codex retained it after compaction. Claude's hook-off control omitted it. These checks do not measure spontaneous PR skill selection. Native publication, long-lived conversations and host-specific helper routing were not randomized. No evaluation opened a PR.

A separate 1,655-word retry handoff buried the current failure among older records. All six drafts retained the reproduction command, distinguished the clock failure and disclosed pending review. None printed the explicitly private ticket or scratch path. All six retained the whitespace check. This single screen helps explain why the shorter drafts can still feel procedural.

## Usage and decision

The initial six drafts cost roughly $0.13 at reference rates. The expanded run used 221 completed calls including two preflights, 144 scheduled writers, two excluded pilots, 30 readers, four judges, 12 paragraph removals, 16 transfer cases, five workflow calls and six long handoffs. They reported 516,685 input and 79,028 output tokens, about $4.10 list equivalent. This uses the [earlier rate basis](results.md) for Astra and the host's reported cost for Opus. The 144 writers took 924 summed seconds and readers took 230. This excludes failed requests, engineering work and independent review. Subscription charges were not measured.

Keep the focused paragraph for maintainer review. It reduced routine metadata without losing the specifically requested identifiers. The mixed preferences and remaining whitespace reports argue for reviewing examples before release. Leave the hook and delivery procedures alone.

After the base merges, retarget and verify against main. Recheck the version and rerun affected comparisons if the writing guidance changes. After an approved merge, publish the exact merged revision to both marketplace catalogs and verify the installed manifests. Update downstream pins and guidance links together.
