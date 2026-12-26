---
name: stripe-integration
description: "Reconcile supplied Stripe payouts to the ledger without double-counting sales. Check existing postings and queued imports first, validate the actual exports, reconcile clearing and bank balances, and prepare journals for approval. Includes a complete automatic-payout example and retained failed data; historical fees and a live integration are not certified."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/stripe-integration"
  jurisdiction: "GLOBAL"
  tax_year: "2026"
  last_updated: "2026-12-11"
---

# Stripe balance, payout and invoice reconciliation v2.2

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

## Scope

Apply this method to the client's supplied files and supporting documents. It prepares a reconciled workpaper and proposed import/postings; it does not operate a live integration or certify a destination schema. The original source review is dated 2026-11-14; the bounded Stripe documentation read and payout example below are dated 2026-12-07. Country tax positions remain with their own current skills.

## Ask the client first

1. Which entity owns the account, which country and reporting period apply, and what accounting framework, cash/accrual basis and functional currency are used?
2. Which product, region, account, export/report variant and file-generation date produced the supplied data? Obtain the actual headers or authenticated mapping, all pages/files, account identifiers and opening/closing statements.
3. Does this file describe orders, invoices, authorisations, settled balance activity, payouts, a general ledger or a trial balance? Which invoices, credit notes, payments, fees and transfers are already posted, and which connector, bank-feed or manual imports are queued or approved but not yet posted?
4. What are the actual delimiter, encoding, header status, date order, timezone, decimal separator, units and signed-amount conventions? For an ambiguous date or missing currency, stop before import.
5. Which invoices, contracts, refunds, reserve movements, tax reports and supplier fee documents support the transactions? Who is principal, agent or merchant of record for each specified supply?
6. Is the ledger read-only? Who will approve the proposed import or postings and confirm the result? No live write access is assumed.

## The method, step by step

1. **Keep the evidence.** Preserve original bytes and record file identity, owner/account, report type, currency, covered dates and row count. Parse CSV/TSV with a real delimiter/quote-aware parser, not a split on commas. Preserve leading-zero identifiers, quoted narratives and original timestamps. Validate field count on every row. Treat spreadsheet formatting, headings, blank/footer/summary rows and BOMs explicitly; never remove a first data row merely because the old map expected a header. The historical inventory below is a starting question, not a certified current schema.
2. **Define the record grain.** Distinguish order, line item, invoice, payment, fee, balance event and payout. Use a stable source ID plus account, event kind and relevant line/currency identity. A repeated order ID can represent legitimate lines; a payment and its invoice are two records of one commercial event. Keep the mapping and a rejected-row report. Do not deduplicate by date/amount alone or silently discard unknown event codes.
3. **Test signs and units against evidence.** Recompute the supplied gross/fee/net relationship for every row where those fields exist. A signed deduction may be added; a positive charge may be subtracted. Do not force a platform-wide formula on contradictory data. Establish major/minor units from the actual report or supplied schema, including currencies that do not use two decimal places. Reject a conversion based only on an assumed divide-by-100 rule.
4. **Reconcile each account and currency.** Start from a supported opening balance, add signed balance movements and compare to the closing statement. Prove row-by-row balances where supplied. Include refunds, reversed payments, disputes, reserves, releases, fees, adjustments and transfers according to their actual balance impact and reporting cutoff. An authorisation without movement is different from a posted reversal. A pending label alone is not proof of either outcome. Holds and releases can fall in different periods; keep unmatched reserves on a balance-sheet control.
5. **Match settlement to the bank.** Group by supported payout/settlement references, currency and completed movement; reconcile settlement components, fees, retained amounts, negative settlements and timing differences. A bank deposit is a transfer from a clearing account, not another sale. Do not assume every intervening row between payouts belongs to the next deposit. Record opening/closing unsettled funds; obtain missing statements instead of inserting a balancing sale. Reconcile a card-funded negative settlement to the funding account.
6. **Prepare the commercial accounting.** Before drafting any journal, inventory the existing ledger, connector and bank-feed records, queued imports and approved-but-unposted batches. Match their account, currency, source/event IDs and amounts to the supplied records; distinguish posted, queued, rejected and absent events. An already correctly posted invoice, receipt, fee, refund or transfer receives matching/clearing, not another cash, expense or revenue journal. A queued event must have one authorised posting owner before a new proposal is made. Create a journal only for an unrecorded event or an evidenced necessary adjustment. If coverage cannot be established, hold that event. Link the invoice/order/bill and payment, preserving tax and shipping detail and separately identifying amounts that may be collected for others. **Conditional recognition method:** establish the actual qualifying contract, performance, distinct promises (benefit and separate identification), control and approved policy under the applicable AASB 15 compilation first. Assess shipping consideration and third-party collections separately. Test control before each specified supply: principal gross versus agent arranging-fee treatment is contract-specific; momentary title is insufficient. Fulfilment, inventory and pricing indicators are non-exclusive. Preserve receivable/contract-asset/liability distinctions; reassess transferred rights/obligations and respect the government-department administered-item exception. Record the actual entity, period, framework, contract/invoice references, promised goods or services, shipping responsibility and who collects each amount for whom. Gross cash and a net payout do not decide those questions. Keep the approved analysis beside the source-to-journal map and state which document supports each proposed account. If actual performance, contractual role, framework applicability or an operative special-case condition is missing, preserve the full item and hold the affected posting. Do not invent a date or classification or treat an approved policy as proof that its factual conditions occurred. This financial-reporting assessment does not replace local tax law. [AASB 15](https://standards.aasb.gov.au/sites/default/files/2026-11/AASB15_12-14_COMPdec22_07-26.pdf).
7. **Apply the owning country's tax method.** Currency, marketplace suffix, email, billing country or a configured software tax code alone does not establish tax jurisdiction, business status, nexus or recoverability. Read the actual supply, establishment, customer, product, destination and registrations; link the official rule used. A payment-only file may lack the tax breakdown. For a UK sole trader or individual partner who may be required by a TMA 1970 section 8, 8A or 12AA notice to deliver a return, keep records necessary for a correct and complete return; a notice need not already have been served. For the trade, profession or business, record receipts and expenditure AND what they relate to; record goods sales and purchases where the trade deals in goods. HMRC's evidence examples include receipts, invoices and bank statements; traditional accounting also tracks unpaid receivables/payables. **Records boundary:** retention periods, digital-record requirements, supporting-document exceptions and full statutory compliance are not established here. For business bank/overdraft/credit-card charges distinguish the expense from loan/overdraft/finance principal repayments, which HMRC excludes. The trade-purpose restriction and identifiable business part of mixed expenses under ITTOIA 2005 section 34 still apply; a processor label does not award a deduction. [HMRC records](https://www.gov.uk/self-employed-records/what-records-to-keep); [financial charges](https://www.gov.uk/expenses-if-youre-self-employed/legal-financial); [TMA 12B](https://www.legislation.gov.uk/ukpga/1970/9/section/12B); [ITTOIA 34](https://www.legislation.gov.uk/ukpga/2005/5/section/34).
8. **Handle foreign currency without losing either leg.** Keep original, settlement and functional-currency amounts and rate directions. Pair own-account conversion/transfer legs using documented IDs and accounts, not timestamp proximity alone. Transfer principal is not a sale; keep separately evidenced charges identifiable. Under the cited AASB 121 compilation (annual periods beginning in 2025 or 2026), initial recognition uses spot at the transaction's first qualifying recognition date. An average must approximate actual rates and is inappropriate during significant fluctuations. Monetary balances use closing rates; historical-cost and fair-value nonmonetary items use transaction-date and valuation-date rates respectively. Monetary settlement/remeasurement differences normally enter period profit/loss; respect hedge/net-investment exceptions and follow the underlying OCI/profit-loss classification for nonmonetary items. **Special-case hold:** nonexchangeability, multiple-rate selection and another IFRS-equivalent framework need their own operative analysis before applying those treatments. Tax translation needs its proven country method. [AASB 121 paragraphs 21-23,27-32](https://standards.aasb.gov.au/sites/default/files/2025-03/AASB121_08-15_COMPoct23_01-25.pdf).
9. **Deliver a controlled proposal.** Output a source-to-journal map, reconciliations by currency/account, unique IDs, proposed accounts/tax codes, debit/credit totals, outstanding differences and approvals required. For a read-only ledger, provide an import file or list of postings for a human to approve. Retain a manifest of approved/imported IDs and amounts and carry forward the pre-journal inventory from step 6. **Immediately before any approved execution**, refresh actual ledger, connector, bank-feed and queue coverage for every proposed event ID. If another process or backfill has started since the snapshot, stop until posting ownership is resolved. After a partial import failure, establish which IDs actually posted, remain queued, failed or are absent; reconcile those results, update the manifest and propose only genuinely missing entries. Do not restart the entire batch from an old manifest. Then compare actual ledger counts and balances to the approved proposal. Never describe a draft as posted or change live bank-feed rules as part of reading a file.

## Country and framework boundaries

- **United Kingdom.** The conditional TMA 12B common-core records method, HMRC evidence inventory and sole-trader/individual-partner charge versus principal distinction above are usable within their stated population and purpose limits. Records retention, digital requirements, supporting-document exceptions and full compliance remain outside the established method. VAT on the platform's service and the client's sale remain separate questions. The overseas-service topics include actual belonging, establishment, exemption, input entitlement, unregistered-recipient registration consequences and possible non-neutrality for a partly exempt buyer under Notice 741A sections 3-6. The bounded ordinary screening below is supported, conditional on the actual supply, contract, parties and period. Complete the applicable registration, exemption, evidence and attribution gateways before selecting a tax treatment. If a necessary fact or an operative special-case condition remains unproved, keep the affected result non-usable and obtain the current owning-country method; do not infer reverse-charge neutrality from a matched payout. [Notice 741A](https://www.gov.uk/guidance/vat-place-of-supply-of-services-notice-741a).
- **Australia or another entity using an IFRS-equivalent policy.** Apply the conditional AASB 15 method above only after establishing its actual inputs. The bounded ordinary AASB 121 method is supported for the cited compilation and stated conditions; do not extend it to another framework or the held special cases without its own operative analysis. Confirm the entity's framework and effective compilation for its period. These references do not set every country's income-tax deduction or VAT/GST result.
- **EU, US, Canada and other tax jurisdictions.** Load the current country/subnational sales-tax, income-tax and reporting methods. No global tax rate, marketplace exemption, information-reporting threshold or customer-location conclusion is certified from this export. EU consolidated VAT/DAC7 law was not readable during the current EUR-Lex outage; those obligations remain with the owning country method, not an inferred universal platform rule.


### UK overseas-service screening

- **Establish the actual parties and supply first.** For the section 7A relevant-business-person test, establish business activity and that the service is not received wholly privately; a VAT number alone is insufficient. Apply section 9's establishment hierarchy and the establishment most directly concerned with the supply. Test the applicable Schedule 4A and section 57A qualifications before choosing a general place-of-supply branch. Distinguish section 47's own-name goods, ordinary-services and electronic/telecom branches; do not infer agency from a net payout. An unproved free-zone or other special-rule condition keeps that result non-usable. [VATA 7A](https://www.legislation.gov.uk/ukpga/1994/23/section/7A), [9](https://www.legislation.gov.uk/ukpga/1994/23/section/9), [47](https://www.legislation.gov.uk/ukpga/1994/23/section/47), [57A](https://www.legislation.gov.uk/ukpga/1994/23/section/57A), [Schedule 4A](https://www.legislation.gov.uk/ukpga/1994/23/schedule/4A).
- **Screen the reverse charge and exemption separately.** Section 8 requires an overseas supplier, a relevant UK business recipient and a UK place of supply; a Part 1 or 2 Schedule 4A service additionally requires a registered recipient. Respect the section 8(4A) exclusion for Part 2 Schedule 9 descriptions not specified in Part 3. For a possible Group 5 financial service, test the actual service: item 1 excludes merely preparatory transaction services; item 5 has its own bringing-together, financial-service, intermediary-capacity and marketing/information exclusions. Note 4 requires the payment-card operator, operation and accepting-merchant population. Provider or fee labels establish none of these. Part 3's read descriptions concern private-school education/training and related board/lodging, not automatic financial exemption. This is screening, not an exemption award. [VATA 8](https://www.legislation.gov.uk/ukpga/1994/23/section/8), [Schedule 9, Group 5 and Part 3](https://www.legislation.gov.uk/ukpga/1994/23/schedule/9).
- **Check unregistered-recipient consequences.** Qualifying overseas B2B general-rule services enter the recipient's registration-turnover test; being unregistered is not a blanket exclusion. Apply the actual registration population, rolling/forward tests and qualifications rather than selecting a registration date from a payout. No registration threshold or client liability is determined here. [Notice 741A section 5.7](https://www.gov.uk/guidance/vat-place-of-supply-of-services-notice-741a), [Schedule 1 paragraph 1](https://www.legislation.gov.uk/ukpga/1994/23/schedule/1/paragraph/1).
- **Establish claim timing and evidence.** Regulation 29 ordinarily places a claim in the chargeable period or, if the required document is not then held, the first period it is held, subject to Commissioner allowance/direction and paragraphs (1A)/(1B). Those paragraphs constrain allowances by the four-year limit measured from the first qualifying return's due date, and bar the stated first-return due dates on or before 31 March 2006. Section 8 claims require the supplier's relative invoice; ordinary taxable-supplier claims instead use the regulation 13 document. This Guide does not certify its particulars or accept an export as an invoice. Alternative evidence needs the stated Commissioner direction. Estimation needs Commissioner satisfaction, exact next-period accounting, or the qualified next-but-one route where due diligence still cannot establish the exact amount. Never claim the same input tax twice. [Regulation 29](https://www.legislation.gov.uk/uksi/1995/2518/regulation/29).
- **Keep output and allowable recovery distinct.** Section 8's deemed output does not establish input allowance. Apply the business-use/apportionment, allowable-credit and attribution gateways in sections 24–26. Regulation 101 is provisional: subject to its qualifications, attribute exclusive taxable-use input to taxable supplies, but not exclusively exempt/other non-taxable-use input under ordinary paragraph 2(c). Residual attribution follows the applicable paragraphs 2(d)–(g), including preceding-longer-period and permitted use-based/consistent-period alternatives. Apply paragraph 3's ratio exclusions, paragraphs 4/5's rounding and paragraph 8's use-based Group 5 item 1/6 branch. It is not a universal turnover fraction or final annual recovery rate. Regulation 101 is subject to 102, 103A, 105A and 106ZA; its paragraph 2 also preserves paragraph 8 and 107(1)(g)(ii), and paragraph 7 includes regulation 103 descriptions. Those unread special/longer-period/annual-adjustment dependencies, actual invoice compliance and tax-point rules need their own operative support before deciding an affected amount or date. A partly exempt buyer's reverse charge need not be neutral. [VATA 24](https://www.legislation.gov.uk/ukpga/1994/23/section/24), [25](https://www.legislation.gov.uk/ukpga/1994/23/section/25), [26](https://www.legislation.gov.uk/ukpga/1994/23/section/26), [Regulation 101](https://www.legislation.gov.uk/uksi/1995/2518/regulation/101).


## When to refuse or refer

- Unknown owner, incomplete date range, missing currency, inconsistent field count, duplicate identity, ambiguous locale/units or a reconciliation difference: hold the import and identify the missing evidence. Never manufacture an opening balance or fee to make it fit.
- Do not filter away real money movements merely because their narrative says refund, reversal or conversion. Do not post transfers, loan principal, payroll liabilities or tax payments as new sales/ordinary expenses based solely on sign.
- Unsupported legal tax treatment, principal-agent contract, stock reimbursement, gift-card breakage or regulatory status: preserve the item and hand it to the relevant accounting/country method. Processor legal status and deposit protection depend on the actual entity and product.
- The current vendor read supports only the automatic-payout report and reconciliation distinctions described below. Exact live API implementation, destination import rules, software plan capabilities, pricing, fee-return policies and default codes remain unverified. This method is not certification of a working live connection.

### Stripe-specific controls

Keep balance-activity and itemised-payout jobs separate, plus invoice/receipt/API evidence. Match balance transaction IDs, source IDs, invoice IDs and payout IDs using the actual file. Connected-account transfers, application fees, reserve funds, uncaptured reversals, top-ups, dispute reversals and issuing holds need distinct mapping; a recurring invoice and a one-time charge cannot be classified from `charge` alone. Preserve created, available and arrival dates without imposing an unverified T+2/T+7 settlement rule. A settlement date does not replace accrual recognition.

The old assertion that every fee is positive conflicts with its own dispute row. The retained example is not importable as a reconciled payout. It also does not establish output VAT, customer business status or the current platform fee invoice's VAT treatment. A customer name/email or the payment currency cannot supply those facts. Normalise currency-case only in a derived field and retain the original. API and CSV units require separate supplied mappings; do not assume both use cents or both major units.

## Current Stripe report scope: read 7 December 2026

Stripe distinguishes automatic payouts from manual payouts whose component transactions it cannot identify. A payout object alone does not list its components; use the correct owning account and supported transaction/payout relationship, retaining every page. For connected accounts, do not mix platform and connected-account activity. [Stripe payout reconciliation](https://docs.stripe.com/payouts/reconciliation).

The Payout reconciliation report covers automatic payouts; manual and instant payouts require transaction-history reconciliation. Request its Itemized download for the correct account, currency and period. Its window follows the payout's effect on the Stripe balance, not expected bank arrival. In this report, automatic_payout_id supplies batch membership, balance_transaction_id identifies the movement, source_id its underlying object and invoice_id a linked Billing invoice where applicable. Gross/fee/net are in major units of the row's currency. automatic_payout_effective_at means balance effect, not bank receipt: the historical bank-arrival definition below is wrong. If withheld_tax is present, it is already within fee; do not deduct it again. [Stripe report documentation](https://docs.stripe.com/reports/payout-reconciliation.md).

These are bounded current meanings, not a guarantee of every historical column, default export option or destination mapping. Inspect the supplied header/options and prove completeness. No live account, API call or connector is operated by this method.

## Worked case: retained failure

The seven-row historical fixture has six non-payout net movements totalling USD 2,354.82, against a USD 2,831.82 payout. The USD 477 gap and USD 30 signed-fee formula contradiction must stop posting; they are not extra revenue or an invented fee.

```oa-check
name: Stripe balance, payout and invoice reconciliation
inputs:
  gross: -150
  fee: -15
  reported_net: -165
  activity_net: 2354.82
  payout: 2831.82
steps:
  - formula_net: gross - fee
  - fee_formula_gap: reported_net - formula_net
  - payout_gap: payout - activity_net
expected:
  formula_net: -135
  fee_formula_gap: -30
  payout_gap: 477
```

## Worked case: complete supplied-export reconciliation

This separate hypothetical example does not repair the failed fixture. All amounts are USD major units, with no tax or FX in this illustration. The entity's approved accrual records and mapping are supplied facts, not a new tax or recognition policy. It owns one Stripe account with automatic payouts. The normalised workpaper below is an analyst's mapping of supplied exports, not a claimed native CSV/API schema or current fee schedule.

**Inventory before journals.** Opening bank and equity are 5,000; Stripe clearing and payout-in-transit are zero. Within the illustrated period, invoices A 1,000, B 600 and C 200 were already posted to receivables/revenue. An approved credit note of 100 was already posted to sales returns/refund payable; it does not reduce the three invoices' receivables in this example. The ledger, connector, bank feed, earlier-import manifest and queue inventory show no posted or pending collection, fee, refund settlement, payout or bank receipt for the following event IDs. Thus those events, and only those events, need proposed journals. If the actual inventory instead finds any already posted, match it; if queued, resolve ownership before proposing another entry. Do not book the invoices or credit note again.

**Supplied records and independent controls.** All four balance events occurred by 30 September 2026. The supplied itemised report assigns A, B and refund R to automatic payout P1; C is explicitly unsettled, not P1. A separate payout record shows a 1,456 reduction in the Stripe balance on 30 September. The provider closing statement independently reports 195. The bank statement shows no receipt at 30 September, then one P1-matched receipt of 1,456 on 1 October and closing bank 6,456, with no other bank movements. These dates are case facts, not a settlement-speed promise.

| Mapped balance event / source | Gross | Fee deduction | Supplied net | Supplied payout membership |
|---|---:|---:|---:|---|
| A / invoice A collection | 1,000 | 27 | 973 | P1 |
| B / invoice B collection | 600 | 17 | 583 | P1 |
| R / credit-note refund settlement | -100 | 0 | -100 | P1 |
| C / invoice C collection | 200 | 5 | 195 | Unsettled; not P1 |
| All non-payout activity | 1,700 | 49 | 1,651 | P1 components 1,456; unsettled 195 |

Recompute each row as gross less the supplied fee deduction. P1 is 973 + 583 - 100 = 1,456; adding C to P1 would overstate the batch by 195. Provider balance is 0 + 1,651 - 1,456 = 195. Include the payout once as an outflow in the balance rollforward; do not treat it as another fee or subtract it again from the already grouped component net.

**Proposed journals.** Account names below are the approved example mapping. Retain the source/event IDs and the link from each fee to its collection; a combined presentation of the three fee lines must not lose that allocation. Payout-in-transit is the example's stipulated control for the gap between provider outflow and evidenced bank receipt; it does not prescribe a universal reporting classification.

| Event / date | Debit | Credit | Amount (USD, case fact) | Existing record matched |
|---|---|---|---:|---|
| A collection / by 30 September | Stripe clearing | Accounts receivable | 1,000 | Invoice A; no new revenue |
| A fee / by 30 September | Processing fees | Stripe clearing | 27 | A fee component |
| B collection / by 30 September | Stripe clearing | Accounts receivable | 600 | Invoice B; no new revenue |
| B fee / by 30 September | Processing fees | Stripe clearing | 17 | B fee component |
| R refund / by 30 September | Refund payable | Stripe clearing | 100 | Credit note; no second sales return |
| C collection / by 30 September | Stripe clearing | Accounts receivable | 200 | Invoice C; no new revenue |
| C fee / by 30 September | Processing fees | Stripe clearing | 5 | C fee component |
| P1 provider outflow / 30 September | Payout-in-transit | Stripe clearing | 1,456 | Separate payout record |
| P1 bank receipt / 1 October | Bank | Payout-in-transit | 1,456 | Bank line matched to P1; no new sale |

**Cutoff and completion.** At 30 September, bank remains 5,000, Stripe clearing is 195 and transit is 1,456: assets total 6,651. On 1 October, bank is 6,456, clearing is 195 and transit is zero: the same total 6,651. Receivables and refund payable are zero. Already recognised net revenue 1,700 less processing fees 49 gives profit 1,651; opening equity 5,000 plus that profit equals the assets. The bank line clears transit; it does not add another 1,456 of income. If a connector already created the correct receipt or transfer, match the bank line to that entry rather than creating the journal again.

The approval packet contains the four-event source map, fee allocations, P1 membership, provider and bank statement ties, cutoff bridge, existing-record/queue inventory and proposed-journal IDs. Obtain approval, then compare actual imported IDs, ledger balances and cleared bank lines with that packet. Stop for a mismatch, missing page, returned payout or unresolved ownership; do not add a balancing sale. No posting is claimed merely because this workpaper reconciles.

```oa-check
name: Stripe automatic payout supplied-export rollforward
inputs:
  a_gross: 1000
  a_fee: 27
  a_reported_net: 973
  b_gross: 600
  b_fee: 17
  b_reported_net: 583
  refund_gross: -100
  refund_fee: 0
  refund_reported_net: -100
  c_gross: 200
  c_fee: 5
  c_reported_net: 195
  opening_clearing: 0
  payout_record: 1456
  provider_statement_closing: 195
  opening_bank: 5000
  bank_receipt: 1456
  bank_statement_closing: 6456
  already_posted_invoices: 1800
  already_posted_sales_return: 100
  already_posted_refund_payable: 100
steps:
  - a_net: a_gross - a_fee
  - a_row_gap: a_net - a_reported_net
  - b_net: b_gross - b_fee
  - b_row_gap: b_net - b_reported_net
  - refund_net: refund_gross - refund_fee
  - refund_row_gap: refund_net - refund_reported_net
  - c_net: c_gross - c_fee
  - c_row_gap: c_net - c_reported_net
  - payout_components: a_net + b_net + refund_net
  - payout_gap: payout_components - payout_record
  - activity_net: payout_components + c_net
  - closing_clearing: opening_clearing + activity_net - payout_record
  - clearing_gap: closing_clearing - provider_statement_closing
  - closing_bank: opening_bank + bank_receipt
  - bank_gap: closing_bank - bank_statement_closing
  - total_fees: a_fee + b_fee + refund_fee + c_fee
  - receivables_closing: already_posted_invoices - a_gross - b_gross - c_gross
  - refund_payable_closing: already_posted_refund_payable + refund_gross
  - net_revenue: already_posted_invoices - already_posted_sales_return
  - profit: net_revenue - total_fees
  - closing_assets: closing_bank + closing_clearing
  - equity_check: closing_assets - opening_bank - profit
expected:
  a_net: 973
  a_row_gap: 0
  b_net: 583
  b_row_gap: 0
  refund_net: -100
  refund_row_gap: 0
  c_net: 195
  c_row_gap: 0
  payout_components: 1456
  payout_gap: 0
  activity_net: 1651
  closing_clearing: 195
  clearing_gap: 0
  closing_bank: 6456
  bank_gap: 0
  total_fees: 49
  receivables_closing: 0
  refund_payable_closing: 0
  net_revenue: 1700
  profit: 1651
  closing_assets: 6651
  equity_check: 0
```

```oa-check
name: Stripe payout cutoff and duplicate-entry diagnostics
inputs:
  opening_bank: 5000
  provider_statement_closing: 195
  provider_outflow: 1456
  bank_receipt: 1456
  bank_statement_closing: 6456
  existing_net_revenue: 1700
  supplied_fees: 49
  wrong_extra_receipt: 1456
  wrong_extra_sales: 1456
steps:
  - cutoff_transit: provider_outflow
  - cutoff_assets: opening_bank + provider_statement_closing + cutoff_transit
  - after_receipt_transit: cutoff_transit - bank_receipt
  - after_receipt_bank: opening_bank + bank_receipt
  - after_receipt_assets: after_receipt_bank + provider_statement_closing + after_receipt_transit
  - cutoff_asset_gap: after_receipt_assets - cutoff_assets
  - reconciled_profit: existing_net_revenue - supplied_fees
  - wrongly_duplicated_bank: after_receipt_bank + wrong_extra_receipt
  - duplicate_bank_gap: wrongly_duplicated_bank - bank_statement_closing
  - wrongly_duplicated_profit: reconciled_profit + wrong_extra_sales
  - duplicate_profit_overstatement: wrongly_duplicated_profit - reconciled_profit
expected:
  cutoff_transit: 1456
  cutoff_assets: 6651
  after_receipt_transit: 0
  after_receipt_bank: 6456
  after_receipt_assets: 6651
  cutoff_asset_gap: 0
  reconciled_profit: 1651
  wrongly_duplicated_bank: 7912
  duplicate_bank_gap: 1456
  wrongly_duplicated_profit: 3107
  duplicate_profit_overstatement: 1456
```

## Mistakes to avoid: 7 December 2026

Inventory posted records and queued imports before drafting journals. A payout is not a second sale, and a provider balance-effective date is not a bank receipt. Keep unsettled funds and transit visible; never repair the retained failed fixture by inventing revenue or fees.

## Retained supplied-data fixtures

These are the original illustrations, retained byte-for-byte inside their code blocks. They are not certified current platform exports, fee schedules or complete accounts. Use the worked control above and the validation method before using any record. A failed example must remain failed, not silently repaired.

```csv
balance_transaction_id,created (UTC),available_on (UTC),currency,gross,fee,net,reporting_category,description
txn_3PQ2aR4bCdE5fG6h,2026-03-15 14:23,2026-03-17,usd,150.00,4.65,145.35,charge,Payment for Invoice #1042
txn_7HI8jK9lMnO0pQ1r,2026-03-15 16:45,2026-03-17,usd,89.99,2.91,87.08,charge,Subscription renewal - Pro plan
txn_2ST3uV4wXyZ5aB6c,2026-03-16 09:12,2026-03-18,usd,-89.99,0.00,-89.99,refund,Refund for ch_xxx - customer request
txn_8DE9fG0hIjK1lM2n,2026-03-16 11:30,2026-03-18,usd,2400.00,69.90,2330.10,charge,Enterprise license - Acme Corp
txn_4OP5qR6sT7uV8wXy,2026-03-17 08:00,2026-03-19,usd,49.00,1.72,47.28,charge,One-time setup fee
txn_9ZA0bC1dE2fG3hIj,2026-03-17 14:15,2026-03-19,usd,-150.00,-15.00,-165.00,dispute,Chargeback - order #4501
txn_5KL6mN7oP8qR9sTu,2026-03-18 10:00,2026-03-18,usd,-2831.82,0.00,-2831.82,payout,STRIPE PAYOUT
```

## Existing review requirement

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional before filing or acting upon.

Not yet confirmed: the live stripe API/schema, exact export/import column positions and availability, UI/report paths, region/plan capabilities, pricing and fee/refund conventions, automatic tax/FX behaviour, regulatory status and third-party document acceptance. The following literal table/path inventory records what the old file claimed, only to help locate and compare supplied data. Its fees, codes, timing, default settings and field meanings are historical and must not be treated as 2026 guidance. Known accounting/tax errors are replaced by the method and country boundaries above. That historical inventory was not based on vendor reads; only the bounded current Stripe section above is supported by the 7 December reads.

### Historical schema and claim inventory, not usable guidance

#### Historical 2 - Export Formats

```text
Historical item CSV. Use Case: Balance transactions (itemised), payouts (itemised), balance summary. Downloaded from Dashboard or via Reporting API.
Historical item PDF. Use Case: Individual invoices, receipts
Historical item JSON. Use Case: API responses (for developers)
Historical item Excel. Use Case: Not native , users convert CSV to Excel manually
```

#### Historical Balance Change from Activity - Itemised (Dashboard download)

```text
Historical item balance_transaction_id. Default: Yes; Meaning: Unique ID for the balance transaction (e.g., txn_1MiN3gLk...)
Historical item created (UTC). Default: Yes; Meaning: Timestamp when the transaction was created. Format: YYYY-MM-DD HH:MM
Historical item available_on (UTC). Default: Yes; Meaning: Date when net funds become available for payout.
Historical item currency. Default: Yes; Meaning: Three-letter ISO code (usd, gbp, eur). Lowercase.
Historical item gross. Default: Yes; Meaning: Gross amount in major currency units (e.g., 100.00 not 10000).
Historical item fee. Default: Yes; Meaning: Stripe fees deducted. Always positive or zero.
Historical item net. Default: Yes; Meaning: Net amount after fees (gross - fee).
Historical item reporting_category. Default: Yes; Meaning: Accounting-style category: charge, refund, dispute, transfer, fee, etc.
Historical item description. Default: Yes; Meaning: One-line description (e.g., "Payment for Invoice #1234").
Historical item customer_facing_amount. Default: No; Meaning: Amount in customer's currency (for cross-currency payments).
Historical item customer_facing_currency. Default: No; Meaning: Customer's currency if different from settlement currency.
Historical item automatic_payout_id. Default: No; Meaning: ID of the payout this transaction was included in.
Historical item automatic_payout_effective_at (UTC). Default: No; Meaning: Date the payout reached the bank.
Historical item source_id. Default: No; Meaning: ID of the source object (ch_xxx for charge, re_xxx for refund).
Historical item customer_id. Default: No; Meaning: Stripe customer ID.
Historical item customer_email. Default: No; Meaning: Customer email address.
Historical item customer_name. Default: No; Meaning: Customer name.
Historical item payment_method_type. Default: No; Meaning: Card brand/type (visa, mastercard, amex, sepa_debit, etc.).
Historical item invoice_id. Default: No; Meaning: Stripe Invoice ID if applicable.
```

#### Historical Payouts - Itemised

```text
Historical item payout_id. Meaning: Unique payout identifier (po_xxx).
Historical item payout_expected_arrival_date. Meaning: Date the payout should arrive at the bank.
Historical item payout_status. Meaning: paid, pending, in_transit, canceled, failed.
Historical item payout_description. Meaning: Payout description (often "STRIPE PAYOUT" or "STRIPE TRANSFER").
Historical item balance_transaction_id. Meaning: Links to balance transaction itemised report.
Historical item currency. Meaning: Settlement currency.
Historical item gross. Meaning: Gross per transaction.
Historical item fee. Meaning: Fee per transaction.
Historical item net. Meaning: Net per transaction.
Historical item reporting_category. Meaning: Category (charge, refund, etc.).
```

#### Historical 4 - Transaction Type Codes

```text
Historical item charge. Meaning: Successful payment from a customer
Historical item refund. Meaning: Full or partial refund to customer
Historical item dispute. Meaning: Chargeback initiated by cardholder
Historical item dispute_reversal. Meaning: Chargeback reversed (won by merchant)
Historical item transfer. Meaning: Payout to connected account (Stripe Connect)
Historical item fee. Meaning: Stripe platform fees
Historical item connect_reserved_funds. Meaning: Funds held in reserve
Historical item payout. Meaning: Transfer to the merchant's bank account
Historical item payout_reversal. Meaning: Payout reversed/returned by bank
Historical item other_adjustment. Meaning: Manual adjustments by Stripe
Historical item partial_capture_reversal. Meaning: Uncaptured portion of an authorisation
Historical item issuing_authorization_hold. Meaning: Stripe Issuing card hold
Historical item topup. Meaning: Balance top-up
```

#### Historical 5 - Fee Structure

```text
Historical item Card processing. Typical Rate: 2.9% + $0.30 (US) / 1.4% + £0.20 (UK/EEA); How It Appears: Deducted per transaction in the `fee` column
Historical item International card surcharge. Typical Rate: +1.5%; How It Appears: Added to the base fee
Historical item Currency conversion. Typical Rate: +1%; How It Appears: Added when customer currency differs from settlement currency
Historical item Dispute (chargeback) fee. Typical Rate: $15.00; How It Appears: Separate line with reporting_category = dispute
Historical item Refund fee. Typical Rate: Processing fee not returned; How It Appears: Original fee remains; refund appears as negative gross
Historical item Stripe Tax. Typical Rate: Varies; How It Appears: Separate line items on Stripe-issued invoices
Historical item Connect platform fee. Typical Rate: Custom; How It Appears: Separate line for platform/marketplace setups
```

#### Historical 7 - Multi-Currency Handling

```text
Historical item Single-currency. How It Appears: All rows in one currency. `currency` column is consistent.
Historical item Multi-currency settlement. How It Appears: Separate balance per currency. Each CSV download is per-currency.
Historical item Cross-currency payment. How It Appears: `customer_facing_amount` and `customer_facing_currency` show original charge. `gross`/`fee`/`net` are in settlement currency.
Historical item Exchange rate. How It Appears: Not shown as a column in the standard CSV. Calculate from customer_facing_amount ÷ gross. Available via API as `exchange_rate` on the BalanceTransaction object.
Historical item Presentment vs settlement. How It Appears: A €50 charge settled in USD appears as gross = $54.50 (at Stripe's rate), customer_facing_amount = 50.00, customer_facing_currency = eur.
```

#### Historical identifiers

```text
automatic_payout_id
charge
connect_reserved_funds
created
created (UTC)
currency
customer_facing_amount
customer_facing_currency
dispute_reversal
exchange_rate
fee
gross
invoice_id
net
reporting_category
type
```

#### Historical navigation and API descriptions

```text
Stripe provides two main CSV export paths: **Dashboard exports** (Balance > Download CSV) and **Reporting API exports** (programmatic, customisable columns). Most users export from the Dashboard.
3. **Amounts in major units.** Stripe CSV exports amounts in dollars/pounds (100.00), but the API uses minor units/cents (10000). Ensure consistency when mixing sources.
```

#### Historical tax-field names, definitions require actual supplied mapping

- currency; retain as an investigation field, not proof of tax treatment.
- customer_facing_currency; retain as an investigation field, not proof of tax treatment.
- customer_email / customer_name; retain as an investigation field, not proof of tax treatment.
- Stripe Tax; retain as an investigation field, not proof of tax treatment.
- Stripe-issued invoices; retain as an investigation field, not proof of tax treatment.

## Sources

| Official source | Read on | Read scope |
|---|---|---|
| https://www.gov.uk/self-employed-records/what-records-to-keep | 2026-11-14 | Read for sales/expense proof, accurate records, distinguishing business transactions and accrual records. |
| https://www.gov.uk/expenses-if-youre-self-employed/legal-financial | 2026-11-14 | Read for business bank/credit-card charges, loan principal exclusion and bad debts/cash-basis distinction for UK sole traders and partners. |
| https://www.gov.uk/guidance/vat-place-of-supply-of-services-notice-741a | 2026-11-14 | Read for sections 2-6 and 13, actual supply, belonging, reverse-charge conditions, input-tax limits and unregistered recipients. |
| https://standards.aasb.gov.au/sites/default/files/2026-11/AASB15_12-14_COMPdec22_07-26.pdf | 2026-11-14 | Read for paragraphs 47 and 105-108,B34-B38 and B44-B47 for third-party collections, receivables/contract liabilities, principal-agent control and unexercised rights. Conditional Australian IFRS-equivalent financial-reporting scope, not worldwide tax law. |
| https://standards.aasb.gov.au/sites/default/files/2025-03/AASB121_08-15_COMPoct23_01-25.pdf | 2026-11-14 | Read for paragraphs 20-23 and 27-30, initial recognition, monetary closing balances and settlement exchange differences; Australian IFRS-equivalent financial reporting, not universal tax translation. |

The 14 November rows preserve the original review record. Completed 6 December native reads were reused once for the same records/charges, AASB 15 paragraphs 47/105–108/B34–B38 and AASB 121 paragraphs 20–23/27–32. AASB 15 B44–B47 was not reread in the 6 December reuse; Notice 741A section 13 was only partly reread. Bounded 7 December reads and retained operative context support the ordinary FX method, HMRC record inventory and business-charge/principal distinction stated above, including the ITTOIA 34 trade-purpose limits. Accepted operative recognition context supports the conditional method above; the conditional current TMA 12B common core is also supported by the accepted shared evidence. The bounded VAT screening above is also supported by the actual operative reads; records retention/digital/supporting-document exceptions/full compliance, VAT tax points, special methods and annual-adjustment outcomes remain outside that proof. Conditional entity/framework/period applicability alone does not cure missing operative proof; no worldwide tax rule is inferred.

| Additional official source / actual reused scope | Read on | Read scope |
|---|---|---|
| https://docs.stripe.com/payouts/reconciliation | 2026-12-07 | Complete displayed reconciliation page: automatic/manual payout relationship, component movements, account context and completeness. No API connection tested. |
| https://docs.stripe.com/reports/payout-reconciliation.md | 2026-12-07 | Complete displayed report page: automatic-payout scope, report/download options, grouping/dates, applicable field definitions and failed/unsettled report context. Only the bounded meanings described above are adopted. |
| https://www.gov.uk/self-employed-records/what-records-to-keep | 2026-12-07 | Bounded shared-source read reused for HMRC guidance inventory and traditional-accounting records; not certification of statutory compliance. |
| https://www.gov.uk/expenses-if-youre-self-employed/legal-financial | 2026-12-07 | Bounded shared-source read reused for UK sole-trader/individual-partner business charges versus principal; no automatic processor-fee deduction. |
| https://www.legislation.gov.uk/ukpga/2005/5/section/34 | 2026-12-07 | Bounded shared-source read of subsections (1)/(2), trade purpose and identifiable wholly business part of mixed expenses; no whole-Act certification or other deduction restriction waived. |
| https://www.legislation.gov.uk/ukpga/1970/9/section/12B | 2026-12-07 | Accepted shared current-body excerpts and bounded amendment analysis support only the conditional common-core population/records method; retention/digital/supporting-document exceptions/full compliance remain unproved. |
| https://standards.aasb.gov.au/sites/default/files/2025-03/AASB121_08-15_COMPoct23_01-25.pdf | 2026-12-07 | Bounded shared-source read and retained context for paragraphs 20–23/27–32, ordinary dates/rates/classification and exceptions; other frameworks/nonexchangeability/multiple-rate outcomes remain held. |
| https://standards.aasb.gov.au/sites/default/files/2026-11/AASB15_12-14_COMPdec22_07-26.pdf | 2026-12-07 | Accepted bounded operative context for the conditional recognition method; actual entity/period, contract, performance, role and special-case inputs still required. |
| https://www.legislation.gov.uk/ukpga/1994/23/section/7A | 2026-12-06 | Reused actual general-rule/business-person read; express qualifications retained, not an actual place determination. |
| https://www.legislation.gov.uk/ukpga/1994/23/section/8 | 2026-12-06 | Reused retained original reverse-charge text, input-allowance exclusion and timing/exemption cross-references; no duplicate acquisition. |
| https://www.legislation.gov.uk/ukpga/1994/23/section/9 | 2026-12-07 | Bounded establishment/belonging hierarchy, requiring actual parties and supply connection. |
| https://www.legislation.gov.uk/ukpga/1994/23/section/47 | 2026-12-07 | Bounded own-name agency branches; no actual contract classification. |
| https://www.legislation.gov.uk/ukpga/1994/23/section/57A | 2026-12-07 | Bounded free-zone qualification; Group 22/actual special-case outcome not certified. |
| https://www.legislation.gov.uk/ukpga/1994/23/schedule/4A | 2026-12-07 | Bounded special-rule routing; paragraph 11 continuation not read and no whole-Schedule clearance. |
| https://www.legislation.gov.uk/ukpga/1994/23/schedule/9 | 2026-12-07 | Accepted normal-browser Group 5/Part 3 reads after official UI citation repair; conditional descriptions only, no whole Schedule or actual fee exemption. |
| https://www.legislation.gov.uk/ukpga/1994/23/section/24 | 2026-12-07 | Bounded business-use/apportionment and evidence-enabling rules; no actual input amount awarded. |
| https://www.legislation.gov.uk/ukpga/1994/23/section/25 | 2026-12-07 | Bounded allowable-credit, claim and exclusion gateways. |
| https://www.legislation.gov.uk/ukpga/1994/23/section/26 | 2026-12-07 | Bounded regulated attribution principles, not a recovery percentage. |
| https://www.legislation.gov.uk/ukpga/1994/23/schedule/1/paragraph/1 | 2026-12-07 | Bounded registration tests/qualifications; no client registration liability/date selected. |
| https://www.legislation.gov.uk/uksi/1995/2518/regulation/29 | 2026-12-07 | Accepted normal-browser ordinary claim timing, evidence, qualifications, estimation and no-duplicate rule. |
| https://www.legislation.gov.uk/uksi/1995/2518/regulation/101 | 2026-12-07 | Accepted normal-browser provisional attribution, alternatives, exclusions, rounding and financial-use branch; unread cross-references retained. |
| https://www.legislation.gov.uk/uksi/2026/1204/regulation/3/made | 2026-12-07 | Accepted normal-browser Schedule 9ZD amendment scope only; no ordinary refund entitlement. |
| https://www.legislation.gov.uk/uksi/2026/1204/regulation/1/made | 2026-12-07 | Accepted actual future commencement; no 2026 operative change inferred from repeated outstanding-effect notices. |

Not yet confirmed: actual recognition/control/principal-agent/shipping facts and special-case outcomes; FX nonexchangeability, multiple-rate selection and application under another framework; UK records retention/digital/supporting-document exceptions/full compliance; transaction-level country tax results; actual UK VAT supply/contract/establishment/registration/evidence facts and unproved special-method, annual-adjustment, tax-point or other special-case outcomes; and the original unread EU VAT/DAC7 authority remain non-usable for the affected determinations and postings here. The supplied-file case uses stipulated already-approved records and conditional arithmetic; it does not clear these holds or award an actual fee deduction. The conditional VAT screening does not establish those remaining outcomes or full filing compliance; missing necessary facts or operative conditions keep the affected action non-usable. Current live integration, every historical field/default, fees, import schema, software availability and regulatory protection are not certified. Use the actual supplied documents and current owning-country method; leave an unsupported tax item unresolved rather than infer neutrality or recovery.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-11. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `stripe-integration` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/stripe-integration. If neither is available, confirm every figure against the official source pages cited above before relying on it.
