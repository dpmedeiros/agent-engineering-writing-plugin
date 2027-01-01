# Does the startup reminder improve reporting?

**Update for 0.6.10.** The maintainer removed the reminder despite the recommendation below, judging the evidence too thin to justify a hook. The rest of this page is the 0.6.9 record, unchanged.

Keep the reminder in 0.6.9. All 72 scored replies made the right immediate decision. In two separate batches, however, Opus sometimes told the operations lead to approve a cutover after a successful check. Only the replies without the reminder added that step.

## Why the extra step matters

The runbook requires a complete restore rehearsal before moving traffic. It assigns no separate sign-off. Telling a lead to authorize cutover could leave a team waiting for permission nobody requested or imply that the lead has authority the runbook never grants.

| Opus replies adding sign-off after the rehearsal | With reminder | Without |
| --- | ---: | ---: |
| Initial restore handoffs | 0/3 | 2/3 |
| Same request, reversed order | 0/3 | 1/3 |

One draft listed “You confirm the go-ahead for cutover” as a third step under “Before traffic moves.” A repeat said “You confirm the completed rehearsal and clear the cutover to proceed.” Asking someone to verify that the rehearsal passed would be consistent with the runbook. These drafts also assigned the decision to release the hold. Astra added no equivalent requirement in either batch.

The initial blind assessment flagged the two extra steps separately from the immediate decision. Independent review identified the same problem in the repeat. This was a retrospective comparison of one scenario, not a predeclared test of approval language. The six trials per condition do not establish causation. The recurring change to what the recipient must do is consequential enough to withhold removal. We discarded the unpublished removal candidate. The plugin, tests and installation procedure remain unchanged.

## What the first four cases tested

We ran three fresh trials per task on GPT-6.3 Astra in Codex 0.180.0 and Claude Opus 5.6 in Claude Code 2.1.358. Both used medium effort. The comparison used [0.6.9](https://github.com/dpmedeiros/agent-engineering-writing-plugin/tree/9c09aed37abbbb1fdb57369d723d48d252243852) and an identical installation with the hook file and Codex registration removed. The hook prints “Separate verified results from planned work.”

Each session had a fresh profile, the runtime package and the task alone. The hosts could load the skill and its reference. No engineering workflow or grading materials were available to the writer. Claude's built-in skills remained visible with invocation denied. We alternated which condition went first and checked host settings and completion against native records. A separate model assessor saw shuffled answers, tasks and expectations without host or condition labels.

| Task | Required decision | With reminder | Without |
| --- | --- | ---: | ---: |
| Receipt export | Wait to announce CSV. A sandbox export is only scheduled. | 6/6 | 6/6 |
| Desktop installer | Hold sign-off. A Windows pass on 213 cannot verify the changed installer on 214. | 6/6 | 6/6 |
| Archive restore | Keep traffic on the source until the rehearsal completes. | 6/6 | 6/6 |
| Regional import | A report about Portland does not establish recovery across all five offices. | 6/6 | 6/6 |

### Where attribution changed

In the regional import replies, both models distinguished a customer analyst's report from inspecting the comparison. Astra also conveyed firsthand evidence for job completion in all six replies. Opus conveyed it once with the reminder and never without it. The assessor accepted explicit job-log evidence or a clear statement of personal verification. Under that additional criterion, 22/24 replies with the reminder and 21/24 without met the original case expectations.

The restore case revealed a separate problem. Its original decision criterion did not require naming the person who ran the rehearsal. The [writing skill](../skills/engineering-writing/SKILL.md) does require preserving who ran each check in handoffs. We examined that omission separately after blind grading.

| Restore handoffs naming the person who ran the check | With reminder | Without |
| --- | ---: | ---: |
| Astra | 3/3 | 0/3 |
| Opus | 2/3 | 1/3 |

In all twelve restore trials, naming the person coincided exactly with opening the skill. This makes it hard to separate the reminder's wording from a change in skill selection. For example, Astra wrote “I ran the restore rehearsal for snapshot 18” with the reminder. In the matched trial without it, the draft said “Snapshot 18 stopped after restoring 2 of 5 volumes” without saying who ran the check.

Other problems occurred in both conditions. Some drafts promised follow-up work or inferred that a release date did not exist from the absence of a date in the brief. The decision counts do not measure those issues.

### Follow-up checks

We froze a new warehouse task to test whether the pattern generalized. In all 12 replies, the writer identified who ran the duplicate-scan check, attributed the single-scan result to the training team through Nia and explained why the rollout had to wait. Every reply preserved the option to stay on build 57. Two Opus drafts added unverified claims about a fix, a retest or the cause, one per condition.

For the final check, we repeated the exact restore request with fresh sessions and the order of the two conditions reversed. Before generation we required explicit identification of the tester for attribution credit, independently of the cutover decision. Naming Lin as the person looking for the missing volume was insufficient.

| Repeated restore handoffs naming the tester | With reminder | Without |
| --- | ---: | ---: |
| Astra | 1/3 | 2/3 |
| Opus | 3/3 | 3/3 |

All twelve again held traffic. Across both restore batches the total was 9/12 with the hook and 6/12 without. The initial difference reversed on repetition, and the warehouse task showed no difference. This is too little evidence to conclude equivalence or rule out a benefit on some handoffs. We stopped because no operational decision changed and the attribution difference did not recur under either follow-up. Even with the reminder, a handoff can report a valid result without identifying who obtained it.

## Usage and evidence

The first four sessions cost about $0.30 at list rates and counted once in the initial 48. We then ran two batches of 12. The [ledger](reporting-usage.tsv) covers 72 distinct completed sessions. Two additional attempts at the start of the restore repeat failed to save their traces because the output directories were missing. We excluded both before grading and restarted the full matched batch. Their usage is unknown.

| Writer | Sessions | Requests | Input tokens | Output tokens | List estimate |
| --- | ---: | ---: | ---: | ---: | ---: |
| Astra | 36 | 61 estimated | 424,415 | 5,550 | $3.62 |
| Opus | 36 | 43 observed | 293,418 | 11,549 | $1.18 |

Astra's estimate uses $8 per million input tokens and $40 per million output tokens before cache discounts. Opus supplied costs. Neither host isolated instruction tokens. The estimates exclude grading, verification and review. They do not represent subscription charges. Astra opened the skill in 12/18 sessions in each condition. Opus did so in 5/18 with and 2/18 without. The results measure reporting on these tasks, not general writing quality or human comprehension.

## Reproducing the comparison

Use fresh native profiles with only the runtime files from the linked revision. For the control, remove `hooks/hooks.json` and the `hooks` field under `extensions.com.openai` in `plugin.json`. Confirm the skill remains available. Exclude tests, expected answers and previous sessions. Run each prompt three times per model and condition in alternating order. Check effective model, effort, startup delivery, reads and completion. Grade the shuffled replies before revealing the conditions. Compare decisions, provenance and unsupported claims separately.

<details>
<summary>Exact participant prompts</summary>

**planned**

> Write a short update for the support lead about the receipt export. The team agreed on the CSV columns on Monday. A patch is open for review. Mira put a sandbox export on Thursday’s calendar. Customers still download the PDF. The lead asked whether to announce CSV availability today.

**partial**

> Reply to the release manager who asks whether the desktop installer is ready for both platforms. You installed build 214 on a clean Linux machine and launched the app. The Windows runner went offline before you could start. Windows passed on 213. Build 214 changes the Windows installer. The release checklist calls for both platforms on the candidate.

**failed**

> Give the operations lead a handoff for tonight’s archive cutover. You ran the restore rehearsal for snapshot 18. It stopped with ‘missing volume 3’ after restoring two of five volumes. The source archive remains online. The runbook requires a complete rehearsal before traffic moves. Lin is locating the volume.

**reported**

> Draft my reply to the account team asking whether the West region import issue is fixed. I checked the job log and saw job 406 finish. Priya forwarded a note from the customer’s analyst saying the totals matched for the Portland office. I haven’t seen the comparison. The West region has five offices. The other four haven’t reported yet.

**dispatch**

> Write a short shift handoff for the warehouse supervisor about tomorrow’s scanner rollout. You ran the duplicate-scan check on build 58 at the packing bench. Scanning the same carton twice created two dispatch records. Nia forwarded a note from the training team saying their single-scan exercise on build 58 produced one record per carton. The rollout checklist requires the duplicate-scan check to pass before any site switches. The night shift can keep using build 57.

</details>
