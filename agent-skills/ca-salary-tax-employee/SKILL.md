---
name: ca-salary-tax-employee
description: "How California taxes an employee's salary or wages in tax year 2026, from the employee's side. What comes out of a California paycheck (California personal income tax withholding and State Disability Insurance, alongside federal income tax and FICA), how wages become California taxable income (W-2 box 16, the standard deduction, the 1% to 12.3% brackets, exemption credits), the 1.3% SDI on all wages with no cap, the 1% Behavioral Health Services Tax (formerly the Mental Health Services Tax) on taxable income over $1 million, why pre-tax 401(k) deferrals cut California income tax but not SDI, why HSA contributions are taxed by California, DE 4 and bonus withholding at 10.23%, and what happens when withholding does not match the tax. Trigger on \"how is my salary taxed in California\", \"California income tax brackets\", \"SDI tax\", \"mental health tax\", \"Behavioral Health Services Tax\", \"California paycheck taxes\", \"bonus tax California\", \"DE 4\", \"401k California tax\"."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ca-salary-tax-employee"
  jurisdiction: "US-CA"
  tax_year: "2026"
  last_updated: "2026-12-03"
  reviewed_by: "Raz Gasparyan"
---

# How California taxes a salary (tax year 2026)

> **Source-cited, accountant-approved.** Built from the EDD's 2026 California Employer's Guide (DE 44), Information Sheet DE 231TP (Types of Payments) and the DE 4, the FTB's 2026 California Tax Rate Schedules, the FTB Tax News of October 2026 (2026 indexing) and the 2025 Schedule CA (540) instructions, read on 2026-12-03. Reviewed and approved by Raz Gasparyan on 2026-12-03.

**Answer first.** A California employee's pay carries two California charges. **Personal income tax (PIT):** the employer withholds it from each paycheck under the EDD tables and the employee's DE 4, and the final tax is settled on Form 540 at nine rates from **1% to 12.3%**, after a 2026 standard deduction of **$5,900** (single) or **$11,800** (joint or head of household) and a **$158** personal exemption credit ($316 joint). A further **1% Behavioral Health Services Tax** (still widely called the "mental health tax") applies to taxable income over **$1,000,000**, the same threshold for every filing status. **State Disability Insurance (SDI):** **1.3%** of all SDI-subject wages in 2026, with **no wage cap**, withheld by the employer and not refunded on the return. Pre-tax 401(k) deferrals lower California taxable wages but are still subject to SDI; HSA contributions through payroll are taxed by California even though they are not federally. Federal income tax and FICA come out too, and are covered in the federal skills.

## Scope and who this is for

For an employee (or the adviser answering them) who wants to know how California taxes their wages: what is withheld, how the year's tax is figured, and why the two can differ. A full-year California resident is the main case; a nonresident is taxed only on wages for work done in California.

Out of scope, and where it lives:

- The one home for California's 2026 figures (brackets for every filing status, exemption credits, phase-outs): `ca-income-tax`. This skill uses them in its cases and links there.
- The employer's payroll mechanics (withholding tables, Method A and B, DE 9 and DE 9C, UI and ETT): `ca-payroll`.
- The full Form 540 method and other income: `ca-540-individual-return`. Credits beyond the exemption credits: `ca-personal-credits`. Estimated tax for those with other income: `ca-estimated-tax-540es`.
- Nonresidents and movers (which wages are California-source, Form 540NR): `ca-residency-leaving-california`.
- Federal income tax, Social Security and Medicare on the same wages: [us-form-1040-individual-return](../../federal/us-form-1040-individual-return.md) and [us-form-941-940-payroll](../../federal/us-form-941-940-payroll.md). Equity pay (RSUs, options): `us-equity-compensation-restricted-stock-units-and`.

This Guide provides information and computations for professional review before filing. For any federal point that touches it, [Circular 230 §10.37](https://www.ecfr.gov/current/title-31/subtitle-A/part-10/subpart-B/section-10.37) requires the advice to rest on the client's actual facts and documents; do not assume a return will escape examination.

## Ask the client first

1. **Residence:** a California resident all of 2026, part of the year, or a nonresident who works in California some days?
2. **Filing status** and dependents for 2026.
3. **Pay:** salary, bonuses, commissions, stock vesting, and whether any was paid by more than one employer.
4. **Pre-tax deductions on the pay stub:** 401(k) or 403(b) (traditional or Roth), HSA, health premiums through a cafeteria plan, commuter benefits.
5. **The latest pay stub and last year's W-2:** box 1 (federal wages), box 16 (state wages), box 17 (state income tax), and the SDI line (box 14 on many W-2s).
6. **DE 4 on file:** filing status and allowances claimed, any extra amount withheld, or whether the employee never gave one.
7. **Other income or large deductions** (rental, investment, itemized deductions) that would make withholding fall short.

## The method, step by step

### Rates, bands and thresholds

| Item | 2026 figure and conditions | Official source |
|---|---|---|
| SDI withholding rate | 1.3% (0.013) of SDI-subject wages, covering disability insurance and paid family leave. No taxable wage limit or maximum withholding since January 1, 2024. Employee-paid; the employer withholds it. Employer figures and history: `ca-payroll` | [DE 44 (2026), inside front cover](https://edd.ca.gov/siteassets/files/pdf_pub_ctr/de44.pdf#page=2) |
| PIT rates, single or married/RDP filing separately (Schedule X) | 1%, 2%, 4%, 6%, 8%, 9.3%, 10.3%, 11.3%, 12.3%; the 9.3% band runs from $75,197 to $384,109 ($3,310.88 plus 9.3% of the excess over $75,197); 12.3% above $768,213. Use the schedules only when taxable income is over $100,000; at $100,000 or less use the tax table. Every filing status: `ca-income-tax` | [2026 California Tax Rate Schedules](https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf) |
| Standard deduction | $5,900 single or married/RDP filing separately; $11,800 joint, surviving spouse or head of household | [FTB Tax News, October 2026, 2026 Indexing](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html) |
| Personal exemption credit | $158 single, separate or head of household; $316 joint or surviving spouse. Shrinks at high incomes (levels in `ca-income-tax`) | [FTB Tax News, October 2026](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html) |
| Behavioral Health Services Tax | 1% of taxable income over $1,000,000. The 540-ES worksheet uses one $1,000,000 threshold for every filing status and adds the tax after the credit lines; the statute (R&TC 17043) is cited in `ca-income-tax` | [2026 Form 540-ES instructions](https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.pdf) |
| PIT withholding on a bonus, or a stock option that is wages subject to PIT withholding, paid separately from regular wages (flat option) | 10.23%, with no allowances. Payroll mechanics: `ca-payroll` | [DE 44 (2026), printed p.18](https://edd.ca.gov/siteassets/files/pdf_pub_ctr/de44.pdf#page=26) |
| PIT withholding on other supplemental wages paid separately (overtime, commissions, sales awards, severance, vacation pay) | 6.6%, with no allowances. Payroll mechanics: `ca-payroll` | [DE 44 (2026), printed p.18](https://edd.ca.gov/siteassets/files/pdf_pub_ctr/de44.pdf#page=26) |

### Step 1: what comes out of each paycheck

| Charge | Who sets it | California or federal | Settled on |
|---|---|---|---|
| California PIT withholding | EDD tables applied to the employee's DE 4 | California (FTB) | Form 540 or 540NR: the W-2 box 17 total is a payment against the year's tax |
| SDI | 1.3% of SDI-subject wages, no cap | California (EDD) | Nothing to settle: it is not refunded or credited on Form 540 |
| Federal income tax withholding | IRS tables and the federal Form W-4 | Federal | Form 1040 |
| Social Security and Medicare (FICA) | Federal law | Federal | Form 1040 (the additional Medicare tax, and any excess Social Security withheld by two or more employers, are reconciled there) |

California does not use the federal Form W-4 for PIT. Since 2020 the employee files a DE 4; if the employee files no DE 4, the employer may keep using an existing withholding certificate on file, and with none it withholds as single with zero allowances (see `ca-payroll`). An employee may claim exemption from California withholding only if they owed no federal or state income tax last year and expect to owe none this year; the exemption is valid only for the calendar year in which it is filed, and a new DE 4 claiming exempt is due by February 15 to keep it. A military spouse claims a separate exemption on DE 4 line 4.

### Step 2: which pay is taxed by which charge

The EDD separates **SDI-subject wages** from **PIT wages**. They are usually the same; the common differences:

| Pay or deduction | SDI (1.3%) | California PIT |
|---|---|---|
| Salary, bonuses, commissions, overtime | Subject | Taxed |
| Employee pre-tax deferral to a 401(k) (or SIMPLE IRA) | **Subject** (401(k): unless the benefit is under an IRC 125 cafeteria plan) | **Not taxed** while deferred: not in box 16 |
| Roth 401(k) contribution | Subject | Taxed now (already in wages) |
| HSA contribution through payroll, inside or outside a cafeteria plan | Subject | **Taxed**: California does not recognize HSAs |

Sources: DE 44 printed p.14 ("Employee salary reduction contributions to a qualified retirement or pension plan are generally included as subject wages but are not reportable as PIT wages"); DE 231TP, Retirement and Pension Plans B, F and H and Health Savings Accounts A and B; 2025 Schedule CA (540) instructions (employer HSA contributions from W-2 box 12 code W added back on line 1h; the federal HSA deduction reversed on line 13).

### Step 3: from wages to California tax on Form 540

1. Start from California wages (W-2 box 16; Form 540 uses federal AGI adjusted on Schedule CA (540), which adds back HSA contributions).
2. Subtract the larger of the standard deduction and California itemized deductions: taxable income.
3. Tax on taxable income: the tax table at $100,000 or less, the rate schedules above. Round the schedule result to two decimals, then enter whole dollars.
4. Subtract exemption credits and any other credits (`ca-personal-credits`).
5. Add the 1% Behavioral Health Services Tax on taxable income over $1,000,000 (added after credits, so credits do not reduce it; R&TC 17043 in `ca-income-tax`).
6. Compare with California PIT withheld (all W-2s, box 17) and any estimates: the difference is the balance due or refund. SDI plays no part.

**The brackets are marginal.** Each rate applies only to the slice of taxable income inside its band, so a raise that crosses into a higher band taxes only the part above the line at the higher rate. Withholding on a bonus at 10.23% is not the bonus's final tax: the bonus joins the year's wages and is taxed at whatever bands it falls into.

### Step 4: nonresidents and part-year residents

A nonresident owes California tax only on California-source income, which for an employee means wages for services performed in California; a part-year resident adds all income while resident. Both file Form 540NR, where the tax rate comes from total income and is applied to California income. The day count, allocation and remote-work points are in `ca-residency-leaving-california`.

## Boundary and exception table

| Situation | Treatment |
|---|---|
| Two California employers in 2026 | Each withholds 1.3% SDI on all its wages; with no wage cap there is no excess SDI to recover. Each employer's PIT withholding ignores the other job, so withholding often falls short: claim all allowances on the DE 4 for the highest-paying job and zero on the others, or ask each employer for an extra amount per period |
| Large bonus paid separately | Withholding may be 10.23% flat (or the aggregate method); the actual tax depends on the year's total taxable income. Check whether the year will end with a balance due |
| Taxable income just over $1,000,000 | The 1% applies only to the excess over $1,000,000; on a joint return the threshold is not doubled (one $1,000,000 threshold on the 540-ES worksheet; R&TC 17043 in `ca-income-tax`) |
| Employee pays into an approved Voluntary Plan instead of state SDI | The employer's Voluntary Plan terms apply instead of the 1.3% state rate; see `ca-payroll` |
| Employee claims "exempt" on the DE 4 | Valid only with no federal or state tax liability last year and none expected this year; valid for the calendar year filed, renewed by a new DE 4 by February 15 |
| HSA or other benefit taxed federally differently | Use the California column of Schedule CA (540); box 16 should already include HSA payroll contributions |
| Nonresident working some days in California | Only California-workday wages are California-source; Form 540NR |
| Employee works for a government or exempt employer not covered by SDI | Coverage depends on the employer type; confirm with the pay stub and `ca-payroll` |

### Red flags to raise with the client

- Box 16 lower than box 1 when the employee has HSA payroll contributions (it should normally be higher by the HSA amount).
- No DE 4 ever filed, or one claiming many allowances "to get more each paycheck", on top of a second job or a large bonus.
- An expectation that SDI is capped as before 2024, or that excess SDI will come back on the return.
- Taxable income near $1,000,000 with no estimated payments for the extra 1%.

## Worked cases

Both cases use the 2026 figures above: Schedule X, the $5,900 standard deduction and the $158 exemption credit. Federal tax and FICA are left out.

### Case 1: single employee, $120,000 salary with a 401(k) and an HSA

A single California resident earns a $120,000 salary in 2026, defers $10,000 pre-tax to a 401(k) and puts $3,000 into an HSA through payroll. No other income; standard deduction.

- **California wages (box 16):** $120,000 minus the 401(k) $10,000 = $110,000. The HSA $3,000 stays in (federal box 1 would be $107,000).
- **Taxable income:** $110,000 minus $5,900 = $104,100.
- **Tax (Schedule X, over $100,000):** $3,310.88 plus 9.3% of ($104,100 minus $75,197 = $28,903) = $3,310.88 + $2,687.98 = $5,998.86, entered as $5,999.
- **Less the exemption credit:** $5,999 minus $158 = **$5,841** California income tax.
- **SDI:** 1.3% of all $120,000 (the 401(k) deferral and the HSA are both subject) = **$1,560**.
- **California total on this salary:** $7,401. The Behavioral Health Services Tax does not apply (taxable income is far below $1,000,000).

```oa-check
name: CA single employee 2026, salary 120,000, 401(k) 10,000, HSA 3,000
inputs:
  salary: 120000
  deferral_401k: 10000
  hsa_payroll: 3000
  standard_deduction: 5900
  exemption_credit: 158
  sdi_rate: 0.013
steps:
  - ca_wages: salary - deferral_401k
  - taxable_income: ca_wages - standard_deduction
  - schedule_tax: round(3310.88 + (taxable_income - 75197) * 0.093, 2)
  - line_31_tax: round(schedule_tax, 0)
  - ca_income_tax: line_31_tax - exemption_credit
  - sdi: salary * sdi_rate
  - ca_total: ca_income_tax + sdi
expected:
  ca_wages: 110000
  taxable_income: 104100
  schedule_tax: 5998.86
  line_31_tax: 5999
  ca_income_tax: 5841
  sdi: 1560
  ca_total: 7401
```

### Case 2: pre-tax 401(k) or Roth 401(k)? (decision)

The same employee asks whether to make the $10,000 a Roth 401(k) contribution instead.

- **Pre-tax (Case 1):** California income tax $5,841; SDI $1,560.
- **Roth:** the $10,000 stays in wages. California wages $120,000, taxable income $114,100, tax $3,310.88 plus 9.3% of $38,903 = $6,928.86, entered as $6,929, less $158 = **$6,771**. SDI is still **$1,560**: both kinds of deferral are subject to SDI.
- **What decides it for 2026 California tax:** pre-tax saves **$930** of California income tax this year (9.3% of $10,000, because the whole $10,000 sits inside the 9.3% band). SDI does not change either way. The Roth route trades that $930 for tax-free qualified withdrawals later, and a pre-tax account is taxed by California when withdrawn if the employee is then a California resident. The federal effect is separate and usually larger.

```oa-check
name: CA 2026 pre-tax vs Roth 401(k) deferral of 10,000, single, salary 120,000
inputs:
  salary: 120000
  deferral: 10000
  standard_deduction: 5900
  exemption_credit: 158
  sdi_rate: 0.013
steps:
  - taxable_pretax: salary - deferral - standard_deduction
  - tax_pretax: round(round(3310.88 + (taxable_pretax - 75197) * 0.093, 2), 0) - exemption_credit
  - taxable_roth: salary - standard_deduction
  - tax_roth: round(round(3310.88 + (taxable_roth - 75197) * 0.093, 2), 0) - exemption_credit
  - ca_tax_saved_pretax: tax_roth - tax_pretax
  - sdi_pretax: salary * sdi_rate
  - sdi_roth: salary * sdi_rate
  - sdi_difference: sdi_roth - sdi_pretax
expected:
  taxable_pretax: 104100
  tax_pretax: 5841
  taxable_roth: 114100
  tax_roth: 6771
  ca_tax_saved_pretax: 930
  sdi_pretax: 1560
  sdi_roth: 1560
  sdi_difference: 0
```

**The 1% over $1,000,000, for scale:** a single filer with $1,250,000 of taxable income owes the Schedule X tax on all of it plus 1% of $250,000 = $2,500 of Behavioral Health Services Tax, which no credit reduces.

## When to refuse or refer

- Equity compensation (RSUs, ISOs, NSOs, ESPP) and its sourcing across states: refer to `us-equity-compensation-restricted-stock-units-and` and `ca-residency-leaving-california`.
- Wages earned partly abroad, treaty claims, or nonresident aliens.
- Deferred compensation under nonqualified plans, and retirement income of former residents.
- Disputes about whether a worker is an employee or a contractor (`us-worker-classification-w2-vs-1099`).
- SDI disability or paid family leave claims and benefit amounts: the EDD, not a tax question.
- Military pay and spouses, and tribal members working on tribal land.

## Filing and payment

1. **During the year:** check the pay stub for California PIT and SDI; give the employer a new DE 4 (filing status, allowances, extra amount per period) whenever the year's picture changes.
2. **January 2027:** the W-2 shows box 16 and box 17 for California and, often, SDI in box 14.
3. **By April 15, 2027:** file Form 540 (resident) or 540NR, e-filed through CalFile, MyFTB or tax software, and pay any balance through Web Pay at ftb.ca.gov/pay. An automatic extension to October 15, 2027 extends filing only, not payment (dates and penalties: `ca-deadlines-penalties-interest`).
4. **If other income will push the year's tax well above withholding:** pay estimates on Form 540-ES (`ca-estimated-tax-540es`) or raise withholding on the DE 4.
5. **After filing:** a refund arrives from the FTB; SDI is never part of it.

## Completion checklist

- [ ] Residence status for 2026 confirmed
- [ ] Box 16 reconciled to salary minus pre-tax retirement deferrals (HSA included)
- [ ] SDI checked at 1.3% of all subject wages, no cap
- [ ] Taxable income, tax from the table or schedules, exemption credits applied
- [ ] Behavioral Health Services Tax added if taxable income exceeds $1,000,000
- [ ] California PIT withheld (all W-2s) compared with the tax; DE 4 or estimates adjusted for next year
- [ ] Federal income tax and FICA handled under the federal skills

## Sources

| Source | URL | Read on |
|---|---|---|
| EDD, 2026 California Employer's Guide (DE 44). Read for the inside-front-cover 2026 rates (SDI 1.3%, no SDI taxable wage limit from January 1, 2024), printed p.14 (subject wages versus PIT wages, retirement salary reductions), printed pp.16 to 17 (DE 4 required, existing certificate or single with zero allowances, exemption valid for the calendar year and renewed by February 15) and printed p.18 (supplemental wages, 10.23% and 6.6%) | https://edd.ca.gov/siteassets/files/pdf_pub_ctr/de44.pdf | 2026-12-03 |
| EDD, Information Sheet: Types of Payments (DE 231TP). Read for Retirement and Pension Plans B (401(k) employee contributions: SDI subject, PIT not), F (SIMPLE IRA), H (Roth: subject to both) and Health Savings Accounts A and B (subject to SDI and PIT) | https://edd.ca.gov/siteassets/files/pdf_pub_ctr/de231tp.pdf | 2026-12-03 |
| EDD, Employee's Withholding Allowance Certificate (DE 4). Read for line 4 (military spouse exemption) and the multiple-jobs instruction to claim all allowances on the highest-paying job and zero on the others | https://edd.ca.gov/siteassets/files/pdf_pub_ctr/de4.pdf | 2026-12-03 |
| FTB, 2026 California Tax Rate Schedules. Read for Schedule X bands, the 12.30% top rate and the over-$100,000 rule | https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf | 2026-12-03 |
| FTB, Tax News October 2026, 2026 Indexing. Read for the 2026 standard deductions ($5,900; $11,800), exemption credits ($158; $316) and the 3.4% CCPI | https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html | 2026-12-03 |
| FTB, 2025 Schedule CA (540) instructions. Read for employer HSA contributions (line 1h, column C) and the HSA deduction (line 13, column B: California does not conform) | https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html | 2026-12-03 |
| FTB, 2026 Form 540-ES instructions. Read for the Behavioral Health Services Tax worksheet (taxable income minus $1,000,000, times 1%, added at line 17 after credits) | https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.pdf | 2026-12-03 |
| FTB, 2025 California 540 Personal Income Tax Booklet. Read for SDI: "All wages are taxable for the purpose of computing SDI worker contributions. As a result, the excess SDI (or VPDI) withheld line has been removed from the personal income tax return" | https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf | 2026-12-03 |

Not yet confirmed: the 2026 Schedule CA (540) and Form 540 instructions were not published on 2026-12-03, so the HSA line references follow the 2025 instructions; DE 231TP is dated revision 1 (6-16) and is the EDD's current sheet; the exemption credit phase-out levels for 2026 are not yet published (see `ca-income-tax`).

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ca-salary-tax-employee` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ca-salary-tax-employee. If neither is available, confirm every figure against the official source pages cited above before relying on it.
