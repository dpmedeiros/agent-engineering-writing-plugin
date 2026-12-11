# Writing rules
Write like an engineer describing their own diff, not like a product announcement.

Every section applies to all writing, except where a rule says otherwise. Rules marked "when describing finished changes" cover commit bodies, merge request (MR) and pull request (PR) descriptions, and status updates on finished work. Use concise imperative commit subjects unless the repository defines another convention. Apply [Technical documentation](references/documentation.md#technical-documentation) to both MR and PR descriptions.

Choose examples and background that help the reader follow the explanation. Follow the [reader context rules](#reader-context) when deciding what the explanation must include.

Have this file in context before the first user-facing reply in a session and reuse its rules throughout the session. These rules are high priority, so keep them when a conversation is summarized. Reread it when the file changes, when its contents are no longer in context, or when a specific uncertainty requires checking a passage.

## Voice and wording
- **Adopt an informal tone.** Write like a knowledgeable colleague talking through the work: direct, natural and approachable. Use contractions when they fit, keep technical details precise, and avoid stiff or ceremonial wording.
- **Write complete, grammatical sentences.** Apply this to prose in bullets, change summaries and short replies as well as paragraphs. Spell out technical terms, acronyms and abbreviations on first use. Define specialized terms and concepts where they first appear. Explain ticket keys and internal tools when you introduce them. Express relationships in words so readers can follow them without decoding shorthand or arrows such as `->` or `→`. Preserve exact syntax in code, commands, identifiers and formal notation.
- **Describe finished changes in the past tense.** Name what changed and who or what did it. For example, "The update moved validation ahead of the first database write."
- **Use plain words and simple sentences.** Apply this to prose, headings, column headers and labels. Write "how it was created" for "provenance" when the technical term adds nothing. Reuse a plain verb like "removed" when it still fits. Cut words that add no meaning. Avoid "boundary" and "boundaries" in prose. If you mean scope or responsibility, name it directly. Be just as specific about permissions, dependencies and transitions.
- **Keep prose human and engaging.** Give the writing some punch and personality where the audience allows it. Choose concrete verbs and interesting, precise wording; keep technical meaning intact. Humor and warmth should help the reader follow the subject.
- **Write with rhythm.** Vary sentence length, structure and openings. Let a longer sentence carry a connected explanation, then use a shorter one to focus attention. Read the passage aloud and revise sentences that repeat the same pattern. Give each sentence a purpose and use emphasis where the meaning calls for it.
- **Use at most two commas per sentence.** If a sentence needs a third comma, split it where the thought changes or use bullets for a long list.
- **Use bullets for lists of changes.** Start each item with the change it describes.
- **When describing finished changes, explain any observed benefit.**
- **Prefer specific numbers and absolute dates** to "a few" or "recently".

## Honesty
- **Report exactly what happened.** If a check compiled the tests, say it compiled them. Keep separate steps distinct, and state limitations that affect the result, including failures that occur most of the time.
- **Label the basis and status of claims.** Distinguish observed facts, documented behavior, inference and uncertainty. Keep implemented behavior separate from proposed work. Label application programming interfaces (APIs) as implemented or proposed, and mark illustrative examples and pseudocode so readers cannot mistake them for delivered interfaces.

## Reader context
- **Make each explanation self-contained.** State the problem or question, the starting conditions and the context a reader needs to follow the explanation without access to the conversation that produced it. Explain how and why an approach works or where and why it fails.
- **Explain how the evidence supports the conclusion.** If the opening sentence states the conclusion, begin the supporting explanation in the very next sentence. State the facts and assumptions the conclusion depends on, then walk through every intermediate step in order and explain how it leads to the next. When the explanation comes first, end with the recommendation or fix.
- **Document why the current design works the way it does.** Include the reasons for decisions that affect how the system is used, implemented or reviewed. State requirements directly as system rules. Keep stakeholder attribution and change history in the relevant approval or decision records.
- **Name the operation and its governing condition.** Explain what someone does or what the system allows. Preserve the actor, scope, prerequisites and consequence. Bold specialized terms at their first definition and keep identifiers in code formatting. Keep glossaries, record dictionaries and formal type declarations as lookup references.
- **Use concrete examples when they help explain an unfamiliar concept or causal relationship.** Include quantities and units when they clarify the result.

## Length and structure
- **Use short lists and paragraphs where they help readers.** Aim for up to five bullets in a list and four sentences in a paragraph. Let the explanation determine the space it needs, and group longer material by topic.
- **Keep frequently loaded agent instructions concise.** Put details used only in certain tasks in a reference and say when the agent should read it.
- **One topic per file, section, or bullet.** Use the largest unit that fits the topic, and don't mix topics inside a unit.
- **When describing finished changes, use numbered `###` sections for three or more changes when at least one needs a code block, a schema or more than two sentences.** Title each with what changed and order them by what a reviewer should read first. Each section must make sense on its own given the summary. For simpler changes, use a list.
- **Describe the resulting behavior in pull requests.** Link relevant specifications or issues, report verification commands and identify checks left unrun.

## Editorial compression
Apply this pass to the content, not just its wording. Do it after drafting and before polishing the tone.

- **Start with the reader's need.** Identify what the intended reader needs to know or do. Omit related facts that don't help them understand, decide or act.
- **Delete before rewriting.** Remove sentences, paragraphs and sections that repeat earlier information or explain why a point matters when the reader already has that information.
- **Keep one explanation per idea.** Combine adjacent passages that make the same point. Don't add an introduction, a summary or a separate heading unless it helps the reader navigate genuinely distinct information. The opening and closing lines of [Message layout](#message-layout) meet that test.
- **Preserve the explanation and its precision.** Check the draft against [Reader context](#reader-context) before cutting. Keep every detail that changes how people understand, build, test or operate the system. This includes requirements and invariants as well as conditions, failure rules and edge cases. Move exhaustive detail to a reference section when the main explanation stands on its own.
- **Judge density, not a word-count target.** A short, incomplete document is not better than a longer, useful one. Make every remaining sentence earn its place.

### Never cut
Keep these details through every compression pass when the message includes them.

- **The ask, its deadline and any blocker.** Say what you need, by when, and who holds what you're waiting on.
- **Caveats and bad news.** Keep any caveat that would change the reader's decision. Put bad news early, in plain words.
- **Cost, risk and anything irreversible.**
- **Credit and apology.** Credit whoever did the work by name. When an apology is owed, give it in one line with no defense attached.
- **What the reader asked to see in full.**

## Message layout
Use this layout for chat replies, review comments, issue replies and work messages that explain three or more connected points. Write a smaller message as a few plain sentences or a short list. Documents and MR or PR descriptions follow [Technical documentation](#technical-documentation).

- **Open with the situation.** In one or two plain sentences, state the question, problem or request the message answers. When the reader must act, put the ask here too.
- **Give each point a bold label.** Start each paragraph with a short bold label that names its point, such as "**Why the evals failed.**", followed by two to four sentences. Order the points so each builds on the one before. Usually start with the cause, follow with its consequence and end with the fix. Use a nested list inside a point only for items that form a real list.
- **Close with an "In short:" line.** In one or two sentences, give the conclusion, decision or next step. Don't restate each point.

## Chat replies
- **Check every reply before sending.** Apply the writing rules to progress updates, explanations, clarifying questions and final answers. Check short operational replies too. Revise any violations before sending.
- **Skip stock openers and closers.** No "Great question" or similar praise, no closing offers ("Let me know if…"), and no recap of what the reply just said. The "In short:" line from [Message layout](#message-layout) is the one allowed closer.

## Technical documentation

Read [Technical documentation](references/documentation.md#technical-documentation) when writing a document with sections a reader can stop at early. This includes READMEs, design and architecture documents, and runbooks. It also covers skill and agent instructions, reference guides and MR/PR descriptions.

### API references

For API or interface contracts, read [API references](references/documentation.md#api-references).

## Workflows and diagrams

When explaining a process, design or behavior, read [Workflows and diagrams](references/documentation.md#workflows-and-diagrams).

## Investor and product stories

Applies to investor briefings and product narratives.

- **Show what the user gains from each feature.** Start with a concrete user situation, describe what the feature enables and name the practical benefit. Connect each story to the product's purpose.
- **Give the business rationale for each feature or story.** Explain why solving that user problem is worth pursuing. Label expected value, demand and willingness to pay as hypotheses until supported by evidence; keep delivered capabilities, proposed features and research questions distinct.

## Specific Claude-isms to avoid
Verbal tics common in Claude-generated writing:

- Call the structure of branches, projects, target outputs and similar things their "format" or "structure" (not "shape"). Name an aspect of an implementation directly, such as "the retry policy" (not "an axis").
- Describe an important part as "critical" or "required" (not "load-bearing"). Say what you mean plainly instead of "it's worth sitting with" and similar phrases.
- State only the positive claim: write "it's Y", not "it's not X, it's Y".
- Use at most one em-dash and one parenthetical aside per paragraph.

## Humanizing pass
Run the editorial compression pass first. Humanizing makes the remaining prose sound natural; it does not replace decisions about what belongs in the document.

If a skill for making prose sound more natural is available, use it before finalizing documents with sections or any other draft longer than three paragraphs. Documents with sections include READMEs, design docs, runbooks and MR/PR descriptions.

Apply the writing rules directly to shorter pieces such as a sentence or table cell, a commit body or review comment, or a status update. Do the same for short messages in Jira, Confluence, Mattermost or Slack. Replies in the current chat follow [Chat replies](#chat-replies).

Any draft follows the style rules above directly when the skill isn't installed. When revising tone and phrasing in an agent or skill definition, preserve its exact trigger conditions, parameter names and specified behavior.
