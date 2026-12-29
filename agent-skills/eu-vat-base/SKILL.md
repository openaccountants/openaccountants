---
name: eu-vat-base
description: "EU VAT workflow for 2026, related 2027 deadlines and the changes from 1 January 2027. Covers territory, VAT status, place, liability, the 2026 rate table for all 27 Member States, input recovery, invoicing, cross-border goods and services, triangulation, call-off stock, OSS, IOSS, SME exemptions and the ViDA timetable to 2035. Do not use this skill alone. Always load the country VAT skill with it, such as ie-vat-return or germany-vat-return, and follow the country skill on national rules. Companion reference eu-vat-directive."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/eu-vat-base"
  jurisdiction: "EU"
  tax_year: "2026"
  last_updated: "2026-12-28"
---

# EU VAT Base

## Scope

Use this workflow for 2026 transactions with the relevant country skill, such as `ie-vat-return` or `germany-vat-return`. Use `eu-vat-directive` for the common rules. Check national implementation and derogations before relying on any result. The 2027 dates below cover filings for 2026, a specific Swedish transition and the changes listed in Step 8. They do not carry the full 2026 rule set into 2027. Where this skill and the country skill conflict on a national rule, follow the country skill.

Contributed by Open Accounting Skills Registry.

## Ask the client first

Establish supplier and customer locations and fixed establishments, customer status and business use, goods versus services, actual dispatch/destination, transaction date, deduction entitlement, and current/preceding-year domestic and Union turnover. Read the available records before asking for missing facts.

## The method, step by step

**How firm each rule is.** The Directive rules below apply in every Member State unless a derogation exists. Where the text says Member States may choose, set or permit something, the country skill decides. Intrastat, SAF-T, national e-invoice dates, VAT groups and capital-goods adjustment periods are outside this skill.

Work out the place of supply before deciding who accounts for VAT. Record the supply, the acquisition or import, and the deduction separately. For national options obtain the rule in force on the transaction date.

### Step 0. Check jurisdiction

- The 27 Member States are Austria, Belgium, Bulgaria, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Lithuania, Luxembourg, Malta, Netherlands, Poland, Portugal, Romania, Slovakia, Slovenia, Spain and Sweden ([EU country list](https://european-union.europa.eu/principles-countries-history/eu-countries_en)). EU membership alone does not establish VAT territory.
- A VAT number starts with the two-letter ISO country code of the state that issued it, shown in the Step 2 table. Greece may use EL. Northern Ireland uses XI ([Article 215](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)).
- The UK is outside the EU. Northern Ireland remains within the EU VAT regime for goods, but not services. Preserve that distinction for goods movements ([Revenue, postponed accounting](https://www.revenue.ie/en/tax-professionals/tdm/value-added-tax/part07-provisions-relating-to-imports-exports/postponed-accounting.pdf)). Norway, Switzerland, Iceland, USA, Canada, Australia and UAE are not Member States.
- Article 6 excludes Mount Athos, Canary Islands, the specified French territories under TFEU Articles 349/355(1), Åland Islands, Channel Islands, Campione d'Italia, Italian waters of Lake Lugano, Heligoland, Büsingen, Ceuta, Melilla and Livigno. Check third-territory treatment before classifying a movement ([Articles 5–6](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng)).

### Step 1. Check VAT status, deductions and invoices

- Validate customer VAT identification and linked name/address through [VIES](https://ec.europa.eu/taxation_customs/vies/). For services, Regulation 282/2011 Article 18 also permits other proof and reasonable checks where a number has been applied for but not received. Status and business capacity remain decisive. A failed VIES result does not by itself establish that local VAT is due. Goods exemption still requires the Article 138 conditions. [Article 138](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng). [Regulation, Articles 18–19](https://publications.europa.eu/resource/cellar/5bc93f0b-2a93-11f0-8a44-01aa75ed71a1.0006.02/DOC_1).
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

For the country table, record the country and region, product, supply date, exemption basis, applicable rate and national provision. Keep standard, reduced, super-reduced, domestic zero and parking treatments separate. The table shows which rates exist, not which rate a product takes. Get the product's rate from the country skill.

### 2026 rate table for all Member States

These are the main rates the EU showed for July 2026, plus the later changes listed here. What was checked, and when:

- **EU rate page**, read on 24 December 2026. The page itself says it was last checked on 13 July 2026 ([EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm)).
- The "Shown as at" column gives the date of the rates; later changes may be missing.
- Outside Hungary and the Czech Republic, changes after July 2026 were not checked. Confirm the rate in the country skill for the date of supply.

| Country | Code | Standard | Reduced 1 | Reduced 2 | Below 5% | Parking (12% or more) | Shown as at | Official source |
|---|---|---|---|---|---|---|---|---|
| Austria | AT | 20% | 10% | 13% | 4.9% (food in Annex 3 to §10 of the Austrian VAT Act, from 1 July 2026) | 13% | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm), [Austrian business portal](https://www.usp.gv.at/aktuelles/newsliste/neuer_ustsatz.html) for 4.9% and its start date, [Austrian Parliament, explanatory notes](https://www.parlament.gv.at/dokument/BR/I-BR/11820/fname_1761536.pdf) and [EU rate database (TEDB)](https://ec.europa.eu/taxation_customs/tedb/ws/VatRetrievalService.wsdl) |
| Belgium | BE | 21% | 6% | 12% | none | 12% | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Bulgaria | BG | 20% | 9% | none | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Croatia | HR | 25% | 5% | 13% | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Cyprus | CY | 19% | 5% | 9% | 3% | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) and [Commission report COM(2025) 585](https://publications.europa.eu/resource/cellar/6ca7e4a2-9f8e-11f0-97c8-01aa75ed71a1.0024.03/DOC_1) for 3% |
| Czech Republic | CZ | 21% | 12% | none | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Denmark | DK | 25% | none | none | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Estonia | EE | 24% | 9% | 13% | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm), [Estonian tax authority](https://www.emta.ee/en/business-client/taxes-and-payment/value-added-tax/vat-rates-and-supply-exempt-tax/supply-taxable-13-vat-rate) for 13% and [TEDB](https://ec.europa.eu/taxation_customs/tedb/ws/VatRetrievalService.wsdl) |
| Finland | FI | 25.5% | 10% | 13.5% | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| France | FR | 20% | 5.5% | 10% | 2.1% | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Germany | DE | 19% | 7% | none | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Greece | GR (EL in VAT numbers) | 24% | 6% | 13% | 4% (certain renovation work for people with disabilities) | 13% | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm), [Greek Finance Ministry](https://minfin.gov.gr/en/tax-policy/tax-guide/value-added-tax-vat/) for 4%, [Commission report COM(2025) 585](https://publications.europa.eu/resource/cellar/6ca7e4a2-9f8e-11f0-97c8-01aa75ed71a1.0024.03/DOC_1) for the parking rate and 4%, and [TEDB](https://ec.europa.eu/taxation_customs/tedb/ws/VatRetrievalService.wsdl) |
| Hungary | HU | 27% | 5% | 18% | 0% (prescription-only medicines and medicines made up in a pharmacy for people, from 1 September 2026) | none | 1 July 2026; Hungarian tax office, September 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) and [Hungarian tax office](https://nav.gov.hu/print/ado/afa/Tajekoztato_a_venykoteles_gyogyszerek_adomertekerol) for 0% |
| Ireland | IE | 23% | 9% | 13.5% | 4.8% (livestock) | 13.5% (sources differ, see the note below the table) | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm), [Irish Revenue rate history](https://www.revenue.ie/en/vat/vat-rates/historical-vat-rates/index.aspx) for 4.8%, [Irish VAT Act §46](https://revisedacts.lawreform.ie/eli/2010/act/31/section/46/revised/en/html) and [Commission report COM(2025) 585](https://publications.europa.eu/resource/cellar/6ca7e4a2-9f8e-11f0-97c8-01aa75ed71a1.0024.03/DOC_1) for the parking rate |
| Italy | IT | 22% | 5% | 10% | 4% | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Latvia | LV | 21% | 5% | 12% | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Lithuania | LT | 21% | 5% | 12% | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Luxembourg | LU | 17% | 8% | none | 3% | 14% | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Malta | MT | 18% | 5% | 7% | none | 12% | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Netherlands | NL | 21% | 9% | none | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Poland | PL | 23% | 5% | 8% | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Portugal | PT | 23% | 6% | 13% | none | 13% | 1 January 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Romania | RO | 21% | 11% | none | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Slovakia | SK | 23% | 5% | 19% | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Slovenia | SI | 22% | 5% | 9.5% | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |
| Spain | ES | 21% | 10% | none | 4% | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) and [Spanish tax agency rate list](https://sede.agenciatributaria.gob.es/static_files/Sede/Tema/IVA/IVA_reperc/Tipos_IVA_2026%2007%20mayo%202026.pdf) for 4% |
| Sweden | SE | 25% | 6% | 12% | none | none | 1 July 2026 | [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) |

- **Zero rates.** Exports are exempt with a right to deduct, which works like a 0% rate ([Articles 146 and 169(b)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). So are qualifying intra-Community supplies (Article 138). The exporter must send the goods out of the EU, or a customer not established in that state must do so. Domestic zero rates are national. The EU rate page lists a 0% rate for the Czech Republic and Denmark, Hungary has one for prescription-only medicines since 1 September 2026 ([Hungarian tax office](https://nav.gov.hu/print/ado/afa/Tajekoztato_a_venykoteles_gyogyszerek_adomertekerol)). Zero-rated or exempt products in several other states are shown only in the EU rate database. **Cyprus** had a temporary 0% rate on baby milk, nappies, female hygiene products and fresh or chilled vegetables and fruit until 31 December 2025 ([Commission trade page](https://trade.ec.europa.eu/access-to-markets/en/news/recent-vat-changes-certain-eu-member-states)). The official Cyprus page on later rates could not be read, so check the current decree with the Cyprus Tax Department before using 5% or 19% on food. Check the product in the country skill.
- **Parking rates in Ireland and Greece: the sources differ.** The [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) shows a dash for both countries. The [Commission report COM(2025) 585](https://publications.europa.eu/resource/cellar/6ca7e4a2-9f8e-11f0-97c8-01aa75ed71a1.0024.03/DOC_1) lists a 13.5% parking rate for Ireland, for example for short-term hire of certain means of transport and for veterinary services, and 13% for Greece. The [Irish VAT Act §46](https://revisedacts.lawreform.ie/eli/2010/act/31/section/46/revised/en/html) sets 13.5% for the goods and services in its Schedule 3 and does not use the word parking. The table follows the Commission report. The amount of VAT is the same under either name.
- **Regions.** These areas have their own rates:
  - **Austria:** 19% in Jungholz and Mittelberg ([Austrian Parliament, current and proposed §10(4)](https://www.parlament.gv.at/dokument/XXVIII/ME/88/imfname_1744273.pdf)).
  - **Greece:** rates cut by 30%, to 17%, 9% and 4% or 3% as the case may be, on Leros, Lesvos, Kos, Samos and Chios. Since 1 January 2026 also on the islands of the North Aegean region, Samothrace and the Dodecanese with up to 20,000 inhabitants. Tobacco products and means of transport are left out ([Greek Finance Ministry](https://minfin.gov.gr/en/tax-policy/tax-guide/value-added-tax-vat/)).
  - **Portugal:** standard rates of 16% in the Azores and 22% in Madeira ([Portuguese tax authority, circular 25045/2024](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/instrucoes_administrativas/Documents/Oficio_circulado_25045_2024.pdf)).
  - **France:** 0.9%, 2.1%, 10% and 13% for set products in Corsica ([French tax authority, Corsica](https://bofip.impots.gouv.fr/bofip/903-PGP.html/identifiant=BOI-TVA-GEO-10-10-20241120)). In Martinique, Guadeloupe and Réunion the standard rate is 8.5% ([French tax authority, overseas](https://bofip.impots.gouv.fr/bofip/343-PGP.html/identifiant=BOI-TVA-GEO-20-10-20190605)), but these territories and the Canary Islands are outside the EU VAT area under Article 6.

**Rate changes since 2024.** Use the rate in force on the date of supply. Each row links an official page.

This list is a selection. It does not cover:

- a rate that came and went between 1 January 2024 and July 2026
- most products that moved between two existing rates, or that became or stopped being exempt or zero-rated
- the start dates of the Greek 4%, Cypriot 3% and Spanish 4% rates (see the list below the table)
- changes after July 2026 outside Hungary and the Czech Republic.

| Country | Change | From | Official source |
|---|---|---|---|
| Luxembourg | Standard rate from 16% to 17%, reduced rate from 7% to 8%, parking rate from 13% to 14% | 1 January 2024 | [Luxembourg VAT authority, circular 812-1](https://pfi.public.lu/dam-assets/pdf/legislation/tva/circulaires/812-1-tva-taux-applicables-partir-01012024.pdf) and [Commission trade page](https://trade.ec.europa.eu/access-to-markets/en/news/changes-vat-rates-certain-eu-member-states-applicable-1-january-2024) |
| Estonia | Standard rate from 20% to 22% | 1 January 2024 | [Commission trade page](https://trade.ec.europa.eu/access-to-markets/en/news/changes-vat-rates-certain-eu-member-states-applicable-1-january-2024) |
| Czech Republic | Reduced rates of 10% and 15% replaced by 12% | 1 January 2024 | [Commission trade page](https://trade.ec.europa.eu/access-to-markets/en/news/changes-vat-rates-certain-eu-member-states-applicable-1-january-2024) |
| Malta | 12% parking rate added, for example for short hire of pleasure boats and care of the human body | 1 January 2024 | [Legal Notice 231 of 2023](https://legislation.mt/eli/ln/2023/231/eng/pdf) and [Commission report COM(2025) 585](https://publications.europa.eu/resource/cellar/6ca7e4a2-9f8e-11f0-97c8-01aa75ed71a1.0024.03/DOC_1) |
| Germany | Food in restaurant and catering services from the reduced rate (7%) back to the standard rate (19%), until 31 December 2025 | 1 January 2024 | [2022 act as adopted by the Bundestag, Article 12, moving the end of the reduced rate from 1 January 2023 to 1 January 2024](https://dserver.bundestag.de/brd/2022/0464-22.pdf), [2025 government bill 21/1974](https://dserver.bundestag.de/btd/21/019/2101974.pdf) for the 2024 date, [VAT Act §12](https://www.gesetze-im-internet.de/ustg_1980/__12.html) for 19% and [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) for the two rates |
| Finland | Standard rate from 24% to 25.5% | 1 September 2024 | [Finnish tax authority](https://vero.fi/en/businesses-and-corporations/taxes-and-charges/vat/rates-of-vat/the-changes-to-VAT-rates/) |
| Poland | Basic foods in Annex 10 to the Polish VAT Act from a temporary 0% to 5%. The 0% rate ended on 31 March 2024 | 1 April 2024 | [Finance Minister's regulation of 9 December 2023, §10](https://eli.gov.pl/api/acts/DU/2023/2670/text.html) and [Polish VAT Act, Article 41(2a)](https://eli.gov.pl/api/acts/DU/2024/361/text.pdf) for 5% |
| Estonia | Accommodation from 9% to 13%, press publications from 5% to 9% | 1 January 2025 | [Estonian tax authority, 13%](https://www.emta.ee/en/business-client/taxes-and-payment/value-added-tax/vat-rates-and-supply-exempt-tax/supply-taxable-13-vat-rate) and [9%](https://www.emta.ee/en/business-client/taxes-and-payment/value-added-tax/vat-rates-and-supply-exempt-tax/supply-taxable-9-vat-rate) |
| Slovakia | Standard rate from 20% to 23%, reduced rates now 5% and 19% | 1 January 2025 | [Commission trade page](https://trade.ec.europa.eu/access-to-markets/en/news/recent-vat-changes-certain-eu-member-states) |
| Bulgaria | Restaurant and catering services that had the 9% rate go to 20%, bread and flour from 0% to 20%. Before you use the 9% for a supply before 2025, check in the Bulgarian VAT Act which drinks it covered | 1 January 2025 | [State Gazette 106 of 2023, § 22](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=201969) for restaurants, [State Gazette 42 of 2024, § 25](https://dv.parliament.bg/DVWeb/showMaterialDV.jsp?idMat=214700) for bread and flour, and [Bulgarian National Bank, forecast of December 2024](https://www.bnb.bg/bnbweb/groups/public/documents/bnb_publication/pub_mac_for%D0%B5cast_2024_04_bg.pdf) for the return to 20% |
| Estonia | Standard rate from 22% to 24% | 1 July 2025 | [Estonian tax authority](https://www.emta.ee/en/business-client/taxes-and-payment/value-added-tax/vat-rates-and-supply-exempt-tax/standard-vat-rate) for 24% and [Commission trade page](https://trade.ec.europa.eu/access-to-markets/en/news/changes-vat-rates-certain-eu-member-states-applicable-1-january-2024) for the earlier 22% |
| Romania | Standard rate from 19% to 21%, reduced rates of 5% and 9% replaced by 11% | 1 August 2025 | [Romanian tax authority](https://static.anaf.ro/static/10/Ploiesti/modificari_tva.pdf) |
| Finland | 14% reduced rate becomes 13.5% | 1 January 2026 | [Finnish tax authority](https://vero.fi/en/businesses-and-corporations/taxes-and-charges/vat/rates-of-vat/the-changes-to-VAT-rates/) |
| Germany | Food in restaurant and catering services from 19% to the reduced rate (7%). Drinks stay at 19% | 1 January 2026 | [2025 amending act, Articles 4 and 12, Federal Law Gazette 2025 I no. 363](https://www.recht.bund.de/bgbl/1/2025/363/regelungstext.pdf?__blob=publicationFile&v=1), [VAT Act §12](https://www.gesetze-im-internet.de/ustg_1980/__12.html) for food and drinks and [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) for 7% |
| Lithuania | From 9% to 12% for accommodation, for passenger transport on regular routes, and for entry to art and culture institutions and events where the exemption in Article 23 of the Lithuanian VAT Act does not apply. Accommodation booked by 31 December 2025, and transport or entry paid for by that date, stay at 9% | 1 January 2026 | [Lithuanian tax authority](https://www.vmi.lt/evmi/lengvatinis-12-proc.-pvm-tarifas-19-str.-) |
| Netherlands | Short stays from the reduced rate (9%) to 21%. A camping pitch for the guest's own tent, caravan or camper stays at the reduced rate | 1 January 2026 | [Dutch tax authority](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/berichten/nieuws/btw-logies) and [Government Gazette 2025, 40601](https://zoek.officielebekendmakingen.nl/stcrt-2025-40601.pdf) |
| Belgium | Furnished accommodation, such as hotels, and camping pitches from 6% to 12%, for VAT that falls due from that date. The finance ministry lets some earlier bookings stay at 6%. The conditions are in [Circular 2026/C/58 of 29 April 2026](https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/f933842e-e798-4a12-8d29-2f7e61a17562). Read them, or ask one of our partner accountants, before you use 12% or 6% on a booking made by 28 February 2026 | 1 March 2026 | [Royal decree of 14 February 2026, Belgian official gazette](https://www.ejustice.just.fgov.be/cgi/article.pl?language=fr&sum_date=2026-02-23&lg_txt=f&numac_search=2026001322) and [bill confirming the decree, Belgian Chamber paper 56 1593/001](https://www.dekamer.be/FLWB/PDF/56/1593/56K1593001.pdf) |
| Sweden | Food from 12% to 6%, until 31 December 2027 (see the Swedish food dates below) | 1 April 2026 | [Swedish Parliament](https://www.riksdagen.se/en/news/articles/2026/feb/25/temporarily-reduced-vat-on-food_cmsd274f5ec-c794-4c1f-8eaf-7811a27dfcb5en/) and [Government bill 2025/26:55](https://www.regeringen.se/contentassets/2eba8f4535b84213be0c6d9e80667397/tillfalligt-sankt-mervardesskatt-pa-livsmedel-prop.-20252655.pdf) |
| Ireland | From 13.5% to 9% for hairdressing and for food and drink supplied in a restaurant, catering or hot takeaway service. Alcohol, bottled water, soft drinks, sports drinks and vegetable juices are left out | 1 July 2026 | [Irish Revenue notes on the Finance Act 2025](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/vat/vat-guidance-notes-fa2025.pdf), [Irish Revenue, reduced rate](https://www.revenue.ie/en/vat/vat-rates/what-are-vat-rates/reduced-rate-vat.aspx) and [rate history](https://www.revenue.ie/en/vat/vat-rates/historical-vat-rates/index.aspx) for the earlier 13.5% |
| Austria | 4.9% rate for listed foods | 1 July 2026 | [Austrian business portal](https://www.usp.gv.at/aktuelles/newsliste/neuer_ustsatz.html) and [Austrian Parliament, explanatory notes](https://www.parlament.gv.at/dokument/BR/I-BR/11820/fname_1761536.pdf) |
| Latvia | Bread, milk (fresh, pasteurised or sterilised, not UHT), fresh or chilled poultry and raw eggs in shell from 21% to 12%, until 30 June 2027. The 12% rate was set for that period only, so 21% applies again from 1 July 2027 unless the law changes | 1 July 2026 | [VAT Act amendment of 3 December 2025, Latvian official gazette 2025/244.30](https://www.vestnesis.lv/op/2025/244.30) and [EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm) for 21% |
| Hungary | 0% on prescription-only medicines and on medicines made up in a pharmacy for people | 1 September 2026 | [Hungarian tax office](https://nav.gov.hu/print/ado/afa/Tajekoztato_a_venykoteles_gyogyszerek_adomertekerol) |
| Hungary | 5% on firewood, and on sawdust, wood waste, pellets and briquettes for heating | 15 September 2026 | [Hungarian tax office](https://nav.gov.hu/print/ado/adozasi_kerdes/2026_6._Adozasi_kerdes_-_A_tuzifa_ertekesitese_5_-os_adomertekerol) |
| Czech Republic | **Coming change.** Non-alcoholic drinks served in restaurant and catering services from 21% to 12%. Alcoholic drinks do not change | 1 January 2027 | [Finance Ministry](https://mf.gov.cz/cs/ministerstvo/media/tiskove-zpravy/2026/prehledne-ktere-zmeny-pripravilo-ministerstvo-fina-66238) and [Finance Ministry slides of April 2026](https://mf.gov.cz/assets/attachments/2026-04-22_Prezentace-PT-RHSD.pdf) |

**Start dates of three rates below 5%:**

- **Spain:** the 4% rate has applied since 1 January 1995 ([Law 41/1994, Article 78](https://www.boe.es/buscar/act.php?id=BOE-A-1994-28967&p=20041228&tn=1)).
- **Greece:** Article 31 of Law 5057/2023, published on 6 October 2023, added the 4% rate for removing barriers for people with disabilities ([Greek Finance Ministry bulletin](https://minfin.gov.gr/wp-content/uploads/2024/01/%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%9A%CE%9F-%CE%94%CE%95%CE%9B%CE%A4%CE%99%CE%9F-4%CE%BF%CF%85-%CE%A4%CE%A1%CE%99%CE%9C%CE%97%CE%9D%CE%9F%CE%A5-2023.pdf)). Its start date is not confirmed.
- **Cyprus:** the start date of the 3% rate is not confirmed.

### Step 3. Match intra-Community movements and reporting

- An acquisition is obtaining the right to dispose as owner of movable tangible goods transported between Member States (Article 20). For ordinary goods, test Article 2(1)(b)(i) for a purchaser acting as a taxable person or non-taxable legal person. The vendor must act as a taxable person outside the SME exemption and the supply must fall outside Articles 33 and 36. Article 3 exclusions and Article 4 margin-scheme exclusions prevent an automatic charge merely because goods cross a border. New means of transport and excise goods have separate Article 2 rules. [Articles 2–4, 20](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Acquisition place is where transport ends. Using another Member State's VAT number can also trigger Article 41 taxation there until destination taxation is established. The Article 42 triangulation exception is set out below. The person making a taxable acquisition is liable under Article 200. [Articles 40–42, 200](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Supplier exemption requires actual transport to another Member State, a qualifying customer acting there, and its VAT identification in a different Member State from dispatch communicated to the supplier. A missing/incorrect recapitulative statement defeats exemption unless duly justified to the authority. Check Article 139's SME, acquisition-exclusion and margin-scheme exceptions. [Articles 138–139](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Self-assess at the applicable rate. Deduction is separate and limited to deductible use, exclusions and formalities. For an acquisition, Article 178(c) requires the return information and invoice. Equal output/input VAT and a zero net amount arise only with full deduction. [Articles 94, 168(c), 173, 176, 178](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- For an ordinary taxable acquisition, the buyer accounts for VAT when the invoice is issued or, if none has been issued by the Article 222 deadline, when that deadline expires. The invoice for the qualifying supply is due by the fifteenth day of the month after the chargeable event. The supplier's tax point for the exempt supply follows the same rule: the invoice date, or the Article 222 deadline if no invoice has been issued by then. [Articles 69 and 222](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng). [Article 67](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1).
- Article 45a's rebuttable transport presumption needs two non-contradictory transport items, or one transport item plus a qualifying insurance/bank, official-arrival or destination-warehouse item. Issuers must be independent of each other, vendor and acquirer. Where the acquirer arranges transport, also obtain its statement with all Article 45a(1)(b)(i) particulars by the tenth day of the following month. The authority may rebut the presumption. Failure of the presumption is not automatically proof that transport did not occur. [Regulation 282/2011, Article 45a](https://eur-lex.europa.eu/eli/reg_impl/2011/282/2025-04-14/eng).

**Chains and call-off stock.** For successive supplies of the same goods moving directly from A to C across Member States, first identify who arranged transport. If B is the intermediary supplier arranging it directly or through an agent, attribute transport to A’s supply to B unless B gave A a VAT number issued by the dispatch state. In that case attribute it to B’s supply to C. Test exemption separately. Article 14a platform transactions are excluded from this chain rule. [Articles 36a and 36b](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)

**Triangulation.** A sells to B, B resells to C, and the goods go straight from A's state to C's state. B pays no acquisition VAT in C's state when all of these hold ([Article 141](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)):

1. B is not established in C's state but is VAT registered in another Member State.
2. B buys the goods to resell them in C's state.
3. The goods go straight to C from a Member State other than the one where B is VAT registered.
4. C is a business or a non-taxable legal person with a VAT number in its own state.
5. C is named as the person who must pay the VAT on B's sale.

C then pays the VAT on B's sale, if B's invoice meets the invoice rules ([Article 197](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). B must also show its own VAT number, C's VAT number and the total sold to C on its EC Sales List. If B does so, the Article 41 charge in the state that issued B's VAT number falls away ([Articles 42 and 265](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). If any condition fails, do not use this simplification.

**Call-off stock.** Goods sent to a known customer's stock in another Member State are not treated as a supply when they move, if all of these hold ([Article 17a](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)):

1. The customer is entitled to take the goods under an agreement that already exists.
2. The supplier has no business seat or fixed establishment in the state of arrival.
3. The customer is VAT registered there, and the supplier knows its name and that VAT number when transport begins.
4. The supplier records the move in its register and puts the customer and its VAT number on the EC Sales List.

When the customer takes the goods within 12 months of arrival, the supplier makes one exempt supply and the customer makes one acquisition. If the goods are still untaken after 12 months, a taxable transfer is treated as made on the day after the 12 months end. The same happens when a condition fails, for example when the goods are sold to someone else, sent to another country, lost or destroyed. Goods returned to the state of dispatch within 12 months, and a replacement customer who meets the conditions, are not taxable transfers if the register shows them. The digital VAT package ends this scheme. Only goods sent on or before **30 June 2028** can use it, and it stops applying on **30 June 2029** ([Directive 2025/516, Article 2(2)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1)). See Step 8.

**EC Sales List**

- Article 262 covers qualifying exempt goods supplies, triangulation and non-exempt Article 196 services. Call-off stock has additional information requirements. Report supplier/customer identifiers and values for the proper chargeable period under Articles 264–265. Exempt services are excluded. [Articles 262–265](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- The default is monthly filing within one month after month end. National quarterly permission for goods requires no more than EUR 50,000 in the quarter and each of the four preceding quarters. If exceeded, permission ends after that month and a statement for elapsed month(s) is due within one month. Services can have national quarterly permission without that cap, but mixed suppliers may follow the goods timetable. [Article 263](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).

**Local purchases and refunds**

- Foreign VAT is not automatically an irrecoverable expense. Directive 2008/9 eligibility requires establishment in another Member State, no refund-state establishment effecting transactions and no local supplies except its specified exceptions. Deductible business use and refund-state restrictions apply. Incorrectly invoiced VAT is excluded. [Articles 2–6, 18](https://publications.europa.eu/resource/cellar/5415d4c5-9e49-4b18-b10e-7df1013587c0.0006.03/DOC_1).
- Submit the electronic application through the establishment state's portal by 30 September of the following calendar year, complete with Article 8/9/11 information. [Articles 7, 15](https://publications.europa.eu/resource/cellar/5415d4c5-9e49-4b18-b10e-7df1013587c0.0006.03/DOC_1).
- For a qualifying 2026 refund period the deadline is **30 September 2027**. Keep the claim separate from domestic input VAT. [Article 15(1)](https://publications.europa.eu/resource/cellar/5415d4c5-9e49-4b18-b10e-7df1013587c0.0006.03/DOC_1).

### Step 4. Determine who accounts for VAT

- Article 44 ordinarily locates a service to a taxable person acting as such at its business establishment, or the receiving fixed establishment, with permanent address/usual residence as fallback. Article 196 makes the qualifying customer liable when the supplier is not established in that Member State. This includes non-EU suppliers and VAT-identified non-taxable legal persons. It is not supplier zero-rating. Deduction still depends on entitlement and Article 178(f) formalities. [Articles 44, 168, 178, 196](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Software, cloud hosting, consulting, digital services, IP licences and advertising require the actual supply and contracting entity to be checked. Check the contract for AWS, Google Workspace, Microsoft 365, Notion, Slack, Stripe fees or LinkedIn ads. Payment or financial services can be exempt. A supplier's local fixed establishment counts only if it intervenes in the supply. A local VAT number alone is not an establishment. [Articles 135, 192a–196](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng). [Regulation 282/2011, Article 11(3)](https://eur-lex.europa.eu/eli/reg_impl/2011/282/2025-04-14/eng).
- In 2026, Article 194 permits Member States to shift liability for taxable supplies by a non-established supplier to the customer. From 1 July 2028 part of this becomes compulsory, see Step 8. Article 199a separately permits a reverse charge on specified fraud-prone supplies, with national conditions. It was due to end on 31 December 2026 and now runs until 31 December 2030. The Council adopted the extension on 30 November 2026 ([Directive 2026/2653, Article 1](https://publications.europa.eu/resource/cellar/cd65c755-ed28-11f1-b745-01aa75ed71a1.0006.03/DOC_1), [Commission](https://taxation-customs.ec.europa.eu/news/council-extends-until-2030-vat-reverse-charge-mechanism-and-quick-reaction-mechanism-fight-vat-fraud-2026-11-30_en)). Neither is a universal domestic reverse charge. [Articles 194, 199a](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).

Check each national rule for mobile phones, integrated circuits, energy supplied to dealers and emission allowances. For supplies from 1 January 2027, check that the national rule was extended too. The EU extension is an option for each state, not an automatic renewal.

**Imported goods**

- On import, liability is assigned by the Member State of importation. Article 211 allows national postponed accounting through a VAT return. Border payment is not universal. [Articles 201, 211](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
- Import deduction requires qualifying deductible use and an import document identifying the claimant as consignee/importer and stating the VAT or enabling calculation. [Articles 168(e), 178(e)](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).

Identify where the goods entered the EU and whether a specified suspensive arrangement moves the import to its state of cessation. A taxable person using an electronic interface to facilitate qualifying imported distance sales up to EUR 150 intrinsic value or a supply of goods within the EU by a taxable person not established in the EU to a non-taxable person is treated as buying and reselling the goods. Attribute transport to its onward supply. Establish facilitation before applying that rule. [Articles 14a, 30, 36b, 60–61](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)

### Step 5. Locate the supply

- Goods without transport generally follow their location at supply. With transport, ordinarily use its starting point. For dispatch from outside the EU, check the import-state rule for the designated importer’s supply and subsequent supplies. [Articles 31–32](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)
- For intra-EU distance sales, test supplier involvement in transport, even indirectly, to a consumer or qualifying purchaser outside acquisition taxation. Exclude new means of transport, installation by or for the supplier and relevant margin schemes. Use the end of transport subject to Step 6. Imported distance sales follow the destination where the import and destination states differ. For import into the destination state itself, Article 33(c) requires declaration under IOSS. Refer other routes before applying a rate. [Articles 14(4), 33 and 35](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)
- For ordinary B2B services use Step 4. Check B2C exceptions first. Under [Article 59(c)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1), use the non-taxable customer’s establishment, permanent address or usual residence for covered consultancy or accountancy services when that location is outside the EU. Check national use and enjoyment rules separately. For ordinary B2C services outside the exceptions use the supplying fixed establishment if applicable, otherwise the supplier’s business establishment or, failing either, permanent address or usual residence. [Article 45](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)

### Step 6. Test the distance threshold, OSS, IOSS and SME exemption

- Article 59c's EUR 10,000 total, excluding VAT, combines qualifying intra-Community distance sales of goods and cross-border B2C telecoms/broadcasting/electronic services. The supplier must be established in just one Member State or, without an establishment, have its permanent address or usual residence in just one. Leave out goods sent from stock in another Member State. They are taxed where transport ends. The law says so expressly from 1 January 2027, as a clarification of an existing rule ([Directive 2025/516, recital 36 and Article 2(4)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1)). The customer for those services or the destination for those goods must be in another Member State, and the total must not exceed the limit in either the current or preceding calendar year. Other B2C services and imported-goods distance sales do not use this threshold. [Articles 33, 58, 59c](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).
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
- Exceeding the national threshold in the preceding year prevents exemption for one year. National law may extend to two. The default current-year tolerance is 10%, but national choices can be 25%, no ceiling subject to the EUR 100,000 domestic maximum, or immediate cessation on crossing the national threshold. Cross-border exemption ceases immediately when Union turnover exceeds EUR 100,000 and is unavailable if that Union limit was exceeded in the preceding year. [Article 288a](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1).
- Use Article 288's turnover composition, including specified exempt transactions. Capital-asset disposals are excluded. Exempt small enterprises cannot deduct VAT or show VAT on their invoices. [Articles 288–289](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng).

### Step 7. Filing and payment

Each Member State sets the return period at one, two or three months, or another period of up to one year. The return deadline may not be more than two months after the period ends ([Articles 250 and 252](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). The net VAT is due when the return is submitted, unless the state sets another date or requires interim payments ([Article 206](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). Take the actual period, filing date and payment date from the country skill. Separately check the EC Sales List, Intrastat statistical thresholds, domestic SAF-T and real-time reporting. Do not substitute an OSS return for national reporting outside its scope.

### Step 8. Apply the ViDA changes by supply date

Use Step 1 for the domestic e-invoice option. Do not apply a later change to a 2026 supply simply because it is reported in 2027. The 1 January 2027 changes apply to supplies made from that date.

| From | What changes | Official source |
|---|---|---|
| 14 April 2025 | Member States may require domestic e-invoices without asking the EU first. See Step 1. | [Commission ViDA page](https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en) |
| 1 January 2027 | Only distance sales of goods sent from the supplier's own Member State count towards the EUR 10,000 limit. Sales from stock in another Member State do not count and are taxed where transport ends. | [Directive 2025/516, Article 2(4)(a)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) |
| 1 January 2027 | A supplier that registers for Union OSS is treated as having chosen destination taxation and gives up the EUR 10,000 limit. | [Directive 2025/516, Article 2(4)(b)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) |
| 1 January 2027 | The non-Union scheme covers consumer services in the EU to any customer, not only customers established or living in the EU. | [Directive 2025/516, Article 2(9)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) |
| 1 January 2027 to 30 June 2028 | Gas, electricity, heat and cooling energy sold to consumers in a Member State where the supplier is not established can go in Union OSS. This includes electric car charging. For car charging, VAT stays due where the car is charged. | [Directive 2025/516, Article 2(12)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) and [Commission news](https://taxation-customs.ec.europa.eu/news/vat-obligations-electricity-suppliers-made-simpler-2026-12-08_en) for car charging |
| 1 January 2027 | National tax point options under Article 66, such as cash accounting, no longer apply to sales in the Union and non-Union schemes. The general tax point rules apply. Platform sales stay taxable when payment is accepted. | [Directive 2025/516, Article 2(5)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) and [VAT Directive, Article 66a](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1) for platform sales |
| 30 June 2028 | Last day to send goods under the call-off stock scheme. | [Directive 2025/516, Article 2(2)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) |
| 1 July 2028 | Platforms for short-term accommodation (one uninterrupted rental to the same person of **at most 30 nights**) and passenger transport by road are treated as the supplier. This does not apply if the host or driver gives the platform their VAT number and declares that they will charge the VAT. Member States may delay this until 1 January 2030, and may leave out small businesses under the exemption scheme. | [Directive 2025/516, Articles 3(1) and 6(3)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) and [Commission ViDA page](https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en) |
| 1 July 2028 | **Compulsory reverse charge**, only where the supplier is not established and not VAT identified in the state where VAT is due **and the customer is already VAT identified in that state**. It does not cover sales to consumers. For other supplies by a non-established supplier, Member States may still choose a reverse charge. Margin scheme goods are left out. | [Directive 2025/516, Article 3(7)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) and [Commission ViDA page](https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en) |
| 1 July 2028 | OSS covers more supplies, including domestic consumer sales of goods by suppliers not established in that state, and a new scheme covers transfers of own goods. | [Directive 2025/516, Article 3(19) and (23)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) and [Commission ViDA page](https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en) |
| 1 July 2028 | **Import VAT** on imported distance sales that could use IOSS (consignments up to EUR 150) falls on the supplier, or on the platform treated as supplier, not on the customer. If that supplier is in a non-EU country without a mutual assistance agreement, it must appoint a tax representative in the state of import. The representative is not needed where the import is exempt because IOSS is used. | [Directive 2025/1539, new Article 201](https://publications.europa.eu/resource/cellar/b3fadcf4-68ef-11f0-bf4e-01aa75ed71a1.0006.03/DOC_1) |
| 30 June 2029 | The call-off stock scheme stops applying. From 1 July 2029 its register and its EC Sales List entry are removed. | [Directive 2025/516, Articles 2(2) and 4](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) |
| 1 July 2030 | Digital reporting, based on e-invoices, applies to cross-border business sales in the EU. Invoices for exempt intra-Community supplies and for reverse charge supplies must issue within 10 days of the chargeable event. The supplier reports each sale when the invoice is issued, and the customer within 5 days of receiving it. | [Directive 2025/516, Articles 5 and 6(5)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) and [Commission ViDA page](https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en) |
| 1 July 2032 | Last stage of the changes to cooperation between tax authorities. It changes no rule for businesses in this skill. | [Regulation 2025/517, Articles 5 and 6](https://publications.europa.eu/resource/cellar/ede70ccb-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) |
| 1 January 2035 | National real-time reporting systems must match the EU system by this date. This later date is only for states that had such a system in place on 1 January 2024, or had it authorised or enacted before that date. | [Directive 2025/516, Article 6(5)](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1) and [Commission ViDA page](https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en) |

**How the later dates were read.** The rules from 1 January 2027 were read on 24 December 2026 in the adopted texts of Directives 2025/516 and 2025/1539 and Regulation 2025/517, as published by the EU Publications Office.

The table gives dates and main conditions only. For the detailed conditions and each state's own law: Check this point with one of our partner accountants.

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

In 2026 a German business buys EUR 10,000 of goods from a French supplier, with a valid customer VAT number and transport to Germany. Assume ordinary standard-rated goods, both acting as taxable persons, no SME/margin or acquisition exclusion, satisfied Article 138/139 reporting and transport conditions, and full German input deduction with required documents. Supplier exemption and purchaser self-assessment then follow. The German standard rate is 19% ([EU rate page](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm)).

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

In 2026 an Irish seller established only in Ireland makes EUR 12,000 of qualifying distance sales into Germany, followed by a further EUR 1,000 net sale. Assume the preceding year was within the threshold and no destination election was made. Assume standard-rated goods, ordinary taxation without SME exemption, dispatch from Ireland, and no excluded special arrangements. Destination taxation has applied from the crossing transaction, not retroactively to earlier sales. The further sale bears German 19%. The Irish 23% comparison applies only to otherwise home-taxed ordinary goods ([Article 59c](https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng). [German standard rate](https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm). [Irish §46(1)(a)](https://revisedacts.lawreform.ie/eli/2010/act/31/section/46/revised/en/html)). Use eligible Union OSS or destination registration for these taxable sales.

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

| # | Scenario | Decision under Steps 1–6 | Common mistake |
|---|---|---|---|
| 1 | EU business buys SaaS from US company | For taxable B2B SaaS received from a US supplier not established locally, apply Articles 44 and 196. Deduct only eligible input VAT. | Leaving the purchase out of the VAT return ([Article 250](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). |
| 2 | Employee hotel stay in another EU country | Use the hotel location and determine supplier liability. Test the separate refund route for correctly invoiced local VAT. | Applying the reverse charge to the hotel bill ([Article 47](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). |
| 3 | Physical goods imported from China | Determine import state, importer, payment method and evidence before deducting import VAT. | Applying the services reverse charge instead of import VAT ([Articles 30 and 201](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). |
| 4 | B2B sale of goods to EU customer without valid VAT number | Pause the Article 138 exemption. Check identification, status, transport and place before deciding whether local VAT applies. | Zero-rating without a valid VAT number ([Article 138(1)(b)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). |
| 5 | B2C distance sales under EUR 10,000, supplier established in one member state | Check both years, dispatch, destination, establishment, combined turnover and election before using origin treatment. | Applying the customer's rate while still under the limit without choosing to ([Article 59c(1), (3)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). |
| 6 | B2C distance sales above EUR 10,000 | If qualifying sales cross the limit, use destination from the entire crossing sale. Check OSS or destination registration. | Keeping the home rate after crossing the limit ([Article 59c(2)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). |
| 7 | Chain transaction (A sells to B, B sells to C, goods go direct A to C) | Identify the transporting intermediary and number communicated. Apply Step 3 before exempting any leg. | Exempting both sales ([Article 36a](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). |
| 8 | Business attends a conference online, organiser in another member state | Virtual B2B attendance generally follows Article 44. Apply Article 196 only if its liability conditions hold. | Paying the organiser's local VAT ([Article 44](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). |
| 9 | Business established in two member states sells online B2C below EUR 10,000 | No single-state threshold relief. Check destination treatment on qualifying intra-EU distance sales from the outset. | Applying the home rate ([Article 59c(1)(a)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). |
| 10 | Small business uses the SME exemption in another member state | Check both turnover tests, prior years, sector limits, notification, EX confirmation and effective date. | Assuming the home exemption covers the whole EU ([Article 284(2), (3)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). |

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
| T8 | Swedish grocer, sale of food on 15 May 2026 | For an ordinary qualifying grocery sale, use 6%. The food transition below also covers 2027. [Swedish Parliament](https://www.riksdagen.se/en/news/articles/2026/feb/25/temporarily-reduced-vat-on-food_cmsd274f5ec-c794-4c1f-8eaf-7811a27dfcb5en/) and [Swedish VAT Act, Chapter 9](https://data.riksdagen.se/dokument/sfs-2023-200.text) |
| T9 | German business sells goods to a French customer and issues the invoice on 20 November 2026 for goods shipped on 3 October 2026 | Assume an Article 138 supply, a taxable French acquisition and a chargeable event on 3 October. Article 222 gives 15 November 2026, so the invoice is late. With no earlier invoice the purchaser accounts on 15 November under Article 69. The supplier's tax point is 15 November 2026 too ([Article 67](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). |

**Swedish food dates for T8.** For qualifying food sold as goods, apply [12% through 31 March 2026](https://www.skatteverket.se/foretagochorganisationer/moms/saljavarorochtjanster/momssatspavarorochtjanster.4.58d555751259e4d66168000409.html) and 6% from 1 April 2026 through 31 December 2027. The rate returns to 12% on 1 January 2028. Use the prior rules for taxable events before each change. Exclude the specified drinking water other than water bottled or packaged for sale, spirits, wine and strong beer. Distinguish restaurant service from a grocery sale. [Government bill 2025/26:55, sections 2.1 and 2.2](https://www.regeringen.se/contentassets/2eba8f4535b84213be0c6d9e80667397/tillfalligt-sankt-mervardesskatt-pa-livsmedel-prop.-20252655.pdf), adopted by the [Swedish Parliament](https://www.riksdagen.se/en/news/articles/2026/feb/25/temporarily-reduced-vat-on-food_cmsd274f5ec-c794-4c1f-8eaf-7811a27dfcb5en/). [Chapter 9 §§19 and 3, SFS 2026:118 and 2026:119](https://data.riksdagen.se/dokument/sfs-2023-200.text).

## When to refuse or refer

Do not approve an exemption without the required evidence, assume reverse charge from a supplier name, deduct solely because VAT was self-assessed, or apply a country rate without the transaction date and classification. Refer unresolved national rules before filing.

- Never exempt an intra-Community supply without the customer's VAT number, proof of transport and the EC Sales List entry ([Article 138(1), (1a)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1); transport evidence in Step 3).
- Never apply the services reverse charge to a hotel, restaurant or taxi bill, or to imported goods, unless the national rule provides for it ([Articles 47, 48, 55, 196 and 201](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)).
- Never apply a ViDA change to a supply made before its start date ([Directive 2025/516, Article 6](https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1)).
- Never use this skill without the country skill, and never override the country skill on a national rule. This is a rule for using the skill, not a tax rule: the Directive leaves many choices to each state.

## Filing and payment

Reconcile domestic returns, cross-border statements, OSS or IOSS, import entries and refund applications separately. Track the period, governing evidence, filing receipt and payment for each.

## Completion checklist

Confirm territory, establishments, customer capacity, transport evidence, taxable event, place, liability, exemption or rate, invoice wording, return route, deductible use and any unresolved items. Keep the national law and supporting documents with the calculation.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, EA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

## Sources

| Source and scope read | URL | Read on |
|---|---|---|
| European Commission, VAT rates and derogations | https://taxation-customs.ec.europa.eu/taxation/vat/vat-directive/vat-rates_en | 2026-12-20 |
| Directive 2006/112/EC, consolidation applicable in 2026. Articles 2–6, 20, 33, 40–59c, 69, 94–105a, 135, 138–139, 143, 168–178, 192a–201, 211, 218–232, 262–265, 284–289, 358a–369w | https://eur-lex.europa.eu/eli/dir/2006/112/2025-04-14/eng | 2026-11-27 |
| Regulation 282/2011, Articles 11, 18–19, 45a | https://eur-lex.europa.eu/eli/reg_impl/2011/282/2025-04-14/eng | 2026-11-27 |
| Directive 2008/9/EC, consolidated Articles 2–7, 15, 18 | https://eur-lex.europa.eu/eli/dir/2008/9/2010-10-01/eng | 2026-11-27 |
| Directive 2025/516, Article 6 commencement conditions for current domestic e-invoicing permission | https://eur-lex.europa.eu/eli/dir/2025/516/oj/eng | 2026-11-27 |
| EU Member State list, both pages | https://european-union.europa.eu/principles-countries-history/eu-countries_en | 2026-11-27 |
| EU rate page, rates in all 27 Member States, last checked by the EU on 13 July 2026 | https://europa.eu/youreurope/business/finance-and-tax/vat/vat-rules-rates/index_en.htm | 2026-12-24 |
| Commission Taxes in Europe Database, web service, asked for 24 December 2026 (entries dated 1 July 2026, Portugal 1 January 2026) and for each change date in Step 2. Second source, except for the points marked as shown only there | https://ec.europa.eu/taxation_customs/tedb/ws/VatRetrievalService.wsdl | 2026-12-24 |
| Commission, extension of the Article 199a reverse charge to 31 December 2030 | https://taxation-customs.ec.europa.eu/news/council-extends-until-2030-vat-reverse-charge-mechanism-and-quick-reaction-mechanism-fight-vat-fraud-2026-11-30_en | 2026-12-24 |
| Commission, electricity suppliers and Union OSS from 1 January 2027 | https://taxation-customs.ec.europa.eu/news/vat-obligations-electricity-suppliers-made-simpler-2026-12-08_en | 2026-12-24 |
| Commission, VAT in the Digital Age, dates to 2035 | https://taxation-customs.ec.europa.eu/taxation/vat/vat-digital-age-vida_en | 2026-12-24 |
| Hungarian tax office, 0% on prescription-only medicines from 1 September 2026 | https://nav.gov.hu/print/ado/afa/Tajekoztato_a_venykoteles_gyogyszerek_adomertekerol | 2026-12-24 |
| Hungarian tax office, 5% on firewood from 15 September 2026 | https://nav.gov.hu/print/ado/adozasi_kerdes/2026_6._Adozasi_kerdes_-_A_tuzifa_ertekesitese_5_-os_adomertekerol | 2026-12-24 |
| Czech Finance Ministry, changes for 2027, non-alcoholic drinks | https://mf.gov.cz/cs/ministerstvo/media/tiskove-zpravy/2026/prehledne-ktere-zmeny-pripravilo-ministerstvo-fina-66238 | 2026-12-24 |
| Directive 2006/112/EC, Articles 17a, 30, 36a, 42, 44, 47, 48, 55, 59c, 67, 138, 141, 146, 169, 196, 197, 201, 206, 215, 250, 252, 265 and 284 | https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1 | 2026-12-24 |
| Irish VATCA §46(1)(a) ordinary standard rate and (d) livestock rate | https://revisedacts.lawreform.ie/eli/2010/act/31/section/46/revised/en/html | 2026-12-24 |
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
| Directive 2025/516, adopted text, recital 36 and Articles 2 to 6 | https://publications.europa.eu/resource/cellar/fcfae9d6-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1 | 2026-12-24 |
| Directive 2025/1539, adopted text, Articles 1 and 2 | https://publications.europa.eu/resource/cellar/b3fadcf4-68ef-11f0-bf4e-01aa75ed71a1.0006.03/DOC_1 | 2026-12-24 |
| Regulation 2025/517, adopted text, Articles 5 and 6 | https://publications.europa.eu/resource/cellar/ede70ccb-0919-11f0-b1a3-01aa75ed71a1.0006.03/DOC_1 | 2026-12-24 |
| Directive 2026/2653, Article 199a reverse charge to 31 December 2030 | https://publications.europa.eu/resource/cellar/cd65c755-ed28-11f1-b745-01aa75ed71a1.0006.03/DOC_1 | 2026-12-24 |
| Commission report COM(2025) 585 on special VAT rates, Greece, Cyprus, Malta and Ireland | https://publications.europa.eu/resource/cellar/6ca7e4a2-9f8e-11f0-97c8-01aa75ed71a1.0024.03/DOC_1 | 2026-12-24 |
| Commission trade page, rate changes on 1 January 2024 | https://trade.ec.europa.eu/access-to-markets/en/news/changes-vat-rates-certain-eu-member-states-applicable-1-january-2024 | 2026-12-24 |
| Commission trade page, rate changes on 1 January 2025 and Cyprus 0% | https://trade.ec.europa.eu/access-to-markets/en/news/recent-vat-changes-certain-eu-member-states | 2026-12-24 |
| Austrian business portal, 4.9% rate | https://www.usp.gv.at/aktuelles/newsliste/neuer_ustsatz.html | 2026-12-24 |
| Austrian Parliament, explanatory notes on the 4.9% rate | https://www.parlament.gv.at/dokument/BR/I-BR/11820/fname_1761536.pdf | 2026-12-24 |
| Austrian Parliament, comparison of §10 of the VAT Act, 19% in Jungholz and Mittelberg | https://www.parlament.gv.at/dokument/XXVIII/ME/88/imfname_1744273.pdf | 2026-12-24 |
| Estonian tax authority, 13% rate | https://www.emta.ee/en/business-client/taxes-and-payment/value-added-tax/vat-rates-and-supply-exempt-tax/supply-taxable-13-vat-rate | 2026-12-24 |
| Estonian tax authority, 9% rate and press publications | https://www.emta.ee/en/business-client/taxes-and-payment/value-added-tax/vat-rates-and-supply-exempt-tax/supply-taxable-9-vat-rate | 2026-12-24 |
| Estonian tax authority, standard rate | https://www.emta.ee/en/business-client/taxes-and-payment/value-added-tax/vat-rates-and-supply-exempt-tax/standard-vat-rate | 2026-12-24 |
| Greek Finance Ministry, 4% rate and island rates | https://minfin.gov.gr/en/tax-policy/tax-guide/value-added-tax-vat/ | 2026-12-24 |
| Irish Revenue, rate history, livestock rate | https://www.revenue.ie/en/vat/vat-rates/historical-vat-rates/index.aspx | 2026-12-24 |
| Irish Revenue, notes on the Finance Act 2025, section 71 | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/vat/vat-guidance-notes-fa2025.pdf | 2026-12-24 |
| Spanish tax agency, 2026 rate list | https://sede.agenciatributaria.gob.es/static_files/Sede/Tema/IVA/IVA_reperc/Tipos_IVA_2026%2007%20mayo%202026.pdf | 2026-12-24 |
| Portuguese tax authority, circular 25045/2024, Azores and Madeira | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/instrucoes_administrativas/Documents/Oficio_circulado_25045_2024.pdf | 2026-12-24 |
| French tax authority, Corsica rates | https://bofip.impots.gouv.fr/bofip/903-PGP.html/identifiant=BOI-TVA-GEO-10-10-20241120 | 2026-12-24 |
| French tax authority, overseas rates | https://bofip.impots.gouv.fr/bofip/343-PGP.html/identifiant=BOI-TVA-GEO-20-10-20190605 | 2026-12-24 |
| Luxembourg VAT authority, circular 812-1 | https://pfi.public.lu/dam-assets/pdf/legislation/tva/circulaires/812-1-tva-taux-applicables-partir-01012024.pdf | 2026-12-24 |
| Malta, Legal Notice 231 of 2023 | https://legislation.mt/eli/ln/2023/231/eng/pdf | 2026-12-24 |
| German VAT Act (UStG) §12, rates in force | https://www.gesetze-im-internet.de/ustg_1980/__12.html | 2026-12-25 |
| German amending act of 22 December 2025, Federal Law Gazette 2025 I no. 363, restaurant food at 7% | https://www.recht.bund.de/bgbl/1/2025/363/regelungstext.pdf?__blob=publicationFile&v=1 | 2026-12-25 |
| German act of 2022 as adopted by the Bundestag, paper 464/22, Article 12, reduced rate until the end of 2023 | https://dserver.bundestag.de/brd/2022/0464-22.pdf | 2026-12-25 |
| Finnish tax authority, rate changes | https://vero.fi/en/businesses-and-corporations/taxes-and-charges/vat/rates-of-vat/the-changes-to-VAT-rates/ | 2026-12-24 |
| Romanian tax authority, rate changes | https://static.anaf.ro/static/10/Ploiesti/modificari_tva.pdf | 2026-12-24 |
| Lithuanian tax authority, 12% rate | https://www.vmi.lt/evmi/lengvatinis-12-proc.-pvm-tarifas-19-str.- | 2026-12-25 |
| Belgian official gazette of 23 February 2026, royal decree of 14 February 2026, 12% on accommodation | https://www.ejustice.just.fgov.be/cgi/article.pl?language=fr&sum_date=2026-02-23&lg_txt=f&numac_search=2026001322 | 2026-12-28 |
| Belgian Chamber, paper 56 1593/001 of 15 June 2026, bill confirming the royal decree of 14 February 2026 | https://www.dekamer.be/FLWB/PDF/56/1593/56K1593001.pdf | 2026-12-25 |
| Belgian finance ministry, Circular 2026/C/58 of 29 April 2026, bookings that stay at 6% | https://www.minfin.fgov.be/myminfin-web/pages/public/fisconet/document/f933842e-e798-4a12-8d29-2f7e61a17562 | 2026-12-28 |
| Irish Revenue, reduced rate and past rates | https://www.revenue.ie/en/vat/vat-rates/what-are-vat-rates/reduced-rate-vat.aspx | 2026-12-24 |
| Dutch Tax Administration, short stays from 2026 | https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/berichten/nieuws/btw-logies | 2026-12-24 |
| Dutch Government Gazette 2025, 40601, camping pitches | https://zoek.officielebekendmakingen.nl/stcrt-2025-40601.pdf | 2026-12-24 |
| Swedish Parliament, food rate decision | https://www.riksdagen.se/en/news/articles/2026/feb/25/temporarily-reduced-vat-on-food_cmsd274f5ec-c794-4c1f-8eaf-7811a27dfcb5en/ | 2026-12-24 |
| Swedish Government bill 2025/26:55 | https://www.regeringen.se/contentassets/2eba8f4535b84213be0c6d9e80667397/tillfalligt-sankt-mervardesskatt-pa-livsmedel-prop.-20252655.pdf | 2026-12-24 |
| Latvian official gazette 2025/244.30, VAT Act amendment, food rate | https://www.vestnesis.lv/op/2025/244.30 | 2026-12-28 |
| Czech Finance Ministry, slides of April 2026 | https://mf.gov.cz/assets/attachments/2026-04-22_Prezentace-PT-RHSD.pdf | 2026-12-24 |

Not yet confirmed. **Do not use the following points for pricing, returns or advice.** Check this point with one of our partner accountants.

- Product-level rates, domestic zero rates and special rates for regions need the national rule. The table in Step 2 shows only which rates exist.
- Intrastat, SAF-T, national e-invoice dates, VAT groups, capital-goods adjustment periods, special invoices and national return and payment dates come from the country skill.
- Whether each state has extended its own Article 199a reverse charge beyond 31 December 2026.
- The detailed conditions of the changes from 1 July 2028 and each state's law on them. Step 8 gives the dates and main conditions.
- Zero-rated or exempt products that only the EU rate database shows. See the zero rates note in Step 2.
- Rate changes after July 2026 outside Hungary and the Czech Republic, including any temporary 0% rates in Cyprus.
- Belgium: the conditions for keeping 6% on earlier hotel and camping bookings. They are in Circular 2026/C/58, linked in the rate change table.
- Greece: only the start date of the 4% rate is open. The rate itself is confirmed for July 2026. The start may be 1 November 2023, but we have not seen that date in an official text.
- Cyprus: only the start date of the 3% rate is open, including for goods that moved from 5% to 3%. The rate itself is confirmed for July 2026. The start may be 21 July 2023. That date comes from a comment in the EU rate database, not from the Cypriot law.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-28. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `eu-vat-base` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/eu-vat-base. If neither is available, confirm every figure against the official source pages cited above before relying on it.
