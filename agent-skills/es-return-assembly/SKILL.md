---
name: es-return-assembly
description: "Final orchestrator skill that assembles the complete Spain filing package for Spain-resident self-employed individuals (autónomos). Consumes outputs from all Spain content skills (es-vat-return for Modelo 303, es-income-tax for IRPF Modelo 100, es-social-contributions for RETA, es-estimated-tax for Modelo 130 pagos fraccionados) to produce a single unified reviewer package containing every worksheet, every form, every brief section, all cross-skill reconciliations, and the final action list with payment instructions, filing instructions, and next-year planning. This is the capstone skill that runs last and produces the final deliverable. MUST be loaded alongside all Spain content skills listed above. Spain full-year residents only. Autónomos (self-employed individuals) only."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/es-return-assembly"
  jurisdiction: "ES"
  tax_year: "2026"
  last_updated: "2026-12-05"
---

# ES Return Assembly

## Spain Return Assembly Guide v1.1

## How this workflow runs

Intake and the content Guides have already collected the facts for this working paper. Use what they captured, and ask the user again only where something is missing or contradicts itself.

Specifically:

- **Do NOT ask the user "how deep do you want me to go"** or "do you want the full package" or any variant. The user asked for their tax returns. They want their tax returns. Produce them.
- **Do NOT announce how many tokens or tool calls this will take.** Execute.
- **Do NOT ask which deliverables to prioritise.** Produce all deliverables listed in Section 4. If you run out of context mid-execution, finish the computation work first (numbers, positions, flags) then produce whatever formatted outputs you can, and at the very end state clearly which deliverables were not produced and why.
- **Do NOT re-validate scope that intake already validated.** If `es-freelance-intake` produced an intake package, trust it. You can cross-check specific numbers during reconciliation but do not re-interrogate the user about residency, business structure, or anything else intake already captured.
- **Do NOT pause between content skills to check in.** Run them in dependency order (Section 2) without prose status updates between each one. A single status message at the end is fine.
- **Continue unaffected work when a check fails.** Mark the affected calculation and every dependent amount as nonusable; do not put them into filing or payment instructions. Show the discrepancy and evidence needed in the reviewer brief. Check this point with one of our partner accountants.
- **Primary source citations go in the final reviewer brief, not in intermediate computation steps.**

**The user has already been told (by the intake skill) that the final package requires asesor fiscal signoff before filing. State it once in the final output and move on.**

**Failure mode to avoid:** The skill halts mid-execution and asks the user a meta-question about workflow pacing. If you feel the urge to ask "how should I proceed," the correct action is to continue the evidenced parts, hold the particular unverified outcome as nonusable, and record the evidence needed. Never invent missing tax inputs, entitlement or payment amounts.

## What this file is

The final capstone skill for Spain self-employed returns. Every Spain content skill feeds into this one. The output is the complete reviewer package that an asesor fiscal can review, sign off on, and deliver to the client along with filing instructions.

This skill coordinates execution of the content skills, verifies cross-skill consistency, and assembles the final deliverable.

## Section 1 -- Scope

- **Scope of package**: Produces the complete Spain filing package for: Full-year Spanish residents (territorio común -- excludes País Vasco and Navarra foral regimes); Autónomos (self-employed individuals, personas físicas); Tax year 2026; Filing Modelo 303 (IVA trimestral), IRPF Modelo 100, RETA reconciliation, Modelo 130 (pagos fraccionados)  _(Section 1 -- Scope)_

Common-territory IRPF residence does not itself establish Spanish VAT territory: the peninsula/Balearic ordinary VAT branch differs from Canary Islands IGIC and Ceuta/Melilla IPSI. Preserve those cases and route their indirect-tax component; do not issue a Modelo 303 solely from residency. Nominal calendars and forecasts below require actual-year confirmation before use.

## The method, step by step

Load the four content Guides. First reconcile actual RETA payments/refunds and VAT transaction records; then compute IRPF using the evidenced RETA expense, and Modelo 130 using its own cumulative quarter rules. Finally reconcile the IRPF-derived RETA regularisation estimate without replacing actual deductible payments with an estimate. Then run the four cross-checks in Section 3, assemble the package in Section 4 and write the three files in Section 7. The detail of each step follows.

### Figures this assembly checks

These are the only figures the assembly itself applies; every other figure belongs to the content skill named in Section 2. The historical 14 November source-read record is retained below. The 30 November changes reuse the actual October quotations and the 27 November DA67 correction; they do not attest a new read of every linked page.

| Figure | Value | Condition | Source |
|---|---|---|---|
| Modelo 130 payment on account, direct estimation | 20% of applicable year-to-date net income; eligible withholding, hypothetical prior-quarter deduction before art. 110.3.c and full form reductions/carries follow the content Guide | Art. 110.1.a and 110.3 RIRPF | https://www.boe.es/buscar/act.php?id=BOE-A-2007-6820 |
| Release from Modelo 130 for a professional | At least 70% of prior calendar-year professional income bore withholding/payment on account; starters use the current payment period | Art. 109.2 RIRPF | https://www.boe.es/buscar/act.php?id=BOE-A-2007-6820 |
| Modelo 130 deadlines | 1 to 20 April, July and October; 1 to 30 January for the fourth quarter | Art. 111.1 RIRPF | https://www.boe.es/buscar/act.php?id=BOE-A-2007-6820 |
| Hard-to-justify expenses, simplificada | 2026 annual and Q4: 10% of eligible positive net income before this item, combined provisions/expenses cap EUR 3,000; earlier quarters retain their applicable rules | Art. 30 RIRPF as modified for 2026 by DA67 LIRPF; incompatible with the art. 32.2.1 reduction option. For qualifying Ceuta activities whose income receives art.68.4 relief, [DA64(1) LIRPF](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764#da-18) sets 10%; [DA67(1),(3) LIRPF](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764#da-21) adds five percentage points for 2026 annual/Q4, giving 15%, not an extra stacked deduction | https://www.boe.es/buscar/act.php?id=BOE-A-2007-6820 |
| Withholding on professional invoices | 15% general; 7% in the start year and the two following | Art. 95.1 RIRPF; no professional activity in the prior year; signed notification to payer; other specific 7% categories follow the content Guide | https://www.boe.es/buscar/act.php?id=BOE-A-2007-6820 |
| IRPF payment split | 60% on filing, 40% later | Art. 62.2 RIRPF; timely return, first 60% paid within its period; not a complementary return; second date requires the campaign order | https://www.boe.es/buscar/act.php?id=BOE-A-2007-6820 |
| Home used for the activity, utilities | 30% of the share of square metres used | Art. 30.2.5.ª.b LIRPF, direct estimation; a higher or lower utilities percentage may be proved | https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764 |
| Listed passenger car, moped or motorcycle, input VAT presumed business share | 50% | Art. 95.Tres.2.ª LIVA | https://www.boe.es/buscar/act.php?id=BOE-A-1992-28740 |
| Modelo 303 deadlines | 1 to 20 of the month after the quarter; 1 to 30 January for the last quarter | Art. 71.4 RIVA | https://www.boe.es/buscar/act.php?id=BOE-A-1992-28925 |
| Modelo 349 quarterly instead of monthly | Neither the quarter nor any of the four prior quarters above EUR 50,000 of reportable supplies, VAT excluded | Art. 81.2 RIVA; July monthly return may be filed in August or the first 20 days of September | https://www.boe.es/buscar/act.php?id=BOE-A-1992-28925 |
| Modelo 390 annual VAT summary | First 30 days of January after the year | AEAT filing period page; four more days if a technical fault blocks online filing | https://sede.agenciatributaria.gob.es/Sede/todas-gestiones/impuestos-tasas/iva/modelo-390-iva-declaracion-resumen-anual_/plazos-presentacion.html |
| Modelo 347 counterpart test | Above EUR 3,005.06 with one person/entity in the calendar year, subject to scope/exclusions | Arts. 31–33 RD 1065/2007; do not infer a filing duty from the threshold alone | https://www.boe.es/buscar/act.php?id=BOE-A-2007-15984 |
| Simplified depreciation, equipment for information processing (Group 5) | 26% maximum, 10 years maximum | AEAT simplified depreciation table | https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/folleto-actividades-economicas/3-impuesto-sobre-renta-personas-fisicas/3_5-estimacion-directa-simplificada/3_5_4-tabla-amortizacion-simplificada.html |

The Ceuta calculation uses the direct-estimation provision in [DA64(1)](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764#da-18), not its separate objective-estimation paragraph 2. [DA67(1)](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764#da-21) expressly includes “el apartado 1 de la disposición adicional sexagésima cuarta” in the five-point increase: 10% + 5 percentage points = 15%, with the same EUR 3,000 combined annual cap. DA67(3) applies that change to the fourth-quarter payment on account.

### Section 2: execution order and dependency chain

- **es-vat-return step (Modelo 303)**: Reconcile VAT records with the IRPF books through an explained bridge; the tax bases need not be equal. For Q4 2026: prepare Modelo 303 if not yet filed; verify Q1-Q3 figures. Reconcile facturas emitidas (output IVA) with facturas recibidas (input IVA). Classify intra-EU transactions using the content Guide's place-of-supply and reporting conditions; neither reverse charge nor Modelo 349 follows merely from an EU address. Output: Modelo 303 box values, IVA devengado, IVA soportado deducible, result (a ingresar / a compensar / a devolver)  _(Section 2 -- Execution order and dependency chain)_
- **es-income-tax step (IRPF Modelo 100)**: Use gross activity receipts determined under IRPF, with a bridge to VAT records for timing, exemptions, place of supply, asset sales and self-supplies. Do not force a link to the sum of Modelo 303 taxable bases. Compute rendimiento neto from income less allowable costs, depreciation and deductible RETA, each once; do not subtract depreciation or RETA again if already included in the expense subtotal. Apply the 2026 annual DA67 allowance for eligible simplificada: ordinary 10%, qualifying Ceuta 15% under [DA64(1)](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764#da-18) and [DA67(1),(3) LIRPF](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764#da-21), combined cap EUR 3,000, positive base before this item and the incompatibility rule. Earlier quarter payments are not recomputed merely from the annual change. Apply reducciones (if applicable). Compute the separate general/savings taxable and liquidable bases, minima, state and actual autonomous-community scales and deductions. Apply withholding and instalment credits at the art. 79 differential-quota stage, then the applicable refundable deductions/advances. Output: Modelo 100 key boxes, cuota líquida, resultado de la declaración  _(Section 2 -- Execution order and dependency chain)_
- **es-social-contributions step (RETA)**: Actual RETA settlement evidence feeds IRPF expense; final activity income separately feeds the TGSS income-based reconciliation. Do not create a circular formula or deduct a forecast regularisation. Reconcile actual cuotas paid vs the new income-based contribution system (since 2023). Apply the social-contributions Guide's actual income definition, registration days, excluded periods, band and notice rules; IRPF net income alone is not the final TGSS assessment. Flag if regularisation is expected (TGSS adjusts RETA based on actual income, with potential refund or additional payment). Output: actual annual RETA payments/refunds, separate deductible-expense bridge, base de cotización, conditional regularisation estimate and assessment status  _(Section 2 -- Execution order and dependency chain)_
- **es-estimated-tax step (Modelo 130)**: Use the substantive current Guide, not a stub or fallback formula. Apply cumulative direct-estimation income, the proper hypothetical prior-quarter deduction before art. 110.3.c, eligible withholding, low-income reduction/carry, housing and territorial conditions in its actual order. Apply DA67 to Q4 2026 only; preserve earlier-period rules. Output the evidenced Q4 worksheet and a provisional 2027 calendar, not four invented fixed next-year amounts. Failed upstream output and every dependent result are nonusable until resolved; continue unaffected schedules. Check this point with one of our partner accountants.

## Section 3 -- Cross-skill reconciliation

### Cross-check 1: VAT-to-IRPF activity-income bridge

**Cross-check 1 table**  _(Cross-check 1: VAT-to-IRPF activity-income bridge)_

| IVA Output | IRPF Input | Rule |
| --- | --- | --- |
| Modelo 303 total base imponible (annual) | Modelo 100 rendimiento íntegro actividades económicas | Explain all differences; no statutory EUR 1 tolerance |
| Domestic supplies base imponible | IRPF ingresos with IVA repercutido | Ex-IVA amount |
| Intracomunitarias (reverse charge) | IRPF ingresos | Determine IRPF income and VAT place/reporting separately; no automatic neutral treatment |
| Exportaciones (non-EU) | IRPF ingresos | Determine IRPF income separately; VAT exemption/place depends on the actual goods/service and customer |

- **If mismatch (cross-check 1)**: Flag for reviewer. Common causes: different legally available timing methods, exempt/outside-scope income, asset disposals, self-supplies and corrective invoices. Reconcile gross professional fees before withholding; exclude recoverable VAT according to the applicable books. An unexplained residual makes that dependent return amount nonusable. Check this point with one of our partner accountants.  _(Cross-check 1: VAT-to-IRPF activity-income bridge)_

### Cross-check 2: RETA cuotas = gasto deducible in IRPF

**Cross-check 2 table**  _(Cross-check 2: RETA cuotas = gasto deducible in IRPF)_

| RETA Output | IRPF Input | Rule |
| --- | --- | --- |
| Total RETA cuotas paid in 2026 | Gastos de Seguridad Social in Modelo 100 | Reconcile assessed payments/refunds and their IRPF treatment; a forecast is not an expense |
| Tarifa plana months (if applicable) | Lower cuota for those months | Correctly reflected |
| Regularisation payment/refund | Use the actual year-of-settlement expense/income treatment; no automatic amendment of the original year | Adjusts deductible amount |

- **If mismatch (cross-check 2)**: Verify actual registration dates and assessments under the contribution Guide; do not prorate every monthly debit by assumption. A 2026 additional regularisation payment increases that year's deductible contribution expense. A refund reduces that year's contribution expense; any excess over current-year contributions is additional activity income. Keep principal separate from interest/surcharges and do not deduct the forecast twice. The AEAT source illustrates 2025 boxes; confirm actual 2026 boxes before filing.  _(Cross-check 2: RETA cuotas = gasto deducible in IRPF)_

### Cross-check 3: Retenciones credit against final IRPF cuota

**Cross-check 3 table**  _(Cross-check 3: Retenciones credit against final IRPF cuota)_

| Source | Taken from | Treatment |
| --- | --- | --- |
| Retenciones soportadas on facturas emitidas | Sum from facturas / Modelo 190 data | Credit in the art. 79 cuota diferencial computation |
| Retenciones from employment (if any) | From nómina / Modelo 190 | Credit in the art. 79 cuota diferencial computation |
| Retenciones from capital income (if any) | From bank certificates | Credit in the art. 79 cuota diferencial computation |

- **Rule (cross-check 3)**: Reconcile actual withholding from all sources plus any independently evidenced statutory art. 99.5 amount; prevent omissions and duplicate credits. Use the complete statutory settlement order; do not infer a refund merely by comparing withholding with cuota íntegra. Reconcile refundable deductions and advances separately.  _(Cross-check 3: Retenciones credit against final IRPF cuota)_
- **If mismatch (cross-check 3)**: Common cause is retención not actually withheld (client paid gross despite invoice showing retención). Flag for reviewer: declare gross accrued remuneration. Art. 99.5 LIRPF permits the amount that should have been withheld where the failure/shortfall is exclusively attributable to the withholding payer; legally established public-sector remuneration permits only actual withholding. Establish the facts and evidence, rather than automatically deleting an invoice credit. An unresolved attribution/amount remains nonusable. Check this point with one of our partner accountants.  _(Cross-check 3: Retenciones credit against final IRPF cuota)_

### Cross-check 4: Modelo 130 pagos fraccionados credit against final IRPF

**Cross-check 4 table**  _(Cross-check 4: Modelo 130 pagos fraccionados credit against final IRPF)_

| Source | Taken from | Treatment |
| --- | --- | --- |
| Modelo 130 Q1-Q4 payments | Sum of four quarterly payments | Credit in the art. 79 cuota diferencial computation, after combining state/regional liquid quotas and other applicable art. 79 items |
| Formula: 20% x rendimiento neto acumulado - retenciones acumuladas - pagos anteriores | Per quarter | Skeleton only: apply the full current content Guide and all reductions/carries; not a substitute for the form |

- **Rule (cross-check 4)**: A professional is released from Modelo 130 for those activities if at least 70% of the activity income in the prior calendar year bore withholding or a payment on account (art. 109.2 RIRPF). Check the prior calendar year, or for a new activity the payment period itself. Art. 110.3.c RIRPF is a separate reduction of the payment.  _(Arts. 109.2 and 110.3 RIRPF)_
- **If mismatch (cross-check 4)**: Flag for reviewer. Annual settlement does not extinguish a separate missed/underpaid instalment obligation. Apply the correct correction route, timing, prior-request status and LGT surcharge/interest/penalty conditions; no automatic penalty either. Reconcile actual credited payments against AEAT records, never treating a debt or a cumulative form subtotal as paid cash. Hold an unresolved enforcement amount only. Check this point with one of our partner accountants.  _(Cross-check 4: Modelo 130 pagos fraccionados credit against final IRPF)_

## Section 4 -- Final reviewer package contents

### Documents

1. **Executive summary** -- one-page overview: filing status, income, tax liability, IVA position, RETA, pagos fraccionados, resultado de la declaración
2. **Modelo 303 worksheet** -- box-by-box with formulas (Q4 2026 or annual reconciliation)
3. **IRPF Modelo 100 worksheet** -- rendimiento neto computation, base imponible, escala estatal + autonómica, cuota líquida, resultado
4. **Amortisation schedule** -- asset register with cost, date, coefficient máximo, annual amortisation, valor neto contable
5. **RETA reconciliation** -- cuotas paid, base de cotización, regularisation estimate
6. **Modelo 130 worksheet** -- Q4 2026 computation and 2027 quarterly schedule
7. **Cross-skill reconciliation summary** -- all four cross-checks with pass/fail and notes
8. **Reviewer brief** -- comprehensive narrative with positions, citations, flags, self-check results
9. **Client action list** -- what the client needs to do, with dates and amounts

```markdown
# Complete Return Package: [Client Name] -- Tax Year 2026

## Executive Summary
- Filing status: [Individual -- Resident]
- Comunidad autónoma: [Madrid / Cataluña / etc.]
- Business: Autónomo, estimación directa [simplificada / normal]
- IVA registration: Standard (régimen general)
- Modelo 303 Q4 position: EUR X a ingresar / a compensar
- IRPF rendimiento neto actividades: EUR X
- IRPF base imponible general: EUR X
- IRPF cuota íntegra: EUR X
- Retenciones: EUR X
- Pagos fraccionados (Modelo 130): EUR X
- IRPF resultado declaración: EUR X a ingresar / a devolver
- RETA annual cuotas: EUR X
- 2027 Modelo 130 quarterly schedule: conditional quarter-by-quarter estimates; not a fixed legal amount

## IVA Return (Modelo 303)
[Content from es-vat-return output]
- Registration type and period
- IVA devengado (output IVA) by rate (21%, 10%, 4%)
- IVA soportado deducible (deductible input IVA)
- Intracomunitarias (Modelo 349 summary)
- Prorrata (if applicable)
- Result per quarter and annual summary
- Modelo 390 annual summary reconciliation

## Income Tax Return (IRPF Modelo 100)
[Content from es-income-tax output]
- Rendimiento íntegro de actividades económicas
- Gastos deducibles schedule (with gastos de difícil justificación if simplificada)
- Amortización schedule
- RETA cuotas deducted
- Rendimiento neto de actividades
- Reducciones (if applicable)
- Other income heads (rendimientos del trabajo, del capital, ganancias patrimoniales)
- Base imponible general
- Base del ahorro (if applicable)
- Mínimo personal y familiar
- Escala estatal + escala autonómica ([comunidad])
- Cuota íntegra
- Base reductions (including eligible pension contributions), quota deductions (including eligible transitional housing) and differential/refundable deductions (including maternity), each at its own statutory stage
- Cuota líquida
- Retenciones deducted
- Pagos fraccionados deducted
- Resultado: a ingresar / a devolver

## Social Contributions (RETA)
[Content from es-social-contributions output]
- Alta date and months of contribution
- Base de cotización declared
- Monthly cuota and annual total
- Tarifa plana (if applicable)
- Income-based regularisation estimate (new system since 2023)
- Deductibility confirmed in IRPF

## Estimated Tax (Modelo 130)
[Validated current es-estimated-tax output; no stub fallback]
- Q4 2026: full form computation with DA67-adjusted net income and the proper prior-quarter, withholding, reduction and carry fields
- Check: if at least 70% of prior-year activity income bore withholding, a professional has no Modelo 130 duty (art. 109.2 RIRPF)
- 2027 provisional calendar and cash-flow scenarios; compute each actual payment from its applicable year-to-date facts and law
- Q1 2027: 1-20 April 2027
- Q2 2027: 1-20 July 2027
- Q3 2027: 1-20 October 2027
- Q4 2027: 1-30 January 2028

## Cross-skill Reconciliation
- VAT-to-IRPF bridge: [reconciled / specific nonusable difference]
- RETA cuotas vs IRPF gasto deducible: [pass/fail]
- Retenciones credit vs IRPF cuota: [pass/fail]
- Modelo 130 pagos vs IRPF credit: [pass/fail]

## Reviewer Attention Flags
[Aggregated from all upstream skills]
- Estimación directa type confirmed (simplificada vs normal)
- 2026 annual/Q4 eligible combined provisions and hard-to-justify expenses at 10% (qualifying Ceuta 15% under LIRPF DA64(1) and DA67(1),(3)), cap EUR 3,000; no repeat of this deduction
- Mixed-use expense percentages (phone, internet, vehicle)
- Home office deduction (despacho en casa -- if claimed, verify Modelo 036 declaration)
- EU clients -- Modelo 349 filing obligation
- Retención rate (7% on starting a professional activity vs 15% standard, art. 95.1 RIRPF)
- RETA regularisation exposure (income-based system adjustment)
- Passenger-car input VAT: 50% business-use presumption; prove a different actual business share, including a higher partial share, and check statutory 100% vehicle categories
- Any turnover approaching thresholds (e.g., EUR 600,000 for estimación directa simplificada)

## Positions Taken
[List with legislation citations]
- e.g., "Estimación directa simplificada applied -- Art. 30 LIRPF, Art. 28-30 RIRPF"
- e.g., "2026 annual/Q4 provisions and hard-to-justify expenses: ordinary 10%, cap EUR 3,000 on the eligible positive pre-item net base, subject to incompatibility -- DA67 LIRPF and art. 30 RIRPF"
- e.g., "RETA cuotas deducted as gasto de actividad -- Art. 28.1 LIRPF"
- e.g., "Retención del 7% applied (period of starting and the two following, no professional activity in the year before the start) -- Art. 95.1 RIRPF"
- e.g., "Despacho en casa: 30% of proportional suministros -- Art. 30.2.5a LIRPF (from 2018)"
- e.g., "Laptop amortised at a maximum of 26% per Tabla de Amortización Simplificada, Grupo 5"
- e.g., "Ordinary B2B service to German business: determine customer establishment and actual service under art. 69.Uno.1 LIVA; where located outside Spanish VAT territory it is not a goods-export exemption under art. 21; apply special place rules and 349 conditions where relevant"

## Planning Notes for 2027
- Modelo 130 quarterly schedule (amounts and dates)
- Modelo 303 quarterly filing calendar
- RETA base de cotización review (income-based adjustment)
- Amortisation schedule continuing into 2027
- Modelo 349 recapitulativo (if reportable intra-EU transactions under the content Guide)
- Modelo 390 annual IVA summary (January 2027)
- Any legislative changes affecting 2027 (Presupuestos Generales del Estado)

## Client Action List

**Calendar status:** The dates below are nominal periods under the current rules, not confirmed 2027/2028 campaign deadlines, direct-debit dates or fixed quarterly amounts. Confirm nonworking-day extensions, the actual campaign order and payment channel cutoff before issuing instructions. Unconfirmed final filing/payment dates are nonusable. Check this point with one of our partner accountants.

### Immediate (before filing deadlines):
1. Review this return package with your asesor fiscal
2. File Q4 2026 Modelo 303 (1-30 January 2027, confirm on the AEAT calendar because 30 January 2027 is a Saturday)
3. File Q4 2026 Modelo 130 (1-30 January 2027, same check, art. 111 RIRPF)
4. File Modelo 100 IRPF 2026 in the 2027 campaign, on the dates set by that year's order
5. After all dependent computations are validated, pay the evidenced IRPF amount or request the evidenced refund through the actual approved return/channel
6. Option: split IRPF payment 60/40 (60% at filing, 40% by the date in that year's order, art. 62.2 RIRPF; no split on a complementary return)

### Modelo 303 filing calendar 2027:
- Q1 2027 (Jan-Mar): file 1-20 April 2027
- Q2 2027 (Apr-Jun): file 1-20 July 2027
- Q3 2027 (Jul-Sep): file 1-20 October 2027
- Q4 2027 (Oct-Dec): file 1-30 January 2028

### Modelo 130 filing calendar 2027:
- Q1 2027: file 1-20 April 2027
- Q2 2027: file 1-20 July 2027
- Q3 2027: file 1-20 October 2027
- Q4 2027: file 1-30 January 2028

### Modelo 349 (if EU intracomunitarias):
- Monthly in the first 20 days of the next month; quarterly if neither the quarter nor any of the four prior quarters exceeds EUR 50,000 of reportable supplies; last period of the year in the first 30 days of January; the July monthly return may be filed in August or the first 20 days of September (art. 81 RIVA)

### RETA:
- Monthly auto-debit continues
- Review base de cotización in light of 2026 actual income
- Track the actual TGSS regularisation notice; no H2 2027 assessment date is promised

### Ongoing:
1. Issue facturas conforming to Reglamento de Facturación (RD 1619/2012)
2. Maintain libro de ingresos and libro de gastos (estimación directa simplificada)
3. File Modelo 303 and 130 quarterly
4. Retain invoices, tax books, asset schedules and supporting records; do not destroy them automatically after four years. LGT arts. 66–68 distinguish the ordinary four-year limitation, its start and interruption; art. 70.3 keeps evidence of older transactions while affected liabilities remain open. Any proposed destruction date is nonusable until the actual record and periods are checked. Check this point with one of our partner accountants.
5. Monitor RETA base de cotización vs actual income
6. Check whether Modelo 390 is required or a statutory exemption applies; if required its nominal period is the first 30 days of January, subject to the actual filing calendar
7. Check Modelo 347 scope, exclusions and annual counterparty totals (EUR 3,005.06 calendar-year trigger, subject to reporting exclusions); file during February following the year, with the actual calendar rollover and technical-extension rules confirmed before instructing a final day; an unverified counterparty classification is nonusable. Check this point with one of our partner accountants.
```

## When to refuse or refer

Continue unaffected schedules; every affected unresolved amount and filing/payment instruction is nonusable. Recover existing records first and ask only for the specific genuinely missing fact. Check this point with one of our partner accountants.


- **R-ES-1**: Upstream skill did not run. Name the specific skill. Continue available schedules; hold the missing output and all dependent figures as nonusable.  _(R-ES-1)_
- **R-ES-2**: Upstream self-check failed. Name the check and failed dependency; continue unaffected work, with the dependent amount nonusable.  _(R-ES-2)_
- **R-ES-3**: Cross-skill reconciliation failed. Name the specific reconciliation and describe the discrepancy. Continue unaffected work; hold the unreconciled amount and dependent return/payment as nonusable.  _(R-ES-3)_
- **R-ES-4**: Intake incomplete. Specific missing intake items prevent computation. List what is missing and ask the user for the specific data point.  _(R-ES-4)_
- **R-ES-5**: Out-of-scope item discovered during assembly. E.g., rental income requiring separate rendimiento del capital inmobiliario computation, capital gains requiring ganancias patrimoniales schedule, or imputación de rentas inmobiliarias for empty properties. Route the item to its dedicated computation and include the verified result in the final return bridge; until supplied, mark the final dependent tax/refund as nonusable. Exclusion from this worksheet is not a declaration that the income is zero or exempt.  _(R-ES-5)_

## Section 6 -- Self-checks

- **Check ES-A1**: All upstream skills executed. es-vat-return, es-income-tax, es-social-contributions all produced output. es-estimated-tax produced validated full-form output; no generic fallback.  _(Check ES-A1)_
- **Check ES-A2**: VAT records bridge to IRPF gross activity receipts with explained differences; no forced equality or EUR 1 legal tolerance.  _(Check ES-A2)_
- **Check ES-A3**: IRPF RETA expense bridges actual contributions and settled adjustments, including refund excess as income; estimates are excluded.  _(Check ES-A3)_
- **Check ES-A4**: Retenciones in IRPF match sum of all retenciones from sources. Reconcile professional, employment and capital withholding plus any evidenced art. 99.5 adjustment; no duplicate or automatic unsupported amount.  _(Check ES-A4)_
- **Check ES-A5**: Pagos fraccionados (Modelo 130) correctly credited in IRPF. Reconcile actual Q1-Q4 credits at the art. 79 differential stage; no double counting cumulative form figures or unpaid debt.  _(Check ES-A5)_
- **Check ES-A6**: Gastos de difícil justificación correctly applied (simplificada only). 2026 annual/Q4 ordinary 10% (qualifying Ceuta 15% under [DA64(1)](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764#da-18) and [DA67(1),(3) LIRPF](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764#da-21)), max EUR 3,000 combined provisions/expenses; correct positive pre-item base and incompatibility, earlier periods separately.  _(Check ES-A6)_
- **Check ES-A7**: Escala estatal + autonómica correctly applied. Correct comunidad autónoma rates used for the autonómica tramo.  _(Check ES-A7)_
- **Check ES-A8**: Vehicle IVA deduction at appropriate rate. 50% business-use presumption for the listed passenger vehicles; a different actual business share may be proved, and statutory 100% categories need their actual conditions.  _(Check ES-A8)_
- **Check ES-A9**: Home office (if claimed) correctly computed. Proportional m2 applied to eligible costs; suministros at 30% of proportional share, unless a higher or lower percentage is proved (art. 30.2.5.ª.b LIRPF, estimación directa).  _(Check ES-A9)_
- **Check ES-A10**: Retención rate correct. 7% in the period of starting a professional activity and the two following, if no professional activity was carried on in the year before the start; 15% otherwise (art. 95.1 RIRPF). Check alta date, prior activity and signed payer notification; apply any other specific art. 95 category only with its evidence.  _(Check ES-A10)_
- **Check ES-A11**: Filing calendar is complete. List nominal statutory periods and each actually confirmed campaign/calendar date; label unavailable 2027 dates and direct-debit cutoffs nonusable, not confirmed filing instructions.  _(Check ES-A11)_
- **Check ES-A12**: Reviewer brief contains legislation citations. Every position taken references the specific article of LIRPF, RIRPF, LIVA, RIVA, or relevant regulation.  _(Check ES-A12)_

## Section 7 -- Output files

- **Output files list**: The final output is three files: 1. `[client_slug]_2026_spain_master.xlsx` -- Single master workbook containing every worksheet and computation. Sheets include: Cover, Modelo 303 (Q4 or annual reconciliation), IRPF Modelo 100 (rendimiento neto, base imponible, escala, cuota, resultado), Amortisation Schedule, Gastos Detail, RETA Reconciliation, Modelo 130 (Q4 2026 + 2027 schedule), Cross-Check Summary. Use live formulas where possible -- e.g., IRPF ingresos references its own tax-book computation with a separate VAT bridge; RETA gasto references the RETA sheet total; Modelo 130 references IRPF rendimiento neto. Verify no #REF! errors. Recompute formulas and reconcile every difference; EUR 1 is not a statutory safe harbour. Mark partial/nonusable schedules on the cover and omit their final payment instructions. 2. `reviewer_brief.md` -- Single markdown file covering all sections from Section 4 above: executive summary, IVA return, IRPF, RETA, Modelo 130, cross-skill reconciliation, flags, positions, planning notes. 3. `client_action_list.md` -- Single markdown file with step-by-step actions: immediate filings and payments, quarterly calendar for 2027, ongoing compliance reminders. If execution runs out of context mid-build: produce whatever is complete, then state at the end which of the three files were not produced or are partial. Use the authorised output location and the file-delivery capability actually available in the running environment; do not assume a particular tool or path exists.  _(Section 7 -- Output files)_

## Section 8 -- Cross-skill references

- **Inputs and outputs**: Inputs: es-freelance-intake -- structured intake package (JSON); es-vat-return -- Modelo 303 box values and classification output; es-income-tax -- IRPF Modelo 100 computation output; es-social-contributions -- RETA reconciliation output; es-estimated-tax -- validated full Modelo 130 computation. Outputs: The final reviewer package. No downstream skill.  _(Section 8 -- Cross-skill references)_

## Section 9 -- Known gaps

1. PDF form filling is not automated. The reviewer uses the worksheets with the actual approved 2026 AEAT forms/campaign. This assembly does not certify final 2026 box numbers from a 2025 manual; unverified box/date instructions are nonusable pending confirmation. Check this point with one of our partner accountants.
2. E-filing is handled by the reviewer via AEAT Sede Electrónica (with certificado digital or Cl@ve), not by this skill.
3. Payment execution is the client's responsibility; the skill only provides instructions and amounts.
4. The current es-estimated-tax Guide supplies the full computation. A failed or missing companion output is a specific nonusable dependency, not permission to substitute a shortened formula. Check this point with one of our partner accountants.
5. Multi-year amortisation tracking assumes the prior year schedule is provided. If missing, recover it from records first; current acquisitions can be computed separately, but an unknown continuing asset deduction and dependent final tax are nonusable. Check this point with one of our partner accountants.
6. Rental income (rendimiento del capital inmobiliario) is out of scope.
7. Capital gains (ganancias patrimoniales) are out of scope beyond noting them as other income.
8. Imputación de rentas inmobiliarias (imputed income on empty properties) is out of scope.
9. Modelo 720 (overseas assets declaration) is out of scope.
10. The package is for tax year 2026, filed in 2027; 2027 appears only as prospective planning.
11. País Vasco and Navarra foral regimes are out of scope -- territorio común (AEAT) only.

### Change log

- **v1.1 (30 November 2026):** Reconciled actual VAT/IRPF/RETA dependencies; corrected withholding/instalment settlement, 2026 DA67 annual/Q4 allowance, vehicle evidence and B2B service classification. Removed the stale stub fallback and automatic no-penalty claim. Kept all original cases, package sections and historical worksheets; unresolved dates and particular missing outcomes are nonusable.

- **v1.0 (14 November 2026):** declared as a router with the method, refusal and Sources headings; the figures the assembly applies gathered in one linked table and re-read on BOE and AEAT on 14 November 2026; the July Modelo 349 extension added; a duplicate truncated Section 2 at the end of the file removed (its two steps are in the method order).
- **v0.2 (31 October 2026):** Moved to tax year 2026, filed in 2027. Corrected Modelo 130 citations (RIRPF arts. 109.2, 110, 111), the 70% test (prior year), the 7% withholding period, the 30% suministros scope, the Modelo 349 periods and the Group 5 maximum (26%). Removed stated 2027 IRPF campaign dates. Added worked checks and Sources.
- **v0.1 (April 2026):** Initial draft. Modelled on mt-return-assembly v0.1 adapted for Spain jurisdiction with four content skills (IVA Modelo 303, IRPF Modelo 100, RETA, Modelo 130).

## End of skill

### Historical scope and corrected destinations

The July/October v0.1 draft covered tax year 2025, Q4 2025 filed in January 2026, the 2026 IRPF campaign and a prospective 2026 quarterly calendar. Those years remain historical; this file's active tax_year remains 2026. Its quoted 30 January/30 June/5 November 2026 dates and H2 regularisation forecast are not recycled as 2027 instructions. Its 25% laptop coefficient was corrected to the official Group 5 maximum 26%; its annual Modelo 349/EUR 35,000 route is obsolete and replaced by the current monthly/quarterly conditions. The former spain-vat-return dependency is now es-vat-return. All four tax streams, four reconciliations, nine package sections, twelve checks, five refusal situations and three deliverables remain represented. No old client amount or identity was supplied in those templates.

## Worked checks

### Modelo 130 for the fourth quarter

Direct estimation, no art. 110.3.c reduction/carry, housing deduction or Ceuta/Melilla relief. EUR 40,000 is the net base after every applicable 2026 Q4 DA67 adjustment (or normal estimation with no such item), not a pre-allowance simplified base. EUR 2,000 is the proper prior-quarter deduction under art. 110.1.a, equal to payments on these stated no-reduction facts. Net income from 1 January to 31 December is EUR 40,000, retenciones for the same period are EUR 3,000 and the first three quarters' payments were EUR 2,000. Under art. 110.1.a and 110.3 RIRPF the payment is 40,000 x 20% = 8,000, less 3,000, less 2,000 = EUR 3,000. With different low-income reductions, carry, territorial or housing facts, use the full form rather than this example.

```oa-check
name: Spain 2026 Modelo 130 fourth quarter
inputs:
  net_income_to_date: 40000
  rate: 0.20
  withholdings_to_date: 3000
  prior_payments: 2000
steps:
  gross_payment: net_income_to_date * rate
  payable: gross_payment - withholdings_to_date - prior_payments
expected:
  gross_payment: 8000
  payable: 3000
```

### Hard-to-justify expenses at the cap

**Historical worksheet, superseded for 2026 annual/Q4 use:** the original EUR 60,000 input and 5%/EUR 2,000 oa-check below retain the pre-DA67 computation: EUR 3,000 uncapped, EUR 2,000 deduction, EUR 58,000 net. This is not the current 2026 filing result.

**Current 2026 annual/Q4 result, same EUR 60,000 input, outside Ceuta:** eligible positive pre-item net, combined provisions/hard expenses only, no incompatible art. 32.2.1 reduction. DA67 gives 10% = EUR 6,000, capped at EUR 3,000, leaving EUR 57,000. Do not apply a second provision deduction or reopen earlier quarter payments from this annual change.

```oa-check
name: Spain 2026 hard-to-justify expenses cap
inputs:
  net_before: 60000
  rate: 0.05
  cap: 2000
steps:
  uncapped: net_before * rate
  deduction: min(uncapped, cap)
  net_after: net_before - deduction
expected:
  uncapped: 3000
  deduction: 2000
  net_after: 58000
```


```oa-check
name: Spain 2026 DA67 hard-to-justify expenses cap
inputs:
  net_before: 60000
  rate: 0.10
  cap: 3000
steps:
  uncapped: net_before * rate
  deduction: min(uncapped, cap)
  net_after: net_before - deduction
expected:
  uncapped: 6000
  deduction: 3000
  net_after: 57000
```

## Sources

| Official source | Scope read | Read on |
|---|---|---|
| [RD 439/2007, Reglamento del IRPF](https://www.boe.es/buscar/act.php?id=BOE-A-2007-6820) | Read for arts. 30, 62.2, 95.1, 109.2, 110, 111 (Modelo 130 rate, release test, deadlines, payment split) | 2026-11-14 |
| [Ley 35/2006, Ley del IRPF](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764) | Read for art. 30.2.4.ª and 5.ª (health insurance, home utilities 30%) | 2026-11-14 |
| [LIRPF DA64(1) and (3)](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764#da-18); [DA67(1)–(3)](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764#da-21) | Selected operative Ceuta direct-estimation base, five-point increase, annual cap and Q4 application; earlier primary quotations retained | 2026-12-05 |
| [Ley 37/1992, Ley del IVA](https://www.boe.es/buscar/act.php?id=BOE-A-1992-28740) | Read for art. 95.Tres.2.ª (50% vehicle presumption) | 2026-11-14 |
| [RD 1624/1992, Reglamento del IVA](https://www.boe.es/buscar/act.php?id=BOE-A-1992-28925) | Read for art. 71.4 (Modelo 303 deadlines) and art. 81 (Modelo 349 periods, EUR 50,000) | 2026-11-14 |
| [RD 1065/2007](https://www.boe.es/buscar/act.php?id=BOE-A-2007-15984) | Read for art. 32.c (EUR 3,005.06 Modelo 347 test) | 2026-11-14 |
| [AEAT Modelo 390 filing period](https://sede.agenciatributaria.gob.es/Sede/todas-gestiones/impuestos-tasas/iva/modelo-390-iva-declaracion-resumen-anual_/plazos-presentacion.html) | Read for the Modelo 390 period, first 30 days of January | 2026-11-14 |
| [AEAT simplified depreciation table](https://sede.agenciatributaria.gob.es/Sede/ayuda/manuales-videos-folletos/manuales-practicos/folleto-actividades-economicas/3-impuesto-sobre-renta-personas-fisicas/3_5-estimacion-directa-simplificada/3_5_4-tabla-amortizacion-simplificada.html) | Read for Group 5 (26%, 10 years), page updated 30 April 2026 | 2026-11-14 |

Not yet confirmed: the 2027 IRPF campaign/second instalment, actual nonworking-day/direct-debit cutoffs and TGSS notice date are not certified here. Their final instructions remain nonusable pending the actual campaign/calendar/notice. Check this point with one of our partner accountants.


Completed applicable proof reused on 30 November: the content Guides' actual 28 October RIRPF/LIRPF/VAT quotations and RETA settlement guidance; DA67 amendment [2026 DA67 amendment](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-24701), actually read 27 November in the income-tax proof, for the 2026 annual/Q4 distinction and EUR 3,000 cap. No new independent verdict is inherited.

Targeted missing clauses read on 30 November: [LIRPF arts. 79 and 99.5](https://www.boe.es/buscar/act.php?id=BOE-A-2006-20764); [RIRPF art. 62.2](https://www.boe.es/buscar/act.php?id=BOE-A-2007-6820#a62); [RIVA arts. 71.4 and 81](https://www.boe.es/buscar/act.php?id=BOE-A-1992-28925); [RD 1065/2007 arts. 32–33](https://www.boe.es/buscar/act.php?id=BOE-A-2007-15984); [Modelo 347 period](https://www.boe.es/buscar/act.php?id=BOE-A-2008-16973#a10); [LGT arts. 23, 29, 66–68 and 70.3](https://www.boe.es/buscar/act.php?id=BOE-A-2003-23186); and the linked AEAT Modelo 390 period/technical-failure clause (its printed calendar example is January 2026, not a 2027 confirmation).

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as an asesor fiscal, gestor administrativo, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-05. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `es-return-assembly` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/es-return-assembly. If neither is available, confirm every figure against the official source pages cited above before relying on it.
