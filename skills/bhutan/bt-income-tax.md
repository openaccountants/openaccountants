---
name: bt-income-tax
description: "Compute 2026 individual income tax, residence, employment and education reliefs, final withholding and annual filing in Bhutan."
jurisdiction: BT
tax_year: 2026
last_updated: 2026-12-19
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
version: "2.4"
type: situation-rules
---

# Bhutan Personal Income Tax (2026) | v2.4

Apply the 2025 Act from 1 January 2026. Preserve prior-year rights and obligations unless expressly changed. Classify residence and source, then separate exempt and final-withholding receipts before applying the ordinary bands to taxable income. Check presumptive business treatment first. [Act ss. 2–5, 10–20 and Schedules 1–2](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf).

## Who this applies to

An individual is resident if domiciled in Bhutan, unless a permanent home is outside Bhutan throughout the year and no permanent home is in Bhutan; or present in Bhutan during the income year, with that presence falling within periods aggregating at least 183 days in any 12-month period commencing or ending in the year; or a Bhutan Government employee or official posted abroad. A part-day counts. The normal whole-year rule has an exception for residence arising only through the day test, which starts at the beginning of the relevant period. [ss.226-232](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf)

Resident business income is assessed irrespective of source. Calculate Bhutan and foreign business results separately. Employment, investment and other income, and non-residents' business income, enter the ordinary computation only to the extent sourced in Bhutan. Check [business income and presumptive treatment](bt-corporate-income-tax.md) separately. [Act ss. 13, 19–20, 236](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf).

## Rates, bands and thresholds

| Item | Rule for 2026 | Official source |
|---|---|---|
| Taxable income up to Nu.300,000 | Nil tax (0%). | [Schedule 1 paragraph 1](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) |
| Over Nu.300,000 to Nu.500,000 | 5% of the excess over Nu.300,000. | [Schedule 1 paragraph 1](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) |
| Over Nu.500,000 to Nu.750,000 | Nu.10,000 plus 10% of the excess over Nu.500,000. | [Schedule 1 paragraph 1](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) |
| Over Nu.750,000 to Nu.1,200,000 | Nu.35,000 plus 15% of the excess over Nu.750,000. | [Schedule 1 paragraph 1](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) |
| Over Nu.1,200,000 to Nu.2,000,000 | Nu.102,500 plus 20% of the excess over Nu.1,200,000. | [Schedule 1 paragraph 1](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) |
| Over Nu.2,000,000 to Nu.3,500,000 | Nu.262,500 plus 25% of the excess over Nu.2,000,000. | [Schedule 1 paragraph 1](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) |
| Over Nu.3,500,000 | Nu.637,500 plus 30% of the excess over Nu.3,500,000. | [Schedule 1 paragraph 1](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) |
| Resident employment deduction | Lower of 15% of total employment income and Nu.150,000. Do not copy separate historical PF/GIS deductions into this calculation. | [Act s. 44](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) |
| Resident education relief | Lower of qualifying actual costs and Nu.350,000 with clear supporting documents. Without clear documentary evidence, Nu.50,000 for qualifying expenses. Check the child credit election below. | [Schedule 6 paragraph 1, ss. 160–162](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) and [Rules 47–54, 148–150](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf) |
| First primary home | Resident citizen of Bhutan, lower of qualifying interest paid in the year and Nu.200,000. Loan for acquisition, construction or major renovation of the first home used as the primary residence. | [Schedule 6 paragraphs 2–3](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) and [Rules 55–58](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf) |
| Taxable individual investment interest and dividends | 10% under the resident-payer rule, subject to source, exclusions and annual exemptions below. Distinguish the final charge from provisional fixed-deposit collection. | [Act ss. 266–268, 280 and Schedule 1 paragraph 7](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) and [Rule 163](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf) and [July notice](https://www.drc.gov.bt/wp-content/uploads/2026/07/Fixed-Deposit-Interest-Notification.pdf) |

## The base

Keep employment, business, investment and other income separate. Include salary, bonuses, allowances and taxable non-cash remuneration, checking s. 24 exclusions before the employment deduction. Rent and royalties are investment receipts unless effectively connected to business or already treated as employment. Resident cash-crop cultivation and harvesting, including the grower's direct sale, are exempt. Separate ancillary storage, transport and intermediary or resale income. [Act ss. 16–24, 27(8), 29–32 and Schedule 3 paragraph 14](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf).

For an individual outside business, the annual exemptions cover fixed-deposit interest up to Nu.400,000 and dividends up to Nu.300,000. Check government bond interest and deposit accounts with scheduled incremental contributions or interest with principal withdrawable at will separately. Section 266 concerns a resident payer and Bhutan-source payment or allocation. Exclude s. 264 payments, individuals paying outside business, interest paid to resident financial institutions and exempt amounts. Taxable individual investment interest and dividends under s. 31(1) carry final withholding. Business receipts under s. 27(8) do not. Refer business withholding rates for other recipients. [Act ss. 266–268, 280 and Schedule 3 paragraphs 5, 7–9](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) and [Rule 163](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf).

For individual bank deposits distinguish earnings before 1 January 2026 even if paid later. Those earnings remain exempt and excess deductions on them are refundable after verification. Banks withhold provisionally only on interest earned from that date. Reconcile against the annual exemption. [Ministry notice of 29 July 2026](https://www.drc.gov.bt/wp-content/uploads/2026/07/Fixed-Deposit-Interest-Notification.pdf).

Education relief covers the resident’s own or biological/legally adopted dependent child’s qualifying education. Rule 47 limits costs to tuition, examinations, boarding/accommodation and fees paid to licensed daycare or Early Childhood Care and Development (ECCD) centres. Study other than daycare/ECCD must last at least 6 months and lead to formal certification. A dependent child’s tertiary/professional programme must be full-time or equivalent part-time or distance learning, provided by an institution recognized by the competent authority and lead to the first tertiary degree, diploma or initial professional or vocational licence or qualification allowing entry to practice. Later postgraduate, advanced or continuing-professional courses are excluded. Only one parent may claim for a particular child in an income year. For a child under 18 who must file, a biological/adoptive parent required to file claims the expenses. The child may claim self-education only if no such parent must file by virtue of s.293. Claim only costs not covered by scholarships or other assistance, in the payment year, including advance payments. Retain receipts and proof that the claimant parent paid foreign-study costs. [Rules 47–54](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf).

**Choose one child benefit.** A resident Bhutanese citizen with a biological or legally adopted child under 18 can elect the parenthood tax credit or education relief for that child, never both. Credit amounts are Nu.1,000 for the first child, Nu.1,250 for the second, Nu.5,000 for the third and Nu.10,000 for the fourth and each subsequent child. The credit cannot be refunded or carried forward. Only one parent can claim the credit per qualifying child and year. If both qualify, the first submitted claim controls unless they jointly elect the other parent in writing. No split is allowed. [Act ss. 160–162](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) and [Rules 148–150](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf).

Retain ownership, loan and interest records. Check lawful ownership, ordinary occupation as the main home and primarily residential use. Only one primary residence at a time qualifies. Where resident citizens jointly own a qualifying first home, each who incurred and paid interest applies the cap to that person's own payments. Check rental interest separately. Total Schedule 6 relief cannot exceed total assessable income. Unused excess under this cap cannot be carried back or forward. [Schedule 6 paragraphs 2–3, 10–11](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) and [Rules 55–58](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf).

Historically the former Act charged a 10% surcharge on annual personal income tax of at least Nu.1,000,000. Do not apply it to gross earnings or add it to the 2026 bands. Check old-year PF/GIS, rental-loan, education and rate claims against that year's authority. [Former Act Part III s. 14A](https://www.drc.gov.bt/wp-content/uploads/2024/11/Income-Tax-Act-of-the-Kingdom-of-Bhutan-2001_Fourth-Edition.pdf) and [2025 Act ss. 2–5 and Schedule 1](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf).

## Deadlines and filing

For calendar 2026 the normal filing period is 1 February through 30 April 2027. Assessment tax is due 30 April 2027. Apply a different 12-month income year only with approval. Use the specified electronic form and platform. Hard copy requires prior written permission. Apply in writing for a filing extension at least ten days before the deadline. The department can grant an extension once for reasonable cause, normally up to 30 days or longer in exceptional circumstances. Payment stays due on the original date. [Act ss. 263, 290, 336–341, 706(40)](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) and [Rules 181, 190](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf).

A resident individual who neither held a business licence nor conducted business at any point in the year and whose total income does not exceed Nu.300,000 generally need not file. A non-resident needs both no ordinary tax payable and only final-withholding receipts. DRC can still require filing and voluntary returns remain possible. For an inactive business with only regulatory activity, file the prescribed declaration. Business registration or activity prevents reliance on the low-income exemption. [Act ss. 290–295](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) and [Rules 186–188](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf).

For otherwise exempt low-income filers, Rule 188(2) requires a return to claim withheld tax back. Rule 189 separately provides for automatic refunds and no return for final-withholding dividends and interest. Keep any independent filing duty for other receipts. Confirm a mixed refund case with DRC. [Rules 188–189](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf).

For income year 2025 the notice set personal filing at 1 January to 28 February 2026 and BIT, CIT and exempt organisations at 1 January to 31 March 2026. Keep these dates and the old RAMIS and BETA procedures separate from 2026 income. [DRC 29 December 2025 notice](https://www.drc.gov.bt/wp-content/uploads/2025/12/Tax-Filing-Notification_IY-2025_final.pdf).

Assemble identity, TPN, residence proof, income schedules, relief evidence, withholding and prepayment records. Annexure IV Form ITR-1 Part A identifies the filer and residence. Part B takes employment, business, investment and other income from Schedules A–D and records reliefs and tax paid. Its printed net-tax expression subtracts the child credit from total taxes paid. Recompute the statutory liability using the bands before applying allowable credits. Reconcile non-final withholding and prepayment once, excluding final-withholding tax from that credit. Keep assessment, submission and payment receipts. [Annexure IV ITR-1 Parts A–B](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf) and [Act ss. 10–17, 280–284, 289](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf).

The [10 November DRC notice](https://www.drc.gov.bt/transition-to-the-bhutan-integrated-taxation-system-income-tax-module/) announced 1 January 2027 for implementation of the BITS income module in place of RAMIS and automatic TPN assignment for existing taxpayers. The [27 November notice](https://www.drc.gov.bt/wp-content/uploads/2026/11/Public-Notification.pdf) gave a 2 December 2026 launch and temporary registration interruption. Preserve old and new TPN correspondence. Neither announcement confirms the working submission or payment route for a specific return. Verify that route with DRC before filing.

## Penalties and interest

Filing late, after any permitted extension, costs a non-company Nu.100 daily. A s. 600 notice does not add a separate late-filing charge for the same failure. Unpaid tax carries 15% simple annual interest from the due date to payment, capped at the liability. Filing extensions do not move payment. [Act ss. 341, 442–450 and 664–665](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf).

## Cross-border points

Check the payer, source and residence. The general final-withholding rule for non-resident payments subject to withholding excludes amounts derived through a Bhutan permanent establishment, significant economic presence or an asset in Bhutan. Where a final payment falls outside collection, including the individual-payer or non-resident-payer situations in s. 282, use prepayment and assessment. Distinguish a payer's failure to deduct from a statutory exception. No treaty rate is assumed. [Act ss. 268, 280–284](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf).

## Two worked examples that recompute

A resident has only taxable employment of Nu.600,000, with no exclusions, other reliefs or credits. The annual deduction is Nu.90,000, taxable income Nu.510,000 and tax Nu.11,000, all derived. [ss.21-24, 44](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf); [Schedule 1 paragraph 1](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf)

```oa-check
name: Resident employment annual computation
inputs:
  employment: 600000
steps:
  deduction: min(employment * 0.15, 150000)
  taxable: employment - deduction
  tax: 10000 + (taxable - 500000) * 0.10
expected:
  deduction: 90000
  taxable: 510000
  tax: 11000
```

Assume the education route was chosen and no child credit is claimed. A resident’s Nu.1,200,000 employment income gives the capped Nu.150,000 deduction. Qualifying documented education expenses of Nu.400,000 support Nu.350,000 relief, leaving taxable income Nu.700,000 and tax Nu.30,000. With no clear documentary evidence, the statutory education branch allows Nu.50,000, leaving Nu.1,000,000 and tax Nu.72,500. The Nu.42,500 difference is derived. The course and parent conditions are assumed met in both branches. This comparison does not authorize an undocumented actual-cost claim. [ss.21-24, 44](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf); [Schedule 6 paragraphs 1,10-12](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf); [rr.47-54](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf); [Schedule 1 paragraph 1](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf)

```oa-check
name: Education evidence changes annual tax
inputs:
  employment: 1200000
  education_paid: 400000
steps:
  employment_deduction: min(employment * 0.15, 150000)
  documented_relief: min(education_paid, 350000)
  documented_taxable: employment - employment_deduction - documented_relief
  documented_tax: 10000 + (documented_taxable - 500000) * 0.10
  no_documents_taxable: employment - employment_deduction - 50000
  no_documents_tax: 35000 + (no_documents_taxable - 750000) * 0.15
  difference: no_documents_tax - documented_tax
expected:
  documented_taxable: 700000
  documented_tax: 30000
  no_documents_taxable: 1000000
  no_documents_tax: 72500
  difference: 42500
```

## Ask the client first

- Which income year and approved accounting period?
- Domicile, permanent homes, travel days and any Government posting?
- Every income source, payer, business connection and final-withholding certificate?
- Education course, dependent/parent claimant, receipts, scholarships and payment year?
- Citizenship, ownership, first-home use and interest actually paid?
- TPN, prior filings, tax paid and any DRC notice?

## Sources

| Source | Read for | Read date |
|---|---|---|
| [Income Tax Act of Bhutan 2025](https://www.drc.gov.bt/wp-content/uploads/2025/09/Income-Tax-Act-of-Bhutan-2025.pdf) | Read for income, residence, credits, filing and sanctions under sections 2–44, 160–162, 226–236, 263–295, 336–341, 442–450, 664–665, 706(40), Schedules 1, 3 and 6, cited portions. | 2026-12-19 |
| [Rules on the Income Tax Act 2025](https://www.drc.gov.bt/wp-content/uploads/2026/01/Rules-on-the-Income-Tax-Act-of-Bhutan-2025.pdf) | Read for education, home and child eligibility, investment withholding and refund routes under Rules 47–58, 148–150, 163, 181, 186–190 and Annexure IV ITR-1. | 2026-12-19 |
| [Historical Income Tax Act 2001, Fourth Edition](https://www.drc.gov.bt/wp-content/uploads/2024/11/Income-Tax-Act-of-the-Kingdom-of-Bhutan-2001_Fourth-Edition.pdf) | Read for the historical surcharge threshold in Part III s. 14A. | 2026-12-19 |
| [DRC income-year 2025 filing notice, 29 December 2025](https://www.drc.gov.bt/wp-content/uploads/2025/12/Tax-Filing-Notification_IY-2025_final.pdf) | Read for historical PIT and business windows, including RAMIS and BETA routing. | 2026-12-19 |
| [Ministry of Finance fixed-deposit notice, 29 July 2026](https://www.drc.gov.bt/wp-content/uploads/2026/07/Fixed-Deposit-Interest-Notification.pdf) | Read for provisional withholding, commencement and refunds. | 2026-12-19 |
| [DRC transition, 10 November 2026](https://www.drc.gov.bt/transition-to-the-bhutan-integrated-taxation-system-income-tax-module/) | Read for the announced implementation and TPN assignment. | 2026-12-19 |
| [DRC notice, 27 November 2026](https://www.drc.gov.bt/wp-content/uploads/2026/11/Public-Notification.pdf) | Read for the registration pause and scheduled December launch. | 2026-12-19 |

Not yet confirmed: former 2025 personal bands and PF/GIS or rental-loan conditions, multiplying the education cap per child, other-recipient business withholding, disputed benefit allocation, treaty relief or the live BITS submission, payment and refund steps. Refer these points before action.
