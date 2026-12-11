---
name: us-taxpayer-advocate-service-form-911
description: When and how to ask the US Taxpayer Advocate Service (TAS) for help with an IRS problem using Form 911. Covers the nine TAS case criteria in IRM 13.1.7 (economic burden, delays of more than 30 days, a missed IRS promised date, a failed system or procedure, best interest, public policy), the exceptions that keep TAS from taking routine processing delays, the special test for unprocessed paper returns (six months since mailing with no IRS record, or 60 days since the IRS received the return), how to submit Form 911 (email, fax, mail, overseas fax), one form for several tax years, no duplicate Form 911s, the 30-day "No Response" follow-up and what Form 911 does not suspend. Trigger on "Taxpayer Advocate", "TAS", "Form 911", "IRS hardship refund", "IRS ignoring me", "refund delayed months", "economic burden IRS". Federal only, 2026 procedure.
version: "0.1"
jurisdiction: US
category: federal
domain: tax
tax_year: 2026
tax_year_notes: "Form 911 (Rev. 6-2026) and IRM 13.1.7 effective 9 March 2026, read December 2026."
last_updated: 2026-12-10
tier: 2
type: filing-howto
---

# Taxpayer Advocate Service and Form 911 (US federal) v0.1

> **General reference only.** This skill is general tax reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction. [Circular 230 section 10.37](https://www.ecfr.gov/current/title-31/section-10.37): apply these rules to the taxpayer's actual facts; TAS acceptance is decided by TAS, not by this skill.

**Answer first.** TAS is an independent office inside the IRS that takes a case when an IRS problem is causing **economic burden** (criteria 1 to 4), when the IRS has **delayed more than 30 days beyond its normal time**, **missed a date it promised**, or a **system or procedure failed** (criteria 5 to 7), or on best-interest and public-policy grounds (criteria 8 and 9). Routine return-processing delays alone (criteria 5 to 7) are generally **not** accepted. For a **paper return** with economic burden (or on best-interest grounds), TAS takes the case once the IRS shows the return as received **and 60 days have passed** since receipt; if the IRS has no record of it **six months after mailing**, TAS will tell the taxpayer to refile with proof of mailing. Submit **one** Form 911 listing every affected year, signed by both spouses for a joint return; if nothing happens within **30 days**, email TAS with the subject **"No Response"**. Form 911 does not extend the taxpayer's own deadlines (a Tax Court petition, a CDP request); under 26 USC 7811(d) it does suspend the IRS's limitation period for the action it covers while the application is pending.

Companion skills: `us-irs-account-transcript-reading` (to see what the IRS has posted), `us-paper-return-not-posted-and-nonfiler-notices` (refile or wait) and `us-irs-collections-and-controversy` (deadlines that Form 911 does not suspend).

## Scope and who this is for

Procedure: as published in 2026 (Form 911 Rev. 6-2026, IRM 13.1.7 effective 9 March 2026).

In scope: an individual or business taxpayer, or a representative with Form 2848, asking TAS for help (a Form 8821 designee can receive information but cannot represent the taxpayer) with a federal tax problem the IRS has not resolved. Out of scope: a dispute about the amount of tax (TAS does not decide the merits), a Tax Court petition or Collection Due Process request (Form 911 does not replace or extend them), constitutional or frivolous arguments (TAS will not accept them), and state tax agencies.

## Ask the client first

1. **What the IRS problem is and what it is causing**: lost income, inability to pay basic living expenses, an imminent levy or other adverse action, significant costs (including professional fees). Economic burden needs facts, not only frustration. [IRM 13.1.7.3.1](https://www.irs.gov/irm/part13/irm_13-001-007)
2. **What the IRS has already been asked and when**: first contact date, every call, letter and fax, any date the IRS promised. Form 911 line 12a asks for the first contact date when the delay is over 30 days. [Form 911 instructions, line 12a](https://www.irs.gov/pub/irs-pdf/f911.pdf)
3. **For a return-processing problem**: e-file or paper, original or amended, the mailing date and proof of mailing, and whether the IRS shows the return as received (and on what date). For an unposted original return the received date is on internal IRS records that TAS checks, not on the taxpayer's account transcript; for an amended return it is the TC 971 AC 120 date. [IRM 13.1.7.4](https://www.irs.gov/irm/part13/irm_13-001-007)
4. **Every tax form and year involved** (line 10 and line 11 of Form 911).
5. **Joint or separate**: on a joint request both spouses sign; a business request is signed by an authorized officer with their title (line 13b); a Form 2848 representative completes and signs Section II.A and attaches the Form 2848. A Form 8821 designee listed in Section II.B cannot advocate for the taxpayer, so the taxpayer signs Section I. [Form 911 instructions, lines 13-14 and Section II](https://www.irs.gov/pub/irs-pdf/f911.pdf)
6. **Any open deadline** (notice of deficiency, CDP hearing request, CP2000 response): calendar it separately; Form 911 does not suspend it.

## The method, step by step

### Rates, bands and thresholds

| Item | Rule | Tax year | Source |
| --- | --- | --- | --- |
| Criteria 1 to 4, economic burden | Economic harm now or about to happen; immediate threat of adverse action; significant costs (including professional fees) without relief; irreparable injury or long-term adverse impact | 2026 procedure | [IRM 13.1.7.3.1](https://www.irs.gov/irm/part13/irm_13-001-007) |
| Criterion 5, delay | More than 30 days beyond the normal response time for the action (normal times are in Exhibit 13.1.7-1; the example in IRM 13.1.7.4 uses about six weeks for a paper Form 1040); where there is no normal time, more than 30 days after the first request for IRS help. Delay caused by the taxpayer not responding does not count | 2026 procedure | [IRM 13.1.7.3.2(1), 13.1.7.4](https://www.irs.gov/irm/part13/irm_13-001-007) |
| Criterion 6, missed promise | No response or resolution by the date the IRS promised | 2026 procedure | [IRM 13.1.7.3.2(2)](https://www.irs.gov/irm/part13/irm_13-001-007) |
| Criterion 7, system failure | A system or procedure failed to operate as intended or failed to resolve the problem | 2026 procedure | [IRM 13.1.7.3.2(3)](https://www.irs.gov/irm/part13/irm_13-001-007) |
| Criteria 8 and 9 | Equity or rights concerns in how the law is administered; National Taxpayer Advocate public-policy determination | 2026 procedure | [IRM 13.1.7.3.3, 13.1.7.3.4](https://www.irs.gov/irm/part13/irm_13-001-007) |
| Exceptions, criteria 5 to 7 | Generally not accepted for processing of original returns, error resolution and rejects, unpostables, amended returns, injured spouse claims and identity theft, unless referred by a Congressional office or the processing would resolve another open issue (for example an open collection action the refund would pay) | 2026 procedure | [IRM 13.1.7.4](https://www.irs.gov/irm/part13/irm_13-001-007) |
| Original or amended paper return with economic burden or best interest (criteria 1 to 4 or 8), IRS records show it received | Case accepted if 60 days or more since the IRS received the return; under 60 days, TAS asks the taxpayer to keep waiting | 2026 procedure | [IRM 13.1.7.4](https://www.irs.gov/irm/part13/irm_13-001-007) |
| Paper return with economic burden or best interest, no IRS record | More than six months since mailing: TAS recommends refiling and keeping proof of mailing. Six months or less: keep waiting and contact TAS again after six months | 2026 procedure | [IRM 13.1.7.4](https://www.irs.gov/irm/part13/irm_13-001-007) |
| Original or amended e-filed return with economic burden or best interest | Case created, subject to the exclusions in the next row | 2026 procedure | [IRM 13.1.7.4](https://www.irs.gov/irm/part13/irm_13-001-007) |
| Other 2026 exclusions (non-Congressional requests) | TAS does not accept a case where the refund is frozen by an unreversed TC 810 with an -E freeze and responsibility code 4 (and, through 14 April 2026, codes 6 or 7) for potential refund-scheme review; a current-year refund held by the pre-refund wage verification (RIVO) filters from 1 January to 31 October; or a 2026-filed refund return held because direct deposit details were missing or rejected (1- freeze, or P- freeze with a CP53E) where the taxpayer wants a paper check | 2026 procedure | [IRM 13.1.7.4](https://www.irs.gov/irm/part13/irm_13-001-007) |
| Follow-up | No response within 30 days of submitting Form 911 (by any channel): email TAS with the subject "No Response". Do not submit multiple Form 911s for the same issue | Form 911 (Rev. 6-2026) | [Form 911, What happens next](https://www.irs.gov/pub/irs-pdf/f911.pdf) |

### Step 1: check the IRS normal time has passed and the IRS has been asked

TAS is for problems the IRS has not resolved through normal channels. Use the normal processing time (paper Form 1040 refund return: six weeks) and the transcript before calling the delay a TAS case. [IRM 21.4.1.4](https://www.irs.gov/irm/part21/irm_21-004-001r), [TAS contact page](https://www.taxpayeradvocate.irs.gov/contact-us/)

### Step 2: pick the criteria and gather proof

Name the criteria the facts meet. For economic burden, attach evidence of the harm (bills, notices of adverse action, estimates). For a missed promise, attach the IRS letter that gave the date. For a processing delay, attach proof of mailing or e-file acceptance and the transcript. TAS asks for any documentation that may help resolve the issue. [Form 911, Important things you should know](https://www.irs.gov/pub/irs-pdf/f911.pdf)

### Step 3: complete Form 911 (Rev. 6-2026)

| Line | Enter | Source |
| --- | --- | --- |
| 1a to 3d | Name and TIN as on the return; spouse if the request concerns a joint return; current address (state or foreign country) | [Form 911 instructions](https://www.irs.gov/pub/irs-pdf/f911.pdf) |
| 4 to 7b | Phone, email (giving it consents to encrypted email), fax, preferred update method, voicemail consent | same |
| 8 | For an entity, the individual to contact when no third party is listed in Section II | same |
| 9 | Preferred language, interpreter, TTY/TDD or other communication needs | same |
| 10 | The form number (for example 1040) | same |
| 11 | Every tax year or period the problem covers; one form can list several years | same |
| 12a | The problem, what the IRS has and has not done, and the date of first IRS contact if the delay exceeds 30 days | same |
| 12b | The specific relief requested, with documents | same |
| 13a to 14b | Signatures and dates; both spouses for a joint request; a business's authorized officer adds a title on 13b | same |
| Section II | A: Form 2848 representative's details, CAF number and signature, with a copy of the Form 2848; the taxpayer need not sign if the authorized representative submits. B: Form 8821 designee, who may receive information but cannot represent the taxpayer | same |

### Step 4: submit by one channel

| Channel | Address | Source |
| --- | --- | --- |
| Email | tas.form.911.request.for.assistance@irs.gov (not encrypted; TAS does not reply to the email itself and contacts the taxpayer by phone or letter) | [Form 911, How to send this form](https://www.irs.gov/pub/irs-pdf/f911.pdf), [TAS contact page](https://www.taxpayeradvocate.irs.gov/contact-us/) |
| Fax (US) | (855) 828-2723 | same |
| Fax (overseas) | 1 (304) 707-9793, not toll-free; or the email above | [Form 911, How to send this form](https://www.irs.gov/pub/irs-pdf/f911.pdf) |
| Mail | Taxpayer Advocate Service, Stop MS 11-G, Florence, KY 41042 (street number: see "Not yet confirmed") | [Form 911, How to send this form](https://www.irs.gov/pub/irs-pdf/f911.pdf), [TAS contact page](https://www.taxpayeradvocate.irs.gov/contact-us/) |
| Phone | 1-877-777-4778 connects to an advocate who can help start a case | [TAS contact page](https://www.taxpayeradvocate.irs.gov/contact-us/) |

Keep the sent email or fax confirmation. Use one channel and one form per issue.

### Step 5: what happens after

TAS says the taxpayer should hear from an assigned case advocate within 30 days of submitting Form 911. If more than 30 days have passed with no response, email the same address with the subject "No Response"; if a case is open and more than 30 days have passed, the TAS page directs the taxpayer to the local TAS office. Do not send a second Form 911 for the same issue: the form says this may cause delays. Form 911 does not suspend any period for the taxpayer to act, such as petitioning the Tax Court or requesting a CDP hearing. Separately, 26 USC 7811(d) suspends the running of the IRS's limitation period for the action covered from the date of the application until the National Taxpayer Advocate decides it, plus any period set in a Taxpayer Assistance Order. [Form 911](https://www.irs.gov/pub/irs-pdf/f911.pdf), [TAS contact page](https://www.taxpayeradvocate.irs.gov/contact-us/), [26 USC 7811(d)](https://uscode.house.gov/us/usc/t26/s7811/)

## Boundary and exception table

| Situation | Action |
| --- | --- |
| Paper refund return, 10 weeks since mailing, no hardship | Criterion 5 may be met, but TAS generally will not take an original-return processing delay on that ground alone; wait and use the IRS refund channels |
| Same facts plus an open collection action the refund would pay | TAS may accept: processing the return would resolve another open issue |
| Paper return, economic burden, IRS records show received 45 days ago | TAS asks the taxpayer to wait until 60 days after receipt |
| Paper return, economic burden, no IRS record, seven months since mailing | TAS recommends refiling with proof of mailing; see `us-paper-return-not-posted-and-nonfiler-notices` |
| IRS letter promised a reply by a date that has passed | Criterion 6; attach the letter |
| Notice of deficiency or CDP deadline running | File the petition or hearing request on time; Form 911 does not extend it |
| Argument that tax is unconstitutional or voluntary | TAS will not accept it; a frivolous Form 911 can draw a USD 5,000 penalty ([26 USC 6702(b)](https://uscode.house.gov/us/usc/t26/s6702/), [Form 911](https://www.irs.gov/pub/irs-pdf/f911.pdf)) |

## Worked cases

**Case 1: a paper return with hardship, received by the IRS.** A refund return was mailed on day 0. The account transcript shows no TC 150 yet, but the IRS confirms by phone that its records show the return received on day 12. The taxpayer cannot pay rent without the refund (economic burden, criterion 1). On day 87 the taxpayer asks whether to submit Form 911. Days since receipt = 87 - 12 = 75, which is at least 60, so TAS case acceptance applies; days since mailing = 87, under six months, which matters only if the IRS had no record. The taxpayer submits one Form 911 by email listing the tax year on line 11, with the rent notice and transcript attached. If TAS has not responded by day 87 + 30 = 117, the taxpayer emails "No Response". [IRM 13.1.7.4](https://www.irs.gov/irm/part13/irm_13-001-007), [Form 911](https://www.irs.gov/pub/irs-pdf/f911.pdf)

```oa-check
name: Paper return received by IRS, TAS 60-day test and follow-up day
inputs:
  received_day: 12
  today_day: 87
  acceptance_wait_days: 60
  followup_wait_days: 30
steps:
  - days_since_received: today_day - received_day
  - days_beyond_wait: days_since_received - acceptance_wait_days
  - no_response_email_day: today_day + followup_wait_days
expected:
  days_since_received: 75.00
  days_beyond_wait: 15.00
  no_response_email_day: 117.00
```

## When to refuse or refer

Refer to a qualified practitioner (and do not rely on TAS alone) when a statutory deadline is running, when the problem is a disputed liability that needs an appeal or a petition, or when there are identity theft, fraud or criminal issues. Do not draft a Form 911 that overstates hardship: the form is signed and TAS may ask for proof.

## Filing and payment

Form 911 is free. Submit it by email, fax or mail as in Step 4. Nothing is paid to TAS. Any tax owed is paid to the IRS through the usual channels; a TAS case does not stop penalties and interest from accruing.

## Completion checklist

- [ ] IRS normal processing time passed and the IRS contacted first (dates recorded).
- [ ] Criteria identified, with evidence attached.
- [ ] For a paper return: IRS received date (from the IRS, not the account transcript), or months since mailing, checked against IRM 13.1.7.4.
- [ ] One Form 911, every affected year on line 11, signed by both spouses if joint.
- [ ] Submission confirmation kept; 30-day follow-up date calendared.
- [ ] Every statutory deadline calendared separately.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| IRM 13.1.7, TAS Case Criteria (effective 03-09-2026): 13.1.7.3.1 to 13.1.7.3.4 criteria 1 to 9, 13.1.7.4 exceptions and the original or amended return acceptance table | https://www.irs.gov/irm/part13/irm_13-001-007 | 2026-12-10 |
| Form 911 (Rev. 6-2026) and its instructions, pages 1 to 4: how to send, what happens next, line instructions, Section II | https://www.irs.gov/pub/irs-pdf/f911.pdf | 2026-12-10 |
| Taxpayer Advocate Service, Contact us (phone, email, fax, mail, 30-day response) | https://www.taxpayeradvocate.irs.gov/contact-us/ | 2026-12-10 |
| IRM 21.4.1.4, normal processing times for refund returns | https://www.irs.gov/irm/part21/irm_21-004-001r | 2026-12-10 |
| 26 USC section 7811(d), read for suspension of the limitation period while an application is pending | https://uscode.house.gov/us/usc/t26/s7811/ | 2026-12-10 |
| 26 USC section 6702(b), read for the USD 5,000 penalty on a specified frivolous submission | https://uscode.house.gov/us/usc/t26/s6702/ | 2026-12-10 |
| Circular 230 section 10.37, read for the written advice standard | https://www.ecfr.gov/current/title-31/section-10.37 | 2026-12-10 |

Not yet confirmed: the TAS mailing street number differs between Form 911 (Rev. 6-2026), which reads "7940 Kentucky Dr", and the TAS contact page, which reads "7490 Kentucky Dr."; both give Stop MS 11-G, Florence, KY 41042. Prefer email or fax, or confirm the address with TAS before mailing. Whether sending further documents to IRS processing units while a TAS case is open slows the case is reported in practice but is not stated in the IRM or form read here; route new documents through the assigned advocate.
