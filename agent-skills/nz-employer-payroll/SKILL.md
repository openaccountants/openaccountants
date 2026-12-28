---
name: nz-employer-payroll
description: "Use this skill for ordinary New Zealand employer payroll paid from 1 April 2026 to 31 March 2027: PAYE on salary and wages (tax codes M, ME, secondary codes, ND, NSW, CAE, EDW, STC tailored codes), the employee ACC earners' levy inside PAYE, extra pay and bonuses, pay on termination and ordinary student-loan deductions. Trigger on NZ payroll, PAYE, IR330, tax code, extra pay, bonus, student loan deduction, tailored tax code. Recovery, child-support, court and arrears notices, payday filing, corrections and penalties are in nz-payroll-notices-filing-penalties. KiwiSaver and ESCT are in nz-kiwisaver-esct; employee share schemes in nz-employee-share-schemes."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/nz-employer-payroll"
  jurisdiction: "NZ"
  tax_year: "2026"
  last_updated: "2026-12-19"
---

# New Zealand employer payroll: PAYE, student loans, deductions and payday filing (2026-27)

Figures are for tax year 2026, meaning payroll paid from 1 April 2026 to 31 March 2027 (the New Zealand 2026-27 tax year, which Inland Revenue calls the 2027 income year). All amounts are New Zealand dollars. Written by Ryan Duguid on his fork (ryanduguid/openaccountants, rules checked 12 and 13 November 2026) and imported on 14 November 2026. It has not been reviewed by an accountant.

## Scope and who this is for

Use the actual payday. [Inland Revenue (IRD)](https://www.ird.govt.nz/employing-staff/deductions-from-income/deductions-from-salary-and-wages) applies the new rate to the whole payment even when the pay period spans 1 April. This Guide covers salary, wages and selected extra pay for 1 April 2026 to 31 March 2027. From 1 April 2027 only the new annual ACC figures below are covered. Use the tables for the actual year for everything else.

- **Covers:** PAYE and the employee earners' levy, student-loan deductions, tailored codes and certificates, extra pay and pay on termination.
- **Companions:** student-loan recovery, child-support, court and arrears notices, payday filing, paying deductions, corrections, records and penalties are in `nz-payroll-notices-filing-penalties`. KiwiSaver deductions, employer contributions and ESCT are in `nz-kiwisaver-esct`. Employee share scheme benefits through payroll, and exempt schemes, are in `nz-employee-share-schemes`. The self-employed person's own ACC levies are in `nz-acc-levies`; the employee's annual IR3 is in `nz-income-tax-ir3`.
- **Does not cover:** employment-law entitlements (leave, holiday pay, minimum wage), fringe benefit tax, cross-border employment, contractors' schedular payments and the employer's ACC invoice.

## Ask the client first

- Confirm the employer has registered in myIR or on IR334. Record payday, frequency and period covered. [IR335 p 7](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)
- Employee classification, completed IR330 tax-code declaration and any Inland Revenue tax-code, tailored-rate, student-loan, child-support or arrears notice. Resolve conflicting instructions before using a rate.

## The method, step by step

1. **Confirm the employer, payday and frequency.** Registration as an employer, the actual payday, pay frequency and the period covered.
2. **Confirm the code.** Use the IR330 code and any Inland Revenue notice; with no completed IR330 use ND (45% plus the earners' levy) unless an exception applies.
3. **Classify each payment.** Ordinary pay, extra pay, pay on termination or another special payment each have their own method below.
4. **Work out PAYE, student loans and any notices.** Use the applicable method below. Do not add the earners’ levy a second time.
5. **File and pay after reconciling notices** using `nz-payroll-notices-filing-penalties`.

### Rates, bands and thresholds

Key figures for payroll paid from 1 April 2026 to 31 March 2027. The detail and conditions are in the sections below.

| Item | Figure | Condition | Source |
| --- | --- | --- | --- |
| Earners' levy rate inside PAYE | 1.75% | GST-inclusive; on liable earnings up to the maximum | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/acc-clients-and-carers/acc-earners-levy-rates |
| Maximum liable earnings for the earners' levy | $156,641 | Per employee for the year | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/acc-clients-and-carers/acc-earners-levy-rates |
| Maximum annual earners' levy | $2,741.22 | Annual figure only, check exceptions below | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/acc-clients-and-carers/acc-earners-levy-rates |
| Up to $15,600 | 10.5% | Marginal income tax on this slice before credits and ACC | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes |
| $15,601 to $53,500 | 17.5% | Marginal income tax on this slice before credits and ACC | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes |
| $53,501 to $78,100 | 30% | Marginal income tax on this slice before credits and ACC | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes |
| $78,101 to $180,000 | 33% | Marginal income tax on this slice before credits and ACC | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes |
| Above $180,000 | 39% | Marginal income tax on this slice before credits and ACC | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes |
| NSW code | 10.5% plus the 1.75% earners' levy | Confirmed recognised seasonal employment | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| Student-loan annual repayment threshold | $24,128 | Annual reference only. Use period thresholds on main SL pay | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| Student-loan deduction rate | 12% of pay over the period threshold | Weekly threshold $464, fortnightly $928 | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |


### PAYE and the employee ACC levy

Use an IR330 with name, IRD number and tax code. Apply an IRD code correction from the next pay period. If a new IR330 follows the correction letter, use the newly declared code. Resolve any other conflict before calculating. For ordinary salary and wages with no completed IR330, overriding instruction or exception, use ND at 45% plus applicable ACC and report ND. Refer any possible first-month RSE exception before defaulting. Contractor payments under IR330C are separate. [IRD salary and wage deductions](https://www.ird.govt.nz/employing-staff/deductions-from-income/deductions-from-salary-and-wages), [IR335 pp 9–13](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

For ordinary main or secondary wages use the [weekly or fortnightly tables (IR340)](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir340/ir340-apr-2026.pdf?modified=20260323203256), the [4-weekly or monthly tables (IR341)](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir341/ir341-apr-2026.pdf?modified=20260323203458) or the [IRD PAYE calculator](https://www.ird.govt.nz/employing-staff/deductions-from-income/deductions-from-salary-and-wages) where permitted. PAYE already includes applicable ACC. Check the exclusions on page 4 of both IR340 and IR341. In particular do not use the ordinary tables for tailored PAYE, ND, NSW, CAE, EDW, employee share schemes, lump sums, irregular bonuses, monthly bonuses where a month has multiple pay periods, bonuses covering multiple months or a broken period, daily, casual, 3-weekly, half-monthly or changing periods. A special loan rate or temporary KiwiSaver reduction needs its own calculation even where ordinary PAYE tables remain available. Refer an unlisted amount or frequency if the applicable official calculation cannot be obtained. Do not interpolate.

| Employee earners' levy period | GST-inclusive rate | Maximum annual liable earnings | Maximum annual levy | Source |
|---|---:|---:|---:|---|
| 1 April 2026 to 31 March 2027 | 1.75% | $156,641 | $2,741.22 | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/acc-clients-and-carers/acc-earners-levy-rates |
| 1 April 2027 to 31 March 2028 | 1.83% | $160,244 | $2,932.47 | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/acc-clients-and-carers/acc-earners-levy-rates |

For **1 April 2026 to 31 March 2027 only**, [IR335 p 18](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131) lists maximum earnings of $3,012 weekly, $6,024 fortnightly, $12,048 every 4 weeks and $13,053 monthly. The maximum does not apply to ordinary PAYE on regular secondary income, casual agricultural employee payments, election day earnings or ND earnings. Distinguish these withholding rules from final annual liability, multiple jobs and extra pay. Do not derive a period deduction by dividing the annual maximum.

After PAYE deduct child support before student loans, KiwiSaver and other deductions from net pay. For a child-support notice, the [IR335 pp 23–24 example](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131) applies 40% to gross less the income-tax part of PAYE. At $600 gross, $94.50 PAYE less $10.50 ACC gives $84 tax and a limit of 40% × $516 = $206.40. The example uses earnings before child support, despite the introductory wording. This limit is specific to child support. Refer any notice, shortfall or disputed base to `nz-payroll-notices-filing-penalties`.

The employee earners’ levy is part of PAYE. Use the [IRD levy table](https://www.ird.govt.nz/income-tax/income-tax-for-individuals/acc-clients-and-carers/acc-earners-levy-rates) for the applicable rate. Check the employer’s ACC invoice separately. In [ACC’s business group example, pages 2–4](https://www.acc.co.nz/assets/business/experience-rating-for-business-groups.pdf), the Work Account levy depends on business activity and liable employee earnings. ACC adds the Working Safer levy. Check the employer’s classification, liable payroll, applicable rates and adjustments against the current invoice. Do not deduct either employer charge from wages using this Guide.

### Ordinary M and ME calculations

Use only one main code at a time. For M, M SL, ME or ME SL, start with the actual period and include taxable allowances and regular single-period bonuses. Use [IR340 pp 3–4](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir340/ir340-apr-2026.pdf?modified=20260323203256) or [IR341 p 3](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir341/ir341-apr-2026.pdf?modified=20260323203458) as applicable. Keep student loans separate from PAYE.

1. For an **annual tax cross-check only**, assume consistent period pay for 52 weeks, 26 fortnights, 13 four-week periods or 12 months. Case 1 multiplies pay including cents and drops annual cents to obtain A. This is a comparison assumption, not a payroll rounding instruction.
2. For whole-dollar A, the following equivalents of the [IRD marginal tax bands](https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes) give annual tax before credit and ACC. Each offset preserves tax accumulated through the lower bands. Start at zero and add the previous threshold multiplied by the increase in the marginal rate. For example, the first offset is $15,600 × (17.5% − 10.5%) = $1,092. The next is $1,092 + $53,500 × (30% − 17.5%) = $7,779.50.

| Whole-dollar annual income A | Annual income tax | Source |
|---|---|---|
| $1 to $15,600 | A × 10.5% | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes |
| $15,601 to $53,500 | A × 17.5% − $1,092.00 (computed offset) | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes |
| $53,501 to $78,100 | A × 30% − $7,779.50 (computed offset) | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes |
| $78,101 to $180,000 | A × 33% − $10,122.50 (computed offset) | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes |
| Above $180,000 | A × 39% − $20,922.50 (computed offset) | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes |

3. Keep the employee levy inside PAYE. For an ordinary annual illustration at or above the 2026–27 cap use the published $2,741.22 maximum. Use the actual period table for payroll.
4. For a fully qualifying year the [independent earner tax credit (IETC)](https://www.ird.govt.nz/income-tax/income-tax-for-individuals/individual-tax-credits/independent-earner-tax-credit-ietc) is at most $520. Between $24,000 and $66,000 it is $10 weekly. Above $66,000 subtract 13 cents per dollar of excess, reaching zero at $70,000. Exclude losses brought forward when testing income. Check the actual months of eligibility.
5. **Do not use the old manual conversion to run payroll.** Case 1 illustrates annual tax and ACC divided by 52, truncation to cents, conversion of that weekly figure to a longer period and a second truncation. Neither that sequence nor six-decimal intermediate precision is established by the public tables. Use an applicable official result or refer.

The payroll credit formula does not establish IETC eligibility. Check NZ tax residence, total annual income and the exclusion where the employee or partner is entitled to and receives Working for Families, and the exclusions for income-tested benefits, NZ Superannuation, Veteran's Pension and overseas equivalents. Entitlement is tested by whole months. Use ME/ME SL only under the appropriate declaration; a main job below $24,000 with total income in the eligible range may need a tailored code or year-end credit. A year-end assessment may correct too much or too little credit. [IETC eligibility](https://www.ird.govt.nz/income-tax/income-tax-for-individuals/individual-tax-credits/independent-earner-tax-credit-ietc), [salary/wage instructions](https://www.ird.govt.nz/income-tax/income-tax-for-individuals/individual-tax-credits/independent-earner-tax-credit-ietc/getting-the-independent-earner-tax-credit-if-you-earn-salary-or-wages) For multiple jobs, the salary page requires main earnings above $24,000 and total income within the range to use ME or ME SL. Refer exactly $24,000 in the main job with other jobs. Where entitlement to Working for Families and actual receipt differ, resolve the code with IRD before applying a credit. [IR335 p 10](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

### Ordinary secondary codes and ND

Choose the secondary code from estimated annual income across all sources. Check the declaration, any higher rate chosen and any IRD direction. The figures below include ACC and exclude student-loan deductions. [IR335 pp 10–11](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

| Estimated annual total income | Secondary code, with SL where required | Standard PAYE including ACC | Source |
|---|---|---:|---|
| Up to $15,600 | SB / SB SL | 12.25% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| $15,601 to $53,500 | S / S SL | 19.25% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| $53,501 to $78,100 | SH / SH SL | 31.75% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| $78,101 to $180,000 | ST / ST SL | 34.75% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| Above $180,000 | SA / SA SL | 40.75% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |

Apply the code to the entire secondary payment using the actual period method. No progressive allocation within this job. Case 6 assumes whole-dollar pay and cent truncation for comparison. Confirm the result for fractional amounts before paying.

For ordinary ND wages, include overtime, regular bonuses and taxable allowances. Multiply whole dollars of total earnings by 46.75% including ACC. Report ND. Refer fractional-cent results for the applicable rounding rule. [IR335 p 13](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

### Ordinary NSW, CAE and EDW calculations

Confirm the employment and the code separately. The following limits apply to these examples. [IRD code instructions](https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/what-tax-code-should-i-use), [IR335 pp 50–51, 57–58](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

| Code | Employment covered by the instructions | Source |
|---|---|---|
| NSW | Recognised seasonal workers and holders of a work visa as foreign crew of a vessel fishing New Zealand waters. | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/what-tax-code-should-i-use |
| CAE | Check day-to-day casual seasonal agricultural work for up to 3 months and no other income during that period. Check shearers and shed hands separately. Refer competing income, business owners, permanent or ordinary farm work, a farmer shearing for others, wool classers, mixed shed roles, weather interruptions, and uncertain horticultural, market garden, nursery, orchard, tobacco or similar activities for the statutory test. Do not infer eligibility or extend the 3-month condition to all roles. | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/what-tax-code-should-i-use |
| EDW | For temporary general-election work, IRD specifies the 2 weeks of advance voting and election day. Use an appropriate ordinary declaration outside that window unless a separate rule is established. Refer work immediately after polling, local or simultaneous polls, authority versus party payments and any disputed official, interpreter, usher or other role. IR335’s broader polling-day description alone cannot resolve them. | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/what-tax-code-should-i-use |

**Hold the first-month recognised seasonal employer (RSE) exception.** Establish the employment period, worker status and notification before choosing NSW or ND. Resolve Tax Administration Act sections 24B–24E and Schedule 5 Parts A and B including clause 3, changes and Commissioner instructions. Cases 22–23 assume outcomes only. Do not infer an automatic code change on a month boundary. Also refer unresolved Income Tax Act YA 1 worker definitions above.

For **confirmed** ordinary pay during 1 April 2026 to 31 March 2027, use [IR335 pp 50, 51 and 57](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131).

1. Identify ordinary taxable pay for the period, including taxable allowances. Keep non-taxable allowances and separately classified extra pay out of that ordinary base.
2. Check the actual pay including cents. Do not substitute the M/ME annual cross-check.
3. For established recognised seasonal employment with a registered RSE employer, NSW is 12.25% including ACC. For CAE or EDW the ordinary flat rate is 19.25%. Confirm any foreign-crew application separately.
4. Deduct PAYE once from cash pay. Refer whole-dollar conversion and fractional-cent handling for these codes. Cases 20–25 assume a whole-dollar base and truncation solely for comparison.

Refer NSW maximum-earnings or unusual levy cases. Do not transfer a main-code or final multi-job calculation to a flat code.

Do not deduct ordinary student-loan repayments on CAE, EDW or NSW earnings. Recognised seasonal workers are ineligible for KiwiSaver and may have child support by notice. Refer any other NSW KiwiSaver or filing-line question. Check CAE and EDW KiwiSaver membership independently. [IR335 pp 20, 57](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

### Ordinary student-loan deductions

For the tax year ending **31 March 2027**, [IR335 p 20](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131) gives an annual repayment threshold of **$24,128**. The main-job thresholds are **$464 weekly**, **$928 fortnightly**, **$1,392 every 3 weeks**, **$1,856 every 4 weeks** and **$2,010.66 monthly**. Use the published monthly figure, not rounded annual division.

For M SL or ME SL, include overtime, regular bonuses and taxable allowances. Deduct 12% of the positive balance over the applicable period threshold. For secondary SL codes deduct 12% of all gross pay, including taxable allowances. Do not transfer unused threshold without a special rate. Use the applicable official result for gross pay with cents or fractional-cent deductions. Cases 4–6 assume truncation only for comparison. [IR335 pp 20–21](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131), [IR340 p 4](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir340/ir340-apr-2026.pdf?modified=20260323203256)

Check the actual SL declaration and any repayment exemption, special rate or extra-deduction notice before using these ordinary rules. An unused primary-job threshold does not automatically transfer to a second job; apply for the appropriate special rate. Inland Revenue's [salary/wage student-loan page](https://www.ird.govt.nz/repaying-my-student-loan-when-i-earn-salary-or-wages) explains that distinction but labels its annual threshold as the **2026 tax year**; IR335 p 20 supplies this guide's period-specific figures. Exemptions, recovery deductions and irregular or special payments need their own checks.

### Tailored tax codes and student-loan certificates

Check name and IRD number against the declaration, current tax year, applicable dates, employer, rates and threshold terms. Apply the specified PAYE rate to gross earnings including overtime, regular bonuses and taxable allowances. Check whether it includes ACC and never add it twice. Report tailored PAYE as STC, including when combined with a special loan rate. For a loan-only certificate use the code shown. Use the normal SL method unless replaced by a specific instruction. Refer cents and any uncertainty about the base. [IR335 pp 13–15](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

Apply a special loan rate only as instructed for the named employer. Check main-job excess versus secondary gross pay. Check quarterly renewal and resume regular deductions next pay if not renewed. Do not backdate. On tailored certificate expiry without replacement or a new declaration, revert to the last IR330 for wages, otherwise ordinary ND subject to the exceptions above. [IR335 pp 15, 21–22](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

A full-time student expecting annual earnings below the threshold may apply for an exemption. Stop deductions on receiving the certificate through 31 March. If not renewed, restore the latest IR330 code and deductions. Follow the actual code instruction. Keep voluntary SLBOR and compulsory SLCIR deductions separate. Refer interactions or any cancellation before changing recovery deductions. [IR335 pp 21–23](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

### Extra pay: choose the calculation before choosing a rate

Annual or special bonuses, cashed-up leave, back pay, redundancy and retiring payments can be extra pay. Overtime and regular payments are outside this calculation. Establish the legal character, connection to employment ending, code and any higher-rate request. Combine lump sums in the same period. Do not use the ordinary PAYE calculator or apply these steps to backdated ACC, MSD or Veterans’ Affairs payments. Use `nz-employee-share-schemes` for employee share schemes. [IRD lump sums](https://www.ird.govt.nz/employing-staff/payday-filing/non-standard-filing-of-employment-information/lump-sum-payments), [IR335 p 38](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

CAE and EDW extra pay uses the primary method. NSW, ND and tailored codes use their applicable special rate. On ordinary levy-liable extra pay below the maximum, NSW is 12.25% and ND 46.75%. For redundancy, retirement or a maximum already reached, IR335 specifies 10.5% for NSW and 45% for ND. Refer mixed or disputed cases. [IRD non-termination](https://www.ird.govt.nz/calculate-lump-sum-paye), [IRD termination](https://www.ird.govt.nz/employing-staff/payday-filing/non-standard-filing-of-employment-information/lump-sum-payments/calculate-paye-for-a-lump-sum-payment-end-of-employment), [IR335 pp 38–39](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

For a **non-termination** extra payment under an ordinary primary or secondary code:

1. Add regular payments for the 4 weeks ending on the actual payment date, excluding all extra pay. Multiply by 13 for weekly, fortnightly or 4-weekly pay and by 12 for monthly pay. Refer absent or incomplete history, including one prior pay period, before using an assumed zero or a different multiplier. [IRD payment window](https://www.ird.govt.nz/calculate-lump-sum-paye), [IR335 p 39](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)
2. Add the secondary low threshold below, or zero for a primary code. Call the result B. Add extra pay E to B for the rate selection total G. Refer fractional-band boundaries. Do not assume a right to truncate G. [IR335 pp 39–41](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)
3. Select the income-tax rate for G and apply it to the whole extra payment, allowing a valid higher-rate request. Confirm any requested rate including a move to 17.5%, 30%, 33% or 39% before using it. Account for ACC separately. [IR335 pp 40–42](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

| Secondary code, with or without SL | Amount added to annualised income | Source |
|---|---:|---|
| SB | $0 | https://www.ird.govt.nz/calculate-lump-sum-paye |
| S | $15,601 | https://www.ird.govt.nz/calculate-lump-sum-paye |
| SH | $53,501 | https://www.ird.govt.nz/calculate-lump-sum-paye |
| ST | $78,101 | https://www.ird.govt.nz/calculate-lump-sum-paye |
| SA | $180,001 | https://www.ird.govt.nz/calculate-lump-sum-paye |

| Whole-dollar G | Income-tax rate, excluding ACC | Source |
|---|---:|---|
| Up to $15,600 | 10.5% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| $15,601-$53,500 | 17.5% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| $53,501-$78,100 | 30% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| $78,101-$180,000 | 33% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| Above $180,000 | 39% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |

The [non-termination](https://www.ird.govt.nz/calculate-lump-sum-paye) and [end-of-employment tables](https://www.ird.govt.nz/employing-staff/payday-filing/non-standard-filing-of-employment-information/lump-sum-payments/calculate-paye-for-a-lump-sum-payment-end-of-employment) include the first dollar of each income-tax band. Use the [IR335 p 40](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131) whole-dollar thresholds. Do not apply a rate only to the excess.

Redundancy payments, retiring allowances and employee share scheme benefits are exempt from the earners’ levy. For ordinary levy-liable extra pay wholly below $156,641, include 1.75%. Above an already exhausted cap omit the levy. For **secondary** income crossing the cap with a whole-dollar annual estimate up to $180,000, IR335 p 41 gives a specific split. Apply the rate with levy to the amount up to $156,641 after annualised income plus the low threshold, and the rate without levy to the balance. Refer exact cap overlaps, fractional-cent results, mixed levy character and **primary** crossings. Refer secondary crossings above $180,000 because the table shows 39% in both columns. The worked example changes its annual estimate between pages 41 and 42. Do not copy its totals. The web tables repeat $156,641 and IR335 p 39 excludes the levy when the primary total exceeds the cap. The secondary split does not establish a primary split. [IR335 pp 39–42](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131), [IRD levy table](https://www.ird.govt.nz/calculate-lump-sum-paye)

For tailored rates use the certificate. If a redundancy or retirement amount is exempt, obtain the applicable tax-only instruction and confirm the non-liable reporting treatment. Case 18 assumes a 24% rate includes 1.75 percentage points of levy. Its 22.25% difference is arithmetic only. Do not manually adjust a certificate based on that case. [IRD tailored-code instructions](https://www.ird.govt.nz/employing-staff/payday-filing/non-standard-filing-of-employment-information/lump-sum-payments/calculate-paye-for-a-lump-sum-payment-end-of-employment)

### Extra pay when employment ends

For termination lump sums paid on or after 1 April 2025, add amounts paid for the last 2 pay periods excluding the lump sum. Multiply by 26 for weekly, 13 for fortnightly, 6.5 for 4-weekly or 6 for monthly pay. If identifying those periods depends on skipping unpaid, current or out-of-cycle periods, or if frequencies differ or fewer than 2 periods exist, obtain the applicable instruction first. Do not assume a skipped period, average or substitute annualisation. [IRD end-of-employment payments](https://www.ird.govt.nz/employing-staff/payday-filing/non-standard-filing-of-employment-information/lump-sum-payments/calculate-paye-for-a-lump-sum-payment-end-of-employment)

Use a single termination calculation for all lump sums paid together with the termination payment. Add any secondary low threshold, then the combined lump sum and apply the applicable tax rate. Preserve each component’s classification and refer unresolved levy allocations. The figures here apply only to 2026–27. [IRD combined-payment instructions](https://www.ird.govt.nz/employing-staff/payday-filing/non-standard-filing-of-employment-information/lump-sum-payments/calculate-paye-for-a-lump-sum-payment-end-of-employment)

### Student loans, regular bonuses and reporting

For M SL or ME SL, combine regular and extra gross pay including taxable allowances. Subtract the applicable threshold once and apply 12% to the positive balance or follow a valid special rate. If the threshold was already applied separately to regular wages, do not apply it again. Secondary SL has no ordinary threshold and the normal 12% applies to the whole lump sum. Refer incomplete gross totals, fractional amounts or certificate conflicts. [IRD lump-sum student loans](https://www.ird.govt.nz/employing-staff/payday-filing/non-standard-filing-of-employment-information/lump-sum-payments), [IR335 p 42](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

Add regular incentive or production bonuses for one period to normal wages. For the following multi-period calculations use IR335 and obtain a confirmed monthly PAYE calculation. Do not use the ordinary tables for these bonuses. Refer the deduction if those amounts cannot be confirmed. For a monthly bonus with several pay periods, total the payment month’s gross wages and compare monthly PAYE with and without the bonus. Add the difference to normal period PAYE. For a bonus covering several months, divide the bonus by the months covered. Compare monthly PAYE on the payment month’s gross wages plus that share against PAYE without it, then multiply the difference by the months covered. Add that result to normal period PAYE. IR335 p 48 step 4 reverses the subtraction. The worked example on p 49 takes the higher PAYE less the lower, consistent with the single-month method. Refer any contested amount and the multi-period loan calculation. [IR335 pp 48–49](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

Check KiwiSaver separately. IRD excludes redundancy, accommodation provided or an accommodation allowance, free or discounted employee scheme shares and certain publicly funded voluntary bonding payments. Confirm the specific scheme before excluding it. Tick the lowest-rate box where applicable. File separately within 2 working days of payment electronically or 10 working days on paper. Use the next regular schedule only electronically and before the relevant end date in the same period, month-end for monthly remitters or the 15th and month-end for twice-monthly remitters. [IRD lump sums and reporting](https://www.ird.govt.nz/employing-staff/payday-filing/non-standard-filing-of-employment-information/lump-sum-payments), [IRD lowest-rate box](https://www.ird.govt.nz/calculate-lump-sum-paye)


## Worked cases

The fictional inputs below are fixed. Only Cases 2 and 3 have PAYE amounts confirmed for the stated employment and pay period. Their calculation blocks compare results and do not establish a conversion or rounding method. The other 23 cases retain the original arithmetic at zero tolerance, including disputed steps. Never use a case labelled **Comparison only** as a payroll instruction.

**Comparison only (manual conversion). Do not use for payroll.** **Case 1: M monthly, annualise before dropping cents.** Confirmed ordinary M pay of $5,000.99 a month gives annual whole-dollar income $60,011. Annual tax is $10,223.80 and ACC is $1,050.1925. Weekly truncation gives $216.80, then monthly PAYE **$939.46**. Direct annual-to-monthly truncation would give $939.49 under a different assumption.

```oa-check
name: nz-2026-m-monthly-two-stage-truncation
tolerance: 0
inputs:
  period_pay: 5000.99
  pays: 12
steps:
  annual_income: floor(period_pay * pays)
  annual_tax: pct(annual_income, 30) - 7779.50
  annual_acc: pct(annual_income, 1.75)
  weekly_paye: floor((annual_tax + annual_acc) / 52 * 100) / 100
  period_paye: floor(weekly_paye * 52 / pays * 100) / 100
expected:
  annual_income: 60011
  annual_tax: 10223.80
  annual_acc: 1050.1925
  weekly_paye: 216.80
  period_paye: 939.46
```

**Case 2: M monthly with capped ACC.** Confirmed ordinary M pay of $15,000 a month annualises to $180,000. The annual ACC component is the stated **$2,741.22** maximum. PAYE including that component is **$4,334.89** a month. [IR341 p 178](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir341/ir341-apr-2026.pdf?modified=20260323203458)

```oa-check
name: nz-2026-m-monthly-capped-acc
tolerance: 0
inputs:
  period_pay: 15000
  pays: 12
  annual_acc_cap: 2741.22
steps:
  annual_income: floor(period_pay * pays)
  annual_tax: pct(annual_income, 33) - 10122.50
  weekly_paye: floor((annual_tax + annual_acc_cap) / 52 * 100) / 100
  period_paye: floor(weekly_paye * 52 / pays * 100) / 100
expected:
  annual_income: 180000
  annual_tax: 49277.50
  weekly_paye: 1000.36
  period_paye: 4334.89
```

**Case 3: ME weekly with IETC abatement.** An employee with a confirmed ME declaration and IETC eligibility earns $1,300 weekly. Annualised income is $67,600, so the payroll credit is **$312** after abatement. Weekly PAYE including ACC and that credit is **$257.14**. This example assumes eligibility; salary alone does not establish it. [IR340 p 38](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir340/ir340-apr-2026.pdf?modified=20260323203256)

```oa-check
name: nz-2026-me-weekly-ietc-abatement
tolerance: 0
inputs:
  period_pay: 1300
  pays: 52
steps:
  annual_income: floor(period_pay * pays)
  annual_tax: pct(annual_income, 30) - 7779.50
  annual_acc: pct(annual_income, 1.75)
  annual_credit: 520 - pct(annual_income - 66000, 13)
  period_paye: floor((annual_tax + annual_acc - annual_credit) / 52 * 100) / 100
expected:
  annual_income: 67600
  annual_tax: 12500.50
  annual_acc: 1183
  annual_credit: 312
  period_paye: 257.14
```

**Comparison only (pay precision). Do not use for payroll.** **Case 4: primary monthly SL near the threshold.** Ordinary M SL monthly gross pay of $2,011.99 becomes $2,011 for the loan calculation. Subtracting the **$2,010.66** threshold leaves $0.34; 12% truncated to cents is **$0.04**. There is no exemption or special-rate notice in this example.

```oa-check
name: nz-2026-primary-sl-monthly-threshold
tolerance: 0
inputs:
  period_pay: 2011.99
  threshold: 2010.66
steps:
  loan_pay: floor(period_pay)
  loan_deduction: floor(pct(max(loan_pay - threshold, 0), 12) * 100) / 100
expected:
  loan_pay: 2011
  loan_deduction: 0.04
```

**Comparison only (pay precision). Do not use for payroll.** **Case 5: primary weekly SL with no positive excess.** Ordinary M SL weekly pay of $464.99 becomes $464, matching the threshold, so the loan deduction is **$0.00**.

```oa-check
name: nz-2026-primary-sl-weekly-no-excess
tolerance: 0
inputs:
  period_pay: 464.99
  threshold: 464
steps:
  loan_pay: floor(period_pay)
  loan_deduction: floor(pct(max(loan_pay - threshold, 0), 12) * 100) / 100
expected:
  loan_pay: 464
  loan_deduction: 0
```

**Comparison only (pay precision). Do not use for payroll.** **Case 6: secondary SH SL has no ordinary loan threshold.** An employee's declared total annual income is $75,000 and the confirmed code for this second job is SH SL. Ordinary weekly pay of $300.99 becomes $300 for these calculations. PAYE including ACC is **$95.25** and the separate loan deduction is **$36.00**. Being below the main-job weekly threshold does not make this secondary loan deduction zero. No special rate or exemption applies here.

```oa-check
name: nz-2026-secondary-sh-sl-no-threshold
tolerance: 0
inputs:
  period_pay: 300.99
steps:
  whole_pay: floor(period_pay)
  period_paye: floor(pct(whole_pay, 31.75) * 100) / 100
  loan_deduction: floor(pct(whole_pay, 12) * 100) / 100
expected:
  whole_pay: 300
  period_paye: 95.25
  loan_deduction: 36
```

**Comparison only (pay precision). Do not use for payroll.** **Case 7: ordinary ND includes ACC.** Without a completed declaration or superseding Inland Revenue instruction, ordinary ND pay of $457.89 becomes $457. The combined 46.75% deduction truncates to **$213.64**; adding ACC again overstates the deduction.

```oa-check
name: nz-2026-nd-whole-dollar-pay
tolerance: 0
inputs:
  period_pay: 457.89
steps:
  whole_pay: floor(period_pay)
  period_paye: floor(pct(whole_pay, 46.75) * 100) / 100
expected:
  whole_pay: 457
  period_paye: 213.64
```

**Comparison only (pay precision). Do not use for payroll.** **Case 8: main-job tailored certificate.** Assume a valid weekly certificate requires 20% PAYE including ACC and 8% loan deductions above $464. On $1,000.99, use the $1,000 whole-dollar base: **$200.00 PAYE** and a separate **$42.88 loan deduction**.

```oa-check
name: nz-2026-stc-primary
tolerance: 0
inputs:
  pay: 1000.99
  paye_rate: 20
  sl_rate: 8
  threshold: 464
steps:
  base: floor(pay)
  paye: floor(pct(base, paye_rate) * 100) / 100
  loan: floor(pct(base - threshold, sl_rate) * 100) / 100
expected:
  paye: 200
  loan: 42.88
```

**Comparison only (pay precision). Do not use for payroll.** **Case 9: secondary certificate has no threshold.** Assume a valid secondary certificate requires 18% PAYE including ACC and 8% loan deductions on every dollar. Weekly pay of $300.99 gives **$54.00 PAYE** and **$24.00 loan deductions** on $300. Do not subtract the primary $464 threshold.

```oa-check
name: nz-2026-stc-secondary
tolerance: 0
inputs:
  pay: 300.99
  paye_rate: 18
  sl_rate: 8
steps:
  base: floor(pay)
  paye: floor(pct(base, paye_rate) * 100) / 100
  loan: floor(pct(base, sl_rate) * 100) / 100
expected:
  paye: 54
  loan: 24
```

**Comparison only (pay precision). Do not use for payroll.** **Case 10: one loan threshold for combined pay.** An M SL employee receives $400 regular weekly pay and $200.99 extra pay together. Combined pay truncates to $600; subtract $464 once. The total loan deduction for this pay is **$16.32**. No special certificate applies.

```oa-check
name: nz-2026-extra-pay-single-sl-threshold
tolerance: 0
inputs:
  wages: 400
  extra: 200.99
  threshold: 464
  sl_rate: 12
steps:
  base: floor(wages + extra)
  loan: floor(pct(base - threshold, sl_rate) * 100) / 100
expected:
  base: 600
  loan: 16.32
```

**Comparison only (primary cap crossing). Do not use for payroll.** **Case 11: bonus crosses the ACC cap.** An ordinary primary-code bonus of $30,000.56 follows $10,000 of regular payments in the relevant 4-week window. Annualised pay is $130,000; G is $160,000, selecting 33%. The comparison assumes only $26,641 attracts 1.75% ACC and retains $9,900.1848 tax and $466.2175 levy until the final cent truncation: **$10,366.40 PAYE**. The primary crossing and component precision remain unresolved.

```oa-check
name: nz-2026-bonus-crosses-acc-cap
tolerance: 0
inputs:
  prior_four_weeks: 10000
  extra: 30000.56
  cap: 156641
  tax_rate: 33
  levy_rate: 1.75
steps:
  annual: prior_four_weeks * 13
  grossed: floor(annual + extra)
  levy_base: cap - annual
  income_tax: pct(extra, tax_rate)
  levy: pct(levy_base, levy_rate)
  paye: floor((income_tax + levy) * 100) / 100
expected:
  annual: 130000
  grossed: 160000
  levy_base: 26641
  paye: 10366.4
```

**Comparison only (fractional cent). Do not use for payroll.** **Case 12: secondary threshold affects the cap.** An ST-code bonus of $40,000 follows $4,695 regular pay in the relevant 4 weeks. Annualised pay $61,035 plus the ST low threshold $78,101 gives B of $139,136 and G of $179,136. Tax is 33% of the bonus; ACC applies to only $17,505. Total PAYE is **$13,506.33**, leaving **$26,493.67** before other deductions.

```oa-check
name: nz-2026-secondary-bonus-cap
tolerance: 0
inputs:
  prior_four_weeks: 4695
  low_threshold: 78101
  extra: 40000
  cap: 156641
  tax_rate: 33
  levy_rate: 1.75
steps:
  annual: prior_four_weeks * 13
  base: annual + low_threshold
  grossed: floor(base + extra)
  levy_base: cap - base
  paye: floor((pct(extra, tax_rate) + pct(levy_base, levy_rate)) * 100) / 100
  net_before_other_deductions: extra - paye
expected:
  base: 139136
  grossed: 179136
  levy_base: 17505
  paye: 13506.33
  net_before_other_deductions: 26493.67
```

**Comparison only (missing history). Do not use for payroll.** **Case 13: signing bonus before any regular payment.** An M-code employee receives a $10,000 levy-liable signing bonus with no earlier regular pay in the window and no higher-rate election. Annualised pay is zero, so the 10.5% income-tax rate and 1.75% levy give **$1,225.00 PAYE**. A confirmed lowest-rate payment would require the indicator. A future contractual salary is not substituted for historical payments.

```oa-check
name: nz-2026-signing-bonus-low-rate
tolerance: 0
inputs:
  extra: 10000
  tax_rate: 10.5
  levy_rate: 1.75
steps:
  paye: floor((pct(extra, tax_rate) + pct(extra, levy_rate)) * 100) / 100
expected:
  paye: 1225
```

**Comparison only (fractional cent). Do not use for payroll.** **Case 14: first dollar of a new extra-pay band.** With $52,000 annualised regular pay, a $1,500 primary bonus gives G of $53,500 and **$288.75 PAYE** at 17.5% plus levy. A $1,501 bonus gives G of $53,501 and **$476.56 PAYE** at 30% plus levy. The higher rate applies to the whole bonus, not just its last dollar.

```oa-check
name: nz-2026-extra-pay-band-boundary
tolerance: 0
inputs:
  annual: 52000
  extra_lower: 1500
  extra_upper: 1501
  lower_rate: 17.5
  upper_rate: 30
  levy_rate: 1.75
steps:
  g_lower: floor(annual + extra_lower)
  g_upper: floor(annual + extra_upper)
  paye_lower: floor((pct(extra_lower, lower_rate) + pct(extra_lower, levy_rate)) * 100) / 100
  paye_upper: floor((pct(extra_upper, upper_rate) + pct(extra_upper, levy_rate)) * 100) / 100
expected:
  g_lower: 53500
  g_upper: 53501
  paye_lower: 288.75
  paye_upper: 476.56
```

**Comparison only (period selection or levy split). Do not use for payroll.** **Case 15: termination skips unpaid and current periods.** The last 2 paid weekly periods before the termination period contain $550 and $650, with an intervening unpaid week. The illustration skips that unpaid week and the current $500 wage. A confirmed $1,000 redundancy payment gives assumed annualised pay $31,200 and G $32,200: **$175.00 PAYE**, with no earners' levy on redundancy.

```oa-check
name: nz-2026-termination-paid-periods
tolerance: 0
inputs:
  paid_older: 550
  paid_recent: 650
  extra: 1000
  tax_rate: 17.5
steps:
  annual: (paid_older + paid_recent) * 26
  grossed: floor(annual + extra)
  paye: floor(pct(extra, tax_rate) * 100) / 100
expected:
  annual: 31200
  grossed: 32200
  paye: 175
```

**Comparison only (period selection or levy split). Do not use for payroll.** **Case 16: termination after a frequency change.** The last 2 paid periods before termination are $800 weekly and $1,720 fortnightly. Averaging their annualised values produces $43,160. A separate $1,000 levy-liable bonus paid because employment ends gives G of $44,160 and **$192.50 PAYE**. Assume no secondary code or higher-rate election.

```oa-check
name: nz-2026-termination-mixed-frequencies
tolerance: 0
inputs:
  weekly: 800
  fortnightly: 1720
  extra: 1000
  tax_rate: 17.5
  levy_rate: 1.75
steps:
  annual: (weekly * 52 + fortnightly * 26) / 2
  grossed: floor(annual + extra)
  paye: floor((pct(extra, tax_rate) + pct(extra, levy_rate)) * 100) / 100
expected:
  annual: 43160
  grossed: 44160
  paye: 192.5
```

**Comparison only (period selection or levy split). Do not use for payroll.** **Case 17: combined termination payments keep their levy character.** The last 2 paid monthly periods before termination are $5,500 and $7,600; ignore a later unpaid month and the current termination-period wage. A confirmed $15,000 redundancy payment and $500 ordinary bonus are paid together. Annualised pay is $78,600; G $94,100 selects 33% on all $15,500. Only the $500 bonus attracts ACC: total **$5,123.75 PAYE**, leaving **$10,376.25** before other deductions.

```oa-check
name: nz-2026-combined-termination-extra-pay
tolerance: 0
inputs:
  older_month: 7600
  recent_month: 5500
  redundancy: 15000
  bonus: 500
  tax_rate: 33
  levy_rate: 1.75
steps:
  annual: (older_month + recent_month) * 6
  extra: redundancy + bonus
  grossed: floor(annual + extra)
  paye: floor((pct(extra, tax_rate) + pct(bonus, levy_rate)) * 100) / 100
  net_before_other_deductions: extra - paye
expected:
  annual: 78600
  grossed: 94100
  paye: 5123.75
  net_before_other_deductions: 10376.25
```

**Comparison only (certificate adjustment). Do not use for payroll.** **Case 18: remove the levy from a tailored redundancy rate.** Assume a valid 24% salary/wage certificate rate includes 1.75% ACC and the $1,000 payment is confirmed redundancy. The assumed rate excluding levy is **22.25%**, giving **$222.50**. Confirm the non-liable reporting treatment separately. This is conditional arithmetic, not a determination that any actual payment qualifies.

```oa-check
name: nz-2026-tailored-redundancy-levy-exclusion
tolerance: 0
inputs:
  extra: 1000
  certificate_rate: 24
  levy_rate: 1.75
steps:
  rate_excluding_levy: certificate_rate - levy_rate
  paye: floor(pct(extra, rate_excluding_levy) * 100) / 100
expected:
  rate_excluding_levy: 22.25
  paye: 222.5
```

**Comparison only (multi-month bonus). Do not use for payroll.** **Case 19: regular bonus covering 3 months.** An ordinary M-code employee earns $5,000 monthly and receives a $1,200 regular bonus covering 3 months. The monthly share is $400. Ordinary monthly PAYE of $1,066.17 on $5,400 versus $939.20 on $5,000 would give **$380.91** for the bonus, or 3 times the $126.97 difference. IR341 p 4 excludes this bonus from the tables. Obtain the applicable monthly calculations under IR335 before making a deduction. Assume the same facts for the covered months and no SL code, tailored certificate or other adjustment. [IR341 pp 4, 128, 130](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir341/ir341-apr-2026.pdf?modified=20260323203458) and [IR335 pp 48–49](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

```oa-check
name: nz-2026-regular-bonus-multiple-months
tolerance: 0
inputs:
  monthly_wages: 5000
  bonus: 1200
  months: 3
steps:
  share: bonus / months
  annual_base: floor(monthly_wages * 12)
  annual_with: floor((monthly_wages + share) * 12)
  tax_base: pct(annual_base, 30) - 7779.50
  tax_with: pct(annual_with, 30) - 7779.50
  weekly_base: floor(((tax_base + pct(annual_base, 1.75)) / 52) * 100) / 100
  weekly_with: floor(((tax_with + pct(annual_with, 1.75)) / 52) * 100) / 100
  paye_base: floor((weekly_base * 52 / 12) * 100) / 100
  paye_with: floor((weekly_with * 52 / 12) * 100) / 100
  bonus_paye: (paye_with - paye_base) * months
expected:
  paye_base: 939.2
  paye_with: 1066.17
  bonus_paye: 380.91
```

**Comparison only (ordinary pay precision). Do not use for payroll.** **Case 20: NSW ordinary pay with cents.** Assume a valid NSW code, $457.89 weekly ordinary taxable pay, no exceptional levy adjustment and no other deduction. Whole-dollar pay is $457; $55.9825 truncates to $55.98 PAYE, leaving $401.91 of actual pay.

```oa-check
name: nz-2026-nsw-ordinary-fractional
tolerance: 0
inputs:
  gross_pay: 457.89
steps:
  whole_dollar_pay: floor(gross_pay)
  untruncated_paye: whole_dollar_pay * 0.1225
  paye: floor(untruncated_paye * 100) / 100
  net_pay: gross_pay - paye
expected:
  whole_dollar_pay: 457
  untruncated_paye: 55.9825
  paye: 55.98
  net_pay: 401.91
```

**Comparison only (ordinary pay precision). Do not use for payroll.** **Case 21: NSW fortnightly flat calculation.** Assume a valid NSW code and $2,000.99 fortnightly ordinary taxable pay with no other deduction or exceptional adjustment. This comparison assumes a flat calculation on $2,000. PAYE is $245 and ordinary net pay is $1,755.99.

```oa-check
name: nz-2026-nsw-fortnightly-flat
tolerance: 0
inputs:
  gross_pay: 2000.99
steps:
  whole_dollar_pay: floor(gross_pay)
  untruncated_paye: whole_dollar_pay * 0.1225
  paye: floor(untruncated_paye * 100) / 100
  net_pay: gross_pay - paye
expected:
  whole_dollar_pay: 2000
  untruncated_paye: 245
  paye: 245
  net_pay: 1755.99
```

**Comparison only (RSE notification and precision). Do not use for payroll.** **Case 22: RSE first-month NSW exception.** Assume the worker is within the statutory first month of an established RSE period of employment, has not yet supplied IR330 and is entitled to the clause 3 NSW exception. On $1,000.99 ordinary weekly pay, PAYE is $122.50 and net pay before any other deduction is $878.49. The arithmetic assumes the exception; it does not establish its start or end date.

```oa-check
name: nz-2026-rse-first-month-nsw
tolerance: 0
inputs:
  gross_pay: 1000.99
steps:
  whole_dollar_pay: floor(gross_pay)
  untruncated_paye: whole_dollar_pay * 0.1225
  paye: floor(untruncated_paye * 100) / 100
  net_pay: gross_pay - paye
expected:
  whole_dollar_pay: 1000
  untruncated_paye: 122.5
  paye: 122.5
  net_pay: 878.49
```

**Comparison only (RSE notification and precision). Do not use for payroll.** **Case 23: ND after the RSE exception ends.** Assume that first-month exception has ended, the ordinary section 24E non-notified conditions are established, no applicable Commissioner code exists and the worker still has not supplied the required notification. On $1,000.99 ordinary weekly pay, the ND method gives $467.50 PAYE and $533.49 before other deductions. A properly notified continuing NSW worker would not use this case.

```oa-check
name: nz-2026-rse-post-exception-nd
tolerance: 0
inputs:
  gross_pay: 1000.99
steps:
  whole_dollar_pay: floor(gross_pay)
  untruncated_paye: whole_dollar_pay * 0.4675
  paye: floor(untruncated_paye * 100) / 100
  net_pay: gross_pay - paye
expected:
  whole_dollar_pay: 1000
  untruncated_paye: 467.5
  paye: 467.5
  net_pay: 533.49
```

**Comparison only (ordinary pay precision). Do not use for payroll.** **Case 24: CAE ordinary allowances and separate extra pay.** Assume valid CAE employment, $400.37 ordinary wages, $57.52 taxable allowances, $20 non-taxable allowances and a separately classified $100 extra payment. Ordinary taxable pay is $457.89, truncated to $457; ordinary PAYE is $87.97. The ordinary cash component is $477.89, leaving $389.92 before any other deduction. The $100 extra pay and its deductions must be calculated separately and are excluded from this result; assume no KiwiSaver contribution is due on these established facts.

```oa-check
name: nz-2026-cae-ordinary-allowance-base
tolerance: 0
inputs:
  wages: 400.37
  taxable_allowance: 57.52
  non_taxable_allowance: 20
  separate_extra_pay: 100
steps:
  ordinary_taxable_pay: wages + taxable_allowance
  whole_dollar_pay: floor(ordinary_taxable_pay)
  untruncated_paye: whole_dollar_pay * 0.1925
  paye: floor(untruncated_paye * 100) / 100
  ordinary_cash: ordinary_taxable_pay + non_taxable_allowance
  ordinary_net: ordinary_cash - paye
expected:
  ordinary_taxable_pay: 457.89
  whole_dollar_pay: 457
  untruncated_paye: 87.9725
  paye: 87.97
  ordinary_cash: 477.89
  ordinary_net: 389.92
```

**Comparison only (ordinary pay precision). Do not use for payroll.** **Case 25: EDW ordinary pay.** Assume qualifying election work within the permitted period, a valid EDW code, $1,000.99 ordinary weekly pay, no KiwiSaver contribution due on the established facts and no other deduction or exceptional adjustment. Whole-dollar pay is $1,000, PAYE is $192.50 and net pay is $808.49. Work outside the qualifying election period needs the appropriate ordinary declaration.

```oa-check
name: nz-2026-edw-ordinary-flat
tolerance: 0
inputs:
  gross_pay: 1000.99
steps:
  whole_dollar_pay: floor(gross_pay)
  untruncated_paye: whole_dollar_pay * 0.1925
  paye: floor(untruncated_paye * 100) / 100
  net_pay: gross_pay - paye
expected:
  whole_dollar_pay: 1000
  untruncated_paye: 192.5
  paye: 192.5
  net_pay: 808.49
```

## When to refuse or refer

An unknown classification, contribution base or notice is an input gap. Do not invent a resident tax code, a pension exemption or a flat PAYE percentage. Ordinary salary rules do not establish the treatment of contractors, non-residents, offshore employers, IR56 workers, benefits or paid parental leave. The selected extra-pay methods above require an established payment classification; they do not determine employment-law entitlements.


Still requiring separate actual-case checks: special PAYE codes beyond the selected ordinary NSW/CAE/EDW, certificate and extra-pay methods; exemption eligibility, recovery notices beyond the selected methods, other irregular pays and unresolved competing-notice/attachment cases; actual ESS scheme eligibility and receipt failures, legacy approvals and historic transitions, difficult valuations, replacement schemes and classification beyond the selected employee methods; schedular payments and payment classification; enrolment exceptions and mixed/late refund cases beyond the selected administration; historical-rate evidence, contribution classifications and legacy scheme offsets; cross-border employment and treaty/social-security questions; FBT; leave, holiday pay, minimum wage and termination entitlements; employer ACC invoices; employment-record requirements beyond selected tax retention; older/exceptional corrections, mixed EMP debt, current interest, other shortfall/criminal penalties and full remission/collection rules. No whole payroll, social-contribution or compliance topic is certified complete by this guide. It remains tier 2 and pending qualified review.

## Sources

| Source | URL | Read on | What was read |
| --- | --- | --- | --- |
| Pay date and IR330 | https://www.ird.govt.nz/employing-staff/deductions-from-income/deductions-from-salary-and-wages | 2026-12-19 | Read for PAYE and the employee ACC levy, spanning rate changes. |
| ACC earners’ levy rates | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/acc-clients-and-carers/acc-earners-levy-rates | 2026-12-19 | Read for Rates, bands and thresholds, both dated annual limits. |
| IR335, June 2026 in the cached copy and September 2026 in the direct copy | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 | 2026-12-19 | Read for PAYE and the employee ACC levy, notices, student loans, codes, bonuses and extra pay. |
| IR340 April 2026 | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir340/ir340-apr-2026.pdf?modified=20260323203256 | 2026-12-19 | Read for Ordinary M and ME calculations, exclusions and Case 3. |
| IR341 April 2026 | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir341/ir341-apr-2026.pdf?modified=20260323203458 | 2026-12-19 | Read for ordinary M and ME calculations, Case 2 and the exclusion affecting Case 19. |
| ACC levy responsibilities | https://www.acc.co.nz/assets/business/experience-rating-for-business-groups.pdf | 2026-12-19 | Employer invoice, Work Account levy and Working Safer levy, pages 2–4. |
| IRD main and secondary rates | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/about-tax-codes | 2026-12-19 | Read for Rates, bands and thresholds, annual cross-check. |
| IETC conditions | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/individual-tax-credits/independent-earner-tax-credit-ietc | 2026-12-19 | Read for Ordinary M and ME calculations, eligibility and taper. |
| IETC salary | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/individual-tax-credits/independent-earner-tax-credit-ietc/getting-the-independent-earner-tax-credit-if-you-earn-salary-or-wages | 2026-12-19 | Read for Ordinary M and ME calculations, main job and multiple jobs. |
| IRD special codes | https://www.ird.govt.nz/income-tax/income-tax-for-individuals/tax-codes-and-tax-rates-for-individuals/what-tax-code-should-i-use | 2026-12-19 | Read for Ordinary NSW, CAE and EDW calculations, employment limits. |
| Student loan salary | https://www.ird.govt.nz/repaying-my-student-loan-when-i-earn-salary-or-wages | 2026-12-19 | Read for Ordinary student-loan deductions, unused threshold only. |
| Lump-sum PAYE | https://www.ird.govt.nz/calculate-lump-sum-paye | 2026-12-19 | Read for Extra pay, codes, bands and levy. |
| Lump-sum payments | https://www.ird.govt.nz/employing-staff/payday-filing/non-standard-filing-of-employment-information/lump-sum-payments | 2026-12-19 | Read for Student loans, regular bonuses and reporting. |
| Termination PAYE | https://www.ird.govt.nz/employing-staff/payday-filing/non-standard-filing-of-employment-information/lump-sum-payments/calculate-paye-for-a-lump-sum-payment-end-of-employment | 2026-12-19 | Read for Extra pay when employment ends, history and combined sums. |

Not yet confirmed: the older payroll specification link now points to a different edition. Do not use it to reconstruct a 2026–27 algorithm. Refer the manual precision, levy, code, certificate and irregular-pay cases identified above. The original November statutory references remain unconfirmed for this review. A comparison is not authority for a deduction.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-19. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `nz-employer-payroll` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/nz-employer-payroll. If neither is available, confirm every figure against the official source pages cited above before relying on it.
