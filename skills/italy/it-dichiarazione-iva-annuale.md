---
name: it-dichiarazione-iva-annuale
description: "Italian annual VAT return (Dichiarazione IVA) for VAT year 2026, filed in 2027, and the December VAT acconto due December 2026. Covers who files and who is exempt, the 1 February to 30 April window, quadri VE, VF, VJ, VH, VL and VX and how the annual balance is built, the 16 March balance or deferral at 0.40% a month, quarterly filers' 1% interest, credits (refund conditions, the EUR 30,000 visto or guarantee rule, F24 offset and the EUR 5,000 visto threshold, carry forward), the acconto methods (storico and previsionale 88%, analitico 100%, EUR 103.29 floor), pro-rata and rettifica in summary, penalties and ravvedimento. Trigger on: dichiarazione IVA, quadro VL, saldo IVA 16 marzo, acconto IVA, rimborso IVA, visto di conformita, credito IVA. Out of scope: periodic settlement and LIPE (italy-vat-return), e-invoicing (italy-einvoice), forfettario (it-regime-forfettario)."
version: 0.4
jurisdiction: IT
tax_year: 2026
last_updated: 2026-12-01
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: vat-gst
type: filing-howto
---

# Italy: annual VAT return (Dichiarazione IVA) and the December acconto, VAT year 2026

> **General reference only.** This skill is general tax reference material for AI-assisted work. It has not been reviewed for any specific business's facts. Do not rely on it to file, pay or take a position without review by a qualified professional in Italy.

**What this skill does.** The periodic side of Italian VAT (monthly or quarterly settlement, F24 payments, the quarterly LIPE) is in [italy-vat-return](italy-vat-return.md). This skill picks up where that one stops: the year-end. It covers the December acconto paid in December 2026, the annual return for 2026 filed between 1 February and 30 April 2027, the balance paid on 16 March 2027 (or deferred), and what to do with a credit.

**Assessment status.** The law and completed earlier source checks are distinguished from the unconfirmed operational instructions below. Do not file a 2026-year return, claim a refund or make an offset using inherited form coordinates. The final Modello IVA 2027, its instructions, actual eligibility and the applicable transition must be checked before use.

**Which model.** The model in use is Modello IVA 2026, for VAT year 2025. The model for VAT year 2026 (Modello IVA 2027) is approved by 15 January 2027 (D.P.R. 322/1998 art. 8(1)). Row references below (VE26, VL38, VX5 and so on) come from the 2026 model and its instructions. They are historical form coordinates, not approved 2027 instructions. The statutory approval deadline does not prove that the model has been issued.

**The law moves on 1 January 2027.** The VAT consolidated code, D.Lgs. 19 January 2026 n. 10 (Testo unico IVA), applies from 1 January 2027 (its art. 171). From that date its art. 170(1) repeals, among others, D.P.R. 633/1972 arts. 19 to 27, 30 and 38 to 39 (so arts. 19, 19-bis2 and 38-bis) and L. 405/1990 art. 6, and the code restates them: art. 111 (acconto), art. 114 (refund of the annual credit), art. 116 (execution of refunds). The payment code (D.Lgs. 33/2025, art. 243) and the penalty code (D.Lgs. 173/2024, art. 102) also apply from 1 January 2027. D.P.R. 322/1998 art. 8, which sets the filing window, is not repealed. The acconto paid in December 2026 is governed by L. 405/1990 art. 6. The 2026 return, the March 2027 balance and any refund request are made in 2027; the applicable transition requires case-specific analysis; the following figures appear in both texts: 88%, EUR 103.29, the 97% rule (art. 111(1), (4), (7)), EUR 2,582.28 and the refund cases (art. 114(2)), EUR 30,000 and 2% interest (art. 116(1), (3)).

**Sibling skills.** [italy-vat-return](italy-vat-return.md) for classification, rates, the periodic settlement and the LIPE rows. [italy-einvoice](italy-einvoice.md) for SdI invoicing. [it-regime-forfettario](it-regime-forfettario.md) for the flat-rate regime, whose users file no VAT return. [it-ires-corporate-tax](it-ires-corporate-tax.md) and [it-income-tax](it-income-tax.md) for the income tax return, whose payment date the deferred VAT balance follows.

## Who this applies to

**Who files (D.P.R. 322/1998 art. 8(1)).** Every holder of a VAT number carrying on a business, art or profession files an annual VAT return for the previous calendar year, online, between 1 February and 30 April. The return is filed even when the business made no taxable supplies in the year.

**Who does not file.** Art. 8(1) and the Modello IVA 2026 instructions (para. 2.2) exempt, among others:
- traders who recorded only exempt supplies under D.P.R. 633/1972 art. 10 in the year, unless they also had intra-EU operations, made deduction adjustments under art. 19-bis2, or bought goods on which they owed the VAT as purchaser (gold, scrap and similar);
- people in the regime forfettario for the whole year (L. 190/2014 art. 1 commi 54-89) and in the older regime di vantaggio (D.L. 98/2011 art. 27);
- exempt farmers (art. 34(6)), individuals who let their only business and have no other VAT activity, and associations under L. 398/1991;
- non-EU businesses registered in Italy only for the special scheme for services to consumers (art. 74-quinquies).

**Who pays the December acconto.** Where a turnover change alters the settlement frequency from the prior year, article 6(3) requires its adjusted reference: one third of the applicable prior annual/Q4 figure for quarterly-to-monthly changes, or the prior final three monthly payments for monthly-to-quarterly changes. Do not select the historical base solely from the current frequency. The inherited exemption catalogue below still needs complete operative authority and must not be used as an automatic release. All VAT payers who make monthly or quarterly settlements (L. 405/1990 art. 6(2)). The Agenzia's acconto page lists who is exempt, because they have no "storico" or "previsionale" figure: those who started the business in 2026; those who ceased by 30 November (monthly) or 30 September (quarterly); those whose last 2025 settlement or 2025 annual return showed a credit; and those who, although they paid for December 2025, expect to close 2026 with a credit. Also exempt: those with only non-taxable or exempt supplies, the art. 34(6) farmers, L. 398/1991 associations, and individuals who let their only business by 30 September (quarterly) or 30 November (monthly).

**Out of scope here.** VAT groups (arts. 70-bis and following) and the art. 73 group settlement (Modello IVA 26 PR), the agricultural and entertainment special regimes, tax-warehouse and margin schemes, and the IVA Base simplified model rules. Refer these.

## Rates, bands and thresholds

The table retains the original figures and years. Final2027 fields/procedures, payment minima/instalment-rate implementation, special97% population, advance codes and ISA/concordato relief remain held as specified below; the table alone does not establish entitlement or a filing amount.

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Annual return window | 1 February to 30 April of the following year | Return for 2026: 1 Feb to 30 Apr 2027 | D.P.R. 322/1998 art. 8(1), https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1998-07-22;322~art8!vig=2026-10-23 |
| Late return still valid | Filed within 90 days of the deadline; later counts as omitted | 2026 | Modello IVA 2026 instructions, para. 1.2.1 https://www.agenziaentrate.gov.it/portale/documents/20143/9602686/IVA_ANNUALE_2026_istr.pdf/2a42fb92-1b76-229a-d0f5-06069d79b514?t=1768504755711 |
| Annual balance due | 16 March, if above EUR 10.33 (EUR 10 after rounding in the return) | Balance for 2026: 16 Mar 2027 | D.P.R. 542/1999 art. 6(1); Modello IVA 2026 instructions, para. 2.1 https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1999-10-14;542~art6!vig=2026-10-23; https://www.agenziaentrate.gov.it/portale/documents/20143/9602686/IVA_ANNUALE_2026_istr.pdf/2a42fb92-1b76-229a-d0f5-06069d79b514?t=1768504755711 |
| Deferral of the balance | To the applicable income-tax balance date, plus 0.40% per month or part month after 16 March; 30 June requires the actual ordinary calendar-year conditions | 2026 | D.P.R. 542/1999 arts. 6(1) and 7(1)(b), https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1999-10-14;542~art6!vig=2026-10-23 |
| Further deferral | Ordinary further thirty-day/0.40% option only where applicable; actual 2027 eligibility and implementation held | 2026 | Modello IVA 2026 instructions, para. 2.1 (Risoluzione 73/E of 2017) https://www.agenziaentrate.gov.it/portale/documents/20143/9602686/IVA_ANNUALE_2026_istr.pdf/2a42fb92-1b76-229a-d0f5-06069d79b514?t=1768504755711 |
| Instalments | Equal monthly instalments, the last by 16 December; 0.33% a month on each instalment after the first | 2026 | Modello IVA 2026 instructions, para. 2.1 (D.Lgs. 241/1997 art. 20) https://www.agenziaentrate.gov.it/portale/documents/20143/9602686/IVA_ANNUALE_2026_istr.pdf/2a42fb92-1b76-229a-d0f5-06069d79b514?t=1768504755711 |
| Quarterly filers' interest | Ordinary elected D.P.R. 542/1999 article 7:1% on amounts to pay, including annual balance; not a blanket special-quarter or acconto charge | 2026 | D.P.R. 542/1999 art. 7(3), https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1999-10-14;542~art7!vig=2026-10-23 |
| Quarterly option limits | Previous-year volume d'affari up to EUR 500,000 (services, professions) or EUR 800,000 (other) | 2026 | Agenzia, "Come pagare l'Iva", https://www.agenziaentrate.gov.it/portale/come-pagare-l-iva |
| Acconto, storico and previsionale | 88% of last year's December (or Q4, or annual) payment or, if lower, this year's | Acconto 2026 | L. 405/1990 art. 6(2), where the 65% and 70% rates were unified and raised to 88% by D.L. 155/1993 art. 15(1) (converted by L. 243/1993), printed as note (7) to art. 6 on Normattiva, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-12-29;405~art6!vig=2026-10-23 ; Agenzia acconto page |
| Acconto, analitico | 100% of a special settlement to 20 December | Acconto 2026 | Same Agenzia page; L. 405/1990 art. 6(3-bis) |
| Acconto, large payers (more than EUR 2 million of VAT paid in the previous year, in the groups set by D.M. 366 and 370 of 2000) | 97% of the average of the quarterly payments of the current year | Acconto 2026 | L. 311/2004 art. 1(471), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2004-12-30;311~art1!vig=2026-10-23 ; TU IVA art. 111(7) |
| Acconto floor | Not paid if below EUR 103.29 (ITL 200,000); an acconto of exactly EUR 103.29 is paid under the law (the Agenzia's "Chi deve versare" page says "non superiore", which would exempt it) | Acconto 2026 | L. 405/1990 art. 6(4), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-12-29;405~art6!vig=2026-10-23 ; TU IVA art. 111(4) |
| Acconto deadline | 27 December; 27 December 2026 is a Sunday, so 28 December 2026 | 2026 | L. 405/1990 art. 6(2); weekend and holiday rule in Modello IVA 2026 instructions, para. 2.1 https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-12-29;405~art6!vig=2026-10-23; https://www.agenziaentrate.gov.it/portale/documents/20143/9602686/IVA_ANNUALE_2026_istr.pdf/2a42fb92-1b76-229a-d0f5-06069d79b514?t=1768504755711 |
| Acconto F24 codes | 6013 (monthly), 6035 (quarterly) | 2026 | Agenzia, "Come si versa", https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24-acconto-iva-f24ivaacc/come-si-versa-f24ivaacc |
| Refund floor | Credit above EUR 2,582.28 (computed from ITL 5 million, written "lire cinque milioni" on the page), except on cessation or the three-year credit rule | 2026 | D.P.R. 633/1972 art. 30(3), https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1972-10-26;633~art30!vig=2026-10-23 ; TU IVA art. 114(2) |
| Refunds without guarantee or visto | Up to EUR 30,000 | 2026 | D.P.R. 633/1972 art. 38-bis(3), https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1972-10-26;633~art38bis!vig=2026-10-23 ; TU IVA art. 116(3) |
| Interest on refunds | 2% a year from the 90th day after filing | 2026 | D.P.R. 633/1972 art. 38-bis(1) https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1972-10-26;633~art38bis!vig=2026-10-23 |
| F24 offset of the annual credit | Above EUR 5,000 a year: only from the 10th day after filing the return | 2026 | D.Lgs. 241/1997 art. 17(1), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-07-09;241~art17!vig=2026-10-23 |
| Visto di conformita for F24 offset | Needed above EUR 5,000 a year (EUR 50,000 for innovative start-ups) | 2026 | D.L. 78/2009 art. 10(1)(a)(7) and (7-bis), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2009-07-01;78~art10!vig=2026-10-23 |
| ISA reward (or concordato preventivo biennale): no visto for F24 offset; no visto or guarantee for refunds | Up to EUR 70,000 a year each | 2026 | Modello IVA 2026 instructions, frontespizio and row VX4 (D.L. 50/2017 art. 9-bis(11)(a) and (b)) https://www.agenziaentrate.gov.it/portale/documents/20143/9602686/IVA_ANNUALE_2026_istr.pdf/2a42fb92-1b76-229a-d0f5-06069d79b514?t=1768504755711 |
| Annual cap on credits offset or refunded through the collection agent | EUR 2 million | 2026 | L. 388/2000 art. 34(1), raised to EUR 2 million from 1 January 2022 by L. 234/2021 art. 1(72) (note 104 on Normattiva), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2000-12-23;388~art34!vig=2026-10-23 ; Modello IVA 2026 instructions, rows VX3 and VX4 |
| Pro-rata rounding | Nearest whole percent; a decimal above 0.5 rounds up | 2026 | Modello IVA 2026 instructions, row VF34 field 9 https://www.agenziaentrate.gov.it/portale/documents/20143/9602686/IVA_ANNUALE_2026_istr.pdf/2a42fb92-1b76-229a-d0f5-06069d79b514?t=1768504755711 |
| Rettifica period | 5 years for depreciable assets, 10 years for buildings; pro-rata change must exceed 10 points | 2026 | D.P.R. 633/1972 art. 19-bis2(2), (4), (8), https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1972-10-26;633~art19bis.2!vig=2026-10-23 |

## The taxable base

The annual return does not tax anything new. It restates the year's settlements and squares them with what was paid.

**The quadri that matter for most businesses (Modello IVA 2026 instructions, para. 4.2).**
- **VE, sales and volume d'affari.** Taxable supplies by rate, with VAT. VE24 totals them; VE26 is the output VAT on taxable supplies. VE50 is the volume d'affari, which decides next year's quarterly option and the pro-rata. Non-taxable, exempt and out-of-scope supplies go in VE30 to VE38.
- **VF, purchases and deductible VAT.** Purchases by rate; VF27 is the VAT on purchases; VF34 holds the data for the pro-rata; VF70 the art. 19-bis2 adjustments; VF71 is the VAT allowed as a deduction. Every filer completes VF71.
- **VJ, VAT the buyer owes.** Reverse-charge purchases: intra-EU acquisitions, services from abroad, domestic reverse charge (art. 17). VJ19 totals that VAT. It enters both the debit side (VL1) and, if deductible, VF.
- **VH, corrections to the LIPE.** Filled only to send, complete or correct LIPE data that were omitted or wrong. Quarterly filers use VH4, VH8, VH12 and VH16; ordinary quarterly filers under D.P.R. 542/1999 art. 7 leave VH16 blank, because their fourth quarter is settled in the return.
- **VL, the annual settlement.**
  - VL1 = VE26 + VJ19 (VAT due). VL2 = VF71 (VAT deductible). VL3 is the difference if due; VL4 if a credit.
  - VL8 and VL9: the 2025 credit carried forward, less what was already offset in F24 before filing. VL25 = VL8 - VL9.
  - VL20 to VL23 add to the debt: interim refunds asked for, credits transferred to a group, Q1 to Q3 credits already offset, and the 1% interest quarterly filers owed on Q1 to Q3 (VL23).
  - VL30 subtracts what was due periodically: the VP14 column 1 amounts from the year's LIPE plus the acconto in VP13. Field 1 is the higher of the amount due and the amount actually paid.
  - VL32 (debt) or VL33 (credit) = (VL3 + VL20 to VL23) - (VL4 + VL11 + VL12 + VL24 to VL31).
  - VL36: quarterly filers' 1% interest on the balance. VL38 = VL32 - VL34 - VL35 + VL36, the VAT to pay. VL39 is the credit.
- **VX, what to do with the result.** VX1 carries VL38 (the amount to pay; left blank if EUR 10.33 or less). VX2 carries the credit (VL39), which is then split among VX4 (refund), VX5 (carry forward or F24 offset) and VX6 (transfer to the IRES group head). VX3 records overpayments.

**The Q4 quarterly balance sits in the return.** An ordinary quarterly filer does not make a separate fourth-quarter settlement. The tax for Q4, with 1% interest, falls out of VL38 and is paid by 16 March (D.P.R. 542/1999 art. 7(1)(b) and (3)). The Q4 LIPE can be sent inside the return (quadro VP) if the return is filed by the end of February; see [italy-vat-return](italy-vat-return.md).

The currency equivalents are computed using the ECB's independently published fixed rate of EUR 1 to ITL 1936.27; the original lire thresholds remain the statutory starting point. They are separate from eligibility and form-rounding rules.

**Credits.** Article 30 permits carry-forward and refunds only through its actual qualifying routes; F24 offset has separate conditions. VX2 and the following row names are historical 2026 model coordinates. Reconcile available credit, prior use and eligibility before choosing a 2027 use.
- **Refund conditions (art. 30(3); TU IVA article 114(2)).** For the average-rate route, the purchase/import average must exceed the sales average multiplied by 1.10, not differ by ten percentage points. Exclude depreciable-asset purchases, imports and sales; article 30(a) also counts its specified reverse-charge/split-payment supplies. D.L. 250/1995 article 3(6) supplies the operative 10% test; this was read on 1 December 2026. A refund of the annual credit is allowed, if the credit exceeds EUR 2,582.28, when the business: (a) sells mainly at rates lower than those on its purchases (the test, from D.L. 250/1995 art. 3(6) and restated in TU IVA art. 114(2)(a): the average rate on purchases exceeds the average rate on sales increased by 10%, leaving out depreciable assets); (b) makes non-taxable exports and similar supplies (arts. 8, 8-bis, 9) above 25% of all its supplies; (c) bought depreciable assets or research goods and services (limited to that VAT); (d) makes mainly supplies outside the scope of Italian VAT under arts. 7 to 7-septies; or (e) is a non-resident in the art. 17(3) position. Outside those cases, a refund is allowed if the two previous years' returns also showed credits, for the lowest of the three, with no floor (art. 30(4)). On cessation, the whole credit is refundable.
- **Refund mechanics (art. 38-bis).** For refunds above EUR 30,000 using the no-guarantee route, the substitute declaration requires: net assets have not fallen by more than 40% compared with the last tax period’s accounting results; property assets have not fallen by more than 40% through disposals outside ordinary management; no cessation/reduction through business/branch disposals; for an unlisted capital company, no prior-year transfers above 50% of share capital; and social-insurance contributions have been paid. These are actual conditions, not merely information to collect. Ordinary refund interest is 2% annually from day 90 after filing, excluding the request-to-delivery interval where requested documents take more than 15 days. The relevant statutory suspension and reassessment conditions also matter. Refunds up to EUR 30,000 need no guarantee and no visto. Above EUR 30,000 the return needs a visto di conformita (or the auditor's signature) and a sworn statement on net assets, share disposals and contributions; or a qualifying guarantee for the statutory duration. A guarantee is mandatory above EUR 30,000 for a business operating for less than two years (except the statutory innovative start-ups), qualifying assessments/notices in the preceding two years, a missing visto/alternative signature or missing substitute declaration, and cessation refunds. The assessment differences are tested for each year: above 10% where declared amounts do not exceed EUR 150,000; above 5% up to EUR 1.5 million; above 1% or above EUR 150,000 where declared amounts exceed EUR 1.5 million. The guarantee normally lasts three years from execution, shortened to the remaining assessment-limit period if less. See the statutory conditions below. The inherited EUR 70,000 ISA/concordato relief requires the actual operative entitlement, cohort and current implementation; participation or a score label alone is insufficient. That application remains held.
- **F24 offset.** Offset of the annual VAT credit above EUR 5,000 a year starts only on the 10th day after the return is filed (D.Lgs. 241/1997 art. 17(1)) and needs a visto di conformita on the return (D.L. 78/2009 art. 10(1)(a)(7)). The inherited January 1 use and no-visto statement for up to EUR 5,000 remains an operational dependency, not an unconditional credit release. Article 17 also excludes offsets after a notified VAT-number cessation and excludes VAT-credit offsets after notified VIES exclusion until the irregularities are removed. Check debt-related and other statutory bars as well. The inherited ISA EUR 70,000 visto relief remains conditional on its actual entitlement and applicable-year implementing rules (D.L. 50/2017 article 9-bis(11)(a)); do not infer automatic release.

**Pro-rata (art. 19(5) and art. 19-bis).** The complete operative percentage calculation/exclusions and 2027 form application are not established here. Preserve the enquiry and original rounding figures below, but do not use this summary to determine a mixed-business deduction. Check this point with one of our partner accountants. A business making both taxable and art. 10 exempt supplies deducts input VAT by its deduction percentage. During the year it uses last year's percentage; the return fixes the final one in VF34 field 9 and the adjustment flows into VF71. The formula is in the instructions to VF34 field 9: taxable and equivalent supplies over total supplies, leaving out incidental exempt supplies, exempt sales of capital goods and the other items the instructions list. The result is rounded to the nearest whole percent. This skill gives the rule, not a full computation; refer complex mixed businesses.

**Rettifica (art. 19-bis2).** For non-depreciable goods/services paragraph 1 tests their first use. Paragraph 2 spreads an asset-use adjustment over the remaining fifths, not an automatic fifth in every case. Under paragraph 4, when purchase/production precedes entry into use, the first adjustment concerns the entire tax using the entry-year definitive percentage even where the change does not exceed ten points; an optional all-changes approach requires at least five consecutive years and declaration communication. Buildings run for ten years from acquisition/completion; building-land VAT starts at completion. Disposals, mergers and business transfers have separate paragraph 6/7 conditions. Check this point with one of our partner accountants before using a summary for those cases. Deduction is adjusted when goods or services are used for supplies with a different right to deduct than first assumed. For depreciable assets the adjustment runs over the year of entry into use and the next four years, by fifths; for buildings over ten years. For recurring paragraph 4 pro-rata adjustments the ordinary test is a movement above ten percentage points; the first-entry exception described above and the communicated five-year all-changes option remain separate. The total goes in VF70. Assets costing up to ITL 1 million (EUR 516.46) or depreciated at more than 25% a year are not treated as depreciable for this rule. The repeal of article 19-bis2(3) by D.Lgs. 186/2025 article 9 applies from 1 January 2027: article 9's attached note quotes D.L. 200/2025 article 4(12-octies), as converted by L. 26/2026. Rectifications already in progress on 1 January 2027 are preserved until completion, and the specified earlier behaviours are saved. A current display saying “abrogato” does not establish that the rule disappeared for 2026. The historical paragraph 3, read on 1 December 2026 in its 12 December 2025 version, requires an adjustment for regime/deduction/activity changes only for goods/services not yet sold or used and, for depreciable assets, where four years have not passed since entry into use. Use that operative condition together with the 2027 commencement/savings rule; future form coordinates remain separate. This timing rule was actually read on 1 December 2026.

## Deadlines and filing

| What | When, for VAT year 2026 | Rule |
|---|---|---|
| December acconto | 28 December 2026 (27 December is a Sunday), F24 online only | L. 405/1990 art. 6(2); Agenzia acconto pages |
| Q4 LIPE (quarterly or monthly) | Nominal end of February 2027; ordinary holiday adjustment gives 1 March 2027. Historical VP-in-return procedure remains subject to applicable form/timely-filing conditions | D.L. 78/2010 art. 21-bis; see italy-vat-return |
| Annual balance | 16 March 2027 (a Tuesday) | D.P.R. 542/1999 arts. 6 and 7 |
| Deferred balance | Ordinary calendar-year illustration:30 June 2027 plus0.40% per month/fraction, or30 July 2027 plus a further0.40%; actual eligibility and2027 procedure remain held | D.P.R. 542/1999; Modello IVA 2026 instructions, para. 2.1 |
| Annual return | 1 February to 30 April 2027 (a Friday), online through Entratel or Fisconline, directly or through an intermediary | D.P.R. 322/1998 art. 8(1) |
| Return filed late but valid | Within 90 days of 30 April 2027 | Modello IVA 2026 instructions, para. 1.2.1 |
| Correcting a filed return (integrativa) | By the article 57 assessment limit, using the original-period model; credit use differs under article 8(6-ter)/(6-quater) according to filing time | D.P.R. 322/1998 art. 8(6-bis) |

**Form.** The return is a separate filing, not part of the income tax return. The following model channels, whole-euro rounding, fields/method codes and return-signature details remain historical 2026 model references until the applicable 2027 procedure is established. It is made on the model the Agenzia approves by 15 January each year (art. 8(1)). Simpler businesses may use IVA Base instead. Amounts are in whole euros: 50 cents or more round up (instructions, Premessa). The December acconto is reported in VP13 of the Q4 LIPE (method code 1 storico, 2 previsionale, 3 analitico, 4 special sectors) and is included in VL30.

An integrative return uses the approved model for its original tax period. A resulting credit claimed by the following-period return deadline can enter periodic/annual deductions or offset, with refunds only on that year's actual qualifying facts. Later integrative credits have separate refund/offset timing, including the later-debt-period restriction in article 8(6-quater); a correction does not automatically release cash immediately.

**Who signs and the visto.** Above-EUR 5,000 annual/infrannual VAT offsets require an authorised visto or the statutory alternative signature with the specified accounting-control attestation. For innovative start-ups the EUR 50,000 exception applies during registration in the statutory special register; it is not every new company's threshold. Using an unqualified signature can trigger recovery, interest and sanctions. Refunds above EUR 30,000 follow the distinct declaration/guarantee branches above, not a generic signature-only test (D.L. 78/2009 article 10(1)(a)(7),(7-bis); article 38-bis(3)–(6)).

## Penalties and interest

| Violation | Penalty | Source |
|---|---|---|
| Annual return not filed | 120% of the VAT due for the year, minimum EUR 250 (the VAT due is net of payments made, last year's credit and properly settled deductions) | D.Lgs. 471/1997 art. 5(1), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art5!vig=2026-10-23 |
| Return not filed, no VAT debt, including exclusively non-taxable operations under the statutory branch | EUR 250 to EUR 2,000 | Art. 5(3) |
| Return filed more than 90 days late, before formal knowledge of access/inspection/verification or any administrative assessment activity, within the assessment deadline | The art. 13(1) late-payment penalty (25%) tripled, on the VAT due; if no VAT is due, EUR 250 (EUR 150 to 1,000 under art. 5(3)) | Art. 5(1-bis) and (3) |
| Return filed within 90 days | Valid, but a penalty for late filing; with ravvedimento, one tenth of the minimum for the omitted return | D.Lgs. 472/1997 art. 13(1)(c) |
| Return understates VAT or overstates a credit | 70% of the extra VAT or difference in credit used, minimum EUR 150; non-fraud reduction by one third only when both the statutory 3% and EUR 30,000 strict limits are met | Art. 5(4) and (4-ter) |
| Balance, quarterly payment or acconto paid late or short | 25% of the unpaid amount; halved if paid within 90 days; within 15 days, one fifteenth of the halved penalty per day | D.Lgs. 471/1997 art. 13(1), https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art13!vig=2026-10-23 |
| Credit offset without the visto when one was needed | Credit recovered with interest and penalties | D.L. 78/2009 art. 10(1)(a)(7) |
| Credit offset that is not due (non spettante) | Ordinarily 25% of the credit used; the conditional instrumental-compliance branch below is separate | Art. 13(4-bis) |
| Non-existent credit offset | 70% of the statutorily defined credit used; article 13(5-bis) cases increase that penalty by 50%–100%, producing 105%–140% of the credit | Art. 13(5) and (5-bis) |

Article 5(4.1) separately provides the timely pre-knowledge integrative-return branch, calculated by reference to twice the article 13(1) penalty, with its own minimum. Fraudulent documentation/conduct can increase the article 5(4) penalty by half to double, and excludes its ordinary one-third reduction. Do not select a sanction from the headline rate alone. The applicable 2027 offence/transition must be determined separately.

**Ravvedimento operoso (D.Lgs. 472/1997 article 13).** A mere access, inspection or verification does not by itself bar ravvedimento for taxes administered by the Agenzia. The actual notified liquidation/assessment/control acts and the procedural stage matter. Establish those conditions before selecting a reduction and pay the tax, legal interest and reduced penalty: one tenth of the minimum within 30 days of a missed payment or acconto; one ninth within 90 days of the error, or of the return deadline for errors in the return; one eighth by the deadline for the return of the year of the error; one seventh in the eligible ordinary stage after that. A late acconto is a missed payment: art. 13(1) of D.Lgs. 471/1997 names "versamenti in acconto". D.Lgs. 173/2024 article 102 sets 1 January 2027 commencement; TU IVA article 111(5) refers to its article 38(1). That reference does not prove that every 2026 branch can be carried into a 2027 offence without checking its operative provision and transition.

The credit penalties depend on the statutory non-spettante/inesistente categories, not a bookkeeping label. Under article 13(4-ter), EUR 250 applies to missing instrumental administrative requirements only where they are not conditions of forfeiture and are remedied by the violation-year income-tax return deadline, or within a year if no return is required. Otherwise the ordinary 25% branch can apply. Determine the substantive classification and applicable year before calculating a penalty. Check this point with one of our partner accountants.

## Cross-border points

**Not yet confirmed — operational application.** The nonresident/representative, special-scheme, module and form instructions below retain the original investigation topics. The complete conditions and applicable2027 procedure are not established here; do not file or choose an exemption from this section. Check this point with one of our partner accountants.

- **Non-residents registered in Italy.** A non-resident identified directly (art. 35-ter) files the annual return itself through Entratel. One that uses a fiscal representative files through the representative, who signs as declarant with code 6 (instructions, para. 2.3 C). If both were used in the year, one return is filed, with separate modules.
- **EU businesses with no Italian VAT number** recover Italian VAT through the EU refund procedure for non-established businesses (restated in TU IVA art. 118 from 2027), not through the annual return.
- **Non-EU sellers in the special scheme for services to consumers (art. 74-quinquies)** file no Italian annual return.
- **Reverse charge.** Intra-EU acquisitions and services bought from abroad go in quadro VJ (debit) and VF (deduction). They also keep an otherwise exempt-only trader inside the filing duty.
- **Exporters.** Non-taxable exports above 25% of supplies open the refund route in art. 30(3)(b). Habitual exporters report the VAT not charged on their purchases under a letter of intent in VF35.
- **OSS and IOSS** are reported on their own EU returns, not in the annual Italian return; refunds of OSS and IOSS overpayments sit in TU IVA art. 119 from 2027.

## Worked examples

**Conditional arithmetic only.** Both original case facts and executable blocks are retained. The final 2027 form, its row bridge and applicable transition are not established. Gamma's historical base includes a separately unresolved quarterly-interest question. Delta's annual-conguaglio addition was accepted in the earlier independent review using Circular 28/E; its exact operative population/wording is unavailable here. The bare monthly statutory wording is insufficient to certify a replacement result, so the existing EUR 12,000/EUR 10,560 worksheet remains explicitly non-usable for choosing an actual advance until that dependency is settled.

### Example 1: quarterly filer, annual balance due 16 March 2027

Facts (invented): Gamma S.r.l. supplies services, opted for quarterly settlement, and is not in a VAT group. For 2026 its output VAT (VE26) is EUR 44,220, it has no reverse-charge VAT in VJ, and its deductible VAT (VF71) is EUR 18,000. The VAT due on its Q1, Q2 and Q3 settlements was EUR 5,000, EUR 6,000 and EUR 7,000, each paid with 1% interest. The payment due with its 2025 annual return, gross of the 2025 acconto, was EUR 6,500. It used the storico method for the December 2026 acconto. No credit was brought forward from 2025.

Walk-through:
1. VL3 = 44,220 - 18,000 = 26,220.
2. Interest on Q1 to Q3 at 1% = 18,000 x 1% = 180 (VL23). Each LIPE's VP14 shows the tax plus interest: 5,050, 6,060 and 7,070.
3. December acconto, storico: 6,500 x 88% = 5,720, paid by 28 December 2026. The ordinary historical route uses 88% of the correctly established prior-period amount due, not merely cash that happened to be paid. Gamma's EUR 6,500 is retained as the given reference input; its quarterly-interest inclusion remains an unresolved dependency below. Here it is also below 88% of this year's Q4 tax (26,220 - 18,000 = 8,220; 88% is 7,233.60).
4. VL30 = 5,050 + 6,060 + 7,070 + 5,720 = 23,900.
5. VL32 = 26,220 + 180 - 23,900 = 2,500.
6. VL36, the quarterly filer's 1% on the balance: 25. VL38 and VX1: 2,525, due 16 March 2027 by F24.
7. If Gamma defers to 30 June 2027: 16 March to 30 June is three months and fourteen days, so four months or part months at 0.40%, 1.6% in all. The 0.40% applies to the debt not offset in F24 (instructions, para. 2.1), and that debt is VL38, which already includes the 1% (instructions, row VL38): 2,525 x 1.016 = 2,565.40.

```oa-check
name: Gamma S.r.l., quarterly filer, 2026 annual VAT balance and deferral
inputs:
  output_vat_ve26: 44220
  deductible_vat_vf71: 18000
  q1_tax: 5000
  q2_tax: 6000
  q3_tax: 7000
  balance_2025_gross: 6500
  months_deferred: 4
steps:
  - vl3: output_vat_ve26 - deductible_vat_vf71
  - vl23_interest: (q1_tax + q2_tax + q3_tax) * 0.01
  - acconto_storico: balance_2025_gross * 0.88
  - q4_tax: vl3 - (q1_tax + q2_tax + q3_tax)
  - acconto_ceiling: q4_tax * 0.88
  - vl30: q1_tax * 1.01 + q2_tax * 1.01 + q3_tax * 1.01 + acconto_storico
  - vl32: vl3 + vl23_interest - vl30
  - vl36_interest: vl32 * 0.01
  - vl38_due_16_march: vl32 + vl36_interest
  - due_30_june: vl38_due_16_march * (1 + 0.004 * months_deferred)
expected:
  vl3: 26220
  vl23_interest: 180
  acconto_storico: 5720
  acconto_ceiling: 7233.60
  vl30: 23900
  vl32: 2500
  vl36_interest: 25
  vl38_due_16_march: 2525
  due_30_june: 2565.40
```

### Example 2: December acconto, storico against previsionale

Facts (invented): Delta S.r.l. settles VAT monthly. Its December 2025 settlement was EUR 11,000 and its 2025 annual return showed a further balance (conguaglio) of EUR 1,000, both before deducting the 2025 acconto. In mid-December 2026 it forecasts that its December 2026 settlement will be EUR 9,000. Its actual December 2026 settlement later turns out to be EUR 10,000.

Walk-through:
1. Storico base: the December 2025 payment plus the conguaglio from the 2025 annual return, gross of the 2025 acconto (Circolare 28/E of 2017, para. 1): 11,000 + 1,000 = 12,000. Storico acconto: 12,000 x 88% = 10,560.
2. Previsionale: 9,000 x 88% = 7,920. The law asks for 88% of the lower of last year's and this year's figure, so Delta may pay 7,920 by 28 December 2026 (F24 code 6013).
3. The risk: the actual December 2026 figure is 10,000. The acconto that was due is 88% of the lower of 12,000 and 10,000: 8,800. Delta paid 880 too little.
4. The shortfall is a missed acconto payment: 25% of 880 = 220 before any reduction (D.Lgs. 471/1997 art. 13(1)). Paying the 880 with ravvedimento cuts the penalty (D.Lgs. 472/1997 art. 13).
5. The December 2026 settlement, due 18 January 2027 (16 January 2027 is a Saturday, so the deadline moves to Monday: instructions, para. 2.1), is 10,000 less the 7,920 acconto paid: 2,080. Paying it settles the tax, including the 880; the penalty on the late part of the acconto remains.

```oa-check
name: Delta S.r.l., monthly filer, December 2026 acconto storico vs previsionale
inputs:
  dec_2025_payment: 11000
  conguaglio_2025: 1000
  forecast_dec_2026: 9000
  actual_dec_2026: 10000
steps:
  - storico_base: dec_2025_payment + conguaglio_2025
  - acconto_storico: storico_base * 0.88
  - acconto_previsionale: forecast_dec_2026 * 0.88
  - acconto_paid: min(acconto_storico, acconto_previsionale)
  - acconto_required: min(storico_base, actual_dec_2026) * 0.88
  - shortfall: max(acconto_required - acconto_paid, 0)
  - penalty_before_reduction: shortfall * 0.25
  - december_settlement_18_jan: actual_dec_2026 - acconto_paid
expected:
  storico_base: 12000
  acconto_storico: 10560
  acconto_previsionale: 7920
  acconto_paid: 7920
  acconto_required: 8800
  shortfall: 880
  penalty_before_reduction: 220
  december_settlement_18_jan: 2080
```

The analitico route is a separate statutory calculation under article 6(3-bis) L. 405/1990: count transactions recorded or required to be recorded from 1–20 December (1 October–20 December for quarterly filers), plus relevant 1 November–20 December supplies not yet recorded because their invoice/registration periods have not elapsed. Deduct eligible purchases/imports recorded in the corresponding period and the specified intra-EU tax. Reconcile prior deductible excess and the complete tax points; an incomplete ledger is not a reliable alternative. The special outsourced-accounting provision requires separate review.

## Ask the client first

1. **Regime and frequency.** Regime ordinario or forfettario; monthly or quarterly; any separate activities (art. 36) or a VAT group. A forfettario for the whole year has the stated ordinary exemption; the 1% balance charge concerns the ordinary elected article 7 quarterly population, not every special quarterly arrangement.
2. **The year's settlements.** The four LIPE (or twelve monthly settlements), what was paid on each, and any credit used in F24 before filing. VL30 and VL9 depend on them.
3. **Last year.** The 2025 return result (balance or credit) and the December 2025 settlement, gross of the 2025 acconto. These fix the storico acconto and the credit brought forward.
4. **Credit plans.** If the year ends in credit: refund, carry forward or F24 offset, and how much. Above EUR 5,000 offset or EUR 30,000 refund the return needs a visto (or a guarantee for refunds). Ask also whether the business is under two years old, has had large recent assessments, or has an ISA reward.
5. **Exempt supplies and capital goods.** Any art. 10 exempt supplies (pro-rata), and depreciable assets or buildings bought in the last five or ten years whose use changed (rettifica).
6. **Cross-border.** Exports, intra-EU trade, services bought from abroad, or registration as a non-resident (direct or through a fiscal representative).

## Sources

Current operative scopes below were actually read on 1 December 2026 where so dated; selected reused scopes keep their earlier dates. The remaining inherited source dates report prior research and do not certify every present operational instruction. The remaining unconfirmed dependencies are listed below.

| Source | URL | Read on |
|---|---|---|
| D.P.R. 322/1998 art. 8, annual VAT return | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1998-07-22;322~art8!vig= | 2026-12-01 |
| L. 405/1990 art. 6, December acconto, with note (7) on D.L. 155/1993 art. 15(1) (88%); repealed from 1 January 2027 by TU IVA art. 170(1)(n) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-12-29;405~art6!vig= | 2026-12-01 |
| D.P.R. 633/1972 art. 30, annual balance and refund of the excess | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art30!vig= | 2026-12-01 |
| D.P.R. 633/1972 art. 38-bis, execution of refunds | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art38bis!vig= | 2026-12-01 |
| D.P.R. 633/1972 art. 19(5), pro-rata | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1972-10-26;633~art19!vig=2026-10-23 | 2026-10-23 |
| D.P.R. 633/1972 article 19-bis2: current text; historical paragraph 3 and repeal timing separately below | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art19bis.2!vig= | 2026-12-01 |
| D.P.R. 542/1999 art. 6, annual balance and 0.40% deferral | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1999-10-14;542~art6!vig= | 2026-12-01 |
| D.P.R. 542/1999 art. 7, quarterly option and 1% interest | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1999-10-14;542~art7!vig=2026-10-23 | 2026-10-23 |
| D.Lgs. 241/1997 art. 17, F24 offset and the 10-day rule | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-07-09;241~art17!vig= | 2026-12-01 |
| D.L. 78/2009 art. 10, visto di conformita for offset above EUR 5,000 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2009-07-01;78~art10!vig= | 2026-12-01 |
| D.Lgs. 471/1997 art. 5, return penalties (as amended by D.Lgs. 87/2024) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art5!vig= | 2026-12-01 |
| D.Lgs. 471/1997 article 13: payment paragraph 1 reused 27Nov; credit clauses4-bis–5-bis selected/read 1Dec | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art13!vig= | 2026-12-01 |
| D.Lgs. 472/1997 article 13: (c)/1-ter/1-quater selected/read 1Dec; other applicable fractions reused 27Nov | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;472~art13!vig= | 2026-12-01 |
| L. 311/2004 art. 1(471), 97% acconto for large payers | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2004-12-30;311~art1!vig=2026-10-23 | 2026-10-23 |
| L. 388/2000 art. 34(1), EUR 2 million annual offset and refund cap | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2000-12-23;388~art34!vig= | 2026-12-01 |
| D.Lgs. 33/2025 art. 243, payment code applies from 1 January 2027 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2025-03-24;33:1~art243!vig= | 2026-12-01 |
| D.Lgs. 173/2024 art. 102, penalty code applies from 1 January 2027 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2024-11-05;173:1~art102!vig= | 2026-12-01 |
| D.Lgs. 10/2026, Testo unico IVA, art. 111 (acconto) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-01-19;10:1~art111!vig= | 2026-12-01 |
| D.Lgs. 10/2026, arts. 114 and 116 (refunds) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-01-19;10:1~art114!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-01-19;10:1~art116!vig= | 2026-12-01 |
| D.Lgs. 10/2026, arts. 170 and 171 (repeals; applies from 1 January 2027) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-01-19;10:1~art170!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-01-19;10:1~art171!vig= | 2026-12-01 |
| Agenzia delle Entrate, Modello IVA 2026 instructions (VAT year 2025) | https://www.agenziaentrate.gov.it/portale/documents/20143/9602686/IVA_ANNUALE_2026_istr.pdf/2a42fb92-1b76-229a-d0f5-06069d79b514?t=1768504755711 | 2026-10-23 |
| Agenzia delle Entrate, acconto IVA: how it is computed | https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24-acconto-iva-f24ivaacc/come-si-calcola-f24ivaacc | 2026-10-23 |
| Agenzia delle Entrate, acconto IVA: who pays | https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24-acconto-iva-f24ivaacc/chi-deve-versare-f24ivaacc | 2026-10-23 |
| Agenzia delle Entrate, acconto IVA: how to pay | https://www.agenziaentrate.gov.it/portale/schede/pagamenti/f24-acconto-iva-f24ivaacc/come-si-versa-f24ivaacc | 2026-10-23 |
| Agenzia delle Entrate, acconto IVA: special cases | https://www.agenziaentrate.gov.it/portale/web/guest/schede/pagamenti/f24-acconto-iva-f24ivaacc/casi-particolari-f24ivaacc | 2026-10-23 |
| Agenzia delle Entrate, Circolare 28/E of 15 December 2017 (acconto methods) | https://www.agenziaentrate.gov.it/portale/documents/20143/297699/Circolare+n+28+del+15+12+2017_Circolare+N.+28_E+DEL+15+DICEMBRE+2017+Acconto+IVA+Split.pdf/cc9c097b-405b-1680-c674-2b65887968ef | 2026-10-23 |
| Agenzia delle Entrate, "Come pagare l'Iva" | https://www.agenziaentrate.gov.it/portale/come-pagare-l-iva | 2026-10-23 |
| D.L. 250/1995 article 3(6), operative average-rate refund comparison | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:1995-06-28;250~art3!vig= | 2026-12-01 |
| D.Lgs. 186/2025 article 9 and attached 2026 note:1 January 2027 commencement and savings | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2025-12-04;186~art9!vig= | 2026-12-01 |
| Historical 19-bis2 text at 12 December 2025: operative paragraph 3 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art19bis.2!vig=2025-12-12 | 2026-12-01 |
| ECB fixed Italy currency conversion rate | https://www.ecb.europa.eu/euro/exchange/it/html/index.en.html | 2026-12-01 |

Not yet confirmed: actual Modello IVA 2027 forms/coordinates/rounding/signature and procedure; regime-specific exemptions and ISA/concordato implementation; the complete pro-rata and historical regime-change calculation; quarterly storico inclusion of prior 1% interest; the operative Circular 28/E scope for adding an annual conguaglio to Delta's monthly historic base; specialised 97%/frequency-change/outsourced-accounting applications; complete actual offset/refund/payment eligibility and codes where held above; future legal-interest rates and the case-specific2027 transition. The two original code blocks remain conditional arithmetic illustrations, not certified filing/payment outcomes. The 2026 legal rate is 1.60% under the completed official decree read 27 November; the repeal timing is now established separately above.
