---
name: pa-local-eit
description: "Pennsylvania local earned income tax for 2026. Compare employee rates, screen temporary worksites and Philadelphia wage, earnings and net profits taxes, and distinguish city filing in 2027 from local estimates. Gives the tax base, the no-loss rule, credits, part-year method, quarterly estimates and the 15 April annual return. Covers Act 32, PSD codes, Berkheimer and Keystone collector questions by referral."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/pa-local-eit"
  jurisdiction: "US-PA"
  tax_year: "2026"
  last_updated: "2026-12-24"
---

# Pennsylvania local earned income tax (Act 32) and the Philadelphia wage and net profits taxes, tax year 2026

> **General reference only.** No accountant approval. Statewide rules here come from the state's local tax pages and its standard forms, not from the text of the Local Tax Enabling Act, which could not be read. Points that need the Act are listed under "Not confirmed from the Act". Get professional review before filing.

**Answer first.** A Pennsylvania resident who lives outside Philadelphia, in a place that levies the tax, owes local earned income tax (EIT) on wages and business profit at the rate for their home address. That person files a local return by 15 April even if the employer withheld all of it. Employers withhold the higher of the home resident rate and the work nonresident rate. Pay with no local withholding, and business profit, need quarterly estimates. A business loss does not reduce wages. Philadelphia residents pay the city's own taxes instead, and this return rule does not apply to them. Sources: [annual return instructions](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777); [DCED FAQs](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/).

**Quick reference, tax year 2026**

| Item | Rule | Source |
| --- | --- | --- |
| Annual local return | 15 April 2027 for everyone subject to the tax, even if no tax is due. File with the collector for every district lived in during the year | [Annual return, A.1 and A.2](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777) |
| Quarterly estimates | Required if you expect net profits or wages without local withholding. The Lancaster collector uses 15 April, 15 July and 15 October 2026 and 15 January 2027. Confirm the dates with your own collector | [Annual return, line 11](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777); [Lancaster collector](https://www.lctcb.org/wp-content/uploads/2026-Estimated-Payment-Instructions.pdf) |
| Employer quarterly return | Within 30 days after the quarter ends | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| Employer annual reconciliation (W2-R) | By the last day of February | [Form W2-R](https://dced.pa.gov/download/w2r-annual-reconciliation-earned-income-tax-pdf/?wpdmdl=57776) |
| Business loss against wages | Not allowed | [Annual return, lines 5 and 6](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777) |

## Scope and who this is for

For Pennsylvania residents and nonresidents with employment, sole proprietor, single-member LLC or partnership income. Confirm the entity and tax base before calculating any earned income tax (EIT). Refer employer registration, deposits, W2-R and Local Services Tax (LST) limits to `pa-payroll` and the PA-40 to `pa-income-tax`. Keep per capita, occupation, mercantile, business privilege and Pittsburgh employer taxes outside this calculation.

## Ask the client first

Collect each home and work address, move dates, home office location and length of temporary assignments. Obtain W-2 boxes 1, 16 and 18–20, deferral records, Schedule C, partnership K-1s and losses. Reconcile withholding, Philadelphia and other-state tax, Schedule G-L credits, 2025 local liability and the dates and amounts of 2026 estimates.

## The method, step by step

1. Use [DCED’s Address Search instructions](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) for home and work. For ordinary PA employment, complete the Residency Certification Form on hire and notify the employer of name or address changes. Check the out-of-state exception below. Confirm both six-digit political subdivision (PSD) codes, the tax officers and the rates for the actual dates. No rate lookup has been performed here.
2. For ordinary local employee withholding compare the Total Resident EIT Rate with the Work Location Non-Resident EIT Rate. Withhold at the higher rate and remit to the worksite collector under the ordinary rule. The employee settles the split on the annual return. See step 7.
3. For combined EIT filing across multiple collection districts, confirm the election first. Combined filing and remittance are electronic and monthly. The election excludes LST. See [DCED’s employer FAQs](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/).
4. Separate Philadelphia before using the general comparison. Refer the city return. The home return can take a credit for Philadelphia wage tax (step 8).
5. Build the base from the [annual return instructions](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777). Each spouse is calculated separately.
   - **Taxable:** wages, commissions, bonuses, tips, employee contributions to retirement accounts, vacation and separation pay, jury duty pay, regular salary paid while sick, and military pay other than active duty. The return asks for wages from W-2 box 16 or 18.
   - **Not taxable:** active military service and summer encampment, clergy housing allowance, interest, dividends, capital gains, pensions, Social Security, unemployment compensation, disability benefits, and cafeteria plans.
   - **Deduct** allowable employee business expenses, supported by Pennsylvania form PA-UE.
   - **Add net profits** from PA Schedules C, E, F or K-1. A loss from one business can offset a profit from another. It can never offset wages. If the businesses total a loss, enter zero. S corporation pass-through income is not taxable, and an S corporation loss is not deductible.
6. If you moved, split income and withholding by the number of months at each home, over 12, and file with each collector ([annual return, part-year worksheet](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777)). The form does not say which home a split month belongs to. Check this point with one of our partner accountants.
7. Apply the home resident rate to the base. Then take credit for local withholding. If the work nonresident rate is higher than the home rate, part of the withholding is not credited at home: local wages times the work rate less the home rate ([annual return, line 10 worksheet](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777)).
8. Take other credits in this order ([annual return, line 12](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777)):
   - **Another state's income tax:** use it against Pennsylvania state tax first. Only what is left can reduce the local tax. The form works this out as the other state's tax less 3.07% of the same income.
   - **Reciprocal states:** no credit for state tax withheld in Maryland, New Jersey, Ohio, Virginia, West Virginia or Indiana.
   - **A city or other local government outside Pennsylvania, or Philadelphia wage tax:** credit it directly against the local tax.
   - The same income must be taxed in both places, and the credit cannot be more than the local tax. Overpaid Philadelphia tax is not refunded on the local return. Attach the W-2 and the other return.

### Rates, bands and thresholds

Standard rates only. Refer special rates, refunds and payroll spanning a rate change.

| Item | Amount or rule | Condition | Source |
| --- | --- | --- | --- |
| Local EIT | Compare both address rates | No assumed municipal rate | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| Quarterly estimates | Each quarter's earned income and net profits times the local rate, less tax the employer withheld that quarter | Expected net profits or wages with no withholding. The threshold can be local: Lancaster requires estimates above $50,000 | [State form](https://dced.pa.gov/download/taxpayer-quarterly-estimated-earned-income-tax-filings-clgs-32-3/?wpdmdl=56756); [Lancaster collector](https://www.lctcb.org/wp-content/uploads/2026-Estimated-Payment-Instructions.pdf) |
| Annual return | Whole dollars. Drop amounts under 50 cents and round up from 50 cents. A balance under $1 is entered as zero | Everyone subject to the tax | [Annual return](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777) |
| Philadelphia Wage Tax, January through June 2026 | 3.74% resident, 3.43% nonresident | Rates effective 1 July 2025 | [Wage Tax](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/) |
| Philadelphia Wage Tax, from 1 July 2026 | 3.735% resident, 3.425% nonresident | Check the pay period boundary | [Wage Tax](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/) |
| Philadelphia Earnings Tax | Resident rate fell from 3.74% to 3.735%, nonresident from 3.43% to 3.425% | For 2026 returns filed in 2027, refer timing and any split | [Revenue notice](https://www.phila.gov/2026-06-11-what-you-need-to-know-about-changes-to-phillys-use-and-occupancy-tax/) |
| Philadelphia Net Profits Tax (NPT), 2025 | 3.74% resident, 3.43% nonresident | Ordinary return date 15 April 2026 | [NPT](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/net-profits-tax/) |
| Philadelphia NPT, 2026 | 3.735% resident, 3.425% nonresident | Annual rate for 2026 filed in 2027 | [Revenue notice](https://www.phila.gov/2026-06-11-what-you-need-to-know-about-changes-to-phillys-use-and-occupancy-tax/) |
| Current-year NPT estimates | Two payments of 25% of prior-year NPT | 15 April and 15 June | [NPT](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/net-profits-tax/) |

## Boundary and exception table

**Example with assumed rates.** These rates are assumed to show the rule. They are not figures from the linked pages. If the home rate is 1.7% and the work nonresident rate is 1.0%, withhold 1.7%, and all of it is credited on the home return. If the home rate is 1.0% and the work nonresident rate is 2.0%, withhold 2.0%, and the home return credits only 1.0%. Sources for the rule: [DCED, withhold the higher rate](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) and [annual return, line 10, credit limit](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777).

| Situation | Rule | Source |
| --- | --- | --- |
| Out-of-state home, ordinary PA work | Resident PSD 880000 and resident rate 0%. Apply worksite nonresident EIT and check LST separately | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| PA resident physically works only outside PA for an out-of-state employer | DCED does not require this employer to complete the Residency Certification Form or withhold local EIT. Courtesy withholding is optional. Otherwise the employee handles quarterly estimates with the home collector | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| All tax was withheld by the employer | Still file the annual return | [Annual return, A.1](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777) |
| Business loss and W-2 wages | No offset. Tax the full wages | [Annual return, lines 5 and 6](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777) |
| Active duty military pay, clergy housing allowance, interest and dividends | Not taxable | [Annual return, line 1](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777) |
| Other state's tax was fully used against Pennsylvania state tax | No local credit | [Annual return, line 12](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777) |
| Amended federal return | File an amended local return too | [Annual return, A.4](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777) |
| Temporary assignments with no single place of employment | Compare resident rate against nonresident rate at employer’s permanent home office below 90 consecutive days, job location at 90 or more. Philadelphia is separate | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| Philadelphia resident works elsewhere in PA | City resident withholding and payment to the city. Act 32 does not apply here | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| PA employer and work in Philadelphia | Withhold at city resident or nonresident rate as applicable and remit to city | [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) |
| Pay period spans 1 July 2026 | Hold the changeover until allocation is confirmed | [Wage Tax](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/) |

### Defaults when a fact is missing

Never infer a rate or PSD from ZIP code alone. Blank local boxes require a payroll reconciliation. Do not presume zero withholding. Compare Box 16 and Box 18 before choosing the local wage figure. Refer any Philadelphia return.

### Red flags

- Check federal and PA wages against elective 401(k) deferrals before accepting equal wages.
- A home-based employee can have a PA worksite. Do not extend the physically-outside-PA answer to case 4. If nothing was withheld, the employee needs quarterly estimates.
- [DCED](https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/) gives employers 30 days after the quarter ends. The [Lancaster collector](https://www.lctcb.org/wp-content/uploads/Employer-Due-Dates-for-2026.pdf) uses the last day of the following month, which can be a day later. Paying by the 30-day date meets both. Employer dates are not the estimate dates for individuals.
- Look up the rates again for 2027. No 2027 local rate was checked here.

## Worked cases

All local rates are assumed. Look up the real rate by address. Amounts are shown in cents to make the steps clear, but the annual return uses whole dollars.

**Case 1. Resident commuting within Pennsylvania.** Assume PA wages of $82,500 including a $2,500 401(k) deferral. With home at 1.7% and work at 1.0%, the higher rate gives $1,402.50. With home at 1.0% and work at 2.0%, it gives $1,650.00. The deferral stays in the base because employee retirement contributions are taxable. In the first scenario the home return credits all $1,402.50, so nothing more is due. In the second, home tax is $825.00. The withholding credit is $1,650.00 less $82,500 × (2.0% less 1.0%), which is $825.00, so nothing more is due and the other $825.00 is not refunded at home.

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

**Case 2. Self-employed resident comparing estimates.** Assume 2026 PA Schedule C net profit of $74,500, a 1.0% resident rate, no wages and 2025 local tax of $640. The local tax is $745. If profit is even through the year, the quarterly form gives $186.25 a quarter. The annual return is due 15 April 2027. Comparing 100% of prior tax with 90% of current tax gives $640 versus $670.50. The lower amount gives four payments of $160 and a remaining $105. The 90% option gives $167.625 a quarter, or $670.52 in four payments of $167.63. Whether either option avoids a penalty was not confirmed. Check this point with one of our partner accountants.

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
  - even_quarter: tax_2026 / 4
  - balance_with_return: tax_2026 - required
expected:
  tax_2026: 745.00
  harbour_current: 670.50
  required: 640.00
  quarterly: 160.00
  even_quarter: 186.25
  balance_with_return: 105.00
```

**Case 3. Philadelphia nonresident across 1 July 2026.** A suburban resident earns $97,500 evenly, all for city work. Assume separate wage payments on each side of the change and [standard rates](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/). January through June gives $48,750 × 3.43% = $1,672.125. July through December gives $48,750 × 3.425% = $1,669.6875. The combined $3,341.8125 rounds to $3,341.81. Rounding each half separately to cents, half up, gives $1,672.13 + $1,669.69 = $3,341.82. Reconcile actual withholding. On the home return, Philadelphia wage tax is a direct credit up to the home local tax on the same income ([annual return, line 12](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777)).

**Case 4. Remote employee.** A Lehigh County resident works from home for a California employer that withheld no local tax. At the assumed 1.0%, $148,000 of PA wages gives $1,480, or $370 a quarter if pay is even. The employee must report and pay quarterly estimates, then file the annual return by 15 April 2027 ([annual return, line 11](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777)). On the employer side, [DCED](https://dced.pa.gov/local-government/local-income-tax-information/instructions-employers/) requires employers with worksites in Pennsylvania to withhold, and counts the homes of home-based employees as worksites. Whether that binds this employer was not settled. Check this point with one of our partner accountants.

**Case 5. Move on 10 August 2026.** The [part-year worksheet](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777) splits income by months at each home. If August counts for B, then on $60,000, A at 1.0% for 7/12 gives $350 and B at 1.5% for 5/12 gives $375, $725 in total. If August counts for A, the tax is $400 and $300, $700 in total. The form does not settle which home gets August. Check this point with one of our partner accountants.

## When to refuse or refer

- Philadelphia wage, earnings, net profits, BIRT and School Income Tax returns, refund petitions, and any credit between Philadelphia tax and another municipality's EIT beyond the wage tax credit in step 8.
- Pittsburgh's payroll expense tax and other employer-side city taxes.
- Credits for other states' tax where the PA-40 Schedule G-L credit and the local credit interact beyond the simple calculation in step 8, and dual residents.
- Part-year residents with income in more than one Pennsylvania locality and more than one tax officer.
- Collector notices, assessments, appeals and penalty disputes.
- Any request to use a remembered or prior-year local rate: refuse and look it up by address.
- S corporation owners' reasonable compensation questions and stock compensation timing.

## Filing and payment

**Everyone subject to local EIT**

1. Find the collector for each home through DCED's Address Search.
2. File the [annual return](https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777) by **15 April 2027** for 2026, even with no tax due. If 15 April is a Saturday or Sunday, the next business day applies. Enclose the W-2s and any PA-UE, PA Schedules C, E, F or K-1.
3. With a federal or state extension, check the extension box on the local return and send it with the estimated payment by 15 April.
4. For business profit or pay with no local withholding, file the [quarterly estimate form](https://dced.pa.gov/download/taxpayer-quarterly-estimated-earned-income-tax-filings-clgs-32-3/?wpdmdl=56756). The [Lancaster collector](https://www.lctcb.org/wp-content/uploads/2026-Estimated-Payment-Instructions.pdf) lists 15 April, 15 July and 15 October 2026 and 15 January 2027. Confirm dates, thresholds and payment methods with your collector.
5. Penalty and interest are charged on tax paid late. The rate comes from the collector.

**Employers.** File and pay each worksite collector within 30 days after the quarter ends, or monthly and electronically if you elected one collector. File [Form W2-R](https://dced.pa.gov/download/w2r-annual-reconciliation-earned-income-tax-pdf/?wpdmdl=57776) with W-2 copies by the last day of February. For 2026 that is 28 February 2027, a Sunday, so file by Friday 26 February or ask the collector which later date it accepts.

**Philadelphia**

- [Philadelphia Wage Tax](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/) covers city resident employees wherever they work and nonresidents working in the city. The fourth-quarter 2026 reconciliation and schedules go through the Philadelphia Tax Center by **1 February 2027**. The city no longer requires an annual reconciliation. The amount withheld determines how often the employer must pay. The quarterly reconciliation has its own schedule.
- If an employer did not withhold city Wage Tax on covered compensation, refer the employee for [Earnings Tax filing and payment through the Philadelphia Tax Center](https://www.phila.gov/2026-06-11-what-you-need-to-know-about-changes-to-phillys-use-and-occupancy-tax/).
- [City NPT](https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/net-profits-tax/) covers resident business profits even outside the city and nonresident business in the city. A loss still requires a return. The ordinary annual date for 2026 is **15 April 2027**. The automatic initial filing extension of up to 60 days does not extend payment. Refer further extensions, BIRT and entity questions. Keep current-year estimates separate.

### Not confirmed from the Act

These points sit in the Local Tax Enabling Act (Act 511 of 1965, as changed by Act 32 of 2008), which could not be read. Check this point with one of our partner accountants.

- Rate caps and how the municipality and school district share the tax (section 311), and the legal definition of a nonresident (section 501).
- Overlapping credits and limits beyond the form's calculation (section 317), and the Sterling Act.
- Which home a split month belongs to, estimates that avoid a penalty, estimates first needed late in the year, a business that closes, and fiscal years (section 502).
- How long a collector can assess tax, penalty rates, and employer exceptions (sections 319, 509 and 512).

## Completion checklist

- [ ] Verify home and work addresses, rates and exact periods.
- [ ] Reconcile wages, net profits, exclusions and withholding.
- [ ] No business loss set against wages. Withholding above the home rate left out of the credit.
- [ ] Quarterly estimates checked for profit and unwithheld pay.
- [ ] Annual return filed by 15 April with every collector for the year, even if fully withheld.
- [ ] Separate Philadelphia withholding, quarterly reconciliation and annual NPT.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| DCED, Taxpayer Annual Local Earned Income Tax Return, CLGS-32-1 (April 2024), form and instructions. Read for who files, the 15 April date, extension, tax base, losses, S corporations, credits, rounding, and the part-year and withholding worksheets. | https://dced.pa.gov/download/gclgs-32-1-2014f-pdf/?wpdmdl=57777 | 2026-12-24 |
| DCED, quarterly estimated return, CLGS-32-3. Read for how each quarter is calculated. | https://dced.pa.gov/download/taxpayer-quarterly-estimated-earned-income-tax-filings-clgs-32-3/?wpdmdl=56756 | 2026-12-24 |
| DCED, W2-R annual reconciliation, CLGS-32-2. Read for the February date and W-2 copies. | https://dced.pa.gov/download/w2r-annual-reconciliation-earned-income-tax-pdf/?wpdmdl=57776 | 2026-12-24 |
| DCED, Local Income Tax Requirements for Employers. Read for worksites in employees' homes, the 30-day rule and the W2-R. | https://dced.pa.gov/local-government/local-income-tax-information/instructions-employers/ | 2026-12-24 |
| Lancaster County Tax Collection Bureau, 2026 estimated payment instructions. Read for estimate dates and its $50,000 threshold. This covers Lancaster only. | https://www.lctcb.org/wp-content/uploads/2026-Estimated-Payment-Instructions.pdf | 2026-12-24 |
| Lancaster County Tax Collection Bureau, employer due dates for 2026. Read for its last-day-of-month rule. This covers Lancaster only. | https://www.lctcb.org/wp-content/uploads/Employer-Due-Dates-for-2026.pdf | 2026-12-24 |
| DCED, Local Withholding Tax FAQs. Read for the higher-of rule, PSD codes, out-of-state employers, PSD 880000, temporary job sites, single collector and Philadelphia. | https://dced.pa.gov/local-government/local-income-tax-information/local-withholding-tax-faqs/ | 2026-12-24 |
| City of Philadelphia, Wage Tax (employers). Read for the rate history (3.735% and 3.425% from 1 July 2026; 3.74% and 3.43% from 1 July 2025), quarterly filing and no annual reconciliation. | https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/wage-tax-employers/ | 2026-12-20 |
| City of Philadelphia, Net Profits Tax. Read for who pays, the 2025 rates (3.74% and 3.43%), due date and the 15 April and 15 June estimates at 25% of the prior year's tax. | https://www.phila.gov/services/payments-assistance-taxes/taxes/business-taxes/business-taxes-by-type/net-profits-tax/ | 2026-12-20 |
| City of Philadelphia, "What you need to know about changes to Philly's Use and Occupancy Tax" (11 June 2026). Read for the 2026 wage, earnings and net profits tax rates (3.735% and 3.425%). | https://www.phila.gov/2026-06-11-what-you-need-to-know-about-changes-to-phillys-use-and-occupancy-tax/ | 2026-12-20 |

The Philadelphia rates and dates were read on 20 December 2026. The city's pages could not be read again on 24 December, so check them before use.

Not yet confirmed: the points under "Not confirmed from the Act", any actual local rate, the city rule for pay that spans 1 July 2026, the Sterling Act credit, whether an out-of-state employer must withhold for a home-based Pennsylvania employee, special rates, and each collector's own procedures.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-24. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `pa-local-eit` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/pa-local-eit. If neither is available, confirm every figure against the official source pages cited above before relying on it.
