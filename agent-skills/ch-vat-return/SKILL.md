---
name: ch-vat-return
description: "Swiss VAT (MWST, TVA, IVA) and the Swiss VAT return (MWST-Abrechnung) for tax year 2026. Covers who registers and files (CHF 100,000 worldwide turnover, foreign businesses, mail-order, platforms), the 8.1%, 2.6% and 3.8% rates, place of supply, reverse charge (Bezugsteuer), input tax, margin tax, VAT groups, foreign currency, business transfers, imports, the effective, net tax rate (Saldosteuersatz, CHF 5,024,000 and CHF 108,000 caps) and flat tax rate methods, quarterly to annual settlement, the 60-day deadline, refunds, corrections, 4.0% interest and penalties. Trigger on: Swiss VAT, MWST Abrechnung, Saldosteuersatz, Pauschalsteuersatz, jährliche Abrechnung, Bezugsteuer, Einfuhrsteuer, Verzugszins MWST, ESTV, decompte TVA. Out of scope: income and profit taxes (ch-federal-income-tax, ch-cantonal-tax, ch-corporate-income-tax); ch-cross-border; switzerland-crypto-tax."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ch-vat-return"
  jurisdiction: "CH"
  tax_year: "2026"
  last_updated: "2026-12-29"
---

# Swiss VAT return (MWST-Abrechnung), tax year 2026 v2.4

> **Source-cited draft: not reviewed by an accountant.** General tax reference for AI-assisted work. Do not file, pay or take a position on it without review by a qualified professional in Switzerland.

**What this skill does.** It covers Swiss VAT for 2026 and walks through the periodic return: who registers and files, what is taxed and where, which method and period apply, how the amounts are built, when they are due, and what late or wrong returns cost. Law: the Federal VAT Act (MWSTG, SR 641.20, consolidated version of 31 March 2025, which carries the revision in force since 1 January 2025) and the VAT Ordinance (MWSTV, SR 641.201, version of 28 October 2026, whose German rules are the same as those of 1 January 2025; the version of 1 January 2027 was also read), read on Fedlex. Switzerland is not in the EU: do not load `eu-vat-directive`. Load `vat-workflow-base` for the workflow.

**Sibling skills.** [ch-tax-overview](ch-tax-overview.md), [ch-corporate-income-tax](ch-corporate-income-tax.md), [ch-federal-income-tax](ch-federal-income-tax.md), [ch-cross-border](ch-cross-border.md).

## Who this applies to

- **Who must file.** Anyone who runs a business, whatever its legal form or aim, and supplies in Switzerland or has its seat, residence or a permanent establishment there (MWSTG Art. 10 (1)).
- **Small-business exemption.** Exempt if worldwide (Swiss and foreign) turnover from supplies not excluded under Art. 21 (2) is under CHF 100,000 in a year (Art. 10 (2) a), counted on agreed consideration net of VAT (Art. 10 (2bis)). Non-profit, volunteer-run sports and cultural clubs and charities: CHF 250,000 (Art. 10 (2) c). A Swiss business that makes only excluded supplies (Art. 21) in Switzerland is exempt whatever its turnover (Art. 10 (2) d). An exempt business may opt in, for at least one tax period (Art. 11).
- **Foreign businesses.** Exempt whatever their turnover if they supply in Switzerland only exempt supplies (Art. 23), excluded supplies (Art. 21), services whose place is Switzerland under the general rule of Art. 8 (1), or electricity, gas and district heating to registered customers; telecom and electronic services to non-registered customers do not qualify (Art. 10 (2) b). A foreign registrant needs a Swiss representative unless the ESTV waives it (Art. 67).
- **Foreign mail-order sellers.** A foreign seller that ships goods free of import tax because the tax is negligible (CHF 5 or less per customs assessment, SR 641.204 Art. 1 d) and turns over at least CHF 100,000 a year from them supplies in Switzerland (Art. 7 (3) b). The place of supply moves to Switzerland from the month after the limit is reached, for all its shipments into Switzerland, and it must then import in its own name (MWSTV Art. 4a (1), (2)). It is then liable to VAT and must register (Art. 10 (1) a, 66 (1)).
- **Electronic platforms, from 1 January 2025.** A platform that brings sellers and buyers together to a contract for a supply of goods is treated as the supplier to the buyer, with a supply both from the seller to the platform and from the platform to the buyer (Art. 20a (1)). It is not the supplier if, for example, it takes no part in the order, earns nothing tied to the deal, or only processes payment, lists ads, advertises or redirects buyers to other platforms (Art. 20a (2)). A seller's supply through a platform that is treated as the supplier and is registered is exempt (Art. 23 (2) 13). The platform reports these sales in its own return.
- **Reverse charge only.** A person not registered for VAT that buys more than CHF 10,000 of reverse charge supplies in a calendar year pays reverse charge (Art. 45 (2) b); it registers in writing with the ESTV and declares those supplies within 60 days after the calendar year (Art. 66 (3)).
- **Registration.** Within 30 days after liability begins (Art. 66 (1)). A business that starts or expands is liable from that point if it must expect to reach the limit within 12 months; if that cannot be judged yet, it checks again after three months at the latest (MWSTV Art. 9 (1), (2)). A business exempt until now becomes liable after the end of the business year in which it reaches the limit, with a part-year scaled up to a full year (MWSTV Art. 9 (3)). A foreign business follows the same rules from its first supply in Switzerland (MWSTV Art. 9a).

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Standard rate | 8.1% | 2026 | MWSTG Art. 25 (1), https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html ; https://www.estv.admin.ch/de/mwst-steuersaetze-schweiz |
| Reduced rate (water in pipes, food except alcohol and restaurant service, livestock, cereals, seeds and plants, books, newspapers, medicines and other items in Art. 25 (2)) | 2.6% | 2026 | MWSTG Art. 25 (2), (3), https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html |
| Food served as restaurant or catering service | 8.1% (not 2.6%) | 2026 | MWSTG Art. 25 (3), https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html |
| Special rate for accommodation (room with breakfast), valid to 31 December 2027 under the law in force. Parliament extended it to 31 December 2031 on 2 October 2026, but this is not final: the referendum deadline of 21 January 2027 was still open on 29 December 2026. If no referendum is called, the extension takes effect on 1 January 2028 | 3.8% | 2026 | MWSTG Art. 25 (4), https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html ; BBl 2026 2723, https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/fga/2026/2723/de/html/fedlex-data-admin-ch-eli-fga-2026-2723-de-html.html |
| Registration threshold, worldwide turnover | CHF 100,000 | 2026 | MWSTG Art. 10 (2) a, https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html |
| Threshold for non-profit clubs and charities | CHF 250,000 | 2026 | MWSTG Art. 10 (2) c, https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html |
| Foreign mail-order sellers of goods free of import tax: Swiss supplies from | CHF 100,000 a year | 2026 | MWSTG Art. 7 (3) b, https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html |
| Reverse charge for a person not registered: supplies under Art. 45 (1) above | CHF 10,000 a calendar year | 2026 | MWSTG Art. 45 (2) b, https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html |
| Annual settlement option: taxable turnover up to (including VAT in the first-year test, MWSTV Art. 76a (2)) | CHF 5,005,000 a year | 2026 | MWSTG Art. 35 (1bis) b, https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html ; https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/828/20261028/de/html/fedlex-data-admin-ch-eli-cc-2009-828-20261028-de-html-1.html |
| Net tax rate method: taxable turnover, including VAT, up to | CHF 5,024,000 a year | 2026 | MWSTG Art. 37 (1), https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html ; ESTV, https://www.estv.admin.ch/de/mwst-saldosteuersaetze-pauschalsteuersaetze |
| Net tax rate method: tax at the net rate up to | CHF 108,000 a year | 2026 | MWSTG Art. 37 (1), https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html |
| Net tax rates (Saldosteuersätze) | 0.1%, 0.6%, 1.3%, 2.1%, 3.0%, 3.7%, 4.5%, 5.3%, 6.2%, 6.8%, set per industry in the list of the ESTV ordinance | 2026 | ESTV, https://www.estv.admin.ch/de/mwst-saldosteuersaetze-pauschalsteuersaetze ; SR 641.202.62, https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2024/500/20250101/de/html/fedlex-data-admin-ch-eli-cc-2024-500-20250101-de-html-2.html |
| Turnover cap, tested in the first year of liability or the year before a switch, at a single net rate of 0.1% to 2.1% / 3.0% / 3.7% / 4.5% / 5.3% / 6.2% / 6.8% | CHF 5.024m / 3.60m / 2.92m / 2.40m / 2.04m / 1.74m / 1.59m | 2026 | ESTV, https://www.estv.admin.ch/de/mwst-saldosteuersaetze-pauschalsteuersaetze |
| Filing and payment deadline | 60 days after the end of the reporting period | 2026 | MWSTG Art. 71 (1), 86 (1), https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html |
| Notification procedure for a business transfer when the tax on it exceeds | CHF 10,000 (any amount to a closely related person) | 2026 | MWSTG Art. 38 (1), https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html |
| Default interest and refund interest | 4.0% a year from 2026 (4.5% in 2025) | 2026 | Zinssatzverordnung EFD, SR 631.014, Annex 2, https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2025/564/20260101/de/html/fedlex-data-admin-ch-eli-cc-2025-564-20260101-de-html.html |
| Interest not charged or paid below (debt enforcement excepted) | CHF 100 | 2026 | SR 631.014 Art. 3 (1), https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2025/564/20260101/de/html/fedlex-data-admin-ch-eli-cc-2025-564-20260101-de-html.html |

## The taxable base

The return reports, for the period, the tax due on domestic supplies, the reverse charge, and (on the effective method) the input tax.

- **Place of goods.** Where the goods are when handed over, or where transport to the customer starts (Art. 7 (1)).
- **Place of services.** As a rule, where the customer has its seat or the establishment that receives the service, or else lives (Art. 8 (1)). Exceptions (Art. 8 (2)): where the provider is, for services usually given to people physically present, such as medical treatment, therapy, personal care and childcare, and for travel resold by travel agencies; where the activity takes place, for cultural, sporting, teaching and entertainment services given to people present on the spot; where it is actually provided, for restaurant service; where the property is, for real estate services and accommodation; by distance covered, for passenger transport; and where the service is destined, for development and humanitarian aid.
- **Effective method (default).** Tax payable = domestic output tax + reverse charge + import tax declared under the deferral procedure, minus input tax (Art. 36). Input tax is deductible on costs used for taxable or exempt (Art. 23) business activity, including reverse charge and import tax, if the business can show it paid the tax (Art. 28 (1), (3)). It is cut in proportion for mixed use with excluded or private activity (Art. 30), with a correction for own use (Art. 31). Gifts up to CHF 500 per person a year are presumed to be made for business reasons, so they trigger no correction (Art. 31 (2) c).
- **Output tax.** Consideration net of VAT times the rate for each supply. Tax is accounted for on agreed consideration, or on received consideration if the ESTV allows it on request (Art. 39 (1), (2)).
- **Restaurant food.** Food prepared or served at the customer's premises, or sold where there are facilities for eating on the spot, is at 8.1%. Take-away and delivered food (not alcohol) is at 2.6% if the business separates the two by suitable organisational measures, otherwise 8.1%. Food (not alcohol) from vending machines is at 2.6% (Art. 25 (3)). The 3.8% accommodation rate covers the room and breakfast, even when breakfast is billed separately (Art. 25 (4)). Other meals follow the food and restaurant rules above.
- **Reverse charge (Bezugsteuer).** Services whose place is in Switzerland under Art. 8 (1), bought from foreign businesses not registered in Switzerland, at the Swiss rate (Art. 45 (1) a, 46). Telecom and electronic services to non-registered customers are left out: the foreign supplier is not exempt on them (Art. 45 (1) a, 10 (2) b). Reverse charge also covers, among others, supplies of immovable goods in Switzerland by non-registered foreign businesses, other than letting them (Art. 45 (1) c), and electricity, gas and district heating from foreign businesses to registered customers (Art. 45 (1) d). Nothing is due on supplies that are excluded or exempt (Art. 45a). A registered business owes it from the first franc (Art. 45 (2) a) and deducts it as input tax if the service is used for taxable activity.
- **Net tax rate method (Saldosteuersatz).** Tax = all taxable consideration in the period, including VAT, times the ESTV-approved net rate (Art. 37 (2)). No input tax is claimed. Invoices still show 8.1%, 2.6% or 3.8%. Each activity above 10% of taxable turnover gets its own net rate (MWSTV Art. 86 (1), (2)). Reverse charge is still owed at the statutory rate in the same period (MWSTV Art. 91). A new registrant applies within 60 days of receiving the VAT number; the ESTV approves it if expected turnover and tax for the first 12 months stay within the caps (MWSTV Art. 78 (1), (2)). If it misses the 60 days, it stays on the effective method for at least three full tax periods (MWSTV Art. 78 (3)). A switch from the effective method must be notified within 60 days of the start of the tax period (MWSTV Art. 79 (1)), and input tax already deducted is repaid on the current value of goods and services in the last return before the switch (MWSTV Art. 79 (3)). It is kept for at least one tax period; after leaving it, the business waits three years (Art. 37 (4)). A business over either cap in three consecutive tax periods must move to the effective method from the next one (MWSTV Art. 81 (3)). It is closed to bodies that can use the flat tax rate method, businesses based or established in Samnaun or Sampuoir, VAT groups, users of the import deferral procedure, mail-order sellers under Art. 7 (3), platforms treated as suppliers under Art. 20a, businesses with their seat abroad, and businesses making over half their taxable turnover with effective-method businesses under the same control (MWSTV Art. 77 (2)).
- **Flat tax rate method (Pauschalsteuersatz).** For public bodies and related institutions such as private schools and hospitals, care homes, public transport, clubs and foundations (Art. 37 (5); MWSTV Art. 97 (1)). Tax = taxable receipts including VAT times the ESTV-approved flat rate (MWSTV Art. 99 (1)). Every activity is reported at its own flat rate whatever its size, or, by choice, the whole taxable turnover at the highest approved flat rate (MWSTV Art. 99 (3)). An activity with no flat rate uses the net tax rate for it (MWSTV Art. 99 (2)). There is no turnover limit (MWSTV Art. 97 (2)). Kept for at least one full tax period, and a business that leaves for the effective method waits at least one full tax period to return; switches start with a tax period and are notified within 60 days of its start (MWSTV Art. 98 (2), (4)).
- **Excluded supplies** (Art. 21) are reported but carry no tax, and input tax on their costs is not deductible (Art. 29 (1)). Examples: letters within the Swiss Post reserved service, healthcare, education, finance, insurance, sale of real estate, letting of real estate (but hotel rooms, campsites, lockers, exhibition stands and separately let parking are taxable, Art. 21 (2) 21), and certain cultural and sporting services.
- **Exempt supplies** (Art. 23), for example goods sent directly abroad and transport linked to the export or import of goods, carry no tax and keep the input tax deduction (Art. 28, 29).
- **Option to tax excluded supplies** (Art. 22). A registered business may tax an excluded supply by showing the tax on the invoice or declaring it in the return, and then deducts the input tax. Not possible for insurance, finance and gambling supplies (Art. 21 (2) 18, 19, 23), nor for real estate the customer uses only for housing. On the net tax rate method the option is closed for all excluded supplies except own farm, forestry and garden produce and the livestock and milk sales in Art. 21 (2) 26 (MWSTV Art. 77 (3)). On the flat tax rate method it is closed for Art. 21 (2) 1 to 24, 27 and 29 to 31 (MWSTV Art. 97 (3)).
- **Margin taxation** (Art. 24a). A business that buys collectors' items such as works of art and antiques, and deducted no input tax on the purchase, may tax only the sale price minus the purchase price. A loss on an item may be deducted from taxable turnover. No notional input tax may be deducted on these goods (Art. 28a (3)). A seller that shows VAT openly on the resale owes that VAT and cannot use margin taxation (MWSTV Art. 48c). Antiques are movable goods over 100 years old; vehicles first registered over 30 years before the purchase also count as collectors' items (MWSTV Art. 48a (2), (3) c).
- **VAT groups** (Art. 13). Entities with a seat, residence or establishment in Switzerland under the single control of one entity may apply to be one VAT subject. A group starts at the beginning of a tax period, or during it from the date the conditions are first met if no member has yet filed for that reporting period and its filing deadline has not passed (MWSTV Art. 18 (2), (3)). It ends only at the end of a tax period. Members are jointly liable for the tax the group owes, pension institutions excepted (Art. 15 (1) c).
- **Foreign currency.** Invoices in a foreign currency are converted to CHF when the tax claim arises, at the ESTV-published rate: the monthly average or the daily selling rate, by choice (MWSTV Art. 45 (1)-(3)). Group companies may use their group rate (MWSTV Art. 45 (4)). The choice is kept for at least one tax period (MWSTV Art. 45 (5)). Input tax follows the same rules (MWSTV Art. 58). Import tax uses the selling rate quoted on the last trading day before the import tax debt arises (Art. 54 (5)).
- **Business transfers.** A transfer of all or part of a business to another registered person, on a formation, liquidation, restructuring or sale of the business, must be reported under the notification procedure instead of charging and paying the tax, if the tax would exceed CHF 10,000 or the buyer is closely related (Art. 38 (1)). It is reported in the ordinary return (Art. 38 (3)) and noted on the invoice (MWSTV Art. 103), which must not show VAT (Art. 27 (1)). It also applies if the buyer becomes registered only because of the transfer (MWSTV Art. 102). For real estate the procedure is optional if both sides are or become registered (MWSTV Art. 104 a).

## Deadlines and filing

| Item | Rule | Source |
|---|---|---|
| Tax period | Calendar year | MWSTG Art. 34 (2) |
| Effective and flat tax rate methods | Quarterly returns | Art. 35 (1) |
| Net tax rate method | Half-yearly returns | Art. 35 (1) |
| Monthly, on request | Where input tax regularly exceeds output tax | Art. 35 (1bis) a |
| Annual settlement, on request (since 1 January 2025) | Taxable turnover up to CHF 5,005,000. Apply within 60 days of the start of the tax period, or of receiving the VAT number for a new registrant. A switch needs all returns filed and all tax paid in full and on time in the last three tax periods, or since liability began if that is shorter. Kept for at least one full tax period; after leaving, three tax periods before returning; switches only at the start of a tax period. The ESTV may refuse or withdraw it for a business that does not file or pay | Art. 35 (1bis) b, 35a; MWSTV Art. 76a, 76b |
| Instalments under annual settlement | ESTV sets and invoices them from last year's tax (estimated if unknown; expected tax for a new registrant). Effective and flat tax rate methods: three of one quarter each, due 150, 240 and 330 days after the start of the period. Net tax rate method: one of one half, due 240 days after the start. Paid instalments are credited against the annual return. The ESTV's due dates are 30 May, 30 August and 30 November, or 30 August on the net tax rate method; for our cautious dates see below the table. Instalments can be changed in the ESTV portal up to 10 days before the due date. If they are lowered at your request so far that they cover less than 50% of the year's tax (35% on the net tax rate method), the ESTV withdraws annual settlement from the tax period after next | Art. 86a (1)-(3), (5)-(7); MWSTV Art. 76c (2), 76d; ESTV, https://www.estv.admin.ch/de/mwst-jaehrliche-abrechnung-2025 |
| Filing | Within 60 days after the reporting period ends, without a reminder. If liability ends, the 60 days run from that date | Art. 71 (1), (2) |
| Payment | Within 60 days after the reporting period ends, whichever reporting period applies | Art. 86 (1), (10) |
| Refund of a credit | Paid out, or set off against tax owed. The ESTV gives two times: as a rule 30 days after the return arrives (MWST-Info 15, section 6, from 31 August 2026) and 60 days (its payment page). Do not count on the money before day 60. If paid later than 60 days after the return arrives, refund interest (4.0% in 2026) runs from day 61. For a credit from an annual return, the ESTV says no refund interest is due (MWST-Info 15, section 2.1.4), though Art. 88 (4) makes no such exception: Check this point with one of our partner accountants. | ESTV, https://www.gate.estv.admin.ch/mwst-webpublikationen/public/pages/displayDocs/cipherPrinterFriendly.xhtml?componentId=1028853&publicationId=1013189&language=de ; https://www.gate.estv.admin.ch/mwst-webpublikationen/public/pages/displayDocs/cipherPrinterFriendly.xhtml?componentId=1789460&publicationId=1013189&language=de ; https://www.estv.admin.ch/de/mwst-bezahlen ; Art. 88 (1), (2), (4); SR 631.014 Annex 2 |
| Year-end corrections | Errors found when closing the accounts are corrected at the latest in the return for the period containing the 180th day after the financial year-end | Art. 72 (1) |
| Earlier years | Known errors in earlier returns must be corrected while those years are open and not time-barred | Art. 72 (2) |
| Electronic filing | Registration, returns, corrections and annual settlement must go through the ESTV portal. From 1 January 2027 so must VAT groups, the net and flat tax rate methods and deregistration | MWSTV Art. 123 (1), (2), version of 1 January 2027, https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/828/20270101/de/html/fedlex-data-admin-ch-eli-cc-2009-828-20270101-de-html-2.html |

**Which date to use.** The law sets the deadline: 60 days after the period ends. The ESTV also gives some dates of its own, and they do not always match. The last column is our cautious advice, not a legal deadline: the earlier of the two dates, moved back to Friday if it falls on a weekend.

| Return and payment for | 60th day, counted from the law | Date the ESTV gives | Our cautious date (not official) |
|---|---|---|---|
| First quarter 2026 | 30 May 2026 | 31 May, in one example (https://www.estv.admin.ch/de/mwst-bezahlen) | 29 May 2026 |
| Second quarter or first half-year 2026 | 29 August 2026 | None found | 28 August 2026 |
| Third quarter 2026 | 29 November 2026 | None found | 27 November 2026 |
| Fourth quarter, second half-year or year 2026 | 1 March 2027 | Annual return: end of February (https://www.estv.admin.ch/de/mwst-jaehrliche-abrechnung-2025). Others: none found | 26 February 2027 |

**Instalments under annual settlement.** The ESTV's due dates are 30 May, 30 August and 30 November. Counting 150, 240 and 330 days with 1 January as day 1 gives 30 May, 28 August and 26 November 2026. Our cautious dates are 29 May, 28 August and 26 November 2026; on the net tax rate method, 28 August only.

**Other 60-day limits at the start of a calendar year.** These are applying for or leaving annual settlement, switching to or from the net or flat tax rate method, and declaring reverse charge only. The law says 60 days, which is 1 March in 2026 and 2027. For annual settlement the ESTV says end of February. Our cautious date for all of them is the last working day of February: 27 February 2026 and 26 February 2027.

Both the filing and the payment deadline can be extended online in the ESTV portal, the payment deadline by three months after the due date (https://www.estv.admin.ch/de/mwst-fristverlaengerung-einreichung-abrechnung ; https://www.estv.admin.ch/de/mwst-bezahlen). The ESTV counts default interest from the due date to the day the payment arrives, and no page we read says an extension stops it. Whether interest runs during an extension: Check this point with one of our partner accountants. Whether a date later than our cautious date is on time without an extension: Check this point with one of our partner accountants.

## Penalties and interest

| Item | Rule | Source |
|---|---|---|
| Default interest | Due without reminder on late payment (Art. 87 (1)) and on late or short annual-settlement instalments (Art. 87 (1bis)). 4.0% a year in 2026. Not due on a reassessment of an error that would have cost the Confederation nothing if handled correctly (Art. 87 (2)) | MWSTG Art. 87; SR 631.014 Annex 2 |
| Small amounts | Default and refund interest under CHF 100 is not charged or paid, except default interest on claims collected through debt enforcement | SR 631.014 Art. 3 (1) |
| Non-payment or no return | If payment is missing or clearly too low, the ESTV enforces a provisional amount by debt collection after a reminder; with no return, or a clearly insufficient one, it first sets that amount by estimate | Art. 86 (2) |
| Tax evasion, intentional or negligent (under-declared receipts or reverse charge, over-claimed input tax, wrongful refund) | Fine up to CHF 400,000; up to CHF 800,000 if the evaded tax was passed on in a deductible form | Art. 96 (1), (2) |
| Correctly declared facts, wrongly treated | Fine up to CHF 200,000 where the business knowingly misapplies clear law, ESTV orders or published ESTV practice without telling the ESTV in writing beforehand; up to CHF 20,000 if negligent | Art. 96 (3) |
| Evasion on import, intentional or negligent; intentionally giving no, false or incomplete answers when asked in an official check or proceeding | Fine up to CHF 800,000 | Art. 96 (4) |
| Large gains and aggravating circumstances | If the tax advantage is higher than the maximum fine, the fine for intentional evasion can rise to twice the advantage. Recruiting others or evading on a commercial scale raises the maximum by half and can add up to two years' imprisonment | Art. 97 (1), (2) |
| Errors in a return | Punishable as evasion only once the Art. 72 (1) correction window has passed without correction | Art. 96 (6) |
| Procedural breaches, intentional or negligent (not registering, not filing on time despite a reminder, declaring in the wrong period, poor records, showing VAT not owed) | A fine; the Act gives no fixed amount | Art. 98 |
| Voluntary disclosure | No prosecution if the business reports before the authority knows, helps it set the tax and makes a serious effort to pay; an Art. 72 (2) correction counts as a disclosure | Art. 102 (1), (4) |

## Cross-border points

- **Services from abroad.** On agreed consideration, a registered business declares reverse charge in the return for the period it receives the invoice, or pays if there is no invoice; on received consideration, the period it pays (Art. 48 (1)). It owes it from CHF 1; others only above CHF 10,000 a calendar year (Art. 45 (2)). A person not registered counts what it paid in the calendar year (Art. 47 (2), 48 (1) a).
- **Imports.** Goods from any foreign country, the EU included, are imports. The Federal Office for Customs and Border Security (BAZG) collects import tax at 8.1% or 2.6% (Art. 55, 63); it is reclaimed as input tax in the return (Art. 28 (1) c).
- **Import deferral (Verlagerungsverfahren).** With an ESTV permit, import tax is declared in the return instead of paid at the border. Open to registered importers on the effective method who regularly import and export and so regularly show input tax surpluses of more than CHF 10,000 a year, with detailed import, stock and export records, and to registered platforms treated as suppliers under Art. 20a (Art. 63 (1); MWSTV Art. 117 (1), 118 (1)).
- **Foreign businesses** file the same return through their Swiss representative (Art. 67) and cannot use the net tax rate method if their seat is abroad (MWSTV Art. 77 (2) h).
- **Exports and services to foreign customers.** Goods sent directly abroad are reported as exempt (Art. 23 (2) 1). Services to a foreign customer under the general rule have their place abroad (Art. 8 (1)) and are reported as such (MWSTV Art. 126 (1) c).

## Worked examples

**Example 1: annual settlement, effective method.** A Zurich GmbH chose annual settlement for 2026. Its 2025 tax was CHF 40,000, so the ESTV invoices three instalments of 40,000 × 1/4 = 10,000, due on 30 May, 30 August and 30 November 2026 (the ESTV's dates; pay by 29 May, 28 August and 26 November to be safe). In 2026 it sells CHF 600,000 net at 8.1% and buys CHF 150,000 net of domestic costs at 8.1%. It also buys a CHF 20,000 service from a US firm not registered in Switzerland. Output tax is 48,600. Reverse charge is 1,620, owed and deducted in full. Input tax is 12,150 + 1,620. Tax for the year is 36,450. After 30,000 of instalments the balance is 6,450, due with the annual return by 28 February 2027 (the ESTV's date). That is a Sunday, so file and pay by 26 February to be safe.

```oa-check
name: Zurich GmbH, annual settlement 2026, effective method
inputs:
  prior_year_tax: 40000
  sales_net: 600000
  domestic_costs_net: 150000
  foreign_service: 20000
steps:
  - instalment: prior_year_tax / 4
  - instalments_paid: instalment * 3
  - output_tax: sales_net * 0.081
  - reverse_charge: foreign_service * 0.081
  - input_tax: domestic_costs_net * 0.081 + reverse_charge
  - annual_tax: output_tax + reverse_charge - input_tax
  - balance_due: annual_tax - instalments_paid
expected:
  instalment: 10000
  output_tax: 48600
  reverse_charge: 1620
  annual_tax: 36450
  balance_due: 6450
```

**Example 2: net tax rate method with a foreign service.** A sole trader reports half-yearly at an ESTV-approved net rate of 4.5%. In July to December 2026 it receives CHF 250,000 including VAT. Net-rate tax is 11,250. It also buys a CHF 15,000 software service from a foreign supplier not registered in Switzerland. On the net method it must pay reverse charge at the statutory 8.1% in the same return (MWSTV Art. 91) and claims no input tax, so it adds 1,215. Total due is 12,465, by 26 February 2027 to be safe (the 60th day by a plain count is 1 March 2027; the ESTV uses the end of February for annual returns). Edge check: on a full year of CHF 480,000 the turnover is inside the CHF 2.40 million cap for 4.5%, and the yearly tax at 4.5% is 21,600, under CHF 108,000.

```oa-check
name: Net tax rate 4.5%, H2 2026, reverse charge on foreign software
inputs:
  receipts_incl_vat: 250000
  foreign_service: 15000
  annual_receipts: 480000
steps:
  - net_rate_tax: receipts_incl_vat * 0.045
  - reverse_charge: foreign_service * 0.081
  - total_due: net_rate_tax + reverse_charge
  - annual_net_tax: annual_receipts * 0.045
  - headroom_to_cap: 108000 - annual_net_tax
expected:
  net_rate_tax: 11250
  reverse_charge: 1215
  total_due: 12465
  annual_net_tax: 21600
  headroom_to_cap: 86400
```

**Example 3: effective method, Q1 2026.** A Zurich GmbH reports quarterly on the effective method. In January to March 2026 it sells CHF 150,000 net at 8.1% and CHF 40,000 net of groceries (no alcohol) at 2.6%. It buys a CHF 12,000 software subscription from a US company not registered in Switzerland, and CHF 40,000 net of domestic costs at 8.1%. Output tax is 12,150 + 1,040 = 13,190. Reverse charge on the software is 12,000 × 8.1% = 972; as a registered business it owes this from the first franc. Input tax is 3,240 on domestic costs plus 972 on the reverse charge. Tax payable is 13,190 + 972 − 3,240 − 972 = 9,950. The return and payment are due within 60 days of 31 March, by 30 May 2026. That is a Saturday, so file and pay by 29 May to be safe.

```oa-check
name: Zurich GmbH, effective method, Q1 2026 with reverse charge on a US subscription
inputs:
  sales_standard_net: 150000
  sales_reduced_net: 40000
  foreign_service: 12000
  domestic_costs_net: 40000
steps:
  - output_standard: sales_standard_net * 0.081
  - output_reduced: sales_reduced_net * 0.026
  - reverse_charge: foreign_service * 0.081
  - input_domestic: domestic_costs_net * 0.081
  - input_reverse_charge: reverse_charge
  - payable: output_standard + output_reduced + reverse_charge - input_domestic - input_reverse_charge
expected:
  output_standard: 12150
  output_reduced: 1040
  reverse_charge: 972
  input_domestic: 3240
  payable: 9950
```

**Example 4: net tax rate method, late payment.** An architect reports half-yearly at an ESTV-approved net rate of 6.2%, the rate in the ESTV's own example. In January to June 2026 the firm receives CHF 400,000 including VAT. Tax due is 400,000 × 6.2% = 24,800, with no input tax calculation. The deadline is 60 days after 30 June, 29 August 2026. The firm pays on 29 September 2026, 30 days late on the ESTV's count. Default interest at 4.0% is 24,800 × 4.0% × 30 / 360 = 82.67; the ESTV's own example counts months of 30 days and a year of 360 (MWST-Info 15, section 2.1.4). That is below CHF 100, so the ESTV does not charge it (SR 631.014 Art. 3 (1)). The firm's turnover for the half-year is well inside the CHF 1.74 million yearly cap for the 6.2% rate.

```oa-check
name: Architect on the 6.2% net tax rate, H1 2026, paid 30 days late
inputs:
  receipts_incl_vat: 400000
  days_late: 30
steps:
  - tax_due: receipts_incl_vat * 0.062
  - interest: tax_due * 0.04 * days_late / 360
  - interest_charged: floor(min(interest, 100) / 100) * interest
expected:
  tax_due: 24800
  interest: 82.67
  interest_charged: 0
```

## Ask the client first

- What was your worldwide turnover in the last 12 months, and are you based in Switzerland? (Registration under the CHF 100,000 test or the foreign-business rules.)
- Which method are you on (effective, net tax rate, flat tax rate), and which rate did the ESTV approve? (Changes the whole computation.)
- Do you file quarterly, half-yearly, monthly or annually, and what were last year's tax and taxable turnover? (Sets deadlines, instalments and whether annual settlement or the net method is open.)
- Did you buy services from foreign suppliers not registered in Switzerland, and for how much? (Reverse charge.)
- Do you make excluded supplies, such as letting, financial or medical services, or use costs privately? (Input tax cuts on the effective method.)
- Do you sell through, or run, an online platform, import goods, or ship goods to Swiss customers from abroad? (Platform rule, import tax and mail-order rule.)
- Did you find errors in earlier returns when closing the accounts? (Art. 72 corrections and the 180-day window.)

## Sources

| Source | URL | Read on |
|---|---|---|
| MWSTG, Federal VAT Act, SR 641.20 (consolidated version of 31 March 2025, the latest listed on Fedlex on 29 December 2026): read for the articles this skill cites | https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/615/20250331/de/html/fedlex-data-admin-ch-eli-cc-2009-615-20250331-de-html-4.html | 2026-12-29 |
| MWSTV, VAT Ordinance, SR 641.201 (version of 28 October 2026): read for the articles this skill cites | https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/828/20261028/de/html/fedlex-data-admin-ch-eli-cc-2009-828-20261028-de-html-1.html | 2026-12-29 |
| MWSTV, version of 1 January 2027: compared with the 2026 version; the only change to the rules is electronic filing in Art. 123 (2) a, c, d and f | https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2009/828/20270101/de/html/fedlex-data-admin-ch-eli-cc-2009-828-20270101-de-html-2.html | 2026-12-29 |
| EFD ordinance on tax-free imports, SR 641.204 (version of 1 January 2025): read for the CHF 5 import tax limit | https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2014/221/20250101/de/html/fedlex-data-admin-ch-eli-cc-2014-221-20250101-de-html-3.html | 2026-12-29 |
| ESTV ordinance on net tax rates, SR 641.202.62 (version of 1 January 2025): the rate for each industry | https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2024/500/20250101/de/html/fedlex-data-admin-ch-eli-cc-2024-500-20250101-de-html-2.html | 2026-12-29 |
| Zinssatzverordnung EFD, SR 631.014 (in force 1 January 2026): read for the 2026 late-payment and refund interest rates | https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/cc/2025/564/20260101/de/html/fedlex-data-admin-ch-eli-cc-2025-564-20260101-de-html.html | 2026-12-29 |
| ESTV, VAT rates in Switzerland: read for the 8.1% standard, 2.6% reduced and 3.8% accommodation rates | https://www.estv.admin.ch/de/mwst-steuersaetze-schweiz | 2026-12-29 |
| ESTV, net tax rates and flat tax rates: read for the CHF 5.024 million turnover (including VAT) and CHF 108,000 tax limits, the ten rates and the turnover cap at each rate | https://www.estv.admin.ch/de/mwst-saldosteuersaetze-pauschalsteuersaetze | 2026-12-29 |
| ESTV, paying VAT: read for the 60-day filing and payment deadline, the refund date and payment extensions | https://www.estv.admin.ch/de/mwst-bezahlen | 2026-12-29 |
| ESTV, annual settlement: read for the end of February deadline, the instalment due dates and changes to instalments | https://www.estv.admin.ch/de/mwst-jaehrliche-abrechnung-2025 | 2026-12-29 |
| ESTV, MWST-Info 15, section 2.1.4 (from 1 January 2026): read for the interest day count and the 28 February 2027 example | https://www.gate.estv.admin.ch/mwst-webpublikationen/public/pages/displayDocs/cipherPrinterFriendly.xhtml?componentId=1789460&publicationId=1013189&language=de | 2026-12-29 |
| ESTV, MWST-Info 15, section 6 (from 31 August 2026): read for the 30-day refund | https://www.gate.estv.admin.ch/mwst-webpublikationen/public/pages/displayDocs/cipherPrinterFriendly.xhtml?componentId=1028853&publicationId=1013189&language=de | 2026-12-29 |
| ESTV, extending the filing deadline | https://www.estv.admin.ch/de/mwst-fristverlaengerung-einreichung-abrechnung | 2026-12-29 |
| Federal Gazette BBl 2026 2723, change to the VAT Act of 2 October 2026, not yet in force: read for the accommodation rate to 31 December 2031 | https://fedlex.data.admin.ch/filestore/fedlex.data.admin.ch/eli/fga/2026/2723/de/html/fedlex-data-admin-ch-eli-fga-2026-2723-de-html.html | 2026-12-29 |

Not yet confirmed: the box (Ziffer) numbers of the ESTV return form, so amounts are not mapped to boxes; the individual flat tax rates; the fine amount under Art. 98; Liechtenstein treatment; ESTV practice on private use of company cars and on input tax on business entertainment; which document proves import tax for the input tax deduction. Check this point with one of our partner accountants.

> Contributed by OpenAccountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-29. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ch-vat-return` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ch-vat-return. If neither is available, confirm every figure against the official source pages cited above before relying on it.
