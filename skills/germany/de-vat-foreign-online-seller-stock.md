---
name: de-vat-foreign-online-seller-stock
description: "Germany 2026 VAT for an online seller established outside the EU that keeps its own goods in a German warehouse (own, third-party or marketplace fulfilment) and sells from there. Covers why German VAT applies from the first sale with no threshold, the competent tax office by country, registration, the authorised recipient and why no fiscal representative is required, monthly or quarterly advance returns, the one-month extension and special prepayment, the annual return, marketplaces as deemed supplier and when the seller stays liable, distance sales from German stock to other EU consumers through Union OSS without the EUR 10,000 threshold, intra-EU stock transfers and the EC sales list, import VAT deduction, marketplace records and liability, and why the small-business exemption is not available. Trigger on: Amazon FBA Germany VAT, non-EU seller German VAT registration, foreign company stock in Germany, Pan-EU transfer, deemed supplier Germany, OSS from Germany, Finanzamt Bonn-Innenstadt, fiscal representative Germany."
version: 0.1
jurisdiction: DE
tax_year: 2026
last_updated: 2026-12-17
category: international
tier: 2
domain: vat-gst
type: situation-rules
# Approver: Michael Stiller, Steuerberater (German licensed tax advisor),
# Fradeco Deutsch-Französische Steuerberatungsgesellschaft mbH. Approval: PENDING.
# On approval set tier: 1, reviewed_by: Michael Stiller, reviewed_on: YYYY-MM-DD, and delete these comment lines.
---

# Germany: VAT for a foreign online seller with stock in Germany, 2026 v0.1

> **General reference only.** This skill is general tax reference material for AI-assisted workflows. It has not been reviewed for any specific business's facts. Do not rely on it to register, file, pay or take a position without review by a qualified professional in Germany.

**Quick answer.** A company established outside the EU that sells goods from stock held in Germany owes German VAT from its first sale. There is no threshold. It registers with the one tax office (Finanzamt) that German law assigns to its home country, files VAT returns (Umsatzsteuer-Voranmeldung) monthly or quarterly by the 10th of the following month, and files an annual return. A marketplace becomes the deemed supplier only for sales to consumers; the seller still files in Germany. Sales from German stock to consumers in other EU countries carry the destination country's VAT from the first euro, usually declared through Union OSS in Germany. No fiscal representative is required. Ask first: where the business is established, where the stock sits, which sales channels it uses, who the customers are, and who clears the goods through customs.

Related skills: [germany-vat-return](germany-vat-return.md) for the return boxes and payment, [de-vat-annual-and-special-schemes](de-vat-annual-and-special-schemes.md) for the annual return, surcharges and OSS filing mechanics, [eu-oss-digital](../global/cross-border/eu-oss-digital.md) for destination rates, [eu-ioss-gb-sellers](../eu/eu-ioss-gb-sellers.md) for goods shipped directly from outside the EU.

## Who this applies to

In scope: a business (company or sole trader) whose seat, management and any fixed establishments are all outside the EU. It owns goods that sit in Germany, in its own warehouse, a logistics provider's warehouse or a marketplace fulfilment centre, and it sells them to customers from there. Typical channels are a marketplace, its own web shop, or both.

Out of scope, use another skill or refer:

- Sellers established in an EU member state, or with a fixed establishment in the EU. Several rules below change for them (the EUR 10,000 threshold, the deemed-supplier rule, the OSS identification state).
- Goods shipped straight from outside the EU to the customer (Import OSS, consignments up to EUR 150). See [eu-ioss-gb-sellers](../eu/eu-ioss-gb-sellers.md).
- Services, digital products, new vehicles, goods installed or assembled for the customer, margin-scheme goods and excise goods (§ 3c(5) UStG).
- VAT rules of other EU countries where stock is also held. Each storage country applies its own registration law.

**Why stock in Germany triggers German VAT.** Storing goods is not itself a sale. But each sale from German stock is a supply of goods in Germany, because a supply is made where the transport to the customer begins ([§ 3(6) UStG](https://www.gesetze-im-internet.de/ustg_1980/__3.html)). Such supplies are taxable ([§ 1(1) no. 1 UStG](https://www.gesetze-im-internet.de/ustg_1980/__1.html)). Getting the goods into the warehouse creates its own German VAT events: an import (Einfuhr) when they come from outside the EU, or an intra-EU acquisition by transfer (innergemeinschaftlicher Erwerb) when they come from another EU country ([§ 1a(2) UStG](https://www.gesetze-im-internet.de/ustg_1980/__1a.html)).

**No threshold.** The small-business exemption (Kleinunternehmerregelung) covers only businesses established in Germany or the § 1(3) territories ([§ 19(1) UStG](https://www.gesetze-im-internet.de/ustg_1980/__19.html)), and in its cross-border form only businesses established elsewhere in the EU ([§ 19(4) UStG](https://www.gesetze-im-internet.de/ustg_1980/__19.html)). A seller established outside the EU cannot use either. German VAT is due from the first sale.

## Rates, bands and thresholds

Tax year 2026. Each row applies only under the condition stated.

| Item and condition | Figure | Official source |
|---|---|---|
| Standard rate on goods sold from German stock to German customers; the reduced rate only for goods listed in Anlage 2 (§ 12(2) no. 1) | 19%; 7% | [§ 12 UStG](https://www.gesetze-im-internet.de/ustg_1980/__12.html) |
| Small-business exemption, previous-year / current-year turnover limits; not available to a seller established outside the EU | EUR 25,000 / EUR 100,000; not available | [§ 19(1), (4) UStG](https://www.gesetze-im-internet.de/ustg_1980/__19.html) |
| Threshold below which intra-EU distance sales stay taxed in the dispatch country; applies only to a supplier established in just one EU member state, so never to a non-EU seller | EUR 10,000; not available | [§ 3c(4) UStG](https://www.gesetze-im-internet.de/ustg_1980/__3c.html) |
| Monthly advance returns when previous-year VAT exceeds | EUR 9,000 (VAT, not turnover) | [§ 18(2) UStG](https://www.gesetze-im-internet.de/ustg_1980/__18.html) |
| Tax office may release from advance returns when previous-year VAT is at most | EUR 2,000; release is discretionary | same |
| Optional monthly filing after a previous-year refund surplus above | EUR 9,000; January return by 10 February; binds for the year | [§ 18(2a) UStG](https://www.gesetze-im-internet.de/ustg_1980/__18.html) |
| Special prepayment (Sondervorauszahlung) for a monthly filer with the one-month extension | 1/11 of the previous year's advance payments | [§ 47 UStDV](https://www.gesetze-im-internet.de/ustdv_1980/__47.html) |
| EC sales list (Zusammenfassende Meldung) may be quarterly while intra-EU goods supplies, own transfers included, stay at or below this per quarter (current and previous four quarters) | EUR 50,000 | [§ 18a(1) UStG](https://www.gesetze-im-internet.de/ustg_1980/__18a.html) |
| Marketplace deemed-supplier rule for goods imported in consignments up to | EUR 150 (out of scope here) | [§ 3(3a) sentence 2 UStG](https://www.gesetze-im-internet.de/ustg_1980/__3.html) |

## The base

**1. Domestic sales from German stock.** A sale to a German consumer or a German business is taxed in Germany at 19% or 7%. The seller charges German VAT on business-to-business sales too. The German reverse charge does not cover an ordinary supply of goods by a foreign business: § 13b(2) no. 1 reaches only work deliveries (Werklieferungen) and services ([§ 13b(2) UStG](https://www.gesetze-im-internet.de/ustg_1980/__13b.html)). The seller is the person liable for the tax ([§ 13a(1) no. 1 UStG](https://www.gesetze-im-internet.de/ustg_1980/__13a.html)).

**2. Marketplace as deemed supplier.** A marketplace, platform or portal (elektronische Schnittstelle) that facilitates a sale is treated as if it had bought and resold the goods itself when all of these hold ([§ 3(3a) sentence 1 UStG](https://www.gesetze-im-internet.de/ustg_1980/__3.html); [Directive 2006/112/EC, Art. 14a(2)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)):

- the seller is not established in the EU;
- the buyer is not a business (a recipient under § 3a(5) sentence 1);
- the transport starts and ends inside the EU, for example from a German warehouse to a German or French consumer.

Then the marketplace owes the VAT on the sale to the consumer, and the transport is attributed to its sale ([§ 3(6b) UStG](https://www.gesetze-im-internet.de/ustg_1980/__3.html)). The seller's own sale to the marketplace takes place in Germany and is exempt ([§ 4 no. 4c UStG](https://www.gesetze-im-internet.de/ustg_1980/__4.html); [Directive Art. 136a](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). The exemption keeps the seller's right to deduct input VAT ([§ 15(3) no. 1(a) UStG](https://www.gesetze-im-internet.de/ustg_1980/__15.html), which covers exemptions in § 4 nos. 1 to 7). So the seller still files German returns: it reports the exempt sales and deducts its import VAT and other German input VAT. On the 2026 form these exempt sales fall under line 22, Kz 43 ("Umsätze nach § 4 Nummer 2 bis 7 UStG") ([2026 USt 1 A](https://www.bundesfinanzministerium.de/Content/DE/Downloads/BMF_Schreiben/Steuerarten/Umsatzsteuer/2025-12-29-vordruckmuster-USt-voranmeldung-2026.pdf?__blob=publicationFile&v=2)). The form's line text covers § 4 nos. 2 to 7, which includes § 4 no. 4c; the notes do not name this case separately.

**3. When the seller stays liable for the VAT.** The deemed-supplier rule does not apply, and the seller itself owes the VAT, when:

- the buyer is a business (business-to-business sales through the marketplace);
- the seller sells through its own web shop or another channel that is not a facilitating marketplace;
- the seller is established in the EU (outside this skill);
- the platform does not "facilitate" the sale. German law defines this for liability purposes: a platform that sets none of the terms, takes no part in authorising payment and takes no part in ordering or delivery does not facilitate; nor does one that only processes payments, only lists or advertises goods, or only redirects buyers ([§ 25e(6) UStG](https://www.gesetze-im-internet.de/ustg_1980/__25e.html)).

A marketplace's own invoice or report does not settle the legal position. Check each sale against the conditions above.

**4. Distance sales from German stock to consumers in other EU countries.** Where the seller itself makes the sale (own shop, or a channel outside point 2), goods sent from Germany to a consumer in another EU country are taxed where the transport ends ([§ 3c(1) UStG](https://www.gesetze-im-internet.de/ustg_1980/__3c.html); [Directive Art. 33(a)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). The EUR 10,000 threshold that keeps small sellers on home-country VAT needs a seat or establishment in just one EU member state ([§ 3c(4) UStG](https://www.gesetze-im-internet.de/ustg_1980/__3c.html); [Directive Art. 59c](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). A non-EU seller has none, so destination VAT applies from the first euro. The seller either registers in each destination country or uses Union OSS (see Deadlines and filing). In the German advance return these sales go in line 36, Kz 45, as supplies whose place is not in Germany ([2026 USt 1 E, notes to line 36](https://www.bundesfinanzministerium.de/Content/DE/Downloads/BMF_Schreiben/Steuerarten/Umsatzsteuer/2025-12-29-vordruckmuster-USt-voranmeldung-2026.pdf?__blob=publicationFile&v=2)).

**5. Moving own stock between EU countries.** Sending own goods from Germany to a warehouse in another EU country is treated as a supply against payment (innergemeinschaftliches Verbringen), with the seller as supplier ([§ 3(1a) UStG](https://www.gesetze-im-internet.de/ustg_1980/__3.html); [Directive Art. 17](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). It counts as an intra-EU supply ([§ 6a(2) UStG](https://www.gesetze-im-internet.de/ustg_1980/__6a.html)) and is exempt in Germany. The exemption is lost if the seller does not file the EC sales list, or files it wrong or incomplete for that supply ([§ 4 no. 1(b) UStG](https://www.gesetze-im-internet.de/ustg_1980/__4.html)). The EC sales list must show the seller's own VAT number in the destination country and the value moved ([§ 18a(6) no. 2, (7) no. 2 UStG](https://www.gesetze-im-internet.de/ustg_1980/__18a.html)). So the seller needs a VAT number there before the first transfer. This applies even though no customer and no money are involved. The destination country taxes the arrival as an acquisition under its own law.

Goods moved into Germany from another EU country are an intra-EU acquisition taxed in Germany ([§ 1a(2) UStG](https://www.gesetze-im-internet.de/ustg_1980/__1a.html)). The acquisition VAT is deductible in the same return ([§ 15(1) no. 3 UStG](https://www.gesetze-im-internet.de/ustg_1980/__15.html)); on the 2026 form, line 25 (Kz 89) and line 39 (Kz 61).

The call-off stock simplification ([§ 6b UStG](https://www.gesetze-im-internet.de/ustg_1980/__6b.html)) needs an existing agreement with a known buyer whose full name and address are known when the transport starts. Stock sent to a fulfilment centre to await unknown buyers does not meet that condition on the wording of § 6b(1) no. 1.

**6. Import VAT.** Goods brought into Germany from outside the EU bear import VAT (Einfuhrumsatzsteuer), collected by customs under customs rules ([§ 21(1), (2) UStG](https://www.gesetze-im-internet.de/ustg_1980/__21.html)). The business for which the goods were imported deducts the import VAT once it has arisen (entstanden), without waiting for payment ([§ 15(1) no. 2 UStG](https://www.gesetze-im-internet.de/ustg_1980/__15.html)); 2026 form line 40, Kz 62. The deciding question is for whose business the goods were imported, that is who had the power to dispose of them at import, not whose name appears in a freight booking. A forwarder or customs agent that clears the goods in its own name as indirect representative does not take the deduction away from the seller (Federal Fiscal Court (BFH), judgment of 20 July 2023, V R 13/21). The seller must stay identifiable as importer and owner in the forwarder's contract and invoices, and needs the import duty assessment (Einfuhrabgabenbescheid) or an equivalent customs document for every shipment to prove the deduction. A forwarder that buys the goods and resells them is different: then the forwarder, not the seller, had the power of disposal.

**7. Input VAT on costs.** German VAT charged by German suppliers (for example a German logistics provider) is deductible with a proper invoice ([§ 15(1) no. 1 UStG](https://www.gesetze-im-internet.de/ustg_1980/__15.html)); line 38, Kz 66.

## Deadlines and filing

**Competent tax office.** For a business with its seat, residence or management outside Germany, one tax office per home country handles VAT for all of Germany ([§ 21(1) sentence 2 AO](https://www.gesetze-im-internet.de/ao_1977/__21.html); [§ 1 UStZustV](https://www.gesetze-im-internet.de/ustzustv/__1.html)). Examples from the list:

| Seller established in | Tax office (Finanzamt) |
|---|---|
| United States | Bonn-Innenstadt |
| United Kingdom, Isle of Man | Hannover-Nord |
| Switzerland, Liechtenstein | Konstanz |
| Norway | Bremen |
| Turkey | Dortmund-Unna |
| Any country not on the list (for example China, Hong Kong, Canada, Australia, India) | Berlin International |

Source for every row: [§ 1(1), (2) UStZustV](https://www.gesetze-im-internet.de/ustzustv/__1.html). The list also covers the outer, overseas and self-governing territories of the listed states.

**Registration.** The seller applies to that tax office for tax registration (steuerliche Erfassung) before the first sale. The tax office issues a tax number (Steuernummer). The Federal Central Tax Office (Bundeszentralamt für Steuern, BZSt) issues the VAT ID (Umsatzsteuer-Identifikationsnummer) ([§ 27a UStG](https://www.gesetze-im-internet.de/ustg_1980/__27a.html)). Marketplaces need that VAT ID (see Cross-border points).

**Authorised recipient, not a fiscal representative.** A business without residence, seat or management in Germany, another EU state or the EEA must name an authorised recipient in Germany (Empfangsbevollmächtigter) with its application for tax registration ([§ 22f(1) last sentences UStG](https://www.gesetze-im-internet.de/ustg_1980/__22f.html)). The tax office can also ask for one at any time; without one, letters count as received one month after posting ([§ 123 AO](https://www.gesetze-im-internet.de/ao_1977/__123.html)). The duty sits in the marketplace rules: read with its position in § 22f, the reasons given in parliament and the administration's guidance, it applies to sellers who sell through a marketplace. A seller with only its own web shop names an authorised recipient when the tax office asks for one. In practice, naming one at registration avoids the question.

A fiscal representative (Fiskalvertreter) is not required. German law makes fiscal representation optional ("kann"), and only for a foreign business that makes exclusively exempt supplies in Germany and cannot deduct input VAT ([§ 22a(1) UStG](https://www.gesetze-im-internet.de/ustg_1980/__22a.html)). An online seller with taxable sales and input VAT does not meet those conditions, so § 22a is not even open to it. The EU Directive lets member states require a tax representative in some cases ([Art. 204](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)); the UStG contains no such requirement for these sellers.

**Advance returns.** The seller files advance VAT returns electronically and pays by the 10th day after each period ([§ 18(1) UStG](https://www.gesetze-im-internet.de/ustg_1980/__18.html)). The period is the calendar quarter, or the month when previous-year VAT exceeded EUR 9,000 ([§ 18(2) UStG](https://www.gesetze-im-internet.de/ustg_1980/__18.html)). A deadline falling on a Saturday, Sunday or public holiday moves to the next working day ([§ 108(3) AO](https://www.gesetze-im-internet.de/ao_1977/__108.html)).

For a seller that starts in Germany, the statute says monthly filing in the start year and the following year (§ 18(2) sentence 4). For the tax periods 2021 to 2026, that rule is replaced: a business starting in the current year uses its expected current-year VAT, and a business that traded for part of the previous year annualises that year's VAT (§ 18(2) sentence 6). A business that starts in 2026 has its whole start period (start year and following year) inside that window, so it does not fall back to monthly filing in 2027: its 2027 frequency follows its 2026 VAT, annualised for a part year (monthly only above EUR 9,000). A business that starts in 2027 or later files monthly in its start year and the following year under sentence 4, unless the suspension is extended.

**One-month extension (Dauerfristverlängerung).** On application the tax office extends both filing and payment by one month. It must refuse or revoke the extension if the tax claim appears at risk ([§ 46 UStDV](https://www.gesetze-im-internet.de/ustdv_1980/__46.html)). Apply by the original deadline of the first return the extension should cover ([§ 48(1) UStDV](https://www.gesetze-im-internet.de/ustdv_1980/__48.html)). A monthly filer must declare and pay a special prepayment of 1/11 of the previous year's advance payments, annualised for a part year or estimated for a start-up year ([§ 47 UStDV](https://www.gesetze-im-internet.de/ustdv_1980/__47.html)). While the extension runs, each year's prepayment is due by the statutory date of that year's first return, normally 10 February. It is credited in the last return of the year for which the extension applies ([§ 48(2), (4) UStDV](https://www.gesetze-im-internet.de/ustdv_1980/__48.html)). A quarterly filer gets the extension without a special prepayment.

**Annual return.** The seller also files an annual VAT return (Umsatzsteuererklärung) for the calendar year ([§ 18(3) UStG](https://www.gesetze-im-internet.de/ustg_1980/__18.html)). Without a tax adviser it is due seven months after the year ends ([§ 149(2) AO](https://www.gesetze-im-internet.de/ao_1977/__149.html)): for 2026 that is Monday 2 August 2027, because 31 July 2027 is a Saturday. A balance due is payable one month after the return reaches the tax office ([§ 18(4) UStG](https://www.gesetze-im-internet.de/ustg_1980/__18.html)). The later date for adviser-prepared returns and the foreign-business annex are in [de-vat-annual-and-special-schemes](de-vat-annual-and-special-schemes.md).

**Refunds.** A return showing a refund (for example import VAT larger than output VAT) takes effect only when the tax office agrees ([§ 168 AO](https://www.gesetze-im-internet.de/ao_1977/__168.html)). Agreement needs no form.

**EC sales list.** Due by the 25th day after each month in which the seller made intra-EU goods supplies, own transfers included. It may be quarterly while these stay at or below EUR 50,000 per quarter in the current and previous four quarters; once a quarter goes above that amount, monthly lists start from the month it is exceeded ([§ 18a(1), (6) UStG](https://www.gesetze-im-internet.de/ustg_1980/__18a.html)). It goes to the BZSt.

**Union OSS for distance sales from German stock.** A seller with no establishment in the EU whose goods are dispatched from Germany must use Germany as its identification state if it joins Union OSS; the notice goes to the BZSt ([§ 18j(1), (2) sentence 5 UStG](https://www.gesetze-im-internet.de/ustg_1980/__18j.html); [Directive Art. 369a(2)](https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1)). If goods are dispatched from Germany and from other EU countries, the seller may choose Germany and is bound for that year and the two following years (§ 18j(2) sentences 6 and 7). Notify before the start of the quarter from which OSS should apply (§ 18j(1) sentence 3). Participation covers all EU countries and all qualifying sales at once (§ 18j(1) sentence 4). The OSS return is quarterly, due with payment by the last day of the month after the quarter ([§ 18j(4) UStG](https://www.gesetze-im-internet.de/ustg_1980/__18j.html)). OSS deadlines do not move for weekends; see [de-vat-annual-and-special-schemes](de-vat-annual-and-special-schemes.md). OSS does not cover sales to German customers, business-to-business sales or own stock transfers. Those stay in the German return and the EC sales list.

## Penalties and interest

- **Late payment.** 1% of the overdue tax, rounded down to a multiple of EUR 50, for each started month ([§ 240(1) AO](https://www.gesetze-im-internet.de/ao_1977/__240.html)). No surcharge for up to three days' lateness, except for payment by cheque or cash handed in ([§ 240(3) AO](https://www.gesetze-im-internet.de/ao_1977/__240.html)).
- **Late filing.** Late-filing surcharges (Verspätungszuschlag) for advance and annual returns follow [§ 152 AO](https://www.gesetze-im-internet.de/ao_1977/__152.html); figures and conditions are in [de-vat-annual-and-special-schemes](de-vat-annual-and-special-schemes.md).
- **Missed EC sales list.** The exemption for an intra-EU supply or transfer is lost, so German VAT becomes due on it ([§ 4 no. 1(b) UStG](https://www.gesetze-im-internet.de/ustg_1980/__4.html)).
- **OSS exclusion.** Repeated late or missing OSS returns or records lead to exclusion from OSS ([§ 18j(6) UStG](https://www.gesetze-im-internet.de/ustg_1980/__18j.html)).
- **Marketplace removal.** A non-compliant seller can be reported to the marketplace by the tax office, after which the marketplace becomes liable unless it stops the seller's listings (see Cross-border points).

## Cross-border points

**Marketplace record-keeping (§ 22f UStG).** For sales it facilitates where the transport starts or ends in Germany, a marketplace must record the seller's full name and address, web address, the German VAT ID issued by the BZSt, the tax number if known, bank details if known, place of dispatch and destination, date and amount of the sale, a description of the goods and the order number if known ([§ 22f(1) UStG](https://www.gesetze-im-internet.de/ustg_1980/__22f.html)). It keeps these records for ten years and hands them to the tax office on request ([§ 22f(4) UStG](https://www.gesetze-im-internet.de/ustg_1980/__22f.html)). The current text relies on the German VAT ID. It contains no paper certificate of tax registration issued by the tax office; earlier versions did. The certificate left the law on 1 July 2021 (Annual Tax Act 2020 of 21 December 2020); since then the marketplace records the seller's German VAT ID instead.

**Marketplace liability (§ 25e UStG).** A marketplace is liable for VAT the seller did not pay on sales it facilitated ([§ 25e(1) UStG](https://www.gesetze-im-internet.de/ustg_1980/__25e.html)). This does not apply where the marketplace is itself the deemed supplier under § 3(3a). The marketplace escapes liability if the seller held a valid German VAT ID from the BZSt at the time of the sale, unless the marketplace knew, or should have known with ordinary commercial care, that the seller was not meeting its tax duties ([§ 25e(2) UStG](https://www.gesetze-im-internet.de/ustg_1980/__25e.html)). If the seller fails its duties in a material way, the tax office may tell the marketplace. From then on the marketplace is liable for later sales, unless it proves within the deadline set that the seller can no longer offer goods on it ([§ 25e(4) UStG](https://www.gesetze-im-internet.de/ustg_1980/__25e.html)). In practice this is why marketplaces ask for a German VAT ID and may block a seller after such a notice.

**Seller's own records.** The seller must keep records that show the tax and its basis ([§ 22(1) UStG](https://www.gesetze-im-internet.de/ustg_1980/__22.html)). OSS records are kept for ten years and supplied electronically on request (same paragraph).

**Stock in several EU countries (Pan-EU programmes).** Each country where stock is stored applies its own registration rules. Under German law each move out of Germany is a transfer with an EC sales list entry, and each move into Germany is an acquisition in the German return (see The base, point 5).

**Fixed establishment.** This skill assumes the seller has no fixed establishment in the EU. A fixed establishment would change the deemed-supplier rule, the threshold test and the OSS identification state. A warehouse run by a third party (for example marketplace fulfilment) is not a fixed establishment of the seller by default: that needs the seller's own staff there, or a lasting right to direct the operator's staff and equipment as if they were its own, or a warehouse the seller rents and runs itself ([Implementing Regulation (EU) No 282/2011, Art. 11](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32011R0282); CJEU C-605/12 Welmory, C-547/18 Dong Yang, C-333/20 Berlin Chemie, C-232/22 Cabot Plastics). A VAT registration alone never creates one. This is the VAT view only; income tax treats a goods warehouse differently.

## Two worked examples that recompute

### Example 1: A US seller's March 2026 return, own web shop

Assumed facts, not inferred from a bank statement: a US company with no EU establishment is registered with the Bonn-Innenstadt tax office. It files monthly in 2026 because its 2025 VAT was above EUR 9,000, without the one-month extension, and has notified Union OSS in Germany. In March 2026 it sells from its German warehouse through its own web shop:

- to German consumers: EUR 23,800 including VAT, so EUR 20,000 net and EUR 3,800 VAT at 19% (Kz 81);
- to a German business: EUR 5,000 net plus EUR 950 VAT. The seller charges the VAT; there is no reverse charge for goods (Kz 81);
- to French consumers: EUR 6,000 net, dispatched from Germany. French VAT applies from the first euro. At France's 20% standard rate (from [eu-oss-digital](../global/cross-border/eu-oss-digital.md)), EUR 1,200 goes in the Q1 OSS return to the BZSt, due Thursday 30 April 2026. The EUR 6,000 also goes in the German return, line 36, Kz 45, with no German VAT.

Goods released for free circulation in March for the seller's business carry import VAT of 19% on an import VAT base of EUR 10,000: EUR 1,900 (Kz 62). A German freight invoice shows EUR 285 VAT (Kz 66).

Kz 81 base is EUR 25,000 with EUR 4,750 VAT. Deductions are EUR 1,900 plus EUR 285. Kz 83 is EUR 2,565, due Friday 10 April 2026.

```oa-check
name: US seller, March 2026, own web shop, domestic B2C and B2B, OSS sale to France, import VAT
inputs:
  b2c_gross: 23800
  b2b_net: 5000
  rate: 19
  fr_net: 6000
  fr_rate: 20
  import_base: 10000
  freight_input_vat: 285
steps:
  - b2c_net: b2c_gross * 100 / (100 + rate)
  - kz81_base: b2c_net + b2b_net
  - output_vat: pct(kz81_base, rate)
  - import_vat_kz62: pct(import_base, rate)
  - kz83: output_vat - import_vat_kz62 - freight_input_vat
  - kz45: fr_net
  - oss_fr_vat: pct(fr_net, fr_rate)
expected:
  b2c_net: 20000
  kz81_base: 25000
  output_vat: 4750
  import_vat_kz62: 1900
  kz83: 2565
  kz45: 6000
  oss_fr_vat: 1200
```

### Example 2: Marketplace sales, and the decision on the one-month extension

Same seller. From May 2026 it sells only through a marketplace that facilitates the sales, all to consumers in Germany. Assume the conditions of § 3(3a) sentence 1 are met. The marketplace owes the VAT on the consumer sales. The seller's sales to the marketplace, EUR 40,000, are exempt under § 4 no. 4c and go in Kz 43 with no VAT. In May it imports goods with an import VAT base of EUR 16,000: import VAT EUR 3,040 (Kz 62). German input VAT on other invoices is EUR 190 (Kz 66). Kz 83 is minus EUR 3,230: a refund, effective once the tax office agrees (§ 168 AO).

**The decision: apply for the one-month extension or not?** Its 2025 advance payments totalled EUR 24,000, with no extension in 2025.

- *With the extension:* it declares and pays a special prepayment of EUR 24,000 / 11 = EUR 2,181.82 by Tuesday 10 February 2026. Each return moves one month later: May's is due Friday 10 July 2026 instead of Wednesday 10 June 2026. The EUR 2,181.82 is credited in the December 2026 return, due Wednesday 10 February 2027.
- *Without it:* no prepayment, and each return is due on the 10th of the following month.

The figure that decides is the direction of the monthly balance. In refund months the extension gains nothing, because the seller wants to file as early as it can, while the EUR 2,181.82 stays tied up for about a year. For a seller whose returns mostly show refunds, as after the switch to marketplace sales, not applying is the better choice. For a seller with payable months, as in Example 1 (EUR 2,565), the extension gives one month of cash on every payment at the cost of the prepayment.

```oa-check
name: Marketplace month with exempt supplies to the platform, refund, and the special prepayment
inputs:
  advance_payments_2025: 24000
  platform_supplies: 40000
  import_base: 16000
  rate: 19
  other_input_vat: 190
steps:
  - special_prepayment_2026: advance_payments_2025 / 11
  - kz43: platform_supplies
  - output_vat_may: platform_supplies * 0
  - import_vat_kz62: pct(import_base, rate)
  - kz83_may: output_vat_may - import_vat_kz62 - other_input_vat
expected:
  special_prepayment_2026: 2181.82
  kz43: 40000
  output_vat_may: 0
  import_vat_kz62: 3040
  kz83_may: -3230
```

## Ask the client first

1. Where is the business established: seat, management, and any branch, office, staff or warehouse of its own anywhere in the EU?
2. In which countries does it hold stock, since when, and does it move stock between them?
3. Which channels does it sell through (marketplace, own shop, wholesale), and what share of buyers are businesses?
4. How do the goods enter the EU: who files the customs declaration, under which delivery terms, and for whose business are the goods imported?
5. Its German VAT for the previous year, or the expected VAT for the current year, and any existing extension or OSS notice.
6. Any German or other EU VAT number it already holds, and the date of its first sale from German stock.

## Sources

| Source | URL | Read on |
|---|---|---|
| UStG § 3(1a), (3a), (6), (6b): transfers, deemed supplier, place of supply | https://www.gesetze-im-internet.de/ustg_1980/__3.html | 2026-12-17 |
| UStG § 3c(1), (4), (5): distance sales and the EUR 10,000 threshold | https://www.gesetze-im-internet.de/ustg_1980/__3c.html | 2026-12-17 |
| UStG § 1a(2): acquisition by transfer | https://www.gesetze-im-internet.de/ustg_1980/__1a.html | 2026-12-17 |
| UStG § 4 no. 1(b), no. 4c: exemptions and EC sales list condition | https://www.gesetze-im-internet.de/ustg_1980/__4.html | 2026-12-17 |
| UStG § 6a(2): transfer as intra-EU supply | https://www.gesetze-im-internet.de/ustg_1980/__6a.html | 2026-12-17 |
| UStG § 6b(1): call-off stock conditions | https://www.gesetze-im-internet.de/ustg_1980/__6b.html | 2026-12-17 |
| UStG § 13a(1), § 13b(2), (7): liability, reverse-charge scope | https://www.gesetze-im-internet.de/ustg_1980/__13b.html | 2026-12-17 |
| UStG § 15(1) nos. 1 to 3, (3): input VAT and import VAT | https://www.gesetze-im-internet.de/ustg_1980/__15.html | 2026-12-17 |
| UStG § 18(1) to (4), (6): returns, periods, start-ups, annual return | https://www.gesetze-im-internet.de/ustg_1980/__18.html | 2026-12-17 |
| UStG § 18a(1), (6), (7): EC sales list | https://www.gesetze-im-internet.de/ustg_1980/__18a.html | 2026-12-17 |
| UStG § 18j(1), (2), (4), (6): Union OSS | https://www.gesetze-im-internet.de/ustg_1980/__18j.html | 2026-12-17 |
| UStG § 19(1), (4): small-business exemption scope | https://www.gesetze-im-internet.de/ustg_1980/__19.html | 2026-12-17 |
| UStG § 21(1), (2): import VAT under customs rules | https://www.gesetze-im-internet.de/ustg_1980/__21.html | 2026-12-17 |
| UStG § 22(1): seller records | https://www.gesetze-im-internet.de/ustg_1980/__22.html | 2026-12-17 |
| UStG § 22a: fiscal representation | https://www.gesetze-im-internet.de/ustg_1980/__22a.html | 2026-12-17 |
| UStG § 22f: marketplace records, authorised recipient | https://www.gesetze-im-internet.de/ustg_1980/__22f.html | 2026-12-17 |
| UStG § 25e: marketplace liability | https://www.gesetze-im-internet.de/ustg_1980/__25e.html | 2026-12-17 |
| UStG § 27 (25), (34): application dates for §§ 22f, 25e | https://www.gesetze-im-internet.de/ustg_1980/__27.html | 2026-12-17 |
| UStG § 27a: VAT ID by the BZSt (opening provision only) | https://www.gesetze-im-internet.de/ustg_1980/__27a.html | 2026-12-17 |
| UStG § 1(1) nos. 1, 4, 5: taxable transactions | https://www.gesetze-im-internet.de/ustg_1980/__1.html | 2026-12-17 |
| UStG § 12(1), (2) no. 1: 19% and 7% (Anlage 2 goods) | https://www.gesetze-im-internet.de/ustg_1980/__12.html | 2026-12-17 |
| UStDV §§ 46 to 48: extension and special prepayment | https://www.gesetze-im-internet.de/ustdv_1980/__47.html | 2026-12-17 |
| UStZustV § 1: tax office by country | https://www.gesetze-im-internet.de/ustzustv/__1.html | 2026-12-17 |
| AO § 21: competent tax office for VAT | https://www.gesetze-im-internet.de/ao_1977/__21.html | 2026-12-17 |
| AO § 108(3), § 123, § 149(2), § 168, § 240(1), (3) | https://www.gesetze-im-internet.de/ao_1977/__240.html | 2026-12-17 |
| AO § 152: late-filing surcharge (scope only; figures in sibling skill) | https://www.gesetze-im-internet.de/ao_1977/__152.html | 2026-12-17 |
| 2026 USt 1 A form and USt 1 E notes: lines 19, 22, 25, 36, 38 to 40 | https://www.bundesfinanzministerium.de/Content/DE/Downloads/BMF_Schreiben/Steuerarten/Umsatzsteuer/2025-12-29-vordruckmuster-USt-voranmeldung-2026.pdf?__blob=publicationFile&v=2 | 2026-12-17 |
| Directive 2006/112/EC, consolidated 14.04.2025: Arts. 14a, 17, 33, 59c, 136a, 204, 369a | https://publications.europa.eu/resource/cellar/03c42d77-512a-11f0-a9d0-01aa75ed71a1.0007.02/DOC_1 | 2026-12-17 |


Not yet confirmed: whether a German court has ruled on a marketplace fulfilment warehouse as a fixed establishment of the seller; the European Commission's 2020 explanatory notes on the e-commerce rules were not read for this version.
