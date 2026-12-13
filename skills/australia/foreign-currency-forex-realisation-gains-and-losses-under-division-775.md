---
name: foreign-currency-forex-realisation-gains-and-losses-under-division-775
description: "Route Australian foreign currency transactions to au-forex-gains-losses for event classification, elections, calculations and reconciliation."
jurisdiction: AU
tax_year: 2026
tax_year_notes: "Check the law in force on the event date. Confirm the applicable compilation for events after the period covered by the detailed guide."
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
  - au-forex-gains-losses
---

# Foreign currency gains and losses under Division 775

## Scope and who this is for

Load `au-forex-gains-losses` for Australian foreign currency transactions. Read its scope, client questions and refusal conditions together. This entry identifies the steps to use. It contains no exchange rates or calculation rules.

## Ask the client first

Identify the taxpayer, residency, income year, currency, contract, account and any elections. Obtain the invoice, recognition and settlement dates, bank entries, exchange rate sources and prior tax treatment. Ask about private use and the legal character of any token.

## The method, step by step

1. Check the detailed guide's currency definition, commencement provisions and interaction with financial arrangements, ordinary income and capital gains. Confirm the law for the event date before using the method.
2. Follow steps 2 to 4 for each right, obligation and disposal. Identify the event, its date and any ordering rule. Separate the invoice, settlement and currency used to pay it. For a withdrawal, identify the account right that changed. Keep the quotation convention consistent.
3. Use step 5 for private gains and losses, exemptions, short-term capital transactions and choices. Check the treatment of gains and losses separately.
4. Use steps 6 and 7 for account elections. Check written evidence, effective dates, accounts covered and applicable rates. Test aggregate credits and debits separately and trace each excess period across year end. Distinguish the limited balance election from retranslation.
5. Use step 8 to reconcile the recognised amounts to the underlying transaction, exchange component, tax adjustments and return. Check for double counting and retain the calculation and source records.

## When to refuse or refer

Stop if the guide is unavailable, the relevant legislation has changed without a verified comparison or a rate, date or election cannot be supported. Do not infer a taxable event from a book revaluation or classify a token by its peg. Do not use another taxpayer's private ruling to decide the case. Refer unresolved interactions or classifications before calculating.

## Sources

| Official source | What to check | Read on |
|---|---|---|
| [ATO, Forex realisation events](https://www.ato.gov.au/businesses-and-organisations/corporate-tax-measures-and-assurance/foreign-exchange-gains-and-losses/forex-realisation-events) | Event descriptions and the rights or obligations involved | 2026-12-13 |
| [ATO, Forex elections](https://www.ato.gov.au/businesses-and-organisations/corporate-tax-measures-and-assurance/foreign-exchange-gains-and-losses/in-detail/forex-elections) | Account choices, short-term transactions and retranslation | 2026-12-13 |

Not yet confirmed: for events outside the detailed guide's legislative period, verify the applicable text before using any worked case.

> Contributed by Ryan Duguid.
