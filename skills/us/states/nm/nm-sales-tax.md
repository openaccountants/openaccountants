---
name: nm-sales-tax
description: "New Mexico GRT and compensating use tax: seller liability, state and local rate lookup by place and period, economic nexus, deductions and NTTC evidence, gross-up, TRD-41413 and TRD-41412 filing."
version: "2.2"
jurisdiction: US-NM
category: state-tax
tax_year: 2026
last_updated: 2026-12-20
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: vat-gst
type: computation
---

# New Mexico gross receipts and compensating tax, tax year 2026

> **General reference only.** Built from the official sources identified below. Written by Codex. Not reviewed by an accountant. Obtain qualified professional review before filing, paying or taking a tax position.

> **Circular 230 section 10.37:** Apply this material to the taxpayer's actual facts and the law for the relevant period, evaluate reasonable assumptions and relevant circumstances, and obtain professional review of any federal tax implications. Federal computations belong to the linked federal skills.

**Verification hold.** Do not file, quote a current rate or take a deduction from this draft. New Mexico imposes [gross receipts tax (GRT)](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) on the business. Check [compensating tax](https://realfile.tax.newmexico.gov/trd-41412ins.pdf) separately for use in New Mexico. The two original first-half 2026 examples retain their assumptions for arithmetic only.

## Scope

New Mexico businesses, remote businesses with state nexus and persons with taxable in-state use. Retains the existing `nm-sales-tax` slug while covering GRT and compensating tax. Net-income taxes belong to `nm-income-tax` and `nm-corporate-tax`; employee taxes to `nm-payroll`. Federal sales-tax concepts route to `us-sales-tax`.

The original evidence covered July 2025 through June 2026. Do not extend an old rate or deduction into the next period. Keep each location, period and tax type separate.

## Ask the client first

1. Physical presence, activities and New Mexico-sourced taxable receipts in the preceding calendar year.
2. Customer delivery/performance/use address, seller locations, transaction dates and applicable special-location sourcing.
3. Goods, services, licenses, food, medical or manufacturing transactions and exemption/deduction eligibility.
4. Gross receipts, separately stated GRT, returns, bad debts and valid NTTC or alternative evidence.
5. Out-of-state purchases, import/use date, taxable value, seller's NM tax treatment and other-state tax paid.
6. NMBTIN, assigned filing frequency, tax periods, prior returns/payments and electronic-filing obligations.

## The method, step by step

### Rates, bands and thresholds

| Item | Rate, amount and conditions | Official source |
|---|---|---|
| Business without physical presence, including marketplace provider | At least $100,000 in taxable receipts sourced to New Mexico in the previous calendar year. Use the covered sales, leases, licenses and services. | [2019 HB6 §§25 and 60(A)](https://www.nmlegis.gov/Sessions/19%20Regular/final/HB0006.pdf), [TRD overview](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) |
| Combined GRT | Use the applicable state, county and municipal components for the location and period. Since July 2025, ordinary changes occur in July. Check January exceptions such as disasters. | [TRD location and rate guidance](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) |
| Compensating tax | Use the rate schedule and reporting location code for the transaction. | [TRD-41412 p. 2](https://realfile.tax.newmexico.gov/trd-41412ins.pdf) |
| Compensating return and payment | By the 25th of the following month. Move to the next business day for a weekend or legal, state or national holiday. | [TRD-41412 p. 5](https://realfile.tax.newmexico.gov/trd-41412ins.pdf) |

1. Check physical activities before using the remote test. Verify registration and retain the New Mexico Business Tax Identification Number (NMBTIN). The [2019 enactment, §§25 and 28](https://www.nmlegis.gov/Sessions/19%20Regular/final/HB0006.pdf) presumes business receipts taxable and excludes a person engaged solely in specifically exempt transactions from registration and return duties under this Act. Check current law before using that exception.
2. Record money and other value for sales of property in New Mexico, leases, licenses and franchises employed there, in-state services and services performed elsewhere whose product is first used there. Apply the [TRD overview](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) to the facts, including research and development services.
3. Confirm which exempt receipts to exclude and which receipts to report gross before taking a deduction. Identify the legal basis, evidence and reporting code for each deduction. Check whether a Nontaxable Transaction Certificate (NTTC) or alternative evidence is permitted. The [TRD FAQ](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) confirms that some deductions have no NTTC and ordinary business expenses do not create a deduction.
4. For GRT, begin with delivery of the goods or service product. [TRD](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) flags exceptions including professional services. Verify real property situs, pickup, delivery instructions, address fallbacks and service rules under current law before assigning a location. Retain the applicable map and schedule. For the [July 2026 through June 2027 GIS layer](https://www.tax.newmexico.gov/businesses/geographic-information-system-gis/data-download/), use the [address search](https://www.tax.newmexico.gov/governments/gross-receipts-location-code-and-tax-rate-map/) to navigate, then select the actual location. Confirm the location code, district and rate with the local authorities. The layer is for reference only. The department lists Lovington Industrial Park in Lea County as missing.
5. The [2019 act, §§26, 29 and 60(A)](https://www.nmlegis.gov/Sessions/19%20Regular/final/HB0006.pdf), effective for these provisions on 1 July 2019, excludes payable state and local GRT from receipts. For a single verified full rate, multiply the net price by that rate. When the agreed total includes that tax, divide by one plus the rate and subtract the net amount from the total. If the books state tax separately and the period’s separately stated tax exceeds the amount otherwise payable on those transactions, include the excess in receipts under §7-9-6(B).
6. For billing, §7-9-6(A) in that enactment allowed separate statement of tax or an affirmative tax-included statement. The [department overview](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) instructs businesses passing tax on to state it separately. Do not clear an inclusive invoice on the arithmetic alone. Resolve the current text and practice before issuing it.
7. Test purchases from out-of-state sellers and manufacturer withdrawals separately under §7-9-7. Establish the hypothetical GRT treatment, exemption and credit facts before charging compensating tax. [TRD-41412 p. 2](https://realfile.tax.newmexico.gov/trd-41412ins.pdf) covers use of property, services, licenses and franchises. Storage for subsequent sale in the ordinary course or solely for out-of-state use is excluded from its use definition.

## Boundary and exception table

| Pattern | Classification checks before taking a position |
|---|---|
| General goods, clothing and professional services | Begin with the business presumption. Verify each claimed exemption or deduction and any service sourcing exception. |
| Grocery and prepared food | Confirm the store, qualifying food, alcohol, tobacco, hot prepared food and special reporting rules under §7-9-92. Do not deduct all food sales. |
| Resale of property, licenses and services | Check §§7-9-47, 7-9-73 and 7-9-48 separately. A resale purpose alone does not establish a deduction. |
| Prescription drugs and healthcare | Check §7-9-73.2, practitioner, payer, Medicare and service-specific conditions separately. |
| Manufacturing and software | Verify materials, equipment and services independently. Identify SaaS or digital property, license and service rights, location and actual use. |
| Marketplace | Under [HB6 §§28 and 36](https://www.nmlegis.gov/Sessions/19%20Regular/final/HB0006.pdf), obtain documentation from the provider that it is registered and has remitted or will remit tax on the covered facilitated transactions. Check for provider relief due to reasonable reliance on erroneous seller information, which can defeat the seller deduction. |

### Construction receipts from July 2027

The [legislative record](https://www.nmlegis.gov/Legislation/Legislation?chamber=S&legno=151&legtype=B&year=26) shows Senate concurrence with House amendments and signature of SB151 as Chapter 69 on 11 March 2026. The [department’s LS-2026 summary, p. 5](https://realfile.tax.newmexico.gov/LS-2026.pdf) reports a 1 July 2027 start for section 5 and a window ending before 1 July 2030. Keep it out of 2026 calculations. The [earlier committee substitute](https://www.nmlegis.gov/Sessions/26%20Regular/bills/senate/SB0151FCS.HTML) used a different end date and cannot establish the final rule.

For screening only, check construction materials and labor sold to a qualifying grantee for one Affordable Housing Act multifamily project. The department describes two separate tests, at least 80% of units for qualifying households and household annual income no greater than 80% of the applicable HUD area median. Retain the purchaser’s NTTC or alternative evidence and check separate reporting. **Do not claim the deduction** until the operative definitions, timing, evidence and final reporting instructions are confirmed.

## Worked cases

**Case 1. Tax-exclusive and tax-inclusive prices** Invented transaction dated in the first half of 2026. This example computes the **state component only**, 4.875%, to show the arithmetic. The final return must use the full actual local rate. A USD 10,000 tax-exclusive base gives USD 487.50 state component and USD 10,487.50 total. If that total already includes the component, divide by 1.04875 to recover USD 10,000, not USD 10,487.50 taxable net receipt.

```oa-check
name: New Mexico GRT state component tax exclusive versus inclusive
inputs:
  net: 10000
  state_rate: 0.04875
steps:
  - state_tax: net * state_rate
  - total: net + state_tax
  - net_from_total: total / (1 + state_rate)
  - tax_from_total: total - net_from_total
expected:
  state_tax: 487.5
  total: 10487.5
  net_from_total: 10000
  tax_from_total: 487.5
```

**Case 2. Grocery deduction** Assume a qualifying retail food store in the first half of 2026 has USD 20,000 of receipts split into USD 15,000 substantiated qualifying grocery food and USD 5,000 prepared hot food for immediate consumption. Under the assumed deduction, that leaves USD 5,000 taxable. State component is USD 243.75, versus USD 975 if all receipts were taxed, or zero if the entire food category were incorrectly deducted. Final tax must include the correct local component and reporting code.

```oa-check
name: New Mexico qualifying food deduction versus hot prepared food
inputs:
  receipts: 20000
  qualifying_food: 15000
steps:
  - taxable: receipts - qualifying_food
  - state_component: taxable * 0.04875
  - no_deduction_component: receipts * 0.04875
  - deduction_effect: no_deduction_component - state_component
expected:
  taxable: 5000
  state_component: 243.75
  no_deduction_component: 975
  deduction_effect: 731.25
```

## When to refuse or refer

Refer unsupported NTTCs, mixed healthcare reimbursement, manufacturing equipment, software characterization, tribal transactions, construction/location disputes and compensating-tax credits. Oil/gas, cannabis and insurance premium taxes are separate jobs, as is county property tax. Do not compute final tax without verified full location and period rate, including the July 2026 rate period.

## Filing and payment

**GRT.** Confirm the TRD-41413 period, filing frequency, due date, zero-return duties, payment and penalties from the current account and instructions. Do not import the compensating return’s rules. Reconcile receipts, deduction codes, taxable amounts, rates by location and credits. Save the TAP submission and payment receipts separately. For errors, the [TRD FAQ](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) calls for an amended return and any additional payment.

**GRT amendments and refunds.** Use the [filing period being corrected](https://www.tax.newmexico.gov/businesses/streamlined-grt-process/) to choose the procedure. The [7 December 2026 announcement](https://www.tax.newmexico.gov/wp-content/uploads/2026/12/20261207_New-Mexico-Taxation-Revenue-simplifies-GRT-filing-process.pdf) describes the change by filing date, but the department’s specific instructions expressly preserve the old procedure for earlier periods.

- **Before January 2027**, file the amendment and request any resulting refund separately. This includes a December 2026 return amended in 2027.
- **January 2027 and later periods**, claim any resulting refund on the amended GRT return. TAP updates automatically. If paper filing is permitted, use TRD-41413 effective 1 January 2027. The department will reject a previous or incorrect form for these periods and issue notice rtL142. Resubmit on the correct form or through TAP. Delay can lead to late filing penalties.
- Amend errors even when more tax is due and pay any additional tax. Check electronic filing and payment obligations separately. The announcement mentions $1,000 average monthly liability but gives no averaging period or exception rules. Verify those before selecting a filing method.

**Compensating tax.** Under [TRD-41412 p. 2](https://realfile.tax.newmexico.gov/trd-41412ins.pdf), for property check federal adjusted basis at the latest applicable acquisition, introduction into New Mexico or conversion to use. Check service value at performance or acquisition of the product, and license or franchise value in its New Mexico use. For property or services, start with the hypothetical GRT reporting location. If the taxpayer demonstrates first taxable use at both a different time and a different place from purchase, report at the business location of first use. Check deductions and credits before paying.

[TRD-41412 pp. 2 and 5](https://realfile.tax.newmexico.gov/trd-41412ins.pdf) describes casual filing as needed, using monthly filing status. A required December 2026 return and payment have a nominal date of 25 January 2027. Verify holiday adjustments. The instructions specify electronic filing for all required programs when combined average monthly liability across the listed programs reaches $1,000. Include compensating, gross receipts, governmental gross receipts, interstate telecommunications, leased vehicle gross receipts and surcharge, non-wage and wage withholding. Confirm the measurement period and any exceptions before choosing paper.

For this return, [TRD-41412 pp. 8 and 10](https://realfile.tax.newmexico.gov/trd-41412ins.pdf) describes a penalty for filing late with tax owed or failing to pay by the due date. For negligence or disregard of the rules without intent to defraud, the charge is 2% of tax due per month or part, capped at 20%. It gives a $5 minimum even for failure to file a required return with no tax due. Use the tax base on page 10, not the circular line reference on page 8. Interest on overdue tax is calculated daily with quarterly rate changes. The instructions exclude total interest below $1. Confirm actual rates and any relief before calculating arrears.

## Completion checklist

- Physical/economic nexus, legal activity and NMBTIN documented.
- Every exemption/deduction supported and reported with correct code; no deduction described as a blanket exemption.
- Location, period and complete rate evidence retained; midyear rates not rolled forward blindly.
- Compensating purchases checked separately; return and payment acknowledgements reconciled.

## Sources

| Source and scope actually read | URL | Read on |
|---|---|---|
| 2019 HB6 §§25–26, 28–29, 36 and 60(A) read for nexus, the taxable base, billing, platform evidence and commencement | https://www.nmlegis.gov/Sessions/19%20Regular/final/HB0006.pdf | 2026-12-20 |
| TRD GIS layers, disclaimer and missing district | https://www.tax.newmexico.gov/businesses/geographic-information-system-gis/data-download/ | 2026-12-20 |
| TRD map, address search caution | https://www.tax.newmexico.gov/governments/gross-receipts-location-code-and-tax-rate-map/ | 2026-12-20 |
| TRD 7 December notice, p. 1, general transition wording and electronic filing alert | https://www.tax.newmexico.gov/wp-content/uploads/2026/12/20261207_New-Mexico-Taxation-Revenue-simplifies-GRT-filing-process.pdf | 2026-12-20 |
| TRD amendment FAQ, period rule, paper filing, TAP and incorrect forms | https://www.tax.newmexico.gov/businesses/streamlined-grt-process/ | 2026-12-20 |
| TRD overview read for pass-through, service scope, location, July rate changes and the NTTC and amendment FAQs | https://www.tax.newmexico.gov/businesses/gross-receipts-overview/ | 2026-12-20 |
| TRD-41412, revised 11 August 2025, pp. 2, 5, 8 and 10 read for valuation, reporting location, casual filing, holiday adjustments, penalties and interest | https://realfile.tax.newmexico.gov/trd-41412ins.pdf | 2026-12-20 |
| SB151 action record read for concurrence, governor signature and chapter number | https://www.nmlegis.gov/Legislation/Legislation?chamber=S&legno=151&legtype=B&year=26 | 2026-12-20 |
| LS-2026 pp. 4–5 read for the department’s housing deduction dates, project, income, evidence and reporting tests only | https://realfile.tax.newmexico.gov/LS-2026.pdf | 2026-12-20 |
| SFC substitute §5(A) read for the earlier end date and project tests, historical comparison only | https://www.nmlegis.gov/Sessions/26%20Regular/bills/senate/SB0151FCS.HTML | 2026-12-20 |

Not yet confirmed: state and local schedules for each tax period, GRT filing and invoice rules, all transaction-specific deductions, final Chapter 69 section 5 wording, interstate credits, current electronic filing exceptions and SST status. Do not use prior local ranges, a former state rate, or a monthly zero-return assumption for both taxes.
