---
name: nm-sales-tax
description: "New Mexico GRT and compensating use tax: seller liability, state and local rate lookup by place and period, economic nexus, deductions and NTTC evidence, gross-up, TRD-41413 and TRD-41412 filing."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/nm-sales-tax"
  jurisdiction: "US-NM"
  tax_year: "2026"
  last_updated: "2026-12-24"
---

# New Mexico gross receipts and compensating tax, tax year 2026

> **General reference only.** Built from the official sources identified below. Written by Codex. Not reviewed by an accountant. Obtain qualified professional review before filing, paying or taking a tax position.

> **Circular 230 section 10.37:** Apply this material to the taxpayer's actual facts and the law for the relevant period, evaluate reasonable assumptions and relevant circumstances, and obtain professional review of any federal tax implications. Federal computations belong to the linked federal skills.

**Answer first.** New Mexico imposes **gross receipts tax (GRT)** on the business, with broad coverage of property, services and licenses. It is the state's sales tax job, but the seller owes it, not the customer. The state part is 4.875%. Counties and cities add their own rates, so the full rate depends on the location code and the period. **Compensating tax** applies to qualifying use in New Mexico of property, services, licenses or franchises bought without GRT. Sources: [NMSA 7-9-4 and 7-9-7](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf); [department overview](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/).

**Before filing.** Look up the full rate for the location and period, because this skill gives only the state part. The GRT return instructions (TRD-41413) could not be read, so check the form steps against them.

## Scope

New Mexico businesses, remote businesses with state nexus and persons with taxable in-state use. Retains the existing `nm-sales-tax` slug while covering GRT and compensating tax. Net-income taxes belong to `nm-income-tax` and `nm-corporate-tax`; employee taxes to `nm-payroll`. Federal sales-tax concepts route to `us-sales-tax`.

The rules below come from the department's edition of the law revised 1 July 2026. Local rates usually change each July, so do not carry an old local rate into the next period. Keep each location, period and tax type separate.

## Ask the client first

1. Physical presence, activities and New Mexico-sourced taxable receipts in the preceding calendar year.
2. Customer delivery/performance/use address, seller locations, transaction dates and applicable special-location sourcing.
3. Goods, services, licenses, food, medical or manufacturing transactions and exemption/deduction eligibility.
4. Gross receipts, separately stated GRT, returns, bad debts and valid NTTC or alternative evidence.
5. Out-of-state purchases, import/use date, taxable value, seller's NM tax treatment and other-state tax paid.
6. NMBTIN, assigned filing frequency, tax periods, prior returns/payments and electronic-filing obligations.

## The method, step by step

### Rates, bands and thresholds

**State part of GRT and compensating tax.** The rate is "four and seven-eighths percent" (4.875%). It becomes "five and one-eighth percent" (5.125%) from a 1 July if state GRT revenue for a fiscal year falls below "ninety-five percent" (95%) of the year before. This test covers fiscal years after 2025 and before 2030. No increase was found on 24 December 2026. Source: [NMSA 7-9-4 and 7-9-7](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf).

| Item | Rate, amount and conditions | Official source |
|---|---|---|
| Business without physical presence, including marketplace provider | At least $100,000 in taxable receipts sourced to New Mexico in the previous calendar year. Use the covered sales, leases, licenses and services. | [NMSA 7-9-3.3](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf), [TRD overview](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) |
| Combined GRT | Use the applicable state, county and municipal components for the location and period. Since July 2025, ordinary changes occur in July. Check January exceptions such as disasters. | [TRD location and rate guidance](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) |
| Compensating tax | Use the rate schedule and reporting location code for the transaction. | [TRD-41412 p. 2](https://realfile.tax.newmexico.gov/trd-41412ins.pdf) |
| GRT return and payment | By the 25th of the month after the month of the sale. With the department's approval, a filer averaging under USD 200 a month can file quarterly or semiannually, by the 25th of the month after the period ends. The USD 200 counts GRT, compensating tax and withholding together. The law now lets the department set the limit up to USD 500, so ask which limit applies. A Saturday, Sunday or holiday due date moves to the next business day, except for required electronic payments | [NMSA 7-9-11 and rule 3.2.2.13](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf); [NMSA 7-1-15, rules 3.1.4.7, 3.1.4.10 and 3.1.4.11](https://realfile.tax.newmexico.gov/Tax%20Administration%20Act.pdf) |
| Late GRT return or payment | Late payment: 2% of the unpaid tax per month or part month, up to 20%. Late filing: 2% per month or part month of the tax shown on the late return, up to 20% of that tax. The charge is the greatest of these and USD 5. The minimum applies even if the late return shows no tax. This penalty applies when the failure to pay or file is due to negligence or disregard of the department's rules, without intent to evade tax. No penalty applies if tax was paid late because of a mistake of law made in good faith and on reasonable grounds. | [NMSA 7-1-69(A) and (B)](https://realfile.tax.newmexico.gov/Tax%20Administration%20Act.pdf) |
| Interest | 7% a year from 1 July to 31 December 2026 and 8% from 1 January to 31 March 2027. Later rates were not posted on 24 December 2026 | [Department rates](https://www.tax.newmexico.gov/all-nm-taxes/penalty-interest-rates/) |
| Compensating return and payment | By the 25th of the following month. Move to the next business day for a weekend or legal, state or national holiday. | [TRD-41412 p. 5](https://realfile.tax.newmexico.gov/trd-41412ins.pdf) |

1. Check physical activities before using the remote test. Verify registration and retain the New Mexico Business Tax Identification Number (NMBTIN). [NMSA 7-9-5](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf) presumes business receipts taxable. A person engaged solely in specifically exempt transactions does not have to register or file under this Act.
2. Record money and other value for sales of property in New Mexico, leases, licenses and franchises employed there, in-state services and services performed elsewhere whose product is first used there. Apply the [TRD overview](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) to the facts, including research and development services.
3. Distinguish **exempt** receipts from **deductible** receipts. Report deductible receipts gross, then take the deduction ([FYI-206, p. 3](https://realfile.tax.newmexico.gov/FYI-206.pdf)). Someone with only exempt receipts does not file under this Act. Identify the legal basis, evidence and reporting code for each deduction. A Nontaxable Transaction Certificate (NTTC) accepted in good faith is conclusive evidence for the deduction. Without one, other evidence such as invoices, contracts or a resale statement from the buyer can work for many deductions, but the burden of proof is on the seller ([NMSA 7-9-43](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf)). The [TRD FAQ](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) confirms that some deductions have no NTTC and ordinary business expenses do not create a deduction.
4. Source each receipt with the location table below ([NMSA 7-1-14](https://realfile.tax.newmexico.gov/Tax%20Administration%20Act.pdf)). Do not send every sale to the delivery address. Retain the applicable map and schedule. For the [July 2026 through June 2027 GIS layer](https://www.tax.newmexico.gov/businesses/geographic-information-system-gis/data-download/), use the [address search](https://www.tax.newmexico.gov/governments/gross-receipts-location-code-and-tax-rate-map/) to navigate, then select the actual location. Confirm the location code, district and rate with the local authorities. The layer is for reference only. The department lists Lovington Industrial Park in Lea County as missing.
5. [NMSA 7-9-3.5](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf) excludes payable state and local GRT from receipts. For a single verified full rate, multiply the net price by that rate. When the agreed total includes that tax, divide by one plus the rate and subtract the net amount from the total. If the books state tax separately and the period’s separately stated tax exceeds the amount otherwise payable on those transactions, include the excess in receipts under §7-9-6(B).
6. For billing, [NMSA 7-9-6(A)](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf) gives two choices. State the tax separately, or state on the bill that GRT is included in the amount. Both are allowed. The [department overview](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) mentions only separate statement when the tax is passed on, but the law allows either.
7. Test purchases from out-of-state sellers and manufacturer withdrawals separately under §7-9-7. For property, the tax applies if the user manufactured it in the state, or acquired it in a transaction where the seller's receipts were not subject to GRT. It does not apply if the use would have qualified for an exemption or deduction. The user is cleared if the seller charged New Mexico compensating tax and was paid it. Sales, use or similar tax paid to another state on the same property or services is credited, up to the compensating tax due. Sources: [NMSA 7-9-7, 7-9-9 and 7-9-79](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf). [TRD-41412 p. 2](https://realfile.tax.newmexico.gov/trd-41412ins.pdf) covers use of property, services, licenses and franchises. Storage for subsequent sale in the ordinary course or solely for out-of-state use is excluded from its use definition.

### Location for GRT reporting

| Receipt | Reporting location |
|---|---|
| Real property sold, leased or licensed | The property |
| Goods and other property received at the seller's New Mexico location | The seller's location |
| Goods and other property not received there | The delivery address given by the buyer. If none is known, the buyer's address in the seller's records, then an address obtained during the sale, then the place of shipment |
| Leased goods and vehicles | The place of primary use |
| Franchises | Where the franchise is used |
| Professional services | The location of the performer, or of the seller of the product of the service. This means a service that needs an advanced degree or a state license and is not physically provided in person |
| Construction and construction-related services | The construction site |
| Services in selling real estate | The real estate |
| Transport of people or property | Where the person or property enters the vehicle |
| Other services | Where the product of the service is delivered |

Source: [NMSA 7-1-14](https://realfile.tax.newmexico.gov/Tax%20Administration%20Act.pdf).

## Boundary and exception table

| Pattern | Treatment and conditions |
|---|---|
| General goods, clothing and professional services | Taxable unless a specific exemption or deduction applies. Do not assume clothing is exempt. The small-business Saturday deduction after Thanksgiving (§7-9-116) covered only receipts before 1 July 2025. |
| Grocery and prepared food | §7-9-92 allows a deduction for food for home use that meets the federal SNAP definition, sold by a store that meets the SNAP store definition, whether or not it takes part in SNAP. Alcohol, tobacco and [food hot at the point of sale](https://www.fna.usda.gov/snap/eligible-food-items) do not qualify. State the deduction separately. A store that is neither SNAP-authorized nor certified by the department is presumed not to qualify (rule 3.2.240.8). |
| Resale of goods and licenses | Deductible under §7-9-47 with an NTTC or alternative evidence. The buyer must resell in the ordinary course of business. |
| Resale of services | Deductible under §7-9-48 on the same terms, and the resale must itself be subject to GRT or governmental GRT. |
| Prescription drugs | Deductible under §7-9-73.2, including insulin. Report the deduction separately. |
| Healthcare practitioners | Medicare payments are deductible (§7-9-77.1). Payments from managed care organizations or health insurers for commercial contract or Medicare Part C services are deductible, but fee-for-service insurer payments are not (§7-9-93). Patient copayments and deductibles are deductible only under commercial contracts, not Medicare Part C, and only before 1 July 2028. Check that the practitioner type is listed. A practice does not count as an association of practitioners if it is a 501(c)(3) body, health maintenance organization, hospital, hospice, nursing home, or solely an outpatient or intermediate care facility. For-profit hospices and nursing homes have their own Medicare deduction in §7-9-77.1(B). |
| Manufacturing | §7-9-46 covers ingredients and components (NTTC needed), consumables used up in the process, and equipment used directly in it (NTTC or alternative evidence). A utility selling consumables needs an NTTC and an agreement with the department. A manufacturer that supports the equipment deduction cannot also claim an investment credit on that equipment. |
| Software and digital goods | Property includes licenses of digital goods, and a digital good includes software delivered electronically (§7-9-3). A resale deduction can apply under §7-9-47. How a cloud subscription (SaaS) is classed is not settled here. Check this point with one of our partner accountants. |
| Marketplace | Under §§7-9-117 and 7-9-5(C), a marketplace seller may deduct sales made through the platform. Obtain documentation from the provider that it is registered and has remitted or will remit tax on the covered facilitated transactions. Check for provider relief due to reasonable reliance on erroneous seller information, which can defeat the seller deduction. |

Source for the table, unless linked: [department edition of the Act](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf).

### Construction receipts from July 2027

The [department's LS-2026 summary, p. 5](https://realfile.tax.newmexico.gov/LS-2026.pdf) reports a new deduction in section 5 of SB151 (Chapter 69), starting on 1 July 2027 for sales before 1 July 2030. Keep it out of 2026 calculations. It is not in the edition of the Act revised 1 July 2026.

For screening only, check construction materials and labor sold to a qualifying grantee for one Affordable Housing Act multifamily project. The department describes two separate tests, at least 80% of units for qualifying households and household annual income no greater than 80% of the applicable HUD area median. Retain the purchaser’s NTTC or alternative evidence and check separate reporting. **Do not claim the deduction** until the operative definitions, timing, evidence and final reporting instructions are confirmed. Check this point with one of our partner accountants.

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

Refer unsupported NTTCs, mixed healthcare reimbursement, manufacturing equipment, software characterization, tribal transactions, construction/location disputes and compensating-tax credits. Oil/gas, cannabis and insurance premium taxes are separate jobs, as is county property tax. Do not compute final tax without the full rate for the location and period, including the July 2026 rate period.

## Filing and payment

**GRT.** File **TRD-41413**, through [TAP](https://tap.state.nm.us) where possible, and pay by the 25th of the month after the period ends. Report gross receipts, deductions, taxable receipts and tax for each reporting location, then reconcile totals and credits. A business registered for GRT must file for every reporting period, even when no tax is due ([rule 3.2.2.15](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf)). The rule still names the older combined form, CRS-1. A return filed late through negligence or disregard of the rules can cost USD 5 even with no tax due. The form's line steps could not be read. Check this point with one of our partner accountants. Save the TAP submission and payment receipts separately. For errors, the [TRD FAQ](https://www.tax.newmexico.gov/businesses/gross-receipts-overview/) calls for an amended return and any additional payment. Sources: [NMSA 7-9-11](https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf); [NMSA 7-1-69](https://realfile.tax.newmexico.gov/Tax%20Administration%20Act.pdf).

**Electronic filing and payment.** The department says taxpayers with average monthly tax of USD 1,000 must [file and pay electronically](https://www.tax.newmexico.gov/wp-content/uploads/2026/12/20261207_New-Mexico-Taxation-Revenue-simplifies-GRT-filing-process.pdf). [Exceptions and waivers](https://www.tax.newmexico.gov/tax-professionals/e-filing-mandates-overview/) exist for most programs. Separately, the law requires electronic payment if the average tax payment for the group (GRT, compensating tax and withholding among them) was USD 25,000 or more in the previous calendar year ([NMSA 7-1-13.1](https://realfile.tax.newmexico.gov/Tax%20Administration%20Act.pdf)). How the USD 1,000 average is measured was not confirmed. Check this point with one of our partner accountants.

**GRT amendments and refunds.** Use the [filing period being corrected](https://www.tax.newmexico.gov/businesses/streamlined-grt-process/) to choose the procedure. The [7 December 2026 announcement](https://www.tax.newmexico.gov/wp-content/uploads/2026/12/20261207_New-Mexico-Taxation-Revenue-simplifies-GRT-filing-process.pdf) describes the change by filing date, but the department’s specific instructions expressly preserve the old procedure for earlier periods.

- **Before January 2027**, file the amendment and request any resulting refund separately. This includes a December 2026 return amended in 2027.
- **January 2027 and later periods**, claim any resulting refund on the amended GRT return. TAP updates automatically. If paper filing is permitted, use TRD-41413 effective 1 January 2027. The department will reject a previous or incorrect form for these periods and issue notice rtL142. Resubmit on the correct form or through TAP. Delay can lead to late filing penalties.
- Amend errors even when more tax is due and pay any additional tax. Check electronic filing and payment obligations separately, as above.

**Compensating tax.** Under [TRD-41412 p. 2](https://realfile.tax.newmexico.gov/trd-41412ins.pdf), for property check federal adjusted basis at the latest applicable acquisition, introduction into New Mexico or conversion to use. Check service value at performance or acquisition of the product, and license or franchise value in its New Mexico use. For property or services, start with the hypothetical GRT reporting location. If the taxpayer demonstrates first taxable use at both a different time and a different place from purchase, report at the business location of first use. Check deductions and credits before paying.

[TRD-41412 pp. 2 and 5](https://realfile.tax.newmexico.gov/trd-41412ins.pdf) describes casual filing as needed, using monthly filing status. The GRT rule on returns with no tax due also names compensating tax, but these newer instructions let a casual filer file only when needed. If you are registered for regular compensating tax returns, confirm with the department before skipping a period. A required December 2026 return and payment have a nominal date of 25 January 2027. Verify holiday adjustments. The instructions specify electronic filing for all required programs when combined average monthly liability across the listed programs reaches $1,000. Include compensating, gross receipts, governmental gross receipts, interstate telecommunications, leased vehicle gross receipts and surcharge, non-wage and wage withholding. Confirm the measurement period and any exceptions before choosing paper.

For this return, [TRD-41412 pp. 8 and 10](https://realfile.tax.newmexico.gov/trd-41412ins.pdf) describes a penalty for filing late with tax owed or failing to pay by the due date. For negligence or disregard of the rules without intent to defraud, the charge is 2% of tax due per month or part, capped at 20%. It gives a $5 minimum even for failure to file a required return with no tax due. No penalty applies if tax was paid late because of a mistake of law made in good faith and on reasonable grounds ([NMSA 7-1-69(B)](https://realfile.tax.newmexico.gov/Tax%20Administration%20Act.pdf)). Use the tax base on page 10, not the circular line reference on page 8. Interest on overdue tax is calculated daily with quarterly rate changes. The instructions exclude total interest below $1. Use the interest rates above and check any relief before calculating arrears.

## Completion checklist

- Physical/economic nexus, legal activity and NMBTIN documented.
- Every exemption/deduction supported and reported with correct code; no deduction described as a blanket exemption.
- Location, period and complete rate evidence retained; midyear rates not rolled forward blindly.
- Compensating purchases checked separately; return and payment acknowledgements reconciled.

## Sources

| Source and scope actually read | URL | Read on |
|---|---|---|
| Gross Receipts and Compensating Tax Act and rules, department edition revised 1 July 2026. Read for §§7-9-3, 3.3, 3.5, 4 to 7, 9, 11, 43, 46 to 48, 73, 73.2, 77.1, 79, 92, 93, 116 and 117, and rules 3.2.2.13, 3.2.2.15, 3.2.240.8 and 3.2.240.9 | https://realfile.tax.newmexico.gov/Gross%20Receipts%20and%20Compensating%20Tax%20Act_2026.07.01.pdf | 2026-12-24 |
| Tax Administration Act and rules, department edition revised 1 July 2026. Read for §§7-1-13.1, 7-1-14, 7-1-15, 7-1-67 and 7-1-69, and rules 3.1.4.7, 3.1.4.10 and 3.1.4.11 | https://realfile.tax.newmexico.gov/Tax%20Administration%20Act.pdf | 2026-12-24 |
| FYI-206, marketplace sales, revised July 2023. Read for how the GRT return shows gross receipts and deductions, p. 3 | https://realfile.tax.newmexico.gov/FYI-206.pdf | 2026-12-24 |
| Penalty and interest page. Read for the quarterly rates to 31 March 2027 | https://www.tax.newmexico.gov/all-nm-taxes/penalty-interest-rates/ | 2026-12-24 |
| Electronic filing and payment page. Read for exceptions and waivers | https://www.tax.newmexico.gov/tax-professionals/e-filing-mandates-overview/ | 2026-12-24 |
| USDA list of food SNAP covers. Read for hot food, alcohol and tobacco | https://www.fna.usda.gov/snap/eligible-food-items | 2026-12-24 |
| TRD GIS layers, disclaimer and missing district | https://www.tax.newmexico.gov/businesses/geographic-information-system-gis/data-download/ | 2026-12-20 |
| TRD map, address search caution | https://www.tax.newmexico.gov/governments/gross-receipts-location-code-and-tax-rate-map/ | 2026-12-20 |
| TRD 7 December notice, p. 1, general transition wording and electronic filing alert | https://www.tax.newmexico.gov/wp-content/uploads/2026/12/20261207_New-Mexico-Taxation-Revenue-simplifies-GRT-filing-process.pdf | 2026-12-20 |
| TRD amendment FAQ, period rule, paper filing, TAP and incorrect forms | https://www.tax.newmexico.gov/businesses/streamlined-grt-process/ | 2026-12-20 |
| TRD overview read for pass-through, service scope, location, July rate changes and the NTTC and amendment FAQs | https://www.tax.newmexico.gov/businesses/gross-receipts-overview/ | 2026-12-20 |
| TRD-41412, revised 11 August 2025, pp. 2, 5, 8 and 10 read for valuation, reporting location, casual filing, holiday adjustments, penalties and interest | https://realfile.tax.newmexico.gov/trd-41412ins.pdf | 2026-12-20 |
| LS-2026 pp. 4–5 read for the department’s housing deduction dates, project, income, evidence and reporting tests only | https://realfile.tax.newmexico.gov/LS-2026.pdf | 2026-12-20 |

Not yet confirmed: local rate schedules for each tax period, the TRD-41413 line steps, how the USD 1,000 electronic filing average is measured, the classification of cloud subscriptions, the final wording of Chapter 69 section 5, and SST status. Check this point with one of our partner accountants. Do not use prior local ranges, a former state rate, or assume that compensating tax follows the GRT rule on returns with no tax due.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-24. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `nm-sales-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/nm-sales-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
