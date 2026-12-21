---
name: nv-payroll
description: "Nevada payroll and unemployment insurance, tax year 2026 and 2027 wage base and filing dates: applicability, state computations, exceptions, registration, returns, payment and source-backed worked cases."
jurisdiction: US-NV
category: payroll
domain: tax
tax_year: 2026
tier: 2
last_updated: 2026-12-21
version: "1.0"
type: situation-rules
---

# Nevada payroll and unemployment insurance, 2026 and the 2027 wage base

## Scope

Use this Guide for ordinary Nevada employers paying unemployment insurance (UI) and Career Enhancement Program (CEP) contributions. These are employer costs. Nevada has no state individual income tax to withhold. Check federal payroll in `us-form-941-940-payroll` and check other states separately. [Employer financing](https://detr.nv.gov/Page/UI_Information_for_Employers) · [Nevada Taxation](https://tax.nv.gov/about-nevada-department-of-taxation/income-tax-in-nevada/)

**Circular 230 §10.37 disclosure:** This skill supplies general state-tax working papers from the sources below. It is not a professional approval. A qualified tax professional must review the facts, assumptions and outputs before filing.

## Ask the client first

1. FEIN, legal entity, start/acquisition date, ESD account and liability notice?
2. Employees, officers/owners, contractors and Nevada/multistate work locations?
3. Gross wages/tips, employee calendar-year wage history and recognized predecessor wages?
4. UI/CEP rate notice for the year the wages were paid and prior filings/payments?
5. Household, agricultural, nonprofit, government or other special coverage?
6. No-payroll/closure dates and separate Department MBT registration?

## The method, step by step

1. **Register.** For ordinary covered employment, liability generally begins when wages paid in a calendar quarter reach $225. Register with the Employment Security Division (ESD) within 30 days of becoming subject. Use Nevada Unemployment Insurance Employer Self-Service (NUI ESS). Keep the Notice of Liability with the start date, account number and UI and CEP rates. [ESD coverage](https://detr.nv.gov/Page/UI_Information_for_Employers) · [Handbook, Registration and Employer Self Service](https://detr.nv.gov/content/media/Employer_Handbook_Published_9_2023.pdf)
2. **Check coverage.** A contract or a 1099 label alone cannot settle worker status. Unless specifically excluded, apply Nevada’s full ABC test and refer disputed cases. For work in several states, check localization first. Work elsewhere that is only temporary or incidental can still leave all wages reportable in Nevada. Otherwise check the base of operations, then direction and control if there is no base. With neither, check Nevada residence and some work in Nevada. Refer before assigning wages if the facts cross states. [ESD classification](https://detr.nv.gov/Page/UI_Tax) · [Handbook, Reporting Employees Who Work in Other States](https://detr.nv.gov/content/media/Employer_Handbook_Published_9_2023.pdf)
3. **Apply the cap per worker.** Use the base and rate for the calendar year in which the wages were paid. For example, the Q4 2026 report due February 1, 2027 uses the 2026 base and assigned rates. Subtract the worker’s earlier covered wages paid by this employer in that same year, stopping at zero. Tax the lesser of the remaining base and current covered wages. Report gross wages even above the cap. Include reported tips in the gross amount and list them separately. [Wage calculation](https://detr.nv.gov/Page/NUI_View_Quarterly_Reporting_Info)
4. **Use the assigned rate.** Download the 2026 notice under View Tax Rates in ESS. Check the notice for the applicable year before calculating. Do not select a rate from the range or assume the 2026 assignment continues into 2027. [December bulletin, p. 2](https://detr.nv.gov/content/media/Contributions_Newsletter_December_2025.pdf) · [Calculation of taxes](https://detr.nv.gov/Page/NUI_View_Quarterly_Reporting_Info)
5. **Keep Modified Business Tax (MBT) separate.** ESD registration automatically registers the business for MBT with Taxation. Check filing exceptions and use the separate MBT account. MBT gross wages have no UI cap. Compute MBT and the Commerce Tax credit in `nv-commerce-and-mbt`. [MBT FAQ](https://tax.nv.gov/faqs/modified-business-tax-faqs/) · [General business return](https://tax.nv.gov/wp-content/uploads/2025/12/TAX-F003-MBT-Return-General-Business.pdf)

### Rates, bases and dates

| Item | Amount or rule | Official source |
| --- | --- | --- |
| Annual UI wage base per employee | $41,800 in 2025 and $43,700 in 2026 | [ESD wage table](https://detr.nv.gov/Page/NUI_View_Quarterly_Reporting_Info) |
| Annual UI wage base from 1 January 2027 | $45,400 for 2027 | [ESD effective date](https://detr.nv.gov/Page/UI_Tax) |
| New employer, 2026 | 2.95% UI plus 0.05% CEP gives 3.00% | [ESD rates](https://detr.nv.gov/Page/UI_Information_for_Employers) |
| Experience rated, 2026 | 0.25% to 5.4% UI. Add 0.05% CEP except at 5.4%, where no CEP applies. | [ESD calculation](https://detr.nv.gov/Page/NUI_View_Quarterly_Reporting_Info) |
| Ordinary registration | $225 in a calendar quarter, within 30 days of becoming subject | [Handbook, Registration](https://detr.nv.gov/content/media/Employer_Handbook_Published_9_2023.pdf) |
| 2026 quarterly reports and payments, Q1 through Q4 | April 30, July 31 and November 2, 2026, then February 1, 2027 | [ESD calendar](https://detr.nv.gov/Page/NUI_View_Quarterly_Reporting_Info) |
| 2027 quarterly reports and payments, Q1 through Q4 | April 30, August 2 and November 1, 2027, then January 31, 2028 | [ESD calendar](https://detr.nv.gov/Page/NUI_View_Quarterly_Reporting_Info) |

## Worked cases

**Case 1:** A new employer pays a worker $5,000 after paying that worker $42,000 earlier in 2026. Only $1,700 of the second payment is taxable. UI of $50.15 and CEP of $0.85 total $51. Report all $5,000 gross wages. [Base and rates](https://detr.nv.gov/Page/NUI_View_Quarterly_Reporting_Info)

```oa-check
name: NV new employer remaining cap
inputs:
  prior: 42000
  current: 5000
steps:
- taxable: min(current, max(43700 - prior, 0))
- ui: taxable * 0.0295
- cep: taxable * 0.0005
- total: ui + cep
expected:
  taxable: 1700
  ui: 50.15
  cep: 0.85
  total: 51
```

**Case 2:** In 2026, at $10,000 taxable wages, a 5.4% assigned employer owes $540 UI and no CEP. A new employer instead owes $295 UI plus $5 CEP, totaling $300. The lower amount cannot be selected unless the rate notice assigns it. [Rate exception](https://detr.nv.gov/Page/NUI_View_Quarterly_Reporting_Info)

```oa-check
name: NV maximum UI CEP decision
inputs:
  wages: 10000
steps:
- maximum_ui: wages * 0.054
- maximum_cep: wages * 0
- new_ui: wages * 0.0295
- new_cep: wages * 0.0005
- new_total: new_ui + new_cep
expected:
  maximum_ui: 540
  maximum_cep: 0
  new_ui: 295
  new_cep: 5
  new_total: 300
```

## When to refuse or refer

Check employee status, domestic, agricultural, nonprofit and government coverage, contested rates and multistate work with a partner accountant. The successor must report a merger or acquisition. Use ESS and confirm the treatment of predecessor wages and experience with ESD before carrying either over. [Successor reporting](https://detr.nv.gov/content/media/Contributions_Newsletter_December_2025.pdf) · [Experience transfers](https://detr.nv.gov/Page/UI_Information_for_Employers)

## Filing and payment

File Contribution and Wage Reports in ESS for every registered quarter, even without payroll. Use another filing method only with a formally approved waiver. ESD generally must receive the report and payment by the last day of the month after quarter end. If that day is a weekend or legal holiday, use the next day that is neither. [Reporting rules](https://detr.nv.gov/Page/NUI_View_Quarterly_Reporting_Info) · [Waiver, p. 3](https://detr.nv.gov/content/media/Contributions_Newsletter_December_2025.pdf)

At $10,000 or more in quarterly tax due, pay electronically by ACH credit or debit. Agents and submitters filing for several employers apply the $10,000 threshold to aggregate contributions. Save confirmations and reconcile wages, rates and tax by worker. [Electronic payments](https://detr.nv.gov/Page/Electronic_Payment_System)

On closing or selling, report closure through NUI or contact ESD. Report payroll through the sale or closure date, then stop unless payroll resumes. ESD alerts Taxation to close the MBT account. Complete any required MBT returns through closure. [Closure instructions, p. 2](https://detr.nv.gov/content/media/Contributions_Newsletter_December_2025.pdf) · [MBT return](https://tax.nv.gov/wp-content/uploads/2025/12/TAX-F003-MBT-Return-General-Business.pdf)

## Sources

| Source and reading scope | URL | Read on |
| --- | --- | --- |
| ESD quarterly reporting, rates, tips, bases and calendar | https://detr.nv.gov/Page/NUI_View_Quarterly_Reporting_Info | 2026-12-21 |
| ESD UI tax, classification and 2027 effective date | https://detr.nv.gov/Page/UI_Tax | 2026-12-21 |
| ESD coverage and 2026 rates | https://detr.nv.gov/Page/UI_Information_for_Employers | 2026-12-21 |
| ESD handbook, registration, localization and ESS | https://detr.nv.gov/content/media/Employer_Handbook_Published_9_2023.pdf | 2026-12-21 |
| ESD December 2025 newsletter, notices, closure and waiver | https://detr.nv.gov/content/media/Contributions_Newsletter_December_2025.pdf | 2026-12-21 |
| ESD payment methods and aggregation | https://detr.nv.gov/Page/Electronic_Payment_System | 2026-12-21 |
| Taxation, individual income tax | https://tax.nv.gov/about-nevada-department-of-taxation/income-tax-in-nevada/ | 2026-11-27 |
| Taxation, MBT registration and gross wages | https://tax.nv.gov/faqs/modified-business-tax-faqs/ | 2026-12-19 |
| Taxation, MBT filing scope and closure | https://tax.nv.gov/wp-content/uploads/2025/12/TAX-F003-MBT-Return-General-Business.pdf | 2026-12-19 |

Not yet confirmed: any employer’s individual rate without its notice, special coverage and successor treatment without the facts, and disputed penalties or interest without current ESD assessment instructions.
