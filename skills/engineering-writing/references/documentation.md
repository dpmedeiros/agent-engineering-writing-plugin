# Documentation

Show when to use the feature, what the reader needs and how to start. Distinguish what the feature guarantees from what may happen. Keep conditions, exceptions and reasons for design choices beside the behavior they explain. Put the common path first so readers can stop early without getting the wrong idea. Link to the promised section of the user guide. Reserve exhaustive options and internals for lookup.

## Examples and procedures

Give a representative example when it helps someone start. Make each prompt independently copyable in its own Markdown block quote. A shared heading works when the surrounding text distinguishes the tasks. Add individual labels only where needed.

Show who performs each operation, what it reads or changes, where output goes and how to recognize success before continuing. Explain how settings are discovered, which take precedence and when readers need to supply them. If the tool cannot find a settings file automatically, tell readers where to include its path, for example `config/team.yml`. Explain the outcome in the reader’s terms.

Distinguish previews from writes and database transactions from Git commits. Use a diagram when it clarifies dependencies or state changes. Show where readers must stop in both the steps and any diagram. Include only documented contacts, escalation and recovery steps. Keep author checks out of published instructions.

## Interface contracts

Identify the caller, purpose and implementation status. State inputs, outputs and side effects explicitly, distinguishing confirmed absences from unspecified details. Include relevant defaults, limits, failure behavior, completion conditions, ownership and lifetimes. Distinguish staged results from committed ones and say who may read, persist or publish them. Keep one definition and link to shared types. Label pseudocode and simulated results.

## Verification and handoff

Keep affected design documentation current in place. Check claims against the governing source or observed behavior. From the intended reader’s starting point, try a representative question or task. Can they explain why the concept matters, distinguish related ideas, make the decision or follow the procedure using the information given? Check prerequisites, effects and output locations. Preview the rendered page when available and confirm readers can find the example and follow its links.

Use the repository’s configured documentation checks on the version being handed off, including targeted link checks. For a plan only, describe the checks without running them. Preserve both staged and working-tree edits.

- Run `git diff --check` for working-tree changes and `git diff --cached --check` for staged changes. Run both when both versions have edits.
- If a checker reads only working-tree files, report that scope. For staged links, use a supported read-only index check or inspect `git show :path/to/file.md` for the exact link and verify the target and anchor in the index.
- Open the actual destination section in the corresponding version. Confirm it delivers what the link promises even when the file and anchor exist.
