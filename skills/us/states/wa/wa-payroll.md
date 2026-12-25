---
name: wa-payroll
description: Washington State employer payroll taxes for 2026. No Washington individual income tax withholding for 2026. Covers unemployment insurance from the Employment Security Department (ESD) with the $78,200 taxable wage base, 40 rate classes including the employment administration fund, and the new-employer rate; Paid Family and Medical Leave at 1.13% of wages up to $184,500 with the 71.43% employee and 28.57% employer split and the 50-employee rule; the WA Cares Fund long-term care premium of 0.58% with no wage cap and its exemptions; quarterly reports and due dates; and a pointer to Labor and Industries workers' compensation. Includes 2027 wage bases and premium shares. Trigger on "Washington payroll", "WA payroll tax", "Washington unemployment tax", "ESD tax rate", "Washington SUI", "Paid Family and Medical Leave premium", "PFML Washington", "WA Cares", "long-term care tax Washington", "Washington new employer". Federal payroll taxes are in us-form-941-940-payroll.
version: "1.2"
jurisdiction: US-WA
tax_year: 2026
last_updated: 2026-12-24
depends_on:
  - us-tax-workflow-base
category: payroll
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: payroll
type: computation
---

# Washington employer payroll taxes, 2026

> **Source-cited draft.** No accountant has reviewed this Guide. For US Treasury Circular 230 §10.37 purposes, it provides general information and does not provide written advice for a particular taxpayer. Obtain professional review before filing.

**Answer first.** For 2026, do not withhold Washington individual income tax. Use the employer's annual Employment Security Department (ESD) notice for unemployment insurance (UI) on the first $78,200 per employee. Apply Paid Family and Medical Leave (PFML) at 1.13% up to $184,500 and WA Cares at 0.58% without that cap for covered employees. Check exemptions and the employer's size first. Use the separate 2027 figures below for the next payroll year. Workers' compensation goes to Labor & Industries (L&I) separately.

## Scope and who this is for

In scope: an employer with employees working in Washington in 2026: no state income tax withholding, state unemployment insurance (UI), Paid Family and Medical Leave (PFML) premiums, WA Cares Fund premiums, the quarterly reports for each, and where workers' compensation sits.

Out of scope, and where it goes:

| Topic | Skill or place |
| --- | --- |
| Federal income tax withholding, Social Security, Medicare, FUTA, Forms 941 and 940 | `us-form-941-940-payroll` |
| Workers' compensation premiums (rates by risk class, per hour worked) | L&I, [lni.wa.gov/insurance](https://lni.wa.gov/insurance/) (pointer only, no rates stated here) |
| B&O tax on the employer's own receipts | `wa-bo-tax` |
| Washington's 9.9% income tax on adjusted gross income over $1 million from 1 January 2028 (SB 6346) | not yet a skill; see the pack README |
| Seattle and other local labour standards (minimum wage, paid sick time) | not covered |
| Self-employed owners electing PFML or WA Cares coverage | refer |

## Ask the client first

1. **Where do employees work?** Confirm Washington coverage separately for each program. Refer multistate workers for localization.
2. **UI notice.** Obtain the ESD account, new-employer status and assigned total rate for the payroll year.
3. **Size.** Obtain the Paid Leave September determination, in-state headcounts, grant history and employer contribution elections.
4. **Pay.** Separate tips, covered gross pay and year-to-date taxable wages by employee, year and program.
5. **WA Cares.** Get approval letters, effective dates, temporary-worker visa status, written elections and status changes.
6. **Does the employer choose to pay the employee PFML share** on employees' behalf instead of withholding it?

## The method, step by step

1. **State income tax:** none. Do not withhold Washington income tax; there is none for 2026 ([DOR income tax](https://dor.wa.gov/taxes-rates/income-tax)). The 9.9% tax from 2028 is not a payroll withholding item for 2026.
2. **UI taxable wages.** Apply the wage base separately to each employee each year. Report excess wages even when no further UI tax is due. Limit newly taxable wages to the employee's remaining base.
3. **UI tax.** Multiply taxable wages by the employer's assigned total rate. It includes experience, social cost and employment administration fund (EAF) components. Use the December notice or EAMS for the following calendar year. Do not add EAF twice. UI is an employer cost: [RCW 50.24.010](https://app.leg.wa.gov/RCW/default.aspx?cite=50.24.010) forbids deducting any of it from employees' pay. [ESD rate calculation](https://esd.wa.gov/employer-requirements/unemployment-taxes/how-we-determine-tax-rates)
4. **PFML.** Apply the year's premium to covered gross wages excluding tips, up to that year's cap. Withhold the employee portion on time or have the employer fund some or all of it. Do not catch up missed deductions on later paychecks. Determine the employer contribution separately. [Paid Leave responsibilities](https://paidleave.wa.gov/employer-roles-responsibilities/)
5. **WA Cares.** Use gross program wages without the PFML cap. Deduct each paid period unless an exception applies or the employer funds the premium. Check the rules below for insufficient wages and exemptions. [WA Cares](https://wacaresfund.wa.gov/employers/) and [WAC 192-910-015](https://app.leg.wa.gov/WAC/default.aspx?cite=192-910-015)
6. **Report quarterly.** Keep UI, Paid Leave and L&I records distinct. Paid Leave and WA Cares use a common report but require **separate payments**. On that joint report, show gross program wages and round each employee's quarterly hours up to a whole hour, including paid time off and excluding supplemental benefits. Exclude tips and supplemental benefit payments from the common wage report. Exclude employer payments of the employees' premium shares from these program wages. Refer federal W-2 treatment separately. [Report and pay](https://paidleave.wa.gov/reporting/) and [ESD 2027 employer briefing p. 12](https://paidleave.wa.gov/app/uploads/2025/12/Employer-Webinar-Final-2027-Changes-12.16.26.pdf)

### Rates, bands and thresholds

| Item | 2026 figure | Source |
| --- | --- | --- |
| State income tax withholding | None ("Washington does not currently have an individual income tax") | [DOR income tax](https://dor.wa.gov/taxes-rates/income-tax) |
| UI taxable wage base, per employee | $78,200 (2025: $72,800; 2027: $82,000) | [ESD news release, average annual wage](https://esd.wa.gov/about-us/news-release/2026/new-average-annual-wage-estimates-adjust-unemployment-insurance-and-paid-leave-benefits) and [ESD wage bases](https://esd.wa.gov/employer-requirements/unemployment-taxes/how-we-determine-tax-rates) |
| UI, 2026 qualified class 1 | Experience 0.00% plus social 0.24% gives 0.24% before EAF and 0.27% total | [ESD 2026 p. 1](https://esd.wa.gov/media/pdf/4819/2026-unemployment-tax-rates-employerspdf/download?inline) |
| UI, 2026 qualified classes 39 and 40 | Class 39 totals 6.03%. Class 40 totals 6.02%. Both have 6.00% before EAF. Use the actual notice. | [ESD 2026 p. 1](https://esd.wa.gov/media/pdf/4819/2026-unemployment-tax-rates-employerspdf/download?inline) |
| UI components, 2026 | Experience capped at 5.4%. The **flat** social tax cap is 1.22%. Experience plus social cannot exceed 6%. EAF adds 0.02% to 0.03% by class. | [ESD rates](https://esd.wa.gov/employer-requirements/unemployment-taxes/how-we-determine-tax-rates) |
| New employer, 2026 | 115% of the industry average, minimum 1%. ESD ends new-employer status after 2½ to 3 years. | [ESD rates](https://esd.wa.gov/employer-requirements/unemployment-taxes/how-we-determine-tax-rates) |
| Delinquent employers, 2026 | ESD lists additions of 0.5%, 1%, 1.5% or 2%. Check the notice and refer special rate calculations. | [ESD rates](https://esd.wa.gov/employer-requirements/unemployment-taxes/how-we-determine-tax-rates) |
| PFML, calendar 2026 | 1.13% up to $184,500. Employee up to 71.43% of premium, employer about 28.57% when liable. | [Paid Leave](https://paidleave.wa.gov/employer-roles-responsibilities/) |
| PFML, calendar 2027 | 1.20% up to $192,300. Employee up to 70.7% of premium, employer 29.3% when liable. | [ESD briefing pp. 8, 11](https://paidleave.wa.gov/app/uploads/2025/12/Employer-Webinar-Final-2027-Changes-12.16.26.pdf) |
| PFML employer share | Required at 50 or more in-state employees. Check grants and annual opt-in below for smaller employers. | [Small businesses](https://paidleave.wa.gov/small-businesses/) and [WAC 192-510-040](https://app.leg.wa.gov/wac/default.aspx?cite=192-510-040) |
| WA Cares, 2026 and 2027 | 0.58% of gross program wages, uncapped. No compulsory employer share. | [WA Cares](https://wacaresfund.wa.gov/employers/) and [ESD briefing p. 22](https://paidleave.wa.gov/app/uploads/2025/12/Employer-Webinar-Final-2027-Changes-12.16.26.pdf) |

ESD assigns one of 40 classes. For 2026, qualified-class totals run from 0.27% (class 1) to 6.03% (class 39). [RCW 50.29.025](https://app.leg.wa.gov/RCW/default.aspx?cite=50.29.025) fixes the experience rate and the share of the flat social rate for each class. [ESD puts the flat social rate at 0.6% for 2026](https://esd.wa.gov/media/pdf/4727/202603-ui-trust-fund-reportpdf/download?inline=). [RCW 50.24.014](https://app.leg.wa.gov/RCW/default.aspx?cite=50.24.014) adds 0.03%, or 0.02% for class 40. Class 8 works out at 0.76% + 68% x 0.60% + 0.03% = 1.198%, or 1.20% to two decimals. The benefit ratio uses charged benefits divided by taxable wages over the past four fiscal years. For the ordinary qualified rate check timely reports and payments including interest and penalties, employment reported in the past 12 months and no run of four or more consecutive no-payroll quarters in the last two years. Don't estimate a delinquent total from a qualified row, because delinquent employers take the class 40 social rate. For example, a class 1 employer in its first delinquent year pays 0.00% + 0.50% + 120% x 0.60% + 0.03% = 1.25% if ESD approved its deferred payment contract after September 30 but within 30 days of the first rate notice. The assigned rate on the notice is what counts. [ESD rate rules](https://esd.wa.gov/employer-requirements/unemployment-taxes/how-we-determine-tax-rates)

**Premium sizing.** On September 30, average reported Washington headcounts for the four completed quarters for the next calendar year. Use people rather than full-time equivalents. The option to submit quarter-end counts became available in June 2026, starting with reports for Q1 2026. If the employer has not elected that method, use total employees reported for each quarter. Include processed and no-payroll reports, exclude missing reports. A newer business uses the quarters available. Check the agency determination for mixed reporting methods or a disputed count. The September 2026 determination applies throughout 2027. This test is specific to premiums, separate from job protection. [WAC 192-510-040(1)–(5)](https://app.leg.wa.gov/wac/default.aspx?cite=192-510-040), [Paid Leave sizing](https://paidleave.wa.gov/small-businesses/) and [briefing p. 9](https://paidleave.wa.gov/app/uploads/2025/12/Employer-Webinar-Final-2027-Changes-12.16.26.pdf)

**2027 allocation.** In ESD's 2027 schedule, family leave represents 46.72% of the total premium, split into 29.30% employer and 17.42% employee. Medical leave accounts for 53.28%, allocated entirely to the employee. These are parts of the same premium. An employer may fund employee deductions. Apply the small-employer exception to the employer share. Keep 2026 calculations on the earlier published split. [RCW 50A.10.030(2)–(5)](https://app.leg.wa.gov/RCW/default.aspx?cite=50A.10.030) and [briefing pp. 8, 11](https://paidleave.wa.gov/app/uploads/2025/12/Employer-Webinar-Final-2027-Changes-12.16.26.pdf)

## Boundary and exception table

| Situation | Treatment | Source |
| --- | --- | --- |
| Employee exceeds the UI base | In 2026 stop UI tax at $78,200. PFML continues to $184,500. WA Cares remains uncapped for covered wages. | [ESD](https://esd.wa.gov/about-us/news-release/2026/new-average-annual-wage-estimates-adjust-unemployment-insurance-and-paid-leave-benefits), [PFML](https://paidleave.wa.gov/employer-roles-responsibilities/), [WA Cares](https://wacaresfund.wa.gov/employers/) |
| September assessment of 49 | Remit the employee PFML portion. No compulsory employer share absent a grant obligation. Check for annual opt-in. | [Paid Leave](https://paidleave.wa.gov/small-businesses/) |
| Under 50, small-business assistance grant received | Pay the employer share for all employees for three years (12 quarters) after receipt. | [Paid Leave grant conditions](https://paidleave.wa.gov/small-businesses/) |
| Employer funds employee PFML share | May pay all or part. No recovery of missed withholding in later periods. | [Employer duties](https://paidleave.wa.gov/employer-roles-responsibilities/) |
| WA Cares approval letter | Retain proof, check effective date, mark exempt and stop deductions for exempt periods. Check permanent versus conditional eligibility. | [Exemptions](https://wacaresfund.wa.gov/employers/), [briefing p. 23](https://paidleave.wa.gov/app/uploads/2025/12/Employer-Webinar-Final-2027-Changes-12.16.26.pdf) |
| Exemption lost without notice | Employee failure to notify may lead to back premiums and penalties. Check resumption date. | [WA Cares](https://wacaresfund.wa.gov/employers/) |
| Temporary-worker nonimmigrant visa from January 1, 2026 | Automatic WA Cares exemption unless participating. No exemption application needed. Keep reporting wages and mark exempt when applicable. | [WAC 192-905-008](https://app.leg.wa.gov/wac/default.aspx?cite=192-905-008), [briefing p. 24](https://paidleave.wa.gov/app/uploads/2025/12/Employer-Webinar-Final-2027-Changes-12.16.26.pdf) |
| Tips | Not included in PFML wages | [Paid Leave employer responsibilities](https://paidleave.wa.gov/employer-roles-responsibilities/) |
| New business in 2026 | ESD assigns an industry-based rate (115% of industry average, minimum 1%); the tax rate calculator cannot be used | [ESD how we determine tax rates](https://esd.wa.gov/employer-requirements/unemployment-taxes/how-we-determine-tax-rates) |
| Workers misclassified as independent contractors | A common error ESD flags; refer the classification question | [ESD quarterly reports](https://esd.wa.gov/employer-requirements/quarterly-reports) |
| Late UI reports or tax payments | $25 for each late report, plus interest and a stepped penalty on late tax. See the filing section below. | [ESD penalties](https://esd.wa.gov/employer-requirements/unemployment-taxes/penalties-late-or-incomplete-tax-payments-and-reports) and [RCW 50.12.220](https://app.leg.wa.gov/RCW/default.aspx?cite=50.12.220) |
| Household and other domestic workers | Covered for UI if total pay to all domestic workers was $1,000 or more in any quarter of the current **or the preceding** calendar year. An employer that met the test last year reports from its first wages this year. If the test is first met this year, report wages for the entire year. This covers work in a private home, college club, fraternity or sorority. The threshold is for UI only. Check Paid Leave and WA Cares separately. | [RCW 50.04.160](https://app.leg.wa.gov/RCW/default.aspx?cite=50.04.160) and [ESD reports](https://esd.wa.gov/employer-requirements/quarterly-reports/how-file-your-quarterly-tax-and-wage-reports) |
| Late Paid Leave reports or premiums | Apply the program and quarter distinctions below before calculating any charges. | [ESD briefing pp. 16, 25](https://paidleave.wa.gov/app/uploads/2025/12/Employer-Webinar-Final-2027-Changes-12.16.26.pdf) |
| Due date on a weekend or state holiday | ESD accepts the UI report the next business day. See the payment rule in the filing section below. | [ESD how to file quarterly reports](https://esd.wa.gov/employer-requirements/quarterly-reports/how-file-your-quarterly-tax-and-wage-reports) |

**WA Cares exceptions.** Keep written participation requests from temporary-worker visa holders. Start at employment commencement for a new employee electing at hire or in the quarter immediately following notice for an existing employee. If the person becomes a permanent resident or citizen while employed in Washington, assess from the following quarter. An insufficient-wages exception affects deduction for that pay period. If ESD finds collection noncompliance, amend and pay arrears. [WAC 192-905-008](https://app.leg.wa.gov/wac/default.aspx?cite=192-905-008) and [192-910-015](https://app.leg.wa.gov/WAC/default.aspx?cite=192-910-015)

## Worked cases

Both 2026 cases assume ordinary covered wages, no WA Cares exemption and no employer payment of the employee's WA Cares share. The employer sizes are the agency's premium determinations. Round the illustrative annual employee amount to cents and reconcile the remainder. Check actual payroll-period rounding before filing.

**Case A: one employee earning $200,000, employer with 60 employees.** Assume the employer's 2026 notice says class 8 and 1.20% total. That matches the class 8 rate worked out above. Verify against the actual notice before use.
- UI: $78,200 x 1.20% = $938.40 (employer cost).
- PFML: $184,500 x 1.13% = $2,084.85. Employee share 71.43% = $1,489.21 withheld; employer share (60 employees, so mandatory) $595.64.
- WA Cares: $200,000 x 0.58% = $1,160.00 withheld (no cap).
- No Washington income tax withheld.

```oa-check
name: Washington employer taxes on $200,000 of wages, 60 employees, class 8 (2026)
inputs:
  wages: 200000
  ui_base: 78200
  ui_rate: 0.012
  pfml_cap: 184500
  pfml_rate: 0.0113
  employee_share: 0.7143
  wa_cares_rate: 0.0058
steps:
  - ui_tax: min(wages, ui_base) * ui_rate
  - pfml_total: min(wages, pfml_cap) * pfml_rate
  - pfml_employee: round(pfml_total * employee_share, 2)
  - pfml_employer: pfml_total - pfml_employee
  - wa_cares: wages * wa_cares_rate
expected:
  ui_tax: 938.40
  pfml_total: 2084.85
  pfml_employee: 1489.21
  pfml_employer: 595.64
  wa_cares: 1160.00
```

**Case B, a decision: a 40-employee employer deciding whether to withhold the employee PFML share or pay it.** Assume no assistance grant obligation or employer premium opt-in. An employee earns $60,000. PFML is $60,000 x 1.13% = $678.00. The employee share is $484.30. With 40 employees the employer share ($193.70) is not required. If the employer withholds, its PFML cost is $0 and the employee pays $484.30. If it pays the employee share as a benefit, its cost is $484.30 for this employee. Had the business had 50 or more employees at the September count, it would owe $193.70 more either way. WA Cares ($60,000 x 0.58% = $348.00) is withheld from the employee under either PFML choice on the stated assumptions.

```oa-check
name: PFML withhold or pay, 40 employees, $60,000 wages (2026)
inputs:
  wages: 60000
  pfml_rate: 0.0113
  employee_share: 0.7143
  employees: 40
steps:
  - pfml_total: wages * pfml_rate
  - pfml_employee: round(pfml_total * employee_share, 2)
  - employer_share_required: clamp(employees - 49, 0, 1)
  - employer_cost_if_withheld: employer_share_required * (pfml_total - pfml_employee)
  - employer_cost_if_paid: pfml_employee + employer_share_required * (pfml_total - pfml_employee)
  - wa_cares: wages * 0.0058
expected:
  pfml_total: 678.00
  pfml_employee: 484.30
  employer_share_required: 0
  employer_cost_if_withheld: 0
  employer_cost_if_paid: 484.30
  wa_cares: 348.00
```

**Case A, 2027 comparison.** Keeping the same pay and an employer liable for its share, the [2027 PFML schedule](https://paidleave.wa.gov/app/uploads/2025/12/Employer-Webinar-Final-2027-Changes-12.16.26.pdf) gives $192,300 × 1.20% = $2,307.60. Employee maximum at 70.7% is $1,631.47 after illustrative rounding. The employer remainder is $676.13. WA Cares stays $1,160.00. UI applies to $82,000 under the [2027 base](https://esd.wa.gov/about-us/news-release/2026/new-average-annual-wage-estimates-adjust-unemployment-insurance-and-paid-leave-benefits). Use the 2027 notice for the rate.

## When to refuse or refer

- Employees working in more than one state: the UI localization test and which state's PFML applies. Refer.
- Self-employed owners, corporate officers or tribal businesses electing coverage, and any question on who counts as an employee. Refer.
- Workers' compensation rates, risk classes and hour reporting: send to L&I; this skill states no rates.
- Voluntary plans that replace state PFML, UI rate appeals, deferred-payment contracts and delinquency. Refer.
- Washington's 2028 income tax: not a 2026 payroll item; do not withhold for it.

## Filing and payment

| Report | Where | Due |
| --- | --- | --- |
| UI quarterly tax and wage report and payment | Employer Account Management System (EAMS) via SecureAccess Washington or ESD paper originals | Report and pay by April 30, July 31, October 31 and January 31. Weekend or state holiday permits the report the next business day online or by mail. [ESD reports](https://esd.wa.gov/employer-requirements/quarterly-reports/how-file-your-quarterly-tax-and-wage-reports) and [ESD due dates](https://esd.wa.gov/employer-requirements/unemployment-taxes/penalties-late-or-incomplete-tax-payments-and-reports) |
| Paid Leave report and premiums | Employer account, report even with no payroll or a voluntary plan | April 30, July 31, October 31 and January 31. [Paid Leave](https://paidleave.wa.gov/reporting/) |
| WA Cares | Report with Paid Leave, pay each program separately | Same quarterly schedule. [WA Cares](https://wacaresfund.wa.gov/employers/) and [payment steps](https://paidleave.wa.gov/reporting/) |
| Workers' compensation report and premiums | QuickFile or Claim & Account Center. Self-insured employers must use mail. | April 30, July 31, October 31 and January 31. Weekend deadline allows next-business-day postmark. [L&I](https://lni.wa.gov/insurance/quarterly-reports/file-quarterly-reports/) |

File UI reports for every active quarter, even without payroll. UI reports and payments share the [same due dates](https://esd.wa.gov/employer-requirements/unemployment-taxes/penalties-late-or-incomplete-tax-payments-and-reports). If the date falls on a Saturday, Sunday or legal holiday, the report is due the [next business day](https://app.leg.wa.gov/WAC/default.aspx?cite=192-310-010). The general state law, [RCW 1.12.070(3)](https://app.leg.wa.gov/RCW/default.aspx?cite=1.12.070), gives the same next-business-day rule for filing a remittance, unless a later law specifically says otherwise. For Q4 2026, January 31, 2027 is a Sunday, so the next business day is Monday, February 1, 2027. If in doubt about a payment, pay by Friday, January 29. Reimbursable employers' benefit charges follow a separate one-month-later schedule. [ESD reports](https://esd.wa.gov/employer-requirements/quarterly-reports/how-file-your-quarterly-tax-and-wage-reports)

For **Paid Leave premium payments by mail**, use the postmark. If month-end falls on Saturday, Sunday or a legal holiday, postmark by the next business day. For example, January 31, 2027 falls on Sunday. The **joint Paid Leave and WA Cares report** has its own rule: if the date falls on a Saturday, Sunday or legal holiday, the report is due the [next business day](https://app.leg.wa.gov/WAC/default.aspx?cite=192-540-050). The same rule [applies to WA Cares](https://app.leg.wa.gov/WAC/default.aspx?cite=192-910-005). The Q4 2026 joint report is therefore due Monday, February 1, 2027. The premium payment rule is written for mailed payments. For electronic premium payments, the only weekend rule found is the general one in [RCW 1.12.070(3)](https://app.leg.wa.gov/RCW/default.aspx?cite=1.12.070). Check this point with one of our partner accountants, or pay by the Friday before. Dissolution or department account closure accelerates Paid Leave premiums to ten calendar days. [WAC 192-510-060](https://app.leg.wa.gov/wac/default.aspx?cite=192-510-060)

**Late unemployment tax reports and payments.** These charges are separate from the Paid Leave and WA Cares charges below.

- Late report: [$25 for each report](https://esd.wa.gov/employer-requirements/unemployment-taxes/penalties-late-or-incomplete-tax-payments-and-reports). A no-payroll report counts, so file it on time too.
- Interest on late tax: [1% per month or part of a month](https://app.leg.wa.gov/RCW/default.aspx?cite=50.24.040).
- Late payment penalty, on top of interest: [5% of the tax for the first month or part of it, a total of 10% for the second and a total of 20% for the third](https://app.leg.wa.gov/RCW/default.aspx?cite=50.12.220). Each penalty is at least $10.
- Incomplete or wrongly formatted report: a [warning letter first](https://app.leg.wa.gov/RCW/default.aspx?cite=50.12.220). For later occurrences within five years of the last one, when tax is due, the penalty is 10% of the quarter's tax, at least $75 and at most $250 for the second, at least $150 and at most $250 for the third, and $250 from the fourth. When no tax is due it is $75, $150 and then $250. A missing job code or job title is penalised only if the employer knowingly left it out.
- ESD may [waive late penalties for good cause](https://app.leg.wa.gov/WAC/default.aspx?cite=192-310-030) where the delay was not the employer's fault. It will not waive them if the employer filed or paid late in any of the eight quarters before the one at issue. A business with fewer than eight earlier quarters can get one waiver only, and only if all of them were filed and paid on time. Knowingly misreporting payroll carries a much larger penalty. Refer it.
- Tax, interest, penalties or reports for the period before July 1 that are still outstanding on [September 30](https://app.leg.wa.gov/WAC/default.aspx?cite=192-320-036) can also bring a [delinquent tax rate](https://esd.wa.gov/employer-requirements/unemployment-taxes/penalties-late-or-incomplete-tax-payments-and-reports) for the next year, unless ESD approved a payment plan before that date.

**Late Paid Leave and WA Cares reports and payments.** The [Paid Leave reporting page](https://paidleave.wa.gov/reporting/) announced enforcement from August 1, 2026. For the distinct rollouts, [ESD's December employer briefing, pp. 16 and 25](https://paidleave.wa.gov/app/uploads/2025/12/Employer-Webinar-Final-2027-Changes-12.16.26.pdf) gives the following implementation schedule.

- Paid Leave overdue premiums from Q2 2026 onward attract 1% monthly interest starting in August 2026. WA Cares starts in February 2027 for overdue Q4 2026 and later premiums. Interest excludes penalties. ESD says a late-payment penalty may also apply. For Paid Leave, an employer who willfully fails to remit the full premiums when due owes, on top of the premiums and interest, a [penalty equal to the premiums and interest](https://app.leg.wa.gov/RCW/default.aspx?cite=50A.45.010). Willful means knowing and intentional, not accidental or the result of a genuine dispute. Paid Leave [interest may be waived](https://app.leg.wa.gov/RCW/default.aspx?cite=50A.45.025) where the department had adequate information and failed to act, or told the employer it was not liable or could not decide. From January 1, 2027, WA Cares has the same [penalty for willful non-payment](https://app.leg.wa.gov/WAC/default.aspx?cite=192-930&full=true), equal to the unpaid premiums and interest. ESD may waive WA Cares interest caused by its own error or its inability to decide the issue.
- ESD describes report penalties beginning with Q4 2026 reports for both programs. Its sequence is a warning, then $75, $150 and $250 for further late reports. A single missing joint report can affect both programs. The rules count occurrences over **five years**. For [Paid Leave](https://app.leg.wa.gov/WAC/default.aspx?cite=192-550-010) (rule amended October 2, 2026) and, from January 1, 2027, [WA Cares](https://app.leg.wa.gov/WAC/default.aspx?cite=192-930&full=true), the first incomplete or late report brings a notice. A second within five years of the last one costs $75, a third $150, and a fourth or later $250. After five years without a notice or occurrence, earlier ones no longer count. The penalties are for an employer who willfully fails to file a complete and timely report.
- **Waiving Paid Leave and WA Cares penalties.** ESD may waive them where there was no fault by the employer. Ask in writing, give the facts and attach proof. An employer with outstanding reports in that program cannot get a waiver. [Paid Leave rule](https://app.leg.wa.gov/WAC/default.aspx?cite=192-550-041) and [WA Cares rule, from January 1, 2027](https://app.leg.wa.gov/WAC/default.aspx?cite=192-930&full=true).

## Completion checklist

- [ ] Confirm payroll year, coverage and Washington income tax position.
- [ ] Match the UI notice and taxable base to the year. Report excess pay.
- [ ] Match PFML wages, cap, split, grant, sizing and opt-in.
- [ ] Check WA Cares exemptions and participation dates before uncapped deductions.
- [ ] Reconcile the joint report to separate payments, and check UI and L&I amounts and dates.
- [ ] Federal payroll handled in `us-form-941-940-payroll`.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| DOR income tax page. Read for "Washington does not currently have an individual income tax" and the 9.9% tax from 1 January 2028 (SB 6346). | https://dor.wa.gov/taxes-rates/income-tax | 2026-11-14 |
| ESD 2026 tax rates for employers (PDF). Qualified rows 1, 39 and 40 from prior review. Class 8 and the delinquent example are worked out from the statutes below. | https://esd.wa.gov/media/pdf/4819/2026-unemployment-tax-rates-employerspdf/download?inline | 2026-11-14 |
| ESD news release, new average annual wage estimates. Read for "employers will pay unemployment payroll taxes on the first $82,000 paid to each employee, up from $78,200 in 2026". | https://esd.wa.gov/about-us/news-release/2026/new-average-annual-wage-estimates-adjust-unemployment-insurance-and-paid-leave-benefits | 2026-11-14 |
| ESD how we determine tax rates. Read for the 5.4% experience and 1.22% flat social caps, EAF 0.02% to 0.03%, the 6% total, and "For 2026, you will pay 115% of the average rate for all businesses in your industry. Federal law sets the minimum rate at 1%." | https://esd.wa.gov/employer-requirements/unemployment-taxes/how-we-determine-tax-rates | 2026-11-14 |
| ESD how to file quarterly tax and wage reports. Read for "due on the last day of the month after the last day of each quarter". | https://esd.wa.gov/employer-requirements/quarterly-reports/how-file-your-quarterly-tax-and-wage-reports | 2026-11-14 |
| ESD quarterly reports. Misclassification warning, retained official page. | https://esd.wa.gov/employer-requirements/quarterly-reports | 2026-12-22 |
| Paid Leave employer roles and responsibilities. Read for "In 2026, the premium rate is 1.13% ... up to the 2026 Social Security cap ($184,500)", 71.43%, 28.57% and the 50-employee rule. | https://paidleave.wa.gov/employer-roles-responsibilities/ | 2026-11-14 |
| Paid Leave reporting. Quarterly due dates, wage and hour rules, separate payments and general August notice. See the later program-specific schedule. | https://paidleave.wa.gov/reporting/ | 2026-11-14 |
| WA Cares Fund employers. Read for "The premium is 0.58% of an employee's gross wages", no cap, and exemption handling. | https://wacaresfund.wa.gov/employers/ | 2026-11-14 |
| L&I insurance. Read for workers' compensation as a separate quarterly premium (pointer only). | https://lni.wa.gov/insurance/ | 2026-12-22 |
| Paid Leave small businesses, sizing and grant obligations | https://paidleave.wa.gov/small-businesses/ | 2026-11-14 |
| WAC 192-510-040(1)–(5), Washington sizing | https://app.leg.wa.gov/wac/default.aspx?cite=192-510-040 | 2026-11-14 |
| WAC 192-510-060(1)–(3), premium payment, postmarks and closure | https://app.leg.wa.gov/wac/default.aspx?cite=192-510-060 | 2026-11-14 |
| ESD 2027 employer briefing pp. 8–12, 16, 22–25. Premium rates, implementation schedule and exemptions | https://paidleave.wa.gov/app/uploads/2025/12/Employer-Webinar-Final-2027-Changes-12.16.26.pdf | 2026-12-22 |
| RCW 50A.10.030, premium allocation and size. Use 2027 schedule only for 2027 | https://app.leg.wa.gov/RCW/default.aspx?cite=50A.10.030 | 2026-12-22 |
| WAC 192-905-008, visa election and change in status | https://app.leg.wa.gov/wac/default.aspx?cite=192-905-008 | 2026-12-22 |
| WAC 192-910-015, WA Cares pay-period exceptions | https://app.leg.wa.gov/WAC/default.aspx?cite=192-910-015 | 2026-12-22 |
| ESD penalties for late or incomplete tax payments and reports. Due dates, interest, late charges and delinquent rate | https://esd.wa.gov/employer-requirements/unemployment-taxes/penalties-late-or-incomplete-tax-payments-and-reports | 2026-12-24 |
| ESD how to file quarterly reports. Domestic services threshold | https://esd.wa.gov/employer-requirements/quarterly-reports/how-file-your-quarterly-tax-and-wage-reports | 2026-12-24 |
| RCW 50.12.220, unemployment report and payment penalties | https://app.leg.wa.gov/RCW/default.aspx?cite=50.12.220 | 2026-12-24 |
| RCW 50.24.040, interest on late unemployment tax | https://app.leg.wa.gov/RCW/default.aspx?cite=50.24.040 | 2026-12-24 |
| RCW 50.24.010, no deduction of unemployment tax from pay | https://app.leg.wa.gov/RCW/default.aspx?cite=50.24.010 | 2026-12-24 |
| WAC 192-310-010(3)(d), unemployment report due dates and weekends | https://app.leg.wa.gov/WAC/default.aspx?cite=192-310-010 | 2026-12-24 |
| WAC 192-310-030, unemployment penalties and waivers | https://app.leg.wa.gov/WAC/default.aspx?cite=192-310-030 | 2026-12-24 |
| RCW 1.12.070(3), general weekend and holiday filing rule | https://app.leg.wa.gov/RCW/default.aspx?cite=1.12.070 | 2026-12-24 |
| RCW 50A.45.010, Paid Leave report and premium penalties | https://app.leg.wa.gov/RCW/default.aspx?cite=50A.45.010 | 2026-12-24 |
| RCW 50A.45.025, Paid Leave interest and waiver | https://app.leg.wa.gov/RCW/default.aspx?cite=50A.45.025 | 2026-12-24 |
| WAC 192-550-010, Paid Leave late report penalties and five-year count | https://app.leg.wa.gov/WAC/default.aspx?cite=192-550-010 | 2026-12-24 |
| WAC 192-550-041, Paid Leave penalty waivers | https://app.leg.wa.gov/WAC/default.aspx?cite=192-550-041 | 2026-12-24 |
| WAC 192-930-015 to 192-930-035, WA Cares penalties, interest and waivers from January 1, 2027 | https://app.leg.wa.gov/WAC/default.aspx?cite=192-930&full=true | 2026-12-24 |
| WAC 192-540-050, joint report due dates and weekends | https://app.leg.wa.gov/WAC/default.aspx?cite=192-540-050 | 2026-12-24 |
| WAC 192-910-005, Paid Leave reporting rules that apply to WA Cares | https://app.leg.wa.gov/WAC/default.aspx?cite=192-910-005 | 2026-12-24 |
| RCW 50.04.160, domestic service test | https://app.leg.wa.gov/RCW/default.aspx?cite=50.04.160 | 2026-12-24 |
| RCW 50.29.025, rate classes, social rate shares and delinquent rates | https://app.leg.wa.gov/RCW/default.aspx?cite=50.29.025 | 2026-12-24 |
| RCW 50.24.014, administration fund rates | https://app.leg.wa.gov/RCW/default.aspx?cite=50.24.014 | 2026-12-24 |
| ESD trust fund forecast, March 2026, flat social rate for 2026 | https://esd.wa.gov/media/pdf/4727/202603-ui-trust-fund-reportpdf/download?inline= | 2026-12-24 |
| WAC 192-320-036, September 30 test for delinquent rates | https://app.leg.wa.gov/WAC/default.aspx?cite=192-320-036 | 2026-12-24 |
| L&I quarterly reports, channels and dates | https://lni.wa.gov/insurance/quarterly-reports/file-quarterly-reports/ | 2026-12-22 |

Not yet confirmed: ESD's complete delinquent and deferred tables, a program rule on weekend dates for electronic premium payments, L&I risk-class amounts and transition details beyond the published 2027 schedule. Do not rely on the older https://paidleave.wa.gov/updates/ pointer to calculate premiums. Use the dated employer briefing above for the 2027 calculation.
