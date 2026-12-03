---
name: mx-social-contributions
description: >
  Mexico social-contribution component reference for 2026. Covers selected quoted employer/worker rates, daily remuneration-reference rules, conditional initial risk premiums, INFONAVIT employer contribution and PTU allocation/cap framework. It does not determine registration/coverage, final SBC or current reference-unit application, complete payroll liability, actual payment deadlines or an individual PTU pool. Both original partial worksheets are arithmetic records only. Trigger on Mexico IMSS, cuotas obrero patronales, salario base de cotizacion, INFONAVIT, PTU, prima de riesgo. Source-cited draft.
jurisdiction: MX
category: international
tax_year: 2026
tier: 2
last_updated: 2026-12-03
version: 0.7
type: computation
status: needs_sources
---

# Mexico social contributions (IMSS, INFONAVIT, PTU)

> **Limited component reference.** This Guide supplies the quoted contribution components, remuneration-reference rules and conditional PTU framework below. It supplies no registration/coverage determination, final SBC, current ceiling/floor/reference-unit application, 2026 employer cesantía/vejez schedule, complete contribution/withholding total, actual payment calendar, sanction calculation or individual PTU entitlement/pool. Those outcomes are withdrawn from its usable method. The original cases are partial arithmetic records, not payroll or payment instructions. The remaining statutory components cannot fill a missing gateway, base, rate or filing condition.

Scope: Mexico, calendar-year 2026, Mexican pesos (MXN). IMSS and INFONAVIT contributions, employee withholding, PTU and state payroll taxes are separate determinations. See `mx-payroll-withholding` for ISR on wages and `mx-corporate-income-tax` for the corporate PTU deduction.

## Who this applies to

Record the actual employer, worker relationship, cooperative/voluntary-independent category and registration evidence. This Guide supplies no mandatory/voluntary gateway, registration procedure or coverage determination. A label, nationality or a component-rate worksheet does not establish that a person belongs in the contribution population.

Under LSS Article 38 the employer withholds the worker quota when paying wages and determines/remits the combined quotas. If withholding is missed, no more than four accumulated weekly contributions may later be deducted from the worker; the remainder is the employer's cost. Article 36 makes the employer pay the entire worker quota where the worker receives the minimum wage as their daily wage; do not deduct mechanically from a minimum-wage worker.

Sources: [LSS Articles 36–39](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf).

## Rates, bands and thresholds

All rows below are statutory component references, not a combined contribution rate or a determination that they apply to a particular worker. An actual charge requires independently established legal coverage, daily SBC, contribution days, floor/ceiling, branch base and special-category treatment. This Guide does not determine those outcomes. Do not use the historical worksheets or mix a fixed reference-day component with a percentage of the entire SBC to supply a total liability.

| Branch | Employer component | Worker component | Period | Source |
|---|---|---|---|---|
| Disability and life | 1.75% of SBC | 0.625% of SBC | 2026 | [LSS 147](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf) |
| Retirement, retiro | 2% of SBC | No worker retirement quota specified in Article 168(I) | 2026 | [LSS 168(I)](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf) |
| Cesantía y vejez | No 2026 employer rate, band selection or contribution amount supplied | 1.125% of SBC | 2026 | [LSS 168 and 2020 transitory II](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf) |
| Illness/maternity cash benefits | 0.70% of SBC (70% of 1%) | 0.25% of SBC (25% of 1%) | 2026 | [LSS 107](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf) |
| Pensioner/beneficiary medical benefits | 1.05% of SBC | 0.375% of SBC | 2026 | [LSS 25](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf) |
| Daycare and social benefits | 1% of SBC, entirely employer-funded | No worker quota under Article 212 | 2026 | [LSS 211–212](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf) |
| Housing | 5%, with salary integration and upper-limit rules linked to LSS | This row is the employer contribution only | 2026 | [LIFNVT 29(II)](https://www.diputados.gob.mx/LeyesBiblio/pdf/LIFNVT.pdf) |
| Occupational risk, initial registration or activity change | Class I 0.54355%; II 1.13065%; III 2.59840%; IV 4.65325%; V 7.58875% | The cited provision charges the company | 2026 | [LSS 73](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf) |

**Risk classification.** The five average premiums concern first registration or a change of activity. This Guide supplies no actual activity class, reassessment or employer-specific premium. Obtain that determination separately; the original class I input in the example is an arithmetic assumption, not a classification result.

**Illness/maternity benefits in kind.** Article 106's printed historical starting percentages are changed by the original 1995 law's nineteenth transitory article. Ten annual steps,1998–2007, give a fixed employer rate of **13.9% +10×0.65 percentage points =20.4%** of the relevant daily reference, calculated on that reference rather than the entire SBC. The additional rates on the amount above three references become **6%−10×0.49=1.1% employer** and **2%−10×0.16=0.4% worker**. These are statutory rate-adjustment derivations only. This Guide assigns no current reference unit, excess threshold or applicable reference-day period to them and supplies no monetary assessment. In particular, do not multiply them by the INEGI value below to infer a charge.

**Ceiling and reference units.** This Guide supplies no current contribution ceiling, minimum-wage floor, indexed substitution or excess-threshold amount. Those outcomes must not be inferred from historical statutory wording. INEGI's independently read 2026 release supplies its own daily UMA of **MXN 117.31 from 1 February 2026**, monthly 3566.22 and annual 42794.64. Those values do not determine their application to any contribution branch, a January value, geographic/professional minimum wage or final SBC. No current minimum-wage amount is supplied here.

Sources: [LSS 25,28,73,106–107,147,168,211–212 and nineteenth transitory](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf); [INEGI 2026 release](https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/uma/uma2026.pdf).

## The taxable base

Article 27's quoted remuneration rule includes cash daily pay, gratuities, benefits, food/housing, premiums, commissions and in-kind amounts. Its accounting requirement does not by itself establish an exclusion. This Guide supplies no specific allowance/benefit exclusion, absence, salary-change, seniority, termination-payment or PTU-in-SBC determination. Do not classify one from its label or infer it from the separate ISR deduction below.

Under Article 30, add known regular periodic remuneration to fixed pay. For variable remuneration, total the immediately preceding two months and divide by the days of salary earned in that period; use probable pay for a new entrant. For mixed remuneration, add the fixed elements to that variable average. Under Article 29, weekly/fortnightly/monthly remuneration is divided by 7/15/30 to obtain the daily figure. Article29 describes the natural-month rule; that alone does not determine a branch's current collection period. These are remuneration-reference rules only, not a final SBC calculation. The required actual contribution-day and exclusion/special-category facts are not supplied. A monthly salary of 30000 therefore does not automatically establish a 30000 aggregate contribution base in every month.

**Distinguish PTU allocation, SBC classification and the employer's ISR deduction.** No PTU-in-SBC classification is supplied by this Guide. The quoted corporate LISR9(I) fiscal-result rule subtracts PTU paid in the year; that deduction does not determine an SBC outcome or prove the same subtraction belongs in the employees' PTU allocation base. For the corporate PTU base, Article 9 says not to subtract paid PTU or prior unused tax losses, and to subtract the prescribed amounts not deductible under Article 28(XXX) from cumulative income. This Guide supplies neither the current Commission percentage nor a completed distributable pool. Retain the actual income/deduction/PTU records; do not turn the quoted tax-base distinction into a pool or individual entitlement calculation.

Sources: [LSS 27–30](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf); [LISR 9](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf).

## Deadlines and filing

| Obligation | Limited statutory reference | Source |
|---|---|---|
| Ordinary IMSS monthly determination/cédula | Article39 states the nominal following-month 17th and still requires determination when payment is missed. This is not a selection of the actual branch collection period or dated payment deadline | [LSS39](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf) |
| Worker withholding | Article38 ties withholding to wage payment, with the four-week recovery rule; Article36 has the minimum-wage exception. No complete individual withholding amount is determined here | [LSS36/38](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf) |
| INFONAVIT | Article35's monthly text has the conditional 1997 transitory VI bimonthly proviso. This Guide selects neither a current frequency/collection period nor a final date, calendar or filing/payment procedure | [LIFNVT35/transitoryVI](https://www.diputados.gob.mx/LeyesBiblio/pdf/LIFNVT.pdf) |

No branch-specific current payment frequency, bimonthly exception outcome, actual deadline/calendar or holiday extension is supplied. The nominal 17th and accrual rule must not be used as a final payment instruction. Obtain the actual operative branch/period and dated obligation independently; neither the partial cases nor the adjacent general clause fills that dependency.

## Penalties and interest

LSS39 states that capitales constitutivos are definitive on notification; this Guide supplies no particular assessment, payment or dispute outcome. No inflation update, recargo, fine, infraction or payment-date-adjustment calculation is supplied. Preserve the actual assessment, notice, balances and payment records; do not calculate a sanction or payable debt from this reference.

Source for the limited notification statement: [LSS 39](https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf).

## Cross-border points

This Guide supplies no foreign-employer PE/representative registration route, secondment/totalisation outcome or coverage exemption. Mexico–US agreement status, applicability and any certificate result are not determined here. Retain the employer, establishment, work-location/period and actual agreement/certificate records; no registration obligation or exemption follows from the country labels.

## Worked examples

The original 2026 monthly-SBC input of **MXN30000**, class I and component values are retained as worksheet inputs only. Article29's monthly-pay divisor gives a daily reference of 1000. The existing **30 contribution-day** premise and absence/special-category/minimum-wage assumptions remain stipulations, not new client facts or established legal classifications. Neither worksheet determines that 30000 is a correct branch base, that the person is insured, or that a contribution is charged. The inputs, formula and expected values prove arithmetic only; no complete payroll, housing payment or worker withholding result is supplied.

Both omit the benefits-in-kind fixed/excess quotas, employer cesantía/vejez and **pensioner-health components of 1.05% employer and 0.375% worker**. The second worksheet therefore is not the worker's total statutory withholding.

### Example 1: employer component arithmetic on the original MXN 30,000 monthly SBC, class I

These six worksheet percentages sum to 10.99355%: disability/life 1.75%, retirement 2%, daycare 1%, housing 5%, class I risk 0.54355% and cash benefits 0.70%. Their product with the original 30000 input is **MXN3298.07** rounded as arithmetic to two decimals. This is not a charged contribution, statutory rounding determination, final combined rate or payroll total.

```oa-check
name: employer quotas on 30000 SBC, confirmed branches, class I
inputs:
  sbc: 30000
  invalidez_vida: 0.0175
  retiro: 0.02
  guarderias: 0.01
  vivienda: 0.05
  prima_riesgo: 0.0054355
  dinero_patron: 0.007
steps:
  - total_patron: sbc * (invalidez_vida + retiro + guarderias + vivienda + prima_riesgo + dinero_patron)
expected:
  total_patron: 3298.07
```

### Example 2: worker component arithmetic on the same original SBC

The original worksheet has 0.625% disability/life +1.125% cesantía/vejez +0.25% cash benefits =2.0%, or **MXN600** on the original 30000 input. That arithmetic is not an amount to withhold. The quoted four-week recovery rule and Article36 minimum-wage exception remain relevant, but neither establishes coverage, full base or complete individual quotas.

```oa-check
name: worker quotas on 30000 SBC, confirmed branches
inputs:
  sbc: 30000
  invalidez_vida: 0.00625
  cesantia_vejez: 0.01125
  dinero_obrero: 0.0025
steps:
  - total_obrero: sbc * (invalidez_vida + cesantia_vejez + dinero_obrero)
expected:
  total_obrero: 600.00
```

## Ask the client first

1. What are the actual employer, worker category, registration and voluntary/cooperative facts?
2. What risk class/premium applies to the actual activities and assessment period?
3. What fixed, variable and mixed pay, aguinaldo, seniority/termination payments, benefits, allowances, absences and contribution days make up the base?
4. Which geographic/professional minimum wage, reference-unit value and legally applicable ceiling apply in the actual period?
5. Are any workers seconded or covered by an actual treaty/certificate?
6. Which states have staff? State payroll tax is separate; no CDMX rate is established here.
7. What PTU base, allocation facts, employee eligibility and cap apply?

### PTU conditions retained for review

LFT117/120 assigns the percentage to the National Commission. No current Commission percentage or PTU pool multiplication is supplied. The taxpayer-specific distributable pool and eligible-worker set must be independently established before applying the quoted allocation framework below.

Once the actual distributable pool and eligible workers are established, Article 123 divides the pool equally: half by days worked, half in proportion to qualifying wages. Article 124 uses cash daily pay, excluding the listed gratuities/other benefits/overtime; variable pay uses the year's average.

Under Article 127(VIII), the general maximum is **three months of the worker's salary or the average PTU received in the previous three years, whichever is more favourable to the worker**. The original alternative based on 20 minimum wages or three times an average wage is withdrawn. Individual eligibility, wage-comparison and special-cap outcomes are not supplied here; the general cap cannot establish them. There is no blanket non-resident-worker exclusion proved here. Directors, administrators and general managers are excluded by 127(I); domestic workers by 127(VI); no individual casual/platform-worker or other special-category entitlement is determined here. Do not infer one from nationality or job title.

Article 122 ties the ordinary payment period to **60 days after the date the annual tax should be paid**, not 60 days after an actual late return filing. No employer-exemption, objection, supplemental-distribution or individual category/cap/entitlement outcome is supplied. The quoted nominal period is not a taxpayer-specific payment date. No final pool, individual share or payment obligation follows from this component reference.

Sources: [LFT 117–127](https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf); [corporate PTU deduction, LISR 9](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf).

## Sources

| Source | URL | Actual read scope/date |
|---|---|---|
| LSS, last reform 15 January 2026 | https://www.diputados.gob.mx/LeyesBiblio/pdf/LSS.pdf | 2026-12-01: selected 25,27–30,36–39,73,106/107,147,168 finalschedule,211/212 and 1995 transitory XIX; not an entire 181-page read |
| LIFNVT, last reform 21 February 2025 | https://www.diputados.gob.mx/LeyesBiblio/pdf/LIFNVT.pdf | 2026-12-01:29(II),35 and 1997 transitory VI |
| LFT, last reform 14 May 2026 | https://www.diputados.gob.mx/LeyesBiblio/pdf/LFT.pdf | 2026-12-01:117–127 PTU scope, allocation, cap and payment clauses |
| LISR 9(I), corporate fiscal-result/PTU-paid deduction | https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf | 2026-12-01 completed corporate-writer read reused; not a new whole-law read |
| INEGI 2026 UMA press release | https://www.inegi.org.mx/contenidos/saladeprensa/boletines/2026/uma/uma2026.pdf | 2026-12-01: complete one-page value/effective-date release; not a contribution-unit ruling |

Not yet confirmed: the excluded registration/coverage, final base/reference-unit/floor,2026 employer pension-schedule, actual payment/calendar, sanction, individual PTU and state-tax outcomes. They are not supplied by this Guide; a source value, component rate or nominal period cannot replace their operative conditions. No current state payroll-tax rate/base or CDMX liability is supplied.

Earlier combined-contribution shortcuts are withdrawn. The useful remaining outputs are the separately quoted component/rate references, remuneration-reference mechanism and conditional PTU allocation/cap framework, not complete payroll or filing instructions.

<!-- openaccountants-cta-block -->

---

## Talk to a verified accountant

This guide is maintained by the OpenAccountants network -- accountants who put
their name behind the tax answers AI gives people. The live, always-current
version (and the professional behind it) is at
[openaccountants.com](https://www.openaccountants.com).

- Use it in your AI: https://www.openaccountants.com/connect
- Meet the accountants: https://www.openaccountants.com/network

> **General reference only.** This document does not constitute tax, legal, or
> financial advice. Verify figures against the cited primary sources or with a
> licensed professional before relying on them.
