---
name: nl-vat-return
description: "Use this skill whenever asked to prepare, review, or classify transactions for a Netherlands VAT return (OB aangifte / btw-aangifte) for a self-employed individual or small business in the Netherlands, for tax year 2026. Trigger on phrases like \"prepare OB aangifte\", \"Dutch VAT return\", \"BTW aangifte\", \"aangifte omzetbelasting\", \"classify transactions for Dutch VAT\", \"KOR\", \"suppletie\", \"opgaaf ICP\", \"btw verlegd\", \"Dutch VAT rate 2026\", or any request involving Netherlands VAT filing. Covers the rates (21%, 9%, 0%) and the 2026 move of short-stay accommodation (logies) from 9% to 21%; the small business scheme (KOR, EUR 20,000) and the EU scheme (EU-KOR, EUR 100,000); periods and deadlines; the boxes 1a to 5b; reverse charge (verleggingsregeling); private use of a business car with its cap; revision of investment goods (herziening); the ICP listing; corrections (suppletie) and the EUR 1,000 threshold; penalties and tax interest (belastingrente, 5% in 2026). This skill covers the Nethe"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/nl-vat-return"
  jurisdiction: "NL"
  tax_year: "2026"
  last_updated: "2026-12-10"
---

# Netherlands VAT return (aangifte omzetbelasting, btw-aangifte)

## Scope and who this is for

Main source: [Belastingdienst, notes to the 2026 VAT return](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf).

This skill covers preparing and filing the Dutch VAT return (btw-aangifte, also called aangifte omzetbelasting) for a business **established in the Netherlands**. It covers a sole trader (eenmanszaak), a partnership (vof, maatschap) or a company (bv, nv) that is registered for VAT and uses the normal rules. The primary year is **2026** (calendar year). There is a dated section for the **2025** returns and corrections that are being dealt with now.

It covers:
- which periods apply (month, quarter, year) and the deadlines;
- the boxes (rubrieken) 1a to 5b, and what goes where;
- the 21% and 9% rates, including the 2026 change for accommodation;
- the small business scheme (kleineondernemersregeling, KOR) and the EU version (EU-KOR) that started in 2025;
- reverse charge, intra-EU supplies and acquisitions, and the ICP listing (opgaaf intracommunautaire prestaties);
- input VAT (voorbelasting), including the BUA limits, private use and the car;
- corrections (suppletie), penalties and tax interest (belastingrente).

The practical rules come from the Belastingdienst's own pages and its notes to the 2026 return ("Toelichting bij de btw-aangifte (omzetbelasting) 2026"). Statute points cite the Wet op de omzetbelasting 1968 ("Wet OB 1968") as in force from 1 January 2026 ([wetten.overheid.nl](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml)).

**Which texts of the law.** Wet OB 1968, the [Uitvoeringsbesluit omzetbelasting 1968](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002633/2026-01-01_0/xml/BWBR0002633_2026-01-01_0.xml) (reverse charge cases, the suppletie duty), the [Uitvoeringsbeschikking omzetbelasting 1968](https://wetten.overheid.nl/BWBR0002634/2026-01-01) (revision of investment goods, the ICP amount) and the [Besluit uitsluiting aftrek omzetbelasting 1968](https://wetten.overheid.nl/BWBR0002636/) (BUA), all as in force on 1 January 2026, and the [Algemene wet inzake rijksbelastingen](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002320/2026-01-01_1/xml/BWBR0002320_2026-01-01_1.xml) (AWR) as in force on 1 January 2026 for deadlines, penalties and tax interest. The tax is charged on the entrepreneur (ondernemer) who makes the supply (Wet OB 1968 art. 12(1)); foreign-supplier reverse charge requires the actual conditions of art. 12(2) or (3). For the general service route, establish the customer’s Dutch VAT identification and that no supplier establishment intervenes; the separate article 12(3) local-supply route requires a supplier neither established in the Netherlands nor supplying through an intervening Dutch fixed establishment, and a Netherlands-resident/established entrepreneur (including a Dutch fixed establishment) or Netherlands-established AWR body as recipient. It excludes Table II(a), post 6 supplies and the supplies/services already governed by article 12(2). A foreign supplier’s name or address alone does not establish the charge. Goods bought from a business in another EU state and transported to the Netherlands are an intra-EU acquisition (art. 1(b) and 17a): the supplier invoices at 0% and the buyer declares Dutch VAT. The base is the price agreed, excluding VAT. Exempt supplies are listed in art. 11 (for example medical care, finance, insurance and residential letting); the right to deduct is in art. 15.

This skill does **not** cover businesses established outside the Netherlands (they use separate notes and later deadlines), fiscal unities, the margin scheme, the travel agency scheme, real estate transactions, OSS returns, or the Caribbean Netherlands (Bonaire, Sint Eustatius and Saba). See "When to refuse or refer".

Rules below use the completed 23 November 2026 official-source reads; updated conditions are dated 26 November 2026. Apply the rate for the actual period, including later-year interest-rate changes.

## Ask the client first

- Is the business established in the Netherlands? What is its legal form (eenmanszaak, vof, maatschap, bv, nv)?
- Is it registered for VAT, and does it have its VAT id (btw-id) and turnover tax number (ob-nummer)? The ob-nummer is used only with the Belastingdienst; the btw-id goes on invoices ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)). A Dutch btw-id is NL, then 9 digits, the letter B and a 2-digit sub-number, for example NL123456789B01 ([btw-id and ob-nummer](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-identificatienummer-en-omzetbelastingnummer)). Check EU customers' VAT ids and, where available, names and addresses on the European Commission's VIES site. German customer names and addresses cannot be checked there; VIES can still validate the German VAT id ([checking a btw-id](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-id-controleren)).
- Does it take part in the KOR, or is it thinking of joining or leaving? A KOR participant does not file normal returns ([what the KOR means](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/hoe_werkt_de_btw/kleineondernemersregeling/wat-betekent-meedoen-met-de-kleineondernemersregeling)).
- Which return period applies (month, quarter or year)? Ask for the annual letter (aangiftebrief) that lists the periods, deadlines and payment references ([filing period](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/wijziging-aangiftetijdvak-btw)).
- Which period and financial year are being prepared? Establish the relevant year-end for each adjustment; car private use normally goes in the last financial-year return, but a financial year longer than one calendar year uses the last calendar-year return for that private use ([last return of the year](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/laatste-btw-aangifte-van-het-jaar)).
- Does the invoice VAT scheme apply? This method assumes invoice-based output VAT data. If the business uses a cash VAT scheme, refer its output-VAT timing for scheme-specific preparation before filling these boxes; do not select sales merely by invoice date.
- Sales invoices and purchase invoices for the period. Input VAT must be backed by invoices that meet the legal requirements ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)). A bank statement alone is not enough to support a deduction.
- Any sales that are exempt from VAT (for example medical, financial, insurance or residential letting)? If so, input VAT must be split.
- Customers or suppliers outside the Netherlands: which country, business or consumer, goods or services? For EU business customers, their VAT ids.
- Imports from outside the EU, and whether the business has an article 23 licence (vergunning artikel 23).
- A car of the business used privately (including commuting): catalogue price including VAT and bpm, first year of use, and whether a closing mileage record or other adequate evidence establishes the actual private use.
- Gifts, staff provisions and food and drink in restaurants and cafés during the year.
- Buildings, large renovations and other investment goods: purchase date, VAT deducted and the taxable share of use in the first year.
- Errors found in earlier returns, and when they were found. Above €1,000 a Suppletie is required.
- Refunds claimed for earlier periods that have not arrived yet.
- Does the business sell accommodation, culture, sport or food? The 2026 rate change hits accommodation only; the others stay at 9%.
- What was turnover in 2025 and so far in 2026? It decides whether the KOR is open and whether a normal return is filed at all.

## The method, step by step

1. **Confirm the business must file, and for which period.** A VAT-registered business always files the return that the Belastingdienst puts ready for it, even with nothing to declare. That is a nil return (0-aangifte or nihilaangifte) ([what to consider](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken)). If no return is prepared, do not wait indefinitely: a starter owing VAT must request the return within one month after the relevant period; where a refund is due, request it within six months after the relevant calendar year. A KOR participant does not file normal returns.
2. **Sort every sale** into: Dutch VAT at 21% (1a) or 9% (1b); private use (1d, normally the last return of the year; retained goods on business cessation go in the transfer period); 0% or VAT shifted to a Dutch customer (1e); exports (3a); intra-EU supplies of goods and B2B services (3b); installation and distance sales in other EU states (3c); OSS sales (not on this return). Exempt sales are not entered ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)).
3. **Sort every purchase that shifts VAT to the client**: domestic reverse charge (2a), goods or services from outside the EU (4a), goods or services from other EU states (4b). The client calculates and declares the VAT and, where the purchase is used for taxed activities, deducts it again in 5b.
4. **Collect deductible input VAT (5b)** from compliant invoices dated in the period, even if the supplier has not been paid yet. Check aged creditors: reverse the deduction when nonpayment becomes certain and at the latest one year after the due date; later payment restores the corresponding deduction (Wet OB art. 29(7)–(8)). Take out purchases that are private, used for exempt or non-taxable activities, food and drink in hospitality, gifts and staff provisions disallowed under the applicable BUA conditions and exceptions, and VAT charged in error ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)).
5. **In the last return of the year, make the annual adjustments**: private use (1d), including the car; BUA over-limit amounts; the final taxable/exempt ratio; and revisions of investment goods ([last return of the year](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/laatste-btw-aangifte-van-het-jaar)).
6. **Process past errors.** An error of €1,000 or less goes into the next return in the normal box. An error of more than €1,000 goes on a separate Suppletie form (see "Corrections").
7. **Round to whole euros** (you may round in the client's favour), put a minus sign before negative amounts, and let the program calculate the total ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)).
8. **File the ICP listing** for the ordinary intra-EU B2B transactions covered here. Reconcile it to box 3b for the same period. New or nearly new means of transport sold to non-VAT customers require a separate reporting route and referral ([ICP](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_naar_andere_eu_landen/opgaaf_icp/opgaaf_icp)).
9. **File and pay by the deadline.** Payment counts on the day it is credited to the Belastingdienst's account, so allow for bank processing time ([filling in and sending](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/hoe-btw-aangifte-invullen-en-versturen)).

### The boxes (rubrieken) of the 2026 return ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf))

| Box | Dutch label | What goes in it |
| --- | --- | --- |
| 1a | Leveringen/diensten belast met hoog tarief | Domestic sales at 21%: turnover and VAT |
| 1b | Leveringen/diensten belast met laag tarief | Domestic sales at 9%: turnover and VAT |
| 1c | Leveringen/diensten belast met overige tarieven, behalve 0% | Only the sports canteen flat rate of 13% on total canteen receipts |
| 1d | Privégebruik | VAT on private use by the owner or staff. Normally in the last return of the year; on business cessation, goods retained privately are reported in the period they transfer to private ownership |
| 1e | Leveringen/diensten belast met 0% of niet bij u belast | Domestic 0% supplies (not exports or intra-EU supplies), and supplies where VAT is shifted to another business |
| 2a | Leveringen/diensten waarbij de btw naar u is verlegd | Domestic reverse charge **received** (for example construction subcontracting, or services to real estate from another EU state) |
| 3a | Leveringen naar landen buiten de EU (uitvoer) | Exports of goods, including goods placed in a customs warehouse |
| 3b | Leveringen naar of diensten in landen binnen de EU | Intra-EU supplies of goods and B2B services. Reconcile to the ICP listing for ordinary covered transactions; new means of transport have a separate reporting exception |
| 3c | Installatie/afstandsverkopen binnen de EU | Installation or assembly in another EU state, and qualifying destination-taxed distance sales where OSS is not used; establish the article 6k scope and any destination-tax election before routing |
| 4a | Leveringen/diensten uit landen buiten de EU | Services from non-EU suppliers with VAT shifted to the client, and imports under an article 23 licence |
| 4b | Leveringen/diensten uit landen binnen de EU | Intra-EU acquisitions of goods, and services from EU suppliers with VAT shifted to the client |
| 5a | Verschuldigde btw (rubrieken 1 t/m 4) | Calculated by the program: total VAT due from boxes 1 to 4 ([step-by-step](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/ik-moet-btw-aangifte-doen-hoe-vul-ik-die-in)) |
| 5b | Voorbelasting | Deductible input VAT, including reverse-charged VAT declared in 2a, 4a or 4b |

Boxes 1a to 1d, 2a, 4a and 4b each have a turnover column and a VAT column. In 4a and 4b the amounts do not need to be split by rate. The program then works out the amount to pay or reclaim. The 2026 notes describe no other box that the business fills in. There is no box for a KOR reduction: KOR participants do not file normal returns, so do not look for or fill in one.

## Figures by year

### Rates ([Wet OB 1968, article 9](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml))

| Rate | 2026 | 2025 | What it covers | Source |
| --- | --- | --- | --- | --- |
| Standard | 21% | 21% | Everything not exempt and not in the 9% or 0% lists | https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml |
| Reduced | 9% | 9% | Goods and services in Table I of the Wet OB 1968 (see below) | same |
| Zero | 0% | 0% | Table II: mainly exports, intra-EU supplies of goods and some cross-border services, if the conditions set by decree are met | same |

Article 9 says: "De belasting bedraagt 21 percent", with 9% for Table I (art. 9(2)(a)) and nil for Table II (art. 9(2)(b)) ([wetten.overheid.nl](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml)).

| Table I post (services) | What it covers | Rate 2026 | Source |
| --- | --- | --- | --- |
| b3 | The chance to play sport and to bathe ("het geven van gelegenheid tot sportbeoefening en baden") | 9% | [Tabel I](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml) |
| b4 | Repair of bicycles | 9% | [Tabel I](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml) |
| b10 | Short-stay camping within a camping or holiday business | 9% | [Tabel I](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml) |
| b11 (logies) | Repealed ("vervallen") from 1 January 2026: accommodation is now 21% | 21% | [Tabel I](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml) |
| b12 | Food (post a1 goods) for consumption on the spot in hotels, cafés, restaurants, guesthouses and similar | 9% | [Tabel I](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml) |
| b14 | Qualifying admission to circuses, zoos, public museums, music and theatre performances, cinemas, sports events and similar; exclude peepshows and primarily erotic entertainment under the statutory category | 9% | [Tabel I](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml) |
| 1c sports canteen flat-rate option | 13% of total canteen receipts including VAT | 13% | [notes 2026, box 1c](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf) |

Posts b3, b10, b12 and b14 are still in Table I on 1 January 2026, so qualifying culture, sport, campsites and food served on the spot retain 9%, subject to their category conditions and exclusions. This does not extend the rate to excluded adult entertainment. Accommodation moved to 21%.

**9% goods** include food, water, ornamental horticulture products, medicines and aids, art, collectors' items and antiques, and books and periodicals ([9% goods](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/tarieven_en_vrijstellingen/goederen_9_btw)).

**9% services** include repairs of bicycles, shoes and leather goods, clothing and household linen; hairdressers; some work on homes; camping; access to cultural and recreational events and facilities; performing artists; the chance to play sport and to bathe (including swimming pools and saunas); passenger transport; comparable e-books; news websites and apps; and food served in hospitality. Screen news/e-publications for the advertising, video and music exclusions before treating a broad media label as qualifying ([9% services](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/tarieven_en_vrijstellingen/diensten_9_btw)). On 27 September 2026 that list still included cultural events and sport. For 2026 the Belastingdienst lists accommodation as the rate change (below). If a client asks about a planned change for culture, media or sport, check the 9% services page for the period concerned rather than relying on news reports.

**Accommodation (logies) from 1 January 2026: 21%, not 9%.** This covers furnished short-stay accommodation where the tenant is not responsible for maintaining the inventory, in hotels, guesthouses and holiday businesses, including holiday homes, static caravans and seasonal letting of furnished rooms. Related facilities (gas, electricity, water, sanitary and laundry facilities, and parking with the stay) are also 21%. A payment made in 2025 for a stay in 2026 or later is also 21%, and so is a single-purpose voucher for such a stay ([accommodation rate](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-logies)). Facilities offered **separately**, such as breakfast or access to a swimming pool or amusement park, stay at 9%: breakfast sold on its own is food for consumption on the spot (Table I post b12). Separately charged wifi is 21%. An all-in price is split by the market values of the parts ([news, 30 October 2025](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/berichten/nieuws/btw-logies)). The statutory basis for the change is the repeal of Table I post b11 (logies) from 1 January 2026 ([Tabel I](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml)).

### Filing period thresholds ([filing period](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/wijziging-aangiftetijdvak-btw))

Most businesses file quarterly. A business can ask for monthly filing by letter. The Belastingdienst can impose monthly filing after late returns or payments. An **annual return** is possible on request only if **all** of these apply:
- the business pays less than €1,883 VAT a year;
- it has no article 23 licence;
- it is a natural person (eenmanszaak) or a partnership made up only of natural persons;
- it has less than €10,000 a year of **each** of: intra-EU supplies of goods, intra-EU services, intra-EU acquisitions, and intra-EU services received.

The Belastingdienst replies within 6 weeks. A change takes effect at the start of the next return period.

### Penalties and tax interest (belastingrente)

Repeated or aggravated defaults, annual aggregation and the final assessed rounding of penalties: Check this point with one of our partner accountants.

| Item | 2026 | 2025 | Source |
| --- | --- | --- | --- |
| Late or missing return (after a 7-day grace period) | €82 | Not re-checked; see the page for the year | [Late return](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/u_doet_geen_of_te_laat_aangifte) |
| Late return, exceptional cases (for example often late) | Up to €165, the statutory maximum ("ten hoogste € 165") | Same | [Special situations](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/uitzonderlijke_of_bijzondere_situaties); [AWR art. 67b(1)](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002320/2026-01-01_1/xml/BWBR0002320_2026-01-01_1.xml) |
| Late, missing or short payment | 3% of the amount, minimum €50, maximum €6,709 (the statutory maximum, "ten hoogste € 6.709") | Not re-checked | [Late payment](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/u_betaalt_niet_te_laat_of_te_weinig); [AWR art. 67c(1)](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002320/2026-01-01_1/xml/BWBR0002320_2026-01-01_1.xml) |
| Vergrijpboete (gross negligence or intent): late or short payment | Up to 100% of the tax ("ten hoogste 100 percent") | Same | [Special situations](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/uitzonderlijke_of_bijzondere_situaties); [AWR art. 67f(1)](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002320/2026-01-01_1/xml/BWBR0002320_2026-01-01_1.xml) |
| Vergrijpboete for an intentional or grossly negligent failure of the Suppletie obligation causing non-levy | Up to 100% of the relevant tax not levied; not automatic for an innocent missed form. The 5-year power period also accounts for the calendar year of a refund under art. 15a(2) | Same | [AWR art. 10a(3)](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002320/2026-01-01_1/xml/BWBR0002320_2026-01-01_1.xml); [Uitvoeringsbesluit OB 1968 art. 15a](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002633/2026-01-01_0/xml/BWBR0002633_2026-01-01_0.xml) |
| Belastingrente on VAT: rate for interest days falling in the year | 5% (from 1 January 2026) | 6.5% (days in 2025, for example interest on 2024 VAT) | [Tax interest rates](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/overzicht_percentages_belastingrente); rate set by decree under [AWR art. 30hb](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002320/2026-01-01_1/xml/BWBR0002320_2026-01-01_1.xml) |

Payment within the 7 calendar days' grace (coulancetermijn) after the payment deadline brings only a notice (verzuimmededeling) if the previous return was paid on time and in full ("U betaalde de vorige aangifte op tijd en volledig"); otherwise the 3% payment penalty applies ([late payment](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/u_betaalt_niet_te_laat_of_te_weinig)). Late and short together: the filing and payment penalties are set separately ("Wij stellen betaal- en aangifteverzuimen los van elkaar vast") and both apply ([both](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/samenloop_betaal_en_aangifteverzuim)).

For historical penalties, establish the law and policy for the default date before applying current amounts.

## Rules in practice

### Reverse charge, intra-EU trade and the ICP listing ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf))

- **Domestic reverse charge (verleggingsregeling)** can apply in the following categories, subject to the specific scheme conditions and thresholds: subcontracting and hiring out staff for work on real estate and ships ([Uitvoeringsbesluit OB 1968 art. 24b](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002633/2026-01-01_0/xml/BWBR0002633_2026-01-01_0.xml); the Belastingdienst also lists construction, shipbuilding, cleaning and gardening); telecom services between telecom businesses; mobile phones, qualifying integrated circuits before incorporation into an end product, games consoles, laptops and tablets of **€10,000 or more per supply per type of good** (art. 24ba(1)(g)); real estate where a taxed supply was chosen; waste, scrap and old materials (art. 24bb); gas and electricity certificates; forced sales; gold of at least 325/1000 purity supplied to a business (art. 24ba(1)(b)); and emission rights. The **supplier** puts the turnover in 1e and writes "btw verlegd" and the customer's VAT id on the invoice. The **customer** calculates the VAT, declares it in 2a, and deducts it in 5b if the conditions are met. Declare the reverse-charged VAT even where an eligible matching deduction makes the net result nil; 5b only contains the amount actually deductible.
- **Ordinary intra-EU B2B supplies of goods (3b, 0%)** qualify for 0% only if the business can show from its records that the goods went to another EU state, that the customer is a business with a valid VAT id from another EU state, and that the ICP listing was filed on time, correctly and completely. Report goods in the period of the **invoice date**. Own goods moved to another EU state and call-off stock also need the relevant reporting checks; call-off stock is referred below. New or nearly new means of transport supplied to a non-VAT customer abroad are a separate exception: use the special invoice-copy and letter reporting route described in the official notes and refer before filing.
- **B2B services to EU businesses (3b)**: the customer declares the VAT in its own country. Report them in the period in which the **service was performed**; the invoice date does not matter. Some services are **not** reported in 3b or on the ICP listing: services that are exempt or 0% in the customer's state, OSS services, services connected with real estate, passenger transport, physical admission governed by the event-location rule, restaurant and catering services, and short-term hire of means of transport. Virtual attendance is expressly outside that event-location rule (art. 6d); establish whether ordinary B2B virtual admission instead follows art. 6(1) and ICP treatment.
- **Distance sales and digital consumer services:** article 6k’s €10,000 exception requires establishment in only one Member State and that combined qualifying cross-border turnover does not exceed €10,000 excluding VAT in either the current or preceding calendar year. The destination rules apply from the threshold-crossing transaction, or by election even below the threshold; a Dutch election lasts at least two calendar years. For installation/distance-sales/OSS classification: Check this point with one of our partner accountants. [Wet OB art. 6k](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml)
- **Exports (3a)** are goods sent outside the EU.
- **Purchases from EU suppliers (4b)**: intra-EU acquisitions of goods, and services where the EU supplier shifted the VAT to the client. Services connected with real estate go in 2a instead. Report services in the period they were performed.
- **Purchases from non-EU suppliers (4a)**: services where the VAT was shifted to the client, and imports under an **article 23 licence**. With that licence, import VAT is not paid to Customs but declared in the return and deducted in 5b. For certain raw materials named in the law, the shift at import is compulsory and no licence is needed. **Without a licence**, import VAT is paid to Customs; it is ordinary input VAT and is deducted in 5b for goods used for taxed activities (article 15(1)(c) Wet OB 1968, [wetten.overheid.nl](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml)).
- **ICP listing** ([ICP](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_naar_andere_eu_landen/opgaaf_icp/opgaaf_icp)): lists intra-EU supplies of goods and services, transfers of own goods and call-off stock. It is filed in Mijn Belastingdienst Zakelijk, and no invitation is sent. By law the period is a calendar month, due by the last day of the following month; the business may choose a calendar quarter for goods if the €50,000 amount is not exceeded in that quarter or any of the four preceding quarters, and may choose a quarter for a services-only listing. If goods and services are combined in one listing, follow the goods-period rules; do not apply the services-only quarterly option to that combined listing ([Wet OB 1968 art. 37a(1), (3) and (4)](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml)). If goods pass €50,000 in a quarter, the quarterly option ends from the end of the month in which it is passed, and a listing for all months since the start of that quarter is due by the end of the next month (art. 37a(3)). A KOR participant does not file the listing (art. 37a(1)). Reconcile the total to box 3b for ordinary ICP-reportable transactions; separately identify the new/nearly new means-of-transport exception for a customer without a VAT identification number described above. Nothing is filed for a period with no such supplies. An error is corrected in the next listing.
- **VAT paid in other EU states** cannot be deducted in the Dutch return; it is reclaimed through the separate EU refund procedure.
- **United Kingdom**: a third country. Northern Ireland still counts as an EU state for goods, but not for services.

### Input VAT: what can and cannot be deducted

- Deduct in the period in which the VAT was charged on a compliant invoice, even if the supplier is still unpaid, subject to the aged-creditor reversal and later-payment restoration under art. 29(7)–(8). Ordinarily the purchase must support taxable business activities; also establish any art. 15(2) specified deduction entitlement. Supplies at 0% or with VAT shifted to the customer count as taxed ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)).
- **Excluded or restricted**, subject to a specific art. 15(2) entitlement: private purchases; costs of exempt or non-taxable turnover (for example genuinely non-taxable subsidies or activities supplied without taxable consideration); **food and drink in hospitality (eten en drinken in de horeca)**; gifts, business gifts and staff provisions where the applicable BUA exclusion applies (see its recipient test and exceptions below); and VAT a supplier charged in error ([what is not deductible](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/welke_btw_is_aftrekbaar/welke_btw_mag_u_niet_aftrekken)). For costs of specified financial/insurance supplies, art. 15(2)(c) can preserve recovery where the recipient is outside the EU or the services relate to qualifying exports; establish those conditions rather than blocking all costs of exempt-labelled supplies. A restaurant bill is not deductible at the time of purchase; there is nothing to correct later. The statutory rule is art. 15(5) Wet OB 1968: no deduction for food and drink for consumption on the spot in hotels, cafés, restaurants and guesthouses, except for a business that sells that service on ([wetten.overheid.nl](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml)).
- **Items with no input VAT at all**: qualifying exempt financial/insurance services and exempt supplies or lettings of real estate carry no deductible VAT; examine the particular service rather than treating every bank fee as exempt ([exemptions](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/tarieven_en_vrijstellingen/vrijstellingen)), so there is nothing to deduct on them. Tax payments, wages, pension and social contributions, and loan or savings movements are not supplies and stay out of the return.
- **BUA (Besluit uitsluiting aftrek omzetbelasting 1968, art. 1 and 4)** ([BUA](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/personeelsvoorzieningen_en_relatiegeschenken); [text of the decree](https://wetten.overheid.nl/BWBR0002636/)): staff provisions (housing, fitness, recreation, pay in kind, Christmas packages), private transport of staff, gifts and business gifts. For expenditure within the BUA exclusion, the de minimis threshold is €227 excluding VAT per recipient per year. Check the recipient condition for gifts, exceptions for certain staff provisions, and the separate staff food-and-drink rules before applying the threshold. For gifts, the limit applies where the recipients could deduct less than 30% of the VAT themselves if they bought the item. Employees' own contributions may **not** be netted off when testing the threshold ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)). If more was spent and the VAT was deducted, correct it in the last return of the year. The BUA does **not** apply to staff's private use of a company car; that follows the car rules. Unsaleable food donated to a food bank (or destroyed) needs no correction.
- **Mixed taxable and exempt turnover**: attribute exclusive costs first, then apply the shared-cost calculation below. Preserve any independently established article 15(2) entitlement; an exempt label alone does not settle every deduction.

- **Business and private use** ([mixed use](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/gemengd_gebruik)): depending on the type of goods or services, possible treatments are no deduction, deduction of the business part only, or deduction followed by VAT on private use at year-end (1d). Do not treat these as freely interchangeable elections; apply the relevant investment-good or other-item rules. Private use of gas, water, electricity and telephone also goes in 1d ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)).
- **Bad debts**: VAT can be reclaimed once a debt is certain to be (partly) uncollectable, and at the latest 1 year after the agreed payment date. If no term was agreed, the statutory term of 30 days after the customer received the invoice applies, so the 1-year period runs from the end of those 30 days. On later receipts, VAT becomes due again to the corresponding extent (art. 29(5)). Assignment can change the claimant and procedure under art. 29(6); establish the actual transfer before claiming. Deduct both the VAT and the turnover in 1a or 1b of the qualifying relief period ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)).

### Split input VAT between taxed and exempt use

First classify each purchase and the activities it supports. Subject to the normal invoice/deduction conditions and any established article 15(2) entitlement, VAT exclusively supporting deductible activities is fully deductible; VAT exclusively supporting activities without deduction is not. Do not apply a turnover fraction to every invoice, or confuse this allocation with business/private use.

For genuinely shared **non-investment goods and services**, the ordinary turnover fraction is **T / (T + E)**: T is the relevant consideration for activities carrying deduction and E that for activities without deduction, both excluding VAT. It is not T/E. Establish the legally correct amounts first; the authority excludes proceeds from selling goods used in the business from this period's turnover calculation. Apply the fraction to shared input VAT, then add the separately deductible exclusive costs. Start with the return-period data when the VAT is invoiced; reassess at first use and true up the deduction in the last financial-year return using the whole year's data. [Authority allocation method](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/belaste_en_vrijgestelde_omzet/inschatting_van_het_gebruik2/inschatting_van_het_gebruik); [Uitvoeringsbeschikking articles 11–12](https://wetten.overheid.nl/BWBR0002634/2026-01-01).

If the **actual use of those non-investment purchases taken as a whole** demonstrably differs from the turnover ratio, use the actual-use basis under article 11(2). The authority says to contact the tax office where actual use is the better key. A proposed hours or floor-area key therefore needs evidence that it measures the relevant actual use; it is not a free election to maximise recovery, nor permission to select only favourable shared invoices. If that evidence or the legal treatment of the numerator/denominator is unresolved, hold that alternative calculation. Investment goods are considered separately under article 13: determine the basis for each good, retaining the demonstrated better-actual-use qualification. Per-good treatment is not a free choice of whichever basis gives more deduction; do not apply the non-investment pool indiscriminately. Investment services, mixed/non-economic activities, exceptional turnover categories or disputed property allocations retain their separate classification holds. [Authority, actual use and per-investment-good distinction](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/belaste_en_vrijgestelde_omzet/inschatting_van_het_gebruik2/inschatting_van_het_gebruik).

Keep the timing separate: **the year of first use plus four following financial years** is the ordinary five-year movable-investment review; **the year of first use plus nine following years** is the ordinary ten-year immovable review. First-use and full first-year adjustments are distinct from the later one-fifth/one-tenth slices and their relative 10% tolerance. Use the existing investment section below; a later-year tolerance does not cancel a first-year correction. [Retained article 13 method](https://wetten.overheid.nl/BWBR0002634/2026-01-01).

**Conditional allocation illustration.** Assume an ordinary eligible business with no special article 15(2) entitlement, excluded-turnover category or private use. T is EUR 40,000 and E EUR 60,000. Input VAT is EUR 210 exclusively supporting taxed activities, EUR 315 exclusively supporting exempt activities and EUR 1,050 on shared non-investment purchases. The ratio is 40%, so deduction is EUR 210 + EUR 420 = **EUR 630**. If complete whole-year data instead establishes a 60% ratio with the same eligible input amounts, final deduction is EUR 210 + EUR 630 = **EUR 840**, an additional **EUR 210** against the initial deduction. This stipulates a turnover-based profile; an evidenced actual-use requirement changes the basis. None of these figures establishes the taxpayer's eligibility or actual use. [Allocation and annual true-up, articles 11–12](https://wetten.overheid.nl/BWBR0002634/2026-01-01).

### Investment-use changes: first year versus later years

At first use, reassess any earlier deduction using the use at that time; reconcile again at the end of the year of first use using the full-year position. Do not apply the later-year tolerance to avoid this first-year true-up. For a later-year adjustment caused by joining or leaving the Dutch KOR or EU-KOR, no revision is made where the qualifying annual revision total is less than €500; equality does not qualify, and this does not waive first-use/full first-year adjustment (art. 13(4)). For subsequent years within the revision period, compare the change in taxable-use percentage with 10% of the original first-year percentage. Where revision is required, the annual amount uses one fifth of the original VAT for movable investment goods/services or one tenth for immovable investment goods, multiplied by the change in use. A disposal can accelerate remaining-year revision: if the asset (or the investment service's property) is sold within the revision period, the remaining years are revised in one go in the return for the period of the sale, using the art. 13a deemed-use rules. They also preserve deduction for qualifying art. 15(2) transactions where no Dutch VAT is due; do not equate every untaxed disposal with exempt use ([Uitvoeringsbeschikking OB 1968 art. 13a](https://wetten.overheid.nl/BWBR0002634/2026-01-01)). For property, investment-service first-use/transition, service aggregation and disposal calculations: Check this point with one of our partner accountants.

Statute: the goods followed are immovable property, movable goods on which the business depreciates for income or corporate tax, and investment services on immovable property providing multiyear benefit, of €30,000 or more excluding VAT (Uitvoeringsbeschikking art. 13(1)); the deduction is first redone on the actual use when the asset is first used (Wet OB 1968 art. 15(4); Uitvoeringsbeschikking art. 12(2)) and trued up on the whole year in the last return of that year (art. 12(3)); later years use 1/10 (immovables, art. 13(2)) or 1/5 (movables and investment services, art. 13(3)), with no revision where the result differs by not more than 10% from the VAT deducted (art. 13(4)). [Investment revision](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/belaste_en_vrijgestelde_omzet/inschatting_van_het_gebruik2/herziening_aftrek_bij_investeringsgoederen2/herziening_aftrek_bij_investeringsgoederen) [Investment services](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-aftrek-investeringsdiensten)

### The company car ([car private use](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/btw_en_de_auto/privegebruik_auto_van_de_zaak))

- VAT on buying, maintaining and using a business car (including a lease car) is deductible to the extent it is used for taxed turnover. Private use, **including commuting**, is charged in 1d in the last return of the financial year. If that financial year is longer than one calendar year, use the last calendar-year return for the year in which the private use occurs.
- With a closing mileage record (or other evidence of the business/private split), pay VAT on the actual private use and enter the base amount in the left column.
- Where neither a mileage record nor other adequate evidence establishes actual private use, apply the eligible 2.7% flat-rate method to the catalogue price including VAT and bpm, and enter "0" in the left column. Apply 1.5% instead if the private use is later than 4 years after the year the car was first used, or if no VAT was deducted on purchase (for example a margin car, or a car bought from a private person). Reduce the charge pro rata for a car bought during the year, and for exempt use.
- **Cap**: during the 4 years after the year of purchase, the charge is not more than the VAT deducted that year on maintenance and use, plus one fifth of the VAT deducted on purchase. After that period, or if no purchase VAT was deducted, the cap is the VAT deducted that year on maintenance and use.
- For a bv, the director-shareholder is treated as an employee. If an employee contributes for private use, first establish whether the contribution covers the attributable costs, including both VAT-bearing and other costs. If cost-covering, account for VAT on the contribution. Only for a non-cost-covering contribution compare VAT on the contribution with the flat-rate amount. Where it is lower, apply the source's deemed cost-covering amount or permitted flat-rate option, avoiding double taxation of the contribution; refer if the cost allocation is uncertain.
- No VAT is deductible on allowances paid to employees for business use of their **own** cars.

### KOR and EU-KOR in practice

- **Who**: businesses established in the Netherlands, including sole traders, partnerships and legal entities such as foundations, associations and bv's, whose counted turnover is not more than €20,000 in the calendar year of joining and in the previous calendar year ([KOR conditions](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/kor-voorwaarden)).
- **Counted turnover**: supplies at 21%, 9% and 0% (including exports and intra-EU supplies), supplies where VAT is shifted to another Dutch business, and the specified exempt real estate, financial and insurance turnover, after applying the ancillary-transaction exception in art. 25(1)(a)(2). Establish which amounts that exception excludes before counting; do not add every exempt amount by label alone. **Not counted**: VAT on private use, sales of the business's own investment goods, supplies taxed in another country, and intra-EU acquisitions. Before joining, count turnover excluding VAT. All sub-numbers of one business count together, and the choice applies to all of them. The statutory definitions of "jaaromzet in Nederland" and "jaaromzet in de Unie", with what they exclude, are in [Wet OB 1968 art. 25(1) and (2)](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml).
- **Effect**: no VAT is charged or shown on invoices, no normal returns are filed, and no input VAT can be deducted (including VAT paid in other EU states) ("heeft geen recht op aftrek van belasting", [Wet OB 1968 art. 25a(4)](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml)). A KOR participant also files no ICP listing (art. 37a(1)). An earlier deduction may have to be revised. Some supplies stay outside the exemption: real estate used in the business, and new means of transport sent to another EU state. An occasional return may still be needed, for example for some EU purchases ([what the KOR means](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/hoe_werkt_de_btw/kleineondernemersregeling/wat-betekent-meedoen-met-de-kleineondernemersregeling)). Joining ends an article 23 licence, rules out taxed letting of real estate and cannot be combined with the import scheme (Invoerregeling); screen that incompatibility for domestic KOR as well as EU-KOR.
- **Joining**: only after VAT registration, online. It takes effect at the earliest from the next quarter or return period, allowing 4 weeks' processing time. To join from 1 January 2027, the application must arrive by 3 December 2026. Keep filing returns until the letter with the final start date arrives, usually within 8 weeks ([joining the KOR](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/aanmelden-kor)). The law: the exemption applies from the first return period that starts at least 4 weeks after the Belastingdienst receives the notice ([Wet OB 1968 art. 25a(5)](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml)).
- **Leaving** ([leaving the KOR](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/afmelden-kor)): if turnover goes above €20,000 in a calendar year, the exemption ends immediately. The supply that takes turnover over the limit is itself taxed in full, and the business must deregister at once. A voluntary exit takes effect only from the first day of a return period; apply at least 4 weeks ahead. After leaving, the business cannot rejoin for the rest of that calendar year and the next year ("gedurende het resterende kalenderjaar en het daaropvolgende kalenderjaar", art. 25a(9)). **Law versus page on a voluntary exit:** the Belastingdienst page says the first day of a return period; art. 25a(7) says a voluntary exit takes effect on the first day of the next **calendar quarter** that starts at least 4 weeks after the notice. For a monthly filer the two can differ; follow the law and point the client to the difference.
- **EU-KOR (since 1 January 2025)**: a Dutch-established business can choose exemption in one or more other EU states if its EU-wide turnover (including the Netherlands) is not more than €100,000 in this year and last year, it stays under each chosen state's national threshold, and it does not use the import scheme (Invoerregeling). It sends a prior notification to the inspector, gets an individual number with the suffix "EX" ([Wet OB 1968 art. 25c(1)](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml)) and uses exemption only from the inspector’s notification or confirmation of the relevant EX identification under art. 25c(3), not from merely sending the prior notification. File each quarterly turnover report (opgaaf kwartaalomzet) within one month after quarter-end, including the required nil/all-state amounts under art. 25e(1)–(2). Above €100,000 it must deregister at once ([EU-KOR](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/kleineondernemersregeling-in-de-europese-unie-eu-kor)); the law gives 15 working days to notify the inspector of the overshoot and simultaneously report current-quarter turnover through the overshoot date (art. 25e(3)). Each state's national threshold and tolerance differ, so check that state's rules. The mirror image: a business established in another EU state can use the Dutch KOR only if both its Dutch turnover is not more than €20,000 and its EU-wide turnover is not more than €100,000 ("mits tevens aan de voorwaarde is voldaan dat de jaaromzet in de Unie niet meer bedraagt dan € 100.000", art. 25a(1) and (2)).

## Worked cases

Cases one to four use the Belastingdienst's published example figures, with arithmetic recomputed. Case seven explicitly reuses a dated official example. Cases nine and ten are illustrative figures with `oa-check` blocks that CI recomputes. The other cases are illustrative decision checks.

### Case 1: a simple quarterly return, 2026 ([step-by-step](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/ik-moet-btw-aangifte-doen-hoe-vul-ik-die-in))

A jewellery maker files quarterly. Domestic sales at 21% are €5,000 excluding VAT, so the VAT is €1,050. Purchases for the business are €1,000 excluding VAT, with €210 VAT on valid invoices.
- 1a: turnover €5,000, VAT €1,050. Rubrieken 3 and 4: nothing.
- 5a (calculated): €1,050. 5b: €210.
- Amount to pay: €1,050 − €210 = €840. For Q3 2026 it must be filed and paid by 31 October 2026 ([deadlines](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/uiterste-aangifte-en-betaaldatums)).

### Case 2: car private use with no mileage record ([car](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/btw_en_de_auto/privegebruik_auto_van_de_zaak))

The catalogue price is €45,000 including VAT and bpm. All VAT on purchase, maintenance and use was deducted, and there is no mileage record. The following figures are conditional on the applicable first-use/flat-rate regime, the deducted-VAT cap and absence of other adequate private-use evidence; they do not establish those facts or a final liability by themselves.
- Full year: 2.7% × €45,000 = €1,215, declared in 1d in the last return of the year, with "0" in the left column.
- Car bought on 1 September: only 4 of 12 months count, so the charge is 4/12 of €1,215, which is €405.
- In a separate full-year variant, 40% of use is for exempt turnover and only 60% of purchase/use VAT was deductible; the charge is therefore 60% of €1,215, or €729. This is not combined with the part-year variant.

### Case 3: the cap on the car charge ([car](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/btw_en_de_auto/privegebruik_auto_van_de_zaak))

A used car was bought last year for €18,150, with a catalogue price of €75,000. Purchase VAT of €3,150 was deducted. This year €210 VAT on maintenance and €525 on use were deducted, and there is no mileage record.
- Normal charge: 2.7% × €75,000 = €2,025.
- Cap: €210 + €525 + 1/5 × €3,150 = €1,365. **€1,365 on the stated flat-rate/cap assumptions.** Establish the applicable first-use rule and other adequate private-use evidence before treating this as the amount to declare.

### Case 4: all-in hotel price, 2026 ([news, 30 October 2025](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/berichten/nieuws/btw-logies))

The market value of a weekend stay for two is €280 and of breakfast €70, together €350. Accommodation is 280/350 = 80% and breakfast is 20%. An all-in price of €150 excluding VAT splits into €120 at 21% (accommodation) and €30 at 9% (breakfast). The VAT is therefore €25.20 plus €2.70 = €27.90, entered as €120 and €25.20 in 1a and €30 and €2.70 in 1b (rounded to whole euros on the return).

### Case 5: correcting an error ([correcting a return](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/aangifte_corrigeren))

- In the Q2 2026 return the client under-claimed €100 input VAT. Add €100 to 5b in the Q3 2026 return; no form is needed.
- In February 2026 the client finds that 2025 sales VAT was understated by €4,000. That is more than €1,000, so a Suppletie is compulsory, within 8 weeks. Filed before 1 April 2026 (within 3 months after 2025), it attracts **no belastingrente**. The client then waits for the additional assessment (naheffingsaanslag) before paying. If the Belastingdienst finds the error first, a penalty can follow. Not filing a suppletie can lead to a vergrijpboete.

### Case 6: late payment penalty, 2026 ([late payment](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/u_betaalt_niet_te_laat_of_te_weinig))

A Q1 2026 return showing €10,000 VAT was filed on time, but the money was credited on 20 May 2026, after the 7-day grace period. Penalty: 3% × €10,000 = €300 (within the €50 minimum and €6,709 maximum). If the return had also arrived after the grace period, a separate €82 late-filing penalty would apply as well.

### Case 7: crossing the KOR limit ([leaving the KOR](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/afmelden-kor))

This is the Belastingdienst's own 2024 example; the rule is unchanged for 2026. A KOR participant has turnover of €19,750 on 15 September. The next day it receives a €500 advance, which takes turnover over €20,000. The exemption lapses from 16 September. The €500 advance is fully taxable, and the business deregisters with effect from 16 September. It cannot rejoin for the rest of that year and the next year.

### Case 8: services to a German business and software from an Irish supplier

Assume a Dutch consultant making only taxed supplies, a German business customer with a validated VAT id, and an ordinary B2B consultancy service performed in Q3 2026. The consultant also receives a valid reverse-charge invoice from an Irish supplier for a business-only online subscription; no exemption, special place-of-supply rule or fixed-establishment exception applies. Before the sale, the consultant checks the German customer's VAT id (the Belastingdienst's btw-id check page explains how).
- Consultancy: no Dutch VAT. The turnover goes in 3b for the quarter in which the service was performed, and on the ICP listing for that period, due within 1 month after the period ([ICP notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting-digitale-opgaaf-intracomm-pres-ob1291t62fd.pdf)).
- Irish subscription: the value goes in 4b with the VAT the client calculates at the Dutch rate; the same VAT is deductible in 5b on these assumptions. Net result nil because the business-only subscription supports only taxed supplies ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)).

### Case 9: bicycle shop, Q3 2026 quarterly return with an EU purchase

A Dutch bicycle shop sells bicycles for €18,000 excluding VAT in Q3 2026 (21%, box 1a) and does repairs for €2,000 (bicycle repairs are Table I post b4, 9%, box 1b). It buys parts for €1,000 from a German supplier, who invoices at 0% and ships them to the Netherlands. That is an intra-EU acquisition (Wet OB 1968 art. 17a): the shop declares 21% in 4b and deducts the same amount in 5b. Its Dutch purchase invoices carry €1,260 of VAT.

Output VAT is €3,780 in 1a, €180 in 1b and €210 in 4b, so 5a is €4,170. Input VAT in 5b is €1,260 plus €210, so €1,470. The shop pays €2,700. Return and payment must be received by 31 October 2026.

```oa-check
name: Netherlands Q3 2026 return, bicycle shop with an EU purchase
inputs:
  sales_21: 18000
  repairs_9: 2000
  eu_parts: 1000
  domestic_input_vat: 1260
steps:
  - box_1a_vat: sales_21 * 0.21
  - box_1b_vat: repairs_9 * 0.09
  - box_4b_vat: eu_parts * 0.21
  - box_5a: box_1a_vat + box_1b_vat + box_4b_vat
  - box_5b: domestic_input_vat + box_4b_vat
  - payable: box_5a - box_5b
expected:
  box_1a_vat: 3780
  box_1b_vat: 180
  box_5a: 4170
  box_5b: 1470
  payable: 2700
```

### Case 10: B&B, Q1 2026, the accommodation rate change, a small correction and a late payment

A B&B files quarterly. In Q1 2026 it sells room nights for €12,000 excluding VAT. For the arithmetic below, that current-period taxable base must exclude the €4,000 advance already declared in 2025. If it includes the prepaid stays, reconcile the allocation first; the following result is not usable unchanged. From 1 January 2026 these are at 21% (box 1a). It sells breakfast separately for €1,500, which stays at 9% as food (box 1b). Its input VAT is €600.

In December 2025 guests prepaid €4,000 excluding VAT for stays in February 2026. The B&B charged and declared 9% on that in its Q4 2025 return. Because the stay is in 2026, the rate is 21% even though the money came in 2025 ([accommodation rate](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-logies)). The shortfall is 12% of €4,000, so €480. That is €1,000 or less, so no Suppletie is needed: the B&B adds it to its next return (Q1 2026) in the box where it belongs.

The Q1 return shows €2,520 plus €135 plus €480, less €600 input VAT: €2,535 to pay by 30 April 2026. The return arrives on time, but the money reaches the Belastingdienst on 11 May 2026, after the 7 days' grace. The unrounded 3% calculation on €2,535 is €76.05, above the €50 minimum and below the €6,709 maximum; this is arithmetic only. For the final assessed penalty rounding: Check this point with one of our partner accountants. ([late payment](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/u_betaalt_niet_te_laat_of_te_weinig)).

```oa-check
name: Netherlands Q1 2026 B&B with the logies change, a correction and a late-payment penalty
inputs:
  rooms: 12000
  breakfast: 1500
  prepaid_2025: 4000
  input_vat: 600
  suppletie_threshold: 1000
steps:
  - box_1a_vat: rooms * 0.21
  - box_1b_vat: breakfast * 0.09
  - shortfall: prepaid_2025 * (0.21 - 0.09)
  - over_threshold: max(0, shortfall - suppletie_threshold)
  - payable: box_1a_vat + box_1b_vat + shortfall - input_vat
  - penalty: min(6709, max(50, payable * 0.03))
expected:
  box_1a_vat: 2520
  box_1b_vat: 135
  shortfall: 480
  over_threshold: 0
  payable: 2535
  penalty: 76.05
```

If the shortfall had been more than €1,000, the B&B would have filed a Suppletie for 2025 within 8 weeks of finding it. Filed before 1 April 2026, it carries no belastingrente.

### Case 11: correcting a nil-result Suppletie ([correcting a return](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/aangifte_corrigeren))

A submitted correction changes reported turnover but produces neither VAT payable nor a refund. The business later discovers that the turnover allocation still needs amendment. No decision is issued for the nil-result correction: fill in and submit the correction form again. Do not wait for a decision that will not arrive. Where a refund decision or additional assessment is issued, use the objection route instead.

### Case 12: which should I choose, the KOR or normal VAT? ([KOR conditions](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/kor-voorwaarden); [joining the KOR](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/aanmelden-kor), read 2026-11-23)

A Dutch sole trader expects turnover of €18,000 at 21%, this year and last year under the €20,000 limit, and pays €1,200 of VAT on costs a year. In the KOR the business charges no VAT, files no normal returns and reclaims nothing. The amounts kept below are cash retained before purchase costs, rather than net profit.

- **Customers are businesses that deduct VAT.** The price stays €18,000 net. Normal VAT: the customer pays €21,780, the business pays over €3,780 less €1,200 and keeps €19,200. KOR: it keeps €18,000. Normal VAT is €1,200 better. The deciding figure is the input VAT.
- **Customers are consumers paying €18,000 all in.** Normal VAT: output VAT is 18,000 x 21/121 = €3,123.97, less €1,200 is €1,923.97 payable, and the business keeps €16,076.03. KOR: it keeps €18,000. The KOR is €1,923.97 better. The deciding figure is the net VAT payable.
- **Before joining,** count the lock: after leaving, the business cannot rejoin for the rest of that calendar year and the next. An earlier deduction on investment goods may need revision. A quarterly filer joining from 1 January 2027 needs the application in by 3 December 2026.

```oa-check
name: KOR against normal VAT, EUR 18,000 turnover
inputs:
  turnover: 18000
  input_vat: 1200
steps:
  - keep_b2b_normal: turnover + input_vat
  - b2b_gain_normal: keep_b2b_normal - turnover
  - output_consumer: round(turnover * 21 / 121, 2)
  - payable_consumer: output_consumer - input_vat
  - keep_consumer_normal: turnover - payable_consumer
  - consumer_gain_kor: turnover - keep_consumer_normal
expected:
  b2b_gain_normal: 1200
  output_consumer: 3123.97
  payable_consumer: 1923.97
  keep_consumer_normal: 16076.03
  consumer_gain_kor: 1923.97
```

### Further decision checks

- **First-year adjustment:** an investment's actual first-year taxable use differs from the initial deduction assumption. Reconcile the first-use and year-end deduction; do not apply the later-year tolerance to suppress this adjustment. [Investment revision](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/belaste_en_vrijgestelde_omzet/inschatting_van_het_gebruik2/herziening_aftrek_bij_investeringsgoederen2/herziening_aftrek_bij_investeringsgoederen)
- **Employee car contribution:** a contribution demonstrably covers the attributable private-use costs. Account for VAT on that contribution; do not automatically substitute the flat-rate correction. [Car private use](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/btw_en_de_auto/privegebruik_auto_van_de_zaak)
- **Business cessation:** goods on which VAT was deducted transfer to private ownership when the business stops. Report the applicable VAT in that period; do not wait for the final calendar-year return. [Return notes](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)

## When to refuse or refer

- **KOR participant**: no normal return is due. Help only with the decision to join or leave, the turnover test and occasional returns. Refer any revision of earlier deductions caused by joining.
- **Business not established in the Netherlands**: it uses different notes and later deadlines ([deadlines](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/uiterste-aangifte-en-betaaldatums)). A fiscal representative may be required ([fiscal representative](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/fiscaal_vertegenwoordiger)). Refer.
- **Fiscal unity for VAT (fiscale eenheid)**: one combined return and special login rules. Refer.
- **Unresolved partial-exemption classifications, alternative allocation evidence or special applications**: hold the affected result. The ordinary allocation and review method above remains usable on established facts; property and investment-service calculations retain their separate holds.
- **Real estate**: sale or letting of buildings, the option for taxed letting, new buildings, major renovations (investment services of €30,000 or more from 2026), and revision of immovable property. Refer.
- **Cash VAT scheme timing, margin scheme, travel agency scheme, sports canteen flat rate or specialist agricultural VAT questions**: refer for the applicable method; do not import ordinary invoice-based timing.
- **OSS (One Stop Shop) and import scheme returns**: these are separate returns and are not covered here. Refer.
- **Imports** without an article 23 licence, call-off stock, and new or nearly new means of transport supplied abroad to non-VAT customers: refer. The last category can be an intra-EU supply despite no customer VAT id; follow the official invoice-copy and letter reporting route instead of inserting a fictitious customer VAT id into ICP.
- **Suspected VAT fraud** in the supply chain (for example carousel fraud): if the client knew or should have known, deduction can be refused. Refer at once ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)).
- **Caribbean Netherlands (Bonaire, Sint Eustatius, Saba)**: outside the Dutch VAT return. Refer.
- **Penalty decisions, a vergrijpboete, objections or a dispute with the Belastingdienst**: refer to a Dutch belastingadviseur.
- **Income tax or corporate income tax questions**: use the skills for those taxes.
- **No invoices at all**: do not claim input VAT from a bank statement alone. Ask for the invoices.

## Filing and payment

### Deadlines for 2026 periods ([deadlines](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/uiterste-aangifte-en-betaaldatums))

Monthly and quarterly returns are due, and must be paid, by the last day of the month after the period ("uiterlijk op de laatste dag van de maand die volgt op het kwartaal of de maand"). The statute sets the return term at not less than one month after the end of the period ([AWR art. 10(2)](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002320/2026-01-01_1/xml/BWBR0002320_2026-01-01_1.xml)) and payment within one month after the end of the period (AWR art. 19(1)). An annual return is due before 1 April of the next year ([what to consider](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken)). The date that counts is the date of receipt; for payment, the date the money reaches the Belastingdienst's account.

| Period | Return and payment must be received by |
| --- | --- |
| Q1 2026 | 30 April 2026 |
| Q2 2026 | 31 July 2026 |
| Q3 2026 | 31 October 2026 |
| Q4 2026 | 31 January 2027 |
| Month (for example August 2026) | 30 September 2026 (the last day of the next month) |
| December 2026 | 31 January 2027 |
| Year 2026 | 31 March 2027 |

The earliest software submission window: Check this point with one of our partner accountants. An **extension** is given only for a serious calamity, requested in writing ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)).

### Returns for 2025 being dealt with now

- Q4 2025 and December 2025 returns were due by 31 January 2026, and the 2025 annual return by 31 March 2026 ([deadlines](https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/uiterste-aangifte-en-betaaldatums)). If one is still missing, file it now; determine any penalty for its actual default date and apply the interest rules below.
- Errors in 2025 returns above €1,000 need a Suppletie. It is interest-free only if sent within 3 months after 2025, that is before 1 April 2026. After that, belastingrente runs from 1 January 2026 until 14 days after the date of the additional assessment, so apply 5% only to interest days falling in 2026. If the period extends into a later year, split it at the rate change and establish the rate for that later period; do not carry 5% forward automatically. The 2025 rate of 6.5% applied to interest days in 2025, for example on 2024 VAT ([tax interest on VAT](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/belastingrente_betalen_bij_loonbelasting_btw_en_overdrachtsbelasting); [tax interest rates](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/overzicht_percentages_belastingrente)). Corrections are possible up to 5 years after the year, so 2025 can be corrected until the end of 2030 (the Belastingdienst's example: 2024 until the end of 2029).
- Accommodation supplied in 2025 was still at 9%; stays from 1 January 2026 are at 21%.

### How to pay ([paying or receiving VAT](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw_betalen))

- No assessment is issued; the business pays the amount itself. Pay to IBAN NL04 RABO 0200 1122 44 in the name of "Belastingdienst" (BIC RABONL2U), always with the payment reference (betalingskenmerk). The Belastingdienst moved from ING to Rabobank on 1 May 2026, so update any old payment templates.
- iDEAL or Wero can be used from the return in Mijn Belastingdienst Zakelijk within the payment term for amounts up to €50,000, provided the bank supports the method and the account has sufficient funds. An available payment link does not extend the deadline.
- **Refunds**: a letter within 8 weeks of receipt, and the money within 1 week of that letter. An unpaid refund from an earlier period can be requested as an offset by letter; also request an extension for the current payment. The offset request does not automatically suspend the payment obligation.
- **Tax interest (belastingrente)**: charged on late payment and on additional assessments, from 1 January after the tax year. None is charged if the client voluntarily corrects within 3 months after the year, or pays late but within 3 months after the year ([tax interest on VAT](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/belastingrente_betalen_bij_loonbelasting_btw_en_overdrachtsbelasting)). Statute: interest is charged on an additional assessment for VAT set after the end of the calendar or financial year (AWR art. 30h(1)); it runs from the day after that year until the day before the assessment becomes collectable, which the Belastingdienst puts at 14 days after its date (art. 30h(2)); no interest when the assessment follows a request made within 3 months after the year (art. 30h(4)), and a suppletie counts as such a request (art. 30h(7)); late payment before any assessment is also charged interest, running until the payment date, unless paid within 3 months after the year (art. 30h(5)); the rate is set by decree (art. 30hb) ([AWR](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002320/2026-01-01_1/xml/BWBR0002320_2026-01-01_1.xml)). The Belastingdienst computes the interest on 30-day months and a 360-day year ("30 dagen per maand en 360 dagen per jaar") and rounds the result down to whole euros ([tax interest on VAT](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/belastingrente_betalen_bij_loonbelasting_btw_en_overdrachtsbelasting)).
- **Objection**: within 6 weeks of the date of an additional assessment or refund decision, or within 6 weeks of paying on the return ([notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf)).

### Corrections (suppletie) ([correcting a return](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/aangifte_corrigeren))

- €1,000 or less: put it in the next return, in the box where it normally belongs.
- More than €1,000: a Suppletie form in Mijn Belastingdienst Zakelijk, as soon as possible and at the latest within 8 weeks of finding the error ("niet later dan acht weken nadat de belastingplichtige de onjuistheid of onvolledigheid heeft geconstateerd"), and before the business knows or should suspect that the inspector has found or will find the error. It can cover one period or a whole year. The duty covers returns of the last 5 calendar years ([Uitvoeringsbesluit OB 1968 art. 15](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002633/2026-01-01_0/xml/BWBR0002633_2026-01-01_0.xml), made under AWR art. 10a), so 2026 can be corrected until the end of 2031.
- If VAT was overpaid, a refund decision usually follows within 8 weeks. If VAT was underpaid, wait for the additional assessment (naheffingsaanslag), usually within 8 weeks, and pay that.
- To change a Suppletie already sent, normally wait for the refund decision or additional assessment and object to that decision within 6 weeks. **Exception:** if the submitted correction produces neither VAT payable nor a refund, no decision is issued. To amend that nil-result correction, fill in and submit the correction form again.

### ICP listing deadlines (Dutch-established businesses) ([ICP notes 2026](https://download.belastingdienst.nl/belastingdienst/docs/toelichting-digitale-opgaaf-intracomm-pres-ob1291t62fd.pdf))

The listing must be received within 1 month after the chosen period: quarterly by 30 April, 31 July, 31 October and 31 January of the next year; monthly by the end of the next month. Annual ICP needs permission. A combined goods/services listing follows the goods-period rules, rather than the services-only quarterly option. A late or wrong listing can bring a penalty and loss of the 0% rate.

### How to file in Mijn Belastingdienst Zakelijk and pay, step by step

**What you need first:** the VAT number, the login below, the sales and purchase records for the period, the compliant invoices behind box 5b, and the return period and deadline in your account.

1. **Get the right login.** A sole trader or zzp'er logs in with DigiD. A company or other organisation, a fiscal unity, or an intermediary uses eHerkenning. A sole trader authorises a helper at machtigen.digid.nl; an intermediary for a business uses a ketenmachtiging ([Belastingdienst: help logging in](https://www.belastingdienst.nl/wps/wcm/connect/nl/home/content/hulp-inloggen-belastingdienst-zakelijk), read 2026-11-23).
2. **Log in to Mijn Belastingdienst Zakelijk and open the return for the period** ([Belastingdienst: filling in and sending](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/hoe-btw-aangifte-invullen-en-versturen), read 2026-11-23).
3. **Fill in the boxes:** 1a, 1b, 1d, 1e, 2a, 3a, 3b, 3c, 4a, 4b and 5b, using the method above, in whole euros. Let the program calculate the total. Enter a nil return with no activity.
4. **In the last return of the year, add the annual adjustments,** such as private use ([Belastingdienst: filling in and sending](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/hoe-btw-aangifte-invullen-en-versturen), read 2026-11-23).
5. **Send it.** You get a receipt (ontvangstbevestiging) in Mijn Belastingdienst Zakelijk; a tax adviser gets it digitally. Filing through accounting software or a tax service provider is also allowed ([Belastingdienst: filling in and sending](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/hoe-btw-aangifte-invullen-en-versturen), read 2026-11-23).
6. **Pay without waiting for an assessment.** After login you see the last payment date. Transfer to IBAN NL04 RABO 0200 1122 44, name Belastingdienst, with the betalingskenmerk. Without it the payment cannot be processed. Find it in Mijn Belastingdienst Zakelijk, in the return, or with Zoekhulp betalingskenmerk or the Btw-Alert app. A return filed there can also be paid by iDEAL or Wero ([Belastingdienst: paying or receiving VAT](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw_betalen), read 2026-11-23). The money must be on the account by the date, so allow a few days for your bank ([Belastingdienst: filling in and sending](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/hoe-btw-aangifte-invullen-en-versturen), read 2026-11-23).
7. **If it is a refund,** a letter comes within 8 weeks of the Belastingdienst receiving the return, and the money within 1 week of that letter's date ([Belastingdienst: paying or receiving VAT](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw_betalen), read 2026-11-23).
8. **File the ICP listing** for box 3b if it applies, by the date under "ICP listing deadlines".
9. **To correct it:** EUR 1,000 or less goes in the next return; more goes on a Suppletie form in Mijn Belastingdienst Zakelijk, within 8 weeks of finding the error ([Belastingdienst: correcting a return](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/aangifte_corrigeren), read 2026-11-23, and "Corrections" above).

**Stop and get a professional when:** anything under "When to refuse or refer" applies.

## Sources

The official sources below were read on 23 November 2026 within the provisions used here; the completed reads are reused. Current return notes replace the retired PDF URL. No authenticated tax account or whole-law read is claimed. The payment page and current deadline page were checked again on 26 November 2026; the saved 2026 deadline table supports the earlier periods. Matching official consolidated XML copies of the cited VAT Act, VAT implementing decree and AWR provisions were compared on 26 November 2026; the legal wording is unchanged.

| Official source | Date read |
|---|---|
| https://download.belastingdienst.nl/belastingdienst/docs/toelichting_bij_btw_aangifte_ob0731t63fd.pdf | 2026-11-23; October return notes, Dutch-established pages 3–16 (completed read reused) |
| https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml | 2026-11-23 legal read reused; 2026-11-26 matching XML passages compared; Wet OB cited articles and Table I; bounded provisions only (completed read reused) |
| https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002633/2026-01-01_0/xml/BWBR0002633_2026-01-01_0.xml | 2026-11-23 legal read reused; 2026-11-26 matching XML passages compared; Decree articles 15, 15a, 24b, 24ba and 24bb (completed read reused) |
| https://wetten.overheid.nl/BWBR0002634/2026-01-01 | 2026-11-23; Regulation articles 11, 12, 13, 13a and 33b (completed read reused) |
| https://wetten.overheid.nl/BWBR0002636/ | 2026-11-23; BUA text, articles 1 and 4 (completed read reused) |
| https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002320/2026-01-01_1/xml/BWBR0002320_2026-01-01_1.xml | 2026-11-23 legal read reused; 2026-11-26 matching XML passages compared; AWR cited deadline, penalty and interest provisions only (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-identificatienummer-en-omzetbelastingnummer | 2026-11-23; Authority page: btw identificatienummer en omzetbelastingnummer (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-id-controleren | 2026-11-23; Authority page: btw id controleren (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/hoe_werkt_de_btw/kleineondernemersregeling/wat-betekent-meedoen-met-de-kleineondernemersregeling | 2026-11-23; Authority page: wat betekent meedoen met de kleineondernemersregeling (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/wijziging-aangiftetijdvak-btw | 2026-11-23; Authority page: wijziging aangiftetijdvak btw (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/laatste-btw-aangifte-van-het-jaar | 2026-11-23; Authority page: laatste btw aangifte van het jaar (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken | 2026-11-23; Authority page: btw aangifte waar moet u aan denken (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/zakendoen_met_het_buitenland/goederen_en_diensten_naar_andere_eu_landen/opgaaf_icp/opgaaf_icp | 2026-11-23; Authority page: opgaaf icp (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw-aangifte-waar-moet-u-aan-denken/hoe-btw-aangifte-invullen-en-versturen | 2026-11-23; Authority page: hoe btw aangifte invullen en versturen (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/ik-moet-btw-aangifte-doen-hoe-vul-ik-die-in | 2026-11-23; Authority page: ik moet btw aangifte doen hoe vul ik die in (completed read reused) |
| https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002629/2026-01-01_0/xml/BWBR0002629_2026-01-01_0.xml | 2026-11-23 legal read reused; 2026-11-26 matching XML passages compared; Table I reused from the full-law capture, not a second read (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/tarieven_en_vrijstellingen/goederen_9_btw | 2026-11-23; Authority page: goederen 9 btw (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/tarieven_en_vrijstellingen/diensten_9_btw | 2026-11-23; Authority page: diensten 9 btw (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-logies | 2026-11-23; Authority page: btw logies (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/berichten/nieuws/btw-logies | 2026-11-23; Authority page: btw logies (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/u_doet_geen_of_te_laat_aangifte | 2026-11-23; Authority page: u doet geen of te laat aangifte (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/uitzonderlijke_of_bijzondere_situaties | 2026-11-23; Authority page: uitzonderlijke of bijzondere situaties (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/u_betaalt_niet_te_laat_of_te_weinig | 2026-11-23; Authority page: u betaalt niet te laat of te weinig (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/overzicht_percentages_belastingrente | 2026-11-23; Authority page: overzicht percentages belastingrente (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/boetes/samenloop_betaal_en_aangifteverzuim | 2026-11-23; Authority page: samenloop betaal en aangifteverzuim (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/welke_btw_is_aftrekbaar/welke_btw_mag_u_niet_aftrekken | 2026-11-23; Authority page: welke btw mag u niet aftrekken (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/tarieven_en_vrijstellingen/vrijstellingen | 2026-11-23; Authority page: vrijstellingen (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/personeelsvoorzieningen_en_relatiegeschenken | 2026-11-23; Authority page: personeelsvoorzieningen en relatiegeschenken (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/belaste_en_vrijgestelde_omzet | 2026-11-23; Authority page: belaste en vrijgestelde omzet (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/privegebruik/gemengd_gebruik | 2026-11-23; Authority page: gemengd gebruik (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/belaste_en_vrijgestelde_omzet/inschatting_van_het_gebruik2/herziening_aftrek_bij_investeringsgoederen2/herziening_aftrek_bij_investeringsgoederen | 2026-11-23; Authority page: herziening aftrek bij investeringsgoederen (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/btw-aftrek-investeringsdiensten | 2026-11-23; Authority page: btw aftrek investeringsdiensten (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/btw_en_de_auto/privegebruik_auto_van_de_zaak | 2026-11-23; Authority page: privegebruik auto van de zaak (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/kor-voorwaarden | 2026-11-23; Authority page: kor voorwaarden (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/aanmelden-kor | 2026-11-23; Authority page: aanmelden kor (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/afmelden-kor | 2026-11-23; Authority page: afmelden kor (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/kleineondernemersregeling-in-de-europese-unie-eu-kor | 2026-11-23; Authority page: kleineondernemersregeling in de europese unie eu kor (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/btw/content/uiterste-aangifte-en-betaaldatums | 2026-11-23; Authority page: uiterste aangifte en betaaldatums (completed read reused); live page checked again 2026-11-26 |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/aangifte_corrigeren | 2026-11-23; Authority page: aangifte corrigeren (completed read reused) |
| https://download.belastingdienst.nl/belastingdienst/docs/toelichting-digitale-opgaaf-intracomm-pres-ob1291t62fd.pdf | 2026-11-23; ICP notes, Dutch-established reporting rules (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/fiscaal_vertegenwoordiger | 2026-11-23; Authority page: fiscaal vertegenwoordiger (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/belastingrente_betalen_bij_loonbelasting_btw_en_overdrachtsbelasting | 2026-11-23; Authority page: belastingrente betalen bij loonbelasting btw en overdrachtsbelasting (completed read reused) |
| https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aangifte_doen_en_betalen/btw_betalen | 2026-11-23; Authority page: btw betalen (completed read reused); live page checked again 2026-11-26 |
| https://www.belastingdienst.nl/wps/wcm/connect/nl/home/content/hulp-inloggen-belastingdienst-zakelijk | 2026-11-23; Public login and authorization sections; no authenticated account (completed read reused) |

For interest on a correction of €1,000 or less included in a return filed more than three months after the year: Check this point with one of our partner accountants.

The practical annual-return, car-flat-rate and payment-penalty-minimum figures above are supported by the cited Belastingdienst guidance. This Guide does not assert a separate read of the underlying original instruments.

Not yet confirmed: software-opening timing, small-correction interest, exceptional penalty aggregation and final penalty rounding are referred above and must not be used as tax conclusions. Check this point with one of our partner accountants.

Additional official-source read for the allocation extension: https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/zakelijk/btw/btw_aftrekken/belaste_en_vrijgestelde_omzet/inschatting_van_het_gebruik2/inschatting_van_het_gebruik; read 2026-12-10 for ordinary non-investment turnover/actual-use and per-investment-good context only. Existing article 11–13 legal reads are reused with their original dates.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-10. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `nl-vat-return` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/nl-vat-return. If neither is available, confirm every figure against the official source pages cited above before relying on it.
