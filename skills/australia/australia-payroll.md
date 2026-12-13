---
name: australia-payroll
description: >
  Run Australian payroll for 2026-27. Use this guide for PAYG withholding,
  tax file number declarations, study and training support loans (including
  HECS-HELP), the Medicare levy, salary sacrifice and Payday Super. Check
  super guarantee eligibility, qualifying earnings and fund deadlines.
  Apply minimum pay, hours, leave, redundancy, pay slip and record-keeping
  rules under the national workplace relations system. Reconcile Single
  Touch Payroll (STP Phase 2), activity statements and state or territory
  payroll tax. Check the applicable award or enterprise agreement before
  calculating an employee's pay.
version: 3.0
jurisdiction: AU
tax_year: 2026
tax_year_notes: "2026-27"
last_updated: 2026-12-13
category: payroll
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
reviewed_by: "Ryan Duguid"
reviewed_on: 2026-11-03
tier: 1
domain: payroll
type: computation
---

# Australian payroll 2026-27

## 1. Who this applies to

Australian employers should first identify the employee's [award or registered agreement](https://www.fairwork.gov.au/pay-and-wages/minimum-wages), pay period and [tax declarations](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/payee-declarations). The Fair Work rules below cover employees in the national workplace relations system. The [National Employment Standards (NES)](https://www.fairwork.gov.au/employment-conditions/national-employment-standards) apply even where an award or agreement sets other entitlements. Casuals receive some NES entitlements.

Before the first payment subject to withholding, [register for PAYG withholding](https://business.gov.au/registrations/register-for-taxes/register-for-pay-as-you-go-payg-withholding). Record the Australian business number (ABN) or, for a payer without an ABN, the [withholding payer number (WPN)](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/superstream-for-employers) on the registration advice. Check [workers' compensation cover](https://business.gov.au/risk-management/insurance/types-of-business-insurance) with the relevant state or territory regulator, including for contractors who may count as workers.

| Quick reference | Value |
| --- | --- |
| Income year | [1 July 2026 to 30 June 2027](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee). All amounts are in Australian dollars. |
| Pay as you go (PAYG) withholding | Use the [Australian Taxation Office (ATO) tables](https://www.ato.gov.au/tax-rates-and-codes/tax-tables-overview) for the payment date, pay frequency and declaration. |
| Super guarantee (SG) | Budget [12% of qualifying earnings](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/about-payday-super) for eligible employees, subject to the [annual maximum contribution base](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee). |
| Pay slip | Give each employee a [pay slip within one working day of payday](https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_2/document_2.html). |
| Skill version | 3.0 |

## 2. Rates, bands and thresholds

### Resident income tax for 2026-27

Use these bands to check annual tax before offsets and the Medicare levy. For a pay run, use [Schedule 1 or the relevant withholding table](https://www.ato.gov.au/tax-rates-and-codes/tax-tables-overview) in section 3.

| Resident taxable income | Annual income tax | Source |
| --- | --- | --- |
| $0 to $18,200 | Nil | [ATO resident rates](https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents) |
| $18,201 to $45,000 | 15% of the excess over $18,200 | [ATO resident rates](https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents) |
| $45,001 to $135,000 | $4,020 plus 30% of the excess over $45,000 | [ATO resident rates](https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents) |
| $135,001 to $190,000 | $31,020 plus 37% of the excess over $135,000 | [ATO resident rates](https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents) |
| $190,001 or more | $51,370 plus 45% of the excess over $190,000 | [ATO resident rates](https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents) |

The rate in the first taxable band fell from 16% to 15% on 1 July 2026. The [further cut to 14%](https://www.ato.gov.au/about-ato/new-legislation/in-detail/individuals/personal-income-tax-new-tax-cuts-for-every-australian-taxpayer) applies from 1 July 2027.

### Medicare levy

The [standard levy is 2%](https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents). [Schedule 5, item 14 of Act No. 58 of 2026](https://www.legislation.gov.au/C2026A00058/asmade/2026-06-30/text/original/epub/OEBPS/document_1/document_1.html) applies the thresholds to assessments for **2025-26 and later years**, including 2026-27 under the law at 13 December 2026. Check for any subsequent amendment before assessment. For each pay run, use the [withholding tables and Medicare adjustments](https://www.ato.gov.au/tax-rates-and-codes/tax-tables-overview) for that payday.

| Annual taxable income test | No levy up to | Upper threshold for reduction | Source |
| --- | --- | --- | --- |
| Single, general | $28,011 | $35,013 | [ATO individual thresholds](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners) |
| Single, entitled to the seniors and pensioners tax offset (SAPTO) | $44,268 | $55,335 | [ATO individual thresholds and note 1](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners) |
| Family, general | $47,238 | $59,047 | [ATO family thresholds](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-family-income) |
| Family, entitled to SAPTO | $61,623 | $77,028 | [ATO family thresholds](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-family-income) |
| Add for each dependent child under either family test | $4,338 | $5,423 | [ATO dependent child rules](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-family-income) |

Check actual SAPTO entitlement. For singles it ends at [rebate income of $52,759](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners). Use the general family limits if SAPTO falls to nil before the upper limit. Where individual taxable income exceeds the relevant upper limit, check [family eligibility and dependent children](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-family-income). Use combined taxable income for spouses and the sole parent's taxable income for a sole parent. The table shows the ATO's published whole-dollar limits. For the exact reduction use [sections 7 and 8 of the Medicare Levy Act 1986](https://www.legislation.gov.au/C2004A03351/2026-07-01/2026-07-01/text/original/epub/OEBPS/document_1/document_1.html), including the rules for qualifying dependants and allocation between spouses. Do not calculate the reduction from rounded upper limits.

### Medicare levy surcharge for 2026-27

If the taxpayer or their dependants lack appropriate private patient hospital cover, check the [Medicare levy surcharge (MLS) income test](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates). Combine spouses' incomes for MLS purposes. Increase each family threshold by $1,500 for each MLS dependent child after the first.

| Single income for MLS purposes | Family income before child adjustments | MLS rate | Source |
| --- | --- | --- | --- |
| Up to $105,000 | Up to $210,000 | 0% | [ATO base tier](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates) |
| $105,001 to $123,000 | $210,001 to $246,000 | 1% | [ATO tier 1](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates) |
| $123,001 to $164,000 | $246,001 to $328,000 | 1.25% | [ATO tier 2](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates) |
| $164,001 or more | $328,001 or more | 1.5% | [ATO tier 3](https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates) |

### Study and training support loans (STSL)

For paydays from 1 July 2026, use [Schedule 8 (NAT 3539) or the weekly, fortnightly or monthly STSL table](https://www.ato.gov.au/tax-rates-and-codes/tax-tables-overview) for a declared loan. Check for [changes to the employee's declaration](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/payee-declarations). For bonuses and other additional payments, check [Schedule 5 and the loan withholding rules](https://www.ato.gov.au/law/view/view.htm?docid=%22OPS%2FLI202618%2F00001%22). Use the same method for the loan component as for ordinary withholding on the additional payment. Do not withhold a [loan component from lump sum termination payments](https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-weekly-tax-table). The table below calculates the **annual compulsory repayment** for HELP and other covered loans.

| Repayment income for 2026-27 | Compulsory repayment | Source |
| --- | --- | --- |
| $0 to $69,528 | Nil | [ATO table 1](https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-rates-and-repayment-thresholds) |
| $69,529 to $129,717 | 15% of the excess over $69,528 | [ATO table 1](https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-rates-and-repayment-thresholds) |
| $129,718 to $186,050 | $9,028 plus 17% of the excess over $129,717 | [ATO table 1](https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-rates-and-repayment-thresholds) |
| $186,051 or more | 10% of total repayment income | [ATO table 1](https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-rates-and-repayment-thresholds) |

For [repayment income](https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-rates-and-repayment-thresholds), start with taxable income excluding assessable First Home Super Saver released amounts. Add reportable fringe benefits, total net investment losses, reportable super contributions and exempt foreign employment income.

### State and territory payroll tax for 2026-27

Allocate taxable wages to each jurisdiction and calculate its tax on the wages taxable there. Check grouping, the period of employment and Australia-wide wages when determining the rate and any available threshold or deduction. [Interstate or part-year employment can reduce the threshold or deduction](https://www.payrolltax.gov.au/harmonisation/payroll-tax-rates-and-thresholds). For example, [NSW apportions its threshold](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/payroll-tax/lodge-and-pay-returns/thresholds-and-rates) according to the NSW share of Australian wages. Check local registration and contractor rules.

| Jurisdiction | Annual threshold or maximum deduction | Rates and conditions | Source |
| --- | --- | --- | --- |
| NSW | $1,200,000 | 5.45% on taxable wages above the available threshold | [Revenue NSW](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/payroll-tax/lodge-and-pay-returns/thresholds-and-rates) |
| Victoria | $1,000,000 maximum deduction. Reduce it by 50% of Australian taxable wages above $3 million to nil at $5 million. | 4.85% generally or 1.2125% for eligible regional employers. Combined surcharges on the Victorian share of excess wages are 1% above $10 million and 2% above $100 million of national payroll. | [State Revenue Office](https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/payroll-tax-current-rates) |
| Queensland | $1,300,000 maximum deduction. Reduce it by $1 per $7 of Australian taxable wages above that amount to nil at $10.4 million. | 4.75% up to $6.5 million of Australian taxable wages and 4.95% above. Eligible regional employers may get a 1 percentage point discount until 30 June 2030. The mental health levy adds 0.25% above $10 million and a further 0.5% above $100 million, apportioned to Queensland wages. | [Rates](https://qro.qld.gov.au/payroll-tax/calculate/rates-thresholds/), [deduction](https://qro.qld.gov.au/payroll-tax/calculate/deductions/) and [levy thresholds](https://www.payrolltax.gov.au/harmonisation/payroll-tax-rates-and-thresholds) |
| WA | $1,000,000. The deduction tapers to nil at $7,500,000 of Australian taxable wages. Check grouping and apportionment. | 5.5% on WA taxable wages after the available deduction | [WA Department of Treasury and Finance](https://www.wa.gov.au/government/multi-step-guides/Payroll%20Tax%20Employer%20Guide/calculation-payroll-tax-employer-guide) |
| SA | $1,500,000 threshold. Maximum deduction of $600,000. | Rate rises from 0% to 4.95% above $1,500,000 up to $1,700,000, then stays at 4.95%. | [Payroll Tax Australia](https://www.payrolltax.gov.au/harmonisation/payroll-tax-rates-and-thresholds) |
| Tasmania | $1,250,000 | 4% above the threshold up to $2 million and 6.1% above $2 million | [Payroll Tax Australia](https://www.payrolltax.gov.au/harmonisation/payroll-tax-rates-and-thresholds) |
| ACT | $1,750,000 | 6.75% above the threshold up to $20 million, 6.85% over $20 million to $50 million, 7.35% over $50 million to $100 million, 7.85% over $100 million to $150 million and 8.75% over $150 million. Use the employer's annual Australia-wide wages or the combined annual Australia-wide wages of the group. Eligible universities have a 6.85% cap. | [ACT rates](https://www.revenue.act.gov.au/business-taxes-and-levies/payroll-tax/about-payroll-tax) and [Payroll Tax Australia](https://www.payrolltax.gov.au/harmonisation/payroll-tax-rates-and-thresholds) |
| NT | $2,500,000 | 5.50% generally. From 1 July 2026 the rate is 6.5% for employers or groups with Australia-wide wages of $100 million or more. | [Threshold from 1 July 2025](https://treasury.nt.gov.au/dtf/territory-revenue-office/whats-new/changes-to-payroll-tax-from-1-july-2025) and [2026 rates](https://treasury.nt.gov.au/dtf/territory-revenue-office/payroll-tax/payroll-changes-from-1-july-2026) |

In the ACT, [apply the selected rate to ACT taxable wages](https://www.revenue.act.gov.au/business-taxes-and-levies/payroll-tax/calculating-payroll-tax) after any allowable threshold. A group member that is not an approved designated group employer cannot claim its own threshold. Adjust any available threshold for part-year and interstate wages.

## 3. The base

### Establish gross pay and the declaration

Work out ordinary pay, overtime, loadings and allowances under section 5. Identify the [payments subject to withholding](https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/business-activity-statements-bas/pay-as-you-go-payg-withholding). Check the latest [tax file number (TFN) declaration and withholding declaration](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/payee-declarations) for residency, the tax-free threshold, offsets and loan debts. Apply a new withholding declaration from the next payment.

| Circumstance | Action | Source |
| --- | --- | --- |
| No valid declaration within 14 days of starting | Notify the ATO through Single Touch Payroll (STP) Phase 2 using the applicable tax treatment code beginning with N, or send the TFN declaration with the available details. | [ATO payee declarations](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/payee-declarations) |
| Employee advises on the declaration that they applied for a TFN or made an enquiry | Allow 28 days to quote it. If the TFN is still missing, use the no-TFN rate unless the ATO directs otherwise. | [ATO payee declarations](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/payee-declarations) |
| No TFN, exemption or current application or enquiry period | Use Scale 4 from the first dollar. Withhold 47% for a resident or 45% for a foreign resident. Ignore cents in earnings and withholding. Apply no offsets, Medicare adjustments or STSL withholding. | [ATO declarations](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/payee-declarations) and [Scale 4 rounding](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/using-a-formula) |

### Calculate regular withholding and net pay

1. Select the [table for the payment](https://www.ato.gov.au/tax-rates-and-codes/tax-tables-overview). For regular pay under Schedule 1 (NAT 1004), include allowances subject to withholding. Check the separate tables for daily or casual payments, unused leave on termination and employment termination payments.
2. Convert earnings to a [weekly equivalent](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/working-out-the-weekly-earnings). Divide fortnightly earnings by 2. For monthly earnings ending in 33 cents, add one cent first. Multiply monthly earnings by 3 and divide by 13. For weekly pay use the weekly total. Drop cents from the weekly equivalent and add $0.99 to get `x`.
3. Take `a` and `b` from the [Schedule 1 coefficients](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/coefficients-to-use-in-formulas-for-withholding-from-weekly-payments) for the employee's scale and weekly band. For example, use Scale 2 for a resident claiming the tax-free threshold with no special adjustments. Calculate `y = a × x − b`. [Round directly to the nearest dollar](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/using-a-formula), rounding 50 cents up. Scale 4 follows the separate rule above.
4. For [fortnightly withholding](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/working-out-the-weekly-earnings), double the rounded weekly amount. For monthly withholding multiply it by 13, divide by 3 and round to the nearest dollar. Apply any [permitted offsets and Medicare adjustments](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/using-a-formula) and any [additional STSL withholding](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/payee-declarations).
5. Subtract PAYG withheld and [permitted deductions](https://www.fairwork.gov.au/tools-and-resources/fact-sheets/pay-and-employment-conditions/record-keeping-pay-slips) from gross cash pay. Check that a deduction is reasonable and authorised by law, an order, an award, an agreement with the employee's consent or genuine written consent mainly for the employee's benefit. The employer pays [SG in addition to wages](https://business.gov.au/finance/superannuation).

Before reducing taxable pay for [salary sacrifice](https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/fringe-benefits-tax/salary-sacrificing), check the employer and employee agreed to the arrangement before the employee performed the work and that the employee cannot access the salary given up. Keep the agreement and its effective date. For an ineffective arrangement, including a retrospective direction over wages already earned, keep the amount in assessable pay and calculate PAYG withholding without the reduction. Use the reduced cash salary in pattern 3 only for an effective arrangement.

## 4. Employer super contributions

Check eligibility each week for an employee under 18. They qualify if they work [more than 30 hours that week](https://business.gov.au/finance/superannuation). Exactly 30 hours does not qualify. The [weekly test also applies to private or domestic work](https://www.ato.gov.au/calculators-and-tools/employee-or-contractor) regardless of age. Check the status of [contractors paid mainly for their labour](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings), who can count as employees for SG. Check the award or enterprise agreement for any higher contribution requirement.

The [12% SG rate applied from 1 July 2025](https://www.ato.gov.au/businesses-and-organisations/small-business-newsroom/the-final-sg-rate-increase-is-coming-on-1-july). From 1 July 2026 use the qualifying earnings rules below for each payday. Count a payment only once even where more than one category applies.

| Calculation for 2026-27 | Treatment | Source |
| --- | --- | --- |
| Qualifying earnings | Include ordinary time earnings, all commissions and other qualifying payments. Include amounts sacrificed to super if they would otherwise have been qualifying earnings. | [ATO qualifying earnings and table 14](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings) |
| Overtime | Exclude distinct overtime payments where the award or agreement identifies ordinary hours and the payment does not qualify on another basis. If overtime cannot be distinguished, include all hours worked. | [ATO table 9](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings) |
| Minimum SG | Calculate 12% of qualifying earnings each payday, limited to the unused part of the annual earnings base. | [ATO Payday Super](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/about-payday-super) and [table 21](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee) |
| Maximum super contribution base | From 1 July 2026 the base is annual. Once this employer has paid the employee $270,830 in qualifying earnings for 2026-27, no further minimum SG is due for that employee that year. | [ATO table 23](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee) |
| General concessional contributions cap | $32,500 for 2026-27 across all funds. Count employer SG, salary sacrifice to super and personal contributions claimed as a deduction. | [ATO contributions caps](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/contributions-caps) |

Give eligible employees a choice form when they start. If they make no choice, request their stapled fund details from the ATO. If they have neither a chosen nor a stapled fund, use the employer's default fund. Check any fund requirements in the award or agreement and use [SuperStream for payment and contribution data](https://business.gov.au/finance/superannuation). Section 7 sets out when the fund must receive the money.

## 5. Minimum pay, hours and leave

### Minimum pay and hours

For a covered employee, use the [award classification or registered agreement](https://www.fairwork.gov.au/pay-and-wages/minimum-wages). Check its effective pay period, ordinary hours, overtime, shift, weekend and public holiday rates, casual loading and allowances. [Work outside the spread of ordinary hours](https://www.fairwork.gov.au/employment-conditions/hours-of-work-breaks-and-rosters/hours-of-work) can attract overtime.

| Circumstance | Rule | Source |
| --- | --- | --- |
| Adult in the national system without an award or agreement | From the first full pay period starting on or after 1 July 2026 the national minimum wage is $26.44 an hour or $1,004.90 per 38 ordinary hours a week. Check the special rates for juniors, apprentices, trainees and employees with disability. | [FWO 2026 wage review](https://www.fairwork.gov.au/about-us/workplace-laws/annual-wage-review/annual-wage-review-2026) and [Fair Work Commission, National Minimum Wage Order 2026](https://fwc.gov.au/work-conditions/minimum-wages-and-conditions/national-minimum-wage) |
| Casual without an award or agreement on the national minimum wage | Add 25% to the national minimum wage. For a covered casual, check the applicable loading or specific casual rate. | [Commission](https://fwc.gov.au/work-conditions/minimum-wages-and-conditions/national-minimum-wage) and [Fair Work Ombudsman (FWO)](https://www.fairwork.gov.au/starting-employment/types-of-employees/casual-employees) |
| Maximum weekly hours | The NES limit for full-time employees is 38 hours, plus reasonable additional hours. Check the employee's ordinary hours and whether additional hours are reasonable. | [FWO hours of work](https://www.fairwork.gov.au/employment-conditions/hours-of-work-breaks-and-rosters/hours-of-work) |
| Averaging under a modern award or enterprise agreement | Follow the period specified by the instrument. Section 63 does not impose the 26-week limit in section 64. | [Fair Work Act 2009 s 63](https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_1/document_1.html) and [s 64](https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_1/document_1.html) |
| Averaging without an award or agreement | Employer and employee must agree in writing on a period of no more than 26 weeks. | [Fair Work Act s 64](https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_1/document_1.html) |

Under sections 63 and 64, start with an average of 38 hours per week for a full-time employee. For other employees use the lesser of 38 hours and their ordinary weekly hours. An averaging term or written arrangement can exceed that limit only if the extra hours are reasonable under [section 62 of the Fair Work Act](https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_1/document_1.html).

### Leave and public holidays

| Entitlement | Payroll treatment | Source |
| --- | --- | --- |
| Annual leave | Full-time and part-time employees accrue 4 weeks a year based on ordinary hours. Unused leave carries forward. Check whether the award or enterprise agreement defines the shiftworker as entitled to an extra week and whether leave loading applies. For an award and agreement free employee, allow a fifth week if the business continuously rosters shifts 24 hours a day, 7 days a week, the employee is regularly rostered on those shifts and regularly works Sundays and public holidays. Casuals do not accrue paid annual leave. | [FWO shiftworker test](https://www.fairwork.gov.au/tools-and-resources/fact-sheets/leave-entitlements/annual-leave) and [FWO annual leave](https://www.fairwork.gov.au/leave/annual-leave) |
| Paid personal or carer's leave | Full-time employees accrue 10 days a year, pro rata for part-time employees. The shared entitlement equals 1/26 of annual ordinary hours. Unused leave carries forward. Pay the base rate for the ordinary hours that would have been worked. Check for better terms in the applicable instrument. | [FWO payment rules](https://www.fairwork.gov.au/leave/sick-and-carers-leave/paid-sick-and-carers-leave/payment-for-sick-and-carers-leave), [FWO accrual](https://www.fairwork.gov.au/leave/sick-and-carers-leave/paid-sick-and-carers-leave) and [carer's leave](https://www.fairwork.gov.au/leave/sick-and-carers-leave) |
| Unpaid carer's leave | Casuals get 2 days per qualifying occasion. Full-time and part-time employees can use unpaid carer's leave when paid personal or carer's leave runs out. Check the immediate family or household member's illness, injury or unexpected emergency. | [FWO carer's leave](https://www.fairwork.gov.au/leave/sick-and-carers-leave) |
| Compassionate leave | Allow 2 days per qualifying occasion. Pay full-time and part-time employees their base rate for ordinary hours missed. Casuals take this leave unpaid. | [FWO compassionate leave](https://www.fairwork.gov.au/leave/compassionate-and-bereavement-leave) |
| Long service leave | Check the state or territory long service leave Act for service, accrual and pro rata payment rules. Check for a federal pre-modern award entitlement, enterprise agreement terms or a portable scheme. | [FWO long service leave](https://www.fairwork.gov.au/leave/long-service-leave) |
| Unpaid parental leave | An eligible employee can take up to 12 months and request up to 12 more. Check at least 12 months of continuous service, caring responsibility, the special test for casuals, notice and the time available after birth or placement. An extension needs a separate decision. | [FWO eligibility](https://www.fairwork.gov.au/tools-and-resources/fact-sheets/leave-entitlements/parental-leave-and-related-entitlements) and [extension requests](https://www.fairwork.gov.au/leave/parental-leave/during-parental-leave/extending-parental-leave) |
| Government Parental Leave Pay | Eligible families can share up to 130 days for a birth or adoption from 1 July 2026, equivalent to 26 weeks at 5 days a week. If the claimant has a partner when claiming, 20 days are reserved for that partner. | [Services Australia scheme changes](https://www.servicesaustralia.gov.au/paid-parental-leave-scheme-changes) |
| Parental Leave Pay rate | Use the financial year of each day claimed. The 2026-27 rate before tax is $200.94 a day or $1,004.70 per 5-day week. | [Services Australia payment rates](https://www.servicesaustralia.gov.au/how-much-parental-leave-pay-you-can-get) |
| Super on Parental Leave Pay | The ATO pays a separate 12% contribution for children born or adopted from 1 July 2025. Payments began in July 2026. | [Services Australia](https://www.servicesaustralia.gov.au/paid-parental-leave-scheme-changes) |

All employees, including casuals, [may be absent on a public holiday](https://www.fairwork.gov.au/leave/public-holidays) where they are based for work. Employers can reasonably request work. Employees may refuse an unreasonable request or refuse on reasonable grounds. Pay non-casuals who would normally work that day their [base rate for the ordinary hours missed](https://www.fairwork.gov.au/employment-conditions/public-holidays/not-working-on-public-holidays). Casuals do not receive this NES absence payment. Check the separate rules if the holiday falls during leave.

### Redundancy

Check [NES exclusions](https://www.fairwork.gov.au/ending-employment/redundancy/who-doesnt-get-redundancy-pay) before using the scale. They include casuals and employees with less than one year of continuous service. Most small businesses with fewer than 15 employees are exempt. Count employees of associated entities and regular and systematic casuals. Check the insolvency exceptions and any [industry redundancy scheme](https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements). For eligible employees use the base rate for ordinary hours.

| Completed years of continuous service | Weeks of pay | Source |
| --- | --- | --- |
| 1 | 4 | [FWO redundancy scale](https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements) |
| 2 | 6 | [FWO redundancy scale](https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements) |
| 3 | 7 | [FWO redundancy scale](https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements) |
| 4 | 8 | [FWO redundancy scale](https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements) |
| 5 | 10 | [FWO redundancy scale](https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements) |
| 6 | 11 | [FWO redundancy scale](https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements) |
| 7 | 13 | [FWO redundancy scale](https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements) |
| 8 | 14 | [FWO redundancy scale](https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements) |
| 9 | 16 | [FWO redundancy scale](https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements) |
| 10 or more | 12 | [FWO redundancy scale](https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements) |

## 6. Pay slips and records

Give each employee an electronic or paper pay slip within one working day of payday, even if they are on leave or paid in cash. [Fair Work Act s 536](https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_2/document_2.html) and [Fair Work Regulations 2009 regs 3.45 to 3.48](https://www.fairwork.gov.au/pay-and-wages/paying-wages/pay-slips) govern pay slips. Never issue a slip you know is false or misleading.

Use the [FWO pay slip checklist](https://www.fairwork.gov.au/tools-and-resources/fact-sheets/pay-and-employment-conditions/record-keeping-pay-slips) for each pay period.

- Show both names, the employer's ABN if any, the pay period, payment date, gross pay and net pay.
- For hourly pay, show the ordinary hourly rate, hours at that rate and amount paid at that rate. For a salary, show the annual rate on the last day of the pay period.
- Identify loadings, allowances, bonuses, incentives, penalty rates and other separately identifiable entitlements. If the hourly rate includes a casual loading, say so.
- Show each deduction and the name, or name and number, of the receiving account or fund.
- Show each required super contribution made or intended and the fund name or name and number. A [limited exception](https://www.fairwork.gov.au/pay-and-wages/paying-wages/pay-slips) allows omission of fund details on a slip due within 14 days of the first payday if the employee has made no choice and the employer could not obtain stapled fund details.

Keep [legible employment records in English for 7 years](https://www.fairwork.gov.au/tools-and-resources/fact-sheets/pay-and-employment-conditions/record-keeping-pay-slips), accessible to Fair Work Inspectors. Retain pay, hours, overtime, written averaging agreements, leave taken and balances, super and termination records as applicable. Correct errors only. Make copies available to current and former employees on request.

[Leave balances](https://www.fairwork.gov.au/pay-and-wages/paying-wages/pay-slips) are optional on the slip. Keep paid family and domestic violence leave records privately. Never identify that leave or its balance on the slip. Show the payment as ordinary hours or another payment for work, or as another leave type at the employee's request.

## 7. Deadlines and filing

### Single Touch Payroll

Use [STP-enabled payroll software](https://business.gov.au/finance/superannuation) to report tax and super information to the ATO each payday. From 1 July 2026 report [both qualifying earnings and super liability](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/about-payday-super). Reconcile the payroll totals to the activity statement and fund receipts. [WPN holders are exempt from STP reporting until 30 June 2033](https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/single-touch-payroll/deferrals-and-exemptions/exemptions-from-stp-reporting). The exemption leaves withholding, payment and super obligations in place. Check payment summary and annual reporting requirements where STP is not used.

[Closely held payees](https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/single-touch-payroll/concessional-reporting) include people directly related to the entity, such as directors or family members. With 19 or fewer payees, an employer may report closely held payees quarterly using actual payments or a reasonable estimate. Use the quarterly activity statement due date, or the last monthly statement due date for that quarter. Use income type CHP for quarterly reporting or finalisation after 14 July. Replace estimates with actual year-to-date figures at finalisation. With 20 or more payees, report them like arm's length employees. STP concessions do not change PAYG or SG deadlines.

### PAYG withholding remittance

Use the ATO's withholding classification and the date on the activity statement. Check whether the ATO issued a business activity statement (BAS) or an [instalment activity statement (IAS)](https://www.ato.gov.au/forms-and-instructions/approved-forms-consolidated-list-by-tax-topic/instalment-activity-statement). For a [BAS](https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/business-activity-statements-bas/due-dates-for-lodging-and-paying-your-bas) due on a weekend or public holiday, lodge and pay by the next business day.

| Withholder | Annual PAYG withheld | Reporting and payment | Source |
| --- | --- | --- | --- |
| Small | $25,000 or less | Normally quarterly. September quarter due 28 October, December quarter due 28 February, March quarter due 28 April and June quarter due 28 July. | [ATO bands](https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/payg-withholding/paying-and-reporting-withheld-amounts/paying-and-reporting-payg-withholding-amounts-for-small-and-medium-withholders) and [BAS due dates](https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/business-activity-statements-bas/due-dates-for-lodging-and-paying-your-bas) |
| Medium | $25,001 to $1 million | Report and pay monthly by the 21st of the following month. | [ATO bands](https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/payg-withholding/paying-and-reporting-withheld-amounts/paying-and-reporting-payg-withholding-amounts-for-small-and-medium-withholders) and [monthly due date](https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/business-activity-statements-bas/due-dates-for-lodging-and-paying-your-bas) |
| Large | More than $1 million withheld by the entity or company group in a previous financial year | Pay electronically using the ATO payment reference number on the twice-weekly timetable below. Do not report amounts withheld on an activity statement. | [ATO large withholders](https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/payg-withholding/paying-and-reporting-withheld-amounts/paying-and-reporting-payg-withholding-amounts-for-large-withholders) |

For [large withholders](https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/payg-withholding/paying-and-reporting-withheld-amounts/paying-and-reporting-payg-withholding-amounts-for-large-withholders), pay amounts withheld on Monday or Tuesday by the following Monday, Wednesday by the second Thursday after that day, Thursday or Friday by the following Thursday and Saturday or Sunday by the second Monday after that day. If the due date is a public holiday, pay by the next working day.

For small and medium withholders, reconcile the [activity statement labels](https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/business-activity-statements-bas/pay-as-you-go-payg-withholding) as follows.

- At W1 include gross payments subject to withholding even where withholding was nil. Exclude salary sacrifice amounts and super contributions.
- At W2 report the tax withheld from W1 payments. Leave W2 blank if nothing was withheld. Use W4 for no-ABN withholding and W3 for other withholding.
- Report W2 + W4 + W3 at W5. Transfer W5 to label 4 in the summary, or to label 9 for a withholding-only statement.

[Large withholders](https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/business-activity-statements-bas/pay-as-you-go-payg-withholding) complete only W1 for PAYG withholding, and can omit W1 when reporting through STP.

To reconcile the payroll journal, debit wages for gross cash earnings. Credit PAYG withholding, other deductions payable and net wages payable. Record employer super separately as an expense and a liability. Clear the liabilities against the bank when paid. Keep [ordinary employee wages outside GST](https://www.legislation.gov.au/C2004A00446/2025-11-01/2025-11-01/text/original/epub/OEBPS/document_1/document_1.html) under section 9-20(2)(a) of the GST Act. Check a contractor's supply separately.

### Super remittance

For paydays from 1 July 2026, allow time for the **employee's fund** to receive the contribution and allocation details. Payment to a clearing house alone does not meet the deadline. For [Payday Super business days](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/payment-deadlines-for-payday-super), exclude weekends and any public holiday covering a whole Australian state or territory, even one outside the employer's state. A local holiday alone does not count.

| Payday or exception | Fund receipt deadline | Source |
| --- | --- | --- |
| Ordinary payday | Within 7 business days after the payment of qualifying earnings | [ATO deadlines](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/payment-deadlines-for-payday-super) |
| First eligible contribution for a new employee, a rehire under a new arrangement or a new complying fund after contributions to the old fund stop | Within 20 business days after that payday | [ATO first contributions](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/payment-deadlines-for-payday-super) |
| Qualifying out-of-cycle payment followed by a regular payment on the next scheduled payday | Within 7 business days after the next regular payment of qualifying earnings | [ATO out-of-cycle payments](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/payment-deadlines-for-payday-super) |
| ATO exceptional circumstances determination covering the employer and payday | Before the later of 20 business days after payday and 20 business days after the determination | [ATO determinations](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/payment-deadlines-for-payday-super) |
| The next payday's deadline falls before an extended deadline for the preceding payday | Both contributions fall due on the later date | [ATO overlapping due dates](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/payment-deadlines-for-payday-super) |

Under [section 5 of the 2026 determination](https://www.legislation.gov.au/F2026L00784/asmade/2026-06-24/text/original/epub/OEBPS/document_1/document_1.html), the payment must be an allowance, bonus, commission, loading, advance or back payment outside the established schedule. The next regular payment must actually be made on the next scheduled day. Irregular or intermittent pay alone cannot support the extension. If employment ends without that next payment, apply the ordinary deadline unless another exception applies. If the next payment is uncertain, arrange receipt by the ordinary deadline.

For [earnings paid up to 30 June 2026](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/about-payday-super) only, quarterly deadlines were 28 October, 28 January, 28 April and 28 July. The final quarter was due on 28 July 2026. The Small Business Superannuation Clearing House closed on 1 July 2026.

### Annual obligations

| Task | Deadline or action | Source |
| --- | --- | --- |
| STP finalisation | Finalise arm's length employees by 14 July. Under the closely held concession, if both groups are present, finalise closely held payees by 30 September. If all payees are closely held, use each payee's individual tax return due date. | [ATO finalisation](https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/single-touch-payroll/concessional-reporting) |
| Payment summaries and annual reporting | Give payment summaries to payees outside STP. Lodge an annual report for withholding that has not been reported and finalised through STP. | [ATO reporting obligations](https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/payg-withholding/paying-and-reporting-withheld-amounts) |
| Payroll tax annual return | The annual return replaces the June monthly return. Lodge by 21 July, except in the ACT, NSW and SA, where it is due by 28 July. | [Payroll Tax Australia, annual returns](https://www.payrolltax.gov.au/harmonisation/payroll-tax-rates-and-thresholds) |

Check the employer's workers' compensation policy and local scheme for the premium basis and any annual wage declaration deadline.

## 8. Penalties and interest

### PAYG withholding

The [failure-to-withhold penalty](https://www.ato.gov.au/individuals-and-families/paying-the-ato/interest-and-penalties/penalties/failure-to-withhold) generally equals the amount the employer should have withheld. Check any available remission and whether the [deduction for the worker's payment](https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/payg-withholding/payg-withholding-compliance/removing-tax-deductibility-of-non-compliant-payments) is at risk. Check separately for a failure to lodge and for [general interest charge on overdue amounts](https://www.ato.gov.au/individuals-and-families/paying-the-ato/interest-and-penalties/interest-we-charge/general-interest-charge).

### Super guarantee charge

For paydays from 1 July 2026 the [ATO assesses the super guarantee charge (SGC) for each payday](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/missed-or-late-payday-super-payments/what-happens-if-you-dont-pay-super-correctly) if contributions are late, insufficient or breach fund choice rules. Employers no longer lodge an SGC statement for these paydays. Before assessment, pay any outstanding SG to the fund promptly, correct reporting and consider voluntary disclosure. After assessment, pay the ATO. [PCG 2026/1](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/missed-or-late-payday-super-payments/getting-it-right-compliance-in-the-first-year-of-payday-super) explains the ATO's first-year compliance approach.

| Component | Calculation for the payday | Source |
| --- | --- | --- |
| Final shortfalls | Add each employee's unpaid SG after eligible on-time and late contributions received before assessment. | [ATO shortfalls](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/missed-or-late-payday-super-payments/what-happens-if-you-dont-pay-super-correctly) |
| Notional earnings | Apply the general interest charge (GIC) rate to each base shortfall, compounding daily from the day after the deadline. Stop at the earlier of the day a late eligible contribution clears the shortfall and the day before assessment. | [ATO notional earnings](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/missed-or-late-payday-super-payments/what-happens-if-you-dont-pay-super-correctly) |
| Administrative uplift | Start at 60% of final shortfalls plus notional earnings combined. Deduct 20 percentage points if there was no ATO-initiated SGC assessment in the 2 years ending on payday. Ignore pre-reform quarters and voluntary disclosure assessments. Disclosure before assessment can reduce the uplift by up to 40 more points. With both reductions and disclosure within 30 days starting on payday, the rate is 0%. | [ATO uplift table](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/missed-or-late-payday-super-payments/what-happens-if-you-dont-pay-super-correctly) |
| Choice loading | For a breach of fund choice rules, add 25% of the affected contributions, capped at $1,200 per employee per notice period. One notice period can cover several paydays. | [ATO choice loading](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/missed-or-late-payday-super-payments/what-happens-if-you-dont-pay-super-correctly) |

[SGC is payable on assessment](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/missed-or-late-payday-super-payments/what-happens-if-you-dont-pay-super-correctly/what-happens-if-you-dont-pay-the-super-guarantee-charge). GIC accrues on unpaid SGC. If it remains unpaid after 28 days, the ATO issues a Notice to Pay. Count a further 28 days from the day after receipt. The penalty on the amount still outstanding is 25%, rising to 50% if the employer was liable for the same penalty in the previous 24 months. It falls to 0% for paydays covered by an exceptional circumstances determination.

The employer can [deduct SGC paid for paydays from 1 July 2026](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/missed-or-late-payday-super-payments/what-happens-if-you-dont-pay-super-correctly). Earlier quarterly SGC, GIC on late SGC and the late payment penalty are non-deductible.

### Fair Work pay slip and record-keeping penalties

[Fair Work Act s 539(2), item 29](https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_3/document_3.html) covers breaches of ss 535(1), (2) and (4) and 536(1), (2) and (3). The individual maximum is 60 penalty units, or 600 for a serious contravention. The [Commonwealth penalty unit is $364 from 1 July 2026](https://www.afsa.gov.au/professionals/resource-hub/penalty-units). [Section 12](https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_1/document_1.html) includes item 29 among the selected civil remedy provisions. [Section 546(2) and (2AA)](https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_3/document_3.html) apply a factor of 5 for a body corporate and a further factor of 5 if it is not a small business employer when the application is made.

| Respondent | Ordinary maximum per contravention | Serious maximum per contravention | Source |
| --- | --- | --- | --- |
| Individual | $21,840 | $218,400 | [FWO civil penalties](https://www.fairwork.gov.au/about-us/compliance-and-enforcement/litigation) |
| Body corporate that is a small business employer | $109,200 | $1,092,000 | [FWO civil penalties](https://www.fairwork.gov.au/about-us/compliance-and-enforcement/litigation) |
| Other body corporate, before the underpayment comparison | $546,000 | $5,460,000 | [FWO civil penalties](https://www.fairwork.gov.au/about-us/compliance-and-enforcement/litigation) and [s 546](https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_3/document_3.html) |

For the last row, [s 546(2A)](https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_3/document_3.html) sets the maximum at the **greater of the applicable amount above and 3 times the underpayment** if the contravention is associated with an underpayment, the applicant seeks that calculation and liability does not arise under s 550 for involvement in another's contravention. The [court determines the penalty](https://www.fairwork.gov.au/about-us/compliance-and-enforcement/litigation). A serious contravention requires knowledge or recklessness.

## 9. Cross-border points

Check [Schedule 15](https://www.ato.gov.au/tax-rates-and-codes/schedule-15-tax-table-for-working-holiday-makers) for working holiday makers, including employer registration, visa status and TFN details, before selecting a general scale. For a [foreign resident with a valid TFN](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/payee-declarations), use Schedule 1 Scale 3 and do not reduce withholding for tax offsets. Apply the no-TFN rules in section 3 where relevant.

For an employee seconded to Australia by a non-resident entity with all or part of their remuneration paid offshore and reported through a shadow payroll, check [ATO inbound assignee concessions](https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/single-touch-payroll/concessional-reporting). The concession excludes payments through Australian payroll. Check any PAYG variation and the reporting method before finalising. Use the actual payment date for PAYG withholding even if the shadow payroll records the payment later.

## 10. Two worked examples that recompute

### Pattern 1. Monthly PAYG and SG on $85,000

Assume a resident employee claims the tax-free threshold, has no offsets, Medicare adjustments, STSL debt or other deductions and earns only qualifying earnings below the annual base. The salary excludes employer super.

1. Monthly gross pay is $85,000 ÷ 12, rounded to $7,083.33. For [Schedule 1 conversion](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/working-out-the-weekly-earnings) only, add one cent. Multiply $7,083.34 by 3, divide by 13, discard cents and add $0.99. Weekly `x` is $1,634.99.
2. The [Scale 2 band from $1,282 to below $2,596](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/coefficients-to-use-in-formulas-for-withholding-from-weekly-payments) gives `0.3200 × 1,634.99 − 181.7319 = 341.4649`. [Round to $341](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/using-a-formula). Multiply by 13, divide by 3 and round again for **monthly PAYG of $1,478**.
3. Apply [12% SG](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/about-payday-super) to the original $7,083.33. The employer contributes **$850.00**. Net pay is $7,083.33 less $1,478, or **$5,605.33**.

```oa-check
name: Monthly PAYG withholding and SG on $85,000 salary, 2026-27, Scale 2
tolerance: 0
inputs:
  annual_salary: 85000
  a: 0.3200
  b: 181.7319
  sg_rate: 0.12
steps:
  - monthly_gross: round(annual_salary / 12, 2)
  - monthly_adjusted: monthly_gross + 0.01
  - weekly_x: floor(monthly_adjusted * 3 / 13) + 0.99
  - weekly_withholding: floor(a * weekly_x - b + 0.5)
  - monthly_withholding: floor(weekly_withholding * 13 / 3 + 0.5)
  - super_guarantee: floor(monthly_gross * sg_rate * 100 + 0.5) / 100
  - net_pay: monthly_gross - monthly_withholding
expected:
  monthly_gross: 7083.33
  monthly_adjusted: 7083.34
  weekly_x: 1634.99
  weekly_withholding: 341
  monthly_withholding: 1478
  super_guarantee: 850.00
  net_pay: 5605.33
```

### Pattern 2. Weekly casual pay

Assume an adult casual with a regular weekly pay cycle, a valid [25% loading](https://www.fairwork.gov.au/starting-employment/types-of-employees/casual-employees) under the applicable terms, a $28.50 base rate and 25 ordinary hours. The employer rounds the loaded hourly rate to $35.63 before multiplying by hours. Gross pay is $890.75. Under the same declaration assumptions as pattern 1, [weekly Scale 2](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/coefficients-to-use-in-formulas-for-withholding-from-weekly-payments) gives `0.3227 × 890.99 − 185.1935`, [rounded to $102](https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/using-a-formula). Net pay is $788.75. [Casual loading counts towards SG](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings), so the employer contributes $106.89. The casual has no paid annual or personal leave accrual but retains [unpaid carer's and compassionate leave](https://www.fairwork.gov.au/starting-employment/types-of-employees/casual-employees).

```oa-check
name: Weekly casual pay on a rounded hourly rate, 2026-27
tolerance: 0
inputs:
  base: 28.50
  loading: 0.25
  hours: 25
  a: 0.3227
  b: 185.1935
  sg_rate: 0.12
steps:
  - hourly: floor(base * (1 + loading) * 100 + 0.5) / 100
  - gross: hourly * hours
  - x: floor(gross) + 0.99
  - withheld: floor(a * x - b + 0.5)
  - net: gross - withheld
  - super_guarantee: floor(gross * sg_rate * 100 + 0.5) / 100
expected:
  hourly: 35.63
  gross: 890.75
  x: 890.99
  withheld: 102
  net: 788.75
  super_guarantee: 106.89
```

## Further checks on super and loan repayments

### Pattern 3. Salary sacrifice to super

Assume a salary of $120,000, all qualifying earnings, with $10,000 effectively sacrificed to super. The [cash salary reported at W1](https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/business-activity-statements-bas/pay-as-you-go-payg-withholding) is $110,000. The [sacrificed amount remains in qualifying earnings](https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings), so SG is $120,000 × 12% = $14,400. With no other concessional contributions, $14,400 + $10,000 = $24,400, within the [general $32,500 cap](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/contributions-caps). The fund generally taxes [concessional contributions at 15%](https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/growing-and-keeping-track-of-your-super/how-to-save-more-in-your-super/salary-sacrificing-super). Check the employee's actual tax position separately. Do not reduce the employer's SG payment by that tax.

```oa-check
name: Salary sacrifice to super and cap comparison, 2026-27
tolerance: 0
inputs:
  salary: 120000
  sacrifice: 10000
  sg_rate: 0.12
  cap: 32500
steps:
  - cash: salary - sacrifice
  - super_guarantee: salary * sg_rate
  - concessional: super_guarantee + sacrifice
  - remaining: cap - concessional
expected:
  cash: 110000
  super_guarantee: 14400
  concessional: 24400
  remaining: 8100
```

### Pattern 4. Annual STSL repayment

A HELP borrower with 2026-27 repayment income of $65,000 owes no compulsory repayment because income is below $69,528. For higher incomes, choose the band using repayment income including reportable super contributions. The [ATO's first 2 examples for 2026-27](https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-rates-and-repayment-thresholds) illustrate the change in calculation.

- At $86,380, the excess over $69,528 is $16,852. Multiply by 15% for **$2,527.80**.
- At $137,064, the excess over $129,717 is $7,347. Add 17% of that excess to $9,028 for **$10,276.99**.

```oa-check
name: STSL compulsory repayment, 2026-27 marginal scale
tolerance: 0
inputs:
  income_middle: 86380
  income_upper: 137064
  threshold: 69528
  upper_threshold: 129717
  base_upper: 9028
  rate_middle: 0.15
  rate_upper: 0.17
steps:
  - repayment_middle: floor((income_middle - threshold) * rate_middle * 100 + 0.5) / 100
  - repayment_upper: floor((base_upper + (income_upper - upper_threshold) * rate_upper) * 100 + 0.5) / 100
expected:
  repayment_middle: 2527.80
  repayment_upper: 10276.99
```

## 11. Ask the client first

- Where is the employee based, which award or agreement and classification apply, and what are their age, employment status, ordinary hours and actual shifts?
- What are the payment date, frequency, gross components, leave, salary sacrifice and authorised deductions?
- What do the latest declarations say about residency, TFN status, the tax-free threshold, offsets, Medicare and loan debts?
- Which fund should receive SG, how much has this employer paid in qualifying earnings this year and when did the fund receive previous contributions?
- What is the employer's withholding status, how many payees are there and which are closely held?
- In which jurisdictions does the employer pay wages, for what part of the year and with what local and Australia-wide group totals?

### Interaction with other skills

| Skill | When to use it |
| --- | --- |
| `payroll-workflow-base` | Organise the pay run and reconcile payments. |
| `australia-bookkeeping` | Post gross pay, employer costs, withholding, net pay and outstanding liabilities. |
| `au-gst-bas` | Reconcile PAYG withholding on the BAS or IAS to payroll. |
| `au-payg-instalments` | Check any separate instalment obligation on the activity statement. |
| `au-super-guarantee` | Check worker eligibility and super exceptions. |
| `au-payroll-tax` | Check grouping, wage allocation and jurisdiction-specific deductions. |

## Sources

| Source | Scope | URL | Read on |
| --- | --- | --- | --- |
| ATO | Read for tax tables from 1 July 2026, Schedules 1 and 8 | https://www.ato.gov.au/tax-rates-and-codes/tax-tables-overview | 2026-12-13 |
| ATO | Read for resident tax rates for 2026-27 and Medicare levy | https://www.ato.gov.au/tax-rates-and-codes/tax-rates-australian-residents | 2026-12-13 |
| ATO | Read for personal income tax rate changes | https://www.ato.gov.au/about-ato/new-legislation/in-detail/individuals/personal-income-tax-new-tax-cuts-for-every-australian-taxpayer | 2026-12-13 |
| ATO | Read for 2025-26 individual levy thresholds and SAPTO note | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-for-low-income-earners | 2026-12-13 |
| ATO | Read for 2025-26 family levy thresholds and dependent children | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy/medicare-levy-reduction/medicare-levy-reduction-family-income | 2026-12-13 |
| ATO | Read for MLS income test and 2026-27 tiers | https://www.ato.gov.au/individuals-and-families/medicare-and-private-health-insurance/medicare-levy-surcharge/medicare-levy-surcharge-income-thresholds-and-rates | 2026-12-13 |
| ATO | Read for study and training loans, table 1 and examples 1 and 2 | https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-rates-and-repayment-thresholds | 2026-12-13 |
| ATO | Read for Schedule 1, payee declarations and no-TFN rules | https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/payee-declarations | 2026-12-13 |
| ATO | Read for Schedule 1, weekly equivalents and pay period conversions | https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/working-out-the-weekly-earnings | 2026-12-13 |
| ATO | Read for Schedule 1, weekly coefficients including Scale 2 | https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/coefficients-to-use-in-formulas-for-withholding-from-weekly-payments | 2026-12-13 |
| ATO | Read for Schedule 1, formula and rounding | https://www.ato.gov.au/tax-rates-and-codes/payg-withholding-schedule-1-statement-of-formulas-for-calculating-amounts-to-be-withheld/using-a-formula | 2026-12-13 |
| ATO | Read for STP concessions, closely held payees and inbound assignees | https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/single-touch-payroll/concessional-reporting | 2026-12-13 |
| ATO | Read for withholding cycles, payment summaries and annual reports | https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/payg-withholding/paying-and-reporting-withheld-amounts | 2026-12-13 |
| ATO | Read for small and medium withholders | https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/payg-withholding/paying-and-reporting-withheld-amounts/paying-and-reporting-payg-withholding-amounts-for-small-and-medium-withholders | 2026-12-13 |
| ATO | Read for large withholder payments by withholding day | https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/payg-withholding/paying-and-reporting-withheld-amounts/paying-and-reporting-payg-withholding-amounts-for-large-withholders | 2026-12-13 |
| ATO | Read for activity statement due dates | https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/business-activity-statements-bas/due-dates-for-lodging-and-paying-your-bas | 2026-12-13 |
| ATO | Read for PAYG withholding labels and consequences of non-compliance | https://www.ato.gov.au/businesses-and-organisations/preparing-lodging-and-paying/business-activity-statements-bas/pay-as-you-go-payg-withholding | 2026-12-13 |
| business.gov.au | Read for SG eligibility, fund choice, SuperStream and STP | https://business.gov.au/finance/superannuation | 2026-12-13 |
| ATO | Read for Payday Super transition, reporting and quarterly deadlines | https://www.ato.gov.au/businesses-and-organisations/super-for-employers/about-payday-super | 2026-12-13 |
| ATO | Read for qualifying earnings, commissions, overtime and salary sacrifice | https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/what-payments-are-qualifying-earnings | 2026-12-13 |
| ATO | Read for SG percentage and annual base, tables 21 and 23 | https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee | 2026-12-13 |
| ATO | Read for concessional contributions and general cap | https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/contributions-caps | 2026-12-13 |
| ATO | Read for fund receipt, business days and extended deadlines | https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/payment-deadlines-for-payday-super | 2026-12-13 |
| ATO | Read for SGC components, choice loading, disclosure and deductions | https://www.ato.gov.au/businesses-and-organisations/super-for-employers/missed-or-late-payday-super-payments/what-happens-if-you-dont-pay-super-correctly | 2026-12-13 |
| ATO | Read for unpaid SGC, Notice to Pay and late payment penalty | https://www.ato.gov.au/businesses-and-organisations/super-for-employers/missed-or-late-payday-super-payments/what-happens-if-you-dont-pay-super-correctly/what-happens-if-you-dont-pay-the-super-guarantee-charge | 2026-12-13 |
| ATO | Read for first year of Payday Super, PCG 2026/1 | https://www.ato.gov.au/businesses-and-organisations/super-for-employers/missed-or-late-payday-super-payments/getting-it-right-compliance-in-the-first-year-of-payday-super | 2026-12-13 |
| Payroll Tax Australia | Read for rates, thresholds, deductions and annual returns | https://www.payrolltax.gov.au/harmonisation/payroll-tax-rates-and-thresholds | 2026-12-13 |
| Revenue NSW | Read for 2026-27 threshold and adjustments | https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/payroll-tax/lodge-and-pay-returns/thresholds-and-rates | 2026-12-13 |
| State Revenue Office Victoria | Read for deduction, rates and surcharges | https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/payroll-tax-current-rates | 2026-12-13 |
| Queensland Revenue Office | Read for rates, regional discount and levy | https://qro.qld.gov.au/payroll-tax/calculate/rates-thresholds/ | 2026-12-13 |
| Queensland Revenue Office | Read for deduction calculation | https://qro.qld.gov.au/payroll-tax/calculate/deductions/ | 2026-12-13 |
| ACT Revenue Office | Read for registration and Australia-wide wages | https://www.revenue.act.gov.au/payroll-tax | 2026-12-13 |
| ACT Revenue Office | Read for group wage bands and the university cap | https://www.revenue.act.gov.au/business-taxes-and-levies/payroll-tax/about-payroll-tax | 2026-12-13 |
| ACT Revenue Office | Read for ACT taxable wages, designated group employers and threshold apportionment | https://www.revenue.act.gov.au/business-taxes-and-levies/payroll-tax/calculating-payroll-tax | 2026-12-13 |
| FWO | Read for coverage of the National Employment Standards | https://www.fairwork.gov.au/employment-conditions/national-employment-standards | 2026-12-13 |
| FWO | Read for award and agreement rates and commencement | https://www.fairwork.gov.au/pay-and-wages/minimum-wages | 2026-12-13 |
| Fair Work Commission | Read for national minimum wage and casual loading | https://fwc.gov.au/work-conditions/minimum-wages-and-conditions/national-minimum-wage | 2026-12-13 |
| FWO | Read for casual rates and entitlements | https://www.fairwork.gov.au/starting-employment/types-of-employees/casual-employees | 2026-12-13 |
| FWO | Read for ordinary hours, spread of hours and additional hours | https://www.fairwork.gov.au/employment-conditions/hours-of-work-breaks-and-rosters/hours-of-work | 2026-12-13 |
| Fair Work Act 2009, compilation 73 from 7 July 2026, vol 1 | Read for ss 12, 62 to 64, 87 and 99 | https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_1/document_1.html | 2026-12-13 |
| FWO | Read for annual leave, accrual and shiftworkers | https://www.fairwork.gov.au/leave/annual-leave | 2026-12-13 |
| FWO | Read for sick and carer's leave and unpaid leave | https://www.fairwork.gov.au/leave/sick-and-carers-leave | 2026-12-13 |
| FWO | Read for paid sick and carer's leave accrual | https://www.fairwork.gov.au/leave/sick-and-carers-leave/paid-sick-and-carers-leave | 2026-12-13 |
| FWO | Read for compassionate leave and payment | https://www.fairwork.gov.au/leave/compassionate-and-bereavement-leave | 2026-12-13 |
| FWO | Read for long service leave laws, awards and portable schemes | https://www.fairwork.gov.au/leave/long-service-leave | 2026-12-13 |
| FWO | Read for eligibility and applying for parental leave | https://www.fairwork.gov.au/leave/parental-leave/before-parental-leave | 2026-12-13 |
| FWO | Read for arrangements during parental leave and extensions | https://www.fairwork.gov.au/leave/parental-leave/during-parental-leave | 2026-12-13 |
| Services Australia | Read for Parental Leave Pay days and super | https://www.servicesaustralia.gov.au/paid-parental-leave-scheme-changes | 2026-12-13 |
| Services Australia | Read for daily rate and sharing Parental Leave Pay | https://www.servicesaustralia.gov.au/how-much-parental-leave-pay-you-can-get | 2026-12-13 |
| FWO | Read for public holiday absence and work location | https://www.fairwork.gov.au/leave/public-holidays | 2026-12-13 |
| FWO | Read for reasonable requests and payment for public holidays | https://www.fairwork.gov.au/employment-conditions/public-holidays/not-working-on-public-holidays | 2026-12-13 |
| FWO | Read for redundancy pay scale and ordinary hours | https://www.fairwork.gov.au/ending-employment/redundancy/redundancy-pay-and-entitlements | 2026-12-13 |
| FWO | Read for redundancy exclusions and small business headcount | https://www.fairwork.gov.au/ending-employment/redundancy/who-doesnt-get-redundancy-pay | 2026-12-13 |
| Fair Work Act 2009, compilation 73 from 7 July 2026, vol 2 | Read for ss 535 and 536, records and pay slips | https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_2/document_2.html | 2026-12-13 |
| FWO | Read for pay slips, Fair Work Regulations 2009 regs 3.45 to 3.48 | https://www.fairwork.gov.au/pay-and-wages/paying-wages/pay-slips | 2026-12-13 |
| FWO | Read for employment records, pay slip particulars and deductions | https://www.fairwork.gov.au/tools-and-resources/fact-sheets/pay-and-employment-conditions/record-keeping-pay-slips | 2026-12-13 |
| Australian Financial Security Authority | Read for Commonwealth penalty units | https://www.afsa.gov.au/professionals/resource-hub/penalty-units | 2026-12-13 |
| Fair Work Act 2009, compilation 73 from 7 July 2026, vol 3 | Read for s 539(2) item 29 and s 546, penalty limits | https://www.legislation.gov.au/C2009A00028/2026-07-07/2026-07-07/text/original/epub/OEBPS/document_3/document_3.html | 2026-12-13 |
| FWO | Read for litigation, maximum penalties and serious contraventions | https://www.fairwork.gov.au/about-us/compliance-and-enforcement/litigation | 2026-12-13 |
| business.gov.au | Read for employer registration before withholding | https://business.gov.au/registrations/register-for-taxes/register-for-pay-as-you-go-payg-withholding | 2026-12-13 |
| ATO | Read for WPN on the registration advice | https://www.ato.gov.au/businesses-and-organisations/super-for-employers/paying-super-on-payday/superstream-for-employers | 2026-12-13 |
| business.gov.au | Read for insurance and state requirements | https://business.gov.au/risk-management/insurance/types-of-business-insurance | 2026-12-13 |
| ATO | Read for 2026 withholding schedules, additional payments | https://www.ato.gov.au/law/view/view.htm?docid=%22OPS%2FLI202618%2F00001%22 | 2026-12-13 |
| ATO | Read for loan withholding and termination payments | https://www.ato.gov.au/tax-rates-and-codes/study-and-training-support-loans-weekly-tax-table | 2026-12-13 |
| WA Government | Read for threshold taper and tax calculation | https://www.wa.gov.au/government/multi-step-guides/Payroll%20Tax%20Employer%20Guide/calculation-payroll-tax-employer-guide | 2026-12-13 |
| Territory Revenue Office | Read for threshold change in 2025 | https://treasury.nt.gov.au/dtf/territory-revenue-office/whats-new/changes-to-payroll-tax-from-1-july-2025 | 2026-12-13 |
| Territory Revenue Office | Read for rate for large employers from July 2026 | https://treasury.nt.gov.au/dtf/territory-revenue-office/payroll-tax/payroll-changes-from-1-july-2026 | 2026-12-13 |
| ATO | Read for employees doing domestic or private work | https://www.ato.gov.au/calculators-and-tools/employee-or-contractor | 2026-12-13 |
| ATO | Read for rate from July 2025 | https://www.ato.gov.au/businesses-and-organisations/small-business-newsroom/the-final-sg-rate-increase-is-coming-on-1-july | 2026-12-13 |
| FWO | Read for first full pay period and national minimum | https://www.fairwork.gov.au/about-us/workplace-laws/annual-wage-review/annual-wage-review-2026 | 2026-12-13 |
| FWO | Read for shiftworkers outside agreements and awards | https://www.fairwork.gov.au/tools-and-resources/fact-sheets/leave-entitlements/annual-leave | 2026-12-13 |
| FWO | Read for personal leave base rate | https://www.fairwork.gov.au/leave/sick-and-carers-leave/paid-sick-and-carers-leave/payment-for-sick-and-carers-leave | 2026-12-13 |
| FWO | Read for eligibility and duration | https://www.fairwork.gov.au/tools-and-resources/fact-sheets/leave-entitlements/parental-leave-and-related-entitlements | 2026-12-13 |
| FWO | Read for extension requests | https://www.fairwork.gov.au/leave/parental-leave/during-parental-leave/extending-parental-leave | 2026-12-13 |
| ATO | Read for WPN reporting exemption | https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/single-touch-payroll/deferrals-and-exemptions/exemptions-from-stp-reporting | 2026-12-13 |
| ATO | Read for IAS forms and obligations | https://www.ato.gov.au/forms-and-instructions/approved-forms-consolidated-list-by-tax-topic/instalment-activity-statement | 2026-12-13 |
| GST Act 1999 | Read for s 9-20(2)(a), employees | https://www.legislation.gov.au/C2004A00446/2025-11-01/2025-11-01/text/original/epub/OEBPS/document_1/document_1.html | 2026-12-13 |
| LI 2026/20 | Read for s 5, subsequent scheduled payment | https://www.legislation.gov.au/F2026L00784/asmade/2026-06-24/text/original/epub/OEBPS/document_1/document_1.html | 2026-12-13 |
| ATO | Read for amount of the withholding penalty | https://www.ato.gov.au/individuals-and-families/paying-the-ato/interest-and-penalties/penalties/failure-to-withhold | 2026-12-13 |
| ATO | Read for deduction conditions | https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/payg-withholding/payg-withholding-compliance/removing-tax-deductibility-of-non-compliant-payments | 2026-12-13 |
| ATO | Read for overdue amounts | https://www.ato.gov.au/individuals-and-families/paying-the-ato/interest-and-penalties/interest-we-charge/general-interest-charge | 2026-12-13 |
| ATO | Read for Schedule 15 and employer registration | https://www.ato.gov.au/tax-rates-and-codes/schedule-15-tax-table-for-working-holiday-makers | 2026-12-13 |
| ATO | Read for contributions tax and employer super | https://www.ato.gov.au/individuals-and-families/super-for-individuals-and-families/super/growing-and-keeping-track-of-your-super/how-to-save-more-in-your-super/salary-sacrificing-super | 2026-12-13 |
| Treasury Laws Amendment (Delivering an Efficient and Trusted Tax System) Act 2026 | Schedule 5, items 2 to 14, low-income thresholds and application | https://www.legislation.gov.au/C2026A00058/asmade/2026-06-30/text/original/epub/OEBPS/document_1/document_1.html | 2026-12-13 |
| Medicare Levy Act 1986 | Sections 3, 7 and 8, individual and family tests, compilation 53 from 1 July 2026 | https://www.legislation.gov.au/C2004A03351/2026-07-01/2026-07-01/text/original/epub/OEBPS/document_1/document_1.html | 2026-12-13 |
| ATO | Read for effective salary sacrifice, timing and assessable income | https://www.ato.gov.au/businesses-and-organisations/hiring-and-paying-your-workers/fringe-benefits-tax/salary-sacrificing | 2026-12-13 |

Not yet confirmed for an individual employer or employee: the workers' compensation premium and declaration date, applicable overtime and leave loading terms and the long service leave rules for the employment. Obtain the policy, industrial instrument and service record before using case-specific amounts.

Have a qualified professional review and sign off on the payroll results before you lodge, pay or act on them.

> Contributed by Ryan Duguid.

> Contributed by Ryan Duguid.

> Contributed by Ryan Duguid.

> Contributed by Ryan Duguid.

> Contributed by Ryan Duguid.
