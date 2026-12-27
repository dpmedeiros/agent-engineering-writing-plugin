# What should the writing plugin decide?

See the [blind comparisons and revised 0.6.1 candidate](blind-comparison.md) for the follow-up to this 0.6.0 assessment.

Keep the reader’s task, the reason for a conclusion and the limits of the evidence visible. Remove the compulsory report layout. At [0.5.23](https://github.com/dpmedeiros/agent-engineering-writing-plugin/tree/81768d4d6d4b28a5fc2cff74ce035d1c937e45d3), even a relay of someone else's review could trigger a new severity judgment. The recipient needs to know whose judgment it was and what blocks release. A style guide cannot supply a new verdict.

## What the history supports

| Evidence | What it establishes |
| --- | --- |
| [Rollback #14](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/14) and [reintroduction #15](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/15) | The owner wanted an opportunity to review. Restoring the previous tree tells us nothing about relative writing quality. Retain the reader's first action, copyable examples and destination checks. |
| [Registration #16](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/16) and [later installation check](https://github.com/dpmedeiros/llm-harness-md-files/blob/65aa8e008b2a8d5dfb9d889444b73526a96d958e/codex-hook-plugin-plan.md#published-package-verification) | Codex needed the portable declaration. A later local endpoint saw the reminder at startup and after compaction. Neither test measured prose. |
| [Reader checks #17](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/17) | Both concept probes passed. Planning and grouping samples show feasibility. Keep the reader test because a valid link or a plausible prompt alone cannot establish that a new user can complete the task. |
| [Handoffs #18](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/18) and [reply structure #19](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/19) | Existing guidance passed six of six Sol low trials. The later selected replays passed 14 of 15 with one timing answer delayed. Preserve the distinction between candidates, checks and reported evidence. These runs do not isolate the value of a particular opening. |
| [Staged checks #20](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/20) | Three earlier plans missed the working tree check. Three revised plans included both checks and the promised procedure. Preserve both commands and inspect the staged content. These were plans, not six executions. |
| [Sentences #22](https://github.com/dpmedeiros/agent-engineering-writing-plugin/pull/22) | Counting commas displaced judgment. No original sample or behavioral comparison was available. Keep related facts connected and drop the proxy. |

The owner explicitly asked for self-contained explanations, complete sentences and immediate support when leading with a conclusion. The [earlier change](https://github.com/dpmedeiros/agent-engineering-writing-plugin/commit/47a3d7b82aa884316bb7373b599b274dd0229391) records that direction. A request to explain a choice does not authorize changing it. The host also supplies style and independent-judgment defaults in some sessions. A standalone install cannot rely on that context. No measured evidence here supports treating every old prescription as a personal preference.

## Decisions by reading path

| Previously | Decision and reason |
| --- | --- |
| Universal skill, routing table and WRITING.md referring back to the skill | One entry for substantive writing. A casual answer needs no file read. A standalone guide would leave two sources for the same rules. A discovery-only package is the delivery control. Removing all automatic guidance also removes the common reminder from sessions that never select a skill. |
| Tone, rhythm, word substitutions, banned vocabulary, punctuation and paragraph limits | Keep natural, direct prose, meaningful technical terms and the owner's stylistic defaults. Drop quotas for sentences, asides, dashes, lists and paragraphs, mechanical synonym substitution, mandatory warmth and reading aloud. No general active-voice requirement or mandatory contraction is needed. Technical negatives can express real constraints. |
| Reader context, honesty, editorial compression and closing summaries | Preserve assumptions, necessary causal steps, uncertainty, dates, costs, risk, attribution and any actual decision. Let a direct answer stand. Cut repeated summaries, prescribed bold introductions and the pass over every draft. Keep exact examples and quotations intact when editing. |
| Clarification guide and synchronization workflow | Answer the question, assess the evidence and correct demonstrated errors. An exploratory question grants no approval. Document timing, approval records and scope changes belong to the governing project. |
| Work messages and change summaries | Preserve recipient, ask, timing, observable behavior, sources, remaining checks, imperative commit convention and requested templates. Retire the numbered section threshold, obligatory past tense across contexts, scenario line, function limit, four-sentence cap, separate fix bullets, automatic verdict opening and compulsory ending. Report a real blocker wherever clear. |
| Product stories | Fold the distinction between prototype, expected benefit and evidence of adoption into the common guidance. No investor template or engineering recap for customers. |
| Documentation | Keep the conditional contract and reader checks. Choose an example to show a consequential distinction, a table for comparison and a diagram for relationships only when useful. Avoid a second rendering of an interface by default. |
| Model-specific proofreading and optional humanizing | No comparative evidence for exempting whole model families. The inspected optional [Humanizer](https://github.com/blader/humanizer) package identifies blader as author and targets AI-sounding prose. Availability is host-specific. Its absence requires no fallback call. Reserve an edit for a concrete need and compare facts after changes. |

**Illustrative edit.** “The worker restarted. The queue still had jobs. Recovery took longer.” leaves the operator guessing which event ended the incident. “The worker restarted at 08:40, but customers had to wait until 08:55 for the first completed export.” keeps the relationship in one sentence. This invented example illustrates the cost of splitting too early. It supplies no evidence about model performance.

## External evidence and limits

The [Astra retrospective](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) and [6.3 migration advice](https://developers.openai.com/api/docs/guides/latest-model/gpt-6.3-astra) motivate measuring repeated reads and removing broad formatting demands individually. [Codex skills](https://developers.openai.com/codex/skills/), [Claude Code](https://code.claude.com/docs/en/best-practices) and [Anthropic's authoring guidance](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices) support selective loading. [Opus 5.6](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6) has model-specific caveats around exact length and terse calculations. [Anthropic's prompting advice](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) favors showing desired output and relevant examples. None establishes that an example always beats a rule or that prohibitions always backfire.

[Prompt formatting research](https://arxiv.org/abs/2310.11324) concerns sensitivity to input presentation. It cannot tell us which output template this reader prefers. [Self-Refine](https://arxiv.org/abs/2303.17651) found gains with structured feedback on earlier models. That differs from appending a proofreading instruction. [MT-Bench](https://arxiv.org/abs/2306.05685), [format bias](https://arxiv.org/abs/2409.11704) and [preference miscalibration](https://arxiv.org/abs/2506.05339) motivate hiding authorship, varying order and keeping style separate from evidence. A polished answer can win a preference comparison while omitting a release condition.

[Human reading experiments](https://eric.ed.gov/?id=EJ520492) found that prior knowledge and the kind of question matter for coherence. Their subjects and tasks differ from these engineering readers. A readability formula estimates surface difficulty. Clarity concerns whether the reader can trace a relationship. Correctness requires checking the source. Usefulness depends on whether the reader can decide or act. We test those separately.

## Installed paths and comparison inputs

The baseline tracked 25 files. It had one skill, a shared guide, five references, six YAML cases, one command hook, two manifests and no separate executable tests, participant loader or fingerprinting grader. The OpenAI agent YAML supplies interface metadata and a default prompt. It defines no reviewer. The portable manifest also carries three sample review prompts. A normal session does not need to read installation instructions, those sample prompts, license, terms, privacy policy, artwork or development instructions. A checkout used as a Claude project can add CLAUDE.md independently.

The table counts whole-file reads in words, including front matter, links and headings. It models one read of each applicable file. The old skill allowed relevant sections, so these are reproducible paths, not minimum token costs. A repeated read costs the file size again. A fresh worker needs its own context. Nobody should infer inheritance from a parent having read the guide.

| Task | 0.5.23 files and words | 0.6.0 files and words |
| --- | ---: | ---: |
| Simple answer or progress | 1 / 256 | 0 / 0 |
| Substantive clarification | 3 / 1,952 | 1 / 422 |
| Technical explanation in chat | 3 / 2,805 | 1 / 422 |
| API guide or runbook | 3 / 2,805 | 2 / 865 |
| Commit body | 3 / 2,000 | 1 / 422 |
| PR with documentation guidance | 4 / 3,043 | 1 / 422 |
| Standalone review relay | 3 / 2,450 | 1 / 422 |
| Investor paragraph | 3 / 1,856 | 1 / 422 |

Discovery metadata and startup messages are additional. The old command printed a path and asked for a read unless already present. The candidate prints six words with no path. Its entry alone grew by 166 words. A simple reply that needlessly selects B therefore costs more than A. A large document no longer triggers the 1,506-word shared guide, a second compression procedure or a search for a humanizing skill. Native context can persist across turns until compaction. A new startup reminder cannot guarantee which earlier material survives. The [measurements](results.md) separate actual input from this reading model.

## Independent Implementation and release order

[PR #92](https://github.com/dpmedeiros/agent-independent-implementation-plugin/pull/92) at `1fa5ad8beaa2e0e7d15098acc69ea779c7827f1f` is an ancestor of [PR #93](https://github.com/dpmedeiros/agent-independent-implementation-plugin/pull/93) at `fe07c8788fedb5ce3fec9a767cedbb1a92795700`. The latter replaces read-path and shell gates with reminders. Neither a read nor a reminder proves independent work. Its [review skill](https://github.com/dpmedeiros/agent-independent-implementation-plugin/blob/fe07c8788fedb5ce3fec9a767cedbb1a92795700/skills/code-review/SKILL.md) mentions an Engineering Writing layout **when available**. The new entry offers report content with no fixed layout. No hard dependency or change to that repository is required. Its maintainers could say “presentation guidance” at their next revision.

Direct reviews and reviews through another skill still require the same independent dispatch under #92. Assigned reviewers return their own assessment. Writing can relay an incomplete verdict and cannot clear it. Design, implementation and integration criteria, approvals, test ownership, author handoffs, post-mortems and skill authoring stay with the workflow. Isolated reviewers need the trusted standards supplied separately. The comparison gives a writing participant the selected role text, not an actual agent assignment. A tool-free relay cannot establish that a fresh reviewer ran. Ordinary writing gets no engineering role. Some workflow instructions overlap on evidence and handoff status. They remain necessary for workflows without this plugin.

1. Keep both campaign environments frozen. If #93 changes, compare its actual diff to the frozen commit and retest affected role prompts, routing and combined discovery separately. Keep the original results. #92 precedes #93 in that stack. Engineering Writing can be reviewed independently.
2. Resolve open verification and reader feedback before authorizing merge. After merge, verify both manifests on the exact published commit. Update the shared marketplace's Engineering Writing pin to that SHA on its verified default branch and read back the catalog. Keep global installs unchanged until the campaign ends.
3. Open a linked Skein companion PR against its verified base. Align `tools/qa/toolchain.json`, the `vendor/plugins/engineering-writing` Git link and the pinned URLs in `AGENTS.md`, `CONTRIBUTING.md` and `docs/README.md`. Replace the retired WRITING.md destination with SKILL.md. Check the live tree for additional consumers, test both clients in fresh profiles and verify the published revision. The existing commit-pinned links still resolve on their original revision.
