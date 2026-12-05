---
name: mx-estimated-tax
description: "Use this skill whenever asked about Mexican provisional income tax payments (pagos provisionales de ISR) for self-employed individuals and sole proprietors. Trigger on phrases like \"pagos provisionales\", \"ISR provisional\", \"estimated tax Mexico\", \"coeficiente de utilidad\", \"SAT monthly payment\", \"declaracion provisional\", \"Mexican advance tax\", \"RESICO\", or any question about monthly provisional income tax obligations under the Ley del ISR. Covers the monthly payment schedule, cumulative computation method, RESICO simplified rates, supported late-payment rules and receipt reconciliation. It supplies no actual general-regime 2026 tariff or authenticated SAT filing instructions. ALWAYS read this skill before touching any estimated tax work for Mexico."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/mx-estimated-tax"
  jurisdiction: "MX"
  tax_year: "2026"
  last_updated: "2026-12-03"
  trust_label: "Built by Michael Cutajar and the OpenAccountants team"
  review_status: "pending_review"
---

# MX Estimated Tax

## Who this applies to

**Use boundary:** The ordinary cumulative method and RESICO monthly table below have retained primary quotations. This Guide supplies no 2026 general-regime tariff, bracket/range classification or final filing amount: that ordinary outcome is withdrawn, not delegated to an unsupported calculation. Preserve the general-regime partial worksheet without treating it as tax due. A lower-coefficient reduction requires authorisation; the quoted statutory basis and one-month application timing remain below.

**Quick reference fields**

| Field | Value |
| --- | --- |
| Country | Mexico |
| Tax | Monthly provisional income tax payments (pagos provisionales de ISR) |
| Primary legislation | Ley del ISR (LISR), Arts. 106-108 (personas fisicas); Art. 14 (personas morales); Arts. 113-E to 113-J (RESICO) |
| Supporting legislation | Codigo Fiscal de la Federacion (CFF), Arts. 17-A (actualizacion), Art. 21 (recargos) |
| Authority | Servicio de Administracion Tributaria (SAT) |
| Portal | sat.gob.mx |
| Currency | MXN only |
| Payment schedule | Statutory monthly deadline: 17th of the following month, subject to the applicable date rules below |
| Computation | Cumulative YTD for the covered general business/professional regime; actual monthly qualifying receipts excluding IVA x monthly rate for eligible RESICO individuals |
| RESICO income limit | MXN 3,500,000; prior-year, commencement, additional-income and exit conditions below |
| Contributor | Open Accountants Community |
| Validated by | Pending -- requires sign-off by Mexican contador publico |
| Validation date | Pending |

## Rates, bands and thresholds

**RESICO monthly rate table**

The statute ([LISR Art. 113-E, TABLA MENSUAL](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf)) states each band as "Hasta" (up to) the upper limit: Hasta 25,000.00 at 1.00%, Hasta 50,000.00 at 1.10%, Hasta 83,333.33 at 1.50%, Hasta 208,333.33 at 2.00%, Hasta 3,500,000.00 at 2.50%. The lower bounds below are the complement of the previous row.

| Monthly income (MXN) | Rate | Source |
| --- | --- | --- |
| Up to 25,000 | 1.00% | [LISR Art. 113-E, DOF 12-11-2021 (monthly table)](https://dof.gob.mx/nota_detalle.php?codigo=5635286&fecha=12/11/2021) |
| Over 25,000.00 up to 50,000.00 | 1.10% | same |
| Over 50,000.00 up to 83,333.33 | 1.50% | same |
| Over 83,333.33 up to 208,333.33 | 2.00% | same |
| Over 208,333.33 up to 3,500,000.00 | 2.50% | same |

## The taxable base

**Conservative defaults** (practice guidance set by this skill, not statutory figures)

| Ambiguity | Default |
| --- | --- |
| Regime unclear | Confirm: general, RESICO, or persona moral before computing |
| Cumulative vs monthly isolated | ALWAYS cumulative YTD for general regime |
| Coefficient of utility uncertain | Verify the last twelve-month return filed or required, the statutory fallback and special-period facts; do not assume the immediately preceding return is usable |
| RESICO threshold exceeded | Apply the statutory next-month exit rule and establish the actual business/professional or rental destination; do not silently recompute all prior definitive months |
| CFDI status of expenses | Verify payment, business purpose, once-only deduction, required CFDI and applicable evidence exceptions, including qualifying foreign no-PE documents |

### 5.1 General regime -- cumulative method

- **Cumulative method formula** -- For the covered business/professional individual under [LISR Arts. 102, 105 and 106](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf), use effectively received income from January to the end of the month, eligible deductions for that same period, PTU actually paid in the exercise and eligible unused prior-exercise losses. Reconcile invoices to actual collection; an issued but unpaid invoice is not automatically a cash receipt.
- `taxable_base = cumulative_income - cumulative_deductions - paid_PTU - eligible_losses`; apply the tariff accumulated for the actual number of months, then subtract actual qualifying retenciones and earlier provisional payments of the same exercise. A negative payment balance produces no amount payable, not an automatic refund or final annual tax loss.
- Deduction evidence is necessary but does not by itself establish deductibility: actual payment, strict business necessity, investment rules, once-only deduction and the incorporated Art. 27 conditions apply. [RMF 2026 rule 2.7.1.14](https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/rmf/RMF_2026-DOF-28122025.pdf) permits qualifying documents from a foreign issuer without a Mexican PE, subject to its identity, date, recipient, description/value and applicable tax-detail conditions. Do not reject every such expense solely because the foreign supplier cannot issue a Mexican CFDI.

### 5.2 Progressive rate table (Art. 96 LISR, cumulative)

- **Current tariff outcome withdrawn.** No 2026 rate range, tariff-section classification, bracket, fixed quota or general-regime filing amount is supplied. The cited tariff source timed out and is not retried. An annual table or isolated salary-month table cannot substitute for the applicable January-to-month tariff.
- [LISR Art. 106](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) requires summing the Art. 96 lower limits, upper limits and fixed quotas for each month of the period, matching rows by marginal percentage; the authority calculates and publishes that tariff in DOF. The legal method is supported; the current table and filing result are outside the usable output of this Guide. Do not select a bracket or produce a filing amount from the partial worksheet.

### 5.3 RESICO -- simplified

- **RESICO simplified rule** -- Eligible individuals apply the monthly table to qualifying receipts actually collected and supported by CFDI, excluding IVA and without expense deductions. The 1%–2.5% rate applies to the whole monthly base in its band, not just the excess.
- Under [Art. 113-E](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf), prior-year qualifying income must not exceed MXN 3,500,000. A new activity uses its supported estimate; a period shorter than twelve months is annualised by receipts / days x 365. Permitted salary/interest income must also satisfy the combined prior-year ceiling. The ceiling alone is insufficient: shareholder/related-party, foreign-resident PE, preferential-regime and specified Art. 94 income exclusions apply, with only the actual [RMF 3.13.9](https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/rmf/RMF_2026-DOF-28122025.pdf) exceptions.
- If the threshold is exceeded during the year, the statutory destination applies from the following month, not the month of the crossing. Establish the actual exit/compliance facts and applicable business/professional or rental regime. A person excluded for noncompliance does not share the threshold-only re-entry rule.
- Under current RMF 3.13.7, qualifying RESICO monthly payments are definitive and the annual-return relief covers only those RESICO receipts; salary/interest annual tax is determined independently under 3.13.8. Special co-ownership/other optional annual-return rules require their own facts. Do not automatically treat RESICO payments as general-regime provisional credits.

### 5.4 Persona moral -- coefficient of utility

- **Coefficient of utility formula** -- Under [LISR Arts. 9 and 14](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf), use the fiscal profit / nominal income of the last twelve-month exercise whose return was filed or should have been filed, with the statutory member-distribution adjustment. If it yields no coefficient, use the last valid twelve-month coefficient no more than five years earlier.
- Multiply the valid coefficient by cumulative nominal income; nominal income excludes the annual inflation adjustment. Subtract eligible prior losses and applicable member distributions; paid PTU is spread equally through May–December, accumulated, limited to provisional profit and does not change the coefficient. Apply 30%, then credit earlier provisional payments and qualifying Art. 54 retentions, not arbitrary bank debits.
- Art. 14 separately excludes specified foreign-source income actually subject to foreign ISR withholding and income attributable to foreign establishments taxed there from this provisional base. This does not establish a general annual foreign-income exemption or treaty credit.
- Special commencement, second-exercise, merger, division and liquidation facts must be checked before computing a payment; no missing coefficient is replaced by a guessed SAT estimate.
- **Owner route** -- Use `mx-corporate-income-tax` for the corporate computation, with the actual coefficient and special-period facts. The workflow tier does not impose a legal restriction on who owes provisional tax.

### 5.5 Filing deadline

- **Filing deadline** -- [LISR Arts. 14, 106 and 113-E](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) ordinarily prescribe the 17th of the following month for the covered populations. Under [CFF Art. 12](https://www.diputados.gob.mx/LeyesBiblio/pdf/CFF.pdf), apply the actual nonbusiness-day/office-closure next-business-day rule and the separate Friday deadline extension for payments before authorised credit institutions. Authority general vacations are treated differently for return/payment deadlines. Verify any taxpayer-specific extension and calendar; no universal last-date calendar is inferred here.

## Deadlines and filing

The original eight stages remain an evidence-reconciliation checklist, not portal execution. Current general-regime menus, authentication alternatives, screen order, prefill and payment-reference generation instructions are withdrawn. The quoted RESICO declaration name and CFDI prefill below apply only within RMF 3.13.7; they do not prove another service's current interface.

1. Record the taxpayer and actual service/access evidence already provided; no e.firma/contrasena alternative or login procedure is established here.
2. Record the actual declaration identity. The old navigation/menu outcome is not supplied.
3. Reconcile taxpayer, tax regime, period and ISR obligation against that declaration.
4. Reconcile income, deductions where permitted, qualifying retentions and prior payments; do not put general-regime deductions into RESICO.
5. RMF 3.13.7 names “ISR simplificado de confianza. Personas físicas” and its income/expense/payment CFDI prefill. Reconcile those actual records; prefill does not establish accuracy or general-regime filing execution. No current general-regime tariff result is supplied.
6. Record an actual payment reference/linea de captura if provided; this Guide supplies no instruction to generate one or infer a payable amount from it.
7. Match actual bank settlement to the receipt/reference, taxpayer, obligation and amount; a reference alone is not payment evidence.
8. Retain the actual declaration, acknowledgement and linked settlement evidence as the audit trail.

## Penalties and interest

### 6.1 Recargos and actualizacion

**Recargos and actualizacion**

| Element | Rule |
| --- | --- |
| Actualizacion | CFF Arts. 17-A/21: use INPC for the month preceding the latest month of the period divided by INPC for the month preceding the earliest; latest published fallback if necessary, no fractions of a month, factor at least 1 |
| Recargos | CFF Art. 21, not Art. 22: ordinary late-payment rate is the annual LIF base increased by 50%, applied per month or fraction to updated unpaid tax. Enacted LIF 2026 Art. 11(I): 1.38% x 1.5 = 2.07% monthly for 2026 ordinary mora; authorised instalment rates are separate |

### 6.2 Computation

- **Late-payment computation formula** -- `factor = max(1, INPC_prior_latest_month / INPC_prior_earliest_month)`; use the legally applicable period and published-index fallback. `updated_tax = unpaid_tax x factor`; `recargos = updated_tax x sum(applicable_month_or_fraction_rates)`. The ordinary combined amount is updated tax plus recargos, with any independently applicable fine/enforcement charge assessed separately.
- [CFF Arts. 17-A and 21](https://www.diputados.gob.mx/LeyesBiblio/pdf/CFF.pdf) exclude recargos themselves, execution expenses and fines from the recargo base. The ordinary five-year duration has Art. 67 exceptions. A partial payment changes the unpaid difference; different-year rates must not be replaced with a blanket 2026 rate.
- [Enacted LIF 2026 Art. 11](https://gaceta.diputados.gob.mx/PDF/66/2025/oct/DOF07NOV2025-LeyIngresos2026.pdf) distinguishes the 1.38% prórroga base used in the ordinary CFF uplift from separately authorised instalment rates, which include updating. Do not compound the ordinary mora rate or combine the two regimes.

### 6.3 Multas (fines)

**Multas (fines)**

| Violation | Fine range |
| --- | --- |
| Failure to declare an obligation: CFF Art. 81(I)/82(I)(a), compiled amounts updated DOF 28-12-2025 | MXN 2,050.00 -- MXN 25,360.00 per obligation not declared; the specified additional-tax supplementary return within six months can also attract this fine. Different demand/electronic-filing infractions have different provisions |
| Failure to quote the required RFC key or using one not assigned by the authority in a declaration: CFF Art. 79(IV)/80(III)(a), not a generic return-error fine | Statutory wording: between 2% of declared contributions and MXN 10,790.00; the percentage result is at least MXN 4,310.00 and at most MXN 10,790.00 (compiled 2026 amounts) |

These are offence-specific statutory ranges only. Actual liability, spontaneous-compliance or other relief, demand/stage treatment and a case-specific sanction amount are withdrawn from this method; no fine or relief entitlement may be inferred from these ranges alone. [Current compiled CFF Arts. 79–82](https://www.diputados.gob.mx/LeyesBiblio/pdf/CFF.pdf).

## Cross-border points

- Under [LISR Art. 106](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf), a persona moral paying the covered individual's professional fees withholds 10% without deductions; the actual qualifying retention is credited in the provisional computation. Art. 113-J instead requires the persona moral paying eligible RESICO business/professional/rental receipts to withhold 1.25% excluding IVA and remit by the following 17th; the recipient considers that retention in the monthly RESICO payment. Confirm payer, activity and actual retention evidence; neither rate follows from a bank narration alone.
- Permanent establishment and treaty-credit questions are outside this skill (see the refusal catalogue and mx-cross-border).

## Worked examples

### Example 1 -- General regime cumulative (Q2 month)

**Input:** Cumulative income (Jan-May) = MXN 250,000. Cumulative deductions = MXN 80,000. Retenciones YTD = MXN 5,000. Prior payments (Jan-Apr) = MXN 15,000.

**Computation:**
- Taxable base = MXN 250,000 - MXN 80,000 = MXN 170,000
- No bracket, fixed quota or cumulative ISR is selected: the current January–May tariff and actual filing amount are withdrawn from this method.
- Subtract retenciones MXN 5,000
- Subtract prior payments MXN 15,000
- Algebraic reconciliation only: max(0, independently established cumulative ISR - MXN 5,000 - MXN 15,000), conditional on actual credit evidence. The 170,000 partial base is not an ISR amount; no actual May payment is determined. No unprovided PTU or loss is invented.

### Example 2 -- RESICO monthly

**Input:** Monthly income = MXN 40,000.

**Computation:** If the unchanged MXN 40,000 is eligible monthly collected income excluding IVA, the rate over MXN 25,000.00 up to 50,000.00 is 1.10%; gross monthly ISR = MXN 440. The original amount is before any actual Art. 113-J retention. No payer type, retention or regime eligibility is invented.

### Example 3 -- Negative cumulative result

**Input:** Cumulative deductions exceed income YTD.

**Output:** A nonpositive cumulative tax calculation has no provisional payment balance. Later months recompute the same exercise cumulatively. This is not yet a final annual tax loss: Art. 109 governs eligible annual loss determination, updating, ten-year use, forfeiture of usable amounts and restriction to the same activities.

```oa-check
name: RESICO monthly 40000
inputs:
  income: 40000
steps:
  - rate: 0.011
  - payment: income * rate
expected:
  payment: 440
```

```oa-check
name: RESICO monthly 83333
inputs:
  income: 83333
steps:
  - rate: 0.015
  - payment: income * rate
expected:
  payment: 1249.995
```

The second oa-check preserves the original MXN 83,333 input and raw MXN 1,249.995 multiplication subtotal. It is not a ruling on fiscal currency rounding or the final amount to file; apply the actual required rounding only after the supported liability is established.

### Example 4 -- Bank statement classification

**Input line:** `17.02.2025 ; SAT PAGO PROVISIONAL ISR ENE 2025 ; CARGO ; -3,500.00 ; MXN`

**Classification:** Candidate January 2025 ISR provisional payment; retain the exact historical date, description and MXN -3,500.00. Confirm the taxpayer, declaration and payment reference before final classification. If it is the taxpayer's own ISR, Art. 103 incorporates Art. 28's nondeductible expenses/investments, so it is not a deductible business expense; reconcile it as the actual tax payment rather than deducting the bank debit.

## Ask the client first

### Required inputs

- **Minimum viable inputs** -- tax regime, monthly/cumulative income and deductible expenses (with required CFDI or qualifying foreign no-PE issuer evidence), prior payments made, retenciones received. (Minimum viable)
- **Recommended inputs** -- prior year annual return (for coefficient of utility for personas morales), loss carryforwards, PTU paid. (Recommended)
- **Ideal inputs** -- complete monthly accounting with CFDI, prior year Declaracion Anual, SAT portal access for pre-filled data. (Ideal)
- **Refusal policy if minimum is missing** -- SOFT WARN. Without income and expense figures, the cumulative computation cannot proceed.

### Refusal catalogue

- **R-MX-ET-1 -- Corporate estimated tax (personas morales general)** -- Trigger: client is a persona moral using coefficient of utility. Message: "Route the corporate computation to mx-corporate-income-tax. Establish the statutory usable return/coefficient and special-period facts under Art. 14; Tier 2 is a workflow label, not a legal condition."
- **R-MX-ET-2 -- Cross-border PE issues** -- Trigger: an actual disputed fixed-place or dependent-agent establishment determination. Message: "This Guide does not determine that establishment or attribution dispute. Check this point with one of our partner accountants."
- **R-MX-ET-3 -- Treaty credit timing** -- Trigger: a specific disputed dual-country charge or conflicting treaty-credit timing. Message: "This Guide supplies no treaty-credit computation or ordinary credit-timing instruction. The specific dual-country allocation dispute needs specialist determination. Check this point with one of our partner accountants."

## Section 3 -- Payment pattern library

This is a candidate-matching library for review, not a deterministic tax classifier. A SAT/HACIENDA/SHCP name or linea de captura can concern other taxes. Match taxpayer, obligation, declaration period, actual payment reference and amount before recognising an ISR provisional payment.

### 3.1 SAT provisional payment debits

**SAT provisional payment debits**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SAT, SERVICIO DE ADMINISTRACION TRIBUTARIA | Tax unknown; inspect receipt | Confirm obligation/reference; timing alone is insufficient |
| ISR PROVISIONAL, PAGO PROVISIONAL | Candidate provisional payment | Confirm ISR, taxpayer and declaration, not just description |
| LINEA DE CAPTURA followed by digits | Tax unknown; inspect receipt | Establish issuing authority, tax, period and settlement |
| DECLARACION PROVISIONAL | Tax unknown; inspect receipt | Filing description is not proof of ISR or actual payment |
| HACIENDA, SHCP | Tax unknown; inspect receipt | Confirm actual tax and linked declaration |

### 3.2 Timing-based identification

**Timing-based identification**

| Debit date range | Income month covered | Confidence |
| --- | --- | --- |
| 1st -- 20th of month | Possible prior month | Intake clue only; confirm actual declared period |
| After 17th with surcharge | Possible late payment | Check actual extended due date, tax and charge; flag for reviewer |

### 3.3 Related but NOT ISR provisional payments

**Related but NOT ISR provisional payments**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| IVA, IVA PROVISIONAL | EXCLUDE | VAT provisional payment |
| IMSS, CUOTA OBRERO PATRONAL | EXCLUDE | Social security |
| ISN, IMPUESTO SOBRE NOMINAS | EXCLUDE | Payroll tax |
| ISR RETENIDO, RETENCION ISR | EXCLUDE | Withholding payment (employer) |
| DECLARACION ANUAL | EXCLUDE | Annual return payment |
| RECARGOS, ACTUALIZACION | EXCLUDE | Surcharges/inflation adjustment |
| MULTA SAT | EXCLUDE | Fine |
| PTU | EXCLUDE | Profit sharing payment |

### 3.4 Payment references

**Payment references**

| Reference pattern | Treatment | Notes |
| --- | --- | --- |
| Linea de captura + period reference | Tax unknown; inspect receipt | Confirm actual tax, declaration/reference and settlement; no universal format asserted |
| RFC + ISR + month/year | Candidate ISR payment | Self-identified only; reconcile period, taxpayer and obligation |

## Section 8 -- Edge cases

No prior-year return does not justify a guessed coefficient. [Art. 14](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) excludes provisional declarations in the commencement exercise and provides a second-exercise first payment covering months one, two and three using the first exercise's coefficient even if shorter than twelve months. Merger/division commencement has specific payment rules and cannot inherit an ordinary start-up exemption. Establish the actual formation/reorganisation facts; no exceptional computation is supplied without those facts and the complete applicable conditions.

## Section 8 -- Edge cases

Exceeded MXN 3.5M threshold: Art. 113-E's exit is from the following month into the applicable business/professional or rental regime. Establish the crossing month and actual destination. Do not claim a same-month switch or automatically recast prior definitive RESICO monthly payments.

## Section 8 -- Edge cases

No positive payment balance: retain the cumulative figures for subsequent within-year recomputation. An annual loss carryforward is determined separately under Art. 109; it is not created by a negative month alone.

## Section 8 -- Edge cases

No positive payment balance where qualifying retentions exceed calculated cumulative tax. Preserve actual retentions for subsequent cumulative reconciliation; do not claim an automatic refund, a separate transferable credit or double credit for an amount already used. Annual credit/refund rules are separate.

## Section 8 -- Edge cases

[Art. 14(b)](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) permits an application for a lower coefficient from the second half where the otherwise required coefficient exceeds the expected current-exercise coefficient; it requires authorisation, not a unilateral reduction. If authorised payments prove insufficient, the statutory differential recargos and supplementary return apply. The [SAT application guidance](https://www.sat.gob.mx/gobmx/Paginas/ficha_29_isr.html), citing Reglamento Art. 14, requires the application one month before the date the requested reduced provisional payment must be remitted; for several payments, one month before the first. Its acknowledgement is followed by an authorisation, information request or rejection; an acknowledgement alone is not permission. No authenticated current submission-channel execution is supplied. Retain the actual taxpayer documents and competent authorisation before using a reduced payment.

## Section 9 -- Self-checks

Before delivering output, verify:

- [ ] Correct regime identified (general, RESICO, persona moral)
- [ ] Cumulative method applied for general regime (not monthly isolated)
- [ ] Prior payments and retenciones subtracted
- [ ] Actual cumulative tariff for the relevant period and year verified: current scope is 2026; the 2025 bank case stays historical. The missing 2026 table blocks a filing result
- [ ] RESICO rates and MXN 3.5M threshold checked
- [ ] Filing deadline is 17th (not end of month)
- [ ] Deductibility/payment/required CFDI or qualifying foreign-document exception verified
- [ ] Actualizacion included in late payment computation
- [ ] Loss carryforwards and PTU accounted for
- [ ] Output labelled as estimated until contador publico confirms

## Section 10 -- Test suite

### Test 1 -- RESICO monthly

**Input:** Monthly income MXN 40,000.
**Expected:** Conditional eligible collected ex-IVA base: rate 1.10%, gross ISR MXN 440 before actual retentions; eligibility and payer facts must be supplied.

### Test 2 -- RESICO threshold exceeded

**Input:** Cumulative income hits MXN 3.6M.
**Expected:** Identify the actual crossing month. Exit from the following month into the statutory regime that applies; no invented same-month switch, retroactive general-method calculation or eligibility fact.

### Test 3 -- Negative cumulative result

**Input:** Cumulative deductions > income.
**Expected:** No positive provisional balance; later months use cumulative recomputation. An annual carryforward requires the separate Art. 109 conditions.

### Test 4 -- Retenciones exceed ISR

**Input:** Provisional ISR = MXN 5,000. Retenciones YTD = MXN 6,000.
**Expected:** No positive payment balance; the arithmetic difference is MXN 1,000. Reconcile the full actual qualifying cumulative retentions in subsequent calculations without double use; this difference is not an automatic refund or newly created standalone credit.

### Test 5 -- Late payment

**Input:** MXN 3,500 due 17 Feb. Paid 17 Apr. INPC ratio = 1.008. Recargo rate = 1.47%.
**Expected:** Preserve the original undated, hypothetical 1.47% input: MXN 3,500 x 1.008 = MXN 3,528; with the original assumed two chargeable periods, MXN 3,528 x 1.47% x 2 = MXN 103.72 after currency rounding. This is arithmetic, not proof of that rate, actual INPC indices or chargeable-period count for a real due/payment calendar. If both chargeable periods were ordinary 2026 mora, the supported 2.07% rate would instead give MXN 146.06, and MXN 3,674.06 including updated principal, conditional on that same factor and period count. Establish the actual year, extended due date, prior-month INPC indices and months/fractions under CFF 21 before using a filing amount. No historical input is silently replaced.

### Test 6 -- First year persona moral

**Input:** New company, no prior annual return.
**Expected:** Check whether this is an ordinary commencement exercise or a merger/division/special regime; use the supported Art. 14 commencement/second-exercise rules, not a guessed SAT coefficient. No exceptional computation is supplied without the actual formation/reorganisation facts and complete applicable conditions.

## Prohibitions

- NEVER compute pagos provisionales using monthly isolated method for general regime -- ALWAYS cumulative YTD
- NEVER forget to subtract prior payments from the cumulative result
- NEVER ignore RESICO eligibility/combined-income/exit conditions; apply the statutory following-month consequence of a threshold breach
- NEVER use a coefficient without verifying the statutory last usable twelve-month return, fallback and special-period facts
- NEVER ignore actualizacion when computing late payment charges
- NEVER deduct expenses without the applicable statutory evidence and payment conditions; apply the actual foreign no-PE document exception where eligible
- NEVER present amounts as definitive -- advise confirmation with contador publico

## Sources

| Source | URL | Read on |
|---|---|---|
| DOF 12-11-2021, reform decree adding RESICO, read for LISR Art. 113-E (monthly RESICO table, payment by the 17th) | https://dof.gob.mx/nota_detalle.php?codigo=5635286&fecha=12/11/2021 | 2026-11-14 |
| Ley del Impuesto Sobre la Renta, consolidated (Cámara de Diputados, last reform DOF 01-04-2024), Arts. 14, 96, 106-108, 113-E to 113-J | https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf | 2026-10-28 |
| Código Fiscal de la Federación, consolidated (Cámara de Diputados, last reform DOF 09-04-2026), Arts. 17-A, 21, 22, 79 fr. IV, 80 fr. III a, 81 fr. I, 82 fr. I a (multas actualizadas DOF 28-12-2025) | https://www.diputados.gob.mx/LeyesBiblio/pdf/CFF.pdf | 2026-10-31 |
| SAT, Resolución Miscelánea Fiscal 2025, Anexo 5 (updated fine amounts for CFF infractions) | http://omawww.sat.gob.mx/normatividad_RMF_RGCE/Paginas/documentos2025/rmf/anexos/Anexo5_RMF2025-30122024.pdf | 2026-11-02 |

Not yet confirmed, and therefore withdrawn from the usable method: the 2026 general-regime tariff/range/table classification and filing result, current general portal screens/authentication/execution, and case-specific fine/relief determination. No usable instruction or amount for these is supplied. The original source-failure history remains recorded; no source was retried. RESICO declaration name and CFDI prefill are supported only within RMF 3.13.7's scope. The 1.47% in Test 5 remains an undated hypothetical input, while ordinary 2026 mora is supported by CFF 21/LIF 11. No missing eligibility, prior payment or actual calendar fact is inferred.

Actual 1 December 2026 source reuse/targeted reads:

| Source / actual scope | URL | Read on |
|---|---|---|
| Current LISR: reused completed Arts. 9/14 coefficient, 102/105/106/109 individual method, 113-E/J eligibility/monthly/retentions; newly read only Art. 14 continuation (commencement, exclusions and lower-coefficient authorisation) | https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf | 2026-12-01 |
| Current CFF: reused Arts. 12/17-A/21; newly read 79(IV)/80(III)(a)/81(I)/82(I)(a), including current compiled fine amounts and update notes | https://www.diputados.gob.mx/LeyesBiblio/pdf/CFF.pdf | 2026-12-01 |
| Enacted LIF 2026 Art. 11: retained actual prórroga/instalment rate quotations; ordinary mora derived with CFF 21 | https://gaceta.diputados.gob.mx/PDF/66/2025/oct/DOF07NOV2025-LeyIngresos2026.pdf | 2026-12-01 |
| SAT lower-payment application: one-month timing, first-of-several condition, acknowledgement versus authorisation and cited Art. 14 statutory basis; no authenticated channel operation tested | https://www.sat.gob.mx/gobmx/Paginas/ficha_29_isr.html | 2026-12-01 |
| RMF 2026 rules 2.7.1.14, 3.13.7–9: retained actual foreign-document/definitive RESICO monthly/eligibility exceptions; applicable operative amendment lists checked in the income-tax proof | https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/rmf/RMF_2026-DOF-28122025.pdf | 2026-12-01 |

The earlier source rows are historical provenance, not a new whole-source read. The stopped tariff URL and unquoted table classifications are not served as supporting sources; their exact original history is preserved privately. No retry, archive fallback or alternate access occurred.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a contador publico or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

The most up-to-date, verified version of this skill is maintained by the OpenAccountants network. Log in to access the latest version, request a professional review from a licensed accountant, and track updates as tax law changes.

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

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `mx-estimated-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/mx-estimated-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
