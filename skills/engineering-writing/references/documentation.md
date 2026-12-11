# Documentation and technical explanations

Use [Reader context](../WRITING.md#reader-context) for explanations and terms. Apply the sections below for document structure, interface contracts and processes.

## Technical documentation
These rules apply to any document with sections a reader can stop at early. Examples include READMEs and runbooks, design and architecture documents, and guides for skills or agents. They also apply to reference guides.

- **Orient the reader in the opening.** Give the reader the purpose and starting conditions as you begin the explanation. Follow the order in [Reader context](../WRITING.md#reader-context).
- **Keep the main explanation easy to follow.** Apply [Voice and wording](../WRITING.md#voice-and-wording) and the example guidance in [Reader context](../WRITING.md#reader-context). Keep prerequisites, requirements and exceptions beside the claims they affect.
- **Order sections by how often a reader needs them.** Common path first; edge cases, advanced configuration, and rare failure modes later or in a linked reference.
- **Put optional detail where readers can look it up.** Use subsections, appendices or reference files for full option lists, implementation internals and exhaustive edge cases when the main explanation stands on its own.
- **Don't require later sections to understand earlier ones.** A reader should be able to stop after any section and have a correct, if incomplete, understanding.
- **Maintain design documentation with the design.** When code introduces or changes a design, update the affected documentation. Revise existing sections in place and add a section only for a concept they do not already cover.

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
