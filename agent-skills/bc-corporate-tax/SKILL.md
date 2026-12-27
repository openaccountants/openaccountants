---
name: bc-corporate-tax
description: "Prepare a federal T2 corporation return with British Columbia tax: Schedule 1 and GIFI, Schedule 5, BC Schedule 427, small business deduction and business-limit reductions, payment versus filing dates."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/bc-corporate-tax"
  jurisdiction: "CA-BC"
  tax_year: "2026"
  last_updated: "2026-12-09"
---

# Federal T2 with British Columbia corporation income tax

> General reference only. Establish the corporation's facts, period, applicable law and filing authority before using the method. No election, signature, credit entitlement or filing is made by this Guide.

## Who this applies to

Use this method for an ordinary Canadian-resident corporation with a documented BC permanent establishment. The worked calculations concern a whole-year CCPC with ordinary Canadian active-business income, full federal abatement, no special credits and no current investment or personal-services-business income. Incorporation, a mailing address or a bank label alone does not prove residence, CCPC status, a permanent establishment or active-business classification.

Resident corporations generally file a T2 every year even if inactive or no tax is payable; the CRA lists exceptions for tax-exempt Crown corporations, Hutterite colonies and corporations registered as charities throughout the year. Special entities, nonresidents, substantive CCPCs, foreign permanent establishments and disputed classifications need their own method. [T2 scope](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-before-you-start.html).

BC tax is administered on the federal T2. A BC corporation does not use Alberta's separate AT1 or Quebec's CO-17 method for its BC tax. The actual 2026-and-later T2 is available, but its publication warning says it may contain changes not yet law: a form field alone does not enact a proposal. Only the supported ordinary rules below are adopted. [Provincial administration](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/provincial-territorial-corporation-tax.html); [October2026 T2](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2/t2-10-26e.pdf).

## Rates, bands and thresholds

| Ordinary eligible income / limit | Rule | Official source |
| --- | --- | --- |
| Federal Part I basic tax | 38%; ordinary full federal abatement reduces this to 28% before the relevant deduction/reduction | [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/corporation-tax-rates.html); [T2 Part I](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2/t2-10-26e.pdf) |
| Federal SBD | 19% of the eligible minimum; ordinary net rate 9% | [SBD method](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-chapter-4-page-4-t2-return.html) |
| Ordinary full-rate federal income | Net15% after the applicable general tax reduction; do not stack that reduction on SBD income | [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/corporation-tax-rates.html); [General reduction](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2/t2-10-26e.pdf) |
| BC lower / higher rates | 2% /12% on the respective bases, before credits | [BC rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/provincial-territorial-corporation-tax/british-columbia-provincial-corporation-tax.html); [BC worksheet](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2sch427/t2sch427-22e.pdf) |
| Ordinary full-year business limit | $500,000 before association, short-year, capital/passive-income reduction and assignment | [Business limit](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-chapter-4-page-4-t2-return.html) |
| Capital reduction band | $10 million–$50 million for the supported post-April2022 regime; use the correct capital period and group | [Capital reduction](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-chapter-4-page-4-t2-return.html) |
| Passive-income reduction band | AAII $50,000–$150,000; at the full limit, reduction is $5 per excess $1 above $50,000 | [Passive reduction](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-chapter-4-page-4-t2-return.html); [Reduction formula](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2/t2-10-26e.pdf) |

The often-quoted11% small-business or27% general combined rates are arithmetic summaries only where the federal and BC income bases and eligibility actually match. They are not rates for every receipt, investment income or personal-services income.

## The base

### 1. Reconcile the accounts to tax income

Prepare the trial balance, income statement, balance sheet and retained-earnings reconciliation. Report GIFI at the same detail as the accounts, with notes and Schedule 141. The ordinary software package includes the appropriate financial-information fields; Schedule 100 is the balance-sheet information and125 the income statement. A corporation inactive throughout the year with no balance-sheet or income-statement information has the stated GIFI attachment exception; inactivity does not by itself waive the T2. [GIFI preparation](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/corporation-income-tax-return/completing-your-corporation-income-tax-t2-return/general-index-financial-information-gifi/preparing-your-financial-statements-using-gifi.html).

Use Schedule 1 to bridge book income after tax to income for tax purposes: add taxable items/non-allowable expenses and subtract non-taxable items/eligible deductions in their proper fields. Do not substitute book depreciation for a supported tax CCA claim or deduct charitable gifts at both stages. Carry the reconciled result to T2line300. Apply only established donations, deductible dividends, available losses and other deductions in the form's order; line 360 is taxable income, with the prescribed zero floor and any applicable additions. Underlying asset classes, loss restrictions and credit qualifications must be established before they enter this bridge. [Schedule 1 and taxable-income bridge](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-chapter-3-page-3-t2-return.html); [T2 taxable-income fields](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2/t2-10-26e.pdf).

### 2. Calculate the federal small business deduction

Whole-year CCPC status is a gateway. Use Schedule 7 to establish eligible Canadian active-business income at line 400. Specified investment business, personal services business, specified corporate/partnership income and their exceptions are separate legal classifications; unknown income does not become SBD income by default.

Line405 is the SBD taxable-income base, which can differ from line 360 where foreign tax credits or exempt income apply. Obtain the actual adjusted base instead of automatically using book profit. Determine line 410 from the ordinary limit or Schedule 23 allocation. Associated corporations share the limit; the percentages cannot exceed 100%. A tax year shorter than 51 weeks uses actual days/365. An asserted absence of association requires the ownership/control record. [Eligibility and business-limit fields](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-chapter-4-page-4-t2-return.html).

Apply the **greater of** the taxable-capital and passive-income reductions, not their sum. For an ordinary full-year unassociated corporation, letL be the otherwise available limit. The capital reduction followsL×excess over $10 million/ $40 million, using the prescribed capital year; passive reduction followsL×excess AAII over $50,000/$100,000. Negative excesses contribute no reduction; floor the resulting limit at zero. For a smaller allocated limit, scale the reduction to that limit rather than subtracting a full $500,000-limit reduction.

Use prior-year taxable capital if unassociated in both years, current-year capital if unassociated now but associated in the prior year, and the applicable Schedule 23 group rules if associated now. AAII uses each relevant corporation's years ending in the **preceding calendar year**, not current bank interest alone. Deduct any valid business-limit assignment from the reduced limit to obtain line 428. Complex association, short-year/group/assignment interaction or unclassified AAII remains non-usable until its actual rules and amounts are established. [T2 reduction fields and notes](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2/t2-10-26e.pdf).

Federal SBD=19%×least of lines400,405,410,428; enter line 430. For the ordinary facts stated in this Guide, federal tax is9% on SBD-eligible income plus15% on the remaining eligible full-rate income. The general-reduction calculation excludes the SBD base and also identifies other excluded categories; a failure to qualify for SBD does not automatically make PSB or investment income ordinary 15% income. [SBD minimum](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-chapter-4-page-4-t2-return.html); [General reduction and Part I](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2/t2-10-26e.pdf).

### 3. Allocate and calculate the BC tax

First establish BC taxable income. If BC is the only permanent-establishment jurisdiction, Schedule 427 uses T2line360. Otherwise use the BC taxable-income allocation in Schedule 5Part1. Schedule 5 is required for multiple provincial/territorial permanent establishments, including the corporation's partnership establishments, even without taxable income; it is also required for the specified provincial-credit/other-tax cases. Do not assume a BC mailing address means100% allocation. The underlying permanent-establishment and revenue/payroll sourcing rules need to be established for a disputed allocation. [Schedule 5 requirement](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/provincial-territorial-corporation-tax/you-have-complete-schedule-5.html); [BC worksheet notes](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2sch427/t2sch427-22e.pdf).

For an ordinary corporation outside the credit-union adjustment, Schedule 427 takes **least of T2lines400,405,428**, then multiplies by **BC taxable income / taxable income for all provinces** to find BC lower-rate income. Its denominator includes territories and the named offshore jurisdictions. The remainder of BC taxable income uses the higher rate. For a positive BC-only Canadian base, the ratio is1. Do not allocate a fresh $500,000 to BC or blindly reuse the whole federal SBD base in a multi-jurisdiction return. Zero/negative denominators and special entities require their applicable treatment.

BC tax before credits=2%×BC lower-rate income+12%×BC higher-rate income. Schedule 427 is a **worksheet**, not a required filed schedule. If Schedule 5 is required, enter BC tax at its line 240, apply only supported credits and carry the Schedule 5 net: positive line 255 to T2line760, negative refundable-credit result to line 812. If Schedule 5 is not required, the BC tax goes directly to line 760. [Complete BC calculation](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2sch427/t2sch427-22e.pdf); [Reporting net provincial tax](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/provincial-territorial-corporation-tax.html).

### 4. Reconcile and review the complete return

Carry federal Part I to line 700 and include every separately applicable federal tax part before totaling tax with BC. Reconcile supported refunds, withholding and actual instalments; instalments are reported at line 840. Do not claim an estimate twice or treat a refund as a reduced income-tax rate. Check the identity, year, residence, CCPC/control changes, schedules, notices and continuity balances before the authorized officer signs. The return's certification belongs to that human. [Tax and credit summary/certification](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2/t2-10-26e.pdf).

A result is not final if current investment/dividend income, RDTOH, PartIV, PSB, special manufacturing, foreign-tax, SR&ED or other credit facts remain unclassified. The ordinary two-rate examples do not compute those liabilities. BC's announced manufacturing/processing investment credit is not awarded from an announcement or list of possible credits. [BC credit list and notice](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/provincial-territorial-corporation-tax/british-columbia-provincial-corporation-tax.html).

## Deadlines and filing

The T2 filing deadline is **six months after year-end**. For a month-end year-end use the last day of the sixth month; otherwise use the same day of that month. Apply the CRA's weekend/recognized-holiday rule. A tax refund normally requires a return within three years after year-end; special relief/reappropriation is a separate decision. [Filing and refund timing](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-before-you-start.html).

The ordinary balance is due **two months** after year-end. For the stated tax parts it is **three months** only if the corporation was a CCPC throughout the year, claimed SBD in the current or prior year, and passes the applicable prior taxable-income/business-limit test. For a corporation unassociated during the current year, previous-year taxable income must not exceed its business limit for that previous year. If associated during the current year, the sum of taxable incomes for all associated corporations’ last years ending in the preceding calendar year must not exceed the sum of their business limits for those years. Use income before specified future-tax consequences such as loss carrybacks; amalgamations/wind-ups need their special rules. Filing in six months does not defer payment. [Complete balance-due conditions](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/corporation-payments/paying-your-balance-corporation-tax/balance-day.html).

Corporations generally pay monthly instalments unless the total of Parts I, VI, VI.1 and XIII.1 tax for either the current or previous year is $3,000 or less. The ordinary monthly first payment is due one month minus a day from the tax-year start, with later payments on the same day each following month; apply the CRA weekend/recognized-holiday rule. Quarterly treatment requires the small-CCPC conditions and is not automatic. This Guide does not choose a quarterly safe harbour or compute missing instalment-period facts. Reconcile actual receipts before claiming payments. [Payments and instalments](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-before-you-start.html).

Use CRA-certified software and the applicable electronic-filing route. The CRA lists exceptions for insurance, nonresident, functional-currency and section149-exempt corporations; an ordinary CCPC is not excused merely because tax is low. A transmitter needs the year'sT183CORP authorization, retained rather than sent to CRA. A printable bar-code return is still paper and can incur the electronic-filing penalty; it is not a general workaround. Preserve acceptance, the complete return and separate payment evidence; no credentials or live submission are supplied here. [Electronic filing and authorization](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-before-you-start.html).

## Penalties and interest

Ordinary late-filing penalty is5% of tax unpaid at the filing deadline plus1% for each complete late month, at most12 months. The greater repeat penalty requires both a demand and a failure-to-file penalty in one of the preceding three tax years:10% plus2% per complete month, at most20 months. Large/nonresident/special penalties are separate. Mandatory electronic-filing noncompliance carries its stated $1,000 penalty. These rules do not cancel late-payment interest or establish discretionary relief. Retain the actual notice, unpaid base and dates; no current interest-rate figure is inferred. [Penalty conditions](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-before-you-start.html).

## Cross-border points

The ordinary computation assumes Canadian residence and properly established Canadian provincial allocation. Foreign permanent establishments can change abatement and income allocation; foreign credits alter the SBD taxable-income base. Nonresidents, functional-currency elections, foreign affiliates, treaty positions, withholding, acquisition-of-control losses and multi-tier partnerships require their own operative rules. Their presence holds the affected final result rather than forcing the ordinary 9%/15% matrix.

## Two worked examples that recompute

Both examples stipulate BC-only Canadian operations, whole-year unassociated CCPC status, a full365-day year, eligible Canadian active income equal to taxable income, no assignments, full abatement and no other tax, credits, current investment income or CCA/loss disputes.

**All income qualifies.** Taxable income $300,000; otherwise available and unreduced business limit $500,000. SBD base=$300,000. Federal tax=$27,000; BC tax=$6,000; combined before credits/payments=**$33,000**. [SBD](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-chapter-4-page-4-t2-return.html); [BC rate/base](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2sch427/t2sch427-22e.pdf).

```oa-check
name: BC-only CCPC fully eligible active income
inputs:
  income: 300000
  business_limit: 500000
  federal_small: 0.09
  federal_general: 0.15
  bc_small: 0.02
  bc_general: 0.12
steps:
  - small: min(income, business_limit)
  - higher: income - small
  - federal: small * federal_small + higher * federal_general
  - bc: small * bc_small + higher * bc_general
  - combined: federal + bc
expected:
  small: 300000
  higher: 0
  federal: 27000
  bc: 6000
  combined: 33000
```

**Prior AAII reduces the limit.** Current active taxable income $400,000; otherwise available limit $500,000; properly determined prior-calendar-year AAII $100,000; no capital reduction. Passive reduction=$250,000; remaining limit/SBD base=$250,000; higher-rate income=$150,000. Federal tax=$45,000 and BC tax=$23,000; combined=**$68,000**. The prior AAII is a limit input, not current investment income silently taxed under this example. [Reduced business limit](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2/t2-10-26e.pdf); [BC calculation](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2sch427/t2sch427-22e.pdf).

```oa-check
name: BC-only CCPC passive-income business-limit reduction
inputs:
  income: 400000
  limit: 500000
  prior_aaii: 100000
  aaii_start: 50000
  aaii_band: 100000
steps:
  - passive_reduction: limit * (prior_aaii - aaii_start) / aaii_band
  - reduced: max(0, limit - passive_reduction)
  - small: min(income, reduced)
  - higher: income - small
  - federal: small * 0.09 + higher * 0.15
  - bc: small * 0.02 + higher * 0.12
  - combined: federal + bc
expected:
  passive_reduction: 250000
  reduced: 250000
  small: 250000
  higher: 150000
  federal: 45000
  bc: 23000
  combined: 68000
```

## Ask the client first

1. Actual tax-year dates, residence, whole-year CCPC/control history and permanent establishments, including partnerships?
2. Financial statements/trial balance, GIFI, book-to-tax reconciliation, assets/CCA and available loss/donation balances?
3. Active versus investment/PSB/specified income, foreign credits and actual line 405 adjustments?
4. Complete associated-group record, allocated limit, relevant capital periods, preceding-calendar-year AAII, short years and assignments?
5. Provincial allocation evidence, BC worksheet, actual credit certificates and other tax parts?
6. Prior/current instalments, balance-due eligibility, notices, authorization, signature and acceptance records?

## Mistakes to avoid

- 2026-12-09: BC tax is part of the T2; Schedule 427 is a worksheet, Schedule 5 is conditional, and neither the business limit nor a three-month balance date is automatic. Do not add the two business-limit reductions or stack the general reduction on SBD income.

## Sources

| Official source and actual read scope | URL | Read on |
| --- | --- | --- |
| Read for ordinary resident filing, electronic exceptions/authorization, deadlines/refunds, instalment gate and actual penalty conditions only; specialized branches excluded | https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-before-you-start.html | 2026-12-09 |
| Read for Schedule 1bridge and line 300/360 ordering; detailed CCA/loss/credit entitlement bodies not awarded | https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-chapter-3-page-3-t2-return.html | 2026-12-09 |
| Read for ordinary CCPC/active-income gateway, minimum bases, line 405 adjustments, limit sharing/short year/reductions/assignments; special statuses remain unresolved if unknown | https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-chapter-4-page-4-t2-return.html | 2026-12-09 |
| Read for BC2/12rates/500000limit, reporting and announced-credit boundary | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/provincial-territorial-corporation-tax/british-columbia-provincial-corporation-tax.html | 2026-12-09 |
| Read for complete ordinary worksheet/BCallocation ratio/notes/rates/reporting; credit-union adjustment excluded | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2sch427/t2sch427-22e.pdf | 2026-12-09 |
| Read for complete requirement tests, loss-year Part 1, provincial allocation and line 255net reporting; disputedPE and detailed sourcing not awarded | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/provincial-territorial-corporation-tax/you-have-complete-schedule-5.html | 2026-12-09 |
| Read for CRAprovincial administration and conditional directline760 versusSchedule5net/line 812 | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/provincial-territorial-corporation-tax.html | 2026-12-09 |
| Read for financial-detail/notes/software and inactive-no-financial-information exception; no fabricated paper-filing eligibility | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/corporation-income-tax-return/completing-your-corporation-income-tax-t2-return/general-index-financial-information-gifi/preparing-your-financial-statements-using-gifi.html | 2026-12-09 |
| Read for complete2-versus3month conjunctions and priorincome/group/future-consequences/special-event qualifications | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/corporation-payments/paying-your-balance-corporation-tax/balance-day.html | 2026-12-09 |
| Read for actualOctober2026form identity/warning, taxableincome/SBD/reductionnotes, general-reduction exclusions and PartI/summary/certification fields; other newlyproposed/specialrules not adopted | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2/t2-10-26e.pdf | 2026-12-09 |
| Read for completed native ordinary 15/9context from immutable acceptedab-corporate-tax row06; actualpriorreader30Nov2026, checkedonceagainstnew ordinaryT2fieldcontext, not a new9Dec Source read | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/corporations/corporation-tax-rates.html | 2026-11-30 |

Not yet confirmed: actual residence/CCPC/association/PE and special-classification findings, disputed apportionment, full CCA/loss/foreign/PSB/investment/RDTOH/PartIV/credit methods, eligibility of announced credits, quarterly instalment choice, historical straddlers, relief/elections and actual portal/submission/payment outcomes. Do not issue a final liability where an unresolved item affects it.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-09. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `bc-corporate-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/bc-corporate-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
