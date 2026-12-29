---
name: au-nonresident-cgt-2
description: "Route Australian capital gains tax and purchaser withholding questions for foreign residents to au-nonresident-cgt. Check the event, contract and payment dates separately."
jurisdiction: AU
tax_year: 2026
tax_year_notes: "Check the law at the event and the withholding rules for the contract. Separate earlier years from 2026-27 and later changes."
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
  - au-nonresident-cgt
---

# Australian capital gains tax for foreign residents

## Scope and who this is for

Load `au-nonresident-cgt` for a foreign resident selling an investment or a purchaser checking foreign resident capital gains withholding. Run the purchaser checks before settlement even if the seller expects a loss. Keep the settlement calculation separate from the seller's return.

## Ask the client first

Obtain the contract, settlement instructions, ownership records, residence history, treaty position and any departure choice. Record the event date, the contract date, when ownership passes and any payment already made to the ATO. Ask for valuations, each seller's share and documents, past use of the asset and the acquisition and improvement costs.

## The method, step by step

1. Start with sections 2, 3 and 8. Test each category of taxable Australian property under the law at the event. Check land, associated rights, water entitlements, Australian permanent establishment assets, options and any departure choice. Check the applicable treaty before concluding that a gain or loss counts.
2. For shares or units, check direct participation interests including associates, holding periods and the principal asset test. Obtain market values through the ownership chain. Check the testing period on the correct side of 1 October 2026 and any alternative test time. Listing or incorporation alone cannot settle the analysis.
3. For a former home, use section 4 and check section 118-110 at the event. Document continuous foreign residence, the qualifying life event, its timing, any child's age and the ordinary exemption conditions. Do not rely on citizenship or the absence rule alone.
4. For withholding, use sections 5 and 6. Distinguish contracts before and from 1 January 2025. Check exclusions, the statutory base, the seller's status and when the buyer learned of any approved variation.
5. Check that any clearance certificate or vendor declaration applies to the asset, covers the transaction date and reaches the buyer before the buyer pays the ATO. Test any declaration against what the buyer knows or should know up to the transfer. For a declaration that an interest is not an indirect Australian real property interest, check related transactions, whether notice to the ATO is required and when the buyer must receive evidence of it.
6. For the return, check proceeds, cost base or reduced cost base, losses and concessions in order. Check residence periods and the acquisition and valuation history around 8 May 2012 before using any discount. Match rates and Medicare levy treatment to the taxpayer and year. Use the enacted transitional provisions for events from 1 July 2027. Do not carry an earlier example forward.
7. Use section 7 to check lodgement for the entity and year. Reconcile the purchaser's payment evidence, any credit and the assessment. Return the classification, dates, source documents, calculations and unresolved items to the preparer.

## When to refuse or refer

Stop if the detailed guide or material records are missing. Do not calculate from this entry. Refer unresolved residence, treaty or valuation issues, revenue account sales, trust distributions and transactions outside the guide's dates or entity rules. If payment has already occurred or documents conflict, verify the available remedy before changing the settlement figures or claiming a credit.

## Sources

| Official source | Provisions checked | Read on |
|---|---|---|
| [Income Tax Assessment Act 1997, Division 855](https://www.legislation.gov.au/C2004A05138/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_9/document_9.html) | Sections 855-10 to 855-30 on asset types, timing and market values | 2026-12-13 |
| [Income Tax Assessment Act 1997, section 960-195](https://www.legislation.gov.au/C2004A05138/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_10/document_10.html) | Direct participation interests of the holder and associates | 2026-12-13 |
| [Income Tax Assessment Act 1997, sections 115-115 and 118-110](https://www.legislation.gov.au/C2004A05138/2026-10-01/2026-10-01/text/original/epub/OEBPS/document_3/document_3.html) | Discount and life events, plus sections 102-5, 104-165 and 110-25 on the gain, departure choice and cost base | 2026-12-13 |
| [2026 foreign resident amendments, section 2 and Schedule 2](https://www.legislation.gov.au/C2026A00086/asmade/2026-09-15/text/original/epub/OEBPS/document_1/document_1.html) | Section 2 and Schedule 2 item 39 on commencement and application to CGT events | 2026-12-13 |
| [Taxation Administration Act 1953, Schedule 1, Subdivision 14-D and Division 18](https://www.legislation.gov.au/C1953A00001/2026-11-27/2026-11-27/text/original/epub/OEBPS/document_1/document_1.html) | Sections 14-200 to 14-235 and 18-15 on certificates, declarations, variations, payments and credits | 2026-12-13 |
| [ATO, foreign resident capital gains withholding](https://www.ato.gov.au/individuals-and-families/investments-and-assets/capital-gains-tax/foreign-residents-and-capital-gains-tax/foreign-resident-capital-gains-withholding/foreign-resident-capital-gains-withholding-overview) | Contract periods and settlement | 2026-12-13 |
| [ATO, CGT discount for foreign residents](https://www.ato.gov.au/individuals-and-families/investments-and-assets/capital-gains-tax/foreign-residents-and-capital-gains-tax/cgt-discount-for-foreign-residents) | Residence history and acquisition date | 2026-12-13 |
| [Treasury Laws Amendment (Tax Reform No. 1) Act 2026, Schedule 1](https://www.legislation.gov.au/C2026A00049/asmade/2026-06-26/text/original/epub/OEBPS/document_1/document_1.html) | Part 1 and application provisions, including item 83 on events from 1 July 2027 | 2026-12-13 |

Not yet confirmed: the client's residence, asset classification, withholding documents and entitlement to any credits depend on their records.

> Contributed by Ryan Duguid.
