---
name: australia-bookkeeping
description: "Use this skill whenever asked about Australian bookkeeping for sole traders, partnerships, or small companies. Trigger on phrases like \"chart of accounts\", \"BAS\", \"GST codes\", \"bookkeeping\", \"profit and loss\", \"balance sheet\", \"AASB\", \"simplified disclosures\", \"Tier 2\", \"bank reconciliation\", \"expense categories\", \"revenue recognition\", \"depreciation\", \"instant asset write-off\", \"small business pool\", \"ABN\", \"ATO reporting\", \"activity statement\", \"accrual basis\", \"cash basis\", \"general ledger\", \"how do I classify this transaction\", \"what evidence do I need\", \"capital or revenue\", \"private use apportionment\", \"fix a bookkeeping error\", \"accounting versus tax treatment\", or any question about day-to-day transaction recording, financial statement preparation, or account coding for an Australian business."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/australia-bookkeeping"
  jurisdiction: "AU"
  tax_year: "2025"
  last_updated: "2026-11-26"
---

# Australia Bookkeeping

## Australia Bookkeeping

## Section 1 -- Quick Reference

**Quick Reference**

| Field | Value |
| --- | --- |
| Country | Australia (Commonwealth of Australia) |
| Currency | Examples use AUD. Apply the functional and presentation currency rules separately. [ITAA 1997, s 960-50 and Subdivision 960-D](https://www.ato.gov.au/law/view/document?docid=PAC/19970038/960-50) |
| Financial year | 1 July – 30 June (standard); substituted accounting period available for companies |
| Accounting standards | AASB (full IFRS-based); AASB 1060 Simplified Disclosures (Tier 2); Special Purpose for non-reporting entities |
| Governing body | Australian Accounting Standards Board (AASB) |
| Tax authority | Australian Taxation Office (ATO) |
| Key legislation | Corporations Act 2001 (financial reporting Ch.2M); Income Tax Assessment Act 1936/1997; A New Tax System (GST) Act 1999 |
| GST registration threshold | $75,000 turnover ($150,000 for non-profits) |
| Small business entity threshold | Aggregated turnover < $10 million |
| BAS lodgement | Quarterly (most small businesses) or monthly ($20m+ turnover) |

## Section 2 -- Standard Chart of Accounts

Australian software (Xero, MYOB, QuickBooks) typically uses 3–4 digit codes. The structure below follows common Australian practice.

### Assets (1000–1999)

**Assets (1000–1999)**

| Code | Account | Type |
| --- | --- | --- |
| 1000 | Cash on Hand / Petty Cash | Current asset |
| 1010 | Business Bank Account | Current asset |
| 1020 | Savings Account | Current asset |
| 1030 | Term Deposits (current portion) | Current asset |
| 1050 | Undeposited Funds | Current asset |
| 1100 | Accounts Receivable (Trade Debtors) | Current asset |
| 1110 | Other Debtors | Current asset |
| 1120 | Prepayments | Current asset |
| 1150 | GST Receivable (Input Tax Credits) | Current asset |
| 1200 | Inventory / Stock on Hand | Current asset |
| 1300 | Land | Non-current asset |
| 1310 | Buildings | Non-current asset |
| 1311 | Accumulated Depreciation — Buildings | Contra asset |
| 1320 | Plant and Equipment | Non-current asset |
| 1321 | Accumulated Depreciation — Plant & Equipment | Contra asset |
| 1330 | Motor Vehicles | Non-current asset |
| 1331 | Accumulated Depreciation — Motor Vehicles | Contra asset |
| 1340 | Office Equipment | Non-current asset |
| 1341 | Accumulated Depreciation — Office Equipment | Contra asset |
| 1350 | Computer Equipment | Non-current asset |
| 1351 | Accumulated Depreciation — Computer Equipment | Contra asset |
| 1360 | Furniture and Fittings | Non-current asset |
| 1361 | Accumulated Depreciation — Furniture & Fittings | Contra asset |
| 1400 | Small Business Pool | Non-current asset |

### Liabilities (2000–2999)

**Liabilities (2000–2999)**

| Code | Account | Type |
| --- | --- | --- |
| 2000 | Accounts Payable (Trade Creditors) | Current liability |
| 2010 | Other Creditors | Current liability |
| 2020 | Accrued Expenses | Current liability |
| 2050 | GST Payable (Collected) | Current liability |
| 2060 | GST Clearing / Control | Current liability |
| 2100 | PAYG Withholding Payable | Current liability |
| 2110 | Superannuation Payable | Current liability |
| 2120 | Provision for Annual Leave | Current liability |
| 2130 | Provision for Long Service Leave | Current liability |
| 2140 | Provision for Income Tax | Current liability |
| 2200 | Credit Card | Current liability |
| 2300 | Short-Term Loan (current portion) | Current liability |
| 2400 | Long-Term Loan (non-current portion) | Non-current liability |
| 2410 | Hire Purchase Liability | Non-current liability |
| 2500 | Director's Loan Payable | Current or non-current liability, depending on repayment rights |

### Equity (3000–3999)

**Equity (3000–3999)**

| Code | Account | Type |
| --- | --- | --- |
| 3000 | Share Capital / Owner's Equity | Equity |
| 3010 | Owner's Drawings | Equity |
| 3020 | Owner's Contributions | Equity |
| 3100 | Retained Earnings | Equity |
| 3200 | Current Year Profit/Loss | Equity |
| 3300 | Reserves | Equity |

### Revenue (4000–4999)

**Revenue (4000–4999)**

| Code | Account | Type |
| --- | --- | --- |
| 4000 | Sales Revenue — Taxable (GST 10%) | Revenue |
| 4010 | Sales Revenue — GST-Free | Revenue |
| 4020 | Sales Revenue — Input Taxed | Revenue |
| 4030 | Sales Revenue — Export (GST-Free) | Revenue |
| 4100 | Service Revenue | Revenue |
| 4200 | Interest Income | Revenue |
| 4300 | Rental Income | Revenue |
| 4400 | Government Grants / Subsidies | Revenue |
| 4500 | Other Income | Revenue |
| 4900 | Discount Allowed | Contra revenue |

### Cost of Goods Sold (5000–5999)

**Cost of Goods Sold (5000–5999)**

| Code | Account | Type |
| --- | --- | --- |
| 5000 | Purchases — Trading Stock | COGS |
| 5010 | Purchases — Materials / Components | COGS |
| 5020 | Freight Inward | COGS |
| 5030 | Direct Labour | COGS |
| 5040 | Subcontractor Costs | COGS |
| 5100 | Opening Stock Adjustment | COGS |
| 5110 | Closing Stock Adjustment | COGS |
| 5200 | Import Duty and Customs | COGS |

### Operating Expenses (6000–6999)

**Operating Expenses (6000–6999)**

| Code | Account | Type |
| --- | --- | --- |
| 6000 | Rent — Business Premises | Expense |
| 6010 | Rates and Body Corporate | Expense |
| 6020 | Electricity and Gas | Expense |
| 6030 | Water | Expense |
| 6040 | Insurance — Business | Expense |
| 6050 | Repairs and Maintenance | Expense |
| 6100 | Wages and Salaries | Expense |
| 6110 | Superannuation Guarantee (12% from Jul 2025) | Expense |
| 6120 | Workers' Compensation Insurance | Expense |
| 6130 | Payroll Tax (state-based) | Expense |
| 6140 | Staff Training | Expense |
| 6200 | Advertising and Marketing | Expense |
| 6210 | Website and Hosting | Expense |
| 6220 | Printing and Stationery | Expense |
| 6230 | Postage and Delivery | Expense |
| 6300 | Motor Vehicle — Fuel | Expense |
| 6310 | Motor Vehicle — Registration and Insurance | Expense |
| 6320 | Motor Vehicle — Repairs | Expense |
| 6330 | Travel — Domestic | Expense |
| 6340 | Travel — International | Expense |
| 6350 | Meals and Entertainment (review FBT election and deductibility) | Expense |
| 6400 | Accounting and Tax Agent Fees | Expense |
| 6410 | Legal Fees | Expense |
| 6420 | Bank Charges | Expense |
| 6430 | Merchant / Payment Processing Fees | Expense |
| 6440 | Interest Expense | Expense |
| 6500 | Telephone and Internet | Expense |
| 6510 | Software Subscriptions (SaaS) | Expense |
| 6520 | Professional Subscriptions and Memberships | Expense |
| 6600 | Depreciation — Buildings | Expense |
| 6610 | Depreciation — Plant and Equipment | Expense |
| 6620 | Depreciation — Motor Vehicles | Expense |
| 6630 | Depreciation — Office/Computer Equipment | Expense |
| 6700 | Bad Debts Written Off | Expense |
| 6800 | General and Sundry Expenses | Expense |

### Other Income / Expenses (7000–7999)

**Other Income / Expenses (7000–7999)**

| Code | Account | Type |
| --- | --- | --- |
| 7000 | Gain on Sale of Assets | Other income |
| 7010 | Loss on Sale of Assets | Other expense |
| 7020 | Foreign Exchange Gain/Loss | Other income/expense |
| 7100 | Extraordinary Items | Other expense |

### Tax (8000–8999)

**Tax (8000–8999)**

| Code | Account | Type |
| --- | --- | --- |
| 8000 | Income Tax Expense | Tax |
| 8010 | Deferred Tax Liability | Tax |
| 8020 | Deferred Tax Asset | Tax |

## Section 3 -- Revenue Recognition

### Cash vs Accrual Rules

**Cash vs Accrual Rules**

| Criterion | Cash Basis (Sole Traders / Small Business) | Accruals Basis |
| --- | --- | --- |
| Eligibility | For income tax, use the method that correctly reflects income under TR 98/1; small-business status alone does not establish a receipts basis | Apply the appropriate income-tax method and separate financial-reporting requirements |
| Income recognised | Generally when income is received under the receipts method | Generally when a recoverable debt arises under the earnings method. Apply separate accounting standards for financial reporting. |
| Expenses recognised | For income tax, apply the relevant deduction and timing rule. An expense can be incurred before payment. | For accounting, recognise the expense under the applicable standard. Apply separate tax rules to the deduction. |
| Trading stock | Eligible small business entities can use s 328-285 where the reasonably estimated stock-value change is $5,000 or less | Otherwise apply the required stock adjustments; this is separate from GST cash accounting |
| Prepaid expenses | Test the 12-month rule and other exceptions under ITAA 1936 ss 82KZL and 82KZM | Apply the relevant tax apportionment and financial-reporting rules separately |

### AASB 15 Revenue from Contracts with Customers

Applies to reporting entities using Tier 1/Tier 2. Five-step model:
1. Identify contract
2. Identify performance obligations
3. Determine transaction price
4. Allocate price to obligations
5. Recognise when obligation satisfied

Tier 2 entities apply the applicable recognition and measurement requirements, including AASB 15 where relevant. Recognise revenue over time when the criteria in paragraph 35 are met. Otherwise recognise it when control transfers at a point in time.

## Section 4 -- Expense Classification

### Individual tax return categories (sole trader, P8)

**ATO Individual Tax Return Categories (Sole Trader — Business Schedule)**

| Item | Category | Nominal Codes |
| --- | --- | --- |
| I / J | Other business income, primary production / non-primary production | 4000–4500, after accounting for other applicable income labels |
| K + L − M | Opening stock plus purchases and other costs less closing stock | 5000–5200 and stock records |
| F | Contractors and commission | 5040 |
| G | Employee superannuation | 6110 |
| I | Bad debts | 6700 |
| J | Lease expenses, including qualifying plant and equipment leases | Relevant lease expense accounts |
| Q | Interest expenses within Australia | 6440 |
| M | Depreciation expenses. Also complete P10 labels A and B when simplified depreciation applies. | ATO depreciation working papers |
| N | Motor vehicle expenses | 6300–6320 |
| O | Repairs and maintenance | 6050 |
| P | All other expenses after mapping separately labelled amounts | Remaining applicable reconciled expense accounts |

Use the applicable year's ATO form. The [2026 Individual tax return](https://iorder.com.au/publication/Download.aspx?ProdID=1371-6.2026&dl=Y) and [2026 BPI schedule instructions](https://www.ato.gov.au/forms-and-instructions/business-and-professional-items-schedule-2026-instructions/instructions-to-complete-the-bpi-schedule-2026) confirm these labels for 2025–26.

### Non-Deductible Expenses (ATO)

- Entertainment (not subject to FBT election) — non-deductible portion
- Capital expenditure. Identify any specific deduction, including Division 40 for eligible depreciating assets and Division 43 for eligible capital works. Some costs are recognised through the asset’s CGT cost base.
- Private portion of mixed expenses — must be apportioned
- Fines and penalties — not deductible
- Conventional clothing is generally non-deductible. Check protective and occupation-specific clothing and qualifying uniforms, including registered non-compulsory uniforms.
- Traffic infringements — not deductible

### GST Classification for BAS

**GST Classification for BAS**

| GST Code | Description | BAS Label |
| --- | --- | --- |
| GST (10%) | Standard taxable supply | G1, 1A |
| GST-Free | Food (basic), medical, education, exports | G1 (no 1A) |
| Input Taxed | Financial supplies, residential rent | G1 (no credit) |
| BAS Excluded | Wages, drawings, loan principal, private | Not reported |
| No ABN Withholding | Generally withhold 47% if the supplier has not quoted an ABN and the total payment exceeds $75 excluding GST. Check applicable exceptions. | W4 and W5 |

## Section 5 -- Asset vs Expense Thresholds

### Instant Asset Write-Off (IAWO)

**Instant Asset Write-Off (IAWO)**  _([Tax Reform No. 2 Act 2026, schedule 2](https://www.legislation.gov.au/C2026A00071/asmade/text))_

| Period | Threshold | Eligibility |
| --- | --- | --- |
| 1 Jul 2023 – 30 Jun 2026 | < $20,000 per asset | Aggregated turnover < $10m, using simplified depreciation |
| From 1 Jul 2026 application date | Less than $20,000 per eligible asset | Enacted 26 August 2026; schedule 2 commences 1 October 2026. [Tax Reform No. 2 Act 2026, schedule 2](https://www.legislation.gov.au/C2026A00071/asmade/text) |

### Small Business Pool (Simplified Depreciation)

**Small Business Pool (Simplified Depreciation)**

| Pool | Rate | Notes |
| --- | --- | --- |
| Assets first used or installed for taxable use during the year | 15% | Taxable-purpose adjustable value; check eligibility and exclusions. [ITAA 1997, s 328-190](https://www.legislation.gov.au/C2004A05138/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_7/document_7.html) |
| Opening pool balance | 30% | Apply the statutory opening balance and adjustments. [ITAA 1997, s 328-190](https://www.legislation.gov.au/C2004A05138/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_7/document_7.html) |
| Statutory pool amount more than zero and less than $20,000 | Deduct that amount instead | Test under s 328-210 before ordinary pool depreciation. [ITAA 1997, s 328-210](https://www.legislation.gov.au/C2004A05138/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_7/document_7.html); [2025-26 threshold, ITTPA s 328-180(6)(e)](https://www.legislation.gov.au/C2004A05128/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_1/document_1.html) |

To enter simplified depreciation or claim an individual new-asset deduction, confirm the eligibility and choice conditions in Subdivision 328-D. An existing general small business pool continues under that Subdivision for the year and later years even if the entity is no longer a small business entity or does not choose it for the year. New assets first used in such a year cannot be allocated to that pool until a year when the entity is eligible and chooses the Subdivision (s 328-220). Check aggregated-turnover eligibility, the required choices for the holding and first taxable-use years, first use or installation ready for taxable use, prior claims and statutory exclusions. Test the asset's full statutory cost, after applicable GST adjustments but before private-use apportionment, against the strict less-than-$20,000 threshold. The deduction is limited to taxable use. Covered assets not individually deductible under s 328-180 generally enter the small business pool; exactly $20,000 is included. General Division 40 rules apply when simplified depreciation does not apply or an exception requires them.

For ordinary pool depreciation, use 30% of the opening pool balance and 15% of the taxable-purpose adjustable value of assets first used or installed ready for taxable use during the year; relevant later cost additions have their own 15% rule. Do not assign 15% merely because a previously used asset enters the opening pool. First check s 328-210: opening pool balance plus taxable-purpose new-asset amounts and cost additions, less relevant taxable-purpose termination values, with the statutory adjustments. If that amount is more than zero and less than $20,000, deduct it instead of ordinary pool depreciation and close the pool at zero. Test before ordinary depreciation, not against the smaller closing balance after it. Check exclusions and special rules, including assets outside Division 40, relevant primary-production assets, leases and existing pools. [ITAA 1997, ss 328-175 to 328-220](https://www.legislation.gov.au/C2004A05138/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_7/document_7.html).

For 2025-26, the temporary asset threshold and pool threshold are supported by [ITTPA 1997, s 328-180(4)(d) and (6)(e)](https://www.legislation.gov.au/C2004A05128/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_1/document_1.html); check the acquisition and first-use conditions. For later first use and pool assessments, apply the permanent threshold's specific application rules in [Tax Reform No. 2 Act 2026, schedule 2 item 15](https://www.legislation.gov.au/C2026A00071/asmade/text).

#### Small business pool boundary checks

Assume an eligible entity chose simplified depreciation for 2025-26 and the required holding year. Costs are correctly adjusted for GST, new assets were acquired and first used for taxable purposes in 2025-26, cost equals initial adjustable value and no exclusion, cap or other special rule changes the result.

With no other pool amounts, a wholly business-use asset costing $19,999 can qualify for the individual write-off. A wholly business-use asset costing exactly $20,000 enters the pool: the pre-depreciation pool amount is $20,000, which is not less than the threshold. Its 15% deduction is $3,000 and closing balance is $17,000. Do not then write off that closing balance in the same year.

```oa-check
name: Exactly 20000 remains in the ordinary small business pool
inputs:
  below_cost: 19999
  exact_cost: 20000
  taxable_use_percent: 100
  first_year_rate: 15
steps:
  - below_asset_deduction: pct(below_cost, taxable_use_percent)
  - pre_depreciation_pool: pct(exact_cost, taxable_use_percent)
  - pool_deduction: pct(pre_depreciation_pool, first_year_rate)
  - closing_pool: pre_depreciation_pool - pool_deduction
expected:
  below_asset_deduction: 19999
  pre_depreciation_pool: 20000
  pool_deduction: 3000
  closing_pool: 17000
```

For the statutory pool example, opening balance $28,500 plus 80% of a new $21,000 asset, less $29,600 taxable-purpose termination value, gives $15,700 before ordinary depreciation. It is positive and below $20,000, so the pool deduction is $15,700 and closing balance is zero. Separately, a $30,000 asset with 60% taxable use fails the individual cost test even though its taxable amount is $18,000; with no other pool amounts, that $18,000 can instead qualify for the low-pool-value deduction.

```oa-check
name: Low pool value uses the statutory amount before depreciation
inputs:
  opening_pool: 28500
  new_asset_cost: 21000
  new_asset_taxable_percent: 80
  taxable_termination_value: 29600
  mixed_asset_cost: 30000
  mixed_asset_taxable_percent: 60
steps:
  - new_taxable_amount: pct(new_asset_cost, new_asset_taxable_percent)
  - low_pool_amount: opening_pool + new_taxable_amount - taxable_termination_value
  - pool_deduction: low_pool_amount
  - closing_pool: low_pool_amount - pool_deduction
  - mixed_asset_pool_amount: pct(mixed_asset_cost, mixed_asset_taxable_percent)
expected:
  new_taxable_amount: 16800
  low_pool_amount: 15700
  pool_deduction: 15700
  closing_pool: 0
  mixed_asset_pool_amount: 18000
```

### General (Non-SB) Depreciation

**General (Non-SB) Depreciation**

| Method | Application |
| --- | --- |
| Diminishing value | Base value × (qualifying days / 365) × (applicable 150% or 200% factor / effective life) |
| Prime cost (straight-line) | Generally cost × (qualifying days / 365) × (100% / effective life), with statutory adjustments |

For general Division 40 depreciation, use 150% for assets held before 10 May 2006 and generally 200% for assets first held on or after that date. Check reacquisition, rollover and other special rules before choosing the factor. Apply the statutory base value, qualifying days divided by 365, taxable-use adjustment and decline limits. Prime cost uses its separate cost/effective-life formula, with adjustments where required. These are tax calculations, separate from accounting depreciation. [ITAA 1997, ss 40-25, 40-70, 40-72 and 40-75](https://www.legislation.gov.au/C2004A05138/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_2/document_2.html).

### Common effective lives (2025 determination, asset-specific)

**Common effective lives (2025 determination, asset-specific)**  _([Income Tax Assessment (Effective Life of Depreciating Assets) Determination 2025, Table B](https://www.legislation.gov.au/F2025L01097/asmade/text))_

The DV rates below assume the ordinary post-9 May 2006 factor. Match the asset to an applicable industry-specific Table A entry before using general Table B, and select the dated determination under s 40-95; do not reset an existing register to the latest table.

| Asset | Effective Life | DV Rate | PC Rate |
| --- | --- | --- | --- |
| Desktop computers | 4 years | 50% | 25% |
| Laptops | 2 years | 100% | 50% |
| Multifunction machines (fax, copy, print and scan functions), general Table B category | 5 years | 40% | 20% |
| Office chairs | 10 years | 20% | 10% |
| Office desks | 20 years | 10% | 5% |
| Cars, general Table B category (hire/rental/taxi categories differ) | 8 years | 25% | 12.5% |
| Air conditioning, mini split systems up to 20 kW (excluding pipes, duct work and vents) | 10 years | 20% | 10% |
| Eligible building capital works | Division 43, subject to use and construction dates | No generic diminishing-value deduction | Commonly 2.5%; verify eligibility and applicable statutory rate |

### Car Limit

- **Car cost limit for depreciation** — For 2025-26, the limit is AUD 69,674. For 2026-27, it is AUD 69,883. Only the business-use portion of the applicable limit can be depreciated. AUD

## Section 6 -- P&L Format

### Income Statement (AASB Simplified / Tier 2)

```
STATEMENT OF PROFIT OR LOSS
For the year ended 30 June 20XX
                                            $           $
Revenue                                               xxx
Cost of sales                                        (xxx)
                                                     ────
Gross profit                                          xxx

Other income                                          xxx

Expenses:
  Employee benefits expense               (xxx)
  Depreciation and amortisation           (xxx)
  Finance costs                           (xxx)
  Other expenses                          (xxx)
                                                     (xxx)
                                                     ────
Profit before income tax                              xxx
Income tax expense                                   (xxx)
                                                     ────
Profit for the year                                   xxx
                                                     ════
```

### Sole Trader — ATO Business Schedule Format

```
BUSINESS INCOME
  Gross payments subject to withholding       xxx
  All other business income                   xxx
  TOTAL BUSINESS INCOME                       xxx

BUSINESS EXPENSES
  Cost of sales                              (xxx)
  Contractor/subcontractor/commission        (xxx)
  Superannuation expenses                    (xxx)
  Bad debts                                  (xxx)
  Lease expenses within Australia            (xxx)
  Interest expenses within Australia         (xxx)
  Depreciation expenses                      (xxx)
  Motor vehicle expenses                     (xxx)
  Repairs and maintenance                    (xxx)
  All other expenses                         (xxx)
  TOTAL BUSINESS EXPENSES                    (xxx)

NET INCOME OR LOSS FROM BUSINESS              xxx
```

## Section 7 -- Balance Sheet Format

### Statement of Financial Position (Vertical — AASB Tier 2)

```
STATEMENT OF FINANCIAL POSITION
As at 30 June 20XX
                                            $           $
CURRENT ASSETS
  Cash and cash equivalents                           xxx
  Trade and other receivables                         xxx
  Inventories                                         xxx
  Other current assets                                xxx
                                                     ────
Total current assets                                  xxx

NON-CURRENT ASSETS
  Property, plant and equipment                       xxx
  Intangible assets                                   xxx
  Other non-current assets                            xxx
                                                     ────
Total non-current assets                              xxx
                                                     ────
TOTAL ASSETS                                          xxx
                                                     ════

CURRENT LIABILITIES
  Trade and other payables                            xxx
  Current tax liabilities                             xxx
  Provisions (annual leave, etc.)                     xxx
  Short-term borrowings                               xxx
                                                     ────
Total current liabilities                             xxx

NON-CURRENT LIABILITIES
  Long-term borrowings                                xxx
  Provisions (long service leave)                     xxx
                                                     ────
Total non-current liabilities                         xxx
                                                     ────
TOTAL LIABILITIES                                     xxx
                                                     ════

NET ASSETS                                            xxx
                                                     ════

EQUITY
  Issued capital                                      xxx
  Retained earnings                                   xxx
  Reserves                                            xxx
                                                     ────
TOTAL EQUITY                                          xxx
                                                     ════
```

## Section 8 -- Bank Reconciliation Patterns

### Common Australian Bank Formats

**Common Australian Bank Formats**

| Bank | Export Format | Key Fields |
| --- | --- | --- |
| Commonwealth Bank (CBA) | CSV, OFX, QIF | Date, Amount, Description, Balance |
| ANZ | CSV, OFX | Date, Description, Amount, Type |
| Westpac | CSV, OFX, QIF | Date, Narration, Debit, Credit, Balance |
| NAB | CSV, OFX | Date, Narration, Amount, Type, Balance |
| Macquarie | CSV | Date, Description, Amount, Balance |
| Bendigo Bank | CSV, OFX | Date, Description, Debit, Credit, Balance |
| Up Bank / Neobanks | CSV | Date, Description, Amount, Category |

### Common Transaction Descriptions

**Common Transaction Descriptions**

| Pattern | Likely Classification |
| --- | --- |
| DIRECT CREDIT, BPAY CREDIT | Income — customer payment |
| EFTPOS, VISA PURCHASE, DEBIT CARD | Expense — check merchant |
| DIRECT DEBIT, D/D | Regular expense (insurance, subscription, utility) |
| BPAY | Expense — bill payment (utilities, ATO, rates) |
| TRANSFER, INT TFR | Internal transfer or payment — check counterparty |
| ATM WITHDRAWAL | Drawings (sole trader) or petty cash replenishment |
| INTEREST CHARGED | Interest expense (6440) |
| INTEREST PAID | Interest income (4200) |
| ATO PAYMENT, ATO IAS, ATO BAS | Tax payment — not a P&L expense |
| PAYROLL, WAGES | Staff costs (6100) |
| SUPER STREAM, SUPER CLEARING | Superannuation (6110) |
| XERO, STRIPE, SQUARE PAYOUT | Platform payout — match to invoices |

## Section 9 -- Micro-Entity / Small Business Simplifications

### Small Business Entity Concessions (turnover < $10m)

**Small Business Entity Concessions (turnover < $10m)**

| Concession | Detail |
| --- | --- |
| Simplified depreciation | Instant write-off < $20,000; pool balance at 15%/30% |
| Simplified trading stock | No stock-take if estimate change ≤ $5,000 |
| Prepaid expenses | Test the 12-month rule and other exceptions under ITAA 1936 ss 82KZL and 82KZM |
| Simpler BAS | Generally uses GST turnover below $10 million. GST labels are G1, 1A and 1B. Check the reporting method and other BAS obligations. |
| Income tax amendment period | 2 years is common for eligible small businesses. Check 4-year categories, fraud or evasion, and eligible taxpayer-initiated amendments within 4 years under s 170. |
| Cash accounting for GST | Report GST when paid/received, not invoiced |
| PAYG instalments | Option to pay quarterly amount the ATO calculates |

### Reporting Tiers

**Reporting Tiers**

| Tier | Who | Standards | Required Statements |
| --- | --- | --- | --- |
| Tier 1 (Full AASB / IFRS) | Entities with public accountability or another Tier 1 requirement | Full recognition and disclosure | Determine requirements under AASB 1053; size alone does not force Tier 1 |
| Tier 2 (AASB 1060 Simplified Disclosures) | Eligible entities under AASB 1053 | Apply the applicable recognition and measurement rules with reduced disclosures | Complete financial statements and notes. AASB 1060 permits a combined statement of income and retained earnings in specified cases. |
| Special purpose | Assess the entity and reporting obligation | The AASB 2020-2 changes apply from periods beginning on or after 1 July 2021 to specified for-profit entities | Use australia-financial-statements-2 and current AASB/ASIC requirements |
| No general Corporations Act company-reporting obligation | Sole traders and ordinary partnerships | Check other statutory or contractual obligations | Prepare records for tax and any other applicable reporting purposes |

### Large Proprietary Thresholds (must be reporting entity)

- **Large Proprietary Thresholds** — Meet 2 of 3: Revenue ≥ $50m, assets ≥ $25m, employees ≥ 100.

## Section 10 -- Interaction with Tax Skills

### Income Tax Return

- Sole traders: business schedule in individual return (myTax or tax agent)
- Companies: Company Tax Return (form with labels mapped to financial statements)
- Tax rate: individuals at marginal rates; companies generally at 25% if they qualify as base rate entities, including aggregated turnover below $50 million and no more than 80% base rate entity passive income. The ordinary rate otherwise is 30%
- Franking: company tax paid generates franking credits for shareholder dividends
- Losses: carried forward indefinitely, subject to company loss rules, including continuity of ownership or business continuity, or applicable non-commercial loss rules for individuals

### BAS / GST Return

**BAS / GST Return**

| BAS Label | Description | CoA Mapping |
| --- | --- | --- |
| G1 | Total sales (incl. GST-free and input taxed) | 4000–4500 |
| 1A | GST on sales | 2050 |
| 1B | GST on purchases (Input Tax Credits) | 1150 |
| W1 | Total salary/wages and other payments | 6100 |
| W2 | Amounts withheld from payments (PAYG-W) | 2100 |
| T1 | PAYG instalment income | 4000–4500 |
| T2 | PAYG instalment rate under the instalment income method | ATO notice or most recent varied rate |

### Superannuation Guarantee

- Rate: 12% from 1 July 2025; 11.5% applied in 2024–25. Use the earnings definition, contribution base and deadline for the pay date. From July 2026 use the payday regime in au-super-guarantee; earlier periods retain the quarterly regime. [ATO super guarantee rates](https://www.ato.gov.au/tax-rates-and-codes/key-superannuation-rates-and-thresholds/super-guarantee).
- Due for 2025–26: quarterly deadlines. Use the separately cited payday rules for earnings paid from 1 July 2026.
- Nominal: 6110 (expense) / 2110 (payable)
- SG Charge for quarters before 1 July 2026: non-deductible. Apply the separate redesigned rules to later earnings.

### Fringe Benefits Tax (FBT)

- FBT year: 1 April – 31 March
- Rate: 47% (top marginal + Medicare levy)
- Common items: car fringe benefit, entertainment, loan fringe benefit
- Meals/entertainment: establish whether an available 50/50 valuation election was made and its scope before applying it. Otherwise use the applicable actual-benefit and deduction rules. Do not default every meal to a 50% deduction. [ATO FBT entertainment](https://www.ato.gov.au/law/view/document?docid=SAV/FBTGEMP/00001).

## Section 11 -- Classification, Evidence and Corrections

### 11.1 The classification decision

Every transaction needs four decisions, not one. Answer them in this order, because a later answer can change an earlier one.

1. **Is it a business transaction at all?** Owner drawings, private spending on a business card and internal transfers between the entity's own accounts are not income or expenses. Code them to equity or to the relevant balance sheet account.
2. **Revenue or capital?** A cost that acquires, upgrades or extends the life of an asset is capital. A cost that restores it to its prior condition is a repair. See Section 5 for the thresholds and `au-rental-property.md` for the repairs and improvements tests.
3. **Which account?** Use the chart of accounts in Section 2. Consistency between periods matters more than finding a perfect label; a category that changes each year destroys comparatives.
4. **Which GST code?** Only after the first three. See the table in Section 4. A transaction coded to the wrong account often carries the wrong GST code with it.

**Private use.** Where an expense serves both business and private purposes, record the full amount and apportion, rather than guessing a net figure. The apportionment basis must be documented and consistent: a logbook for a vehicle, a floor area or hours record for a home office, an itemised bill for a phone. A percentage with no supporting method fails on review.

**Unknown transactions.** Post to a clearing or suspense account and list them for the client. Never guess a classification to close a period. An unresolved suspense balance at period end means the BAS and the accounts are both unreliable. See `au-bas-preparation.md` Section 4.

### 11.2 Evidence to hold

**Evidence to hold**

| Transaction | Evidence required |
| --- | --- |
| Sale | Invoice or point-of-sale record. Provide a tax invoice within 28 days of a request for a taxable sale over $82.50 including GST, subject to the invoicing rules |
| Purchase where a GST credit is claimed | A valid tax invoice, unless the acquisition is $82.50 including GST or less |
| Purchase with no GST credit | Sufficient record to show the expense was incurred and its purpose |
| Asset acquisition | Invoice, plus the date first used or installed ready for use |
| Asset disposal | Sale document, plus the written down value and any balancing adjustment |
| Vehicle expenses | Logbook for a continuous 12-week period, valid five years, plus odometer readings, or kilometre records for the cents per kilometre method |
| Home office | Hours record and evidence that the expenses were incurred |
| Payroll | Payroll register, timesheets, the employment record and STP submissions |
| Adjustment to a sale or purchase | Adjustment note or credit note |
| Bad debt written off | The board minute or file note recording the write-off and its date |

For most business tax records, keep them for 5 years from the later of preparing or obtaining the record and completing the relevant transaction or act. Check longer retention for CGT assets or carried-forward losses and other statutory exceptions. Companies also generally retain financial records for 7 years after completing the relevant transactions.

### 11.3 Reconciliation as a control, not a chore

A reconciliation is what makes the ledger evidence rather than assertion. At minimum, each period:

- Every bank, credit card and loan account reconciled to the statement.
- GST collected and GST paid control accounts agreed to the transaction listing.
- PAYG withholding payable agreed to the payroll register less amounts remitted.
- Accounts receivable and accounts payable subledgers agreed to their control accounts.
- Inventory agreed to a count or a supported roll-forward.
- Loan accounts agreed to the lender statement, with interest and principal split correctly.
- Clearing and suspense accounts at nil or fully explained.

### 11.4 Accounting treatment is not tax treatment

The ledger produces the financial statements. The tax return starts from those statements and then adjusts. Recording the tax answer in the ledger destroys the financial statements; recording only the accounting answer and forgetting the adjustment understates or overstates tax. Keep both, and keep the reconciliation between them.

**Accounting treatment vs tax treatment**

| Item | Accounting treatment | Tax treatment |
| --- | --- | --- |
| Depreciation | Useful life and residual value under AASB 116 | Effective life under Division 40, the small business pool, or the instant asset write-off |
| Buildings and structural improvements | Cost or revaluation model under AASB 116, with depreciation and impairment where required under either model | Division 43 capital works at a fixed rate, and the deduction reduces the CGT cost base |
| Employee leave provisions | Recognised when the obligation arises | Deductible when the leave is paid |
| Doubtful debts allowance | An impairment estimate | Not deductible. An actual write-off may be deductible if the amount was previously assessable or the debt arose from money lent in the ordinary course of a money-lending business |
| Entertainment | An expense in the profit and loss | Commonly non-deductible, and may instead be a fringe benefit |
| Fines and penalties | An expense | Not deductible |
| General interest charge on a tax debt | An expense | Not deductible for income years starting on or after 1 July 2025. Apply the start date of the relevant income year for a substituted accounting period. |
| Revenue | AASB 15 performance obligations | Derived when earned or received, depending on the accounting basis and the taxpayer |
| Prepayments | An asset, expensed over the period | Prepayment rules can spread the deduction, with a 12-month exception for some taxpayers |
| Borrowing costs | AASB 123 | Qualifying amounts over $100 are generally deductible over the shorter of 5 years and the loan term, with statutory apportionment. Qualifying amounts of $100 or less can be deducted immediately |
| Unrealised foreign exchange movements | Revalued at reporting date | Taxed on a realisation event under Division 775 |
| Leases | Right-of-use asset and lease liability under AASB 16 | Depends on whether the arrangement is a lease or a hire purchase for tax |

Choosing the cost model does not remove depreciation: allocate the depreciable amount over the asset's useful life. Account for land separately from buildings.
[AASB 116 paras 29–31, 50, 58](https://standards.aasb.gov.au/aasb-116-dec-2022#measurement_after_recognition)

Record permanent and temporary differences in a tax reconciliation working paper. A company also needs deferred tax balances where it reports under the full recognition requirements.

### 11.5 Correcting an error

Where the error is found matters more than how large it is.

**Correcting an error**

| Where the error is | What to do |
| --- | --- |
| In the current open period, nothing lodged | Fix the transaction. No further action |
| In a closed period, but no BAS or return lodged | Post a dated correcting journal with a narration explaining it. Do not backdate into a locked period without a record |
| In a lodged BAS, GST affected | Apply the GST error correction rules. See `au-bas-preparation.md` Section 7 |
| In a lodged BAS, PAYG withholding affected | Correct through the PAYG withholding correction process, and check whether STP needs updating |
| In a lodged income tax return | Request an amendment. See `au-lodgment-deadlines-penalties.md` Section 10 |
| Circumstances changed after correct reporting | This is an adjustment, not an error. Record it in the current period |

**Never fix a lodged period by silently re-opening it.** The accounts must continue to agree with what was lodged, or to a documented correction of it. An unexplained change to a locked period is the difference between a correction and a misstatement.

### 11.6 Common bookkeeping errors

- Coding a transaction by the payee name rather than by what was supplied. The same supplier can produce taxable, GST-free and input taxed transactions.
- Claiming a GST credit on wages, superannuation, bank fees, most government charges or stamp duty.
- Coding a director loan drawing to wages, or a wage to a drawing.
- Capitalising a repair, or expensing an improvement.
- Recording a net amount for a transaction that had both a gross figure and a deduction, which hides the deduction from both the accounts and the BAS.
- Leaving a suspense balance and lodging anyway.
- Changing the chart of accounts mid-year without restating comparatives.
- Recording the tax depreciation figure in the ledger and calling it the accounting figure.
- Treating an impairment allowance as a deductible bad debt.
- Reconciling the bank but not the GST or PAYG withholding control accounts.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, CA, registered tax agent, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

> Contributed by Ryan Duguid.

> Contributed by Ryan Duguid.

> Contributed by Ryan Duguid.

> Contributed by Ryan Duguid.

## Sources

Read 2026-11-12 for the depreciation correction:

- [ITAA 1997, ss 40-25, 40-70, 40-72, 40-75 and 40-95](https://www.legislation.gov.au/C2004A05138/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_2/document_2.html): eligibility, date-specific factors, formulas and effective-life selection. Selected sections of retained current compilation 268 read 2026-11-12.
- [Income Tax Assessment (Effective Life of Depreciating Assets) Determination 2025, Schedule 2](https://www.legislation.gov.au/F2025L01097/asmade/text): asset-specific Table A and Table B lives; select the applicable dated determination. Selected Table A/Table B categories read 2026-11-12.

- [ITAA 1997, ss 328-175, 328-180, 328-185, 328-190, 328-210 and 328-220](https://www.legislation.gov.au/C2004A05138/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_7/document_7.html) -- read 2026-11-12 for selected simplified-depreciation eligibility, cost, allocation, rates, low-pool-value and continuing-pool rules.
- [ITTPA 1997, s 328-180(4)(d) and (6)(e)](https://www.legislation.gov.au/C2004A05128/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_1/document_1.html) -- read 2026-11-12 for the temporary 2025-26 asset and pool thresholds.
- [Tax Reform No. 2 Act 2026, schedule 2 item 15](https://www.legislation.gov.au/C2026A00071/asmade/text) -- read 2026-11-12 for the permanent threshold application from July 2026.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-26. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `australia-bookkeeping` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/australia-bookkeeping. If neither is available, confirm every figure against the official source pages cited above before relying on it.
