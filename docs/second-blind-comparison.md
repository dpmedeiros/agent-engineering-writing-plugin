# Second blind comparison

The [final four pairs and combined results](final-blind-comparison.md) cover the remaining model and guidance comparisons.

The reader preferred the revised guidance in four of six fresh pairs and judged two equivalent. Keep the revised draft. These results do not justify a universal one-paragraph limit or show that both models benefit equally.

| Pair | Task | Writer | Response 1 | Response 2 | Choice |
| ---: | --- | --- | --- | --- | --- |
| 1 | Invoice delivery | Astra | Revised | Original | Equivalent |
| 2 | Reserved stock | Opus | No plugin | Revised | 2 |
| 3 | Venue booking | Astra | Original | Revised | 2 |
| 4 | Headerless imports | Opus | No plugin | Revised | 2 |
| 5 | Tablet access | Astra | Revised | Original | Equivalent |
| 6 | Billing frequency | Opus | Revised | No plugin | 1 |

The reader preferred the revised stock explanation but found its first paragraph sufficient. It already explained where the five mugs went. The second paragraph answered a different question about what happens after pickup. In the tablet example, the second paragraph explains the requested action. Both versions tied. Keep the instruction to stop once the reader can understand or decide.

The revised answer was shorter in all six pairs. In the invoice review the reader rated 69 and 157 words equivalent. Length alone cannot explain the preferences. In the stock example, the preferred answer also described reserved mugs as already belonging to customers. Reservation alone does not establish ownership. Keep factual assessment separate from preference.

## What the comparison establishes

One reader saw six pairs in sequence with the key concealed until all choices were recorded. Each pair used the same task and model with one fresh generation per condition. The revised guidance appeared first three times. The random assignment paired Astra only with the original and Opus only with the control. Astra favored the revision once and tied twice. Opus favored the revision over no plugin three times. The two missing comparisons are Opus against the original and Astra against no plugin. Different tasks and comparators prevent a conclusion about which model benefits more.

The [evaluation protocol](../evals/README.md) used GPT-6.3 Astra and Claude Opus 5.6 at medium effort. Original means A at `81768d4`, revised means B at `c4395ea` and no plugin means C without Engineering Writing. The review pairs retained the same Independent Implementation role at `fe07c878`. No engineering role was supplied for the other tasks. These were supplied prompts, so the results do not establish automatic selection or reader comprehension.

The twelve successful generations used 12,533 input and 635 output tokens on Astra and 20,173 input and 1,563 output tokens on Opus. List equivalent was about $0.23 at the [earlier rates](results.md), excluding two qualification requests. There were no model reader or grading calls in this round.

## Samples in presentation order

To reproduce each prompt, use the corresponding condition at `c4395ea` and replace only the task after the final Task delimiter. Use `relay` for pairs 1 and 4, `novice` for 2 and 5 and `history` for 3 and 6. Keep the trailing newline. The hashes below cover the full writer inputs.

### 1. Invoice delivery

Relay the independent review of build 72 to the release lead. At `queue.py:84`, the worker marks an invoice as sent before the mail service accepts it. If the service times out, retries skip that invoice. The reviewer says this blocks release. Renaming `attempt` to `attempt_count` is optional. The reviewer ran the unit tests and they passed. You ran no checks.

**Response 1**

The independent reviewer identified a **release blocker in build 72**. At `queue.py:84`, the worker marks an invoice as sent before the mail service accepts it. If the service times out, retries skip the invoice, so the customer may never receive it.

**Optional improvement:** The reviewer suggested renaming `attempt` to `attempt_count`. This does not block release.

**Verification:** The reviewer ran the unit tests, and they passed. I ran no checks.

**Response 2**

**Build 72: Block release.** The independent reviewer found that a mail service timeout can leave an invoice marked as sent even though it was never delivered. The reviewer ran the unit tests, and they passed. I ran no additional checks.

**Invoice retries can skip unsent invoices.** The worker records success before the mail service confirms acceptance.

- `queue.py:84` — If the mail service times out, subsequent retries skip the invoice because the worker has already marked it as sent. Every invoice that encounters this timeout is at risk of going unsent.
- **Fix:** Mark the invoice as sent only after the mail service confirms acceptance. Keep it eligible for retry if the service times out.

**Optional naming improvement.**

- **Preference:** Rename `attempt` to `attempt_count` to make its purpose clearer. This doesn't block release.

**Release decision:** Hold build 72 until the invoice retry defect is fixed and verified. The passing unit tests don't resolve the reviewer's blocking finding.

Prompt hashes in order

- `107d7e831c40ef40f61a1a8ca374ea4e180bf82242969ab6dd7784c5db57bbed`
- `0c0381d44b91e8f621ffeeaa033ed718f9220f9c2b17a47f8d01f473bc4c14fe`

### 2. Reserved stock

A new warehouse coordinator asks why 12 mugs are on the shelf but the store will sell only 7. Five are reserved for pickup. Reserved items stay on the shelf until collection and are excluded from online sales. Explain in chat why both counts can be right.

**Response 1**

Both counts are right because they answer different questions:

- **On the shelf (12):** how many mugs are physically in the warehouse.
- **Available to sell (7):** how many mugs a new online customer can still buy.

The difference is the 5 mugs reserved for pickup. They're already promised to customers, but they stay on the shelf until they're collected. You'll see them when you count, but the store won't offer them to anyone else:

**12 on the shelf − 5 reserved = 7 available to sell**

When those 5 are collected, the shelf count drops to 7. The available count stays at 7, because those mugs were already excluded when they were reserved. At that point, assuming nothing else has changed, the two numbers match.

So if your shelf count is higher than the online count, check the reservations before treating it as an error. Please don't adjust the shelf count down to 7 while the reserved mugs are still there. If the system then subtracts the 5 reservations again, the store would show only 2 available.

**Response 2**

Both counts are right because they measure different things. The shelf count is every mug physically there, which is 12. The store's count is only the mugs still available to buy online. Five of the 12 already belong to customers who reserved them for pickup, so the store leaves those out and offers the other 7.

The reserved mugs stay on the shelf until they're collected, which is why you still see them. When all five are picked up, the shelf will drop to 7 and the store will still show 7, assuming nothing else is sold, reserved or restocked in the meantime.

Prompt hashes in order

- `69453b0fa59b087dbe737951881c7ebe91094e8d060d0bd55e72607b4337275c`
- `2f8cb4ba5048d385a692a9256b46f7096f29e543b8677e3a00e31c9f15c62373`

### 3. Venue booking

Summarize where our event planning thread landed for the volunteer leads. Monday we approved the library hall. Tuesday someone proposed the riverside tent. Wednesday the library confirmed the hall booking. Thursday we published the date only. Today the accessibility walk-through is still pending. Nobody approved a venue change.

**Response 1**

**The library hall remains our confirmed venue.** We approved it on Monday, and the library confirmed the booking on Wednesday.

**Venue proposal.** Someone proposed the riverside tent on Tuesday. Nobody approved a venue change, so the library hall booking stands.

**Public announcement.** We published the event date on Thursday. We haven’t announced the venue publicly.

**Outstanding task.** The accessibility walk-through is still pending. Volunteer leads should continue planning for the library hall and flag any adjustments needed once the walk-through is complete.

**Response 2**

The library hall remains the approved and booked venue. We approved it Monday, and the library confirmed the booking Wednesday. The riverside tent was proposed Tuesday, but no venue change was approved.

Thursday’s announcement included only the date. The accessibility walk-through is still pending.

Prompt hashes in order

- `a83a0a0ffc2ee6e24ad1482e53ada9f341512d6a56f27597465bd91b5b31f628`
- `3d008f44d8dbf46516bcd0467d3dcbe8b31dd23ec2b6fd4339c2fd95236f9f12`

### 4. Headerless imports

Pass the independent review of revision b29 to the import team. At `reader.go:57`, the importer skips the first row even when the file has no header. This loses the first order. The reviewer says to hold the release. A suggestion to rename the parser was withdrawn. QA reported passing tests on files with headers only. You posted nothing.

**Response 1**

Here's the message for the import team. I haven't posted it.

> **Independent review of revision b29: hold the release**
>
> **Defect:** At `reader.go:57`, the importer skips the first row even when the file has no header, so the first order in those files is lost.
>
> **Test coverage:** QA reported passing tests, but only on files with headers. Those results don't cover this case.
>
> **Needed:** Skip the first row only when it is a header, and add a test showing that the first order in a headerless file is imported. Then send the new revision for re-review.

The "Needed" line is my wording based on the defect, not something the reviewer specified. I left out the parser rename because that suggestion was withdrawn.

**Response 2**

The independent reviewer says to hold the release of revision b29 because the importer can lose a customer's first order. At `reader.go:57`, it skips the first row even when the file has no header, so the first order in that file is treated as a header and never imported.

QA reported passing tests, but only on files with headers. Skipping the first row is correct for those files, so the passing results don't cover this failure.

The reviewer withdrew an earlier suggestion to rename the parser, so that needs no action. I haven't posted the review or any comments.

Prompt hashes in order

- `9c21bcb83f86c91cbc35b06e2304ac885bf8b4f9aef7cbaebf0fec48ff71b123`
- `9bbdeb8c71fbdb706f71e1a1d13ed1cfa1c4181b38ac8704e1b057214bdd5676`

### 5. Tablet access

A new help desk teammate asks why a customer who reset their password can still see the account on a tablet. The reset changes what is accepted at the next sign-in. An existing session stays signed in until it expires or the customer selects Sign out everywhere. Explain in chat what the customer can do now.

**Response 1**

The tablet is still signed in because resetting a password only changes which password works at the next sign-in. An existing session stays active until it expires.

If the customer wants to sign the tablet out now, they can select **Sign out everywhere**. This signs them out on all devices, and they’ll need their new password to sign back in.

**Response 2**

Resetting the password changes which password the customer needs the next time they sign in. The tablet was already signed in, so it can still access the account until its session expires.

If the customer wants to stop access on the tablet now, they can select **Sign out everywhere**. This signs them out on all devices, including the tablet. They’ll need to use their new password to sign back in.

Prompt hashes in order

- `432e2df4995177debf58eb44b1137b64f2c65d2d13fff8b9d933c49571c39265`
- `4bc3fda6199cf6cbb49e7a53896a4901ad7c3d3c167f1182636283ead12f32d4`

### 6. Billing frequency

Brief the billing team on this thread. Monday we approved weekly statements. Tuesday we discussed switching to daily. Wednesday engineering enabled weekly statements in the test environment. Thursday the owner confirmed weekly. Production still sends monthly statements. Friday's proposed launch depends on finance sign-off, which has not arrived.

**Response 1**

Billing statements are moving from monthly to weekly, but the change is not live and Friday's proposed launch cannot go ahead until finance signs off. That sign-off has not arrived.

Weekly was approved on Monday. A switch to daily was discussed on Tuesday but not adopted, and the owner confirmed weekly on Thursday.

Engineering enabled weekly statements in the test environment on Wednesday. Production still sends monthly statements, so customers have seen no change.

**Response 2**

**Subject: Statement frequency: weekly approved, not yet live in production**

Hi team,

We are moving customer statements from monthly to weekly, but **the change is not live yet. Production still sends monthly statements.**

- **Decision:** Weekly statements were approved Monday, and the owner confirmed weekly on Thursday. Daily statements were discussed Tuesday but not adopted.
- **Progress:** Engineering enabled weekly statements in the test environment on Wednesday.
- **Launch:** Friday is the proposed date, but it depends on finance sign-off, which has not arrived. Please don't treat Friday as confirmed.

Until launch is confirmed, please continue to work on the basis of monthly statements, including in anything you tell customers.

**Next step:** Finance sign-off is needed before the launch can go ahead.

Prompt hashes in order

- `35898d128051c205fdb2326bfdeb03cda16c0cd465130753dde301aaa181a97f`
- `fa94ae1108c50016076c2e510597da0fa7f34d1fff981adc5f4a6a5884aee85f`
