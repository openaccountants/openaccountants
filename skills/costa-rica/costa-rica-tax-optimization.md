---
name: costa-rica-tax-optimization
description: >
  Use this skill when someone asks how to lawfully reduce income tax in Costa Rica in
  2026. It works the main levers to the figure that decides them: operating in one's own
  name on the lucrative activity table (not subject to CRC 6,244,000) or through a small
  company on the 5% to 20% table (gross income up to CRC 119,174,000), the cliff when a
  company's gross income passes CRC 119,174,000, claiming the family credits, and the red
  lines (territorial source rules, simplified regime eligibility, substance). Trigger
  phrases include reduce tax Costa Rica, planificacion fiscal, persona fisica o sociedad,
  PYME tramos and regimen simplificado.
version: "1.2"
jurisdiction: CR
tax_year: 2026
last_updated: 2026-12-19
category: tax-optimization
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: tax-optimization
type: decision
---

# Costa Rica tax planning levers, 2026

> **General reference only.** This skill is general tax reference material for AI-assisted workflows. It has not been reviewed by a Costa Rican adviser. Aggressive positions are never advised; every suggestion needs review by a qualified professional in Costa Rica.

## Who this applies to

Self-employed individuals and owner-managed businesses in Costa Rica choosing how to structure income in 2026. The tables are owned by [costa-rica-income-tax](costa-rica-income-tax.md); this skill compares options.

Check the source of each receipt and document actual activity and substance. Hold any simplified-regime election until its eligibility limits have been confirmed.

**Period and assumptions.** Use the 2026 tables only for that year. Do not carry them into 2027. The individual examples assume no salary, no other income and no special relief. The company examples assume ordinary taxation without incentives. For mixed salary and business income, identify how much of the non-taxable amount was used against salary before computing business tax. Do not grant the full allowance twice. Hold the mixed calculation and any family credit until the current entitlement and allocation are established. [Hacienda, questions 4–5](https://www.hacienda.go.cr/docs/ElementosAConsiderarEnLaDeclaracion.pdf).

## Rates, bands and thresholds

| Item | 2026 figure | Source |
| --- | --- | --- |
| Lucrative activity, not subject | Up to CRC 6,244,000 of renta neta | Hacienda, Tramos del impuesto sobre la renta 2026: https://www.hacienda.go.cr/docs/TramosRenta2026.pdf |
| Lucrative activity, top rate | 25% above CRC 20,872,000 | same |
| Small legal person table | 5% to CRC 5,621,000, 10% to 8,433,000, 15% to 11,243,000, 20% above | same |
| Gross income ceiling for the small table | CRC 119,174,000 | same |
| Family credits, annual | CRC 20,520 per child, CRC 31,080 spouse | same |

## The base

Apply each marginal bracket to annual net business income. For individuals subtract only eligible credits. For a company test gross income first. Above CRC 119,174,000 the small table is unavailable. Hold the general rate and any tax on distributing profits separately.

## Deadlines and filing

For 2025, individuals filed form 101 and legal persons form 102 through TRIBU-CR OVi. Filing and payment were due 16 March 2026 (CP-11-2026). For the ordinary year ending 31 December 2026, the filing and payment rule gives **15 March 2027** (two months and 15 calendar days after closing). Confirm any special period or extension separately. [Hacienda, filing and payment](https://www.hacienda.go.cr/docs/GeneralidsImpuestoUtilidades.pdf).

## Penalties and interest

For 2026 a late self-assessment attracts half a salario base (CRC 231,100) before reductions. Late payment incurs 1% per month or fraction on unpaid tax, capped at 20%, without reduction. Do not apply 2026 fine amounts to a 2027 default. Keep source records and do not split a business artificially.

## Cross-border points

Check where the service was performed, property located or capital used. A foreign client or account alone does not establish foreign source. Hold foreign passive income, distribution tax, outbound remittance tax and treaty outcomes until their separate rules are verified. [Hacienda, source rules](https://www.hacienda.go.cr/docs/GeneralidsImpuestoUtilidades.pdf).

## Two worked examples that recompute

### Example 1: own name or small company at CRC 15,000,000

Individual: CRC 1,438,450. Small company: CRC 1,735,150 before distribution tax. The individual route is CRC 296,700 cheaper at this level.

```oa-check
name: CR 2026 individual against small company
inputs:
  net: 15000000
steps:
  - individual: (8329000 - 6244000) * 0.10 + (10414000 - 8329000) * 0.15 + (net - 10414000) * 0.20
  - company: 5621000 * 0.05 + (8433000 - 5621000) * 0.10 + (11243000 - 8433000) * 0.15 + (net - 11243000) * 0.20
  - difference: company - individual
expected:
  individual: 1438450
  company: 1735150
  difference: 296700
```

### Example 2: the CRC 119,174,000 gross income cliff

A company with CRC 20,000,000 of net income pays CRC 2,735,150 on the small table if gross income stays at or below CRC 119,174,000. One colón more removes access to that table. **Conditional comparison only.** At an assumed 30% on all CRC 20,000,000 the result would be CRC 6,000,000, a difference of CRC 3,264,850. The general rate is on source hold. Do not use this illustration to file or recommend a structure.

```oa-check
name: CR 2026 small company table at renta neta 20 million
inputs:
  net: 20000000
steps:
  - small_table: 5621000 * 0.05 + (8433000 - 5621000) * 0.10 + (11243000 - 8433000) * 0.15 + (net - 11243000) * 0.20
  - effective_rate: round(small_table / net, 4)
expected:
  small_table: 2735150
  effective_rate: 0.1368
```

## Ask the client first

1. Expected renta neta and gross income for the year.
2. Individual or company today, and how much profit will be taken out.
3. Spouse and children who qualify for credits.
4. Clients abroad and where the work is done.
5. Interest in the simplified regime (purchases, staff, premises).

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Hacienda, ordinary source, taxable base, filing and payment period | https://www.hacienda.go.cr/docs/GeneralidsImpuestoUtilidades.pdf | 2026-12-19 |
| Hacienda, questions 4–5, salary overlap only. Earlier examples do not establish current deduction eligibility | https://www.hacienda.go.cr/docs/ElementosAConsiderarEnLaDeclaracion.pdf | 2026-12-19 |
| Read for Hacienda, Tramos del impuesto sobre la renta 2026: lucrative activity and small legal person tables, credits | https://www.hacienda.go.cr/docs/TramosRenta2026.pdf | 2026-11-14 |
| Read for Hacienda notice CP-11-2026: forms and the 16 March 2026 deadline | https://www.hacienda.go.cr/docs/CP11-2026.pdf | 2026-11-14 |
| Read for Hacienda, Infracciones y sanciones administrativas mas relevantes (2026) | https://www.hacienda.go.cr/docs/InfraccionesYSancionesAdministrativasMasRelevantes.pdf | 2026-11-14 |

**Source hold.** The earlier 30% general rate above CRC 119,174,000 gross income is an unverified assumption. Do not calculate a liability from it. The [Ley 7092 art. 15(a) reference](https://sinalevi.go.cr/ResultadosNormativa/Informacion?param1=10969&param2=148972&param3=1) recorded on 14 November 2026 could not be confirmed. See [company method](costa-rica-corporate-income-tax.md) for scope.

Not yet confirmed: the current distribution rate, PYME reliefs and simplified-regime limits. Do not rely on the earlier distribution assumption of 15% or the old simplified tests of about CRC 85,969,200 in purchases, at most 5 employees, one establishment and assets up to 350 base salaries. The former CRC 10,104,000 personal threshold is unusable for 2026. Use CRC 6,244,000 for the standalone annual business table.
