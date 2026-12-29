---
name: au-payg-instalments-2
description: "Route Australian PAYG instalment calculations, variations and assessment credits to au-payg-instalments. Keep return reconciliation separate from forecasts."
jurisdiction: AU
tax_year: 2026
tax_year_notes: "Separate the 2025-26 assessment from 2026-27 instalments. Check the period on the notice or activity statement."
last_updated: 2026-12-13
version: "2.0"
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
reviewed_by: "Ryan Duguid"
reviewed_on: 2026-11-03
tier: 1
domain: income-tax
type: router
depends_on:
  - au-payg-instalments
---

# Australian PAYG instalments and assessment credits

## Scope and who this is for

Load `au-payg-instalments` for a sole trader's Australian PAYG instalments. For return preparation, use the reconciliation step even if no variation is proposed. Keep PAYG withholding separate.

## Ask the client first

Obtain the ATO notice, activity statements, instalment account, earlier variations and credits. Confirm the income year, frequency, first instalment period, method offered and any choice already made. Ask whether the client needs a payment calculation, a variation or the credit for a tax return.

## The method, step by step

1. Check the notice against the inputs and refusal conditions in section 2 of `au-payg-instalments`. Check the available method and any restriction on switching before using the amount or rate. Do not infer either from a bank debit or an earlier year's uplift.
2. For a payment, follow section 5 for the relevant method. Match instalment income to the records. Check GST, unusual receipts, withholding, gains and any reporting required at a zero rate. Reconcile the statement fields before allocating a combined payment. Keep the statement and reconciliation even when the rate is zero.
3. For a variation, use the whole-year forecast, including other income, deductions and offsets. Distinguish a change in estimated tax from a cash shortage. Check the variation cut-off, the return lodgement date, reason code, earlier variations and how long the change applies.
4. Follow the rate or amount calculation in section 5.5. Check zero income, part-year entry, cumulative amounts, prior credits and any negative result. Use the ATO instructions for the actual frequency. Check each method's shortfall test and the interest and penalty risks in section 6.
5. For the return, follow section 5.6. Reconcile instalments payable, payments, outstanding debt and variation credits to the ATO account. Match the resulting credit to the assessment when available. Return the supported credit, evidence and any difference to the return preparer. Keep the next year's forecast separate.

## When to refuse or refer

Stop if the guide, notice or supporting records are missing. Do not calculate from this entry. For another taxpayer type, a payment schedule outside the guide or a conflict with current instructions, check the relevant ATO material and refer any unresolved point. Refuse an unsupported reduction. For cash flow difficulties, discuss payment options with the ATO.

## Sources

| Official source | What to check | Read on |
|---|---|---|
| [ATO, Calculate your PAYG instalments](https://www.ato.gov.au/businesses-and-organisations/income-deductions-and-concessions/payg-instalments/calculate-your-payg-instalments) | Method, income and activity statement fields | 2026-12-13 |
| [ATO, How to vary your PAYG instalments](https://www.ato.gov.au/businesses-and-organisations/income-deductions-and-concessions/payg-instalments/how-to-vary-your-payg-instalments) | Forecast, payment frequency, variation, credits and interest | 2026-12-13 |

Not yet confirmed: the client's method, period and entitlement to any credit require their records.

> Contributed by Ryan Duguid.
