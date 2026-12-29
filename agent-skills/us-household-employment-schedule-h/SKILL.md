---
name: us-household-employment-schedule-h
description: "Work out a US household employer's 2026 federal employment taxes for a nanny, housekeeper, caregiver or other household employee, the USD 3,000 cash wage threshold for social security and Medicare, the USD 1,000 calendar quarter test for FUTA, the family-member exceptions, Schedule H (Form 1040), the EIN, and the Form W-2 and W-3 due 1 February 2027. Includes a separate 2027 payroll update from IRS Pub. 926. Trigger on \"nanny tax\", \"household employee\", \"Schedule H\", \"pay my housekeeper\", \"caregiver taxes\", \"babysitter W-2\". Federal only."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-household-employment-schedule-h"
  jurisdiction: "US"
  tax_year: "2026"
  last_updated: "2026-12-24"
---

# US household employment taxes and Schedule H, tax year 2026

> **Source-cited draft.** Built from IRS Pub. 926 (2026), Household Employer's Tax Guide, Schedule H (Form 1040) and its 2026 instructions, IRS Pub. 926 (2027) and IRS Pub. 15 (2026), read between 2026-11-13 and 2026-12-24. No accountant has reviewed it. All outputs must be reviewed by a qualified tax professional before filing.

## Scope and who this is for

In scope: an individual who pays someone to do household work in or around their home in 2026 (a nanny, babysitter, housekeeper, cleaner, cook, driver, caretaker, health aide, private nurse, gardener) and needs to know whether they owe social security, Medicare and federal unemployment (FUTA) tax, how to report it on Schedule H with their Form 1040, and what Forms W-2 to give.

Out of scope, and where it goes:

| Topic | Skill |
| --- | --- |
| Whether the worker is an employee at all (an agency, a self-employed cleaner with many clients) | `us-worker-classification-w2-vs-1099` |
| Business employees and Forms 941 and 940 | `us-form-941-940-payroll` |
| State unemployment, state withholding and workers' compensation | `us-state-payroll-matrix` and the state's payroll skill |
| The child and dependent care credit on wages paid to the nanny | `us-dependent-care-credit-2441` |
| Paying the tax during the year through estimated tax | `us-quarterly-estimated-tax` |

## Ask the client first

1. **Who is the worker and who controls the work?** Does the client decide what is done and how? Did an agency hire, pay and control the worker? (If the agency controls the work, the worker is not the client's employee.) Is childcare given in the worker's own home? Does a government program or its agent already pay the employment taxes?
2. **Relationship:** is the worker the client's spouse, child under 21, parent, or under 18 at any time in 2026 (and is household work their principal occupation)?
3. **Cash wages paid in 2026**, by calendar quarter, and in 2025 by quarter (for the FUTA test). Include cash, checks and transfers; the value of meals, lodging and other noncash items is not cash wages. If the client provides lodging, ask whether living there is a condition of the job.
4. **Did the client withhold** the employee's 7.65% share, or agree to withhold federal income tax at the worker's request (Form W-4)?
5. **State unemployment contributions:** has the client registered and paid the state fund, and on time (by 15 April 2027)? Which state?
6. **EIN:** does the client already have an employer identification number? Does the client own a business with its own payroll?
7. **Worker's details:** legal name and social security number as on the card (Form W-2 needs them), and the Form I-9 kept on file.

## The method, step by step

### Rates, bands and thresholds

| Item | Amount, 2026 | Source |
| --- | --- | --- |
| Cash wages to one household employee that trigger social security and Medicare | USD 3,000 | [IRS Pub. 926 (2026), Table 1](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| Social security tax rate, employee and employer each | 6.2% | [IRS Pub. 926 (2026), What’s New](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| Medicare tax rate, employee and employer each | 1.45% | [IRS Pub. 926 (2026), What’s New](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| Combined social security and Medicare on covered wages through the social security cap | 15.3% | [IRS Pub. 926 (2026), Table 1](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| Social security wage base | USD 184,500 | [IRS Pub. 926 (2026), What’s New](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| Additional Medicare Tax withholding, employee only, on wages above | USD 200,000 | [IRS Pub. 926 (2026), Table 1 note](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| FUTA test: total cash wages to household employees in any calendar quarter of 2025 or 2026 | USD 1,000 | [IRS Pub. 926 (2026), Table 1](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| FUTA tax rate | 6.0% | [IRS Pub. 926 (2026), FUTA Tax](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| Maximum credit against FUTA for state contributions | 5.4% | [IRS Pub. 926 (2026), FUTA Tax](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| Net FUTA rate with the full credit | 0.6% | [IRS Pub. 926 (2026), FUTA Tax](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| FUTA wage limit per employee | USD 7,000 | [IRS Pub. 926 (2026), FUTA wages](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| Credit if state contributions are paid after 15 April 2027 | 90% of otherwise allowable credit on late contributions | [IRS Pub. 926 (2026), FUTA Tax](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| Forms W-2 and W-3 for 2026 due | 1 February 2027 | [IRS Pub. 926 (2026), Table 2](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |
| Schedule H with the 2026 return due | 15 April 2027 | [IRS Pub. 926 (2026), Table 2](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) |

The cash wage threshold can change each year: USD 3,000 for 2026, USD 3,100 for 2027. Always take it from the Pub. 926 for the year of payment. The USD 1,000 quarter test and the USD 7,000 FUTA limit are the same in the 2026 and 2027 editions.

### Wages paid from 1 January 2027

For an established household employee, first determine which wages count for each tax. Use [IRS Publication 926 for 2027](https://www.irs.gov/publications/p926) for these payments. The table above and the examples below use 2026 payments.

- Apply the USD 3,100 annual cash test separately to each employee. Below it neither ordinary tax applies. Once reached, count the full year's covered cash wages from the first dollar. Each side pays 6.2% social security up to USD 192,300 and 1.45% Medicare without a cap. Withhold another 0.9% from the employee on Medicare wages above USD 200,000, starting in the crossing pay period through year end.
- For FUTA, aggregate countable wages across employees in each calendar quarter of 2026 and 2027. If any quarter reaches USD 1,000, take the first USD 7,000 per employee paid in 2027. The employer pays 6% before a potential credit of up to 5.4%. Check the year's state reductions and contributions. For payments to the state after 18 April 2028 limit the corresponding credit to 90% of the otherwise allowable amount.
- For each employee with at least USD 3,100 in social security and Medicare wages or federal income tax withheld, give W-2 copies B, C and 2 and send Copy A with W-3 to the SSA by 31 January 2028. If employment ends early and the employee requests the form, provide it within 30 days of the request or last wage payment, whichever is later.
- On the ordinary Schedule H route, report those wages and any FUTA wages, including a FUTA-only case. File with the 2027 return by 18 April 2028 unless extended. Pay the balance by 18 April. Regular estimated payment dates are 15 April, 15 June and 15 September 2027 and 18 January 2028.

### Apply the following steps to 2026 payments

### Step 1: is there a household employee?

1. The worker is an employee if the client can control not only what work is done but how it is done. Full or part time, hourly or by the job, found through an agency list: none of that changes it. If an agency provides the worker and controls the work, the worker is the agency's employee. A self-employed worker who offers the service to the public, brings their own tools and controls how the job is done is not. Someone who provides childcare in the worker's own home is generally not the client's employee. If a government agency or third-party agent reports and pays the employment taxes on the client's behalf, the client does not file Schedule H for those taxes. Source: [IRS Pub. 926 (2026)](https://www.irs.gov/pub/irs-prior/p926--2026.pdf) and [2026 Schedule H instructions](https://www.irs.gov/instructions/i1040sh). Doubtful cases: `us-worker-classification-w2-vs-1099`.

### Step 2: social security and Medicare (the USD 3,000 test, per employee)

2. Add the **cash wages** paid in 2026 to each household employee. Leave out wages to the client's spouse, child under 21, parent (unless the Pub. 926 exception in the table below applies), and an employee under 18 at any time in 2026 unless household work is their principal occupation (a student is not). Leave out the value of noncash items such as food and lodging. Commuting money for transit passes, a commuter highway vehicle or qualified parking can also be left out up to USD 340 a month for transport and USD 340 a month for parking in 2026 (USD 350 each in 2027).
3. If one employee's cash wages are USD 3,000 or more, all of that employee's cash wages are social security and Medicare wages (social security only up to USD 184,500). Below USD 3,000: none of them are.
4. On covered wages, compute each share as 6.2% up to USD 184,500 plus 1.45% on all Medicare wages. Start withholding the employee share if expected to reach the annual threshold. If the employer funds that share, include it in W-2 box 1 and report the taxes in boxes 4 and 6. Exclude the added amount from social security, Medicare and FUTA wages. Withhold a further 0.9% from the employee alone on Medicare wages above USD 200,000, starting in the pay period crossing the threshold through year end.

### Step 3: FUTA (the USD 1,000 quarter test, all household employees together)

5. If total cash wages to all household employees (again leaving out spouse, child under 21 and parent; the under-18 exception does not apply here) were USD 1,000 or more in any calendar quarter of 2025 or 2026, FUTA applies for 2026.
6. FUTA wages are the first USD 7,000 of 2026 cash wages per employee. FUTA = FUTA wages x 6.0%, less the credit of up to 5.4% for state unemployment contributions paid on time: 0.6% net. If some of the FUTA wages were not taxable for the state's unemployment tax, answer "No" on line 12 and complete Section B instead of using the flat 0.6%. The credit is lower in a credit reduction state (see the Schedule H instructions) and if state contributions are paid late. FUTA is never withheld from the employee.

For 2026 calendar-year filers, [Schedule H instructions, line 23 and Worksheets 1 and 2](https://www.irs.gov/instructions/i1040sh) identify California alone. If contributions were late, first use Worksheet 1. Take the smaller of the late payments and the positive shortfall of line 19 below line 22. Line 19 is the state credit on the form (columns (g) and (h) of line 18 added together). Line 22 is the FUTA wages times 5.4%. Add 90% of that smaller amount to line 19 and cap at line 22. Otherwise start with the smaller of lines 19 and 22 when using Worksheet 2. For California unemployment-covered wages, subtract 1.5% of the applicable FUTA taxable wages, excluding wages outside state unemployment tax. Floor the resulting line 23 credit at zero. Use the wages subject to California law, regardless of employer residence.

### Step 4: federal income tax withholding

7. Federal income tax withholding is voluntary. Require a request, employer agreement and completed Form W-4. Use Pub. 15-T on taxable cash and noncash wages before other withholding. Either party may terminate the agreement in writing.

### Step 5: forms and payment

8. **EIN:** needed for Schedule H and Form W-2 (Form SS-4 or online). A social security number cannot be used instead.
9. **Form W-2:** give Copies B, C and 2 to each qualifying employee and send Copy A with Form W-3 to the SSA by 1 February 2027, if the employee's social security and Medicare wages were USD 3,000 or more or any federal income tax was withheld. For an early departure and request, supply the form within 30 days of the request or last wage payment, whichever is later. When a Form W-2 is required, put the value of taxable noncash wages in box 1 with the cash wages, but not in box 3 or 5. If the client paid qualified overtime (the extra pay the Fair Labor Standards Act requires), the statement to the worker must also show that overtime.
10. **Schedule H (Form 1040):** on the household return route file if any employee has at least USD 3,000 in social security and Medicare wages, FUTA wages of any amount or wages from which federal income tax was withheld. Attach to Form 1040, or file separately when no return is required. File by 15 April 2027 unless extended and pay the balance by that date. The total goes on Schedule 2 (Form 1040), line 17a, and is paid with the income tax.
11. **Pay during the year** to avoid an estimated tax penalty: extra withholding from the client's own job (new Form W-4) or Form 1040-ES payments (15 April, 15 June, 15 September 2026, 15 January 2027). The January payment is unnecessary if the 2026 Form 1040 or 1040-SR is filed and the balance paid by 1 February 2027.
12. **Business owner option:** if combining with existing business or farm payroll, omit Schedule H. Include social security, Medicare and federal withholding on the applicable Form 941, 944 or farm Form 943, and FUTA on Form 940. File the household W-2 with the business or farm W-2 and W-3 filing. Source: [IRS Pub. 926 (2026)](https://www.irs.gov/pub/irs-prior/p926--2026.pdf).

## Boundary and exception table

| Situation | Treatment |
| --- | --- |
| Cash wages to one employee under USD 3,000 | No social security or Medicare; FUTA may still apply under the quarter test |
| Two employees, one at USD 3,000 or more | The USD 3,000 test is per employee: only that one has social security and Medicare wages |
| Worker is the client's child under 21 | No social security, Medicare or FUTA; wages are still taxable income to the child |
| Worker is the client's parent | No FUTA; social security and Medicare only if two conditions are both met. (1) The parent cares for the client's child who lives with the client and is under 18, or has a condition that needs an adult's personal care for at least 4 continuous weeks in the calendar quarter of the work. (2) The client is widowed, divorced and not remarried, or living with a spouse whose condition prevents them from caring for the child for at least 4 continuous weeks in that quarter |
| Teenage babysitter, under 18, a student | Not counted for social security and Medicare; counted for FUTA |
| Agency controls the worker and pays them | Not the client's employee: no Schedule H |
| Childcare in the worker's own home | Generally not the client's employee |
| A government agency or third-party agent reports and pays the employment taxes for the client | No Schedule H for those taxes |
| Meals at the home for the client's convenience | Not wages |
| Lodging at the home | Not wages only if it is for the client's convenience and a condition of the job. Otherwise its value is taxable to the worker (Form W-2 box 1) but, like other noncash wages, not subject to social security, Medicare or FUTA |
| Employer pays the employee's share instead of withholding | Not social security and Medicare wages; it is income tax wages on Form W-2 |
| Withheld, but wages end up below USD 3,000 | Repay the employee the amount withheld |
| Wages covered by California unemployment law | Apply Worksheet 2 to the relevant FUTA wages for 2026. With the full 5.4% credit before the reduction, USD 7,000 of wages costs USD 7,000 x (0.6% + 1.5%) = USD 147, not USD 42 |

### Defaults when a fact is missing

| Missing fact | Default, and flag it |
| --- | --- |
| Wages by quarter | Obtain quarterly totals for both years before deciding FUTA. An annual total of USD 1,000 alone is inconclusive. In a draft, assume the test is met if the year's total is USD 1,000 or more. |
| Whether state unemployment was paid on time | Obtain dates, amounts and state coverage before allowing a credit. Show gross FUTA separately. Until shown, assume it was not paid and compute FUTA at 6.0%. |
| Whether the client withheld the employee share | Reconcile payslips and W-2 reporting before deciding how the share was paid. In a draft, assume it was not withheld: the client owes both halves. |
| Age or relationship unknown | Obtain evidence before applying any wage exception or issuing a result. In a draft, treat the worker as an unrelated adult. |

### Red flags to raise with the client

| Flag | Why it matters |
| --- | --- |
| Paid in cash with no records | Employer still owes the tax, plus interest and penalties |
| Worker insists on being a "contractor" | Classification follows control, not the label |
| No EIN and no state registration | Schedule H and Form W-2 cannot be filed correctly |
| Back years unpaid | A mistake on a Schedule H already filed with Form 1040 is corrected with Form 1040-X and a corrected Schedule H. If none was filed for the year: Check this point with one of our partner accountants. |
| Large Schedule H balance and no estimated payments | Check underpayment exposure. This penalty does not apply if there is no federal income tax withholding on any amounts received and income tax alone would require no estimates. |

## Worked cases

**Case 1, a full-time nanny.** A married couple pays a nanny, an unrelated adult, USD 500 a week for 52 weeks of 2026: USD 26,000 in cash wages, at least USD 6,500 in every quarter. They withhold her 7.65% share and pay their state unemployment fund on time; the state is not a credit reduction state.

Social security and Medicare: USD 26,000 x 15.3% = USD 3,978, of which USD 1,989 was withheld from the nanny and USD 1,989 is the couple's share. FUTA: the USD 1,000 quarter test is met; FUTA wages USD 7,000 x 0.6% = USD 42. Schedule H total: USD 4,020, paid with their Form 1040. The couple's own cost on top of wages is USD 1,989 + USD 42 = USD 2,031. They give the nanny a Form W-2 by 1 February 2027.

```oa-check
name: Full-time nanny, Schedule H (2026)
inputs:
  cash_wages: 26000
  fica_threshold: 3000
  futa_wage_limit: 7000
  net_futa_rate: 0.006
steps:
  - fica_wages: cash_wages * min(floor(cash_wages / fica_threshold), 1)
  - employee_share: fica_wages * 0.0765
  - employer_share: fica_wages * 0.0765
  - fica_total: fica_wages * 0.153
  - futa: min(cash_wages, futa_wage_limit) * net_futa_rate
  - schedule_h_total: fica_total + futa
  - employer_cost: employer_share + futa
expected:
  employee_share: 1989.00
  employer_share: 1989.00
  fica_total: 3978.00
  futa: 42.00
  schedule_h_total: 4020.00
  employer_cost: 2031.00
```

**Case 2, a cleaner under the USD 3,000 line.** A single client pays a house cleaner USD 2,900 in 2026, of which USD 1,200 in April to June. The cleaner is an unrelated adult employee.

For the illustration assume full credit, no state credit reduction and no federal income tax withholding. Social security and Medicare: USD 2,900 is under USD 3,000, so none is due and no Form W-2 is needed (no income tax withheld). FUTA: USD 1,200 in one quarter meets the USD 1,000 test, so FUTA is due on USD 2,900 x 0.6% = USD 17.40, on Schedule H. If the client had paid USD 3,000 or more, USD 3,000 x 15.3% = USD 459 of combined social security and Medicare would be due at exactly USD 3,000, before FUTA.

```oa-check
name: Cleaner below the social security threshold, FUTA only (2026)
inputs:
  cash_wages: 2900
  max_quarter_wages: 1200
  fica_threshold: 3000
  futa_quarter_test: 1000
  futa_wage_limit: 7000
  net_futa_rate: 0.006
steps:
  - fica_wages: cash_wages * min(floor(cash_wages / fica_threshold), 1)
  - fica_total: fica_wages * 0.153
  - futa_wages: min(cash_wages, futa_wage_limit) * min(floor(max_quarter_wages / futa_quarter_test), 1)
  - futa: futa_wages * net_futa_rate
  - fica_at_threshold: fica_threshold * 0.153
expected:
  fica_total: 0.00
  futa: 17.40
  fica_at_threshold: 459.00
```

## When to refuse or refer

| Code | Situation | Action |
| --- | --- | --- |
| R-HH-BACK | Unpaid household employment taxes for earlier years | Refer: corrected or late Schedule H for each year, penalties and interest |
| R-HH-CLASS | Real doubt whether the worker is an employee or self-employed | Use `us-worker-classification-w2-vs-1099`; refer if a Form SS-8 is needed |
| R-HH-FARM | Farm workers or household work on a farm operated for profit | Refer: Form 943 rules |
| R-HH-PR | Employer in Puerto Rico or a US territory, or a worker covered abroad | Refer |
| R-HH-STATE | State unemployment registration and state withholding | Use the state's payroll skill |

## Filing and payment

For 2026, give qualifying employees Forms W-2 and send Copy A with W-3 to the SSA by **1 February 2027**, subject to the early request rule above. The usual Schedule H and payment date is **15 April 2027**. Pay all required 2026 state unemployment contributions by **15 April 2027** too, or the credit on the late part is limited to 90%. Check any filing extension and credit reduction separately.

## Completion checklist

- Employee status confirmed (control test) and family-member exceptions applied.
- USD 3,000 test applied per employee; USD 1,000 quarter test applied to all household employees for 2025 and 2026.
- Employee share reconciled to W-2, including boxes 1, 4 and 6 where the employer pays it.
- FUTA on up to USD 7,000 per employee, with late payments and California wages checked separately.
- EIN obtained; Form W-2 and W-3 filed by 1 February 2027.
- Schedule H attached to Form 1040, total on Schedule 2 line 17a; estimated tax or withholding adjusted.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| IRS Pub. 926 (2026), wage tests, rates, withholding, FUTA and calendar, pp. 1, 5–11; employee test, family exceptions, meals and lodging | https://www.irs.gov/pub/irs-prior/p926--2026.pdf | 2026-12-24 |
| IRS Pub. 926 (2027), cash wages, both taxes, Table 2, filing dates and commuting limits | https://www.irs.gov/publications/p926 | 2026-12-24 |
| IRS Schedule H instructions (2026), credit reduction, line 23, Worksheets 1 and 2, estimates, agents, overtime and corrections | https://www.irs.gov/instructions/i1040sh | 2026-12-24 |
| IRS Pub. 15 (2026). Read for the 6.2% and 1.45% rates and the USD 184,500 wage base. | https://www.irs.gov/pub/irs-prior/p15--2026.pdf | 2026-12-24 |
| Schedule H (Form 1040) 2026. Read for the parts of the form (social security and Medicare, FUTA) and lines 9, 12 and 27. | https://www.irs.gov/pub/irs-pdf/f1040sh.pdf | 2026-12-24 |

Not yet confirmed here are the credit reduction states for 2027. Do not carry the 2026 California result into 2027.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-24. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-household-employment-schedule-h` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-household-employment-schedule-h. If neither is available, confirm every figure against the official source pages cited above before relying on it.
