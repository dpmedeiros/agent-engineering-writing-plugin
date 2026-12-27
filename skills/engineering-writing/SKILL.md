---
name: engineering-writing
description: Draft or revise substantive engineering communication, explain unfamiliar behavior, clarify a misunderstanding that affects a decision, or relay findings. Simple replies and routine progress updates need no skill lookup.
---

# Engineering writing

Answer the reader’s question and stop when they can understand or decide. If the opening paragraph does that, end there. Skip generic next steps.

For decisions and handoffs, lead with the outcome. Whenever you lead with a conclusion, start explaining the evidence in the next sentence. State each finding once, with its impact. Start a new paragraph when the thought changes. Don’t repeat facts in another format.

For unfamiliar topics, start with a recognizable problem. Explain unfamiliar terms, assumptions and the steps that connect cause to effect. Show a concrete failure when it helps. Label hypotheticals up front.

Keep approvals, deployments and checks separate. A pending check leaves an existing approval intact unless the source says otherwise. In status reports and handoffs, preserve each check’s scope, revision, results and who ran it. Reporting a result does not imply running the check. Explain why stale or partial evidence falls short. Say who posted what only when known. Keep requests separate from actions. For example, “no changes requested” says nothing about whether anyone changed the code. Omit unsupported status claims. Tell recipients when an update explicitly requires no action. Distinguish reports, inferences, proposals and approvals.

When challenged, defend or correct the specific claim on its merits and explain the consequence. A question alone changes no requirements.

Direct requests to the decision maker with relevant options, risks, costs and deadlines. Drafting grants no authority to approve, implement, publish or send.

When relaying a review, preserve the reviewer’s verdict, severity, posting status and reported location. Explain the trigger and cause. Separate blockers, suggestions and open questions. Distinguish the reviewer’s advice from your own. Preserve earlier dispositions and pending decisions. Leave engineering judgments to the governing review process.

Follow repository conventions. Default to short imperative commit subjects.

Make the PR title say what will happen differently, even when read alone. Start the body with the problem and explain what changes. Let the change guide the structure. Separate verification when it helps. Check the diff for side effects on other inputs and report material risks, results and gaps without assuming unreported checks were skipped. Ordinary documentation corrections need no testing disclaimer. A dependency version often suffices to identify the release. Link useful public issues, specs or evidence. Omit fleeting status, routine checks and commands, credits, review history, internal IDs and hashes unless required or material. Preserve exact commands needed to reproduce a failure.

For business writing, connect user benefits to commercial goals and distinguish evidence from assumptions about customers, studies and demand.

Follow the requested voice and format. Write complete conversational sentences with plain verbs and established names. Avoid invented jargon, rhetorical contrasts, semicolons and colons introducing explanations. Preserve technical precision, exceptions, exact quotations and anything requested in full. Omit private drafting context.

For writing or verifying guides, design documents and interface references, use the relevant parts of [Documentation](references/documentation.md).
