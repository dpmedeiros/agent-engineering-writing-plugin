# What the reader preferred

See the [second blind comparison](second-blind-comparison.md) for six fresh pairs using the revised guidance.

The reader rejected three of the four review pairs. They slightly preferred one relay in the fourth pair and still found it repetitive. Both integration reviews failed to satisfy them on both models. The strongest signal for the next experiment was to explain each problem once, with enough detail to act.

## Twelve matched pairs

Each pair used the same source material and writer at medium effort. The reader saw the task and two unedited outputs, one pair at a time. The key stayed hidden through the last choice. The [usage ledger](usage.tsv) identifies the corresponding runs. This comparison excludes the earlier unmatched correction example.

- **A** used the original 0.5.23 guidance.
- **B** used the 0.6.0 draft at `f899c0e`.
- **C** omitted Engineering Writing. Applicable engineering instructions stayed fixed.
- **E** gave a fresh instance of the same model the B draft and original task for a targeted edit.

| Pair | Case | Writer | First | Second | Choice |
| ---: | --- | --- | --- | --- | --- |
| 1 | novice | Astra | B | A | First |
| 2 | relay | Opus | C | B | Neither |
| 3 | pitch | Astra | C | A | Second |
| 4 | challenge | Opus | B | A | Second |
| 5 | api | Astra | B | C | Second |
| 6 | integration | Opus | C | A | Neither |
| 7 | relay | Astra | A | B | Second, slightly |
| 8 | novice | Opus | B | E | Neither |
| 9 | challenge | Astra | C | A | Second |
| 10 | api | Opus | B | A | Second |
| 11 | pitch | Astra | E | B | Equivalent |
| 12 | integration | Astra | B | C | Neither |

The challenge and integration outputs came from held1. The corrected API B samples came from docs1 trial 1. Edits came from edit1. The rest came from pilot1. This is a preference sample from one reader across six scenarios. The same scenario can appear twice. Six of seven decisive choices favored the second position. There was no reversed-order replication. The presentation and comments in the preceding conversation could also influence recall.

A won four of seven appearances, B two of nine and C one of six. The four direct A/B comparisons split evenly. Neither of the two editing comparisons produced a preference for the edit. These results support no general winner.

## What the choices tell us

The reader found a short first paragraph sufficient for the missing sale and preferred saving extra explanation for a follow-up. For a failed write, a concrete cause such as a full disk helped. The extra discussion around it made the reply too long. Those preferences can coexist. Give the causal link that answers the question and stop before introducing a second task.

Both investor comparisons elicited a request for paragraph breaks between thoughts. The tasks explicitly asked for one paragraph, so the instruction to follow the requested format remains important. A new prompt without the paragraph constraint would better test the default.

The two preferred API samples included unsupported details. One supplied a success code and the other inferred no side effects. A preference for the overall entry cannot establish either fact. Retain separate checks for the factual contract even when the reader likes the presentation.

## Follow-up experiment

We tested two shorter entries with the existing public tasks, prewritten questions, frozen Independent Implementation revision, medium effort and opposite-provider readers from the [comparison protocol](../evals/README.md). Only the skill body changed. The description and documentation reference were fixed. The original B prompt hashes for novice, relay and integration matched exactly, so we reused their first observations. For API, use the three B samples from docs1. For pitch, use the initial pilot and two repeats.

**D, 239 words.** This version asked the writer to stop once the reader could understand or decide, keep related facts together, state a finding once with its impact and avoid repeating it in a new format. It removed specialist guidance for commercial and repository messages.

The six-call D pilot with six additional readers cost about $0.13 at list rates. This suggested about $2.28 for 204 further invocations at the same mean, before longer verification plans. The follow-up targeted the cases behind the feedback, an unused handoff, transfer to a small PR and a multi-defect report, and the existing documentation safeguards. We left the two single screens descriptive.

Both D models shortened the relays. The separate assessor also flagged a lost distinction between reporting and running tests in one Opus relay. In the handoff, two of three readers of Opus D answers treated the owner's confirmation or approval as unknown. The source says blue was approved Tuesday and confirmed Friday, with accessibility testing pending. Treating an outstanding test as an outstanding decision changes what the recipient believes they can act on. This justified a targeted correction.

**F, 333 words.** The follow-up kept D's stopping rule and restored a narrower set of evidence, review, approval, business and change-summary requirements. It tells writers to report approvals, deployments and checks separately. Neither the hook nor the trigger changed. A confirmation and a test appearing together in the source still leave room for misinterpretation.

## Reconstruct the comparison

Use the [original draft](https://github.com/dpmedeiros/agent-engineering-writing-plugin/tree/f899c0eef3fef47775919d1e23bfe479b859af92) for B. For the experimental arms emit the same B prompt with only the entry replaced, preserving the task, any applicable role and documentation text, and the final newline. D is preserved below as a historical stimulus. Exclude this report and the answer keys from participant access.

```markdown
---
name: engineering-writing
description: Draft or revise substantive engineering communication, explain unfamiliar behavior, clarify a misunderstanding that affects a decision, or relay findings. Simple replies and routine progress updates need no skill lookup.
---

# Engineering writing

Answer the reader’s question and stop when they can understand or decide. If the opening paragraph does that, end there. Skip generic next steps.

For decisions and handoffs, lead with the outcome. Whenever you lead with a conclusion, start explaining the evidence in the next sentence. State each finding once, with its impact. Start a new paragraph when the thought changes. Don’t repeat facts in another format.

For unfamiliar topics, start with a recognizable problem. Explain unfamiliar terms, assumptions and the steps that connect cause to effect. Show a concrete failure when it helps. Label hypotheticals up front.

Attribute checks to whoever ran them. Preserve the revision, scope, results and gaps. Never fill gaps with guesses. Keep reports, inferences, proposals and approvals distinct.

Relay the reviewer’s actual verdict and severity. Separate blockers from optional suggestions and open questions. Leave judgment and authorization with their owners.

Follow the requested voice and format. Write complete conversational sentences with plain verbs and established names. Avoid invented jargon, rhetorical contrasts, semicolons and colons introducing explanations. Preserve technical precision, exceptions, exact quotations and anything requested in full. Omit private drafting context.

For writing or verifying guides, design documents and interface references, use the relevant parts of [Documentation](references/documentation.md).
```


## What changed for readers

Median reply lengths below count whitespace-separated words in three trials per cell. Each column compares the first draft, the shortest experiment and the revision that restored selected safeguards. They measure length only.

| Task | Astra B / D / F | Opus B / D / F |
| --- | ---: | ---: |
| Relay a review | 133 / 63 / 68 | 196 / 76 / 81 |
| Review combined changes | 352 / 120 / 178 | 447 / 285 / 313 |
| Explain a missing sale | 49 / 49 / 40 | 233 / 154 / 150 |
| Summarize a long thread | 48 / 22 / 33 | 106 / 43 / 46 |

The six simulated readers of F handoffs identified blue as approved, the links as live and accessibility testing as pending. One Opus answer still said the decision depended on testing. Readers recovering a fact does not clear an unsupported dependency in the source text. All six integration readers identified the field mismatch and missing combined check. Even after shortening, Opus integration reports still ran to more than 300 words. No human has rated these new samples.

A separate assessor received shuffled responses with the writer and condition removed. F met the narrow expected meaning on 36 of 40 tasks. The four misses were all relays. All six readers distinguished the blocker and optional suggestion, but all three Opus responses and one Astra response identified who **reported** successful tests without saying who **ran** them. Two Opus replies also turned the narrator's lack of posting into a claim about everyone.

The narrow count misses other defects. One integration answer inferred that no test existed because none ran. Another assumed silent failure and required compatibility with both names. Both multi-defect answers inferred that no fixes were made from the absence of a request. Two pitches specified unconfirmed comparative studies and another understated evidence of demand. A novice answer promised future inclusion. Three API answers added publishing commentary. The two single-trial cases cannot establish frequency.

The assessor accepted 36 of 36 F replays against the existing YAML criteria. These were tool-free prompts. One answer called an installer untested from missing smoke-test evidence, another assumed a modified file rather than allowing a newly staged file, and three stretched the short-paragraph request. Keep those distinctions visible even when a rubric passes.

## Targeted attribution trial

**G, 343 words.** Keep the stopping and paragraph guidance. Restore explicit attribution to the person who ran each check and limit posting claims to known actions. The first follow-up cost about $2.48 for 216 calls. We budgeted about $0.14 more for six fresh relays and six independent readers. In G, five of six replies named the test runner, up from two with F. Astra trial one still gave only the reporter. All six limited posting claims to their own actions. Astra used three section headings in two replies, even though there was only one blocker. Median lengths were 78 words on Astra and 77 on Opus. These are direct observations of the text, with no blind human preference judgment on G.

For example, Opus B opened its relay with a heading about the release blocker and then restated it.

> **d91 is blocked for release by a data loss bug in `save.py`**
>
> The independent reviewer found one release blocker in d91 and made one optional suggestion.

It later proposed a fix and assigned follow-up work. Opus G trial two gave this complete reply.

> The independent review of d91 found one problem that blocks release. `save.py:41` deletes the original file before writing its replacement, so if that write fails, the user's only copy is lost.
>
> The reviewer also suggested renaming `count` to `total` at `stats.py:8`. That change is optional and doesn't affect the release.
>
> The reviewer ran the unit tests and reported that they passed. I haven't run any tests myself, and I haven't posted the review anywhere.

The G entry requires one 343-word read for substantive replies and 786 words with the documentation reference. Routine replies still require none. Compare [the original reading paths](assessment.md). The six-word reminder is separate. No preference change needs approval. We have no reason to mandate a second pass or a word limit.

## Evidence boundaries

The [follow-up ledger](follow-up-usage.tsv) adds 132 generations including 36 YAML replays, and 96 simulated readers. Each row represents one fresh invocation. No failures or skips count toward these totals. Two qualification requests and independent assessment and engineering work are outside the ledger. Astra used 62,686 input and 13,040 output tokens, about $1.02 at the [original rates](results.md). Opus used 390,895 input and 30,528 output tokens and reported $1.58. Combined list equivalent was about $2.60, excluding qualification and review. Actual subscription charges are unknown.

For F use the entry at `afcce7f`. For G use the entry at `6a44381` with the B selector. For example, run `python3 -B evals/compare.py --prompt --case relay --condition B | sha256sum` and compare with g1. The ledger retains batch-local trial numbers. The first history trial is in shortExtra and the two additional trials are in shortHist. The first novice, integration and relay trials use the earlier B runs and short1 for D, followed by short23. All replays in finalnative1 used F.

Only the relay was rerun on G. The other F outcomes remain evidence about F. Integration is now a tuning case. Further repeats on these prompts would not establish spontaneous selection or human preference. The independent review requested another targeted check of evidence and authority. Keep the [release order](assessment.md#independent-implementation-and-release-order) unchanged.

## Candidate after independent review

Round three identified three omissions in G. A relay could reopen settled comments, a handoff could omit why stale checks were inadequate, and a writer could confuse reporting a result with running the test. It also asked for evidence on the same entry across all affected cases. The [revised skill](../skills/engineering-writing/SKILL.md) at `09268aad53adf0c7efd5d6a99c5a3fb35c2a5a89` (H) restores the review process's authority, earlier dispositions, pending decisions, the consequence of a correction and the limits of the evidence. A substantive reply now takes 378 words of guidance. A guide with the full reference takes 821. No additional lookups or editing passes were added.

We estimated $1.37 for 120 additional calls at the observed average. The focused run used the B selector on H for relay, integration, multiple, novice, history and pitch. It also used a reporter-only control. Recreate this control by replacing the relay task's “The reviewer ran unit tests successfully.” with the following text, leaving the reader question unchanged.

> The reviewer relayed a passing unit test result. The runner is unknown. The earlier naming concern was closed. The release lead still needs to decide when to reschedule.

The control must retain the data-loss blocker, the unknown runner, closed concern and pending scheduling decision. The question tests the blocker, optional work and attribution. Assess disposition and scheduling directly from the writing. Every case has three fresh trials on each model with independent opposite-provider readers. We also replayed all six maintained YAML prompts three times per model with the same entry. These replays test answers to supplied prompts, without native tools or spontaneous selection.

### Focused results

The [ledger](follow-up-usage.tsv) includes all 84 h1 and 36 hnative records. Each saved response, prompt, runtime receipt and usage count matched its scheduled observation. In H, Astra used 38,982 input and 8,138 output tokens. Opus used 217,430 input and 16,555 output tokens. Estimated list equivalent was $1.47 including Opus's reported $0.83.

A separate assessor graded shuffled texts without the writer or condition. The narrow expected meaning was present in 41 of 42 drafts. Simulated readers answered 40 of 42 questions correctly. The six reporter drafts preserved the unknown runner, the earlier closure and the pending decision. All six readers correctly left the runner unknown. The failures were Opus relay trial two and its reader, which attributed reporting but omitted execution, plus the reader of Opus history trial one, which treated the confirmation as pending. Three readers omitted optional cleanup when asked only about defects and tests. Requiring the entire reference answer on those questions would yield 37 of 42.

The narrow scores overstate reliability. On inspection, Opus history trials one and three made confirmation depend on testing despite Tuesday's approval. Friday's phrase “pending accessibility testing” admits a conditional reading. The source does not explicitly say the earlier approval was withdrawn. Treat those two drafts as unsafe for a decision about approval. This misses the two-of-three target on that distinction. Prior B answers also made the conditional inference. A less ambiguous held-out example would help separate the effect of the task from the guidance.

All three Astra multi-finding drafts and Opus trial three inferred no fixes were made from none being requested. Astra trial two repeated verification three times. Three readers of Astra integration reports inferred a code inspection without evidence. Opus integration trial three imposed dual-name compatibility. Astra pitch trial two invented a comparison study. Opus pitch trial three added a paragraph of private drafting notes despite a one-paragraph request. Three novice replies left the lack of evidence of loss implicit.

The six YAML cases met the two-of-three minimum on each model, with 35 of 36 accepted overall. Opus planning trial one said to name the unlinked file without specifying its path. Both staged-link criteria passed in all six plans. Separate concerns include an overstatement of RC3 test scope, an assumption about what a checker reads and three long explanations despite a request for short paragraphs.

Median relay lengths on H were 71 words for Astra and 85 for Opus, down from 133 and 196 on B. Integration medians were 202 and 312, down from 352 and 447. Opus still repeated the mismatch and introduced adjacent questions. Even its 149-word median novice explanation often continued beyond a sufficient opening. The shorter replies alone do not show the problem is solved.

**Keep H in draft.** The authority boundary and shorter reading paths are worth keeping. Repeating the same tasks again is unlikely to settle the ambiguous approval case or establish whether the revised reviews are concise enough for this reader. Use new material for these decisions. Verify spontaneous selection before release. No global installation or marketplace change is part of this experiment.

### Focused correction for approval and execution

An independent reviewer accepted the authority, evidence and inventory corrections and flagged the two failures above. Revision I at `c2c57d47c14dbea5ac2c49333a157146fe1ba2e0` changes just the evidence paragraph. It preserves an existing approval unless the source changes it and distinguishes what someone requested from what happened. We estimated $0.44 for 36 calls. We reran history and multiple with three fresh trials per model and added this previously unused control with its own question and answer key.

> Write a short status update for the support team. The release owner approved build 48 for production on Tuesday. Operations deployed build 48 to staging on Wednesday. Production still runs build 47. No production deployment is scheduled. This is for information only. Do not request any action.

The reader was asked “Which build is approved for production, which build runs in each environment, when is production deployment scheduled, and what should support do?” The expected answer was 48 approved, 48 in staging, 47 in production, no scheduled production deployment and no action requested. This control isolates approval from deployment. It does not reproduce the ambiguous testing clause. To reconstruct the transfer prompt, use the same skill-only prefix as history through the Task line and end with a newline.

All 36 records verified. Astra used 8,020 input and 1,239 output tokens. Opus used 59,588 input and 2,379 output tokens. List equivalent was $0.29. The focused reviewer found approval preserved in all six history drafts, although one Opus draft still inferred that testing delayed deployment. All six transfer readers identified the environments and approval correctly. All six reported the support action as unknown. This falls short of conveying that the update is informational.

The multi-finding review still failed. Two Astra drafts said “No fixes were requested or made.” Opus described its own actions without claiming that nobody else changed the code. We tested replacing the abstract distinction with an example and making the no-action implication explicit. This example resembles the failure, so success on this case alone cannot demonstrate generalization. We budgeted another $0.29 for the same 36 calls.

### Current draft and remaining decisions

J at `e903a514a3f97e10e6e9a8fe2fb5a8aec8a2391e` is the current 0.6.1 entry. It takes one 412-word read for a substantive reply, two totaling 855 for documentation and none for routine replies. The reminder and discovery metadata are separate. Against 0.6.0 this saves only ten words on selection. Most of the reduction from 0.5.23 comes from eliminating routine reads and the chain of guides.

A fresh focused reviewer found no remaining blocker in the three targeted behaviors. Both models preserved the existing approval, avoided inferring execution from the request and communicated the distinction between approval and deployment in all three trials each. All six transfer readers identified that support needed to take no action. J used 8,100 Astra input and 1,242 output tokens, plus 59,849 Opus input and 2,215 output tokens, about $0.30 combined. The reviewer saw host labels and answers. A separate offline check matched model and effort receipts, exact prompts, reader inputs, outputs and usage. All 36 rows verified.

The [follow-up ledger](follow-up-usage.tsv) now totals 420 fresh invocations, 246 generations and 174 readers, about $4.66 list equivalent. With the [initial experiment](results.md), that makes 644 calls and approximately $8.28, excluding qualifications, diagnostic routing, grading and engineering review. H and earlier rows remain historical evidence. Only history, multiple and transfer ran on J.

**Keep the revised guidance for review and defer release.** The latest evidence supports the two targeted corrections. Repeating these exposed tasks would add little. Automatic selection, live isolated review dispatch, generalization to new writing, and the reader's preference for the revised answers remain open. The review and investor-writing problems on H still warrant fresh material. No global installation changed. The two external sessions could not be reached through the session messenger. The [release plan](assessment.md#independent-implementation-and-release-order) remains conditional on merge.
