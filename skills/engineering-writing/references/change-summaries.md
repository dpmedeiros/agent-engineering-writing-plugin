# Change summaries

Use [Voice and wording](../WRITING.md#voice-and-wording) for finished changes, [Reader context](../WRITING.md#reader-context) for context and explanations, and [Honesty](../WRITING.md#honesty) for validation claims. For commit bodies and descriptions of pull requests and merge requests, follow [Length and structure](../WRITING.md#length-and-structure). Apply [Technical documentation](documentation.md#technical-documentation) to pull request and merge request descriptions.

## Match the destination

Focus release notes on behavior relevant to their users. In a progress update, say what is finished and what remains.

## Commits and pull requests

- **Use concise imperative commit subjects** unless the repository defines another convention.
- **Use numbered `###` sections for three or more changes when at least one needs a code block, a schema, or more than two sentences.** Title each with what changed and order them by what a reviewer should read first. Each section must make sense on its own given the summary. For simpler changes, use a list.
- **Describe the resulting behavior in pull requests.** Link relevant specifications or issues, report verification commands and identify checks left unrun.

## Illustrative change summary

> The update prevented the importer from skipping events after a failed write. The importer saves the events and advances its checkpoint in a single database transaction. If a write fails, the database rolls back both changes, so the importer reads the same events on its next attempt.
>
> I ran `cargo check`, which passed. Tests and benchmarks remain pending, so runtime behavior and performance are still unverified.
