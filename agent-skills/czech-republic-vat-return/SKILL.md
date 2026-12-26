---
name: czech-republic-vat-return
description: "Czech VAT (DPH) for tax year 2026 under the VAT Act (235/2004 Coll.) as in force from 1 January 2026. Covers who must register (calendar-year turnover over CZK 2,000,000 makes a payer from 1 January next year, over CZK 2,536,500 from the next day, 10 working days to apply), the 21% and 12% rates and what each covers, books exempt with credit, input VAT limits, the VAT return (přiznání k DPH), control statement (kontrolní hlášení) and EC sales list (souhrnné hlášení), monthly and quarterly periods and the 25-day deadlines, domestic and cross-border reverse charge, intra-EU supplies, unreliable payers and recipient liability, and penalties including control statement fines. Trigger on: DPH, přiznání k DPH, kontrolní hlášení, souhrnné hlášení, plátce DPH, registrace k DPH, nespolehlivý plátce, přenesení daňové povinnosti, Czech VAT. Out of scope: income tax (cz-income-tax, cz-corporate-income-tax) and non-residents generally (cz-cross-border). cz-vat-return points here."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/czech-republic-vat-return"
  jurisdiction: "CZ"
  tax_year: "2026"
  last_updated: "2026-12-24"
---

# Czech Republic: VAT (DPH) (2026) v2.4

> **Source-cited draft.** Built by Michael Cutajar and the OpenAccountants team. No accountant has reviewed this skill yet. The figures come from the VAT Act (version in force from 1 January 2026), the Tax Code, the Acts that amended them, the official VAT return form and the Financial Administration (Finanční správa). Tax Code deadlines, late-return fines and interest come from the text in force from 1 January 2026. The general fines in §§ 247 and 247a were checked on 24 December 2026 against a Ministry of Finance study text that states the law at 1 January 2026, not against the Tax Code itself. The answer on late EC sales lists dates from 19 March 2020. The Sources table gives the date each was read. Changes that start on 1 January 2027 are marked as such. It prepares working papers. It is not authority to file or pay.

This skill covers value added tax (daň z přidané hodnoty, DPH) under Act No. 235/2004 Coll. ("VAT Act") and the procedure rules in Act No. 280/2009 Coll. ("Tax Code"). It links to the other skills in the pack rather than repeating them:

- Self-employed income tax (VAT registration ends the flat-rate regime): [cz-income-tax](cz-income-tax.md).
- Companies: [cz-corporate-income-tax](cz-corporate-income-tax.md).
- Residence, non-residents and treaties: [cz-cross-border](cz-cross-border.md).
- Overview: [cz-tax-overview](cz-tax-overview.md).
- [cz-vat-return](cz-vat-return.md) is a pointer to this skill.

Tax period: the calendar month, or the quarter by election. Currency: Czech koruna (CZK). Authority: the Financial Administration and its tax offices (finanční úřady).

## Who this applies to

**Payers (plátci).** For a taxable person seated in Czechia, test domestic turnover for the calendar year. Apply the [two thresholds in force from 1 January 2025](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/82973_Souhrnna-informace-k-novele-DPH-2025.pdf) under § 6 as amended by Act 461/2024. First check the special rule below for supplies without deduction rights.

- If its domestic turnover in a **calendar year** exceeds **CZK 2,000,000**, it is a payer from 1 January of the next year (§ 6(1)). It can choose to be a payer from the day after the threshold is crossed, but only by saying so in a registration application filed on time (§ 6(2)(a)).
- If its domestic turnover in the calendar year exceeds **CZK 2,536,500**, it is a payer from the **day after** that amount is crossed (§ 6(2)(b)).

Turnover (obrat v tuzemsku, § 4a) is the sum of consideration without VAT for supplies with a Czech place of supply: taxable supplies, supplies exempt with credit, and financial, insurance and property supplies exempt without credit when they are not occasional ancillary activity. Sales of the business's own long-term assets are left out unless they are part of its usual activity (§ 4a(3)). Since 2025 turnover is counted per calendar year, not over a rolling 12 months (Finanční správa, information on changes from 1 January 2025).

If the first application gives a January start and turnover then exceeds CZK 2,536,500 that same year, file a new application within 10 working days of the second crossing. Even a January start already confirmed by the tax office gives way to the next-day start ([registration guidance, § 1.1.2](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/11977_25_Informace_ke_zmenam_v_platcovstv2025.pdf)).

**Only supplies without deduction rights so far.** Crossing alone does not trigger registration under § 6(3). When a supply counted in domestic turnover would carry deduction rights, check both calendar years. Apply within 10 working days of that supply if the turnover test is met.

- Above CZK 2,000,000 in the same year, the ordinary start is next January. For a qualifying supply after crossing that limit, a timely application can elect the day after the supply.
- Start the day after the qualifying supply if turnover already exceeded CZK 2,536,500 this year or that supply takes it over. The next-day rule also applies if the immediately preceding year exceeded CZK 2,000,000. That lookback first applies in 2026 using 2025 turnover (§ 6(3)(b)(3), registration guidance § 1.2).

**Registration cancelled because the business stopped.** If a Czech-seated person starts again, it is a payer from the day it makes a supply that would carry a right to deduct, provided its domestic turnover exceeded CZK 2,000,000 in that calendar year or the one immediately before ([§ 6(4), registration guidance, § 1.3](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/11977_25_Informace_ke_zmenam_v_platcovstv2025.pdf)). It applies within 10 working days of that taxable supply (§ 94(3)).

Anyone with its seat or establishment in the Czech Republic who makes or will make supplies with a right to deduct can register voluntarily (§ 6f), unless it has been declared an unreliable person (§ 94a(1)).

**Non-established persons.** A taxable person without a Czech seat (and not in the EU small-business scheme for the Czech Republic) becomes a payer from the day of its first taxable supply with a Czech place of supply, unless the customer must account for the tax or the supply goes through the one-stop shop (§ 6c(1)). There is no turnover threshold. See Cross-border points.

**Identified persons (identifikované osoby).** A taxable person that is not a payer, or a non-taxable legal person, becomes an identified person when it makes a taxable acquisition of goods from another member state, receives a service with a Czech place of supply from a non-established person, or supplies a § 9(1) service to a business in another member state (§§ 6g to 6l). It reports and pays reverse-charge tax but does not charge Czech VAT on its own sales.

**Out of scope here:** VAT groups (§ 5a, § 95a), the special schemes (travel § 89, margin § 90, investment gold § 92), the EU cross-border small-business scheme (§§ 109bb to 109bg), one-stop shop returns (§§ 110a onward), partial exemption coefficients (§§ 75 and 76) and the capital goods adjustment (§§ 78 onward). Name them and refer the client.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Standard rate | 21% | 2026 | VAT Act § 47(1)(a), [Ministry of Finance study text, law at 1 January 2026, F.1.2.4](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf) |
| Reduced rate (the only one since 2024) | 12% | 2026 | VAT Act § 47(1)(b), [Ministry of Finance study text, law at 1 January 2026, F.1.2.4](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf) |
| Goods at 12% | Annex 3: food, animal feed and live animals (customs chapters 01-05, 07-23, 25), but drinks only the selected ones listed; drinking water; live plants; medicines and listed medical devices; newspapers and periodicals; child car seats; listed aids for disabled people | 2026 | VAT Act § 47(3), Annex 3, [GFŘ 916/24, appendix, pp. 11–13](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_GFR_ke_zmenam_sazeb_DPH_od_1_1_2024.pdf) |
| Services at 12% | Annex 2: water supply and sewage; public passenger transport and ski lifts; accommodation; catering (in 2026, drinks only drinking water and the selected drinks; from 1 January 2027 all non-alcoholic drinks served as part of the catering service); entry to cultural events, museums, zoos and cinemas; sports entry and use of sports facilities; health and social care; home care; funeral services; saunas and steam baths | 2026 | VAT Act § 47(4), Annex 2, [GFŘ 916/24, appendix, pp. 9–10](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_GFR_ke_zmenam_sazeb_DPH_od_1_1_2024.pdf) and [2027 changes, section 1](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_zmeny_oblast_DPH_01012027.pdf) |
| Heat and cooling | 12% | 2026 | VAT Act § 47(3), [government portal, VAT rates](https://portal.gov.cz/en/informace/general-rules-and-vat-rates-INF-205) |
| Books and e-books | Exempt with right to deduct | 2026 | VAT Act § 71i, [GFŘ 916/24, exemption with right to deduct](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_GFR_ke_zmenam_sazeb_DPH_od_1_1_2024.pdf) and [GFŘ 82973, § 11.3](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/82973_Souhrnna-informace-k-novele-DPH-2025.pdf) |
| Registration: payer from 1 January next year | Domestic turnover over CZK 2,000,000 in a calendar year | 2026 | VAT Act § 6(1), [GFŘ 11977/25, § 1.1.1](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/11977_25_Informace_ke_zmenam_v_platcovstv2025.pdf) |
| Registration: payer from the next day | Domestic turnover over CZK 2,536,500 in a calendar year | 2026 | VAT Act § 6(2)(b), [GFŘ 11977/25, § 1.1.2](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/11977_25_Informace_ke_zmenam_v_platcovstv2025.pdf) |
| Registration application | Within 10 working days of crossing either amount | 2026 | VAT Act § 94(1), [GFŘ 11977/25, § 1.4](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/11977_25_Informace_ke_zmenam_v_platcovstv2025.pdf) |
| Quarterly periods allowed | Prior calendar year’s domestic turnover no more than CZK 15,000,000. Check all § 99a conditions, including registration year, reliability and group status, before giving notice. | 2026 | [GFŘ 82973, § 3](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/82973_Souhrnna-informace-k-novele-DPH-2025.pdf) and [Ministry of Finance study text, law at 1 January 2026, F.1.2.8](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf), VAT Act § 99a(1) |
| Control statement detail split | Tax documents over CZK 10,000 including VAT reported one by one (sections A.4 and B.2) | 2026 | Control Statement Guidelines, https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Control_Statement_Guidelines_20240101.pdf |
| Selected passenger car (M1) held as a long-term asset under § 72(3)–(4) | Input VAT counted at most CZK 420,000. No cap for a car first made ready for use from 1 January 2027 | 2026 | VAT Act § 72(3), [GFŘ 2032/24, §§ 3–4](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/2032-24-Informace-GFR-k-uplatnovani-DPH-u-vybraneho-osobniho.pdf) and [2027 changes, section 3](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_zmeny_oblast_DPH_01012027.pdf) |
| Selected goods under temporary domestic reverse charge | Tax base over CZK 100,000 per supply (cereals and technical crops, metals, mobile phones, integrated circuits, laptops and tablets, game consoles) | 2026 | Government Regulation 361/2014 § 2(2), (3), [Ministry of Finance study text, law at 1 January 2026, F.1.2.10](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf) |

What is at 21%: everything not listed in Annex 2 or 3. Since the 2024 consolidation package (Act 349/2023) merged the old 15% and 10% rates into 12%, that includes cleaning, hairdressing, small repairs, taxis (not scheduled public transport) and, in restaurants, drinks other than drinking water and the selected drinks. A restaurant bill with a meal and beer splits into a 12% line and a 21% line.

**From 1 January 2027, soft drinks in restaurants.** All non-alcoholic drinks served as part of a catering service move to 12%. Alcoholic drinks stay at 21%. The change does not cover drinks sold as goods, where 12% still applies only to drinking water and the selected drinks. If tax on an advance fell due by 31 December 2026 for catering supplied in 2027, settle it under § 37a ([Financial Administration, 2027 changes, section 1](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_zmeny_oblast_DPH_01012027.pdf)).

## The taxable base

**What is taxed.** Supplies of goods and services for consideration with a Czech place of supply, acquisitions of goods from other member states, imports, and services received from abroad where the Czech recipient must account for the tax (§ 108). The base is the consideration without VAT (§ 36).

**Exempt with right to deduct.** Intra-EU supplies of goods to a customer registered in another member state that gave its VAT number (§ 64), exports (§ 66), and qualifying books (§ 71i). Line 26 includes those books but can also include services supplied outside Czechia. A line 26 entry alone does not establish an exemption.

**Exempt without right to deduct.** Financial services, insurance, the postal universal service, health and education services, and most supplies and lettings of property (§§ 51 to 62). A business with these supplies and taxable ones needs the coefficient under §§ 75 and 76; this skill does not compute it.

**Input VAT.** A payer deducts input VAT on supplies used for its taxable or exempt-with-credit activity (§ 72(1)). For an ordinary domestic purchase where another payer charges VAT, claim only once you have the tax document and meet the other conditions. An invoice received in the next period cannot be included in the previous one, even if you have it before filing that return ([§ 73(1)(a) and (2), 8 December 2026 update](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/informace-stanoviska-a-sdeleni/narok-na-odpocet-dph/sdeleni-fscr-k-okamziku-uplat-narok-odp-dane)).

**Check both the period and the filing date.** The right arises when VAT becomes declarable. For rights arising from 1 January 2025, the ordinary filing limit is the end of the second calendar year after that year. For a full domestic deduction arising in 2025, file by 31 December 2027, including any supplementary return. The last ordinary periods are November 2027 for monthly filers and Q3 2027 for quarterly filers. Where the recipient must declare VAT on the purchase, § 73(3) allows a later claim. Check earlier rights separately ([GFŘ 94497, p. 3, example 2 and note 10](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/94497_Novela_2025_Informace_zmeny_naroku_odpocet_dane.pdf)).

**Partial deductions.** Generally use a period no later than the final period of the year in which the claim first became possible. The filing limit still applies. For a reduced deduction under § 76, this period restriction falls away if the settlement coefficient under § 76(7) or (9) for that year reaches 95%, except for long-term assets. Refer partial deductions for individual review ([§ 73(4), p. 4, note 11](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/94497_Novela_2025_Informace_zmeny_naroku_odpocet_dane.pdf)).

- **Representation (entertaining)** that is not deductible for income tax gives no input VAT (§ 72(6)).
- **Selected passenger cars.** First establish a deduction right. Omit purchases with no deduction entitlement from part IV. For an eligible M1 long-term asset subject to the cap under § 72(3)–(4), report the full tax base on 40/41 or 43/44 as applicable even when input VAT is limited to CZK 420,000. Restrict the deduction to business use where § 75 applies. The cap does not cover ambulances, hearses, cars bought to carry on licensed road transport or, since 2025, cars registered as sports vehicles (§ 72(10)). The cap depends on when the car was first made ready for use, not only on the purchase date ([Act 180/2026, § 33(4) to (7)](https://eet.gov.cz/assets/cs/cmsmedia/pro-vyvojare/Uplne_zneni_Zakon_o_EET.pdf) and [2027 changes, section 3](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_zmeny_oblast_DPH_01012027.pdf)):
  - Ready for use by 31 December 2026: the CZK 420,000 cap stays, and it also counts in later adjustments of the deduction.
  - First ready for use from 1 January 2027: no cap, even where the right to deduct arose earlier, from 1 January 2024. The same test applies to a technical improvement of the car.
  - If you already claimed only the capped amount for a car that is first ready for use in 2027, you may claim the difference in an additional return for the period of the original claim. The law allows this only until the end of January 2027. 31 January is a Sunday, so file by Friday 29 January.
  - A car bought before 2027 that was not a long-term asset and becomes one in 2027 still falls under the old § 77a reduction, unless the time limit for the deduction has already passed.
  - Business-use and partial-deduction limits (§§ 75 and 76) still apply. The Financial Administration has announced a separate paper on this transition.
- **Mixed use** in general: only the business share (§ 72(9)).

**Reverse charge on services and goods received from abroad.** When reverse charge applies, self-assess the output VAT. Only a payer meeting the deduction conditions can offset eligible input VAT. An identified person has no input deduction.

For a Czech-established taxable business that is neither a payer nor already identified, check the date of receipt of a taxable service with Czech place of supply from a non-established supplier. An earlier advance that triggers VAT can bring identification forward. Apply electronically within 15 days of becoming identified. Report the service or taxable advance within 25 days after the calendar month ends. For these services, an identified person files and pays for months when tax must be declared. Check the separate EC sales list and new transport rules below. Keep monitoring turnover for full registration ([Financial Administration, page 4](https://financnisprava.gov.cz/assets/cs/prilohy/Informace_GFR_k_danovemu_posouzeni_povinnosti_poskytovatelu_.pdf)).

**Domestic reverse charge (§ 92a onward)** between two payers: construction and assembly work under CZ-CPA 41 to 43 and supply of workers for it (§ 92e); waste and scrap in Annex 5 (§ 92c); unwrought gold of 333 thousandths or more, and investment gold the supplier has opted to tax (§ 92b); property supplies the supplier has opted to tax (§ 92d); and, under § 92f with Government Regulation 361/2014, emission allowances, electricity and gas to traders, electricity certificates, wholesale electronic communications and selected goods subject to the tax-base test. For that last test only, the [Ministry’s 2026 summary, F.1.2.10](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf) requires the tax base of the selected goods to exceed CZK 100,000. A base of exactly CZK 100,000 does not cross the threshold. Check classification and any special arrangements separately. Do not apply this threshold to every category. The EU permission for this temporary reverse charge [now runs to 31 December 2030](https://taxation-customs.ec.europa.eu/news/council-extends-until-2030-vat-reverse-charge-mechanism-and-quick-reaction-mechanism-fight-vat-fraud-2026-11-30_en). Government Regulation 361/2014 carried no end date when read on 23 October 2026. Before a 2027 supply, check that the regulation has not been changed. The supplier invoices without VAT and reports the value on line 25. The customer reports the tax base and output VAT on 10 or 11 by rate. Use 43 or 44 only to the extent a deduction is allowed.

**Return lines (form 25 5401, specimen no. 26).** Domestic supplies: lines 1 (21%) and 2 (12%). Intra-EU acquisitions of goods: 3 and 4. Qualifying § 9(1) services from suppliers registered for VAT in another member state go on 5 or 6. Imports where the payer self-assesses (§ 23): 7 and 8. Domestic reverse charge as customer: 10 and 11. Check 12 or 13 for other taxable receipts under § 108, including qualifying services from outside the EU. Intra-EU supplies of goods: 20. Qualifying outbound services under § 9(1) go on 21. Exports: 22. Domestic reverse charge as supplier: 25. Input VAT from domestic payers: 40 (21%) and 41 (12%); on imports through customs: 42; on lines 3 to 13: 43 and 44. Output tax goes on 62 and the deduction on 63. Report a positive 62 minus 63 on 64, or a positive 63 minus 62 on 65. The [2026 catalogue](https://financnisprava.gov.cz/cs/dane/danove-tiskopisy?rok=2026) and [2027 catalogue](https://financnisprava.gov.cz/cs/dane/danove-tiskopisy?rok=2027) both list specimen 26. Use the instructions for the reporting period, [25 5412 specimen 22 for 2026](https://financnisprava.gov.cz/assets/tiskopisy/5412_22.pdf) and [specimen 23 for 2027](https://financnisprava.gov.cz/assets/tiskopisy/5412_23.pdf).

**Lines 24 and 26.** Check line 24 for listed supplies carrying deduction rights where the one-stop shop applies or would apply on registration. Exclude taxable supplies reported on 1 or 2. In 2026 the instructions cite § 110b(2) and § 8a for distance sales of imported goods. In 2027 they cite § 110b(2)–(3), specify § 8a(b) for those sales and include qualifying supplies of goods through systems or networks. Check those conditions separately. Report each supply only once in part II. Use 26 for other supplies with deduction rights outside the preceding lines and line 31. For example, exclude qualifying line 24 network supplies from 26.

**Corrections after deregistration.** For a former payer or identified person making a § 42a(1) correction, or a former payer making a creditor correction under § 46fa, submit an additional return for the final registration period. Include the correction by rate on 1 or 2 and also give the base and total tax on 14 without splitting by rate. Report differences from the last known assessment and show the signed tax difference on 66. Exclude those base corrections from the § 76(2) coefficient calculation.

- For § 42a(1), establish the month under § 42a(2) first. File by the end of the following calendar month.
- For § 46fa, use the end of the calendar month following the month in which the correction, change in amount or cancellation is deemed made. Confirm that event before setting a date.
- For a former payer correcting input tax under § 74a(1), file an additional return for the final registration period by the end of the calendar month after the conditions are met. Use 40 or 41 by rate and also show the base and deduction correction on 48. Adjust the related reduction required on deregistration on 45.

Use a separate return for each affected period. Mark the same form as additional and enter the date the grounds came to light. Check § 141 before filing for a lower liability or to change data alone. In either case attach the reasons.

## Deadlines and filing

| Obligation | Deadline | Source |
|---|---|---|
| Registration application (turnover) | 10 working days after crossing CZK 2,000,000 or CZK 2,536,500 | VAT Act § 94(1) |
| Tax period | Calendar month; quarter by election | VAT Act §§ 99, 99a |
| Quarterly election | Notify by the end of January. Check the exclusions for unreliable payers, groups and the registration year and following year. For the following year only, the tax office can allow it for reasons deserving special regard, on a request filed by the end of October of the registration year. | VAT Act § 99a(1), (3), (4), [return instructions](https://financnisprava.gov.cz/assets/tiskopisy/5412_22.pdf) and [Financial Administration, note 37](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_pro_OPD_neusazene_v_tuzemsku.pdf) |
| Ordinary VAT return | 25 days after the end of the period, without extension. See the 10-day exception for an identified supplier of a new means of transport below | Tax Code § 136(4); VAT Act § 101(2) |
| Payment | Same day as the return deadline | Tax Code § 135(3) |
| Nil return | Still required for an established payer | VAT Act § 101(3) |
| Control statement, legal persons | If triggered, file monthly within 25 days after month-end, including quarterly VAT payers | [Financial Administration, timing](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-DPH/kdy) |
| Control statement, natural persons | If triggered, file by the VAT return deadline for the month or quarter. Either filing may go first. | [Financial Administration, timing](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-DPH/kdy) |
| Correcting a filed control statement | Replace it by the ordinary deadline (opravné). Afterwards file a subsequent statement (následné) within 5 working days of discovering incorrect or incomplete data. | [Financial Administration, corrections](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-DPH/kdy) |
| Missing control statement, § 101g(1) | Reply within 5 days of notification, including when there was no duty to file | [Financial Administration, notices](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/aktuality/2023/informace-ke-zmenam-zakona-o-dph-s) |
| EC sales list (souhrnné hlášení) | Monthly, 25 days after the month; with the return if the payer only supplies § 9(1) services | VAT Act § 102(5), (6) |

**Count the days.** Under [Tax Code § 33(2), (4), quoted in the registration guidance, note 18](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/11977_25_Informace_ke_zmenam_v_platcovstv2025.pdf), start a period expressed in days on the day after the triggering event. If the last day is a Saturday, Sunday or public holiday, use the next working day. The shift does not apply to periods shorter than a day ([Tax Code § 33(4), Financial Administration copy with amendments to 2018](https://financnisprava.gov.cz/assets/cs/prilohy/zakon280-2009.pdf); check the [current text](https://e-sbirka.gov.cz/sb/2009/280/2026-01-01)).

**Changing periods for 2027.** Under the [ordinary election rules summarised by the Finance Ministry, F.1.2.8](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf), start with monthly filing. A quarterly election covers a full calendar year. Exclude VAT groups and payers classified as unreliable. The ordinary route is unavailable for the registration year and the following year. The exception is approval by the tax office on a request filed by the end of October of the registration year (§ 99a(3)). Apply these tests before entering a change code. Use 2026 domestic turnover for the [CZK 15,000,000 test](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/82973_Souhrnna-informace-k-novele-DPH-2025.pdf). In the regular return for the final period of 2026, enter **Q** to switch from monthly to quarterly or **M** to switch from quarterly to monthly, including loss of eligibility. Leave the field blank for no change. An identified person also leaves it blank. The code replaces separate notice. If the return will not be filed by 31 January, notify the administrator separately. This does not extend the filing deadline. See [2026 instructions, page 1](https://financnisprava.gov.cz/assets/tiskopisy/5412_22.pdf) and [2027 instructions, page 1](https://financnisprava.gov.cz/assets/tiskopisy/5412_23.pdf). For December or Q4 2026 the ordinary 25th day is Monday 25 January 2027. The nominal notice date, 31 January 2027, is a Sunday. Under the general § 33 rule and the [statutory holiday list](https://ppropo.mpsv.cz/zakon_245_2000), the next working day is Monday 1 February. Give notice early. Check for any specific override before relying on that shift. The separate 25 January return deadline is unchanged.

**Electronic filing only.** The return, the control statement, the EC sales list and the registration application must be filed electronically in the published format. An e-mail is not a valid filing, and a filing in the wrong format or structure has no effect (VAT Act § 101a). In practice that means the EPO portal or a data box (datová schránka).

**Who files a control statement.** Under the [Financial Administration’s filing tests](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/kdo-podava-kontrolni-hlaseni), check the reporting period for any of the following.

- A domestic taxable supply or a related advance that triggers tax, including the relevant transactions on lines 1, 2 and 25.
- A receipt or advance requiring the customer to declare tax under § 108(2), (3) or (4)(a), on lines 3–6 or 9–13.
- A deduction claimed for VAT charged by another payer on lines 40 or 41. Receipt of an ordinary purchase invoice alone does not establish this trigger.
- Special investment gold transactions. Refer those separately.

An identified person does not file a control statement. Neither does an inactive payer or one with only § 51 exempt supplies without deduction rights, provided there is no other trigger. Test the VAT return separately.

**Where to report.** Domestic reverse charge goes in A.1 and B.1, acquisitions and services from abroad in A.2, other documents over CZK 10,000 including VAT one by one in A.4 and B.2, and the rest in totals in A.5 and B.3 (Control Statement Guidelines). Apply the correction exceptions below.

**Responding to the tax office.** For a missing statement, file within the five-day period above. If nothing was due, use “Nemám povinnost podat KH” in the control statement form. A timely no-duty response does not trigger the replacement-period fine. For a request to change, add or confirm filed information under § 101g(2), allow 17 calendar days from deposit in the data box, regardless of when it is opened. For other delivery, allow 5 working days from notification. To confirm the last filing, use “Potvrzuji správnost naposledy podaného KH”. This distinction applies to requests issued from 1 January 2023. Earlier requests used 5 working days from delivery for either channel. See [Act 366/2022, Part I](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Zakon366_2022.pdf) and [agency instructions on notices](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/aktuality/2023/informace-ke-zmenam-zakona-o-dph-s).

**Overdue purchases (§ 74b).** This applies where the supplier must declare VAT and you already deducted it. Check what remains unpaid on the test day and reduce the deduction on the unpaid part for the period containing that day. The date of supply decides the test day:

- **Supplies made from 1 January 2025 to 31 December 2026:** the last day of the **sixth** calendar month after the month the debt fell due. This stays so in 2027, even if the invoice falls due in 2027.
- **Supplies made from 1 January 2027:** the last day of the **third** calendar month after the month the debt fell due ([Act 180/2026, § 32 point 10](https://eet.gov.cz/assets/cs/cmsmedia/pro-vyvojare/Uplne_zneni_Zakon_o_EET.pdf), and [2027 changes, section 2.2](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_zmeny_oblast_DPH_01012027.pdf)). Example: supply on 12 February 2027, due on 26 February 2027, still unpaid on 31 May 2027. A monthly payer reduces the deduction in the May 2027 return.

A quarterly filer avoids the reduction if the debt is fully settled by that quarter’s end. For example, a 2026 supply due in July 2026 gives a 31 January 2027 test and a 31 March 2027 quarter end. This rule excludes reverse charge ([GFŘ 39365, pp. 1–3](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_k_paragrafu_74b_ZDPH.pdf)).

For a bank transfer, use the date the funds leave the debtor’s account. After a reduction, if you are still a VAT payer, you may restore the corresponding deduction from the period of partial or full settlement through the end of the second calendar year following that period’s end. Enter a reduction as negative on line 40 or 41 and positive on informational line 34. Reverse both signs for an increase. Use B.2 regardless of amount, with P for 2025 and 2026 periods and S from January 2027 ([GFŘ 39365, pp. 2–3](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_k_paragrafu_74b_ZDPH.pdf) and the updated codes below).

**Small unpaid sales invoices (§ 46(1)(i)).** A seller can correct its output VAT on a small bad debt without court or insolvency proceedings. It must have asked the customer in writing at least twice and made reasonable efforts to have those reminders reach the customer. None of the situations in § 46(1)(a) to (h), such as enforcement or insolvency, may apply to the debt. All other conditions in § 46 onward still apply, including delivery of the corrective tax document.

| Condition | Corrections for periods up to 31 December 2026 | Corrections for periods from 1 January 2027 |
|---|---|---|
| Largest single debt, including VAT | CZK 10,000 | CZK 20,000 |
| Total corrected per customer in a calendar year, including VAT | CZK 20,000 | CZK 100,000 |
| Time since the due date | At least 6 months | At least 3 months |
| Return to use | Only the last period of the calendar year in which the conditions are met (§ 46(9)) | From the period in which the conditions are met, but not before the period in which the correction counts as made (§ 46f) |

The 2027 limits also cover supplies made from 1 January 2025 to 31 December 2026 that were not yet corrected, if the correction goes in the return for January 2027, the first quarter of 2027 or later. Example: a CZK 15,000 invoice for a supply on 4 May 2025, due on 25 May 2025, was too large under the old limit. It can go in the January 2027 return if every condition, including delivery of the corrective document, is met in that period. See [Act 461/2024, points 152 and 164](https://www.psp.cz/sqw/text/orig2.sqw?idd=248111), [Act 180/2026, §§ 32 and 33(2)](https://eet.gov.cz/assets/cs/cmsmedia/pro-vyvojare/Uplne_zneni_Zakon_o_EET.pdf) and [2027 changes, section 2.1](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_zmeny_oblast_DPH_01012027.pdf).

**Control statement corrections from 1 January 2027.** Use the reporting period, even for later amendments. For December 2026 filed in January 2027, use only N, P or A under the earlier instructions. For 2027 periods, report selected corrections individually regardless of the CZK 10,000 limit. Ordinary § 42 and § 43 corrections keep their existing treatment.

- In A.4 use L for § 42a after payer or identified status ends, F for § 46fa bad debt after the creditor ceases to be a payer, and S for small bad debts under § 46(1)(i).
- In B.2 use L for § 74a deductions after payer status ends and S for overdue debts under § 74b(3) and (4). There is no F in B.2. Match the code to your side of the transaction ([Financial Administration, Decree 254/2026](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/aktuality/2026/informace-ke-zmenam-ve-vykazovani-udaju)).

## Penalties and interest

**Control statement fines.** Apply [§ 101h](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/sankce) to the specific breach. The first four amounts are statutory. The last two are discretionary.

| Situation | Fine | Halved |
|---|---|---|
| Filed late without being called | CZK 1,000 | not halved |
| Filed in the replacement period after a call | CZK 10,000 | CZK 5,000 |
| Not filed after a call to change, add or confirm data | CZK 30,000 | CZK 15,000 |
| Required statement missing at the replacement deadline under § 101g(1), even if filed later | CZK 50,000 | CZK 25,000 |
| Failure to correct or complete wrong or missing data through a subsequent statement after a request to resolve doubts | Up to CZK 50,000, discretionary | |
| Seriously obstructing or frustrating tax administration by failing to file a control statement | Up to CZK 500,000, discretionary | |

**Half rates and first delays.** Halve the fixed CZK 10,000, 30,000 and 50,000 fines for a natural person, a payer with a quarterly VAT period on the breach date, or an s.r.o. with one individual member. For the s.r.o. test use the first day of the breach quarter or the date of formation if later. VAT groups do not qualify. Under [§ 101j](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/aktuality/2023/informace-ke-zmenam-zakona-o-dph-s), the first unprompted late filing and the first filing in the replacement period each escape their respective fine in a calendar year, even if another type of delay occurred. See [Act 366/2022, Part I, points 6–10](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Zakon366_2022.pdf).

**Waiver.** For a justifiable reason, request waiver of a § 101h(1)(b)–(d) fine within three months after the assessment becomes final. The application costs CZK 1,000 and suspends enforcement of that assessment. The fine is payable within 15 days after the decision on it becomes final ([§ 101h](https://www.psp.cz/sqw/text/orig2.sqw?idd=112002)). See [§ 101k guidance](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/sankce).

**Late VAT return.** For a required ordinary or additional return more than five working days late, count each subsequent day at 0.05% of the assessed tax or assessed excess deduction connected to the late filing. Cap the amount at 5% of that base and CZK 300,000. A late-filing fine below CZK 1,000 is not charged. If the return is never filed while filing remains possible, use the upper limit with a minimum of CZK 500. See [Tax Code § 250(1), (3)–(5), (8), government portal](https://portal.gov.cz/sluzby-vs/pokuta-za-opozdene-tvrzeni-dane-S44569) and, for the CZK 300,000 cap, the [Ministry of Finance study text, B.9.3.1](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf).

Halve the fine only if the return was filed within 30 days after the missed deadline and, when issuing the assessment, the administrator had found no other late tax filing by that taxpayer in that calendar year. Payment is due within 30 days of notification of the assessment under [§ 250(6)–(7)](https://portal.gov.cz/sluzby-vs/pokuta-za-opozdene-tvrzeni-dane-S44569).

**Penalty on additional assessment.** Under [Tax Code § 251, government portal](https://portal.gov.cz/sluzby-vs/penale-z-castky-domerene-dane-S44588), charge 20% of the increase in tax or reduction in deduction compared with the last known amount. Exclude the amount declared in an admissible additional return on which the reassessment is based. Payment is due within 30 days of notification of the penalty assessment, no earlier than the due date of the underlying assessed tax.

**Late payment interest.** For unpaid tax, count from the fourth day after the original due date through payment, even if a replacement due date is set. Check improper refunds separately from the date of refund, use or transfer. Exclude approved deferral periods and check the other [Tax Code § 252(3) exclusions](https://e-sbirka.gov.cz/sb/2009/280/2026-01-01). See the [Ministry of Finance study text, B.9.2.1 and B.9.2.2](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf), for these dates and exclusions only. On the rate, B.9.2.1 conflicts with the instructions cited below: it takes the repo rate from the half-year before the default, so do not use it for the rate.

For ordinary 2026 VAT arrears, calculate interest daily using a 365-day year. The 365-day rule is in [Tax Code § 146(4)](https://e-sbirka.gov.cz/sb/2009/280/2026-01-01). Under [Tax Code §§ 251a and 252, Ministry of Finance instruction MF-18](https://financnisprava.gov.cz/assets/cs/prilohy/d-zakony/Pokyn_mf_18.pdf), use the Czech National Bank repo rate on the first day of the half-year containing each day of accrual. Add eight percentage points under [Regulation 351/2013 § 2, quoted by GFŘ 57164/25, point 23](https://financnisprava.gov.cz/assets/cs/prilohy/d-sprava-dani-a-poplatku/57164_25_MP_k_uroku_z_nespravne_stanovene_dane.pdf). Split the calculation on 1 January and 1 July. No interest is charged if the aggregate for one tax, one administrator and one VAT period is CZK 1,000 or less ([GFŘ 41509/24, article I](https://financnisprava.gov.cz/assets/cs/prilohy/d-sprava-dani-a-poplatku/41509_24_MP_k_aplikaci_par_251a_odst.pdf)).

**Which rate applies?** The [CNB history](https://www.cnb.cz/cs/faq/vyvoj_repo_historie.txt) gives 3.50% from 9 May 2025 and 3.75% from 19 June 2026. For January through June 2026, 3.50% + 8 points gives 11.50% a year. For July through December 2026, 3.75% + 8 points gives 11.75% a year. The increase to 4.00% on 6 November does not change the July reference. For days from 1 January 2027, check that day’s rate before calculating the new half-year.

**Other duties.** Failing a registration, notification or record-keeping duty: the tax office can fine up to CZK 500,000 (Tax Code § 247a(1), as explained in the [Ministry of Finance study text, law at 1 January 2026](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf)).

**EC sales list not filed.** If the tax office calls for the list and sets a deadline, a payer who does not comply can get a procedural fine of up to CZK 500,000 under Tax Code § 247(2). The conditions are that there is no sufficient excuse and that the failure seriously obstructs or frustrates tax administration ([same study text](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf)).

**EC sales list filed late.** A [Financial Administration answer](https://financnisprava.gov.cz/cs/financni-sprava/media-a-verejnost/mimoradne-situace/nouzovy-stav-covid-19/danove-informace/dotazy-a-odpovedi/dan-z-pridane-hodnoty) said that late filing carries no fine. It is dated 19 March 2020, and the Tax Code has changed since. No current official text was found that settles whether late filing alone can be fined under § 247a in 2026. File on time and do not rely on the 2020 answer. Check this point with one of our partner accountants.

**Unreliable payer (nespolehlivý plátce, VAT Act § 106a).** The tax office declares a payer unreliable for a serious breach of its duties, and the status is published in the VAT register. Consequences:

- The payer files monthly. A quarterly payer switches to monthly from the next quarter (§ 99a(4)).
- **The customer can be liable for the supplier's unpaid VAT (§ 109).** This concerns a VAT payer that receives a taxable supply in Czechia from another VAT payer, or pays for one. It is liable if it knew, or should and could have known, that the tax on that supply would intentionally not be paid. The test applies when the duty to declare the tax arises and, for a completed supply, also when the customer pays (§ 109(1)).
- **When knowledge is presumed ([§ 109(2)](https://www.psp.cz/sqw/text/orig2.sqw?idd=248111), in force since 1 January 2025):**
  - the supplier is published as an unreliable payer;
  - the supply is between connected persons under § 36a(3);
  - the price is, without economic reason, quite obviously out of line with the usual price;
  - any part is paid by bank transfer to an account other than one the tax office has published for that supplier;
  - any part is paid in a virtual asset;
  - cash paid is above the legal cash limit. The Financial Administration gives that limit as [CZK 270,000](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/informace-stanoviska-a-sdeleni/ruceni/ruceni-za-nezaplacenou-dph-a-bankovni-ucty);
  - motor fuel is bought from a distributor that is not published as registered, where the law requires a registered one.
- These are presumptions. The customer can bring evidence against them, so do not decide liability from one fact alone. Older guidance limits the unpublished-account case to payments above CZK 540,000 and names payment to a foreign account as a separate ground. The text in force since 2025 contains neither.
- **How to avoid the risk.** The customer can pay the VAT on the supply directly to the supplier's tax office (§ 109a, below). The [Finance Ministry's 2026 summary, F.1.3.4](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf) says this avoids the liability risk.
- A person declared unreliable cannot register voluntarily (§ 94a(1)).

Check each supplier in the VAT register (Registr DPH) on the day of payment.

**Paying VAT directly under § 109a.** Before paying, agree with the supplier that you will pay it the price without VAT and pay the VAT to its tax office. For an ordinary domestic recipient using a bank transfer, [GFŘ’s 2026 instructions, chapter V, pages 5–6](https://financnisprava.gov.cz/assets/cs/prilohy/d-placeni-dani/Jak_spravne_zaplatit_dan_FU_v_roce_2026.pdf) require enough information to match the tax, supplier, recipient and date.

- For the VAT on that supply, check the supplier’s competent tax office and its account number. Use prefix 80039 and bank code 0710. Enter the core of the supplier’s DIČ as the variable symbol and the core of the customer’s DIČ as the specific symbol.
- In the payment message, use the taxable supply date followed by -P (for example 18/03/2026-P) or the date the supplier received payment followed by -U (22/04/2026-U), as applicable. Refer authorised consignees of excise goods for their separate procedure.

**If the authority demands the supplier’s tax from you.** From 1 January 2027, [GFŘ instruction 76196/26, articles 3–7 and 33](https://financnisprava.gov.cz/assets/cs/prilohy/d-jine/76196_26_MP_Ruceni_v_danovem_rizeni.pdf) sets out the general collection procedure. First verify the separate VAT grounds for liability and their scope. The instruction does not establish those grounds.

- Check the final assessment, due date and unpaid balance after partial payments. Normally a reminder to the supplier must have failed and enforcement must also have failed. It can skip enforcement if that would demonstrably be futile. Once insolvency proceedings against the supplier begin, it may issue a demand directly without a prior reminder or enforcement.
- Check whether the authority issued the demand within the supplier’s tax payment limitation period. Verify its start, interruptions, suspensions and maximum duration before deciding whether the demand was timely.

## Cross-border points

- **Intra-EU supply of goods.** Exempt with credit if the customer is registered in another member state, gave its VAT number, and the goods leave the Czech Republic (§ 64(1)). Report on line 20 and in the EC sales list.
- **New means of transport.** For a § 19a intra-EU supply where the customer did not give a VAT number, the payer uses 23 instead of 20 and attaches the supply report and invoice copy. An identified supplier under § 19b(3) reports the value on 23 and files the return with the supply report within 10 days of delivery. Omit line 23 supplies from the EC sales list.
- **Services to EU businesses.** Use line 21 where § 9(1) places the supply in another member state, the customer is VAT-registered there and must declare and pay the tax, and the service is not exempt there. Include an advance if the service was sufficiently identified when payment arrived. Report the value in the EC sales list under code 3. An identified person must submit that list for a § 102(3)(a) service or as intermediary in a § 17 intra-EU triangular supply even when no VAT return is due.
- **Services received from abroad.** Check the place of supply, VAT registration and who owes the tax. Use 5 or 6 for a § 9(1) service taxable in Czechia from a supplier registered for VAT in another member state when the Czech recipient owes tax under § 108(3)(a). Include a taxable § 24 advance. Use 12 or 13 for other Czech taxable receipts from non-established suppliers where the receipt or advance triggers § 108, including qualifying services under §§ 10–10d. Only a payer with deduction rights uses 43 or 44.
- **Intra-EU acquisitions of goods.** Self-assessed on lines 3 and 4, with lines 43 and 44 only for eligible payer deductions (§ 108(2)).
- **Non-established suppliers.** A business with no Czech seat becomes a payer from its first Czech taxable supply that the customer does not reverse-charge (§ 6c), and must apply within 10 working days of becoming a payer ([§ 94(4), registration guidance, § 1.4](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/11977_25_Informace_ke_zmenam_v_platcovstv2025.pdf)). It files returns only for periods with something to declare (§ 101(4)) and must give an e-mail address in its application (§ 96(3)).
- **Distance sales to consumers and digital services.** Check eligibility for the one-stop shop separately (§§ 110a onward). See line 24 above for return reporting.
- **EU small-business scheme.** From 2025 a Czech business can use the small-business exemption in other member states, and EU businesses can use it in the Czech Republic (§§ 109bb onward). Not covered here.

## Worked examples

### Example 1: s.r.o., monthly return for May 2026

A Czech s.r.o., a monthly payer, has these figures for May 2026, all without VAT. For line 5, assume the Irish supplier is VAT-registered in Ireland and the Czech customer must account for the § 9(1) service under § 108(3)(a). Assume full deduction rights for both purchases.

1. Domestic sales of services at 21%: CZK 500,000. Output tax CZK 105,000 (line 1).
2. Domestic sales of food at 12%: CZK 100,000. Output tax CZK 12,000 (line 2).
3. Advertising bought from an Irish company, reverse charge: CZK 40,000. Self-assessed tax at 21%: CZK 8,400 (line 5).
4. Output tax (line 62): 105,000 + 12,000 + 8,400 = CZK 125,400.
5. Domestic purchases at 21% from payers: CZK 200,000. Input tax CZK 42,000 (line 40).
6. Input tax on the reverse-charge service: CZK 8,400 (line 43).
7. Deduction (line 63): 42,000 + 8,400 = CZK 50,400.
8. Tax due (line 64): 125,400 less 50,400 = CZK 75,000.

The return, the payment and the control statement are all due on [Thursday 25 June 2026](https://financnisprava.gov.cz/cs/danovy-kalendar/). The Irish service goes in section A.2 of the control statement. It is a purchase, so it is not in the EC sales list. Before paying the CZK 200,000 of domestic suppliers, check that none is published as unreliable and that each account paid is the one published in the VAT register.

```oa-check
name: s.r.o. monthly return, May 2026
inputs:
  sales_21: 500000
  sales_12: 100000
  eu_service_in: 40000
  purchases_21: 200000
steps:
  - out_21: sales_21 * 0.21
  - out_12: sales_12 * 0.12
  - out_rc: eu_service_in * 0.21
  - line_62: out_21 + out_12 + out_rc
  - in_21: purchases_21 * 0.21
  - line_63: in_21 + out_rc
  - line_64: line_62 - line_63
expected:
  out_21: 105000
  out_12: 12000
  out_rc: 8400
  line_62: 125400
  line_63: 50400
  line_64: 75000
```

### Example 2: OSVČ crosses both thresholds in 2026

A Czech sole trader (OSVČ), not yet a payer, has domestic turnover of CZK 1,950,000 from 1 January to 31 August 2026. Assume each invoice date below is the date the taxable supply counts toward domestic turnover and she does not elect an early start. Apply the [two calendar-year tests](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/82973_Souhrnna-informace-k-novele-DPH-2025.pdf).

1. On 10 September 2026 she invoices CZK 300,000. Turnover is now CZK 2,250,000: over CZK 2,000,000 by CZK 250,000 and under CZK 2,536,500. She must apply within 10 working days, by Thursday 24 September 2026. Unless she elects otherwise in that application, she would be a payer from 1 January 2027 (§ 6(1)).
2. On 15 October 2026 she invoices CZK 400,000. Turnover is now CZK 2,650,000, over CZK 2,536,500 by CZK 113,500. She becomes a payer on 16 October 2026 (§ 6(2)(b)). She must [apply again within 10 working days](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/82973_Souhrnna-informace-k-novele-DPH-2025.pdf). Count 16 October, 19–23 October, 26–27 October and 29–30 October. Skip weekends and the [28 October public holiday](https://ppropo.mpsv.cz/zakon_245_2000). The deadline is **Friday 30 October 2026**. Her earlier application does not replace this one.
3. The 15 October invoice itself carries no VAT: she was not yet a payer when she made it.
4. In November she invoices CZK 100,000 for services at 21%: VAT CZK 21,000.
5. She files monthly. Under the [ordinary rule](https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf), registration in 2026 also rules out a quarterly election for 2027, even below the turnover limit. Continue monthly unless the tax office approves an exception. The exception is § 99a(3): the tax office can allow quarters for 2027 for reasons deserving special regard, on a [request filed by the end of October 2026](https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_pro_OPD_neusazene_v_tuzemsku.pdf). 31 October 2026 is a Saturday, so ask by Friday 30 October and do not rely on the [next working day](https://ppropo.mpsv.cz/zakon_245_2000). This separate application cannot extend the 30 October registration deadline. Her first VAT return covers 16–31 October. Enter those dates and mark X if section C has no data under the [2026 instructions](https://financnisprava.gov.cz/assets/tiskopisy/5412_22.pdf). The [October deadline](https://financnisprava.gov.cz/cs/danovy-kalendar/) is Wednesday 25 November 2026. The facts show no [control statement trigger](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/kdo-podava-kontrolni-hlaseni) from 16 to 31 October. If there was none, she files no October statement. The November taxable sale is a separate trigger.
6. Suppose she later misses a required statement and files it in the replacement period after a call. The [first such delay in that calendar year](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/aktuality/2023/informace-ke-zmenam-zakona-o-dph-s) carries no fine. For a second such delay that year the [CZK 10,000 fine](https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/sankce) is halved to CZK 5,000 because she is a natural person. A timely reply explaining why no October statement was due is outside that calculation.

Registration also ends the flat-rate income tax regime; see [cz-income-tax](cz-income-tax.md).

```oa-check
name: OSVČ crosses CZK 2,000,000 and CZK 2,536,500 in 2026
inputs:
  turnover_to_aug: 1950000
  sept_invoice: 300000
  oct_invoice: 400000
  nov_invoice: 100000
  kh_fine_full: 10000
steps:
  - after_sept: turnover_to_aug + sept_invoice
  - over_first: max(0, after_sept - 2000000)
  - over_second_sept: max(0, after_sept - 2536500)
  - after_oct: after_sept + oct_invoice
  - over_second: max(0, after_oct - 2536500)
  - nov_vat: nov_invoice * 0.21
  - kh_fine_second: kh_fine_full * 0.5
expected:
  after_sept: 2250000
  over_first: 250000
  over_second_sept: 0
  after_oct: 2650000
  over_second: 113500
  nov_vat: 21000
  kh_fine_second: 5000
```

## Ask the client first

1. Where are the seat and any establishments? For a business without a Czech seat, check Czech participation in the EU small-business scheme and the exceptions above before applying a no-threshold rule.
2. What is domestic turnover this calendar year? Check when the invoiced supplies count, which threshold was crossed and whether the business elected an early start.
3. Is the payer a legal or natural person? An s.r.o. files any required control statement monthly. Separately, was its sole member an individual on the relevant date? Check the date tests above for the § 101h(1)(b)–(d) half rates.
4. Monthly or quarterly? Check the prior calendar year’s domestic turnover against CZK 15,000,000 and verify all other § 99a conditions, including any unreliable status.
5. Are any financial, insurance or property letting supplies exempt? Check whether partial exemption applies. Refer that calculation separately.
6. Who are the main suppliers and how are they paid? Check the VAT register for unreliable status and published accounts.

## Sources

| Source | URL | Read on |
|---|---|---|
| Financial Administration, 2026 VAT calendar, May and October periods | https://financnisprava.gov.cz/cs/danovy-kalendar/ | 2026-12-21 |
| Financial Administration, GFŘ 82973, §§ 2–3, registration and tax periods | https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/82973_Souhrnna-informace-k-novele-DPH-2025.pdf | 2026-12-21 |
| Financial Administration, Control statement triggers and exclusions | https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/kdo-podava-kontrolni-hlaseni | 2026-12-21 |
| Financial Administration, Control statement periods and corrections | https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-DPH/kdy | 2026-12-21 |
| Financial Administration, Notices and first-delay relief from January 2023 | https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/aktuality/2023/informace-ke-zmenam-zakona-o-dph-s | 2026-12-21 |
| Financial Administration, Act 366/2022, Part I, notices and fixed penalties | https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Zakon366_2022.pdf | 2026-12-21 |
| Financial Administration, Control statement sanctions and waiver | https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/sankce | 2026-12-21 |
| Tax Code §§ 33, 135, 136, 146, 250, 251, 251a and 252, selected clauses (shows its text only in a browser) | https://e-sbirka.gov.cz/sb/2009/280/2026-01-01 | 2026-12-05 |
| Financial Administration, GFŘ 94497, deduction periods, pp. 3–4 | https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/94497_Novela_2025_Informace_zmeny_naroku_odpocet_dane.pdf | 2026-12-20 |
| Financial Administration, timing of invoice receipt, update of 8 December 2026 | https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/informace-stanoviska-a-sdeleni/narok-na-odpocet-dph/sdeleni-fscr-k-okamziku-uplat-narok-odp-dane | 2026-12-20 |
| Financial Administration, GFŘ 39365, § 74b, pp. 1–3, read with the 2027 control statement instructions | https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_k_paragrafu_74b_ZDPH.pdf | 2026-12-20 |
| Financial Administration, identification, registration, filing and deduction, page 4 | https://financnisprava.gov.cz/assets/cs/prilohy/Informace_GFR_k_danovemu_posouzeni_povinnosti_poskytovatelu_.pdf | 2026-12-19 |
| Financial Administration, 2026 VAT catalogue | https://financnisprava.gov.cz/cs/dane/danove-tiskopisy?rok=2026 | 2026-12-21 |
| Financial Administration, VAT instructions 25 5412, specimen 22, return lines and corrections | https://financnisprava.gov.cz/assets/tiskopisy/5412_22.pdf | 2026-12-21 |
| Financial Administration, VAT instructions 25 5412, specimen 23, return lines and corrections | https://financnisprava.gov.cz/assets/tiskopisy/5412_23.pdf | 2026-12-21 |
| Financial Administration, 2027 forms catalogue, VAT return | https://financnisprava.gov.cz/cs/dane/danove-tiskopisy?rok=2027 | 2026-12-19 |
| Financial Administration, 2027 correction codes, reporting periods and thresholds | https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph/aktuality/2026/informace-ke-zmenam-ve-vykazovani-udaju | 2026-12-19 |
| Financial Administration, GFŘ 93948/26 of 22 December 2026, VAT changes from 1 January 2027 | https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_zmeny_oblast_DPH_01012027.pdf | 2026-12-24 |
| Act 180/2026 as published in the Collection of Laws, §§ 32, 33 and 36, VAT changes and transitional rules from 1 January 2027, on the electronic sales records site | https://eet.gov.cz/assets/cs/cmsmedia/pro-vyvojare/Uplne_zneni_Zakon_o_EET.pdf | 2026-12-24 |
| Financial Administration, GFŘ 916/24, rates from 1 January 2024 with the full text of Annexes 2 and 3 | https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_GFR_ke_zmenam_sazeb_DPH_od_1_1_2024.pdf | 2026-12-24 |
| Government portal, general rules and VAT rates, heat and cooling | https://portal.gov.cz/en/informace/general-rules-and-vat-rates-INF-205 | 2026-12-24 |
| Financial Administration, GFŘ 2032/24, input VAT cap for selected passenger cars | https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/2032-24-Informace-GFR-k-uplatnovani-DPH-u-vybraneho-osobniho.pdf | 2026-12-24 |
| Government portal, fine for a late tax return, Tax Code § 250 | https://portal.gov.cz/sluzby-vs/pokuta-za-opozdene-tvrzeni-dane-S44569 | 2026-12-24 |
| Government portal, penalty on additional assessment, Tax Code § 251 | https://portal.gov.cz/sluzby-vs/penale-z-castky-domerene-dane-S44588 | 2026-12-24 |
| Ministry of Finance, instruction MF-18, late payment interest under Tax Code §§ 251a and 252 and Regulation 351/2013 | https://financnisprava.gov.cz/assets/cs/prilohy/d-zakony/Pokyn_mf_18.pdf | 2026-12-24 |
| Financial Administration, GFŘ 41509/24, CZK 1,000 minimum for interest, Tax Code § 251a(2) | https://financnisprava.gov.cz/assets/cs/prilohy/d-sprava-dani-a-poplatku/41509_24_MP_k_aplikaci_par_251a_odst.pdf | 2026-12-24 |
| Financial Administration, GFŘ 57164/25, in force from 1 August 2025, point 23, late payment interest rate | https://financnisprava.gov.cz/assets/cs/prilohy/d-sprava-dani-a-poplatku/57164_25_MP_k_uroku_z_nespravne_stanovene_dane.pdf | 2026-12-24 |
| Act 461/2024, VAT Act amendments from 2025, §§ 46, 72(10), 96, 101a and 109, approved text (print 726) | https://www.psp.cz/sqw/text/orig2.sqw?idd=248111 | 2026-12-24 |
| Act 349/2023, VAT Act part, §§ 47, 71i and 72 and Annexes 2 and 3, approved text (print 488) | https://www.psp.cz/sqw/text/orig2.sqw?idd=236778 | 2026-12-24 |
| Act 360/2014, § 101h, payment of control statement fines, approved text (print 291) | https://www.psp.cz/sqw/text/orig2.sqw?idd=112002 | 2026-12-24 |
| Financial Administration, information for persons not established in Czechia, returns and tax periods, note 37 | https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Informace_pro_OPD_neusazene_v_tuzemsku.pdf | 2026-12-24 |
| Financial Administration, unpaid VAT liability and bank accounts, cash limit | https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/informace-stanoviska-a-sdeleni/ruceni/ruceni-za-nezaplacenou-dph-a-bankovni-ucty | 2026-12-24 |
| Ministry of Finance study text, law at 1 January 2026, rates, registration, tax periods, reverse charge, liability, late-filing fine, interest, and fines under Tax Code §§ 247 and 247a | https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf | 2026-12-24 |
| Financial Administration, answer on late EC sales lists, dated 19 March 2020 and not confirmed for 2026 | https://financnisprava.gov.cz/cs/financni-sprava/media-a-verejnost/mimoradne-situace/nouzovy-stav-covid-19/danove-informace/dotazy-a-odpovedi/dan-z-pridane-hodnoty | 2026-12-24 |
| VAT Act with the 2025 changes marked, §§ 4a, 6c, 72, 92a to 92d, 99a, 101h, 102, 106a and 109a, Chamber print 726/0 | https://www.psp.cz/sqw/text/orig2.sqw?idd=243027 | 2026-12-24 |
| European Commission, extension of the optional reverse charge to 31 December 2030 | https://taxation-customs.ec.europa.eu/news/council-extends-until-2030-vat-reverse-charge-mechanism-and-quick-reaction-mechanism-fight-vat-fraud-2026-11-30_en | 2026-12-24 |
| Act No. 235/2004 Coll., VAT Act, version in force 1 January to 31 December 2026: §§ 4a, 6, 6c, 6f to 6l, 47, 64, 71i, 72, 73, 92a to 92f, 94, 94a, 96, 99, 99a, 101, 101a, 101c to 101k, 102, 106a, 108, 109, 109a; Annexes 2, 3, 5, 6 (shows its text only in a browser) | https://e-sbirka.gov.cz/sb/2004/235/2026-01-01 | 2026-11-14 |
| Act No. 280/2009 Coll., Tax Code, version in force from 1 January 2026: §§ 33, 135, 136, 247a, 250, 251, 251a, 252 (shows its text only in a browser) | https://e-sbirka.gov.cz/sb/2009/280/2026-01-01 | 2026-11-14 |
| Read for Selected goods under temporary domestic reverse charge: Government Regulation No. 361/2014 Coll., temporary domestic reverse charge (shows its text only in a browser) | https://e-sbirka.gov.cz/sb/2014/361 | 2026-11-14 |
| Government Regulation No. 351/2013 Coll., § 2 (late payment interest: repo plus 8 points; shows its text only in a browser) | https://e-sbirka.gov.cz/sb/2013/351 | 2026-12-05 |
| Czech National Bank, two-week repo rate history through the November change | https://www.cnb.cz/cs/faq/vyvoj_repo_historie.txt | 2026-12-05 |
| GFŘ 76196/26, general guarantee procedure from 1 January 2027, articles 3–7 and 33 | https://financnisprava.gov.cz/assets/cs/prilohy/d-jine/76196_26_MP_Ruceni_v_danovem_rizeni.pdf | 2026-12-21 |
| Read for the points the body cites to it: Finanční správa, Změny v plátcovství a registračním řízení DPH od 1. 1. 2025 (information note 11977/25) | https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/11977_25_Informace_ke_zmenam_v_platcovstv2025.pdf | 2026-11-14 |
| Read for the points the body cites to it: Finanční správa, VAT return form 25 5401, specimen no. 26 (English) | https://financnisprava.gov.cz/assets/tiskopisy/5401-A_26.pdf | 2026-11-14 |
| Read for Control statement detail split: Finanční správa, Control Statement Guidelines, valid from 1 January 2024 | https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Control_Statement_Guidelines_20240101.pdf | 2026-11-14 |
| Read for the points the body cites to it: Finanční správa, Kontrolní hlášení DPH | https://financnisprava.gov.cz/cs/dane/dane/dan-z-pridane-hodnoty/kontrolni-hlaseni-dph | 2026-11-14 |
| Labour Ministry, Act 245/2000 §§1–4, holidays and working days, including Act 59/2026 | https://ppropo.mpsv.cz/zakon_245_2000 | 2026-12-22 |
| Finance Ministry, fifth edition, F.1.2.8 p101 and F.1.2.10 p102, ordinary election and selected goods threshold only | https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf | 2026-12-22 |
| Finance Ministry, fifth edition, F.1.3.4 p104, screening as at 1 January 2026 only | https://vlada.gov.cz/assets/Statni_sluzba/urednicka_zkouska/materialy_k_uz/zkusebni-otazky-a-odborna-literatura/UT_02-Dane_poplatky_a_JOPP_a_hazardni_hry_20260701.pdf | 2026-12-21 |
| GFŘ, 2026 tax payment instructions, chapter V pp5–6, § 109a payment fields | https://financnisprava.gov.cz/assets/cs/prilohy/d-placeni-dani/Jak_spravne_zaplatit_dan_FU_v_roce_2026.pdf | 2026-12-21 |
| Finanční správa, Registr DPH (unreliable payers and published accounts) | https://adisspr.mfcr.cz/dpr/DphReg | 2026-10-23 |

Not yet confirmed:
- The control statement guidelines read are the version valid from 1 January 2024; no later version was listed on the Financial Administration page on 23 October 2026. The CZK 10,000 split comes from those guidelines, not from the Act.
- The EU extension of the temporary domestic reverse charge to 31 December 2030 is confirmed by the European Commission. Government Regulation 361/2014 was not re-read for 2027, so check it before a 2027 supply.
- The Financial Administration has announced a separate paper on the 2027 car rules. Check it before filing an additional return for a capped deduction.
- The 1 January 2027 repo rate is unconfirmed. Verify each new half-year separately.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-24. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `czech-republic-vat-return` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/czech-republic-vat-return. If neither is available, confirm every figure against the official source pages cited above before relying on it.
