---
name: australia-tax-optimization-2
description: "Route Australian tax planning to australia-tax-optimization, the rate card and the deductions guide for the requested income year."
jurisdiction: AU
tax_year: 2026
tax_year_notes: "Use 2025-26 and 2026-27 material only for the period it covers. Check the application date of each reform."
last_updated: 2026-12-13
version: "2.0"
category: tax-optimization
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
reviewed_by: "Ryan Duguid"
reviewed_on: 2026-11-03
tier: 1
domain: tax-optimization
type: router
depends_on:
  - australia-tax-optimization
  - au-rates-2026-27
  - au-deductions-offsets
---

# Australian tax planning by income year

## Scope and who this is for

Use this entry to find the Australian planning method. For a 2026-27 forecast, start with the year on each rule. The main guide also contains 2025-26 examples.

## Ask the client first

Record the income year, residency, entity, proposed transaction and dates. Gather income, expenses, losses, asset purchases, super contributions and cash needs. Establish what would happen if the client changed nothing.

## The method, step by step

1. Load `australia-tax-optimization`. Use its comparison of structures, distributions and timing. Check personal services income, trust entitlements, who benefits, company loans and access to retained profits before comparing personal and business cash.
2. Load `au-rates-2026-27` for the relevant year's income tax, super caps and related figures. Keep the main guide's earlier rate table and worked amounts out of later forecasts.
3. Load `au-deductions-offsets` for work expenses, self-education, substantiation and the standard deduction. Reconcile overlapping expenses before comparing alternatives.
4. For capital expenditure, check business use, GST credits, acquisition and first use. For losses, distinguish the individual activity tests from company continuity and carry-back rules. Match the choice and the application provisions to the year.
5. Check fund receipt dates, prior contributions, unused caps and deduction notices. For investment property or a disposal, check the transaction dates and transitional provisions. Verify any proposed GST concession separately.
6. Compare each option with the starting position. Show tax, costs, cash available now, money retained in the business or super and later tax separately. Record the source and period for each assumption.

## When to refuse or refer

Do not calculate from this entry. Stop if a required guide is unavailable or the rule, effective date or eligibility is unclear. Identify the missing evidence. Refer unresolved questions about attribution, trust arrangements, elections or transitional rules before recommending an option. Refuse backdating, invented expenses or artificial timing.

## Sources

Check the application provisions as well as the commencement table.

| Official source | Topics to check | Read on |
|---|---|---|
| [Treasury Laws Amendment (Tax Reform No. 1) Act 2026, schedules 1 to 4](https://www.legislation.gov.au/C2026A00049/asmade/2026-06-26/text/original/epub/OEBPS/document_1/document_1.html) | Capital gains, rental deductions, the working Australians tax offset and the standard deduction | 2026-12-13 |
| [Treasury Laws Amendment (Tax Reform No. 2) Act 2026, schedules 1, 2 and 4](https://www.legislation.gov.au/C2026A00071/asmade/text) | Loss carry back, the asset write-off and rental amendments | 2026-12-13 |

Not yet confirmed: none for the routing steps. Verify the client's eligibility and effective dates in the detailed guides before giving advice.

> Contributed by Ryan Duguid.
