---
name: pa-local-eit
description: "Pennsylvania local earned income tax for 2026. Compare employee rates, screen temporary worksites and Philadelphia wage, earnings and net profits taxes, and distinguish city filing in 2027 from local estimates. Statewide calculations and dates on hold. Covers Act 32, PSD codes, Berkheimer and Keystone collector questions by referral."
version: "1.1"
jurisdiction: US-PA
tax_year: 2026
last_updated: 2026-12-20
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
type: computation
depends_on:
  - pa-income-tax
  - pa-payroll
---

# Pennsylvania local earned income tax (Act 32) and the Philadelphia wage and net profits taxes, tax year 2026

> **Local draft awaiting verification.** No accountant approval. Do not file, allocate tax or set payment dates from the statewide examples. This draft supports withholding comparisons and Philadelphia triage only.

## Scope and who this is for

For Pennsylvania residents and nonresidents with employment, sole proprietor, single-member LLC or partnership income. Confirm the entity and tax base before calculating any earned income tax (EIT). Refer employer registration, deposits, W2-R and Local Services Tax (LST) limits to `pa-payroll` and the PA-40 to `pa-income-tax`. Keep per capita, occupation, mercantile, business privilege and Pittsburgh employer taxes outside this calculation.

## Ask the client first

Collect each home and work address, move dates, home office location and length of temporary assignments. Obtain W-2 boxes 1, 16 and 18–20, deferral records, Schedule C, partnership K-1s and losses. Reconcile withholding, Philadelphia and other-state tax, Schedule G-L credits, 2025 local liability and the dates and amounts of 2026 estimates.

## The method, step by step

1. Use [DCED’s Address Search instructions](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) for home and work. For ordinary PA employment, complete the Residency Certification Form on hire and notify the employer of name or address changes. Check the out-of-state exception below. Confirm both six-digit political subdivision (PSD) codes, the tax officers and the rates for the actual dates. No rate lookup has been performed here.
2. For ordinary local employee withholding compare the Total Resident EIT Rate with the Work Location Non-Resident EIT Rate. Withhold at the higher rate and remit to the worksite collector under the ordinary rule. This comparison alone cannot establish the final distribution.
3. For combined EIT filing across multiple collection districts, confirm the election first. Combined filing and remittance are electronic and monthly. The election excludes LST. See [DCED’s employer FAQs](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/).
4. Separate Philadelphia before using the general comparison. Refer final liability and credits if either address or any service period involves the city.

### Rates, bands and thresholds

Standard rates only. Refer special rates, refunds and payroll spanning a rate change.

| Item | Amount or rule | Condition | Source |
| --- | --- | --- | --- |
| Local EIT | Compare both address rates | No assumed municipal rate | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| Philadelphia Wage Tax, January through June 2026 | 3.74% resident, 3.43% nonresident | Rates effective 1 July 2025 | [Wage Tax](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/) |
| Philadelphia Wage Tax, from 1 July 2026 | 3.735% resident, 3.425% nonresident | Check the pay period boundary | [Wage Tax](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/) |
| Philadelphia Earnings Tax | Resident rate fell from 3.74% to 3.735%, nonresident from 3.43% to 3.425% | For 2026 returns filed in 2027, refer timing and any split | [Revenue notice](https://www.phila.gov/2026-06-11-what-you-need-to-know-about-changes-to-phillys-use-and-occupancy-tax/) |
| Philadelphia Net Profits Tax (NPT), 2025 | 3.74% resident, 3.43% nonresident | Ordinary return date 15 April 2026 | [NPT](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/net-profits-tax/) |
| Philadelphia NPT, 2026 | 3.735% resident, 3.425% nonresident | Annual rate for 2026 filed in 2027 | [Revenue notice](https://www.phila.gov/2026-06-11-what-you-need-to-know-about-changes-to-phillys-use-and-occupancy-tax/) |
| Current-year NPT estimates | Two payments of 25% of prior-year NPT | 15 April and 15 June | [NPT](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/net-profits-tax/) |

## Boundary and exception table

| Situation | Rule | Source |
| --- | --- | --- |
| Out-of-state home, ordinary PA work | Resident PSD 880000 and resident rate 0%. Apply worksite nonresident EIT and check LST separately | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| PA resident physically works only outside PA for an out-of-state employer | DCED does not require this employer to complete the Residency Certification Form or withhold local EIT. Courtesy withholding is optional. Otherwise the employee handles quarterly estimates with the home collector | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| Temporary assignments with no single place of employment | Compare resident rate against nonresident rate at employer’s permanent home office below 90 consecutive days, job location at 90 or more. Philadelphia is separate | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| Philadelphia resident works elsewhere in PA | City resident withholding and payment to the city. Act 32 does not apply here | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| PA employer and work in Philadelphia | Withhold at city resident or nonresident rate as applicable and remit to city | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| Pay period spans 1 July 2026 | Hold the changeover until allocation is confirmed | [Wage Tax](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/) |

### Defaults when a fact is missing

Never infer a rate or PSD from ZIP code alone. Blank local boxes require a payroll reconciliation. Do not presume either zero withholding or that Box 16 is the final local base. Refer any Philadelphia return.

### Red flags

- Check federal and PA wages against elective 401(k) deferrals before accepting equal wages.
- A home-based employee can have a PA worksite. Do not extend the physically-outside-PA answer to case 4.
- [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) says quarterly employer filings and remittances fall within 30 days of quarter-end. The old last-day-of-next-month instruction can give a different date. Hold the deadline until resolved, including for quarters ending in June, September and December. Never copy an employer calendar into an individual estimate schedule.

## Worked cases

All local rates and bases are assumed. The comparisons below do not establish tax eligibility, allocation, safe harbours or deadlines.

**Case 1. Resident commuting within Pennsylvania.** Assume PA wages of $82,500 including a $2,500 401(k) deferral. With home at 1.7% and work at 1.0%, the higher rate gives $1,402.50. With home at 1.0% and work at 2.0%, it gives $1,650.00. The original model assigns all to home in the first scenario and splits the second into $825.00 each. Both destinations and the base remain unverified.

```oa-check
name: PA local EIT 2026, higher-of rule and the split
inputs:
  wages: 82500
  home: 0.017
  work: 0.010
  home_b: 0.010
  work_b: 0.020
steps:
  - withheld_a: wages * max(home, work)
  - withheld_b: wages * max(home_b, work_b)
  - home_share_b: wages * home_b
  - work_share_b: withheld_b - home_share_b
expected:
  withheld_a: 1402.50
  withheld_b: 1650.00
  home_share_b: 825.00
  work_share_b: 825.00
```

**Case 2. Self-employed resident comparing estimates.** Assume 2026 PA Schedule C net profit of $74,500, a 1.0% resident rate, no wages and 2025 local tax of $640. The model gives $745. Comparing 100% of prior tax with 90% of current tax gives $640 versus $670.50. The latter divided by four is $167.625. Four amounts rounded half-up to $167.63 total $670.52. The lower model amount gives four payments of $160 and a remaining $105. Neither option is cleared as a safe harbour or payment instruction.

```oa-check
name: PA local EIT 2026 estimates, prior-year vs current-year harbour
inputs:
  net_profit: 74500
  rate: 0.010
  prior_tax: 640
steps:
  - tax_2026: net_profit * rate
  - harbour_prior: prior_tax
  - harbour_current: tax_2026 * 0.90
  - required: min(harbour_prior, harbour_current)
  - quarterly: required / 4
  - balance_with_return: tax_2026 - required
expected:
  tax_2026: 745.00
  harbour_current: 670.50
  required: 640.00
  quarterly: 160.00
  balance_with_return: 105.00
```

**Case 3. Philadelphia nonresident across 1 July 2026.** A suburban resident earns $97,500 evenly, all for city work. Assume separate wage payments on each side of the change and [standard rates](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/). January through June gives $48,750 × 3.43% = $1,672.125. July through December gives $48,750 × 3.425% = $1,669.6875. The combined $3,341.8125 rounds to $3,341.81. Rounding each half separately to cents, half up, gives $1,672.13 + $1,669.69 = $3,341.82. Reconcile actual withholding and refer the home credit.

**Case 4. Remote employee.** A Lehigh County resident works from home for a California employer that withheld no local tax. At the assumed 1.0%, $148,000 of PA wages gives $1,480, or $370 if divided equally into four parts. Confirm employer duties, personal payment obligations and dates separately.

**Case 5. Move on 10 August 2026.** The original model gives August to B. On $60,000, A at 1.0% for 7/12 gives $350 and B at 1.5% for 5/12 gives $375. Do not use this allocation without verifying the domicile and move-day rules.

## When to refuse or refer

- Philadelphia wage, earnings, net profits, BIRT and School Income Tax returns, refund petitions, and any credit between Philadelphia tax and another municipality's EIT.
- Pittsburgh's payroll expense tax and other employer-side city taxes.
- Credits for other states' tax where the PA-40 Schedule G-L credit and the local credit interact (section 317(g)), and dual residents.
- Part-year residents with income in more than one Pennsylvania locality and more than one tax officer.
- Collector notices, assessments, appeals and penalty disputes.
- Any request to use a remembered or prior-year local rate: refuse and look it up by address.
- S corporation owners' reasonable compensation questions and stock compensation timing.

## Filing and payment

- [Philadelphia Wage Tax](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/) covers city resident employees wherever they work and nonresidents working in the city. The fourth-quarter 2026 reconciliation and schedules go through the Philadelphia Tax Center by **1 February 2027**. The city no longer requires an annual reconciliation. The amount withheld determines how often the employer must pay. The quarterly reconciliation has its own schedule.
- If an employer did not withhold city Wage Tax on covered compensation, refer the employee for [Earnings Tax filing and payment through the Philadelphia Tax Center](https://www.phila.gov/2026-06-11-what-you-need-to-know-about-changes-to-phillys-use-and-occupancy-tax/).
- [City NPT](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/net-profits-tax/) covers resident business profits even outside the city and nonresident business in the city. A loss still requires a return. The ordinary annual date for 2026 is **15 April 2027**. The automatic initial filing extension of up to 60 days does not extend payment. Refer further extensions, BIRT and entity questions. Keep current-year estimates separate.

### Statewide rules on hold

Do not use the previous instructions on Act 511 of 1965, Chapter 5 and Act 32 of 2008 until the following are verified.

- Sections 311 and 501. Confirm municipal and school levies, caps, sharing, nonresident status and taxable compensation under Tax Reform Code section 303. Check wage deferrals, employee expenses, loss offsets, military service, clergy housing, investment income, farm assets and entity treatment.
- Sections 317 and 501. Resolve home and work allocation, other-state and local credits, overlapping periods, limits, Schedule G-L priority and Sterling Act questions.
- Section 502. Resolve move day and split months, declaration, instalment and final dates, unwithheld wages, first income in August, cessation, safe harbours after withholding, rounding, last-instalment alternative, fiscal years, holidays and waivers.
- Sections 319, 509 and 512. Verify assessments and fraud exceptions, penalties, employer statements and filing deadlines. Confirm resident collector, W-2 attachments, payment channels, extensions and receipts.

## Completion checklist

- [ ] Verify home and work addresses, rates and exact periods.
- [ ] Reconcile wages, net profits, exclusions and withholding.
- [ ] Resolve credits, domicile, estimates and annual deadlines before filing.
- [ ] Separate Philadelphia withholding, quarterly reconciliation and annual NPT.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| DCED, Local Withholding Tax FAQs. Read for the higher-of rule, PSD codes, out-of-state employers, PSD 880000, temporary job sites, single collector and Philadelphia. | https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/ | 2026-12-20 |
| City of Philadelphia, Wage Tax (employers). Read for the rate history (3.735% and 3.425% from 1 July 2026; 3.74% and 3.43% from 1 July 2025), quarterly filing and no annual reconciliation. | https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/ | 2026-12-20 |
| City of Philadelphia, Net Profits Tax. Read for who pays, the 2025 rates (3.74% and 3.43%), due date and the 15 April and 15 June estimates at 25% of the prior year's tax. | https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/net-profits-tax/ | 2026-12-20 |
| City of Philadelphia, "What you need to know about changes to Philly's Use and Occupancy Tax" (11 June 2026). Read for the 2026 wage, earnings and net profits tax rates (3.735% and 3.425%). | https://www.phila.gov/2026-06-11-what-you-need-to-know-about-changes-to-phillys-use-and-occupancy-tax/ | 2026-12-20 |

Not yet confirmed: current state statutory rules for the tax base, eligibility, distribution, credits, part-year moves, estimates, filing and enforcement. No live local rate lookup, city straddle rule, Sterling Act credit, remote-employer determination, special rate, collector procedure or deadline resolution. See the statewide holds above.
