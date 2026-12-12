---
name: philippines-vat
description: "Calculate Philippine VAT for 2026, check registration and classify sales and purchases. Reconcile input tax, nonresident digital services and creditable VAT withheld to BIR Forms 2550Q and 1600-VT."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/philippines-vat"
  jurisdiction: "PH"
  tax_year: "2026"
  last_updated: "2026-12-12"
---

# Philippines VAT v3.0

> **General reference only.** Have a qualified Philippine tax professional review the facts, documents, elections and deadlines before filing, paying, amending a return or taking a tax position.

## Scope

Use this method with `vat-workflow-base` to prepare a Philippine business's quarterly VAT computation in pesos (₱) for 1 January to 31 December 2026. Return the supporting calculations, the Bureau of Internal Revenue (BIR) form entries and any unresolved items. Calculate output VAT less allowable input VAT first. Then apply VAT credits, payments and penalties.

The National Internal Revenue Code (NIRC) applies as amended by TRAIN (RA 10963), CREATE (RA 11534), the Ease of Paying Taxes Act (EOPT, RA 11976), VAT on Digital Services (RA 12023), CREATE MORE (RA 12066) and CMEPA (RA 12214).

| 2026 transaction | Rate and base | Authority |
|---|---|---|
| Taxable sale, barter or exchange of goods or property, services and property leases | 12% of VAT-exclusive gross sales | [NIRC ss. 106 and 108, Form 2550Q guide, A and B](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf) |
| Taxable import of goods | 12% of customs value plus duties, excise and other charges. For duties based on quantity or volume, use landed cost plus excise. Pay before release. | [NIRC s. 107, Form 2550Q guide, C](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf) |
| Qualifying exports and other zero-rated supplies | 0% output VAT. Related input tax can qualify for credit or refund. | [NIRC ss. 106(A)(2) and 108(B), RR 10-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2010-2025.pdf) |
| Exempt sales | No output VAT. Remove directly related input tax and the exempt share of common input tax. | [Form 2550Q, Part V, Schedule 2](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) |

**Form 2550Q is the only mandatory periodic VAT return for a domestic VAT filer.** File and pay within 25 days after each taxable quarter. Form 2550M is optional and has no prescribed deadline. Switching carries no penalty. Separate withholding and nonresident filing obligations still apply. [NIRC s. 114(A), RMC 52-2023](https://bir-cdn.bir.gov.ph/local/pdf/RMC%20No.%2052-2023.pdf)

## Ask the client first

1. Which quarter, taxpayer identification number (TIN), revenue district office (RDO), branches, VAT registration dates and BIR size classification appear on the registration records? Is this an amended or final return?
2. What were non-exempt gross sales for the past 12 months? What contracts or forecasts support the next 12 months? Was there a voluntary election?
3. Which sales were billed, returned, discounted or adjusted? Obtain the sales journal, VAT invoices, credit notes, export and foreign currency records, exemption evidence and incentive certificates.
4. Which purchases serve taxable, zero-rated, exempt or private activities? Obtain the purchase journal, supplier invoices, customs assessments, proof of payment and capital goods schedule.
5. Who supplied each digital service, where was it consumed and who withheld VAT? Obtain buyer status, contracts, invoices, filed remittance returns and government VAT withholding certificates.
6. What remains from the prior return? Reconcile carry-overs, refund claims, earlier payments and unpaid or recovered balances to the original invoices, written credit terms and bank records.

## The method, step by step

### 1. Establish registration and complete Part I

Under **NIRC s. 236(F)(1)(a) and (b)**, register if non-exempt gross sales exceeded **₱3,000,000** in the past 12 months **or** there are reasonable grounds to expect them to exceed that amount in the next 12 months. Exclude exempt transactions under s. 109(A) to (CC) and count zero-rated sales. Exactly ₱3,000,000 alone does not trigger compulsory registration. The threshold is subject to adjustment every 3 years using the Philippine Statistics Authority (PSA) consumer price index. [Registration tests, RMC 126-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf) · [Threshold, RR 13-2018](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%2013-2018.pdf) · [Indexation, RR 3-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2024.pdf)

If neither compulsory test applies, the business may register voluntarily with its head office RDO. The election is irrevocable for 3 years under **NIRC s. 236(G)** as renumbered by RA 11976 s. 34 ([RA 11976, s. 34](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96948)). [RR 13-2018, s. 4.109-2](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%2013-2018.pdf) cites the former **s. 236(H)** and counts from the election quarter. Check the special irrevocable election for qualifying radio and television franchisees separately.

A registered taxpayer keeps filing until cancellation, including nil quarters and periods below the threshold. A business that failed to register when required still owes output VAT and must file. Disallow input credits for the unregistered period under s. 236(F)(2). [Form 2550Q guide, Who Shall File](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf) · [RR 7-2024, s. 236](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%207-2024.pdf)

A non-VAT business exempt solely under s. 109(CC) generally owes 3% of quarterly gross sales under s. 116. Check exclusions such as cooperatives and eligible self-employed taxpayers who elected the 8% income tax option. [RR 13-2018, percentage tax](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%2013-2018.pdf)

Enter the period and amendment status in Items 1 to 6, taxpayer details in Items 7 to 12, classification in **Item 13** and special relief in Items 14 and 14A. Use the BIR classification or reclassification notice. For size, use total business and professional sales for the taxable year, net of VAT before other deductions. Exclude employment compensation, passive income under ss. 24, 25, 27 and 28 and s. 32(B) exclusions. This annual test differs from the rolling registration test. [Form 2550Q, Part I](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf)

| Item 13 classification | Annual gross sales threshold | Authority |
|---|---|---|
| Micro | Below ₱3,000,000 | [RR 8-2024, s. 21(b)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf) |
| Small | ₱3,000,000 to below ₱20,000,000 | [RR 8-2024, s. 21(b)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf) |
| Medium | ₱20,000,000 to below ₱1,000,000,000 | [RR 8-2024, s. 21(b)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf) |
| Large | ₱1,000,000,000 or more | [RR 8-2024, s. 21(b)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf) |

### 2. Reconcile gross sales and VAT invoices

Apply **gross sales on an accrual basis** for goods and services. For services already rendered, recognise sales on billing, including sales to government. Include materials supplied with the service. Exclude qualifying third-party payments and reimbursements that do not benefit the seller. Match collections to the original bill so the same sale enters the return once. For a wholly standard-rated VAT-inclusive price, divide by 1.12 to obtain gross sales excluding VAT. The difference is output VAT. Split mixed invoices before extracting tax. [RR 3-2024, ss. 106 and 108](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2024.pdf) · [Form 2550Q guide, rates and bases](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf)

Issue a **VAT invoice** for every sale, barter, exchange or lease covered by s. 113. Keep daily subsidiary sales and purchase journals, invoices and accounting records. Check the invoice serial number, date, parties' names and TINs, VAT registration, description, quantity, unit cost, sales amount and separately stated VAT. Identify ‘zero-rated sale’ and ‘VAT-exempt sale’ components and show each tax calculation separately. [RR 7-2024, ss. 113 and 235 to 238](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%207-2024.pdf) · [RMC 126-2024, s. 113](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf)

For an erroneous invoice, apply s. 113(D). Missing sales amount, VAT, either party's name or TIN, description or date prevents reliance on the ordinary input credit. Obtain a correction. Other omissions can leave the issuer liable whilst preserving the buyer's credit. An unmarked exempt sale can make the supplier liable for output VAT. Refer a non-VAT seller's invoice marked VAT for the special issuer liability and purchaser credit tests.

Under [RR 11-2024, s. 8](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2024.pdf), an **Official Receipt (OR) alone cannot support input VAT in 2026**.

- Use leftover ORs only as supplementary payment evidence stamped ‘THIS DOCUMENT IS NOT VALID FOR CLAIM OF INPUT TAX.’
- From 27 April 2024, properly inventoried manual or loose-leaf stock can serve as invoices until exhausted if the old title is struck out, ‘Invoice’ or an appropriate invoice title is stamped and all required information is present. Check the inventory report due 31 July 2024. The converted document qualifies as an invoice.
- The system reconfiguration deadline was 31 December 2024. The maximum approved 6-month extension ended on 30 June 2025. Reject system-generated ORs for 2026 supplies, even if overstamped.

### 3. Assign digital services to the correct payer

Under NIRC ss. 108, 108-A, 108-B and 114 as amended by RA 12023, treat an essentially automated online service such as cloud software as consumed in the Philippines if the buyer is located there. Check billing, payment, access and contract data. Where indicators conflict, obtain 2 consistent pieces of evidence. Establish whether the buyer is in business using the TIN and other records. A provider unable to establish business status after reasonable efforts in good faith treats the buyer as a consumer. [RMC 126-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf) · [RR 3-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2025.pdf)

A nonresident digital service provider (NRDSP) has no physical presence in the Philippines. [RMC 58-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2058-2025%20Digest.pdf) extended the registration deadline from 1 June 2025 to **1 July 2025**. VAT still applied from **2 June 2025** under [RR 14-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2014-2025.pdf), s. 14. During the transition, NRDSPs could register or update their details through the VAT on Digital Services (VDS) Portal or the Online Registration and Update System (ORUS).

NRDSPs must register and file **BIR Form 2550-DS** quarterly through the VDS Portal even if their transactions are **purely B2B**. The buyer's Form 1600-VT does not replace the NRDSP's return. [RMC 47-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2047-2025%20Digest.pdf)

Before calculating 12% VAT in pesos, check the exemptions in the boundary table. Under [RMC 47-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2047-2025%20Digest.pdf), NRDSP services are **VAT-exempt** if directly attributable to the export activity of an export-oriented enterprise (EOE) or the registered project or activity of a qualifying registered business enterprise (RBE). The 0% rate under [RR 10-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2010-2025.pdf) applies separately to eligible local purchases.

| Supply | Rate, payer and timing | Authority |
|---|---|---|
| Resident VAT-registered provider | Account for 12% VAT on taxable domestic digital sales through the ordinary return. | [RR 3-2025, s. 108](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2025.pdf) |
| NRDSP to a Philippine business or government buyer (B2B) | The buyer withholds 12% under the reverse charge, files electronically and remits within 10 days after the end of the month of withholding. This includes non-VAT businesses and purchases from unregistered NRDSPs. | [RR 3-2025, s. 114(C) and (D)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2025.pdf) |
| Form 1600-VT for B2B digital purchases | Use alphanumeric tax code (ATC) WV080 for a private withholding agent or WV090 for a government withholding agent, both at 12%. | [RMC 49-2025, Form 1600-VT](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2049-2025%20Digest_v2.pdf) |
| NRDSP to a Philippine consumer (B2C) | The NRDSP accounts for 12% on taxable gross sales, files electronically and pays through the VDS Portal within 25 days of quarter end. Monthly payment leaves the quarterly obligation in place. | [RR 3-2025, s. 108-B](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2025.pdf) |
| Resident VAT-registered e-marketplace with a nonresident merchant | Withhold 12% of the merchant's gross sales of taxable digital services consumed in the Philippines and remit on Form 1600-VT under WV100 within 10 days after the month of withholding. If the buyer pays directly into the merchant's account outside the platform's control, the platform has no liability to withhold or pay VAT on that sale. Any separate platform service fee charged to a Philippine buyer remains taxable. | [RR 3-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2025.pdf) · [RMC 47-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2047-2025%20Digest.pdf) · [RMC 49-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2049-2025%20Digest_v2.pdf) |
| Nonresident e-marketplace controlling the supply | For covered consumer sales by nonresident merchants, account for 12% within 25 days of quarter end if the platform controls key aspects and sets terms or participates in ordering or delivery. | [RR 3-2025, s. 108-B](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2025.pdf) |

Use **Item 45** of the April 2024 [Form 2550Q, Part IV](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) only for eligible services rendered by nonresidents. For B2B digital purchases under WV080 or WV090, the VAT-registered buyer's **filed Form 1600-VT** supports the input VAT claim. Retain the invoice and proof of remittance. Withholding under WV100 on a merchant's sales does not itself entitle the platform to an input VAT credit. A non-VAT buyer includes VAT in cost or expense. An NRDSP cannot claim input credits. Reconcile any tax already collected by the supplier before claiming. [RR 3-2025, input tax](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2025.pdf) · [RMC 47-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2047-2025%20Digest.pdf) · [RMC 49-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2049-2025%20Digest_v2.pdf)

Check the NRDSP's digital or commercial invoice for date, reference number, buyer identification including TIN if any, description, total and VAT treatment. Separate taxable, zero-rated and exempt components. For consumer sales, check that the total indicates VAT is included. For B2B sales, establish the amount the buyer must remit even if the supplier omitted VAT. An electronic invoice in English or with an English translation is acceptable without BIR invoice registration or authority to print. [RMC 126-2024, s. 113(B)(5)](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf) · [RR 3-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2025.pdf)

### 4. Calculate Part IV output VAT

Use the [April 2024 Form 2550Q, Part IV](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf). Column A holds sales excluding VAT and column B holds tax. Apply the boundary table below to each supply.

- Enter VATable sales at **31A** and their output VAT at **31B**, zero-rated sales at **32A** and exempt sales at **33A**. Item **34A** is 31A + 32A + 33A. Item **34B** equals 31B.
- At **35B**, deduct only eligible output VAT on uncollected receivables. Under NIRC s. 110(D), claim in the quarter after the written payment term, including any extension, expires. Check that the sale on credit falls under EOPT, the invoice separately states VAT, the sales list identifies the buyer, the seller declared and fully paid the VAT and the VAT component was never deducted as a bad debt. Restrict the claim to the unpaid portion. Follow [RMC 65-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2065-2024%20Digest.pdf) (Q&A No. 4 and its stamping, buyer-copy and recovery rules). Mark the seller's copy ‘Claimed Output VAT Credit’, record any part payment and give the buyer a copy for its input adjustment. [RR 3-2024, uncollected receivables](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2024.pdf)
- At **36B**, add back VAT on amounts recovered this quarter only to the extent previously deducted. Match each recovery to its original adjustment. On collection, stamp the seller's invoice copy ‘Recovered’ with any part payment shown. **37B = 34B − 35B + 36B**.

### 5. Work out allowable input VAT in Parts IV and V

For domestic goods, check the VAT invoice and completion of the sale. For services, leases and licences, check payment of the fee, rent or royalty under s. 110(A)(2). For imports, match the customs entry to VAT paid before release. Exclude private use. Trace business meals, vehicles, utilities and professional fees to the taxable activity and supporting documents. Income tax entertainment ceilings do not determine VAT credits. [RMC 126-2024, s. 110](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf) · [Form 2550Q guide, input tax](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf)

| Part IV items | Calculation and supporting schedule | Authority |
|---|---|---|
| 38 to 43 | Bring forward previous-quarter excess input tax at 38 and Schedule 1 column E at 39. Enter eligible transitional input tax at 40, presumptive input tax at 41 and specified other input at 42. Sum 38B to 42B at 43B. | [Form 2550Q, Parts IV and V](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) |
| 44 to 49 | Enter domestic purchases at **Item 44**, including eligible local purchases from RBEs (WV110). Reserve **Item 45** for eligible services rendered by nonresidents, including digital purchases under WV080 or WV090. Enter taxable imports at 46 and specified other purchases at 47. Show bases in A and input VAT in B. Use 48A for domestic purchases with no input tax and 49A for exempt imports. | [Form 2550Q, Part IV](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) · [RR 9-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%209-2025.pdf) · [RMC 49-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2049-2025%20Digest_v2.pdf) |
| 50 and 51 | Sum 44A to 49A at 50A and 44B to 47B at 50B. Available input tax at 51B equals 43B + 50B. | [Form 2550Q, Part IV](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) |
| 52 | Check the original deferral for capital goods whose aggregate acquisition cost exceeded ₱1,000,000 in a calendar month, excluding VAT. Transfer Schedule 1 column I to 52B. | [RMC 126-2024, s. 110(A)(2)](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf) |
| 53 | Use Schedule 2 for input tax attributable to exempt sales, including the exempt share of common costs. | [Form 2550Q, Schedule 2](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) |
| 54 to 57 | Remove VAT claimed for refund or tax credit certificate (TCC) at 54. Reverse previously claimed input VAT on unpaid payables at 55 when the supplier takes the corresponding output credit. Specify other deductions at 56. Sum 52B to 56B at 57B. | [Form 2550Q, Part IV](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) |
| 58 and 59 | At 58B restore input VAT previously deducted on payables now settled. The printed April 2024 Form 2550Q gives 59B = 57B + 58B and 60B = 51B less 59B. Check how the BIR filing platform handles the sign of 58B before filing. | [Form 2550Q, Part IV](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) |
| 60 and 61 | Allowable input tax at 60B equals 51B less 59B. Net VAT payable or excess input tax at 61B equals 37B less 60B. Transfer 61B to Part II Item 15. | [Form 2550Q, Part IV](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) |

**Item 58B sign check.** With 100 available, 20 in deductions and 5 entered as positive at 58B, the printed April 2024 Form 2550Q gives **100 - (20 + 5) = 75** at 60B. The economic effect of restoring the previously deducted VAT is **100 - 20 + 5 = 85**. If 58B is non-zero, verify how eBIRForms or eFPS handles the sign before filing. Check this point with one of our partner accountants.

**Schedule 1.** Only purchases or imports up to 31 December 2021 can have a continuing amortisation schedule. Check the remaining balance and months. Do not defer input tax on new 2026 purchases. The form calculates allowance H as E divided by G times months in use in the quarter. Reconcile H to the original equal monthly amounts over 60 months or the shorter useful life. Column I is E less H. Resolve any discrepancy before filing. [Form 2550Q, Schedule 1](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) · [NIRC s. 110(A)(2)](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf)

**Schedule 2.** Attribute input tax directly first. Retain eligible input tax for taxable and zero-rated sales. Disallow the exempt share only once. For common inputs use the quarter's VAT-exclusive sales, including zero-rated sales in the denominator. [Form 2550Q, Schedule 2](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf)

`Item 53B = directly exempt input tax + (Exempt Sales / Total Sales × unattributed input tax)`

Use 33A for exempt sales and 34A for total sales. Stop the allocation if total sales are zero or records cannot distinguish common costs from directly attributable costs.

### 6. Reconcile Part II and the withholding schedules

Under [s. 114(C), RMC 126-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf), the government generally withholds **5%** of the gross payment for taxable goods and services. This became creditable on 1 January 2021. For taxable purchases from RBEs, the government withholds **12%** creditable VAT under [RR 9-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%209-2025.pdf). Check the exception for qualifying official development assistance projects. Separately test payments for property rights or leases to nonresident owners and services to unregistered nonresident suppliers for **12%** withholding at payment. Avoid duplicate withholding on digital purchases.

| Part II items | Entry | Authority |
|---|---|---|
| 15 and 16 | Start at 15 with Item 61. For **Item 16, Creditable VAT Withheld**, total Schedule 3 column D by period, withholding agent and income payment. Match the certificates. Exclude creditable withholding tax (CWT) on income and the buyer's own reverse charge. | [Form 2550Q, Parts II and V](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) |
| 17 to 20 | Enter Schedule 4 advance VAT payments at 17, VAT paid with a previously filed return for the same period on amendment at 18 and specified other credits or payments at 19. Sum 16 to 19 at 20. | [Form 2550Q, Part II](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) |
| 21 to 26 | Item 21 equals 15 less 20. Enter surcharge at 22, interest at 23 and compromise at 24. Sum 22 to 24 at 25. **Item 26 = 21 + 25**. | [Form 2550Q, Part II](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) |

Pay a positive Item 26. Reconcile any excess credits by source. Carry eligible unused input tax forward to Item 38 of the next quarter after removing claims already made. A negative Item 26 alone does not establish a cash refund or the amount to carry forward.

## Boundary and exception table

| Transaction | 2026 treatment and evidence | Authority |
|---|---|---|
| Exported goods | Apply 0% for a qualifying sale and actual shipment abroad. Check export and shipping documents, payment in acceptable foreign currency or its equivalent in goods or services and Bangko Sentral ng Pilipinas (BSP) accounting. | [RR 13-2018, s. 106(A)(2)](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%2013-2018.pdf) |
| Services to an overseas customer | For services performed in the Philippines, apply 0% for a customer doing business abroad or a nonresident who is not in business and is outside the Philippines during performance. Verify payment in acceptable foreign currency and BSP accounting. Processing, manufacturing or repacking requires subsequent export of the goods. | [RR 10-2025, s. 108(B)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2010-2025.pdf) |
| Export-oriented enterprise (EOE) | Verify export sales of at least 70% of prior taxable year production or sales with the Department of Trade and Industry's Export Marketing Bureau. Check direct attribution to export activity. Distinguish qualifying local goods and services at 0% from exempt imports under s. 109(dd). NRDSP services directly attributable to the EOE's export activity are VAT-exempt. | [RR 10-2025, ss. 106, 108 and 109](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2010-2025.pdf) · [RMC 47-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2047-2025%20Digest.pdf) |
| Qualified registered business enterprise (RBE) | Apply 0% only to eligible local purchases under Title XIII. Check the current incentive certificate, registered project and direct attribution, including qualifying incidental expenses. PEZA or Board of Investments (BOI) registration alone is insufficient. NRDSP services are VAT-exempt if directly attributable to the registered project or activity of a registered export enterprise (REE), a high-value domestic market enterprise (DME) or a DME under the transitory provisions of RA 12066. | [RR 10-2025, ss. 106 and 108](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2010-2025.pdf) · [RMC 47-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2047-2025%20Digest.pdf) |
| Local sales by an RBE | Unless exempt or zero-rated, local sales attract 12% VAT. Buyer remittance under s. 295(D) excludes zero-rated goods under s. 106(A)(2), zero-rated services under s. 108(B), exempt sales under s. 109 and zero-rated or exempt sales under Title XIII. Where s. 295(D) applies, the B2B buyer pays the RBE the VAT-exclusive price and remits VAT under WV110. Government buyers withhold 12% creditable VAT. | [RR 9-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%209-2025.pdf) · [RR 1-2026, amending s. 4(B)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%201-2026%20Digest%20FINAL.pdf) · [RMC 49-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2049-2025%20Digest_v2.pdf) |
| Taxable sales excluded from s. 295(D) buyer remittance | The **RBE seller** files and pays **12% VAT** as a regular VAT taxpayer in 3 cases. (i) The seller is a VAT-registered DME that qualifies for neither VAT zero-rating on local purchases nor VAT exemption on imports. (ii) The seller is registered with the BOI under a special law and does not claim Title XIII incentives. (iii) The sale arises from a business activity not registered with any investment promotion agency, including sales of materials, machinery and property, plant and equipment (PPE) as scrap. | [RR 1-2026, amending s. 4(B)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%201-2026%20Digest%20FINAL.pdf) |
| B2B purchases from an RBE | These rules apply only to purchases covered by s. 295(D) buyer remittance, excluding the 3 cases above where the seller remits VAT. For ecozone or freeport **goods**, file and pay on **Form 0605** for each transaction and give the seller a copy before release. For a bulk shipment covered by several invoices, the buyer may make one consolidated VAT payment on **Form 0605**. Present the form and a list of all covered invoices to the Bureau of Customs (BOC) before release. For ecozone or freeport **services** and for **BOI** goods or services, file and pay on **Form 1600-VT** by the **10th day of the following month**. For these monthly remittances, issue Form 2307 to the RBE seller quarterly or on demand. | [RR 9-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%209-2025.pdf) · [RR 1-2026, amending s. 3(A)(3)(a)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%201-2026%20Digest%20FINAL.pdf) |
| Input VAT on RBE purchases | For B2B purchases covered by s. 295(D) buyer remittance, a VAT-registered buyer may claim eligible input VAT at **Item 44** only after paying the VAT. Keep the RBE invoice showing the VAT separately as ‘VAT on Local Sales’ and the filed Form 1600-VT or Form 0605, as applicable. In the 3 cases above where the seller remits VAT, regular VAT invoice substantiation rules apply. The buyer does not need Form 1600-VT or Form 0605 to substantiate the claim. | [RR 9-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%209-2025.pdf) · [RR 1-2026, amending s. 4(B)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%201-2026%20Digest%20FINAL.pdf) · [Form 2550Q, Part IV](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) |
| RBE invoicing systems | RBEs have until **31 December 2026** to reconfigure registered CRM/POS, CAS and other invoicing systems to show ‘VAT on Local Sales’. The Commissioner of Internal Revenue (CIR) may extend the deadline further. | [RR 1-2026, amending s. 7](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%201-2026%20Digest%20FINAL.pdf) |
| Optional VAT registration for RBE local sales | An RBE under the 5% SCIT or GIE regime may register for VAT solely for local sales if all its registered activities share the same income tax incentive. It retains its existing fiscal and non-fiscal incentives, including VAT zero-rating on local purchases and VAT exemption on imports where those purchases and imports are directly attributable to registered activities. Under ss. 236(G) and 236(E)(2), the RBE cannot cancel its VAT registration for **3 years** from registration. | [RR 1-2026, amending s. 4(A)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%201-2026%20Digest%20FINAL.pdf) |
| B2C local sales by an RBE | The **RBE seller** collects and remits VAT. For activities under 5% GIE/SCIT without optional VAT registration, use Form 0605 by the 10th day of the following month. For ITH, EDR or RCIT, use quarterly Form 2550Q. | [RR 9-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%209-2025.pdf) · [RR 1-2026, amending s. 4(A)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%201-2026%20Digest%20FINAL.pdf) |
| Domestic passenger transport by land or rail | Passenger fares on PNR, LRT, MRT, jeepneys and buses fall under the Title V exemption in s. 109(1)(E). No input VAT arises on these fares. Separate land freight, generally taxable under s. 108. | [RR 13-2018, Title V services](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%2013-2018.pdf) · [RMC 126-2024, s. 108](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf) |
| Domestic and international transport | Domestic air and sea legs generally attract 12%. Transport from the Philippines abroad by domestic air or sea vessels qualifies for 0%. International carriers' outbound transport is exempt from VAT, with separate percentage tax on outbound cargo. | [RR 10-2025, s. 108(B)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2010-2025.pdf) |
| Supplies to international carriers | Qualifying services exclusively for international operations are 0%. Check route, stops and use before exempting imported fuel, goods or supplies under s. 109(u). Other use attracts 12% on that portion. | [RR 10-2025, ss. 108 and 109](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2010-2025.pdf) |
| Renewable energy | Apply 0% to qualifying renewable power or fuel. The concession does not extend to plant operation or maintenance services. | [RR 10-2025, s. 108(B)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2010-2025.pdf) |
| Housing sales | A house and lot or other residential dwelling priced at **₱3,600,000 or less** is exempt from 1 January 2024, with PSA indexation every 3 years. Separately test socialised housing under RA 7279 and property not primarily held for ordinary sale or lease. Check business use before treating a disposal as exempt. | [RR 1-2024, s. 4.109-1(B)(p)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%201-2024.pdf) |
| Residential rent | Rent up to ₱15,000 per unit per month is exempt from both VAT and s. 116 percentage tax regardless of total rent. Test higher rents together. If they do not exceed ₱3,000,000 annually, the non-VAT lessor generally pays 3% percentage tax on those rents, subject to applicable elections and exclusions. | [RR 13-2018, residential leases](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%2013-2018.pdf) |
| Prescription medicines | Under s. 109(1)(AA) as amended by CREATE, verify the exact drug, strength, dosage form and effective date against the applicable Department of Health (DOH) and Food and Drug Administration (FDA) disease-specific list. A prescription alone does not establish exemption. | [RR 13-2018, listed medicines](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%2013-2018.pdf) |
| Education and subscriptions | Exempt qualifying teaching, including online courses, by government schools and private institutions accredited by DepEd, CHED or TESDA. Check exempt online subscriptions sold to those agencies or institutions they recognise. | [RR 3-2025, s. 109(H)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2025.pdf) |
| Financial services | Check exempt bank and non-bank financial intermediary services, including digital services. A virtual asset service provider must be registered and classified by the BSP as a non-bank financial institution to qualify on that basis. Check payment processors individually. | [RR 3-2025, s. 109(V)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2025.pdf) |

**Land passenger fares.** Under NIRC s. 117 as amended by RA 11976 s. 25 ([RA 11976, s. 25](https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96948)), covered domestic land passenger carriers pay **3% percentage tax on quarterly gross sales**. Route that liability to Form 2551Q separately. The passenger cannot extract VAT from the fare.

For other s. 109 exemptions, check whether agricultural or marine food products remain in their original state. Separate exempt medical, dental, hospital and veterinary services from professionals' fees. Check the statutory exemption before classifying life insurance premiums or imported essentials. A bank transfer between own accounts, payroll contribution or tax remittance by itself supplies no evidence of a taxable purchase.

## Worked cases

Both cases use VAT-exclusive peso amounts for one 2026 quarter. Assume valid evidence, no opening balances, no other adjustments and timely filing and payment.

### Case 1. Domestic services, foreign SaaS and a government customer

A VAT-registered service firm bills ₱1,000,000 to private clients and ₱200,000 to a government client. The government certificate shows 5% creditable VAT withheld on the ₱200,000 payment base, or ₱10,000. The firm pays for ₱400,000 of taxable domestic purchases and a ₱50,000 foreign software subscription used in the Philippines.

Report ₱1,200,000 at 31A and ₱144,000 at 31B and 37B. The government sale stays in gross sales. Withhold and remit 12% of the ₱50,000 subscription (₱6,000) on Form 1600-VT under WV080 within 10 days after the month of withholding. The filed return supports 45B. Add that amount to ₱48,000 at 44B to get ₱54,000 at 60B. Item 61 and Item 15 show ₱90,000. Schedule 3 transfers ₱10,000 to Item 16, leaving **₱80,000 payable at Item 26**. The ₱6,000 remittance is a separate payment.

```oa-check
name: Domestic services with reverse charge and creditable VAT withheld
inputs:
  private_sales: 1000000
  government_sales: 200000
  domestic_purchases: 400000
  foreign_saas: 50000
  vat_rate: 0.12
  government_rate: 0.05
steps:
  - sales_31a: private_sales + government_sales
  - output_37b: sales_31a * vat_rate
  - domestic_44b: domestic_purchases * vat_rate
  - remitted_wv080: foreign_saas * vat_rate
  - input_45b: remitted_wv080
  - allowable_60b: domestic_44b + input_45b
  - net_15: output_37b - allowable_60b
  - credit_16: government_sales * government_rate
  - payable_26: net_15 - credit_16
expected:
  sales_31a: 1200000
  output_37b: 144000
  domestic_44b: 48000
  remitted_wv080: 6000
  input_45b: 6000
  allowable_60b: 54000
  net_15: 90000
  credit_16: 10000
  payable_26: 80000
```

### Case 2. Mixed sales and Schedule 2

A VAT-registered business reports ₱800,000 of VATable sales at 31A, ₱400,000 of qualifying export sales at 32A and ₱300,000 of exempt sales at 33A. Output VAT is ₱96,000. Input VAT comprises ₱24,000 for taxable sales, ₱12,000 for exports, ₱6,000 for exempt sales and ₱30,000 for shared overheads. The business makes no refund claim.

The exempt share is ₱300,000 / ₱1,500,000 = 20%. Apply it only to the ₱30,000 of unattributed input tax. Schedule 2 adds ₱6,000 of common input tax to ₱6,000 directly attributable to exempt sales. Subtract Item 53B of ₱12,000 from Item 51B of ₱72,000. Item 60B is ₱60,000, leaving **₱36,000 payable at Item 26**.

```oa-check
name: Mixed supplies with directly exempt and common input VAT
inputs:
  taxable_sales: 800000
  exports: 400000
  exempt_sales: 300000
  taxable_input: 24000
  export_input: 12000
  exempt_input: 6000
  common_input: 30000
  vat_rate: 0.12
steps:
  - sales_34a: taxable_sales + exports + exempt_sales
  - output_37b: taxable_sales * vat_rate
  - available_51b: taxable_input + export_input + exempt_input + common_input
  - exempt_share: exempt_sales / sales_34a
  - common_disallowed: exempt_share * common_input
  - disallowed_53b: exempt_input + common_disallowed
  - allowable_60b: available_51b - disallowed_53b
  - payable_26: output_37b - allowable_60b
expected:
  sales_34a: 1500000
  output_37b: 96000
  available_51b: 72000
  exempt_share: 0.20
  common_disallowed: 6000
  disallowed_53b: 12000
  allowable_60b: 60000
  payable_26: 36000
```

## When to refuse or refer

- If registration, period, sales completeness or opening balances are unresolved, provide a provisional reconciliation and list the missing records. A bank statement or supplier name alone cannot establish a VAT position.
- Hold the affected credit if the invoice, business purpose, customs evidence or withholding return is missing. Refer disputed document defects, mixed private use and differences between the filing system and the printed form before filing.
- Refer uncertain export entitlement, RBE incentives, marketplace control, cross-border cost sharing and conflicting buyer evidence. Do not assume every foreign invoice qualifies for zero-rating or every overseas service is automated.
- Refer contested assessments, possible fraud, non-registration, invoice offences, refund denials and approaching appeal deadlines promptly to a Philippine tax professional.

## Filing and payment

### Submit the return

1. File one consolidated [April 2024 Form 2550Q](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) for the head office and all branches. File and pay within **25 days after quarter end**, including a nil return where required. On cancellation, file the final return and pay within **25 days from cancellation**. Reconcile any optional Form 2550M payments once against the quarter. [Form 2550Q guide](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf) · [RMC 52-2023](https://bir-cdn.bir.gov.ph/local/pdf/RMC%20No.%2052-2023.pdf)
2. File electronically. Electronic Filing and Payment System (eFPS) users file and pay through eFPS. Other eligible filers can use eBIRForms, which included the April 2024 return from package v7.9.5. Use manual filing only when the electronic platforms are unavailable and the BIR permits it. [RMC 49-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2049-2025%20Digest_v2.pdf) · [RR 4-2024, s. 114](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%204-2024%20%28final%29.pdf)
3. Attach, where applicable, the Certificate of Creditable VAT Withheld at Source, Summary Alphalist of Withholding Agents (SAWT), approved tax debit memo and TCC. Attach the previous return and proof of payment for amendments and an authorisation letter for a representative. [Form 2550Q guide, attachments](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf)
4. Complete Part III with cash or bank debit advice at 27, cheque at 28, tax debit memo at 29 or other specified payment at 30. Pay electronically or, where permitted, at any authorised agent bank (AAB) or revenue collection officer (RCO) after filing. Retain the acknowledgement, validated deposit slip or electronic payment confirmation and reconcile to Item 26. [Form 2550Q, Part III](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf) · [RR 4-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%204-2024%20%28final%29.pdf)

For zero-rated sales, a business seeking a refund may file a separate s. 112(A) claim for eligible unused input VAT within 2 years after the close of the sales quarter. For cancellation on retirement, cessation or a qualifying change of status, assess the separate s. 112(B) claim for unused input VAT within 2 years from cancellation. Confirm the relevant cancellation and clearance dates.

Under s. 112(C), the 90-day processing period runs from submission of invoices and other supporting documents. Apply the CREATE MORE procedures to claims filed from 1 April 2025. Track the decision and any review deadline separately. [RR 13-2018, refunds](https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%2013-2018.pdf) · [RR 10-2025, s. 112(C)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2010-2025.pdf)

### Apply the correct penalty rules

Use the Item 13 class. Ordinary defaults include late filing and payment, unpaid tax shown on the return or a deficiency left unpaid after the assessment deadline. Apply the relevant surcharge to the tax due or applicable deficiency. Do not add the ordinary and fraud surcharges for the same default.

| Taxpayer | Ordinary surcharge | Wilful failure to file or wilfully false or fraudulent return | Annual interest on unpaid tax | Authority |
|---|---|---|---|---|
| Micro or small | 10% | 50% | 6% | [RR 6-2024, EOPT s. 45](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20%28final%29.pdf) |
| Medium or large | 25% | 50% | 12% | [Form 2550Q guide, penalties](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf) · [RR 21-2018, s. 249](https://bir-cdn.bir.gov.ph/local/pdf/RR%2021-2018.pdf) |

Under s. 249, deficiency interest runs from the prescribed payment date until payment or notice and demand, whichever comes first. Apply delinquency interest from the applicable unpaid due date until full payment. Never charge both for the same period. [RR 21-2018](https://bir-cdn.bir.gov.ph/local/pdf/RR%2021-2018.pdf)

| Event | Consequence | Authority |
|---|---|---|
| Micro or small taxpayer amends | No amendment surcharge if the original return was filed and the tax due paid on time. Assess interest separately. | [RR 6-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20%28final%29.pdf) |
| Substantial misstatement by a micro or small taxpayer | Omitted sales or income exceeding 30% of the amount declared, or excess deductions exceeding 30% of actual deductions, are prima facie evidence of falsity or fraud. | [RR 6-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20%28final%29.pdf) |
| Micro or small taxpayer fails to file required information, keep a record or supply information | On notice and demand, ₱500 per failure, capped at ₱12,500 per calendar year. | [RR 6-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20%28final%29.pdf) |
| Compromise for a non-fraud offence under ss. 113, 237 or 238 | Micro and small taxpayers qualify for a 50% reduction in the applicable compromise amount under a valid agreement. Use the applicable standard rules for medium and large taxpayers. | [RR 6-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20%28final%29.pdf) · [Form 2550Q guide](https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf) |
| Filing at the wrong venue | EOPT removed the 25% wrong-venue penalty. | [RR 4-2024, s. 248](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%204-2024%20%28final%29.pdf) |
| Failure to issue the required invoice, s. 264(a) | On conviction, a fine of ₱1,000 to ₱50,000 and imprisonment for 2 to 4 years. | [RR 11-2024, s. 8(4)](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2024.pdf) |
| Carrying on business without s. 236 registration, s. 258 | For each act or omission on conviction, a fine of ₱5,000 to ₱20,000 and imprisonment for 6 months to 2 years. For specified excisable manufacturing, distilling, rectifying, repacking or compounding, ₱30,000 to ₱50,000 and 2 to 4 years. | [CMEPA s. 24, RMC 55-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2055-2025%20Digest.pdf) |

EOPT repealed the ₱500 annual registration fee. A certificate of registration that still shows the fee remains valid. Replace it only if other registration details change. [RMC 55-2025](https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2055-2025%20Digest.pdf) · [RR 11-2024](https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2024.pdf)

## Completion checklist

- [ ] Confirm the filing period, registration tests, effective dates, Item 13 and all branches.
- [ ] Reconcile invoices and adjustments to sales and purchase journals. Explain any differences from bank records and retain exemption and export evidence.
- [ ] Match each Form 1600-VT or Form 0605 remittance to the payer, ATC and period. Reconcile eligible domestic RBE purchases (WV110) to Item 44 and eligible nonresident services (including WV080 and WV090) to Item 45. Exclude WV100 withholding from the platform's input VAT and keep income tax CWT out of the VAT computation.
- [ ] Reconcile Schedules 1 and 2, refund claims, receivable recoveries and settled payables. Check Items 37, 60 and 61 independently.
- [ ] Tie Item 61 to 15, Schedule 3 to 16 and Schedule 4 to 17. Check Items 20, 21, 25 and 26 and document any carry-over.
- [ ] Resolve material exceptions before sign-off. Retain the filed return, attachments, payment proof and next-quarter opening balances.

## Sources

| Source and provisions checked | URL | Read on |
|---|---|---|
| BIR Form 2550Q guide, April 2024. NIRC ss. 106 to 108 and 114, filing, rates, attachments and penalties | https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20guidelines%20April%202024_final.pdf | 2026-12-12 |
| BIR Form 2550Q, April 2024 (ENCS). Part I classification, Parts II to IV items and Part V Schedules 1 to 4 | https://bir-cdn.bir.gov.ph/BIR/pdf/2550Q%20%20April%202024%20ENCS_Final.pdf | 2026-12-12 |
| RMC 52-2023. NIRC s. 114(A), quarterly obligation and optional monthly filing | https://bir-cdn.bir.gov.ph/local/pdf/RMC%20No.%2052-2023.pdf | 2026-12-12 |
| RA 11976, Ease of Paying Taxes Act. Sections 25 and 34, land passenger fares and voluntary VAT registration | https://elibrary.judiciary.gov.ph/thebookshelf/showdocs/2/96948 | 2026-12-12 |
| RR 3-2024. NIRC ss. 106, 108 and 110, billing, threshold adjustment and receivables | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2024.pdf | 2026-12-12 |
| RMC 65-2024 Digest. Q&A No. 4, uncollected receivables, invoice stamping, buyer copies and recovery | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2065-2024%20Digest.pdf | 2026-12-12 |
| RR 4-2024. NIRC ss. 114 and 248, electronic filing, payment and venue | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%204-2024%20%28final%29.pdf | 2026-12-12 |
| RR 6-2024. RA 11976 s. 45, reduced penalties, interest and compromise | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%206-2024%20%28final%29.pdf | 2026-12-12 |
| RR 7-2024. NIRC ss. 113 and 235 to 238, invoices, records and registration | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%207-2024.pdf | 2026-12-12 |
| RR 8-2024. NIRC s. 21(b), taxpayer classes and gross sales | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%208-2024.pdf | 2026-12-12 |
| RR 11-2024. RR 7-2024 s. 8, conversion, system deadlines and NIRC s. 264(a) | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2011-2024.pdf | 2026-12-12 |
| RR 1-2024. Section 4.109-1(B)(p), residential property threshold and indexation | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%201-2024.pdf | 2026-12-12 |
| RR 3-2025. RA 12023, ss. 108, 109, 110, 113 and 114, digital services, withholding and proof | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%203-2025.pdf | 2026-12-12 |
| RR 14-2025. RR 3-2025 s. 14, registration and start of VAT | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2014-2025.pdf | 2026-12-12 |
| RMC 47-2025 Digest. NRDSP registration, Forms 2550-DS and 1600-VT, marketplace payments and exemptions for RBEs and EOEs | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2047-2025%20Digest.pdf | 2026-12-12 |
| RMC 58-2025 Digest. Extended NRDSP registration deadline and continuing VAT obligations | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2058-2025%20Digest.pdf | 2026-12-12 |
| RMC 49-2025. Read for Form 2550Q availability, eFPS, eBIRForms and Form 1600-VT codes | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2049-2025%20Digest_v2.pdf | 2026-12-12 |
| RMC 126-2024. RA 12023, NIRC ss. 108 to 110, 113, 114 and 236(F), including the registration tests | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%20126-2024%20Digest.pdf | 2026-12-12 |
| RR 9-2025. CREATE MORE, NIRC s. 295(D), RBE local sales, government withholding and input VAT evidence | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%209-2025.pdf | 2026-12-12 |
| RR 1-2026 Digest. Amendments to RR 9-2025, ss. 3(A)(3)(a), 4(A), 4(B) and 7, bulk payments, optional VAT registration, exclusions and invoicing deadline | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%20No.%201-2026%20Digest%20FINAL.pdf | 2026-12-12 |
| RR 10-2025. CREATE MORE, NIRC ss. 106(A)(2), 108(B), 109(u), 109(dd) and 112(C) | https://bir-cdn.bir.gov.ph/BIR/pdf/RR%2010-2025.pdf | 2026-12-12 |
| RR 13-2018. TRAIN, ss. 109, 110, 112, 114 and former 236(H), exemptions, elections, capital goods and refunds | https://bir-cdn.bir.gov.ph/local/pdf/Digest%20RR%2013-2018.pdf | 2026-12-12 |
| RR 21-2018. NIRC s. 249, interest rate and non-overlapping periods | https://bir-cdn.bir.gov.ph/local/pdf/RR%2021-2018.pdf | 2026-12-12 |
| RMC 55-2025. RA 12214 s. 24, NIRC s. 258 and repeal of the annual registration fee | https://bir-cdn.bir.gov.ph/BIR/pdf/RMC%20No.%2055-2025%20Digest.pdf | 2026-12-12 |

Not yet confirmed: The DOH and FDA listing for any specific medicine on the supply date, the taxpayer's incentive entitlements, any transitional or presumptive input credit without supporting schedules and any special filing extension for the taxpayer.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-12. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `philippines-vat` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/philippines-vat. If neither is available, confirm every figure against the official source pages cited above before relying on it.
