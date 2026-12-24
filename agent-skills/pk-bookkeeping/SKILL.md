---
name: pk-bookkeeping
description: "Use for pakistan bookkeeping and records. Read the stated period, eligibility conditions, evidence requirements, owner skills and unresolved boundaries before calculating or preparing a return."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/pk-bookkeeping"
  jurisdiction: "PK"
  tax_year: "2026"
  last_updated: "2026-12-19"
---

# Pakistan bookkeeping and records v1.2

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

## Scope

For Pakistan business individuals, freelancers and small businesses keeping records for tax years 2026 and 2027, prepare an evidence-backed receipts/expenses ledger and reconciliation for professional review. Income tax records are governed by [ITO s.174](https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf); sales-tax records have separate requirements. This is bookkeeping support, not authority to submit a return. For 2027, use the linked 2026 Guides only to organise evidence. Refer rates, concessions, invoice rules and filing steps for review under the law and forms for the actual period.

## Ask the client first

Obtain legal form, tax period, NTN and any federal/provincial registrations; all PKR and foreign-currency bank accounts; invoices, Upwork/Fiverr or other platform statements, refunds and fees; supplier bills, utilities/rent, equipment and subscriptions; prior returns, wealth statement and actual withholding certificates; and any pending assessment, appeal or other proceeding. For software, IT and IT-enabled service exports, match each bank credit advice or e-PRC to the invoice and the authorised dealer’s record of foreign exchange realisation. For the section 154A(1)(a) category, request evidence of both Pakistan Software Export Board registration and certification. Keep the receipt in the ledger even if either is missing. Use `pk-it-export-tax` for 2026 classification checks and refer 2027 receipts for period-specific review.

## The method, step by step

1. Import actual statements and confirm their date/sign/currency conventions. Match opening balance, movements and closing balance; do not infer a bank schema or gross receipts from a platform's net credit.
2. Match income invoices to gross platform settlements, separately identifying platform fees, refunds and transfers. Record domestic and export income in separate columns. Keep the foreign-currency receipt and the evidenced PKR amount without inventing a conversion rate.
3. Match expenses to bills and payment evidence. Keep enduring equipment in an asset register for the applicable depreciation analysis, separate from ordinary expenses. Maintain vendor bills, utilities/rent receipts, subscription support and all bank statements.
4. Reconcile bank withholding to the correct taxpayer, stream and tax period. Retain prior returns and wealth reconciliations; never plug an unexplained difference or assume a tax payment is a deductible business cost.
5. Keep prescribed records in Pakistan unless the Commissioner authorises otherwise. Retain the accounts and documents for six years after the end of the relevant tax year. For a normal 30 June year end, keep tax year 2026 records through 30 June 2032 and tax year 2027 records through 30 June 2033. Use the actual year end for a special tax year. [Income Tax Ordinance, sections 74 and 174](https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf)
6. Before releasing any file, check for pending proceedings before an authority or court. Keep records until final decision if that takes longer. Include assessments and amendments, appeals, revisions, references, petitions, prosecutions and Alternative Dispute Resolution Committee proceedings.
7. Do not apply the six-year limit to records within section 111(2)(ii). Flag unexplained investments, money, valuable articles or expenditure outside Pakistan and concealed foreign-source income for review under that provision. Keep evidence of the original source and year. An export receipt alone does not establish concealment. [Sections 111(1)–(2) and 174(3)](https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf)

## Boundary and exception table

| Situation | Treatment and evidence boundary | Source |
|---|---|---|
| Unsupported deduction | If, without reasonable cause, the taxpayer cannot provide a receipt or other evidence of the transaction or circumstances supporting a deduction, the Commissioner may disallow or reduce it. For this section, a deduction means any debit to a trading, manufacturing, receipts and expenses, or profit and loss account | [s.174(2), (4)](https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf) |
| Business not sales-tax registered | Keep ordinary business invoices and NTN evidence; do not label an invoice as charging sales tax without the relevant registration and liability analysis | [ITO s.174](https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf) |
| Registered for federal goods or provincial services tax | Keep tax invoices and separate input/output records; load `pk-sales-tax-federal` or `pk-sales-tax-services` for that regime | [FBR sales-tax legislation register](https://fbr.gov.pk/Categ/Sales-Tax-Act-1990/301) |
| IT export evidence missing | Keep the receipt visible; do not discard credit advices/e-PRCs or certify the concession | [s.154A](https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf) |

## Worked cases

These are bookkeeping reconciliations, with illustrative inputs and derived results. They determine missing evidence, not legal tax rates.

```oa-check
name: Gross platform receipts matched to bank
inputs:
  invoices: 1200000
  fees: 60000
  bank_credit: 1140000
steps:
  - expected_bank: invoices - fees
  - unexplained: bank_credit - expected_bank
expected:
  expected_bank: 1140000
  unexplained: 0
```

```oa-check
name: Separate domestic and export ledger with unsupported bank difference
inputs:
  opening_bank: 100000
  export_credits: 800000
  domestic_credits: 200000
  documented_payments: 350000
  closing_bank: 780000
steps:
  - supported_closing: opening_bank + export_credits + domestic_credits - documented_payments
  - difference: closing_bank - supported_closing
expected:
  supported_closing: 750000
  difference: 30000
```

The second case leaves 30,000 unresolved. Obtain the missing source, transfer or correction; never create a balancing expense.

## When to refuse or refer

Refuse fabricated invoices, undocumented tax credits, missing-bank-period certification and a plugged wealth reconciliation. Keep domestic/export streams separate. Refer sales-tax invoice validity, asset depreciation, non-residence, disputed expenses and retention exceptions to the applicable specialist skill/practitioner. A freelancer's tidy expense sheet does not prove tax eligibility by itself.

## Filing and payment

Deliver the ledger, asset register, bank reconciliation, withholding schedule and unresolved-items list to the return preparer; `pk-return-assembly` handles the reviewed IRIS workflow. This bookkeeping skill does not create a payment or filing confirmation.

## Completion checklist

Full-period records and currencies reconciled; gross/net and fees separated; domestic/export receipts identified; evidence for each expense/asset/withholding retained; unresolved differences visible; pending-proceeding retention checked; sales-tax records routed separately.

## Sources

| Source and actual portions read | Official URL | Read on |
|---|---|---|
| FBR consolidation through 30 June 2026. Read sections 74, 111(1)–(2), 154A(1)(a) and 174(1)–(4) for period, retention, evidence and IT export checks | https://download1.fbr.gov.pk/Docs/2026724177725705IncomeTaxOrdinanace2001.pdf | 2026-12-19 |

Not yet confirmed: current tax-rule invoice fields for every business category, provincial record-retention periods, actual platform/bank export schemas and fees, and client-specific currency conversions. The older blanket NTN-invoice statement is not a substitute for the applicable tax-invoice law.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-19. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `pk-bookkeeping` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/pk-bookkeeping. If neither is available, confirm every figure against the official source pages cited above before relying on it.
