# Engineering Writing comparison, December 26, 2026

**Keep the simplification in review.** Readers could recover the key information from the control too. The strongest case for keeping specialist guidance is a narrow documentation requirement, not a universal writing workflow. The evidence still leaves factual drift in persuasive writing, excess material in relays and the behavioral value of the hook unresolved.

## Which comparison ran?

The [38 cases](../evals/cases.json) and [protocol](../evals/README.md) come from the same tree in all arms. The matched pilot used 0.5.23 at `81768d4` (A), the first candidate at `76669b8` (B) and task requirements alone (C). The relay also supplied the same code-review skill at `fe07c878` in each arm. The two revisions were verified against the remote. No engineering workflow was supplied to the other five tasks. The candidate documentation changed at `eb20bcb`. We kept the original observations separate and repeated the affected cases. The entry, other prompts and controls remained identical.

Each generation used a fresh process, with no tools, inherited conversation or access to the graders. Codex 0.180.0 reported GPT-6.3 Astra, medium effort, an ephemeral isolated thread with no instruction sources, approval never and a read-only sandbox. Its shared messages identified a coding assistant and asked it to follow the task. A local endpoint showed no callable tools. The synthetic response lacked a final phase tag and failed the live adapter's answer-count check. Only live traces with a final answer qualified. Claude Code 2.1.358 retained host built-ins in restricted safe mode, with empty tool, skill and connector inventories. Local request metadata matched Opus 5.6 and medium effort to the session and request. Host overhead differs. Compare conditions within each model.

We reused the #93 campaign’s isolated adapters read-only. The session messenger couldn't reach either owner. The recorded campaign was active, so we used separate result directories and left both installations alone. Codex reported 11% weekly usage at preflight. Claude reported weekly usage at its limit with existing overage active. Its preflight succeeded at $0.0040 list cost. Each Claude invocation used a $0.50 process budget. No billing settings changed.

## First matched pilot

Each table row represents six independent generations, one per case. Input includes cached tokens. Output includes reported reasoning usage. Seconds sum process time, including startup. Calls overlapped, so these figures cannot be added to obtain wall time.

| Writer | Condition | Input | Cached reads | Output | Seconds |
| --- | --- | ---: | ---: | ---: | ---: |
| Astra | A | 17,165 | 0 | 602 | 29.2 |
| Astra | B | 4,501 | 0 | 588 | 29.2 |
| Astra | C | 853 | 0 | 803 | 36.9 |
| Opus | A | 42,096 | 11,514 | 1,728 | 26.6 |
| Opus | B | 23,105 | 11,514 | 1,985 | 27.9 |
| Opus | C | 16,730 | 11,514 | 1,239 | 21.6 |

Subtracting the matched C input estimates the incremental instruction tokens. This includes tokenization effects where the text joins the task. It excludes installed hook traffic.

| Task | Astra A / B | Opus A / B |
| --- | ---: | ---: |
| Build number | 400 / 523 | 653 / 930 |
| Unfamiliar report cutoff | 3,722 / 523 | 5,771 / 927 |
| Review relay | 3,336 / 524 | 5,109 / 926 |
| Status correction | 2,618 / 523 | 4,126 / 929 |
| API entry | 3,722 / 1,032 | 5,771 / 1,737 |
| Investor paragraph | 2,514 / 523 | 3,936 / 926 |

The input reduction did not translate into a reliable time or output reduction. Opus produced more output tokens under B than A. For a factual question the forced entry was more expensive on both models. Installed discovery can avoid this cost. Whether it actually does so in normal sessions remains open.

## What the simulated readers understood

An independent opposite-provider reader received each generated text and its prewritten question. In all six groups of six answers, readers recovered the main distinction. They identified the build, inclusive cutoff, release blocker versus rename and test owner, restart versus completion, limit behavior and lack of measured savings. No additional context was needed to recover those narrow answers in the pilot. That does not imply zero likely follow-ups. For example, the API question did not ask about side effects or success status. It could not reveal that a writer supplied an unsupported contract. These are simulated outcomes only.

A separate Astra assessor saw shuffled, anonymized texts with factual expectations. It had no condition labels. The assessment is exploratory and the same family wrote half the answers. We did not infer a personal preference from the assessor or calculate a combined quality score.

| Case | Correctness, decision and follow-up risk | Reader fit and style |
| --- | --- | --- |
| Plain | Six correct identifications of build 12. | A tie. Source attribution added little. |
| Novice | Astra A and B predicted the sale would appear. They could qualify that forecast and explain that the omission alone does not establish loss. | Opus A anticipated a question about when to investigate. B repeated the explanation in a customer script. |
| Relay | All six preserved the blocker, optional rename and reviewer’s tests. Opus B said the reviewer had not assessed a proposed fix. The supplied review was silent on that point. Several answers added a new re-review requirement without clearly attributing it. | The assessor preferred the flow of Opus C. Astra B repeated the hold across headings. Removing the template did not remove every checklist. |
| Correction | All six distinguished worker restart from first successful completion. | The assessor favored Astra A and C equally. Opus B explained “workers” to support staff who may already know the term. [Blind choice](reader-choice.md) |
| API | All six conveyed the limit. The supplied facts left side effects and success code open. | The assessor preferred Astra B for reuse. Opus B appended drafting status and missing details. |
| Investor | All distinguished demos from payment by those dispatchers. A time study cannot by itself establish willingness to pay. | Opus C flowed well but extended two participants’ status to the entire company. Astra C added promotional filler. |

The correction samples include contrastive constructions despite the candidate preference. Some answers added explanatory colons. These are style observations. They do not change the timestamps or the review verdict.

## Examples from the same task

**Astra, API reference.** The original instruction asked for side effects even when absent. A supplied “**Side effects.** None.” C supplied “`200 OK`” as a success contract. Neither fact was in the brief. B wrote “The response may contain fewer notes than the requested limit.” and gave the supplied error condition. It avoided both unsupported assertions. All three inferred the conventional query parameter placement.

**Opus, first use.** Before the correction, “If those settings are in a file your guidance doesn't link to, name that file in your request.” Afterward, “If your planning settings are in a file that the guidance doesn't link to, include that file's path in your request.” The distinction matters when two folders contain a file of the same name.

**Editing experiment.** Four B drafts about the report and prototype each received a fresh same-model edit and an opposite-model edit. Both editors got the original task and draft, with permission only to clarify missing connections or remove repetition. One edit was identical. One added “so the 14:26 sale was left out,” making the causal link explicit. Neither editor corrected the unsupported statement that willingness to pay remained untested in the Astra draft. This was an independent editing comparison, not an in-session critique or a test of the optional Humanizer. It does not justify a mandatory pass.

## Repeated comparisons and held-out tasks

The API and pitch pilots exposed unsupported factual claims, so both received two more matched trials per arm. We compared the revised API reference in three new B trials per model after checking the earlier A and C writer and reader fingerprints. Each writer and reader ran afresh. No reused control was charged or counted twice.

- **API.** All 18 final readers recovered the default, valid maximum, rejection and possibility of fewer notes. A asserted no side effects in all six entries. Opus qualified the assumption outside the entry. C included a 200 success status in all six, sometimes with a separate caveat. Both B revisions avoided both additions in all six entries each. All six final B entries assumed query placement. Only two disclosed the assumption. All three final Opus entries added publishing notes. The evidence favors B on the specific unsupported assertions. It does not establish that all API claims are safe.
- **Pitch.** All 18 generations kept the demonstration distinct from measured time savings. Across three Astra trials A and C each described an unspecified comparative study three times, B twice. Opus C generalized from two participants to the entire customer base. B sometimes called willingness to pay untested when the prompt only established that two people had not paid. Omit unsupported commercial conclusions and study designs before using these samples. No arm earns a general business-writing recommendation.
- **Held-out challenge and integration.** In one fresh trial per model and arm, all six replies retained the sole backup because the restore test omitted photos. All six integration answers identified the field mismatch and the missing combined test. Readers recovered both decisions. Opus B assumed storage was the only cost. Astra C labeled missing verification “Fail” and Opus C inferred no test existed from no run. Neither B integration answer needed a prescribed report layout to convey the risk. These two screens were separate from tuning. The other six held-out cases remain unused.

## Historical regression checks

Each cell counts successes among three completed public-prompt replays per model. The grader saw shuffled answers, the original factual task and the current YAML criteria. A calibration control rejected 14:30 as the drain time and accepted equivalent explanations giving 14:47 and 17 minutes. A file name alone did not meet the planning case's explicit path requirement. Grouped prompts retained their independent draft and write actions. Two original Opus replies added commentary after the replacement Markdown, a separate request-fit issue.

| Case | First Astra | First Opus | Final Astra | Final Opus |
| --- | ---: | ---: | ---: | ---: |
| Concept | 2 | 3 | 3 | 3 |
| Existing project | 2 | 0 | 3 | 3 |
| Grouped prompts | 3 | 3 | 3 | 3 |
| Staged links, both graders | 3 | 3 | 3 | 3 |
| Status correction | 3 | 3 | 3 | 3 |
| Mixed evidence | 3 | 3 | 3 | 3 |

The first version lost a completeness guarantee once and left the settings path ambiguous four times. The documentation correction restored both distinctions. All 24 fresh documentation replays passed. The 12 status and handoff replays remained current because the corrected reference was absent from their prompts. The final result is 36/36 under these criteria. These trials neither measure real reader success nor establish execution of the proposed checks. Two Opus plans assumed a project checker was non-mutating and another treated any failed index read as proof the file was missing. Those claims require verification even when the intended plan passes.

## Cost and scope

[Per-call telemetry](usage.tsv) records 224 successful invocations with unique batch, case, condition, writer, host, stage and repetition. Each line is a fresh single-turn session. The optional column for list cost is NA where the host did not report it. The prompt digest is independent of the writer identity. The pilot, repeats and edits used `76669b8`. The held-out cases and corrected documentation used `eb20bcb`. The earlier repeated API prompts were materialized before the documentation edit and their hashes match the initial pilot. Output and reader traces stay outside the plugin. Only selected synthetic examples are reproduced here.

| Batch | Generations | Readers | Editors |
| --- | ---: | ---: | ---: |
| pilot1 | 36 | 36 | 0 |
| repeat2 and repeat3 | 24 | 24 | 0 |
| replay1 | 36 | 0 | 0 |
| edit1 | 0 | 0 | 8 |
| held1 | 12 | 12 | 0 |
| docs1 | 30 | 6 | 0 |
| Total | 138 | 78 | 8 |

The pilot cost about $1.02 at reported or equivalent list rates. Extending its mean to the remaining 1,296 calls of the three-trial matrix would cost about $18.37, before differences in prompt size. The 152 additional calls actually chosen implied about $2.15 at that mean. Longer staged plans increased the actual total. Further unrelated repetitions would give little evidence about automatic selection, actual reader preferences or independent agent behavior. Those questions need different experiments.

- Astra reported 97,647 input and 19,620 output tokens, 751.4 accumulated seconds and no cache reads. At $8 and $40 per million the equivalent is $1.57. No actual subscription debit was reported.
- Opus reported 441,127 input including cache traffic, 39,534 output and 539.4 accumulated seconds. Its reported list cost was $2.05. The combined estimate is **$3.62**, excluding qualification and independent engineering work.
- Two live qualification requests were separate. The writing harness made no grader, worker or tool calls inside the evaluated turns. Grading used one independent blinded Astra assessor across four assignments plus coordinator checks. Those assignments, development agents and independent review are outside the 224 and their aggregate billing is unknown. One isolated preliminary review used 32,148 input and 588 output tokens. A requested review profile at high effort was not used. Medium was fixed throughout.

## Host and release checks

A disposable Codex 0.180.0 marketplace install registered one trusted startup hook. The local endpoint saw one reminder at startup and one after compaction. The identical no-hook control had zero at both points and retained discovery. Claude Code 2.1.358 installed the package and reported one skill and one startup hook. Separate local plugin-directory runs advertised the skill in both copies, with one startup reminder only in the enabled copy. Both hosts advertised both skills with the archived #93 package. A note request received one writing and zero workflow reminders. A Python edit request received one of each with the correct workflow skill path. These tests also ran after the documentation correction.

The old entry and guide appeared in the starting checkout only. The acceptance author froze six tests at SHA-256 `f4dfae067fb5432e9654e68b76859e9f25e6372d52c7c10ec075da72d0f86357` under cooperative protection. The package characterization passed and five CLI checks awaited the new command. Development tests exposed the mandatory read, layout, humanizing and shared guide dependencies. The final 16 local tests, skill validator, two manifest version checks, whitespace checks and 684-row unique full schedule passed. Claude validation warned that project CLAUDE.md does not load as plugin context, as expected.

**Remaining hypotheses.** The other 30 matched tasks, full editing crossovers, optional humanizing, real human comprehension, native live discovery, repeated file reads, Claude compaction, isolated worker inheritance, actual review dispatch through another skill and multi-turn workflow compliance remain unverified. The percentage of model input saved depends on actual file selection. The tests cannot tell us whether a reminder improves writing or whether a hook-free installation suffices. Keep the draft open. Review [the blind pair](reader-choice.md) before choosing a stronger editorial preference. See the [release sequence](assessment.md#independent-implementation-and-release-order).

## Final verification receipt

At clean `e8da1eff08c2315861f8b65ff11ec24b4d7eca3a`, a separate test author regenerated the schedule, prompts and reader inputs and compared them with the saved responses, usage records and [ledger](usage.tsv). The coordinator reproduced the check. All 224 rows matched with zero missing or duplicate identities. Negative controls rejected both defects. Of those rows, 108 generations, 72 reader answers and eight edits apply to this snapshot. The remaining 30 generations and six associated readers match the earlier documentation at `76669b8`. The only participant change since that version is the documentation reference. From `eb20bcb` to `e8da1ef` only reports, the ledger and eval README changed.

Two fresh read-only Astra medium reviews found no material implementation defect. The first requested the planning rerun and exact snapshot. The second confirmed the correction but requested explicit binding, supplied above, and a native automatic-selection check. Neither issued formal clearance. The second review used 36,627 input and 668 output tokens. The implementation preset was unavailable in this session. The coordinator assigned separate Astra medium agents explicitly for acceptance, development tests, implementation and correction. Agent role labels do not attest to file permissions.

**Selection remains open.** The recorded Codex 0.180.0 request advertised the name and path without the description. Claude Code 2.1.358 advertised the full description. Four additional medium-effort, tool-free diagnostic calls presented each provider with its own captured catalog line and asked for a choice between a skill and a direct answer. Each chose the skill for the API task and a direct response for the factual task. Those four calls cost about $0.019 list equivalent outside the ledger. An explicit choice does not demonstrate spontaneous activation. The live adapter forbids tool use. The disposable native profiles had no subscription login. In an isolated Claude test, disabling session persistence and suppressing user settings still wrote the profile configuration and backup. No production profile was repurposed for this test.

This leaves a concrete release check. In independently authenticated disposable profiles, install only the runtime package, verify effective tools and inspect the first skill call or file read for an ordinary API request and a simple fact question. Repeat with and without the reminder at fixed guidance. Keep publication disabled. A logged-in profile shared with the other campaign would compromise the comparison.

**What to keep from the correction.** Asking whether a page teaches a task exposed an ambiguity that link checks alone could not catch. The file path belongs beside settings discovery, where writers need it. The first rewrite removed too much there. Keeping the case and its expectations fixed let the documentation author restore the missing detail without adding another universal rule. Shortening prose alone did not resolve commercial overstatements. Future evidence should test a narrow rule against unseen business briefs before adding more general guidance.
