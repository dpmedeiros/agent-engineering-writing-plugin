# Engineering work messages

Use [Reader context](../WRITING.md#reader-context) for the recipient's starting point, [Honesty](../WRITING.md#honesty) for evidence, and [Voice and wording](../WRITING.md#voice-and-wording) for tone and dates. Apply [Chat replies](../WRITING.md#chat-replies) when replying in the current chat.

## Address the recipient

When action is needed, say who should act and what they should decide or do, and keep the deadline per [Never cut](../WRITING.md#never-cut). Preserve the supplied date's precision; a missing year or time zone needs clarification when it changes the meaning. Match the conversation's conventions, including email greetings or sign-offs where appropriate.

For review comments, distinguish a defect from a preference or open question.

Lay out a message that explains three or more connected points per [Message layout](../WRITING.md#message-layout).

## Illustrative review comment

> An empty batch reaches `events[0]` here, which raises an error before the importer returns. Could we return early for an empty batch?

## Code review reports

Use this layout to write or relay the findings of a code review, including a review another skill or agent produced. It extends [Message layout](../WRITING.md#message-layout): findings form a real list, so each point carries one.

- **Open with the verdict.** State what was reviewed, at which revision, and the most serious problem. Say which checks ran, such as CI, and whether anything was posted to the review tool.
- **Group findings into bold-labeled points.** Name each group after the problem it shows, such as "**The refresh path checks the wrong diff.**" Follow the label with one or two sentences that explain the cause or impact, then a bulleted list of findings. Order the groups by severity.
- **Start each finding with its location.** Begin the bullet with `file:line`, then state the condition that exposes the defect and its consequence. Report the evidence behind it, such as a reproduction that was run.
- **Give each fix its own bullet.** Start it with "**Fix:**". Mark a suggestion that isn't a defect with "**Preference:**" or "**Recommendation:**".
- **Report the status of earlier comments as their own point.** When checking whether earlier review comments were addressed, list each comment with its status: done, partly done, done with gaps or declined. For a declined comment, give the author's reason and whether it holds.
- **Keep required headings.** When the review procedure requires a section heading, keep it as written and lay out the section's content the same way.
- **Close with the merge decision.** Write the "In short:" line as the findings that block merge and what to raise before further fixes.

## Delivery

This reference covers composing the message. Sending it belongs to the surrounding task's authorization and tools.
