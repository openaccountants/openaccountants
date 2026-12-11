---
name: us-ca-freelance-intake
description: Intake for a full-year California resident freelancer, sole proprietor or single-member LLC owner before the 2026 federal and California returns are prepared. Decides whether the client is in scope, which documents to collect, and which skill each answer routes to. California items covered here are the legally applicable ABC worker test and its exception screen, and conditional EDD DE 542 reporting ($600, earlier-event 20 calendar days and good-cause/conspiracy penalty conditions), the CDTFA seller's permit trigger, local permits through CalGold, the same-classification rule for an LLC, health coverage by month, and the California estimated tax test. Federal figures are routed by slug, not restated. Trigger on "help me do my taxes", "I'm a freelancer in California", "self-employed California", "I have an LLC in California", "contractor taxes California", "prepare my 2026 return". Load first, then us-ca-return-assembly.
version: "1.3"
jurisdiction: US-CA
tax_year: 2026
last_updated: 2026-12-11
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 1
reviewed_by: "Raz Gasparyan"
reviewed_on: 2026-12-03
domain: income-tax
type: situation-rules
---

# California freelancer intake: scoping a sole proprietor or single-member LLC before the federal and California returns, tax year 2026

> **Source and review history.** Built from the FTB limited liability company page, the 2025 Schedule CA (540) instructions, the 2026 Form 540-ES instructions, the 2025 FTB 3853 instructions, the EDD independent contractor reporting page, the Labor and Workforce Development Agency ABC test page, the CDTFA permits and licenses page and 26 CFR 1.401(k)-1 (eCFR), read on 2026-11-13. The earlier recorded review was by Raz Gasparyan on 2026-12-03; that history is not a new attestation of this update. All outputs must be reviewed by a qualified tax professional before filing.

**Answer first.** Intake does not compute or file the return. Establish the full-year California resident, actual sole-proprietor/disregarded single-member LLC classification and requested year, collect evidence, and route each issue. Worker classification requires the legally applicable test and any statutory exception; a payee label is insufficient. DE 542 requires the California-connected recipient/individual-provider and federal-return gateway before its separate $600/20-day rule. A business selling or leasing taxable tangible property needs its actual seller-permit profile checked. An eligible ordinary LLC may owe the $800 annual tax and Form 568 duties subject to classification and statutory exceptions; neither every entity called an LLC nor every first-year entity has the same result. Federal/California conformity must be established provision by provision and year by year; a general OBBBA statement does not decide every adjustment.

## Scope and who this is for

In scope: a full-year California resident who works for themselves as a sole proprietor or through a single-member LLC disregarded for federal tax. "An LLC must have the same classification for both California and federal tax purposes" (FTB). Intake hands off to:

| Work | Skill |
| --- | --- |
| Build order of the whole package | `us-ca-return-assembly` |
| Federal Schedule C and self-employment tax | `us-schedule-c-and-se-computation` |
| Federal estimates | `us-quarterly-estimated-tax` |
| Federal 1099-NEC and 1099-K thresholds and filing | `us-1099-nec-issuance`, `us-1099-k-and-payment-processors` |
| Retirement plan timing and limits | `us-self-employed-retirement`, `us-secure-2-and-retirement-updates` |
| Foreign accounts | `us-fbar-fatca-reporting` |
| California Form 540 and the figures | `ca-540-individual-return`, `ca-income-tax` |
| California estimates | `ca-estimated-tax-540es` |
| California health coverage penalty | `ca-form-3853-coverage` |
| LLC annual tax, fee and Form 568 | `ca-llc-fee-and-tax`, `ca-smllc-form-568` |
| Sales and use tax | `california-sales-tax` |
| Employees | `ca-payroll` |

## Ask the client first

1. **Residency.** In California for the whole tax year? A part-year resident or nonresident routes to the actual Form 540NR regime in `ca-residency-leaving-california`. Separately establish federal citizenship, tax-residency and any dual-status regime; California residence alone does not award the ordinary federal resident package. Hold package selection if that legal classification is unresolved.
2. **Entity.** Sole proprietor, single-member LLC or something else? Any Form 8832 or 2553 election, any W-2 from the client's own business, any co-owner or spouse owner?
3. **Tax year and filing status.** 2025 on extension or 2026; filing status and dependents. Keep the two years' figures apart.
4. **What the business does.** Services only, or does it also sell or lease physical goods (seller's permit)?
5. **Who the client paid.** For each person: name, entity type from the Form W-9, amount, how paid (check, bank transfer, card or payment app), date the total reached $600, and how the work was controlled.
6. **Prior year and payments.** 2025 federal and California returns (AGI and total tax), and every 2026 federal and California estimated payment with dates; for an LLC, payments on FTB forms 3522 and 3536.

Then also ask, before the documents: other income and assets (wages, rental, K-1s, capital gains, digital assets, foreign accounts with each account's highest balance), health coverage by month for each household member (Forms 1095-A, B or C), home office (regular and exclusive use) and vehicle (mileage log), retirement plan type, adoption date and deferral election date, and the city and county of the business.

## The method, step by step

1. **Confirm scope.** Full-year residency, entity and classification, tax year. Stop and refer on any out-of-scope answer.
2. **Collect the documents** (list below).
3. **Reconcile gross receipts** from bank deposits and invoices to every 1099-NEC, 1099-MISC and 1099-K. Obtain evidence for the actual income or non-income classification of each receipt; neither a missing form nor a personal-transfer label decides it. Do not exclude a receipt merely from that label. Route unresolved classifications and actual reporting thresholds to `us-1099-k-and-payment-processors` and the relevant income Guide; intake does not award the amount.
4. **Digital assets.** Answer the federal question from actual transactions. Route compensation or business receipts to the appropriate income work and any later disposal to the relevant gain/loss work; intake does not classify every receipt as capital gain.
5. **Classify everyone the client paid.** First establish the legally applicable California employment test and any statutory exception. Where the ABC test applies, the hiring entity must demonstrate ALL three: (A) freedom from control/direction under the contract AND in fact; (B) work outside the usual course of its business; (C) an independently established trade, occupation or business of the same nature. A statutory exception can require a different test, including Borello; it does not automatically make the person a contractor. An unresolved exception/test is a legal hold, not a classification supplied by a W-9 or a bank line. Route an established employment relationship to payroll and resolve any registration obligations there (`ca-payroll`).
6. **Information returns the client owes as a payer.**
   - Federal Form 1099-NEC: the ordinary service-compensation threshold for payments made after December 31, 2025 is **$2,000**, subject to the actual recipient, exceptions and withholding rules in `us-1099-nec-issuance`. The ordinary 2026 filing deadline is **February 1, 2027**, applying the weekend rule to January 31. Do not use the historical $600 federal threshold for 2026.
   - Credit/payment-card and legally qualifying third-party-network transactions are excluded from the payer's NEC/MISC reporting under the quoted IRS rule, even if the settlement entity's threshold means no 1099-K arrives. Establish actual transaction status; a payment-app brand alone is insufficient. Direct bank transfers need their own reporting classification rather than assuming every app is a qualifying network.
   - DE 542: establish a California-connected service recipient who **makes OR is required to make** an IRC 6041A(a) return, and an individual who is not its employee for California purposes. Within that legal scope, report within **20 calendar days of the EARLIER** of aggregate payments reaching $600 in a year OR entering a contract/contracts providing aggregate payments of at least $600 in a year. A later invoice/payment does not restart an earlier contract deadline. An SMLLC label alone does not establish the legal individual-provider classification.
   - The federal $2,000 rule and the California $600 event are different predicates. Do not infer either a DE 542 duty or an exemption merely from $600 being reached, or from the federal threshold not being reached: determine the actual makes/is-required gateway. Where its application is unresolved, hold that outcome and check it with one of our partner accountants.
   - The department MAY assess $24 for failure fully to comply, unless due to good cause. The $490 branch requires conspiracy between recipient and provider not to supply the required report or to supply a false/incomplete report; it is not every intentional error. No actual penalty assessment is made here.

7. **Seller's permit.** Establish the actual taxable tangible-property retail sale or qualifying lease and California business-location profile under CDTFA Regulation 1699. The rule covers places where sales are customarily negotiated and specified in-state fulfillment locations; a storage-only warehouse maintained with a permitted business has a different rule. Exclusively interstate/foreign-commerce sales have the stated seller-permit exclusion, but this does not settle any other use-tax/registration duty. Services-only activity does not satisfy this tangible-property trigger by that label alone. Route actual product/bundle/lease, place-of-business and taxability questions to `california-sales-tax`; no permit or taxability award occurs at intake.
8. **Local permits.** Record the actual city/county and any licence number. Use the official local authority and CalGold as discovery routes; a search result or tool listing does not establish the actual local licence, business-tax duty or exemption. Hold that legal outcome if unverified.
9. **Single-member LLC.** First establish actual California/federal classification, California nexus/organization/registration and statutory exceptions. The ordinary eligible LLC annual tax is $800, generally due by the fourth-month 15th; the special first-year waiver applied to the specified 2021–2023 period, not every new 2026 LLC. Corporation-classified/exempt organizations and other special exceptions need their actual rules. Form 568 filing dates also depend on classification/owner; do not extend the annual-tax deadline to every LLC filing. Route the annual tax, separate fee, return and actual dates to `ca-llc-fee-and-tax`/`ca-smllc-form-568`; an individual sole proprietor with no LLC is not charged this LLC tax merely for freelancing.
10. **California differences to flag.** Record federal bonus depreciation/section 179, HSA contributions/earnings and QBI treatment as specific verification flags for `ca-540-individual-return`, with separate federal/California asset records where applicable. Do not turn the old general Schedule CA OBBBA statement into a universal current conformity rule, a final add-back or a deduction denial. The actual provision, effective year, California modifications and correct-year forms must be established; unresolved adjustments remain non-usable.
11. **Health coverage.** Establish actual applicable household members and membership months, then coverage/offers/exemptions. Route to `ca-form-3853-coverage`; a person need not have twelve membership months, and a 1095 label alone does not decide MEC. That Guide’s verified 2025 procedure is not a 2026 amount/code/field fallback. Actual 2026 outcomes remain held until the applicable package is established. Federal premium-assistance reconciliation is separate.
12. **Estimated tax.** Use the actual 2026 California two-part test: expected balance at least $500 ($250 separate) AND withholding/credits below the smaller applicable percentage amount. Ordinary percentages are 90% current tax/100% eligible prior-year tax; prior California AGI over $150,000 ($75,000 separate) generally uses 110% prior tax, while current AGI at least $1,000,000 ($500,000 separate) removes the prior-year route. Establish prior-return eligibility and independent exceptions, including the actual new/nonresident rule, before a result. Farmers/fishermen and special circumstances need their own route. The regular 30%/40%/0%/30% applies to the **required annual payment**, not automatically the full tax-minus-withholding balance. Use `ca-estimated-tax-540es` for the actual installment worksheet, credit allocation and payment dates; the federal pattern is separate.
13. **Retirement plan timing.** For an existing owner plan, employee deferrals generally must be elected by year end and can be deposited by the return deadline including extensions. Do not impose a universal December 31 prohibition: an independently qualifying sole owner of an unincorporated business who is its only employee can use the special first-plan-year rule under IRC 401(b)(2), with actual qualifying retroactive adoption and deferrals made by the individual’s UNEXTENDED filing deadline. Establish the actual plan, first-year/owner/only-employee conditions and legal adoption before using that exception; unknown conditions remain held. Employer contributions, SEPs, deposit rules and other exceptions route to `us-self-employed-retirement`/`us-secure-2-and-retirement-updates`.
14. **Hand off** the scope answers, reconciled receipts, the payee list with filings and dates, open flags and the payment history to `us-ca-return-assembly`.

### Documents to collect

- Business bank and card statements for the year (and any personal account used for the business).
- Every Form 1099-NEC, 1099-MISC and 1099-K, plus invoices or a sales ledger.
- Forms W-9 and contracts for everyone paid.
- 2025 federal and California returns.
- Proof of estimated payments from the IRS online account and MyFTB (bank lines alone are not enough).
- Forms 1095-A, 1095-B or 1095-C for each month.
- Retirement plan statements and the adoption document.
- A fixed-asset list with dates and costs, with both federal and California depreciation.
- For an LLC: Secretary of State filing date and FTB notices. For a seller: the CDTFA permit number.

### Rates, bands and thresholds

| Item | Figure | Conditions | Source |
| --- | --- | --- | --- |
| DE 542 reporting trigger | $600 aggregate payments or qualifying contracts in a year | ONLY after the California-recipient/individual-provider/makes-or-required federal-return gateway above; federal 2026 ordinary threshold is separately $2,000 | [UIC1088.8](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=1088.8.&lawCode=UIC) |
| DE 542 due | Within 20 calendar days of the earlier qualifying payment/contract event | Earlier contracts can control; apply only within the established statutory scope | [UIC1088.8](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=1088.8.&lawCode=UIC) |
| DE 542 penalty | $24; $490 only on the stated conspiracy branch | Department may assess; ordinary branch excludes good cause; no actual assessment awarded | [UIC1088.8](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=1088.8.&lawCode=UIC) |
| ABC test | All three prongs where legally applicable | First establish statutory exceptions and actual governing test; exception is not automatic contractor status | [Labor Code2775](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=2775.&lawCode=LAB) |
| LLC annual tax | Ordinary $800 | Actual eligible classification/nexus and exceptions; not an unconditional charge on every LLC | [2026 FTB3522](https://www.ftb.ca.gov/forms/2026/2026-3522.pdf) |
| California estimates screen | At least $500 ($250 separate) after withholding/credits AND the applicable percentage test | Actual prior-return/AGI/exception rules above; not a balance-only final decision | [2026 FTB540-ES](https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.html) |
| Health coverage | Actual household/monthly coverage and exemptions first | Actual 2026 amounts/codes/fields unverified; 2025 procedure never a 2026 fallback | [2025 FTB3853 historical procedure](https://www.ftb.ca.gov/forms/2025/2025-3853-instructions.pdf) |

## Boundary and exception table

| Situation | Treatment |
| --- | --- |
| Contractor paid by Zelle or bank-to-bank transfer | Establish actual direct-transfer/settlement status, then assess payer reporting and the separate DE 542 gateway; do not classify by app name alone |
| Contractor paid by card or a payment app | The NEC exclusion requires an actual card or qualifying third-party-network transaction; no K arriving does not by itself undo that exclusion |
| Contractor is an S corporation per the W-9, paid by check | Establish actual tax/payee classification and the applicable corporation/attorney reporting exceptions in the NEC Guide; a W-9 label alone does not award all federal or California exemptions |
| Contractor is a single-member LLC owned by an individual | Establish actual disregarded/corporation/provider classification; apply the NEC and DE 542 tests, not an automatic result from the LLC name |
| Payments to one contractor reach $600 only with the third invoice | If the statutory gateway is established, test the earlier qualifying contract event as well; the third payment controls only if no earlier contract event exists |
| Desk in a shared living room | No automatic deduction or refusal from that description. Collect actual area/use evidence and route the unresolved home-office legal tests; intake does not award the outcome |
| Business owned by spouses as community property | Potential special-entity reporting choice only: independently establish the actual federal/California eligibility and classification; ownership or community-property labels alone do not award an election. Refer the unresolved legal outcome |
| Two foreign accounts with highest balances of $6,000 and $5,000 | Preserve both amounts as an intake flag; establish the actual applicable aggregation/timing and other FBAR conditions in `us-fbar-fatca-reporting` before concluding a filing duty. Do not award it from two unrelated peak numbers alone |
| Moved to California mid-year | Part-year resident, Form 540NR: stop and refer |

## Worked cases

### Case 1: when the DE 542 falls due

**Conditional illustration.** Assume the California-recipient/individual-provider and makes-or-required federal-return gateway is independently established, the legally applicable worker test is resolved, and there is no earlier qualifying contract event. The $700 payment total alone does not establish the 2026 federal-return gateway. The unchanged arithmetic below illustrates the timing ONLY within those assumptions.

In 2026 the client pays an individual designer, who passes the ABC test, $250 on March 2 (day 61), $250 on April 1 (day 91) and $200 on May 1 (day 121). The running total first reaches $600 with the May 1 payment ($700). The DE 542 is due within 20 calendar days of that date: by May 21 (day 141). The federal 1099-NEC duty is tested separately in `us-1099-nec-issuance`; DE 542 needs the actual makes-OR-is-required statutory gateway, rather than a federal filing obligation in every case. Confirm that gateway before using this timing illustration.

```oa-check
name: CA DE 542 due date from cumulative payments (2026)
inputs:
  p1: 250
  p2: 250
  p3: 200
  day_p3: 121
steps:
  - after_p2: p1 + p2
  - after_p3: after_p2 + p3
  - short_after_p2: max(600 - after_p2, 0)
  - due_day: day_p3 + 20
expected:
  after_p2: 500
  after_p3: 700
  short_after_p2: 100
  due_day: 141
```

### Case 2: does the client need California estimates for 2026? (decision)

**Conditional arithmetic, not payment instructions.** Assume the ordinary $500 threshold applies (not separate-return $250), with actual credits and legal exception facts separately established. A freelancer with a part-time W-2 job expects 2026 California tax of $4,000 and withholding of $3,700: the balance is $300, below $500. If expected tax rises to $6,000, the balance is $2,300; that passes the balance screen ONLY. The statutory percentage/prior-year test and actual installment worksheet still decide whether/what to pay. The original simple balance weights are $690 at 30% and $920 at 40%, but they are NOT established April 15/June 15 payments and must not be used to populate vouchers. The unchanged block preserves those arithmetic outputs, not a tax-payment award.

```oa-check
name: CA 2026 estimates required or not, intake test
inputs:
  tax_low: 4000
  tax_high: 6000
  withholding: 3700
  threshold: 500
steps:
  - balance_low: tax_low - withholding
  - needs_low: clamp(balance_low - threshold + 1, 0, 1)
  - balance_high: tax_high - withholding
  - needs_high: clamp(balance_high - threshold + 1, 0, 1)
  - q1_high: balance_high * 0.3
  - q2_high: balance_high * 0.4
expected:
  balance_low: 300
  needs_low: 0
  balance_high: 2300
  needs_high: 1
  q1_high: 690
  q2_high: 920
```

## When to refuse or refer

- Part-year resident or nonresident (Form 540NR), or income taxed by another state.
- A multi-member LLC or partnership, a corporation or S corporation election, or a spouse-owned business where the partnership or community-property choice is open.
- Established employees, or workers whose legally applicable ABC/alternative-test/exception status is unresolved. A statutory exception does not itself settle employment status.
- Foreign accounts over the FBAR level, foreign income, or rental property.
- Disposals of digital assets or crypto received as payment, beyond simple reporting.
- Sales of goods where the sales tax treatment is unclear, or an existing CDTFA account with unfiled returns.
- Unfiled prior years, IRS or FTB notices, or amended returns.
- Any figure that cannot be traced to a document or an official page: flag it, do not estimate it.

## Filing and payment

| What | 2026 tax year | Where |
| --- | --- | --- |
| California estimated payments | 30% April 15, 2026; 40% June 15, 2026; none September 15; 30% January 15, 2027 | `ca-estimated-tax-540es` |
| Federal estimated payments | Four dates | `us-quarterly-estimated-tax` |
| DE 542 | Within 20 calendar days of the earlier qualifying $600 payment/contract event, only within the established legal gateway | [EDD](https://edd.ca.gov/en/payroll_taxes/independent_contractor_reporting/) |
| Form 1099-NEC for 2026 payments | Ordinary February 1, 2027 after the January 31 weekend rule | `us-1099-nec-issuance` |
| LLC annual tax and fee, Form 568 | 15th day of the 4th month (annual tax); see the LLC skill | `ca-llc-fee-and-tax` |
| Federal and California returns | April 15, 2027; California extends filing (not paying) automatically to October 15, 2027 | `ca-540-individual-return` |

**2025 returns still open.** The California automatic extension ran to October 15, 2026, with payment due April 15, 2026. Use the 2025 figures in each return skill.

## Completion checklist

- [ ] Full-year California residency confirmed; entity and same federal and California classification recorded.
- [ ] Tax year fixed; 2025 and 2026 figures kept apart.
- [ ] Gross receipts reconciled to deposits, invoices and every 1099; excluded deposits explained.
- [ ] Digital asset question answered from the facts.
- [ ] Every payee classified under the legally applicable ABC or alternative test, including statutory-exception checks; federal and DE 542 gateways assessed separately with actual dates.
- [ ] Seller's permit trigger tested; city and county permits noted.
- [ ] LLC items routed to `ca-llc-fee-and-tax`.
- [ ] Home office and vehicle tested; health coverage recorded by month.
- [ ] California and federal estimates tested separately.
- [ ] California non-conformity items flagged for `ca-540-individual-return`.
- [ ] Out-of-scope items referred; handed to `us-ca-return-assembly`.

## Mistakes to avoid

- **11 December 2026:** A $600 payment does not alone establish DE 542, a statutory worker exception does not award contractor status, and simple 30%/40% balance weights are not actual estimated-payment instructions. Apply the first-plan-year retirement exception only after its complete legal profile is established.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| FTB limited liability company page. Read for the same-classification sentence, the $800 annual tax and the doing-business conditions. | https://www.ftb.ca.gov/file/business/types/limited-liability-company/index.html | 2026-11-13 |
| 2025 Schedule CA (540) instructions. Read for "In general, California R&TC does not conform to the OBBBA". | https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html | 2026-11-13 |
| 2026 Instructions for Form 540-ES. Read for section B, the $500 and $250 test. | https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.pdf | 2026-11-13 |
| 2025 Instructions for form FTB 3853. Read for the month-by-month coverage rule. | https://www.ftb.ca.gov/forms/2025/2025-3853-instructions.pdf | 2026-11-13 |
| EDD independent contractor reporting. Read for the three conditions, $600, 20 calendar days and the $24 and $490 penalties. | https://edd.ca.gov/en/payroll_taxes/independent_contractor_reporting/ | 2026-11-13 |
| Labor and Workforce Development Agency, ABC test (through Firecrawl). Read for the three conditions. | https://www.labor.ca.gov/employmentstatus/abctest/ | 2026-11-13 |
| CDTFA permits and licenses. Read for the seller's permit sentence and CalGold. | https://www.cdtfa.ca.gov/services/permits-licenses.htm | 2026-11-13 |
| 26 CFR 1.401(k)-1 (eCFR). Read for (a)(6)(iii), the self-employed election deadline. | https://www.ecfr.gov/current/title-26/section-1.401(k)-1 | 2026-11-13 |

| Reused 27 November native worker/DE542 gateway and penalty clauses: canonical ca-payroll CAP19/22/23. No new Source fetch or old case replay. | https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=2775.&lawCode=LAB ; https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?sectionNum=1088.8.&lawCode=UIC | 2026-11-27 |
| Reused 27 November federal2026 reporting threshold, qualifying-settlement exclusion and ordinary weekend deadline; exact canonical us-1099-nec-issuance NEC02/09/24. | https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm ; https://www.irs.gov/instructions/i1099mec | 2026-11-27 |
| Reused 27 November complete California estimates and LLC clauses; actual applicability/classification remains required. | https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.html ; https://www.ftb.ca.gov/forms/2026/2026-3522.pdf | 2026-11-27 |
| Reused 27 November ordinary employer-plan election and first-plan-year statutory exception. | https://uscode.house.gov/us/usc/t26/s401/ ; https://www.irs.gov/publications/p560 | 2026-11-27 |
| Reused 27 November CDTFA1699 actual registration profile; local permits remain discovery/verification only. | https://www.cdtfa.ca.gov/lawguides/vol1/sutr/1699.html | 2026-11-27 |

Not yet confirmed here: actual special worker/Borello classifications; actual individual-provider/makes-or-required gateway where disputed; each California conformity adjustment/year/form; actual 2026 health penalty/codes/fields; special LLC/retirement/foreign/local/home-office outcomes; actual estimate worksheet credit allocation/payment amount and any exceptional deadline. Hold the dependent result and check it with one of our partner accountants. The ordinary statutory DE 542 gateway and separate $600 event are supplied above; no unresolved-policy claim about the federal $2,000 threshold is substituted for that law. No actual taxpayer filing, payment, permit or penalty is awarded.
