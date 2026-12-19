---
name: md-sales-tax
description: "Maryland sales/use tax: ordinary 6%, technology 3%, remote nexus, 2026 affiliate exemption, 2027 MPU and filing changes, taxable patterns, Form 202 and Maryland Tax Connect."
version: "2.2"
jurisdiction: US-MD
tax_year: 2026
last_updated: 2026-12-19
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: vat-gst
type: computation
category: state-tax
---

# Maryland sales and use tax, 2026

> **General reference only.** Source-cited draft, not approved by an accountant. For US Treasury Circular 230 §10.37 purposes this is general reference material; a qualified professional must check the facts, current law and forms before filing or taking a position.

## Who this applies to

Maryland sellers, marketplace sellers/facilitators and purchasers with an untaxed Maryland use. Load `us-sales-tax` for the general nexus and marketplace method; use the Maryland rules below for registration. Do not rely on an assumption about Streamlined membership. The ordinary state rate has no local sales-tax add-on, but it is not the maximum rate for every product. Digital Advertising Gross Revenues Tax is a separate regime and is not computed here.

## Rates, bands and thresholds

| Item | Rate / boundary | Official source |
| --- | --- | --- |
| Ordinary taxable tangible property, clothing, prepared meals and digital products outside a special rule | 6% with no general local increment. Apply the cent brackets below. | [Tax-General 11-104](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-104) |
| Alcoholic beverages | 9% | [11-104](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-104) |
| Specified data, IT and software publishing services | 3%; classify the service and use location, not merely the invoice label | [11-104](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-104); [TB56](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/technical-bulletins/tb-56.pdf) |
| Taxable cannabis | 12% from fiscal year 2026 onward | [11-104](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-104) |
| Remote-seller economic nexus | Prior or current calendar year, tested separately. Gross Maryland delivery revenue **exceeds USD 100,000**, OR **200 or more** separate transactions | [Comptroller nexus alert](https://www.marylandcomptroller.gov/legal-library/sut-ta-sep-01-2018.html) |
| Timely sales tax discount | 1.2% on the first USD 6,000 collected, then 0.9%, maximum USD 500 per return. Consolidated filers and eligible vendors share one USD 500 cap across returns. | [Business Tax Tip 22](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/tips/business/bustip22.pdf) |
| Assigned-period return/payment | Ordinarily the 20th of the following month. Use the assigned period and deadline. | [Business Tax Tip22](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/tips/business/bustip22.pdf) |

## The base

For ordinary taxable goods, including clothing absent a specific exemption, use the Maryland delivery and use facts. Calculate tax per sale under [§11-104(a)](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-104) and [Tax Tip 8](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/tips/business/bustip8.pdf). Below USD 1, charge zero below 20¢, then 1¢ at 20¢, 2¢ at 21–33¢, 3¢ at 34–50¢, 4¢ at 51–66¢, 5¢ at 67–83¢ and 6¢ at 84–99¢. From USD 1, charge 6¢ per whole dollar plus 1¢ for a remainder of 1–16¢. Use 2¢ for 17–33¢ and the same higher bands from 34¢. For alcohol, distinguish the beverage charge from separately stated labor, service, material or property charges disclosed at sale, which use 6%.

### Digital products and professional services

Classify each supplied service against the 2022 NAICS descriptions, regardless of the vendor’s main business code. The 3% categories include data and IT activities in 518, 519 and 5415 and software publishing in 5132. The custom software and SaaS exemption ended 1 July 2025. Test canned software, SaaS and digital codes separately. For SaaS licensed solely for commercial enterprise system use, including qualifying cloud hosting, apply 3% when a taxable service. Individual-use SaaS is a 6% digital product. If the 3% provision competes with a higher rate, apply the higher rate. Identify each element of a mixed contract and refer unresolved allocations before calculating tax. See [TB 56 Q1–7](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/technical-bulletins/tb-56.pdf) and [§11-104(l)](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-104).

### Food, medicine, production and resale

For the off-premises grocery exemption, the same location must have grocery or market items making up at least 10% of **food sales**. Exclude items normally consumed there from qualifying grocery sales even if packaged to go. The exemption excludes food served by the vendor at the buyer’s or a third party’s premises and immediate-consumption items such as heated food, ready sandwiches, salad, soup or dessert bars, party platters and frozen desserts in containers under one pint. Candy, confectionery, soft or carbonated drinks, alcohol and cannabinoid beverages fall outside the food definition. Separately exempt eligible food bought with qualifying federal food coupons. [§11-206(a)–(c)](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-206).

Medicine for curing, mitigating, treating or preventing illness includes prescription and qualifying nonprescription drugs. Primarily cosmetic products fail that test. Separate exemptions cover disposable medical supplies, listed devices, diapers, baby oil, toothpaste and menstrual products. See [§11-211](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-211) and [COMAR, Medicine](https://regs.maryland.gov/us/md/exec/comar/03.06/index.full.html).

For production equipment, confirm qualifying production on site, with integral and essential use during production and no installation as real property under the ordinary rule. Mixed-use equipment must be used directly in production **more than 50%** of the time. Keep signed evidence with the sale. If the use fails the test, report the untaxed purchase when the buyer knows or should know. [COMAR 03.06.01.32-2](https://regs.maryland.gov/us/md/exec/comar/03.06/index.full.html).

For ordinary resale, get a signed certificate before sale with the buyer’s name, address, Maryland sales and use tax registration number and resale statement. Reject known or apparent business consumption. For purchases below USD 200 paid by cash, check, credit or debit card or electronic transfer, the vendor must deliver directly to the buyer’s retail premises to accept the certificate. If taxed on qualifying resale inventory, the buyer can claim a credit on the next return or request a refund. Refer antique, collectible and special certificate cases. [COMAR 03.06.01.14](https://regs.maryland.gov/us/md/exec/comar/03.06/index.full.html).

### Changes during 2026

Under the [Comptroller’s May 2026 alert, sections II–VI](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/alerts/tax-alert-sales-and-use-tax-updates-2026-2027.pdf), these four exemptions apply from **1 July 2026**.

- Chapters 351 and 352 §3 cover the specified data, IT and software publishing services above, digital products and digital codes sold between members of the same affiliated group under IRC §1504, extended to related parties in §267(b)(10)–(12). This supersedes TB 56 Q4 for qualifying sales from that date. Keep the earlier treatment for June.
- Chapters 185 and 186 cover in-person book fairs at a Maryland elementary or secondary school run by the school or an eligible school nonprofit, with net proceeds solely benefiting the school or students educationally. For a third-party percentage arrangement, students, teachers, staff or school nonprofit members must manage the fair as the vendor’s agents.
- Chapter 730 removes the Baltimore City Convention Center restriction for precious metal bullion or coins **over USD 1,000**.
- Chapter 731 requires Comptroller evidence and construction material or warehousing equipment solely for the designated Mount Aetna Technology Park office, research and industry zoning district in Washington County. Buyers retain records at least three years after sale and report tax saved for the preceding July–June fiscal year by **1 October 2027** and each 1 October thereafter.

Under Chapter 730 from **12 May 2026**, compute tax before rounding. Take the price after discounts, tax and fees. For a price above 5¢ on an in-person purchase without exact change or a cash purchase by phone, mail or internet, the merchant may round either price or change once to the nearest nickel. Round endings 1, 2, 6 or 7 down and 3, 4, 8 or 9 up. A qualifying price below 5¢ may round up to 5¢.

### Customer tax address and multiple points of use

For digital products and codes and the specified taxable services, follow [§11-101(c–1) and (e–1)](https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-101). Use the vendor’s location if received there, then known primary use (actual end user or business users or equipment), then a known receipt location for buyer or identified donee kept in ordinary records. Next use a good-faith address from ordinary business records, then one obtained at sale including a payment address. If none applies, consistently choose the US headquarters, largest US employee location or US location making digital products available for transfer.

In 2026, an authorized buyer that knows at purchase of concurrent Maryland and outside use may present a multiple points of use (MPU) certificate at sale, shifting remittance to the buyer. Generally issue one per sale. A subscription may use one while terms and Maryland allocation stay unchanged. Document a reasonable, consistent and uniform allocation using contemporaneous records reflecting Maryland primary use and remit use tax. Alternatively pay tax on the entire price. See [TB 56 Q28–33](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/technical-bulletins/tb-56.pdf).

From **1 January 2027** under Chapters 197 and 198, renew buyer authorization every two years and issue a separate certificate per vendor. The vendor verifies authenticity through the Comptroller’s prescribed process. It covers future purchases until rescinded or the vendor receives notice, knows or should know of revocation. When Maryland-only use is reasonably expected, notify the vendor and pay tax to it at sale. Allocation and remittance duties continue. [2026–27 alert I](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/alerts/tax-alert-sales-and-use-tax-updates-2026-2027.pdf).

## Deadlines and filing

Register using the [Combined Registration Application](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/forms/2023/CRA.pdf) and use Maryland Tax Connect. Office or warehouse presence, sales agents, regular service visits or regular vehicle deliveries can trigger obligations independently. For remote sellers include tangible goods, digital products and codes, and taxable services delivered into Maryland. Aggregate direct and facilitated sales, including exempt sales and resales. Register by the first day of the following month on crossing either test and immediately collect on subsequent taxable sales. See [COMAR 03.06.01.33](https://regs.maryland.gov/us/md/exec/comar/03.06/index.full.html) and [remote seller alert](https://www.marylandcomptroller.gov/legal-library/sut-ta-sep-01-2018.html).

A marketplace-only seller using a collecting facilitator need not register solely for those sales. Test direct sellers and facilitators separately. Report direct sales on Form 202. The responsible facilitator reports facilitated sales on 202F. The marketplace seller does not report those facilitated sales again. [Marketplace alert Q6–13](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/alerts/SUT_Tax_Alert_Sept2019.pdf).

Use the assigned period even when no tax is due. The ordinary monthly due date is the 20th of the following month for return and payment, moving to the next business day for weekends or legal holidays. Follow the Comptroller’s assigned schedule, including quarterly or less frequent filing. Nonmonthly filers must notify the Comptroller if future payments are expected to average over USD 100 per month. If filing fewer than four times yearly, an unscheduled month over USD 100 tax requires a supplemental return by the ordinary deadline including prior unreported tax. Keep the next scheduled filing. Report taxable cannabis separately by physical location. [COMAR, Returns §A–D](https://regs.maryland.gov/us/md/exec/comar/03.06/index.full.html).

Reconcile sales, exemptions, each rate, tax collected and purchaser use tax. Keep certificates and payment confirmations. File and pay electronically for payments of at least USD 10,000. Chapter 729 of 2024 requires electronic returns for **periods beginning after 31 December 2026**, with exceptions for ADA disability, religious beliefs barring the technology or a special paper-filing need determined by the Comptroller. See [Tip 22](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/tips/business/bustip22.pdf) and [2026–27 alert VIII](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/alerts/tax-alert-sales-and-use-tax-updates-2026-2027.pdf).

## Penalties and interest

Late or incompletely paid returns incur late charges. The Comptroller’s [Form 202 filing example](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/filing-online/maryland-tax-connect/File-Form-Guest-Guide.pdf) computes a 10% late filing penalty on the net amount due and interest from the return due date. Use the actual period’s assessment for any additional charges and interest rate. Reconcile tax, interest, penalty and payments separately.

Calculate the discount on sales tax collected. Both filing and payment must be timely. Do not include the buyer’s own use tax. [Tip 22, Timely Discount](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/tips/business/bustip22.pdf) prints an inconsistent .12 multiplier. Use 1.2% = .012. At USD 6,000 the correct amount is USD 72, also the result of the upper formula at that boundary, 6,000 × .009 + 18.

## Cross-border points

Check Maryland delivery and use. A purchaser generally owes use tax on taxable property used in Maryland bought untaxed elsewhere, including online. Reconcile any tax already charged. Apply the customer tax address hierarchy above to digital sales. Route digital advertising gross revenues tax separately. [Tax Tip 26](https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/tips/business/bustip26.pdf).

## Two worked examples that recompute

**Ordinary retail sale and timely-return credit.** A registered Maryland retailer has USD20,000 in ordinary taxable sales made at whole-dollar prices, no exemption and no other tax categories or use tax. It collects USD1,200; the timely vendor credit is USD14.40, so it remits USD1,185.60. The seller keeps collection liability separate from the conditional credit.

```oa-check
name: Maryland ordinary sale and timely vendor credit
inputs:
  sales: 20000
  rate: 0.06
  credit_rate: 0.012
steps:
  - tax: sales * rate
  - credit: tax * credit_rate
  - remittance: tax - credit
expected:
  tax: 1200
  credit: 14.4
  remittance: 1185.6
```

**Affiliate decision at the effective date.** A qualifying same-affiliated-group enterprise IT sale priced USD10,000 occurs June 30 or July 1, 2026. Assume it is otherwise a 3% Maryland service and no alternative exemption applies. June tax is USD300; the identical July sale is exempt. Do not apply the exemption retroactively.

```oa-check
name: Maryland affiliated IT sale effective-date decision
inputs:
  price: 10000
  rate: 0.03
  june_exempt: 0
  july_exempt: 1
steps:
  - june_tax: price * rate * (1 - june_exempt)
  - july_tax: price * rate * (1 - july_exempt)
expected:
  june_tax: 300
  july_tax: 0
```

## Ask the client first

1. What is sold, contract/bundle wording, purchaser type, delivery/use location and relevant NAICS classification?
2. Prior/current calendar-year Maryland gross receipts and transaction counts, physical presence, and marketplace collection evidence?
3. Sale/invoice/payment/service dates, affiliate ownership, exemption/resale or MPU documents and actual Maryland use?
4. Account registration, assigned filing periods, gross-to-net sales reconciliation, tax collected, untaxed purchases and payment history?
5. Any alcohol, cannabis, vehicle, tobacco, digital advertising or special-industry activity needing a distinct treatment?

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Tax-General11-104. Read for all core rate categories and hierarchy. | https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-104 | 2026-11-13 |
| Technical Bulletin56. Read for technology/digital classifications, custom software and MPU. | https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/technical-bulletins/tb-56.pdf | 2026-11-13 |
| Sales and Use Tax Updates2026-2027. Read for all effective dates, affiliate/book-fair/bullion/redevelopment relief, cash rounding and electronic filing. | https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/alerts/tax-alert-sales-and-use-tax-updates-2026-2027.pdf | 2026-11-13 |
| Remote seller alert. Read for strict revenue and transaction thresholds, registration/collection timing. | https://www.marylandcomptroller.gov/legal-library/sut-ta-sep-01-2018.html | 2026-11-13 |
| Business Tax Tip22. Read for assigned periods, zero returns and payment channels. | https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/tips/business/bustip22.pdf | 2026-11-13 |
| 11-206. Read for grocery definition, location and immediate-consumption exceptions. | https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-206 | 2026-11-13 |
| 11-211. Read for medicine, medical and listed care exemptions. | https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-211 | 2026-11-13 |
| Tip 8, general rates and cents only | https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/tips/business/bustip8.pdf | 2026-12-19 |
| Tip 26, untaxed purchases | https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/tips/business/bustip26.pdf | 2026-12-19 |
| Maryland Combined Registration Application, registration scope only | https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/forms/2023/CRA.pdf | 2026-12-19 |
| Marketplace collection and reporting | https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/legal-publications/alerts/SUT_Tax_Alert_Sept2019.pdf | 2026-12-19 |
| Tax Connect guest example, penalty and interest mechanics only | https://www.marylandcomptroller.gov/content/dam/mdcomp/tax/filing-online/maryland-tax-connect/File-Form-Guest-Guide.pdf | 2026-12-19 |
| COMAR subtitle 06, medicine, resale, production, presence and returns | https://regs.maryland.gov/us/md/exec/comar/03.06/index.full.html | 2026-12-19 |
| Tax-General §11-101, tax address and primary use | https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gtg&section=11-101 | 2026-12-19 |

Not yet confirmed: period-specific interest rates and additional assessments, mixed-contract allocations, Streamlined membership, specialized vehicle, tobacco, telecommunications and digital-advertising computations; detailed pre-July2025 contract transition cases and purchaser-specific MPU allocation approval. Refer these points before applying a special rule.
