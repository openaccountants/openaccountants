---
name: at-vat-return
description: "Austrian VAT (Umsatzsteuer) for tax year 2026, worked box by box: how to turn a business's bank statement and invoices into the advance return (Umsatzsteuervoranmeldung, UVA, form U 30) and the annual return (U 1) under the Umsatzsteuergesetz 1994 as in force on 26 October 2026. Covers the 20%, 13% and 10% rates, the 4.9% rate on listed basic foods from 1 July 2026, the end of the 0% photovoltaic rate, the small business exemption (EUR 55,000 with the 10% tolerance) and the EU SME scheme (EUR 100,000 EU-wide), monthly or quarterly UVA periods, the 15th of the second following month, the U 1 by 30 April or 30 June, reverse charge, the recapitulative statement (ZM), the Kennzahl map, the 12 items of Anlage 3, catering and drinks, crossing the tolerance mid-year, input VAT blocks, late-payment and late-filing surcharges, VAT interest and self-disclosure. Trigger on: prepare UVA, Austrian VAT return, Umsatzsteuer, U 30, Kennzahl, Kleinunternehmer, ZM Austria. Out of scope: income tax (at-i"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/at-vat-return"
  jurisdiction: "AT"
  tax_year: "2026"
  last_updated: "2026-12-24"
---

# Austrian VAT return: the UVA (U 30) and the annual return (U 1), 2026

This skill turns a business's bank statement and invoices into the Austrian VAT advance return (Umsatzsteuervoranmeldung, UVA, form U 30) and the annual VAT return (Umsatzsteuererklärung, U 1) for tax year 2026. The law is the Umsatzsteuergesetz 1994 (UStG) and its Binnenmarkt annex, both read on RIS in the version of 26 October 2026, with the Bundesabgabenordnung (BAO) for deadlines and surcharges. The VAT year is the calendar year.

**Applicable dates.** The 4.9% food rate and Anlage 3 apply to transactions after 30 June 2026 under BGBl. I 37/2026 ([enacted text, p. 1, item 3](https://www.parlament.gv.at/dokument/XXVIII/BNR/164/fname_1759764.pdf#page=1)). BGBl. I 43/2026 changed Article 21(2) of the Binnenmarkt annex for new vehicles from 1 July 2026 ([enacted text, p. 3, Article 2](https://www.parlament.gv.at/dokument/XXVIII/BNR/172/fname_1764224.pdf#page=3)). Keep these changes separate from the import rule below.

**Imports from 2027.** Under [Article 31 of BGBl. I 62/2026](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_62/BGBLA_2026_I_62.html) ([enacted text, p. 21](https://www.parlament.gv.at/dokument/XXVIII/BNR/198/fname_1770846.pdf#page=21)), the new final provision of § 26(3) Z 2 first applies to transactions and other events connected with imports occurring after 31 December 2026. If an offence under § 80 FinStrG is suspected in connection with an import of goods, the federal finance authorities may issue a formal decision requiring collection of import VAT under § 26(3) Z 1 for up to two years. Check the decision and its term before using the tax-account route. Suspicion alone does not impose the change. Establish the ordinary collection route separately. Do not apply this power to 2026 imports.

**What to check before filing.** The rates, exemptions and box numbers below follow the ministry's own pages. Three points need a check: a supply that none of the listed rate or exemption categories covers, a case that depends on the detail of § 6, and the box labels marked "check on the form" in the Kennzahl map.

## Who this applies to

- **In:** sole traders, partnerships and companies that make supplies in Austria (§ 1 Abs 1 Z 1 and 2 UStG), whether they are on normal taxation or deciding whether the small business exemption applies.
- **The tax debtor** is the supplier (§ 19 Abs 1 UStG), except where the tax passes to the customer (reverse charge, see the base section).
- **Small businesses** must check the previous and current year, the seat of economic activity and any waiver. Use the small business section below before treating a sale as exempt. Exempt sales generally give no right to input VAT deduction.
- **Businesses established in another member state** can use the Austrian exemption only through the EU SME scheme: EU-wide turnover not above EUR 100,000 in the previous and current year, and the Art. 6a procedure in their home state. The exemption starts on the day Austria is notified of their small-business identification number, or, if they already have one, on the day the other member state confirms it for the Austrian exemption (§ 6 Abs 1 Z 27 UStG).
- **Out altogether:** private individuals for private sales, and businesses making only exempt supplies without credit (for example doctors, insurers) for those supplies. Such a business must still check whether it owes VAT as a customer (reverse charge), on goods bought from other EU countries, or because it showed VAT on an invoice.
- **Out of scope, refer:** the one-stop shop (OSS), VAT groups (Organschaft), the margin scheme, travel services (§ 23 UStG), flat-rate farming (§ 22 UStG), partial exemption apportionment, property sales and opted lettings, fiscal representation, Jungholz and Mittelberg. These schemes are not worked here. Check this point with one of our partner accountants.

## Rates, bands and thresholds

**Rate selection.** The [Finance Ministry’s rate table](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/steuersaetze-und-steuerbefreiungen-der-umsatzsteuer.html) sets out the 20% standard rate and examples at 10% and 13%. The July amendment below establishes the food rule and priority among reduced rates. Anlage 3 lists the twelve groups, customs codes and exclusions. The 20% rate is the normal rate and the reduced rates are exceptions, so use 20% unless the supply falls in a listed category. The table below gives the main categories. For goods, check the tariff entry. For a supply that is close to a listed category but not named here: Check this point with one of our partner accountants.

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| Standard rate (§ 10 Abs 1) | 20% | 2026 | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/steuersaetze-und-steuerbefreiungen-der-umsatzsteuer.html |
| Listed basic foods in Anlage 3, deliveries and imports only, excluding imports under the § 26a special arrangement, from 1 July 2026 (§ 10 Abs 1a, § 28 Abs 69, BGBl. I Nr. 37/2026). Anlage 3 has 12 items: milk, yoghurt, butter, fresh hen eggs, fresh or chilled vegetables, frozen vegetables, apples, pears and stone fruit (CN 0808 and 0809), rice, wheat flour and semolina, uncooked pasta, bread, table salt, each only within its listed CN code | 4.9% | 2026 (from 1 July) | [Enacted text, pp. 1–2](https://www.parlament.gv.at/dokument/XXVIII/BNR/164/fname_1759764.pdf#page=1) and [BGBl. I 37/2026](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_37/BGBLA_2026_I_37.html) |
| Reduced rate for qualifying Anlage 1 supplies, including specified foods, printed books and newspapers. Also listed meals and drinks served in restaurants or catering, taxable residential letting excluding ancillary heating, hotel accommodation, letting of camping plots, qualifying passenger transport, waste collection and repairs to bicycles, shoes, leather goods, clothing and household linen | 10% | 2026 | [§ 10(2) and Anlage 1](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2015_I_118/BGBLA_2015_I_118.html), [accommodation](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2018_I_12/BGBLA_2018_I_12.html), [repairs, Art. 3 item 2](https://www.parlament.gv.at/dokument/XXVII/BNR/174/fnameorig_855226.html), [camping](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/steuersaetze-und-steuerbefreiungen-der-umsatzsteuer.html) |
| Second reduced rate for specified live animals, plants and firewood, artists, directly related swimming pool services, qualifying theatre, concerts and museums, film screenings, circus performances, taxable domestic passenger flights, eligible producer wine and admission to sports events | 13% | 2026 | [§ 10(3) and Anlage 2](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2015_I_118/BGBLA_2015_I_118.html) |
| Jungholz and Mittelberg (§ 10 Abs 4), subject to the location and rate tests below, refer individual cases | 19% | 2026 | [Parliament, comparison p. 1](https://www.parlament.gv.at/dokument/XXVIII/I/474/imfname_1753544.pdf) and July amendment, [enacted text, p. 1](https://www.parlament.gv.at/dokument/XXVIII/BNR/164/fname_1759764.pdf#page=1) and [BGBl. I 37/2026](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_37/BGBLA_2026_I_37.html) |
| Photovoltaic modules (§ 28 Abs 62): qualifying supplies 1 Jan 2024 to 31 Mar 2025; contracts before 7 Mar 2025 can extend the period to before 1 Jan 2026, still none in 2026 | 0% (expired) | 2024–2025, with the stated transition | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| Small business limit, prior year not exceeded and current year not yet exceeded (§ 6 Abs 1 Z 27) | EUR 55,000 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| Tolerance in the year the limit is crossed | 10% | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| Waiver of the exemption binds for at least (§ 6 Abs 3) | 5 calendar years | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| EU SME scheme: EU-wide turnover, prior and current year (Art. 6a Binnenmarkt) | EUR 100,000 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004929 |
| No annual return for a small business with turnover not above this and no tax to pay (§ 21 Abs 6) | EUR 55,000 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| ZM period follows the UVA period: quarterly if prior-year turnover did not exceed this and no monthly UVA was chosen, otherwise monthly | EUR 100,000 | 2026 | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/umsaetze-mit-auslandsbezug/zusammenfassende-meldung-zm.html |
| Quarterly UVA period if prior-year turnover did not exceed; monthly above (§ 21 Abs 2) | EUR 100,000 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| No UVA to file if prior-year turnover did not exceed, and the payment is made in full on time or there is none (UVA regulation) | EUR 55,000 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10005119 |
| Cash basis (Ist) for other businesses if total turnover in one of the two prior years was not above (§ 17 Abs 2 Z 2) | EUR 110,000 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| Cash-input payment test generally applies through this prior-period turnover, excluding ancillary business disposals; full BAO § 215(4) transfer and § 17(1) second-sentence businesses are separate exceptions (§ 12 Abs 1 Z 1) | EUR 2,000,000 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| EU-wide distance sales and e-services below which the place of supply stays in the supplier's member state (Art. 3 Abs 5 Binnenmarkt) | EUR 10,000 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004929 |
| Self-filing electronic obligation depends on internet access and UVA filing duty by turnover; the UVA threshold is subject to its statutory exclusions, not every gross receipt (§ 2 FinanzOnline-Erklärungsverordnung) | Internet access and a UVA filing duty by turnover (see the row "No UVA to file") | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20005197 |
| Car reasonableness limit, gross purchase cost incl. VAT and NoVA (§ 1 PKW-Angemessenheitsverordnung) | EUR 40,000 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20003797 |
| Business meals with a documented advertising purpose: deductible for income tax (§ 20 Abs 1 Z 3 EStG) | 50% | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004570 |
| Minimum business use for a purchase to count as made for the business (§ 12 Abs 2) | 10% | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| General simplified-invoice gross limit (§ 11 Abs 6), subject to the cross-border and reverse-charge exclusions in the base section; small businesses using the exemption have their own rule | EUR 400 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| Supplier established in Austria invoicing another business for its business must also state the customer's UID above this gross total (§ 11 Abs 1) | EUR 10,000 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| Car input VAT allowed if used at least this much for commercial passenger transport or rental (§ 12 Abs 2 Z 2 lit b) | 80% | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| Reverse charge on mobile phones and integrated circuits, each within the CN codes listed in § 19 Abs 1e lit b, if the invoiced consideration is at least | EUR 5,000 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 |
| Reverse charge on video game consoles (from CN 9504), laptops and tablet computers (from CN 8471 30 00) if the invoiced consideration is at least (§ 19 Abs 1d, § 2 Z 1 UStBBKV). Tested separately from the mobile phone limit; these three goods are added together | EUR 5,000 | 2026 | https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2013_II_369/BGBLA_2013_II_369.html |
| First late-payment surcharge (§ 217 Abs 2 BAO); none below EUR 50 (§ 217 Abs 10) | 2% | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10003940 |
| Second and third late-payment surcharge, each (§ 217 Abs 3 BAO) | 1% | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10003940 |
| Late-filing surcharge, up to (§ 135 BAO); none below EUR 50 | 10% | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10003940 |
| VAT interest (Umsatzsteuerzinsen, § 205c BAO), per year above the base rate; none below EUR 50 | 2% | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10003940 |
| OeNB base rate (Basiszinssatz) from 16 September 2026, used for VAT interest | 2.03% | 2026 | https://www.oenb.at/isawebstat/stabfrage/createReport?lang=DE&report=2.1 |
| Late ZM: surcharge up to 1% of reportable amounts, capped at (Art. 21 Abs 9 Binnenmarkt) | EUR 2,200 | 2026 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004929 |
| ZM noncompliance: individual coercive penalty up to, subject to statutory warning/deadline conditions (BAO § 111, see the 2027 scope change below) | EUR 5,000 | 2026 | [Bundesfinanzgericht decision quoting § 111, p. 9](https://findok.bmf.gv.at/findok/resources/pdf/324eefff-9ac0-45df-a277-823bd28e0a76/136302.1.1.pdf#page=9) and [BAO § 111](https://www.ris.bka.gv.at/NormDokument.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10003940&Paragraf=111) |

**Calculated, not printed on the linked pages.** The 10% tolerance on EUR 55,000 gives EUR 60,500 (55,000 x 1.10). VAT interest is 4.03% a year while the base rate is 2.03% (2.03 + 2).

**Order from 1 July 2026.** Under [BGBl. I 37/2026, items 1 and 3](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_37/BGBLA_2026_I_37.html) ([enacted text, p. 1](https://www.parlament.gv.at/dokument/XXVIII/BNR/164/fname_1759764.pdf#page=1)), test 4.9% first. The supply or import must consist exclusively of qualifying goods classified within the listed Combined Nomenclature headings or subheadings of Anlage 3. Check each description, code and exclusion. Where 4.9% does not apply, test the 10% category before the 13% category. Failure of one test does not qualify the transaction for the next rate.

**Jungholz and Mittelberg.** The [pre-amendment text in Parliament’s comparison, p. 1](https://www.parlament.gv.at/dokument/XXVIII/I/474/imfname_1753544.pdf) limits 19% to transactions under § 1(1) Z 1 or 2 carried out in those areas by a business with a residence, seat, habitual abode or permanent establishment there. Exclude motor vehicle supplies and rentals to recipients resident or seated elsewhere in Austria. Also exclude transactions for a business establishment elsewhere in Austria. Through June 2026 the 10% and 13% rules took priority. From 1 July the [amendment, items 1(d) and 3](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_37/BGBLA_2026_I_37.html) ([enacted text, p. 1](https://www.parlament.gv.at/dokument/XXVIII/BNR/164/fname_1759764.pdf#page=1)) also gives the 4.9% rule priority. Refer the individual transaction and its return boxes.

**Special import arrangement.** If the import is already confirmed to fall under § 26a, its paragraph 4 excludes the reduced rates. From 1 July 2026 this includes the 4.9% food rate under [items 2 and 3](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_37/BGBLA_2026_I_37.html) ([enacted text, p. 1](https://www.parlament.gv.at/dokument/XXVIII/BNR/164/fname_1759764.pdf#page=1)). See [Parliament’s comparison, pp. 1–2](https://www.parlament.gv.at/dokument/XXVIII/I/474/imfname_1753544.pdf). Establish the collection procedure separately before applying this exception.

**Food and services.** Under [Article 6 of Implementing Regulation 282/2011](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011R0282), restaurant and catering services require enough support for immediate consumption of food or drink, with services predominating. Restaurant service takes place on the supplier's premises and catering off them. Transport without other support is insufficient. Neither service qualifies for the 4.9% goods rate. Apply 10% to the food and drinks listed in Anlage 1 when served as part of that service. Check the drink separately. Item 22 covers water within CN 2201 90 00. Item 23 covers specified milk products with additions, excluding coffee, tea or mate and the listed preparations made from them. The 2017 amendment lists 2202 99 91, 2202 99 95 and 2202 99 99. A milk ingredient alone is insufficient. Verify the current tariff classification before filing.

**Wine and beer.** The 13% farm rule for eligible wine concerns qualifying deliveries by the domestic agricultural producer. It excludes drinks made from purchased ingredients and drinks served on the farm premises, including the garden. An ordinary caterer serving purchased wine and beer at a customer's event uses the 20% standard rate for those drinks.

**Accommodation.** For taxable accommodation in furnished living or sleeping rooms, the 10% rate includes the usual ancillary services, including heating. It also covers a customary local breakfast if its price is included in the room charge. Residential letting has a different rule for heating.

Transition for the 4.9% rate: a down payment received before 1 July 2026 for Anlage 3 food delivered on or after 1 July 2026 is taxed at the rate in force when it is received, and corrected to 4.9% once the delivery is made. The supplier may instead show and tax the down payment at 4.9% on the invoice straight away; then no invoice correction is needed when the rate changes ([BMF food rate FAQ, question 2](https://www.bmf.gv.at/rechtsnews/steuern-rechtsnews/aktuelle-infos-und-erlaesse/fachinformationen---umsatzsteuer/umsatzsteuersenkung-auf-ausgewaehlte-nahrungsmittel.html)).

## The taxable base

### What is taxed (§ 4 and § 16 UStG)

- The base is the consideration net of VAT for each taxable supply (§ 4), plus own use (Eigenverbrauch) of business goods and services. Down payments are taxed when received. Price changes, discounts and bad debts are corrected in the period they happen (§ 16).

### The small business exemption (§ 6 Abs 1 Z 27 and Abs 3 UStG)

Use the [Austrian Ministry of Finance guidance](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/weitere-steuertatbestaende-und-befreiungen/kleinunternehmen.html) and the [EUR 55,000 amendment, Art. 2](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2024_I_144/BGBLA_2024_I_144.html) for 2026. A place of business in Austria alone cannot qualify an enterprise whose economic seat is outside the EU.

- **Austrian economic seat.** The exemption applies automatically from the first supply unless waived. Check that Austrian turnover did not exceed EUR 55,000 in the previous calendar year and has not exceeded it this year, subject to the crossing rule below.
- **Turnover.** Count the full agreed consideration for supplies within Austrian VAT scope, including B2B and consumer sales, intra-EU supplies and equivalent transfers. Do not impute VAT or include purchases, acquisitions or reverse-charge services received. Leave out ancillary sales (Hilfsgeschäfte), including sale of the whole business, and the exempt sales listed in § 6 Abs 1 Z 27 (Z 8 lit d and j, Z 9 lit b and d, Z 10 to 15, Z 17 to 26, Z 28).
- **Crossing the Austrian limit.** Above EUR 55,000 through EUR 60,500 inclusive, the 10% tolerance preserves an existing exemption through year-end if there is no further breach. Above EUR 60,500 the crossing supply and subsequent supplies lose this exemption. In both cases the exemption is unavailable the following calendar year.
- Costs attributable to exempt supplies are generally blocked by § 12(3), subject to its express exceptions. Under current § 11(12), tax wrongly shown by an entrepreneur for a supply to another entrepreneur is owed on the invoice unless corrected; § 11(14) separately covers tax shown without a supply or by a non-entrepreneur. VAT shown wrongly goes in KZ 056 (check on the form) until the invoice is corrected.
- **Domestic waiver.** Opt for ordinary taxation in writing to the tax office by the time the assessment becomes final. File an annual VAT return. The waiver can be withdrawn before finality. For a continuing business, an effective waiver binds for that calendar year and at least the following four. After that period revoke by the end of January for effect from the start of that year. For example, an effective waiver for 2022 binds through 2026. Revocation by the end of January 2027 permits exemption from 2027 only if the other tests are met. Check cessation, ineffective elections and farm flat-rate supplies separately. [BMF UStR 6.3.1–3](https://findok.bmf.gv.at/findok/resources/pdf/e13778e5-c8ce-460d-87cb-fbf73d461300/19969.22.1.pdf#page=346)
- **Economic seat in another EU country.** Apply in the home state. Meet the Austrian test and keep EU-wide turnover at or below EUR 100,000 in both the previous and current calendar years. Start only when the home state communicates the -EX identifier for Austria or confirms Austrian coverage of an existing identifier. The Austrian tolerance does not extend to the EU ceiling. The supply that pushes EU turnover over EUR 100,000 already loses this exemption. For supplies into Austria after losing this exemption, register in Austria unless all Austrian VAT is declared and paid through the applicable OSS. [BMF guidance for EU businesses](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/informationen-fuer-auslaendische-unternehmer/kleinunternehmerbefreiung-fuer-eu-unternehmen.html)
- **Inbound EU waiver.** End Austrian exemption through the home-state portal. The five-calendar-year option runs from a calendar year’s start, normally the next one unless specified otherwise. For current-year effect tell Finanzamt Österreich and account for VAT for the entire year. If EU OSS cannot cover those supplies, register in Austria and report them in advance and annual returns. To resume after the binding period apply in the home state and establish the Austrian confirmation date again.
- **EU SME scheme (Art. 6a Binnenmarkt):** an Austrian small business can be exempt in another member state only after an advance notification through the BMF portal, while its EU-wide turnover stays at or below EUR 100,000 in the previous and current year, and once at least one member state confirms the exemption. It then reports turnover per member state each quarter, within one month of the quarter's end. There is no tolerance on the EUR 100,000; on breach it must report the crossing and the turnover from the start of that quarter within 15 working days. The procedure ends when its statutory conditions cease.

Worked tolerance check (2026). Assume a qualifying Austrian business with no waiver and qualifying prior-year turnover. Supplies of EUR 54,500 through October plus EUR 4,000 in November give EUR 58,500. The ceiling is EUR 55,000 × 1.10 = EUR 60,500. The November supply stays exempt. Any supply taking sales above EUR 60,500 loses this exemption, as do later supplies. The business cannot use this exemption from 1 January 2027 because its 2026 turnover exceeded EUR 55,000.

### Timing basis (§ 17 and § 19 Abs 2 UStG)

- **Accrual basis (Soll):** tax ordinarily arises at the end of the supply month; invoicing only after that month shifts it by one calendar month, except the § 19(1) second-sentence reverse-charge category. Down payments arise at the end of the receipt advance-return period. Cash basis ordinarily follows receipt, but unpaid agreed consideration in the recipient-liability categories follows the supply-month rule and its stated invoicing exception (§ 19(2)).
- **Cash basis (Ist):** § 17 covers the stated freelance-type activities, non-accounting agricultural/business activities and other activities whose relevant total turnover was not above EUR 110,000 in one of the two prior years. The utility/waste branch has a separate invoicing-as-receipt rule. A permitted application can switch covered businesses to Soll; statutory entry/exit, turnover exclusions and no-double/no-omitted-tax transition rules apply. Do not choose the basis solely from a bank statement.
- Foreign currency is converted at the BMF average rate for the period, the latest ECB rate, or the daily rate backed by a bank advice (§ 20 Abs 6).

### Reverse charge (§ 19 UStG)

- **Services and work supplies from a business with no Austrian establishment** to a business customer, or to a public body that is not a business: the customer owes the tax (§ 19 Abs 1 second sentence). Excluded: federal road tolls, the event services in § 3a Abs 11a, and letting of land. The supplier is liable too.
- **Construction (§ 19 Abs 1a):** the customer owes the tax if it was itself commissioned to do the building work, or usually supplies construction services. Labour hire for construction counts.
- **Other cases (§ 19 Abs 1b to 1e):** security ownership, retained title and forced sales of land (KZ 044); scrap, metals, gold, gas and electricity under the § 19 Abs 1d regulations, and, from EUR 5,000 invoiced, video game consoles, laptops and tablet computers (§ 2 Z 1 UStBBKV, BGBl. II Nr. 369/2013) (KZ 032); emission allowances (no minimum) and, from EUR 5,000 invoiced, mobile phones and integrated circuits within the listed CN codes under § 19 Abs 1e (KZ 057, check on the form); gas, electricity, heat and cooling through networks from a supplier with no Austrian establishment, where the customer is VAT-registered in Austria, under § 19 Abs 1c (KZ 057). Refer if the facts are not on the statement.
- **Goods from an EU business:** goods that move to Austria from another member state for the business are normally an intra-EU acquisition, taxed by the buyer (Art. 1 Binnenmarkt). The buyer reports the base in KZ 070 and its rate box and claims the input VAT in KZ 065. Two exceptions: a purchase from a supplier using the small business exemption in its own state is not an ordinary taxable acquisition, and special threshold rules cover buyers making only exempt supplies, flat-rate farmers and bodies that are not businesses.
- Invoices for supplies where the customer owes the tax show the customer's UID and a note that the tax passes to the customer (§ 11 Abs 1a), subject to its applicable invoicing-jurisdiction rules. The EUR 400 simplified invoice cannot be used where the tax passes to the customer under § 19 Abs 1 second sentence or Abs 1c, or for supplies the business makes in another member state ([§ 11 Abs 6](https://www.ris.bka.gv.at/NormDokument.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873&Paragraf=11); [ministry VAT guidelines, pp. 431 and 433](https://findok.bmf.gv.at/findok/resources/pdf/e13778e5-c8ce-460d-87cb-fbf73d461300/19969.22.1.pdf#page=433)).
- **Duty to invoice (§ 11 Abs 1 Z 1):** a business must invoice other businesses, and also private customers for taxable work on property. The invoice must be issued within six months of the supply. Some reverse-charge and intra-EU invoices are due earlier, by the 15th of the month after the supply ([USP](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/rechnung.html)).

### Input VAT (§ 12 UStG)

- Deductible on a qualifying invoice for a domestic supply to the business, with at least 10% business use. A business that treats a mixed-use purchase as only partly for the business must tell the tax office the split in writing by the end of the assessment period (§ 12 Abs 2 Z 1 lit b; [ministry VAT guidelines, p. 508](https://findok.bmf.gv.at/findok/resources/pdf/e13778e5-c8ce-460d-87cb-fbf73d461300/19969.22.1.pdf#page=508)). If the asset is first used in a later year, the ministry's guidelines accept the notice until the end of that later year (same page). The law does not state this extension, so give the notice in the year of purchase where you can. For the covered Ist businesses the additional payment test applies at turnover up to and including EUR 2,000,000; ancillary disposals are excluded from that turnover. It does not apply to § 17(1) second-sentence businesses or where the entire relevant VAT is transferred to the supplier's tax account under BAO § 215(4). A bank debit alone does not prove the invoice, the tax treatment or the business use. Input VAT from the start-up phase, before the first sale, can be claimed in the next return ([USP](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/vorsteuerabzug.html)).
- **Down payments:** input VAT on a payment made before the supply is deductible once the invoice is held and the payment has been made (§ 12 Abs 1 Z 1 lit b).
- **Cars, estate cars and motorcycles:** no input VAT on purchase, lease or running costs, even at full business use (§ 12 Abs 2 Z 2 lit b). Exceptions: driving school cars, demonstration cars, cars held only for resale, cars used at least 80% for commercial passenger transport or rental, vans, pick-ups and minibuses on the [BMF list](https://www.bmf.gv.at/themen/steuern/kraftfahrzeuge/vorsteuerabzugsberechtigte-fahrzeuge.html), and zero-emission cars (§ 12 Abs 2 Z 2a). The EUR 40,000 reasonableness limit, which includes VAT and NoVA, also matters for zero-emission cars ([USP](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/vorsteuerabzug-und-rechnung/ausnahmen-vom-vorsteuerabzug.html)). For a zero-emission car that cost more than EUR 40,000: Check this point with one of our partner accountants.
- **Business meals:** default block. If the client proves the meal serves advertising and the business purpose far outweighs everything else, half is deductible for income tax (§ 20 Abs 1 Z 3 EStG). The cost is then not mainly non-deductible, so § 12 Abs 2 Z 2 lit a does not block the input VAT, and it is deducted in full.
- **Travel services bought in for resale** to travellers (Reisevorleistungen): no input VAT, including any reverse-charge amount on them (§ 23 Abs 8). This block does not cover the business's own travel bills.
- **Change of use of a capital asset** is corrected under § 12 Abs 10 and 11 in KZ 063 (check on the form). If the facts that decided the deduction on a fixed asset change in the four calendar years after the year of first use, the deduction is corrected for each year of change, one fifth of the asset's input VAT a year. For other land (including the specified capitalised costs and major repairs) the period is 19 following calendar years, one twentieth a year. A qualifying later residential WGG § 15c ownership transfer has the separate nine-year/one-tenth branch. Under § 12(13), the paragraph-10 annual adjustment is not made if the amount for that asset/year does not exceed EUR 60. On a sale, the rest of the period is corrected at the latest in the last UVA of that year.
- Unknown VAT status or business share: no deduction until the client answers. Under § 12(14), input entitlement is excluded where the business knew or should have known of the stated VAT-fraud connection, including a preceding or subsequent transaction.

### Exempt supplies

**Ordinary third-country goods exports.** The [Finance Ministry’s export guidance](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/umsaetze-mit-auslandsbezug/ausfuhr-innergemeinschaftliche-lieferung.html) distinguishes goods sent or transported outside the EU by the supplier from those sent or transported by a foreign business buyer. Retain the export evidence and an audit trail linking the transaction to the records. For dispatch, freight documents or qualifying forwarding or customs evidence may establish export. For direct transport, use the customs-confirmed declaration or exit notification unless a specific alternative applies. Personal luggage exports have separate conditions. If the evidence is missing, the sale is taxable. The intra-EU exemption below has its own conditions.

**Tourist purchases in Austria in 2026.** Under the [BMF traveller guidance](https://www.bmf.gv.at/themen/zoll/reise/umsatzsteuerrueckerstattung.html), the invoice total must exceed EUR 75. Check the passport or other border document for residence or habitual abode outside the EU. The traveller must carry the goods out of the EU in personal luggage by the end of the third calendar month after purchase. A freight shipment does not count. For a December 2026 purchase, that deadline is 31 March 2027.

Before refunding VAT, obtain the seller’s form or invoice confirmed by the last customs office before EU exit. Vienna airport’s digital exit confirmation through DEV has the same evidential value as the original. Check that the traveller obtained confirmation. A request alone can fail. Later confirmation is exceptional and generally requires customs clearance evidence from the traveller’s home country.

**2027 threshold on hold.** The [Nationalrat text](https://www.parlament.gv.at/dokument/XXVIII/BNR/239/fnameorig_1794912.html) replaces EUR 75 with EUR 100 for transactions and events after 31 December 2026. The [Nationalrat voted on 9 December](https://www.parlament.gv.at/gegenstand/XXVIII/I/723) and the [Bundesrat raised no objection on 16 December](https://www.parlament.gv.at/dokument/XXVIII/BNR/239/fname_1796495.pdf). Check the promulgated law and the applicable transaction date before using either threshold for 2027. Do not select the threshold from the date the evidence comes back.

- **Exempt with credit:** input VAT on related costs stays deductible. This covers exports to non-EU countries (KZ 011), processing of goods for export (KZ 012), transport services exempt under § 6 Abs 1 Z 3 (KZ 015; [ministry VAT guidelines, p. 219](https://findok.bmf.gv.at/findok/resources/pdf/e13778e5-c8ce-460d-87cb-fbf73d461300/19969.22.1.pdf#page=219)) and intra-EU supplies of goods (KZ 017, and the ZM). Check these four box numbers on the form. Hold the export evidence above. For an intra-EU supply, all of these must be met: the goods reach another member state, the buyer is a business (or a body that is not a business) whose purchase is taxable there, the buyer gave its UID from another member state, the transport is proved in the books, and the ZM was filed or the failure properly justified (Art. 6 and 7 Binnenmarkt). A valid UID alone is not enough, and the exemption is lost where the supplier knew or should have known of VAT fraud. For which transport, shipping or aviation services qualify: Check this point with one of our partner accountants.
- **Exempt without credit:** the [ministry's list](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/steuersaetze-und-steuerbefreiungen-der-umsatzsteuer.html) gives examples, not a full list: insurance, small business sales (KZ 016, check on the form), bank and money transactions such as lending, land sales (KZ 019, check on the form), certain business lettings, services of insurance agents, medical and similar services, education by certain schools, some childminding and foster care, and hospitals, spas, nursing and old people's homes. Sales without a box of their own go in KZ 020, with the item of § 6 Abs 1 that applies. Input VAT on related costs is lost; a business with both kinds of supply apportions (§ 12 Abs 4 to 6). For land sales and some other exemptions the business can opt to tax: it charges 20%, keeps the input VAT and simply reports the sale as taxable, with no separate declaration. Business letting has the extra tenant test below. If exempt sales are material alongside taxable sales, or it is unclear whether a condition of § 6 is met: Check this point with one of our partner accountants.
- **Not taxable in Austria:** a general-rule B2B service to an EU business is taxed where the customer is (§ 3a Abs 6). It goes in neither KZ 000 nor KZ 021, but in the ZM. The Austrian supplier charges no Austrian VAT and shows both VAT numbers and the note that the tax passes to the customer on the invoice (§ 11 Abs 1a).

**Medical services.** Check the purpose of each service. In [PFC Clinic](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?anchor=&uri=ecli%3AECLI%3AEU%3AC%3A2013%3A198), the EU Court distinguished purely cosmetic surgery from care intended to diagnose or treat illness or to protect, maintain or restore health. A clinician’s assessment can help. The patient’s view alone cannot decide the issue. Verify the provider and all other applicable exemption conditions separately. In [RV/7103393/2011](https://findok.bmf.gv.at/findok/resources/pdf/2a583b90-0c16-48f2-9b70-f52344d8a0ee/106639.pdf#page=28), Austria’s tax court denied exemption for reports prepared primarily as evidence for a legal decision. Assess the actual purpose before classifying a report.

**Insurance claims.** Separate the promise of cover from the work of settling a claim. In [Aspiro](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=celex%3A62015CJ0040), a contractor handled claims for an insurer. It had no contract with the insured and did not undertake to cover the risk. The service failed the EU insurance exemption under Article 135(1)(a). It was related to insurance, but the contractor did not perform the essential work of a broker or agent. Check both the provider’s links with insurer and insured (an indirect link can count) and its role in bringing about policies, such as finding and introducing prospective customers. Aspiro met only the first test.

**Payment instructions.** For Article 135(1)(d), identify who actually moves the funds and changes the parties’ legal and financial positions. Check whether the service forms a distinct whole that performs the essential transfer functions and identify the limits of the supplier’s responsibility. In [DPAS](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A62017CJ0005), the company asked banks to collect a patient’s direct debit and send the balance after its fee to the dentist and insurer. The banks executed the transfers. The company’s instructions were necessary but did not qualify for the EU payment or transfer exemption. The Court left the separate debt collection question unanswered.

Both decisions address specific EU exemptions. Verify the actual contract, the Austrian exemption conditions, input VAT and the return box separately before filing.

**Commercial letting.** For an otherwise exempt lease, the [ministry’s option rules](https://www.bmf.gv.at/themen/steuern/fuer-unternehmen/umsatzsteuer/informationen/option-zur-steuerpflicht-bei-vermietung-und-verpachtung-von-grundstuecken-sowie-bei-leistungen-von-wohnungseigentumsgemeinschaften.html) require evidence of at least 95% tenant use for transactions that do not exclude input deduction. Test each physically separate, independent part capable of separate condominium ownership. For a purchased building, this restriction applies when actual use starts from 1 September 2012, regardless of signing date. For a building the landlord constructed, also check whether actual construction under a permit began before that date. Earlier construction falls outside this restriction. Verify changes of party and the applicable transition before opting.

**Residential letting.** Check exemptions before applying 10%. For post-2025 transactions, [BGBl. I 98/2025, Article 2](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_98/BGBLA_2025_I_98.html) ([enacted text, p. 2](https://www.parlament.gv.at/dokument/XXVIII/BNR/97/fname_1729332.pdf#page=2)) keeps qualifying high-value residential property exempt and bars opting into tax. The landlord must also have acquired or constructed it after 31 December 2025 under the statutory timing test, including qualifying capitalised work and major repairs. Apply § 12(1) by analogy for timing. Count acquisition or construction costs, capitalised expenses and major repairs including ancillary buildings over five years from acquisition or construction start. The threshold is strictly above EUR 2 million, tested per rental unit for typical multi-unit residential properties. Exclude construction costs to repair natural-disaster damage.

### Kennzahl map of the 2026 U 30

This map covers periods from July or Q3 2026, when the two 4.9% boxes were added. The ministry's [data structure for the U 30](https://www.bmf.gv.at/dam/jcr:3f623d28-613a-4bdd-90b7-9a62d452ff23/BMF_ERKLAERUNGS_UEBERMITTLUNG_U30_07_2026.2026-04-24-08-06-03.xml) contains every box number below except KZ 095, which is the result of the form. The last column shows how far the meaning of each box is confirmed:

- **Ministry:** a ministry document read in December 2026 states the meaning.
- **Check on the form:** the meaning comes from our reading of the 2026 U 30 on 26 October 2026. The form could not be opened again in December. Match the wording on the U 30 or in FinanzOnline before entering an amount. If it does not match: Check this point with one of our partner accountants.

**January–June and Q1–Q2 2026.** The [earlier electronic checks](https://www.bmf.gv.at/dam/jcr%3A61659322-96da-4788-863f-35ebf0213024/BMF_Pruefungen_UVA_ab_01_2022.2021-09-28-13-27-35.pdf) require 000 and pair 065 and 071 with 070 when used. Neither 009 nor 010 is valid after December or Q4 2021. Do not put July’s 124 or 125 in an earlier return. Otherwise use the map below and match each label on the form for that period.

**Electronic checks from July or Q3 2026.** The [BMF data structure](https://www.bmf.gv.at/dam/jcr%3A52749d8a-c16f-4a4f-9fb2-2a8d6441fdb4/BMF_Allgemeines_UVA_07_2026.2026-04-24-08-05-18.pdf) identifies U30 and introduces 4.9% fields KZ 124 for supplies and KZ 125 for intra-EU acquisitions. Never use these fields for earlier periods. The [BMF validation rules, pp. 1–2](https://www.bmf.gv.at/dam/jcr%3A4180aed7-d33e-4949-b0ca-5999aaa185c6/BMF_Pruefungen_UVA_ab_07_2026.2026-04-24-08-06-47.pdf) require the following checks before transmission.

- Enter KZ 000, even when zero. Exempt amounts in 011, 012, 015, 016, 017, 018, 019 and 020 together cannot exceed 000 + 001 − 021. Subtract their total from that amount. The result must equal the sum of 006, 007, 022, 029, 037, 052 and 124.
- Report KZ 020 together with the VST explanation identifying the applicable item of § 6(1). Neither field may stand alone.
- KZ 065 or 071 requires 070. Check that 071 does not exceed 070 and that 008 + 072 + 073 + 088 + 125 equals 070 − 071.
- For each input claim check the corresponding liability. KZ 066 requires 057, 082 requires 048, 087 requires 044 and 089 requires 032. Each claim is capped at its paired liability. Check the deduction conditions separately.
- For [FinanzOnline data transmissions](https://www.bmf.gv.at/services/finanzonline/informationen-fuer-softwarehersteller/datenstromuebermittlung.html), a successful format check only confirms dispatch. Check the processing report in messages for acceptance of each record. Correct and resubmit rejected records. Test transmissions do not count as filing.

| KZ | Meaning on the form | Confirmed by |
|---|---|---|
| 000 | Total base of supplies and services, incl. down payments, net of VAT | Ministry |
| 001 | Plus own use (Eigenverbrauch) | Check on the form |
| 021 | Minus sales where the tax passed to the customer | Ministry |
| 011, 012, 015, 017, 018 | Exempt with credit: exports, processing for export, shipping, aviation and transport exempt under § 6 Abs 1 Z 3, intra-EU supplies, new vehicles to buyers without a UID | Ministry confirms these are exempt sales; check on the form which is which |
| 019, 016 | Exempt without credit: land, small business | Ministry confirms these are exempt sales; check on the form which is which |
| 020 | Other sales exempt without credit; needs the item of § 6 Abs 1 | Ministry |
| 022 | Base at 20% | Ministry |
| 124 | Base at 4.9% | Ministry |
| 029 | Base at 10% | Ministry |
| 006 | Base at 13% | Ministry confirms a taxable sales box; check the rate on the form |
| 037 | Base at 19% (Jungholz and Mittelberg) | Ministry confirms a taxable sales box; check the rate on the form |
| 052, 007 | Flat-rate farming additional tax (out of scope) | Ministry confirms a taxable sales box; check the rate on the form |
| 056 | Tax owed on VAT shown wrongly (§ 11 Abs 12 and 14) | Check on the form |
| 057 | Tax owed as recipient (§ 19 Abs 1 second sentence and 1c: ministry; 1e: check on the form) | Ministry |
| 048 | Tax owed as recipient of construction (§ 19 Abs 1a) | Ministry |
| 044 | Tax owed under § 19 Abs 1b | Ministry |
| 032 | Tax owed under § 19 Abs 1d | Ministry |
| 070, 071 | Intra-EU acquisitions: total base, of which exempt | Ministry |
| 125 | Acquisitions at 4.9% | Ministry |
| 072, 073, 008, 088 | Acquisitions at 20%, 10%, 13%, 19% | Ministry confirms a taxable acquisition box; check the rate on the form |
| 076, 077 | Acquisitions not taxed here (Art. 3 Abs 8) | Check on the form |
| 060 | Total input VAT, without the boxes below | Check on the form |
| 061, 083 | Import VAT paid, import VAT booked on the tax account | Check on the form |
| 065 | Input VAT on intra-EU acquisitions | Ministry |
| 066, 082, 087, 089 | Input VAT on the tax in KZ 057, 048, 044, 032 | Ministry |
| 064 | Input VAT on new vehicles from occasional suppliers | Check on the form |
| 062 | Of which not deductible | Check on the form |
| 063 | Correction under § 12 Abs 10 and 11 | Check on the form |
| 067 | Correction of input VAT under § 16 | Ministry |
| 090 | Other corrections, including output VAT | Ministry |
| 095 | Payment due (Zahllast) or refund (Überschuss) | Check on the form |

How the boxes work:
- Rate boxes take the base; the form computes the tax. KZ 057, 048, 044 and 032 take the tax itself; its input VAT goes in KZ 066, 082, 087 and 089, so the net is zero with full deduction.
- Recognise price adjustments, including discounts and bad debts, in the period of change (§ 16). Under the [ministry’s adjustment instructions](https://www.bmf.gv.at/dam/jcr%3Aca70136e-2995-41e6-8936-ca23e7582b01/Entgeltsaenderungen_in_der_Umsatzsteuervoranmeldung.pdf), first net the changes in 000 and the corresponding sales boxes. If a base would be negative, enter zero there. Enter the **tax adjustment** in 067 for input VAT or 090 for output VAT. For example, EUR 10,000 of sales at 10% less EUR 15,000 of corrections leaves a negative EUR 5,000 base. Enter zero in 029 and minus EUR 500 in 090. The same method applies on paper and electronically.
- KZ 021 holds sales already in KZ 000 where the customer owes the tax, such as construction subcontracts.

### Bank-statement patterns

Use the pattern to sort the statement, then confirm with the invoice. Claim input VAT only where an invoice to the business shows Austrian VAT separately, or where the business itself owes the tax. A bank name or payee never proves a rate, an exemption or a deduction by itself. KZ 060 in this table is marked "check on the form" in the map above.

| Pattern | Treatment |
|---|---|
| Bank fees and interest (ERSTE, RAIFFEISEN, BAWAG, BANK AUSTRIA, HYPO, REVOLUT, WISE); ZINSEN, KREDIT, TILGUNG | Exclude: bank and money transactions are exempt, and loan repayments are not a purchase. If a bill for a separate service shows Austrian VAT, treat it like any other domestic invoice |
| FINANZAMT, GEMEINDE, FIRMENBUCH, SVS, ÖGK, WKO, GEHALT, LOHN, insurers (UNIQA, GENERALI, ALLIANZ) | Exclude: no input VAT. A municipal bill, such as waste or water, can show VAT; then use the invoice |
| Energy and telecoms (WIEN ENERGIE, EVN, KELAG, A1, MAGENTA, DREI) | 20%, KZ 060 |
| ÖSTERREICHISCHE POST letters / parcels and couriers (DHL, DPD, GLS) | Couriers, shipments within Austria: 20%, KZ 060. Austrian Post: go by the invoice. No VAT shown, nothing to claim |
| ÖBB, WESTBAHN, WIENER LINIEN, taxi, Uber | Rate from the invoice. International flights: exclude |
| ASFINAG, fuel (OMV, BP, SHELL, AVIA, ENI, JET) | Blocked for a car; ask about the vehicle |
| Supermarkets (SPAR, BILLA, HOFER, LIDL, PENNY) and restaurants | Block unless hospitality or a documented advertising meal |
| STEUERBERATER, RECHTSANWALT, NOTAR | 20%, KZ 060 |
| Foreign software and ads (Google, Microsoft, Meta, Adobe from Ireland; Notion, OpenAI, Anthropic, GitHub from outside the EU) | Reverse charge at 20%: tax in KZ 057, input VAT in KZ 066, if the seller has no Austrian establishment involved in the service. If the invoice shows Austrian VAT, find out which entity supplied it: from an Austrian entity it is a domestic purchase (KZ 060); from a foreign one ask for a corrected invoice before claiming. Unknown entity: ask |
| Stripe or PayPal fees | Go by the invoice. A payment fee can be an exempt financial service, but a service that only passes on payment instructions is not (see DPAS above). If the invoice says the customer owes the VAT, use KZ 057 and KZ 066 |
| BÜROMIETE / WOHNUNGSMIETE | 20% only if the landlord opted to tax / 10% if VAT is charged |
| UMBUCHUNG, PRIVATEINLAGE, BEHEBUNG | Exclude; ask about cash |

When the client cannot answer: for a sale whose rate is unclear, work with 20%, the normal rate. For goods sold to an EU customer who has not given a UID from another member state, charge Austrian VAT, because the sale is not exempt. For a service under the general rule, charge Austrian VAT if nothing shows that the customer is a business ([§ 3a Abs 7](https://www.ris.bka.gv.at/NormDokument.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873&Paragraf=3a); [ministry VAT guidelines, p. 144](https://findok.bmf.gv.at/findok/resources/pdf/e13778e5-c8ce-460d-87cb-fbf73d461300/19969.22.1.pdf#page=144)). Goods sent to private customers in other member states follow the distance sales rule below. If the supplier's country is unknown, do not guess: mark the line as open and ask for the invoice. A foreign hotel bill's foreign VAT is not deducted in the Austrian UVA. An eligible Austrian business applies electronically for VAT recovery in another EU member state under § 21(11), by 30 September of the following year, if that state's conditions are met. For VAT paid outside the EU: Check this point with one of our partner accountants.

## Deadlines and filing

- **UVA and payment:** by the 15th of the second month after the period (§ 21 Abs 1). Quarterly: 15 May, 15 August, 15 November, 15 February. A due date on a Saturday, Sunday, public holiday, Good Friday or 24 December moves to the next working day (§ 108 Abs 3 BAO; 15 August 2026 is a Saturday and a holiday, 15 November 2026 is a Sunday) ([BMF deadlines page](https://www.bmf.gv.at/themen/steuern/fristen-verfahren/fristen-faelligkeiten.html)).
- **Period:** monthly if prior-year turnover exceeded EUR 100,000, otherwise quarterly. A quarterly filer can choose monthly for the whole year by filing the January UVA on time (§ 21 Abs 2).
- **Bank transfers.** A transfer to the tax office must be ordered by electronic banking when that is reasonable for the payer. This already applies in 2026 ([BAO § 211 Abs 3](https://www.ris.bka.gv.at/NormDokument.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10003940&Paragraf=211), [Parliament, comparison p. 117, current text](https://www.parlament.gv.at/dokument/XXVIII/I/294/imfname_1722509.pdf#page=117)). From 1 January 2027 the law defines reasonable: the payer has internet access and already uses the bank's electronic system for taxes or other payments. The payer must then use the bank's Finanzamtszahlung function if offered, or the eps procedure in FinanzOnline. Check the payment method separately from filing and allow time for credit. [BGBl. I 97/2025, Article 13, items 20 and 30](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_97/BGBLA_2025_I_97.html) ([enacted text, pp. 38–39](https://www.parlament.gv.at/dokument/XXVIII/BNR/95/fname_1729328.pdf#page=38)) applies to transfer orders placed from that date, including a payment for Q4 2026.
- **No UVA filing** if prior-year turnover did not exceed EUR 55,000 and the payment is made in full on time, or there is none. The business still prepares a statement of the bases on the official form and keeps it with its records, unless the period shows neither a payment nor a refund (§ 21 Abs 1 and the UVA regulation). A refund is claimed only by filing. The business also files when it pays late or short, or when lawfully required by the tax office (UVA regulation § 2). The EUR 55,000 prior-year test excludes the specified § 6(1) Z 7–28 exempt turnover; it is not simply every gross receipt.
- **Through 31 December 2026**, file electronically through FinanzOnline where required. For a self-filer the electronic obligation under § 2 FinanzOnline-Erklärungsverordnung depends on both internet access and a UVA duty arising from the turnover limit; the representative branch tests the representative's own internet/UVA conditions. Do not describe every low-turnover filer or every representative as categorically obliged to use the same channel. Keep a copy of every UVA.
- **Electronic filing from 1 January 2027.** Apply [FinanzOnline-Verordnung 2027](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_II_274/BGBLA_2026_II_274.html) ([ministry copy of the regulation, pp. 6–10 and 15](https://www.bmf.gv.at/dam/jcr:d9b949db-5e14-4d57-8408-219f2b2ffe51/Text_FOnV_2027.2026-11-04-14-39-28.pdf#page=6)) §§ 12–17 and 28 to submissions from that date, including 2026 returns filed in 2027. For electronic submissions of the listed VAT returns and recapitulative statements use the designated FinanzOnline function unless a specific rule provides otherwise. The former turnover test no longer determines technical feasibility. Where the tax law permits a technical exception, § 17 recognises no internet connection or an active § 11 block for the persons in § 2(1) items 1–4 or their representatives. Authorities, representatives under § 2(2) and the submissions in § 14(3)–(5) cannot use this exception. A paper deadline alone gives no right to file on paper. From 1 January 2027, where electronic filing is mandatory, filing again on paper or outside the designated FinanzOnline function after a written warning can bring a penalty of up to EUR 700 ([BAO § 112a(2), enacted text, pp. 37–38](https://www.parlament.gv.at/dokument/XXVIII/BNR/95/fname_1729328.pdf#page=37); [FinanzOnline-Verordnung 2027 § 16, p. 10](https://www.bmf.gv.at/dam/jcr:d9b949db-5e14-4d57-8408-219f2b2ffe51/Text_FOnV_2027.2026-11-04-14-39-28.pdf#page=10)). A draft amendment to this regulation was in consultation until 16 November 2026. Its adoption is not yet confirmed: on 24 December 2026 the [ministry's consultation page](https://www.bmf.gv.at/rechtsnews/steuern-rechtsnews/in-begutachtung.html) still listed the draft and its [list of new regulations](https://www.bmf.gv.at/rechtsnews/steuern-rechtsnews/neue-verordnungen.html) did not show an amendment. Check for a final version before filing in 2027.
- **Correcting a UVA:** a corrected UVA filed by the due date counts as the UVA itself (§ 21 Abs 1). A later correction may require an assessment/correction route and, where relevant, a properly made self-disclosure; a revised return alone does not establish criminal-law immunity. Check this point with one of our partner accountants.
- **ZM (form U 13, through FinanzOnline):** by the end of the month after each calendar month, or after each quarter for quarterly UVA filers (Art. 21 Abs 3 Binnenmarkt). It covers intra-EU supplies of goods, transfers under call-off stock, and general-rule B2B services where the customer owes the tax. A wrong ZM must be corrected within one month of discovery.
- **Annual U 1:** 30 April of the next year on paper, 30 June through FinanzOnline (§ 134 Abs 1 BAO; [USP filing page](https://www.usp.gv.at/themen/steuern-finanzen/steuerliche-rechte-und-pflichten/weitere-informationen-zu-steuerlichen-rechten-und-pflichten-als-unternehmen/einreichen-von-steuererklaerungen.html)). The ordinary electronic deadline for the 2026 return is 30 June 2027. Having a tax adviser does not extend it by itself. An adviser who files under the quota system can file up to 31 March of the second following year, so 31 March 2028 for 2026, unless the tax office calls the return in earlier. The tax office can extend that date to 30 June for all returns still open under the quota (§ 134a BAO; [enacted text, p. 36](https://www.parlament.gv.at/dokument/XXVII/BNR/779/fname_1575381.pdf#page=36)). The tax office can extend a deadline in a single case on a reasoned request (§ 134 Abs 2 BAO). A small business with turnover up to EUR 55,000 and no tax to pay files no annual return (§ 21 Abs 6). An additional amount from the assessment does not get a new due date (§ 21 Abs 5).
- **2025 annual U 1, historical filing:** the ordinary online date was 30 June 2026. Without the quota system or an individual extension, an unfiled return is now overdue.

## Penalties and interest

- **Late payment (§ 217 BAO):** 2% of the unpaid amount. A surcharge below EUR 50 is not set (§ 217 Abs 10). A further 1% if still unpaid three months after it became enforceable, and another 1% three months later. No first surcharge if the delay is at most five days (Saturdays, Sundays, public holidays, Good Friday and 24 December not counted) and the taxes on the same combined tax-account ledger were paid on time in the previous six months (§ 217 Abs 5). Bank transfer is ordinarily paid when credited; § 211(2)'s three eligible-day grace may apply, and the five-day test then starts after that grace. Suspension and a no-gross-fault request can also affect the surcharge. The under-EUR-50 rule has an aggregation condition for specified assessed same-kind tax shortfalls.
- **Late filing (§ 135 BAO):** up to 10% of the self-computed tax, if the delay is not excusable. Not set below EUR 50.
- **VAT interest (§ 205c BAO; [enacted text, pp. 24–25](https://www.parlament.gv.at/dokument/XXVII/BNR/586/fname_1460131.pdf#page=24)):** 2 percentage points a year above the applicable time-varying base rate; the OeNB base rate is 2.03% from 16 September 2026, giving 4.03% for that rate period. On a refund claimed in a UVA it runs from the 91st day after the UVA arrives. On additional tax from a UVA filed late, or from an assessment that corrects a UVA, it runs from the 91st day after the UVA due date. On additional tax from the annual return it runs from 1 October of the following year. Not set below EUR 50. Use the rate in force for each day. If an assessment is changed later, or the tax office refuses interest because questions were not answered in time, other rules apply. Check this point with one of our partner accountants.
- **Late ZM:** surcharge up to 1% of the reportable amounts, at most EUR 2,200 (Art. 21 Abs 9 Binnenmarkt). Under BAO § 111's 2026 version, a single coercive penalty can be up to EUR 5,000, following the required demand, warning and reasonable period, with the urgent-case exception to writing ([§ 111 as quoted by the Bundesfinanzgericht, p. 9](https://findok.bmf.gv.at/findok/resources/pdf/324eefff-9ac0-45df-a277-823bd28e0a76/136302.1.1.pdf#page=9)). From 1 January 2027 [Article 13, items 16 and 30](https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_97/BGBLA_2025_I_97.html) ([enacted text, pp. 37 and 39](https://www.parlament.gv.at/dokument/XXVIII/BNR/95/fname_1729328.pdf#page=37)) deletes the sentence in § 111(1) expressly covering mandatory electronic submissions. This amendment leaves the demand procedure and the individual cap in § 111(2)–(3) unchanged. Check whether the particular order is enforceable under the general rule before applying a penalty. The ministry's [U 13a instructions](https://formulare.bmf.gv.at/service/formulare/inter-steuern/pdfd/9999/u13a.pdf) also cover both sanctions.
- **Interest on assessed differences (Anspruchszinsen, § 205 BAO)** applies only to income tax and corporate income tax, not to VAT.
- **Self-disclosure (§ 29 FinStrG):** requires disclosure to the competent authority, prompt full material circumstances and effective payment of the relevant debt within the statutory month. For self-assessed tax the month starts with disclosure; otherwise it starts with the assessment/liability notice, with the stated authorised-relief limit. Persecution acts, known discovery, specified intentional offences not disclosed at the start of an audit and repeat disclosures can exclude immunity; it protects only the named persons. A disclosure connected with an announced audit involving intentional/grossly negligent offences additionally requires the assessed 5% charge, or 15% above EUR 33,000, 20% above EUR 100,000 and 30% above EUR 250,000. See the [ministry page on self-disclosure](https://www.bmf.gv.at/themen/steuern/finanzstrafverfahren/schlechtes-gewissen-selbstanzeige.html) and the enacted text of [§ 29(3) lit. d and (6)](https://www.parlament.gv.at/dokument/XXV/BNR/57/fname_357855.pdf#page=1) and [§ 29(2) as enacted in 2010 (the start of the month for assessed tax was changed later)](https://www.parlament.gv.at/dokument/XXIV/BNR/314/fname_200121.pdf#page=3). Check this point with one of our partner accountants.
- **Shortfall surcharge (§ 30a FinStrG):** for qualifying audit shortfalls with suspected tax offences, the authority may assess 10% of the total (15% if above EUR 50,000), within EUR 33,000 per year/period and EUR 100,000 overall. Agreement/application within 14 days and an effective appeal waiver are required. Full effective payment ordinarily takes one month; the underlying tax may receive authorised relief up to six months, but the increase itself cannot be deferred. Combined audits are aggregated; pending criminal proceedings, an existing self-disclosure, deterrence needs and specified customs/mineral-oil matters exclude the route. See the [ministry page on the surcharge](https://www.bmf.gv.at/themen/steuern/finanzstrafverfahren/ein-fehler-passiert.html) and the enacted text of [§ 30a(1) and (1a), pp. 2–3](https://www.parlament.gv.at/dokument/XXVIII/BNR/97/fname_1729332.pdf#page=2), [§ 30a(1) and (5), p. 1](https://www.parlament.gv.at/dokument/XXVII/BNR/990/fname_1642078.pdf#page=1) and [§ 30a(2) and (6), p. 4](https://www.parlament.gv.at/dokument/XXIV/BNR/314/fname_200121.pdf#page=4), and [§ 30a(5) in full in Parliament's comparison, p. 1](https://www.parlament.gv.at/dokument/XXVII/I/2598/imfname_1634074.pdf#page=1). Check this point with one of our partner accountants.

## Cross-border points

- **Imported goods and DDP.** Under [UStG § 3(8)–(9)](https://www.ris.bka.gv.at/NormDokument.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873&Paragraf=3), an ordinary movable supply starts with the place where transport or dispatch begins. For goods sent from outside the EU into a member state to the customer or a third party on the customer's instructions, treat the supply as made in the country of import if the supplier or its agent owes the import VAT. Check the customs record and who legally owes that tax. A DDP term alone cannot establish the debtor. Separate import distance sales, platforms and chain transactions for review before using this rule.
- **Place of supply first, then the rate.** A B2B service is taxed where the customer is (§ 3a Abs 6). Special rules (land, events, passenger transport) are not in the ZM; check where they are taxed.
- **Foreign suppliers without an Austrian establishment:** the Austrian business customer reverse-charges (KZ 057 and 066).
- **Non-resident businesses** with taxable Austrian sales register with the tax office and file UVAs and the U 1 like an Austrian business. No registration is needed where every Austrian supply is reverse-charged to the customer or declared through the one-stop shop in another member state ([USP](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/informationen-fuer-auslaendische-unternehmer/veranlagungsverfahren.html)). A business with no residence, seat or establishment in the EU that makes taxable Austrian sales must appoint a fiscal representative. This does not apply if its only taxable Austrian sales are ones for which the customer is liable under § 27 Abs 4, or if its home country has a suitable mutual assistance agreement with Austria, which the Finance Minister confirms by regulation. The duty also covers a non-EU business that makes intra-EU supplies or intra-EU acquisitions in Austria, even with no taxable Austrian sales, and one that registers for the EU one-stop shop in Austria, which also needs an Austrian registration and UID (Art. 25a and Art. 27 Abs 4 Binnenmarkt; [ministry VAT guidelines, pp. 772–773](https://findok.bmf.gv.at/findok/resources/pdf/e13778e5-c8ce-460d-87cb-fbf73d461300/19969.22.1.pdf#page=772) and p. 888). No representative is needed for sales where the tax passes to the customer under § 19 Abs 1 (same guidelines, p. 772). A non-EU seller whose sales of goods into Austria are declared through the EU one-stop shop in another member state still needs a fiscal representative in Austria, unless the agreement exception above applies or that other member state itself requires a tax representative and the seller has one who meets its rules ([§ 27 Abs 9, enacted text, p. 10](https://www.parlament.gv.at/dokument/XXVII/BNR/586/fname_1460131.pdf#page=10); [ministry VAT guidelines, p. 773](https://findok.bmf.gv.at/findok/resources/pdf/e13778e5-c8ce-460d-87cb-fbf73d461300/19969.22.1.pdf#page=773)). An EU business may appoint one ([§ 27 Abs 7](https://www.ris.bka.gv.at/NormDokument.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873&Paragraf=27); [ministry VAT guidelines, p. 772](https://findok.bmf.gv.at/findok/resources/pdf/e13778e5-c8ce-460d-87cb-fbf73d461300/19969.22.1.pdf#page=772); [USP](https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/informationen-fuer-auslaendische-unternehmer/innergemeinschaftlicher-versandhandel-nach-oesterreich.html)). Those who only owe reverse-charge tax with full deduction are assessed only on written request (§ 21 Abs 4). To find out whether a country's agreement is suitable: Check this point with one of our partner accountants.
- **Refunds:** a foreign business without Austrian sales reclaims Austrian VAT through the refund procedure (§ 21 Abs 9), if it meets the conditions. An Austrian business reclaims VAT from another member state electronically through FinanzOnline (§ 21 Abs 11).
- **B2C distance sales and e-services** to other member states above the EU-wide threshold go through OSS: refer.
- **EU SME scheme:** see the base section; the EUR 100,000 EU-wide limit has no tolerance.

## Worked examples

KZ 060 and KZ 095 in these examples are marked "check on the form" in the map above.

### Example 1: IT consultant, monthly UVA for September 2026

An IT consultancy in Vienna on normal taxation, monthly filer (2025 turnover EUR 400,000). September 2026: Austrian sales EUR 30,000 net at 20%; consulting for a German business EUR 12,000 (taxed in Germany, ZM only); a US software subscription of EUR 1,000 (reverse charge); domestic input VAT of EUR 2,400 on proper invoices.

- KZ 022: base 30,000, tax 6,000.
- KZ 057: 1,000 x 20% = 200; the same 200 in KZ 066.
- KZ 060: 2,400.
- KZ 095: 6,000 + 200 - 200 - 2,400 = 3,600, due 15 November 2026. 15 November is a Sunday, so it moves to Monday 16 November.
- ZM for September: 12,000 to the German UID. Due 31 October 2026, a Saturday, and 1 November is a Sunday and a holiday, so it moves to Monday 2 November 2026 (§ 108 Abs 3 BAO).

```oa-check
name: Vienna IT consultancy, September 2026 UVA with reverse charge and ZM
inputs:
  domestic_sales: 30000
  eu_b2b_service: 12000
  us_software: 1000
  input_vat_domestic: 2400
steps:
  - output_vat: domestic_sales * 20 / 100
  - kz057: us_software * 20 / 100
  - kz066: kz057
  - kz095: output_vat + kz057 - kz066 - input_vat_domestic
  - zm_amount: eu_b2b_service
expected:
  output_vat: 6000
  kz057: 200
  kz066: 200
  kz095: 3600
  zm_amount: 12000
```

### Example 2: grocer, Q3 2026 with the new 4.9% rate, paid late

A grocer in Graz, quarterly filer. Q3 2026 (July to September), the first quarter of the new rate: Anlage 3 basic foods EUR 60,000 net at 4.9%; other food EUR 30,000 at 10%; household goods EUR 15,000 at 20%; input VAT EUR 4,500. The payment due 16 November 2026 (15 November is a Sunday) is made on 10 December 2026, more than five days late, so the first 2% surcharge applies.

- KZ 124: 60,000 x 4.9% = 2,940. KZ 029: 30,000 x 10% = 3,000. KZ 022: 15,000 x 20% = 3,000.
- Output VAT 8,940, less input VAT 4,500: KZ 095 is 4,440.
- Surcharge: 4,440 x 2% = 88.80. It is at least EUR 50, so it is set, unless the business obtains relief under § 217 BAO.

```oa-check
name: Graz grocer, Q3 2026 UVA at 4.9%, 10% and 20%, paid late
inputs:
  food_anlage3: 60000
  food_other: 30000
  standard_goods: 15000
  input_vat: 4500
steps:
  - vat_49: food_anlage3 * 49 / 1000
  - vat_10: food_other * 10 / 100
  - vat_20: standard_goods * 20 / 100
  - output_vat: vat_49 + vat_10 + vat_20
  - kz095: output_vat - input_vat
  - surcharge: round(kz095 * 2 / 100, 2)
expected:
  vat_49: 2940
  vat_10: 3000
  vat_20: 3000
  output_vat: 8940
  kz095: 4440
  surcharge: 88.80
```

### Example 3: Quarterly filer, Q3 2026, with the new food rate and a reverse charge

A grocery and catering business in Graz had 2025 turnover of EUR 80,000, so it files quarterly UVAs. For July to September 2026 its net sales are: EUR 18,000 of catering (food served at customers' events), EUR 4,000 of wine and beer served at those events, EUR 8,000 of non-food goods, EUR 8,000 of listed basic foods sold over the counter (all after 30 June 2026), and EUR 5,000 of other food sold over the counter. Assume the event service meets the off-premises catering test. The 4.9% goods rate does not cover that service. Assume all served food falls within Anlage 1 and the business is an ordinary caterer serving purchased wine and beer. The food service is then taxed at 10% and those drinks at 20%. The remaining food and non-food classifications are inputs to this illustration. The example uses: EUR 12,000 at 20% (drinks 4,000 and non-food 8,000), EUR 8,000 at 4.9%, and EUR 23,000 at 10% (catering 18,000 and other food 5,000). It bought online advertising for EUR 1,000 net from an Irish company, which is reverse-charged at 20%. Domestic input VAT on proper invoices is EUR 4,200.

Output VAT is 2,400 + 392 + 2,300 = EUR 5,092. The reverse charge adds EUR 200 output and EUR 200 input, so output VAT is EUR 5,292. Input VAT is 4,200 + 200 = EUR 4,400. The UVA shows a payment of EUR 892. The due date, 15 November 2026, is a Sunday, so the UVA and payment are due Monday 16 November 2026 (§ 108 Abs 3 BAO). If the business pays three weeks late and the five-day grace does not apply, the first late-payment surcharge is 2% of EUR 892, EUR 17.84. It is below EUR 50, so it is normally not set (§ 217 Abs 10 BAO).

```oa-check
name: Austria quarterly UVA Q3 2026 with 4.9% food rate and reverse charge
inputs:
  sales_drinks_20: 4000
  sales_nonfood_20: 8000
  sales_food: 8000
  sales_catering_10: 18000
  sales_other_food_10: 5000
  rc_service: 1000
  domestic_input_vat: 4200
steps:
  - sales_20: sales_drinks_20 + sales_nonfood_20
  - sales_10: sales_catering_10 + sales_other_food_10
  - out_20: sales_20 * 0.20
  - out_food: sales_food * 0.049
  - out_10: sales_10 * 0.10
  - rc_vat: rc_service * 0.20
  - output_total: out_20 + out_food + out_10 + rc_vat
  - input_total: domestic_input_vat + rc_vat
  - payable: output_total - input_total
  - first_surcharge: payable * 0.02
expected:
  sales_20: 12000
  sales_10: 23000
  out_20: 2400
  out_food: 392
  out_10: 2300
  output_total: 5292
  input_total: 4400
  payable: 892
  first_surcharge: 17.84
```

### Example 4: Small business crosses the limit, inside and then outside the tolerance

A sole trader with an economic seat in Vienna had 2025 turnover of EUR 48,000 and starts 2026 exempt with no waiver. Sales to 31 October 2026 are EUR 54,500. A EUR 4,000 job on 12 November takes the year to EUR 58,500. That is over EUR 55,000 but within the 10% tolerance (EUR 60,500), so the November job stays exempt and the exemption could run to 31 December; from 1 January 2027 the small business exemption is unavailable because 2026 exceeded the limit.

On 14 December a further EUR 3,000 sale takes the year to EUR 61,500, above the tolerance by EUR 1,000. The exemption ends from that point (§ 6 Abs 1 Z 27 UStG), so the entire sale loses that exemption. This sale is a service taxed at the normal 20% rate, and the business has no other input VAT or VAT due. Count the agreed EUR 3,000 for the threshold test without deducting hypothetical VAT. The trader billed EUR 3,000 without showing VAT. Assume the agreed price is fixed and no additional VAT can be collected. The VAT included in that price is EUR 3,000 × 20 / 120 = EUR 500. Classify each later sale separately. Its 2025 turnover did not exceed EUR 100,000, so assuming no monthly election its period is the quarter, and the EUR 500 is due by 15 February 2027 (a Monday). Because 2025 turnover did not exceed EUR 55,000, absent a tax-office filing requirement it may omit the UVA if it pays in full by then (UVA-Verordnung § 1); it files one if it pays late or short.

```oa-check
name: Austria small business limit, tolerance and crossing sale (2026)
inputs:
  sales_to_october: 54500
  november_job: 4000
  december_sale: 3000
  limit: 55000
  tolerance_pct: 10
steps:
  - tolerance_ceiling: limit + pct(limit, tolerance_pct)
  - after_november: sales_to_october + november_job
  - november_headroom: tolerance_ceiling - after_november
  - after_december: after_november + december_sale
  - excess_over_ceiling: after_december - tolerance_ceiling
  - vat_in_december_sale: december_sale * 20 / 120
expected:
  tolerance_ceiling: 60500
  after_november: 58500
  november_headroom: 2000
  after_december: 61500
  excess_over_ceiling: 1000
  vat_in_december_sale: 500
```

## Ask the client first

- Are you on normal taxation or the small business exemption? If you waived it, from which year? What was your turnover in 2025 and so far in 2026?
- Monthly or quarterly UVA, and are you on the cash or accrual basis?
- For each foreign supplier: which legal entity invoiced you, and does the invoice show Austrian VAT? For each EU customer: do you hold its valid UID?
- Any Anlage 3 basic foods sold since 1 July 2026, or restaurant and catering sales?
- For each vehicle: ordinary car, zero-emission car or a van on the BMF list?
- Any construction bought or sold, exempt sales, property, or an earlier UVA that was wrong or late?
- Does a tax adviser file for you? It changes the annual deadline.

## Sources

| Source | URL | Read on |
|---|---|---|
| Nationalrat, enacted text of BGBl. I 37/2026, pp. 1–2, 4.9% rate, order of rates, § 26a(4), Anlage 3 | https://www.parlament.gv.at/dokument/XXVIII/BNR/164/fname_1759764.pdf | 2026-12-24 |
| Nationalrat, enacted text of BGBl. I 43/2026, p. 3, Article 2, new vehicles | https://www.parlament.gv.at/dokument/XXVIII/BNR/172/fname_1764224.pdf | 2026-12-24 |
| Nationalrat, enacted text of BGBl. I 62/2026, p. 21, Article 31, import VAT collection | https://www.parlament.gv.at/dokument/XXVIII/BNR/198/fname_1770846.pdf | 2026-12-24 |
| Nationalrat, enacted text of BGBl. I 97/2025, pp. 37–39, BAO §§ 111 and 211 | https://www.parlament.gv.at/dokument/XXVIII/BNR/95/fname_1729328.pdf | 2026-12-24 |
| Parliament XXVIII/294, comparison pp. 116–117, BAO §§ 111 and 211, current and new text | https://www.parlament.gv.at/dokument/XXVIII/I/294/imfname_1722509.pdf | 2026-12-24 |
| Nationalrat, enacted text of BGBl. I 98/2025, pp. 2–3, high-value residential letting and § 30a FinStrG | https://www.parlament.gv.at/dokument/XXVIII/BNR/97/fname_1729332.pdf | 2026-12-24 |
| Nationalrat, enacted text of BGBl. I 107/2024, p. 1, § 30a(1) and (5) FinStrG | https://www.parlament.gv.at/dokument/XXVII/BNR/990/fname_1642078.pdf | 2026-12-24 |
| Nationalrat, enacted text of BGBl. I 65/2014, § 29(3) and (6) FinStrG | https://www.parlament.gv.at/dokument/XXV/BNR/57/fname_357855.pdf | 2026-12-24 |
| Nationalrat, enacted text of BGBl. I 104/2010, pp. 3–4, §§ 29 and 30a FinStrG | https://www.parlament.gv.at/dokument/XXIV/BNR/314/fname_200121.pdf | 2026-12-24 |
| BMF, FinanzOnline-Verordnung 2027, text of the regulation | https://www.bmf.gv.at/dam/jcr:d9b949db-5e14-4d57-8408-219f2b2ffe51/Text_FOnV_2027.2026-11-04-14-39-28.pdf | 2026-12-24 |
| BMF, self-disclosure under § 29 FinStrG | https://www.bmf.gv.at/themen/steuern/finanzstrafverfahren/schlechtes-gewissen-selbstanzeige.html | 2026-12-24 |
| BMF, shortfall surcharge under § 30a FinStrG | https://www.bmf.gv.at/themen/steuern/finanzstrafverfahren/ein-fehler-passiert.html | 2026-12-24 |
| Bundesfinanzgericht, decision quoting BAO § 111, p. 9 | https://findok.bmf.gv.at/findok/resources/pdf/324eefff-9ac0-45df-a277-823bd28e0a76/136302.1.1.pdf | 2026-12-24 |
| Nationalrat, enacted text of BGBl. I 108/2022, p. 10, UStG § 27 Abs 9, fiscal representative and one-stop shop, and pp. 24–25, BAO § 205c, VAT interest | https://www.parlament.gv.at/dokument/XXVII/BNR/586/fname_1460131.pdf | 2026-12-24 |
| Nationalrat, enacted text of BGBl. I 110/2023, p. 36, BAO § 134a, adviser quota | https://www.parlament.gv.at/dokument/XXVII/BNR/779/fname_1575381.pdf | 2026-12-24 |
| BMF, regulations in consultation | https://www.bmf.gv.at/rechtsnews/steuern-rechtsnews/in-begutachtung.html | 2026-12-24 |
| BMF, list of new regulations | https://www.bmf.gv.at/rechtsnews/steuern-rechtsnews/neue-verordnungen.html | 2026-12-24 |
| USP, invoices | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/rechnung.html | 2026-12-24 |
| UStR 2000, version of 10 December 2025, pp. 144, 219, 431, 433, 453, 508, 772, 773 and 888 | https://findok.bmf.gv.at/findok/resources/pdf/e13778e5-c8ce-460d-87cb-fbf73d461300/19969.22.1.pdf#page=144 | 2026-12-24 |
| BMF, U 30 data structure (XML) from July 2026, box numbers | https://www.bmf.gv.at/dam/jcr:3f623d28-613a-4bdd-90b7-9a62d452ff23/BMF_ERKLAERUNGS_UEBERMITTLUNG_U30_07_2026.2026-04-24-08-06-03.xml | 2026-12-24 |
| BMF, price changes in the UVA (KZ 000, 021, 022, 029, 048, 067, 082, 090) | https://www.bmf.gv.at/dam/jcr%3Aca70136e-2995-41e6-8936-ca23e7582b01/Entgeltsaenderungen_in_der_Umsatzsteuervoranmeldung.pdf | 2026-12-24 |
| USP, VAT rates and exemptions | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/steuersaetze-und-steuerbefreiungen-der-umsatzsteuer.html | 2026-12-24 |
| USP, input VAT, including start-up costs and foreign VAT | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/vorsteuerabzug.html | 2026-12-24 |
| USP, exceptions from input VAT (cars, meals, travel) | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/vorsteuerabzug-und-rechnung/ausnahmen-vom-vorsteuerabzug.html | 2026-12-24 |
| BMF, list of vans, pick-ups and minibuses with input VAT | https://www.bmf.gv.at/themen/steuern/kraftfahrzeuge/vorsteuerabzugsberechtigte-fahrzeuge.html | 2026-12-24 |
| USP, exports and intra-EU supplies | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/umsaetze-mit-auslandsbezug/ausfuhr-innergemeinschaftliche-lieferung.html | 2026-12-24 |
| USP, foreign businesses, registration and assessment | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/informationen-fuer-auslaendische-unternehmer/veranlagungsverfahren.html | 2026-12-24 |
| USP, fiscal representative | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/informationen-fuer-auslaendische-unternehmer/innergemeinschaftlicher-versandhandel-nach-oesterreich.html | 2026-12-24 |
| UStG §§ 3a, 11, 12 and 27, current text | https://www.ris.bka.gv.at/NormDokument.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873&Paragraf=12 | 2026-12-24 |
| BAO §§ 134a and 211, current text | https://www.ris.bka.gv.at/NormDokument.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10003940&Paragraf=211 | 2026-12-24 |
| BMF, Umsatzsteuerrückerstattung, § 7(1) Z 3 and Vienna confirmation | https://www.bmf.gv.at/themen/zoll/reise/umsatzsteuerrueckerstattung.html | 2026-12-21 |
| Parliament XXVIII/723, 239/BNR procedure only | https://www.parlament.gv.at/gegenstand/XXVIII/I/723 | 2026-12-21 |
| Nationalrat 239/BNR Art. 4 Z 3 and 5(b), legislative text only | https://www.parlament.gv.at/dokument/XXVIII/BNR/239/fnameorig_1794912.html | 2026-12-21 |
| Bundesrat resolution, 16 December 2026, p. 1 | https://www.parlament.gv.at/dokument/XXVIII/BNR/239/fname_1796495.pdf | 2026-12-21 |
| CJEU C-40/15, Aspiro, paras 23–25, 32–40 and ruling | https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=celex%3A62015CJ0040 | 2026-12-22 |
| CJEU C-5/17, DPAS, paras 34–36, 39–43, 51–52 and ruling | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=celex%3A62017CJ0005 | 2026-12-22 |
| CJEU C-91/12, PFC Clinic, paras 26–29, 37 and operative ruling | https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?anchor=&uri=ecli%3AECLI%3AEU%3AC%3A2013%3A198 | 2026-12-21 |
| Bundesfinanzgericht RV/7103393/2011, 7 September 2015, pp. 28–32 | https://findok.bmf.gv.at/findok/resources/pdf/2a583b90-0c16-48f2-9b70-f52344d8a0ee/106639.pdf#page=28 | 2026-12-21 |
| Parliament XXVIII/474, comparison pp. 1–2, prior text of §§ 10(4) and 26a(4) | https://www.parlament.gv.at/dokument/XXVIII/I/474/imfname_1753544.pdf | 2026-12-20 |
| BGBl. I 97/2025, Article 13, items 16, 20 and 30, enforcement and transfers from 2027 | https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_97/BGBLA_2025_I_97.html | 2026-12-20 |
| BGBl. I 37/2026, items 1–3, priority, special imports, CN scope and commencement | https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_37/BGBLA_2026_I_37.html | 2026-12-20 |
| Regulation 282/2011, Article 6, restaurant and catering classification | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011R0282 | 2026-12-19 |
| UStG § 3(8)–(9), transport and import debtor | https://www.ris.bka.gv.at/NormDokument.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873&Paragraf=3 | 2026-12-19 |
| BGBl. I 62/2026, Article 31, 2027 import collection power | https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_62/BGBLA_2026_I_62.html | 2026-12-19 |
| BMF UVA structure, p. 1, July or Q3 2026 | https://www.bmf.gv.at/dam/jcr%3A52749d8a-c16f-4a4f-9fb2-2a8d6441fdb4/BMF_Allgemeines_UVA_07_2026.2026-04-24-08-05-18.pdf | 2026-12-19 |
| BMF UVA validation, pp. 1–2, July or Q3 2026 | https://www.bmf.gv.at/dam/jcr%3A4180aed7-d33e-4949-b0ca-5999aaa185c6/BMF_Pruefungen_UVA_ab_07_2026.2026-04-24-08-06-47.pdf | 2026-12-19 |
| BMF transmission protocol, formal and substantive checks | https://www.bmf.gv.at/services/finanzonline/informationen-fuer-softwarehersteller/datenstromuebermittlung.html | 2026-12-19 |
| BGBl. I 144/2024 Art. 2, limit and commencement | https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2024_I_144/BGBLA_2024_I_144.html | 2026-12-19 |
| BMF, domestic SME exemption and crossing year | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/weitere-steuertatbestaende-und-befreiungen/kleinunternehmen.html | 2026-12-19 |
| BMF, inbound EU applications, start and election | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/informationen-fuer-auslaendische-unternehmer/kleinunternehmerbefreiung-fuer-eu-unternehmen.html | 2026-12-19 |
| UStR 2000, sections 6.1.27.1.5 and 6.3, seat, EU thresholds, waiver and revocation | https://findok.bmf.gv.at/findok/resources/pdf/e13778e5-c8ce-460d-87cb-fbf73d461300/19969.22.1.pdf | 2026-12-19 |
| Umsatzsteuergesetz 1994, §§ 1, 3a, 6, 10, 11, 12, 16, 17, 19, 20, 21, 27, 28 (version of 26.10.2026) | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 | 2026-10-26 |
| UStG 1994, Anhang (Binnenmarkt), Art. 6, 6a, 21 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004929 | 2026-10-26 |
| Umsatzsteuergesetz 1994, re-read for the merge: §§ 6, 10, 12 Abs 10, 19 Abs 1 and 1c to 1e, 21 Abs 4 and 6, 26 Abs 3, 28 Abs 69 and 70, Anlage 3 (version of 31.10.2026) | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004873 | 2026-10-31 |
| BGBl. I 118/2015, amendment of § 10(2) and (3), Annexes 1 and 2, selected categories | https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2015_I_118/BGBLA_2015_I_118.html | 2026-12-20 |
| Nationalrat XXV/427, amendment to Anlage 1 item 23 and § 10(3) item 11 from January 2017 | https://www.parlament.gv.at/dokument/XXV/BNR/427/fnameorig_581259.html | 2026-12-20 |
| BGBl. I 12/2018, items 1 and 2, accommodation from November 2018 | https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2018_I_12/BGBLA_2018_I_12.html | 2026-12-20 |
| Nationalrat XXVII/174, Article 3 item 2, listed repairs | https://www.parlament.gv.at/dokument/XXVII/BNR/174/fnameorig_855226.html | 2026-12-20 |
| Bundesabgabenordnung, §§ 134, 205, 217 Abs 5, re-read for the merge (version of 31.10.2026) | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10003940 | 2026-10-31 |
| Budgetbegleitgesetz 2027-2028, BGBl. I Nr. 62/2026 | https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_62/BGBLA_2026_I_62.html | 2026-10-31 |
| Budgetmaßnahmengesetz 2026, BGBl. I Nr. 43/2026 (Art. 2, UStG change) | https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_43/BGBLA_2026_I_43.html | 2026-10-23 |
| Änderung des Umsatzsteuergesetzes 1994, BGBl. I Nr. 37/2026 (4.9% rate, Anlage 3) | https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2026_I_37/BGBLA_2026_I_37.html | 2026-10-23 |
| USP, Umsatzsteuervoranmeldung | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/entstehen-der-steuerschuld-und-pflichten/umsatzsteuervoranmeldung.html | 2026-10-23 |
| USP, Zusammenfassende Meldung (deadline, period table) | https://www.usp.gv.at/themen/steuern-finanzen/umsatzsteuer-ueberblick/weitere-informationen-zur-umsatzsteuer/umsaetze-mit-auslandsbezug/zusammenfassende-meldung-zm.html | 2026-10-31 |
| BMF, U 13a instructions for the ZM (late surcharge, coercive penalty) | https://formulare.bmf.gv.at/service/formulare/inter-steuern/pdfd/9999/u13a.pdf | 2026-10-31 |
| Bundesabgabenordnung, §§ 108, 134, 134a, 135, 205c, 217 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10003940 | 2026-10-24 |
| Finanzstrafgesetz, §§ 29, 30a | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10003898 | 2026-10-26 |
| Verordnung über die Abstandnahme von der Verpflichtung zur Abgabe von Voranmeldungen | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10005119 | 2026-10-24 |
| Einkommensteuergesetz 1988, § 20 Abs 1 Z 3 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=10004570 | 2026-10-24 |
| FinanzOnline-Erklärungsverordnung, § 2 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20005197 | 2026-10-24 |
| PKW-Angemessenheitsverordnung, § 1 | https://www.ris.bka.gv.at/GeltendeFassung.wxe?Abfrage=Bundesnormen&Gesetzesnummer=20003797 | 2026-10-24 |
| OeNB, base and reference rates | https://www.oenb.at/isawebstat/stabfrage/createReport?lang=DE&report=2.1 | 2026-10-24 |
| BMF, U 30 form 2026 | https://formulare.bmf.gv.at/service/formulare/inter-Steuern/pdfs/2026/U30.pdf?open=download | 2026-10-26 |
| BMF, deadlines and due dates | https://www.bmf.gv.at/themen/steuern/fristen-verfahren/fristen-faelligkeiten.html | 2026-10-26 |
| BMF, VAT cut on selected foods | https://www.bmf.gv.at/rechtsnews/steuern-rechtsnews/aktuelle-infos-und-erlaesse/fachinformationen---umsatzsteuer/umsatzsteuersenkung-auf-ausgewaehlte-nahrungsmittel.html | 2026-10-26 |
| USP, filing tax returns | https://www.usp.gv.at/themen/steuern-finanzen/steuerliche-rechte-und-pflichten/weitere-informationen-zu-steuerlichen-rechten-und-pflichten-als-unternehmen/einreichen-von-steuererklaerungen.html | 2026-10-24 |
| Umsatzsteuerbetrugsbekämpfungsverordnung (UStBBKV), BGBl. II Nr. 369/2013, § 1 and § 2 Z 1, original text | https://www.ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2013_II_369/BGBLA_2013_II_369.html | 2026-10-31 |
| BMF FAQ on the UStBBKV (separate limits for each group of goods) | https://www.bmf.gv.at/themen/steuern/fuer-unternehmen/umsatzsteuer/informationen/faq-umsatzsteuerbetrugsbekaempfungsverordnung-(ustbbkv).html | 2026-10-31 |
| BMF form U 30 for 2026 (KZ 032 and 089 name consoles, laptops and tablets under § 19 Abs 1d) | https://formulare.bmf.gv.at/service/formulare/inter-Steuern/pdfs/2026/U30.pdf?open=download | 2026-10-31 |

Not yet confirmed: the meaning of the boxes marked "check on the form" in the Kennzahl map, because neither the 2026 U 30 nor its instructions (U 30a) could be opened in December 2026; the full lists of 10% and 13% supplies in § 10 and Anlagen 1 and 2 beyond the categories named above; the detailed conditions of the exemptions in § 6; input VAT on a zero-emission car above EUR 40,000; the EUR 40 gift threshold for own use, which is in the VAT guidelines, not the statute; and the EUR 100 limit for tourist exports from 2027. § 21 Abs 2 tests only the prior year's turnover, so a new business is not made a monthly filer by its forecast alone. Check this point with one of our partner accountants.

This skill is general information, not tax advice. Have a Steuerberater check a return before it is filed.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-24. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `at-vat-return` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/at-vat-return. If neither is available, confirm every figure against the official source pages cited above before relying on it.
