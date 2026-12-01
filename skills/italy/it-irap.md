---
name: it-irap
description: "Italian regional tax on productive activities (IRAP) for tax year 2026. Covers who pays (companies, partnerships, professional associations, entities, public bodies) and who does not (individual traders, professionals and forfettari since 2022), the 3.9% standard rate and the 4.2%, 4.65% and 5.9% special rates, regional variation up to 0.92 points, the 2026 sector and bank surcharges, the base for companies (art. 5), partnerships (art. 5-bis) and professional associations (art. 8), the staff deductions and the flat deduction for small bases, the IRAP return, saldo and acconti, penalties, the multi-region split and the IRAP deduction in income tax. Trigger on: IRAP, imposta regionale sulle attività produttive, valore della produzione netta, dichiarazione IRAP, acconto IRAP, IRAP studio associato. Out of scope: IRES (it-ires-corporate-tax), individual income tax (it-income-tax, it-regime-forfettario), payroll (italy-payroll), cross-border hub (it-cross-border)."
version: 0.8
jurisdiction: IT
tax_year: 2026
last_updated: 2026-12-01
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
type: situation-rules
---

# Italian regional tax on productive activities (IRAP)

**Unverified filing outcomes.** The current statutory production-base and staff-deduction methods below are supported separately from the retained form-box references and advance-base figures. Do not use the unverified IMU add-back, per-region EUR 10.33 floor, advance 100%/minimums or final return layout to determine a filing/payment result. These ordinary conditions remain unresolved; the examples retain their original facts and rate assumptions.

IRAP is a regional tax on the net value of production of an organised activity carried on in Italy. Use the taxpayer's applicable tax period; a calendar-year label is not a substitute for a non-calendar period test. Rates, deductions and payment rules below come from the Agenzia delle Entrate instructions to the IRAP return filed in 2026 (tax year 2025), read with D.Lgs. 446/1997 as in force on 27 October 2026. The cited IRAP 2026 instructions cover 2025 income; they are not final IRAP 2027 line instructions for 2026. Current statutory base/deduction clauses below were read on 1 December 2026. Any retained return-box label, minimum-payment floor or future operational outcome not established by those clauses is unverified and nonusable; the missing ordinary filing/advance conditions remain unresolved.

## Who this applies to

- **Taxed.** Companies and commercial entities (s.r.l., s.p.a., cooperatives), art. 3(1)(a) D.Lgs. 446/1997. Partnerships (s.n.c., s.a.s.) and those treated like them, art. 3(1)(b). Società semplici and professional associations (studi associati), art. 3(1)(c). Non-commercial entities, art. 3(1)(e), and public bodies, art. 3(1)(e-bis). Banks and financial entities (art. 6) and insurers (art. 7).
- **Not taxed: individuals.** From the tax year in progress when Law 234/2021 came into force (2022), IRAP is not due from individuals who run a business or practise a profession (Law 234/2021, art. 1(8), printed as note 70 to art. 3). That covers sole traders, freelance professionals, forfettari and minimi, with or without staff, under any income tax regime. The excluded individual is not subject to the general article 19 taxpayer return duty under this exclusion. The individual exclusion does not exempt a separate partnership/company. Do not treat the mere change of legal form as a complete liability test; apply that entity's own scope and base.
- **Also outside.** Qualifying farming within TUIR article 32, forestry subjects under DLgs227/2001 article8, and qualifying farm cooperatives/consortia under DPR601/1973 article10 (art. 3(2)(c-bis)); collective investment funds other than SICAVs, pension funds and EEIGs (art. 3(2)). The specific EEIG member-attribution rule under article 13 is not established here and is nonusable. Check this point with one of our partner accountants.
- **Autonomous organisation.** Before 2022 an individual professional owed IRAP only with an autonomous organisation (staff or significant equipment). The test now matters only for years up to 2021 (refund claims, open disputes) and for arguments that a small partnership or association lacks organisation. Both specific historical refund/dispute and small-association autonomous-organisation outcomes are unverified and nonusable. Check this point with one of our partner accountants.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Standard rate (art. 16(1)) | 3.9% | 2025, used for 2026 | https://www.agenziaentrate.gov.it/portale/documents/20143/9765340/IRAP_2026_istruzioni.pdf/6cd3bc0e-e7bd-f449-c86b-03cc142c1b74?t=1772192055414 |
| Concession holders other than motorways and tunnels (art. 16(1-bis)(a)) | 4.2% | 2025, used for 2026 | same instructions |
| Banks and financial entities (art. 6) | 4.65% | 2025, used for 2026 | same instructions |
| Insurers (art. 7) | 5.9% | 2025, used for 2026 | same instructions |
| Public bodies, salary-based base (art. 10-bis) | 8.5% | 2025, used for 2026 | same instructions |
| Regional variation of the art. 16(1) and (1-bis) rates | up to 0.92 points up or down | 2025, used for 2026 | same instructions |
| Energy-sector surcharge on the art. 16(1) and (1-bis) rates, main activity in an ATECO code of Table 1 to D.L. 21/2026 | +2 points | 2026 and 2027 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2026-02-20;21~art3 |
| Bank and insurer surcharge (art. 16(1-bis)(b) and (c)), except art. 6(2), (3), (4) and (9) entities | +2 points | 2026, 2027, 2028 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-12-30;199 (art. 1(74)) |
| Detrazione for banks and insurers, only up to the extra tax the surcharge causes | EUR 90,000 | 2027 and 2028 | same law, art. 1(74) |
| Fixed-term staff deduction, per worker, up to 5 workers, if positive components do not exceed EUR 400,000 (art. 11(4-bis.1)) | EUR 1,850 | 2025, used for 2026 | IRAP instructions above, https://www.agenziaentrate.gov.it/portale/documents/20143/9765340/IRAP_2026_istruzioni.pdf/6cd3bc0e-e7bd-f449-c86b-03cc142c1b74?t=1772192055414 |
| Seasonal workers, 120+ days in two years, from the second contract (art. 11(4-octies)) | 70% of cost | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art11 |
| Flat deduction, base up to EUR 180,759.91 (companies / partnerships and associations) | EUR 8,000 / EUR 13,000 | 2025, used for 2026 | IRAP instructions above, https://www.agenziaentrate.gov.it/portale/documents/20143/9765340/IRAP_2026_istruzioni.pdf/6cd3bc0e-e7bd-f449-c86b-03cc142c1b74?t=1772192055414 |
| Base over 180,759.91 up to 180,839.91 | EUR 6,000 / EUR 9,750 | 2025, used for 2026 | IRAP instructions above, https://www.agenziaentrate.gov.it/portale/documents/20143/9765340/IRAP_2026_istruzioni.pdf/6cd3bc0e-e7bd-f449-c86b-03cc142c1b74?t=1772192055414 |
| Base over 180,839.91 up to 180,919.91 | EUR 4,000 / EUR 6,500 | 2025, used for 2026 | IRAP instructions above, https://www.agenziaentrate.gov.it/portale/documents/20143/9765340/IRAP_2026_istruzioni.pdf/6cd3bc0e-e7bd-f449-c86b-03cc142c1b74?t=1772192055414 |
| Base over 180,919.91 up to 180,999.91 | EUR 2,000 / EUR 3,250 | 2025, used for 2026 | IRAP instructions above, https://www.agenziaentrate.gov.it/portale/documents/20143/9765340/IRAP_2026_istruzioni.pdf/6cd3bc0e-e7bd-f449-c86b-03cc142c1b74?t=1772192055414 |
| IRAP deductible for IRES and IRPEF, flat share linked to interest | 10% of IRAP | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2008-11-29;185~art6 |
| Original minimum figure: unverified for actual regional/year liability; nonusable | EUR 10.33, unverified | 2025, used for 2026 | IRAP instructions above, https://www.agenziaentrate.gov.it/portale/documents/20143/9765340/IRAP_2026_istruzioni.pdf/6cd3bc0e-e7bd-f449-c86b-03cc142c1b74?t=1772192055414 |

For the temporary surcharges, use the actual statutory period: the first period after that in progress on 31 December 2025 and the following period for the listed-ATECO increase; the first such period and two following periods for the specified financial/insurance increase. The EUR 90000 capped detrazione starts with the first period after that in progress on 31 December 2026 and the next. Calendar 2026–28 labels assume calendar-year taxpayers. The actual ATECO table and sector exception eligibility are not established here; a specific surcharge/credit result is nonusable. Check this point with one of our partner accountants.

Reconcile article 16 with its amendments: L190/2014 article 1(22) repealed DL66/2014 article 2(1) and(4) from the same period after 31 December 2013, restoring 3.9/4.2/4.65/5.9. DL66 article 2(3), which changed the regional variation limit from 1 point to 0.92, was not repealed by that clause and remains operative. The rate for a given region, sector and year is published by the Dipartimento delle Finanze ("Fiscalità regionale e locale, IRAP"). Never assume the standard rate holds in a region. Specific zero-rate/health-deficit regional overrides and any actual region/sector rate have not been established here; they are nonusable without their competent current regional source. Check this point with one of our partner accountants.

## The taxable base

The base is the net value of production, not taxable income. Staff costs and interest are not deducted in computing it; staff relief comes through art. 11.

- **Companies (article 5).** For ordinary article 3(1)(a) entities outside banking/insurance articles 6/7, start with Civil 2425 A minus B, excluding B9, B10(c)/(d), B12/B13 and extraordinary gains/costs from business or branch transfers. This excludes staff, relevant impairments and provisions, rather than all depreciation. Offsets and tax adjustments below still apply. The original quadroIC label and IMU add-back need their own operative support; neither is established by the bare A-minus-B sentence.
Article 5 also excludes staff/assimilated costs booked outside B9, the article 11(1)(b)(2–5) items, leasing-interest from the contract and credit losses; it literally names ICI. An IMU result requires its separate current rule and remains unverified. Legal grants except those linked to nondeductible costs and specified nonbusiness-property gains/losses contribute to the base. Trademark/goodwill amortisation is allowed up to 1/18 of cost independently of P&L booking. Correlated items outside A/B and correct accounting qualification/timing/classification matter. The specific new accounting-error correction regime is not a blanket reopening right; its outcome is held. Check this point with one of our partner accountants.

- **Partnerships s.n.c. and s.a.s. (art. 5-bis, quadro IP).** Revenue (art. 85(1)(a), (b), (f), (g) TUIR) plus stock changes, less eligible raw/subsidiary/consumable materials, goods, services, depreciation and tangible/intangible fixed-asset rental costs; exclude staff, leasing interest and credit losses. This is not a deduction for every expense. Add-backs are in rows IP29 to IP37 (leasing interest IP30, losses on receivables IP31, IMU IP32). Only an ordinary-accounting partnership may elect the article 5 company method: binding 3 tax periods, communicated in the IRAP return for the period of effect, tacitly renewed for another 3 unless changed under the statutory rule; switching back also binds 3. Article 5-bis(1-bis) applies the article 66 criteria where applicable. The original IP29–37 labels are historical 2025-form references, unverified for the final filing.
- **Professional associations and società semplici (article 8; original quadroIE label unverified).** Fees received less costs of the activity, including depreciation, excluding interest and staff costs; fees and costs as they count for income tax.
- **Non-commercial entities and public bodies (art. 10, 10-bis, quadri IE and IK).** Mainly pay-based. Refer.
- **Simplified option.** Businesses on a flat-rate income basis may compute under art. 17(2) (section III of IP and IE, section V of IC). The specific article 17(2) option outcome is unverified and nonusable. Check this point with one of our partner accountants.

**Staff deductions (art. 11, quadro IS section I).**
- Permanent staff: whole cost deductible for taxpayers under art. 5 to 9 (art. 11(4-octies)).
- Seasonal workers:70% of overall cost under article 11(4-octies), at least 120 days for two tax periods, from the second contract with the same employer within two years from the end of the previous contract. Do not substitute any 120-day contract. Article 11(1)(a)(1) separately allows compulsory accident-insurance contributions for staff other than permanent employees; do not double-count the same cost.
- Nonpermanent staff:EUR 1850 annually each, up to 5, only where positive components are≤EUR 400000. Apprentices, disabled staff and training-contract staff do not count for that 5-worker limit. Apply the period/day/part-time adjustments of article 11(4-bis.2), rather than assuming a full annual deduction for every worker.
- Article 11(1)(a)(5) covers the specified nonpermanent apprentices/disabled/training staff for article 5–9 taxpayers and the specified article 10/10-bis scope. R&D cost deduction for article 3(1)(a–e) requires the statutory attestation of actual costs by the listed competent audit/professional/CAF role. The generic label R&D alone is insufficient.
- Per employee, art. 11(1) and (4-bis.1) deductions cannot exceed pay and employer costs (art. 11(4-septies)). Apply deductions before regional allocation under article 11(4-ter). The original blanket only-staff-in-Italy statement does not replace the statutory allocation and deduction conditions; an actual mixed foreign-staff deduction outcome is unverified and nonusable. Check this point with one of our partner accountants.

**Flat deduction (art. 11(4-bis)).** Taken on the base after the other art. 11 deductions, in the bands of the table. Above EUR 180,999.91 there is none. It is a deduction, not an exemption threshold. For a period longer or shorter than twelve months, or starting or ending in the year, the amounts are scaled (art. 11(4-bis.2)).

**Tax.** Each region's share of the base times that region's rate for the sector and year, plus any surcharge. The specific regional credit/detrazione entitlement and original quadroIRcolumns 9/10 labels are unverified, nonusable outcomes without the applicable region/year instructions. Check this point with one of our partner accountants.

**First and last year: specific outcomes unverified and nonusable.** The following original new-entity/no-historical-advance/winding-up references do not establish an actual liability or calendar. Check this point with one of our partner accountants.  A new company owes IRAP from its first year, with the flat deduction scaled and no historical acconti. A business closing mid-year pays on the value of production of its period; return and payment dates in a winding-up follow art. 5 and 5-bis D.P.R. 322/1998. Refer.

**IRAP in income tax.** The statutory 10%interest-linked and staff-taxable-share deductions below are distinct. Their article 99 payment/timing and actual zero-net-interest outcome have not been established by the incorporated-reference text alone; do not book an actual income-tax deduction from these percentages without those conditions. For IRES and IRPEF, deduct 10% of IRAP computed under art. 5, 5-bis, 6, 7 and 8, referred flat to net interest expense (D.L. 185/2008 art. 6(1)), plus the IRAP on the taxable share of staff costs, net of art. 11 deductions (D.L. 201/2011 art. 2(1)). Not available to art. 10 and 10-bis taxpayers. A partner's share reaches IRPEF through the partnership's income.

## Deadlines and filing

- **Return.** Modello IRAP, a separate return, filed electronically (Entratel or Fisconline, directly or through an intermediary).
- **Partnerships and associations (art. 5 TUIR).** Between 15 April and 31 October of the year after the tax year.
- **Companies and IRAP-only taxpayers.** IRES subjects file telematically from 15 April of the following year for a calendar-year period, by the last day of the tenth month after closing; IRAP taxpayers not required to file an income-tax return use the same paragraph 2 deadline. The current DPR322 article 2 supplies these conditions, not a future-form assumption. For calendar year 2025 the instructions give 2 November 2026, as 31 October 2026 is a Saturday.
- **Late return.** A return filed within 90 days of the deadline is valid; later, it counts as omitted (art. 2 D.P.R. 322/1998, as the instructions state).
- **Saldo and first acconto.** Partnerships and associations: 30 June of the filing year. Others: last day of the sixth month after the year end. Either may pay up to 30 days later with 0.40% added (art. 17 D.P.R. 435/2001). Pay with F24.
- **Acconti: unverified base and minimums.** The original 100%/IR21/51.65/20.66 figures and forecast-method eligibility below remain unverified and nonusable; the general tax-payment bridge does not by itself prove them. General instalment timing/split conditions are separately stated.  100% of last year's tax (row IR21), if above EUR 51.65 (partnerships and associations) or EUR 20.66 (others). First instalment 40% with the saldo, not due if not more than EUR 103. Second 60% by 30 November (partnerships) or the last day of the eleventh month of the tax year (others). The statutory approved-ISA-activity/revenue-limit population, including qualifying excluded/forfettario taxpayers and participants, uses 50/50; a label alone does not establish membership. The ≤EUR 103 first-instalment rule applies. For lawfully delayed balance-sheet approval, balance/first-payment is due by the end of the following month, with the statutory backstop if approval itself is late. The forecast method is allowed; too-low acconti carry penalties.
- **2026 acconto adjustments: unverified and nonusable.** The specific remeasurement outcomes below lack their exact operative clauses; do not make a payment adjustment from them. Check this point with one of our partner accountants.  For 2026, last year's tax is recomputed as if certain listed provisions did not apply (Law 207/2024 art. 1(19)). Energy-sector taxpayers compute the 2026 acconto as if the surcharge had applied the year before (D.L. 21/2026 art. 3(2)); banks and insurers do the same for their surcharge (Law 199/2025 art. 1(75)).

- **Qualifying payments in 2026, not 2027:** the enacted ISA-linked activity/revenue-limit extension is 20 July 2026 without uplift or 30 days later with 0.80%, applying the August deferral. It includes the specified excluded/forfettario taxpayers and participants. It is not a blanket extension for every company and is not carried into the 2027 payment calendar.

## Penalties and interest

These quoted 471/472 rules concern violations from 1 September 2024 before the new 2027-code changes; the specific later-code outcomes are not established here and are nonusable. Check this point with one of our partner accountants.

- **Omitted return** (art. 1(1) D.Lgs. 471/1997): 120% of the tax due, minimum EUR 250. With no tax due, EUR 250 to EUR 1,000, up to double for taxpayers keeping accounts.
- **Unfaithful return** (article 1(2)):70% of the extra tax, minimumEUR 150, subject to fraud increases and qualified reductions; the headline is not every case. Fraud increases the penalty by half up to double; the one-third small-difference reduction requires both<3% and<EUR 30000 or the qualified timing case; the no-Treasury-loss timing sanction isEUR 250. A timely pre-control integrative correction has its own 50%/no-tax 150 conditions.
- An omitted return filed after 90 days but within the article 43 assessment limit and before formal knowledge of control may fall under the separate 75% provision; this is not merely before an audit starts. The doubled 250–1000 no-tax sanction concerns bookkeeping-obliged taxpayers.
- **Late or missing payment** (art. 13(1) D.Lgs. 471/1997): 25% of the unpaid amount; halved if paid within 90 days; within 15 days, a fifteenth of the halved penalty per day of delay.
- **Voluntary correction.** Ravvedimento operoso (art. 13 D.Lgs. 472/1997) cuts the penalty, paid with interest at the legal rate. The ordinary early reductions include 1/10 for payment≤30 days,1/9≤90 days and the statutory 1/8 then 1/7 timing branches, subject to legal conditions and the qualifying administrative-act bar. Legal interest is 2% in 2025 and 1.60% from 1 January 2026 with actual-day intervals. Specific post-control fractions and future 2027 rates are unverified and nonusable. Check this point with one of our partner accountants.

## Cross-border points

- **Nonresident taxpayers:** article 12 covers the relevant commercial/professional/noncommercial activity in Italy for at least 3 months through a PE, fixed base or office. A PE requires the statutory separate economic/patrimonial statement and article 152(2) bridge; its detailed residence/attribution outcome is nonusable where those conditions are not established. Check this point with one of our partner accountants.
- **Residents active abroad** through a permanent establishment for at least three months exclude that share of the value of production (art. 4(2), quadro IS section II).
- **Several regions.** Where activity in another region lasts at least three months, apply article 4(2): allocate by remuneration of continuously deployed staff/assimilated collaborators/participation workers at the specified establishments, sites, offices or fixed bases operating at least 3 months; production elsewhere without staff for at least 3 months is allocated to the taxpayer's domicile region. Article 11 deductions precede regional allocation. Bank/financial/insurance special factors require their own rules; the ordinary remuneration rule is not their special-sector allocation formula. The original quadroIS/IRlabels remain unverified. Each region's rate applies to its share. A specific complex/special-sector split is nonusable without its own established conditions. Check this point with one of our partner accountants.

## Worked examples

**Example 1: s.r.l. at the standard rate.** A calendar-year s.r.l. in a region that applies the standard 3.9% has a value of production, before staff costs, of EUR 500,000. All staff are permanent, costing EUR 200,000, fully deductible. The base is EUR 300,000, above the flat-deduction bands, so no flat deduction. IRAP is EUR 11,700. The original next-year 100%advance worksheet is conditional only; it is not an established advance liability or final 2027 payment instruction. On that assumed base, the old 40/60 split is: 40% (EUR 4,680) with the saldo, 60% (EUR 7,020) by the end of the eleventh month.

```oa-check
name: s.r.l., value of production EUR 500,000, permanent staff EUR 200,000, 3.9%
inputs:
  value_of_production: 500000
  permanent_staff: 200000
  rate_pct: 3.9
steps:
  - base: value_of_production - permanent_staff
  - irap: base * rate_pct / 100
  - acconto_first: irap * 40 / 100
  - acconto_second: irap * 60 / 100
expected:
  base: 300000.00
  irap: 11700.00
  acconto_first: 4680.00
  acconto_second: 7020.00
```

The sameEUR 11700 assumed advance base would split EUR 5850/EUR 5850 if the statutory 50/50 population conditions apply. No missing ISA activity/revenue fact is invented.

**Example 2: small s.n.c. with the higher flat deduction.** An s.n.c. in a region at 3.9% has value of production EUR 190,000 and one permanent employee costing EUR 10,000. After the staff deduction the base is EUR 180,000, inside the first band (up to EUR 180,759.91). As a partnership it takes EUR 13,000, not the EUR 8,000 a company would. Taxable base EUR 167,000; IRAP EUR 6,513.

```oa-check
name: s.n.c., base EUR 180,000 after staff, partnership flat deduction, 3.9%
inputs:
  value_of_production: 190000
  permanent_staff: 10000
  flat_deduction: 13000
  rate_pct: 3.9
steps:
  - base_after_staff: value_of_production - permanent_staff
  - taxable: base_after_staff - flat_deduction
  - irap: taxable * rate_pct / 100
expected:
  base_after_staff: 180000.00
  taxable: 167000.00
  irap: 6513.00
```

## Ask the client first

Read the available records, contracts and earlier return first; ask only for missing facts.

- Do you work as an individual, or through a partnership, association or company?
- What is the main activity and its ATECO code? Energy sector, bank, insurer or concession holder?
- In which regions do you have premises or staff, and for how many months of the year?
- How many staff, on which contracts (permanent, fixed-term, seasonal, apprentices)?
- What IRAP did you declare last year, and do you apply the ISA indices?
- Are you claiming back IRAP paid as an individual for a year before 2022?

## When to refer

These groups follow their own base rules or a separate regime. Their specific computations, entitlement/return-code and calendar outcomes below are unverified and nonusable; the original topics and figures are retained as working references only. Check this point with one of our partner accountants.

- **Banks and financial intermediaries (art. 6(1) and (2)), non-financial holding companies (art. 6(9)) and insurers (art. 7).** Each has its own base rule and its own taxpayer code on the return (codes 03, 04, 07, 08). Source: IRAP 2026 return instructions, table of taxpayer codes and the insurers' section; D.Lgs. 446/1997 art. 6 and 7.
- **Concordato preventivo biennale (CPB) adherents.** The adherent declares the agreed value of production (D.Lgs. 13/2024 art. 17), with a minimum of EUR 2,000, and still fills in the ordinary base section. A holding company under art. 6(9) agrees its value under art. 5 only. Source: IRAP 2026 return instructions, quadro IS, section "Concordato preventivo biennale".
- **Non-operating companies (società non operative or di comodo).** The IRAP return instructions name the non-operating-company rules as a regime the ISA rewards can switch off. Refer any company that may fall under them. Source: IRAP 2026 return instructions, par. 2.1.6 (ISA).
- **Farming mixed with taxed activity.** Taxed and excluded farming activity are split by a ratio (Risoluzione 93/E of 18 July 2017) in a separate section of the return. Source: IRAP 2026 return instructions, par. 2.1.1 (excluded farming).

## Sources

Earlier source-list dates and PR915 source-year review scope are preserved as provenance. Current exact statutory clauses were read on 2026-12-01; The cited edition covers 2025 income; final 2026-income return-box instructions are not established here.

| Source | URL | Read on |
|---|---|---|
| Agenzia delle Entrate, IRAP 2026 return instructions (tax year 2025) | https://www.agenziaentrate.gov.it/portale/documents/20143/9765340/IRAP_2026_istruzioni.pdf/6cd3bc0e-e7bd-f449-c86b-03cc142c1b74?t=1772192055414 | 2026-10-31 |
| D.Lgs. 446/1997 art. 3, with note 70 (Law 234/2021 art. 1(8)) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art3 | 2026-10-27 |
| D.Lgs. 446/1997 art. 5-bis | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art5bis | 2026-10-27 |
| D.Lgs. 446/1997 art. 8 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art8 | 2026-10-27 |
| D.Lgs. 446/1997 art. 11 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art11 | 2026-10-27 |
| D.L. 21/2026 art. 3 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2026-02-20;21~art3 | 2026-10-27 |
| Law 199/2025 art. 1(74) and (75) | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-12-30;199 | 2026-10-24 |
| D.L. 185/2008 art. 6 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2008-11-29;185~art6 | 2026-10-27 |
| D.L. 201/2011 art. 2 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2011-12-06;201~art2 | 2026-10-27 |
| D.Lgs. 471/1997 art. 1 and 13 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471 | 2026-10-24 |
| D.Lgs. 472/1997 art. 13 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;472~art13 | 2026-10-24 |

Not yet confirmed: the IRAP instructions for tax year 2026 (the 2027 return edition; the published IRAP 2026 instructions cited above cover tax year 2025); regional rates by region and sector (Dipartimento delle Finanze list not read); which ATECO codes are in Table 1 of D.L. 21/2026; whether the 10% interest share applies with no net interest expense; the art. 17(2) simplified option rules; winding-up dates under art. 5 and 5-bis D.P.R. 322/1998; the Cassazione SU 9451/2016 autonomous-organisation ruling (not read); the 2027 move of IRAP payment and penalty articles into the new codes; the IRAP treatment of group reorganisations (mergers, demergers, contributions), which is not covered here: refer.

> Contributed by OpenAccountants.

### Applicable statutory reads, 2026-12-01

- New full operative articles and attached notes: DLgs 446/1997 articles 3,4,5,5-bis,8,11,12,19,30; DL66/2014 article 2; DPR322/1998 article 2; DL185/2008 article 6; DL201/2011 article 2. These are current statutory readings; each source date below identifies the applicable check.
- The completed full current/historical article 16 and L190/2014 comma 22 reads from 2026-12-01 are reused once; article 16 was not refetched. Regional 0.92 is confirmed by the surviving DL66 article 2(3), distinct from the repealed rate cut.
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art3!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art4!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art5!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art5bis!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art8!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art11!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art12!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art19!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art30!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2014-04-24;66~art2!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1998-07-22;322~art2!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2008-11-29;185~art6!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2011-12-06;201~art2!vig=2026-12-01
- Read 2026-12-01: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art2!vig=2026-12-01
