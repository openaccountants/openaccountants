---
name: mx-income-tax
description: Use this skill whenever asked about Mexican individual income tax (ISR) for self-employed individuals (personas físicas con actividades empresariales y profesionales). Trigger on phrases like "how much tax do I pay in Mexico", "ISR", "Declaración Anual", "pagos provisionales", "actividades profesionales", "honorarios", "RESICO", "deducciones personales", "deducciones autorizadas", "retenciones", "RFC", "income tax return Mexico", "SAT", "CFDI honorarios", "comprobante fiscal", or any question about filing or computing income tax for a self-employed or freelance client in Mexico. This skill covers the Declaración Anual PF (Personas Físicas), pagos provisionales (monthly estimated payments), progressive ISR brackets, deducciones autorizadas and personales, retenciones on professional CFDI, and the RESICO regime. ALWAYS read this skill before touching any Mexican income tax work.
version: "2.5"
jurisdiction: MX
tax_year: 2026
last_updated: 2026-12-01
type: computation
review_status: pending_review
trust_label: Built by Michael Cutajar and the OpenAccountants team
tier: 2
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
---

# MX Income Tax

> **Tax year 2026, with historical 2025 cases retained. Source hold:** both dated annual tariff tables below preserve the existing figures and historical review record, but this update has no retained exact official tariff quotations. The cited Anexo 8 route is stopped after its recorded timeout; no archive or mirror was used in this update. Do not use either table or its affected final tax results for a filing until that source gap is resolved. The ordinary cash, withholding, expense and RESICO method below has separate quoted statutory support. RESICO’s statutory annual table is not the default 2026 liability calculation: RMF 2026 rule 3.13.7 makes its monthly payments definitive and relieves the corresponding annual return.

Tax year: the calendar year. Currency: Mexican peso (MXN). The Servicio de Administración Tributaria (SAT) administers ISR and IVA.

## Who this applies to

Self-employed individuals (personas físicas con actividades empresariales y profesionales) resident in Mexico: freelancers and professionals paid by honorarios, taxed either under the Régimen de Actividades Empresariales y Profesionales (Régimen General) or, if eligible, under RESICO. Employment income, rental income (Capítulo III) and companies are handled elsewhere or flagged (see the refusal and Tier 2 catalogues below).

### Key Legislation

- **Key Legislation**: LISR, Title IV, Chapter II, Section I (general business/professional income) and Section IV (RESICO); Arts. 103–106/109, 113-E–J, 150–152. Art. 105 incorporates specified Art. 27 requirements; Art. 103 applies Art. 28 non-deductibles. RMF 2026 rules 2.7.1.14, 3.13.5/7/8/9 and its RIF transition provisions qualify the statutory method. The quoted sources/read scopes are listed below.

## Rates, bands and thresholds

### ISR Annual Brackets 2026 (Personas Físicas: Régimen General)

**ISR Annual Brackets 2026: preserved figures, SOURCE-HELD and nonusable for filing.** Historical attribution: RMF 2026 Anexo 8, C.II, Arts. 97/152, DOF 28-12-2025. Prior reviews do not replace the missing exact table quotation.

| Lower Limit (MXN) | Upper Limit (MXN) | Fixed Fee | Rate on Excess | Source |
| --- | --- | --- | --- | --- |
| 0.01 | 10,135.11 | 0 | 1.92% | [RMF 2026 Anexo 8, C.II (SAT)](https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/anexos/Anexo-8-RMF-2026_DOF-28122025.pdf) |
| 10,135.12 | 86,022.11 | 194.59 | 6.40% | same |
| 86,022.12 | 151,176.19 | 5,051.37 | 10.88% | same |
| 151,176.20 | 175,735.66 | 12,140.13 | 16.00% | same |
| 175,735.67 | 210,403.69 | 16,069.64 | 17.92% | same |
| 210,403.70 | 424,353.97 | 22,282.14 | 21.36% | same |
| 424,353.98 | 668,840.14 | 67,981.92 | 23.52% | same |
| 668,840.15 | 1,276,925.98 | 125,485.07 | 30.00% | same |
| 1,276,925.99 | 1,702,567.97 | 307,910.81 | 32.00% | same |
| 1,702,567.98 | 5,107,703.92 | 444,116.23 | 34.00% | same |
| 5,107,703.93 | and over | 1,601,862.46 | 35.00% | same |

### ISR Annual Brackets 2025 (Personas Físicas: Régimen General)

**ISR Annual Brackets 2025: historical figures for 2025 returns filed in April 2026, SOURCE-HELD and nonusable for filing.** Retained prior attribution: RMF 2025 Anexo 8, reproduced in RMF 2026 Anexo 8 C.I. This update did not re-read the stopped table.

| Lower Limit (MXN) | Upper Limit (MXN) | Fixed Fee | Rate on Excess | Source |
| --- | --- | --- | --- | --- |
| 0.01 | 8,952.49 | 0 | 1.92% | [RMF 2026 Anexo 8, C.I (SAT)](https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/anexos/Anexo-8-RMF-2026_DOF-28122025.pdf) |
| 8,952.50 | 75,984.55 | 171.88 | 6.40% | same |
| 75,984.56 | 133,536.07 | 4,461.94 | 10.88% | same |
| 133,536.08 | 155,229.80 | 10,723.55 | 16.00% | same |
| 155,229.81 | 185,852.57 | 14,194.54 | 17.92% | same |
| 185,852.58 | 374,837.88 | 19,682.13 | 21.36% | same |
| 374,837.89 | 590,795.99 | 60,049.40 | 23.52% | same |
| 590,796.00 | 1,127,926.84 | 110,842.74 | 30.00% | same |
| 1,127,926.85 | 1,503,902.46 | 271,981.99 | 32.00% | same |
| 1,503,902.47 | 4,511,707.37 | 392,294.17 | 34.00% | same |
| 4,511,707.38 | and over | 1,414,947.85 | 35.00% | same |

- **ISR calculation formula**: ISR = Fixed Fee + (taxable income after deductions − Lower Limit) × Rate

LISR Art. 152 provides the cumulative-inflation trigger of more than 10% and next-year commencement; that clause alone does not establish a particular year's published tariff. For general professional income, Art. 106 uses cumulative January-to-payment-month receipts, deductions, paid PTU and eligible prior losses, then the corresponding cumulative tariff built from Art. 96; credit prior provisional payments and eligible withheld ISR. Do not apply a single standalone monthly salary table to the whole cumulative base. The missing dated tariff proof also prevents a filing-ready monthly amount here.

RESICO eligibility/monthly table: LISR Art. 113-E; statutory annual table: Art. 113-F, subject to RMF 3.13.7. Professional-fee withholding by personas morales: Art. 106 (10%) or Art. 113-J (1.25% for RESICO). IVA classification is separate; 16% is the ordinary taxable rate, not a rule that every professional service is taxable.

### RESICO (Régimen Simplificado de Confianza): Alternative

**RESICO statutory annual rate schedule (Art. 113-F), not the default 2026 settlement method**

| Annual Income (MXN) | RESICO Rate | Source |
| --- | --- | --- |
| Up to 300,000 | 1.00% | [LISR Art. 113-F, DOF 12-11-2021](https://dof.gob.mx/nota_detalle.php?codigo=5635286&fecha=12/11/2021) |
| Over 300,000.00 up to 600,000.00 | 1.10% | same |
| Over 600,000.00 up to 1,000,000.00 | 1.50% | same |
| Over 1,000,000.00 up to 2,500,000.00 | 2.00% | same |
| Over 2,500,000.00 up to 3,500,000.00 | 2.50% | same |

The statute (LISR Art. 113-F, TABLA ANUAL) states each band as "Hasta" (up to) the upper limit shown: Hasta 300,000.00 at 1.00%, Hasta 600,000.00 at 1.10%, Hasta 1,000,000.00 at 1.50%, Hasta 2,500,000.00 at 2.00%, Hasta 3,500,000.00 at 2.50%. The lower bounds in the table above are the complement of the previous row, not separate statutory figures.

- **Eligibility:** Art. 113-E permits qualifying business, professional or leasing individuals whose relevant prior-year income did not exceed MXN 3,500,000. New starters estimate the limit and annualise a short operating period by income ÷ days × 365. Salary and interest may coexist only within the statutory combined-income condition. Shareholders, related parties, nonresident permanent establishments, preferential-regime income and Art. 94 III–VI assimilated income have exclusions; RMF 3.13.9 has narrowly specified nonprofit/cooperative/credit-union exceptions with an evidenced clarification procedure. Income alone does not establish eligibility.
- **Monthly cash basis:** receipts covered by actually collected CFDI, excluding IVA, with no expense deduction. The monthly Art. 113-E table is 1% up to MXN 25,000; 1.1% to 50,000; 1.5% to 83,333.33; 2% to 208,333.33; 2.5% to 3,500,000, subject to the annual eligibility/exit rules. Apply the rate for that month's actual receipts to that whole month's base, not its excess and not an annual-income-derived rate.
- **Current settlement distinction:** RMF 2026 rule 3.13.7 treats these monthly payments as definitive and relieves the annual return for RESICO income only. Salary/interest annual tax is determined independently under rule 3.13.8; the stated copropietario options and PTU calculation are separate. The statutory Art. 113-F table remains above for its actual applicable scope, not as a substitute for definitive monthly payments.
- **Company withholding:** Art. 113-J requires a persona moral to withhold 1.25% of the payment excluding IVA; that withholding is creditable against the monthly payment. Separate IVA retention may also apply.
- **Exit/re-entry:** exceeding MXN 3,500,000 during the year causes the statutory next-month move to the appropriate general/letting section. RMF 3.13.5 specifies the resulting cumulative computation and credit for earlier RESICO payments. This disproves a blanket “never both regimes in the same year” rule. Re-entry after an income-limit exit requires the prior-year limit and compliance conditions; exit for breached obligations has a different statutory bar. Verify the actual reason, notices and period before computing.

### Retenciones (Withholding by Clients)

| Client Type | Withholding on Honorarios CFDI | Source |
|---|---|---|
| Persona moral, professional payee in Régimen General | 10% ISR on the professional payment before IVA, as a provisional credit; actual evidence required | [LISR Art. 106](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) |
| Persona moral, eligible RESICO payee | 1.25% ISR excluding IVA, credited monthly | [LISR Art. 113-J](https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf) |
| Persona moral paying qualifying personal independent services supplied by a persona física | Separately, two thirds of the IVA actually transferred/paid under RLIVA Art. 3; at 16% this is a derived 10.666…% of the fee base | [RLIVA Art. 3](https://www.ordenjuridico.gob.mx/Documentos/Federal/pdf/wo88442.pdf) |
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
| E-09a | `VIATICOS` / `GASTOS DE VIAJE` | Travel expenses (viáticos): deductible only for hospedaje, alimentación, transporte, temporary use of automobiles and kilometraje paid to the beneficiary, and only outside a 50 km band around the taxpayer's establishment (Art. 28 fr. V LISR) | Beneficiary must have an employment relationship with the taxpayer or be rendering professional services; supported by CFDI in Mexico or comprobatoria documentation abroad; the alimentación portion is deductible only up to MXN 750.00 per day per beneficiary in Mexico, MXN 1,500.00 abroad (Art. 28 fr. V LISR) |
| E-10 | `COMBUSTIBLE` / `GASOLINA` / `PEMEX` / `OXXO GAS` | Fuel, deductible (vehicle proportion) | Require CFDI; electronic payment only (cash fuel NOT deductible) |
| E-11 | `SEGURO VEHICULO EMPRESARIAL` | Vehicle insurance, deductible (proportion) | Business use proportion |
| E-12 | `PAGO PROVISIONAL ISR SAT` / `LINEA DE CAPTURA` | Pago provisional: NOT deductible | ISR advance payment; not an expense |
| E-13 | `PAGO IVA SAT` | IVA payment: NOT deductible | Separate tax |
| E-14 | `IMSS VOLUNTARIO` | Source-held: no automatic personal deduction | Identify actual scheme/contribution and operative eligibility; employer quotas are a different rule |
| E-15 | `CAPACITACION` / `CURSOS` / `DIPLOMADO` | Training, deductible | Require CFDI; professional development |
| E-16 | `PAPELERIA` / `MATERIAL OFICINA` | Office supplies, deductible | Require CFDI; small amounts deductible with CFDI |
| E-17 | `COMISION BANCARIA` / `CUOTA ANUAL TARJETA` | Bank commissions, deductible | Require bank CFDI; professional account fees |

### Deducciones Personales (in Declaración Anual, not Cap. II expenses)

**Deducciones Personales (in Declaración Anual, not Cap. II expenses)**

| # | Type | Cap |
| --- | --- | --- |
| DP-01 | Gastos médicos, dentales, hospitalarios | Ordinary overall cap applies; qualified title, eligible taxpayer/spouse/concubine/direct-line relative, statutory relative-income condition and permitted noncash payment required |
| DP-02 | Primas de seguros de gastos médicos | Overall cap; beneficiary taxpayer/spouse/concubine/direct-line relatives (Art. 151 VI) |
| DP-03 | Gastos funerarios | Art. 151 II prints one annual geographic minimum salary for eligible relatives; current indexed application/amount SOURCE-HELD, not a current minimum-wage entitlement |
| DP-04 | Donativos (donations to authorized entities) | Nononerous authorised donations: 7% of prior-year taxable income before personal deductions; government portion 4% within that 7%, also within overall cap; related-party reversal condition |
| DP-05 | Crédito hipotecario interest | Real interest actually paid (interest above statutory inflation adjustment), qualifying home/system loan with total credit not above 750,000 UDI; lender certificate, overall cap. Not a 750,000-UDI deduction |
| DP-06 | Colegiaturas (education) | Historical claimed annual caps retained: preescolar MXN 14,200; primaria MXN 12,900; secundaria MXN 19,900; profesional técnico MXN 17,100; bachillerato MXN 24,500; higher-level rule when changing levels. SOURCE-HELD: exact benefit/eligibility quotation absent, cited SAT article returned 403. Do not claim a deduction from these figures |
| DP-07 | Aportaciones complementarias / voluntarias de retiro (AFORE, planes personales) | Art. 151 V: up to 10% of year's taxable income and printed five annual geographic minimum salaries; outside overall cap. Current indexed subcap/amount SOURCE-HELD. Qualified permanence/authorised retirement plan required |

- **Total deducciones personales cap:** lower of 15% of total income including exempt income or five times annual UMA (Art. 151). Retirement V is excluded. Qualifying incapacity/disability medical expenses have a separate express exception: public-system certificate, relevant disability/incapacity threshold of at least 50% where specified, and CFDI linking the expense to that condition. Ordinary medical and insurance expenses are not uncapped. No peso UMA value is supplied here.
- Art. 151 I/II requires actual calendar-year payment to Mexican-resident providers and deducting only the unrecovered portion. Medical professional qualification, eligible relative and relative-income conditions must be established. The current indexed application of the statute's minimum-wage references is not established in this update: do not finalise an affected medical-relative, funeral or retirement allowance.
- Retirement accounts must meet the Art. 151 V permanence and authorisation conditions for use at age 65 or qualifying invalidity/incapacity; an early withdrawal is taxable under its stated rule. The separate tuition benefit is not established by Art. 151; it remains nonusable here. Check this point with one of our partner accountants.

Statutory anchors for the limits above: the MXN 175,000 car cap is LISR Art. 36 fr. II; the MXN 2,000 cash-payment limit is Art. 27 fr. III; the 8.5% restaurant deduction follows from Art. 28 fr. XX, which makes 91.5% of restaurant consumption non-deductible; the 50 km viáticos exclusion band and the MXN 750.00 / MXN 1,500.00 daily travel-meal caps are Art. 28 fr. V; the overall cap on deducciones personales (lower of 5 UMA a year or 15% of total income) and the 7% donations limit are Art. 151.

### IMSS / ISSSTE Social Security

**Source hold:** this update has not established the full compulsory/voluntary enrolment rules for the individual's actual IMSS/ISSSTE status or a personal deduction for their own voluntary IMSS payment. Do not assume every autónomo has no mandatory liability or deduct E-14 automatically. LISR Art. 103 VI separately allows employer IMSS quotas; it does not prove the individual's voluntary-payment entitlement. Identify employment, employer, scheme and payment facts. The affected own-enrolment/deduction outcome is nonusable. Check this point with one of our partner accountants.

### Tier 1 rules (apply without exception)

The original seven rule subjects are retained below with their actual legal conditions; this heading does not override those conditions.

### T1-MX-1: Always strip IVA before ISR computation

Separate actual output IVA and creditable input IVA. Apply the taxable/exempt classification and the Art. 28 XV noncreditable-cost exception described above; do not strip a presumed 16% from every receipt or expense.

### T1-MX-2: No CFDI = no deduction

Obtain the qualifying domestic CFDI or applicable RMF foreign-document evidence and all other deduction conditions. The >MXN 2,000 payment-method rule is separate; smaller payments do not waive invoice requirements. Fuel has stricter noncash/permit requirements. Do not invent a domestic CFDI obligation for every foreign supplier.

### T1-MX-3: RESICO prohibits expense deductions

RESICO ISR uses actually collected CFDI receipts excluding IVA, without expense deductions. Monthly rates and definitive treatment follow the RESICO section above. Verify eligibility and actual exit/re-entry conditions; the law permits a required move during a year.

### T1-MX-4: 10% ISR retenido is a credit, not income reduction

A documented professional-fee 10% ISR withholding by a persona moral is a credit, not a reduction of the earned fee. Reconcile the actual fee/IVA/IVA retention/ISR retention/platform fee; divide by 0.9 only if the proven settlement contains solely that 10% deduction from the relevant fee. RESICO uses the separate 1.25% provision.

### T1-MX-5: Meals deduction: 8.5% cap

Ordinary eligible restaurant consumption has a derived 8.5% deductible portion with card/authorised e-wallet payment; bars and representation are excluded. Qualifying travel consumption can be 100% within Art. 28 V limits, not automatically 8.5%. Travel must meet the 50-km, beneficiary and document conditions; MXN 750/day in Mexico or 1,500/day abroad is not an allowance without evidence. If only transport evidence accompanies meals, the traveller-credit-card condition applies.

### T1-MX-6: Fuel: electronic payment mandatory

- **T1-MX-6**: Gasoline and diesel expenses are only deductible when paid electronically (CFDI with electronic payment method). The required noncash method applies even below MXN 2,000, together with the qualifying supplier permit shown on the CFDI. Establish the payment method; narration alone is not proof of a cash purchase.

### T1-MX-7: Pagos provisionales are not deductible

- **T1-MX-7**: Monthly ISR advance payments made to SAT (línea de captura / complemento de pago) are not deductible expenses. They are credits against the annual tax balance.

### Tier 2 catalogue (reviewer judgement required)

| Code | Situation | Escalation Reason | Suggested Treatment |
| --- | --- | --- | --- |
| T2-MX-1 | RESICO vs. Régimen General comparison | Eligibility, actual monthly receipts, election and exit reason matter | Compare only eligible periods/methods; apply statutory next-month exit and RMF 3.13.5 cumulative adjustment where required |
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
- RESICO enrollment: sat.gob.mx → "Trámites" → "RFC y obligaciones"

## Penalties and interest

No filing-ready penalty, recargo or interest amount/method is established here. Preserve the missed-return/payment dates, actual balances and notices; do not guess a percentage or portal correction route. This specific outcome is nonusable. Check this point with one of our partner accountants.

### Red Flag Thresholds

**Red Flag Thresholds**

| Flag | Threshold |
| --- | --- |
| Relevant RESICO income > MXN 3,500,000 | Apply actual prior/current-year limit, following-month exit, proper general/letting section and compliance/re-entry conditions |
| No CFDI emitted for services | Establish actual invoice obligation for all relevant receipts, not only PJ clients |
| No pagos provisionales | Multa and recargos, verify monthly obligations met |
| Cash income without CFDI | Investigate missing income/invoice evidence; cash is not automatically tax-exempt or universally nondeductible to the payer |
| One client paid more than 50% of prior-year professional income and the work is done at that client's premises | Fees are treated as wages (asimilados) under LISR Art. 94 fr. IV ("más del 50% del total de los ingresos"); check before invoicing the year |

## Cross-border points

- **Foreign clients:** Mexican residents are taxed on income irrespective of source (LISR Art. 1), with the applicable cash/regime rules here. A foreign payer, missing Mexican RFC or payment platform does not establish a foreign source, an export, or an absence of withholding. Reconcile actual gross fees and retentions.
- **Currency:** CFF Art. 20 uses the rate at which the currency was acquired; without acquisition, use Banxico's DOF publication on the prior day, or latest earlier publication if none. Do not use an assumed receipt-day SAT spot rate.
- **Foreign credit:** Art. 5 requires qualifying foreign-source income taxed in Mexico, inclusion of the foreign tax in that income, actual tax paid/evidence and the applicable per-country Mexican tax ceiling/proportionate deductions. Foreign tax has its own statutory conversion rule. A foreign customer alone gives no credit. Treaty/source/residence conflicts and any specific treaty computation remain nonusable here. Check this point with one of our partner accountants.

## Worked examples

Both original `oa-check` blocks and all six hypothetical cases/inputs/years remain. The blocks prove arithmetic only. Example1 and the general-regime results in cases3–6 are conditional arithmetic on the SOURCE-HELD printed tariffs, not filing-ready tax. Example2 and case6's RESICO annual product illustrate statutory113-F, not an automatic2026 final amount after RMF3.13.7. No actual monthly receipt profile is supplied. Expense, personal-benefit and credit eligibility must also be established; original bank names and people are illustrative.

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

ISR (2026 tariff): MXN 67,981.92 + (MXN 500,000 − MXN 424,353.98) × 23.52%
= MXN 67,981.92 + MXN 75,646.02 × 23.52%
= MXN 67,981.92 + MXN 17,791.94 = **MXN 85,773.86**

(On the 2025 tariff the same income gave MXN 89,487.53; the 2026 update lowers it by MXN 3,713.67.)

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

ISR (2025 annual tariff, RMF 2025 Anexo 8, for the 2025 return filed in April 2026; the 2026 tariff row for this income is 424,353.98-668,840.14 at 23.52%): MXN 110,842.74 + (MXN 605,000 − MXN 590,796) × 30% = MXN 110,842.74 + MXN 4,261.20 = **MXN 115,103.94**

Foreign tax credit: no amount is computed from these conflicting facts. Apply Art.5's actual foreign-source/tax-paid/gross-inclusion/document/per-country ceiling conditions and distinct FX rule; payer country alone is insufficient.

#### Worked example 5: Banorte (Puebla, Physician)

**Bank:** Banorte statement
**Client:** Dr. Martín Cruz, physician, Puebla, hospital PJ fees + private patients (PF)

Hospital PJ (CFDI emitidos): MXN 360,000; 10% ISR retenido = MXN 36,000
Private patients (PF, no retention): MXN 120,000, pagos provisionales required

Total gross: MXN 480,000
Deductions: consulting room rent MXN 36,000, medical equipment depreciation MXN 24,000, professional insurance MXN 8,400, accounting MXN 18,000 = MXN 86,400

Taxable: MXN 480,000 − MXN 86,400 = MXN 393,600

ISR (2025 annual tariff, RMF 2025 Anexo 8, for the 2025 return filed in April 2026): MXN 60,049.40 + (MXN 393,600 − MXN 374,837.89) × 23.52%
= MXN 60,049.40 + MXN 18,762.11 × 23.52% = MXN 60,049.40 + MXN 4,412.85 = **MXN 64,462.25**

Deducciones personales inputs retained: own medical MXN12,000 + child's tuition MXN8,900 =MXN20,900. Tuition authority/eligibility remains SOURCE-HELD and medical conditions must be met, so no actual deduction is granted. Conditional arithmetic only, if the full20,900 were properly allowable: base393,600−20,900=372,700 crosses into the printed21.36% band. Tax=19,682.13+(372,700−185,852.58)×21.36%=59,592.74; saving64,462.25−59,592.74=**MXN4,869.51**, not20,900×23.52%=4,915.68. Both tariff and benefit holds prevent filing use. Qualified physician IVA exemption must be assessed separately; do not automatically add16%IVA.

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
Conditional printed2025tariff, correct band MXN75,984.56–133,536.07 at10.88%: MXN 4,461.94 + (MXN 130,000 − MXN 75,984.56) × 10.88% = MXN 4,461.94 + MXN 5,876.88 = MXN 10,338.82 − retención MXN 6,000 = MXN 4,338.82

These conditional illustrations do not establish an actual regime recommendation or2026saving. Verify full eligibility/election and actual monthly receipts before comparing. If properly in RESICO, the PJ client's1.25%withholding on60,000 isMXN750, credited under the monthly rule; otherwise the stated general-regime professional withholding isMXN6,000.

### Excel working paper template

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
5. **Deducciones autorizadas**: documented expenses with CFDI de proveedores
6. **Deducciones personales**: actual medical/insurance/mortgage/retirement and proposed tuition/IMSS payments with documents; apply eligibility/caps and the explicit source holds before claiming.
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
| Pago provisional amount unknown | Reconstruct cumulativegeneral oractualmonthlyRESICO calculation and verified credits; no inventedpaidamount |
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
> “Confirm the actual RFC regime, prior/current-year receipts, exclusions, election and any exit reason. BelowMXN3,500,000 alone does not establish eligibility. Then compare the correct cumulative general method with actual definitive RESICO monthly receipts/credits.”

**Missing CFDI:**
> “Provide the supplier's qualifying CFDI/XML or applicable foreign-supplier document, payment and business-purpose evidence. A bank statement alone is insufficient; the >MXN2,000 payment-method condition is separate from invoice requirements, and fuel is stricter.”

**No pagos provisionales:**
> “Provide actual monthly filings, receipts and notices. Reconcile the general provisional method or definitive RESICO monthly method before assessing a missed balance. Penalties/recargos and a specific correction route remain nonusable here. Check this point with one of our partner accountants.”

**Foreign income:**
> “Provide the original currency, dates, acquisition/conversion evidence, gross fees, retentions and platform settlements. Use actual CFF20 rules, not an assumed receipt-day spot rate; source and foreign-credit entitlement require separate facts.”

## Sources

Current-update actual scopes (1December2026 unless explicitly reused):

| Source/scope | URL | Read date |
|---|---|---|
| LISR targeted90/94IV/102–106/109/113E–J/151–152;5foreigncredit;27III/28I,V,XV/31/34VI; not a whole-law read | https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf | 2026-12-01 |
| RMF2026:2.7.1.14 foreign documents;3.13.5/7/8/9;RIFtransitories16/17; actual operative amending lists1–4 and26Nov5thadvance checked for3.13.7, not a whole-amendment review | https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/rmf/RMF_2026-DOF-28122025.pdf | 2026-12-01 |
| Applicable LIVA/RLIVA and LISR restaurant/car/fuel quotations reused once from completed mexico-iva proof; actual source dates retained | https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf | 2026-11-27 |
| CFF20 acquisition/priorBanxicoDOF FX quotation reused from completed mexico-iva IVA39 | https://dgesui.ses.sep.gob.mx/sites/default/files/2026-05/CFF.pdf | 2026-11-27 |

Historical source/read assertions below are preserved for provenance. They are not new reads or substitutes for missing exact dated-tariff/tuition quotations. The stopped Anexo8 was not requested; the SAT tuitionarticle below newly returned403 and was not retried. Prior actual PR90929Oct/3Nov and PR184314Nov reviews were reused only within their completed scope, not as a current-head legal PASS.

| Source | URL | Read on |
|---|---|---|
| SAT, RMF 2026 Anexo 8, read for the 2026 annual tariff (C.II), the 2025 annual tariff (C.I) and the 2026 monthly retention tariff (B.V), row by row | https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/anexos/Anexo-8-RMF-2026_DOF-28122025.pdf | 2026-11-14 |
| DOF 12-11-2021, reform decree adding RESICO, read for LISR Arts. 113-E (MXN 3,500,000 and the monthly table), 113-F (annual table) and 113-J (1.25% retention by personas morales) | https://dof.gob.mx/nota_detalle.php?codigo=5635286&fecha=12/11/2021 | 2026-11-14 |
| DOF 11-12-2013, decree issuing the LISR, second part, read for Art. 106 (10% retention on fees paid by personas morales) | https://dof.gob.mx/nota_detalle.php?codigo=5325373&fecha=11/12/2013 | 2026-11-14 |
| DOF 04-12-2006, Reglamento de la Ley del IVA, read for Art. 3 fr. I (retention of two thirds of the IVA transferred) | https://dof.gob.mx/nota_detalle.php?codigo=4939297&fecha=04/12/2006 | 2026-11-14 |
| SAT, Resolución Miscelánea Fiscal 2026, Anexo 8 (DOF 28-12-2025): annual tariffs for 2025 (C.I) and 2026 (C.II), monthly Art. 96 tariff for 2026 (B.V); sat.gob.mx timed out, read from the Internet Archive copy | https://www.sat.gob.mx/minisitio/NormatividadRMFyRGCE/documentos2026/rmf/anexos/Anexo-8-RMF-2026_DOF-28122025.pdf | 2026-10-29 |
| SAT, Resolución Miscelánea Fiscal 2025, Anexo 8 (ISR tariffs for 2025, incl. the annual tariff for LISR Art. 152) | http://omawww.sat.gob.mx/normatividad_RMF_RGCE/Paginas/documentos2025/rmf/anexos/Anexo8_RMF2025-30122024.pdf | 2026-10-28 |
| Ley del Impuesto Sobre la Renta, consolidated (Cámara de Diputados, last reform DOF 01-04-2024), Arts. 5, 27, 28, 34, 36, 94, 106, 113-E, 113-F, 113-J, 150, 151 (still last reformed DOF 01-04-2024 in the October 2026 copy) | https://www.diputados.gob.mx/LeyesBiblio/pdf/LISR.pdf | 2026-10-29 |
| Ley del Impuesto al Valor Agregado, consolidated (Cámara de Diputados), 16% general rate | https://www.diputados.gob.mx/LeyesBiblio/pdf/LIVA.pdf | 2026-10-28 |
| Reglamento de la Ley del Impuesto al Valor Agregado, Art. 3 fr. I (2/3 IVA retention by personas morales on fees from personas físicas) | https://www.diputados.gob.mx/LeyesBiblio/regley/Reg_LIVA_250914.pdf | 2026-11-02 |
| SAT, "¡Deduce la colegiatura de tus hijos!" (annual colegiaturas deduction caps by education level) | https://www.gob.mx/sat/articulos/deduce-la-colegiatura-de-tus-hijos?idiom=es | 2026-11-02 |

**Not yet confirmed:** exact 2026/2025 tariff quotations; current indexed application/amount of the printed minimum-wage sublimits and relative-income threshold; tuition benefit/conditions; own-IMSS/ISSSTE liability and voluntary-payment deduction. Affected final outcomes are nonusable, not implicitly approved. Check this point with one of our partner accountants. No penalty computation, specific treaty result, final 2027 form release, bank UI/pre-filled proposal timing or missing holiday-extension calendar is established. The original 40% foreign assertion and case 4 monetary 60% implication conflict; 17.50 is merely its hypothetical input. Actual statutory RESICO exit/definitive-monthly and moral-versus-individual withholding distinctions are now stated above.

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
