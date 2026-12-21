---
name: ug-payroll-social
description: >
  Uganda payroll and social contributions for 2026–27. Covers resident and non-resident PAYE bands from 1 July 2026, corrections to July and August returns through the URA portal, the 15th-day remittance deadlines and Local Service Tax. Explains the 5% employee and 10% employer NSSF shares, when to confirm the contribution base, and how to reconcile payroll. Includes rates, thresholds, filing dates and worked examples for Uganda taxpayers, employers, advisers and foreign investors.
version: 0.3
jurisdiction: UG
category: payroll
tax_year: 2026
tax_year_notes: "2026-27 (1 July 2026 to 30 June 2027)"
last_updated: 2026-12-21
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: payroll
type: computation
---

# Uganda Payroll and Social Contributions v0.3

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

## Who this applies to

Use this Guide for Uganda’s normal year of income from 1 July 2026 to 30 June 2027. The [Uganda Revenue Authority (URA) commencement notice](https://ura.go.ug/en/effective-date-of-the-income-tax-amendment-act-2026-and-the-excise-duty-amendment-act-2026/) confirms that the Income Tax (Amendment) Act, 2026 took effect on 1 July 2026. Apply the new resident bands to July onward, including January to June 2027. Use the earlier rules for periods before July. Check the next year separately. [Income Tax Act, section 39(9) in the 2021 compendium](https://ura.go.ug/wp-content/uploads/2023/08/10580_DT_LAWS_JULY_2021.pdf#page=51).

For PAYE, establish the employment, residence, declarations and payment period first. The monthly tables below cover ordinary monthly pay from one employer with a valid declaration. They assume stable taxable pay from the start of the year, correct prior withholding and no special direction. For changing pay, see The base.

For the National Social Security Fund (NSSF), **every employer must register**, regardless of headcount. Eligible employees must register too. The amendment was published on 7 January 2022 and the registration provision commenced on publication. [NSSF Amendment Act 1 of 2022, sections 1 and 4](https://www.nssfug.org/site/assets/files/1508/thenssfamendmentact2021.pdf#page=7).

- [NSSF membership](https://www.nssfug.org/about-us/membership/) describes the age range as 16 to 55 and excepts Government Pensions scheme members. Check [other exemptions](https://doingbusiness.finance.go.ug/licensing/nssf-employer-registration) and confirm the exact start or cessation date at an age boundary before changing deductions.
- For a non-resident or someone over 55, verify eligibility and any ministerial requirement for a special employer contribution. Do not infer the result from PAYE status. [NSSF financial statements, special contributions, PDF p.30](https://nssfug.org/site/assets/files/191597/nssf_2026_afs_fy2025-26.pdf#page=30).
- Self-employed people can apply voluntarily. A member can make extra contributions and can authorise an agreed payroll deduction in writing. Keep it separate from compulsory contributions. [NSSF amendment, section 7 inserting section 13A](https://www.nssfug.org/site/assets/files/1508/thenssfamendmentact2021.pdf#page=8).

## Rates, bands and thresholds

**Monthly PAYE in UGX.** Use chargeable employment income. Each lower boundary stated as “over” is exclusive. The upper boundary is inclusive. [URA’s September payroll notice](https://ura.go.ug/en/changes-to-paye-return-form-following-the-income-tax-amendment-act-2026/) and [employment income tables](https://ura.go.ug/en/employment-income/) distinguish the resident update from the unchanged non-resident rates.

| Employee and monthly amount | Deduct | Official source |
|---|---|---|
| Resident, up to 335,000 | Nil | [URA](https://ura.go.ug/en/changes-to-paye-return-form-following-the-income-tax-amendment-act-2026/) |
| Resident, over 335,000 to 410,000 | 20% of the excess over 335,000 | [URA](https://ura.go.ug/en/changes-to-paye-return-form-following-the-income-tax-amendment-act-2026/) |
| Resident, over 410,000 to 485,000 | 15,000 plus 25% of the excess over 410,000 | [URA](https://ura.go.ug/en/changes-to-paye-return-form-following-the-income-tax-amendment-act-2026/) |
| Resident, over 485,000 to 10,000,000 | 33,750 plus 30% of the excess over 485,000 | [URA](https://ura.go.ug/en/changes-to-paye-return-form-following-the-income-tax-amendment-act-2026/) |
| Resident, over 10,000,000 | 33,750 plus 30% of the excess over 485,000 and a further 10% of the excess over 10,000,000 | [URA](https://ura.go.ug/en/changes-to-paye-return-form-following-the-income-tax-amendment-act-2026/) |
| Non-resident, up to 335,000 | 10% of the full amount | [URA](https://ura.go.ug/en/domestic-taxes/paye-rates/) |
| Non-resident, over 335,000 to 410,000 | 33,500 plus 20% of the excess over 335,000 | [URA](https://ura.go.ug/en/domestic-taxes/paye-rates/) |
| Non-resident, over 410,000 to 10,000,000 | 48,500 plus 30% of the excess over 410,000 | [URA](https://ura.go.ug/en/domestic-taxes/paye-rates/) |
| Non-resident, over 10,000,000 | 48,500 plus 30% of the excess over 410,000 and a further 10% of the excess over 10,000,000 | [URA](https://ura.go.ug/en/domestic-taxes/paye-rates/) |

**Mandatory NSSF contributions.** NSSF describes the base as the covered employee’s total gross monthly wage. Whether a statutory wage ceiling applies remains unconfirmed. Verify the assessable amount with the Fund before calculating either share. The employer remits both shares. [NSSF membership](https://www.nssfug.org/about-us/membership/) and [Ministry of Finance registration guidance](https://doingbusiness.finance.go.ug/licensing/nssf-employer-registration).

| Item | Rate | Official source |
|---|---|---|
| Employee deduction | 5% | [NSSF](https://www.nssfug.org/about-us/membership/) |
| Employer cost | 10% | [NSSF](https://www.nssfug.org/about-us/membership/) |
| Combined contribution | 15% | [NSSF](https://www.nssfug.org/about-us/membership/) |

## The base

1. Reconcile wages, overtime, bonuses, allowances and taxable benefits, then check exclusions and valuation. Keep gross NSSF wages separate from chargeable employment income. A qualifying employer retirement-fund contribution is excluded from employment income. [The employee’s own contribution remains taxable](https://ura.go.ug/en/general-faqs/). [URA employment income and relief](https://ura.go.ug/en/employment-income/) and [Income Tax Act, section 22(2)(i), earlier numbering](https://ura.go.ug/wp-content/uploads/2023/08/10580_DT_LAWS_JULY_2021.pdf#page=39).
2. Deduct qualifying Local Service Tax (LST) paid by the individual before computing income tax. Use the actual amount deductible for the period. Do not deduct an estimated annual bill each month. [URA, Employee’s Relief](https://ura.go.ug/en/employment-income/) and [section 22(1)(d)](https://ura.go.ug/wp-content/uploads/2023/08/10580_DT_LAWS_JULY_2021.pdf#page=38).
3. Reconcile deductions to prior payroll. Under the [Income Tax (Withholding Tax) Regulations, regulation 3(2)–(3)](https://ura.go.ug/wp-content/uploads/2023/08/10580_DT_LAWS_JULY_2021.pdf#page=129), annualise this employer’s employment income to date by multiplying by twelve and dividing by completed months of the year of income including this one. Calculate annual tax at the applicable residence rates, subtract earlier months’ tax withheld and divide by months left in that year including this one. Use the period’s rates and check for a Commissioner’s direction. With variable pay, a new employer or corrected prior months, verify the year-to-date computation before relying on a single monthly band.
4. For multiple jobs, check the declaration with one employer and the secondary forms for the others. For missing declarations, special directions, changed pay intervals or secondary earnings, verify the applicable withholding method before processing. [Regulations 3–6](https://ura.go.ug/wp-content/uploads/2023/08/10580_DT_LAWS_JULY_2021.pdf#page=132). The [general PAYE page](https://ura.go.ug/en/domestic-taxes/paye-rates/) describes a flat rate for multiple jobs, while [URA’s secondary-employment guidance](https://ura.go.ug/en/employment-income/) distinguishes high earnings with the primary employer. Do not apply a blanket rate or a second nil band.

### Local Service Tax

Check the employee’s home council, exemption status, annual assessment and deductions to date. [URA](https://ura.go.ug/en/employment-income/) describes an annual local tax for employees above UGX 100,000 per month. [Kampala’s employee schedule, pp.1–2](https://kcca.go.ug/uploads/Local_Service_Tax_FAQs.pdf) uses monthly take-home salary after PAYE to select the annual band. Its first band, over UGX 100,000 through UGX 200,000, carries UGX 5,000 a year. Above UGX 1,000,000 it lists UGX 100,000 a year. Confirm the current council schedule and exemptions before withholding. Do not infer the local band from net cash after NSSF or use Kampala’s figures for another council without confirmation.

Kampala asks employers to submit salary schedules for assessment and lists the first four months of the financial year for wage earners. [Nansana’s instructions](https://nansanamc.go.ug/localServiceTax.html) allow four equal instalments and identify exemptions including designated uniformed services and members of accredited diplomatic missions.

For public employees, the [Local Government Finance Commission’s September 2021 guidance, PDF pp. 11–12](https://nansanamc.go.ug/image/gallery/Practical%20Aspects%20For%20The%20Implementation%20Of%20LST%20And%20LHT%202021.pdf) identifies the local government where the employee resides as the recipient. Record the employee, deduction and receiving council. For multiple homes, the Commission asks where the employee lives on working days. Check for at least six months of continuous residence. An absence of less than five working weeks does not break continuity under this guidance. Have the employee notify the employer of one residence and resolve competing council claims before remitting. For private employment, confirm the deduction and transfer arrangements with the local government concerned. Verify the receiving council and retain its computation, especially where a PAYE correction could change an LST band.

## Deadlines and filing

For ordinary employment, deduct PAYE at payment. File the monthly employee return and remit the tax to URA by the 15th of the following month. Keep employee payment and withholding records available for inspection for at least five years after the end of the relevant year of income. [Income Tax Act, section 126](https://ura.go.ug/wp-content/uploads/2023/08/10580_DT_LAWS_JULY_2021.pdf#page=105). A filing extension does not move the tax payment date. [Employer obligations](https://ura.go.ug/en/employment-income/) and [URA filing calendar](https://ura.go.ug/en/domestic-taxes/returns/). Separately pay [NSSF](https://www.nssfug.org/about-us/membership/) by the 15th of the following month. For June 2027 both ordinary deadlines therefore fall on 15 July 2027, subject to any applicable adjustment.

**July and August 2026 corrections.** If the employer filed either month before the update, compare each affected employee’s deduction with the correct resident tax. [URA’s instructions](https://ura.go.ug/en/changes-to-paye-return-form-following-the-income-tax-amendment-act-2026/) distinguish the employer’s credit from the employee’s refund.

1. Get the new PAYE template from the URA portal. Amend each affected return and reconcile the corrected liability.
2. Use any resulting employer credit in the subsequent PAYE return. Record the amount actually used.
3. Refund overpaid tax to the affected employees. The next payroll can carry that adjustment. Keep the amended return and evidence of the refund. Check later months for continued use of obsolete rates.

## Penalties and interest

For tax withheld or required to be withheld but unpaid by the due date, [URA’s income tax default table](https://thetaxman.ura.go.ug/?p=1708) gives 2% per month on the unpaid amount from the due date until payment. Under [sections 124 and 136 of the 2021 compendium](https://ura.go.ug/wp-content/uploads/2023/08/10580_DT_LAWS_JULY_2021.pdf#page=107) the interest is simple, the withholding agent bears it and the excess over principal plus penal tax is waived. Check any assessment, remission and current statutory limits before quoting a settlement. An employer who fails to deduct required PAYE is personally liable for the missed tax, applicable penalties and interest. The employer can recover only the missed tax from the employee. [URA employer default guidance](https://ura.go.ug/en/employment-income/).

[URA’s relief guidance](https://ura.go.ug/en/ask-ura-commissioner-general-38/) identifies interest and penalties outstanding at 30 June 2025 where the principal is paid by 30 June 2027. Verify the qualifying balance and treatment of the account before recognising relief. This provision does not excuse a new payroll default.

[Late NSSF contributions can attract compounding penalties](https://doingbusiness.finance.go.ug/licensing/nssf-employer-registration). Obtain the Fund’s arrears assessment before quantifying them. Do not apply the PAYE interest rate to NSSF.

## Cross-border points

A non-resident has no nil band. [URA’s non-resident table](https://ura.go.ug/en/employment-income/) confirms the 2026 amendment left that schedule unchanged. See also the [income tax Guide](ug-income-tax.md).

Check the permanent home, dates of presence and any Ugandan government posting abroad. The [URA PAYE overview](https://ura.go.ug/en/domestic-taxes/paye-rates/) simplifies the day tests. Under [Income Tax Act section 9 in the compendium](https://ura.go.ug/wp-content/uploads/2023/08/10580_DT_LAWS_JULY_2021.pdf#page=27) the alternatives include a permanent home in Uganda, at least 183 days in any twelve-month period beginning or ending in the year, presence in the year and both preceding years averaging more than 122 days per year, or a Government of Uganda employee or official posted abroad. Check first and last presence dates where residence changes between years. Refer split years, disputed status, source and treaty relief before applying a table.

## Two worked examples that recompute

### Monthly gross pay of UGX 2,000,000

A resident employee has one employer and the same chargeable pay each month. Assume NSSF coverage and a confirmed assessable wage of the full UGX 2,000,000 for this employee. The gross wage is also the PAYE base. There is no LST adjustment or other deduction this month. [Resident PAYE](https://ura.go.ug/en/changes-to-paye-return-form-following-the-income-tax-amendment-act-2026/) is UGX 33,750 plus 30% of UGX 1,515,000, giving UGX 488,250. [NSSF](https://www.nssfug.org/about-us/membership/) is UGX 100,000 from the employee and UGX 200,000 from the employer. Employee net pay is UGX 1,411,750.

```oa-check
name: Gross 2,000,000
inputs:
  gross: 2000000
steps:
  - paye: 33750 + (gross - 485000) * 0.30
  - employee: gross * 0.05
  - employer: gross * 0.10
  - net: gross - paye - employee
expected:
  paye: 488250.00
  employee: 100000.00
  employer: 200000.00
  net: 1411750.00
```

### July 2026 overpayment

In [URA’s example](https://ura.go.ug/en/changes-to-paye-return-form-following-the-income-tax-amendment-act-2026/) the resident employee’s July salary of UGX 500,000 is the chargeable amount. The old calculation gave UGX 52,000. The correct July tax is UGX 38,250. Amend the affected return and refund UGX 13,750. This compares PAYE only.

```oa-check
name: July overpayment
inputs:
  salary: 500000
steps:
  - old: 25000 + (salary - 410000) * 0.30
  - new: 33750 + (salary - 485000) * 0.30
  - over: old - new
expected:
  old: 52000.00
  new: 38250.00
  over: 13750.00
```

## Ask the client first

- Where did the employee live and work, and what supports the residence decision?
- What are the employee’s age, Government Pensions cover, NSSF registration and any exemption or special contribution notice?
- Which employer holds the declaration? What gross pay, benefits, prior deductions, LST assessment and payments appear in the records?
- Were the July or August 2026 returns filed before the update? Which corrections, credits and refunds have already been recorded?

## Sources

| Source and scope | Official URL | Read on |
|---|---|---|
| URA residence guidance, read for monthly PAYE tables and multiple jobs | https://ura.go.ug/en/domestic-taxes/paye-rates/ | 2026-12-21 |
| URA 7 September 2026 notice, read for amendment steps and July example | https://ura.go.ug/en/changes-to-paye-return-form-following-the-income-tax-amendment-act-2026/ | 2026-12-21 |
| URA 23 September 2026 notice, read for assent and commencement | https://ura.go.ug/en/effective-date-of-the-income-tax-amendment-act-2026-and-the-excise-duty-amendment-act-2026/ | 2026-12-21 |
| URA employment income, read for rates, retirement contributions, LST and employer duties | https://ura.go.ug/en/employment-income/ | 2026-12-21 |
| URA general FAQ, read for employee contributions and Local Service Tax | https://ura.go.ug/en/general-faqs/ | 2026-12-21 |
| URA filing guide, read for monthly return dates and extensions. Its older annual threshold does not set monthly PAYE | https://ura.go.ug/en/domestic-taxes/returns/ | 2026-12-21 |
| URA July 2021 compendium, earlier numbering, Income Tax Act sections 9, 19, 22, 39, 123, 124, 126 and 136 and withholding regulations 3–6 | https://ura.go.ug/wp-content/uploads/2023/08/10580_DT_LAWS_JULY_2021.pdf | 2026-12-21 |
| NSSF membership, read for coverage, contributions and due date | https://www.nssfug.org/about-us/membership/ | 2026-12-21 |
| NSSF Amendment Act 1 of 2022, sections 1, 4 and 7 | https://www.nssfug.org/site/assets/files/1508/thenssfamendmentact2021.pdf | 2026-12-21 |
| Ministry of Finance, read for NSSF registration, exceptions and arrears | https://doingbusiness.finance.go.ug/licensing/nssf-employer-registration | 2026-12-21 |
| NSSF financial statements to 30 June 2026, PDF pp.5 and 30, ordinary and special contributions | https://nssfug.org/site/assets/files/191597/nssf_2026_afs_fy2025-26.pdf | 2026-12-21 |
| Kampala Capital City Authority, June 2014 LST employee schedule and assessment | https://kcca.go.ug/uploads/Local_Service_Tax_FAQs.pdf | 2026-12-21 |
| Nansana Municipal Council LST assessment, read for instalments and exemptions | https://nansanamc.go.ug/localServiceTax.html | 2026-12-21 |
| Local Government Finance Commission, September 2021, PDF pp. 11–12, public and private payments and multiple homes | https://nansanamc.go.ug/image/gallery/Practical%20Aspects%20For%20The%20Implementation%20Of%20LST%20And%20LHT%202021.pdf | 2026-12-21 |
| URA Taxpayer Registration Starter Pack, read for income tax default table | https://thetaxman.ura.go.ug/?p=1708 | 2026-12-21 |
| URA Commissioner General 38, read for interest and penalty waiver dates | https://ura.go.ug/en/ask-ura-commissioner-general-38/ | 2026-12-21 |

Not yet confirmed for calculation are any statutory NSSF ceiling or its absence, exact age-boundary cases, special contribution rates and NSSF arrears amounts. Confirm current local assessments and exemptions, secondary employment, contested residence and any disputed arrears with a qualified Uganda adviser. The Fund’s current materials identify Cap. 230 and the 2022 amendment. Older section references here follow the dated URA compendium.
