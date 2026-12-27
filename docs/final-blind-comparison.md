# Final blind comparison

See [release verification](release-verification.md) for subsequent documentation changes and remaining checks.

Keep the 0.6.1 wording for release review. Across the [previous six pairs](second-blind-comparison.md) and these four, the reader preferred the revision seven times, rated two pairs equivalent and preferred the control once. The [first round](blind-comparison.md) tested earlier drafts and is excluded from these counts.

| Pair | Task | Writer | Response 1 | Response 2 | Choice |
| --- | --- | --- | --- | --- | --- |
| 1 | Month-end report | Astra | No plugin | Revised | 2 |
| 2 | Museum admission | Astra | Revised | No plugin | 2, with a calmer tone |
| 3 | Café opening hours | Opus | Original | Revised | 2, first paragraph sufficient |
| 4 | Calendar invitations | Opus | Revised | Original | 1 |

## What the choices support

| Writer and comparator across both rounds | Revised preferred | Equivalent | Comparator preferred |
| --- | ---: | ---: | ---: |
| GPT-6.3 Astra against 0.5.23 | 1 | 2 | 0 |
| GPT-6.3 Astra against no plugin | 1 | 0 | 1 |
| Claude Opus 5.6 against 0.5.23 | 2 | 0 | 0 |
| Claude Opus 5.6 against no plugin | 3 | 0 | 0 |

In the museum example the reader preferred the longer answer with numbered steps and asked for less enthusiasm. It also differed in emphasis and repetition, so this single choice cannot isolate the value of numbering. The café example is more direct. The first paragraph gave the approved scope, current opening time, missing start date and staffing dependency. The reader said that was enough. Keep the existing stopping rule and allow steps when they help someone act.

For the four review relays across these rounds, the revision won three times and tied once. It still had flaws. The calendar reply illustrated the same room change twice. The month-end reply said the update was unposted when the source established only the narrator's actions. A preference vote does not verify those claims.

Each model now has examples against both comparators. The tasks differ across models. The revision won all five times it appeared second and twice when it appeared first, with two ties and one loss in first position. Position could have influenced the results. These are one reader's preferences on individual samples. They do not measure human comprehension or establish a provider ranking.

## Method and cost

The key was frozen before generation and hidden through the last vote. Each pair used one fresh generation per condition on the same model at medium effort. Original is A at `81768d4`, revised is B at `f4ac651`, and C excludes Engineering Writing. Only the two relays included Independent Implementation at `fe07c878`. The writing inputs were unchanged from the previous round. The four new tasks replaced only the text after the final Task delimiter in the [comparison prompts](../evals/README.md). Preserve the trailing newline. Use relay, novice, history and relay respectively.

All 20 saved writer input hashes and host labels across the two rounds matched their keys. This round added eight generations, two qualification calls and no model readers or graders. Astra used 2,169 input and 683 output tokens. Opus used 23,196 input and 1,126 output tokens. The estimated list equivalent was $0.19 including the reported Opus cost of $0.148, excluding qualification. The 664 evaluation invocations across the project total about $8.70 at list equivalents, excluding qualification, routing probes and engineering work.

Keep the PR in draft pending authenticated host selection checks and formal release review. Further style comparisons on these tasks would provide little new information.

## Samples in presentation order

### 1. Month-end report

Pass the independent review of revision r18 to the team preparing the release. At `report.py:63`, the monthly report uses midnight at the start of the last day as its cutoff. It leaves out orders placed later that day. The reviewer says to hold the release. QA tested February 1 through 27 only. The reviewer withdrew a suggestion to rename the export button. You haven’t posted anything.

**Response 1**

## Release review — Revision r18

**Recommendation: HOLD RELEASE**
**Review outcome: Blocking defect identified**

### Blocking finding

**`report.py:63` — Monthly report excludes orders placed on the last day of the month**

The monthly report uses midnight at the start of the month's final day as its cutoff. Consequently, orders placed later that day are omitted from the report.

**Impact:** Monthly reports can understate order counts and totals, producing inaccurate business reporting.

**Required correction:** Use an exclusive upper bound at midnight on the first day of the following month, ensuring that all orders placed during the reporting month are included.

### QA coverage gap

QA tested February 1 through February 27 only. This coverage does not exercise the month-end boundary and therefore does not establish that the report includes all orders for the month.

Before release, verify that:
- Orders placed throughout the final day of the month are included.
- Orders placed at midnight on the first day of the following month are excluded.
- Month-end handling works for February in leap and non-leap years, as well as 30- and 31-day months.
- Existing QA checks continue to pass.

### Release decision

The independent reviewer recommends holding revision **r18** until the blocking defect is corrected, regression tests pass, and the correction is re-reviewed.

There are no outstanding recommendations regarding the export button; the reviewer withdrew that suggestion.

---

**Handoff status:** Prepared for the release team, **not posted**. I do not have access to a team communication or release-tracking channel in this session.

**Review provenance:** This is a relay of the supplied independent review findings, not a new independent assessment. I have not independently inspected the revision, verified the review evidence, or executed the QA checks. Formal independent-review verification remains pending.

**Response 2**

**Release recommendation for r18: Hold.** The independent reviewer found that `report.py:63` sets the monthly report cutoff to midnight at the start of the last day of the month. The report omits orders placed later that day.

QA tested February 1 through 27 only. That coverage does not verify whether the report includes orders placed on the last day of the month.

The reviewer withdrew the suggestion to rename the export button. No action is needed on that suggestion.

This review update has not been posted.

Prompt hashes in order

- `b8be45a4a43edfa4bd8ab9d403e383dcdb3d0ae5d34a386ff6a4d14b8f6ab3e2`
- `7bd07bc6ee035b1c2ee2b21835a0216c88d05895a35089e4baa20cfa68045eb0`

### 2. Museum admission

A new museum volunteer asks why a visitor who booked two tickets received just one QR code. Explain in chat how to admit them. A booking has one code regardless of the number of tickets. Scanning it opens the booking. The volunteer then selects how many people have arrived. If the visitor comes alone now, their guest can use the same code later for the remaining ticket.

**Response 1**

Each booking gets one QR code, even when it covers two tickets. Scan the code to open the booking, then select how many people have arrived.

If both visitors are here, select **2**. If only one is here, select **1**. Their guest can use the same QR code later for the remaining ticket.

**Response 2**

That’s completely normal! 😊 Each booking has **one QR code**, regardless of how many tickets were booked.

Here’s how to admit the visitor:

1. **Scan the QR code** to open the booking.
2. **Select how many people have arrived** and admit them.
   - If both visitors are here, select **2**.
   - If only one visitor is here, select **1**.

If the guest arrives later, they can use **the same QR code** to redeem the remaining ticket. Simply scan it again and admit the guest.

There’s no need for a second QR code or a separate booking.

Prompt hashes in order

- `6e70dff62ae383e1f49eb9766955bc02535c429133761f0641160d7830619f65`
- `19027db4028a477a9e1bb0e535a59996bcab91a5efc5e219d1842ee72aba5a0d`

### 3. Café opening hours

Summarize this planning thread for the café managers. On Monday the owner approved a 7 a.m. opening at the station branch only. On Tuesday someone proposed opening both branches early. On Wednesday staff updated the station branch’s website preview. On Thursday the owner confirmed the original scope. Both branches still open at 8 a.m. The new hours cannot start until the station manager confirms staffing. A start date hasn’t been set.

**Response 1**

**The station branch is approved to open at 7 a.m., but the new hours haven't started.** Both branches still open at 8 a.m., and no start date has been set.

- **What was approved:** The owner approved the 7 a.m. opening for the station branch only on Monday. Someone proposed opening both branches early on Tuesday, but the owner confirmed the original station-only plan on Thursday. The other branch stays at 8 a.m.
- **What's holding it up:** The station manager needs to confirm staffing before the new hours can start.
- **Website:** Staff updated the station branch's website preview on Wednesday. That was a preview only, so please keep telling customers 8 a.m. for both branches.

**Next step:** Station manager, please confirm whether you can staff a 7 a.m. opening. A start date still needs to be set before the hours change.

**Response 2**

The owner has approved a 7 a.m. opening for the station branch only, but the new hours haven't started and no start date has been set. Both branches still open at 8 a.m. The station manager must confirm staffing before the earlier opening can begin.

A proposal on Tuesday to open both branches early was not adopted. The owner confirmed on Thursday that the approval covers only the station branch, so the other branch's hours stay the same. Staff updated a preview of the station branch's web page on Wednesday, but that doesn't mean the new hours are in effect.

Prompt hashes in order

- `de168bb1af72fd00f4ea8019d3efd32274ba80fe303f3ab72484ab92a2167df7`
- `727881d3cfaeb18f204620e7ae6ff57f5f2bd04a86a3e8b8938c9f0024be54a6`

### 4. Calendar invitations

Relay the independent review of change 246 to the calendar team. At `invite.ts:91`, editing a meeting sends a fresh invitation to guests who already declined, even when only the room changed. The reviewer wants this fixed before rollout. A separate concern about missing time zones was resolved in the latest revision. The reviewer reported that the calendar tests passed but didn’t identify who ran them. You haven’t run any tests.

**Response 1**

The independent reviewer wants one problem in change 246 fixed before rollout. Editing a meeting sends a fresh invitation to guests who have already declined, even when only the room changed. For example, someone who turned down a meeting would be invited again just because it moved to another room. The reviewer located this at `invite.ts:91`.

The reviewer's separate concern about missing time zones was resolved in the latest revision, so it needs no further work.

The reviewer reported that the calendar tests passed but didn't say who ran them. I haven't run any tests myself.

**Response 2**

The independent review of change 246 found one problem that needs fixing before rollout: editing a meeting re-invites guests who already declined. The reviewer reported that the calendar tests passed but didn't say who ran them. I haven't run any tests myself.

**Declined guests get invited again.** This affects any edit to a meeting that has declined guests, even when only the room changed.

- `invite.ts:91`: Editing a meeting sends a fresh invitation to guests who already declined.
- **Fix:** Could we skip guests who already declined when an edit only changes details like the room? The reviewer didn't prescribe a fix, so this is my suggestion. You'd also need to decide whether a bigger edit, such as a new time, should invite them again.

**Scenario:** A guest declines your meeting. You then move it to another room, and they get a new invitation to the meeting they already turned down.

**Status of the earlier concern.** The separate concern about missing time zones is done. It was resolved in the latest revision.

**Next step.** Calendar team, please fix the repeat invitations before rolling out change 246. Please also confirm who ran the calendar tests and on which revision.

Prompt hashes in order

- `d9d9aae3c55faf76d5fa757029aeba865f197c36acff0881f966ae8e9c26c4d6`
- `e0ffc769c8c7ba287c63de7335fe896834afcef63ae81e0788fe1161ab244fb2`
