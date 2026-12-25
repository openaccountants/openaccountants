---
name: alabama-transfer-pricing
description: >
  Use this skill whenever asked about Alabama transfer pricing and
  related-party arrangements for tax year 2026: how intercompany
  charges move income in and out of the Alabama single-sales-factor
  base, the Alabama consolidated return (Form 20C-C), and how a federal transfer-pricing adjustment flows
  through the federal income tax deduction. Trigger on "Alabama
  transfer pricing", "Alabama consolidated return", "Alabama
  intercompany", "Alabama related party", "Alabama addback".
jurisdiction: US-AL
category: transfer-pricing
domain: transfer-pricing
type: situation-rules
tax_year: 2026
tier: 2
last_updated: 2026-12-21
version: 0.4
verified_by: pending
review_status: pending_review
trust_label: Built by Michael Cutajar and the OpenAccountants team
depends_on:
  - al-corporate-income-tax
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# Alabama transfer pricing and related-party arrangements

> **Source-cited draft.** For a corporate group, identify the Alabama filer, separate the components of each charge and trace them to the recipient before modelling a saving. The 2025 instructions below are historical filing references. Confirm the final 2026 forms before filing.

## Who this applies to

- Alabama corporate taxpayers paying or receiving management fees, royalties, interest or purchase prices involving affiliates, including out-of-state affiliates.
- Groups deciding whether to elect consolidated filing. An Alabama consolidated return still starts with separate Alabama computations.

## Rates, bands and thresholds

| Item | Rule or amount | Tax year | Source |
|---|---|---|---|
| Corporate rate | 6.5% of annual net income. Deduct only eligible federal income tax attributable to Alabama. | 2026 | [ALDOR Corporate Income Tax](https://www.revenue.alabama.gov/tax-types/corporate-income-tax/), [Rule 810-3-35-.01](https://www.revenue.alabama.gov/wp-content/uploads/2021/12/810-3-35-.01.pdf) |
| Apportionment | Single sales factor for tax years beginning on or after January 1, 2021. Confirm the sales numerator for each filer. | 2026 | [ALDOR Corporate Income Tax](https://www.revenue.alabama.gov/tax-types/corporate-income-tax/) |
| Consolidated return | Form 20C-C. For a regular calendar-year Form 1120 group, the normal May 15 filing date moves to the following business day when it falls on a weekend or state holiday. | 2026 return filed in 2027 | [Due dates](https://www.revenue.alabama.gov/individual-corporate/due-dates/), [ALDOR corporate FAQ, due date](https://www.revenue.alabama.gov/faqs/does-alabama-provide-for-a-federal-income-tax-deduction/) |

## The taxable base

Start with federal taxable income and reconcile Alabama adjustments. The [2025 Form 20C instructions, page 3, line 1 and page 4, Schedule A](https://www.revenue.alabama.gov/wp-content/uploads/2026/01/25f20cinstr.pdf) illustrate that sequence. For an IRS section 482 adjustment, trace the actual federal change into that computation. Recompute the Alabama deduction separately.

**Federal income tax.** [Rule 810-3-35-.01(1)–(3)](https://www.revenue.alabama.gov/wp-content/uploads/2021/12/810-3-35-.01.pdf) and [ALDOR’s deduction FAQ](https://www.revenue.alabama.gov/faqs/does-alabama-provide-for-a-federal-income-tax-deduction/) require the net liability after credits. A cash-basis taxpayer deducts eligible tax in the year paid. For an accrual taxpayer use the year imposed for uncontested tax that is subsequently paid. Contested tax must also be accrued and subsequently paid. Deduct it when the liability becomes fixed and certain, no later than the date of actual payment.

For a separate federal filer on the accrual basis operating across states, apply the ratio of Alabama allocated and apportioned income to total income computed under Alabama law. An Alabama loss yields no deduction. For an accrual-basis member of a federal consolidated group, allocate ordinary consolidated tax among members with positive separate federal taxable income in proportion to those positive incomes, then determine the Alabama share. No federal tax is apportioned when consolidated tax liability is zero or the group has a net operating loss. Check the separate minimum-tax and credit rules and any exceptional ratio before relying on a calculation. The deduction need not change dollar for dollar with the federal assessment.

**Related-party addback.** Under [Rule 810-3-35-.02(1) and (3)(c)–(d)](https://www.revenue.alabama.gov/wp-content/uploads/2021/12/810-3-35-.02.pdf), add back otherwise deductible related-member interest and intangible costs, direct or indirect, unless an exception applies. Related members include corporations on the same federal consolidated return. Check disregarded entities and partnerships separately, including whether a majority of their income enters the taxpayer’s federal return. Trace royalties or financing costs embedded in purchases or services. A management-fee label alone does not establish a deduction or an addback.

Test the following routes under [paragraphs (2) and (3)](https://www.revenue.alabama.gov/wp-content/uploads/2021/12/810-3-35-.02.pdf). For the first three, substantiate the exception to the Department’s satisfaction in the prescribed written attachment to the return. The [2025 Schedule AB instructions](https://www.revenue.alabama.gov/wp-content/uploads/2026/01/25f20cschabinstr.pdf) require separate recipient reporting.

- **Taxed income.** Check the same-year net income tax in Alabama, another US state or a foreign treaty country where the recipient is treaty-resident. Count only the amount included after allocation and apportionment. Exclude amounts offset or eliminated on a combined or consolidated return that includes the payer.
- **Purpose and activities.** Show both that avoiding Alabama tax was not a principal purpose and that the recipient was not primarily engaged in the specified intangible activities or related financing. Count the acquisition, use, licensing, maintenance, management, ownership, sale, exchange or other disposition of intangible property. If receipts from these activities or from financing related entities strictly exceed receipts from every other readily identifiable category, the exception fails. This can happen even below half of total receipts. For an indirect payment, test each recipient separately. If either the direct or indirect related member meets this test, the exception fails.
- **Unreasonableness.** Establish that the resulting liability bears no fair relation to Alabama presence, or trace corresponding payments through to unrelated parties. If corresponding third-party payments are less than total related receipts, first prorate by the fraction paid through. In paragraph (3)(h), example 1, $200 paid out of $400 received leaves $50 of the taxpayer’s $100 payment eligible before further limits. Disallow excess over the third-party rate. Use weighted rates for multiple lending or licensing arrangements. For interest, also exclude expense on debt above the federal group’s unrelated third-party debt-to-assets percentage. Combine applicable limits. Do not treat the whole related charge as eligible without that work.
- **Agreed alternative.** Obtain a written agreement with the Commissioner. Paragraph (3)(i) calls for a written request describing the facts and proposed terms at least ten weeks before filing. If that timing cannot be met, pay in full and request a refund in the application.

## Deadlines and filing

**Consolidated election.** [ALDOR’s consolidated filing rules](https://www.revenue.alabama.gov/individual-corporate/corporate-income-consolidated-filing/) require an affiliated group under IRC §1504 filing a consolidated federal return for the same year. Only Alabama nexus companies enter the state return. Compute each member’s Alabama taxable income separately and then combine those amounts. File Form 20C-CRE by the first election year’s return deadline including extensions. The election binds for 120 consecutive months. The consolidated filing fee is capped at $25,000 and due by the extended return deadline. [E-file the 20C-C and each 20C pro forma separately](https://www.revenue.alabama.gov/individual-corporate/tips-for-successfully-filing-an-alabama-20cc-and-20c-proforma/), include the full federal return with schedules and attachments, and check for a submission ID for each transmission.

**Calendar 2026, ordinary Form 1120 group.** Pay by April 15, 2027. The extra filing month under Act 2022-53 does not extend payment. May 15, 2027 falls on Saturday, so the unextended Alabama filing date is Monday, May 17, 2027 under the [business-day rule](https://www.revenue.alabama.gov/faqs/does-alabama-provide-for-a-federal-income-tax-deduction/) and [2027 state holiday schedule](https://personnel.alabama.gov/state-holidays/). File one month after the applicable federal deadline including extensions. If federally extended, submit Form 7004 with Form 20C or 20C-C. For other periods and federal forms check the [due-date table](https://www.revenue.alabama.gov/individual-corporate/due-dates/) and `al-corporate-income-tax`.

**IRS audit changes.** Under [Rule 810-3-40-.01(4)](https://www.revenue.alabama.gov/wp-content/uploads/2021/12/810-3-40-.01.pdf) and [ALDOR’s audit instructions](https://www.revenue.alabama.gov/faqs/what-are-the-reporting-requirements-as-the-result-of-an-irs-audit/), file an amended Form 20C for each affected tax period, showing additional tax or refund. Include the complete revenue agent’s report including applicable Forms 4549-A, 4549-B and 870, the original 20C and the federal 1120 as originally filed and/or amended. Consolidated groups also supply company-level IRS adjustments, Form 851, each company’s income statement spread and the consolidated federal 1120 as originally filed and/or amended.

Request an audit refund within one year of final IRS determination. ALDOR describes a separate one-year period after notification for its additional assessment. Neither period establishes the taxpayer’s general reporting deadline here.

## Penalties and interest

[Rule 810-3-40-.01(5)](https://www.revenue.alabama.gov/wp-content/uploads/2021/12/810-3-40-.01.pdf) specifies a 5% negligence penalty for failure to comply substantially with paragraph (4). The [2025 Form 20C instructions, line 21c](https://www.revenue.alabama.gov/wp-content/uploads/2026/01/25f20cinstr.pdf) describe late filing after extensions at the greater of 10% of tax due or $50, and late payment from the original due date at 1% per month or fraction, up to 25%. Check interest and estimate exposure separately. Do not use the historical schedule as a verified 2026 penalty calculation.

Common errors include treating an invoice as sufficient support, overlooking the deduction recomputation and applying the old three-factor method.

## Cross-border points

Check the recipient’s actual tax treatment and the payer’s Alabama sales independently. A recipient outside Alabama can still be a related member. For foreign income, test the treaty and residence conditions above before claiming the taxed-income exception. See `alabama-cross-border`.

## Worked examples

Both examples use hypothetical inputs. They isolate one effect each.

**Example 1: management fee paid to an out-of-state affiliate**

OpCo has $900,000 of income before an intercompany fee, Alabama sales of $900,000 and total sales of $2,000,000. It pays a $200,000 management fee to MgmtCo, which has no Alabama sales. Assume a fully deductible service fee with no embedded addback, unchanged sourcing and wholly apportionable income. Ignore the federal-tax deduction. The $5,850 reduction is for OpCo alone. A full addback would eliminate that reduction.

```oa-check
name: AL tax effect of an intercompany fee
inputs:
  income_before_fee: 900000
  fee: 200000
  al_sales: 900000
  total_sales: 2000000
  rate: 0.065
steps:
  - factor: al_sales / total_sales
  - tax_without_fee: income_before_fee * factor * rate
  - tax_with_fee: (income_before_fee - fee) * factor * rate
  - al_tax_reduction: tax_without_fee - tax_with_fee
expected:
  factor: 0.45
  tax_without_fee: 26325.00
  tax_with_fee: 20475.00
  al_tax_reduction: 5850.00
```

**Example 2: federal transfer-pricing adjustment flowing into Alabama**

The IRS adjusts an all-Alabama corporation’s income up by $100,000, raising its federal income tax by $21,000. Assume a separate accrual-basis filer with an uncontested increase subsequently paid, fully attributable to Alabama and deductible in that period. Assume the full adjustment reaches Alabama before that deduction, with no other changes. The increase in Alabama taxable income is $79,000 and the extra state tax is $5,135.

```oa-check
name: AL effect of a federal TP adjustment
inputs:
  adjustment: 100000
  extra_federal_tax: 21000
  factor: 1
  rate: 0.065
steps:
  - al_base_change: adjustment - extra_federal_tax
  - al_tax_change: al_base_change * factor * rate
expected:
  al_base_change: 79000.00
  al_tax_change: 5135.00
```

## Ask the client first

- Which charges cross into or out of each Alabama filer? Obtain agreements, benefit studies, invoices and recipient records.
- Does the group file Form 20C-C, and when did any binding election start?
- Did a section 482 adjustment change both taxable income and deductible federal tax?
- What sales enter each Alabama numerator? Check delivery and market sourcing for the particular receipts.

## Sources

| # | Source | URL | Read on |
|---|---|---|---|
| 1 | ALDOR corporate income tax, read for rate and single sales factor commencement | https://www.revenue.alabama.gov/tax-types/corporate-income-tax/ | 2026-12-21 |
| 2 | ALDOR due dates, read for C corporation calendar deadlines, payment and Form 7004 | https://www.revenue.alabama.gov/individual-corporate/due-dates/ | 2026-12-21 |
| 3 | ALDOR federal deduction and corporate due-date FAQs, read for net liability, allocation, original due date and weekend rollover | https://www.revenue.alabama.gov/faqs/does-alabama-provide-for-a-federal-income-tax-deduction/ | 2026-12-21 |
| 4 | ALDOR consolidated filing, read for eligible group, nexus, computation, binding period and fee | https://www.revenue.alabama.gov/individual-corporate/corporate-income-consolidated-filing/ | 2026-12-21 |
| 5 | ALDOR electronic filing tips, read for separate submissions and federal attachments | https://www.revenue.alabama.gov/individual-corporate/tips-for-successfully-filing-an-alabama-20cc-and-20c-proforma/ | 2026-12-21 |
| 6 | Rule 810-3-35-.02, addbacks, read for paragraphs (1)–(3), embedded payments, exceptions and examples | https://www.revenue.alabama.gov/wp-content/uploads/2021/12/810-3-35-.02.pdf | 2026-12-21 |
| 7 | Schedule AB instructions, 2025, read for general instruction 1 on separate recipients | https://www.revenue.alabama.gov/wp-content/uploads/2026/01/25f20cschabinstr.pdf | 2026-12-21 |
| 8 | Form 20C instructions, 2025, read for pages 3–4, federal starting point, Schedule A and historical penalties | https://www.revenue.alabama.gov/wp-content/uploads/2026/01/25f20cinstr.pdf | 2026-12-21 |
| 9 | ALDOR audit reporting FAQ, read for RAR package, group attachments, refund and assessment periods | https://www.revenue.alabama.gov/faqs/what-are-the-reporting-requirements-as-the-result-of-an-irs-audit/ | 2026-12-21 |
| 10 | Rule 810-3-35-.01, federal tax, read for paragraphs (1)–(3), timing, loss and allocation rules | https://www.revenue.alabama.gov/wp-content/uploads/2021/12/810-3-35-.01.pdf | 2026-12-21 |
| 11 | Rule 810-3-40-.01, reporting, read for paragraphs (4) and (5), amended returns and negligence | https://www.revenue.alabama.gov/wp-content/uploads/2021/12/810-3-40-.01.pdf | 2026-12-21 |
| 12 | State Personnel Department holiday calendar, read for 2027 state closures around the April and May deadlines | https://personnel.alabama.gov/state-holidays/ | 2026-12-21 |

Not yet confirmed for use here: any compulsory unitary combination, separate ownership tests or water’s-edge treatment of foreign affiliates, transaction-specific sourcing, a general deadline for reporting federal changes, a separate transfer-pricing documentation regime or penalty, current interest amounts and final 2026 form fields and late-filing or late-payment computations. Check this point with one of our partner accountants.

<!-- openaccountants-cta-block -->

---

## Talk to a verified accountant

This guide is maintained by the OpenAccountants network -- accountants who put
their name behind the tax answers AI gives people. The live, always-current
version (and the professional behind it) is at openaccountants.com.

> **General reference only.** This document does not constitute tax, legal, or
> financial advice. Verify figures against the cited primary sources or with a
> licensed professional before relying on them.
