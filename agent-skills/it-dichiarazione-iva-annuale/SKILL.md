---
name: it-dichiarazione-iva-annuale
description: "Italian annual VAT return (Dichiarazione IVA) for VAT year 2026 and the December 2026 acconto. Covers the statutory annual filing window, ordinary historical/forecast/analytical advance methods, balance and quarterly-interest conditions, quoted refund/credit/visto/guarantee constraints, capital-goods adjustments and current penalty rules. Does not provide a verified 2027 model/row bridge, payment codes, special exemption catalogue, pro-rata calculation, special advance method or automatic offset clearance. Trigger on: dichiarazione IVA, quadro VL, saldo IVA 16 marzo, acconto IVA, rimborso IVA, visto di conformita, credito IVA. Periodic settlement/LIPE: italy-vat-return; e-invoicing: italy-einvoice; flat-rate regime: it-regime-forfettario."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/it-dichiarazione-iva-annuale"
  jurisdiction: "IT"
  tax_year: "2026"
  last_updated: "2026-12-03"
---

# Italy: annual VAT return (Dichiarazione IVA) and the December acconto, VAT year 2026

> **General reference only.** This skill is general tax reference material for AI-assisted work. It has not been reviewed for any specific business's facts. Do not rely on it to file, pay or take a position without review by a qualified professional in Italy.

**What this Guide does.** Periodic VAT settlement, F24 payments and LIPE are in [italy-vat-return](italy-vat-return.md). This Guide covers the annual statutory framework and ordinary December 2026 advance calculations. For the 2026 return filed in 2027, distinguish the quoted legal rules from the actual model, procedures and transitions required before filing, paying, refunding or offsetting.

**Operational boundary.** No approved Modello IVA 2027, current field mapping, whole-euro/model payment minimum, signature/channel procedure or payment code is supplied here. No special annual/advance exemption catalogue, ISA/concordato relief, complete offset clearance or mixed-business pro-rata calculation is determined here. Those outcomes are withdrawn. Both original examples remain explicitly non-usable arithmetic working papers until their legal dependencies and actual facts are established.

**The model is a required dependency.** D.P.R. 322/1998 article 8(1) requires a model approved by 15 January of its use year. That deadline is not proof of actual issuance. This Guide does not determine the publication status or operational contents of Modello IVA 2027. The VE/VF/VJ/VH/VL/VX/VP labels retained in the original cases are historical worksheet labels, not a usable current row bridge.

**The law moves on 1 January 2027.** D.Lgs. 10/2026 article 171 applies the VAT consolidated code from that date. Article 170 lists repeals including D.P.R. 633/1972 articles 19–27, 30 and 38–39 and L. 405/1990 article 6, with a corresponding-reference rule. Articles 111/114/116 address advances and refunds in the new code. Payment-code 33/2025 article 243 and penalty-code 173/2024 article 102 likewise set 1 January 2027 commencement. D.P.R. 322/1998 article 8 is the quoted annual filing-window provision. December 2026 advances use the quoted L. 405/1990 rule; a 2027 filing/payment/refund needs the actually applicable operative branch, transition and model. Repeated figures in old and new texts do not establish that outcome.

**Sibling skills.** [italy-vat-return](italy-vat-return.md) for classification, rates, the periodic settlement and the LIPE rows. [italy-einvoice](italy-einvoice.md) for SdI invoicing. [it-regime-forfettario](it-regime-forfettario.md) for the flat-rate regime and its actual eligibility/obligations. [it-ires-corporate-tax](it-ires-corporate-tax.md) and [it-income-tax](it-income-tax.md) for the income tax return, whose payment date the deferred VAT balance follows.

## Who this applies to

**Who files (D.P.R. 322/1998 art. 8(1)).** Every holder of a VAT number carrying on a business, art or profession files an annual VAT return for the previous calendar year, online, between 1 February and 30 April. The return is filed even when the business made no taxable supplies in the year.

**The quoted filing exemption.** D.P.R. 322/1998 article 8(1) exempts taxpayers recording exclusively article 10 exempt supplies in the previous calendar year, unless deduction adjustments or intra-EU operations require filing; it also refers to specific statutory exemptions. This is not a complete special-regime catalogue. No automatic release is supplied here for forfettario/minimi, an exempt farmer, a person letting their only business, an association or a non-EU special-scheme supplier. Establish the applicable specific rule and actual regime facts.

**Ordinary December advance and frequency changes.** Apply L. 405/1990 article 6 to its actual monthly/quarterly settlement population. For a turnover-driven frequency change, paragraph 3 adjusts the historical reference: one third of the applicable prior annual/Q4 figure for quarterly-to-monthly changes, or the prior final three monthly payments for monthly-to-quarterly changes. Do not select the historical base solely from current frequency. No automatic new-business, cessation, credit, exempt/special-activity or sole-business-letting exemption is supplied; establish the actual applicable exemption before deciding no advance is payable.

**Out of scope here.** VAT groups/article 73 group settlement, agricultural/entertainment regimes, tax warehouses, margin schemes and IVA Base need their own applicable method. Check this point with one of our partner accountants.

## Rates, bands and thresholds

The table states the quoted statutory framework and its actual scope, without an operational 2027 form, code, special advance formula, instalment-interest computation, special relief or automatic offset/refund release.

| Item | Rule or amount | Scope | Source |
|---|---|---|---|
| Annual statutory return window | 1 February–30 April of the following year | 2026 return: statutory 2027 window; actual model/procedure separate | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1998-07-22;322~art8!vig= |
| Late return still valid | Within 90 days; later treated as omitted | Subject to actual statutory/procedural gates | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1998-07-22;322~art8!vig= |
| Annual balance nominal rule | 16 March or applicable income-tax deadline plus 0.40% for each month/fraction after 16 March | Quoted 542/1999 rule; actual 2027 transition required | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1999-10-14;542~art6!vig= ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2001-12-07;435~art17!vig=2026-12-01 |
| Instalment principle | Equal monthly instalments; 16th; completed by 16 December; December VAT advance excluded | No current interest-rate or 2027 schedule computation | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-07-09;241~art20!vig=2026-12-01 |
| Ordinary elected quarterly interest | 1% on sums to pay, including annual balance | Not every special-quarter population or an automatic advance charge | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1999-10-14;542~art7!vig=2026-11-27 |
| Quarterly option limits | Previous-year turnover up to EUR 500,000 for services/professions; EUR 800,000 for other activities | Actual election/mixed-activity population required | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1999-10-14;542~art7!vig=2026-11-27 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2011-11-12;183~art14!vig=2026-11-27 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1973-09-29;600~art18!vig=2026-11-27 |
| Ordinary historical/forecast advance | 88% of correctly established prior reference, or lower current reference | December 2026; actual frequency/exemptions required | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-12-29;405~art6!vig= |
| Analytical advance | Special settlement to 20 December | December 2026; full article 6(3-bis) population/tax points | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-12-29;405~art6!vig= |
| Advance floor | Not paid if strictly below EUR 103.29 (ITL 200,000); equality is not below | December 2026 ordinary statutory branch | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-12-29;405~art6!vig= |
| Advance date | 27 December; Sunday 27 December 2026 rolls to 28 December 2026 | Actual liability and payment procedure separate | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-12-29;405~art6!vig= ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2006-07-04;223~art37!vig=2026-11-27 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2011-05-13;70~art7!vig=2026-11-27 |
| Ordinary refund floor | Credit above EUR 2,582.28 (computed: ITL 5,000,000 / 1936.27, rounded to cents) | Actual qualifying route; cessation/three-year cases separate | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art30!vig= ; https://www.ecb.europa.eu/euro/exchange/it/html/index.en.html |
| Refund up to EUR 30,000 | No guarantee or visto under quoted branch | Not an automatic refund entitlement | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art38bis!vig= |
| Refund interest | 2% from day 90 after filing | Document-delay/suspension conditions below | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art38bis!vig= |
| Offset above EUR 5,000 | No earlier than tenth day after return/claim | Timing constraint, not complete offset clearance | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-07-09;241~art17!vig= |
| Offset signature threshold | Visto/qualified alternative above EUR 5,000; innovative-startup EUR 50,000 only during actual register enrolment | Full signature/control and eligibility conditions required | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2009-07-01;78~art10!vig= |
| Combined account-fiscal offset/refund cap | EUR 2 million annually | Not every refund universally | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2000-12-23;388~art34!vig= |
| Capital-goods adjustment periods | Remaining fifths for qualifying depreciable assets; buildings 10 years; recurring pro-rata change above 10 points subject to full exceptions | Independently established deduction percentages/use history required | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art19bis.2!vig= |

## The taxable base

The annual return does not tax anything new. It restates the year's settlements and squares them with what was paid.

**Form-field boundary.** Sales/turnover, purchases/deduction, purchaser reverse charge, LIPE correction, annual reconciliation and allocation of a credit remain distinct workstreams. No current VE/VF/VJ/VH/VL/VX/VP row, mandatory field, arithmetic row bridge, method code, whole-euro rounding or signature/channel instruction is supplied. Prepare and reconcile the records, then use the actual approved model/instructions before filing.

**Ordinary quarterly annual balance.** D.P.R. 542/1999 article 7 supplies the ordinary elected-quarter annual balance and 1% charge; not every special quarterly arrangement. The applicable income-tax balance deadline depends on taxpayer class, fiscal year and statutory accounts-approval conditions, not a universal 30 June date. No additional 30-day VAT deferral, current instalment-interest amount or 2027 VP-in-return procedure is determined here. LIPE is routed to [italy-vat-return](italy-vat-return.md).

The currency equivalents are computed using the ECB's independently published fixed rate of EUR 1 to ITL 1936.27; the original lire thresholds remain the statutory starting point. They are separate from eligibility and form-rounding rules.

**Credits.** Article 30 permits carry-forward and refunds only through its actual qualifying routes; F24 offset has separate conditions. Reconcile available credit, prior use and eligibility before choosing a 2027 use.
- **Refund conditions (art. 30(3); TU IVA article 114(2)).** For the average-rate route, the purchase/import average must exceed the sales average multiplied by 1.10, not differ by ten percentage points. Exclude depreciable-asset purchases, imports and sales; article 30(a) also counts its specified reverse-charge/split-payment supplies. D.L. 250/1995 article 3(6) supplies the operative 10% test. A refund of the annual credit is allowed, if the credit exceeds EUR 2,582.28, when the business: (a) sells mainly at rates lower than those on its purchases (the test, from D.L. 250/1995 art. 3(6) and restated in TU IVA art. 114(2)(a): the average rate on purchases exceeds the average rate on sales increased by 10%, leaving out depreciable assets); (b) makes non-taxable exports and similar supplies (arts. 8, 8-bis, 9) above 25% of all its supplies; (c) bought depreciable assets or research goods and services (limited to that VAT); (d) makes mainly supplies outside the scope of Italian VAT under arts. 7 to 7-septies; or (e) is a non-resident in the art. 17(3) position. Outside those cases, a refund is allowed if the two previous years' returns also showed credits, for the lowest of the three, with no floor (art. 30(4)). On cessation, the whole credit is refundable.
- **Refund mechanics (art. 38-bis).** For refunds above EUR 30,000 using the no-guarantee route, the substitute declaration requires: net assets have not fallen by more than 40% compared with the last tax period’s accounting results; property assets have not fallen by more than 40% through disposals outside ordinary management; no cessation/reduction through business/branch disposals; for an unlisted capital company, no prior-year transfers above 50% of share capital; and social-insurance contributions have been paid. These are actual conditions, not merely information to collect. Ordinary refund interest is 2% annually from day 90 after filing, excluding the request-to-delivery interval where requested documents take more than 15 days. The relevant statutory suspension and reassessment conditions also matter. Refunds up to EUR 30,000 need no guarantee and no visto. Above EUR 30,000 the return needs an authorised visto di conformita or the statutory qualified alternative signature with its prescribed accounting-control attestation and a sworn statement on net assets, share disposals and contributions; or a qualifying guarantee for the statutory duration. A guarantee is mandatory above EUR 30,000 for a business operating for less than two years (except the statutory innovative start-ups), qualifying assessments/notices in the preceding two years, a missing visto/alternative signature or missing substitute declaration, and cessation refunds. The assessment differences are tested for each year: above 10% where declared amounts do not exceed EUR 150,000; above 5% up to EUR 1.5 million; above 1% or above EUR 150,000 where declared amounts exceed EUR 1.5 million. The guarantee normally lasts three years from execution, shortened to the remaining assessment-limit period if less. See the statutory conditions below. No ISA/concordato visto or guarantee relief is determined here; membership or a score does not supply an exemption in this Guide.
- **F24 offset.** Offset of the annual VAT credit above EUR 5,000 a year starts only on the 10th day after the return is filed (D.Lgs. 241/1997 art. 17(1)) and requires an authorised visto di conformita or the statutory qualified alternative signature with the prescribed accounting-control attestation on the return (D.L. 78/2009 art. 10(1)(a)(7)). No automatic January 1/use-up-to-EUR 5,000 or no-visto release is supplied. These constraints do not establish complete credit availability, tax-debt-bar clearance or a usable current F24 offset procedure. Article 17 also excludes offsets after a notified VAT-number cessation and excludes VAT-credit offsets after notified VIES exclusion until the irregularities are removed. Check debt-related and other statutory bars as well. No ISA/concordato exemption is supplied.

**Pro-rata boundary.** No mixed-business deduction percentage, exclusions, rounding rule or form implementation is supplied. Establish the applicable deduction entitlement and percentage independently before using it as an adjustment input; the original general formula is withdrawn.

**Rettifica (art. 19-bis2).** For non-depreciable goods/services paragraph 1 tests their first use. Paragraph 2 spreads an asset-use adjustment over the remaining fifths, not an automatic fifth in every case. Under paragraph 4, when purchase/production precedes entry into use, the first adjustment concerns the entire tax using the entry-year definitive percentage even where the change does not exceed ten points; an optional all-changes approach requires at least five consecutive years and declaration communication. Buildings run for ten years from acquisition/completion; building-land VAT starts at completion. Disposals, mergers and business transfers have separate paragraph 6/7 conditions. Establish the actual statutory disposal/reorganisation branch before using the adjustment method. Deduction is adjusted when goods or services are used for supplies with a different right to deduct than first assumed. For depreciable assets the adjustment runs over the year of entry into use and the next four years, by fifths; for buildings over ten years. For recurring paragraph 4 pro-rata adjustments the ordinary test is a movement above ten percentage points; the first-entry exception described above and the communicated five-year all-changes option remain separate. No current form field is selected here. Assets costing up to ITL 1 million (EUR 516.46) or depreciated at more than 25% a year are not treated as depreciable for this rule. The repeal of article 19-bis2(3) by D.Lgs. 186/2025 article 9 applies from 1 January 2027: article 9's attached note quotes D.L. 200/2025 article 4(12-octies), as converted by L. 26/2026. Rectifications already in progress on 1 January 2027 are preserved until completion, and the specified earlier behaviours are saved. A current display saying “abrogato” does not establish that the rule disappeared for 2026. The historical paragraph 3 applicable before that repeal requires an adjustment for regime/deduction/activity changes only for goods/services not yet sold or used and, for depreciable assets, where four years have not passed since entry into use. Use that operative condition together with the 2027 commencement/savings rule; future form coordinates remain separate.

## Deadlines and filing

**Statutory timing and actual procedure.** The annual window and December 2026 advance date are set out above. Balance/deferral/instalment provisions must be matched to the actual 2027 law and taxpayer facts before a payment date or amount is chosen. Q4 LIPE and any VP-in-return alternative remain with `italy-vat-return`; no combined-filing workflow is supplied here.

The annual return is separate from the income-tax return. No IVA Base eligibility, Entratel/Fisconline route, intermediary procedure, return signature, channel/reference, advance code, model whole-euro rounding or payment minimum is supplied. Reconcile advances, corrections and credit use in the actual approved form. A worksheet is not a filed return or payment receipt.

An integrative return uses the approved model for its original tax period. A resulting credit claimed by the following-period return deadline can enter periodic/annual deductions or offset, with refunds only on that year's actual qualifying facts. Later integrative credits have separate refund/offset timing, including the later-debt-period restriction in article 8(6-quater); a correction does not automatically release cash immediately.

**Who signs and the visto.** Above-EUR 5,000 annual/infrannual VAT offsets require an authorised visto or the statutory alternative signature with the specified accounting-control attestation. For innovative start-ups the EUR 50,000 exception applies during registration in the statutory special register; it is not every new company's threshold. Using an unqualified signature can trigger recovery, interest and sanctions. Refunds above EUR 30,000 follow the distinct declaration/guarantee branches above, not a generic signature-only test (D.L. 78/2009 article 10(1)(a)(7),(7-bis); article 38-bis(3)–(6)).

## Penalties and interest

| Violation | Penalty | Source |
|---|---|---|
| Annual return not filed | 120% of VAT due, minimum EUR 250, net of statutory paid/prior-credit/deduction amounts | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art5!vig= |
| Return not filed, no VAT debt, including exclusively non-taxable operations under the statutory branch | EUR 250 to EUR 2,000 | Art. 5(3) |
| Return filed more than 90 days late, before formal knowledge of access/inspection/verification or any administrative assessment activity, within the assessment deadline | The art. 13(1) late-payment penalty (25%) tripled, on the VAT due; if no VAT is due, EUR 250 (EUR 150 to 1,000 under art. 5(3)) | Art. 5(1-bis) and (3) |
| Return filed within 90 days | Valid, but a penalty for late filing; with ravvedimento, one tenth of the minimum for the omitted return | D.Lgs. 472/1997 art. 13(1)(c) |
| Return understates VAT or overstates a credit | 70% of the extra VAT or difference in credit used, minimum EUR 150; non-fraud reduction by one third only when both the statutory 3% and EUR 30,000 strict limits are met | Art. 5(4) and (4-ter) |
| Balance, quarterly payment or acconto paid late or short | 25%; half within 90 days; within 15 days, one fifteenth of half per day | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art13!vig=2026-11-27 |
| Credit offset without a required authorised visto or qualified statutory alternative signature | Credit recovered with interest and penalties | D.L. 78/2009 art. 10(1)(a)(7) |
| Credit offset that is not due (non spettante) | Ordinarily 25% of the credit used; the conditional instrumental-compliance branch below is separate | Art. 13(4-bis) |
| Non-existent credit offset | 70% of the statutorily defined credit used; article 13(5-bis) requires the statutory increase ("aumentata dalla metà al doppio"); no aggravated amount is supplied | Art. 13(5) and (5-bis) |

Article 5(4.1) separately provides the timely pre-knowledge integrative-return branch, calculated by reference to twice the article 13(1) penalty, with its own minimum. Fraudulent documentation/conduct can increase the article 5(4) penalty by half to double, and excludes its ordinary one-third reduction. Do not select a sanction from the headline rate alone. The applicable 2027 offence/transition must be determined separately.

**Ravvedimento operoso (D.Lgs. 472/1997 article 13).** A mere access, inspection or verification does not by itself bar ravvedimento for taxes administered by the Agenzia. The actual notified liquidation/assessment/control acts and the procedural stage matter. Establish those conditions before selecting a reduction and pay the tax, legal interest and reduced penalty: one tenth of the minimum within 30 days of a missed payment or acconto; one ninth within 90 days of the error, or of the return deadline for errors in the return; one eighth by the deadline for the return of the year of the error; one seventh in the eligible ordinary stage after that. A late acconto is a missed payment: art. 13(1) of D.Lgs. 471/1997 names "versamenti in acconto". D.Lgs. 173/2024 article 102 sets 1 January 2027 commencement; TU IVA article 111(5) refers to its article 38(1). That reference does not prove that every 2026 branch can be carried into a 2027 offence without checking its operative provision and transition.

The credit penalties depend on the statutory non-spettante/inesistente categories, not a bookkeeping label. Under article 13(4-ter), EUR 250 applies to missing instrumental administrative requirements only where they are not conditions of forfeiture and are remedied by the violation-year income-tax return deadline, or within a year if no return is required. Otherwise the ordinary 25% branch can apply. Determine the substantive classification and applicable year before calculating a penalty; no individual credit-classification or resulting penalty outcome is supplied for missing conditions.

## Cross-border points

**Cross-border procedure boundary.** No nonresident registration/representative channel, declarant code 6, multiple-module method, foreign-business refund procedure, OSS/IOSS procedure or exporter-letter field is supplied. Retain the actual establishment/representative, exports, intra-EU, foreign-service, special-scheme and letter-of-intent facts; route classification and specialised obligations to the relevant owner. The quoted article 30 substantive refund branches remain distinct from an operational foreign-refund procedure.

## Worked examples

**Arithmetic only, not usable filing/payment/penalty results.** Both complete original case facts and executable blocks are retained. Historical row names, code labels and dates below are scenario/workpaper labels, not approved 2027 instructions. Gamma's prior-quarterly-interest inclusion and the operative future row/payment bridge are not established. Delta's addition of annual conguaglio to its monthly historical base likewise lacks the complete applicable circular scope. All balances, advances, deadlines, shortfalls and penalties below are non-usable until those legal dependencies and actual facts are independently established. No replacement base or client fact is invented.

### Example 1: original quarterly-filer worksheet (assumed 16 March 2027 balance date)

Facts (invented): Gamma S.r.l. supplies services, opted for quarterly settlement, and is not in a VAT group. For 2026 its output VAT (VE26) is EUR 44,220, it has no reverse-charge VAT in VJ, and its deductible VAT (VF71) is EUR 18,000. The VAT due on its Q1, Q2 and Q3 settlements was EUR 5,000, EUR 6,000 and EUR 7,000, each paid with 1% interest. The payment due with its 2025 annual return, gross of the 2025 acconto, was EUR 6,500. It used the storico method for the December 2026 acconto. No credit was brought forward from 2025.

Walk-through:
1. VL3 = 44,220 - 18,000 = 26,220.
2. Original worksheet interest on Q1 to Q3 at 1% = 18,000 x 1% = 180 (historical VL23 label). It records tax-plus-interest amounts of 5,050, 6,060 and 7,070 under the historical LIPE VP14 label; this is not a current field instruction.
3. Original historical-method arithmetic: 6,500 x 88% = 5,720, with an assumed 28 December 2026 payment date. The ordinary route requires a correctly established prior-period reference, not merely cash paid. Gamma's given EUR 6,500 reference is preserved, but its quarterly-interest inclusion is unproved. The comparison with 88% of the worksheet's Q4 tax is also arithmetic: 26,220 - 18,000 = 8,220; 88% is 7,233.60. It does not establish a payable advance.
4. VL30 = 5,050 + 6,060 + 7,070 + 5,720 = 23,900.
5. Historical worksheet VL32 = 26,220 + 180 - 23,900 = 2,500; no approved 2027 row bridge is implied.
6. The original worksheet applies 1% to the 2,500 balance: 25. Its VL36/VL38/VX1 labels produce 2,525 and assume 16 March 2027 as the payment date. This is arithmetic, not an actual payable amount, current form instruction or selected deadline.
7. Preserve the original assumed deferral to 30 June 2027: 16 March to 30 June is three months and fourteen days, counted as four months/fractions at 0.40%, 1.6% in all. Applying the assumed factor to 2,525 gives 2,525 x 1.016 = 2,565.40. The lawful base (including prior 1% interest), choice of that date and payment implementation are not established by this calculation.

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
1. The original worksheet assumes the December 2025 amount plus annual conguaglio, gross of the 2025 advance: 11,000 + 1,000 = 12,000; 12,000 x 88% = 10,560. The complete legal scope for that addition is not established, so this is not a usable historical-base determination.
2. Forecast arithmetic: 9,000 x 88% = 7,920. The original 28 December 2026 date and code 6013 label remain recorded scenario labels; code 6013 is unverified and is not selected for payment. Neither the assumed historical base nor a completed advance liability follows from this arithmetic.
3. Using the original actual-December-2026 input 10,000, the assumed lower-of-12,000-and-10,000 calculation gives 88% = 8,800 and an arithmetic 880 difference. That difference is not a verified tax shortfall.
4. The original penalty workpaper applies 25% to 880 = 220 before any reduction. Actual penalty classification, applicable offence date and relief conditions must be established; 220 is not a charged penalty.
5. The original December 2026 workpaper subtracts 7,920 from 10,000 = 2,080. It assumes a nominal 16 January 2027 date (Saturday), rolling to Monday 18 January 2027. Preserve that calendar arithmetic without selecting the actual 2027 payment rule, payable balance or penalty outcome.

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

The analitico route is a separate statutory calculation under article 6(3-bis) L. 405/1990: count transactions recorded or required to be recorded from 1–20 December (1 October–20 December for quarterly filers), plus relevant 1 November–20 December supplies not yet recorded because their invoice/registration periods have not elapsed. Deduct eligible purchases/imports recorded in the corresponding period and the specified intra-EU tax. Reconcile prior deductible excess and the complete tax points; an incomplete ledger is not a reliable alternative. No outsourced-accounting or special large-payer advance method is supplied.

## Ask the client first

1. **Regime and frequency.** Regime ordinario or forfettario; monthly or quarterly; any separate activities (art. 36) or a VAT group. The actual specific exemption must be established; the 1% balance charge concerns the ordinary elected article 7 quarterly population, not every special quarterly arrangement.
2. **The year's settlements.** The four LIPE (or twelve monthly settlements), what was paid on each, and any credit used in F24 before filing. The annual reconciliation and actual approved fields depend on those records.
3. **Last year.** The 2025 return result (balance or credit) and the December 2025 settlement, gross of the 2025 acconto. These are required reference inputs, not proof that annual conguaglio belongs in every monthly historic base.
4. **Credit plans.** If the year ends in credit: refund, carry forward or F24 offset, and how much? For an offset above EUR 5,000 or refund above EUR 30,000, which applicable signature, declaration and guarantee conditions are met? Include the qualified alternative signature and mandatory-guarantee branches above. Ask whether the business is under two years old, has had large recent assessments, or seeks separately verified ISA/concordato relief; no such relief is determined here.
5. **Exempt supplies and capital goods.** Any art. 10 exempt supplies (pro-rata), and depreciable assets or buildings bought in the last five or ten years whose use changed (rettifica).
6. **Cross-border.** Exports, intra-EU trade, services bought from abroad, or registration as a non-resident (direct or through a fiscal representative).

## Sources

The dates below identify the selected completed statutory scopes. They do not certify every provision or an operational filing procedure.

| Source | URL | Read on |
|---|---|---|
| D.P.R. 322/1998 art. 8, annual VAT return | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1998-07-22;322~art8!vig= | 2026-12-01 |
| L. 405/1990 art. 6, December acconto, with note (7) on D.L. 155/1993 art. 15(1) (88%); repealed from 1 January 2027 by TU IVA art. 170(1)(n) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1990-12-29;405~art6!vig= | 2026-12-01 |
| D.P.R. 633/1972 art. 30, annual balance and refund of the excess | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art30!vig= | 2026-12-01 |
| D.P.R. 633/1972 art. 38-bis, execution of refunds | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art38bis!vig= | 2026-12-01 |
| D.P.R. 633/1972 article 19-bis2: current text; historical paragraph 3 and repeal timing separately below | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art19bis.2!vig= | 2026-12-01 |
| D.P.R. 542/1999 art. 6, annual balance and 0.40% deferral | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1999-10-14;542~art6!vig= | 2026-12-01 |
| D.P.R. 435/2001 article 17, full balance-deadline population and fiscal-year/approval conditions | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:2001-12-07;435~art17!vig=2026-12-01 | 2026-12-01 |
| D.Lgs. 241/1997 article 20, full instalment principle; incorporated interest rate not determined here | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-07-09;241~art20!vig=2026-12-01 | 2026-12-01 |
| D.P.R. 542/1999 article 7, ordinary quarterly option/interest; matched completed canonical scope | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1999-10-14;542~art7!vig=2026-11-27 | 2026-11-27 |
| D.Lgs. 241/1997 art. 17, F24 offset and the 10-day rule | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-07-09;241~art17!vig= | 2026-12-01 |
| D.L. 78/2009 art. 10, visto di conformita for offset above EUR 5,000 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2009-07-01;78~art10!vig= | 2026-12-01 |
| D.Lgs. 471/1997 art. 5, return penalties (as amended by D.Lgs. 87/2024) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art5!vig= | 2026-12-01 |
| D.Lgs. 471/1997 article 13: payment paragraph 1 reused 27 Nov; credit clauses 4-bis–5-bis selected/read 1 Dec | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art13!vig= | 2026-12-01 |
| D.Lgs. 472/1997 article 13: (c)/1-ter/1-quater selected/read 1 Dec; other applicable fractions reused 27 Nov | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;472~art13!vig= | 2026-12-01 |
| L. 388/2000 art. 34(1), EUR 2 million annual offset and refund cap | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2000-12-23;388~art34!vig= | 2026-12-01 |
| D.Lgs. 33/2025 art. 243, payment code applies from 1 January 2027 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2025-03-24;33:1~art243!vig= | 2026-12-01 |
| D.Lgs. 173/2024 art. 102, penalty code applies from 1 January 2027 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2024-11-05;173:1~art102!vig= | 2026-12-01 |
| D.Lgs. 10/2026, Testo unico IVA, art. 111 (acconto) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-01-19;10:1~art111!vig= | 2026-12-01 |
| D.Lgs. 10/2026, arts. 114 and 116 (refunds) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-01-19;10:1~art114!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-01-19;10:1~art116!vig= | 2026-12-01 |
| D.Lgs. 10/2026, arts. 170 and 171 (repeals; applies from 1 January 2027) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-01-19;10:1~art170!vig= and https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2026-01-19;10:1~art171!vig= | 2026-12-01 |
| D.L. 250/1995 article 3(6), operative average-rate refund comparison | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:1995-06-28;250~art3!vig= | 2026-12-01 |
| D.Lgs. 186/2025 article 9 and attached 2026 note:1 January 2027 commencement and savings | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2025-12-04;186~art9!vig= | 2026-12-01 |
| Historical 19-bis2 text at 12 December 2025: operative paragraph 3 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1972-10-26;633~art19bis.2!vig=2025-12-12 | 2026-12-01 |
| ECB fixed Italy currency conversion rate | https://www.ecb.europa.eu/euro/exchange/it/html/index.en.html | 2026-12-01 |

Not yet confirmed: no approved 2027 field/rounding/signature/channel/payment-code instruction, special exemption catalogue, special large-payer/outsourced-accounting method, ISA/concordato relief, pro-rata calculation or automatic offset clearance is supplied here. Actual future operative transitions and any instalment-interest calculation require separate proof. Both original case outputs remain explicitly non-usable for filing, paying or imposing a penalty. The 2026 legal-interest rate is 1.60% under the completed 27 November decree; no future rate is supplied.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `it-dichiarazione-iva-annuale` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/it-dichiarazione-iva-annuale. If neither is available, confirm every figure against the official source pages cited above before relying on it.
