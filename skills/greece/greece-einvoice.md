---
name: greece-einvoice
description: Use this skill whenever asked about e-invoicing in Greece, myDATA platform, AADE electronic books, MARK unique registration number, real-time tax book reporting, e-invoicing providers in Greece, myDATA API, income/expense classification, QR code on Greek invoices, or any question about issuing, transmitting, validating, or archiving electronic invoices under Greek law. Trigger on phrases like "myDATA", "AADE", "MARK number", "Greek e-invoice", "electronic books Greece", "myDATA API", "SendInvoices", "e-timologio", "AFM tax number", "income classification", "expense classification", or "Greek VAT invoice", "mandatory e-invoicing Greece 2026", "timologio". Covers tax year 2026, including the 2026 issue cohorts, the conditional transition through 31 January 2027 and separate public-procurement rules. VAT rates and returns are in greece-vat-return. ALWAYS read this skill before touching any Greece invoicing compliance work.
version: 1.4
jurisdiction: GR
tax_year: 2026
last_updated: 2026-12-19
depends_on:
  - einvoice-workflow-base
category: invoicing
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: e-invoicing
type: filing-howto
---

# Greece e-invoicing and myDATA v1.4

## Scope

Issue and transmit Greek invoices, reconcile AADE responses and retain evidence for tax year 2026. Greek accounting invoices, myDATA electronic-book reporting and the B2G public-procurement channel are related but distinct requirements. A successful myDATA upload alone does not prove use of a mandatory e-invoice channel or entitlement to deduct VAT. Load `einvoice-workflow-base` for the common workflow and `greece-vat-return` for VAT rates, island eligibility, input credit and return periods.

**Quick reference.** Check the transaction, revenue cohort and declaration before accepting an invoice. Under A.1197/2026, the second cohort started on 2 November 2026. Its conditional overlap ends on 31 January 2027. From 1 February 2027 an ordinary ERP submission alone cannot satisfy that cohort’s issue mandate. Digital goods movements have a separate change on 1 January 2027. The instructions below use AADE’s myDATA ERP specification v2.0.2 as read on 19 December 2026.

## Ask the client first

1. What are the invoice/supply dates, issuer legal form and tax/branch identity, customer country/status and B2B, B2C or public-contract route?
2. What was gross revenue on the 2023 income return, or, for legal persons and entities with a different year end, the tax year that began in 2023? Which mandatory cohort and start declaration/effective date are documented?
3. Which approved provider, AADE application, ERP, fiscal device or special-entry channel is in use, and is it lawful for this transaction and date?
4. What are the source invoice, VAT treatment, net amounts, withholding/other taxes, payment details and current classification combination? Establish these before building XML.
5. Is this original, correction, cancellation, self-billing or buyer-reported omission/deviation, and are there earlier MARKs or outage records?
6. Who retains the original invoice, XML, responses, evidence of delivery/acceptance and reconciliation, and is an audit or extended limitation period open?

## The method, step by step

### 1. Decide scope, cohort and lawful channel

| Item | Rule and conditions | Official source |
|---|---|---|
| Covered invoices | For Law 4308/2014 art. 1 issuers, cover domestic business sales to entities subject to that law, non-retail sales to entities outside the EU and public contracts or other General Government spending, subject to the separate public-sector provisions. Include goods, services and art. 8(10)–(12) transactions | A.1044/2026 replacing A.1128 art. 1(1) https://www.aade.gr/sites/default/files/2026-02/a1044fek.pdf |
| Mandated issue | Use licensed provider services or AADE timologio. Declaring timologio also covers myDATAapp. AADE allows public-contract invoices through these apps. Check the actual B2G routing separately | A.1128 art. 1(2) https://www.aade.gr/sites/default/files/2025-09/a1128_2025fek.pdf and [AADE FAQ](https://www.aade.gr/ypohreotiki-ilektroniki-timologisi-psifiaka-parastatika-diakinisis-syhnes-erotiseis) |
| First period | Over EUR 1,000,000 gross revenue on the filed 2023 income return. For legal persons or entities whose tax year did not end on 31 December 2023, use the filed return for the year beginning in 2023. Start 2 March 2026. Conditional overlap 2 March through 3 May 2026 inclusive requires timely declaration with use starting by 2 March | A.1128 art. 1(3) https://www.aade.gr/sites/default/files/2025-09/a1128_2025fek.pdf and A.1044 amending art. 2(1) https://www.aade.gr/sites/default/files/2026-02/a1044fek.pdf |
| Second period | Remaining covered entities from 2 November 2026. Conditional overlap 2 November 2026 through 31 January 2027 inclusive requires timely declaration with use starting by 2 November 2026 for the covered transactions | A.1197 replacing art. 2(2) https://www.aade.gr/sites/default/files/2026-10/A1197_2026_fek.pdf |
| Buyer acceptance | From 2 March 2026 even a second-cohort buyer under Law 4308 art. 1 subject to invoicing must accept covered domestic B2B and B2G e-invoices, subject to specific public-contract and government-spending provisions | A.1044 replacing art. 2(3) https://www.aade.gr/sites/default/files/2026-02/a1044fek.pdf |
| Outside this particular issue mandate | Intra-EU business sales and retail are outside art. 1's listed transactions, not automatically outside myDATA, fiscal-device or other invoice rules | A.1044 replacing art. 1(1) https://www.aade.gr/sites/default/files/2026-02/a1044fek.pdf |
| Covered stock movements | Phase one for all entities in scope from 1 December 2025. From 1 January 2027 B1 covers loading, transshipment, receipt and quantitative stock checks. B2 Combined Nomenclature coding begins 1 January 2028 unless a later decision varies the date for particular goods | A.1198 replacing A.1122 art. 4(5) https://www.aade.gr/sites/default/files/2026-10/A1197_2026_fek.pdf |

During the applicable overlap only, a qualifying issuer may also issue and transmit by ERP or issue manually or electronically and transmit through the special entry form where A.1138 permits it. Require a timely declaration covering the relevant transactions and the effective date in the table. The original 2 February and 1 October 2026 issue dates were replaced. The [AADE FAQ](https://www.aade.gr/ypohreotiki-ilektroniki-timologisi-psifiaka-parastatika-diakinisis-syhnes-erotiseis) still says 1 October for the second declaration’s start date. Use the date in the [amending Gazette](https://www.aade.gr/sites/default/files/2026-10/A1197_2026_fek.pdf), 2 November 2026.

- **Provider.** Before use the issuer grants the special TAXISnet authorization and the provider accepts it. The provider files the start declaration via myAADE within 10 days of contract effectiveness. The issuer has 10 days from filing to accept or reject. Silence means acceptance. If the provider misses its deadline the issuer must file within 10 days after that deadline. Verify identities, software licence, contract and effective dates, selected transactions and filing receipt. A licensed self-provider is limited to wholesale and has separate declaration particulars. [A.1112/2025 arts. 6–7](https://www.aade.gr/sites/default/files/2025-08/a1112_2025fek.pdf).
- **AADE application.** Obtain the myAADE timologio start declaration showing issuer AFM and name, start date, selected wholesale, retail or government transactions, submission date and unique number. The ten days from first use in [A.1129/2025 art. 3](https://www.aade.gr/sites/default/files/2025-09/a1129-2025fek.pdf) belong to its incentive procedure, which also has separate cohort cutoffs. Do not treat ten days as an automatic extension of either overlap’s start condition or assume any incentive.
- **Stock movements.** The special POL.1003/2014 §5.8.4(f) rule continues only through 31 December 2026 for olives moved from a normal-VAT farmer’s groves to the mill for pressing if the mill issues a quantitative receipt on receipt and the farmer is outside the first movement cohort. Do not carry that concession into 2027. Where A.1122 art. 3(2) applies, the movement-document issuer reports the relevant receipt document to myDATA in real time on completion of receipt. [A.1198/2026](https://www.aade.gr/sites/default/files/2026-10/A1197_2026_fek.pdf).

TPC art. 16 requires the accounting data of Law 4308/2014 entities to be transmitted irrespective of how the documents are issued. That does not prove the former claim that every AFM holder, including every special-scheme farmer, transmits every document identically. Confirm the actual A.1138/2020 scope, exceptions and timing for the entity. Provider, ERP, fiscal-device retail transmission and the special entry form are distinct channels. ERP and special entry do not replace the required provider/AADE issue channel after any permitted transition. Special-form eligibility and fiscal-device model/sector exceptions remain held below; no blanket small-business or no-turnover exemption is asserted. [TPC art. 16](https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf).

For B2G, GSIS identifies itself as the national PEPPOL authority and requires providers to hold AADE certification, a certified PEPPOL Access Point and successful interoperability tests. EN 16931 is the European e-invoice standard. Under [A.1112 art. 7(7)](https://www.aade.gr/sites/default/files/2025-08/a1112_2025fek.pdf), the provider routes public-contract and other General Government invoices through the interoperability centre (KED). Preserve public-contract routing/receipt evidence in addition to myDATA reporting. The exact Greek CIUS, BIS/UBL version and public-buyer identifiers must be checked for the actual channel; the earlier unsupported BIS Billing 3.0/UBL 2.1 statement is not treated as verified here. [GSIS provider requirements](https://www.gsis.gr/polites-epiheiriseis/pliromes-kai-eispraxeis/e-invoice/parohoi-ypiresion-ilektronikis-timologisis); [GSIS EN 16931](https://www.gsis.gr/peppol-eyropaiko-protypo-elot-en-16931).

### 2. Prepare the legal invoice and map its payload separately

Under [Law 4308/2014 arts. 8–10](https://minfin.gov.gr/wp-content/uploads/2024/02/%CE%9D-4308-2014.pdf), a buyer documents purchases from a person with no duty to issue an invoice or a covered seller who fails to issue one. Capture issue and supply dates, counterparty name, address and AFM, goods quantity and type or services extent and type, unit value where applicable, total and any taxes. A third party selling goods and invoicing on another entity’s behalf also sends that entity a timely settlement statement.

For a full invoice include issue date, unique sequential number in its series, seller and customer AFM, full names and addresses, quantity and nature of goods or extent and nature of services (the service details can follow from referenced documents) and the supply or completion date if different from issue. Show values by VAT rate, exempt value, VAT-exclusive unit prices, discounts or returns excluded from unit prices, applicable VAT rate and VAT due unless the special regime omits the amount. Show VAT also in national currency (euro). Include applicable self-billing, legal exemption, reverse-charge, intra-EU new means of transport, margin scheme and fiscal representative details. Article 9 requires no signature under this law. Use the separate simplified invoice and retail rules where applicable.

The invoice's legal content is not identical to every XML field: for Greek parties the ERP PartyType structure rejects issuer name and address and recipient name. Use issuer branch zero for head office or no establishment. Keep the art. 9 name and address details on the invoice itself. The old standalone DOY field, literal "retail" buyer indicator and universal payment/classification/QR requirements are not inferred from art. 9. Establish the channel-specific requirements. [API PartyType and document structures](https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf).

| Payload area | Use and conditions | Source |
|---|---|---|
| `invoiceHeader` | Type (`1.1` sales invoice; `2.1` services invoice; `5.1` correlated credit invoice, distinct from `5.2` uncorrelated credit invoice), series, AA, issue date, currency where applicable and conditionally applicable header fields | API v2.0.2 sections 5, 5.3 and appendix 8.1: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |
| `issuer`, `counterpart` | Party AFM, country, branch, with domestic/foreign and type-specific acceptance rules | API sections 5 and 5.1: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |
| `paymentMethods` | Conditional payment structures, not universally required for every document | API sections 5 and 5.2: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |
| `invoiceDetails` | Lines, net value, VAT category/amount and applicable taxes/classifications | API sections 5, 5.4: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |
| `invoiceSummary` | Net, VAT, withholding, fees, digital transaction duty, other taxes, deductions and gross summary fields; amounts have two decimal places | API section 5.6: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |
| `taxesTotals` | If used, include only whole-document non-VAT taxes here and omit separate non-VAT line taxes. Reconcile non-VAT tax sums to the chosen level | API sections 5, 5.5-5.6: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |
| Income/expense classifications | Supported line/summary structures or separate classification submissions. `invoiceClassification` is not a universal top-level mandatory field | API sections 4.2.2–4.2.3, 5.8-5.9: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |

Use the current official XSD archive and designation-combination spreadsheet linked from the [technical landing page](https://www.aade.gr/mydata/tehnikes-prodiagrafes-ekdoseis-mydata). The old filename list (`InvoicesDoc.xsd`, `expensesClassification.xsd`, `incomeClassification.xsd`, `response.xsd`, `RegisterTransfer.xsd`, `GetDeliveryStatusResponse.xsd`) remains a search aid only until the actual current archive files are checked. The page lists v2.0.2 for ERP, provider and digital-delivery interfaces.

### 3. Authenticate, transmit and check each response

Register through the myDATA REST API registration application using TAXISnet, create a user and obtain its subscription key. ERP calls use the headers `aade-user-id` (the registered username) and `ocp-apim-subscription-key`; this is not simply AFM plus key. Do not put credentials in the invoice or a public working paper. For ERP `SendInvoices`, POST the specified InvoicesDoc XML to production `https://mydatapi.aade.gr/myDATA/SendInvoices`; the development endpoint is `https://mydataapidev.aade.gr/SendInvoices`. Provider integration has separate specifications/credentials; do not assume its complete methods/signature contract equals ERP. [API sections 4.1 and 4.2.1](https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf).

ERP methods include `SendInvoices`, `SendExpensesClassification`, `SendIncomeClassification`, `RequestDocs`, `RequestTransmittedDocs` and `CancelInvoice`. Cancellation uses the prior MARK, returns a separate MARK on success and does not mean silently deleting the original accounting document. Receive a ResponseDoc with a response per submitted entity. Examine `statusCode`, errors, UID and applicable invoice/classification/cancellation MARK; success is `Success`. HTTP 200 can still contain XML/business validation errors. Save the exact request, response and selected environment. [API sections 4 and 6-7](https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf).

1. Determine the lawful issue channel before creating the document. For a permitted ERP transaction map it to the current schema; for provider issue use the licensed provider workflow.
2. Validate locally, then submit or let the provider submit under its own protocol. Avoid blind retry after a timeout: check accepted documents/UID/MARK first to prevent duplicates.
3. Check every individual response; record successful MARKs and detailed rejections separately. Keep the emitted document and transmission identity linked.
4. The invoice structure has `qrCodeUrl`. The submission response returns `qrUrl` only for submissions of types 1.1 through 11.5. For provider submissions the separate `downloadingInvoiceUrl` is used for the provider QR code. It supports `/pdf` (default), `/myDATA` (detailed format, InvoicesDoc_detailed.xsd) and `/EN16931`. Use the supplied URL. [API §§5 and 6.1](https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf).
5. Under [A.1112 art. 7(5)–(7)](https://www.aade.gr/sites/default/files/2025-08/a1112_2025fek.pdf), in ordinary connected provider issue check the provider name and site, authentication string, MARK, issue date and time, identifier and URL QR code based on the successful myDATA return including MARK. For print also check the software licence number. Deliver through the recipient’s provider if used, otherwise directly by the recipient’s chosen channel, subject to the B2G rule above. Keep delivery evidence.
6. Record the failed link, cause, time and subsequent correction. ERP `transmissionFailure` value 3 identifies connection loss. It grants no filing extension. The narrow value 4 timing note in API §5 ran only through 31 December 2025.

Under [A.1112 art. 7(2), (6)](https://www.aade.gr/sites/default/files/2025-08/a1112_2025fek.pdf) ordinary provider issue requires a live connection. For retail check the required backup connection. Apply the following to provider retail and wholesale, with self-providers limited to wholesale.

- Internet failure between issuer or issuing point and provider (Transmission Failure_1). Continue via the cash system and send each document to the provider within one day from issue for onward transmission to myDATA and recipients. The issuer supplies the QR code and failure indication in place of Annex B data.
- Internet failure between provider and AADE (Transmission Failure_2). Continue through provider software and send to the provider in real time for onward transmission to myDATA and recipients within one day from issue. The provider shows the failure indication and Annex B data without MARK or authentication string. For both internet failures update the documents with returned Annex B data after transmission.
- Power distribution failure at the issuer or issuing point causing loss of connection to the provider. Issue manually and follow A.1138 transmission procedures. Confirm those deadlines separately before relying on a cure.

A MARK is AADE's registration number for accepted data. Absence of a MARK requires investigation and correction under the applicable channel/outage rules. It does not by itself establish that every underlying invoice is legally void or that the buyer automatically loses input VAT. Never use the old blanket claims to deny credit. [API document/response/failure structures](https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf).

### 4. Validate arithmetic, classifications and corrections

Validate the actual current XML schema, issuer/counterparty identity and status, document type, accepted combinations, VAT category/exemption, applicable tax fields, line/summary arithmetic and duplicate identity. Check the error code against the specification, including XML, AFM and classification failures. A check-digit calculation alone is not confirmation of a live registered counterparty; the exact public AFM verification service is not verified here. [API section 7](https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf).

Route the actual VAT rate, island supply conditions, rounding of reduced rates and input-credit blocks to `greece-vat-return`. Keep line VAT categories consistent for mixed-rate invoices and follow the API totals schema. Monetary fields require the specified precision; the old universal per-line EUR 0.01 validation tolerance and unconditional sum-of-rounded-lines rule were not confirmed. Do not silently adjust VAT to force acceptance.

Determine withholding separately under `gr-cross-border`/`gr-payroll` before coding it. A stamp/duty field name is not proof that old stamp duty or a solidarity contribution is payable in 2026; the current API describes the former stamp-duty total as digital transaction duty. Identify applicable law rather than copying legacy tax-code examples. [API summary fields](https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf).

| Common income category | API description | Source |
|---|---|---|
| `category1_1` | Merchandise sales | API appendix 8.8: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |
| `category1_2` | Products sales | API appendix 8.8: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |
| `category1_3` | Services revenue | API appendix 8.8: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |
| `category1_5` | Other revenue/profits, not third-party sales | API appendix 8.8: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |
| `category1_7` | Third-party revenue, not an automatic subsidies/grants category | API appendix 8.8: https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf |

Check the current designation combinations/E3 mapping for the transaction, including grants. Classifications may be supplied in the documented structures or separately; do not assert that every line must always carry income classification at original issue. Preserve any original, corrective invoice/credit note, cancellation MARK, classification update and correspondence as a traceable chain.

### 5. Retain records and reconcile to returns

Under [Law 4308/2014 arts. 7 and 15](https://minfin.gov.gr/wp-content/uploads/2024/02/%CE%9D-4308-2014.pdf), retain accounting records for the longer of five years from period end and the period required by other law. Provide search, display and printing or reproduction. Keep invoice authenticity and integrity evidence and ensure readability from issue through retention. Under [TPC art. 13(2)](https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf) count the five-year minimum from the end of the tax year in which the filing obligation arises. Extend through applicable art. 37(2)–(3) assessment periods or, for an audit claim, final adjudication or full extinguishment by payment. Use the longer applicable period. The provider or self-provider retains document, authentication and supporting data for the entity’s required period. The entity keeps its own records too, including XML, responses, MARKs, URLs, corrections and delivery evidence. [A.1112 art. 5(10)](https://www.aade.gr/sites/default/files/2025-08/a1112_2025fek.pdf).

For a written AADE information request, respond within **10 working days** of notification. The competent head may extend that period on sufficient evidence of difficulties outside the taxpayer’s fault. The same ordinary period applies to requested accounting or related document copies, with a separate exception on evidence of such difficulties. Supply electronic copies for electronic records. Single-entry taxpayers need not supply copies of their books for years they declare all related income and expense information sent to myDATA. That exception does not excuse a separate document request. Keep the delivery receipt. [TPC art. 14](https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf).

Reconcile issued/received invoices, fiscal-device retail streams, credit notes/cancellations, classification and myDATA totals against the ledger before preparing VAT or income returns. Preserve corrections and differences. [TPC art. 16(2)](https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf) sets a statutory floor for taxable transactions/revenue based on transmitted documents and says tax credits and deductible expenses are not taken into account if their supporting documents have not been transmitted under paragraph 1. A missing MARK alone, particularly with a documented outage, is not the same factual finding as a supporting document never transmitted. Apply the current implementing scope, correction/recipient remedies and VAT guidance in `greece-vat-return` to input VAT; use the actual current prefill/deviation and expense-classification instructions before filing. Do not claim automatic buyer classification, a universal loss of credit solely because a MARK is absent, precautionary assessment from myDATA alone or an automatic high-risk designation without the missing legal instructions. For B2G keep separate PEPPOL/public-buyer receipt status. RequestDocs/RequestTransmittedDocs include paginated retrieval; pass nextPartitionKey and nextRowKey from the continuation token into the same method until retrieval is complete. [API section 6.2](https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf).

## Worked cases

### Choose the invoice mandate cohort at the threshold

Two calendar-year businesses each issue an otherwise covered domestic business invoice. A reported EUR 1,000,001 gross revenue for 2023; B reported exactly EUR 1,000,000. The law says **over**, so A is in the first cohort and B in the second, not the first. Their legal start dates are 2 March and 2 November 2026 respectively. For parallel ERP use B must separately prove the timely declaration effective no later than 2 November; the arithmetic alone does not grant that transition. For a legal person or entity whose tax year did not end on 31 December 2023 use the filed return for the year beginning in 2023. If B qualifies, 31 January 2027 is its final overlap day. On 1 February 2027 B cannot rely on that exception. [A.1128/2025 art. 1(3)](https://www.aade.gr/sites/default/files/2025-09/a1128_2025fek.pdf); [A.1044/2026](https://www.aade.gr/sites/default/files/2026-02/a1044fek.pdf); [A.1197/2026](https://www.aade.gr/sites/default/files/2026-10/A1197_2026_fek.pdf).

```oa-check
name: Greece mandatory invoice cohort, strict 2023 turnover threshold
inputs:
  threshold: 1000000
  revenue_a: 1000001
  revenue_b: 1000000
steps:
  - a_excess: revenue_a - threshold
  - b_excess: revenue_b - threshold
expected:
  a_excess: 1
  b_excess: 0
```

## When to refuse or refer

Stop if the client's mandate cohort/declaration, source VAT treatment, accepted classification, channel or response is unresolved. Do not represent an ERP upload as mandatory e-invoice issue, a MARK as a legal tax opinion, a prepared file as filed, or a public-buyer invoice as accepted without evidence. Use the precise current source/channel for special-form eligibility, farmer/retail exceptions, B2G technical profiles and outage cures. Keep the unsupported items below out of an implementable compliance answer.

## Filing and payment

### Statutory sanctions, not an automatic assessment

Use the statutory table only to identify possible exposure. Confirm the law at the breach date, the liable entity, the actual transmission obligation and any commencement decision before calculating a penalty. In particular, keep the art. 58(3)–(6) schedule out of assessments until its implementation under TPC art. 83 is established. Amount pairs below are for single-entry and double-entry books respectively.

Once the mandate applies, issuing manually or by ordinary ERP outside a valid overlap generally counts as non-issue. First test the exceptional power or internet outage and the applicable A.1138 art. 5(6) reporting procedure. [AADE E.2004/2026 ¶2](https://www.aade.gr/sites/default/files/2026-02/e2004ada.pdf).

| Breach and conditions | Statutory consequence | Source |
|---|---|---|
| Fiscal-device retail data not transmitted, VAT-bearing | 50% of related VAT, minimum EUR 250 single-entry/EUR 500 double-entry per audit | TPC art. 58(1)(α): https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf |
| Same without VAT, for each untransmitted item under the per-audit wording | EUR 500 single-entry/EUR 1,000 double-entry per audit | TPC art. 58(1)(β): https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf |
| Repeat of those retail breaches | Double fine | TPC art. 58(2): https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf |
| Omitted issuer summaries for invoices, self-billing expenses, acquisition titles or accounting documents under special tax provisions | 10% net value, cap EUR 250 per day | TPC art. 58(3)(α): https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf |
| Failure to transmit payroll, depreciation or other income and expense adjustments. For omitted income classifications by an issuer or self-billing recipient, the omission must also keep those classifications out of the relevant income tax return | EUR 250 single-entry/EUR 500 double-entry per tax year per breach | TPC art. 58(3)(β): https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf |
| Issuer sends after buyer reports omission or deviation and the initial transmitted value was below the actual value | 5% of each document's net value | TPC art. 58(3)(γ): https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf |
| Missing digital-delivery data | EUR 100 each, cap EUR 500/day and EUR 20,000/year, for the applicable obligation/period | TPC art. 58(3)(δ): https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf |
| Late rather than omitted art. 58(3)(α), (β), (δ) data | Half the respective omission fine | TPC art. 58(5): https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf |
| Required e-invoice not issued, VAT-bearing, established by audit | Treated as non-issue; 50% VAT, minimum EUR 250/EUR 500 by book category per audit; repeat 100% minimum EUR 500/EUR 1,000; further repeat 200% minimum EUR 1,000/EUR 2,000 | TPC art. 57(6): https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf; AADE interpretation: https://www.aade.gr/sites/default/files/2026-02/e2004ada.pdf |
| Required e-invoice not issued, no VAT, ordinary first offence | EUR 500/EUR 1,000 by book category per audit | TPC art. 57(5): https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf; same AADE interpretation: https://www.aade.gr/sites/default/files/2026-02/e2004ada.pdf |

The repeat test requires the same breach within five years from notification of the act finding and sanctioning the earlier breach. A further repeat must follow the repeat within five years from notification of the original act. The general multipliers are double then quadruple unless the Code specifies otherwise. Apply the specific schedules above first. For the same breach, the highest fine generally controls unless a specific rule applies. Check the VAT overlap in art. 57(8) with arts. 53(6) and 54(2) before combining amounts. The offset for art. 57(6) uses the proportional 50% amount, excluding minima and enhanced repeat amounts. [TPC arts. 3, 57, 65–67](https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf).

Article 58(3)(ε) lists EUR 100 per omitted other collection, refund or order document. Article 58(4) excludes the fine for related collection documents if the associated revenue invoice was issued before any audit. Keep this narrow exception separate from ordinary invoice and classification omissions. [TPC art. 58](https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf). Route VAT return, payment and related penalties to `greece-vat-return` and income or withholding to the relevant Guide.

## Completion checklist

Retain the scope/cohort decision, filed declaration, approved channel, versioned schema/mapping, source invoice and legal tax treatment, exact XML/response and MARK/error status, QR/delivery evidence, corrections/outage log, complete retrieved records, ledger-to-myDATA-to-return reconciliation, retention date and unresolved tasks. Do not report success until both legal issue/delivery and data transmission requirements for this job are satisfied.

## Sources

| Source and actual scope read | URL | Read on |
|---|---|---|
| A.1128/2025 arts. 1-2: read for transactions, channels, revenue cohort and original dates; dates replaced by the later decisions below | https://www.aade.gr/sites/default/files/2025-09/a1128_2025fek.pdf | 2026-12-19 |
| A.1044/2026 single article: read for first cohort dates, conditional parallel use and B2G reservation | https://www.aade.gr/sites/default/files/2026-02/a1044fek.pdf | 2026-12-19 |
| A.1197 and A.1198/2026, Gazette B 5905, read for the second issue cohort and the separate receipt, movement, olive and coding dates | https://www.aade.gr/sites/default/files/2026-10/A1197_2026_fek.pdf | 2026-12-19 |
| A.1129/2025 art. 3, read for timologio declaration, fields and incentive context only | https://www.aade.gr/sites/default/files/2025-09/a1129-2025fek.pdf | 2026-12-19 |
| AADE public e-invoicing page: read for current channel summary, declaration coverage and separate delivery timeline | https://www.aade.gr/node/15728 | 2026-12-19 |
| AADE FAQ, read for application coverage, channels and conflicting start-date text superseded by A.1197 | https://www.aade.gr/ypohreotiki-ilektroniki-timologisi-psifiaka-parastatika-diakinisis-syhnes-erotiseis | 2026-12-19 |
| A.1112/2025 arts. 5–7, read for provider retention, declarations, QR, delivery and outages | https://www.aade.gr/sites/default/files/2025-08/a1112_2025fek.pdf | 2026-12-19 |
| E.2004/2026 ¶2, read for non-issue and outage qualification | https://www.aade.gr/sites/default/files/2026-02/e2004ada.pdf | 2026-12-19 |
| AADE technical landing: read for current v2.0.2 and official specification/XSD/combination links, not the uninspected zip's filenames | https://www.aade.gr/mydata/tehnikes-prodiagrafes-ekdoseis-mydata | 2026-12-19 |
| ERP API v2.0.2: read for registration/headers/endpoints, methods, party/document/summary/failure/classification structures, response/error and retrieval rules, appendix 8.1 invoice-type codes 1.1, 2.1, 5.1 and 5.2 and income categories; selected relevant sections read, including provider URL parameters in §5 | https://www.aade.gr/sites/default/files/2026-09/myDATA%20API%20Documentation%20v2.0.2_official_erp_1.pdf | 2026-12-19 |
| Ministry Law 4308/2014 text, arts. 7–10, 15: read for records, invoice content and integrity; this 2024 text does not establish the later mandatory-issue amendment | https://minfin.gov.gr/wp-content/uploads/2024/02/%CE%9D-4308-2014.pdf | 2026-12-19 |
| Law 5104/2024, Gazette A 58, read for statutory arts. 3, 13–14, 16, 57–58, 65–67 and 83. This is the enacted statutory text. Confirm subsequent amendments and implementing decisions for a live assessment | https://www.aade.gr/sites/default/files/2024-10/5104_2024_a58.pdf | 2026-12-19 |
| GSIS provider requirements: read for AADE/PEPPOL certification and interoperability, not every B2G field/profile | https://www.gsis.gr/polites-epiheiriseis/pliromes-kai-eispraxeis/e-invoice/parohoi-ypiresion-ilektronikis-timologisis | 2026-12-19 |
| GSIS PEPPOL/EN 16931: read for national authority and European semantic standard | https://www.gsis.gr/peppol-eyropaiko-protypo-elot-en-16931 | 2026-12-19 |

Not yet confirmed for use are the current A.1138 entity and farmer exceptions, special-entry eligibility, fiscal-device specifics, remaining transmission and classification deadlines, power and ERP outage cure timing, return prefill and deviation tolerances, actual XSD archive contents and designation/E3 combinations, provider-specific credentials and signing integration, B2G CIUS/BIS/UBL profile and receipt/payment references, AFM validation service, DOY, retail literal and other channels’ QR obligations, a universal EUR 0.01 tolerance, blanket six-year VAT or indefinite litigation retention, automatic VAT loss from a missing MARK, automatic expense classification, myDATA-only risk or precautionary assessment, later TPC amendments and commencement of each art. 58 sanction. Do not rely on these outcomes. Check this point with one of our partner accountants.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.
