---
name: canada-gst-hst
description: "Use this skill whenever asked to prepare, review, or classify transactions for a Canadian GST/HST return (Form GST34) for a self-employed individual or small business in Canada. Trigger on phrases like \"prepare GST return\", \"file HST\", \"Canadian sales tax\", \"GST/HST return\", \"Form GST34\", \"input tax credits\", \"ITC claim\", or any request involving Canadian GST/HST filing. Also trigger when classifying transactions for GST/HST purposes from bank statements, invoices, or other source data. This skill covers federal GST and harmonized HST provinces only under the regular method. Quebec QST, Saskatchewan PST, Manitoba RST, British Columbia PST, Quick Method, and simplified method for charities are in the refusal catalogue. MUST be loaded alongside vat-workflow-base v0.1 or later (for workflow architecture). ALWAYS read this skill before touching any Canadian GST/HST work. Includes commercial-rideshare registration and actual-tax employee reimbursements under ETA175."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/canada-gst-hst"
  jurisdiction: "CA"
  tax_year: "2026"
  last_updated: "2026-12-08"
  reviewed_by: "Nathan Wiebe"
---

# Canada GST HST

## Canada GST/HST Return Skill (Form GST34) v2.4

## Section 1 — Quick reference

**Read this whole section before classifying anything. The workflow runbook is in `vat-workflow-base` Section 1 — follow that runbook with this skill providing the country-specific content.**

**Quick reference field table**

| Field | Value |
| --- | --- |
| Country | Canada |
| Federal GST rate | 5%  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |
| HST rates by province | ON 13%, NS 14% (effective Apr 1 2025), NB 15%, NL 15%, PE 15%  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |
| GST-only provinces | AB, BC, SK, MB, QC, NT, NU, YT (5% GST; BC/SK/MB/QC have separate provincial sales taxes)  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |
| Zero rate | 0% only where the specific Schedule VI entry applies; see Section 5.4. [165(3)](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-165.html) |
| Exempt | Apply the particular Schedule V entry and its conditions; see Section 5.5. [123](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-123.html) |
| Return form | GST34 (GST/HST Return for Registrants) |
| Filing portal | CRA My Business Account (canada.ca) |
| Authority | Canada Revenue Agency (CRA) |
| Currency | CAD only |
| Filing frequencies | Obtain the actual CRA-assigned period and elections. Ordinary annual eligibility uses the section 249 threshold not exceeding CAD 1,500,000; the ordinary monthly threshold is over CAD 6,000,000, with quarterly periods otherwise, subject to 245/247/248 and effective elections. The 249 threshold annualizes the relevant prior fiscal year and includes associates; it excludes financial services, capital-real-property sales, Part V Schedule VI supplies and business goodwill as specified there. [245](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-245.html); [248](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-248.html); [249](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-249.html) |
| Deadline | Monthly/quarterly: one month after period end; ordinary annual: three months after fiscal year-end. June 15 filing / April 30 payment applies to an annual-filer individual with business income, a December 31 year-end and an income-tax filing-due date of June 15 under 238(1)(a)(ii); weekends/recognized holidays move the deadline to the next business day. [dates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/file-gst-hst-return/reporting-requirements-deadlines.html). |
| Small supplier threshold | $30,000 in any single calendar quarter or in the last four consecutive calendar quarters (ETA s.148) |
| Companion skill (Tier 1, workflow) | **vat-workflow-base v0.1 or later — MUST be loaded** |
| Contributor | Open Accounting Skills Community |

**Key GST34 lines**

These are official working-copy line references. The working copy is for records, not for filing or payment. Use the actual return interface: the electronic instructions calculate105 from 103/104 and108 from 106/107; TELEFILE omits some component fields. [Working copy](https://www.canada.ca/content/dam/cra-arc/migration/cra-arc/tx/bsnss/tpcs/gst-tps/bspsbch/rtrns/wrkngcp-eng.pdf); [CRA instructions](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/instructions-preparing-return.html).

| Line | Meaning |
| --- | --- |
| 101 | Total sales and other revenue, excluding GST/HST, provincial sales tax and amounts reported on an earlier return; see Section 5.14. |
| 103 | GST/HST collected or collectible |
| 104 | Adjustments to GST/HST (e.g., bad debt recovery, change-in-use) |
| 105 | Total GST/HST and adjustments (= 103 + 104) |
| 106 | Input tax credits (ITCs) |
| 107 | Adjustments deducted in determining net tax, including eligible bad-debt relief; not a recaptured-ITC debit. [lines](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/instructions-preparing-return.html). |
| 108 | Total ITCs and adjustments (= 106 + 107) |
| 109 | Net tax (= 105 − 108), before other credits and debits; use 113C for the final payable/refundable balance. [Working copy](https://www.canada.ca/content/dam/cra-arc/migration/cra-arc/tx/bsnss/tpcs/gst-tps/bspsbch/rtrns/wrkngcp-eng.pdf) |
| 110 | Instalments paid |
| 111 | Rebates only where the rebate form permits claiming them on this line. [Working copy](https://www.canada.ca/content/dam/cra-arc/migration/cra-arc/tx/bsnss/tpcs/gst-tps/bspsbch/rtrns/wrkngcp-eng.pdf) |
| 112 | Total other credits (= 110 + 111) |
| 113A / 113B / 113C | 113A = 109 − 112; 113B = 205 + 405; final balance 113C = 113A + 113B. [form](https://www.canada.ca/content/dam/cra-arc/migration/cra-arc/tx/bsnss/tpcs/gst-tps/bspsbch/rtrns/wrkngcp-eng.pdf). |
| 114 | Refund claimed when final line 113C is negative |
| 115 | Amount owing when final line 113C is positive |

**Ordinary non-zero-rated GST/HST supplies: standard rates after establishing the province**

| Province/Territory | Rate | Components | Effective |
| --- | --- | --- | --- |
| Alberta (AB) | 5% | GST only | —  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |
| British Columbia (BC) | 5% GST | Separate PST is outside this return | —  [ETA165](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-165.html) |
| Manitoba (MB) | 5% GST | Separate RST is outside this return | —  [ETA165](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-165.html) |
| New Brunswick (NB) | 15% HST | Harmonized | —  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |
| Newfoundland & Labrador (NL) | 15% HST | Harmonized | —  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |
| Northwest Territories (NT) | 5% | GST only | —  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |
| Nova Scotia (NS) | 14% HST | Harmonized | Apr 1, 2025  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |
| Nunavut (NU) | 5% | GST only | —  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |
| Ontario (ON) | 13% HST | Harmonized | —  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |
| Prince Edward Island (PE) | 15% HST | Harmonized | —  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |
| Quebec (QC) | 5% GST | Separate QST is outside this return | —  [ETA165](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-165.html) |
| Saskatchewan (SK) | 5% GST | Separate PST is outside this return | —  [ETA165](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-165.html) |
| Yukon (YT) | 5% | GST only | —  [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) |

**Conservative defaults**

| Ambiguity | Default |
| --- | --- |
| Unknown rate on a sale | Hold the rate and affected return allocation until place of supply is established; do not default to Ontario. [place](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-place-supply.html). |
| Unknown GST/HST status of a purchase | Obtain the invoice and applicable rule before claiming an ITC |
| Unknown province of supply | Obtain supply/delivery/recipient-address evidence; registration province alone is insufficient. [place](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-place-supply.html). |
| Unknown business-use proportion (vehicle, phone, home office) | Establish and document the applicable use test before claiming |
| Unknown whether personal or business expense | Obtain the purpose/use evidence before allocating tax |
| Unknown blocked-input status (club dues, personal) | Apply the actual restriction and its exceptions |
| Unknown whether transaction is in scope | Establish the supply and scope before allocating |

## Section 2 — Required inputs and refusal catalogue

### Required inputs

**Minimum viable** — a usable bank/payment-account statement for the full period in CSV, PDF or pasted text, plus the sales and purchase records needed to establish the tax treatment and tax point. Inspect the supplied format rather than assuming a provider-specific layout.

**Recommended** — sales invoices for the period, especially for exports/interprovincial supplies, the GST/HST account number and purchase documents for every claimed ITC. The statutory documentation tiers are under CAD 100, CAD 100–499.99 and CAD 500 or more (Section 5.6). [docs](https://laws-lois.justice.gc.ca/eng/regulations/SOR-91-45/section-3.html).

**Ideal** — complete sales journal, purchase journal, prior period GST34, Quick Method election (if applicable — but then R-CA-3 fires).

**Refusal policy if minimum is missing — SOFT WARN.** If no bank statement is available at all, hard stop. A bank-only working paper is provisional: hold every unsupported ITC and unestablished place-of-supply conclusion. The reviewer brief must identify the missing invoice/source documents for each affected claim; no internal review threshold excuses the statutory information requirements. [docs](https://laws-lois.justice.gc.ca/eng/regulations/SOR-91-45/section-3.html); [itc](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/input-tax-credit.html).

### Canada-specific refusal catalogue

These are scope referrals, not a substitute for a transaction’s statutory classification. For any triggered case below, check this with one of our partner accountants.

- **R-CA-1 — Quebec QST / Quebec-specific filing routes:** QST is outside this CRA GST34 workflow. For a Quebec-based filer, establish the correct filing route with the partner before preparing the return.
- **R-CA-2 — Provincial sales taxes:** BC PST, Saskatchewan PST and Manitoba RST calculations/returns are outside this federal GST/HST workflow.
- **R-CA-3 — Quick Method:** this skill uses the regular method; obtain the actual election rather than assuming the method.
- **R-CA-4 — Special charity/NPO/public-service-body calculations:** their special net-tax methods and rebates are outside this ordinary-business workflow.
- **R-CA-5 — Indigenous-specific treatment:** obtain the relevant facts and refer rather than assigning an exemption from a name or address.
- **R-CA-6 — Closely related group elections:** refer the group’s special intercompany treatment.
- **R-CA-7 — Non-resident simplified-regime returns:** do not prepare those returns with this skill. An ordinary registrant’s purchases from such a supplier follow Section 3.8.
- **R-CA-8 — Real-property transactions:** self-supply, property change-of-use and rebate calculations require the partner’s applicable treatment before their resulting amounts enter the working paper.

## Section 3 — Classify the supply, not the supplier name

A bank description is an evidence lead, not a tax determination. Use the invoice, contract, tax point, registration details, commercial use and applicable statutory provision before allocating tax. ETA 169(4) requires “sufficient evidence” before the credit is claimed; section 169(1) limits the credit by commercial use. [169](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-169.html).

### 3.1 Canadian banks

Identify the actual fee or financial transaction. A financial service within ETA 123(1), after its exclusions, is exempt under Schedule V Part VII section 1 unless included in Schedule VI Part IX. A bank name alone establishes neither classification. For an unfamiliar fee or an export of financial services, check this with one of our partner accountants. [123](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-123.html); [Schedule V](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-sched200860.html).

### 3.2 Government and statutory bodies

Obtain the tax notice, assessment, fee invoice or grant agreement and reconcile the payment. A government payee is not sufficient evidence of a particular supply or tax treatment.

### 3.3 Utilities and telecommunications

Use the actual invoice and supply location. Separate commercial use from private use before considering an ITC; do not assign a rate from a utility or telephone company’s name.

### 3.4 Insurance

Separate the insurance contract from any additional service or charge. For a classification beyond the verified ordinary rules in this skill, check this with one of our partner accountants.

### 3.5 Post and logistics

Obtain the postage or courier invoice, delivery details and applicable supply rule. Standard letter mail is not categorically exempt: CRA’s Ontario stamp example charges Ontario HST. [CRA postage](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-place-supply.html).

### 3.6 Transport

Municipal transit qualifying under Schedule V Part VI sections 1 and 24 is exempt: the defined service is public passenger transportation, or an exclusive right to use it, supplied by a qualifying transit authority; charters and tour services are excluded. Section 24 excludes supplies made to a transit authority and separately covers the specified passenger rights and Minister-designated services. For a reseller, transit-authority transaction, international journey, charter or tour, check this with one of our partner accountants. Do not infer zero-rating from a carrier’s name or the word “international”. [Schedule V](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-sched200860.html).

### 3.7 Food retail

Separate invoice lines and establish the business purpose. A supermarket or restaurant name does not identify a Schedule VI product or establish an eligible business meal; use Section 5.10 for the ordinary meal rule.

### 3.8 Non-resident software and services

Establish the actual supplier and registration regime from the invoice and supporting records. Apply Section 5.7 to the actual supply and use.

A normal GST/HST registrant cannot claim an ITC for a charge under the simplified digital-economy regime. ETA 211.17(1) prohibits an “input tax credit”; the section’s specified refund/correction exceptions are separate. Give the supplier the recipient’s normal registration details and address an incorrect charge with the supplier. [211.17](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-211.17.html).

### 3.9 Domestic software and suppliers

Check the actual invoice, place of supply, registration and eligible use. A supplier’s headquarters does not determine the customer’s tax rate.

### 3.10 Payment processors

Separate settlement principal, the merchant’s sales, fees, hardware and subscriptions. Do not classify all Interac, Stripe, PayPal or other processor fees as exempt. ETA 123(1), financial-service paragraph (r.6), excludes the specified payment-card-network-operator authorization, clearing/settlement and related services, other than a prescribed service. This does not classify every merchant-acquirer fee. For a fee requiring a separate financial-service analysis, check this with one of our partner accountants. [123](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-123.html).

### 3.11 CRA payments and refunds

Match the amount to the account notice and ledger. Separate tax settlements, refunds, grants and any consideration for supplies rather than applying one treatment to every CRA-labelled entry.

### 3.12 Professional services

Check the service, invoice and commercial use. An accountant’s, lawyer’s or consultant’s title does not establish the customer’s ITC entitlement. Apply Sections 5.6 and 5.9.

### 3.13 Payroll

Reconcile the payroll run to the payroll records and identify any separate processing-service invoice. A payment processor’s name alone does not distinguish wages from fees.

### 3.14 Property and rent

Obtain the lease, invoices and occupancy/use facts. Do not default an unidentified payment to commercial, taxable or ITC-eligible rent. For the applicable residential, short-stay, condominium or real-property exemption, check this with one of our partner accountants.

### 3.15 Internal transfers and owner transactions

Match both sides of a proposed own-account transfer and reconcile the owner/loan accounts. Confirm whether an unidentified receipt or payment is a sale, loan, draw or supplier transaction. A cash withdrawal needs evidence of the eventual expense.

## Section 4 — Worked examples

These six examples preserve the transactions in a hypothetical bank statement of an Ontario-based self-employed software consultant. Where an invoice or use evidence is absent, the result remains a provisional working-paper entry.

### Example 1 — Non-resident SaaS, commercial-use exclusion (Notion)

`2026-04-03 ; NOTION LABS INC ; DEBIT ; Monthly subscription ; USD 16.00 ; CAD 21.89`

Retain the hypothetical USD16.00 / CAD21.89 invoice. Assume the Ontario consultant is a normal regular-method registrant, not a financial institution or special-method registrant; the supply is an ordinary service made outside Canada, with no charged GST/HST and exclusively commercial use. The ordinary service is excluded from imported taxable supplies under s.217: no federal imported-service tax on 405 and no ITC for tax that was neither charged nor payable. On these ordinary regular-method, non-financial, exclusively commercial assumptions, there is also no provincial imported-supply charge under 218.1; the 220.08(3)/Schedule X Part II section 1 exclusion also applies if the separate interprovincial rule is relevant. Section 5.7 states the operative conditions. CAD 21.89 × 13% = CAD 2.85 is arithmetic only, not a liability. If the commercial-use exclusion fails, determine the imported-supply liability and ITC separately before allocating it. [217](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-217.html); [rc](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/rc4022/general-information-gst-hst-registrants.html).

**Output table**

| Date | Counterparty | Gross | Net | GST/HST | Rate | Line (self-assess) | Line (ITC) | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-03 | NOTION LABS INC | -21.89 | -21.89 | 0 | — | — | — | Y | Confirm the stated supply/use assumptions | No federal or provincial self-assessment on those assumptions. [ETA s.217](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-217.html) |

### Example 2 — Domestic purchase with HST (Shopify)

`2026-04-10 ; SHOPIFY COMMERCE INC ; DEBIT ; Monthly plan ; -49.00 ; CAD`

Assume the hypothetical invoice supports 13% Ontario HST under the applicable place-of-supply rule, normal supplier registration and exclusively eligible commercial use. CAD 49.00 is HST-inclusive: net = 49.00 / 1.13 = 43.36 and HST = 5.64, claimable on 106 if the documentation conditions are met. The supplier’s headquarters alone does not establish the rate. [place](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-place-supply.html); [itc](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/input-tax-credit.html).

**Output table**

| Date | Counterparty | Gross | Net | GST/HST | Rate | Line | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-10 | SHOPIFY | -49.00 | -43.36 | -5.64 | 13% HST | 106 | N | — | — |

```oa-check
name: Ontario software invoice, supported 13% inclusive tax
inputs:
  gross: 49
  rate: 0.13
steps:
  net: round(gross / (1 + rate), 2)
  tax: gross - net
expected:
  net: 43.36
  tax: 5.64
```

### Example 3 — Entertainment, restricted ITC

`2026-04-15 ; THE KEG STEAKHOUSE ; DEBIT ; Client dinner ; -285.00 ; CAD`

For an ordinary eligible business meal, ETA 236 gives the corresponding adjustment and CRA permits the methods in Section 5.10: ordinary net GST/HST recovery is 50%. [ETA s.236](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-236.html). Without the business-purpose and invoice evidence, claim no ITC in the provisional working paper; this does not establish that the actual expense is personal or that no tax was charged. If confirmed as eligible business entertainment, the ordinary result is 50% net GST/HST recovery.

**Output table**

| Date | Counterparty | Gross | Net | GST/HST | Rate | Line | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-15 | THE KEG STEAKHOUSE | -285.00 | Awaiting invoice | Awaiting invoice | Awaiting invoice | No ITC claimed | Y | Q1 | Purpose/invoice evidence required. [169(4)](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-169.html) |

### Example 4 — Capital asset (computer purchase)

`2026-04-18 ; APPLE STORE YORKDALE ; DEBIT ; MacBook Pro 16 ; -3,729.00 ; CAD`

CAD 3,729 including 13% HST: net = 3,729 / 1.13 = 3,300.00 and HST = 429.00. Assume the documented computer is used primarily in commercial activities and meets the ordinary capital-personal-property ITC conditions under s.199; on those assumptions, claim 429.00 on 106. A passenger vehicle instead requires the separate entity/use rules in Section 5.8; do not apply this computer result to a mixed-use vehicle. [199](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-199.html); [201](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-201.html); [202](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-202.html).

**Output table**

| Date | Counterparty | Gross | Net | GST/HST | Rate | Line | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-18 | APPLE STORE | -3,729.00 | -3,300.00 | -429.00 | 13% HST | 106 [ETA s.199](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-199.html) | N | — | — |

```oa-check
name: Computer invoice, supported 13% inclusive tax
inputs:
  gross: 3729
  rate: 0.13
steps:
  net: round(gross / (1 + rate), 2)
  tax: gross - net
expected:
  net: 3300
  tax: 429
```

### Example 5 — Export sale (zero-rated)

`2026-04-22 ; ACME CORP USA ; CREDIT ; Invoice CA-2026-018 IT consulting March ; +5,500.00 ; CAD`

Retain the hypothetical CAD 5,500 IT-consulting receipt. Consulting/advisory services fall under Schedule VI, Part V, s.23 if its conditions and exclusions are satisfied; s.5 instead concerns agency/arranging services. For this conditional example, assume the recipient is non-resident, the supply is IT consulting and none of the four section 23 exclusions listed in Section 5.4 applies; obtain that evidence for an actual client before using zero-rating. Under that conditional scenario, report 5,500 on 101 only if it is revenue of the actual reporting period and was not already reported, and no output tax on 103; the April receipt alone does not assign the March services to an April return; related ITCs still need commercial-use and documentation support. [Schedule VI Part V s.23](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-sched201390.html); [itc](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/input-tax-credit.html).

**Output table**

| Date | Counterparty | Gross | Net | GST/HST | Rate | Line | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-22 | ACME CORP USA | +5,500.00 | +5,500.00 | 0 | 0% | 101, if revenue of this reporting period (zero-rated) | Y | Q2 (HIGH) | "Verify non-resident status and zero-rating conditions"  [PartV23](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-sched201390.html) |

### Example 6 — Vehicle costs, restricted ITC

`2026-04-28 ; PETRO-CANADA ; DEBIT ; Fuel ; -92.00 ; CAD`

For ordinary operating fuel, section 169(1)(c) uses the eligible commercial-use share; do not apply the passenger-vehicle acquisition formula to fuel. Establish the invoice tax and support the commercial-use share with usage records. A supported 60% eligible commercial share gives 60% of otherwise eligible fuel tax. Until the evidence is obtained, claim no ITC in the provisional working paper; do not infer personal use or zero invoice tax. [169](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-169.html).

**Output table**

| Date | Counterparty | Gross | Net | GST/HST | Rate | Line | Default? | Question? | Excluded? |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-28 | PETRO-CANADA | -92.00 | Awaiting invoice | Awaiting invoice | Awaiting invoice | No ITC claimed | Y | Q3 | Invoice and eligible commercial-use evidence required. [169(4)](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-169.html) |

## Section 5 — Rules used by this workflow

### 5.1 Federal GST

For an ordinary taxable supply made in Canada, ETA 165(1) imposes 5% on the consideration, subject to the Act’s exceptions. Zero-rated supplies instead have the 0% rate under 165(3); do not charge 5% merely because a supply is taxable. [165](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-165.html).

### 5.2 HST

In a participating province,165(2) adds its provincial part to the federal part. Ontario’s 8% provincial part gives 13% combined; the prescribed 9% for Nova Scotia gives 14%, and the prescribed 10% for New Brunswick, Newfoundland and Labrador and Prince Edward Island gives 15%. The prescribed rates take priority over the Schedule VIII fallback under 123(1), definition “tax rate”. Report the combined HST on the federal return. [Ontario/Schedule VIII](https://laws-lois.justice.gc.ca/eng/acts/E-15/page-123.html#h-201840); [NS](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-33.6.html); [NB](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-33.4.html); [NL](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-33.5.html); [PEI](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-33.3.html).

### 5.3 Place of supply

Identify the supply type before selecting its rule. For a general service within SOR/2010-117 section 13(1), use the sole Canadian home/business recipient address obtained in the ordinary course, or, if there is more than one, the one most closely connected to the supply; otherwise use the Canadian recipient address obtained in the ordinary course that is most closely connected with the supply. Do not use the supplier’s headquarters or an unsupported customer-province default. Use the digital-supply and computer-related-service rules below before treating a subscription as a general service. The ordinary no-address fallback is supplied below; special services under14–17, goods, property-specific rights and transportation still require their applicable tests. [13](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-13.html).

#### Digital business supplies: classify before selecting the province

For a focused software/digital-service question, obtain the contract, supplier's actual registration regime, recipient and agreement, rights permitted by the contract, supplier-obtained addresses, service/use locations and relevant subscription periods. A bank description or “SaaS” label is insufficient. The return-preparation document requirements remain in Section2; the following rules can explain a focused transaction without inventing its facts.

Use this ordinary profile for **taxable, non-zero-rated supplies made in Canada under the regular GST/HST regime**, after establishing the applicable national place-of-supply and any overriding deeming rules. It does not establish a non-resident platform's registration, carrying-on-business or simplified-regime obligations. Being a business customer alone gives no zero rate or exemption. For non-resident purchases, also retain Sections3.8/5.7; a place-of-supply conclusion is not an ITC award. [CRA3-3-2, paragraphs4–6,19,54–61](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-3-2/place-supply-province-overview.html).

| What the contract actually supplies | Classification and next rule | Official source |
|---|---|---|
| Downloaded software/digitized product, a right to copy or access an existing digital product, or a subscription providing such rights | Normally intangible personal property (**IPP**); assess the rights and predominant element, not the delivery medium | [CRA electronic supplies](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-specific-situations/e-commerce.html) |
| Online technical support by a technician | Normally a service; where support is incidental and the main object is software updates, it is normally IPP. Online technical documents/troubleshooting databases are also normally IPP | [CRA maintenance/support](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-specific-situations/e-commerce.html) |
| Application/website hosting or data warehousing | Normally a service; screen the computer-related-service rule below before using13 | [CRA hosting](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-specific-situations/e-commerce.html) |
| Specific human work for a specific customer, with no transferred rights or only incidental rights | Normally a service; use the applicable service rule after screening specific rules | [CRA services](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-specific-situations/e-commerce.html); [CRA characterization](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-3-2/place-supply-province-overview.html) |

For a bundle, establish whether there is one economic supply or genuinely separate supplies. Do not artificially split one supply or mistake the supplier's inputs for supplies to the customer. Where rights are the predominant element the supply is likely IPP; incidental rights may instead accompany a service. Uncertain mixed or telecom classification is held, not automatically assigned to the cheapest branch. [CRA3-3-2, paragraphs20–31,42–49](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-3-2/place-supply-province-overview.html).

**Canada before province:** in the ordinary cases covered by ETA142, IPP that may be used wholly or partly in Canada meets142(1)(c)(i); an ordinary service performed wholly or partly in Canada meets142(1)(g). IPP that may not be used in Canada and an ordinary service performed wholly outside Canada have the corresponding142(2)(c)/(g) rules. These are subject to the applicable special national rules:142(1) expressly names143,144 and179; related-property/services, prescribed services, non-resident deeming and other special populations are not determined by this profile. Do not infer “made in Canada” from a Canadian billing address alone. If made outside Canada, do not assign a province under this method; examine imported-supply rules separately. [142](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-142.html?txthl=whole); [CRA national gateway](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-3-2/place-supply-province-overview.html).

ETA144.1 links Canadian supplies to ScheduleIX; **PartIX section3 of ScheduleIX overrides the other Parts where a supply is prescribed to be made in a province**. Apply the regulations' applicable rules rather than an old place-of-negotiation shortcut from ScheduleIX PartIII. For an IPP licence covered by136.1(1), CRA explains that separate supplies arise for each lease interval, deemed made on the earliest of the interval's first day, when its attributable payment becomes due, and when it is paid. Apply the province test to each established interval; a monthly charge alone does not establish the legal supply/interval. [144.1](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-144.1.html); [ScheduleIX PartIX3](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-sched201849.html); [CRA3-3-5, paragraphs17–19](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-3-5/plc-sppl-prvnc-gnrl-rls-ntngbl-prsnl-prprt.html).

#### Ordinary software/IP rights: allowed use, then the ordered address rules

SOR/2010-117 section2 defines **Canadian rights** as “that part of the property that can be used in Canada”. Establish where use is **permitted**, from the agreement and nature of the rights, rather than where employees happened to log in. No restriction can mean rights can be used anywhere in Canada; it does not mean the rights are confined to the customer's current office. [Definitions](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-2.html?txthl=service+canada); [CRA3-3-5, paragraphs13–16,20–21](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-3-5/plc-sppl-prvnc-gnrl-rls-ntngbl-prsnl-prprt.html).

Screen specific rules first:5 excludes IPP governed by ScheduleIX PartsVII/VIII (postage/telecommunications);9/10 and22 cover applicable real-property, tangible-property and passenger-transport rights. The table below is the residual ordinary IPP profile, not an award for those special rights. [5](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-5.html); [CRA3-3-5, paragraphs9–12,24](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-3-5/plc-sppl-prvnc-gnrl-rls-ntngbl-prsnl-prprt.html).

| Established permitted-use profile | Apply in order | Official source |
|---|---|---|
| Canadian rights can only be used primarily in non-participating provinces | Section7 makes the supply in a non-participating province; this branch does not itself select a particular one or determine QST/PST | [7](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-7.html) |
| Canadian rights can only be used primarily in participating provinces | First6(1): select a participating province only if an equal or greater proportion of those Canadian rights **cannot** be used in another participating province. Otherwise apply6(2)(a), then(b), then(c) as below | [6](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-6.html) |
| Canadian rights can be used otherwise than only primarily in, and otherwise than only primarily outside, participating provinces (including unrestricted Canadian use) | Apply8(a), then(b), then(c) as below; this can produce a participating or non-participating province | [8](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-8.html) |

CRA describes primarily for these **IPP permitted-use** rules as more than50%; do not import an actual-login/seat-count allocation or use that percentage to replace the legal rights analysis. Unlimited rights in several participating provinces do not establish a unique6(1) province. [CRA3-3-5, paragraphs25–29,58](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-3-5/plc-sppl-prvnc-gnrl-rls-ntngbl-prsnl-prprt.html).

1. **In-person rule before address:**6(2)(a)/8(a) requires ALL of consideration **CAD300 or less**, supply through a specified location of the supplier in the relevant province, presence of an individual who is or acts for the recipient, and IPP usable in that province. Section2 defines specified location as a permanent establishment or vending machine; the underlying legal establishment classification must be supported. An online purchase or automatic renewal is not made in the person's physical presence merely because the price is below300. [6](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-6.html); [8](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-8.html); [2](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-2.html?txthl=service+canada).
2. **If(a) does not determine the province, use(b)'s actual hierarchy.** From addresses obtained by the supplier in the ordinary course: sole Canadian home/business address; if more than one, the home/business address most closely connected to the supply; otherwise the Canadian recipient address most closely connected. The selected address must be in the province and the IPP must be usable there. For6(2)(b), it must also be a **participating** province. A billing address is not automatically the statutory winner; use the hierarchy. Unknown supplier-obtained addresses are not proof no qualifying address exists. [6(2)(b)](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-6.html); [8(b)](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-8.html).
3. **Only if neither(a) nor(b) determines it, use(c).** For6(2)(c), select the highest applicable provincial tax rate among the participating provinces where the IPP can be used;8(c) compares the provinces where it can be used. If this leaves multiple participating provinces with the same highest rate,11 selects the one containing the supplier's business address **most closely connected with the supply**, or, if that address is outside the tied provinces, the tied province closest in proximity to that address, determined reasonably. Do not guess a proximity result or replace an unknown earlier condition with this fallback. The ordinary rates/defined-rate hierarchy in Section5.2 and below remain unchanged. [6](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-6.html); [8](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-8.html); [11](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-11.html).

For unrestricted, electronically purchased software with one supplier-obtained Canadian business address in Ontario,8(b) can therefore select Ontario even if the supplier is elsewhere. A licence usable only in Ontario can instead be selected by6(1) even where the customer's mailing address is Quebec. Rights limited to non-participating provinces follow7. These are conditional legal routes, not a classification of any original named bank transaction. [6–8](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-3-5/plc-sppl-prvnc-gnrl-rls-ntngbl-prsnl-prprt.html).

#### Computer-related services and Internet access: final recipient, not a licence label

Section2 defines computer-related service as either technical support supplied through telecommunications relating to operation/use of hardware/software, or a service involving electronic storage **and** computer-to-computer transfer of information. A final recipient acquires the service/access otherwise than for supplying it to another person. Determine the legal recipient/resupply chain; do not count employees or software seats as separate final recipients without that analysis. [2](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-2.html?txthl=service+canada).

**Section32 overrides the otherwise applicable place rules for the covered computer-related service/Internet access.** For one final recipient acquiring under an agreement with the supplier or another supplier,32(1)(a) selects its single ordinary usage location in a province if the supplier either maintains enough information to determine it **OR** normally obtains enough information to determine it. In any other established case,32(1)(b) uses the mailing address of the **recipient of the particular supply**. Do not substitute13's ordinary-course address hierarchy or supplier headquarters. An unknown usage/information predicate is a missing fact, not an automatic negative branch. [32](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-32.html); [CRA computer-related services](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-specific-situations/e-commerce.html).

For multiple final recipients,32(2)(a) requires, for **each**, an agreement, a single ordinary location and the supplier's sufficient information **OR** normal practice to obtain it. Determine the province under Division2 or3 as if the service were performed/access attainable in each such province to the same extent as the final recipients use it. CRA directs computer-related services to the general service rules and Internet access to the IPP rules. If(a) determines no province,32(2)(b) uses the particular supply recipient's mailing address. Preserve the transformed supply's applicable rule/precedence; unsupported chain, location, extent or specific-rule classification holds that outcome. [32](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-32.html); [CRA detailed computer-related rules](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-place-supply.html).

A service that is neither a covered32 supply nor another specific-rule service returns to13 below. Telecom services beyond the covered Internet-access rule, related-property rights, special digital-platform/simplified registration, export/zero-rating, exemptions, non-resident deeming and actual ITC/payment/filing outcomes retain their own gates. Keep the original six cases and their assumptions; no product/supplier name establishes the new classification.

**Mistakes to avoid, 2026-12-08:** do not use one generic address rule for every software subscription. Distinguish IPP permitted-use rights, computer-related services and residual general services; apply the special rule and its prerequisites first. A business customer, supplier headquarters, bank description or unsupported province default cannot fill missing contract/location facts.

#### Ordinary general-service fallback where 13(1) does not apply

Subsection 13(2) is subject to 13(1) and sections 14–17. Use it only after the service's Canadian place and residual general-service classification are established and the special rules have been screened out. Apply 13(1) first whenever its address conditions hold. A missing address in a bank export does not establish that 13(1) fails: determine which recipient addresses the supplier actually obtained in the ordinary course of business. If that gateway is unknown, hold the affected allocation. [Section 13](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-13.html).

In Part 1, section 2 defines the **Canadian element** of a service as the portion performed in Canada. Establish actual performance and allocation evidence; an address does not establish performance. Keep this Canadian portion separate from work performed outside Canada. [Part 1 interpretation](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/page-1.html#h-754215).

| Canadian-element facts | Rule under 13(2) |
| --- | --- |
| Performed primarily in participating provinces, with a greater proportion in the participating province being tested than in every other participating province | The service is made in that participating province under (a)(i): no equal or greater proportion is performed in another participating province. |
| Performed primarily in participating provinces, but (a)(i) does not apply | Under (a)(ii), a participating province qualifies only if its tax rate is the highest among the participating provinces for which no greater proportion is performed in another participating province. Establish the applicable rates separately; do not substitute an assumed rate or address. |
| Not performed primarily in participating provinces | The service is made in a non-participating province under (b). This branch does not itself name a particular non-participating province. |

Establish participating/non-participating status from the applicable legal population, not a bank label or registration address. The ordinary province/rate authorities already in Section 5.2 are unchanged. Additional prescribed-province or offshore classification is not awarded by this method. Unknown participating status or whether the Canadian element is performed primarily in participating provinces remains a hold; unknown is not the negative branch. No numerical definition of “primarily” or cost-based allocation proxy is invented here. [Section 13(2)](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-13.html).

#### Tax-rate definition used for the fallback comparison

For the (a)(ii) comparison, use the **provincial tax rate** defined in ETA 123(1), with the separately established applicable rate authorities:

| Definition branch | Selection rule |
| --- | --- |
| A sales tax harmonization agreement with that province's government relates to the new harmonized value-added tax system | Use the rate prescribed for that participating province: paragraph (a). |
| The participating province is an offshore area referred to in the definition of participating province | Use the rate prescribed for that participating province: paragraph (b). |
| No rate is prescribed for that participating province | Use the rate opposite its name in Schedule VIII: paragraph (c). |

Missing evidence is not proof that no prescribed rate exists. Compare rates only among the qualifying greatest-share provinces in the tie branch; a higher rate in a province with a smaller share does not select that province. This definition does not establish any actual agreement, offshore status or rate. Section 5.2's existing ordinary rates and prescription priority remain unchanged. [ETA 123(1), “tax rate”](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-123.html).

This screen determines only the stated conditional place rule. It does not establish an exemption, zero-rating, tax payable, ITC, an actual customer's province or any special-service outcome. For unresolved Canadian status, supplier-address facts, performance, province population, agreement or rate conditions: Check this point with one of our partner accountants.

### 5.4 Zero-rated supplies (ETA Schedule VI)

Only a supply that falls within a Schedule VI entry is zero-rated: ETA 123(1) defines it as “a supply included in Schedule VI”, and section 165(3) sets its rate at 0%. A shop, product-category or overseas-customer label does not establish the entry’s conditions. Eligible related ITCs still follow section 169 and its restrictions. For a particular grocery, drug, device, agricultural, transport or financial-service exemption outside the verified rule below, check this with one of our partner accountants. [123](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-123.html); [165](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-165.html); [169](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-169.html).

For the consulting example, Schedule VI Part V section 23 covers a qualifying advisory, professional or consulting service to a non-resident. Its exclusions concern: services to an individual for Canadian litigation, except before proceedings commence; Canadian real property; tangible personal property in Canada when the service is performed; and agency/arranging/procuring/soliciting services. Do not substitute the conditions of the separate agency provision in section 5. [Part V23](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-sched201390.html).

### 5.5 Exempt supplies (ETA Schedule V)

ETA 123(1) defines an exempt supply as “a supply included in Schedule V”. Ordinary inputs used only in making exempt supplies do not meet the commercial-activity component of the section 169 ITC test; allocate mixed commercial/exempt use under the applicable rule. Do not classify all financial, health, education, childcare, legal-aid or public-sector supplies by a broad category name. For the particular Schedule V entry and its conditions, check this with one of our partner accountants. Residential, short-stay and condominium transactions follow the referral in Section 3.14. [123](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-123.html); [169](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-169.html).

### 5.6 Input tax credits (ETA s.169)

For a person other than a financial institution, apply the actual/intended-use deeming rules in ETA 141(1)–(4): substantially all commercial use is deemed all commercial, and substantially all noncommercial use is deemed all noncommercial. Section 141(5) separately treats a residential complex and the other part of mixed property, limiting related-input deeming to the other part. For that mixed-property calculation, check this with one of our partner accountants; the workspace conditions in 170(1)(a.1) still need their own test. [141](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-141.html).

- **ITC documentation thresholds** — Obtain the prescribed information before claiming an eligible commercial-use ITC on 106. Under CAD 100: supplier/trading name, invoice date (or date tax paid/payable where no invoice) and total paid/payable. CAD 100–499.99: also supplier registration number, the prescribed tax amount/included-tax statement and, where two or more supplies have different status, an indication of the status of each taxable supply that is not zero-rated. Tax-included amounts require the prescribed tax-included statement and total tax rate under s.3(b)(iv). CAD 500 or more: also recipient/trading name, payment terms and a sufficient supply description. The regulation does not prescribe a purchaser-address field. [docs](https://laws-lois.justice.gc.ca/eng/regulations/SOR-91-45/section-3.html); [itc](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/input-tax-credit.html).

### 5.6.1 Actual-tax reimbursements under ETA175

Identify who incurred and paid the tax, their legal relationship to the payer, what was acquired, its actual use and the reimbursement payment. Section175 covers an employee of an employer, a partnership member, or a volunteer providing services to a charity/public institution. A contractor or platform worker is not an employee merely because someone repays an expense. This ordinary-business workflow implements the employee branch; partnership cases need the175(2)/272.1(2)(b) prior-member-ITC exception established, and charity/public-institution net tax remains outside this Guide. Allowances under174 and an ordinary supplier's rebill are different cases. [ETA175(1)–(2)](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-175.html?txthl=employee).

Where the statutory employee conditions apply, the employee must have **paid the GST/HST** on the acquisition, importation or bringing into a participating province for use in relation to the employer's activities, and the employer must pay a reimbursement. The employer is deemed to receive the supply and the relevant employee use is deemed to be the employer's use. At the time the reimbursement is **paid**, deemed tax is **A × B**, where A is the actual GST/HST the employee paid and B is the lesser of (i) the percentage of the employee's cost reimbursed and (ii) the percentage of acquisition/use related to the employer's activities. Do not substitute provincial sales/lodging tax for A or extract an assumed tax from every reimbursement. [ETA175(1)(a)–(c)](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-175.html?txthl=employee).

The deemed tax is not an automatic unrestricted ITC. Apply the existing registration/commercial-use, evidence, reasonableness, blocked-input and meal rules in Sections 5.6, 5.9 and 5.10 before posting 106. Keep the underlying receipt, actual tax paid, expense/use allocation and reimbursement proof; obtain the required information before claiming. For a fully eligible ordinary employee expense, CRA's actual-tax method uses the lesser of the reimbursed-cost percentage and the commercial-activity percentage; use the chosen reimbursement calculation method consistently throughout the fiscal year. This section does not award an alternative factor-method or allowance claim. [CRA actual-tax reimbursement method](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/input-tax-credit/calculate-methods.html).

For example, actual GST/HST paid of **CAD 13**, a reimbursement of **50% of the employee's total cost**, and entirely eligible employer commercial use give **CAD 6.50** under the actual-tax method. With 100% reimbursed but only 50% employer-activity use,175 deems CAD 6.50 tax; establish commercial eligibility and any further restriction before calling it the final credit. These are stipulated amounts and percentages, not a determination of the person's status, rate, tax payment, expense or reimbursement entitlement. Do not claim the original supplier expense and its repayment twice.

### 5.7 Self-assessment on imported taxable supplies

For an ordinary service or intangible personal property made outside Canada to a Canadian resident, first apply ETA 217, imported-taxable-supply paragraphs (a) or (c). These exclude an acquisition for consumption, use or supply exclusively in commercial activities. Absence of tax on an invoice is not itself a self-assessment test. Section 218 imposes federal 5% tax only on an imported taxable supply; section 218.1(1)(a) likewise requires an imported taxable supply for its provincial charge. [217](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-217.html); [218](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-218.html); [218.1](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-218.1.html).

Separately, where a service or intangible property is supplied in another Canadian province, test220.08. Section 220.08(3)(a) and Schedule X Part II section 1 exempt a qualifying ordinary registrant’s exclusively commercial acquisition from that provincial charge. The Schedule X condition excludes the specified charity/streamlined-method registrants. Regulation SOR/2010-151 section 14 prescribes the Part II section 4 litigation supply only when it does not also fall in another Part II section; it does not undo the qualifying section 1 exclusion. [220.08](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-220.08.html); [Schedule X](https://laws-lois.justice.gc.ca/eng/acts/E-15/page-125.html#h-201977); [regulation14](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-151/section-14.html).

Thus the exclusively commercial ordinary-service assumptions in Example 1 establish no federal or provincial self-assessment; a matching 106 credit must not be invented. For a noncommercial/mixed-use import, financial institution, prescribed special supply or special accounting regime, check this with one of our partner accountants before computing liability. Where tax is legally payable, determine its reporting and any eligible ITC separately. Before claiming an ITC for tax the recipient must report on a return, that tax must have been reported, as required by 169(4)(b); retain the required evidence too. Simplified-regime charges follow Section 3.8. [169(4)](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-169.html).

### 5.8 Capital personal property / passenger vehicles

For a 2025 ordinary passenger-vehicle acquisition, the before-tax capital-cost amount is CAD 38,000 under Income Tax Regulations 7307(1)(b), descriptionA(ix); ETA 201 applies the relevant capital-cost restriction to the tax used in an ITC calculation. For a 2026 acquisition, check the operative limit with one of our partner accountants. [7307](https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-7307.html); [201](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-201.html).

For an individual or partnership, section 202(2) bars an acquisition-tax ITC on a capital passenger vehicle/aircraft unless acquired for exclusive commercial use. If acquired for nonexclusive commercial use and tax was payable, section 202(4) instead deems tax paid on the last day of each taxation year using its applicable tax fraction times the CCA actually deducted from commercial-activity income; its B amount is nil in the stated taxable-benefit cases under ITA 6(1)(e) or15(1). Apply169(1)(a),201 and the actual facts; this is not purchase tax multiplied by a private/business-use percentage. Improvements have the separate 202(1)/(3) conditions. For leasing, a taxable-benefit case or a different entity, check this with one of our partner accountants rather than using the computer example’s result. [202](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-202.html); [169](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-169.html).

The ordinary capital-personal-property rule in 199(2) gives no acquisition ITC unless acquired primarily for commercial activities, and deems a qualifying primary-commercial acquisition exclusively commercial. Sections 199/200 exclude financial institutions/prescribed registrants and an individual/partnership’s passenger vehicle or aircraft. [199](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-199.html); [200](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-200.html).

### 5.9 Blocked ITCs (ETA s.170)

- **Blocked ITCs** — Apply the actual s.170 restrictions, including memberships in clubs whose main purpose is dining, recreation or sport (except acquisition exclusively for supply in the ordinary course of a business supplying such memberships) and personal-consumption/benefit restrictions and their statutory exceptions. For promotional gifts, apply the commercial-use, documentation and actual restriction tests under sections 169 and 170. Food/entertainment and employee-benefit cases require their separate conditions. Passenger vehicles follow Section 5.8. For the employee/related-person benefit and fair-market-value resupply exceptions in 170(1)(b)/(c), check this with one of our partner accountants. Section 170(2) also requires reasonable quality/nature/cost and reasonable consideration or value in the circumstances. [170](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-170.html); [rc](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/rc4022/general-information-gst-hst-registrants.html); [202](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-202.html).

### 5.10 Meals and entertainment

For an ordinary eligible business meal, the net ITC recovery is 50%. CRA permits either claiming 50% during each reporting period with no year-end adjustment, or claiming 100% during the year and making the ETA 236 adjustment. For a monthly/quarterly filer that adjustment belongs in the first reporting period of the following fiscal year; an annual filer adjusts in that fiscal year’s return. If registration ceases during the year,236(1.1)(a) makes that cessation period the appropriate period. CRA says include the adjustment in electronic line105 or paper line104. [236](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-236.html); [CRA methods](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/input-tax-credit/calculate-methods.html).

Qualifying long-haul food/beverage amounts have a 20% rather than 50% adjustment under 236(1); for the ITA 67.1(1.1) driver/travel eligibility and other remote-work, fundraising or reimbursement exceptions, check this with one of our partner accountants. Charities/public institutions are outside this ordinary rule and this skill’s scope. Convention meals do not gain a blanket exception to the ordinary 50% limit. For allocation of a package fee or the treatment of incidental refreshments, check this with one of our partner accountants. [236](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-236.html); [CRA conventions](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/business-expenses/convention-expenses.html).

### 5.11 Change in use — capital property

Identify the property and entity first. For ordinary capital personal property within199/200, beginning primary-commercial use triggers the 199(3) deemed acquisition, except on becoming a registrant. Tax equal to basic tax content is deemed paid only if that deemed supply is not exempt. Ceasing primary-commercial use triggers200(2)’s deemed sale/reacquisition and basic-tax-content tax. A change is not universally taxed on fair market value. Passenger vehicles, aircraft excluded from these rules, real property and special registrants need their own provisions: check these with one of our partner accountants. [199](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-199.html); [200](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-200.html).

### 5.12 Small supplier and registration timing

For the ordinary business covered here, ETA 148 uses CAD 30,000 of the specified worldwide taxable consideration, including associates and excluding financial services, capital-property sales and business-sale goodwill. Exactly CAD 30,000 does not exceed the limit. A single-calendar-quarter excess ends small-supplier status immediately before the transaction that causes it. Under the four-quarter test,148(1) preserves status through the first month following the relevant quarter; do not apply single-quarter timing to a cumulative-only breach. Public-service bodies and the special gaming/nonresident-admission cases require separate provisions and are outside this ordinary test. [148](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-148.html).

Under 240(2.1)(b), an ordinary person required to register applies before the day that is 30 days after their first taxable supply in Canada otherwise than as a small supplier. Small taxi-business suppliers have mandatory registration under 240(1.1) and their own first-supply trigger in 240(2.1)(a). Do not infer exemption from registration from revenue alone; for another special registration case, check this with one of our partner accountants. [240](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-240.html).

### 5.12.1 Commercial rideshare registration

Establish that the driver is self-employed and making taxable passenger-transport supplies in Canada. The taxi-business definition also covers transporting passengers for fares within a municipality and its environs where an electronic platform or system arranges or coordinates the ride. The vehicle must satisfy the statutory modified-automobile test: CRA describes a vehicle designed or adapted primarily to carry individuals on highways and streets, with no more than the driver and eight passengers, including the stated taxi, van and pick-up categories. Non-taxable/non-commercial carpooling, sightseeing and elementary/secondary school transport are excluded; a prescribed-business or unusual-vehicle question remains held until its classification is established. An app or vehicle brand alone proves none of these facts. [ETA123(1), taxi business](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-123.html); [GI-196, definition](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/gi-196/gst-hst-commercial-ride-sharing-services.html).

A qualifying self-employed commercial rideshare driver **must register even while a small supplier**. Registration takes effect on the first taxable ride supply; apply **before the day 30 days after** that supply. A first qualifying fare on 1 September 2026 gives an effective date of 1 September and an application before 1 October, hence by 30 September. Do not wait to exceed CAD 30,000, and do not confuse the application window with a tax-free first month. Confirm the actual CRA account, dates and any properly authorized platform arrangements; this screen does not submit or backdate an application. [ETA240(1.1), (2.1)(a)](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-240.html); [CRA memorandum2-1, paragraphs3–8 and63](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/2-1/required-registration.html).

For a small supplier, compulsory registration under this taxi-business rule applies to that business; it does not by itself extend to every other activity. Extension may be requested under 240(3.1), and a loss of small-supplier status can bring other taxable activities into the registration under the existing Section 5.12 test. An already registered driver does not obtain a second registration for rideshare. Obtain the actual registration scope and allocate ITCs to covered activities; no universal exemption for other income or automatic recovery of its expenses is awarded. Delivery-only work is not passenger transport merely because the same platform handles it. Fare place/rate, unusual routes, employment status, Quick Method and specialized vehicle treatment need their applicable rules. [CRA memorandum2-1, paragraphs6–8](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/2-1/required-registration.html); [GI-196, registration scope](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/gi-196/gst-hst-commercial-ride-sharing-services.html).

### 5.13 Bad debts (ETA 231)

For a taxable, non-zero-rated, arm’s-length supply, the reporting entity may deduct relief after the supplier writes the established bad debt off in its books. The original collectible tax must have entered the reported net tax and all remittable net tax on that return must have been remitted. Relief = supply tax × written-off unpaid consideration/tax/applicable provincial tax ÷ total consideration/tax/applicable provincial tax. Claim it on 107 in a return filed within four years after the return due date for the write-off period. On recovery, add recovered amount × supply tax ÷ original total consideration/tax/applicable provincial tax to net tax in the recovery period (104). For an agent/reporting-entity election under 177(1.1), check this with one of our partner accountants. [231](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-231.html).

### 5.14 Reporting sales on Line 101

- **Line 101 reporting rule** — Under the regular method used here, report sales (including zero-rated and exempt supplies) and other revenue excluding GST/HST, provincial sales tax and amounts already reported on an earlier return. Do not use the tax-inclusive Quick Method rule. Report collected/collectible GST/HST separately on 103. Keep the supporting allocations to cents, then round the final reported 101 amount to the nearest dollar as CRA instructs; report zero if there is no revenue. Do not apply this whole-dollar rule to every tax line. If optional electronic 90/91/102 fields are selected, use their definitions and the portal-calculated101 rather than duplicating revenue. [lines](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/instructions-preparing-return.html).

## Section 6 — Questions for missing records

Ask only the applicable unanswered questions. Use Sections 3–5 for treatment; missing evidence does not establish a statutory zero rate or permanent ITC block.

| Topic | Obtain before allocating tax |
| --- | --- |
| Vehicle | Is this fuel/operating cost, acquisition or improvement? What usage records support the relevant commercial-use test? |
| Meals | What is the business purpose, invoice tax and chosen claim/adjustment method? |
| Home office | Is this the principal business location, or exclusively business space used regularly and continuously for client/customer/patient meetings? What eligible share is supported? |
| Owner-labelled or round receipts | Is this a sale, contribution, loan or transfer? Match the underlying records. |
| Receipts from individuals | What was supplied and when did its tax become collectible? |
| Interprovincial supplies | What type of supply is it, and what delivery/address/service evidence establishes its province? |
| Potential capital purchase | What asset was bought, by which entity, and for what use? |
| Mixed-use phone/internet | What eligible commercial share do the records support? |
| Payments to individuals | Contractor, salary, refund, purchase or personal transfer? Obtain the supporting record. |
| Cash withdrawals | What eventual expense, if any, do the receipts support? |
| Rent | What does the lease supply, and what treatment has the partner confirmed? |
| Marketplace purchases | What do the individual invoice lines and supplier/tax details establish? |
| Processor settlements | Reconcile gross sales, fees, refunds and transfers to the underlying supplies. |
| Tips | Which amount was freely given, and which charge was mandatory? |
| Foreign currency | What accepted conversion source, date/rate and consistent method support the CAD amount? |

## Section 7 — Excel working paper template (Canada-specific)

The base specification is in `vat-workflow-base` Section 3. This section provides the Canada-specific overlay.

### Sheet "Transactions"

Keep the base A–L columns: G = rate, H = linked return-allocation IDs, I = treatment label. Do not overwrite I with a rate or use G as a text treatment criterion. Add a linked **Return Allocations** table with stable transaction/allocation IDs, return line and a signed CAD return amount. One transaction may have separate eligible allocations to several lines; prevent duplicates. Source debits may be negative in Transactions, but positive eligible purchase tax must be normalized to a positive 106 credit; recovery/debit adjustments retain the correct return sign. An imported-service liability, when actually due, has its own 405 allocation; any eligible 106 credit is separate. [lines](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/instructions-preparing-return.html); [form](https://www.canada.ca/content/dam/cra-arc/migration/cra-arc/tx/bsnss/tpcs/gst-tps/bspsbch/rtrns/wrkngcp-eng.pdf).

### Sheet "Line Summary"

- **Line Summary sheet formulas** — Sum the signed **Return Allocations** amounts by return line (for example, `=SUMIFS(ReturnAllocations[ReturnAmountCAD],ReturnAllocations[Line],"106")`). Use separate allocations for tax-exclusive 101 revenue, 103 output tax, eligible 106 ITCs and any 405 liability. Round the final 101 reporting total to the nearest dollar after summing its relevant allocations, while retaining the underlying cents. Compute 105 = 103 + 104; 108 = 106 + 107; 109 = 105 − 108; 112 = 110 + 111; 113A = 109 − 112; 113B = 205 + 405; 113C = 113A + 113B. Do not sum raw bank credits as 101 or negative bank-debit tax directly as 106. [lines](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/instructions-preparing-return.html); [form](https://www.canada.ca/content/dam/cra-arc/migration/cra-arc/tx/bsnss/tpcs/gst-tps/bspsbch/rtrns/wrkngcp-eng.pdf).

### Sheet "Return Form"

- **Return Form final figures** — Carry final 113C (109 − 110 − 111 + 205 + 405) to the refund/payment decision: positive → amount owing on 115; negative → refund on 114. Do not stop at 113A when other debits exist. [form](https://www.canada.ca/content/dam/cra-arc/migration/cra-arc/tx/bsnss/tpcs/gst-tps/bspsbch/rtrns/wrkngcp-eng.pdf).

### Mandatory recalc step

Recalculate every formula using the available workbook engine, reopen the result and inspect the return totals and formula errors before presenting it.

## Section 8 — Read the actual bank export

Inspect the supplied file’s headers, date convention, currency and debit/credit signs; confirm them against the statement and opening/closing balances. No bank-specific column order or date format is prescribed here. Preserve the original description and trace every working-paper allocation to its source record.

Reconcile transfers across both accounts and obtain the invoices behind deposits, withdrawals, fees and processor settlements. A bank posting is not proof of the tax point, GST/HST rate or commercial use.

For a documented amount that includes only the identified GST/HST rate, tax = gross × rate ÷ (1 + rate): CAD 113 at 13% contains CAD13. Split mixed-tax, exempt and zero-rated invoice lines before using this arithmetic. Use the accepted, consistently applied foreign-currency method and record the source, date and rate; the Bank of Canada is an accepted source, not the only permitted source. [CRA currency conversion](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-6/conversion-foreign-currency.html).

## Section 9 — Confirm the account and period

Collect the entity type, legal account holder, GST/HST account and registration regime, CRA-assigned reporting period and any accounting-method election. Do not infer registration from a request for a return or infer its period from the bank statement’s date range.

Record the actual business activities, supply locations, taxable/exempt activities, cross-provincial sales, payroll and prior-account balances. Obtain the missing facts before making their affected return allocations; this is an evidence requirement, not an unverified tax rule or a guessed conservative tax result.

## Mistakes to avoid

- 8 December 2026: a qualifying rideshare driver does not wait for the small-supplier threshold; employee-reimbursement tax uses the statutory lesser percentage and payment date, not an automatic full credit or a second expense.

## Sources

The table identifies the passages read and their dates. Transaction names, dates and amounts in the six examples are hypothetical inputs; the tax results are conditional on their stated eligibility facts.

| Rule / passage actually read | Official source | Short source words | Read on |
| --- | --- | --- | --- |
| Rideshare statutory taxi-business definition only; other123 definitions reused without a new read | [ETA123](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-123.html) | “within a particular municipality and its environs”; “other than” | 2026-12-08 |
| Current mandatory registration/scope and taxi first-supply trigger, memorandum2-1 paragraphs3–8,63 | [CRA memorandum2-1](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/2-1/required-registration.html); [retained ETA240](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-240.html) | “even if the person is a small supplier”; “applies only to the taxi business” | 2026-12-08; statutory240 original2026-11-26 proof reused |
| GI-196 definition/registration paragraphs only; old provincial rates and online procedures excluded | [GI-196](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/gi-196/gst-hst-commercial-ride-sharing-services.html) | “regardless of whether or not they are a small supplier”; “not required to apply for registration again” | 2026-12-08 |
| Complete175(1)–(2) actual-tax reimbursement/percentage/payment-time/partnership exception | [ETA175](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-175.html?txthl=employee) | “at the time the reimbursement is paid”; “is the lesser of” | 2026-12-08 |
| Actual-tax reimbursement method and fiscal-year consistency; factor/allowance/simplified sections not adopted | [CRA ITC reimbursement method](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/input-tax-credit/calculate-methods.html) | “the percentage of the total expense that you reimburse”; “consistently throughout your fiscal year” | 2026-12-08 |
| Digital-supply characterization/regular-regime scope and single/multiple-supply factors, CRA3-3-2 paragraphs4–6,19–31,42–61 | [CRA3-3-2](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-3-2/place-supply-province-overview.html) | “whether those rights are the predominant element”; “regular GST/HST regime” | 2026-12-08 |
| Typical electronic supplies, IPP/service and computer-related overrides; only selected ordinary digital paragraphs | [CRA e-commerce](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-specific-situations/e-commerce.html) | “The supplies in this category are”; “These rules override” | 2026-12-08 |
| IPP selected scope/rights/interval and rule-order passages in CRA3-3-5; complete adopted rate-selection clauses read in regulations | [CRA3-3-5](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-3-5/plc-sppl-prvnc-gnrl-rls-ntngbl-prsnl-prprt.html) | “where the rights are allowed to be used”; “separate supply ... for each lease interval” | 2026-12-08 |
| National142 ordinary IPP/service gateways;144.1 and ScheduleIX PartIX3 override only, not a whole-Act/Schedule read | [142](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-142.html?txthl=whole); [144.1](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-144.1.html); [ScheduleIX](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-sched201849.html) | “may be used in whole or in part in Canada”; “Notwithstanding any other Part” | 2026-12-08 |
| SOR/2010-117 additional section2 definitions, complete5–8/11 and32 operative clauses; prescribed old rate authorities reused | [2](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-2.html?txthl=service+canada); [5](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-5.html); [6](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-6.html); [7](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-7.html); [8](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-8.html); [11](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-11.html); [32](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-32.html) | “can be used”; “in any other case”; “mailing address of the recipient” | 2026-12-08 |
| Part 1 section 2, Canadian-element definition and scope, reused from accepted tax-optimization proof | [SOR/2010-117 interpretation](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/page-1.html#h-754215) | “The following definitions apply in this Part”; “the portion of the service that is performed in Canada” | 2026-12-08 (original Source-reader read; reused here) |
| Complete three-branch provincial tax-rate definition, reused from accepted tax-optimization proof | [ETA 123(1)](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-123.html) | “the rate that is prescribed”; “in the absence of a rate that is prescribed” | 2026-12-08 (original Source-reader read; reused here) |
| Federal ordinary rate and zero rate:165(1)–(3) | [ETA 165](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-165.html) | “rate of 5%”; “is 0%” | 2026-11-26 |
| Definitions: commercial activity, financial-service exclusions, taxable/exempt/zero-rated supply and tax-rate hierarchy; only the identified definitions | [ETA 123](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-123.html) | “but does not include”; “a supply included in Schedule V” | 2026-11-26 |
| Municipal transit: Part VI definitions of municipal transit service/transit authority and sections 24–24.1; financial-service exemption: Part VII sections 1–2 | [Schedule V](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-sched200860.html) | “other than a charter service or a service that is part of a tour”; “A supply of a financial service that is not included in Part IX of Schedule VI.” | 2026-11-26 |
| Province rate chart and NS effective date, corroborating the legislation above | [CRA rates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-which-rate/calculator.html) | “As of April 1, 2025, the HST rate has decreased to 14% in Nova Scotia.” | 2026-11-26 |
| Ontario fallback rate, Schedule VIII Ontario row | [Schedule VIII](https://laws-lois.justice.gc.ca/eng/acts/E-15/page-123.html#h-201840) | “Ontario”; “8%” | 2026-11-26 |
| Prescribed provincial parts:33.3–33.6, and NS override2(3) | [PEI](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-33.3.html), [NB](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-33.4.html), [NL](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-33.5.html), [NS](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-33.6.html), [NS priority](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-99/section-2.html) | “10%”; “9%”; “do not apply” | 2026-11-26 |
| General service address rule13(1)–(2) | [SOR/2010-117 section 13](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-117/section-13.html) | “most closely connected with the supply” | 2026-11-26 |
| Small supplier148 and registration240(1)–(3), within the saved bounded240 read | [148](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-148.html), [240](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-240.html) | “$30,000”; “before the day that is 30 days after” | 2026-11-26 |
| Reporting periods and threshold: 245,247,248,249 | [245](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-245.html), [247](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-247.html), [248](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-248.html), [249](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-249.html) | “$6,000,000”; “does not exceed $1,500,000” | 2026-11-26 |
| Filing238; payment228(1)–(3), within the saved bounded228 read; deadline/holiday guidance | [238](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-238.html), [228](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-228.html), [CRA dates](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/file-gst-hst-return/reporting-requirements-deadlines.html) | “on or before April 30”; “next business day” | 2026-11-26 |
| Commercial-use deeming 141(1)–(5), complete operative provision read through the official page | [141](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-141.html) | “substantially all”; “other than a financial institution” | 2026-11-26 |
| ITC entitlement/evidence169 and restrictions170 | [169](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-169.html), [170](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-170.html) | “sufficient evidence”; “reasonable in the circumstances” | 2026-11-26 |
| Prescribed ITC information, complete regulation3 | [SOR/91-45 section 3](https://laws-lois.justice.gc.ca/eng/regulations/SOR-91-45/section-3.html) | “less than $100”; “$500 or more” | 2026-11-26 |
| Simplified-regime credit restriction 211.17, including its listed exceptions | [211.17](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-211.17.html) | “No amount of an input tax credit” | 2026-11-26 |
| Imported-taxable-supply definition217(a)/(c),218 and218.1; bounded217 definition read, not unrelated definitions | [217](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-217.html), [218](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-218.html), [218.1](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-218.1.html) | “exclusively in the course of commercial activities” | 2026-11-26 |
| Provincial-service tax 220.08(3)(a) | [220.08](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-220.08.html) | “No tax is payable under subsection (1)”; “in respect of a supply of intangible personal property or a service that is included in Part II of Schedule X and is not a prescribed supply” | 2026-11-26 |
| Schedule X Part II, complete sections 1–7; section 1 supports the ordinary exclusively commercial exclusion | [Schedule X Part II](https://laws-lois.justice.gc.ca/eng/acts/E-15/page-125.html#h-201977) | “A supply of property or a service to a registrant (other than a registrant whose net tax is determined under section 225.1 of the Act or under Part IV or V of the Streamlined Accounting (GST/HST) Regulations) who is acquiring the property or service for consumption, use or supply exclusively in the course of commercial activities of the registrant.” | 2026-11-26 |
| Prescribed-supply restriction, complete SOR/2010-151 section 14 | [regulation 14](https://laws-lois.justice.gc.ca/eng/regulations/SOR-2010-151/section-14.html) | “For the purposes of paragraph 220.08(3)(a) of the Act, a supply that is included in section 4 of Part II of Schedule X to the Act is a prescribed supply, except if the supply is included in another section of that Part.” | 2026-11-26 |
| Capital property 199/200; vehicle 201/202 | [199](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-199.html), [200](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-200.html), [201](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-201.html), [202](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-202.html) | “basic tax content”; “last day of each taxation year” | 2026-11-26 |
| Beginning primary-commercial use, 199(3)(b) exempt-supply exception | [199(3)](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-199.html) | “except where the supply is an exempt supply, to have paid, at the particular time, tax in respect of the supply equal to the basic tax content of the property at the particular time.” | 2026-11-26 |
|2025 cost amount,7307(1) | [7307(1)](https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-7307.html) | “after 2024, $38,000” | 2026-11-26 |
| Meals236 and the two CRA calculation methods | [236](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-236.html), [CRA methods](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/input-tax-credit/calculate-methods.html) | “20%”; “begins immediately after that fiscal year” | 2026-11-26 |
| Bad-debt entitlement, formula, recovery and time limit 231 | [231](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-231.html) | “filed within four years after” | 2026-11-26 |
| Consulting export, complete Schedule VI Part V section 23 | [Part V23](https://laws-lois.justice.gc.ca/eng/acts/E-15/section-sched201390.html) | “A supply of an advisory, professional or consulting service made to a non-resident person, but not including a supply of”; “a service rendered to an individual in connection with criminal, civil or administrative litigation in Canada, other than a service rendered before the commencement of such litigation”; “a service in respect of real property situated in Canada”; “a service in respect of tangible personal property that is situated in Canada at the time the service is performed”; “a service of acting as an agent of the non-resident person or of arranging for, procuring or soliciting orders for supplies by or to the person.” | 2026-11-26 |
| Form: whole working copy, visually checked; instructions: regular101, component/total lines and nearest-dollar101 rule | [working copy](https://www.canada.ca/content/dam/cra-arc/migration/cra-arc/tx/bsnss/tpcs/gst-tps/bspsbch/rtrns/wrkngcp-eng.pdf), [instructions](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/instructions-preparing-return.html) | “Balance (add lines 113 A and 113 B)”; “Round off the amount to the nearest dollar.” | 2026-11-26 |
| Regular-method line 101, previous-return exclusion | [CRA line 101 instructions](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/calculate-prepare-report/instructions-preparing-return.html) | “Do not include the following:”; “Any amounts you reported on a previous return” | 2026-11-26 |
| Postage Ontario example only | [CRA place-of-supply](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-place-supply.html) | “postage stamps at the Ontario rate” | 2026-11-26 |
| Freely given tips / mandatory service charge paragraph only | [CRA special cases](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/gst-hst-businesses/charge-collect-special-cases.html) | “freely given”; “mandatory amount” | 2026-11-26 |
| Convention meal limitation/incidental items: guidance paragraphs preceding the example and its incidental-items sentence; no deduction of a package fee computed here | [CRA conventions](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/business-expenses/convention-expenses.html) | “The 50% limit applies”; “incidental items” | 2026-11-26 |
| Currency conversion, accepted sources/documentation/consistency paragraphs 13–15 | [CRA3.6](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/3-6/conversion-foreign-currency.html) | “supported with appropriate documentation” | 2026-11-26 |

The workbook column contract is a workflow specification, not legislation. Its existing Section 3 read is reused from 23November; the relevant source file is unchanged: [companion](https://github.com/openaccountants/openaccountants/blob/993539c4f/skills/global/methods/vat-workflow-base.md), “Rate applied” and “Treatment label”.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-08. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `canada-gst-hst` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/canada-gst-hst. If neither is available, confirm every figure against the official source pages cited above before relying on it.
