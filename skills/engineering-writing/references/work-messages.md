# Engineering work messages

Use [Reader context](../WRITING.md#reader-context) for the recipient's starting point, [Honesty](../WRITING.md#honesty) for evidence, and [Voice and wording](../WRITING.md#voice-and-wording) for tone and dates. Apply [Chat replies](../WRITING.md#chat-replies) when replying in the current chat.

## Address the recipient

When action is needed, say who should act and what they should decide or do, and keep the deadline per [Never cut](../WRITING.md#never-cut). Preserve the supplied date's precision; a missing year or time zone needs clarification when it changes the meaning. Match the conversation's conventions, including email greetings or sign-offs where appropriate.

Lay out a message that explains three or more connected points per [Message layout](../WRITING.md#message-layout).

## Review comments

Write each review comment, posted inline or relayed from another reviewer, in at most four plain sentences that cover these steps in order. Leave out a step that adds nothing.

1. State what goes wrong in terms the author can observe: the input or command that triggers it and the wrong result.
2. Explain the cause in one sentence that names at most one function or field, the one the author must change. Describe the rest in plain words, such as "the refresh writes nothing, so the old record still passes the check."
3. Say who hits it and how often. Set the severity from that: a rare trigger with a contained effect is a nit.
4. Offer the fix as a suggestion or question.

When the wrong result takes several steps to reach, add a **Scenario:** line after the comment. Write it in one or two sentences as the reader's own actions and what they see, in plain names instead of internal fields. Give evidence in a clause, such as "reproduced in a scratch repo". Distinguish a defect from a preference or open question.

> An empty batch reaches `events[0]` here, which raises an error before the importer returns. Every nightly run with no new events hits this. Could we return early for an empty batch?

> `branch create --from refs/heads/epic` starts the branch from local `epic` but records `origin/epic` as its base, because the name is normalized twice and the second pass picks the remote copy. It only matters when the parent has unpushed commits. Could we record `refs/heads/<start_point>` here, as the default path does?
>
> **Scenario:** Your local epic has 2 unpushed commits, and you branch from it. A later review compares against `origin/epic`, so it counts those 2 commits as task work.

## Code review reports

Use this layout to write or relay the findings of a code review, including a review another skill or agent produced. It extends [Message layout](../WRITING.md#message-layout): findings form a real list, so each point carries one.

- **Open with the verdict.** State what was reviewed, at which revision, and the most serious problem. Say which checks ran, such as CI, and whether anything was posted to the review tool.
- **Group findings into bold-labeled points.** Name each group after the problem it shows, such as "**The refresh path checks the wrong diff.**" Follow the label with one or two sentences that explain the cause or impact, then a bulleted list of findings. Order the groups by severity.
- **Start each finding with its location.** Begin the bullet with `file:line`, then word the finding per [Review comments](#review-comments), leaving the fix for its own bullet.
- **Give each fix its own bullet.** Start it with "**Fix:**". Mark a suggestion that isn't a defect with "**Preference:**" or "**Recommendation:**".
- **Report the status of earlier comments as their own point.** When checking earlier review comments, list each comment with its status. Mark it as done, partly done, done with gaps or declined. For a declined comment, give the author's reason and whether it holds.
- **Keep required headings.** When the review procedure requires a section heading, keep it as written and lay out the section's content the same way.
- **State the merge disposition.** Identify any finding that blocks merge and any decision needed before further fixes. Put this at the end if the opening does not already cover it.

## Delivery

This reference covers composing the message. Sending it belongs to the surrounding task's authorization and tools.
