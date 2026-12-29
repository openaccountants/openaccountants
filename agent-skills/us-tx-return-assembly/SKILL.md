---
name: us-tx-return-assembly
description: "Assemble the 2026 federal return and Texas filing package for a sole proprietor or federally disregarded single-member LLC. Reconcile Schedule C, the 2027 franchise report and Public Information Report, state sales and workforce accounts, estimates and reviewer actions."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-tx-return-assembly"
  jurisdiction: "US-TX"
  tax_year: "2026"
  last_updated: "2026-12-22"
---

# Texas freelancer return assembly, tax year 2026

> **Source-cited draft.** Have a qualified tax professional review the package before filing.

**File and pay the ordinary 2026 federal return by April 15, 2027.** Texas imposes no individual net income tax. A sole proprietor operating directly has no Texas franchise filing. A taxable Texas single-member LLC still needs a [Public Information Report (PIR)](https://comptroller.texas.gov/taxes/franchise/pir-oir-filing-req.php) by May 17, 2027. Above the $2,650,000 annualized revenue threshold it also files a franchise tax report, even if the tax calculation produces no payment. Review sales tax and employer accounts separately.

## Scope

This Guide covers a full-year Texas resident with a calendar-year Schedule C trade operated directly or through an ordinary Texas single-member LLC disregarded for federal income tax after `us-tx-freelance-intake`. Confirm a single individual owner, no corporate election and no combined reporting or special exemption. Refer spouse co-ownership, passive or exempt status, veteran relief, financial institutions, tiered partnerships, farming and initial or final period exceptions. Do not apply a Schedule C route to an activity requiring Schedule E or F.

Reuse intake facts where consistent. Prepare independent parts of the package while resolving missing work. Flag unresolved amounts and keep affected returns out of filing until reviewed.

## Ask the client first

Intake has asked these; confirm only if missing:

1. Is there an LLC, and is every past Public Information Report filed?
2. Total 2026 revenue of the LLC, its formation date, and any revenue outside Schedule C (interest, gains) belonging to the LLC.
3. Is a Texas sales tax permit open, and are all its returns filed?
4. Were there employees in 2026, and is the TWC account current?
5. Federal estimated tax paid for 2026, with dates.

## The method, step by step

### Rates, bands and thresholds

| Item | Figure | Source |
| --- | --- | --- |
| Texas individual net income tax | None | [Texas Constitution, article VIII §24-a, PDF p. 170](https://www.sos.texas.gov/sites/default/files/form-library/documents/TxConst.pdf) |
| Franchise tax no tax due threshold, 2026 and 2027 reports | USD 2,650,000 annualized total revenue | [Texas Comptroller, franchise tax](https://comptroller.texas.gov/taxes/franchise/) |
| Texas franchise reporting | Check annual report and payment separately from federal estimates. Refer unusual periods. | [Annual report](https://comptroller.texas.gov/taxes/franchise/) and [payment rules](https://comptroller.texas.gov/taxes/franchise/filing-extensions.php) |
| Federal personal SALT limit for 2026 before income phase-down | $40,400, or half that amount if married filing separately | [26 USC §164(b)(6)–(7)](https://uscode.house.gov/us/usc/t26/s164/) |

Use the correct tax year for each working paper. The 2027 franchise report normally uses the 2026 federal accounting period for a continuing calendar-year business.

### Execution order

1. `us-sole-prop-bookkeeping`: classify transactions to Schedule C lines.
2. `us-schedule-c-and-se-computation`: Schedule C net profit, home office, Schedule SE.
3. `us-self-employed-retirement`, then `us-self-employed-health-insurance`.
4. `us-qbi-deduction`.
5. `us-federal-income-tax-return-1040` (or `us-federal-return-assembly`): the Form 1040.
6. `us-quarterly-estimated-tax` for the 2026 underpayment check and 2027 installment schedule. Confirm each period separately.
7. `us-1099-nec-issuance` to screen 2026 payments for contractor reporting and backup withholding. Prepare only required forms.
8. `tx-franchise-tax`: for an LLC only.
9. `texas-sales-tax` if a permit is open or sales need a taxability review.
10. For staff, check `us-form-941-940-payroll` and the Texas workforce account separately. Do not rely on unconfirmed `tx-payroll` calculations or deadlines.
11. Reconcile the package and identify any outstanding filing restrictions.

### Federal consistency checks

- For ordinary positive [Schedule C](https://www.irs.gov/pub/irs-pdf/f1040sc.pdf) line 31 profit, match [Schedule 1](https://www.irs.gov/pub/irs-pdf/f1040s1.pdf) line 3 and [Schedule SE](https://www.irs.gov/pub/irs-pdf/f1040sse.pdf) line 2. Check statutory employees separately. For a loss review line 32, at-risk and other loss limits first. Box 32b requires Form 6198.
- Carry Schedule SE line 12 to [Schedule 2](https://www.irs.gov/pub/irs-pdf/f1040s2.pdf) line 4 where applicable. Match the deductible half on Schedule SE line 13 to Schedule 1 line 15, eligible self-employed plan contributions to line 16 and self-employed health insurance to line 17.
- On the [2026 Form 1040](https://www.irs.gov/pub/irs-pdf/f1040.pdf), reconcile Schedule 1 lines 10 and 26 with lines 8 and 10. Check Schedule 2 line 21 against line 23. If applicable, match Schedule 3 lines 8 and 15 with lines 20 and 31.
- Check **line 13b** for qualified business income from Form 8995 or 8995-A. Line 13a takes Schedule 1-A line 44. Reconcile 2026 estimates and overpayment applied from 2025 to line 26 against IRS records. Keep any application toward 2027 on line 36 separate. Review an estimated tax penalty on line 38.

### Texas franchise tax checks (LLC only)

1. Identify the period and LLC income. For a regular continuing business, [start the day after the previous report period ends](https://comptroller.texas.gov/help/franchise/ez-compute.php?category=help). For the 2027 report, end on the last federal accounting period end date in 2026. For a [first report](https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php), verify when the LLC became subject to tax. Refer short, initial or unusual periods before filing.
2. **Reconcile both revenue tests.** Under [adopted rule 3.587(c) and (d)(5)](https://www.sos.texas.gov/sites/default/files/register/issue-399648a4-2026-02-20/html/February202026/Adopted%20Rules/34.PUBLIC%20FINANCE.html), effective March 1, 2026, build the sole-proprietor LLC working from Schedule C line 3, gross receipts less returns and allowances. Add line 6 only to the extent still excluded. Trace equivalent federal amounts if a line changed. Check LLC-related Form 4797 line 17, Schedule D line 16, Schedule E lines 3 and 4 and its ordinary pass-through amounts. Flag any Schedule F or lower-tier amount for review. Apply only authorized exclusions to amounts included, documenting each condition under rule 3.587(d)(5)(B), (c)(4) and (e). Explain all differences from gross receipts.
3. Rule 3.587(c)(10) also directs a federally disregarded entity to compute revenue as if it filed separately as a corporation. Check that calculation before using the specific Schedule C reconciliation. Refer differences, parent or group questions and any uncertain exclusion. Do not transfer a prior year’s Texas item numbers to a new form without checking.
4. For a period other than twelve months, divide total revenue by its days and multiply by 365 for the [threshold and E-Z eligibility tests](https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php). Use whole-business revenue before Texas apportionment. Keep actual period revenue for the computation.
5. At or below $2,650,000 annualized for a 2026 or 2027 report, the ordinary LLC has no tax due and files the PIR without a No Tax Due Report. Above that limit, retain the PIR and prepare the computation report. A tax amount strictly below $1,000 means no payment for the ordinary case but does not remove that report. [Thresholds](https://comptroller.texas.gov/taxes/franchise/) · [Reporting tests](https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php)
6. Review [E-Z versus Long Form](https://comptroller.texas.gov/taxes/franchise/filing-requirements.php). E-Z requires at most $20 million annualized and precludes margin deductions, franchise tax credits and carryover of that report year’s temporary business loss credit. Use Long Form if filing above the threshold and ineligible for E-Z or declining it. Check separate credit requirements before using a PIR-only result.
7. Prepare [Form 05-102](https://comptroller.texas.gov/taxes/franchise/pir-oir-filing-req.php). Verify the entity name, taxpayer number and registered agent. Check the [PIR instructions](https://comptroller.texas.gov/help/franchise/public-info-report.php) for the US records address and daily operations address. For a domestic LLC, list all managers and officers and, if member-managed, all members. Check applicable director details and ownership of 10% or more in either direction involving a corporation, LLC, LP, professional association or financial institution. Obtain an authorized signature. Check account status and earlier reports. A missing completed, signed PIR risks forfeiture and potential personal liability for certain debts.
8. Before signing the [declaration](https://comptroller.texas.gov/help/franchise/public-info-report.php), confirm the information is accurate as of filing and that a copy has been mailed to each named officer, director, member, general partner or manager unless currently employed by the filer or a related corporation, LLC, LP, professional association or financial institution.
9. Check the treatment of any franchise tax paid under [§164(a)](https://uscode.house.gov/us/usc/t26/s164/) before using Schedule C line 23. Confirm payer, business connection and timing. Do not post every Texas payment as a deductible expense or duplicate it on Schedule A.

### Texas sales tax and payroll checks

- Reconcile tax collected to sales tax returns and Comptroller payments. Use the actual filing frequency, including any authorized annual filing. For an open permit check each required period even with zero sales. Review closure if activity has ceased. [Texas sales and use tax filing rule](https://texas-sos.appianportalsgov.com/rules-and-meetings?interface=VIEW_TAC_SUMMARY&recordId=197579)
- For a [liable contributing employer](https://tcss.legis.texas.gov/resources/LA/htm/LA.204.htm), reconcile quarterly Texas wage reports with 2026 contributions. Use the assigned rate and confirm taxable wages, limited to the [first $9,000 of each employee’s calendar-year earnings](https://efte.twc.texas.gov/estimate_cbs_and_tax_rates.html). Check for [reimbursing status](https://tcss.legis.texas.gov/resources/LA/htm/LA.205.htm) before applying that calculation. Refer coverage, payment frequency, filing mechanics, exact dates and adjustments to a Texas payroll specialist.
- From December 21, 2026, check [TWC rule §815.107](https://www.sos.texas.gov/sites/default/files/register/issue-92f35613-undated/html/December182026/Adopted%20Rules/40.SOCIAL%20SERVICES%20AND%20ASSISTANCE.html) for additional workforce data requested in quarterly reports from taxed employers. Provide the requested information. TWC says missing enhanced fields alone will not cause rejection, but omissions may affect compliance review.
- An LLC with employees uses its own name and EIN for federal employment tax returns even when disregarded for income tax. [Schedule C instructions](https://www.irs.gov/instructions/i1040sc)

### Federal itemized deduction note

Compare the permitted standard deduction and itemizing at Form 1040 line 12e. Under [26 USC §164](https://uscode.house.gov/us/usc/t26/s164/), a personal itemizer can elect general sales tax in place of state and local income tax. Check qualifying actual expenses against receipts or use the applicable IRS tables with only permitted additions. Include eligible state and local real property taxes and annual value-based personal property taxes. Separate value-increasing assessments except any allowable maintenance or interest portion. Do not include an expense twice.

For **2026**, begin at $40,400. Subtract 30% of positive modified AGI above $505,000, using a $252,500 threshold if married filing separately. Floor the result at $10,000, then halve the result for a separate married return. That gives a separate-return maximum of $20,200 and floor of $5,000. Add back amounts excluded under §§911, 931 and 933 to AGI for this test.

For **2027 planning only**, the statutory 101% adjustments give $40,804 and a $510,050 threshold before the separate-return adjustments. Keep the same reduction order and floor. Do not substitute these figures on a 2026 return filed in 2027.

### Package

1. Executive summary: filing status, income, federal tax, Texas franchise tax status, sales tax and payroll status, refund or balance due.
2. Form 1040 working with applicable Schedules C, SE, 1, 1-A, 2 and 3. Check Forms 8995 or 8995-A and any Form 2210 requirement before inclusion.
3. 2027 estimated tax schedule (`us-quarterly-estimated-tax`).
4. LLC franchise sheet with the revenue reconciliation, annualization, threshold result, PIR and any computation report.
5. Texas sales tax summary and TWC summary, if they apply.
6. Contractor documentation and any required 1099-NEC batch.
7. Reviewer brief with cited positions, Schedule C to Texas reconciliation, flags and planning notes. Monitor the threshold and refer any S corporation election and possible franchise compensation effects through `us-s-corp-election-decision`.
8. Client action list with dates.

Files: `[client]_2026_master.xlsx`, `reviewer_brief.md`, `client_action_list.md`.

## Boundary and exception table

| Situation | Treatment |
| --- | --- |
| Sole proprietor, no LLC | Skip `tx-franchise-tax` entirely |
| Ordinary taxable LLC at or below $2,650,000 annualized | PIR only by May 17, 2027, after checking exceptions |
| Ordinary taxable LLC above $2,650,000 annualized | PIR and applicable computation report. Refer cost of goods sold, compensation or apportionment uncertainty |
| Sales permit open, no sales or use tax to report | File zero returns for required periods. Consider permit closure |
| Employees | Reconcile applicable federal and TWC obligations. Refer Texas filing dates and status |
| Earlier PIR missing | Flag immediately, check status and resolve the delinquency without delaying unrelated deadlines |

## Worked cases

**Case 1, reconciling Schedule C with Texas total revenue.** A Texas single-member LLC reports 2026 Schedule C line 1 gross receipts of $410,000, line 2 returns of $10,000 and line 6 other income of $2,500. Assume a continuing business, full calendar year, no duplication, no other LLC income, no exclusions or special filings and an independently matching corporate-basis check. [Rule 3.587(d)(5)](https://www.sos.texas.gov/sites/default/files/register/issue-399648a4-2026-02-20/html/February202026/Adopted%20Rules/34.PUBLIC%20FINANCE.html) uses line 3 of $400,000 plus $2,500, or $402,500. That is $2,247,500 below $2,650,000. For the 2027 report this ordinary LLC owes no franchise tax and files only the [PIR](https://comptroller.texas.gov/taxes/franchise/pir-oir-filing-req.php) by May 17, 2027.

```oa-check
name: Schedule C to Texas total revenue, PIR-only result (2027 report)
inputs:
  line_1: 410000
  line_2: 10000
  line_6: 2500
  threshold: 2650000
steps:
  - line_3: line_1 - line_2
  - texas_total_revenue: line_3 + line_6
  - headroom: threshold - texas_total_revenue
expected:
  line_3: 400000.00
  texas_total_revenue: 402500.00
  headroom: 2247500.00
```

## When to refuse or refer

| Code | Situation | Action |
| --- | --- | --- |
| R-TX-AS-UPSTREAM | A required upstream review is missing or held | Identify the gap. Complete verified work and keep the affected output pending |
| R-TX-AS-MARGIN | LLC above USD 2,650,000 with cost of goods sold, compensation or apportionment questions | Refer the franchise tax working to a reviewer |
| R-TX-AS-APPORT | Customers outside Texas in volume and services performed in several states | Refer: apportionment and other states' taxes |
| R-TX-AS-SALESAUDIT | Sales tax audit or dispute with the Comptroller | Refer |
| R-TX-AS-COMBINED | The LLC is in a combined group with related entities | Refer |
| R-TX-AS-FORFEIT | The LLC's right to transact business is forfeited | Refer: reinstatement first |

## Filing and payment

| When | Action |
| --- | --- |
| January 15, 2027 | Check the ordinary fourth 2026 federal estimate. Filing the 2026 return and paying the entire balance by February 1, 2027 may remove that installment requirement. Check earlier periods separately. [2026 Form 1040-ES](https://www.irs.gov/pub/irs-pdf/f1040es.pdf) |
| April 15, 2027 | File the ordinary calendar-year 2026 federal return and pay any balance. A filing extension does not move the ordinary payment deadline. Check the first 2027 estimate separately if required. [IRS due date](https://www.irs.gov/payments/pay-taxes-on-time) · [§6654(c)](https://uscode.house.gov/us/usc/119-134/t26/s6654/) |
| May 17, 2027 | File the LLC PIR using Webfile, plus any required computation report and [payment](https://comptroller.texas.gov/taxes/franchise/filing-extensions.php). [May 15 falls on Saturday](https://comptroller.texas.gov/taxes/franchise/) so the next business day applies. Check extension terms below. |
| Sales tax periods | Follow the Comptroller’s actual assignment for each permit. Do not assume quarterly filing |
| Employer periods | Reconcile all applicable TWC quarters. Hold actual dates and payment instructions pending authoritative review |
| Ongoing | Request W-9 documentation from US contractors before payment as an intake safeguard. Retain receipts, monitor revenue and verify the registered agent |

**Federal payment channel.** For an eligible recently filed original return, use [IRS Direct Pay](https://www.irs.gov/payments/types-of-payments-available-to-individuals-through-direct-pay) with the balance-due option and correct tax year. Use the separate estimated-tax option for 1040-ES. Do not use Direct Pay for a separately assessed share as the second filer on a spouse’s return. The [IRS dated EFTPS notice](https://www.irs.gov/payments/eftps-the-electronic-federal-tax-payment-system) ended new individual payments on November 12, 2026. Check previously scheduled payments before paying again. The notice permits cancellation up to two business days before the payment date.

**Texas extensions.** Under the [Comptroller’s extension rules](https://comptroller.texas.gov/taxes/franchise/filing-extensions.php), verify a timely request or online extension payment by the original deadline, including for a PIR extension. Do not send a duplicate paper request after paying online. Underpayment can trigger penalties and interest.

- For ordinary [non-EFT filers](https://comptroller.texas.gov/taxes/franchise/filing-extensions.php), use Webfile or Form 05-164 and pay at least 90% of current tax or, if eligible, 100% of prior reported tax. The prior report must have been filed by May 14 of the extension year. The [prior-year option](https://comptroller.texas.gov/taxes/franchise/faq/extensions.php) is unavailable for a first annual report or a previous combined-group member now filing separately. A valid extension runs to November 15, 2027.
- [EFT is required](https://comptroller.texas.gov/taxes/franchise/filing-extensions.php) if prior state fiscal year franchise payments were $10,000 or more. At $500,000 or more, use TEXNET. Apply the general 90% current or eligible 100% prior payment test by the original deadline. Before relying on prior tax, have a Texas specialist confirm the §171.202 May 14 test for EFT and any special calculation when the previous report was an initial report.
- The [first EFT extension](https://comptroller.texas.gov/taxes/franchise/filing-extensions.php) ordinarily runs to August 15. Confirm the adjusted date and electronic cutoff before scheduling. To reach November 15, request a second extension by the first extended deadline and pay the remaining balance. Even if fully paid, submit the second request.

## Completion checklist

- Each required review completed or the affected filing marked pending.
- Federal flow-through lines agree.
- Texas total revenue reconciled to Schedule C line 3 and other LLC income; annualized if needed; compared with USD 2,650,000.
- PIR and any required computation report prepared for the LLC. No franchise filing for a direct sole proprietor.
- All past PIRs, sales tax returns and TWC reports confirmed filed.
- No Texas individual income tax or estimate. Confirm the franchise payment calendar separately and refer any request for franchise estimates.
- SALT note made only if the client itemizes.
- Dated action list includes May 17, 2027 for an ordinary taxable LLC, subject to a confirmed extension.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Comptroller franchise tax. Read for annual date rule and 2026–27 thresholds. | https://comptroller.texas.gov/taxes/franchise/ | 2026-12-19 |
| Texas SOS Constitution. Read for article VIII §24-a on individual net income. | https://www.sos.texas.gov/sites/default/files/form-library/documents/TxConst.pdf | 2026-12-19 |
| Comptroller PIR. Read for filing, exceptions, Webfile and forfeiture. | https://comptroller.texas.gov/taxes/franchise/pir-oir-filing-req.php | 2026-12-19 |
| 2026 Schedule C. Read for lines 1–6, 23 and 31–32. | https://www.irs.gov/pub/irs-pdf/f1040sc.pdf | 2026-12-19 |
| 2026 Schedule 1. Read for lines 3 and 15–17. | https://www.irs.gov/pub/irs-pdf/f1040s1.pdf | 2026-12-19 |
| 2026 Schedule 2. Read for self-employment tax. | https://www.irs.gov/pub/irs-pdf/f1040s2.pdf | 2026-12-19 |
| 2026 Form 1040. Read for income, deduction, tax and payment transfers. | https://www.irs.gov/pub/irs-pdf/f1040.pdf | 2026-12-19 |
| 2026 Schedule SE. Read for lines 2 and 12–13. | https://www.irs.gov/pub/irs-pdf/f1040sse.pdf | 2026-12-19 |
| 2026 Schedule C instructions. Read for single-member LLC and employment-tax identity. | https://www.irs.gov/instructions/i1040sc | 2026-12-19 |
| Comptroller extension rules. Read for annual, payment and EFT conditions. | https://comptroller.texas.gov/taxes/franchise/filing-extensions.php | 2026-12-22 |
| IRS. Read for 2026 return and payment deadline. | https://www.irs.gov/payments/pay-taxes-on-time | 2026-12-19 |
| IRS Direct Pay. Read for balance due and estimate options. | https://www.irs.gov/payments/types-of-payments-available-to-individuals-through-direct-pay | 2026-12-19 |
| IRS EFTPS. Read for November 12 individual payment change. | https://www.irs.gov/payments/eftps-the-electronic-federal-tax-payment-system | 2026-12-19 |
| Comptroller E-Z instructions. Read for annual period dates. | https://comptroller.texas.gov/help/franchise/ez-compute.php?category=help | 2026-12-22 |
| Comptroller PIR instructions. Read for entity and ownership details, declaration and mailing. | https://comptroller.texas.gov/help/franchise/public-info-report.php | 2026-12-22 |
| Comptroller extension FAQ. Read for exclusions from the prior-year option. | https://comptroller.texas.gov/taxes/franchise/faq/extensions.php | 2026-12-22 |
| 26 USC §164. Read for categories, election, phase-down and 2027 adjustments. | https://uscode.house.gov/us/usc/t26/s164/ | 2026-12-19 |
| TWC rate guidance. Read for 2026 taxable wages and official rate notices. | https://efte.twc.texas.gov/estimate_cbs_and_tax_rates.html | 2026-12-22 |
| Texas Labor Code §204.002. Read for contribution liability. | https://tcss.legis.texas.gov/resources/LA/htm/LA.204.htm | 2026-12-22 |
| Texas Labor Code §§205.011–013. Read for the reimbursement alternative. | https://tcss.legis.texas.gov/resources/LA/htm/LA.205.htm | 2026-12-22 |
| TWC adopted rule, TRD-202605189. Read for quarterly data requests, compliance and effective date. | https://www.sos.texas.gov/sites/default/files/register/issue-92f35613-undated/html/December182026/Adopted%20Rules/40.SOCIAL%20SERVICES%20AND%20ASSISTANCE.html | 2026-12-22 |
| Texas sales tax filing rule. Read for reporting frequency and returns with no tax. | https://texas-sos.appianportalsgov.com/rules-and-meetings?interface=VIEW_TAC_SUMMARY&recordId=197579 | 2026-11-27 |
| 2026 Form 1040-ES. Read for fourth installment and early return exception. | https://www.irs.gov/pub/irs-pdf/f1040es.pdf | 2026-11-26 |
| 26 USC §6654(c). Read for ordinary first estimated payment date. | https://uscode.house.gov/us/usc/119-134/t26/s6654/ | 2026-12-19 |
| Comptroller FAQ. Read for sole proprietorship versus single-member LLC. | https://comptroller.texas.gov/taxes/franchise/faq/taxable-entities.php | 2026-12-19 |
| Comptroller reports FAQ. Read for short periods, annualization and payment thresholds. | https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php | 2026-12-19 |
| Comptroller filing requirements. Read for E-Z and Long Form conditions. | https://comptroller.texas.gov/taxes/franchise/filing-requirements.php | 2026-12-19 |
| Texas Register. Read for adopted 34 TAC §3.587(c) and (d), equivalent federal lines and LLC income. | https://www.sos.texas.gov/sites/default/files/register/issue-399648a4-2026-02-20/html/February202026/Adopted%20Rules/34.PUBLIC%20FINANCE.html | 2026-12-19 |

Not yet confirmed for use are 2027 franchise form layouts and item numbers, any unresolved revenue classification, special filing and extension mechanics, business-expense treatment of a particular franchise payment, Texas employer liability and due dates, and the amounts or eligibility of upstream deductions, information returns and penalties. Keep affected filings pending specialist review. Only the listed federal form transfers have been checked here.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-22. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-tx-return-assembly` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-tx-return-assembly. If neither is available, confirm every figure against the official source pages cited above before relying on it.
