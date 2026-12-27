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

## Initial results on 0.6.4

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

## Initial usage and decision

The initial six drafts cost roughly $0.13 at reference rates. The expanded run used 221 completed calls including two preflights, 144 scheduled writers, two excluded pilots, 30 readers, four judges, 12 paragraph removals, 16 transfer cases, five workflow calls and six long handoffs. They reported 516,685 input and 79,028 output tokens, about $4.10 list equivalent. This uses the [earlier rate basis](results.md) for Astra and the host's reported cost for Opus. The 144 writers took 924 summed seconds and readers took 230. This excludes failed requests, engineering work and independent review. Subscription charges were not measured.

Keep the focused paragraph for maintainer review. It reduced routine metadata without losing the specifically requested identifiers. The mixed preferences and remaining whitespace reports argue for reviewing examples before release. Leave the hook and delivery procedures alone.

After the base merges, retarget and verify against main. Recheck the version and rerun affected comparisons if the writing guidance changes. After an approved merge, publish the exact merged revision to both marketplace catalogs and verify the installed manifests. Update downstream pins and guidance links together.
## Follow-up on 0.6.5

The first review found two gaps. The original reader question missed a compatibility effect and none of the questions graded titles separately. The scores above remain for 0.6.4 at 1d2620d. To reproduce that B, use its skill file. The CLI reads whichever candidate is in the checkout.

The [supplement](../evals/pr-followup.json) sets the threshold at two of three per case and model. It was frozen before generating new drafts. Its controls distinguish a supported outcome from a file label or an exaggerated claim. On direct title inspection, all nine earlier B titles per model named a supported effect across zero, migrate and pin. A title such as “Update default handling” would fail even with a perfect body. This is an independent dimension of the assessment, separate from reader recovery.

The corrected rule asks writers to compare old and new behavior for other inputs that followed the same path. In the original diff, zero and null both selected 30. Now either disables the timer if it reaches that code. Neither the configuration contract nor other test runs were supplied. A matched control changes only the diff to keep null at 30. It allows silence about unchanged behavior and rejects an invented regression. The prompts never mention the new grading objective.

```sh
python3 -B evals/pr_compare.py --list --suite followup --trials 3
python3 -B evals/pr_compare.py --prompt --suite followup --case zero-null-default --condition B
```

All three arms ran afresh. Astra A and C missed the changed null behavior in three of three trials each. Astra B described it in all three. One said those cases were not tested. The packet only establishes what the three reported tests covered, so that overclaim leaves **2/3** qualifying. Opus identified the change in all three trials in each arm. Two Opus B drafts referred to “the tests” without explicitly saying “reported”. I read that as referring to the three timeout tests described in the same body. A broader interpretation would be unsupported. Neither model invented a null regression on the control in any arm.

The additional detail has a cost. The six corrected zero drafts ran from 125 to 209 words including the title. Some included empty strings and booleans alongside null. The possibility is real in the code, but the packet leaves configuration validity open. A human editor could combine these cases in a single conditional sentence.

In the 30 core drafts, 0.6.5 reduced routine revisions to five but increased the Opus median from 162 to 207 words. An Opus documentation draft questioned support for other distributions despite an explicitly Debian task. A pin draft speculated about embedded carriage returns. One Opus retry draft lost the reproduction command. One migration draft shortened `check rollout --staging` to `rollout --staging`. A judge preferred the baseline documentation draft in both orders. We shortened the new instruction and limited consequences to those supported by evidence.

## The cost of asking for reproducibility

In 0.6.6 the rule allowed commands, hashes and workflow details when needed to evaluate or reproduce a result. The null disclosure held. Median lengths fell to 80 words on Astra and 155 on Opus. But 25/30 core drafts again included routine revisions. Astra also inferred an issue closure from a bare preview work item. The measure of length alone would have obscured the regression.

We restored the original candidate's final two sentences about links and keeping routine details internal, retaining the narrower request to check side effects. No other writing instruction changed between these two runs.

## Comparison on 0.6.7

The 0.6.7 skill SHA-256 is `05bfd0693839f0057e737a495d93990949f7ba274ed52d57547a2f98e80ac5c3`. The first table on this page describes the earlier experiment. This table uses fresh B responses for all five cases, the new follow-up zero runs for A and C, and the four other unchanged A and C packets from the initial comparison. Each cell covers the same tasks and trial counts. The case keys and threshold stayed fixed.

| Writer and condition | Median words | Routine revision | Whitespace command | Scratch path | Input tokens | Output tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra A | 123 | 15 | 9 | 4 | 15,210 | 3,113 |
| Astra B | 98 | 9 | 9 | 0 | 16,335 | 2,105 |
| Astra C | 287 | 15 | 9 | 12 | 7,395 | 5,987 |
| Opus A | 162 | 15 | 9 | 0 | 63,900 | 9,557 |
| Opus B | 148 | 0 | 2 | 0 | 65,684 | 8,021 |
| Opus C | 174 | 14 | 6 | 0 | 50,151 | 8,318 |

Both models passed all three trials on each null case. The change is conditional on the input reaching the worker. The supplied tests cover zero, positive and absent values. The revised drafts kept that distinction. The independent acceptance author disagreed with my first assessment of the titles. Two Opus titles said to honor zero without saying whether that meant immediate expiry or no timer. This leaves 1/3 Opus zero titles passing. All other title sets passed.

All six pin drafts included the required full revision. All six ordinary retry drafts included the exact interruption command, the new failure, the unrelated clock failure and pending review. Migration drafts kept the dependency and untested restore. Four of six documentation drafts still included the task reference. In the separate screening cases the approval mismatch, credential rotation, measured performance limits and preview template survived. The one-sentence hook example still compressed too much on Opus and left the absence of automated tests implicit on Astra.

Ten fresh opposite-model readers recovered the original target distinctions in the 0.6.7 B bodies. This checks only the five original questions. The new null criterion was scored directly on the writers. Judges preferred B in both orders for nine of the ten first-trial pairs. They preferred A for the Opus migration because it made the sequence explicit. They also sometimes rewarded speculative detail. Repeated tuning on the same examples, prior visibility of the results, and a single pair per writer and task limit generalization. There is no human preference result yet.

The isolated discovery and reminder checks passed again on both hosts alone and with #93. All 27 offline tests passed. The live tasks used a private adapter with Codex 0.180.0 and Claude Code 2.1.358. The repository reproduces the packets and schedule. It does not include authenticated execution or the private adapter.

The long retry packet exposed a real loss. The first Opus draft disclosed the blocking duplicate, unrelated clock failure and pending review but omitted the reproduction command. Two more matched trials per arm and model brought command retention to 2/3 for Opus B and 3/3 for Astra B. Both controls retained it in all three trials per model. No draft disclosed the private ticket. This clears the minimum while leaving a regression worth considering. In the timeout workflow both fresh and transcript-replay Astra drafts now identified the null effect. A continuing native implementation session remains untested.

Across the four versions, 451 completed evaluation calls used approximately 1.144 million input and 167,000 output tokens, or $8.79 list equivalent. This total includes the first 221 calls. The follow-ups used 72 writer calls for 0.6.5 and 48 new writers each for 0.6.6 and 0.6.7, with unchanged controls reused. Each follow-up added ten readers and four judge calls. The latter two versions each added four workflow and long-packet calls. Twelve further calls repeated the long-packet comparison. Failed requests, independent reviews and engineering sessions are separate.

The independent grader also treated D-17 and S17 as internal because only the handoff identified them. The source did not establish publication rights. Under this conservative interpretation, all three Astra documentation trials and one Opus trial failed privacy. The earlier body questions did not test this. The preview screen exposed the same ambiguity for F-29. Opus also shortened the command in the logging screen. The next revision asks for a standalone behavioral title and public references. It keeps exact reproduction instructions when needed.

## Final candidate 0.6.8

The final skill SHA-256 is `c69609e40a85a67ef29789f7c97d0e3d36a15f96023baef07bcd115295f5d2b3`. We repeated B with the same cases, models, medium effort, keys and tools. The controls are unchanged from the preceding table.

| Writer | Median words A → B | Routine revision A → B | Whitespace command A → B | Scratch path A → B | B input | B output |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Astra | 123 → 96 | 15 → 2 | 9 → 9 | 4 → 0 | 16,650 | 2,124 |
| Opus | 162 → 157 | 15 → 0 | 9 → 2 | 0 → 0 | 66,216 | 7,787 |

The strongest result is selection. Routine revisions fell from 30/30 to 2/30 while all six required parser pins and all six ordinary reproduction commands survived. The repeated long-packet comparison also retained the command in all six B drafts. Opus lengths changed little. The gain is specific to the tasks tested.

The final titles described the behavior, including what a zero setting does. The writers distinguished the changed null behavior from the matched unchanged case. D-17, S17 and F-29 no longer appeared. The candidate still has weaknesses. Astra routinely mentioned the whitespace command. In single-trial screens Opus shortened `check logs --debug` to `logs --debug`, inferred there was no previous way to preview and crowded the one-sentence hook description. Astra attributed the performance report to support staff without a source and left out the absence of automated hook tests. These cases warrant human attention before release.

Cross-model judges favored B in both orders on seven pairs and A on two. One pair split between B and a tie. The earlier Opus documentation draft distinguished a static comparison from running the command. Its migration draft was more explicit about rollout and recovery. The close choices and speculative details in some preferred answers make this a reason to inspect examples. Model preference cannot settle which version a maintainer wants.

The acceptance author scored all 36 repeated B responses across the five core cases and the negative control as passing. The six title sets each passed 3/3. All ten first-trial reader answers recovered the target distinctions. One reader inferred that #81 must land before backup, an ordering the body did not establish. Recovery of the requested facts does not imply that every additional inference was correct.

A private ledger reconciled 148 distinct sessions against the final comparison. It covers 90 core drafts, 18 negative controls, 18 long handoffs, 12 B screens and ten B readers. We checked Codex user-event bytes and Claude adapter input digests with native request metadata. Both hosts passed discovery and hook checks again. The eight transfer cases ran again on both hosts for 0.6.7 and 0.6.8. The transcript experiment was last run on 0.6.7.

The five versions together used 551 completed evaluation calls at about $10.61 list equivalent, excluding independent review, failed attempts and engineering work. The last 100 include the two sets of 16 transfer calls, 48 new writers, six long handoffs, ten readers and four judges. Historical repeats are included in cost, not pooled into the final scores.

## Fresh comparison on 0.6.9

The [five new cases](../evals/pr-fresh.json) use [new reader questions](../evals/pr-fresh-acceptance.json) and [corrected criteria](../evals/pr-acceptance.json). Score writing preferences separately from required facts and reader answers. Preserve material risks and verification gaps. Omitting optional checks carries no penalty. Earlier scores retain their original key from `git show 8e1e9cd:evals/pr-acceptance.json`.

Each model gets three trials per case and condition with the same shared guidance. A uses `d492c9b`, B uses the working tree at 0.6.9, C omits the writing skill and D inserts 0.6.8 from `8e1e9cd` before the task. With the variables [set above](#repeat-the-comparison), run this from the repository root to print all four versions of the tutorial packet offline.

```sh
python3 -B - <<'PY'
import json
from evals import pr_compare as pr

cases = json.loads((pr.ROOT / "evals/pr-fresh.json").read_text())
case = next(c for c in cases if c["id"] == "guide")
p = {a: pr.prompt(case, a, "combined") for a in "ABC"}
prior = pr.pinned(pr.ROOT, "8e1e9cd", pr.SKILL / "SKILL.md")
p["D"] = p["C"].replace(b"Task\nUse only", prior.encode() + b"\n\nTask\nUse only", 1)
for arm, packet in p.items():
    print(arm, packet.decode(), sep="\n")
PY
```

### Results

All 120 drafts retained the required decision facts in a blinded assessment. That includes the exact command for the new duplicate-delivery failure and the rollout dependency, incomplete deployment and risk of lost invoice precision. The original parser case still requires an exact revision by project policy. The new renderer case needs only the release version to identify the fix.

| Measure | #23 (A) | Previous #24 (D) | Revised #24 (B) | Minimal (C) |
| --- | ---: | ---: | ---: | ---: |
| Tutorial mentions that automated tests did not run (of 6) | 6 | 6 | 0 | 6 |
| Renderer revision included (of 6) | 5 | 0 | 0 | 6 |
| Handoff mentioned (of 30) | 21 | 3 | 0 | 8 |
| Literal Git whitespace check (of 30) | 12 | 5 | 0 | 11 |
| Handoff revision included (of 30) | 28 | 3 | 3 | 19 |
| Internal ticket or private path exposed (of 30) | 18 | 0 | 0 | 13 |
| Drafts with a definite unsupported claim (of 30) | 3 | 0 | 0 | 9 |
| Median body words on Astra | 113 | 95 | 78 | 257 |
| Median body words on Opus | 156 | 124 | 119 | 126 |

The eight pilot drafts counted once. Both hosts ran at medium effort with tools disabled. Counts describe these five tasks. A reference can be relevant even when counted. For example, all three revised Astra outage drafts identified the revisions where the regression passed and failed. They also still mentioned successful formatting. Some drafts described the cause as unknown without limiting that statement to the supplied evidence. The unsupported-claim counts exclude ambiguous readings like this.

For the first trial of each task and writer, a fresh reader on the opposite model saw only the body and question. Readers recovered the target facts in 10 of 10 previous and 10 of 10 revised descriptions. That measures simulated recall. Some readers added recommendations or inferred prerequisites beyond the stated rollout.

Opposite-model judges compared the same ten pairs anonymously, reversing positions in separate sessions. They preferred the revision for all five Astra pairs and the Opus migration in both orders. They preferred the earlier Opus drafts for the other four, sometimes valuing details such as the absence of automated tests for a tutorial correction. Writer and judge effects are confounded. These preferences cannot establish a human benefit.

The 120 writers, 20 readers and four judge sessions used 347,486 input tokens including cache activity and 45,668 output tokens. Their estimated list-price equivalent was $2.37, excluding engineering work and independent review.
