---
name: us-tx-freelance-intake
description: "Entry point for a Texas-resident freelancer, sole proprietor or single-member LLC owner who wants their 2026 federal return and Texas compliance prepared. Runs the scope check, collects documents, fills gaps and hands off to us-tx-return-assembly. Checks Texas franchise reporting, sales permits and unemployment coverage. Trigger on \"I'm a freelancer in Texas\", \"Texas self-employed taxes\", \"I have an LLC in TX\", \"Houston contractor tax return\", \"Austin freelance developer\", \"Dallas sole proprietor\". Texas residents only; sole proprietors and single-member LLCs disregarded for federal tax only."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-tx-freelance-intake"
  jurisdiction: "US-TX"
  tax_year: "2026"
  last_updated: "2026-12-22"
---

# Texas freelancer intake, tax year 2026

> **Source-cited draft.** Have a credentialed tax professional review the filing package before submission.

**Answer first.** Texas [prohibits a tax on individuals’ net incomes](https://www.sos.texas.gov/sites/default/files/form-library/documents/TxConst.pdf). A full-year resident has no Texas individual income tax return. Start with the federal return. For Texas, confirm the legal entity, what it sold and whether it had employees. An ordinary taxable LLC must file a [Public Information Report (PIR)](https://comptroller.texas.gov/taxes/franchise/pir-oir-filing-req.php) even if no franchise tax is due. Its ordinary deadline for the 2027 annual report is [May 17, 2027](https://comptroller.texas.gov/taxes/franchise/). Hand the confirmed facts to `us-tx-return-assembly`.

## Scope

Use this intake for one full-year Texas resident reporting a 2026 trade on Form 1040, Schedule C, directly or through a domestic [disregarded single-member LLC](https://www.irs.gov/instructions/i1040sc). Confirm that the LLC did not elect corporate treatment. This intake collects records and identifies the filing route.

Out of scope: multi-member LLCs and partnerships, S and C corporations, part-year residents, and the other cases in "When to refuse or refer".

## Ask the client first

1. **How is the business organized?** Ask about ownership, any LLC, partnership or corporate status, Forms 2553 or 8832 and any W-2 from the business. If unsure, request formation documents and election confirmations.
2. **How much did the business earn in 2026?** Record the original intake band (under USD 1 million, USD 1 million through USD 2,650,000, or higher). These are sorting questions only. Ask for the exact figures, the LLC formation date and the accounting period before applying the [annualized revenue threshold](https://comptroller.texas.gov/taxes/franchise/).
3. **What are the confirmed filing status and dependants for 2026?** Flag unresolved questions for the preparer.
4. **Does the business sell goods, software, or services Texas taxes, and does it hold a Texas sales tax permit?**
5. **Were there employees in 2026?** Obtain federal payroll records and Texas Workforce Commission (TWC) notices. Confirm coverage before calculating any unemployment contributions.
6. **Was any work done in person outside Texas?** Ask also about rental property, foreign accounts and any amended, unfiled or audited prior return. Apply the referral table before proceeding.

## The method, step by step

### Rates, bands and thresholds

| Item | Figure | Source |
| --- | --- | --- |
| Texas individual net income tax | None | [Texas Constitution, art. VIII §24-a](https://www.sos.texas.gov/sites/default/files/form-library/documents/TxConst.pdf) |
| Franchise tax no tax due threshold, 2026 and 2027 reports (annualized total revenue) | USD 2,650,000 | [Texas Comptroller, franchise tax](https://comptroller.texas.gov/taxes/franchise/) |
| Period shorter or longer than 12 months | Total revenue ÷ days in the period × 365 for the threshold and E-Z eligibility tests | [Comptroller, annualized total revenue](https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php) |
| Ordinary annual report and PIR | May 15, shifted to the next business day for a weekend or holiday. May 15, 2027 falls on Saturday, so use Monday, May 17, 2027. | [Annual deadline](https://comptroller.texas.gov/taxes/franchise/) and [PIR deadline](https://comptroller.texas.gov/taxes/franchise/pir-oir-filing-req.php) |

Use `tx-franchise-tax`, `texas-sales-tax` and `tx-payroll` to organize specialist questions. Check the applicable sources before relying on any calculation.

### Step 1. Check scope

Ask questions 1, 2, 3 and 6 together. Confirm Texas residence for the whole year, then ask questions 4 and 5.

- Continue only for a sole proprietor or a qualifying single-member LLC.
- Multi-member LLC, S corporation or C corporation: stop (R-TX-IN-ENTITY).
- Stop on an unresolved election or referral issue. Use the codes below to record why.
- If the LLC exceeds [USD 2,650,000 annualized](https://comptroller.texas.gov/taxes/franchise/), continue only with a reviewer to handle the franchise tax computation in `tx-franchise-tax`.

### Step 2. Collect documents

Request one secure upload covering the following records.

- Business bank and card statements for 2026 (CSV or PDF), invoices, credit notes and payment processor statements.
- Forms 1099-NEC, 1099-MISC, 1099-K and 1095-A, B or C received.
- Federal estimated tax payment confirmations for 2026.
- The 2025 federal return.
- For an LLC, the Certificate of Formation, Texas taxpayer number, redacted Comptroller letters and past PIRs. Confirm the authorized filer has the Webfile number. Keep access codes and login credentials out of the upload.
- Texas sales tax permit and returns, if any.
- TWC account letters and quarterly reports, if there are employees.
- Retirement plan year-end statements and health insurance premium records.

### Step 3. Read the records before asking follow-up questions

1. Reconcile deposits to invoices, payer records, refunds, transfers and processor fees. Match each 1099 by payer, taxpayer identification number and amount. [Form 1099-K shows gross payments before fees and refunds](https://www.irs.gov/businesses/what-to-do-with-form-1099-k). Reconstruct receipts from the books and count each business payment once. Separate nonbusiness deposits and check for receipts outside the bank statements.
2. Compare the total of Forms 1099-NEC box 1 with [Schedule C line 1](https://www.irs.gov/instructions/i1040sc). Include amounts properly reported. If the reported box 1 total is higher, flag the required explanatory statement for attachment.
3. For an LLC, reconcile [Schedule C line 3 (gross receipts less returns and allowances)](https://www.irs.gov/pub/irs-pdf/f1040sc.pdf) and any line 6 income still missing from the total. Under [Texas rule §3.587(c)–(e)](https://www.sos.texas.gov/sites/default/files/register/issue-399648a4-2026-02-20/html/February202026/Adopted%20Rules/34.PUBLIC%20FINANCE.html), check equivalent lines, other LLC income and permitted exclusions. Compare the single-member calculation with the separate corporate calculation for a disregarded entity. Refer any mismatch, group issue or uncertain exclusion before using a threshold result.
4. For a [first annual report](https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php), verify the date the entity became subject to tax and its federal accounting period end. For a [continuing annual report](https://comptroller.texas.gov/help/franchise/ez-compute.php?category=help), start the day after the prior period ends. For the ordinary 2027 report, use the last federal accounting period end in 2026. Refer irregular periods.
5. Identify IRS, Comptroller and TWC payments separately, along with contractor payments, retirement contributions and health premiums. Record 2025 total tax and adjusted gross income for the prior-year safe harbor review in `us-quarterly-estimated-tax`. Check the LLC’s account status, last PIR and outstanding notices.

### Step 4. Confirm the summary and fill gaps

Show identity, structure, receipts by client, expenses, LLC revenue and annualized threshold result, sales permit and employees. Ask “Is any of this wrong?” Request only missing facts. Check home office space and exclusive use, health insurance source, and the LLC’s Secretary of State file number and formation date. For `us-schedule-c-and-se-computation`, collect business miles for [January 1 through June 30 and July 1 through December 31, 2026](https://www.irs.gov/tax-professionals/standard-mileage-rates) separately.

### Step 5. Hand off

Send the reconciliations, due dates and open questions to `us-tx-return-assembly` for federal preparation and the relevant Texas reviews below.

## Boundary and exception table

| Situation | Route |
| --- | --- |
| Sole proprietor with no LLC or other liability-limiting structure | [Outside Texas franchise tax](https://comptroller.texas.gov/taxes/franchise/faq/taxable-entities.php). Check federal, sales and employment obligations. |
| Ordinary taxable single-member LLC | [Federal disregard does not remove Texas taxable status](https://comptroller.texas.gov/taxes/franchise/faq/taxable-entities.php). File the [annual PIR (Form 05-102)](https://comptroller.texas.gov/taxes/franchise/pir-oir-filing-req.php). At or below [USD 2,650,000 annualized](https://comptroller.texas.gov/taxes/franchise/), no No Tax Due Report is required. Above it, [file a computation report even when tax is below USD 1,000](https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php). In that below-minimum case there is no payment. Refer exemptions, qualifying veteran businesses and passive or combined cases separately. |
| LLC formed during 2026 | Establish the [first report period](https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php) and annualize if it is short. Keep actual period revenue separately. |
| Sales in Texas | A Texas business selling or renting tangible personal property or selling taxable services generally needs a [sales and use tax permit](https://comptroller.texas.gov/taxes/sales/faq/permit.php). Check whether a custom service includes taxable activity such as data processing. Refer classification and exceptions to a sales tax reviewer. |
| No taxable sales or purchases | [File returns while the permit remains active](https://comptroller.texas.gov/taxes/sales/faq/permit.php). If business has ended, close the location and return the permit for cancellation. |
| Sole proprietor changes to an LLC | For continuing taxable sales, [obtain a new permit](https://comptroller.texas.gov/taxes/sales/faq/permit.php) and close the old one if no longer needed. |
| Employees in Texas | Check [covered periods](https://tcss.legis.texas.gov/resources/LA/htm/LA.204.htm) and [reimbursing status](https://tcss.legis.texas.gov/resources/LA/htm/LA.205.htm) with a payroll specialist. Route TWC questions to `tx-payroll` and federal payroll to `us-form-941-940-payroll`. From [December 21, 2026](https://www.sos.texas.gov/sites/default/files/register/issue-92f35613-undated/html/December182026/Adopted%20Rules/40.SOCIAL%20SERVICES%20AND%20ASSISTANCE.html), collect any additional workforce data requested for taxed employers’ quarterly reports. |
| Prior PIR missing | Check notices immediately with the reviewer. [Forfeiture and personal liability for certain debts](https://comptroller.texas.gov/taxes/franchise/pir-oir-filing-req.php) are possible. |

## Worked cases

**Case 1, an LLC formed part way through the year.** A developer forms a Texas single-member LLC on September 1, 2026 and bills USD 900,000 through December 31. Assume the LLC became subject on September 1 and both revenue checks confirm USD 900,000 for the period. There are 122 days including both endpoints. Under the [annualization rule](https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php), USD 900,000 ÷ 122 × 365 = USD 2,692,622.95. That exceeds the [USD 2,650,000 threshold](https://comptroller.texas.gov/taxes/franchise/) by USD 42,622.95.

Include the PIR and send the actual USD 900,000 and the separate annualized test to `tx-franchise-tax` for the 2027 computation. The reviewer should check [E-Z eligibility or use the Long Form](https://comptroller.texas.gov/taxes/franchise/filing-requirements.php). The threshold result alone does not determine the payment.

```oa-check
name: Annualizing a short first period for the no tax due test
inputs:
  revenue: 900000
  days: 122
  threshold: 2650000
steps:
  - annualized: revenue / days * 365
  - over_threshold: annualized - threshold
expected:
  annualized: 2692622.95
  over_threshold: 42622.95
```

## When to refuse or refer

| Code | Situation | Message |
| --- | --- | --- |
| R-TX-IN-ENTITY | Multi-member LLC, partnership, S corporation or C corporation | Refer Form 1065, 1120-S or 1120 and related franchise reporting to a CPA. |
| R-TX-IN-MULTI | Work performed in person in other states | Refer other-state filing and allocation questions to a multi-state preparer (`us-multi-state-residency-and-allocation`). |
| R-TX-IN-RENT | Rental property | Outside this workflow |
| R-TX-IN-FOREIGN | Foreign financial accounts | Pause to check reporting limits with a specialist (`us-fbar-and-fatca-8938`). Leave reportable or uncertain cases outside this intake. |
| R-TX-IN-HIST | Prior year not filed, amended, or under audit | Refer to a CPA |
| R-TX-IN-PART | Part-year Texas resident | Refer to a CPA to determine the other state’s filing requirements and timing. |
| R-TX-IN-SALES | Sells prewritten software, SaaS or goods across many Texas localities | Continue only with the sales tax skill and a reviewer |

## Filing and payment

The intake files nothing. Record the following actions and responsible preparer.

- Check [ordinary 2026 federal estimated payments](https://www.irs.gov/pub/irs-pdf/f1040es.pdf) due April 15, June 15 and September 15, 2026 and January 15, 2027 if required. For the fourth installment exception, verify the [2026 return was filed by February 1, 2027 and the entire balance was paid with that return](https://www.irs.gov/pub/irs-pdf/f1040es.pdf). Review earlier shortfalls separately.
- For an ordinary calendar-year filer, [file the federal return and pay by April 15, 2027](https://www.irs.gov/payments/pay-taxes-on-time). A filing extension does not move the payment deadline.
- For the ordinary taxable LLC, record [May 17, 2027](https://comptroller.texas.gov/taxes/franchise/) for the PIR and any computation report and payment. Confirm any [extension request and payment requirements](https://comptroller.texas.gov/taxes/franchise/filing-extensions.php) separately.
- For each sales permit check the [assigned filing frequency](https://texas-sos.appianportalsgov.com/rules-and-meetings?interface=VIEW_TAC_SUMMARY&recordId=197579) and next due date. Record TWC dates only after the payroll reviewer confirms the employer’s obligations.

## Completion checklist

- Confirm the sole proprietor or disregarded single-member LLC structure.
- Reconcile actual revenue, annualize any non-12-month period and compare with [USD 2,650,000](https://comptroller.texas.gov/taxes/franchise/).
- Sales tax and employees questions answered.
- Documents read before any gap question.
- Refusals checked.
- Handoff to `us-tx-return-assembly` made explicitly.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| IRS. Calendar-year return and payment deadline. | https://www.irs.gov/payments/pay-taxes-on-time | 2026-12-19 |
| Comptroller. Entity classification for franchise tax. | https://comptroller.texas.gov/taxes/franchise/faq/taxable-entities.php | 2026-12-19 |
| Comptroller. 2026 and 2027 threshold and weekend shift. | https://comptroller.texas.gov/taxes/franchise/ | 2026-12-19 |
| Comptroller E-Z instructions. Continuing report periods. | https://comptroller.texas.gov/help/franchise/ez-compute.php?category=help | 2026-12-22 |
| Comptroller reports FAQ. First period, annualization and tax below the minimum. | https://comptroller.texas.gov/taxes/franchise/faq/reports-payments.php | 2026-12-19 |
| Texas Register, 34 TAC §3.587(c)–(e). Disregarded entities and total revenue. | https://www.sos.texas.gov/sites/default/files/register/issue-399648a4-2026-02-20/html/February202026/Adopted%20Rules/34.PUBLIC%20FINANCE.html | 2026-12-19 |
| Comptroller. PIR filing duties, exceptions and forfeiture. | https://comptroller.texas.gov/taxes/franchise/pir-oir-filing-req.php | 2026-12-19 |
| Comptroller. E-Z and Long Form routes. | https://comptroller.texas.gov/taxes/franchise/filing-requirements.php | 2026-12-19 |
| Comptroller. Original payment date and extension requirements. | https://comptroller.texas.gov/taxes/franchise/filing-extensions.php | 2026-12-22 |
| Texas Labor Code §204.002. Contributions for covered periods. | https://tcss.legis.texas.gov/resources/LA/htm/LA.204.htm | 2026-12-22 |
| Texas Labor Code §§205.011–013. Reimbursing employers. | https://tcss.legis.texas.gov/resources/LA/htm/LA.205.htm | 2026-12-22 |
| Texas Register, 40 TAC §815.107. Workforce information and commencement. | https://www.sos.texas.gov/sites/default/files/register/issue-92f35613-undated/html/December182026/Adopted%20Rules/40.SOCIAL%20SERVICES%20AND%20ASSISTANCE.html | 2026-12-22 |
| Texas Constitution, art. VIII §24-a, p. 170. Individual net income prohibition. | https://www.sos.texas.gov/sites/default/files/form-library/documents/TxConst.pdf | 2026-12-19 |
| IRS Schedule C instructions. LLC classification and employment returns. | https://www.irs.gov/instructions/i1040sc | 2026-12-19 |
| IRS 2026 Schedule C. Receipts, returns and allowances, other income. | https://www.irs.gov/pub/irs-pdf/f1040sc.pdf | 2026-12-19 |
| IRS. Form 1099-K reconciliation. | https://www.irs.gov/businesses/what-to-do-with-form-1099-k | 2026-11-26 |
| IRS. Business mileage periods. | https://www.irs.gov/tax-professionals/standard-mileage-rates | 2026-11-26 |
| IRS Schedule C instructions. Box 1 comparison and statement. | https://www.irs.gov/instructions/i1040sc | 2026-11-22 |
| IRS 2026 Form 1040-ES. Regular installments and early filing. | https://www.irs.gov/pub/irs-pdf/f1040es.pdf | 2026-11-26 |
| Texas sales tax rule. Read for assigned filing frequency. | https://texas-sos.appianportalsgov.com/rules-and-meetings?interface=VIEW_TAC_SUMMARY&recordId=197579 | 2026-11-27 |
| Comptroller permit FAQ. Taxable activities, changes of ownership, closure and nil returns. | https://comptroller.texas.gov/taxes/sales/faq/permit.php | 2026-12-22 |

Not yet confirmed: specific 2027 report layouts, nonstandard reporting periods, individual sales classifications, payroll coverage and special deadline relief. Check this point with one of our partner accountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-22. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-tx-freelance-intake` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-tx-freelance-intake. If neither is available, confirm every figure against the official source pages cited above before relying on it.
