---
name: de-rental-income
description: "German private rental income for 2026: receipts, expenses, building depreciation, new rental flats, maintenance, below-market rents, property sales, the 30-year forecast, vacancy, holiday lets, the VAT option, losses, late-filing charges and ELSTER. Trigger on Mieteinnahmen, Vermietung, Anlage V, AfA, Werbungskosten, Erhaltungsaufwand, verbilligte Vermietung, Ferienwohnung, Leerstand and Spekulationsfrist. Includes dated historical cases and explicit specialist holds."
version: 1.9
jurisdiction: DE
tax_year: 2026
last_updated: 2026-12-24
depends_on:
  - de-einkommensteuer-freelancer
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
type: situation-rules
---

# Rental income tax in Germany 2026 (Vermietung und Verpachtung)

> **General reference only.** This skill is general tax reference material for AI-assisted work. It has not been reviewed for any specific landlord's facts. A Steuerberater should confirm results before a return is filed.

## Who this applies to

Individuals letting privately held land, buildings, flats or rooms. [§ 21(1), (3) EStG](https://www.gesetze-im-internet.de/estg/__21.html) covers immovable property, bundles of movable assets, temporary rights and rent claims, but assigns income to another income category where it belongs there. Business property, trading partnerships, property trading and hotel services: Check this point with one of our partner accountants. See `de-trade-tax`.

This computes the rental result before the personal tariff. Use `de-einkommensteuer-freelancer` for the tariff, solidarity surcharge and church tax. Current rules are for 2026; dated historical examples retain their original years. Establish completion/acquisition dates, prior AfA, land split, ownership/use, actual and market rents and all works since purchase before calculating. Missing facts stop the computation; do not assume housing use or capitalise an uncertain repair by default.

**Non-residents with German property** are taxed on German rent ([§ 49(1) no. 6 EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/VIII-Besteuerung-beschraenkt-Stpfl-49-50a/Paragraf-49/inhalt.html)). Compute the rental result here, then use `de-non-resident-tax` for liability, the tariff and filing.

**Related skills.** `de-capital-gains` (sales), `germany-vat-return` and `de-vat-annual-and-special-schemes` (VAT), `de-trade-tax` (a letting that is a trade), `de-estimated-tax` (prepayments), `de-employee-income-tax` (employees who must file), `de-non-resident-tax` (non-resident landlords).

## Rates, bands and thresholds

Figures below are gateways; all conditions in the base section must also hold.

| Item | Figure and condition | Official source |
|---|---|---|
| Ordinary private building, completed after 2022 / during 1925–2022 / before 1925 | Straight-line AfA 3% / 2% / 2.5% annually; prorate first year | https://www.gesetze-im-internet.de/estg/__7.html; [ELSTER, Anlage V lines 33–35](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026) |
| Eligible housing under § 7(5a) | 5% of remaining value; construction start or binding acquisition contract after 30 September 2023 and before 1 October 2029 | https://www.gesetze-im-internet.de/estg/__7.html; [ELSTER, Anlage V lines 33–35](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026) |
| Eligible new rental flat, § 7b | Up to 5% of capped base in acquisition/completion year and three following years; old-window claims end with 2026 | https://www.gesetze-im-internet.de/estg/__7b.html; https://www.gesetze-im-internet.de/estg/__52.html; [ELSTER, Anlage V lines 36–38](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026) |
| § 7b new / old application window | Cost ceiling EUR 5,200 / EUR 3,000 per m²; base cap EUR 4,000 / EUR 2,000 per m², subject to all conditions below | https://www.gesetze-im-internet.de/estg/__7b.html; [ELSTER, Anlage V lines 36–38](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026) |
| Acquisition-related works | Capitalise qualifying works within three years if aggregate cost without VAT exceeds 15% of building acquisition cost | https://www.gesetze-im-internet.de/estg/__6.html; [BFH IX R 29/21, reasons II.3](https://www.bundesfinanzhof.de/de/entscheidung/entscheidungen-online/detail/STRE202310008) |
| Larger maintenance, eligible private mainly residential building | Even spread over two to five years; housing area must exceed half of usable area | https://www.gesetze-im-internet.de/estdv_1955/__82b.html; [ELSTER, Anlage V lines 55–72](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026) |
| Home let below market | Below 50%: split; at least 66%, permanent housing let: fully paid; intermediate band needs forecast | https://www.gesetze-im-internet.de/estg/__21.html; [ELSTER, Anlage V lines 87–88](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026) |
| Low-value movable item, such as a piece of furniture | Deduct at once if it can be used on its own and cost not more than EUR 800 without VAT | [§ 6(2) EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-6/inhalt.html); [ELSTER, lines 42–45](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026) |
| Car travel to the property | Actual cost or EUR 0.30 per km driven | https://www.gesetze-im-internet.de/brkg_2005/__5.html |
| Commuting allowance, only if the property is a first place of activity | EUR 0.38 per full km one way from 2026, at most EUR 4,500 a year without a car of your own or one provided for your use | [§ 9(1) no. 4 EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/4-Ueberschuss-d-Einnahmen-ueber-die-Werbungsk-8-9a/Paragraf-9/inhalt.html) |
| Private sale of land or a flat | Taxable if not more than ten years lie between purchase and sale; free if all private-sale gains of the year are less than EUR 1,000 | https://www.gesetze-im-internet.de/estg/__23.html |
| Loss carry-back | Up to EUR 1,000,000 (EUR 2,000,000 joint) | [§ 10d(1) EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/5-Sonderausgaben-10-10g/Paragraf-10d/inhalt.html) |
| Loss carry-forward | Without limit up to EUR 1 million of total income (EUR 2 million joint), then 70% of the excess for 2024 to 2027 and 60% from 2028 | [§ 10d(2) EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/5-Sonderausgaben-10-10g/Paragraf-10d/inhalt.html) |
| Employee must file | Other income without wage tax is more than EUR 410 | [§ 46(2) no. 1 EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/VI-Steuererhebung-36-47/4-Veranl-von-Stpfl-mit-steuerabzugspfl-Eink-46-47/Paragraf-46/inhalt.html) |
| Prepayments | Set only if at least EUR 400 a year and EUR 100 per date | https://www.gesetze-im-internet.de/estg/__37.html |
| VAT on an opted commercial let / on short guest stays | 19% / 7% | [§ 12(1), (2) no. 11 UStG](https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/IV-Steuer-und-Vorsteuer/Paragraf-12/inhalt.html) |
| Late-filing surcharge | 0.25% of the net tax for each started month, at least EUR 25 a month, at most EUR 25,000 | [§ 152(5), (10) AO](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Vierter-Teil/Zweiter-Abschnitt/Zweiter-Unterabschnitt/Paragraf-152/inhalt.html) |
| Interest on back tax and refunds | 0.15% a month, from 15 months after the year | [§ 233a(2)](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Fuenfter-Teil/Zweiter-Abschnitt/Erster-Unterabschnitt/Paragraf-233a/inhalt.html) and [§ 238(1a) AO](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Fuenfter-Teil/Zweiter-Abschnitt/Erster-Unterabschnitt/Paragraf-238/inhalt.html) |

## The base

### Income and timing

- **Income**: rent; Umlagen (running costs paid by the tenant); settlement back-payments; a deposit kept and set off against rent, running costs or damage; payments for antenna, wind or Wi-Fi sites; a furniture surcharge; VAT received on an opted let; grants for maintenance, interest or rent (2026 instructions, lines 13 to 31). A grant paid in return for a rent cap or for letting to a set group may be spread over the years it binds the landlord. A grant towards buying or building goes in line 89 and reduces the AfA base ([ELSTER 2026](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)). A refundable deposit is not income while held.
- **Umlagen count twice**: income when received; the running costs paid are Werbungskosten.
- **Ordinary cash timing:** receipts in the calendar year received and expenses in the year paid ([§ 11 EStG](https://www.gesetze-im-internet.de/estg/__11.html)); capitalisation, AfA and maintenance spreading take precedence where applicable. Three exceptions apply:
  - **Around year-end.** Regularly recurring items, such as monthly rent, that are paid shortly before or after the turn of the year belong to the year they relate to. "Shortly" is as a rule up to ten days, and the payment must also fall due within those days ([§ 11 EStG and H 11 EStH](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/6-Vereinnahmung-und-Verausgabung-11-11b/Paragraf-11/inhalt.html)).
  - **Paid in advance for more than five years.** The payer **must** spread the cost over the period. The landlord **may** spread the rent received (§ 11(1) sentence 3, (2) sentence 3).
  - **Loan discount (Disagio).** Deduct it when paid so far as it is at market level. ELSTER accepts this if the interest rate is fixed for at least five years and the discount is not more than 5%. Otherwise spread it evenly over the fixed-rate period, or over the loan term if no rate is fixed ([ELSTER 2026, lines 46–48](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)).

### Werbungskosten ([§ 9 EStG](https://www.gesetze-im-internet.de/estg/__9.html))

Costs "zur Erwerbung, Sicherung und Erhaltung der Einnahmen", deductible in the year paid, only for a property that earns or is intended to earn rent. Costs attributable to the owner’s private use or free-use parts are not rental expenses. Letting individual rooms within the owner’s home can generate deductible rental costs; allocate those costs to the actual let part.

- **Deductible**: loan interest so far as linked to the property, and the cost of raising the loan (§ 9(1) no. 1); property tax, other public charges and building insurance (no. 2); AfA and § 7b (no. 7); liability insurance; running costs, including those passed on; Hausgeld **except** the maintenance-reserve part, which is deductible only when the owners' association spends it; management; the tax adviser's rental share; tenancy legal fees; advertising and the broker for finding a tenant; rent-account fees; maintenance.
- **Travel:** for a personally used car on qualifying non-commuting rental journeys, actual costs or EUR 0.30 per kilometre **driven** ([§ 9(1) no. 4a, (3) EStG](https://www.gesetze-im-internet.de/estg/__9.html), importing the highest applicable [§ 5 BRKG](https://www.gesetze-im-internet.de/brkg_2005/__5.html) mileage rate). With a modest property holding, the landlord normally manages it from home, so home is the regular workplace and occasional trips to the let property are Werbungskosten ([R 21.2(4) EStR](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/8-Die-einzelnen-Einkunftsarten-13-24b/f-Vermietung-und-Verpachtung-21/Paragraf-21/inhalt.html)). If the property itself is a first place of activity, the commuting allowance applies instead: EUR 0.38 per full kilometre one way from 2026, at most EUR 4,500 a year unless the landlord uses their own car or one provided to them ([§ 9(1) no. 4 EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/4-Ueberschuss-d-Einnahmen-ueber-die-Werbungsk-8-9a/Paragraf-9/inhalt.html)). Very frequent trips or a large holding may lead there: Check this point with one of our partner accountants. Do not use a one-way inspection rate.
Loan principal is not interest; purchase transfer tax, notary and buyer's broker costs form acquisition cost instead of an immediate expense ([§ 255(1) HGB](https://www.gesetze-im-internet.de/hgb/__255.html)). Do not deduct private-only/free-use costs or reserve contributions. Also not deductible:

- **Income tax and other personal taxes**, such as the solidarity surcharge and church tax, with the interest and surcharges on them ([§ 12 no. 3 EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/7-Nicht-abzugsfaehige-Ausgaben-12/Paragraf-12/inhalt.html)).
- **Fines** set by a court or authority in Germany or another EU state, with the connected costs ([§ 4(5) no. 8 EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-4/inhalt.html) through [§ 9(5)](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/4-Ueberschuss-d-Einnahmen-ueber-die-Werbungsk-8-9a/Paragraf-9/inhalt.html)).
- **The § 35c energy credit** is no route for a let property. It needs a building used **only** for the owner's own housing, and it excludes costs already deducted as Werbungskosten ([§ 35c(2), (3) EStG](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/V-Steuerermaessigungen-34c-35c/6-Steuererm.-fuer-energetische-Massnahmen-35c/Paragraf-35c/inhalt.html)). Energy works on a let property are maintenance or production cost under the rules below.

For mixed private/rental use, directly attribute identifiable costs and document a justified allocation of shared costs ([ELSTER 2026, Werbungskosten](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)). The original allocation example remains: rented-room repair EUR 1,000 plus shared roof repair EUR 10,000 at an independently supported 20% rental share gives EUR 3,000 before capital/spreading/cheap-let limits. The 20% is a stipulated fact, not a universal prescribed percentage.

### Building depreciation (AfA, [§ 7 EStG](https://www.gesetze-im-internet.de/estg/__7.html))

- **Completion date decides the straight-line rate**, not the purchase date: 3% after 2022, 2% for 1925 to 2022, 2.5% before 1925 (§ 7(4) sentence 1 no. 2). This covers every privately held building, housing or not, including flats and separate parts of a building (§ 7(5b)). The separate 3% rate in no. 1 is for business-asset buildings not used for housing: never use it for a private shop or office completed before 2023.
- **Shorter actual life.** If the actual life is under 33 years (completed after 2022), 50 years (1925 to 2022) or 40 years (before 1925), AfA may follow that life (§ 7(4) sentence 2). It is an exceptional case and the owner must prove it to the tax office ([ELSTER 2026, lines 33–35](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)). Whether a given report is enough proof: Check this point with one of our partner accountants.
- **Older staged rates, § 7(5).** Housing built, or bought in its completion year, under an application or contract before 1 January 2006 may still be on a staged table. Continue the table that past returns used and take a full first year: the monthly cut does not apply ([§ 7(5) sentence 3 EStG](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-7/inhalt.html)). Ask for past returns. The tables for homes:

| Application or contract | Yearly rates on cost |
|---|---|
| Before 1 January 1995 | 8 years 5%, 6 years 2.5%, 36 years 1.25% |
| After 28 February 1989 and before 1 January 1996 | 4 years 7%, 6 years 5%, 6 years 2%, 24 years 1.25% |
| 1996 to 2003 | 8 years 5%, 6 years 2.5%, 36 years 1.25% |
| 2004 and 2005 | 10 years 4%, 8 years 2.5%, 32 years 1.25% |

- **Gift or inheritance.** The new owner continues the previous owner's cost base and rate, adds their own production cost, and stops once both together have written the building off ([§ 11d(1) EStDV](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-7/inhalt.html)). Do not overwrite previous deductions.
- **Declining-balance AfA, § 7(5a).** Instead of 3% straight-line, 5% of the remaining value ("Restwert") each year, so far as the building is used for **housing**, if all hold: it is in Germany, the EU or the EEA; the client built it, or bought it by the end of the completion year; and construction started (the date on the construction-start notice required by state law; where none is required, the client declares a voluntary notice) or the binding purchase contract was made after 30 September 2023 and before 1 October 2029. No extraordinary write-down while it runs. Switching to straight-line is allowed, then on the remaining value and remaining life.
- **Base:** individually attributable acquisition and incidental cost under [§ 255 HGB](https://www.gesetze-im-internet.de/hgb/__255.html), split between building and non-depreciable land by relative market values, not the residual method. Exclude a purchased maintenance reserve ([ELSTER 2026](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)). The [BMF price-split tool](https://www.bundesfinanzministerium.de/Content/DE/Downloads/Steuern/Berechnung-Aufteilung-Grundstueckskaufpreis.html) makes or tests a split. Take acquisition grants off the base (line 89). A former own home let for the first time needs a first AfA computation ([ELSTER 2026](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)). A split agreed in the purchase contract is used if it is not a sham or an abuse, reflects the real values and looks economically sound. Otherwise the price is split by market values ([H 7.3 EStH](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-7/inhalt.html)). The tax office may challenge a high building share. How far an expert valuation binds the office: Check this point with one of our partner accountants.
- **First-year month cut.** Cut one twelfth for each full month before the month of acquisition or completion (§ 7(1) sentence 4). Statute applies it to § 7(5a) (sentence 5). For straight-line AfA, the BMF letter of 21 May 2025 on § 7b says so too: "bei Fertigstellung nach dem 31. Januar wäre eine zeitanteilige Kürzung der linearen AfA im Jahr der Fertigstellung erforderlich" (example 7). Only the old staged § 7(5) rates take a full first year.
- **For example**: completed February 2026, bought with benefit and burden from 1 April 2026, building share EUR 300,000. Declining-balance: 300,000 × 5% × 9/12 = EUR 11,250 in 2026; 2027: (300,000 − 11,250) × 5% = EUR 14,437.50. Straight-line instead: 300,000 × 3% × 9/12 = EUR 6,750. The binding contract was made in March 2026. Total acquisition cost is EUR 400,000, including land of EUR 100,000. From April, rent is EUR 1,200 plus Umlagen of EUR 250 a month: income is 9 × (1,200 + 250) = EUR 13,050. Interest of EUR 9,000, running costs of EUR 2,250 and management of EUR 600 total EUR 11,850. The declining-balance loss is 13,050 − 11,850 − 11,250 = EUR 10,050; with straight-line AfA the loss is EUR 5,550.
- **End:** until fully written off. In the year of sale, or when letting ends, deduct only the part of the yearly AfA from 1 January to that date ([R 7.4(8) EStR](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-7/inhalt.html)).

### § 7b special depreciation for new rental flats ([§ 7b EStG](https://www.gesetze-im-internet.de/estg/__7b.html))

Up to 5% of the base in the year of acquisition or production and the three following years, on top of normal AfA under § 7(4) or § 7(5a). All must hold:

- The building work creates **new** flats that did not exist before and satisfy [§ 181(9) BewG](https://www.gesetze-im-internet.de/bewg/__181.html): a structurally separate, self-contained household unit, independent access, kitchen, bathroom/shower and toilet, normally at least 20 m², under a building application or notice in the **old window** (after 31 August 2018 and before 1 January 2022) or the **new window** (after 31 December 2022 and before 1 October 2029). Nothing applied for in 2022 qualifies.
- **Demolition and replacement.** Check the number of dwellings on the plot before and after the work. In [BFH IX R 24/24, reasons II.1(c)–(d) and II.2](https://www.bundesfinanzhof.de/de/entscheidung/entscheidungen-online/detail/STRE202520290/), the court denied the 2020 claim because the owner planned a one-for-one replacement when demolishing the old house. A later, independently planned build may qualify. Obtain the plans, application and demolition dates. If the connection is unclear or a replacement falls in the new window, check this point with one of our partner accountants before claiming.
- Cost per m² of living space **not more than** the cliff (EUR 3,000 old window, EUR 5,200 new window), or no § 7b at all. The base is capped per m² (EUR 2,000 old, EUR 4,000 new). Normal AfA still runs on full cost (BMF letter of 21 May 2025, para. 65).
- In the EU, or a state giving the required administrative help. If bought, bought by the end of the completion year; only the buyer claims.
- Let **for housing, against payment**, in that year and the **nine** following years. Short-term guest accommodation is not housing (§ 7b(2) no. 3).
- New window only: the building meets "Effizienzhaus 40" with sustainability class, proven by the "Qualitätssiegel Nachhaltiges Gebäude".
- **Old window ends with 2026**: claims are allowed "letztmalig für den Veranlagungszeitraum 2026" ([§ 52(15a)](https://www.gesetze-im-internet.de/estg/__52.html)), even if four years have not run. A qualifying buyer who started in 2024 can claim 2024 to 2026 and loses the fourth year (BMF letter, para. 16, example 1). The new window has no such end.
- **Claw-back** of all past claims if the flat is not let for housing for ten years, is sold in that time with the gain untaxed, or later costs push it over the cliff within three years after the year of acquisition or production (§ 7b(4)).
- **2027 follow-up for the old-window buyer.** For the 2024 acquisition above, the last special deduction is for 2026. In 2027, still check whether later acquisition or production costs take the flat above the old cost ceiling. The three years after the purchase year are 2025–2027. Monitor paid residential use and any sale with an untaxed gain through 2033, the ninth year after purchase ([§ 7b(4) EStG](https://www.gesetze-im-internet.de/estg/__7b.html)).
- **After the four-year benefit period**, regular AfA uses the remaining value and the § 7(4) percentage determined from the remaining mathematical useful life; for § 7(5a), apply its 5% rate to that remaining value ([§ 7a(9) EStG](https://www.gesetze-im-internet.de/estg/__7a.html); BMF letter, para. 66). The old-window 2026 sunset does not shorten that four-year period: the 2024 buyer above still uses unchanged regular AfA in 2027 and changes to § 7a(9) in 2028 (BMF para. 16). Establish the actual historical normal/special deductions and useful-life branch before computing; do not substitute a guessed partial-year balance.
- **De minimis aid, new window:** only a claimant who takes § 7b against farming, business or self-employed income must meet and prove the EU aid conditions (§ 7b(5); [ELSTER 2026, lines 36–38](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)). A private landlord with rental income has no aid test here and can claim if the other conditions hold.
- **De minimis aid, old window:** § 7b counts as de minimis aid for every claimant. The tax office grants it only if the EU aid conditions are met. State the other de minimis aid received in the current and the two previous calendar years on the checklist in the BMF letter and send it with the return ([ELSTER 2026, lines 36–38](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)). Aid limits and adding up aid from several sources: Check this point with one of our partner accountants.
- **For example**: an 80 m² flat applied for in 2024, completed and bought January 2026, Effizienzhaus 40 with the seal, let long-term; assume a qualifying dwelling and location and a private landlord, so no aid test, cost of the flat without land EUR 400,000 (land never enters § 7b: BMF letter, para. 43). 400,000 / 80 = EUR 5,000 per m², not over 5,200: qualifies. Base cap 80 × 4,000 = EUR 320,000; § 7b 320,000 × 5% = EUR 16,000 a year for 2026 to 2029, plus straight-line 400,000 × 3% = EUR 12,000 (January, no cut). At EUR 420,000 (EUR 5,250 per m²) there is no § 7b.

Continuing that fully qualifying January 2026 straight-line example, four full years through 2029 deduct 4 × (EUR 12,000 regular AfA + EUR 16,000 special AfA). The residual building value is EUR 288,000. The mathematical 3% life is 100/3 years; after four years, 88/3 years remain. Regular annual AfA from 2030 is therefore EUR 288,000 ÷ (88/3) = EUR 9,818.1818… (EUR 9,818.18 displayed). This display rounding is not an independently established assessment-rounding rule. It is a January full-year fixture, not a formula for unverified historical partial-year or shorter-life facts.

Source for the letter: [BMF letter of 21 May 2025 on § 7b EStG](https://www.bundesfinanzministerium.de/Content/DE/Downloads/BMF_Schreiben/Steuerarten/Einkommensteuer/2025-05-21-anwendungsschreiben-7b-estg-neu.pdf?__blob=publicationFile&v=5).

### Maintenance or production cost

- **Maintenance** preserves or restores the condition, subject to the acquisition/production-cost rules and three-year test. Repainting, heating, roof and window labels alone do not decide deductibility. Doubtful classifications: Check this point with one of our partner accountants.
- **Production cost** creates something new, extends, or substantially improves beyond the original condition ([§ 255(2) HGB](https://www.gesetze-im-internet.de/hgb/__255.html)): balcony, attic conversion, lift, lifting the standard (judged mainly by heating, sanitary and electrical installations and windows). The 2025 instructions: works that bring the flat or building "auf einen höheren Standard" are production or acquisition cost. Capitalised and depreciated with the building.
- **Bought in a poor state**: making non-working essential parts work again (defective heating, water or fire damage), and change-of-use works before first use, are **acquisition** cost (2025 instructions).
- **The 15% rule, acquisition-related production cost** ([§ 6(1) no. 1a EStG](https://www.gesetze-im-internet.de/estg/__6.html), applied to Werbungskosten by § 9(5) sentence 2). Repair and modernisation works carried out **within three years** of acquisition become production cost if their total cost **without VAT** "15 Prozent der Anschaffungskosten des Gebäudes übersteigen". It is a cliff: over it, **all** of them are capitalised. The three years are added up, so a later job can pull earlier deductions back in. Exactly 15% is not over. Not counted: extensions, and maintenance that usually recurs every year, such as servicing.
- **For example**: building completed 1970, bought May 2025, building share EUR 200,000, so the limit is EUR 30,000. Works without VAT: EUR 12,000 in 2025 (deducted on the 2025 return) and EUR 19,000 in 2026. Total EUR 31,000 is over EUR 30,000: all of it is production cost, including 2025, and is depreciated at 2% with the building: EUR 31,000 × 2% = EUR 620 for a full year. The 2025 assessment is changed even if it is final, because going over the 15% limit later counts as a retroactive event ([§ 175(1) no. 2 AO and AEAO, examples of retroactive events](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Vierter-Teil/Dritter-Abschnitt/Erster-Unterabschnitt/III/Paragraf-175/inhalt.html)). The time limit runs from the end of 2026, the year the limit was passed. Interest on the extra 2025 tax starts 15 months after the end of 2026, on 1 April 2028 ([§ 233a(2a) AO](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Fuenfter-Teil/Zweiter-Abschnitt/Erster-Unterabschnitt/Paragraf-233a/inhalt.html)). With 2026 works of EUR 18,000 the total is exactly EUR 30,000: not over, judge each job on its own.
- **Spreading, [§ 82b EStDV](https://www.gesetze-im-internet.de/estdv_1955/__82b.html).** Larger maintenance may be spread evenly over two to five years if, **when paid**, the building is not a business asset and is **mainly** housing: housing floor area more than half the usable area; garages count as housing up to one car per flat. On sale, transfer into a business or end of letting, the rest is deducted that year. Co-owners must use the same period. Works in redevelopment areas and on listed buildings (§§ 11a, 11b EStG, §§ 7h, 7i): Check this point with one of our partner accountants.

### Furniture

Furniture premiums are rent. Depreciate furniture and fitted kitchens over their normal useful life (§ 7(1) EStG; lines 42 to 45). An item that can be used on its own and cost not more than EUR 800 without VAT may be deducted in full in the year of purchase; enter it in lines 80 to 82 ([§ 6(2) EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-6/inhalt.html) through § 9(1) no. 7; [ELSTER 2026](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)). This Guide gives no fixed number of years for a kitchen or furniture. For the cheap-let comparison, use a furniture adjustment already provided by the local rent index without adding it twice. Otherwise add a surcharge only if it can be established from the local market for furnished lets; if no market value can be determined, no surcharge is added. Never derive it from monthly furniture AfA or a standard investment return ([BFH, 6 February 2018, IX R 14/17, paras. 18 to 20](https://www.bundesfinanzhof.de/de/entscheidung/entscheidungen-online/detail/pdf/STRE201810105?type=1646225765)).

### Cheap lets: the 50% and 66% rules ([§ 21(2) EStG](https://www.gesetze-im-internet.de/estg/__21.html))

Applies to letting a **home for living in**, to any tenant; it mostly bites on relatives.

| Rent including Umlagen, as share of local market rent including passable costs | Result |
|---|---|
| Less than 50% | Split into a paid and an unpaid part; costs deductible only for the paid part |
| At least 50% and less than 66% | Under the 2026 ELSTER instructions, no split if the 30-year forecast below expects no loss, including zero. If it expects a loss, split as for less than 50%. |
| At least 66%, permanent home let | Deemed fully paid; ordinary expense conditions still apply |

- **Compare** rent paid including Umlagen with market rent including passable running costs, never cold rent with cold rent (2025 instructions).
- **The split**: costs in the ratio of agreed rent to market rent. On the 2025 form enter all costs in full (lines 33 to 84) and the cut percentage in line 87, or an amount in line 88 if only part of the property is let cheaply. The tax office makes the cut.
- **Forecast (Totalüberschussprognose):** the [2026 ELSTER instructions](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026) retain the no-loss test for the band at least 50% but below 66%, including a zero result. They point to the [BMF letter of 8 October 2004](https://esth.bundesfinanzministerium.de/esth/2025/B-Anhaenge/Anhang-30/II/inhalt.html), printed with its notes in the official income tax handbook 2025, for the method ("para." below). The notes apply para. 13 with 50% and 66% from 2021.
  - **Period**: 30 years. For a cheap let, count from the date of its tenancy contract and leave out earlier lets of the same flat and other flats (para. 34, example 2). For a let already running, the years already past count too: take their actual results, with the AfA changed to straight-line, and add the estimate for the years that are left (para. 34, last example).
  - **AfA**: use the straight-line § 7(4) rate, not the declining-balance or special depreciation actually claimed (para. 34).
  - **Estimate**: use the average income and costs of the last five years as a rule, unless the client shows objective facts about future changes. Future maintenance may be estimated along § 28 of the Second Computation Ordinance (para. 34).
  - **Safety margins**: raise total estimated income by 10% and cut total estimated costs by 10% (para. 34).
  - **Leave out** private sale gains, taxable under § 23 or not (para. 34).
  - **Result**: zero or a surplus gives full deduction. A loss splits the let as under 50%.
  - **For example**: rent with Umlagen EUR 7,200 a year is 57.14% of market rent. Expected yearly interest and running costs are EUR 5,000 and straight-line AfA is EUR 2,400. Income 7,200 × 110% = EUR 7,920. Costs 7,400 × 90% = EUR 6,660. The surplus is EUR 1,260 a year, or EUR 37,800 over 30 years if nothing changes, so all costs count.
- **Market rent**: the local rent index (Mietspiegel); failing that, equally valid: a publicly appointed and sworn expert's reasoned report, a rent database, or rents for at least three comparable flats (§ 558a(2) nos. 2 to 4 BGB, per the 2026 instructions).
- **Outside § 21(2)**: commercial space; the 66% sentence covers only permanent home lets. A cheap let of an office to a relative: Check this point with one of our partner accountants.

### Vacancy, holiday lets, VAT and losses

#### Vacancy and the intention to make a surplus (Liebhaberei)

Source for this part and the next: [BMF letter of 8 October 2004](https://esth.bundesfinanzministerium.de/esth/2025/B-Anhaenge/Anhang-30/II/inhalt.html) (BStBl I p. 933) with its notes in the official income tax handbook 2025, Anhang 30 II ("para." below).

- **Long-term home lets.** A let of a flat meant to last is taken to aim at a surplus without a test (para. 1). That does not cover commercial premises or undeveloped land (note to para. 1): there the forecast decides.
- **Signs against the intention** (paras. 5 to 7): a let planned only for a time, such as a fixed-term lease with stated own use or sale, short financing or an early search for a buyer; or a sale or own use within, as a rule, five years of purchase or completion with only losses in that time. The client can answer this by showing that the decision to sell or move in came later (para. 9).
- **Let for a limited time.** The forecast covers only the actual letting period and uses the depreciation actually claimed (para. 36).
- **Vacancy.** Costs are deductible before the first let once objective facts show a final decision to let for good (para. 25). In a gap after a long-term let they stay deductible while the owner makes serious and lasting efforts to let, for example through an agent or repeated advertisements, even if the flat is also offered for sale (para. 26). The client carries the proof (para. 27).
- **When vacancy costs stop.** Without lasting efforts, or if the flat cannot be let in the foreseeable future, the intention can lapse (notes to para. 26).
- **Without the intention** the losses do not count. If that shows only later, final assessments may be changed under § 173(1) no. 1 AO (para. 10).

Keep actual use days and marketing evidence; recurring annual losses alone do not establish an answer.

#### Holiday flats and short stays

- **Let only to changing guests** and held ready for them the rest of the time: the intention is accepted without a test, whether the owner lets directly or through an agent (para. 16). Exception: if letting days fall short of the usual local letting time by **at least 25%**, with no obstacle to letting, a forecast is needed (note to para. 16).
- **Proving there is no own use** (para. 17). The client shows one of these: an unrelated agent decides on letting and own use is excluded by contract for the whole year; the flat is in, or right next to, the client's own home, which meets the client's needs and has room to put up guests; the client has more than one holiday flat in the place and uses only one; or letting days at least equal the local seasonal average. Otherwise the client must show it in another way, and with too few letting days must prove stronger advertising (para. 18).
- **Not own use**: short stays for servicing, key handover, cleaning, checks, repairs or owners' meetings. Stays of more than one day or with family need explaining (para. 19).
- **Used by the owner part of the time**, reserved for own use or lent free: always test by forecast (para. 21), for the flat as a whole (para. 34). Include only costs for letting days and for vacancy that belongs to letting (para. 39). Split mixed costs, such as interest, property charges, maintenance, AfA and insurance, by the time of each use (para. 40).
- **Sharing out vacancy** (paras. 22, 23). If own use is limited to set times, only those times are own use. If own use is possible at any time, split vacancy by the ratio of actual own use to actual letting. If the extent of own use cannot be established, split vacancy 50/50.
- **Local letting days**: ask the tourist office, the municipality or the spa administration ([ELSTER 2026, V-FeWo](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)).
- **Other effects.** No § 7b for short-term lets. Hotel-like services may make the let a trade: see `de-trade-tax`.

#### VAT

- **Exempt:** letting land and buildings, including homes ([§ 4 no. 12 sentence 1 letter a UStG](https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/II-Steuerbefreiungen-und-Steuerverguetungen/Paragraf-4/inhalt.html)).
- **Taxable:** rooms held for short guest stays, parking spaces let on their own, short lets on campsites and operating fixtures (sentence 2).
- **Parking space with a flat or office.** It is VAT-exempt if it goes with a VAT-exempt let to the **same tenant**, and the space is in the same building complex or right next to it. Two contracts, even signed at different times, do no harm. It is taxable if the landlord or the tenant of the space is a different person, for example the tenant's son ([UStAE 4.12.2(3)](https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/II-Steuerbefreiungen-und-Steuerverguetungen/Paragraf-4/inhalt.html)).
- **Option to tax.** The landlord may charge VAT only on a let **to another business for its business**, and only so far as the tenant uses the property **exclusively** for sales that do not block input VAT. The landlord must prove this ([§ 9(1), (2) UStG](https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/II-Steuerbefreiungen-und-Steuerverguetungen/Paragraf-9/inhalt.html)). There is no option for a private tenant.
- **Older buildings** escape the exclusive-use test in § 9(2). This covers homes completed before 1 April 1985 and other non-business buildings completed before 1 January 1986, if building began before 1 June 1984. It also covers other buildings completed before 1 January 1998, if building began before 11 November 1993 ([§ 27(2) UStG](https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/VII-Durchfuehrung-Bussgeld-Straf-Verfahrens-Uebergangs-und-Schlussvorschriften/Paragraf-27/inhalt.html)).
- **Rates.** 19% on an opted let. 7% on short guest stays and short lets of camping pitches, but not on services that do not directly serve the letting, even if the price includes them ([§ 12(1), (2) no. 11 UStG](https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/IV-Steuer-und-Vorsteuer/Paragraf-12/inhalt.html)). Breakfast is such a service. From 1 January 2026 restaurant and catering services are taxed at 7% for food and 19% for drinks ([Finance Ministry, changes in 2026](https://www.bundesfinanzministerium.de/Content/DE/Standardartikel/Themen/Steuern/das-aendert-sich-2026.html)).
- **On the income tax return** of an opted let, VAT received is income (line 27). Input VAT on purchase or production cost that is written off, and on spread maintenance, goes in lines 80 to 82 ([ELSTER 2026](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)).
- **Input VAT.** VAT on costs used for an exempt let cannot be recovered. VAT on costs used for a taxed let can, with a proper invoice. Split costs that serve both by economic use ([§ 15(1), (2), (4) UStG](https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/IV-Steuer-und-Vorsteuer/Paragraf-15/inhalt.html)). A later change between taxed and exempt use (§ 15a UStG): Check this point with one of our partner accountants.
- **Small businesses** (§ 19 UStG): use `germany-vat-return` and `de-vat-annual-and-special-schemes` for the turnover limits.

#### Losses ([§ 10d EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/5-Sonderausgaben-10-10g/Paragraf-10d/inhalt.html))

- **Same year.** The result of each kind of income goes into the sum of income ([§ 2(3) EStG](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/1-Sachliche-Voraussetzungen-fuer-die-Best.-2-2a/Paragraf-2/inhalt.html)), so a rental loss first reduces other income of the same year.
- **Carry-back.** Up to EUR 1,000,000 (EUR 2,000,000 for a jointly assessed couple) to the year before, then to the second year before. The client may waive it only in full.
- **Carry-forward.** What is left goes to later years: without limit up to total income of EUR 1 million (EUR 2 million joint), then up to 70% of the income above that. The 70% rate applies for 2024 to 2027. From 2028 it is 60% again ([Growth Opportunities Act, Article 6 and Article 35(9), BGBl. 2024 I No. 108](https://www.recht.bund.de/bgbl/1/2024/108/regelungstext.pdf?__blob=publicationFile&v=1)).
- **Loss notice.** The loss left at year-end is fixed in a separate notice (§ 10d(4)). Check that it was issued.
- **For example**: the EUR 10,050 rental loss above, with other 2026 income of EUR 6,000, leaves EUR 4,050. That goes back to 2025, then 2024, or forward if the client waives the carry-back.
- **Loss schemes**, §§ 15a and 15b: Check this point with one of our partner accountants.

A computed rental loss still needs the intention to make a surplus.

### Sale within ten years ([§ 23 EStG](https://www.gesetze-im-internet.de/estg/__23.html), the Spekulationsfrist)

- A sale of land or a flat is a private sale if acquisition and sale are **not more than** ten years apart. Buildings put up or extended in the period are included.
- **Own-use exception**: used **only** for own housing between acquisition (or completion) and sale, **or** for own housing in the year of sale and the two years before. For the second route a let shortly before the sale does no harm if the owner lived there without a break on at least 1 January of the sale year, all of the year before, and at least 31 December of the second year before ([ELSTER 2026, Anlage SO](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)). A flat let throughout those years meets neither route. Rooms let to others stay taxable.
- **Depreciation comes back**: the cost is **reduced** by AfA, increased depreciation and special depreciation claimed (§ 23(3) sentence 4). Gain = price less reduced cost less selling costs.
- **Exemption limit**: tax-free only if all private-sale gains in the year total **less than** EUR 1,000; at EUR 1,000 or more, all is taxed. In a joint assessment each person has their own limit ([ELSTER 2026, Anlage SO](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)). Private-sale losses never offset rent. They offset only private-sale gains of the same year, then such gains of the year before or of later years ([§ 23(3) sentences 7 and 8 EStG](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/8-Die-einzelnen-Einkunftsarten-13-24b/g-Sonstige-Einkuenfte-22-23/Paragraf-23/inhalt.html)).
- **Gift or inheritance**: neither is a purchase. The ten years run from the previous owner's paid purchase ([§ 23(1) sentence 3 EStG and H 23 EStH](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/8-Die-einzelnen-Einkunftsarten-13-24b/g-Sonstige-Einkuenfte-22-23/Paragraf-23/inhalt.html)). Part-paid transfers and the division of an estate between heirs: Check this point with one of our partner accountants.
- **Also:** deduct any rest of a § 82b spread in the year of sale, and check the § 7b claw-back (see "Penalties and interest").
- **For example**: bought March 2019 for EUR 300,000 (building EUR 240,000 at 2% = EUR 4,800 a year); sold at the end of February 2026 for EUR 340,000; selling costs EUR 10,000. AfA claimed: 2019, ten months = EUR 4,000; 2020 to 2025, 6 × 4,800 = EUR 28,800; 2026, two months to the sale, 4,800 × 2/12 = EUR 800. Total EUR 33,600. Reduced cost EUR 266,400; gain 340,000 − 266,400 − 10,000 = EUR 63,600, all taxed. The example assumes this AfA was really deducted in each year. In a real case take the figures from the past assessments. More in `de-capital-gains`.

### Order of work

Fix the building share before the three-year 15% test, which measures against it. Complete the costs before the cheap-let cut, which applies to their total. Then work out the surplus or loss per property and apply the loss rules. Sharing the result between co-owners: Check this point with one of our partner accountants.

**Missing facts:** stop the affected computation. Uncertain repair classification, housing use, completion dates, land split, ownership or comparable rent: Check this point with one of our partner accountants. Do not capitalise by default or fill a missing input with zero.

## Deadlines and filing

- **Forms:** ELSTER's [2026 instructions](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026) are now substantive. Use Anlage V per built-on property and add V-FeWo for holiday/short-term letting. V-Sonstige covers the other routes such as communities/funds, subletting, undeveloped land and rights; specialist determinations remain referred. **2026 V-FeWo:** separate form per corresponding Anlage V, space for up to **three holiday flats and three short-term lettings**, with more forms as needed. The four-flat layout is historical 2025. For exclusively holiday-let properties the 2026 form compares actual/local average letting days over a continuous **three-to-five-year** period starting, ending or including 2026; the 25% test above uses that comparison. Where the owner also uses the flat, enter the days of own use, letting and vacancy.
- **Filing duty:** a landlord who is assessed anyway files Anlage V with the return. An employee must file if the total of other income without wage tax, such as rent, is **more than** EUR 410 ([§ 46(2) no. 1 EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/VI-Steuererhebung-36-47/4-Veranl-von-Stpfl-mit-steuerabzugspfl-Eink-46-47/Paragraf-46/inhalt.html)). In an assessment under § 46(2), such income of not more than EUR 410 is taken off again (§ 46(3)). Between EUR 410 and EUR 820 the relief is EUR 820 less that income ([§ 70 EStDV](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/VI-Steuererhebung-36-47/4-Veranl.-v-Stpfl-mit-steuerabzugspfl.-Eink.-46-47/Paragraf-46/inhalt.html)): with EUR 600, EUR 220 is taken off. An employee must also file, for example, after wages from several employers at once, where both spouses earned wages and one was taxed in class V or VI or by the factor method, or where a wage-tax allowance was entered, such as one for a rental loss, and total wages exceed the basic and standard allowances (§ 46(2) nos. 2 to 7; read the full list).
- **Electronic filing** is compulsory only with farming, business or self-employed income, and not in the cases of § 46(2) nos. 2 to 8. Rent alone does not trigger it. The office must grant an exception on request where electronic filing is unreasonable for the client, financially or personally ([§ 25(4) EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/III-Veranlagung-25-30/Paragraf-25/inhalt.html), [§ 150(8) AO](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Vierter-Teil/Zweiter-Abschnitt/Zweiter-Unterabschnitt/Paragraf-150/inhalt.html)).
- Do not infer no filing duty from a small rental result.
- **2026 return** ([§ 149 AO](https://www.gesetze-im-internet.de/ao_1977/__149.html)): for an ordinary required calendar-year return, without an adviser, seven months after the year: 31 July 2027 is a Saturday, so **Monday 2 August 2027** ([§ 108(3) AO](https://www.gesetze-im-internet.de/ao_1977/__108.html)). With an adviser, the last day of February of the second following year: **Tuesday 29 February 2028**. The tax office may call for an advised return earlier (§ 149(4)); effective extensions and local statutory holidays can change the actual due date.
- **2025 returns being filed now.** Without an adviser: due Friday 31 July 2026, passed. With an adviser: the last day of February 2027 is a Sunday, so **Monday 1 March 2027**. The extended dates in Art. 97 § 36(3) EGAO cover only "die Besteuerungszeiträume 2020 bis 2024" ([EGAO](https://www.gesetze-im-internet.de/aoeg_1977/art_97__36.html)). The advised 2024 return was due 30 April 2026 under that transitional rule. Use the 2025 Anlage V. If the property is a first place of activity, the 2025 commuting allowance is EUR 0.30 per full one-way kilometre for the first 20 km and EUR 0.38 for each further kilometre; from 2026 it is EUR 0.38 from the first kilometre ([§ 9(1) no. 4 EStG, 2025](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/4-Ueberschuss-der-Einnahmen-ueber-die-Wk-8-9a/Paragraf-9/inhalt.html) and [2026](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/4-Ueberschuss-d-Einnahmen-ueber-die-Werbungsk-8-9a/Paragraf-9/inhalt.html)).
- **Prepayments** ([§ 37 EStG](https://www.gesetze-im-internet.de/estg/__37.html)): 10 March, 10 June, 10 September, 10 December; set only if at least EUR 400 a year and EUR 100 per date. A building's rental loss reduces prepayments only for calendar years beginning **after** its acquisition or completion (§ 37(3) sentence 8); a building bought before the year it is completed counts from completion (sentence 9); the bar does not apply where § 7b is claimed (sentence 10). An employee can have a rental loss entered as a wage-tax allowance under the same timing rule, normally first for the year after purchase or completion ([§ 39a(1) no. 5 EStG and H 39a.2 LStH](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/VI-Steuererhebung-36-47/2-Steuerabzug-vom-Arbeitslohn-Lohnsteuer-38-42g/Paragraf-39a/inhalt.html)). Special prepayment adjustments: Check this point with one of our partner accountants. For example, a landlord who bought a new flat in 2026 with a EUR 10,050 loss cannot cut her 2026 prepayments for it; the timing bar clears from 2027, or where a valid § 7b claim removes it. Other notice/eligibility conditions remain.
- **Form workflow:** use the actual year's headings. Bank-text keywords are intake clues, not legal or line-placement authority. Reconcile a property schedule, transmit the relevant return, retain its acknowledgement and compare the assessment.

**Anlage V line map (2026 instructions).** Bank-text keywords in brackets. The 2026 instructions still use 2025 dates in some of their own examples.

| Lines | Content |
|---|---|
| 6 to 12 | File number 6; purchase and completion dates 7; sale 8; business identification number 9; use 10 (holiday or short stays: also V-FeWo); living space, own, free or holiday part 11 to 12 |
| 13 to 19 | Rent without Umlagen: homes 13 to 15 (MIETE), other rooms 16 to 18, relatives 19 |
| 20 to 24 | Umlagen 20 (NEBENKOSTEN); settlement 21 (NACHZAHLUNG); relatives 22 to 23; none agreed 24 |
| 25 to 31 | Deposit kept 25 (KAUTION); antenna, wind and Wi-Fi sites 26; VAT received 27; grants 29 to 31 |
| 32 | Total income |
| 33 to 45 | Building AfA 33 to 35; § 7b 36 to 38; §§ 7h, 7i 39 to 41; furniture and other movable items 42 to 45 |
| 46 to 51 | Interest 46 to 48 (DARLEHENSZINSEN); cost of raising the loan 49 to 51 |
| 55 to 72 | Maintenance (REPARATUR, HANDWERKER), including § 82b spreads |
| 73 to 78 | Running costs passed on 73 to 75 (GRUNDSTEUER, insurance, Hausgeld settlement); not passed on 76 to 78 (management, KONTOFÜHRUNG) |
| 80 to 83 | Other costs 80 to 82 (travel, adviser, tenant broker, items up to EUR 800, input VAT as above); total 83 |
| 85 to 89 | Result 85; share of each spouse 86; cheap-let cut 87 to 88; acquisition grants 89 |

Keyword placements the instructions do not name, such as GRUNDSTEUER, management, travel and adviser fees, are this Guide's reading of the headings. They do not change the total in line 83. **Leave out**: principal (TILGUNG), own transfers, deposit refunds, reserve payments until spent and personal taxes. Transfer tax (GRUNDERWERBSTEUER) goes into acquisition cost.

## Penalties and interest

- **Late-filing surcharge** ([§ 152 AO](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Vierter-Teil/Zweiter-Abschnitt/Zweiter-Unterabschnitt/Paragraf-152/inhalt.html)).
  - **Compulsory** if a yearly return is not filed within 14 months after the year (§ 152(2) no. 1), or if a return the office called in early is not filed by the date set (no. 3). For 2026 the 14 months end on 29 February 2028, the same day as the advised deadline.
  - **Not compulsory** if the deadline was extended, the tax is nil or negative, or the tax does not exceed prepayments and tax withheld (§ 152(3)). The office may then still charge it at its discretion (§ 152(1)). It must not charge it at discretion if the delay is shown to be excusable; an adviser's fault counts as the client's.
  - **Amount:** 0.25% of the tax, less prepayments and tax withheld, for each started month, at least EUR 25 a month (§ 152(5) sentence 2). It is rounded down to full euros and capped at EUR 25,000 (§ 152(10)).
  - **For example:** net tax of EUR 8,000 and three started months: 8,000 × 0.25% = EUR 20, so the EUR 25 minimum applies, and 3 × 25 = EUR 75.
  - For an unadvised 2025 return filed now, the surcharge is discretionary until the 14 months run out at the end of February 2027.
- **Interest** ([§ 233a(2) AO](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Fuenfter-Teil/Zweiter-Abschnitt/Erster-Unterabschnitt/Paragraf-233a/inhalt.html)): back tax and refunds carry interest of 0.15% a month ([§ 238(1a) AO](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Fuenfter-Teil/Zweiter-Abschnitt/Erster-Unterabschnitt/Paragraf-238/inhalt.html)), starting 15 months after the end of the tax year. For 2026 that is 1 April 2028. An extended filing date does not move the start.
- **§ 7b claw-back** ([§ 7b(4) EStG](https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-7b/inhalt.html)): the office changes earlier assessments even if they are final, and the time limit restarts at the end of the year of the triggering event. The later interest start for retroactive events in § 233a(2a) AO does not apply, so interest runs from the normal date for each year.
- **Later discovered facts** ([§ 173(1) AO](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Vierter-Teil/Dritter-Abschnitt/Erster-Unterabschnitt/III/Paragraf-173/inhalt.html)): the office can change an assessment upwards for new facts. It changes one downwards only if the client was not grossly at fault for the late discovery, unless the facts are linked to facts that raise the tax.
- **Under-declaration.** Giving the tax office false or incomplete tax facts and so shortening tax can be tax evasion, punished by a fine or up to five years in prison ([§ 370(1) AO](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Achter-Teil/Erster-Abschnitt/Paragraf-370/inhalt.html)).
- **Correcting a filed return.** A client who finds out, before the time limit for assessment ends, that a return was wrong or incomplete and that too little tax was or may be paid must tell the tax office **without delay** and correct it. Heirs have the same duty ([§ 153(1) AO](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Vierter-Teil/Zweiter-Abschnitt/Zweiter-Unterabschnitt/Paragraf-153/inhalt.html)).
- **Late payment.** 1% for each started month on the unpaid tax, rounded down to the next multiple of EUR 50. Nothing is charged for a delay of up to three days ([§ 240(1), (3) AO](https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Fuenfter-Teil/Zweiter-Abschnitt/Zweiter-Unterabschnitt/Paragraf-240/inhalt.html)).

## Cross-border points

- **Non-resident landlords** with German property are taxed on the rent ([§ 49(1) no. 6 EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/VIII-Besteuerung-beschraenkt-Stpfl-49-50a/Paragraf-49/inhalt.html)). They deduct only Werbungskosten linked to the German income, and for the tariff the basic allowance is added back to their taxable income ([§ 50(1) EStG](https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/VIII-Besteuerung-beschraenkt-Stpfl-49-50a/Paragraf-50/inhalt.html)). Compute the rental result here. Liability, options to be treated as a resident, and filing are in `de-non-resident-tax`.
- **German residents with property abroad**: file Anlage AUS as well as the rental forms ([ELSTER 2026](https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026)). Treaty exemption, credit and progression: Check this point with one of our partner accountants.
- **Property elsewhere in the EU or EEA**: § 7(5a) covers buildings in the EU or EEA, and § 7b covers flats in the EU or in states giving administrative help. This matters only where Germany taxes the property: Check this point with one of our partner accountants.
- **Moving in or out during the year** (`de-partners-and-part-year`): Check this point with one of our partner accountants.

Do not infer treaty relief or a basic allowance from this rental calculation.

## Two worked examples that recompute

Inputs are invented except the dated official 2025 parents case. Establish all expense/eligibility facts; a numeric loss does not prove usable tax relief.

### Example 1: a let flat bought in 2019, full year 2026

A flat completed in 1995, bought in 2019, let all of 2026 at market rent. Building share of cost EUR 180,000, so straight-line AfA at 2% (§ 7(4) no. 2(b)) is EUR 3,600. Rent EUR 950 a month plus Umlagen EUR 180. Paid in 2026: interest EUR 4,200; running costs EUR 2,160 (all passed on); Hausgeld excluding the reserve EUR 540 (the reserve part of EUR 600 is left out); a repair EUR 1,500; account fees EUR 60; principal EUR 6,000 (not deductible). Six trips by personally used car, 300 km driven in all, at 30 cents, assuming qualifying non-commuting rental travel.

Income is (950 + 180) × 12 = EUR 13,560. Werbungskosten are 3,600 + 4,200 + 2,160 + 540 + 1,500 + 90 + 60 = EUR 12,150. The rental surplus is EUR 1,410 before the tariff and goes in line 85.

```oa-check
name: DE 2026 let flat, 2% AfA, surplus
inputs:
  monthly_rent: 950
  monthly_umlagen: 180
  building_cost: 180000
  interest: 4200
  running_costs: 2160
  hausgeld_without_reserve: 540
  repairs: 1500
  km_driven: 300
  account_fees: 60
steps:
  - income: (monthly_rent + monthly_umlagen) * 12
  - afa: building_cost * 0.02
  - travel: km_driven * 0.30
  - costs: afa + interest + running_costs + hausgeld_without_reserve + repairs + travel + account_fees
  - surplus: income - costs
expected:
  income: 13560
  afa: 3600
  travel: 90
  costs: 12150
  surplus: 1410
```

### Example 2: cheap let to parents, original official tax year 2025

In the official **2025** case a married couple own a 60 m² flat and let it to the wife's parents for EUR 270 cold rent plus EUR 150 Umlagen a month. Local market rent is 60 m² × EUR 15 = EUR 900 plus EUR 150 passable costs = EUR 1,050. Costs: AfA EUR 3,000, running costs EUR 1,800, account fees EUR 120.

Rent paid including Umlagen is EUR 420, which is 40.00% of EUR 1,050: under 50%, so costs are split. The **2025** form shows income EUR 5,040 (line 32), costs in full EUR 4,920 (line 83), result before the cut EUR 120 (line 85), and the cut of 60.00% in line 87. After the cut only EUR 1,968 of costs is deductible, so the taxable surplus is EUR 3,072, EUR 1,536 for each spouse. Variants: rent of EUR 700 including Umlagen is 66.67%, fully paid; EUR 600 is 57.14%, in the forecast band: run the 30-year forecast under "Cheap lets".

```oa-check
name: DE 2025 cheap let to relatives at 40% of market rent
inputs:
  cold_rent: 270
  umlagen: 150
  market_cold_rent: 900
  afa: 3000
  running_costs: 1800
  account_fees: 120
steps:
  - rent_paid: cold_rent + umlagen
  - market_rent: market_cold_rent + umlagen
  - paid_share: rent_paid / market_rent
  - income: rent_paid * 12
  - costs_in_full: afa + running_costs + account_fees
  - line85_before_cut: income - costs_in_full
  - cut_percent: (1 - paid_share) * 100
  - deductible_costs: costs_in_full * paid_share
  - surplus: income - deductible_costs
  - per_spouse: surplus / 2
expected:
  paid_share: 0.40
  income: 5040
  costs_in_full: 4920
  line85_before_cut: 120
  cut_percent: 60
  deductible_costs: 1968
  surplus: 3072
  per_spouse: 1536
```

### Restored original 2025 cases

These invented inputs were in the first 2025 version. Their years and numbers are preserved; the added conditions must be established before using a tax result.

- **January 2023 completion:** price EUR 400,000, building EUR 300,000 and land EUR 100,000; rent including running-cost receipts EUR 14,400, interest EUR 8,000, property tax EUR 600, insurance EUR 400, management EUR 1,200. Assuming a full eligible 2025 rental year and ordinary 3% AfA EUR 9,000, costs total EUR 19,200 and rental loss EUR 4,800. Use it under "Losses".
- **1965 building:** building EUR 200,000, rent EUR 9,600, heating replacement EUR 12,000, other expenses EUR 2,000. Assuming actual maintenance outside capital rules, § 82b eligibility and five-year election, 2% AfA EUR 4,000 plus annual maintenance EUR 2,400 plus EUR 2,000 = costs EUR 8,400; surplus EUR 1,200. A like-for-like label alone does not prove those conditions.
- **Daughter's let:** EUR 400/month against EUR 700/month gives 57.142857%, not a rounded legal threshold. The old facts do not say whether both include the same passable costs. Reconcile the comparison first. If 57.14% holds, run the 30-year forecast under "Cheap lets".
- **Year 2 renovation:** property EUR 250,000, building EUR 180,000, bathroom/kitchen works EUR 30,000. If qualifying works within three years and the EUR 30,000 excludes VAT, the threshold is EUR 27,000; 30,000 / 180,000 = 16.6667%, so all EUR 30,000 is capitalised and building basis becomes EUR 210,000. VAT measurement, item classification and depreciation schedule are absent: Check this point with one of our partner accountants.

## Ask the client first

- When was the building completed, and when did you buy it (contract date, and the date benefit and burden passed)? Which AfA method and rate did past returns use? For a new flat: date of the building application, start of construction, living space in m², cost per m², energy standard.
- Is the property held privately or in a business? What share of the floor area is housing? Is any unit let short-term or as a holiday flat, and is there any own use?
- How was the price split between land and building, and who made the split?
- What rent and Umlagen does each tenant pay, and what is the local market rent? Is any tenant a relative?
- What works were done since the purchase, when, and at what cost without VAT?
- Do you live in Germany? Any co-owners, loans, a sale made or planned, or wage tax withheld on a job? Read existing records first. Co-ownership determinations, heirs, funds, usufruct/paid waiver, heritable building rights and special building regimes: Check this point with one of our partner accountants.

## Sources

Read dates identify substantive operative text, not HTTP status. Unchanged ordinary deadlines reuse the completed 26 November German proof; rental-specific missing dependencies and current forms were read afresh.

| Source and operative scope | Official URL | Read on |
|---|---|---|
| EStG letting scope and cheap-housing tests | https://www.gesetze-im-internet.de/estg/__21.html | 2026-11-27 |
| EStG rental expense/travel/acquisition-works bridges | https://www.gesetze-im-internet.de/estg/__9.html | 2026-11-27 |
| EStG ordinary cash timing; exceptions referred | https://www.gesetze-im-internet.de/estg/__11.html | 2026-11-27 |
| EStG building AfA, first-year cut and declining balance | https://www.gesetze-im-internet.de/estg/__7.html | 2026-11-27 |
| EStG new rental-flat eligibility/caps/claw-back | https://www.gesetze-im-internet.de/estg/__7b.html | 2026-11-27 |
| EStG remaining-value depreciation | https://www.gesetze-im-internet.de/estg/__7a.html | 2026-11-27 |
| EStG old-window sunset | https://www.gesetze-im-internet.de/estg/__52.html | 2026-11-27 |
| Statutory self-contained dwelling definition | https://www.gesetze-im-internet.de/bewg/__181.html | 2026-11-27 |
| Acquisition-related works test | https://www.gesetze-im-internet.de/estg/__6.html | 2026-11-27 |
| Maintenance spreading/termination | https://www.gesetze-im-internet.de/estdv_1955/__82b.html | 2026-11-27 |
| Acquisition/production-cost definitions | https://www.gesetze-im-internet.de/hgb/__255.html | 2026-11-27 |
| Imported car mileage rate | https://www.gesetze-im-internet.de/brkg_2005/__5.html | 2026-11-27 |
| Private sale period/exceptions, gain and restricted losses | https://www.gesetze-im-internet.de/estg/__23.html | 2026-11-27 |
| Rental-building prepayment timing and ordinary notice rules | https://www.gesetze-im-internet.de/estg/__37.html | 2026-11-27 |
| AO ordinary return deadlines/earlier demand and weekends, completed proof reused | https://www.gesetze-im-internet.de/ao_1977/__149.html; https://www.gesetze-im-internet.de/ao_1977/__108.html | 2026-11-26 |
| EGAO advised historical return transition, completed proof reused | https://www.gesetze-im-internet.de/aoeg_1977/art_97__36.html | 2026-11-26 |
| BMF relative-market-value price split | https://www.bundesfinanzministerium.de/Content/DE/Downloads/Steuern/Berechnung-Aufteilung-Grundstueckskaufpreis.html | 2026-11-27 |
| BMF new-flat letter: paras. 16, 59–66 and example 7 first-year note | https://www.bundesfinanzministerium.de/Content/DE/Downloads/BMF_Schreiben/Steuerarten/Einkommensteuer/2025-05-21-anwendungsschreiben-7b-estg-neu.pdf?__blob=publicationFile&v=5 | 2026-11-27 |
| BFH furniture premium, paras. 18–20; no historical rate-band import | https://www.bundesfinanzhof.de/de/entscheidung/entscheidungen-online/detail/pdf/STRE201810105?type=1646225765 | 2026-11-27 |
| ELSTER current Anlage V/V-FeWo, income/costs/cheap-let band, capacity and comparison period | https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026 | 2026-11-27 |
| ELSTER 2026 Anlage V lines 33–38, 55–72 and 87–88, parents example and V-FeWo comparison period | https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026 | 2026-12-19 |
| BFH IX R 29/21, 20 September 2022, reasons II.3, qualifying building works and threshold | https://www.bundesfinanzhof.de/de/entscheidung/entscheidungen-online/detail/STRE202310008 | 2026-12-19 |
| BFH IX R 24/24, 12 August 2025, reasons II.1(c)–(d) and II.2, replacement house under the 2020 rule | https://www.bundesfinanzhof.de/de/entscheidung/entscheidungen-online/detail/STRE202520290/ | 2026-12-19 |
| EStG § 2(3), sum of income, income tax handbook 2025 | https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/1-Sachliche-Voraussetzungen-fuer-die-Best.-2-2a/Paragraf-2/inhalt.html | 2026-12-24 |
| EStG § 7(4), (5), § 11d EStDV and R 7.4(8) EStR and H 7.3 EStH: price split, shorter life, staged rates, gifts, sale year | https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-7/inhalt.html | 2026-12-24 |
| EStG § 7b(4), claw-back procedure | https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-7b/inhalt.html | 2026-12-24 |
| EStG § 11 and H 11 EStH, cash timing exceptions | https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/6-Vereinnahmung-und-Verausgabung-11-11b/Paragraf-11/inhalt.html | 2026-12-24 |
| R 21.2(4) EStR, trips to the let property | https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/8-Die-einzelnen-Einkunftsarten-13-24b/f-Vermietung-und-Verpachtung-21/Paragraf-21/inhalt.html | 2026-12-24 |
| EStG § 23(1), (3) and H 23 EStH, gifts, inheritance and private-sale losses | https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/8-Die-einzelnen-Einkunftsarten-13-24b/g-Sonstige-Einkuenfte-22-23/Paragraf-23/inhalt.html | 2026-12-24 |
| EStG § 35c, energy credit for the own home | https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/V-Steuerermaessigungen-34c-35c/6-Steuererm.-fuer-energetische-Massnahmen-35c/Paragraf-35c/inhalt.html | 2026-12-24 |
| § 70 EStDV, hardship relief for employees | https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/VI-Steuererhebung-36-47/4-Veranl.-v-Stpfl-mit-steuerabzugspfl.-Eink.-46-47/Paragraf-46/inhalt.html | 2026-12-24 |
| BMF letter of 8 October 2004 with notes, forecast, vacancy and holiday flats (paras. 1, 5 to 10, 13, 16 to 27, 34, 36, 37, 39, 40) | https://esth.bundesfinanzministerium.de/esth/2025/B-Anhaenge/Anhang-30/II/inhalt.html | 2026-12-24 |
| EStG 2026 § 4(5) no. 8, fines | https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-4/inhalt.html | 2026-12-24 |
| EStG 2026 § 6(2), low-value items | https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/3-Gewinn-4-7i/Paragraf-6/inhalt.html | 2026-12-24 |
| EStG 2026 § 9(1) no. 4, (5), commuting allowance and link to § 4(5) | https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/4-Ueberschuss-d-Einnahmen-ueber-die-Werbungsk-8-9a/Paragraf-9/inhalt.html | 2026-12-24 |
| EStG 2025 § 9(1) no. 4, commuting allowance for 2025 | https://esth.bundesfinanzministerium.de/esth/2025/A-Einkommensteuergesetz/II-Einkommen-2-24b/4-Ueberschuss-der-Einnahmen-ueber-die-Wk-8-9a/Paragraf-9/inhalt.html | 2026-12-24 |
| EStG 2026 § 10d, losses | https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/5-Sonderausgaben-10-10g/Paragraf-10d/inhalt.html | 2026-12-24 |
| EStG 2026 § 12 no. 3, personal taxes | https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/II-Einkommen-2-24b/7-Nicht-abzugsfaehige-Ausgaben-12/Paragraf-12/inhalt.html | 2026-12-24 |
| EStG 2026 § 39a and H 39a.2 LStH, wage-tax allowance | https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/VI-Steuererhebung-36-47/2-Steuerabzug-vom-Arbeitslohn-Lohnsteuer-38-42g/Paragraf-39a/inhalt.html | 2026-12-24 |
| EStG 2026 § 46, employee filing duty | https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/VI-Steuererhebung-36-47/4-Veranl-von-Stpfl-mit-steuerabzugspfl-Eink-46-47/Paragraf-46/inhalt.html | 2026-12-24 |
| EStG 2026 § 49(1) no. 6, non-residents | https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/VIII-Besteuerung-beschraenkt-Stpfl-49-50a/Paragraf-49/inhalt.html | 2026-12-24 |
| EStG 2026 § 50(1), non-residents' costs and tariff | https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/VIII-Besteuerung-beschraenkt-Stpfl-49-50a/Paragraf-50/inhalt.html | 2026-12-24 |
| EStG 2026 § 25(4), electronic filing | https://lsth.bundesfinanzministerium.de/lsth/2026/A-Einkommensteuergesetz/III-Veranlagung-25-30/Paragraf-25/inhalt.html | 2026-12-24 |
| AO 2026 § 150(8), exception from electronic filing | https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Vierter-Teil/Zweiter-Abschnitt/Zweiter-Unterabschnitt/Paragraf-150/inhalt.html | 2026-12-24 |
| AO 2026 § 153, correcting a return | https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Vierter-Teil/Zweiter-Abschnitt/Zweiter-Unterabschnitt/Paragraf-153/inhalt.html | 2026-12-24 |
| AO 2026 § 175 and its application note, retroactive events | https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Vierter-Teil/Dritter-Abschnitt/Erster-Unterabschnitt/III/Paragraf-175/inhalt.html | 2026-12-24 |
| AO 2026 § 240, late-payment surcharge | https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Fuenfter-Teil/Zweiter-Abschnitt/Zweiter-Unterabschnitt/Paragraf-240/inhalt.html | 2026-12-24 |
| AO 2026 § 152, late-filing surcharge | https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Vierter-Teil/Zweiter-Abschnitt/Zweiter-Unterabschnitt/Paragraf-152/inhalt.html | 2026-12-24 |
| AO 2026 § 173, later discovered facts | https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Vierter-Teil/Dritter-Abschnitt/Erster-Unterabschnitt/III/Paragraf-173/inhalt.html | 2026-12-24 |
| AO 2026 § 233a, interest | https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Fuenfter-Teil/Zweiter-Abschnitt/Erster-Unterabschnitt/Paragraf-233a/inhalt.html | 2026-12-24 |
| AO 2026 § 238, interest rate | https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Fuenfter-Teil/Zweiter-Abschnitt/Erster-Unterabschnitt/Paragraf-238/inhalt.html | 2026-12-24 |
| AO 2026 § 370, tax evasion | https://ao.bundesfinanzministerium.de/ao/2026/Abgabenordnung/Achter-Teil/Erster-Abschnitt/Paragraf-370/inhalt.html | 2026-12-24 |
| UStG § 4 no. 12 and UStAE 4.12.2(3), VAT handbook 2024 | https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/II-Steuerbefreiungen-und-Steuerverguetungen/Paragraf-4/inhalt.html | 2026-12-24 |
| UStG § 9, option to tax | https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/II-Steuerbefreiungen-und-Steuerverguetungen/Paragraf-9/inhalt.html | 2026-12-24 |
| UStG § 12, rates | https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/IV-Steuer-und-Vorsteuer/Paragraf-12/inhalt.html | 2026-12-24 |
| UStG § 15, input VAT | https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/IV-Steuer-und-Vorsteuer/Paragraf-15/inhalt.html | 2026-12-24 |
| UStG § 27(2), older buildings | https://usth.bundesfinanzministerium.de/usth/2024/A-Umsatzsteuergesetz/VII-Durchfuehrung-Bussgeld-Straf-Verfahrens-Uebergangs-und-Schlussvorschriften/Paragraf-27/inhalt.html | 2026-12-24 |
| Finance Ministry, tax changes in 2026: food 7%, drinks 19% | https://www.bundesfinanzministerium.de/Content/DE/Standardartikel/Themen/Steuern/das-aendert-sich-2026.html | 2026-12-24 |
| BGBl. 2024 I No. 108, Article 6 and Article 35(9): 60% loss rate from 2028 | https://www.recht.bund.de/bgbl/1/2024/108/regelungstext.pdf?__blob=publicationFile&v=1 | 2026-12-24 |
| Finance Ministry, Monthly Report April 2024: 70% loss rate limited to four years | https://www.bundesfinanzministerium.de/Monatsberichte/Ausgabe/2024/04/Inhalte/Kapitel-3-Analysen/3-4-wachstumschancengesetz.html | 2026-12-24 |
| ELSTER 2026: Anlage V lines 6 to 89, V-FeWo day counts, Anlage SO own use and gifts | https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2026 | 2026-12-24 |
| ELSTER historical expense/depreciation instructions and original official parents' case | https://www.elster.de/eportal/helpGlobal?themaGlobal=help_est_ufa_10_2025 | 2026-11-27 |

The VAT sections were read in the 2024 edition of the official VAT handbook, the newest edition listed on 24 December 2026. The food rate comes from the ministry's 2026 page.

Not yet confirmed: proof of a shorter building life; whether very frequent trips make the property a first place of activity; how far an expert valuation binds the tax office; limits and adding up of de minimis aid in the old § 7b window; changes between taxed and exempt use for input VAT; co-ownership, heirs' communities, funds, usufruct, heritable building rights and special building regimes; loss schemes under §§ 15a and 15b; part-paid transfers and estate divisions; treaty, progression and part-year cases. For these, the text sends the reader to a partner accountant.
