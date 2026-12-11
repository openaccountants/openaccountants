---
name: us-irs-account-transcript-reading
description: Read a US IRS individual account transcript or record of account (Form 1040 series) and say where a return and its refund or balance stand. Explains which transcript to pull, the transaction codes that matter (TC 150 return posted, 290/291 adjustments, 420/421 examination, 570/571 hold and release, 766/768 credits, 806 withholding, 810/811 refund freeze, 846 refund issued, 898 offset, 971 with action codes, 976/977 duplicate and amended returns), posting cycle dates, a module with no TC 150, and what each pattern means and what to do next. Cites IRM 21.2.3, IRM 21.4.1 and Document 6209. Trigger on "IRS transcript", "account transcript", "record of account", "TC 150", "TC 846", "TC 570", "TC 971", "cycle code", "no record of return filed", "has my paper return posted". Federal only, tax year 2026 procedure.
version: "0.1"
jurisdiction: US
category: federal
domain: tax
tax_year: 2026
tax_year_notes: "IRS transcript procedure as published in 2026 (IRM 21.2.3 and 21.4.1 effective 1 October 2026; Document 6209 Sections 8A and 8C, 2023 editions). Applies to transcripts for any tax year read in 2026."
last_updated: 2026-12-10
tier: 2
type: situation-rules
---

# Reading an IRS account transcript (US federal, individual) v0.1

> **General reference only.** This skill is general tax reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction. [Circular 230 section 10.37](https://www.ecfr.gov/current/title-31/section-10.37): apply these rules to the taxpayer's actual transcript and facts; a transcript reading is not a written opinion.

**Answer first.** Pull the **tax account transcript** (or the **record of account**, which adds the return lines) for the year in question. Look for **TC 150**: if it is there, the return has posted and its cycle date tells you when; if it is not, the IRS has not posted an original return for that year yet, whatever was mailed. Then read the rest in date order: credits (806 withholding, 766/768 refundable credits, 610/670 payments), changes (290/291, 300), holds (570, 810, 420) and their releases (571, 811, 421), and the outcome (846 refund issued, 898 offset, 196 interest, 166/276 penalties). An open hold with no release explains a missing refund; a 971 shows a notice or action, with a short explanation printed beside it (the numeric action code is on internal IRS records, not the taxpayer's transcript).

This skill is a companion to `us-irs-collections-and-controversy` (bills, levies, payment plans, penalty relief), `us-irs-notices-cp2000-and-letters` (CP2000 and identity verification) and `us-paper-return-not-posted-and-nonfiler-notices` (what to do when a mailed return has not posted). It reads the account; it does not decide a dispute.

## Scope and who this is for

Procedure: as published in 2026; it applies to transcripts for any tax year read in 2026.

In scope: an individual (IMF, Form 1040 series) account transcript, record of account and wage and income transcript, read by the taxpayer or a practitioner with Form 2848 or Form 8821 authority. Out of scope: business (BMF) transcripts beyond the notes below, the IRS's internal command codes (IMFOLT, TXMOD, TRDBV), which only employees see, and computing the collection statute expiration date (see `us-irs-collections-and-controversy`).

| Transcript | What it shows | When to pull it | Source |
| --- | --- | --- | --- |
| Tax account transcript | Master File transactions with a code and short explanation, payments, refunds, penalties, interest, balance with accruals, AGI, taxable income, refundable credits allowed, the **return received date** | Account history, refund history, extension check, answering a notice | [IRM 21.2.3.2.2](https://www.irs.gov/irm/part21/irm_21-002-003r) |
| Record of account | The tax account transcript plus the tax return transcript | Changes after the original return posted (amendments, later payments) | [IRM 21.2.3.2.3](https://www.irs.gov/irm/part21/irm_21-002-003r) |
| Tax return transcript | The return as originally processed; it does not show later adjustments | Return line amounts | [IRM 21.2.3.2.1, 21.2.3.2.3](https://www.irs.gov/irm/part21/irm_21-002-003r) |
| Wage and income transcript | Information returns filed with the IRS (W-2, 1098, 1099, 5498); no state or local withholding | Matching income before filing or answering a notice | [IRM 21.2.3.2.4](https://www.irs.gov/irm/part21/irm_21-002-003r) |
| Verification of non-filing letter | Says whether a return has posted, not whether one was required | Third-party proof only; not a filing-status check | [IRM 21.2.3.2.5](https://www.irs.gov/irm/part21/irm_21-002-003r) |

## Ask the client first

1. **Which tax year and which transcript**, and the date it was pulled. Pending transactions (payment transfers, adjustments, address changes) do not appear until fully processed. [IRM 21.2.3.5.2](https://www.irs.gov/irm/part21/irm_21-002-003r)
2. **How and when the return was filed**: e-file acceptance date, or paper mailing date with proof of mailing and any delivery confirmation; original or amended.
3. **Whether a refund or a balance was expected**, and the amounts the return showed (withholding, refundable credits, payments).
4. **Every IRS notice or letter received for that year**, with its notice number and date, so each TC 971 can be matched to a letter.
5. **Joint or separate account.** A joint-return account sits under the primary taxpayer's SSN; estimated payments made under the secondary SSN may not appear there. [IRM 21.2.3.5.7](https://www.irs.gov/irm/part21/irm_21-002-003r)
6. **Any other federal or state debt** that could be offset against a refund.

## The method, step by step

### Rates, bands and thresholds

| Item | Value or rule | Tax year | Source |
| --- | --- | --- | --- |
| Online account transcript availability | Tax account and wage and income: current and nine prior years; tax return, record of account and verification of non-filing: current and three prior years | 2026 procedure | [IRM 21.2.3.3.2](https://www.irs.gov/irm/part21/irm_21-002-003r) |
| Get Transcript by Mail and phone (IVR, 800-908-9946) delivery | Tax return and tax account transcripts only, current and three prior years, in English; mailed to the address of record in 5 to 10 calendar days; the same type and year cannot be reordered for two weeks | 2026 procedure | [IRM 21.2.3.3.3, 21.2.3.3.4](https://www.irs.gov/irm/part21/irm_21-002-003r) |
| When a current-year transcript exists after filing | E-file: allow 2 to 3 weeks; paper: allow 6 to 8 weeks after mailing (refund or zero-balance returns filed by the April due date) | Current-year Form 1040 | [IRS transcript availability](https://www.irs.gov/individuals/transcript-availability) |
| Normal processing time before refund research | Paper Form 1040 refund return: 6 weeks if requesting direct deposit; e-file: 3 weeks (research after day 21) if requesting direct deposit. Both take longer with corrections, extra review or a paper refund check | 2026 procedure | [IRM 21.4.1.4](https://www.irs.gov/irm/part21/irm_21-004-001r) |
| Posting cycle date format | YYYYCCDD: year, cycle number, day digit. CADE 2 accounts (some of which are processed weekly) use 01 Friday, 02 Monday, 03 Tuesday, 04 Wednesday, 05 Thursday; 08 or blank means a legacy (non-CADE) IMF account | 2026 procedure | [IRM 21.4.1.4.2](https://www.irs.gov/irm/part21/irm_21-004-001r) |

### Step 1: is there a TC 150?

| Code | Meaning | What to do | Source |
| --- | --- | --- | --- |
| TC 150 | Return filed and tax liability assessed from the original return; it establishes the tax module | The return has posted. Compare its amount to the return's total tax. Its date and cycle say when it posted; the separate **return received date** says when the IRS received it | [Document 6209, Section 8A, TC 150](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf), [IRM 21.2.3.2.2](https://www.irs.gov/irm/part21/irm_21-002-003r) |
| No TC 150, and no account module for the year | No original return has posted. The online wage and income transcript says "No record of return filed" for the current year until information populates | Do not conclude the return was never received. Go to `us-paper-return-not-posted-and-nonfiler-notices` | [IRM 21.2.3.3.2](https://www.irs.gov/irm/part21/irm_21-002-003r), [IRS transcript FAQs](https://www.irs.gov/individuals/transcript-services-for-individuals-faqs) |
| TC 460 | Extension of time to file posted (Form 4868 or Form 2350) | Confirms the extension; it is not a return and not a payment | [Document 6209, Section 8A, TC 460](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 610, TC 670 | Payment with the return; later payment. A TC 670 before the return posts is a prepayment on the account | Credit them against the balance | [Document 6209, Section 8A, TC 610, 670](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 976 | Duplicate return posted. For individual accounts the module is frozen from offset and refund until an examination (TC 30X) or tax adjustment (TC 29X) posts. The CP 36 it generates is an internal duplicate-filing notice routed to IRS Accounts Management, not a letter to the taxpayer | A second original sent for the same year can freeze the account. Expect a manual resolution, not an automatic refund | [Document 6209, Section 8A, TC 976](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf), [IRM 21.5.6.4.2](https://www.irs.gov/irm/part21/irm_21-005-006r) |
| TC 977 | Amended return posted (Condition Code G or a Form 1040-X). Any amount shown with it is a remittance, not a change in liability | The amendment is on the account; look for the 290/291 that processes it | [Document 6209, Section 8A, TC 977](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |

### Step 2: credits that make up the refund

| Code | Meaning | Source |
| --- | --- | --- |
| TC 806 | Credit for withheld taxes and excess FICA claimed on the return | [Document 6209, Section 8A, TC 806](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 766 | Refundable credit allowed (other than estimated tax or excess FICA). With an offset trace number it instead reverses a TC 898 offset | [Document 6209, Section 8A, TC 766](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 768 | Earned income credit generated from the return | [Document 6209, Section 8A, TC 768](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |

### Step 3: changes, holds and their releases

| Code | Meaning | Released or reversed by | Source |
| --- | --- | --- | --- |
| TC 290 | Additional tax assessed by adjustment to a module that already has a TC 150; may generate interest (TC 196). Posting a 290 (including one for zero) releases several freezes, among them the duplicate-return freeze (-A), the -K refund hold and the 570 hold (-R); it does not release a TC 810 refund freeze | Not a hold; check the related notice | [Document 6209, Section 8A, TC 290](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 291 | Abatement of prior tax assessment (reduces a 150, 290 or 300) | Not a hold | [same](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 300 | Additional tax assessed by Examination or Appeals | Not a hold; examination closing | [same](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 420 | Return referred to Examination or Appeals | TC 421 (generated when the exam closes with certain disposal codes) | [same](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 570 | Additional liability pending or credit hold: freezes the module from refunding or offsetting credit out | TC 571 or TC 572; a TC 29X or 30X adjustment can also release it | [same](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 810 | Refund freeze on the module (refunds, offsets and credit elect) | TC 811 | [same](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 971 | Miscellaneous transaction. The taxpayer's transcript prints a short explanation (for example "Notice issued"); internal IRS records carry the action code that says what was done. Examples: AC 010 amended return or claim sent to Accounts Management; AC 043 pending installment agreement; AC 063 installment agreement; AC 069 due process notice issued; AC 141 substitute-for-return (ASFR) return generated (any tax is assessed separately); AC 275 timely Collection Due Process request received | TC 972 reverses the action codes designated for it (among those listed, 043, 063, 069, 141 and 275) | [Document 6209, Section 8A, TC 971](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf), [Document 6209, Section 8C, TC 971 action codes](https://www.irs.gov/pub/irs-6209/section_8c_2023_redacted.pdf) |

### Step 4: the outcome

| Code | Meaning | Source |
| --- | --- | --- |
| TC 846 | Refund of overpayment (plus any interest) issued | [Document 6209, Section 8A, TC 846](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 898 | Treasury Offset Program offset by the Bureau of the Fiscal Service; posts with the date of the refund it came from and reduces that refund. Reversed by TC 766 or TC 899 with the same offset trace number | [Document 6209, Section 8A, TC 898](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 840, TC 841 | Manual refund issued; cancelled refund check credited back (the module freezes) | [Document 6209, Section 8A, TC 840, 841](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |
| TC 166, TC 276, TC 176, TC 196 | Failure-to-file penalty, failure-to-pay penalty, estimated tax penalty, interest assessed | [Document 6209, Section 8A](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf) |

### Step 5: reconcile the balance

Treat debits (150, 290, 300, 166, 176, 196, 276, 846, 840) as increasing the balance and credits (806, 766, 768, 610, 670, 291, 841) as reducing it. Leave out TC 898 and 899: they carry memo amounts, and the 846 already debits the full refund. The sum should equal the balance shown, before accruals. If it does not, a pending transaction is missing or a figure was misread.

### Step 6: date the events separately

Record four dates and never merge them: the **mailing (postmark) date**, the **delivery date** from the carrier, the **return received date** on the transcript, and the **TC 150 posting date and cycle**. Timely mailing counts as timely filing for a return postmarked on or before its due date (including extensions). A late return is generally filed when received, except that a late original return claiming a refund, postmarked within three years (plus extensions) of when the tax was paid and delivered after that period, is treated as filed on its postmark date. [26 USC 7502(a)](https://uscode.house.gov/us/usc/t26/s7502/), [Treas. Reg. 301.7502-1(f)](https://www.ecfr.gov/current/title-26/section-301.7502-1)

## Boundary and exception table

| Pattern on the transcript | Reading | Action |
| --- | --- | --- |
| TC 150 and TC 846, no holds | Return posted and refund issued | Match the 846 amount; the deposit date can differ from the transcript date |
| TC 150, TC 846 and TC 898 on the same date | Refund issued but part or all went to another federal or state debt | The amount received is 846 minus 898; the offset notice comes from the Bureau of the Fiscal Service |
| TC 150 with an unreleased TC 570 | Refund held for review | Wait for a letter; a 571 releases it. Respond to any letter by its date |
| TC 150 with an unreleased TC 810 | Refund freeze | Do not refile. Wait for the letter that explains it |
| TC 420 with no 421 | Return is with Examination or Appeals | Expect examination correspondence; see `us-irs-collections-and-controversy` |
| TC 976 | A duplicate return posted and froze the module | Do not send more copies; Accounts Management works the internal CP 36. Reply only to a letter the IRS actually sends |
| TC 971 with a substitute-for-return explanation (AC 141 internally) | IRS built a substitute-for-return | File the actual return; see `us-irs-collections-and-controversy` |
| No module, or no TC 150 | Return not posted | See `us-paper-return-not-posted-and-nonfiler-notices`; a missing TC 150 is not proof of non-receipt |
| Joint return, payments missing | Payments may sit under the other spouse's SSN | Ask the IRS to transfer them; do not assume they were lost |

## Worked cases

**Case 1: refund with an offset.** A 2025 Form 1040 shows total tax USD 4,000 and withholding USD 6,500. The account transcript shows TC 150 USD 4,000, TC 806 USD 6,500, TC 846 USD 2,500 and TC 898 USD 400 on the same date. The return posted and the refund issued; USD 400 went to another debt, so USD 2,100 should arrive. The module balance is zero. [Document 6209, Section 8A](https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf)

```oa-check
name: Refund with a Treasury offset, module balance and amount received
inputs:
  tc150_tax: 4000
  tc806_withholding: 6500
  tc846_refund: 2500
  tc898_offset: 400
steps:
  - debits: tc150_tax + tc846_refund
  - credits: tc806_withholding
  - module_balance: debits - credits
  - amount_received: tc846_refund - tc898_offset
expected:
  debits: 6500.00
  credits: 6500.00
  module_balance: 0.00
  amount_received: 2100.00
```

**Case 2: a later adjustment turns a refund into a balance due.** Transcript: TC 150 USD 4,000; TC 806 USD 5,000; TC 766 USD 2,000; TC 846 USD 3,000 refund issued; then TC 971 (notice issued), TC 290 USD 1,500 and TC 196 interest USD 60. The original refund was correct on the return as filed; the 290 assessed more tax afterwards, so USD 1,560 is now owed before further accruals. Find the notice that matches the 971 and 290 and decide whether to agree or dispute it (`us-irs-collections-and-controversy`). Do not treat the balance as an error until the notice is read.

```oa-check
name: Refund issued, then additional assessment with interest
inputs:
  tc150_tax: 4000
  tc806_withholding: 5000
  tc766_credit: 2000
  tc846_refund: 3000
  tc290_additional_tax: 1500
  tc196_interest: 60
steps:
  - debits: tc150_tax + tc846_refund + tc290_additional_tax + tc196_interest
  - credits: tc806_withholding + tc766_credit
  - balance_due: debits - credits
expected:
  debits: 8560.00
  credits: 7000.00
  balance_due: 1560.00
```

## When to refuse or refer

Refer to a qualified practitioner when the transcript shows an open examination (TC 420), a substitute-for-return (TC 971 AC 141), identity theft indicators or a letter about identity verification, a criminal or frivolous-return freeze, or a balance you cannot reconcile after Step 5. Do not state a refund date the IRS has not given, and do not read an internal freeze code the taxpayer's transcript does not show.

## Filing and payment

Taxpayers get transcripts through the Individual Online Account, Get Transcript by Mail, the automated phone line or Form 4506-T; transcripts are not faxed. [IRM 21.2.3.3, 21.2.3.5.3](https://www.irs.gov/irm/part21/irm_21-002-003r) A practitioner needs Form 2848 or Form 8821 on file.

## Completion checklist

- [ ] Right transcript type and year pulled; pull date recorded.
- [ ] TC 150 present or absent, with its date, cycle and the return received date.
- [ ] Every hold (570, 810, 420) matched to its release or still open.
- [ ] Every 971 matched to a notice or IRS action by date and explanation.
- [ ] Balance reconciled from debits and credits.
- [ ] Mailing, delivery, received and posting dates kept separate.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| IRM 21.2.3, Transcripts (effective 10-01-2026): 21.2.3.2.1 to 21.2.3.2.5 transcript types, 21.2.3.3.2 to 21.2.3.3.4 availability and channels, 21.2.3.5.2 to 21.2.3.5.3 selection and delivery | https://www.irs.gov/irm/part21/irm_21-002-003r | 2026-12-10 |
| IRM 21.4.1, Refund Research (effective 10-01-2026): 21.4.1.4 processing time table, 21.4.1.4.2 cycle date format | https://www.irs.gov/irm/part21/irm_21-004-001r | 2026-12-10 |
| Document 6209, Section 8A, Master File transaction codes (2023 edition, redacted): entries for TC 150, 166, 176, 196, 276, 290, 291, 300, 420, 421, 460, 570, 571, 610, 670, 766, 768, 806, 810, 811, 840, 841, 846, 898, 971, 972, 976, 977 | https://www.irs.gov/pub/irs-6209/section_8a_2023_redacted.pdf | 2026-12-10 |
| Document 6209, Section 8C, TC 971 action codes (2023 edition, redacted): action codes 010, 043, 063, 069, 141, 275 | https://www.irs.gov/pub/irs-6209/section_8c_2023_redacted.pdf | 2026-12-10 |
| IRM 21.5.6.4.2, -A freeze, read for the internal CP 36 duplicate filing notice | https://www.irs.gov/irm/part21/irm_21-005-006r | 2026-12-10 |
| IRS, Transcript availability, read for current-year waiting times | https://www.irs.gov/individuals/transcript-availability | 2026-12-10 |
| IRS, Transcript services for individuals FAQs, read for the "No record of return filed" answer | https://www.irs.gov/individuals/transcript-services-for-individuals-faqs | 2026-12-10 |
| 26 USC section 7502(a) and (c), read for timely mailing as timely filing | https://uscode.house.gov/us/usc/t26/s7502/ | 2026-12-10 |
| Treas. Reg. section 301.7502-1(c) and (e), read for postmark and certified mail rules | https://www.ecfr.gov/current/title-26/section-301.7502-1 | 2026-12-10 |
| Circular 230 section 10.37, read for the written advice standard | https://www.ecfr.gov/current/title-31/section-10.37 | 2026-12-10 |

Not yet confirmed: the IRS publishes Document 6209 in yearly editions and the newest public copies on IRS.gov are the 2023 editions of Sections 8A and 8C; a code's wording may have changed since. The exact wording a taxpayer's online account transcript shows for a year with no posted return (for example "No record of return filed" or similar) varies by transcript type; IRM 21.2.3.3.2 and 21.2.3.5.7 give "No record of return filed" for the wage and income and tax return transcripts, but no wording was confirmed for the tax account transcript. Taxpayer-facing transcripts show explanations next to each code, which can differ in wording from Document 6209.
