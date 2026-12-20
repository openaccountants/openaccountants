---
name: eu-vat-base
description: "EU VAT workflow for 2026 and related 2027 deadlines. Check territory, VAT status, place, liability, rates, input recovery, invoicing, cross-border goods and services, OSS, IOSS and SME exemptions with the relevant national Guide. Companion reference eu-vat-directive."
jurisdiction: EU
tax_year: 2026
last_updated: 2026-12-19
version: 2.4
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: vat-gst
type: situation-rules
---

# EU VAT Base

## Scope

Use this workflow for 2026 transactions with the relevant country Guide, such as `ie-vat-return` or `germany-vat-return`. Use `eu-vat-directive` for the common rules. Check national implementation and derogations before relying on any result. The 2027 dates below cover filings for 2026 and a specific Swedish transition. They do not carry the full 2026 rule set into 2027.

Contributed by Open Accounting Skills Registry.

## Ask the client first

Establish supplier and customer locations and fixed establishments, customer status and business use, goods versus services, actual dispatch/destination, transaction date, deduction entitlement, and current/preceding-year domestic and Union turnover. Read the available records before asking for missing facts.

## The method, step by step

Work out the place of supply before deciding who accounts for VAT. Record the supply, the acquisition or import, and the deduction separately. For national options obtain the rule in force on the transaction date.

### Step 0. Check jurisdiction

- The 27 Member States are Austria, Belgium, Bulgaria, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Lithuania, Luxembourg, Malta, Netherlands, Poland, Portugal, Romania, Slovakia, Slovenia, Spain and Sweden ([EU country list](https://european-union.europa.eu/principles-countries-history/eu-countries_en)). EU membership alone does not establish VAT territory.
- The UK is outside the EU. Northern Ireland remains within the EU VAT regime for goods, but not services. Preserve that distinction for goods movements ([Revenue, postponed accounting](https://www.revenue.ie/en/tax-professionals/tdm/value-added-tax/part07-provisions-relating-to-imports-exports/postponed-accounting.pdf)). Norway, Switzerland, Iceland, USA, Canada, Australia and UAE are not Member States.
- Article 6 excludes Mount Athos, Canary Islands, the specified French territories under TFEU Articles 349/355(1), Åland Islands, Channel Islands, Campione d'Italia, Italian waters of Lake Lugano, Heligoland, Büsingen, Ceuta, Melilla and Livigno. Check third-territory treatment before classifying a movement ([Articles 5–6](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng)).

### Step 1. Check VAT status, deductions and invoices

- Validate customer VAT identification and linked name/address through [VIES](https://ec.europa.eu/taxation_customs/vies/). For services, Regulation 282/2011 Article 18 also permits other proof and reasonable checks where a number has been applied for but not received. Status and business capacity remain decisive. A failed VIES result does not by itself establish that local VAT is due. Goods exemption still requires the Article 138 conditions. [Article 138](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng). [Regulation, Articles 18–19](https://eur-lex.europa.eu/eli/reg_impl/2011/282/2025-04-14/eng).
- On an ordinary Article 226 invoice record the issue date, unique sequential number, both parties’ names and addresses, and supplier VAT number. Include the customer VAT number when the customer is liable or receives Article 138 goods. Identify the goods and quantities or services and extent. Give the relevant supply or advance-payment date if determinable and different from issue. Show the taxable amount per rate or exemption, net unit price, any discounts or rebates outside that price, rate and VAT amount where required. Reference the exemption where applicable. Use “Reverse charge” when the customer is liable, “Self-billing” when the customer issues the invoice, and “Cash accounting” for Article 66(b) taxation on receipt with corresponding deduction timing. [Article 226](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Article 222's fifteenth-day deadline covers qualifying Article 138 goods and Article 196 services. Other invoice deadlines are national. Since 14 April 2025 Member States may mandate e-invoices for established suppliers’ domestic supplies other than Article 262 transactions. States exercising that option may dispense with acceptance by domestic recipients. This is not a universal EU mandate in 2026. [Articles 218, 222, 232](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng). [Directive 2025/516, Article 6(1)](https://eur-lex.europa.eu/eli/dir/2025/516/oj/eng).

- Non-business expenditure, such as luxuries/amusements/entertainment, is non-deductible. Article 176 also preserves national exclusions at the standstill date or accession. Do not infer a common EU block for every meal, vehicle, fuel or hotel invoice. Test national exclusions, deductible use, partial exemption and documentation. [Articles 168, 173, 176, 178](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).

### Step 2. Apply the rate framework

Use these limits to check national choices. The [Commission overview](https://taxation-customs.ec.europa.eu/taxation/vat/vat-directive/vat-rates_en) explains the rate limits. The cited VAT Directive articles set the detailed conditions and deadlines. Check the national provision for each transaction.

| Rule | Rate or limit and conditions | Official source |
|---|---|---|
| Standard | The same standard rate applies to goods and services, at least 15% (Articles 96–97). | [Commission rate limits](https://taxation-customs.ec.europa.eu/taxation/vat/vat-directive/vat-rates_en) and [VAT Directive](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng) |
| Reduced | Member States may apply two reduced rates, at least 5%, to Annex III supplies in at most 24 points (Article 98(1)). | [Commission rate limits](https://taxation-customs.ec.europa.eu/taxation/vat/vat-directive/vat-rates_en) and [VAT Directive](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng) |
| Below-minimum and zero | In addition, one rate below 5% and an exemption with input deduction, for at most seven Annex III points from (1)–(6), (10c), or the Article 105a(1) options. Article 98(2) allows existing coverage over seven points until 1 January 2032 or earlier definitive arrangements. | [Commission rate limits](https://taxation-customs.ec.europa.eu/taxation/vat/vat-directive/vat-rates_en) and [VAT Directive](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng) |
| Acquired rights | Article 105a(1) preserves qualifying treatment applied on 1 January 2021 within its conditions. Article 105a(2) continuation outside Annex III ends on 1 January 2032 or earlier definitive arrangements. | [VAT Directive](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng) |
| Parking | Article 105a(3) preserves qualifying rates of at least 12% outside Annex III applied on 1 January 2021. Other Member States could opt in for the same supplies on the same conditions. Article 105a(5) required detailed rules by 7 October 2023. Check the national implementation and the Article 105a(4) phase-out. | [Commission rate limits](https://taxation-customs.ec.europa.eu/taxation/vat/vat-directive/vat-rates_en) and [VAT Directive](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng) |
| Environmental sunset | Under Article 105a(4), the specified reduced/zero treatment ends by 1 January 2030 for fossil fuels, peat and firewood, and by 1 January 2032 for chemical pesticides/fertilisers. | [VAT Directive](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng) |
| Electronic services | Article 98(3) excludes reduced rates/exemptions except Annex III points (6), (7), (8), (13). | [VAT Directive](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng) |
| Acquisition/import rate | Like domestic goods under Article 94(1)–(2). Article 94(3) permits a reduced import rate for specified art, collectors' items and antiques despite a domestic standard rate. | [VAT Directive](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng) |

For the country table, record the country and region, product, supply date, exemption basis, applicable rate and national provision. Keep standard, reduced, super-reduced, domestic zero and parking treatments separate. Do not price a transaction from an old country table. The national examples below have narrower coverage.

### Step 3. Match intra-Community movements and reporting

- An acquisition is obtaining the right to dispose as owner of movable tangible goods transported between Member States (Article 20). For ordinary goods, test Article 2(1)(b)(i) for a purchaser acting as a taxable person or non-taxable legal person. The vendor must act as a taxable person outside the SME exemption and the supply must fall outside Articles 33 and 36. Article 3 exclusions and Article 4 margin-scheme exclusions prevent an automatic charge merely because goods cross a border. New means of transport and excise goods have separate Article 2 rules. [Articles 2–4, 20](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Acquisition place is where transport ends. Using another Member State's VAT number can also trigger Article 41 taxation there until destination taxation is established. The Article 42 triangulation exception has separate conditions. The person making a taxable acquisition is liable under Article 200. [Articles 40–42, 200](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Supplier exemption requires actual transport to another Member State, a qualifying customer acting there, and its VAT identification in a different Member State from dispatch communicated to the supplier. A missing/incorrect recapitulative statement defeats exemption unless duly justified to the authority. Check Article 139's SME, acquisition-exclusion and margin-scheme exceptions. [Articles 138–139](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Self-assess at the applicable rate. Deduction is separate and limited to deductible use, exclusions and formalities. For an acquisition, Article 178(c) requires the return information and invoice. Equal output/input VAT and a zero net amount arise only with full deduction. [Articles 94, 168(c), 173, 176, 178](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- For an ordinary taxable acquisition, the buyer accounts for VAT when the invoice is issued or, if none has been issued by the Article 222 deadline, when that deadline expires. The invoice for the qualifying supply is due by the fifteenth day of the month after the chargeable event. Refer supplier chargeability separately. [Articles 69 and 222](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Article 45a's rebuttable transport presumption needs two non-contradictory transport items, or one transport item plus a qualifying insurance/bank, official-arrival or destination-warehouse item. Issuers must be independent of each other, vendor and acquirer. Where the acquirer arranges transport, also obtain its statement with all Article 45a(1)(b)(i) particulars by the tenth day of the following month. The authority may rebut the presumption. Failure of the presumption is not automatically proof that transport did not occur. [Regulation 282/2011, Article 45a](https://eur-lex.europa.eu/eli/reg_impl/2011/282/2025-04-14/eng).

**Chains and call-off stock.** For successive supplies of the same goods moving directly from A to C across Member States, first identify who arranged transport. If B is the intermediary supplier arranging it directly or through an agent, attribute transport to A’s supply to B unless B gave A a VAT number issued by the dispatch state. In that case attribute it to B’s supply to C. Test exemption separately. Article 14a platform transactions are excluded from this chain rule. [Articles 36a and 36b](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)

For goods sent to stock for a known customer, keep the agreement, customer VAT number, register, movement and drawdown dates, returns and substitutions. Refer Article 17a eligibility before treating the transfer as call-off stock.

**EC Sales List**

- Article 262 covers qualifying exempt goods supplies, triangulation and non-exempt Article 196 services. Call-off stock has additional information requirements. Report supplier/customer identifiers and values for the proper chargeable period under Articles 264–265. Exempt services are excluded. [Articles 262–265](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- The default is monthly filing within one month after month end. National quarterly permission for goods requires no more than EUR 50,000 in the quarter and each of the four preceding quarters. If exceeded, permission ends after that month and a statement for elapsed month(s) is due within one month. Services can have national quarterly permission without that cap, but mixed suppliers may follow the goods timetable. [Article 263](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).

**Local purchases and refunds**

- Foreign VAT is not automatically an irrecoverable expense. Directive 2008/9 eligibility requires establishment in another Member State, no refund-state establishment effecting transactions and no local supplies except its specified exceptions. Deductible business use and refund-state restrictions apply. Incorrectly invoiced VAT is excluded. [Articles 2–6, 18](https://eur-lex.europa.eu/eli/dir/2008/9/2010-10-01/eng).
- Submit the electronic application through the establishment state's portal by 30 September of the following calendar year, complete with Article 8/9/11 information. [Articles 7, 15](https://eur-lex.europa.eu/eli/dir/2008/9/2010-10-01/eng).
- For a qualifying 2026 refund period the deadline is **30 September 2027**. Keep the claim separate from domestic input VAT.

### Step 4. Determine who accounts for VAT

- Article 44 ordinarily locates a service to a taxable person acting as such at its business establishment, or the receiving fixed establishment, with permanent address/usual residence as fallback. Article 196 makes the qualifying customer liable when the supplier is not established in that Member State. This includes non-EU suppliers and VAT-identified non-taxable legal persons. It is not supplier zero-rating. Deduction still depends on entitlement and Article 178(f) formalities. [Articles 44, 168, 178, 196](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Software, cloud hosting, consulting, digital services, IP licences and advertising require the actual supply and contracting entity to be checked. Check the contract for AWS, Google Workspace, Microsoft 365, Notion, Slack, Stripe fees or LinkedIn ads. Payment or financial services can be exempt. A supplier's local fixed establishment counts only if it intervenes in the supply. A local VAT number alone is not an establishment. [Articles 135, 192a–196](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng). [Regulation 282/2011, Article 11(3)](https://eur-lex.europa.eu/eli/reg_impl/2011/282/2025-04-14/eng).
- In 2026, Article 194 permits Member States to shift liability for taxable supplies by a non-established supplier to the customer. Article 199a separately permits specified fraud-prone supplies through 31 December 2026, with national conditions. Neither is a universal domestic reverse charge. [Articles 194, 199a](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).

Check each national rule for mobile phones, integrated circuits, energy supplied to dealers and emission allowances. Pause any 2027 Article 199a conclusion until the operative EU and domestic texts for that period are established.

**Imported goods**

- On import, liability is assigned by the Member State of importation. Article 211 allows national postponed accounting through a VAT return. Border payment is not universal. [Articles 201, 211](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Import deduction requires qualifying deductible use and an import document identifying the claimant as consignee/importer and stating the VAT or enabling calculation. [Articles 168(e), 178(e)](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).

Identify where the goods entered the EU and whether a specified suspensive arrangement moves the import to its state of cessation. A taxable person using an electronic interface to facilitate qualifying imported distance sales up to EUR 150 intrinsic value or a supply of goods within the EU by a taxable person not established in the EU to a non-taxable person is treated as buying and reselling the goods. Attribute transport to its onward supply. Establish facilitation before applying that rule. [Articles 14a, 30, 36b, 60–61](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)

### Step 5. Locate the supply

- Goods without transport generally follow their location at supply. With transport, ordinarily use its starting point. For dispatch from outside the EU, check the import-state rule for the designated importer’s supply and subsequent supplies. [Articles 31–32](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)
- For intra-EU distance sales, test supplier involvement in transport, even indirectly, to a consumer or qualifying purchaser outside acquisition taxation. Exclude new means of transport, installation by or for the supplier and relevant margin schemes. Use the end of transport subject to Step 6. Imported distance sales follow the destination where the import and destination states differ. For import into the destination state itself, Article 33(c) requires declaration under IOSS. Refer other routes before applying a rate. [Articles 14(4), 33 and 35](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)
- For ordinary B2B services use Step 4. Check B2C exceptions first. Under [Article 59(c)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1), use the non-taxable customer’s establishment, permanent address or usual residence for covered consultancy or accountancy services when that location is outside the EU. Check national use and enjoyment rules separately. For ordinary B2C services outside the exceptions use the supplying fixed establishment if applicable, otherwise the supplier’s business establishment or, failing either, permanent address or usual residence. [Article 45](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)

### Step 6. Test the distance threshold, OSS, IOSS and SME exemption

- Article 59c's EUR 10,000 total, excluding VAT, combines qualifying intra-Community distance sales of goods and cross-border B2C telecoms/broadcasting/electronic services. The supplier must be established in just one Member State or, without an establishment, have its permanent address or usual residence in just one. For goods sent from outside that state, refer the origin issue before using this relief. The customer for those services or the destination for those goods must be in another Member State, and the total must not exceed the limit in either the current or preceding calendar year. Other B2C services and imported-goods distance sales do not use this threshold. [Articles 33, 58, 59c](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Destination taxation starts with the whole sale that crosses the threshold. A supplier still within the limit can elect destination treatment for at least two calendar years. At or below the threshold, apply the otherwise applicable origin rule and national treatment unless the option is used. [Article 59c](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Union OSS covers intra-Community distance sales, specified deemed-supplier domestic goods and B2C services where the supplier is not established in the Member State of consumption. It is optional and applies to all supplies within its scope. It does not remove registration obligations for activities outside it. [Articles 369b, 369j](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Non-Union OSS covers qualifying B2C services by suppliers with no EU business/fixed establishment. [Articles 358a, 359](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Union and non-Union OSS returns are quarterly, including nil returns, due by the end of the following month. [Articles 364, 369f](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- IOSS covers imported distance-sale consignments of intrinsic value not exceeding EUR 150, excluding excise goods. Check Article 369m eligibility/intermediary requirements. VAT becomes chargeable on acceptance of payment. Import exemption requires the valid IOSS number at customs by declaration. Returns, including nil returns, are monthly and due by the end of the following month. [Articles 143(1)(ca), 369l–369n, 369s](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Input VAT is not deducted in an OSS/IOSS return. Use the applicable refund mechanism or, where required to register for other activities, the appropriate local return. [Articles 368, 369j, 369w](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).

For quarterly Union OSS pay by the filing deadline. For non-Union OSS pay when submitting the return and no later than the deadline. For October–December 2026 the filing deadline is **31 January 2027**, even though it falls on a Sunday. File a nil return only if there are neither covered supplies nor corrections under [Regulation 282/2011 Article 59a](https://publications.europa.eu/resource/cellar/5bc93f0b-2a93-11f0-8a44-01aa75ed71a1.0006.02/DOC_1). The December 2026 IOSS return also falls due on 31 January 2027. [Articles 364, 367, 369f, 369i, 369s](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1) and [Commission OSS filing guidance](https://vat-one-stop-shop.ec.europa.eu/one-stop-shop/declare-and-pay-oss_en).

**SME exemption**

- National exemption is optional. Domestic/sector thresholds may not exceed EUR 85,000. Multiple eligible sector thresholds cannot be combined. [Article 284(1)](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- A qualifying business established in another Member State also needs Union annual turnover no greater than EUR 100,000 and compliance with the host threshold. Preceding-year exclusions also apply. [Articles 284(2), 288a](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Cross-border exemption needs prior notification and an EX identification number from the establishment state. It starts on notification of that number, or confirmation for an updated notification, normally within 35 working days. Anti-evasion/avoidance checks can require longer. [Article 284(3)–(5)](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Exceeding the national threshold in the preceding year prevents exemption for one year. National law may extend to two. The default current-year tolerance is 10%, but national choices can be 25%, no ceiling subject to the EUR 100,000 domestic maximum, or immediate cessation on crossing the national threshold. Cross-border exemption ceases immediately when Union turnover exceeds EUR 100,000 and is unavailable if that Union limit was exceeded in the preceding year. [Article 288a](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Use Article 288's turnover composition, including specified exempt transactions. Capital-asset disposals are excluded. Exempt small enterprises cannot deduct VAT or show VAT on their invoices. [Articles 288–289](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).

### Step 7. Filing and payment

Determine the domestic return period, filing and payment dates and any interim payments from the applicable national rules. Separately check the EC Sales List, Intrastat statistical thresholds, domestic SAF-T and real-time reporting. Do not substitute an OSS return for national reporting outside its scope.

### Step 8. Separate ViDA commencement from the supply date

Use Step 1 for the domestic e-invoice option. Do not apply a later change to a 2026 supply simply because it is reported in 2027. Refer later implementation dates under Sources.

## Boundary and exception table

| Service | Place rule. Then determine liability and national exemption | Official source |
|---|---|---|
| Property/hotel | Property location, Article 47. | https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng |
| Passenger transport/taxi | Place of transport proportionate to distances, Article 48. | same |
| Restaurant/catering | Physical performance, Article 55. Qualifying intra-EU on-board consumption uses departure under Article 57. | same |
| Short-term transport hire | Where put at disposal. Continuous use no more than 30 days, or 90 days for vessels, Article 56. | same |
| B2B event admission | Event location, Article 53. Virtual attendance excluded from this special rule and ordinarily follows Article 44. | same |
| B2C cultural/sport/education activities | Activity location. Streamed/virtual access instead uses customer establishment/address/residence, Article 54(1). | same |
| B2C telecoms/broadcasting/electronic services | Customer establishment/address/residence, Article 58, subject to Article 59c. | same |
| B2C goods transport | Non-intra-EU transport follows distances covered. Between Member States use actual departure, subject to the option for waters outside the EU. Articles 49–52. | https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1 |
| B2C ancillary transport, valuation of or work on movable property | Where physically performed under Article 54(2). | same |
| Longer B2C transport hire | Customer establishment, permanent address or usual residence. For pleasure boats use the disposal location where the supplier actually provides the service from its establishment there. Article 56(2). | same |

For property services, including estate agency or architectural work, establish a sufficiently direct connection to identified property. [Article 47](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1) and [Regulation 282/2011 Article 31a](https://publications.europa.eu/resource/cellar/5bc93f0b-2a93-11f0-8a44-01aa75ed71a1.0006.02/DOC_1)

A Paris hotel stay is located in France, in-person admission to a Berlin conference in Germany and an Amsterdam business lunch in the Netherlands. With taxable supplies by local established suppliers, local VAT is ordinarily invoiced. Online B2B Berlin attendance ordinarily follows Article 44 instead. Check national exemptions and Article 194 separately to determine who pays.

## Worked cases

### Case 1: Intra-community acquisition

In 2026 a German business buys EUR 10,000 of goods from a French supplier, with a valid customer VAT number and transport to Germany. Assume ordinary standard-rated goods, both acting as taxable persons, no SME/margin or acquisition exclusion, satisfied Article 138/139 reporting and transport conditions, and full German input deduction with required documents. Supplier exemption and purchaser self-assessment then follow. The German standard rate is 19% ([Berlin tax administration, UStG §12(1)](https://service.berlin.de/dienstleistung/324715/)).

```oa-check
name: Acquisition of EUR 10,000 at 19%, full deduction
inputs:
  net: 10000
steps:
  - output_vat: net * 0.19
  - input_vat: output_vat
  - net_payable: output_vat - input_vat
expected:
  output_vat: 1900.00
  input_vat: 1900.00
  net_payable: 0.00
```

### Case 2: Should the seller charge home or destination VAT

In 2026 an Irish seller established only in Ireland makes EUR 12,000 of qualifying distance sales into Germany, followed by a further EUR 1,000 net sale. Assume the preceding year was within the threshold and no destination election was made. Assume standard-rated goods, ordinary taxation without SME exemption, dispatch from Ireland, and no excluded special arrangements. Destination taxation has applied from the crossing transaction, not retroactively to earlier sales. The further sale bears German 19%. The Irish 23% comparison applies only to otherwise home-taxed ordinary goods ([Article 59c](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng). [German standard rate, UStG §12(1)](https://service.berlin.de/dienstleistung/324715/). [Irish §46(1)(a)](https://revisedacts.lawreform.ie/eli/2010/act/31/section/46/revised/en/html)). Use eligible Union OSS or destination registration for these taxable sales.

```oa-check
name: VAT on a further EUR 1,000 sale, home against destination rate
inputs:
  sale: 1000
  total: 12000
steps:
  - over_threshold: max(total - 10000, 0)
  - home_vat: sale * 0.23
  - destination_vat: sale * 0.19
  - difference: home_vat - destination_vat
expected:
  over_threshold: 2000.00
  home_vat: 230.00
  destination_vat: 190.00
  difference: 40.00
```

### Edge Case Registry

| # | Scenario | Decision under Steps 1–6 |
|---|---|---|
| 1 | EU business buys SaaS from US company | For taxable B2B SaaS received from a US supplier not established locally, apply Articles 44 and 196. Deduct only eligible input VAT. |
| 2 | Employee hotel stay in another EU country | Use the hotel location and determine supplier liability. Test the separate refund route for correctly invoiced local VAT. |
| 3 | Physical goods imported from China | Determine import state, importer, payment method and evidence before deducting import VAT. |
| 4 | B2B sale of goods to EU customer without valid VAT number | Pause the Article 138 exemption. Check identification, status, transport and place before deciding whether local VAT applies. |
| 5 | B2C distance sales under EUR 10,000, supplier established in one member state | Check both years, dispatch, destination, establishment, combined turnover and election before using origin treatment. |
| 6 | B2C distance sales above EUR 10,000 | If qualifying sales cross the limit, use destination from the entire crossing sale. Check OSS or destination registration. |
| 7 | Chain transaction (A sells to B, B sells to C, goods go direct A to C) | Identify the transporting intermediary and number communicated. Apply Step 3 before exempting any leg. |
| 8 | Business attends a conference online, organiser in another member state | Virtual B2B attendance generally follows Article 44. Apply Article 196 only if its liability conditions hold. |
| 9 | Business established in two member states sells online B2C below EUR 10,000 | No single-state threshold relief. Check destination treatment on qualifying intra-EU distance sales from the outset. |
| 10 | Small business uses the SME exemption in another member state | Check both turnover tests, prior years, sector limits, notification, EX confirmation and effective date. |

### Test Suite

Use the case facts and the conditions in Steps 1–6. Rates in individual examples do not establish national rate tables.

| # | Input | Expected treatment |
|---|---|---|
| T1 | Irish VAT-registered business buys consulting from German VAT-registered firm | For ordinary taxable consulting received by the Irish establishment with no Irish supplier establishment involved, self-assess Irish 23% and deduct only the eligible amount. [VATCA §46](https://revisedacts.lawreform.ie/eli/2010/act/31/section/46/revised/en/html) |
| T2 | French business buys standard-rated goods from German business, goods shipped DE to FR | For an ordinary taxable acquisition in mainland France with Step 3 conditions met, self-assess at 20%. Test deduction separately. [BOFiP §1, CGI Article 278](https://bofip.impots.gouv.fr/bofip/1376-PGP.html/identifiant=BOI-TVA-LIQ-20-20140919) |
| T3 | Malta business buys AWS subscription (US supplier) | For a taxable business cloud service received in Malta from a non-established supplier, self-assess at the ordinary 18%. Test deduction independently. [VAT Act Article 19](https://legislation.mt/getpdf/6ac352947b5e681a8405fbf4) |
| T4 | Spanish business employee stays in Amsterdam hotel | For a short stay from 1 January 2026 at an Amsterdam hotel furnishing and maintaining the room, Dutch VAT on the lodging is 21%. Separate breakfast or package pricing requires its own analysis. Test the Step 3 refund conditions. [Belastingdienst, logies](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-logies) |
| T5 | Polish e-commerce seller, established only in Poland, EUR 15,000 B2C sales of goods shipped to other EU countries in 2026 | Assume taxable qualifying sales dispatched from Poland, no SME exemption, preceding year within the limit and no election. Use destination treatment from the whole sale that takes the combined net total over EUR 10,000. Use eligible OSS or destination registration. |
| T6 | Slovak business supplies standard-rated goods to Czech business, invalid VAT number on VIES | Pause exemption. A failed VIES check alone does not determine place. If the result is an ordinary taxable Slovak domestic supply, apply 23%. [§27](https://static.slov-lex.sk/static/SK/ZZ/2004/222/20260101.html) |
| T7 | Romanian business, standard rate question | For an ordinary taxable Romanian supply in 2026 outside reduced rates, use 21%. [Law 141/2025, Article II point 42, amending Fiscal Code Article 291(1)](https://static.anaf.ro/static/10/Anaf/legislatie/L_141_2025.pdf) |
| T8 | Swedish grocer, sale of food on 15 May 2026 | For an ordinary qualifying grocery sale, use 6%. The food transition below also covers 2027. [Swedish VAT Act, Chapter 9](https://data.riksdagen.se/dokument/sfs-2023-200.text) |
| T9 | German business sells goods to a French customer and issues the invoice on 20 November 2026 for goods shipped on 3 October 2026 | Assume an Article 138 supply, a taxable French acquisition and a chargeable event on 3 October. Article 222 gives 15 November 2026, so the invoice is late. With no earlier invoice the purchaser accounts on 15 November under Article 69. Refer the separate supplier tax point. |

**Swedish food dates for T8.** For qualifying food sold as goods, apply [12% through 31 March 2026](https://www.skatteverket.se/foretagochorganisationer/moms/saljavarorochtjanster/momssatspavarorochtjanster.4.58d555751259e4d66168000409.html) and 6% from 1 April 2026 through 31 December 2027. The rate returns to 12% on 1 January 2028. Use the prior rules for taxable events before each change. Exclude the specified drinking water other than water bottled or packaged for sale, spirits, wine and strong beer. Distinguish restaurant service from a grocery sale. [Chapter 9 §§19 and 3, SFS 2026:118 and 2026:119](https://data.riksdagen.se/dokument/sfs-2023-200.text).

## When to refuse or refer

Do not approve an exemption without the required evidence, assume reverse charge from a supplier name, deduct solely because VAT was self-assessed, or apply a country rate without the transaction date and classification. Refer triangulation, stock arrangements and unresolved national rules before filing.

## Filing and payment

Reconcile domestic returns, cross-border statements, OSS or IOSS, import entries and refund applications separately. Track the period, governing evidence, filing receipt and payment for each.

## Completion checklist

Confirm territory, establishments, customer capacity, transport evidence, taxable event, place, liability, exemption or rate, invoice wording, return route, deductible use and any unresolved items. Keep the national law and supporting documents with the calculation.

## Disclaimer

This Guide and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, EA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

## Sources

| Source and scope read | URL | Read on |
|---|---|---|
| European Commission, VAT rates and derogations | https://taxation-customs.ec.europa.eu/taxation/vat/vat-directive/vat-rates_en | 2026-12-20 |
| Directive 2006/112/EC, consolidation applicable in 2026. Articles 2–6, 20, 33, 40–59c, 69, 94–105a, 135, 138–139, 143, 168–178, 192a–201, 211, 218–232, 262–265, 284–289, 358a–369w | https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng | 2026-11-27 |
| Regulation 282/2011, Articles 11, 18–19, 45a | https://eur-lex.europa.eu/eli/reg_impl/2011/282/2025-04-14/eng | 2026-11-27 |
| Directive 2008/9/EC, consolidated Articles 2–7, 15, 18 | https://eur-lex.europa.eu/eli/dir/2008/9/2010-10-01/eng | 2026-11-27 |
| Directive 2025/516, Article 6 commencement conditions for current domestic e-invoicing permission | https://eur-lex.europa.eu/eli/dir/2025/516/oj/eng | 2026-11-27 |
| EU Member State list, both pages | https://european-union.europa.eu/principles-countries-history/eu-countries_en | 2026-11-27 |
| Service Berlin, Umsatzsteuer, German standard rate | https://service.berlin.de/dienstleistung/324715/ | 2026-12-20 |
| Irish VATCA §46(1)(a), ordinary standard rate | https://revisedacts.lawreform.ie/eli/2010/act/31/section/46/revised/en/html | 2026-11-26 |
| Revenue postponed accounting, NI goods/services distinction | https://www.revenue.ie/en/tax-professionals/tdm/value-added-tax/part07-provisions-relating-to-imports-exports/postponed-accounting.pdf | 2026-11-26 |
| Directive 2006/112/EC, Articles 14, 14a, 30–36b, 45, 47, 49–56, 59(c), 60–61, 364, 367, 369f and 369i | https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1 | 2026-11-27 |
| Regulation 282/2011, Articles 31a and 59a | https://publications.europa.eu/resource/cellar/5bc93f0b-2a93-11f0-8a44-01aa75ed71a1.0006.02/DOC_1 | 2026-11-27 |
| Commission OSS return deadlines and weekends | https://vat-one-stop-shop.ec.europa.eu/one-stop-shop/declare-and-pay-oss_en | 2026-11-27 |
| DGFiP, BOI-TVA-LIQ-20 §1, mainland standard rate | https://bofip.impots.gouv.fr/bofip/1376-PGP.html/identifiant=BOI-TVA-LIQ-20-20140919 | 2026-12-20 |
| Maltese VAT Act Article 19, ordinary service | https://legislation.mt/getpdf/6ac352947b5e681a8405fbf4 | 2026-11-26 |
| Dutch Tax Administration, short hotel stays | https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-logies | 2026-11-26 |
| Slovak VAT Act §27 | https://static.slov-lex.sk/static/SK/ZZ/2004/222/20260101.html | 2026-11-27 |
| Law 141/2025, Article II point 42 and Article VII(1) | https://static.anaf.ro/static/10/Anaf/legislatie/L_141_2025.pdf | 2026-12-20 |
| Swedish VAT Act, Chapter 9, food and transitions | https://data.riksdagen.se/dokument/sfs-2023-200.text | 2026-11-27 |
| Swedish Tax Agency, pre-April food rate and restaurant distinction | https://www.skatteverket.se/foretagochorganisationer/moms/saljavarorochtjanster/momssatspavarorochtjanster.4.58d555751259e4d66168000409.html | 2026-11-27 |

Not yet confirmed. **Do not use the following points for pricing, returns or advice.** Check this point with one of our partner accountants.

- The full country rate table, domestic zero rates, blanket export relief, mid-year changes and regional exceptions require separate proof. Check Austria, Belgium, Estonia, Finland, Ireland, Lithuania, Luxembourg, Romania, Slovakia and Sweden independently outside the dated cases. Regional checks include Jungholz and Mittelberg, Greek islands, Azores, Madeira and Corsica. Hold French energy and Irish livestock categories separately.
- Refer the Article 17a stock period and conditions, Article 67 supplier timing, detailed triangulation, post-2026 Article 199a authority, national VAT prefixes and special invoices. Confirm ordinary filing periods, maximum deadlines, payments and instalments under Articles 206 and 250–252, Intrastat, SAF-T, national e-invoice dates, VAT groups and capital-goods adjustment periods with the country specialist.
- Later ViDA provisions on cash accounting, threshold dispatch, non-Union and energy OSS, platform accommodation and transport, mandatory reverse charge, own-goods OSS, call-off stock closure, digital invoicing, reporting, administrative cooperation and legacy alignment remain outside this workflow. Refer the import supplier and representative changes separately.
