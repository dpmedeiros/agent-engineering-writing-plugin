# Documentation and technical explanations

Use [Reader context](../WRITING.md#reader-context) for explanations and terms. Apply the sections below for document structure, interface contracts and processes.

## Technical documentation
These rules apply to any document with sections a reader can stop at early. Examples include READMEs and runbooks, design and architecture documents, and guides for skills or agents. They also apply to reference guides.

- **Orient the reader in the opening.** Give the reader the purpose and starting conditions as you begin the explanation. For a tool or workflow, cover the problem it solves, when to use it and how to get started. Follow [Reader context](../WRITING.md#reader-context).
- **Keep the main explanation easy to follow.** Apply [Voice and wording](../WRITING.md#voice-and-wording) and the example guidance in [Reader context](../WRITING.md#reader-context). Keep prerequisites, requirements and exceptions beside the claims they affect.
- **Give parallel items their own lines.** Use bullets for practices or choices the reader needs to scan.
- **Make prompts easy to spot and copy.** For each task a guide teaches, give a representative example when it helps the reader start. In Markdown, put each prompt the reader can send in its own block quote. A shared **Example prompts** heading can label a group when the purpose of each prompt is clear from the surrounding text. Give a prompt its own task label when readers need it to tell the examples apart.
- **Send readers to the promised section.** Honor the requested destination. In a getting-started guide, link to the relevant section of the user-facing documentation. Use its references for further detail.
- **Order sections by how often a reader needs them.** Common path first; edge cases, advanced configuration, and rare failure modes later or in a linked reference.
- **Put optional detail where readers can look it up.** Use subsections, appendices or reference files for full option lists, implementation internals and exhaustive edge cases when the main explanation stands on its own.
- **Don't require later sections to understand earlier ones.** A reader should be able to stop after any section and have a correct, if incomplete, understanding.
- **Maintain design documentation with the design.** When code introduces or changes a design, update the affected documentation. Revise existing sections in place and add a section only for a concept they do not already cover.

Before handing off, read the finished page from the intended reader’s starting point. Pick a question the page needs to answer and see whether the text lets the reader explain the concept, make the decision or take the action. Check the explanation against the governing source or observed behavior.

- **When introducing a concept**, use [Reader context](../WRITING.md#reader-context). Check whether the reader can explain why the concept matters and work through a representative example or distinguish it from a related idea when that distinction affects their interpretation.
- **When teaching a task**, walk through it with the information the reader starts with. Check its prerequisites and effects, including where it puts any output. Explain how the tool finds relevant settings and show when and how the reader must supply one.

Preview the rendered page when available. Check that readers can find the relevant example or prompt and follow links that support their next step.

For a Git handoff, check each version that has edits. When a file has both staged and working-tree edits, include both whitespace checks in the verification plan.

- Run `git diff --check` for working-tree edits.
- Run `git diff --cached --check` for staged edits.

Run the repository's configured documentation checks on the version you are handing off. If a link checker reads only working-tree files, report that scope. For a staged handoff, read the index version with `git show :path/to/file.md` and inspect the staged links directly while preserving both versions. Open the destination section and check that its contents fulfill the link's promise even when the target and anchor checks pass.

### API references

For each API reference, explain its purpose and bare contract in one or two short paragraphs stating what the operation does and who calls it. State **Input**, **Output** and **Side effects** explicitly, including "none" when applicable. These details may be comments beside a language-neutral interface definition or source comments beside the interface or trait.

Keep one interface definition instead of repeating it in a table or another rendering. Include ownership/lifetime, completion and failure rules when they affect use, and link shared types to their owning definitions. Distinguish computed or staged results from committed results, and state who may read, publish or persist them.

## Workflows and diagrams

Applies when explaining a process, design or behavior.

- **Describe each operation in order.** State the goal and prerequisites. Then explain who performs each operation, what it reads or writes and what it produces. Use [Reader context](../WRITING.md#reader-context) to show how each result leads to the next operation.
- **Name the kind of commit.** When discussing both databases and version control, distinguish database transaction commits from Git commits.
- **Use diagrams freely when they clarify the subject.** A diagram can show a workflow, clarify ownership or trace dependencies. Use one for state changes or comparisons when a picture makes the relationship easier to follow. Define terms before the diagram and explain its relevant result or example afterward. Match the detail to the audience: technical diagrams can show concrete objects and which changes commit together; investor diagrams should show simple user journeys and benefits.

For procedures, describe each check precisely enough that the reader can recognize success before continuing.

## Humanizing pass

Run the [editorial compression](../WRITING.md#editorial-compression) pass first. Humanizing makes the remaining prose sound natural; it does not replace decisions about what belongs in the document.

If a skill for making prose sound more natural is available, use it on the passage that needs editorial revision. When it isn't installed, apply the style rules in [WRITING.md](../WRITING.md) directly. When revising tone and phrasing in an agent or skill definition, preserve its exact trigger conditions, parameter names and specified behavior.

## Illustrative explanation

> A worker holds a **lease**, a stored claim on a job that expires at a recorded time. If the worker stops renewing it, the recovery scanner clears the expired claim. The job then becomes available for another worker to claim; the actual start time depends on when a worker next polls.
