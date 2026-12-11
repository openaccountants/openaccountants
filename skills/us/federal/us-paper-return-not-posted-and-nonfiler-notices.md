---
name: us-paper-return-not-posted-and-nonfiler-notices
description: What to do when a US individual mailed a paper Form 1040 that the IRS has not processed yet, including a CP59 (or similar "we have no record of your return") notice for a year already mailed, and a payment plan request rejected with Letter 2272-C because the return is not on file. Decides between waiting and resubmitting using the IRS's own tests (six weeks, 12 for a prior-year return; received but not processed versus no record), answering a CP59 with Form 15103 and a signed copy rather than a second original, proof of mailing under section 7502, TC 150 and TC 976 on the transcript, and re-requesting the installment agreement (Form 9465) after the return posts. Trigger on "IRS never processed my paper return", "CP59 but I filed", "Form 15103", "should I refile", "duplicate return", "Letter 2272C", "payment plan rejected no return on file", "paper return backlog". Federal only, 2026 procedure.
version: "0.1"
jurisdiction: US
category: federal
domain: tax
tax_year: 2026
tax_year_notes: "IRS procedure published in 2026 (IRM 21.4.1 effective 1 October 2026, IRM 5.14.1 effective 20 July 2026, IRM 5.19.1 effective 3 February 2026, IRM 13.1.7 effective 9 March 2026; Form 9465 instructions Rev. December 2026). Applies to returns for any tax year awaiting processing in 2026."
last_updated: 2026-12-10
tier: 2
type: decision
---

# Paper return not posted, non-filer notices and rejected payment plans (US federal) v0.1

> **General reference only.** This skill is general tax reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction. [Circular 230 section 10.37](https://www.ecfr.gov/current/title-31/section-10.37): apply these rules to the taxpayer's actual notices, transcripts and proof of mailing.

**Answer first.** A mailed paper return is not "filed" in the IRS's systems until it posts as **TC 150** on the account transcript. Before that, three things can happen that look alarming but are expected: a **CP59** non-filer notice, an online transcript with **no record of the return**, and a **Form 9465 payment plan rejected** by **Letter 2272-C** because a required return is not on file. The decision is **wait or resubmit**, and the IRS gives the test: if the **normal processing time** (six weeks; **12 weeks for a prior-year return**) has not passed, wait; if it has passed and the IRS shows the return **received but not processed**, wait, because no further action is usually needed; if it has passed and the IRS has **no record** of receipt, resubmit when one of the IRS's conditions is met: a refund return with no Where's My Refund information, a certified-mail return whose tracking shows delivery (include a copy of the tracking), or a balance-due return mailed before the month shown on "Processing status for tax forms". Whether the IRS has the return comes from the IRS (by phone, or Where's My Refund for a refund return), not from the account transcript, which shows nothing for an original return until it posts. Answer a CP59 for a year already mailed with **Form 15103** and a **signed and dated copy marked as verification**, not a second unlabelled original: a second original that posts as a duplicate (**TC 976**) freezes the account. Ask again for a payment plan only **after the return posts**.

Companion skills: `us-irs-account-transcript-reading` (how to read TC 150, 976 and 971), `us-taxpayer-advocate-service-form-911` (when TAS will help with a stuck paper return) and `us-irs-collections-and-controversy` (payment plan types, fees, penalties and the collection clock).

## Scope and who this is for

Procedure: as published in 2026; it applies to returns for any tax year awaiting processing in 2026.

In scope: an individual who mailed an original paper Form 1040 (current or prior year) that has not posted, the CP59 non-filer notice for that year, and a payment plan request rejected because returns were not on file. Out of scope: amended returns (Form 1040-X, normal time up to 16 weeks, [IRM 21.4.1.4](https://www.irs.gov/irm/part21/irm_21-004-001r)), identity verification holds (`us-irs-notices-cp2000-and-letters`), substitute-for-return assessments and penalty relief (`us-irs-collections-and-controversy`).

## Ask the client first

1. **For each year: original or amended, refund or balance due, current or prior year.** The resubmission timing differs for prior-year returns. [IRM 21.4.1.4.1.1](https://www.irs.gov/irm/part21/irm_21-004-001r)
2. **Proof of mailing**: certified or registered mail sender's receipt with a USPS postmark, tracking showing delivery, or only a regular mailing. Other than direct proof of actual delivery, registered or certified mail (or a private delivery service the IRS has designated as equivalent under section 7502(f)(3)) is the exclusive route to prima facie proof of delivery. [Treas. Reg. 301.7502-1(e)(2)](https://www.ecfr.gov/current/title-26/section-301.7502-1)
3. **Four dates per return**: mailed (postmark), delivered (carrier), received (on the transcript), posted (TC 150 date and cycle). [IRM 21.2.3.2.2](https://www.irs.gov/irm/part21/irm_21-002-003r)
4. **The current account transcript for each year**: TC 150 present? A TC 976 (duplicate) or TC 971 action already on it?
5. **Every IRS notice** for the years involved (CP59, Letter 2272-C, any letter asking for information), with dates.
6. **Was the return due on or before the date mailed?** A timely mailed return (by the due date, including extensions) is filed on its postmark date; a late return is generally filed when received, except that a late original return claiming a refund, postmarked within three years (plus extensions) of when the tax was paid and delivered after that period, is filed on its postmark date. [26 USC 7502(a)](https://uscode.house.gov/us/usc/t26/s7502/), [Treas. Reg. 301.7502-1(f)](https://www.ecfr.gov/current/title-26/section-301.7502-1)

## The method, step by step

### Rates, bands and thresholds

| Item | Rule | Tax year | Source |
| --- | --- | --- | --- |
| Normal processing, paper Form 1040 refund return | 6 weeks if requesting direct deposit (longer if corrections, extra review or a paper refund check) | 2026 procedure | [IRM 21.4.1.4](https://www.irs.gov/irm/part21/irm_21-004-001r) |
| Resubmission threshold, no IRS record of receipt | Refund return with no Where's My Refund information, or certified mail with tracking showing delivery: more than 6 weeks since filing on paper (**12 weeks for prior-year returns**). Balance-due return: mailed before the month shown on "Processing status for tax forms" | 2026 procedure | [IRM 21.4.1.4.1.1](https://www.irs.gov/irm/part21/irm_21-004-001r) |
| Transcript first available, current-year paper return | 6 to 8 weeks after mailing (refund or zero-balance return filed by the April due date) | Current-year Form 1040 | [IRS transcript availability](https://www.irs.gov/individuals/transcript-availability) |
| CP59, already filed | Filed within the last 8 weeks: no action needed. More than 8 weeks ago: check name, SSN and tax year match, confirm it was not rejected, then mail a signed and dated copy; or send Form 15103 if the IRS is mistaken | Any CP59 | [IRS, Understanding your CP59 notice](https://www.irs.gov/individuals/understanding-your-cp59-notice) |
| TAS, paper return | Thresholds, the best-interest ground and the 2026 exclusions are in `us-taxpayer-advocate-service-form-911` | 2026 procedure | [IRM 13.1.7.4](https://www.irs.gov/irm/part13/irm_13-001-007) |
| Payment plan and filing compliance | A request is denied if any required tax return has not been filed; filing compliance means all required returns filed or on an approved extension | Form 9465 (Rev. 12-2026) | [Form 9465 instructions](https://www.irs.gov/pub/irs-pdf/i9465.pdf), [IRM 5.14.1.4.2](https://www.irs.gov/irm/part5/irm_05-014-001r) |

### Step 1: read the transcript

Pull the account transcript for each year (`us-irs-account-transcript-reading`). TC 150 present means the return posted: stop here and deal with whatever notice is open. No TC 150 means continue; the account transcript cannot tell you whether an unposted original was received, so ask the IRS (by phone, or Where's My Refund for a refund return). A TC 976 means a second return already posted as a duplicate; the module is frozen from refund and offset until an IRS adjustment, so do not send another. [Document 6209, Section 8A, TC 150, 976](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf)

### Step 2: apply the IRS's wait-or-resubmit table

| Normal processing time | IRS record | What the IRS tells taxpayers | Source |
| --- | --- | --- | --- |
| Not met | Any | Wait; check Where's My Refund (current year and two prior years) | [IRM 21.4.1.4.1.1](https://www.irs.gov/irm/part21/irm_21-004-001r) |
| Met | IRS records show the return **received but not processed** | Returns are worked in the order received; "in most instances, no further action is needed"; the IRS will write if it needs more | same |
| Met | **No record** of receipt; refund return; over 6 weeks (12 weeks prior year) and no Where's My Refund information | Resubmit, electronically if possible | same |
| Met | No record; sent by certified mail and tracking shows delivered; over 6 weeks (12 weeks prior year) | Resubmit and include a copy of the certified tracking information | same |
| Met | No record; not a refund return; mailed before the processing month shown on "Processing status for tax forms" | Resubmit, electronically if possible | same, [IRS processing status](https://www.irs.gov/help/processing-status-for-tax-forms) |

A paper resubmission needs an original signature and all documents sent with the original. Outside these conditions, the general rule applies: do not file more than one original return for the same year, even if no refund has arrived or the IRS has not written. [IRM 21.4.1.4.1.1](https://www.irs.gov/irm/part21/irm_21-004-001r), [Publication 17 (2025)](https://www.irs.gov/pub/irs-pdf/p17.pdf)

### Step 3: answer a CP59 for a year already mailed

1. Filed within the last eight weeks: no action. [CP59 page](https://www.irs.gov/individuals/understanding-your-cp59-notice)
2. Filed more than eight weeks ago: confirm the notice's name, SSN and year match the return and that the return was not rejected.
3. Complete **Form 15103** ("I already filed my tax return for [year] and I am enclosing a signed and dated copy of the return as verification"), give the form filed and the filing date, sign it under penalties of perjury, and attach the signed and dated copy plus proof of mailing. Send it as the notice directs (mail, fax, or upload through the IRS Online Account). [Form 15103](https://www.irs.gov/pub/irs-pdf/f15103.pdf), [CP59 page](https://www.irs.gov/individuals/understanding-your-cp59-notice)
4. Mark the copy clearly as a copy sent in reply to the notice, so it is not processed as a second original. See "Not yet confirmed" on how the IRS routes these copies.

### Step 4: a payment plan rejected because the return is not on file

Letter 2272-C ("Installment Agreement Cannot Be Considered/Extension of Time to Pay Cannot be Considered") is the letter the IRS sends when it will not process an installment agreement request, for unfiled returns and other reasons (a pending bankruptcy, an unresolved refund issue, a request made solely to delay). A request needs compliance with all filing requirements, checked against IRS records in a full compliance check, and the Form 9465 instructions say a request is denied if any required return has not been filed. [IRM 5.19.1.6.4.7, 5.19.1.4.4.1](https://www.irs.gov/irm/part5/irm_05-019-001r), [Form 9465 instructions](https://www.irs.gov/pub/irs-pdf/i9465.pdf), [IRM 5.14.1.4.2](https://www.irs.gov/irm/part5/irm_05-014-001r)

1. Do not resubmit the same request unchanged: a second request that does not address what the rejection named can be treated as "solely to delay" and not processed. [IRM 5.19.1.6.4.7.2.1](https://www.irs.gov/irm/part5/irm_05-019-001r)
2. Watch the transcript until TC 150 posts for every year the IRS treats as missing (Step 1). For the most recent return only, IRS staff need not secure it if the contact is within 10 weeks after its due date or extension date, and a balance-due return the taxpayer says was filed 10 weeks ago or less can be included in the agreement. [IRM 5.19.1.4.4.1](https://www.irs.gov/irm/part5/irm_05-019-001r)
3. Then request the plan again, online if eligible or with Form 9465 and any financial statement required. Plan types, fees and limits are in `us-irs-collections-and-controversy`.
4. Meanwhile, voluntary payments reduce the balance and later interest; penalties and interest keep accruing.

### Step 5: keep the record

For each year keep: the sender's receipt, tracking printout with delivery date, the transcript showing the received date, the TC 150 date and cycle when it posts, and every notice and reply. These are the dates Form 911, Form 15103 and any penalty relief request will ask for.

## Boundary and exception table

| Situation | Action |
| --- | --- |
| Prior-year paper return, 10 weeks, no record | Below the 12-week prior-year threshold: wait |
| Current-year paper refund return, 10 weeks, no record, no Where's My Refund information | Over 6 weeks: resubmit, electronically if possible |
| IRS confirms received, 5 months, no TC 150 | Received but not processed: wait; with economic burden and 60 days since receipt, TAS may take the case |
| Certified mail tracking shows delivered, prior year, 14 weeks, no record | Resubmit with a copy of the tracking |
| CP59 arrives 3 weeks after mailing | Within 8 weeks: no action |
| TC 976 on the transcript | Duplicate already posted: do not send more; the CP 36 is an internal notice that IRS Accounts Management works ([IRM 21.5.6.4.2](https://www.irs.gov/irm/part21/irm_21-005-006r)); reply only to a letter the IRS sends |
| Late return mailed certified | Generally filed when received, not when mailed; a late refund return postmarked within the three-year refund period and delivered after it is filed on its postmark date ([Treas. Reg. 301.7502-1(f)](https://www.ecfr.gov/current/title-26/section-301.7502-1)) |
| TAS open case for the year | Route new documents through the advocate rather than sending them to processing units |

## Worked cases

**Case 1, decision: wait or resubmit a prior-year return.** A prior-year paper return was mailed by certified mail on day 0; tracking shows delivery on day 5. On day 98 the transcript shows no TC 150, and the IRS says by phone that it has no record of receipt. Weeks since mailing = 98 / 7 = 14, which is 2 weeks beyond the 12-week prior-year threshold. Decision: resubmit, with an original signature, all original attachments and a copy of the certified tracking. Had the IRS's records shown the return as received, the decision would be to wait, because the IRS treats a received return as being worked in order. Had it been day 70 (10 weeks), the decision would be to wait whatever the record showed. [IRM 21.4.1.4.1.1](https://www.irs.gov/irm/part21/irm_21-004-001r)

```oa-check
name: Prior-year paper return, weeks since mailing against the 12-week threshold
inputs:
  days_since_mailing: 98
  prior_year_threshold_weeks: 12
  alternative_day: 70
steps:
  - weeks_since_mailing: days_since_mailing / 7
  - weeks_beyond_threshold: weeks_since_mailing - prior_year_threshold_weeks
  - alternative_weeks: alternative_day / 7
  - alternative_margin: alternative_weeks - prior_year_threshold_weeks
expected:
  weeks_since_mailing: 14.00
  weeks_beyond_threshold: 2.00
  alternative_weeks: 10.00
  alternative_margin: -2.00
```

**Case 2: CP59 and a rejected payment plan for a year already mailed.** A balance-due return for an earlier year was mailed on day 0 (certified, delivered day 4). A CP59 for that year is dated day 70 and a Letter 2272-C rejecting a Form 9465 request arrives on day 80. Days from mailing to the CP59 = 70, which is 10 weeks, more than the 8 weeks after which the CP59 page asks for a reply. The reply is Form 15103 with a signed and dated copy marked as verification and the certified receipt and tracking, not a second original. The payment plan is requested again only after TC 150 posts for that year. [CP59 page](https://www.irs.gov/individuals/understanding-your-cp59-notice), [Form 15103](https://www.irs.gov/pub/irs-pdf/f15103.pdf), [Form 9465 instructions](https://www.irs.gov/pub/irs-pdf/i9465.pdf)

```oa-check
name: CP59 after mailing, weeks against the 8-week no-action window
inputs:
  mailed_day: 0
  cp59_day: 70
  no_action_weeks: 8
steps:
  - weeks_mailing_to_cp59: (cp59_day - mailed_day) / 7
  - weeks_past_window: weeks_mailing_to_cp59 - no_action_weeks
expected:
  weeks_mailing_to_cp59: 10.00
  weeks_past_window: 2.00
```

## When to refuse or refer

Refer to a qualified practitioner when a return was never actually mailed (that is a late filing, not a backlog; see `us-irs-collections-and-controversy`), when the IRS has prepared a substitute for return (TC 971 AC 141 on its records), when a duplicate (TC 976) has frozen the account, or when the delay is causing hardship (consider `us-taxpayer-advocate-service-form-911`). Never backdate a copy or a proof of mailing.

## Filing and payment

Resubmitted or copied returns go to the address the notice gives, or for a resubmission to the current "Where to file" address; e-file where the year is still accepted. Payments can be made at any time and reduce interest; they do not depend on the return having posted (a payment before the return posts appears as a TC 670 prepayment). [Document 6209, Section 8A, TC 670](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf)

## Completion checklist

- [ ] Transcript pulled for each year: TC 150, TC 976 and received date checked.
- [ ] Weeks since mailing compared to 6 weeks (current year) or 12 weeks (prior year).
- [ ] Received-but-not-processed versus no-record decided from the IRS's records (phone or Where's My Refund), not the transcript.
- [ ] CP59 answered with Form 15103 and a marked, signed copy, not a second original.
- [ ] Payment plan re-requested only after TC 150 posted.
- [ ] Mailed, delivered, received and posted dates recorded separately.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| IRM 21.4.1, Refund Research (effective 10-01-2026): 21.4.1.4 processing times, 21.4.1.4.1.1 Return Not Found table for paper returns | https://www.irs.gov/irm/part21/irm_21-004-001r | 2026-12-10 |
| IRM section 21.2.3.2.2, read for the return received date on the tax account transcript | https://www.irs.gov/irm/part21/irm_21-002-003r | 2026-12-10 |
| IRS, Understanding your CP59 notice (page reviewed 04-Dec-2026), read for the already-filed and Form 15103 answers | https://www.irs.gov/individuals/understanding-your-cp59-notice | 2026-12-10 |
| Form 15103 (June 2017), Form 1040 Return Delinquency, read in full (both pages) | https://www.irs.gov/pub/irs-pdf/f15103.pdf | 2026-12-10 |
| Instructions for Form 9465 (Rev. December 2026), read for plan types and the filed-returns condition | https://www.irs.gov/pub/irs-pdf/i9465.pdf | 2026-12-10 |
| IRM 5.14.1.4.2, Compliance and Installment Agreements (effective 07-20-2026) | https://www.irs.gov/irm/part5/irm_05-014-001r | 2026-12-10 |
| IRM 5.19.1 (effective 02-03-2026): 5.19.1.4.4.1 full compliance check, 5.19.1.6.4.7 pending IA criteria, 5.19.1.6.4.7.2.1 solely to delay, Letter 2272-C references | https://www.irs.gov/irm/part5/irm_05-019-001r | 2026-12-10 |
| IRM 21.5.6.4.2, -A freeze, read for the internal CP 36 duplicate filing notice | https://www.irs.gov/irm/part21/irm_21-005-006r | 2026-12-10 |
| IRM 13.1.7.4, TAS acceptance for original paper returns (effective 03-09-2026) | https://www.irs.gov/irm/part13/irm_13-001-007 | 2026-12-10 |
| Publication 17 (2025), part 1 chapter 1, read for "Don't file more than one original return for the same year" | https://www.irs.gov/pub/irs-pdf/p17.pdf | 2026-12-10 |
| IRS, Processing status for tax forms (page reviewed 07-Dec-2026), read for the Form 1040 months being processed | https://www.irs.gov/help/processing-status-for-tax-forms | 2026-12-10 |
| IRS, Transcript availability, read for paper-return waiting times | https://www.irs.gov/individuals/transcript-availability | 2026-12-10 |
| Document 6209, Section 8A (2023 edition), read for TC 150, 670, 976 | https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf | 2026-12-10 |
| 26 USC section 7502(a) and (c), read for timely mailing and registered or certified mail | https://uscode.house.gov/us/usc/t26/s7502/ | 2026-12-10 |
| Treas. Reg. section 301.7502-1(c)(2) and (e)(2), read for certified mail postmark and prima facie delivery | https://www.ecfr.gov/current/title-26/section-301.7502-1 | 2026-12-10 |
| Circular 230 section 10.37, read for the written advice standard | https://www.ecfr.gov/current/title-31/section-10.37 | 2026-12-10 |

Not yet confirmed: no IRS page read here says how a signed copy sent with Form 15103 is routed internally or guarantees it will not post as a duplicate; marking it as a copy is a precaution, not an IRS-stated rule. The IRS letter title for 2272-C was read in IRM 5.19.1; no public IRS page describing Letter 2272-C to taxpayers was found. Whether certified mail bought through an online mailing service yields a USPS-postmarked sender's receipt that meets Treas. Reg. 301.7502-1(c)(2) depends on the service and was not checked.
