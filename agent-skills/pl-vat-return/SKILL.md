---
name: pl-vat-return
description: "Polish VAT rules for an established active VAT taxpayer using ordinary domestic monthly reporting in 2026: taxable supplies, general tax point, consideration, input entitlement and exclusions, electronic records/declaration and payment deadlines. Unsupported input-period and special outcomes remain held. Retains routes for registration, rates, schemes, cross-border and KSeF, plus six original case inputs; no final filing certification."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/pl-vat-return"
  jurisdiction: "PL"
  tax_year: "2026"
  last_updated: "2026-12-09"
---

# Polish VAT return: ordinary monthly rules and specialist routes (v3.2)

## Scope

This Guide supplies the bounded ordinary rules below and retains routes to [poland-vat-return](poland-vat-return.md) for the remaining VAT methods. The slug is retained for existing links, including [pl-cross-border](pl-cross-border.md) and [pl-cit-corporate-tax](pl-cit-corporate-tax.md).

**A pointer is not source verification.** Load the relevant Guide, read its complete conditions and unresolved-source list, and hold any affected outcome whose evidence or client facts are missing. Neither the existence of this pointer nor a destination's headline proves a rate, exemption, deadline, deduction, penalty or actual filing. The routes alone supply no independent tax computation; the bounded rules below do not certify an actual return.

## Ask the client first

- Confirm active VAT registration, the actual reporting month and lawful monthly/non-cash regime; identify any advance, voucher, continuous supply or special tax point.
- Obtain the sales and purchase invoices, delivery/service dates, all consideration and directly price-linked subsidies, supplier incidental costs, and actual taxed/private/exempt use. A bank export alone is insufficient.
- Establish the applicable rate, exclusions and input-claim period, any prior claims/carryovers, and current filing schema/authorization before releasing a return total or submission.

## The method, step by step

1. Beyond the ordinary profile below, for VAT-R, rates, exemptions, JPK_V7M/JPK_V7K, payment, refunds, split payment, the white list, reverse charge or return consequences, load [poland-vat-return](poland-vat-return.md).
2. For KSeF mandate scope, transition concessions, receipt/issue dates, offline modes, permissions, storage or invoice penalties, load [poland-einvoice](poland-einvoice.md).
3. For VAT on cross-border supplies together with income-tax residence, permanent establishment or withholding, also load [pl-cross-border](pl-cross-border.md). Do not use an income-tax permanent-establishment test as a VAT fixed-establishment conclusion.
4. For a company also asking about income tax, also load [pl-cit-corporate-tax](pl-cit-corporate-tax.md). A VAT payment/penalty rule does not by itself establish income-tax cost deductibility.

Do not infer a rate, place, customer status, deduction or supplier's legal entity solely from a bank description. Obtain the actual invoice/supply and business-use evidence. Do not copy old JPK box or GTU defaults into a current filing without the applicable technical specification.

## Ordinary domestic monthly VAT rules

Use this profile only after establishing an active VAT taxpayer carrying on independent economic activity, a taxable domestic supply, the applicable rate and ordinary monthly reporting. It does not determine an exemption, rate classification, quarterly or cash-method election, cross-border place, special scheme or a particular taxpayer's registration. [VAT Act, arts 5 and 15](https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf).

### Rate for the ordinary profile

| Supply after actual classification | Applicable rate / boundary | Official URL |
|---|---|---|
| Ordinary domestic standard-rated supply in 2026 | 23% under the temporary art. 146ef regime; this is not a universal or permanent rate. The completed companion's matching 2026 applicability is reused. Re-establish the operative period before extending it beyond that scope. | https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf |
| Reduced, zero-rated or exempt supplies | Outside this ordinary profile; establish the exact category and conditions before choosing a rate or exemption. | https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf |

1. **Fix the tax point.** Under the general art. 19a(1) rule, VAT liability arises on delivery of the goods or performance of the service. Bank posting or invoice date alone is not that general trigger. The statutory exceptions must be checked first. Advances, continuous or specially timed supplies, vouchers and cash-method cases are outside this ordinary profile; hold their period until the applicable rule is established. [Art. 19a(1)](https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf).
2. **Build the output-tax base.** Under ordinary art. 29a(1) and (6), include everything received or receivable for the sale from the buyer, recipient or a third party, including subsidies directly affecting the price. Include supplier-charged incidental commissions, packing, transport and insurance and relevant taxes/duties/charges; exclude VAT itself. The statutory special-base provisions are separate. Do not use a processor's net settlement as the sales base. Apply the independently established rate to the supported base; a bank description does not classify a supply. [Art. 29a](https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf).
3. **Test input entitlement separately.** Ordinary invoice-based input VAT requires eligible goods/services used for taxed activities and a received invoice; active VAT registration and the art. 88 exclusions must also be resolved. A bank payment alone is insufficient. Exempt/non-taxable transactions, non-existent suppliers, unperformed transactions and incorrect amounts cannot establish the corresponding deduction. Accommodation and restaurant services have a block with specific statutory exceptions; establish any applicable exception independently instead of assuming every meal or resale qualifies. Private/mixed use, vehicles and other special restrictions require their own rules. This entitlement screen does **not** establish the claim period: the operative art. 86 timing/carryover/correction conditions are not supplied here. Hold any input amount and resulting return total until those conditions are independently established. [Arts 86(1)–(2) and 88](https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf).
4. **Prepare the ordinary monthly filing and payment.** For a taxpayer validly within the ordinary monthly regime, the electronic document combines the declaration and VAT records. It is due by the 25th of the following month; ordinary monthly tax is also payable by the 25th of the month following the month in which liability arose. Record transmission and payment separately. Quarterly, transition, import and special-scheme rules are not covered by this default. Establish the actual applicable schema, fields and authorization before transmission; this method supplies no live filing or current box assignment. [Arts 99, 103 and 109](https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf).
5. **Apply the calendar qualification.** If the last day is a Saturday or statutory day off, the deadline is the next day after the day or days off, unless a tax statute provides otherwise. Establish the actual statutory holiday and any special deadline rather than treating every bank closure as an extension. [Tax Ordinance deadline rule](https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf).
6. **Release only supported working-paper amounts.** Reconcile the actual supply, base, tax point and supported input entitlement/period before producing a net return figure. An unresolved input-period, exclusion, credit/refund or schema condition is a non-usable hold. Retain the evidence and unresolved items; do not infer a cash refund from an excess-input working paper.

## Worked cases

These are new hypothetical ordinary domestic monthly working papers. Active VAT status, standard-rated classification and the applicable 2026 rate are stipulated, not awarded. No advance or special tax-point rule applies. The second case additionally stipulates that the eligible input's claim-period conditions have been independently established; it does not supply those missing timing rules. The six original April transaction inputs below remain unchanged and unresolved.

**Consideration is wider than the bank receipt.** All five following consideration components are given VAT-exclusive and non-overlapping; the transport and duties are not already included in the customer amounts. The VAT-exclusive portion of customer receipts of PLN 1,000, receivable consideration of PLN 200, a directly price-linked subsidy of PLN 100, supplier-charged transport of PLN 50 and relevant duties of PLN 20 produce a base of PLN 1,370 and output VAT of PLN 315.10 at the stipulated 23%. VAT itself is not added to that base. [Art. 29a and 146ef](https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf).

```oa-check
name: Ordinary Polish VAT consideration includes receivable and incidental amounts
inputs:
  customer_receipts: 1000
  receivable: 200
  direct_price_subsidy: 100
  transport: 50
  duties: 20
  applicable_rate: 0.23
steps:
  - taxable_base: customer_receipts + receivable + direct_price_subsidy + transport + duties
  - output_vat: taxable_base * applicable_rate
expected:
  taxable_base: 1370
  output_vat: 315.10
```

**Input entitlement and timing must both be established.** Against that PLN 315.10 output, a genuine otherwise-eligible invoice has PLN 230 VAT, wholly for taxed business activity, in the independently established claim period. Another PLN 23 is VAT on an ordinary restaurant service with no statutory exception; PLN 46 relates to personal use. Only PLN 230 is included as input: the conditional working-paper payable is PLN 85.10. No carryover, refund or other adjustment is stipulated. [Arts 86 and 88](https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf).

```oa-check
name: Polish VAT working paper excludes restaurant and personal input
inputs:
  output_vat: 315.10
  eligible_invoice_vat: 230
  restaurant_vat_no_exception: 23
  personal_vat: 46
steps:
  - excluded_vat: restaurant_vat_no_exception + personal_vat
  - input_vat: eligible_invoice_vat
  - working_paper_payable: output_vat - input_vat
expected:
  excluded_vat: 69
  input_vat: 230
  working_paper_payable: 85.10
```

## Earlier topics and case destinations

The earlier duplicate's rates, registration, exemptions, cash/quarterly method, tax points, deduction, car use, mixed supplies, refunds, MPP, white list, FX and penalty topics belong in the VAT destination; KSeF belongs in the e-invoice destination. Supplier-pattern categories, intake/refusal routes, Transactions/Box Summary worksheets, bank-language/CSV conventions, JPK/GTU assignments and reconciliation remain workflow destinations. Their historical defaults are not validated by this pointer. Actual legal scope and current schema take precedence over a vendor-name rule or old worksheet.

These six original April 2026 transaction inputs are preserved for that review. They are **reference inputs only**, with no tax treatment or current box assignment established here:

| Original case | Original input |
|---|---|
| Non-EU SaaS | 03.04.2026; NOTION LABS INC; DEBIT; Monthly subscription; USD 16.00; PLN 64.32 |
| EU advertising service | 10.04.2026; GOOGLE IRELAND LIMITED; DEBIT; Google Ads April 2026; −PLN 3,800.00 |
| Client dinner | 15.04.2026; RESTAURACJA POD SAMSONEM; DEBIT; Client dinner; −PLN 450.00 |
| Domestic laptop | 18.04.2026; DELL POLSKA; DEBIT; Invoice FV/2026/04/41 Laptop; −PLN 7,995.00 |
| German business receipt | 22.04.2026; STUDIO KREBS GMBH; CREDIT; Invoice PL-2026-018 IT consultancy; +PLN 16,500.00 |
| Mixed-use car lease | 28.04.2026; TOYOTA LEASING POLSKA; DEBIT; Car lease May; −PLN 2,200.00 |

Load the destination's corresponding purchase, service-place, blocked-input, vehicle and payment conditions before resolving a case. In particular, do not turn an outside-Poland service into a Polish zero-rated sale or assume absence from KSeF automatically denies deduction.

## When to refuse or refer

- If the actual period, transaction, special scheme, law commencement or source conditions are outside the destination's qualified coverage, hold the affected answer. Do not infer that every part of an amending act starts on the same date.
- Excise, customs and retail sales tax require their own appropriate coverage; this VAT router does not decide them.
- Missing operative proof is a non-usable hold, not an instruction to apply an unsupported default.

## Mistakes to avoid

- **2026-12-09:** A route to another Guide is not the rule itself. Use the ordinary rules above only within their stated profile; they do not make a bank payment deductible, establish an input claim period or certify a filing.

## Sources

| Routing reference | URL | Applicability checked |
|---|---|---|
| Standard-rate temporary art. 146ef gateway and matching 2026 applicability, completed native companion PV11 proof reused; no fresh macro-spend certification | https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf | 2026-12-01 |
| VAT Act arts 5/15, 19a(1), 29a(1)/(6), 86(1)/(2), 88 and ordinary monthly arts 99/103/109: completed native clauses reused from accepted companion PV03/14–17/25; no new whole-Act read | https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf | 2026-12-01 |
| Tax Ordinance Saturday/statutory-day-off deadline qualification, completed native clause reused from PV46 | https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf | 2026-12-01 |
| Polish VAT return Guide, including its conditions and unresolved-source list; no full current proof inherited here | https://github.com/openaccountants/openaccountants/blob/main/skills/poland/poland-vat-return.md | 2026-12-01 |
| Polish KSeF Guide, including its separate mode and source conditions | https://github.com/openaccountants/openaccountants/blob/main/skills/poland/poland-einvoice.md | 2026-12-01 |
| VAT Act1263 and amending Act1270 are primary references used by the destinations; this pointer supplies no substitute legal method | https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf ; https://api.sejm.gov.pl/eli/acts/DU/2026/1270/text.pdf | Selected matching passages already read 2026-12-01; no new whole-act read |

Not yet confirmed: a destination's unresolved legal or technical outcome remains unresolved when reached through this pointer. No live filing, complete schema, independent legal PASS or actual taxpayer eligibility is established here.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-09. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `pl-vat-return` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/pl-vat-return. If neither is available, confirm every figure against the official source pages cited above before relying on it.
