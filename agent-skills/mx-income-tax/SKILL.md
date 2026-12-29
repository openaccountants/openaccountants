---
name: mx-income-tax
description: "Use this skill whenever asked about Mexican individual income tax (ISR) for self-employed individuals (personas físicas con actividades empresariales y profesionales). Trigger on phrases like \"how much tax do I pay in Mexico\", \"ISR\", \"Declaración Anual\", \"pagos provisionales\", \"actividades profesionales\", \"honorarios\", \"RESICO\", \"deducciones personales\", \"deducciones autorizadas\", \"retenciones\", \"RFC\", \"income tax return Mexico\", \"SAT\", \"CFDI honorarios\", \"comprobante fiscal\", or any question about filing or computing income tax for a self-employed or freelance client in Mexico. This Guide covers the general-regime taxable-base and credit framework, supported expense conditions, professional-fee withholding and eligible RESICO monthly payments. It does not supply a verified dated general-regime tariff or a filing-ready general-regime tax amount. Personal deductions are limited by the explicit boundaries below. ALWAYS read this skill before touching any Mexican income tax work."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/mx-income-tax"
  jurisdiction: "MX"
  tax_year: "2026"
  last_updated: "2026-12-19"
  trust_label: "Built by Michael Cutajar and the OpenAccountants team"
  review_status: "pending_review"
---

# MX Income Tax

> **Tax year 2026, with historical 2025 cases retained.** This Guide supplies the supported cash-income, expense, withholding and eligible RESICO monthly method. It does not supply verified 2025/2026 general-regime tariffs, indexed funeral/retirement or relative-income allowances, tuition relief, own-IMSS enrolment/deduction, or penalty calculations. Those outcomes are withdrawn from its usable method. Affected case figures and working papers below are arithmetic records only, not filing results or regime recommendations. RMF 2026 rule 3.13.7 makes eligible RESICO monthly payments definitive and relieves the corresponding annual return; the statutory annual illustration is separate.

Tax year: the calendar year. Currency: Mexican peso (MXN). The Servicio de Administración Tributaria (SAT) administers ISR and IVA.

## Who this applies to

Self-employed individuals (personas físicas con actividades empresariales y profesionales) resident in Mexico: freelancers and professionals paid by honorarios, taxed either under the Régimen de Actividades Empresariales y Profesionales (Régimen General) or, if eligible, under RESICO. Employment income, rental income (Capítulo III) and companies are handled elsewhere or flagged (see the refusal and Tier 2 catalogues below).

### Key Legislation

- **Key Legislation**: LISR, Title IV, Chapter II, Section I (general business/professional income) and Section IV (RESICO); Arts. 103–106/109, 113-E–J, 150–152. Art. 105 incorporates specified Art. 27 requirements; Art. 103 applies Art. 28 non-deductibles. RMF 2026 rules 2.7.1.14, 3.13.5/7/8/9 and its RIF transition provisions qualify the statutory method. The quoted sources/read scopes are listed below.

## Rates, bands and thresholds

### ISR Annual Brackets 2026 (Personas Físicas: Régimen General)

No 2026 tariff is supplied. The previous eleven-band schedule is withdrawn from the usable calculation because its dated operative quotation is unavailable. Do not select a 2026 band, compute a general-regime filing amount or recommend a regime using this Guide's historical coefficients.

### ISR Annual Brackets 2025 (Personas Físicas: Régimen General)

No 2025 tariff is supplied. The previous eleven-band schedule is likewise withdrawn. The 2025 case and worksheet inputs remain historical arithmetic records, not an approved tariff or tax balance.

- **General calculation framework:** once the applicable dated tariff is independently established, use its fixed fee plus the excess of the supported taxable base over its lower limit multiplied by its rate. This Guide does not furnish those tariff inputs.

LISR Art. 152 provides the cumulative-inflation trigger of more than 10% and next-year commencement; that clause alone does not establish a particular year's published tariff. For general professional income, Art. 106 uses cumulative January-to-payment-month receipts, deductions, paid PTU and eligible prior losses, then the corresponding cumulative tariff built from Art. 96; credit prior provisional payments and eligible withheld ISR. Do not apply a single standalone monthly salary table to the whole cumulative base. The missing dated tariff proof also prevents a filing-ready monthly amount here.

RESICO eligibility/monthly table: LISR Art. 113-E; statutory annual table: Art. 113-F, subject to RMF 3.13.7. Professional-fee withholding by personas morales: Art. 106 (10%) or Art. 113-J (1.25% for RESICO). IVA classification is separate; 16% is the ordinary taxable rate, not a rule that every professional service is taxable.

### RESICO (Régimen Simplificado de Confianza): Alternative

**2026 RESICO statutory annual rate schedule (Art. 113-F)**

RMF 2026 rule 3.13.7 relieves eligible taxpayers of the annual return for RESICO income. The table alone does not establish a filing obligation.

| Annual Income (MXN) | RESICO Rate | Source |
| --- | --- | --- |
| Up to 300,000 | 1.00% | [LISR Art. 113-F](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) |
| Over 300,000.00 up to 600,000.00 | 1.10% | same |
| Over 600,000.00 up to 1,000,000.00 | 1.50% | same |
| Over 1,000,000.00 up to 2,500,000.00 | 2.00% | same |
| Over 2,500,000.00 up to 3,500,000.00 | 2.50% | [LISR Art. 113-F](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) · [2021 decree, Art. 113-F, TABLA ANUAL](https://sidof.segob.gob.mx/notas/docFuente/5635286) |

For 2026, the statutory table (LISR Art. 113-F, TABLA ANUAL) states each band as "Hasta" (up to) the upper limit shown: Hasta 300,000.00 at 1.00%, Hasta 600,000.00 at 1.10%, Hasta 1,000,000.00 at 1.50%, Hasta 2,500,000.00 at 2.00%, Hasta 3,500,000.00 at 2.50%. The lower bounds in the table above are the complement of the previous row, not separate statutory figures.

- **2026 eligibility.** Art. 113-E permits qualifying business, professional or leasing individuals whose relevant prior-year income did not exceed MXN 3,500,000. New starters estimate the limit and annualise a short operating period by income ÷ days × 365. Salary and interest may coexist only within the statutory combined-income condition. Shareholders, related parties, nonresident permanent establishments, preferential-regime income and Art. 94 III–VI assimilated income have exclusions; RMF 3.13.9 has narrowly specified nonprofit/cooperative/credit-union exceptions with an evidenced clarification procedure. Income alone does not establish eligibility.
- **2026 monthly cash basis.** Use receipts actually collected and documented by CFDI, excluding IVA, with no expense deduction. The monthly Art. 113-E table is 1% up to MXN 25,000; 1.1% to 50,000; 1.5% to 83,333.33; 2% to 208,333.33; 2.5% to 3,500,000, subject to the annual eligibility/exit rules. Apply the rate for that month's actual receipts to that whole month's base, not its excess and not an annual-income-derived rate.
- **2026 settlement.** RMF 2026 rule 3.13.7 treats these monthly payments as definitive and relieves the annual return for RESICO income only. Salary/interest annual tax is determined independently under rule 3.13.8; the stated copropietario options and PTU calculation are separate. The statutory Art. 113-F table remains above for its actual applicable scope, not as a substitute for definitive monthly payments.
- **Company withholding:** Art. 113-J requires a persona moral to withhold 1.25% of the payment excluding IVA; that withholding is creditable against the monthly payment. Separate IVA retention may also apply.
- **2026 exit and re-entry.** If receipts exceed MXN 3,500,000, file the 28/CFF update and switch to the applicable business or letting regime from the following month. Under RMF 3.13.5 option I, taxpayers who complied with RESICO obligations the previous year may keep earlier definitive payments and report only the remaining months in their provisional and annual returns for the new regime. Under option II, if earlier payments are not treated as definitive, calculate from January through the payment month using the corresponding deductions and Art. 106 tariff, crediting earlier RESICO payments once. Apply the appropriate business or letting rules in subsequent months. Re-entry after an income-limit exit requires compliance and meeting the prior-year limit. Exit for breach of tax obligations bars re-entry.

**From 1 January 2027**, the [reform decree, Art. Primero and Transitorio Único](https://dof.gob.mx/nota_detalle_popup.php?codigo=5803758) amends Art. 113-F. Use the table above only for 2026. Establish the 2027 annual calculation, eligibility, monthly payments, relief and exit rules separately.

### Retenciones (Withholding by Clients)

| Client Type | Withholding on Honorarios CFDI | Source |
|---|---|---|
| Persona moral, professional payee in Régimen General | 10% ISR on the professional payment before IVA, as a provisional credit; actual evidence required | [LISR Art. 106](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) |
| Persona moral, eligible RESICO payee | 1.25% ISR excluding IVA, credited monthly | [LISR Art. 113-J](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) |
| Persona moral paying qualifying personal independent services supplied by a persona física | Separately, two thirds of the IVA actually transferred/paid under RLIVA Art. 3; at 16% this is a derived 10.666…% of the fee base | [SAT, RLIVA Arts. 1 III and 3 I(a)](https://wwwmat.sat.gob.mx/cs/Satellite?blobcol=urldata&blobkey=id&blobtable=MungoBlobs&blobwhere=1461173823897&ssbinary=true) · [LIVA Art. 1, ordinary rate](https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf) |
| Persona física with business activity | Arts. 106/113-J do not impose the same professional-fee withholding merely because the customer carries on business; identify any distinct applicable provision | [LISR Arts. 106/113-J](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) |
| Persona física consumer | No withholding under these professional-fee provisions | [LISR Arts. 106/113-J](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) |

Keep the full earned fee as income and record the actual ISR credit separately. A net bank receipt cannot safely be divided by 0.9: IVA, IVA retention, ISR retention and platform fees may all change the settlement. Match the CFDI/settlement first. The statutory Art. 106 certificate may be evidenced by the supplier's compliant CFDI expressly showing the withheld amount under its stated exception; do not demand a second certificate in every case.

### IVA on Professional Services

- **Standard taxable rate:** 16%; classify the actual supply first. Qualified professional medical services meeting LIVA Art. 15 conditions are exempt; a foreign payer or a bank narration alone does not establish an export/zero rate.
- **ISR treatment:** separate output IVA from the professional fee. Creditable input IVA is separate from the deductible cost; LISR Art. 28 XV permits an exception for noncreditable IVA on otherwise deductible expenses/investments. Do not strip every expense's IVA automatically. Reconcile tax-exempt, mixed and partly deductible costs using the actual invoice and credit entitlement.

## The taxable base

### Income Patterns

**Income Patterns**

| # | Narration Pattern | Tax Line | Notes |
| --- | --- | --- | --- |
| I-01 | `TRANSFERENCIA DE [client]` / `SPEI DE [client]` | Gross income (ex-IVA) | SPEI (Mexican interbank transfer) from client |
| I-02 | `CoDi COBRO [client]` / `CODI PAGO RECIBIDO` | Gross income (ex-IVA) | CoDi (Cobro Digital) QR/NFC payment from client |
| I-03 | `MERCADO PAGO RETIRO` / `MERCADOPAGO DEPOSITO` | Reconcile fee, IVA, retention and cash receipt | Mercado Pago settlement required; do not invent a fee or gross-up |
| I-04 | `STRIPE PAYMENTS MEXICO` / `STRIPE PAYOUT MXN` | Reconcile gross customer receipts and settlement | Identify actual fee/supplier and qualifying invoice, including applicable foreign-document rule |
| I-05 | `PAYPAL RETIRO` / `PAYPAL TRANSFER` | Reconcile underlying income and cash receipt | Payer country/payment platform alone does not determine income source or IVA |
| I-06 | `DEPOSITO [client]` / `ABONO [client]` | Gross income (ex-IVA) | Generic bank deposit from client |
| I-07 | `RETENCION ISR 10%` (annotation on CFDI) | Tax credit, not income reduction | Withholding by PJ client; gross up received amount |
| I-08 | `DEVOLUCION SAT` / `SALDO A FAVOR ISR` | Investigate actual tax refund | Reconcile assessment/tax account; do not classify by narration alone or double-count a receipt |
| I-09 | `DEPOSITO IVA RETENIDO` (from client) | Reconcile actual IVA retention | Retention is normally part of the client's settlement, not automatically a separate bank deposit |
| I-10 | `ARRENDAMIENTO RECIBIDO` | Rental income: Capítulo III | Separate from Capítulo II professional income |

### Expense Patterns (Deducciones Autorizadas, require CFDI)

**Expense Patterns (Deducciones Autorizadas, require CFDI)**

Narrations below are classification prompts, not proof of income or deduction. General-regime income follows actual receipt under Art. 102, including business advances, with the statutory cheque/extinguishment rules. Separate own transfers/loans and obtain their evidence. Expenses must be indispensable for the taxable activity, actually paid subject to the investment exception, deducted once, and supported under Arts. 103–105/27. Allocate private/mixed use; software/equipment classified as investments follows its applicable depreciation treatment. A domestic CFDI is not universally required from a foreign supplier without a Mexican PE: RMF 2.7.1.14 permits qualifying foreign documents showing issuer identity/address/TIN where applicable, place/date, recipient RFC/name, supply particulars, value and the applicable tax/retention detail. Verify the full conditions; a bank narration or PDF label alone is insufficient.

| # | Narration Pattern | Tax Line | Notes |
| --- | --- | --- | --- |
| E-01 | `RENTA OFICINA` / `ARRENDAMIENTO OFICINA` | Rent, deductible (professional use) | Require CFDI arrendamiento from landlord |
| E-02 | `CFE ENERGIA ELECTRICA` / `CFE PAGO` | Utilities, deductible (professional proportion) | CFE = Comisión Federal de Electricidad; require CFDI |
| E-03 | `TELMEX` / `IZZI` / `TOTALPLAY` / `MEGACABLE` | Internet/phone, deductible (professional %) | Require CFDI; document business percentage |
| E-04 | `TELCEL` / `AT&T MEXICO` / `MOVISTAR MEXICO` | Mobile, deductible (professional %) | Require CFDI factura |
| E-05 | `ADOBE` / `MICROSOFT 365` / `GOOGLE WORKSPACE` | Software, deductible | Require CFDI or foreign CFDI equivalent |
| E-06 | `CONTADOR` / `DESPACHO CONTABLE` / `CPA` | Accounting fees, deductible | Require CFDI servicios profesionales |
| E-07 | `AEROMEXICO` / `VOLARIS` / `VIVAAEROBUS` | Air travel, deductible (business) | Require CFDI or factura; business purpose needed |
| E-08 | `HOTEL` / `RESERVACION HOTEL` / `AIRBNB` | Accommodation, deductible (business travel) | Require CFDI; meals follow E-09 |
| E-09 | `RESTAURANTE` / `ALIMENTOS` | Meals: 8.5% deductible (Art. 28 fr. XX LISR) | 91.5% of restaurant consumption is non-deductible; the 8.5% is deductible only if paid by credit, debit or service card or SAT-authorised e-wallet |
| E-09a | `VIATICOS` / `GASTOS DE VIAJE` | Travel expenses (viáticos): deductible only for hospedaje, alimentación, transporte, temporary use of automobiles and kilometraje paid to the beneficiary, and only outside a 50 km band around the taxpayer's establishment (Art. 28 fr. V LISR) | Beneficiary must have an employment relationship with the taxpayer or be rendering professional services; supported by CFDI in Mexico or comprobatoria documentation abroad; the alimentación portion is deductible only up to MXN 750.00 per day per beneficiary in Mexico, MXN 1,500.00 abroad (Art. 28 fr. V LISR); meal proof must be accompanied by hotel or transport evidence. If only transport evidence accompanies it, payment must be by the traveller's credit card |
| E-10 | `COMBUSTIBLE` / `GASOLINA` / `PEMEX` / `OXXO GAS` | Fuel, deductible (vehicle proportion) | Require CFDI with valid, unsuspended supplier permit; use the statutory payment methods in T1-MX-6, including a nominative cheque. Only an actually established applicable authority release changes that payment requirement |
| E-11 | `SEGURO VEHICULO EMPRESARIAL` | Vehicle insurance, deductible (proportion) | Business use proportion |
| E-12 | `PAGO PROVISIONAL ISR SAT` / `LINEA DE CAPTURA` | Pago provisional: NOT deductible | ISR advance payment; not an expense |
| E-13 | `PAGO IVA SAT` | IVA payment: NOT deductible | Separate tax |
| E-14 | `IMSS VOLUNTARIO` | Record the payment; no own-IMSS deduction supplied | Neither enrolment liability nor deductibility of this payment is determined here; employer quotas are a different rule |
| E-15 | `CAPACITACION` / `CURSOS` / `DIPLOMADO` | Training, deductible | Require CFDI; professional development |
| E-16 | `PAPELERIA` / `MATERIAL OFICINA` | Office supplies, deductible | Require CFDI; small amounts deductible with CFDI |
| E-17 | `COMISION BANCARIA` / `CUOTA ANUAL TARJETA` | Bank commissions, deductible | Require bank CFDI; professional account fees |

### Deducciones Personales (in Declaración Anual, not Cap. II expenses)

**Deducciones Personales (in Declaración Anual, not Cap. II expenses)**

| # | Type | Cap |
| --- | --- | --- |
| DP-01 | Gastos médicos, dentales, hospitalarios | Ordinary overall cap applies; qualified title, eligible taxpayer/spouse/concubine/direct-line relative, statutory relative-income condition and permitted noncash payment required |
| DP-02 | Primas de seguros de gastos médicos | Overall cap; beneficiary taxpayer/spouse/concubine/direct-line relatives (Art. 151 VI) |
| DP-03 | Gastos funerarios | No funeral allowance calculation is supplied. The indexed sublimit and relative-income dependency are not established here; retain payment and beneficiary facts without claiming a deduction |
| DP-04 | Donativos (donations to authorized entities) | Nononerous authorised donations: 7% of prior-year taxable income before personal deductions; government portion 4% within that 7%, also within overall cap; related-party reversal condition |
| DP-05 | Crédito hipotecario interest | Own-home acquisition through a financial-system institution. Art. 151 IV sets a 750,000 UDI limit on total credit for the property. Apply the balance and proportional interest rules below. [LISR art. 151 IV](https://wwwmatnp.sat.gob.mx/articulo/82615/articulo-151) and [RLISR art. 254](https://wwwmat.sat.gob.mx/articulo/22623/articulo-254) · [LISR Art. 151 IV, property limit](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) |
| DP-06 | Colegiaturas (education) | No tuition benefit, level-specific cap or higher-level rule is supplied. Record education costs separately; do not deduct them using this Guide |
| DP-07 | Aportaciones complementarias / voluntarias de retiro (AFORE, planes personales) | Art. 151 V contains a 10%-of-taxable-income limit and a separate indexed subcap; no final retirement allowance is calculated here because that subcap is not established. The qualified-plan conditions below remain relevant; this item is outside the overall cap |

**Mortgage interest for 2026.** For a single peso mortgage on your own home, with one borrower and a positive balance at the end of 2025, use the lender’s fiscal receipt for real interest accrued and paid in 2026. Exclude principal. The lender’s real-interest figure already reflects inflation, so do not deduct that adjustment again. Compare the outstanding balance on 31 December 2025 with the peso value of 750,000 UDI on that date. At or below the limit, use the full qualifying real interest. Above it, multiply that interest by the peso limit divided by the outstanding balance. Apply the overall personal deduction cap separately. Establish the treatment separately for new loans without a prior balance, multiple loans, joint borrowers, UDI loans or rental use. Do not assume a zero balance or repeat the limit for each loan. [LISR art. 151 IV](https://wwwmatnp.sat.gob.mx/articulo/82615/articulo-151) and [RLISR art. 254](https://wwwmat.sat.gob.mx/articulo/22623/articulo-254).

- **Total deducciones personales cap:** lower of 15% of total income including exempt income or five times annual UMA (Art. 151). Retirement V is excluded. Qualifying incapacity/disability medical expenses have a separate express exception: public-system certificate, relevant disability/incapacity threshold of at least 50% where specified, and CFDI linking the expense to that condition. Ordinary medical and insurance expenses are not uncapped. No peso UMA value is supplied here.
- Art. 151 I/II requires actual calendar-year payment to Mexican-resident providers and deducting only the unrecovered portion. Medical professional qualification, eligible relative and relative-income conditions must be established. This Guide supplies neither the current indexed relative-income threshold nor a funeral or retirement subcap. It therefore supplies no final allowance for those affected items. The general overall cap does not fill that dependency.
- Retirement accounts must meet the Art. 151 V permanence and authorisation conditions for use at age 65 or qualifying invalidity/incapacity; an early withdrawal is taxable under its stated rule. No separate tuition benefit is applied by this Guide. Recording an education payment does not approve a deduction.

Statutory anchors for the limits above: the MXN 175,000 car cap is LISR Art. 36 fr. II; the MXN 2,000 cash-payment limit is Art. 27 fr. III; the 8.5% restaurant deduction follows from Art. 28 fr. XX, which makes 91.5% of restaurant consumption non-deductible; the 50 km viáticos exclusion band and the MXN 750.00 / MXN 1,500.00 daily travel-meal caps are Art. 28 fr. V; the overall cap on deducciones personales (lower of 5 UMA a year or 15% of total income) and the 7% donations limit are Art. 151.

### IMSS / ISSSTE Social Security

No compulsory/voluntary enrolment determination or personal deduction for the individual's own IMSS/ISSSTE payment is supplied. Do not infer either that every autónomo has no mandatory liability or that E-14 is deductible. Record the actual scheme, employment/employer status and payment; this Guide stops before deciding those outcomes. LISR Art. 103 VI separately permits employer IMSS quotas, which does not establish an individual's own voluntary-payment entitlement.

### Tier 1 rules (apply without exception)

The original seven rule subjects are retained below with their actual legal conditions; this heading does not override those conditions.

### T1-MX-1: Always strip IVA before ISR computation

Separate actual output IVA and creditable input IVA. Apply the taxable/exempt classification and the Art. 28 XV noncreditable-cost exception described above; do not strip a presumed 16% from every receipt or expense.

### T1-MX-2: No CFDI = no deduction

Obtain the qualifying domestic CFDI or applicable RMF foreign-document evidence and all other deduction conditions. The >MXN 2,000 payment-method rule is separate; smaller payments do not waive invoice requirements. Fuel has stricter noncash/permit requirements. Do not invent a domestic CFDI obligation for every foreign supplier.

### T1-MX-3: RESICO prohibits expense deductions

For 2026, RESICO ISR uses actually collected CFDI receipts excluding IVA, without expense deductions. Monthly rates and definitive treatment follow the RESICO section above. Verify eligibility and actual exit/re-entry conditions; the law permits a required move during a year.

### T1-MX-4: 10% ISR retenido is a credit, not income reduction

A documented professional-fee 10% ISR withholding by a persona moral is a credit, not a reduction of the earned fee. Reconcile the actual fee/IVA/IVA retention/ISR retention/platform fee; divide by 0.9 only if the proven settlement contains solely that 10% deduction from the relevant fee. RESICO uses the separate 1.25% provision.

### T1-MX-5: Meals deduction: 8.5% cap

Ordinary eligible restaurant consumption has a derived 8.5% deductible portion with card/authorised e-wallet payment; bars and representation are excluded. Qualifying travel consumption can be 100% within Art. 28 V limits, not automatically 8.5%. Travel must meet the 50-km, beneficiary and document conditions in E-09a, including hotel OR transport evidence alongside meal proof; MXN 750/day in Mexico or 1,500/day abroad is not an allowance without evidence. If only transport evidence accompanies meals, the traveller-credit-card condition applies.

<a id="t1-mx-6-fuel-electronic-payment-mandatory"></a>

### T1-MX-6: Fuel: qualifying payment methods and permits

- **T1-MX-6**: For fuel, Art. 27 III ordinarily requires a transfer from the taxpayer's own qualifying account, a nominative cheque from that account, credit/debit/service card or a SAT-authorised e-wallet, even below MXN 2,000. A nominative cheque must carry the issuer RFC and the beneficiary-account deposit legend. The CFDI must show the supplier's current permit, not suspended when issued. Apply a rural/no-financial-services authority release only if actually established as applicable; location alone is not permission and no other deduction/evidence condition is waived. A bank narration does not establish the payment method.

### T1-MX-7: Pagos provisionales are not deductible

- **T1-MX-7**: Monthly ISR advance payments made to SAT (línea de captura / complemento de pago) are not deductible expenses. They are credits against the annual tax balance.

### Tier 2 catalogue (reviewer judgement required)

| Code | Situation | Escalation Reason | Suggested Treatment |
| --- | --- | --- | --- |
| T2-MX-1 | 2026 RESICO vs. Régimen General comparison | Eligibility, actual monthly receipts, election and exit reason matter | Compare only eligible periods/methods; apply statutory next-month exit and RMF 3.13.5 cumulative adjustment where required |
| T2-MX-2 | Foreign income without retention | Resident worldwide-income rule; source/withholding and FX require evidence | Include eligible cash receipts in the actual monthly regime; verify any actual withholding/foreign-credit conditions |
| T2-MX-3 | Subcontractor payments (honorarios a terceros) | Supplier issues qualifying invoice; payer meets deduction/payment/retention conditions | Obtain the subcontractor's invoice and payment evidence; do not invent a second outward invoice from the customer |
| T2-MX-4 | Rental income (arrendamiento) alongside professional | Capítulo III income; different pago provisional regime and deductions | Flag, separate the two income streams in Declaración Anual |
| T2-MX-5 | Vehicle expenses (deducción de automóvil) | Ordinary car cost limit175,000; qualifying electric/hydrogen250,000; Art. 34 VI maximum25% annual rate | Apply Art. 31/104 use/start/part-year schedule and Art. 36 exceptions; not an immediate cash deduction. Operating expenses use the permitted investment proportion |
| T2-MX-6 | Prior-year tax losses (pérdidas fiscales) | Ten subsequent years, statutory half-year index periods, forfeiture if available but unused; same-activity profits only | Reconcile original returns/utilisation/indexing. Right personal except stated death/business-continuation case; no blanket offset against salary/rent |

### CFDI Cross-Reference

Reconcile issued CFDI/XML and cash receipts, payment complements, unpaid invoices, IVA, both retentions, refunds and platform fees. Neither raw bank deposits nor all issued invoice subtotals must automatically equal taxable cash income. Preserve a bridge explaining every difference; follow the current SAT service from its official entry point rather than assuming an unverified menu path.

## Deadlines and filing

### Filing deadlines

| Deadline | Event |
| --- | --- |
| Day 17 of each month | Pago provisional ISR for prior month |
| Day 17 of each month | IVA monthly payment |
| April of the following year (April 2027 for 2026) | Declaración Anual PF (Régimen General), LISR Art. 150 |
| Monthly definitive RESICO; statutory annual scope qualified | RMF 3.13.7 relieves the annual RESICO-income return; independent salary/interest and stated copropietario options remain separate |

Pagos provisionales are due by the 17th of the following month (LISR Art. 106). The annual return for Régimen General is filed in April of the following year (LISR Art. 150). RESICO monthly filing is by the17th under Art.113-E/RMF3.13.7; do not present Art.113-F annual filing as universal after the administrative relief. These are statutory base dates, not a verified holiday/RFC-digit extension calendar or final 2027 form/portal release.

### Where to file and check

The existing domains below are starting points, not proof that their menus, pre-filled proposals or authenticated functions were tested in this update. No return was submitted.

- SAT Portal: sat.gob.mx
- Mi Portal SAT: portalsat.plataforma.sat.gob.mx
- CFDI validation: verificacfdi.facturaelectronica.sat.gob.mx
- Exchange rates (SAT): sat.gob.mx/consultas/18038/consulta-de-tipo-de-cambio
- RESICO enrollment: obtain the actual RFC registration/status record; no menu route or enrolment procedure is supplied here.

## Penalties and interest

Penalty, recargo and interest computations and correction procedures are outside this Guide's usable method. Record missed-return/payment dates, actual balances and notices for separate assessment. No rate, charge, payment amount or correction route is supplied.

### Red Flag Thresholds

**Red Flag Thresholds**

| Flag | Threshold |
| --- | --- |
| 2026 RESICO screen for relevant income > MXN 3,500,000 | Apply actual prior/current-year limit, following-month exit, proper general/letting section and compliance/re-entry conditions |
| No CFDI emitted for services | Establish actual invoice obligation for all relevant receipts, not only PJ clients |
| No pagos provisionales | Reconcile the actual monthly obligation, filing/payment record and notices; no sanction amount or correction procedure is determined here |
| Cash income without CFDI | Investigate missing income/invoice evidence; cash is not automatically tax-exempt or universally nondeductible to the payer |
| One client paid more than 50% of prior-year professional income and the work is done at that client's premises | Fees are treated as wages (asimilados) under LISR Art. 94 fr. IV ("más del 50% del total de los ingresos"); check before invoicing the year |

## Cross-border points

- **Foreign clients:** Mexican residents are taxed on income irrespective of source (LISR Art. 1), with the applicable cash/regime rules here. A foreign payer, missing Mexican RFC or payment platform does not establish a foreign source, an export, or an absence of withholding. Reconcile actual gross fees and retentions.
- **Currency:** CFF Art. 20 uses the rate at which the currency was acquired; without acquisition, use Banxico's DOF publication on the prior day, or latest earlier publication if none. Do not use an assumed receipt-day SAT spot rate.
- **Foreign credit:** Art. 5 requires qualifying foreign-source income taxed in Mexico, inclusion of the foreign tax in that income, actual tax paid/evidence and the applicable per-country Mexican tax ceiling/proportionate deductions. Foreign tax has its own statutory conversion rule. A foreign customer alone gives no credit. Treaty/source/residence conflicts and any specific treaty computation remain nonusable here. Check this point with one of our partner accountants.

## Worked examples

Both original `oa-check` blocks and all six hypothetical cases, financial inputs and years are retained. The blocks test arithmetic only. General-regime coefficients and outputs in examples 1 and 3–6 are historical, unverified worksheet inputs/results: they are not supplied as operative tax bands, liabilities, refunds or savings. No general-regime filing amount or comparison may be taken from them. Example 2 and case 6's statutory Art. 113-F annual products do not determine actual 2026 definitive monthly liability without the monthly receipt profile. Recording an expense or benefit input does not establish eligibility.

### Worked example 1: Banamex / Citibanamex (Monterrey, Architect, Régimen General)

**Bank:** Banamex statement
**Client:** Ricardo Vega, architect, Monterrey, Régimen General

Complex deductions:
- Studio rent (commercial): MXN 84,000/yr → require CFDI arrendamiento
- AutoCAD / BIM software: MXN 18,000 → CFDI
- Subcontractor (structural engineer): MXN 120,000 → require CFDI honorarios

Gross income: MXN 800,000
Total deductions: MXN 300,000 (including subcontractor)
Taxable: MXN 500,000

Original unverified coefficient arithmetic, not 2026 ISR due: MXN 67,981.92 + (MXN 500,000 − MXN 424,353.98) × 23.52%
= MXN 67,981.92 + MXN 75,646.02 × 23.52%
= MXN 67,981.92 + MXN 17,791.94 = **MXN 85,773.86**

(The original comparison recorded MXN 89,487.53 for 2025 and a 2026 difference of MXN 3,713.67. Both numbers remain arithmetic records only; no year-on-year tax reduction or saving is established.)

Flag: preserve the MXN120,000 subcontractor payment, but obtain the engineer's invoice to Ricardo, actual payment and applicable withholding evidence; Ricardo does not issue a second fee invoice to himself. If the facts instead establish employment, assess payroll/IMSS separately; no blanket independent-contractor conclusion is made.

```oa-check
name: MX Régimen General annual ISR, taxable income MXN 500,000 (2026 tariff)
inputs:
  taxable: 500000
  lower_limit: 424353.98
  fixed_fee: 67981.92
  rate: 0.2352
steps:
  - excess: taxable - lower_limit
  - marginal_tax: excess * rate
  - isr: fixed_fee + marginal_tax
expected:
  excess: 75646.02
  marginal_tax: 17791.94
  isr: 85773.86
```

### Worked example 2: Santander México (Guadalajara, Developer: RESICO)

**Bank:** Santander Cuenta Digital
**Client:** Sofía Ramírez, software developer, Guadalajara, enrolled in RESICO

Gross income (all CFDI invoiced): MXN 480,000 (ex-IVA)
Statutory annual113-F band: over MXN300,000 up to600,000 →1.10%; this is not a monthly-rate inference.

Statutory annual-table arithmetic: MXN480,000 ×1.10% = **MXN5,280**. Actual2026 definitive monthly liability cannot be determined without monthly cash receipts/credits and applicable conditions.

Key points:
- No deducciones autorizadas allowed under RESICO
- Calculate each month's actual gross receipts with its own113-E monthly band; do not assume1.10% from annual480,000.
- RMF3.13.7 makes monthly RESICO payments definitive and relieves the corresponding annual return, subject to its stated scope/options; other annual income is separate.
- Classify IVA separately; 16% only for an ordinarily taxable supply, with actual credit/retention treatment.

```oa-check
name: MX RESICO annual ISR, income MXN 480,000 (LISR Art. 113-F table)
inputs:
  income: 480000
  rate: 0.011
steps:
  - isr: income * rate
expected:
  isr: 5280.00
```

### Further bank-statement walkthroughs

#### Worked example 3: BBVA México (CDMX, Marketing Consultant: Régimen General)

**Bank:** BBVA Bancomer CoDi/SPEI statement
**Client:** Andrés Torres, marketing consultant, CDMX, Régimen de Actividades Profesionales

```
Fecha;Concepto;Cargo;Abono;Saldo
05/01/2025;SPEI DE EMPRESA ALPHA SA DE CV;;87500.00;
15/01/2025;COMISION BANCARIA;150.00;;
10/02/2025;SPEI DE MARKETING CORP SA;;57500.00;
28/02/2025;TELMEX PAGO;850.00;;
15/03/2025;STRIPE PAYMENTS MEXICO;;34800.00;
01/04/2025;ADOBE CREATIVE CLOUD MEXICO;1250.00;;
20/04/2025;SPEI DE BETA CONSULTORES SC;;69000.00;
15/06/2025;PAGO PROVISIONAL ISR SAT;12500.00;;
10/07/2025;DESPACHO CONTABLE GOMEZ;4640.00;;
10/10/2025;AEROMEXICO MONTERREY;3480.00;;
```

**Step 1: Income (ex-IVA)**

| Narration | Pattern | Received | Reconciliation needed |
|---|---|---|---|
| SPEI DE EMPRESA ALPHA | I-01 | MXN87,500 | Actual fee/IVA/ISR and IVA retentions from CFDI/settlement |
| SPEI DE MARKETING CORP | I-01 | MXN57,500 | Same; ÷1.16 alone is not established |
| STRIPE PAYMENTS MX | I-04 | MXN34,800 | Customer gross receipts, actual fee and tax breakdown; no invented ~35,900 gross |
| SPEI DE BETA CONSULTORES | I-01 | MXN69,000 | Same; the net-bank amount alone does not identify taxable gross |

The original simplification described these SPEI receipts as net after10% ISR, while its table merely divided by1.16. Those methods conflict and neither identifies the full settlement. Do not infer the annual figures from this incomplete CSV. The following MXN520,000 annual gross and52,000 withholding remain separately supplied worksheet assumptions, requiring actual CFDI/credit evidence. Do not assume all client payments bore identical retentions.

Gross income from CFDIs (annualised): MXN 520,000
IRSR retenido 10% by PJ clients: MXN 52,000

**Step 2: Deducciones Autorizadas**

All original annual inputs below are retained, including the assumed ~MXN1,100 Stripe fee. Actual payment, business purpose, invoice, investment and input-IVA eligibility remain conditions; the CSV alone does not establish the annualised deductions.

| Concept | Amount | Deductible |
| --- | --- | --- |
| TELMEX (80% business) | MXN 10,200/yr × 80% = MXN 8,160 | MXN 8,160 |
| ADOBE | MXN 15,000/yr | MXN 15,000 |
| DESPACHO CONTABLE | MXN 55,680/yr | MXN 55,680 |
| AEROMEXICO (business trip) | MXN 3,480 | MXN 3,480 |
| COMISION BANCARIA | MXN 1,800/yr | MXN 1,800 |
| STRIPE FEES | ~MXN 1,100 | MXN 1,100 |
| PAGO PROVISIONAL ISR | MXN 12,500 | MXN 0 |
| **Total deducciones** |  | **MXN 85,220** |

```
Gross income:         MXN 520,000
Less deducciones:     MXN  85,220
Taxable income:       MXN 434,780
```

The following original coefficient/credit worksheet is arithmetic only. Its bracket, tax and balance labels do not establish an operative 2025 tariff, actual liability or refund. No payment amount may be taken from it.

```
Bracket: MXN 374,837.89 – MXN 590,795.99
Fixed fee:         MXN 60,049.40
(434,780 − 374,837.89) × 23.52% = MXN 59,942.11 × 23.52% = MXN 14,098.38
ISR gross:         MXN 74,147.78

Less retenciones:  MXN 52,000
Less pagos provisionales: actual verified payments; this CSV shows one MXN12,500 payment, not a monthly count
Conditional balance before actual provisional credits: MXN22,147.78
If the shown MXN12,500 is the entire verified provisional total: MXN9,647.78
```

#### Worked example 4: HSBC México (CDMX, Consultant with Foreign Clients)

**Bank:** HSBC Advance statement
**Client:** Laura Pérez, management consultant, CDMX, 40% of income from US clients (USD)

US client income: USD24,000 × the supplied hypothetical MXN17.50 = MXN420,000. This is not a verified actual CFF20 rate. Retain the original case fact that no ISR was retained by this US client; do not generalise it to every foreign payer. Include the income in the actual monthly regime calculation.

Domestic PJ income: MXN 280,000 (with 10% retention = MXN 28,000 withheld)

The original40%foreign description conflicts with the monetary inputs:420,000 ÷700,000 =60%;280,000 ÷700,000 =40%domestic. Both original facts are preserved; the actual split is unresolved and must not be used for source/foreign-credit allocation.

Total gross: MXN700,000 (given monetary inputs)
Deducciones: MXN95,000
Taxable: MXN 605,000

Original unverified comparison record for the 2025 return described as filed in April 2026: its separate 2026 note recorded 424,353.98-668,840.14 at 23.52%. Neither is an approved tariff or filing amount: MXN 110,842.74 + (MXN 605,000 − MXN 590,796) × 30% = MXN 110,842.74 + MXN 4,261.20 = **MXN 115,103.94**

Foreign tax credit: no amount is computed from these conflicting facts. Apply Art.5's actual foreign-source/tax-paid/gross-inclusion/document/per-country ceiling conditions and distinct FX rule; payer country alone is insufficient.

#### Worked example 5: Banorte (Puebla, Physician)

**Bank:** Banorte statement
**Client:** Dr. Martín Cruz, physician, Puebla, hospital PJ fees + private patients (PF)

Hospital PJ (CFDI emitidos): MXN 360,000; 10% ISR retenido = MXN 36,000
Private patients (PF, no retention): MXN 120,000, pagos provisionales required

Total gross: MXN 480,000
Deductions: consulting room rent MXN 36,000, medical equipment depreciation MXN 24,000, professional insurance MXN 8,400, accounting MXN 18,000 = MXN 86,400

Taxable: MXN 480,000 − MXN 86,400 = MXN 393,600

Original coefficient arithmetic for the 2025 return described as filed in April 2026, not an approved tariff or ISR liability: MXN 60,049.40 + (MXN 393,600 − MXN 374,837.89) × 23.52%
= MXN 60,049.40 + MXN 18,762.11 × 23.52% = MXN 60,049.40 + MXN 4,412.85 = **MXN 64,462.25**

Personal-payment inputs retained: own medical MXN12,000 + child's tuition MXN8,900 =MXN20,900. This Guide does not grant the tuition benefit or approve the medical deduction. The original worksheet arithmetic subtracts20,900 from393,600 to give372,700 and uses its unverified21.36% coefficient:19,682.13+(372,700−185,852.58)×21.36%=59,592.74; difference64,462.25−59,592.74=**MXN4,869.51**, not20,900×23.52%=4,915.68. These numbers establish neither an allowable deduction nor tax or tax saving and must not be used for filing. Qualified physician IVA exemption must be assessed separately; do not automatically add16%IVA.

#### Worked example 6: Nu México / Hey Banco (CDMX, Freelance Designer)

**Bank:** Nu México statement (digital bank)
**Client:** Valentina Cruz, graphic designer, CDMX, multiple small PF clients + one PJ

Nu México narrations:
- `Transferencia recibida de [client name]`: PF clients
- `SPEI recibido de EMPRESA X SA DE CV`: PJ client

PF income (no retention): MXN 90,000, pagos provisionales required monthly
PJ income (10% retention under Régimen General, Art. 106 LISR): MXN 60,000; retention = MXN 6,000. If she opts into RESICO, the PJ client instead withholds 1.25% (Art. 113-J LISR): MXN 750

Total gross: MXN 150,000
RESICO income check: MXN150,000 <MXN3,500,000; all other prior/current-year, status, exclusions and election conditions must still be established.
RESICO rate at MXN 150,000: 1.00%
Statutory113-F annual illustration: MXN150,000 ×1%=**MXN1,500**. Actual definitive monthly2026 liability is not established without the monthly receipt profile.

vs. Régimen General:
Deductions ~MXN 20,000; taxable MXN 130,000
Historical unverified 2025 coefficient arithmetic only, not a tariff selection or payable balance: MXN75,984.56–133,536.07 at10.88%: MXN 4,461.94 + (MXN 130,000 − MXN 75,984.56) × 10.88% = MXN 4,461.94 + MXN 5,876.88 = MXN 10,338.82 − retención MXN 6,000 = MXN 4,338.82

The general-regime worksheet is not a usable liability calculation. These arithmetic illustrations establish no actual regime recommendation or2026saving. Verify full eligibility/election and actual monthly receipts before comparing. If properly in RESICO, the PJ client's1.25%withholding on60,000 isMXN750, credited under the monthly rule; otherwise the stated general-regime professional withholding isMXN6,000.

### Excel working paper template

This original FY2025 template is retained as a historical input/arithmetic layout only. Its tariff, personal-benefit and balance fields are not an approved filing computation. Do not populate Section D from this Guide's unverified case coefficients, deduct tuition/own IMSS or infer indexed personal allowances from its labels. Supported expense and credit reconciliation may be used separately.

```
MEXICAN ISR WORKING PAPER (PERSONA FÍSICA: ACTIVIDADES PROFESIONALES)
Taxpayer: _______________  RFC: _______________  FY: 2025

SECTION A: INCOME (INGRESOS COBRADOS, EX-IVA)
                                        MXN
Domestic PJ clients (CFDI issued):    ___________
Domestic PF clients (pagos provisionales): ________
Foreign income (actual CFF20 conversion): ___________
Platform gross receipts (settlement reconciled): ___________
TOTAL GROSS INCOME                     ___________

SECTION B: DEDUCCIONES AUTORIZADAS (LISR Art. 105)
(Only for Régimen General: NOT for RESICO)
Office rent (CFDI required):           ___________
Utilities (business proportion, CFDI): ___________
Phone/internet (%, CFDI):              ___________
Software subscriptions (CFDI):         ___________
Accounting/legal fees (CFDI):          ___________
Air travel (CFDI, business purpose):   ___________
Accommodation (CFDI):                  ___________
Restaurant meals (8.5% of CFDI):       ___________
Fuel (electronic payment only, CFDI):  ___________
Vehicle depreciation (to MXN 175k cap):___________
Training/CPD (CFDI):                   ___________
Office supplies (CFDI):                ___________
Bank commissions (CFDI):               ___________
Subcontractor payments (CFDI):         ___________
TOTAL DEDUCCIONES                      ___________

SECTION C: ISR BASE
Business income − authorised deductions/PTU/eligiblelosses
Apply eligible SectionFpersonal deductions before SectionDtariff
Net annual taxable base             ___________

SECTION D: ISR CALCULATION (Régimen General)
SOURCE-HELD dated tariff: no filing output until proved
ISR on SectionCbase after allowable SectionF:                  ___________
RESICO check (if applicable):          ___________

SECTION E: TAX CREDITS
ISR retenido (10% by PJ clients):      (___________)
Pagos provisionales paid:              (___________)
CONDITIONAL ISR BALANCE / POSSIBLE CREDIT (not filing approval)             ___________

SECTION F: DEDUCCIONES PERSONALES (Declaración Anual)
Medical/dental/hospital (CFDI):        ___________
Medical insurance (CFDI):              ___________
Education/colegiaturas (CFDI):         ___________
Other personales:                      ___________
Cap/eligibility checks (15%totalincl exempt or5annualUMA;
retirement/certifieddisability exceptions; tuition/IMSS holds):     ___________

SECTION G: REVIEWER FLAGS
[ ] Output/creditableIVA separated; eligible noncreditablecost checked?
[ ] Actual payment/indispensability/qualifyingdomestic orforeigndocument?
[ ] Cash fuel purchases excluded (non-deductible)?
[ ] Ordinaryrestaurant8.5% versus eligibletravel conditions checked?
[ ] RESICO vs. Régimen General comparison done?
[ ] Retenciones certificates collected from all PJ clients?
[ ] Pagos provisionales reconciled vs. SAT account?
[ ] Foreign income actualCFF20rate and FTCconversion separately checked?
[ ] IssuedCFDI to actual cash/VAT/fees/retentions/unpaid bridge complete?
```

### Bank statement export formats

These original bank-format examples and menu labels are illustrative historical mappings, not verified current bank instructions. Inspect the actual exported file, signs, separators, currency and dates; a narration does not determine tax treatment.

#### BBVA México

- Export: CSV/Excel via "Mis Finanzas" → "Descargar movimientos"
- Columns: `Fecha;Concepto;Cargo;Abono;Saldo`
- Amount format: no thousands separator, period decimal (varies) or comma depending on locale
- Date: DD/MM/YYYY
- SPEI credits: `SPEI DE [RFC/name] [reference]`; CoDi: `CoDi COBRO`

#### Santander México

- Export: CSV/PDF from Santander Online
- Columns: `Fecha;Descripción;Monto;Saldo`
- Positive Monto = credit; negative = debit (or separate columns)
- SPEI narrations: `TRANSF SPEI DE [name]`

#### Banamex (Citibanamex)

- Export: PDF or XLS from Banca en Línea
- Columns: `Fecha;Descripción;Retiros;Depósitos;Saldo`
- Deposits = credits; Retiros = debits

#### Banorte

- Export: CSV/Excel from Banorte En Línea
- Standard format: `Fecha;Movimiento;Cargo;Abono;Saldo`

#### HSBC México

- Export: CSV from HSBC Personal Banking portal
- Columns: `Fecha;Descripción;Débitos;Créditos;Saldo`

#### Nu México (Nubank México)

- Export: CSV from Nu app ("Movimientos" → export)
- Simple format: `Fecha,Descripción,Valor`
- Positive = credit; negative = debit; period decimal

#### Hey Banco / Clip / Konfio (digital banks)

- Export varies; typically CSV with `Fecha;Concepto;Monto;Tipo` (CARGO/ABONO)

## Ask the client first

1. **Which regime is the client in: RESICO or Régimen General?** It decides the whole computation.
2. **What IVA classification and settlement applies?** Separate actual output/creditable inputIVA and retentions; do not assume16% on every amount.
3. **Is there qualifying evidence for each paid business expense?** Check domesticCFDI or the applicable foreign-document rule, payment and use.
4. **Which clients withheld 10% ISR (Art. 106; 1.25% if the client is in RESICO, Art. 113-J), and are the retention certificates on file?**
5. **Any foreign-client income, and were pagos provisionales paid on it?**
6. **Were pagos provisionales paid by the 17th each month?**

### Required Inputs

Before computing Mexican ISR, collect:

1. **Total gross income** (ingresos cobrados), all amounts received, ex-IVA, for the fiscal year
2. **CFDI de honorarios emitidos**: all CFDIs issued to clients (SAT portal or accounting system)
3. **Retenciones comprobantes**: withholding certificates from PJ clients (10% ISR under Art. 106; 1.25% under Art. 113-J for RESICO payees)
4. **Pagos provisionales made**: monthly ISR payments (línea de captura / recibos from SAT)
5. **Deducciones autorizadas**: documented expenses with supplier CFDI or qualifying foreign-no-PE evidence under RMF 2.7.1.14
6. **Deducciones personales**: document medical/insurance/mortgage/retirement payments and proposed tuition/IMSS separately; this Guide supplies no tuition/own-IMSS deduction or affected indexed allowance. Apply only the independently supported remaining conditions and caps.
7. **Bank statements**: 12 months of the fiscal year
8. **RFC**: client's Registro Federal de Contribuyentes
9. **Declaración anual prior year** (if available), to verify prior pagos provisionales and carryforward losses
10. **RESICO status**: confirm if enrolled in RESICO or Régimen de Actividades Empresariales y Profesionales

### Conservative Defaults

**Conservative Defaults**

| Situation | Default Assumption |
| --- | --- |
| RESICO vs. Régimen General unclear | Flag, regime determines entire calculation approach |
| IVA included in income figures | Establish actual supply/rate/settlement; do not assume16% or ignoreretentions |
| Retention rate unclear (PJ client) | Obtain actual regime/CFDI/payment evidence; do not invent10%credit |
| Deducción autorizada without CFDI | Obtain qualifyingdomestic orforeign evidence and all conditions; do not automaticallyreject a statutoryexception |
| Pago provisional amount unknown | Reconcile the cumulative general base and actual credits, but do not compute its tax without an independently established applicable tariff; eligible RESICO uses actual monthly receipts. Never invent payments |
| Foreign client income (no RFC) | Residentincome scope applies; verifyactualsource/payment/withholding/FX; no payertypepresumption |

### Refusal Catalogue

**Refusal Catalogue**

| Code | Situation | Action |
| --- | --- | --- |
| R-MX-1 | Client in RESICO but claims deducciones autorizadas | Use the correct eligible cash-month base/rate without expense deductions; check definitive treatment |
| R-MX-2 | No CFDI for claimed expense > MXN 2,000 | Hold until qualifying invoice/foreign-document and payment conditions are proved; >2,000 is a separate payment-method rule |
| R-MX-3 | Income from employment (asalariado) mixed with professional | Coordinate separate salary/professional obligations and annual filing; Mexico employer tax is ISR, not IRPF |
| R-MX-4 | Foreign-source income without RFC from payer | Include applicable resident cash income; obtain actual source/withholding/regime facts, not an RFC-based presumption |
| R-MX-5 | Client claiming RIF (Régimen de Incorporación Fiscal) | Do not force RESICO: qualified historical RIF continuers remain under transition rules; hold specific legacy eligibility/computation |

- **R-MX-1**: Client in RESICO but claims deducciones autorizadas  _(Use the correct eligible cash-month base/rate without expense deductions; check definitive treatment)_
- **R-MX-2**: No CFDI for claimed expense > MXN 2,000  _(Hold until qualifying invoice/foreign-document and payment conditions are proved; >2,000 is a separate payment-method rule)_
- **R-MX-3**: Income from employment (asalariado) mixed with professional  _(Coordinate separate salary/professional obligations and annual filing; Mexico employer tax is ISR, not IRPF)_
- **R-MX-4**: Foreign-source income without RFC from payer  _(Include applicable resident cash income; obtain actual source/withholding/regime facts, not an RFC-based presumption)_
- **R-MX-5**: Client claiming RIF (Régimen de Incorporación Fiscal)  _(Do not force RESICO: qualified historical RIF continuers remain under transition rules; hold specific legacy eligibility/computation)_

### Onboarding fallback

**RESICO vs. Régimen General:**
> “Confirm the actual RFC regime, prior/current-year receipts, exclusions, election and any exit reason. Meeting the MXN 3,500,000 income limit alone does not establish eligibility for 2026. A general-regime liability comparison also needs an independently established applicable tariff, not supplied here. Eligible RESICO uses actual definitive monthly receipts/credits.”

**Missing CFDI:**
> “Provide the supplier's qualifying CFDI/XML or applicable foreign-supplier document, payment and business-purpose evidence. A bank statement alone is insufficient; the >MXN2,000 payment-method condition is separate from invoice requirements, and fuel is stricter.”

**No pagos provisionales:**
> “Provide actual monthly filings, receipts and notices. Reconcile the general provisional method or definitive RESICO monthly method before assessing a missed balance. No penalty/recargo calculation or correction procedure is supplied here.”

**Foreign income:**
> “Provide the original currency, dates, acquisition/conversion evidence, gross fees, retentions and platform settlements. Use actual CFF20 rules, not an assumed receipt-day spot rate; source and foreign-credit entitlement require separate facts.”

## Sources

Current-update actual scopes (1December2026 unless explicitly reused):

| Source/scope | URL | Read date |
|---|---|---|
| LISR Art. 113-F — Original annual table and credits | https://sidof.segob.gob.mx/notas/docFuente/5635286 | 2026-12-19 |
| Reform to Art. 113-F — Commencement only, from the prior decree reading | https://dof.gob.mx/nota_detalle_popup.php?codigo=5803758 | 2026-12-18 |
| LISR Art. 151 IV — Property limit, real interest and fiscal receipt | https://wwwmatnp.sat.gob.mx/articulo/82615/articulo-151 | 2026-12-19 |
| RLISR Art. 254 — Prior balance and proportional interest | https://wwwmat.sat.gob.mx/articulo/22623/articulo-254 | 2026-12-19 |
| RLIVA Arts. 1 III and 3 I(a) — Ordinary IVA rate and withholding by legal entities | https://wwwmat.sat.gob.mx/cs/Satellite?blobcol=urldata&blobkey=id&blobtable=MungoBlobs&blobwhere=1461173823897&ssbinary=true | 2026-12-19 |
| LISR targeted90/94IV/102–106/109/113E–J/151–152;5foreigncredit;27III/28I,V,XV/31/34VI; not a whole-law read | https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf | 2026-12-01 |
| RMF2026:2.7.1.14 foreign documents;3.13.5/7/8/9;RIFtransitories16/17; actual operative amending lists1–4 and26Nov5thadvance checked for3.13.7, not a whole-amendment review | https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/rmf/RMF_2026-DOF-28122025.pdf | 2026-12-01 |
| Applicable LIVA/RLIVA and LISR restaurant/car/fuel quotations reused once from completed mexico-iva proof; actual source dates retained | https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf | 2026-11-27 |
| CFF20 acquisition/priorBanxicoDOF FX quotation reused from completed mexico-iva IVA39 | https://dgesui.ses.sep.gob.mx/sites/default/files/2026-05/CFF.pdf | 2026-11-27 |

The dates above identify completed selected readings, not a whole-instrument review. **Not yet confirmed:** the withdrawn tariff/benefit/social-security/penalty outcomes below are not part of this Guide's usable method. The previous historical source index is not evidence for the withdrawn tariff, tuition or own-IMSS outcomes. No general-regime dated tariff, indexed personal sublimit, tuition benefit, own-enrolment/deduction outcome or penalty calculation is supplied by this Guide. Specific treaty outcomes, legacy RIF computations, final 2027 form releases and holiday-extension calendars also remain outside its usable computation. Case 4 retains the original conflicting 40% description and monetary inputs implying 60%, and its hypothetical 17.50 conversion input; they do not establish actual foreign-source credit allocation.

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

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-19. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `mx-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/mx-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
