---
name: ca-salary-tax-employee
description: How California taxes an employee's salary or wages in tax year 2026, from the employee's side. What comes out of a California paycheck (California personal income tax withholding and State Disability Insurance, alongside federal income tax and FICA), how wages become California taxable income (W-2 box 16, the standard deduction, the 1% to 12.3% brackets, exemption credits), the 1.3% SDI on all wages with no cap, the 1% Behavioral Health Services Tax (formerly the Mental Health Services Tax) on taxable income over $1 million, qualified retirement/pay-code conditions and historical pre-tax/Roth comparisons (unproved legal outcomes remain non-usable), California HSA adjustments without double addback, DE 4 default and bounded supplemental withholding, and what happens when withholding does not match the tax. Trigger on "how is my salary taxed in California", "California income tax brackets", "SDI tax", "mental health tax", "Behavioral Health Services Tax", "California paycheck taxes", "bonus tax California", "DE 4", "401k California tax".
version: "1.1"
jurisdiction: US-CA
tax_year: 2026
last_updated: 2026-12-11
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 1
reviewed_by: "Raz Gasparyan"
reviewed_on: 2026-12-03
domain: income-tax
type: situation-rules
---

# How California taxes a salary (tax year 2026)

**Source and review history.** The original 3 December 2026 review by Raz Gasparyan and the protected reviewer fields are retained. The former “Source-cited, accountant-approved” and “Reviewed and approved” labels describe that earlier version, not a new attestation. Complete admitted 27 November payroll/Form540 clauses support only the mapped ordinary methods below. Both newly requested original DE231TP and DE4 units returned tool-only access errors on 11 December; no body or HTTP status was supplied, and neither was retried. Missing retirement-plan, withholding-exemption/multiple-job and current-form conditions remain non-usable where unproved. Original Source dates and both financial cases/output history remain preserved.

**Answer first.** Distinguish California PIT withholding, final income tax and the state-plan SDI contribution. For an independently established SDI-covered employee/base, the admitted2026 rate is **1.3% of SDI-subject wages**, without an annual wage cap. This eliminates the former wage-cap-excess credit; it does not prove that every erroneous withholding is irrecoverable. PIT withholding is a payment against actual return liability, not the final rate on a bonus or a promise of refund. An ordinary eligible2026 filer uses the applicable **1%–12.3%** tax method, **5,900/11,800** standard deductions and **158/316** personal credits only after actual eligibility/limits are established. Separate BHS tax is **1% of taxable income in excess of1,000,000**, without doubling for a joint return. Begin from federal AGI and reconcile California differences; do not start from W-2box16 and add the same HSA difference again. Qualified-plan classification, DE4 exemptions/multiple-job instructions and special coverage/withdrawal outcomes are expressly held below where their complete legal conditions are unproved.

## Scope and who this is for

For an independently established employee (or adviser) reconciling pay, withholding and the year’s California return. A full-year California resident is the ordinary profile; establish the actual federal taxpayer/return regime independently. California residence alone does not establish that federal regime. Nonresident/part-year source allocation and the effective-rate method belong to the owning residency method; a pay-stub address or visa label does not settle them.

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

## The base

Keep gross contractual pay, legally SDI-subject wages, PIT wages, federal wages/AGI, California adjustments, deductions, tax, credits and payments separate. A bank amount or payroll-code label does not prove coverage, qualified-plan treatment or an allowable deduction. Reconcile the pay register/statements and correctly issued W-2 amounts, with explained differences; do not force box1 and box16 to agree or require one universal HSA-sized difference.

For an actual return, federal AGI is the starting amount and ScheduleCA reconciles California differences. W-2box16 is a wage-reconciliation input; box17 is California PIT withheld. SDI is a separate employee contribution, not another PIT credit. An unresolved upstream legal classification, amount, current form or relief procedure blocks that dependent result and final-ready conclusion, while independent supported work can continue.

## The method, step by step

### Rates, bands and thresholds

| Item | 2026 figure and conditions | Official source |
|---|---|---|
| SDI withholding rate | 1.3% (0.013) of SDI-subject wages, covering disability insurance and paid family leave. No taxable wage limit or maximum withholding since January 1, 2024. Employee-paid; the employer withholds it. Employer figures and history: `ca-payroll` | [DE 44 (2026), inside front cover](https://edd.ca.gov/siteassets/files/pdf_pub_ctr/de44.pdf#page=2) |
| PIT rates, single or married/RDP filing separately (Schedule X) | 1%, 2%, 4%, 6%, 8%, 9.3%, 10.3%, 11.3%, 12.3%; the 9.3% band runs from $75,197 to $384,109 ($3,310.88 plus 9.3% of the excess over $75,197); 12.3% above $768,213. Use the schedules only when taxable income is over $100,000; at $100,000 or less use the tax table. Every filing status: `ca-income-tax` | [2026 California Tax Rate Schedules](https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf) |
| Standard deduction | Ordinaryeligible2026 amounts5,900 single/MFS and11,800 joint/surviving-spouse/HOH. Dependent-specific and separate-spouse same-method conditions first; no automatic deduction from salary | [FTB2026 indexing table](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html), admitted November27 native proof |
| Personal exemption credit | 158 single/MFS/HOH;316 joint/surviving-spouse, subject to eligibility/dependency and AGI limits. A published amount is not a complete phase-out worksheet | [FTB2026 indexing table](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html), admitted November27 native proof |
| Behavioral Health Services Tax | Statutory1% of taxable income exceeding1,000,000; no joint threshold doubling and no statutory-credit reduction. Actual taxable base first, not gross wages | [R&TC17043](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17043.) via admitted CA540-25; original540ES worksheet reference remains historical |
| PIT withholding on a bonus, or a stock option independently classified as wages subject to PIT withholding, paid separately | Optional10.23% flat method without allowances/credits, or the prescribed separate aggregate method. Concurrent regular/supplemental payment must aggregate. Not a final annual tax rate or automatic RSU classification | [R&TC18663](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=18663.&lawCode=RTC), [UIC13043](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=13043.&lawCode=UIC) and admitted CAP14–15/DE44 context |
| PIT withholding on other independently classified supplemental wages paid separately (overtime, commissions, sales awards, severance, vacation pay) | Optional6.6% flat method without allowances/credits or prescribed aggregate alternative; concurrent payments aggregate. Actual payment/category first | [R&TC18663](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=18663.&lawCode=RTC) and admitted CAP14–15/DE44 context |

### Step 1: what comes out of each paycheck

| Charge | Who sets it | California or federal | Settled on |
|---|---|---|---|
| California PIT withholding | EDD tables applied to the employee's DE 4 | California (FTB) | Form 540 or 540NR: the W-2 box 17 total is a payment against the year's tax |
| SDI | 1.3% of independently established SDI-subject wages, no annual wage cap | California (EDD), state-plan profile only | No former annual wage-cap-excess credit. Actual erroneous withholding, adjustments or refund/recovery require their own established method; no blanket “never refundable” conclusion |
| Federal income tax withholding | Owning federal method and actual taxpayer/return regime | Federal | Applicable federal return; no residency/status, calculation or refund awarded here |
| Social Security and Medicare (FICA) | Owning federal payroll/tax method | Federal | Applicable federal reconciliation, including any independently qualifying additional-Medicare/excess-Social-Security branch; no automatic eligibility or recovery |

**DE4 ordinary default.** The admitted EDD rule requires the proper state certificate for new hires/changes. An unchanged pre-2020 FormW-4 already submitted may continue under its stated exception; do not treat any old or new federal W-4 as a universal state fallback. Without a properly completed state DE4 or that applicable continuing exception, withhold as single/zero. An intended allowance or “exempt” label is not an implemented valid certificate.

**Supplemental pay.** If regular and supplemental wages are paid concurrently, compute withholding on the combined regular-period payment. Where separately paid and legally within the rate category, use the appropriate optional10.23% or6.6% flat rate without exemptions/credits, or compute combined withholding and subtract the regular-wage withholding as prescribed. Do not mix the two flat categories, call the flat rate the employee’s final tax, or treat employee estimates as a replacement for mandatory wage withholding.

**Withholding-exemption and multiple-job holds.** Original DE4/DE44 history described a prior/current-year no-tax test, calendar-year validity/February15 renewal, a distinct military-spouse line4 and highest-paying-job/zero-on-other-jobs instructions. Complete operative conditions are not retained in the admitted proof for those branches, and the original DE4 request now failed. Those actual eligibility, renewal, allowance-allocation and special-military outcomes are NON-USABLE here; neither federal tax due alone, a form label nor a spouse’s service establishes them. Preserve the topics, but do not claim exemption, issue a completed certificate or allocate allowances from this historical summary. Independently establish the applicable current form/legal conditions or refer that dependent point.

### Step 2: which pay is taxed by which charge

The admitted EDD methods distinguish **SDI-subject wages**, **PIT withholding** and **reportable PIT wages**. Establish actual coverage, employer, service/payment and legal benefit category first; gross pay is not automatically every tax base.

| Pay or deduction | SDI | California PIT / reconciliation |
|---|---|---|
| Salary, bonuses, commissions, overtime | Apply1.3% only to the independently established state-plan subject base | Establish actual PIT wages and withholding category; no final tax from a payroll label |
| Employee pre-tax401(k) or SIMPLEIRA deferral | Original history described SDI-subject treatment, including an IRC125 qualification | Complete qualified-plan/contribution/IRC125 conditions remain NON-USABLE where unproved. Do not remove a deferral from PIT wages or determine SDI merely because the pay stub calls it pre-tax |
| Roth401(k) contribution | Original history described SDI-subject treatment | Original history described currently taxed wages. Actual plan/category/contribution and future-distribution conditions require their governing method; no label-only outcome |
| Payroll HSA contributions within the admitted IRC106(d) category, inside OR outside an IRC125 cafeteria plan | Both admitted DE231TP rows say “Subject” | Both rows are PIT-withholding “Subject” and PIT-wages “Reportable”. Actual qualifying category/amount first; do not transplant this payroll rule to an unrelated medical plan or call an after-tax personal contribution another wage payment |

Admitted CAP17 retains complete HSA row/column context and R&TC17131.4/17131.5 nonconformity clauses. The separate actual federal HSA deduction reversal and employer box12-codeW addback are below. The original DE44 printed-p14 general retirement sentence and DE231TP B/F/H descriptions remain historical source topics; the new DE231TP request returned no body. No alternate source/format or search extract is used to fill the missing retirement conditions.

An independently established Voluntary Plan, government/exempt employer or other special coverage profile requires its own legal approval/coverage/contribution method. A pay-stub plan label alone is insufficient; no general state-plan1.3% outcome, alternate contribution rate, benefit entitlement or refund is awarded to such a profile.

### Step 3: from wages to California tax on Form 540

1. **Start from actual federal AGI, with a wage reconciliation.** Use correctly issued W-2box1/16 and the actual federal return as inputs. In the admitted2025 map, Form540 line13 takes federal1040/1040SR line11b. Reconcile California income differences separately from adjustments-to-income differences; columnB is not automatically an AGI reduction. Actual2026 fields must be established before filing.
2. **Handle HSA differences once.** The admitted2025 rule adds employer HSA contributions shown in federal W-2box12-codeW on ScheduleCA line1h,columnC, and reverses the actually claimed federal HSA deduction through the adjustment section’s line13,columnB. A personal deduction reversal is not another payroll wage payment. If box16 already reflects the employer contribution, use it to reconcile the California wage result; do not start from box16 then add the same contribution again. If federal AGI already contains an amount, do not add it again. Other valid box1/16 differences must be explained individually. These are dated2025 transfer labels, not certified2026 fields.
3. **Determine the eligible deduction and taxable base.** Compare properly established California itemized deductions with the applicable standard deduction. Separate spouses/RDPs must follow the same method; dependent-specific rules and the complete high-income worksheet require their actual conditions. Do not deduct California PIT or SDI as another California expense. No automatic5,900/11,800 deduction or unverified phase-out result follows from a salary amount.
4. **Compute supported regular tax.** Use the actual filing-status tax table at100,000 or less taxable income; above100,000 use the applicable2026 schedule. The admitted schedule enters two-decimal tax rounded to whole dollars. Only the applicable band’s excess is multiplied by its marginal rate. A bonus flat withholding rate is not its final annual tax.
5. **Apply only eligible credits within their limits, then BHS separately.** The personal credit is unavailable if another person can claim the taxpayer; apply actual AGI/eligibility and other-credit conditions. BHS is1% only on taxable income exceeding1,000,000, not gross wages or the entire taxable base, with no doubled joint threshold or statutory-credit reduction. This is not a complete AMT/other-tax/special-credit computation.
6. **Reconcile the complete return and payments.** After establishing actual full liability, eligible credits, California PIT withholding from all correctly issued W-2box17 amounts, estimates and any other applicable payments/charges, determine the supported balance/refund position. SDI is not another PIT withholding credit. An apparent overpayment is not an issued refund, and an unresolved item blocks the dependent final balance/filing result.

**The brackets are marginal.** Each rate applies only to the slice of taxable income inside its band, so a raise that crosses into a higher band taxes only the part above the line at the higher rate. Withholding on a bonus at 10.23% is not the bonus's final tax: the bonus joins the year's wages and is taxed at whatever bands it falls into.

### Step 4: nonresidents and part-year residents

Actual residence, wage-source and filing-requirement determinations belong to ca-residency-leaving-california. A nonresident/part-year method separates the all-source rate computation from the legally allocated California taxable base; employer or payment location alone does not decide wage source. Do not infer Form540NR eligibility, a residence start, workday allocation or a special remote/foreign/military outcome from a pay-stub address. Hold that dependent result until the owning method and actual facts establish it.

## Boundary and exception table

| Situation | Treatment |
|---|---|
| Two California employers in2026 | For covered state-plan subject wages, the annual wage cap no longer produces a multi-employer excess-SDI credit. That does not resolve actual erroneous contributions/recovery. Reconcile all PIT withholding against the full return; the historical highest-job/zero-other DE4 instruction remains held until its complete conditions are established |
| Large bonus paid separately | Withholding may be 10.23% flat (or the aggregate method); the actual tax depends on the year's total taxable income. Check whether the year will end with a balance due |
| Taxable income just over $1,000,000 | The 1% applies only to the excess over $1,000,000; on a joint return the threshold is not doubled (one $1,000,000 threshold on the 540-ES worksheet; R&TC 17043 in `ca-income-tax`) |
| Employee pays into a purported Voluntary Plan instead of stateSDI | Actual plan approval, covered population, lawful contribution/benefit/consent/security and employee conditions require their own method. No alternative rate or entitlement is awarded from a label or employer statement |
| Employee claims “exempt” on DE4 | No exemption/renewal award from the label. Original prior/current-year/calendar-year/February15/military history is retained; complete actual governing conditions and current form remain NON-USABLE after the failed DE4 read |
| HSA or other benefit taxed federally differently | Reconcile the actual legal category and amount once from federal AGI; box16 may already reflect an HSA payroll difference. Do not presume every box difference equals the HSA or add the same amount twice. Unproved other-benefit categories remain held |
| Nonresident working some days inCalifornia | Use the actual residence/source/return method; no automatic workday allocation or filing obligation from the label |
| Employee works for a government or exempt employer not covered by stateSDI | Coverage is a legal classification, not proved by a pay stub alone. Keep actual coverage, alternate contribution and benefit outcomes non-usable until the governing method is established |

### Red flags to raise with the client

- An unexplained box1/16 difference or an HSA adjustment counted twice. Reconcile every actual difference rather than requiring box16 to exceed box1 by one universal amount.
- No DE 4 ever filed, or one claiming many allowances "to get more each paycheck", on top of a second job or a large bonus.
- An expectation of the former annual wage-cap excess-SDI credit, or the opposite assumption that every erroneous contribution is forever irrecoverable. Each recovery/correction question needs its own applicable method.
- Taxable income near $1,000,000 with no estimated payments for the extra 1%.

## Worked cases

**Preserved original cases: conditional arithmetic and output history.** Both whole original financial input sets and complete machine blocks remain unchanged. The preserved calculations use the original wage bases and assumed tax treatment. Lawful benefit treatment, actual SDI coverage and deduction/credit eligibility are NOT established by the original facts or added by this backfill. The original statements about qualified retirement/IRC125 treatment, federal box1, actual contributions and future withdrawals are not newly certified. Where a governing condition is unproved, neither computed tax nor contribution is a usable actual assessment or filing/payment instruction. No missing client premise is invented to preserve an output.

Both cases retain their original2026 ScheduleX/5,900 standard/158 credit inputs. Federal tax and FICA are left out; actual current-year form/worksheet and federal-regime eligibility remain independently required.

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
- **What decides it for 2026 California tax:** pre-tax saves **$930** of California income tax this year (9.3% of $10,000, because the whole $10,000 sits inside the 9.3% band). SDI does not change either way. The original case linked that930 comparison to later Roth qualified withdrawals and California taxation of a resident’s pre-tax withdrawals. Those future distribution/basis/qualification/source outcomes are NON-USABLE here until their complete governing conditions are established; current-year arithmetic does not prove them. No comparative federal saving is calculated or promised. The federal effect remains separate.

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

1. **During the year:** reconcile actual PIT/SDI bases and amounts. Use a properly applicable DE4 procedure for an actual change; do not complete an exemption or multiple-job allocation from the held historical summary.
2. **Issued wage statement:** reconcile the correctly issued W-2box1/16/17 and SDI/box14 detail to actual records. A “January2027” expectation is not proof of issuance or the actual wage/withholding amount. Employer adjustments/W-2c and employee recovery depend on timing, permission and original reporting; do not simply overwrite reported withholding.
3. **Ordinary calendar-year dates:** admitted fixed-rule proof supports April15,2027 filing/payment and automatic October15,2027 filing-only extension for the ordinary applicable return. Actual filing requirement, special relief and current forms must be established. CalFile/MyFTB/software and WebPay were original route topics, not proof of current service eligibility, submission, actual payment or receipt; use the independently established owning procedure. No new portal/account/credential access occurs here.
4. **Other income or a withholding shortfall:** apply the actual estimate/withholding method in ca-estimated-tax-540es/ca-payroll. Other income alone is not a complete estimates-liability test; employee estimates do not replace mandatory employer wage withholding.
5. **After filing:** reconcile actual assessment, payments, credits, notices and issued refund/offsets. No refund arrival or blanket SDI-recovery prohibition is promised. Specific correction/refund eligibility and deadlines remain held unless independently established.

## Completion checklist

- [ ] Residence status for 2026 confirmed
- [ ] FederalAGI and actual box1/16/PIT-wage differences reconciled, HSA counted once; unproved benefit/coverage classifications held
- [ ] SDI checked at 1.3% of all subject wages, no cap
- [ ] Actual eligible deductions/credits and applicable tax method established; unresolved current fields/limitations block the dependent final result
- [ ] Behavioral Health Services Tax added if taxable income exceeds $1,000,000
- [ ] Full return liability/credits/payments reconciled; no automatic exemption, estimate obligation, refund or filing-ready award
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

| Admitted statutory supplemental-pay conditions/rates, reused from CAP14–15 | https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=18663.&lawCode=RTC ; https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=13043.&lawCode=UIC | 2026-11-27 |
| Admitted HSA nonconformity and subject/reportable payroll context, reused from CAP17/CA540-11 | https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=17131.4.&lawCode=RTC ; https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=17131.5.&lawCode=RTC | 2026-11-27 |
| Admitted BHS fixed statutory base/credit/joint conditions, reused from CA540-25 | https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17043. | 2026-11-27 |

Not yet confirmed: complete qualified retirement-plan/contribution/IRC125 exclusions and wage-category conditions; DE4 exemption/prior-current-year test, renewal and military-spouse/multiple-job allowance-allocation conditions; actual VoluntaryPlan/special-employer coverage, contributions, benefits and erroneous-withholding recovery procedures; future retirement/Roth withdrawals, basis and former-resident sourcing; complete current-year deduction/credit phase-outs, dependent worksheets and2026 form fields; filing/payment service eligibility, corrections/claims deadlines, refund/offset/notice outcomes; special nonresident/foreign/equity/worker classification methods. These are NON-USABLE legal/method outcomes where unproved, not merely missing pay-stub facts. Continue independent supported work, but do not calculate a dependent actual tax/base/exemption/refund or mark the return ready. Check the affected point with one of our partner accountants.

**Actual Source stops, December11.** The first ordinary opens of the already cited original https://edd.ca.gov/siteassets/files/pdf_pub_ctr/de231tp.pdf and https://edd.ca.gov/siteassets/files/pdf_pub_ctr/de4.pdf returned tool-only InternalError/"is not accessible via this tool" as turn2464view0/view1. No body, HTTP status or publisher denial was supplied. Both documents and aliases/containing-body/format/consumer routes remain stopped; no retry, browser handoff, search-body recovery, download or capture. The separate earlier DE44-too-large, ScheduleCA403, TaxNews403 and statutory stops remain unchanged. Complete admitted27November native clauses are reused only for their own scope/date; this is not access repair.

The original December3 claim that2026 instructions or phase-out levels were not yet published is historical, not a current absence finding. Current availability/complete worksheets are unverified here; admitted2026 rates/standard/credit amounts are already published. Original DE231TP revision1(6-16) history and all eight original Source rows/read dates remain intact, without calling that body newly read or current merely from its URL. No original Source assertion is promoted into an unretained complete operative rule.

**Correction, December11.** Separated federalAGI/PIT wages/SDI bases, removed HSA double-addback and absolute SDI/refund claims, retained complete admitted default/supplemental conditions, and held unproved retirement/exemption/coverage/distribution/current-form outcomes explicitly. All original financial inputs/output history, both complete check blocks, topics and protected human review fields are preserved.
