---
name: la-income-tax
description: "Louisiana 2026 resident wage and sole-proprietor income tax: federal AGI modifications, flat 3%, final indexed deductions, retirement exemption, IT-540 and estimates. Load us-tax-workflow-base first."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/la-income-tax"
  jurisdiction: "US-LA"
  tax_year: "2026"
  last_updated: "2026-12-19"
---

# Louisiana individual income tax, 2026

> **Built from the law. Not yet approved.** Written by Codex; this version has not been reviewed by an accountant. General reference only. Under Circular 230 section 10.37, apply the cited authorities to the actual facts and obtain qualified professional review before filing or acting.

**Answer first:** Louisiana taxes resident wages and business income at 3% of state taxable income. The final 2026 standard deduction is $12,838 for single/MFS and $25,676 for MFJ/HOH/qualifying surviving spouse. Check actual withholding independently. [R.S.47:32](https://www.legis.la.gov/legis/Law.aspx?d=101946); [RIB26-019](https://dam.ldr.la.gov/lawspolicies/RIB%2026-019.pdf).

## Scope

Full-year Louisiana residents with wages, sole-proprietor or disregarded single-member LLC income, rents, gains, interest or retirement income. Use IT-540; nonresident and part-year choice/IT-540B, complex K-1 adjustments and incentive-credit work require separate review. Corporate and payroll owners are `la-corporate-tax` and `la-payroll`. Federal inputs belong to `us-schedule-c-and-se-computation`, `us-self-employed-health-insurance`, `us-self-employed-retirement` and `us-qbi-deduction`; load those rather than restating federal amounts.

## Ask the client first

1. Full-year domicile, move dates, other-state workdays and returns; is a resident return appropriate?
2. Federal filing status, completed federal AGI and income by wages, Schedule C, rents, K-1, gains, interest and retirement; ages and plan names?
3. Other-state municipal bonds and acquisition dates, U.S. obligations, Social Security and state-exempt retirement amounts already included in AGI?
4. Federal itemization and medical deduction, state depreciation elections/schedules, active-duty orders and days outside Louisiana, other state adjustments and credit evidence?
5. Withholding, estimated payments, prior-year tax, other-state income taxes and any extension or IRS adjustment?

## The method, step by step

1. **Choose the return.** A resident required to file federally reports all income on [IT-540](https://revenue.louisiana.gov/individuals/general-resources/individual-income-tax/), including other-state income. File to claim a refund or credit of excess withholding or estimates even without a federal filing requirement. Temporary absence does not automatically change domicile. Use the same filing status as the federal return under [R.S. 47:294](https://legis.la.gov/Legis/Law.aspx?d=101761).
2. **Reconcile income.** Start with federal adjusted gross income. Reconcile wages, Schedule C, rents, gains, interest and dividends. Check federal insurance, retirement, home-office and QBI work separately to avoid duplicating deductions. Do not insert a deduction for federal income tax paid. Check the [other-state bond rule](https://www.legis.la.gov/legis/Law.aspx?d=101760) by title date. Include covered interest after January 1, 1980 and exclude it before that date. Resolve title passing on that exact date separately because paragraphs (9)(a) and (c) differ.
3. **Identify exemptions.** Remove amounts included in the starting figure only when supported. The [2025 Schedule E](https://dam.ldr.la.gov/taxforms/IT540WEB-BC-2025-F.pdf) lists US government interest and dividends, qualifying state and federal pensions, taxable Social Security and other retirement benefits. Verify the return-year exclusion, including for railroad retirement, before using an adjustment. For each recipient age 65 or older apply the [indexed pension and annuity exemption](https://www.legis.la.gov/legis/Law.aspx?d=102133) to otherwise taxable qualifying income only. Test disability separately.
4. **Deduct the indexed amount and eligible medical excess.** Prior additional exemptions for dependents, blindness and older taxpayers were repealed. If the taxpayer itemized federally, apply [R.S. 47:293(3)](https://www.legis.la.gov/legis/Law.aspx?d=101760) to the amount by which the medical deduction actually used under federal limits exceeds the applicable federal standard deduction. Do not subtract general itemized expenses.
5. **Calculate and reconcile.** Floor adjusted income less exemptions, the state deduction and qualifying medical excess at zero. Apply 3% and reconcile substantiated credits by priority, then payments. For an [other-state credit](https://revenue.louisiana.gov/individuals/general-resources/individual-income-tax/) check Schedule C, inclusion of the same income and net liability paid to the other state. Obtain its return and payment proof. Refer the detailed limits.

### Rates, bands and thresholds

| 2026 item | Amount or rule | Authority |
| --- | --- | --- |
| Individual rate | 3% | [R.S.47:32](https://www.legis.la.gov/legis/Law.aspx?d=101946) |
| Standard deduction single/MFS | $12,838 | [RIB26-019](https://dam.ldr.la.gov/lawspolicies/RIB%2026-019.pdf) |
| Standard deduction MFJ/HOH/qualifying surviving spouse | $25,676 | [RIB26-019](https://dam.ldr.la.gov/lawspolicies/RIB%2026-019.pdf) |
| Age-65 annual retirement exemption | Up to $12,324 per eligible recipient, limited to qualifying income | [RIB26-019](https://dam.ldr.la.gov/lawspolicies/RIB%2026-019.pdf); [R.S.47:44.1](https://www.legis.la.gov/legis/Law.aspx?d=102133) |
| Individual estimates trigger | Expected tax after credits/withholding exceeds $1,000; joint declaration exceeds $2,000 | [IT-540ESi2026 p.1](https://dam.ldr.la.gov/taxforms/IT540ESi-2026.pdf) |

### Boundary table

| Fact | Treatment or stopping point |
| --- | --- |
| Military wages | For tax years starting in 2023 or later, the service member and military spouse may each choose the residence or domicile of either spouse or the service member’s permanent duty station. Check the [Louisiana election for military pay](https://revenue.louisiana.gov/individuals/general-resources/individual-income-tax/) first and review other Louisiana income separately. For a resident on continuous full-time U.S. armed forces active duty lasting or expected to last at least 120 consecutive days, exclude qualifying armed forces compensation included for services outside Louisiana. [R.S. 47:293(9)(e)](https://www.legis.la.gov/legis/Law.aspx?d=101760) caps this at $50,000 for years starting in 2022 or later. The general page’s $30,000 applies to years starting in 2003–2021. |
| State bonus depreciation | RIB25-012 describes Louisiana full-expensing elections and the ban on duplicate federal deductions. Reconcile state asset basis and no duplicate deduction; fixed-date definitions and final 2026 federal conformity require specialist review. [RIB25-012 pp.2-3](https://dam.ldr.la.gov/lawspolicies/RIB-25-012-Louisiana-Individual-Income-Tax-Reform-1.pdf). |
| Federal home office, insurance and retirement contributions | Bring the completed federal result through AGI and test Louisiana modifications; federal computation remains with the federal Guides. |
| K-1, PTE election, purchased or industry credits | Reconcile entity-level exclusions/owner schedules; do not simply deduct the state tax as federal income tax. Refer the election, historic rehabilitation, motion-picture and enterprise-zone credit computations. |
| Nonresident or part-year | Review [IT-540B](https://revenue.louisiana.gov/individuals/general-resources/individual-income-tax/) including the all-source denominator. Confirm any part-year return choice independently. |
| Prior tax year | The 2025-2026 filing cycle has $12,500/$25,000 standard deductions and $12,000 retirement exemption; do not use those amounts on a 2026 estimate or final return. [RIB26-019 comparison table](https://dam.ldr.la.gov/lawspolicies/RIB%2026-019.pdf). |

## Worked cases

### Wage earner: final deduction and withholding are different inputs

A single full-year resident has $60,000 federal AGI consisting only of wages, no adjustments or credits, and $1,500 Louisiana withholding. 2026 taxable income is $47,162; gross tax is $1,414.86 before whole-dollar return rounding, leaving $85.14 overpayment in this illustration. The deduction is the final indexed $12,838, not an estimate from the withholding tables.

```oa-check
name: LA resident wage tax 2026
inputs:
  agi: 60000
  withholding: 1500
steps:
  - taxable: max(0, agi - 12838)
  - gross_tax: taxable * 0.03
  - overpayment: withholding - gross_tax
expected:
  taxable: 47162
  gross_tax: 1414.86
  overpayment: 85.14
```

### Retirement exemption belongs to the eligible recipient

A single resident age 67 has $50,000 federal AGI, including $10,000 federally taxable Social Security and $20,000 otherwise taxable qualifying pension income. Assume the Social Security exclusion is independently established for this recipient. No separately exempt pension, other adjustment or credit applies. Exclude $10,000 and $12,324, then subtract $12,838; taxable income is $14,838 and tax $445.14 before return rounding. A younger recipient cannot use the age-65 exemption merely because a spouse qualifies.

```oa-check
name: LA age 65 retirement limit 2026
inputs:
  agi: 50000
  social_security: 10000
  pension: 20000
steps:
  - exempt_pension: min(pension, 12324)
  - taxable: max(0, agi - social_security - exempt_pension - 12838)
  - tax: taxable * 0.03
expected:
  exempt_pension: 12324
  taxable: 14838
  tax: 445.14
```

## When to refuse or refer

Refer disputed domicile, IT-540B sourcing, K-1/PTE adjustments, entity credits, state/federal asset-basis differences or recent federal-law conformity that has not been researched. Do not invent a federal-tax-paid deduction, final return line number or inflation amount. The published 2026 indexed values above resolve the former inflation gap; other Sources gaps remain filing gates.

## Filing and payment

The [ordinary annual deadline](https://revenue.louisiana.gov/individuals/general-resources/individual-income-tax/) for a calendar-year return and payment is May 15 of the following year. Fiscal filers file and pay by the 15th day of the fifth month after year-end. May 15, 2027 falls on Saturday. Plan to file and pay before that weekend pending confirmation of the adjusted deadline. For periods beginning on or after January 1, 2022 an automatic six-month filing extension needs no application. Payment remains due on the original deadline. Late payment can attract interest and penalties from the original deadline.

For [2026 estimates](https://dam.ldr.la.gov/taxforms/IT540ESi-2026.pdf) mail IT-540ES with a check or money order postmarked by the due date, or pay electronically via LaTAP without a voucher. A married couple generally declares jointly unless filing separately on different tax years. After a joint declaration, separate filers can assign payments to either spouse or divide them. Pay in full with the first declaration or in equal parts. For a calendar year, if first liable by April 15, June 15, September 15, 2026 or January 15, 2027 respectively, use four, three, two or one remaining payments on those dates. Fiscal filers use the 15th day of months four, six and nine and of the month after year-end. A weekend or legal holiday moves an estimated payment to the next business day. When estimates change, revise at the next due date. Subtract applied overpayments and estimates already paid once and divide the balance among the remaining installments.

For calendar 2026, with at least two-thirds of gross income from farming or fishing, one full payment by January 15, 2027 suffices. Filing and paying in full by March 1, 2027 instead removes the estimate requirement for that group. Separately, filing and paying in full by January 31, 2027 meets the January 15 declaration or amendment exception. January 31 falls on Sunday. File and pay beforehand unless an adjusted exception date is confirmed. Earlier missed payments can still attract penalties.

Use the [September 28 bulletin](https://dam.ldr.la.gov/lawspolicies/RIB%2026-019.pdf) for final 2026 indexing. The worksheet’s preliminary $12,875 and $25,750 differ from the final figures by $37 and $74 respectively. The worksheet labels lines 2, 6 and 7 as 2025. Adjust exemptions and credits for 2026. Line 9 includes withholding and the credit carried from 2025, rounded to the nearest dollar. For installments use line 11’s schedule. The general voucher instruction cites the full line 10 amount, so resolve any conflict before paying. For tax year 2027 obtain new indexed amounts for both the [deduction](https://legis.la.gov/Legis/Law.aspx?d=101761) and [retirement exemption](https://www.legis.la.gov/legis/Law.aspx?d=102133).

### 2025 return filed in 2026

On the [2025 IT-540](https://dam.ldr.la.gov/taxforms/IT540WEB-BC-2025-F.pdf) enter federal AGI or Schedule E adjusted AGI on line 7 (enter zero for negative federal AGI), state deduction on 8, eligible medical calculation on 9A–9D, taxable income on 10 and tax rounded to whole dollars on 11. Line 12 takes priority 1 credits. Lines 27–30 cover withholding, prior credit, estimates and extension payments. Confirm the final 2026 lines before filing.

## Completion checklist

Confirm resident status and federal owners, reconcile AGI and each adjustment, apply final 2026 amounts by recipient/status, attach credit and state-basis support, reconcile payments, and obtain review of every unresolved filing issue. Save the official source and computation with the return.

## Sources

| Source and scope | URL | Read on |
| --- | --- | --- |
| Read for R.S. 47:32 individual rate | https://www.legis.la.gov/legis/Law.aspx?d=101946 | 2026-12-19 |
| Read for R.S. 47:293 resident income, bond boundary, medical excess and active duty | https://www.legis.la.gov/legis/Law.aspx?d=101760 | 2026-12-19 |
| Read for R.S. 47:294 filing status and prior standard deductions | https://legis.la.gov/Legis/Law.aspx?d=101761 | 2026-12-19 |
| Read for RIB 26-019 final indexed 2026 amounts and 2025 comparison | https://dam.ldr.la.gov/lawspolicies/RIB%2026-019.pdf | 2026-12-19 |
| Read for R.S. 47:44.1 retirement exemption and annual indexing | https://www.legis.la.gov/legis/Law.aspx?d=102133 | 2026-12-19 |
| Read for RIB 25-012 reform, expensing and withholding | https://dam.ldr.la.gov/lawspolicies/RIB-25-012-Louisiana-Individual-Income-Tax-Reform-1.pdf | 2026-12-19 |
| Read for 2026 IT-540ES instructions and preliminary worksheet | https://dam.ldr.la.gov/taxforms/IT540ESi-2026.pdf | 2026-12-19 |
| Read for 2025 IT-540 lines and Schedule E | https://dam.ldr.la.gov/taxforms/IT540WEB-BC-2025-F.pdf | 2026-12-19 |
| Read for LDR resident filing, other-state credit, extension and payment | https://revenue.louisiana.gov/individuals/general-resources/individual-income-tax/ | 2026-12-19 |

Not yet confirmed: final 2026 forms, adjustment codes and rounding, railroad and Social Security eligibility for a particular recipient, adjusted annual filing date, depreciation recapture, conformity and specific credit limits. Keep these out of filing calculations until verified.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-19. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `la-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/la-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
