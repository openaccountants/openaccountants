---
name: in-advance-tax
description: Indian advance tax for individuals and the self-employed in tax year 2026-27 under the Income-tax Act, 2025. Covers the advance tax threshold, instalment dates, the presumptive single instalment, senior citizen exemption, TDS and TCS, interest under sections 424 and 425, and e-Pay Tax. Older search terms include sections 234B and 234C and Challan 280.
version: 2.2
jurisdiction: IN
tax_year: 2026
last_updated: 2026-11-22
depends_on:
  - income-tax-workflow-base
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
type: computation
---

# India Advance Tax for Individuals and the Self-Employed v2.2

## Scope

This skill covers advance tax in India: who must pay it during the year, the instalment dates, how tax deducted or collected at source reduces it, the single instalment for presumptive taxpayers, the senior citizen exemption, the interest for paying late or too little, and how to pay on the e-Filing portal. Figures are for tax year 2026. This means the tax year from 1 April 2026 to 31 March 2027 under the Income-tax Act, 2025, which replaced the Income-tax Act, 1961 from 1 April 2026. Section numbers below are those of the 2025 Act; the 1961 Act section numbers used in older material changed. Advance tax for the financial year 2025-26 (assessment year 2026-27) was due under the 1961 Act, and this Guide does not cover it.

## Ask the client first

- Were you resident in India for tax year 2026-27, and what is your date of birth?
- Do you have any business or profession income, including freelance or consulting fees?
- Do you declare presumptive income under section 58(2), and under which serial (business, goods carriages or profession)?
- What income do you expect for the whole year, and how much tax will be deducted or collected at source on it?
- Do you have capital gains, dividends, winnings from lotteries, crossword puzzles, races, card games, gambling, betting or online games, or business or profession income that started for the first time this year? For each item, give the type, the amount and the date it arose, so it can be placed in the windows in section 4.4A.
- What have you already paid for tax year 2026-27, on which dates, and under which payment type?
- Whether you have filed your return of income for tax year 2026-27?

## The method, step by step

**Section 425 limitation applying throughout this skill:** every ordinary-instalment deferment table, example, EC and test below is a conditional working under the old version's interpretation described in section 4.4. Its subsection (2)/(3) construction is not confirmed here. Do not finalize a section 425 filing amount from these illustrations; refer the construction for professional confirmation. The separately sourced advance-tax dates and section 424 rules remain distinct.

1. Fix the year and the law: tax year 2026-27 (1 April 2026 to 31 March 2027), Income-tax Act, 2025 (https://egazette.gov.in/WriteReadData/2025/265620.pdf). For 2025-26 or earlier, refer (R-IN-AT-3).
2. Check the senior citizen exemption under section 403(3): resident, 60 or more at any time in the tax year, AND no business or profession income. If both hold, stop: no advance tax (https://egazette.gov.in/WriteReadData/2025/265620.pdf).
3. Estimate current income and compute the tax for the year under the chosen regime (rates in `india-income-tax`). Deduct the tax deductible or collectible at source on income in the estimate (section 405(1)). Work out separately the tax on each item of section 425(4) income (capital gains, winnings, first-time business or profession income, dividends) and place each item in the window in which it arose (section 4.4A) (https://egazette.gov.in/WriteReadData/2025/265620.pdf).
4. Compare the net figure with the section 404 threshold in the Section 1 table. At or above it, advance tax is payable (https://egazette.gov.in/WriteReadData/2025/265620.pdf).
5. Pick the schedule under section 408: four instalments, or one payment by 15 March for a section 58(2) serial 1 or 3 presumptive taxpayer. Set the cumulative amounts from the Section 1 table (https://egazette.gov.in/WriteReadData/2025/265620.pdf).
6. Pay each instalment through e-Pay Tax with a CRN under the 2025 Act, tax year 2026-27, advance tax; keep the Challan Receipt (https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax).
7. Re-estimate before each date and adjust the remaining instalments (section 406(2)). If an Assessing Officer's order arrives, follow section 407 and use Form No. 152 for a lower estimate (https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf).
8. After the year: prepare a conditional section 425 interest working on the tax due on returned income for professional confirmation of the constructions in section 4.4; compute section 424 interest on assessed tax if advance tax paid by 31 March is below the share in the Section 1 table. Pay any balance with interest as self-assessment tax under section 266 before filing (https://egazette.gov.in/WriteReadData/2025/265620.pdf).
9. File by the section 263(1)(c) due date that fits the client, or section 423 interest applies where its statutory tax base remains positive after the tax-paid reductions (https://egazette.gov.in/WriteReadData/2025/265620.pdf ; https://egazette.gov.in/WriteReadData/2026/271439.pdf).


### Section 1: Quick reference

Read this whole section before computing anything. Internal Tier 1/2/3 references below are workflow escalation levels from the old version; they do not signify accountant approval of this skill.

| Field | Value | Official source |
| --- | --- |---|
| Country | India | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Jurisdiction code | IN | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Tax | Advance tax on income tax (Income-tax Act, 2025, Chapter XIX-C) | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Primary legislation | Income-tax Act, 2025 (30 of 2025): sections 403 to 410 (liability, computation, payment, instalments, credit); sections 423, 424 and 425 (interest) | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Supporting legislation | Section 58 (presumptive income); section 266 (self-assessment tax); section 263 as substituted by the Finance Act, 2026 (return due dates); Income-tax Rules, 2026, rule 223 (Form No. 152) | https://egazette.gov.in/WriteReadData/2025/265620.pdf ; https://egazette.gov.in/WriteReadData/2026/271439.pdf ; https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf |
| Tax authority | Central Board of Direct Taxes (CBDT) | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Payment and filing portal | e-Filing portal, e-Pay Tax service | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| Tax year | Tax year 2026-27: 1 April 2026 to 31 March 2027 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Instalment dates for tax year 2026-27 | 15 June 2026, 15 September 2026, 15 December 2026, 15 March 2027 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Currency | INR only | https://egazette.gov.in/WriteReadData/2025/265620.pdf |

**Advance tax rules in the Income-tax Act, 2025**

| Item | Value | Note (verbatim from the Act) | Official source |
| --- | --- | --- |---|
| Advance tax is payable when the tax for the year, computed under section 405 (after tax deductible or collectible at source), is this amount or more (section 404) | INR 10,000 | "where the amount of such tax payable during that year, as computed under this Part, is ₹10000 or more" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Instalment 1: on or before 15 June, at least this share of the advance tax (section 408(1) Table) | 15% | "Not less than 15% of such advance tax." | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Instalment 2: on or before 15 September, at least this share, less what was paid earlier | 45% | "Not less than 45% of such advance tax" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Instalment 3: on or before 15 December, at least this share, less what was paid earlier | 75% | "Not less than 75% of such advance tax" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Instalment 4: on or before 15 March | the whole amount | "The whole amount of such advance tax" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Presumptive taxpayer under section 58(2) Table serial 1 or 3: one payment (section 408(2)) | whole amount by 15 March | "shall pay the whole amount of advance tax on the current income, calculated in the manner laid down in section 405 during each financial year, on or before the 15th March" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Payment on or before 31 March counts as advance tax for that financial year (section 408(3)) | 31 March | "Any amount paid by way of advance tax on or before the 31st March, shall be treated as advance tax paid during the financial year ending on that day" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Section 424 (default): interest applies where no advance tax is paid, or advance tax paid is less than this share of the assessed tax | 90% | "is less than 90% of the assessed tax" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Section 424 (default): simple interest for every month or part of a month, from 1 April after the tax year | 1% | "the assessee shall be liable to pay simple interest at the rate of 1% for every month or part of a month, for the period, beginning from the 1st April following" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Section 425 (deferment): interest on the shortfall at 15 June, 15 September and 15 December, each | 3% | "3%" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Section 425 (deferment): interest on the shortfall at 15 March | 1% | "1%" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Section 425(2)(a): the Act says no section 425(1) interest if the amount paid by 15 June is this share or more of the tax due on returned income. The old version's June-only interpretation is retained conditionally in 4.4; not confirmed for filing. | 12% | "is 12% or more of the tax due on the returned income" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Section 425(2)(b): the Act says no section 425(1) interest if the amount paid by 15 September is this share or more of the tax due on returned income. The old version's September-only interpretation is retained conditionally in 4.4; not confirmed for filing. | 36% | "is 36% or more of the tax due on the returned income" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Section 425(3): presumptive taxpayer (serial 1 or 3) short at 15 March | 1% | "simple interest at the rate of 1% on the amount of shortfall from the tax due on returned income" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Section 423: interest for a late or missing return, I = 1% x A x T (A = tax on which interest is payable, T = months) | 1% | "I = 1% x A x T" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Presumptive business, section 58(2) serial 1: turnover or gross receipts limit | INR 20,000,000 (in words on the page) | "exceed two crore rupees" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Presumptive business, serial 1: higher limit where cash receipts do not exceed 5% of the total; non-account-payee cheques/drafts count as cash under section 58(9) | INR 30,000,000 (in words on the page) | "exceed three crore rupees" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Presumptive business, serial 1: cash receipts share for the higher limit | 5% | "does not exceed 5%" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Presumptive business, serial 1: minimum profit on turnover received by specified banking/online mode during the tax year or before the section 263(1) return due date; compare with higher actual profit claimed | 6% | "6% of total turnover or gross receipts" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Presumptive business, serial 1: minimum profit on the rest of the turnover; compare aggregate computed profit with higher actual profit claimed | 8% | "8% of total turnover or gross receipts" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Presumptive profession, serial 3 (specified profession, section 62(4)): gross receipts limit | INR 5,000,000 (in words on the page) | "not exceed fifty lakh rupees" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Presumptive profession, serial 3: higher limit where cash does not exceed 5% of gross receipts; non-account-payee cheques/drafts count as cash under section 58(9) | INR 7,500,000 (in words on the page) | "seventy-five lakh rupees" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Presumptive profession, serial 3: minimum deemed profit or higher actual profit claimed | 50% | "50% of the gross receipts" | https://egazette.gov.in/WriteReadData/2025/265620.pdf |

The Gazette prints multi-column tables. Quotes above follow the operative column, with line-wrap whitespace joined; text from neighboring columns is not spliced into a quote. Figures are numerals; wording-only statutory values are labelled. The Finance Act, 2026 amendments were also read for current sections 263, 423-425 and 428.

**Return due dates (section 263(1)(c) as substituted by the Finance Act, 2026)**

For tax year 2026-27 these dates fall in 2027. They matter here because section 266 self-assessment tax is paid before the return, and section 423 interest runs from the due date where its statutory tax base remains positive after tax-paid reductions (https://egazette.gov.in/WriteReadData/2025/265620.pdf).

| Who | Due date | Note (verbatim) | Official source |
| --- | --- | --- |---|
| Company; assessee whose accounts are required to be audited under this Act or any other law; partner of a firm whose accounts are required to be audited, or that partner's spouse if section 10 applies; where section 172 does not apply | 31 October | "31st October." | https://egazette.gov.in/WriteReadData/2026/271439.pdf |
| Business/profession assessee whose accounts need no audit under this Act or other law; partner of such an unaudited firm, or that partner's spouse if section 10 applies; where section 172 does not apply | 31 August | "31st August." | https://egazette.gov.in/WriteReadData/2026/271439.pdf |
| Any other assessee, after excluding the preceding partner/spouse, audit, business and section 172 categories | 31 July | "31st July." | https://egazette.gov.in/WriteReadData/2026/271439.pdf |
| Where section 172 applies, including partners of the firm and a partner's spouse if section 10 applies | 30 November | "30th November." | https://egazette.gov.in/WriteReadData/2026/271439.pdf |

**Paying on the e-Filing portal (e-Pay Tax)**

| Item | Value | Note (verbatim from the Income Tax Department FAQ) | Official source |
| --- | --- | --- |---|
| A challan (CRN) must be generated on e-Pay Tax for every payment | CRN first | "it is mandatory to generate the Challan for the payment of direct taxes" | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| A CRN stays valid for 15 days after generation; a CRN for advance tax generated on or after 16 March is valid to 31 March | 31 March | "In case, Challan (CRN) is generated on or after 16th March for the payment of 'Advance Tax', then the valid till date is by default set as 31st March of that Financial Year." | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| Cash at a bank counter (Pay at Bank), maximum per CRN | INR 10,000 | "Rs 10,000 per Challan Form (CRN)" | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| Pay at Bank cannot be used by a company or by a person to whom section 63 of the 2025 Act (tax audit) applies (rule 333) | online only | "Note that Pay at Bank mode of tax payment cannot be used by a taxpayer being a company" | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| Proof of payment | Challan Receipt with CIN, BSR code and date | "The Challan Receipt contains Challan Identification Number (CIN), BSR Code and Date of Payment" | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |

### Section 2: Required inputs and refusal catalogue

#### Required inputs

Before computing any advance tax figure, you must know:

1. Residence in India for tax year 2026-27 (resident or non-resident). The senior citizen exemption is for residents only.
2. Age: whether the person is 60 years or more at any time during the tax year (not on a fixed date).
3. Nature of income: business or profession, salary, house property, capital gains, dividends, winnings, other sources. Any business or profession income removes the senior citizen exemption.
4. Whether the person declares presumptive income under section 58(2) Table serial 1 (business) or serial 3 (profession). This changes the instalment schedule. Serial 2 (goods carriages) does not.
5. Estimated total income for the tax year and the regime (the default regime under section 202 or the old regime). The regime changes the tax, not the instalment dates. Rates, slabs and the rebate are in `india-income-tax`.
6. Tax deductible or collectible at source during the year on income included in the estimate (section 405(1), item C).
7. Any order from the Assessing Officer under section 407 to pay advance tax.
8. For each item of section 425(4) income, the type, amount and window in which it arose (section 4.4A). Capital gains are split by type as the e-Filing portal's Income & Tax Calculator splits them: short-term capital gains at applicable (slab) rates; short-term capital gains at 20% under section 196; short-term capital gains at 30% under section 210(1) (Table: Sl. No. 2); long-term capital gains at 12.5% under section 198; long-term capital gains at 12.5% other than section 198; long-term capital gains at 12.5% under section 210(1) (Table: Sl. No. 4 and Sl. No. 5). Dividends and winnings are split by rate in the same way. For business or profession income arising for the first time, give the date the business or profession started.

If the tax for the year, after the tax deductible or collectible at source, is below the threshold in the Section 1 table, no advance tax is payable (section 404).

#### Refusal catalogue

- **R-IN-AT-1: foreign tax relief in the estimate.** Trigger: the client has foreign income and wants to reduce advance tax for tax paid abroad (sections 157, 159 and 160 reliefs). Message: "Foreign tax relief in the advance tax estimate is outside this Guide. Please refer to a Chartered Accountant with international tax experience."
- **R-IN-AT-2: disputes about interest after assessment or reassessment.** Trigger: the client disputes interest under section 424 or 425 charged in an order, or interest recomputed after reassessment under section 279. Message: "Disputes about interest charged in an assessment need representation before the Assessing Officer. Please refer to a Chartered Accountant."
- **R-IN-AT-3: financial year 2025-26 and earlier.** Trigger: the client asks about advance tax or interest for income of the financial year 2025-26 (assessment year 2026-27) or earlier. Message: "Advance tax for 2025-26 and earlier years falls under the Income-tax Act, 1961. This Guide covers tax year 2026-27 under the Income-tax Act, 2025. Please refer to a Chartered Accountant."
- **R-IN-AT-4: companies and other non-individuals.** Trigger: the client is a company, firm, LLP or trust. The instalment table applies to all assessees, but the tax computation (rates, minimum alternate tax credit) is outside this Guide. Refer.
- **R-IN-AT-5: agricultural income taken into account.** Trigger: net agricultural income must be taken into account in the advance tax computation (section 405(2)). Refer.

### Section 3: Payment pattern library

This is a pre-classifier for bank statement lines about advance tax. Match by case-insensitive substring on the counterparty name or description. Narrations depend on the bank; confirm the payment type on the Challan Receipt before relying on a match.

#### 3.1 Tax payments

| Pattern | Treatment | Notes | Official source |
| --- | --- | --- |---|
| E-PAY TAX, INCOMETAX.GOV, INCOME TAX, CBDT | TAX PAYMENT | Confirm on the Challan Receipt that the payment type was advance tax, not self-assessment tax, and which tax year it was for | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| CHALLAN 280, ITNS 280, OLTAS | TAX PAYMENT (older challan format) | Older narration. Payments are now made through e-Pay Tax with a CRN; confirm the type and year on the receipt | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| TIN-NSDL, PROTEAN | TAX PAYMENT (older portal) | The Department FAQ calls this the "OLTAS e-Payment of Taxes" on the Protean portal (previously NSDL), replaced by e-Pay Tax | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| SBI TAX, STATE BANK TAX, HDFC TAX, ICICI TAX, AXIS TAX | TAX PAYMENT | Net banking tax payment through an authorised bank; confirm type and year | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| NEFT/RTGS to the tax beneficiary account with a mandate form reference | TAX PAYMENT | e-Pay Tax RTGS/NEFT mode; the payment needs a CRN | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |

#### 3.2 Tax deducted at source in the bank statement

| Pattern | Treatment | Notes | Official source |
| --- | --- | --- |---|
| TDS, TAX DEDUCTED AT SOURCE | TDS CREDIT | Reduces advance tax only if the income is in the estimate (section 405(1)); check the credit on the e-Filing portal | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| TDS U/S 194J, TDS U/S 194C | TDS CREDIT | Bank and client narrations may still use 1961 Act labels. The 2025 Act renumbered the TDS provisions; see `in-tds-freelance` | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| TDS U/S 194N | TDS ON CASH WITHDRAWAL | May not relate to income in the estimate; check before counting it | https://egazette.gov.in/WriteReadData/2025/265620.pdf |

#### 3.3 Self-assessment tax (separate from advance tax)

| Pattern | Treatment | Notes | Official source |
| --- | --- | --- |---|
| SELF ASSESSMENT TAX, SAT PAYMENT | SELF-ASSESSMENT TAX (NOT ADVANCE TAX) | Paid under section 266 before the return. It is not advance tax: only amounts paid as advance tax on or before 31 March count as advance tax for that financial year (section 408(3)). From the date it is paid, section 424 interest runs only on any shortfall that remains (section 424(4)) | https://egazette.gov.in/WriteReadData/2025/265620.pdf |

#### 3.4 Refunds

| Pattern | Treatment | Notes | Official source |
| --- | --- | --- |---|
| CPC REFUND, INCOME TAX REFUND, NEFT-CPC | TAX REFUND | Refund of excess advance tax or TDS; match it to the return | https://egazette.gov.in/WriteReadData/2025/265620.pdf |

### Section 4: Advance tax computation rules

#### 4.1 Who must pay advance tax (Tier 1)

Legislation: Income-tax Act, 2025, sections 403, 404 and 405 (https://egazette.gov.in/WriteReadData/2025/265620.pdf).

Advance tax is payable during the financial year on the "current income" of that tax year (section 403). The test is the tax for the year computed under section 405, compared with the threshold in the Section 1 table: at that amount or more, advance tax is payable (section 404). Exactly at the threshold, advance tax IS payable: the Act says "or more".

| Category | Advance tax payable? | Official source |
| --- | --- |---|
| Self-employed or professional, not declaring under section 58(2) serial 1 or 3, tax after TDS/TCS at or above the threshold | YES, four instalments | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Salaried person with other income, not declaring under section 58(2) serial 1 or 3, tax after TDS/TCS at or above the threshold | YES, four instalments | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Presumptive taxpayer under section 58(2) Table serial 1 or 3, at or above the threshold | YES, one payment by 15 March (section 408(2)) | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Goods carriage owner under section 58(2) Table serial 2, at or above the threshold | YES, four instalments (section 408(2) names only serial 1 and 3) | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Resident individual, 60 or more at any time in the tax year, with NO business or profession income | NO (section 403(3)) | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Resident individual, 60 or more, WITH any business or profession income | YES if at or above the threshold | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Non-resident individual of any age | YES if at or above the threshold (section 403(3) covers residents only) | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Anyone whose tax for the year after TDS/TCS is below the threshold | NO | https://egazette.gov.in/WriteReadData/2025/265620.pdf |

How the amount is computed (section 405(1)): A = B - C, where B is income tax on the estimated current income at the rates in force, and C is the tax deductible or collectible at source during the financial year on income that is included in the estimate (and has actually been paid or credited after deduction, or received or debited after collection). So the threshold test is on the NET figure after TDS and TCS, not on gross tax.

The person estimates the current income (section 406(3)) and may increase or reduce the remaining instalments as the estimate changes (section 406(2)).

#### 4.2 Assessing Officer's order (Tier 2)

Where a person has already been assessed by regular assessment, the Assessing Officer may order advance tax on a "specified sum" (section 407(1)). The order may be passed no later than the last day of February of the financial year (section 407(2)). If the person estimates a lower figure, they send an intimation in Form No. 152 (section 407(8); Income-tax Rules, 2026, rule 223) and pay on their own estimate. If they estimate a higher figure, they pay the higher amount (section 407(9)). Failing to pay under the order, or failing to send Form No. 152 on or before the date an unpaid instalment falls due, makes the person an "assessee in default" (section 409), with penalty exposure under section 412. Flag for the reviewer.

#### 4.3 Interest under section 424: default in payment (Tier 1)

Legislation: Income-tax Act, 2025, section 424 (https://egazette.gov.in/WriteReadData/2025/265620.pdf).

- Who: an assessee liable to pay advance tax under section 404 who paid none, or paid less than the share of "assessed tax" in the Section 1 table.
- Base: the whole assessed tax if nothing was paid; otherwise the amount by which advance tax paid falls short of assessed tax. "Assessed tax" is the tax on the total income determined under section 270(1) or on regular assessment, reduced by TDS/TCS on income included, by relief under sections 157, 159(1), 159(2) and 160, and by the tax credits in section 424(2)(f) (section 424(2)).
- Rate and period: the monthly rate in the Section 1 table, simple, for every month or part of a month, from 1 April after the tax year (1 April 2027 for tax year 2026-27) to the date total income is determined under section 270(1) or, where a regular assessment is made, the date it is completed.
- Self-assessment tax: where tax is paid under section 266 before then, interest is computed up to the date of that payment, and after it only on the remaining shortfall (section 424(4)).
- Advance tax counts if paid on or before 31 March (section 408(3)).

#### 4.4 Interest under section 425: deferment of instalments (Tier 1)

Legislation: Income-tax Act, 2025, section 425 (https://egazette.gov.in/WriteReadData/2025/265620.pdf).

| Due date | Tax due on returned income that should be paid by then | Interest on the shortfall | Official source |
| --- | --- | --- |---|
| 15 June | 15% | 3% | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| 15 September | 45% | 3% | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| 15 December | 75% | 3% | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| 15 March | 100% | 1% | https://egazette.gov.in/WriteReadData/2025/265620.pdf |

- Base: "tax due on returned income", which is the tax on the total income declared in the return, reduced by TDS/TCS on income included, by the same reliefs and by the tax credits in section 425(5)(f) (section 425(5)). It is NOT the assessed tax used in section 424.
- Shortfall: the amount due at that date (column 2) less the advance tax already paid by that date.
- The interest in the table is a flat charge on each shortfall, not a monthly rate.
- Section 425(2): "The assessee shall not be liable to pay any interest under sub-section (1), if the advance tax paid by the assessee on the current income, [...] (a) on or before the 15th day of June is 12% or more of the tax due on the returned income; (b) on or before the 15th day of September is 36% or more of the tax due on the returned income." The shares are in the Section 1 table. The text does not join (a) and (b) with "and" or "or". The old version applied (a) to the June shortfall only and (b) to the September shortfall only. That construction is not confirmed here: preserve it as a conditional comparison, refer any case turning on it, and do not finalize the filing interest from this assumption.
- Presumptive taxpayers (section 58(2) Table serial 1 or 3): the June, September and December rows do not apply. Section 425(1) applies to an assessee liable under section 404 "other than the assessee mentioned in sub-section (3)". Sub-section (3) includes the operative phrase "or, who is liable to pay advance tax under section 404". The old version read sub-section (3) as covering only section 58(2) serial 1 or 3 taxpayers, because on the wider reading section 425(1) would apply to no one. This construction is not confirmed here; obtain professional confirmation before using the ordinary-instalment interest illustration for filing. Section 425(3) charges simple interest at the March rate in the table on the shortfall from the tax due on returned income at 15 March.
- Income that is hard to foresee (section 425(4)): no interest under section 425(1) or (3) on a shortfall caused by underestimating, or failing to estimate, (i) capital gains, (ii) winnings from lotteries, crossword puzzles, races, card games, gambling or betting (section 2(49)(n)), (iii) business or profession income arising for the first time, or (iv) dividend income (not a dividend under section 2(40)(e), section 425(6)). BOTH conditions apply: the shortfall comes from that income AND the person paid the full tax on that income in any of the remaining instalments of advance tax, if any, or by 31 March of the tax year.
- Sections 424 and 425 are separate. Both can apply to the same person for the same year.
- Both sections say the assessee "shall be liable to pay" the interest. Section 239(3)(a) authorises the CBDT to relax sections 424 and 425 by order for classes of income or cases. Check the applicable order and facts before applying any waiver or reduction. Section 411(7) concerns interest on unpaid demands under section 411(3).

#### 4.4A Instalment-wise tax due: income that is hard to foresee (Tier 1)

Legislation: Income-tax Act, 2025, section 425(4) (https://egazette.gov.in/WriteReadData/2025/265620.pdf). Window layout: e-Filing portal, Income & Tax Calculator, Advance Calculator (https://eportal.incometax.gov.in/iec/foservices/#/TaxCalc/calculator).

Section 425(4) income means: (i) capital gains; (ii) winnings from lotteries, crossword puzzles, races, card games, gambling or betting (section 2(49)(n)), including winnings from online games; (iii) business or profession income arising for the first time; (iv) dividend income (not a dividend under section 2(40)(e)). Each item is placed in the window in which it arose.

**Accrual windows for tax year 2026-27**

| Window | Period in which the income arose | First instalment date at which its tax counts | Official source |
| --- | --- | --- |---|
| W1 | 1 April 2026 to 15 June 2026 | 15 June 2026 | https://eportal.incometax.gov.in/iec/foservices/#/TaxCalc/calculator |
| W2 | 16 June 2026 to 15 September 2026 | 15 September 2026 | https://eportal.incometax.gov.in/iec/foservices/#/TaxCalc/calculator |
| W3 | 16 September 2026 to 15 December 2026 | 15 December 2026 | https://eportal.incometax.gov.in/iec/foservices/#/TaxCalc/calculator |
| W4 | 16 December 2026 to 15 March 2027 | 15 March 2027 | https://eportal.incometax.gov.in/iec/foservices/#/TaxCalc/calculator |
| W5 | 16 March 2027 to 31 March 2027 | None. No section 425 interest on it if its tax is paid by 31 March 2027 | https://eportal.incometax.gov.in/iec/foservices/#/TaxCalc/calculator |

**Rule**

1. Compute the tax due on returned income for the whole year (section 425(5)).
2. For each instalment date, compute the adjusted tax due: the tax due on returned income, less the tax on section 425(4) income that arose in a window after that date.
   - 15 June: less the tax on W2, W3, W4 and W5 income.
   - 15 September: less the tax on W3, W4 and W5 income.
   - 15 December: less the tax on W4 and W5 income.
   - 15 March: less the tax on W5 income.
3. The amount due by each date is the share in the section 4.4 table (15%, 45%, 75%, 100%) of the adjusted tax due at that date. The shortfall is that amount less the advance tax paid by that date. The conditional section 425(2) comparison in section 4.4 (12% at 15 June, 36% at 15 September) uses the same adjusted tax due.
4. Condition: the relief for an item holds only if the full tax on it is paid in the remaining instalments, or by 31 March 2027 for W5 income (section 425(4)). If it is not, use the full tax due on returned income at every date for that item.
5. Section 424 is not affected. Its 90% test is on the assessed tax for the whole year, paid by 31 March.

**Tax on each item.** Capital gains, dividends and winnings taxed at a special rate: the amount of the item times that rate. Items taxed at slab rates (short-term capital gains at applicable rates, dividends at normal rates, first-time business income): tax on total income less tax on total income excluding the item. Not yet confirmed: obtain professional confirmation of this slab-rate method before relying on it for filing.

#### 4.5 Presumptive taxpayers (Tier 1)

Legislation: section 58(2) and section 408(2) of the 2025 Act (https://egazette.gov.in/WriteReadData/2025/265620.pdf).

A person who declares profits under section 58(2) Table serial 1 (eligible business) or serial 3 (specified profession) pays the whole advance tax by 15 March (section 408(2)). The limits and deemed profit rates are in the Section 1 table. The higher turnover limits apply only where cash receipts are not more than the cash share in that table. Who qualifies, and what counts as a specified profession, is in `india-income-tax`. A goods carriage owner under serial 2 is not covered by section 408(2) and pays four instalments.

#### 4.6 Regime choice (Tier 1)

The choice between the default regime in section 202 and the old regime changes the tax for the year and so the advance tax amount. It does not change the instalment dates, the threshold or the interest rules. Rates, slabs and the rebate: see `india-income-tax`.

#### 4.7 Worked examples (hypothetical amounts)

All amounts in these examples are hypothetical and in INR. For C, assume the INR 60,000 is the tax component and all INR 3,000 interest is also paid on 20 July 2027, with no other interest/fee due: total cash INR 63,000 (derived). Section 266(3) allocates an inadequate payment first to fees, then interest, then tax; paying only INR 60,000 total cash would not clear the tax principal. Ordinary section 425 examples remain conditional on section 4.4's construction. The resident individual is under 60, has no presumptive income, and has no TDS or TCS, so the advance tax, the tax due on returned income and the assessed tax are the same figure. Interest is computed with the rates in the Section 1 table.

| Example | Hypothetical amount (INR) | How it is computed | Official source |
| --- | --- | --- |---|
| A. Advance tax for tax year 2026-27 (assumed) | 240,000 | Assumed input for the computed cases below | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| A. Paid by 15 June 2026, at least | 36,000 | Computed: 15% of 240,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| A. Paid by 15 September 2026, at least (cumulative) | 108,000 | Computed: 45% of 240,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| A. Paid by 15 December 2026, at least (cumulative) | 180,000 | Computed: 75% of 240,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| A. Paid by 15 March 2027 | 240,000 | Computed: The whole amount | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| B. Nothing paid before 15 March 2027; 240,000 paid on 15 March 2027: section 425 interest for June | 1,080 | Computed: 3% of 36,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| B. Section 425 interest for September | 3,240 | Computed: 3% of 108,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| B. Section 425 interest for December | 5,400 | Computed: 3% of 180,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| B. Section 425 interest in total (no March shortfall; section 424 does not apply because the whole amount was paid by 31 March) | 9,720 | Computed: 1,080 + 3,240 + 5,400 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| C. Instalments A paid on time to 15 December 2026, nothing more by 31 March 2027: section 424 share test | 216,000 | Computed: 90% of 240,000; 180,000 paid is less, so section 424 applies | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| C. Section 424 shortfall | 60,000 | Computed: 240,000 - 180,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| C. Section 424 interest if the 60,000 tax component plus all interest/fees is paid on 20 July 2027, so no principal remains | 2,400 | Computed: 1% x 60,000 x 4 months (April, May, June, July 2027; part of a month counts) | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| C. Section 425 interest for March | 600 | Computed: 1% of 60,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| D. As C, but 216,000 paid by 15 March 2027: section 424 | nil | Computed: 216,000 is not less than 90% of 240,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| D. Section 425 interest for March | 240 | Computed: 1% of 24,000 (240,000 - 216,000) | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| E. Tax due on returned income for tax year 2026-27 (assumed), of which tax on a long-term capital gain at 12.5% under section 198 arising on 10 January 2027 (window W4) is 60,000 (assumed) | 240,000 | Assumed input | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| E. Adjusted tax due at 15 June, 15 September and 15 December 2026 (section 4.4A) | 180,000 | Computed: 240,000 - 60,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| E. Paid by 15 June 2026, at least | 27,000 | Computed: 15% of 180,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| E. Paid by 15 September 2026, at least (cumulative) | 81,000 | Computed: 45% of 180,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| E. Paid by 15 December 2026, at least (cumulative) | 135,000 | Computed: 75% of 180,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| E. Paid by 15 March 2027 (includes the 60,000 tax on the gain) | 240,000 | Computed: 100% of 240,000 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| E. Section 425 interest if exactly these amounts are paid on time | nil | Computed: no shortfall at any date against the adjusted tax due | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| E. Section 425 interest wrongly computed without the windows, on the same payments | 2,430 | Computed: June 3% of 9,000 = 270 (27,000 is 11.25% of 240,000, below 12%); September 3% of 27,000 = 810 (81,000 is 33.75%, below 36%); December 3% of 45,000 = 1,350 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |

If the extra amount in Example D is paid between 16 and 31 March instead, section 424 still does not apply (section 408(3)), but the 15 March shortfall is the same as in Example C, and so is the March interest under section 425.

**Case E: capital gain arising in window W4.** Tax due on returned income is INR 240,000, of which INR 60,000 is tax on a long-term capital gain arising on 10 January 2027. The tax on the gain is left out at the June, September and December dates, so the amounts due are INR 27,000, 81,000 and 135,000, and INR 240,000 by 15 March. Paid on time, these amounts give no section 425 interest. Without the windows, the same payments would wrongly attract INR 2,430.

```oa-check
name: Section 425(4) window split
inputs:
  tax_due: 240000
  tax_on_w4_gain: 60000
steps:
  adjusted_due: tax_due - tax_on_w4_gain
  june: adjusted_due * 0.15
  september: adjusted_due * 0.45
  december: adjusted_due * 0.75
  march: tax_due
  wrong_june_interest: (tax_due * 0.15 - june) * 0.03
  wrong_september_interest: (tax_due * 0.45 - september) * 0.03
  wrong_december_interest: (tax_due * 0.75 - december) * 0.03
  wrong_total_interest: wrong_june_interest + wrong_september_interest + wrong_december_interest
expected:
  adjusted_due: 180000
  june: 27000
  september: 81000
  december: 135000
  march: 240000
  wrong_june_interest: 270
  wrong_september_interest: 810
  wrong_december_interest: 1350
  wrong_total_interest: 2430
```

### Section 5: Payment procedure (e-Pay Tax)

Source: Income Tax Department e-Pay Tax FAQ (https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax). Keep the Act and period separate: earlier FY 2025-26 dues use the 1961 Act, while Tax Year 2026-27 uses the 2025 Act under its commencement and transition provisions (https://egazette.gov.in/WriteReadData/2025/265620.pdf).

#### Online payment steps (Tier 1)

1. Open e-Pay Tax on the e-Filing portal, before login (Quick Links) or after login with the PAN.
2. Check that the challan selects the Income-tax Act, 2025, tax year 2026-27 and advance tax before paying. Use the payment record to verify the period and payment type.
3. Choose the mode of payment when generating the challan: net banking or debit card of an authorised bank, payment gateway (net banking, debit card, credit card, UPI), RTGS/NEFT, or Pay at Bank counter. The mode cannot be changed after the CRN is generated.
4. Generate the challan (CRN). It is valid for 15 days; a CRN for advance tax generated on or after 16 March is valid to 31 March.
5. Pay. Cash at a bank counter is limited per CRN to the amount in the Section 1 table. A company, and a person to whom section 63 (tax audit) applies, must pay online (rule 333 as stated in the FAQ).
6. Download the Challan Receipt from Payment History. It shows the CIN, BSR code and date of payment. Keep it for the return.

#### What the receipt must show

| Field | What to check | Official source |
| --- | --- |---|
| Act and year | Income-tax Act, 2025, tax year 2026-27 | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| Payment type | Advance tax (not self-assessment tax) | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| PAN | The taxpayer's own PAN | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |
| Proof | CIN, BSR code and date of payment | https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax |

For an eligible unconsumed challan, request correction after PAN login under Services → Challan Correction. The online service covers minor heads 100, 300 and 400 and their corresponding major heads. Request a tax-year or assessment-year correction within 7 days of deposit, or a major or minor head correction within 30 days. Contact the jurisdictional Assessing Officer when the online service is unavailable for the correction. [Challan Correction Request manual](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/challan-correction-request-UM)

### Section 6: Senior citizen exemption and penalties

#### 6.1 Senior citizen exemption (Tier 1)

Legislation: section 403(3) of the 2025 Act (https://egazette.gov.in/WriteReadData/2025/265620.pdf). Section 403(1) does not apply to an individual resident in India who (a) does not have any income chargeable under the head "Profits and gains of business or profession" AND (b) is of the age of 60 years or more at any time during the tax year. Both conditions must hold.

| Condition | Advance tax | Official source |
| --- | --- |---|
| Resident, 60 or more at any time in tax year 2026-27, no business or profession income | Not payable | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Resident, 60 or more, with any business or profession income | Payable if at or above the threshold | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Non-resident, any age | Payable if at or above the threshold | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Resident who turns 60 on any day up to 31 March 2027 | Meets the age condition for tax year 2026-27 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |

Interest: sections 424 and 425 charge interest on an assessee "liable to pay advance tax under section 404". Section 403(3) switches off section 403(1) for this group, so no instalments are due. If an exempt person is nonetheless charged interest, treat it as Tier 2.

#### 6.2 Interest and penalties (Tier 1)

| Charge | Rate or limit | Legislation | Official source |
| --- | --- | --- |---|
| Default in advance tax | Section 1 table, section 424 rows | Section 424 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Deferment of instalments | Section 1 table, section 425 rows | Section 425 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Late or missing return | Section 1 table, section 423 row | Section 423 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |
| Penalty where in default on a demand, or deemed in default under section 409 | Directed by the Assessing Officer; total not more than the tax in arrears; not levied without a hearing, or where the default was for good and sufficient reasons | Section 412 | https://egazette.gov.in/WriteReadData/2025/265620.pdf |

### Section 7: Edge case registry

#### EC1: Income mainly from capital gains realised late in the year (Tier 1)

Situation: the client's main income for tax year 2026-27 is a capital gain realised in January 2027. Nothing was paid in June or September 2026.
Resolution: the gain arose in window W4 (section 4.4A). Leave its tax out of the adjusted tax due at 15 June, 15 September and 15 December, and include it at 15 March. No section 425 interest arises on the gain if its full tax is paid by 15 March 2027. If the gain had arisen between 16 and 31 March 2027 (window W5), it is left out at every instalment date, provided its tax is paid by 31 March 2027. Tax on other income still follows the normal schedule. Section 424 can still apply if total advance tax paid by 31 March is below the share of assessed tax in the Section 1 table. See Example E in section 4.7.

#### EC2: TDS covers most of the liability (Tier 1)

Situation: a consultant's fees suffer TDS. The tax for the year less the TDS deductible on the fees included in the estimate is the net figure.
Resolution: compare the NET figure with the threshold (section 405(1), item C). If it is at or above the threshold, and the consultant does not declare presumptive income under section 58(2) serial 1 or 3, the net amount is paid in four instalments. A qualifying presumptive declaration uses the separate single-instalment rule. TDS also reduces the base for interest (sections 424(2) and 425(5)).

#### EC3: Presumptive taxpayer who also has capital gains (Tier 2)

Situation: the client declares business income under section 58(2) Table serial 1 and also has a capital gain.
Resolution: section 408(2) puts the WHOLE advance tax on the current income of a serial 1 or 3 presumptive taxpayer on one date, 15 March. The capital gain is part of that current income. Only the 15 March date applies, so only windows W4 and W5 matter: a gain in W1 to W4 counts at 15 March; a gain in W5 (16 to 31 March 2027) is left out at 15 March if its tax is paid by 31 March (section 4.4A). Flag for the reviewer.

#### EC4: Senior citizen with rent and freelance income (Tier 1)

Situation: client aged 65, resident, with rent and some freelance consulting fees, with no section 58(2) serial 1 or 3 presumptive declaration.
Resolution: the freelance fees are profession income, so section 403(3)(a) fails and the exemption does NOT apply. If the tax for the year after TDS is at or above the threshold, the four-instalment schedule applies to all income.

#### EC5: Estimate rises during the year (Tier 1)

Situation: the client's income estimate rises after September.
Resolution: section 406(2) lets the client increase the remaining instalments. Section 425 interest is computed at each date on the shortfall against the share of the tax due on returned income, so a later top-up does not remove interest already incurred at an earlier date. Pay the shortfall by the next date.

#### EC6: Advance tax paid in full, return filed late (Tier 2)

Situation: the client paid all instalments on time but filed the return after the section 263 due date.
Resolution: check that advance tax paid by year-end reached 90% of the assessed tax for section 424. Compute section 423 interest, where due, on the relevant tax base in section 423(2) after reducing it by "tax paid" as defined in section 423(4)(d), including advance tax and TDS. Check the late filing fee under section 428.

#### EC7: Non-resident with Indian business income (Tier 2)

Situation: a non-resident individual has business income from India.
Resolution: advance tax applies on the same threshold and dates. The senior citizen exemption does NOT apply (it is for residents only). Treaty relief is outside this Guide (R-IN-AT-1). Flag for the reviewer.

#### EC8: Questions about the 1961 Act (Tier 2)

Situation: the client quotes 1961 Act sections or asks about the instalments for 2025-26.
Resolution: for tax year 2026-27 apply the 2025 Act sections in this Guide. For 2025-26 and earlier, refuse under R-IN-AT-3.

#### EC9: Client reading this after 15 September 2026 (Tier 1)

Situation: in October 2026 the client realises no advance tax has been paid for tax year 2026-27.
Resolution: the June and September shortfalls have already arisen and attract section 425 interest unless section 425(4) applies. Pay enough by 15 December 2026 to reach the December share in the Section 1 table, and the rest by 15 March 2027, to avoid further section 425 interest and any section 424 interest.

### Section 8: Reviewer escalation protocol

When a Tier 2 situation is identified:

~~~
REVIEWER FLAG
Tier: T2
Client: [name]
Situation: [description]
Issue: [what is ambiguous]
Options: [possible treatments]
Recommended: [most likely correct treatment and why]
Action Required: a Chartered Accountant must confirm before advising the client.
~~~

When a Tier 3 situation is identified:

~~~
ESCALATION REQUIRED
Tier: T3
Client: [name]
Situation: [description]
Issue: [outside the scope of this Guide]
Action Required: do not advise. Refer to a Chartered Accountant. Document the gap.
~~~

### Section 9: Test suite

#### Test 1: Standard self-employed, four instalments

Input: resident, age 40, business income, no presumptive scheme, no TDS, advance tax for the year as in Example A in Section 4.7.
Expected: the four cumulative amounts in Example A, due 15 June 2026, 15 September 2026, 15 December 2026 and 15 March 2027.

#### Test 2: Exactly at the threshold

Input: tax for the year after TDS and TCS equals the threshold in the Section 1 table.
Expected: advance tax IS payable. Section 404 says "or more".

#### Test 3: Below the threshold

Input: tax for the year after TDS and TCS is below the threshold.
Expected: no advance tax payable; no section 424 or 425 interest.

#### Test 4: Presumptive taxpayer (section 58(2) serial 1)

Input: age 45, eligible business declaring presumptive income, advance tax above the threshold, no TDS.
Expected: one payment of the whole advance tax by 15 March 2027. No June, September or December amounts. If short at 15 March, section 425(3) interest at the March rate.

#### Test 5: Senior citizen exempt

Input: resident, turns 60 in February 2027, income only from house property and bank interest.
Expected: section 403(3) applies (60 at any time during the tax year, no business or profession income). No advance tax.

#### Test 6: Senior citizen not exempt

Input: resident, age 65, freelance fees, tax after TDS above the threshold; no section 58(2) serial 1 or 3 presumptive declaration.
Expected: exemption does not apply. Four instalments.

#### Test 7: Section 424 interest

Input: Example C in Section 4.7.
Expected: section 424 interest as in Example C, plus section 425 March interest as in Example C.

#### Test 8: Section 425 interest when nothing is paid until 15 March

Input: Example B in Section 4.7.
Expected: section 425 interest for June, September and December as in Example B; no section 424 interest.

#### Test 9: Capital gain arising in a later window

Input: Example E in Section 4.7.
Expected: amounts due of 27,000, 81,000, 135,000 and 240,000; no section 425 interest when these are paid on time; no section 424 interest.

#### Test 10: Capital gain arising between 16 and 31 March

Input: as Example E, but the gain arises on 20 March 2027 (window W5) and its tax of 60,000 is paid on 25 March 2027.
Expected: the gain's tax is left out at all four instalment dates; no section 425 interest on it; section 424 test met if total advance tax paid by 31 March is at least 90% of assessed tax.

### Section 10: Prohibitions

- Never compute advance tax without the estimated total income, the regime and the TDS/TCS on income in the estimate.
- Never skip the threshold test, and never test gross tax: the test is on tax after TDS/TCS (section 405(1)).
- Never treat a person exactly at the threshold as exempt: section 404 says "or more".
- Never apply the senior citizen exemption to a person with any business or profession income, or to a non-resident.
- Never test age on a fixed date: the condition is 60 or more at ANY time during the tax year.
- Never tell a section 58(2) serial 1 or 3 presumptive taxpayer to pay four instalments; never tell a serial 2 goods carriage owner to pay only once.
- Never compute section 425 interest on assessed tax: its base is the tax due on returned income.
- Never compute section 425 interest without first placing capital gains, dividends, winnings and first-time business income in their windows (section 4.4A).
- Never treat self-assessment tax under section 266 as advance tax.
- Never tell a client that section 424 or 425 interest will be waived.
- Never quote 1961 Act section numbers as the law for tax year 2026-27.
- Never present an advance tax figure as final: it rests on an estimate, and the return decides the tax.


## Worked cases

The original A-D narratives and table remain in detailed computation section 4.7 above, with all hypothetical inputs and edge conditions. These recomputations use the same facts. Section 425 illustrations assume the ordinary instalment interpretation described in section 4.4; its textual ambiguities require professional confirmation before filing.

**Case A: pay on time.** With tax after TDS/TCS INR 240,000, the cumulative amounts are INR 36,000, 108,000, 180,000 and 240,000; incremental payments are INR 36,000, 72,000, 72,000 and 60,000.

```oa-check
name: Standard four instalments
inputs:
  advance_tax: 240000
steps:
  june: advance_tax * 0.15
  september: advance_tax * 0.45
  december: advance_tax * 0.75
  march: advance_tax
  september_increment: september - june
  december_increment: december - september
  march_increment: march - december
expected:
  june: 36000
  september: 108000
  december: 180000
  march: 240000
  september_increment: 72000
  december_increment: 72000
  march_increment: 60000
```

**Case B: pay only in March.** Paying the whole INR 240,000 by the March instalment leaves earlier deferment charges of INR 1,080, 3,240 and 5,400, totalling INR 9,720, assuming no statutory unexpected-income protection. No March shortfall and no section 424 shortfall remain.

```oa-check
name: Nothing paid until March
inputs:
  tax_due: 240000
steps:
  june_interest: tax_due * 0.15 * 0.03
  september_interest: tax_due * 0.45 * 0.03
  december_interest: tax_due * 0.75 * 0.03
  total_interest: june_interest + september_interest + december_interest
expected:
  june_interest: 1080
  september_interest: 3240
  december_interest: 5400
  total_interest: 9720
```

**Cases C and D: the decision at the default threshold.** With assessed tax INR 240,000, paying INR 180,000 by year end leaves INR 60,000 short. Payment on 20 July 2027 of that tax balance **plus** all interest gives section 424 interest for 4 months/parts, INR 2,400, plus March deferment INR 600: total cash INR 63,000 (derived), assuming no other fee/interest. Paying only the tax-balance amount as total cash would leave principal after section 266(3)'s fee/interest allocation. Paying INR 216,000 by the March instalment instead meets exactly the 90% test, so no section 424 interest; the INR 24,000 March shortfall still gives INR 240 deferment interest. If the top-up to INR 216,000 occurs after the March instalment but by year end, the default test is still met but March deferment remains INR 600.

```oa-check
name: Default threshold versus deferment decision
inputs:
  assessed_tax: 240000
  earlier_paid: 180000
  threshold_paid: 216000
  months_or_parts: 4
steps:
  default_threshold: assessed_tax * 0.90
  shortfall_C: assessed_tax - earlier_paid
  default_interest_C: shortfall_C * 0.01 * months_or_parts
  march_interest_C: shortfall_C * 0.01
  shortfall_D: assessed_tax - threshold_paid
  march_interest_D: shortfall_D * 0.01
  total_cash_C: shortfall_C + default_interest_C + march_interest_C
expected:
  default_threshold: 216000
  shortfall_C: 60000
  default_interest_C: 2400
  march_interest_C: 600
  shortfall_D: 24000
  march_interest_D: 240
  total_cash_C: 63000
```

## When to refuse or refer

- Advance tax or interest for 2025-26 or earlier (1961 Act): refer.
- Foreign tax relief in the estimate (sections 157, 159, 160): refer.
- Disputes about interest charged in an assessment or reassessment: refer.
- Companies, firms, LLPs and trusts: refer for the tax computation.
- An Assessing Officer's order under section 407, or a notice treating the person as in default under section 409: refer.
- Net agricultural income in the computation (section 405(2)): refer.
- A payment made under the wrong head or year: check the online correction window and conditions first. Refer unresolved or material cases.


### Disclaimer

This Guide and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this Guide. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, EA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

The most up-to-date version of this Guide is maintained on the OpenAccountants site. Log in to access the latest version, request a professional review from a licensed accountant, and track updates as tax law changes.

## Sources

| Official source | Read for | Read on |
|---|---|---|
| https://egazette.gov.in/WriteReadData/2025/265620.pdf | Read for ss.58(2),(9),(11),266(1)-(3),403-410,411(7),412,423-425: presumptive thresholds and receipt conditions, advance tax base, senior exemption, orders, dates, default/deferment, unexpected income and penalty limits; original Gazette read with Finance Act amendments | 2026-11-14 |
| https://egazette.gov.in/WriteReadData/2026/271439.pdf | Read for s.66 substituting s.263(1)(c) and revised-return timing; ss.93-96 amending interest-credit references and late fees; s.40 amendment to s.58(11) | 2026-11-14 |
| https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf | Read for rules222-223: Form151 demand and Form152 lower estimate; rule75-76 separately read for cross-border referral context | 2026-11-14 |
| https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/e-pay-tax | Read for Q4-15 and Q38: access, CRN, modes, restricted bank-counter use, mistaken payments, validity, receipt and cash limit | 2026-11-14 |
| https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/challan-correction-request-UM | PAN login, eligible challans and the 7-day and 30-day correction windows | 2026-11-24 |
| https://eportal.incometax.gov.in/iec/foservices/#/TaxCalc/calculator | Advance Calculator: accrual windows (1 Apr–15 Jun, 16 Jun–15 Sep, 16 Sep–15 Dec, 16 Dec–15 Mar, 16 Mar–31 Mar) for capital gains by type, dividends and winnings | 2026-12-16 |

| Income-tax Act 2025 Gazette, targeted reread | Read for section 408 in full and sections 424-425 in full; existing hypothetical cases retain their assumptions, arithmetic and section 425 construction hold. Labels distinguish assumed inputs and computed results from statutory figures | 2026-11-16; https://egazette.gov.in/WriteReadData/2025/265620.pdf |

Not yet confirmed: the precise construction of section 425(2)'s June/September tolerance clauses and section 425(3)'s broad wording, retained with their exact statutory wording and the old version's conditional interpretation in section 4.4; obtain professional confirmation before finalizing interest in a case turning on those ambiguities. Foreign tax relief in the estimate, agricultural integration, earlier-Act years and non-individual computations remain explicit referrals. Final portal tax-year/payment-type screens and any later deadline extensions must be checked for the actual transaction.
