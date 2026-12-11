---
name: shopify-integration
description: "Reconcile Shopify payouts to the bank and ledger in 2026. Check existing entries, connectors and queued imports first; match orders, refunds, fees and payouts through clearing accounts without counting sales twice. Includes a complete supplied-file example and preserves incomplete samples; prepares postings for human approval."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/shopify-integration"
  jurisdiction: "GLOBAL"
  tax_year: "2026"
  last_updated: "2026-12-11"
---

# Shopify orders, payments and payout reconciliation v2.2

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

## Scope

Apply this method to the client's supplied files and supporting documents. It prepares a reconciled workpaper and proposed import/postings; it does not operate a live integration or certify a destination schema. The supplied-file method and bounded Shopify documentation were checked on 2026-12-07; historical accounting/tax read scopes retain their own dates below. Country tax positions remain with their own current skills.

## Ask the client first

1. Which entity owns the account, which country and reporting period apply, and what accounting framework, cash/accrual basis and functional currency are used?
2. Which product, region, account, export/report variant and file-generation date produced the supplied data? Obtain the actual headers or authenticated mapping, all pages/files, account identifiers and opening/closing statements.
3. Does this file describe orders, invoices, authorisations, settled balance activity, payouts, a general ledger or a trial balance? Which overlapping feeds/imports are already in the ledger?
4. What are the actual delimiter, encoding, header status, date order, timezone, decimal separator, units and signed-amount conventions? For an ambiguous date or missing currency, stop before import.
5. Which invoices, contracts, refunds, reserve movements, tax reports and supplier fee documents support the transactions? Who is principal, agent or merchant of record for each specified supply?
6. Is the ledger read-only? Who will approve the proposed import or postings and confirm the result? No live write access is assumed.

## The method, step by step

1. **Keep the evidence.** Preserve original bytes and record file identity, owner/account, report type, currency, covered dates and row count. Parse CSV/TSV with a real delimiter/quote-aware parser, not a split on commas. Preserve leading-zero identifiers, quoted narratives and original timestamps. Validate field count on every row. Treat spreadsheet formatting, headings, blank/footer/summary rows and BOMs explicitly; never remove a first data row merely because the old map expected a header. The historical inventory below is a starting question, not a certified current schema. Before preparing journals, complete the existing-ledger, connector and queue inventory below.
2. **Define the record grain.** Distinguish order, line item, invoice, payment, fee, balance event and payout. Use a stable source ID plus account, event kind and relevant line/currency identity. A repeated order ID can represent legitimate lines; a payment and its invoice are two records of one commercial event. Keep the mapping and a rejected-row report. Do not deduplicate by date/amount alone or silently discard unknown event codes.
3. **Test signs and units against evidence.** Recompute the supplied gross/fee/net relationship for every row where those fields exist. A signed deduction may be added; a positive charge may be subtracted. Do not force a platform-wide formula on contradictory data. Establish major/minor units from the actual report or supplied schema, including currencies that do not use two decimal places. Reject a conversion based only on an assumed divide-by-100 rule.
4. **Reconcile each account and currency.** Start from a supported opening balance, add signed balance movements and compare to the closing statement. Prove row-by-row balances where supplied. Include refunds, reversed payments, disputes, reserves, releases, fees, adjustments and transfers according to their actual balance impact and reporting cutoff. An authorisation without movement is different from a posted reversal. A pending label alone is not proof of either outcome. Holds and releases can fall in different periods; keep unmatched reserves on a balance-sheet control.
5. **Match settlement to the bank.** Group by supported payout/settlement references, currency and completed movement; reconcile settlement components, fees, retained amounts, negative settlements and timing differences. A bank deposit is a transfer from a clearing account, not another sale. Do not assume every intervening row between payouts belongs to the next deposit. Record opening/closing unsettled funds; obtain missing statements instead of inserting a balancing sale. Reconcile a card-funded negative settlement to the funding account.
6. **Prepare the commercial accounting.** Link the invoice/order/bill and payment and preserve tax, shipping and third-party collection detail. Gross cash and net payouts alone do not establish revenue or agency. Apply the cited AASB 15 method only for the entity's applicable framework and period; this compilation covers annual periods beginning 1 July 2026 through 31 December 2026. Identify each specified supply and distinct promise: the customer can benefit from it on its own or with other readily available resources, and it is separately identifiable within the contract; integration, modification or interdependence can require bundling. Assess control before transfer, including use and remaining benefits; momentary title alone is insufficient. Determine performance and over-time/point-in-time timing from the actual contract and evidence, not the payout date. Assess shipping's promise/control instead of automatically excluding it; exclude amounts collected for third parties. A principal controls the supply and recognises gross consideration; an agent recognises its arranging fee/commission on satisfaction. Fulfilment responsibility, inventory risk and price discretion are non-exclusive, contract-dependent indicators. Record the actual promises, control, performance, role and allocation decision; hold a proposed treatment if the necessary contract, entitlement, refund, transfer or performance evidence is missing. Under that AASB framework, government-department administered items follow AusB34.1's direction to AASB1050; this ordinary method does not determine their treatment. Other frameworks and special arrangements need their own operative analysis; this reporting method does not replace local tax law. [AASB 15 paragraphs 27-34,47,105-108,B34-B38](https://standards.aasb.gov.au/sites/default/files/2026-11/AASB15_12-14_COMPdec22_07-26.pdf).
7. **Apply the owning country's tax method.** Currency, marketplace suffix, email, billing country or a configured software tax code alone does not establish tax jurisdiction, business status, nexus or recoverability. Read the actual supply, establishment, customer, product, destination and registrations; link the official rule used. A payment-only file may lack the tax breakdown. For a UK sole trader or individual partner who may be required by a TMA 1970 section 8, 8A or 12AA notice to deliver a return, keep records necessary for a correct and complete return; a notice need not already have been served. For the trade, profession or business, record receipts and expenditure AND what they relate to; record goods sales and purchases where the trade deals in goods. HMRC's evidence examples include receipts, invoices and bank statements; traditional accounting also tracks unpaid receivables/payables. **Records boundary:** retention periods, digital-record requirements, supporting-document exceptions and full statutory compliance are not established here. For business bank/overdraft/credit-card charges distinguish the expense from loan/overdraft/finance principal repayments, which HMRC excludes. The trade-purpose restriction and identifiable business part of mixed expenses under ITTOIA 2005 section 34 still apply; a processor label does not award a deduction. [HMRC records](https://www.gov.uk/self-employed-records/what-records-to-keep); [financial charges](https://www.gov.uk/expenses-if-youre-self-employed/legal-financial); [TMA 12B](https://www.legislation.gov.uk/ukpga/1970/9/section/12B); [ITTOIA 34](https://www.legislation.gov.uk/ukpga/2005/5/section/34).
8. **Handle foreign currency without losing either leg.** Keep original, settlement and functional-currency amounts and rate directions. Pair own-account conversion/transfer legs using documented IDs and accounts, not timestamp proximity alone; keep transfer principal and separately evidenced charges identifiable. Under the cited AASB 121 compilation (annual periods beginning in 2025 or 2026), initial recognition uses spot at the transaction's first qualifying recognition date. An average must approximate actual rates and is inappropriate during significant fluctuations. Monetary balances use closing rates; historical-cost and fair-value nonmonetary items use transaction-date and valuation-date rates respectively. Monetary settlement/remeasurement differences normally enter period profit/loss; respect hedge/net-investment exceptions and follow the underlying OCI/profit-loss classification for nonmonetary items. **Special-case hold:** nonexchangeability, multiple-rate selection and another IFRS-equivalent framework need their own operative analysis before applying those treatments. Tax translation needs its proven country method. [AASB 121 paragraphs 21-23,27-32](https://standards.aasb.gov.au/sites/default/files/2025-03/AASB121_08-15_COMPoct23_01-25.pdf).
9. **Deliver a controlled proposal.** Output a source-to-journal map, reconciliations by currency/account, unique IDs, proposed accounts/tax codes, debit/credit totals, outstanding differences and approvals required. For a read-only ledger, provide an import file or list of postings for a human to approve. Retain a manifest of approved/imported IDs and amounts, check existing feeds and earlier imports before re-running, then compare actual ledger counts and balances to the approved proposal. Never describe a draft as posted or change live bank-feed rules as part of reading a file.

### Inventory before preparing any journals

Read the supplied ledger detail, prior import manifests, connector settings and run/queue evidence for the same entity, store, accounts, currencies and cutoff. A trial-balance total or an installed-app list alone is insufficient. Work read-only; obtain permission separately for any live action.

| Inventory | Record before choosing a posting owner |
|---|---|
| Existing ledger and subledgers | Actual invoice/credit-note, payment, fee, clearing, transfer and bank-entry IDs; source references; debits/credits; dates; account/currency; reversed/deleted status; prior import batch and closing clearing/transit balances. Include manually entered and previously matched items. |
| Every relevant connector and bank feed | What it actually creates: invoices, payments, refunds, fees, payout transfers or bank entries; gross/net and tax mappings; start date/backfill; last successful run/watermark; enabled, paused or read-only state; failed/retrying jobs. Installed does not prove configured or stopped. |
| Pending work | Draft imports/journals, staged files, scheduled/backfill/retry jobs, approval queue and unallocated bank lines; source IDs and amounts already reserved to each owner. A failed job can have partly posted. |
| Exclusive posting owner | For each event, decide: retain an existing correct entry; match it; adopt the existing draft; or propose one missing entry. Hold conflicting or unconfirmed work until an authorised operator supplies a cancellation, exclusion or other effective ownership receipt. Recheck the snapshot before approval. |

Use a persistent event register scoped by entity/store, event kind and currency. Link all aliases to one supported event: an order or payout reference alone can cover several events. If a native file lacks a unique transaction key, obtain transaction-detail evidence and resolve the crosswalk before posting. File identity and row numbers locate evidence but do not alone prevent duplicate re-export imports. Distinct equal-amount transactions must remain distinct. Keep an existing wrong entry visible, propose a linked reversal/reclassification in an appropriate period and obtain approval; do not silently erase it or recreate the whole feed.

### Clearing-account proposal and bank matching

The following entries are a conditional accrual-bookkeeping design, not destination-software instructions or a tax determination. Use a separate clearing control for each entity/store/provider/currency and any separate reserve or in-transit asset needed by the supplied statements. First decide what the ledger already contains. For an evidenced sale already invoiced, the capture settles receivables; it does not credit revenue again. Before proposing a newly recognised invoice, establish the applicable step 6 performance/revenue decision and an unconditional receivable: only time remains before payment is due. Performance before payment or its due date instead produces a contract asset unless the right is a receivable. Payment or an unconditional amount due before transfer produces a contract liability at the earlier receipt/due date. Apply these distinctions to actual contract, refund and performance evidence; hold unsupported recognition or tax allocation. The table's invoice row assumes a recognised invoice, not a prepayment; the synthetic case retains its stated allocations and demonstrates reconciliation and conditional arithmetic only.

| Supported event | Proposed debit | Proposed credit | Required duplication check |
|---|---|---|---|
| Recognised invoice, not already posted | Customer receivable, gross | Goods/shipping revenue and applicable tax liability separately | Existing order/invoice connector and any gross/net sales summary |
| Successful capture | Shopify clearing, gross | Customer receivable, gross | Existing receipt/capture and any sales receipt that combines invoice and payment |
| Processing fee actually charged | Fee expense or an evidenced fee payable | Shopify clearing | Existing fee bill/accrual; split any evidenced recoverable tax only under the owning country's method |
| Approved credit note for a recognised sale | Returns/allowances and applicable tax adjustment | Customer receivable | Existing refund/credit-note entry; do not assume refund cash is the same as the commercial credit |
| Completed customer refund | Customer receivable | Shopify clearing | Existing cash refund; separately account for any evidenced fee refund |
| Payout leaves the processor, bank credit outstanding | Payouts in transit | Shopify clearing | Existing transfer/connector entry; retain payout and bank reference |
| Corresponding credit arrives in the bank | Bank | Payouts in transit | Match the feed line to this transfer; do not add another receipt or sale |

If both transfer legs occur together and policy/evidence permit, a single bank/clearing transfer can replace the transit pair; never post both designs for the same payout. A negative payout reverses the direction and must match the funding bank/card account. A dispute debit needs its own evidence-led receivable/loss/fee decision; a reserve movement is not automatically an expense. Reconcile available, reserved and transit balances without counting a held amount in two controls.

Match each settlement's detailed components to its summary, then to the designated bank account, currency, amount, reference and actual value date. Keep a documented bridge for legitimate many-to-one or split bank movements; no amount may be allocated twice. A status, similar narrative or date proximity is insufficient. Leave a genuine unmatched transfer in transit, explain its age and obtain the missing bank evidence. The proposal must show opening balance + captures − refunds − actual fees ± supported adjustments − payouts = closing clearing balance, with reserve movements handled according to the actual statement perimeter. Never plug a difference to revenue or fees.

### Bounded current Shopify documentation

Read on 7 December 2026; these points do not certify every historical field below.

- **Payout evidence.** Shopify's payout CSV is a summary per payout; the separate payout transaction export supplies its components. From Finance > Payouts, select the particular payout and export its transactions. Treat sent/deposited status as insufficient bank evidence, and check row currency rather than assuming store currency. [Payout details and exports](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/view-details).
- **Order evidence.** Additional items can occupy continuation rows with blank order fields. The optional exported transaction history covers captures, not authorisations. Validate the actual headers and reconstruct an order without multiplying its totals. [Order export structure](https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders).
- **Period control.** The Shopify Payments activity report describes balance movements, not recognised revenue. It requires Shopify Payments and payout-view access, separates payout currencies and excludes Shopify billing and third-party payment activity. Allow for its documented three-day data delay when choosing a cutoff; it cannot alone prove the latest closing balance. [Activity report](https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payouts-activity-report).

## Country and framework boundaries

- **United Kingdom.** Step 7 states only the conditional common-core sole-trader/individual-partner records duty and bounded charge/principal distinctions; it does not certify retention, digital records, supporting-document exceptions or full statutory compliance. **Conditional ordinary VAT screening:** distinguish the platform service from the client's sale and obtain the actual supplier/customer contract, fee invoice, service, business/private use, establishments, registration and period evidence before proposing a VAT treatment. A payout, branding or configured tax code establishes none of them. For finance exemption, assess the actual Schedule 9 Group 5 description: item 1 excludes merely preparatory transaction services; item 5 requires bringing together seekers and providers of its specified financial services in an actual intermediary capacity; its limited preparatory work does not include the specified marketing/information services. Note 4 concerns a card operator's operation-related supply to a card-accepting merchant, not every fee involving a card. Determine actual belonging and the establishment most connected to the supply under section 9, then section 7A and applicable Schedule 4A special-place/use-and-enjoyment rules. Own-name agency needs the actual section 47 branch: ordinary services have discretionary treatment, while electronic/telecom services have their specified mandatory branch; do not infer either from a processor label. Section 8 screening requires an overseas supplier, relevant UK business recipient and UK supply place; Part 1/2 Schedule 4A services additionally require a registered recipient. Its section 8(4A) exception for Part 2 Schedule 9 descriptions expressly excludes descriptions specified in Part 3; check that qualification before treating a service as excepted. General-rule overseas-service value can affect an unregistered recipient's registration test: apply Schedule 1's rolling/forward, UK-establishment and other qualifications; no threshold, registration date or liability is inferred here. Section 8 output is not proof of equal input recovery: sections 24-26 require actual business use, business/nonbusiness apportionment, applicable private-use restrictions and allowable attribution. Regulation 29 normally uses the chargeable period, or the first period holding required evidence, subject to Commissioner allowances/directions: paragraph 1A bars directions allowing a claim more than four years after the due date of the return for the first entitled period under paragraph 1, and paragraph 1B excludes cases where that return was due on/before 31 March 2006. A section 8 claim needs the supplier's relative invoice; an ordinary taxable-supplier claim needs the regulation 13 document, whose particulars are not certified here. Alternative evidence needs the stated Commissioner direction; estimation needs Commissioner satisfaction and exact correction in the next period, or next-but-one only where due diligence still cannot establish the exact amount and the Commissioner is satisfied. Never deduct twice. Regulation 101 is PROVISIONAL: distinguish exclusively taxable-use input from exclusively exempt/non-taxable-use input and residual input serving both taxable and exempt supplies. Without a preceding longer period the residual ratio branch has a use-based alternative; with one, the immediately preceding longer-period recovery rate has an alternative current ratio used for all prescribed accounting periods of the applicable longer period. Apply paragraph 3's exclusions for business capital goods, incidental finance/real-estate transactions, specified output-tax-excluded goods subject to its resale exception, self-supplies, paragraph 8 supplies, foreign-establishment supplies and the specified Northern Ireland deemed removal. Paragraphs 4/5 round upward to a whole percentage where average input available for the relevant attribution does not exceed GBP 400,000 per month, otherwise to two decimal places. Crucially, paragraph 8 requires use-based attribution where the claimant's input supports its Group 5 item 1/6 supplies, wherever those supplies occur; a turnover fraction is not universal. These branches remain subject to regulations 102/103A/105A/106ZA and 107; regulation 103 qualifying supplies, final longer-period/annual adjustments, special methods, regulation 13 particulars, actual tax-point rules, Schedule 4A paragraph 11 continuation, Group 22 and other special regimes need their own operative analysis before applying those outcomes. A partly exempt buyer's reverse charge need not be neutral. The accepted SI 2026/1204 regulation 3 packet concerns Schedule 9ZD and commences 1 January 2027; it does not establish a new general 2026 reverse-charge rule. This screening does not award an actual fee exemption, invoice acceptance, recovery percentage, registration result or VAT filing clearance. [Notice 741A](https://www.gov.uk/guidance/vat-place-of-supply-of-services-notice-741a); [VATA section 8](https://www.legislation.gov.uk/ukpga/1994/23/section/8); [Schedule 9](https://www.legislation.gov.uk/ukpga/1994/23/schedule/9); [sections 24-26](https://www.legislation.gov.uk/ukpga/1994/23/section/26); [regulation 29](https://www.legislation.gov.uk/uksi/1995/2518/regulation/29); [regulation 101](https://www.legislation.gov.uk/uksi/1995/2518/regulation/101).
- **Australia or another entity using an IFRS-equivalent policy.** Steps 6 and 8 state only the accepted conditional ordinary AASB 15/AASB 121 methods; confirm the entity's applicable framework and compilation period before use. Actual contract/performance/entitlement/refund and legally remittable-amount facts remain required inputs, including for gift cards. Other frameworks and special cases need their own operative analysis. The AASB comparison does not certify IFRS compliance for Tier 2 entities or every not-for-profit entity. No worldwide income-tax deduction or VAT/GST result follows.
- **EU, US, Canada and other tax jurisdictions.** Load the current country/subnational sales-tax, income-tax and reporting methods. No global tax rate, marketplace exemption, information-reporting threshold or customer-location conclusion is certified from this export. EU consolidated VAT/DAC7 law was not readable during the current EUR-Lex outage; those obligations remain with the owning country method, not an inferred universal platform rule.

## When to refuse or refer

- Unknown owner, incomplete date range, missing currency, inconsistent field count, duplicate identity, ambiguous locale/units or a reconciliation difference: hold the import and identify the missing evidence. Never manufacture an opening balance or fee to make it fit.
- Do not filter away real money movements merely because their narrative says refund, reversal or conversion. Do not post transfers, loan principal, payroll liabilities or tax payments as new sales/ordinary expenses based solely on sign.
- Unsupported legal tax treatment, principal-agent contract, stock reimbursement, gift-card breakage or regulatory status: preserve the item and hand it to the relevant accounting/country method. Processor legal status and deposit protection depend on the actual entity and product.
- Live API endpoints, destination import compatibility, unadopted export variants, software plan capabilities, pricing, fee-return policies and default codes remain unverified. Only the bounded Shopify documentation points below are adopted; they do not certify a working live connection.

### Shopify-specific controls

Keep order-level/line-level data, payment balance activity and payout summaries separate. Preserve order/payment/checkout/payout IDs, fulfilment and financial status, partial captures, multi-tender orders, POS/online distinctions and partial refunds. Validate actual plain versus spreadsheet CSV headings; the old menu path and blanket rejection of an Excel variant are not verified current software behaviour. Do not infer payout membership from a date alone.

For multi-line orders, count an order-level Total, Taxes or Shipping only once after confirming consistent repeated values. Establish whether Subtotal already includes discounts; subtracting a separate discount again can understate revenue. In the retained sample, #1002 has Total 129.99 repeated on two rows. Its 99.99 subtotal plus 10 shipping plus 20 tax already equals 129.99, so subtracting the shown 10 discount again gives the wrong 119.99. The item-price detail does not fully bridge to that subtotal; obtain the full order before final posting.

The payments fixture includes a Unicode minus sign on the dispute. Preserve raw bytes, normalise only in a logged calculation field and retain the unsettled dispute in the balance control. Fees in this supplied fixture are positive, but test the actual file rather than asserting a universal sign. Obtain shipping-label/subscription/third-party-provider charges and payout summaries where relevant; do not presume every fee is in one export. **Prepayments, gift cards and unexercised rights:** under the applicable AASB 15 policy, keep a customer advance as a contract liability until goods/services transfer and performance is satisfied; nonrefundability alone does not make cash revenue. Recognise expected breakage proportionally to exercised rights only if entitlement is expected and it is highly probable that resolving uncertainty will not significantly reverse cumulative revenue. Assess the likelihood and magnitude of reversal, including external factors, time to resolution, predictive experience, concessions and the range of outcomes. Without expected entitlement, recognise breakage only when exercise of remaining rights becomes remote. Keep amounts legally remittable to another party as liabilities, not revenue. Establish the actual contract/refund/redemption/performance and applicable unclaimed-property-law facts before posting; this Guide proves no universal breakage entitlement, remittance deadline or local-law outcome. IP-royalty treatment under B63 is not awarded here. [AASB 15 paragraphs 56-58,106,B44-B47](https://standards.aasb.gov.au/sites/default/files/2026-11/AASB15_12-14_COMPdec22_07-26.pdf). Tax configuration, billing province and currency do not prove the correct tax liability or nexus.

## Worked case

The retained #1002 order contributes USD 129.99 once, not USD 259.98 and not USD 119.99. The first payout group totals USD 174.16. Other supplied payout groups total negative USD 26.03 and positive USD 304.35; the unallocated dispute is negative USD 144.99 and requires its own cutoff/balance control.

```oa-check
name: Shopify orders, payments and payout reconciliation
inputs:
  subtotal: 99.99
  shipping: 10
  tax: 20
  discount_already_reflected: 10
  repeated_rows: 2
  payout_one_a: 48.24
  payout_one_b: 125.92
steps:
  - order_total: subtotal + shipping + tax
  - naive_double_total: order_total * repeated_rows
  - wrong_discount_total: order_total - discount_already_reflected
  - first_payout: payout_one_a + payout_one_b
expected:
  order_total: 129.99
  naive_double_total: 259.98
  wrong_discount_total: 119.99
  first_payout: 174.16
```

## Complete supplied-file success case

This is a **synthetic training packet**, separate from the retained failed fixtures below. It represents files supplied for one USD store, not a live Shopify account or a certified native export. Internal IDs and the normalized views below belong to the exercise's crosswalk. They are not promised native column names, an API schema, fee rates or tax law. All amounts use major USD units and decimal arithmetic. The entity's approved accrual policy, performance evidence and credit note support the stated revenue/tax allocations; no tax rate or deduction entitlement is inferred. Inventory/cost recognition is outside this cash-control exercise; this is not a full profit or tax computation.

**Packet and cutoff.** Entity DEMO, store S1, USD clearing and bank account B1; 1–3 April 2026 inclusive, UTC, with bank value dates separately recorded. The opening statement and ledger both show USD 100 in clearing from an already-recorded prior-period customer receipt; its invoice and revenue must not be recreated. The complete activity statement closes at USD 53. Supporting transaction details map each local event below uniquely; the payout summary and membership schedule assign the opening USD 100 and events A/B/R/FA/FB to P701. The closing USD 53 is C less FC, still unpaid to the bank. Full-range statements confirm no other movement, reserve, dispute, FX, gift-card, third-party payment or adjustment in this packet.

### Supplied commercial and payment views

The order detail supports A as two goods lines of USD 120 and USD 80, plus USD 10 shipping and USD 21 tax; B as USD 100 goods plus USD 10 tax; C as USD 50 goods plus USD 5 tax. The views below contain one commercial record per invoice; they are not line-item sums. All three are fulfilled and recognised in this exercise. Credit note R reverses USD 50 goods and USD 5 tax against A; it is not an extra sale or a second refund.

| Commercial document | Gross receivable / credit | Revenue / return | Shipping | Tax liability / reduction | Existing ledger ID |
|---|---:|---:|---:|---:|---|
| Invoice A, 1 April | 231 debit | 200 credit | 10 credit | 21 credit | I-A |
| Invoice B, 1 April | 110 debit | 100 credit | 0 | 10 credit | I-B |
| Invoice C, 3 April | 55 debit | 50 credit | 0 | 5 credit | I-C |
| Credit note R, 2 April | 55 credit | 50 debit | 0 | 5 debit | CN-R |

| Local event / date | Evidence crosswalk | Signed clearing movement | Payout membership |
|---|---|---:|---|
| A / 1 April | Successful gross capture for invoice A | +231 | P701 |
| FA / 1 April | Actual processing charge for A | −7 | P701 |
| B / 1 April | Successful gross capture for invoice B | +110 | P701 |
| FB / 1 April | Actual processing charge for B | −3 | P701 |
| R / 2 April | Completed refund against CN-R | −55 | P701 |
| C / 3 April | Successful gross capture for invoice C | +55 | Unsettled |
| FC / 3 April | Actual processing charge for C | −2 | Unsettled |
| P701 / 2 April | Transfer to B1, reference BANK-P701 | −376 | P701 transfer, not another fee/sale |

The payout detail supports USD 100 + 231 − 7 + 110 − 3 − 55 = **USD 376**. Bank B1 line BANK-P701 is a USD 376 credit with value date 3 April; the 2 April payout date is not its bank value date. The normalized capture and fee rows are separate workpaper legs of the linked payment; no native gross/net row is also posted as another capture.

### Actual inventory in the supplied packet, before journals

“Actual” here means the explicitly supplied exercise records, never a production read. The inventory includes posted entries and all pending owners, not just a trial balance.

| Item found | Actual supplied state | Decision before proposal |
|---|---|---|
| I-A/I-B/I-C and CN-R | All four commercial documents already posted as above | Retain all four; propose no new invoice/credit-note revenue or tax entry |
| Capture A, receipt L-A | Dr clearing 231 / Cr receivable 231 already posted | Retain; no duplicate capture |
| Fee FA, journal L-FA | Dr fees 7 / Cr clearing 7 already posted | Retain; no duplicate fee |
| Opening controls | Clearing Dr 100 at start; bank and transit opening zero for this packet | Carry forward without new revenue |
| Invoice connector | Mapping creates invoices/credit notes only; supplied last-run and watermark cover this range; paused and no pending write jobs | Invoice ownership remains with the existing entries; no fresh invoice import |
| Capture draft D-B | Dr clearing 110 / Cr receivable 110, unapproved, already staged against event B | Adopt this draft once in the approval packet; do not create a replacement as well |
| Old retry Q-A | Would re-post A; the supplied cancellation receipt confirms it cannot execute | Retain the cancellation evidence; without it, hold the proposal |
| Other payout/import jobs | Supplied settings and job list show no enabled settlement writer, scheduled backfill or other queued refund/fee/payout jobs | Propose only the missing rows below; recheck freshness before approval |
| Bank B1 feed | BANK-P701 imported as an unmatched bank line; no posted GL receipt | Match to the proposed bank/transit leg; never create a second bank receipt |

At this snapshot clearing is Dr **324** (100 + 231 − 7); aggregate customer receivables are Dr **110** (396 invoiced − 231 received − 55 credited). Fees are Dr 7. A's remaining credit balance of 55 belongs to the refund; B and C remain debit 110 and 55. The credit note did not itself send cash. Supplied settings/queue receipts cover the same store and currency and are reconfirmed before approval; an unexplained new run invalidates the snapshot.

### Approval packet: existing draft plus missing movements

Every journal row below balances. Source IDs remain attached to both legs. These are **proposed** entries; no live posting is performed or asserted by this method.

| ID / accounting date | Debit | Credit | Amount USD | Posting owner |
|---|---|---|---:|---|
| D-B / 1 April | Shopify clearing | Customer receivable B | 110 | Existing draft, adopted once |
| J-FB / 1 April | Processing fees | Shopify clearing | 3 | New proposal, event FB |
| J-R / 2 April | Customer receivable A | Shopify clearing | 55 | New proposal, completed refund R |
| J-P701 / 2 April | Payouts in transit | Shopify clearing | 376 | New proposal, transfer P701 |
| J-C / 3 April | Shopify clearing | Customer receivable C | 55 | New proposal, event C |
| J-FC / 3 April | Processing fees | Shopify clearing | 2 | New proposal, event FC |
| J-BANK / 3 April | Bank B1 | Payouts in transit | 376 | New proposal; match bank line BANK-P701 |

The packet has seven rows including the existing draft; debits and credits each total **USD 977**. Only six new journals are proposed. Existing invoice/credit-note, capture A and fee FA entries are excluded from the new-posting list. Record human approval per ID, then obtain actual posting receipts and updated ledger detail; the pro forma below is not evidence that posting happened. If any row is rejected, partly posted or its owner changes, reconcile that state before re-running.

### Reconciled result and repeat-run control

- **Clearing:** opening 100 + gross captures 396 − refund 55 − fees 12 − payout 376 = closing **53**, matching the supplied closing statement. From the existing snapshot, 324 + 110 − 3 − 55 − 376 + 55 − 2 also equals 53. Unsettled C is 55 − 2 = 53; no balancing revenue is needed.
- **Bank and transit:** P701 removes 376 from clearing into transit on 2 April. The 3 April bank line clears that same 376 from transit; closing transit is **0**, and the packet's bank increase is **376**. A 2 April cutoff would retain 376 in transit, not claim bank receipt early.
- **Commercial balances:** customer receivables close at **0** after refund R and captures B/C. Net goods/shipping revenue remains **310**, tax liability **31**, and fees **12**. These commercial amounts derive from the approved invoice/credit-note allocations, not the payout. No extra 376 sale is booked.
- **Manifest:** retain I-A/I-B/I-C/CN-R/L-A/L-FA, link adopted D-B and the six new proposals to their eventual ledger IDs, and retain Q-A's cancellation and BANK-P701's match. A replay after all seven approved rows have actually posted and been receipted proposes **zero** new entries. A still-unposted draft or uncertain receipt is held, not assumed complete. Check the ledger/connector/queue inventory again, including partial imports.

```oa-check
name: Shopify complete supplied-file clearing and bank proposal
inputs:
  opening_clearing: 100
  capture_a: 231
  capture_b: 110
  capture_c: 55
  fee_a: 7
  fee_b: 3
  fee_c: 2
  refund: 55
  existing_clearing: 324
  existing_receivables: 110
  invoice_goods: 350
  invoice_shipping: 10
  invoice_tax: 36
  refund_goods: 50
  refund_tax: 5
steps:
  - captures: capture_a + capture_b + capture_c
  - fees: fee_a + fee_b + fee_c
  - payout: opening_clearing + capture_a - fee_a + capture_b - fee_b - refund
  - closing_clearing: opening_clearing + captures - refund - fees - payout
  - ledger_closing: existing_clearing + capture_b - fee_b - refund - payout + capture_c - fee_c
  - unsettled: capture_c - fee_c
  - transit_on_april_2: payout
  - closing_transit: payout - payout
  - bank_increase: payout
  - closing_receivables: existing_receivables - capture_b + refund - capture_c
  - net_revenue: invoice_goods + invoice_shipping - refund_goods
  - closing_tax: invoice_tax - refund_tax
  - packet_debits: capture_b + fee_b + refund + payout + capture_c + fee_c + payout
  - packet_credits: capture_b + fee_b + refund + payout + capture_c + fee_c + payout
  - new_journals: 7 - 1
  - wrong_duplicate_payout_revenue: net_revenue + payout
  - wrong_duplicate_draft_clearing: closing_clearing + capture_b
  - wrong_drop_unsettled: closing_clearing - unsettled
expected:
  captures: 396
  fees: 12
  payout: 376
  closing_clearing: 53
  ledger_closing: 53
  unsettled: 53
  transit_on_april_2: 376
  closing_transit: 0
  bank_increase: 376
  closing_receivables: 0
  net_revenue: 310
  closing_tax: 31
  packet_debits: 977
  packet_credits: 977
  new_journals: 6
  wrong_duplicate_payout_revenue: 686
  wrong_duplicate_draft_clearing: 163
  wrong_drop_unsettled: 0
```

## Mistakes to avoid

7 December 2026: inspect posted entries, connectors and queued work before proposing a payout journal. Adopt an existing correct draft once, keep payout transfers out of revenue, require the bank leg's evidence and retain unsettled clearing. The complete case does not repair or legitimise the original incomplete samples below.

## Retained supplied-data fixtures

These are the original illustrations, retained byte-for-byte inside their code blocks. They are not certified current platform exports, fee schedules or complete accounts. Use the worked control above and the validation method before using any record. A failed example must remain failed, not silently repaired.

```csv
Transaction Date,Type,Order,Card Brand,Card Source,Payout Status,Payout Date,Available On,Amount,Fee,Net,Currency,Checkout,Payment Method,Payout ID
2026-03-15 14:23:45 -0500,charge,#1001,visa,online,paid,2026-03-17,2026-03-17,49.99,1.75,48.24,USD,abc123def456,shopify_payments,pay_1234
2026-03-15 16:10:00 -0500,charge,#1002,mastercard,online,paid,2026-03-17,2026-03-17,129.99,4.07,125.92,USD,ghi789jkl012,shopify_payments,pay_1234
2026-03-16 09:30:22 -0500,charge,#1003,amex,contactless,paid,2026-03-18,2026-03-18,24.99,1.03,23.96,USD,mno345pqr678,shopify_payments,pay_1235
2026-03-16 11:45:00 -0500,refund,#1001,visa,,paid,2026-03-18,2026-03-18,-49.99,0.00,-49.99,USD,,shopify_payments,pay_1235
2026-03-17 08:00:00 -0500,charge,#1004,visa,online,paid,2026-03-19,2026-03-19,299.00,8.97,290.03,USD,stu901vwx234,shopify_payments,pay_1236
2026-03-17 14:15:33 -0500,charge,#1005,mastercard,chip,paid,2026-03-19,2026-03-19,15.00,0.68,14.32,USD,yza567bcd890,shopify_payments,pay_1236
2026-03-18 10:00:00 -0500,dispute,#1002,mastercard,,pending,,,−129.99,15.00,−144.99,USD,,shopify_payments,
```

```csv
Name,Email,Financial Status,Paid at,Currency,Subtotal,Shipping,Taxes,Total,Discount Code,Discount Amount,Lineitem quantity,Lineitem name,Lineitem price,Lineitem sku,Payment Method
#1001,alice@example.com,paid,2026-03-15,USD,39.99,5.00,5.00,49.99,,,1,Wireless Mouse,39.99,WM-001,Shopify Payments
#1002,bob@example.com,paid,2026-03-15,USD,99.99,10.00,20.00,129.99,SAVE10,10.00,1,Mechanical Keyboard,99.99,KB-002,Shopify Payments
#1002,bob@example.com,paid,2026-03-15,USD,99.99,10.00,20.00,129.99,SAVE10,10.00,1,USB-C Hub,29.99,HUB-003,Shopify Payments
```

## Existing review requirement

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional before filing or acting upon.

## Sources

| Official source | Read on | Read scope |
|---|---|---|
| https://help.shopify.com/en/manual/payments/shopify-payments/payouts/view-details | 2026-12-07 | Payout versus transaction export grain; Finance/Payouts single-payout navigation; status versus bank receipt; amount/fee/net/currency and optional-column cautions. Bounded documentation read, no client account or API test. |
| https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders | 2026-12-07 | Order/transaction-history export, continuation rows and actual header definitions; captured-payment limit. No import execution or universal field-position certification. |
| https://help.shopify.com/en/manual/payments/shopify-payments/payouts/payouts-activity-report | 2026-12-07 | Requirements, balance/revenue distinction, currency and excluded activity, summary and activity controls, access and data-delay limitations. |
| https://www.gov.uk/self-employed-records/what-records-to-keep | 2026-11-14 | Read for sales/expense proof, accurate records, distinguishing business transactions and accrual records. |
| https://www.gov.uk/expenses-if-youre-self-employed/legal-financial | 2026-11-14 | Read for business bank/credit-card charges, loan principal exclusion and bad debts/cash-basis distinction for UK sole traders and partners. |
| https://www.gov.uk/guidance/vat-place-of-supply-of-services-notice-741a | 2026-11-14 | Read for sections 2-6 and 13, actual supply, belonging, reverse-charge conditions, input-tax limits and unregistered recipients. |
| https://standards.aasb.gov.au/sites/default/files/2026-11/AASB15_12-14_COMPdec22_07-26.pdf | 2026-11-14 | Read for paragraphs 47 and 105-108,B34-B38 and B44-B47 for third-party collections, receivables/contract liabilities, principal-agent control and unexercised rights. Conditional Australian IFRS-equivalent financial-reporting scope, not worldwide tax law. |
| https://standards.aasb.gov.au/sites/default/files/2025-03/AASB121_08-15_COMPoct23_01-25.pdf | 2026-11-14 | Read for paragraphs 20-23 and 27-30, initial recognition, monetary closing balances and settlement exchange differences; Australian IFRS-equivalent financial reporting, not universal tax translation. |

Not yet confirmed: the live Shopify API/schema, destination import compatibility, unadopted UI/report paths and column variants, region/plan capabilities, pricing and fee/refund conventions, automatic tax/FX behaviour, regulatory status and third-party document acceptance. The following literal table/path inventory records what the old file claimed, only to help locate and compare supplied data. Its fees, codes, timing, default settings and field meanings are historical and must not be treated as 2026 guidance. Known accounting/tax errors are replaced by the method and country boundaries above. No vendor source was used for that historical inventory; the three bounded 7 December reads above do not promote it to current guidance.

### Historical schema and claim inventory, not usable guidance

#### Historical 2 - Export Formats

```text
Historical item CSV (Plain). Use Case: Payments transactions (from Finance > Payouts > View Transactions > Export > Plain CSV). The correct format for accounting.
Historical item CSV for Excel. Use Case: Payments transactions with extra formatting rows. Breaks most import tools , avoid for accounting.
Historical item CSV. Use Case: Orders export (from Orders page > Export). Order-level data with line items.
Historical item PDF. Use Case: Individual order invoices, packing slips.
Historical item Excel (XLSX). Use Case: Financial summary reports.
```

#### Historical Shopify Payments CSV (Plain - Finance > Payouts)

```text
Historical item Transaction Date. Meaning: Timestamp with timezone. Format: YYYY-MM-DD HH:MM:SS ±HHMM (e.g., 2026-03-15 14:23:45 -0500).
Historical item Type. Meaning: Transaction type (see Section 4).
Historical item Order. Meaning: Shopify order number (e.g., #1001). Blank for non-order transactions.
Historical item Card Brand. Meaning: Card brand used (visa, mastercard, amex, etc.). Blank for non-card payments.
Historical item Card Source. Meaning: How the card was used (direct, online, swipe, chip, contactless).
Historical item Payout Status. Meaning: pending, paid, in_transit, failed.
Historical item Payout Date. Meaning: Date the payout was sent to the bank.
Historical item Available On. Meaning: Date the funds become available.
Historical item Amount. Meaning: Transaction amount in settlement currency. Positive for charges, negative for refunds.
Historical item Fee. Meaning: Shopify Payments processing fee. Stored as a POSITIVE number (unlike PayPal which uses negative).
Historical item Net. Meaning: Net amount (Amount - Fee). This is what gets deposited.
Historical item Currency. Meaning: Three-letter ISO code (USD, GBP, EUR, CAD). Uppercase.
Historical item Checkout. Meaning: Shopify checkout token (internal reference).
Historical item Payment Method. Meaning: Payment method type (shopify_payments, manual, gift_card, etc.).
Historical item Payout ID. Meaning: Identifier linking to a specific bank payout.
```

#### Historical Shopify Orders Export CSV

```text
Historical item Name. Meaning: Order number (e.g., #1001).
Historical item Email. Meaning: Customer email address.
Historical item Phone. Meaning: Customer phone number.
Historical item Financial Status. Meaning: paid, authorized, partially_paid, partially_refunded, refunded, pending, voided.
Historical item Paid at. Meaning: Date payment was captured.
Historical item Fulfillment Status. Meaning: fulfilled, partial, unfulfilled, restocked.
Historical item Fulfilled at. Meaning: Date order was shipped.
Historical item Currency. Meaning: Order currency (ISO code).
Historical item Subtotal. Meaning: Order total before shipping and taxes.
Historical item Shipping. Meaning: Shipping amount charged.
Historical item Taxes. Meaning: Total tax amount.
Historical item Total. Meaning: Grand total (Subtotal + Shipping + Taxes - Discounts).
Historical item Discount Code. Meaning: Discount code applied (if any).
Historical item Discount Amount. Meaning: Discount value applied.
Historical item Shipping Method. Meaning: Shipping method name.
Historical item Created at. Meaning: Order creation timestamp.
Historical item Lineitem quantity. Meaning: Quantity of the line item.
Historical item Lineitem name. Meaning: Product name.
Historical item Lineitem price. Meaning: Unit price of the line item.
Historical item Lineitem sku. Meaning: Product SKU.
Historical item Lineitem requires shipping. Meaning: true/false.
Historical item Lineitem taxable. Meaning: true/false.
Historical item Lineitem fulfillment status. Meaning: fulfilled/unfulfilled.
Historical item Billing Name. Meaning: Customer billing name.
Historical item Billing Address1. Meaning: Billing street address.
Historical item Billing City. Meaning: Billing city.
Historical item Billing Province. Meaning: Billing state/province.
Historical item Billing Country. Meaning: Billing country.
Historical item Billing Zip. Meaning: Billing postal code.
Historical item Payment Method. Meaning: How the order was paid.
Historical item Payment ID(s). Meaning: Unique payment IDs for matching to Shopify Payments data.
```

#### Historical Shopify Payments CSV types

```text
Historical item charge. Meaning: Successful payment collected from customer
Historical item refund. Meaning: Full or partial refund to customer
Historical item dispute. Meaning: Chargeback initiated by cardholder
Historical item reserve_payout. Meaning: Funds released from Shopify's reserve
Historical item adjustment. Meaning: Manual adjustment by Shopify
Historical item payout. Meaning: Transfer to merchant's bank account
```

#### Historical Orders CSV Financial Status values

```text
Historical item paid. Meaning: Fully paid
Historical item authorized. Meaning: Card authorized but not captured
Historical item partially_paid. Meaning: Deposit or partial payment received
Historical item partially_refunded. Meaning: Some items refunded
Historical item refunded. Meaning: Fully refunded
Historical item pending. Meaning: Awaiting payment
Historical item voided. Meaning: Authorization voided
```

#### Historical 5 - Fee Structure

```text
Historical item Shopify Payments (online, domestic). Typical Rate: 2.9% + $0.30 (Basic), 2.6% + $0.30 (Shopify), 2.4% + $0.30 (Advanced); How It Appears: Positive value in Fee column per charge row
Historical item Shopify Payments (in-person). Typical Rate: 2.7% + $0.00 (Basic), 2.5% + $0.00 (Shopify), 2.4% + $0.00 (Advanced); How It Appears: Positive value in Fee column
Historical item International card surcharge. Typical Rate: +1.5%; How It Appears: Added to base fee
Historical item Currency conversion fee. Typical Rate: +1.5%; How It Appears: Added when customer currency ≠ store currency
Historical item Chargeback fee. Typical Rate: $15 (US); How It Appears: Separate charge on the dispute row
Historical item Third-party payment provider fee. Typical Rate: 2% / 1% / 0.5%; How It Appears: Not in Payments CSV , billed separately by Shopify
Historical item Shopify subscription. Typical Rate: $39 to 399/month; How It Appears: Not in transaction exports , billed to account
Historical item Refund fee. Typical Rate: Processing fee NOT returned; How It Appears: Original Fee remains; no fee on refund row
```

#### Historical 7 - Multi-Currency Handling

```text
Historical item Single-currency store. How It Appears: All transactions in one currency. Currency column is consistent.
Historical item Multi-currency store (Shopify Payments). How It Appears: Amount and Fee are in the store's settlement (payout) currency. Customer may have paid in a different currency.
Historical item Customer-facing currency. How It Appears: Not visible in the Payments CSV. Available in the Orders CSV via Currency column.
Historical item Exchange rate. How It Appears: Not shown in CSV exports. Shopify converts at its own rate (includes 1.5% conversion fee).
Historical item International pricing. How It Appears: Shopify Markets may show different prices per country. The Orders CSV shows what the customer paid in their currency; the Payments CSV shows the settlement amount.
```

#### Historical navigation and API descriptions

```text
### Shopify Payments CSV (Plain , Finance > Payouts)
Shopify can be configured to collect taxes automatically based on product taxability and customer location. Tax amounts in the Orders CSV reflect what was actually charged. For detailed tax reporting by jurisdiction, use Shopify's Tax report in Finance > Reports, not the Orders CSV.
1. **Orders CSV vs Payments CSV confusion.** Users often export from Orders instead of Finance > Payouts. The Orders CSV does not include processing fees and does not match bank deposits.
```

#### Historical tax-field names, definitions require actual supplied mapping

- Taxes (historical location Orders CSV); retain as an investigation field, not proof of tax treatment.
- Lineitem taxable (historical location Orders CSV); retain as an investigation field, not proof of tax treatment.
- Billing Country (historical location Orders CSV); retain as an investigation field, not proof of tax treatment.
- Billing Province (historical location Orders CSV); retain as an investigation field, not proof of tax treatment.
- Currency (historical location Both CSVs); retain as an investigation field, not proof of tax treatment.
- Tax lines (not in CSV) (historical location Shopify admin/API); retain as an investigation field, not proof of tax treatment.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-11. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `shopify-integration` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/shopify-integration. If neither is available, confirm every figure against the official source pages cited above before relying on it.
