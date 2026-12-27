# What belongs in a pull request?

A one-line timeout fix produced a branch name, two commit IDs, review history and a test inventory. The same diff had a more important detail. An explicit null setting could now disable the timer. A maintainer needs to know that before accepting the change.

## Where the extra detail comes from

The clearest direct requirement is in [Engineering Writing 0.5.23](https://github.com/dpmedeiros/agent-engineering-writing-plugin/blob/81768d4/skills/engineering-writing/references/change-summaries.md). It calls for verification commands and skipped checks. Three changes can trigger numbered sections, and even simple changes get a list. It routes PRs through the technical documentation rules, including the staged documentation checks. Running those checks and printing them are separate decisions.

[PR #23](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/23) already removed the section rule, documentation detour and compulsory editing pass. Its [entry point](https://github.com/dpmedeiros/agent-engineering-writing-plugin/blob/d492c9b/skills/engineering-writing/SKILL.md) still asks for commands in PRs. It also asks writers to name each tester, preserve revisions and report earlier review dispositions without saying when those instructions apply. This revision scopes those details to status reports, handoffs and review relays. The PR rule keeps the consequences, evidence, gaps and useful links. It permits an exact identifier or command when the decision depends on it.

| Delivery point | Owner and purpose | Effect on the PR |
| --- | --- | --- |
| Session startup and selection | The released hook on both hosts asks writers to read the skill. The proposed hook in #23 distinguishes verified results from plans. The skill loads for substantive writing. | Neither hook prescribes sections. A writer who never selects the skill may miss the rule. |
| Request and repository discovery | The user sets the endpoint. A project can require a template, attribution, issue links, risk disclosures or an exact pin. | These requirements take priority. A past PR is an example unless the project adopts it. |
| Planning, assignment and integration | [Agile Workflow delivery](https://github.com/dpmedeiros/agent-agile-workflow-plugin/blob/1414154/skills/agile-workflow/references/delivery.md#resume-and-integrate) asks for checkout, revisions, changed files, checks, blockers and next action at handoff. The preceding assignment establishes where workers return results. | The recipient resumes or integrates work. The wording leaves room for confusion when one agent also publishes. It never requires copying the handoff into a PR. |
| Testing, implementation and independent review | [Independent Implementation #93](https://github.com/dpmedeiros/agent-independent-implementation-plugin/pull/93) inherits [#92](https://github.com/dpmedeiros/agent-independent-implementation-plugin/pull/92). Test authors own expectations. Coordinators verify the candidate, results and independent verdict. Reviewers report scope and findings. | Preserve the detailed evidence at its source. A material open finding, approval mismatch or untested recovery path affects acceptance. Session IDs and receipt digests rarely help evaluate it. |
| Closeout | Knowledge Handoff teaches the owner how the feature works. Work records track scope, approvals and acceptance. A post-mortem diagnoses failure. Chat reports delivery and outstanding decisions. | None is a PR template. A draft may still need to explain what blocks acceptance. |
| Commit and publication | A commit explains a coherent change in history. A commit helper can pass commits, checks and remaining work to a publisher. A publisher can infer its draft from history and policy. | An agent may copy examples or summarize everything it received. On update, check the current diff and retire obsolete rationale and superseded results. |
| Evaluation | The earlier small and large PR questions test documentation scope, migration order and verification. The manifest includes a specifically requested three-heading example. | Those cases do not require a default template. Neither short packet tests selection from lengthy receipts. |

Design Walkthrough governs design decisions. Harness Gate's review skill verifies the source and target under review. Neither supplied a general body format. No new artifact, writing agent, approval or change to those procedures is needed. Existing records, logs and the diff remain available. The [comparisons](pr-results.md) test the combined instructions and a targeted removal. They cannot identify the effect of every sentence.

## Examples from published descriptions

These are editorial readings of the linked bodies. They do not establish which prompt produced a given sentence. The alternatives below illustrate what to keep, including inconvenient evidence. They leave the original PRs untouched.

### [Engineering Writing #23](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/23)

The opening asks to retain draft status. Test campaign history, prices and receipt hashes precede or surround the effect on everyday writing. The evolution of the trials is useful in the [assessment](assessment.md) and [results](release-verification.md). A reviewer also needs the weak evidence for the reminder.

> **Let the reader's decision determine how much to write**
>
> Routine answers no longer require a skill lookup. A single guide replaces the report layouts and loads documentation checks when needed. The startup reminder still separates verified results from planned work.
>
> One reader preferred the revised guidance in seven of ten comparisons. Two tied. The reminder showed no clear discovery advantage. One Opus diagram still suggested retrying after the text said to stop. The final independent review found no blocker.

### [Independent Implementation #92](https://github.com/dpmedeiros/agent-independent-implementation-plugin/pull/92)

The review change is clear. The experiment schedule and invocation estimates obscure the reduction in reading and the two actual failures. The draft's verification state is a snapshot.

> **Start code reviews with an independent reviewer and consolidate engineering guidance**
>
> A fresh read-only reviewer now handles reviews by default. If independence is unavailable, the coordinator discloses it. Formal approval still requires verified evidence. One shared guide and conditional specialist guidance reduce ordinary review reading from 1,198 to 544 words. Independent test ownership remains in place.
>
> Two offline failures also occurred on the baseline. They concern default-branch detection and a repository lookup warning. The full run timed out and was reconciled across separate runs. The draft reports behavioral comparisons and formal approval outstanding.

### [Independent Implementation #93](https://github.com/dpmedeiros/agent-independent-implementation-plugin/pull/93)

The dependency, incorrect gate behavior and heuristic risk justify detail. The pilot schedule belongs in the linked plan.

> **Replace unreliable file-read checks with workflow reminders**
>
> This draft depends on #92. A partial read could satisfy the gate and mentioning a filename could count as script coverage. The new reminders route selected requests without granting permissions. They can miss indirect requests or fire unnecessarily. Independent test and review requirements still apply.
>
> The draft reports 121 focused checks passing. The full suite, native and behavioral comparisons and formal review remain open in that snapshot.

### Other useful contrasts

- [Writing #11](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/11) gives a short link change, destination and installation check. The benefit is implicit. [#19](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/19) explains consolidation, the retained blocker rule and missing Claude coverage in little space.
- [Agile #21](https://github.com/dpmedeiros/agent-agile-workflow-plugin/pull/21) explains how a working-tree repair can hide broken staged links. The regression cases support the solution and the stack link matters. The manifest numbers add little.
- [Agile #11](https://github.com/dpmedeiros/agent-agile-workflow-plugin/pull/11) earns more space for the privacy split and the difference between acceptance and learning. The individual reminder simulations duplicate linked tests. Keep the limits of the simulated environment.
- [Marketplace #42](https://github.com/dpmedeiros/agent-plugin-marketplace/pull/42) is appropriately short for a pin. [#43](https://github.com/dpmedeiros/agent-plugin-marketplace/pull/43) also changes setup advice. The upgrade evidence explains why users can skip setup. Link the detailed stale-role experiment instead of replaying it.

## Evidence behind the approach

[GitHub](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/getting-started/helping-others-review-your-changes) and [Google](https://google.github.io/eng-practices/review/developer/cl-descriptions.html) recommend explaining the problem and consequential decisions. That is practice guidance. [Bacchelli and Bird](https://www.microsoft.com/en-us/research/publication/expectations-outcomes-and-challenges-of-modern-code-review/) identified understanding as central to review through observations, interviews and surveys at Microsoft. Their study does not establish an ideal length.

[OpenAI](https://learn.chatgpt.com/docs/build-skills) and [Anthropic](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) describe selective loading. The [earlier assessment](assessment.md#external-evidence-and-limits) covers prompting, examples and grader bias. These sources motivated testing a small rule. They supply no local preference verdict.
