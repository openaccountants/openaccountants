---
name: pl-payroll
description: "Polish employee payroll for 2026: social and health contributions, accident and employment funds, PPK, payer filing and worked examples. Current PIT eligibility, some tax deadlines and the examples' legal outcomes remain explicitly unverified; do not use them to run payroll. Trigger on: wynagrodzenie netto, zaliczka na PIT pracownika, składki ZUS pracodawcy, PIT-11, PIT-4R, koszt pracodawcy."
version: 0.4
jurisdiction: PL
tax_year: 2026
last_updated: 2026-12-01
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: payroll
type: computation
---

# Poland: payroll for employees (2026)

> **General reference only.** This skill is general tax reference material for AI-assisted work. It has not been reviewed for any specific employer's or employee's facts. Do not rely on it to run a payroll, file or pay without review by a qualified professional in Poland.

**Use hold.** The PIT rates, costs, relief eligibility and filing instructions identified below are unverified for current payroll. The examples preserve the original inputs and arithmetic; their tax and net-pay outcomes are not usable for a payment or filing. Some contribution rules are confirmed in the quoted provisions, but the complete current amendment chain and individual coverage still need checking.

**Which text of the law.** The original PIT reference is Dz.U. 2026 poz. 592. Its current payroll provisions and later amendments have not been fully confirmed; the earlier assertion that all later amendments leave payroll unchanged is withdrawn. Selected contribution provisions were read in ZUS Dz.U. 2026 poz. 199, Health Act Dz.U. 2025 poz. 1461 and the 2026 Budget Act poz. 62. These selected reads do not certify every provision or subsequent amendment. Historical source rows below retain their original read dates.

**Sibling skills.** Residence, the annual PIT return, joint filing and business income: [pl-income-tax](pl-income-tax.md). ZUS for the self-employed (including Mały ZUS Plus): [pl-zus-contributions](pl-zus-contributions.md). Deductibility of salary costs for a company and withholding tax on payments abroad: [pl-cit-corporate-tax](pl-cit-corporate-tax.md). Pricing of staff recharges between related companies: [pl-transfer-pricing](pl-transfer-pricing.md). This skill does not repeat them.

## Who this applies to

**The employer as PIT payer.** The original art. 32(1) employer and employment-category rule remains unverified for current use. Do not infer the payer obligation solely from this Guide.

**The employer as ZUS payer (ZUS Act art. 16-17).** For covered employees the payer computes and remits social contributions, deducting the insured-funded share (arts. 16–17), and computes, collects from the employee and remits health contributions (Health Act art. 85(1)). Under art. 16(1e), contributions for illegal employment or the undisclosed part of employee wages are funded entirely by the payer for pension, disability and sickness; do not deduct those shares from the employee.

**Covered here:** employees on an employment contract, resident or not, paid by a Polish employer.

**Not covered here:** civil-law contracts (umowa zlecenie, umowa o dzieło), board members' fees, the self-employed and directors' fees paid to non-residents. See [pl-civil-law-contracts](pl-civil-law-contracts.md), [pl-zus-contributions](pl-zus-contributions.md) and [pl-cit-corporate-tax](pl-cit-corporate-tax.md), subject to their own holds. The old blanket 20% contract-cost instruction is unverified and is not an eligibility rule.

## Rates, bands and thresholds

The original ten PIT rows and the FEP row are held under Sources: Not yet confirmed. They are retained for traceability and cannot be used as current rates or eligibility rules.

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Pension insurance (emerytalne) | 19.52%: half each, 9.76% employee and 9.76% employer (halves computed) | 2026 | ZUS Act art. 22(1)(1), 16(1), https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000199 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/199/text.pdf) |
| Disability insurance (rentowe) | 8%: 1.5% employee, 6.5% employer | 2026 | ZUS Act art. 22(1)(2), 16(1b); https://www.zus.pl/baza-wiedzy/skladki-wskazniki-odsetki/skladki/wysokosc-skladek-na-ubezpieczenia-spoleczne |
| Sickness insurance (chorobowe) | 2.45%, all employee | 2026 | ZUS Act art. 22(1)(3), 16(2); https://www.zus.pl/baza-wiedzy/skladki-wskazniki-odsetki/skladki/wysokosc-skladek-na-ubezpieczenia-spoleczne |
| Accident insurance (wypadkowe) | Payers with 9 or fewer accident-insured persons under art. 28 counting rules: 50% of the highest activity-group rate, rounded to 1.67%; 10 or more: group rate and correction factor subject to art. 33 exceptions below; all employer | 2026 | ZUS Act art. 22(1)(4), 16(3); Accident Insurance Act art. 28(1), https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001644 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/1644/text.pdf); ZUS, https://www.zus.pl/baza-wiedzy/skladki-wskazniki-odsetki/skladki/wysokosc-skladek-na-ubezpieczenia-spoleczne |
| Accident rates by activity group (10 or more insured) | Annex 2 activity-group rates 0.67%–3.33%; apply the correction factor only where required, subject to art. 33. The quoted PKD-2007 classification note runs through 30 December 2026 | 2026 | Regulation on accident rates, Dz.U. 2025 poz. 1874, https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001874 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/1874/text.pdf) |
| Annual cap on pension and disability base (30 x forecast average wage) | PLN 282,600 (average wage PLN 9,420) | 2026 | ZUS Act art. 19(1); M.P. 2025 poz. 1206, https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WMP20250001206 (text: https://api.sejm.gov.pl/eli/acts/MP/2025/1206/text.pdf) |
| Labour Fund (FP) + Solidarity Fund (FS) | 1.0% + 1.45% = 2.45% (total computed), employer; base not capped | 2026 | Budget Act 2026 art. 25-26, https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000062 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/62/text.pdf); Labour Market Act art. 259(1), 261-263, https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250000620 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/620/text.pdf); Solidarity Fund Act art. 4(1), https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001848 (text: https://api.sejm.gov.pl/eli/acts/DU/2024/1848/text.pdf) |
| Guaranteed Employee Benefits Fund (FGŚP) | 0.10%, employer that is a business (przedsiębiorca); base not capped | 2026 | Budget Act 2026 art. 27; Employee Claims Act art. 9, 9a-9c, 29(1), https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000186 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/186/text.pdf) |
| Health contribution (zdrowotna) | 9% of the pension/disability base after the statutory Health Act adjustments, including subtraction of insured-funded social contributions actually withheld; no pension annual cap; sickness pay retained; art. 83 reduction may apply. PIT deductibility remains unverified | 2026 | Health Act art. 79(1), 81(1), (5) and (6), https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001461 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/1461/text.pdf) |
| PPK basic payments | participant 2%; a declared reduction below 2% but at least 0.5% requires that month's remuneration from all sources not exceed 1.2 x minimum wage. Employer basic 1.5%; participant/employer extras up to 2%/2.5%; declaration and timing conditions below | 2026 | PPK Act art. 26-27, https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000192 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/192/text.pdf) |
| Minimum wage | PLN 4,806 monthly minimum wage from 1 January 2026; PLN 31.40 is the separate minimum hourly rate, not a universal employee hourly wage | 2026 | Dz.U. 2025 poz. 1242, https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001242 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/1242/text.pdf) |
| Late payment interest (tax and ZUS) | General formula: 200% of the NBP lombard rate + 2 points, minimum 8% annually. Notice M.P. 2026 poz. 269 prints 10.50%; the claimed 5 March start and current rate are unverified. Do not calculate arrears from a frozen 10.50% | 2026 | Tax Ordinance art. 56 § 1, https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000622 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf); ZUS Act art. 23(1); M.P. 2026 poz. 269, https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WMP20260000269 (text: https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf) |

## The taxable base

**Social contributions.** Employee pension/disability income is subject to the statutory exclusions: art. 18(2), for example, excludes sickness pay and benefits. Full wage-component classification and coverage remain unverified here; do not treat every gross payment as contributory. Pension and disability share the PLN 282,600 annual base limit across payers; obtain the employee's information where multiple payers are involved and stop at the limit. Sickness and accident do not use that annual limit (arts. 19–20).

**Accident rate.** Count accident-insured persons using the prior-year monthly average and the new-registration rules in art. 28, rather than total headcount on payday. For 10 or more, art. 33 uses the activity-group rate where the payer lacks the three consecutive required reporting years; pending REGON classification uses a provisional rate followed by correction. Payers not subject to REGON use 50% of the highest group rate. Annex 2's maximum 3.33%, halved and mathematically rounded to two decimals, gives 1.67%. The separate statutory outer range is 0.40%–8.12% (ZUS art. 22); it is not the current activity-group range.

**FP and FS.** Budget arts. 25–26 set FP 1% and FS 1.45%. The pension/disability base is used without the annual cap. For the covered population, the monthly minimum-wage test aggregates bases from different sources; the insured supplies the declaration to the payers (Labour Market Act art. 259(1)–(3)). Contributions follow the period of compulsory pension/disability insurance (art. 265(1)). They cease at age 55 for women and 60 for men (art. 261). The 12-month exemptions for qualifying 50-plus unemployed hires and referred unemployed hires under 30 begin in the month after the employment contract; the 36-month return-from-leave exemption begins in the month after return, including supplementary maternity leave (arts. 262–263). Art. 264 separately exempts specified organisations for employees with significant or moderate disabilities. FS follows compulsory FP rules and is computed and declared jointly with FP (Solidarity Fund Act arts. 4–5). Full current coverage and amendment-chain applicability remain held.

**FGŚP.** Budget art. 27 sets 0.10%. Employee Claims Act arts. 9–10 define the covered employer and worker, including qualifying contracts subject to compulsory pension/disability insurance and excluding domestic help employed by an individual. Arts. 9a–9c contain the age and 12/36-month exemptions, starting in the following month where stated. Art. 29 uses the pension/disability payment base without the annual cap and does not impose FP's minimum-wage test. Contributions are employer operating costs and are not due after its insolvency date (art. 28). Individual employer coverage still needs confirmation.

**Health contribution.** The 9% calculation uses the statutory pension/disability base with Health Act art. 81 adjustments: sickness pay is not excluded, the pension annual limit does not apply, and insured-funded pension, disability and sickness contributions actually withheld are subtracted. The employer collects it from the employee (art. 85(1)). Art. 83 can reduce the monthly charge to a hypothetical PIT advance calculated under the law at **31 December 2021**, rather than the current 12% calculation. Tax-exempt income has a zero rule subject to the listed exceptions; the under-26/returner/four-child/senior exemptions use the hypothetical-advance rule. Foreign-income and other listed exceptions require their own treatment. The actual 2021-law calculation and current PIT deductibility remain unverified; do not assume 9% without testing art. 83.

**PPK.** Basic and extra rates in the table apply to statutory PPK remuneration, whose complete definition and enrolment/exemption conditions remain unverified here. The participant declares a reduced basic payment in a qualifying month; it takes effect in the following month after an accepted declaration. The employer must not use it in a month when remuneration at that employer exceeds the limit, and the all-source limit still applies. Extra-payment changes also follow the statutory declaration timing. Participant payments are deducted after tax (art. 27). Employer payments are excluded from the pension/disability contribution base (art. 26(5)); this does not establish their PIT treatment.

**PIT advance, month by month (original art. 32(4) method; unverified and not usable for payroll).**
1. Start with the month's revenue from the employment: cash pay plus benefits in kind and other free benefits (art. 12(1)). Whether and when the employer's PPK payment counts here is on the "Not yet confirmed" line below.
2. Deduct the standard costs (PLN 250, or 300 for a commuter who files the statement in art. 32(7)), or author's costs only after confirming the statutory creative-work, rights and cap conditions; a contract description alone is not proof of eligibility.
3. Deduct the employee's social contributions withheld that month (9.76% + 1.5% + 2.45% = 13.71% while under the cap).
4. Round the result to whole złoty (Tax Ordinance art. 63 § 1). This is the month's income.
5. Apply 12%, or 32% once cumulative income from this payer is above PLN 120,000 (art. 32(2)). In the crossing month, split the income at the threshold. If the employee filed a statement that they will file jointly with a spouse or as a single parent (art. 6(2) or 6(4d)), all months stay at 12% where the expected incomes meet the conditions in art. 32(3).
6. Subtract PLN 300 if the employee filed a PIT-2 statement with this payer (art. 31b(1)). Round the advance to whole złoty.

**Reliefs: unverified; do not apply from this summary.** Revenue exempt under the under-26, relocation, parents of 4+ and working seniors reliefs is left out of steps 1 to 5 up to PLN 85,528 a year in total (art. 21(44)). PIT exemption alone does not establish social-insurance coverage; health must also be tested under art. 83. The payer applies the under-26 relief automatically unless the employee asks it not to (art. 32(6)); the other three need a statement from the employee (art. 31a(8)).

**No advance: unverified.** An employee who expects income under PLN 30,000 for the year can ask the payer not to withhold advances at all (art. 31c).

## Deadlines and filing

| What | When | Source |
|---|---|---|
| PIT advances paid to the tax office (mikrorachunek) | **Unverified:** by the 20th of the month after withholding | PIT Act art. 38(1) |
| ZUS DRA declaration, RCA monthly reports and payment (social, health, FP, FS, FGŚP, FEP) | by the 15th of the next month for payers with legal personality; by the 20th for other payers; by the 5th for budget and local-government budget units. Art. 47 contains specific reporting exceptions, including contribution-holiday self-reports | ZUS Act art. 47(1) |
| PPK payments | by the 15th of the month after the month payments were actually computed and withheld, starting with the first remuneration paid after the participation agreement; art. 28 conditions apply | PPK Act art. 28 |
| PIT-4R annual payer declaration | **Unverified:** by 31 January of the next year | PIT Act art. 38(1a) |
| PIT-11 information per employee | **Unverified:** to the tax office by 31 January, to the employee by the end of February | PIT Act art. 39(1), 42g(1) |
| Filing method | **Unverified:** PIT-4R and PIT-11 electronically | PIT Act art. 45ba |
| Employer applies a new statement or request from the employee (PIT-2, commuter costs, reliefs, joint filing) | **Unverified:** from the month after the month it is received, at the latest | PIT Act art. 31a(5) |

**Unverified annual-return instruction:** the original text has the employee file the annual return (PIT-37) between 15 February and 30 April (PIT Act art. 45(1)); see [pl-income-tax](pl-income-tax.md).

## Penalties and interest

- **Payer liability.** Tax Ordinance art. 30 makes the defaulting payer liable with all its assets for uncollected or collected-but-unpaid tax, subject to statutory exceptions and the authority's decision. Art. 26a protects the taxpayer for specified payer understatements of employment and other listed income. Do not decide a disputed allocation from this summary. The general interest formula is in art. 56; the current effective rate and date remain unverified.
- **Fiscal penal code.** Art. 77 distinguishes non-remittance of collected tax (up to 720 daily rates or three years, or both), a small-value fine-only branch, and the statutory-threshold petty-offence branch. Pre-proceedings payment can permit judicial mitigation or remission under its specific conditions; it is not automatic immunity. Art. 78 has corresponding non-collection/under-collection branches, with the principal imprisonment maximum two years. Late required payer information to the taxpayer or authority falls under art. 80 § 2, up to **180** daily rates; the general § 1 maximum of 120 is not the payer-specific rule. False information has its own § 3 maximum of 240 and lesser-gravity cases are treated separately. Classification, daily-rate amounts and individual culpability must be established before quoting a payable fine.
- **ZUS.** Art. 23 uses tax-arrears interest rules but expressly excludes Tax Ordinance art. 56a's reduced-interest scheme. No interest is charged where it **does not exceed** 1% of the minimum wage; art. 23 also specifies ZUS-error/reliance and notice conditions. Art. 24 permits an additional charge up to 100% of unpaid contributions with appeal rights; its same-act criminal-conviction/proceedings safeguards concern natural-person payers and do not create a blanket company exemption. Art. 98 provides a fine up to PLN 46,000 for the listed payer/responsible-person offences, including missed contribution and declaration/report duties; it is not an automatic charge for every discrepancy.

## Cross-border points

**Unverified cross-border treatment.** The following original tax and coordination topics remain held. Do not use the former absence-of-A1 shortcut to determine the applicable system.

- **Work done abroad.** The payer does not withhold advances on pay for work done outside Poland where that pay is or will be taxed abroad, unless the employee asks (PIT Act art. 32(9)). On the annual return, treaty-exempt foreign income uses exemption with progression (art. 27(8)) and other foreign income uses the credit method (art. 27(9)). Residence tests and the return: [pl-income-tax](pl-income-tax.md).
- **Non-resident employees working in Poland.** Advances are computed the same way. The payer sends the PIT-11 to the tax office for foreign persons (art. 39(1), referring to art. 3(2a)).
- **Social security.** Within the EU, EEA and Switzerland, one country's social security applies at a time under Regulation (EC) No 883/2004 (art. 11-13). A posted worker or a person working in two or more states can stay in one system with an A1 certificate. Absence of an A1 alone does not establish which country\'s legislation applies; applicable legislation and any evidence must be resolved for the actual posting or multi-state facts.
- **Relocation relief.** A person who moves residence to Poland can claim the art. 21(1)(152) relief for four consecutive years, within the PLN 85,528 shared cap.
- **Recharges.** Salaries recharged between related companies are controlled transactions; see [pl-transfer-pricing](pl-transfer-pricing.md).

## Worked examples

**Arithmetic only; tax and net outcomes held.** All original 2026 facts and figures below are preserved. PIT eligibility, complete contribution coverage and the Health Act art. 83 hypothetical 2021 advance have not been established for these cases. Neither computed net pay nor employer cost is an authorised payroll result.

### Example 1: PLN 10,000 gross a month, small company employer

An employee of a Polish sp. z o.o. with 9 or fewer insured earns PLN 10,000 gross a month in 2026. One job, lives in the same town, filed PIT-2, aged 35, not in PPK, no benefits in kind. Annual pay is PLN 120,000, so the pension cap (PLN 282,600) is never reached.

**Employee social contributions.** Pension 9.76% = PLN 976.00. Disability 1.5% = PLN 150.00. Sickness 2.45% = PLN 245.00. Total PLN 1,371.00.

**Health.** Base PLN 10,000 − 1,371 = PLN 8,629. At 9%: PLN 776.61.

**PIT advance.** Income = 10,000 − 250 − 1,371 = PLN 8,379. 12% is PLN 1,005.48; less the PIT-2 reduction of PLN 300 gives PLN 705.48, rounded to PLN 705. Cumulative income for the year is 12 x 8,379 = PLN 100,548, under PLN 120,000, so all twelve months stay at 12%.

**Net pay.** 10,000 − 1,371 − 776.61 − 705 = PLN 7,147.39.

**Employer cost.** Pension 9.76% = PLN 976.00, disability 6.5% = PLN 650.00, accident 1.67% = PLN 167.00, FP and FS 2.45% = PLN 245.00, FGŚP 0.10% = PLN 10.00. Total PLN 2,048.00, so the full cost is PLN 12,048.00. The company pays ZUS (both shares plus health) by the 15th and the PIT advance by the 20th of the next month.

```oa-check
name: Employee PLN 10,000 gross, 2026, PIT-2 filed, small payer
inputs:
  gross: 10000
  kup: 250
  reduction: 300
steps:
  - ee_pension: round(pct(gross, 9.76), 2)
  - ee_disability: round(pct(gross, 1.5), 2)
  - ee_sickness: round(pct(gross, 2.45), 2)
  - ee_social: ee_pension + ee_disability + ee_sickness
  - health: round(pct(gross - ee_social, 9), 2)
  - income: round(gross - kup - ee_social, 0)
  - advance: round(pct(income, 12) - reduction, 0)
  - net: gross - ee_social - health - advance
  - er_pension: round(pct(gross, 9.76), 2)
  - er_disability: round(pct(gross, 6.5), 2)
  - er_accident: round(pct(gross, 1.67), 2)
  - er_fp_fs: round(pct(gross, 2.45), 2)
  - er_fgsp: round(pct(gross, 0.10), 2)
  - er_total: er_pension + er_disability + er_accident + er_fp_fs + er_fgsp
  - employer_cost: gross + er_total
  - annual_income: income * 12
expected:
  ee_social: 1371.00
  health: 776.61
  income: 8379
  advance: 705
  net: 7147.39
  er_total: 2048.00
  employer_cost: 12048.00
  annual_income: 100548
```

### Example 2: The month cumulative income crosses PLN 120,000

Same employer and facts, but pay is PLN 20,000 gross every month. Employee social contributions are 13.71% = PLN 2,742.00 a month. Annual pay is PLN 240,000, still under the PLN 282,600 cap, so contributions do not stop.

**Monthly income.** 20,000 − 250 − 2,742 = PLN 17,008. Cumulative after July: 7 x 17,008 = PLN 119,056. After August: PLN 136,064. So August is the crossing month (PIT Act art. 32(2)(2)).

**July advance (12%).** 17,008 x 12% = 2,040.96, less 300 = PLN 1,740.96, rounded to PLN 1,741.

**August advance (split).** The first 120,000 − 119,056 = PLN 944 at 12% is PLN 113.28. The other 17,008 − 944 = PLN 16,064 at 32% is PLN 5,140.48. Total 5,253.76, less 300 = PLN 4,953.76, rounded to PLN 4,954.

**From September (32%).** 17,008 x 32% = 5,442.56, less 300 = PLN 5,142.56, rounded to PLN 5,143. The PIT-2 reduction still applies in 32% months (art. 31b(1) covers all advances under art. 32).

**August net pay.** Health is (20,000 − 2,742) x 9% = PLN 1,553.22. Net is 20,000 − 2,742 − 1,553.22 − 4,954 = PLN 10,750.78, against PLN 13,963.78 in July. The difference is the higher advance only.

```oa-check
name: PLN 20,000 gross, crossing PLN 120,000 in August 2026
inputs:
  gross: 20000
  kup: 250
  reduction: 300
  threshold: 120000
steps:
  - ee_social: round(pct(gross, 13.71), 2)
  - income: round(gross - kup - ee_social, 0)
  - cum_july: income * 7
  - cum_aug: income * 8
  - at_12: threshold - cum_july
  - at_32: income - at_12
  - adv_july: round(pct(income, 12) - reduction, 0)
  - adv_aug: round(pct(at_12, 12) + pct(at_32, 32) - reduction, 0)
  - adv_sep: round(pct(income, 32) - reduction, 0)
  - health: round(pct(gross - ee_social, 9), 2)
  - net_july: gross - ee_social - health - adv_july
  - net_aug: gross - ee_social - health - adv_aug
expected:
  ee_social: 2742.00
  income: 17008
  cum_july: 119056
  cum_aug: 136064
  at_12: 944
  at_32: 16064
  adv_july: 1741
  adv_aug: 4954
  adv_sep: 5143
  health: 1553.22
  net_july: 13963.78
  net_aug: 10750.78
```

The advances are only prepayments. If the employee has other income or reliefs (joint filing, child relief), the PIT-37 return settles the year; see [pl-income-tax](pl-income-tax.md).

## Ask the client first

1. Is the employer a company or other legal person (ZUS due by the 15th) or an individual or partnership (by the 20th)? How many people did it insure for accident on average last year (apply the art. 28/33 counting and classification rules before using 1.67%)?
2. Has the employee filed PIT-2 with this employer, or with up to two others (1/24 or 1/36 split)?
3. Does the employee live outside the workplace town, and what are the statutory cost/creative-rights conditions? Do not infer author's-cost eligibility from a contract label.
4. Does the employee qualify for a relief: under 26, moved residence to Poland, four or more children, or past retirement age (60 women, 65 men) without drawing a pension?
5. Is the employee in PPK, at what declared rates, and does all-source monthly remuneration satisfy any reduced-payment condition?
6. Does any of the work happen abroad, or is the employee covered by another country's social security with an A1?

## Sources

| Source | URL | Read on |
|---|---|---|
| PIT Act, consolidated text Dz.U. 2026 poz. 592 (art. 21, 22, 27, 31a-32, 38, 39, 42g, 45ba) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000592 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf) | 2026-10-23 |
| PIT Act amendments after consolidation: Dz.U. 2026 poz. 779 and 846 (historical locator; current payroll effect unverified) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000846 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/846/text.pdf) | 2026-10-23 |
| ZUS Act, consolidated text Dz.U. 2026 poz. 199 (art. 16-19, 22-24, 47, 98) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000199 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/199/text.pdf) | 2026-10-23 |
| Cap on pension and disability base for 2026, M.P. 2025 poz. 1206 | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WMP20250001206 (text: https://api.sejm.gov.pl/eli/acts/MP/2025/1206/text.pdf) | 2026-10-23 |
| Accident Insurance Act, Dz.U. 2025 poz. 1644 (art. 28) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001644 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/1644/text.pdf) | 2026-10-23 |
| Regulation on accident insurance rates, Dz.U. 2025 poz. 1874 (annexes) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001874 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/1874/text.pdf) | 2026-10-23 |
| ZUS, contribution rates for 2026 (accident 1.67%) | https://www.zus.pl/baza-wiedzy/skladki-wskazniki-odsetki/skladki/wysokosc-skladek-na-ubezpieczenia-spoleczne | 2026-10-23 |
| Health Care Benefits Act, Dz.U. 2025 poz. 1461 (art. 79, 81, 85) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001461 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/1461/text.pdf) | 2026-10-23 |
| Budget Act 2026, Dz.U. 2026 poz. 62 (art. 24-27) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000062 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/62/text.pdf) | 2026-10-23 |
| Labour Market Act, Dz.U. 2025 poz. 620 (art. 259-263) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250000620 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/620/text.pdf) | 2026-10-23 |
| Employee Claims Act (FGŚP), Dz.U. 2026 poz. 186 (art. 9-9c, 29) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000186 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/186/text.pdf) | 2026-10-23 |
| Bridging Pensions Act, Dz.U. 2024 poz. 1696 (art. 35-36) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001696 (text: https://api.sejm.gov.pl/eli/acts/DU/2024/1696/text.pdf) | 2026-10-23 |
| PPK Act, Dz.U. 2026 poz. 192 (art. 26-28) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000192 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/192/text.pdf) | 2026-10-23 |
| Minimum wage 2026, Dz.U. 2025 poz. 1242 | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001242 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/1242/text.pdf) | 2026-10-23 |
| Tax Ordinance, Dz.U. 2026 poz. 622 (art. 30, 56, 63) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000622 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf) | 2026-10-23 |
| Minister of Finance interest notice M.P. 2026 poz. 269 (prints rates; claimed start/current applicability unverified) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WMP20260000269 (text: https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf) | 2026-10-23 |
| NBP base rates (historical locator; 4.25% and 5 March/current applicability unverified) | https://static.nbp.pl/dane/stopy/stopy_procentowe.xml | 2026-10-23 |
| Solidarity Fund Act, Dz.U. 2024 poz. 1848 (art. 4) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001848 (text: https://api.sejm.gov.pl/eli/acts/DU/2024/1848/text.pdf) | 2026-10-23 |
| Fiscal Penal Code, Dz.U. 2025 poz. 633 (art. 77-78) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250000633 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/633/text.pdf) | 2026-10-23 |
| Regulation (EC) No 883/2004 on social security coordination | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32004R0883 | 2026-10-23 |
| Read for PIT scale, second band, Tax-free amount (effect of the PLN 3,600 reduction), Monthly advance rate, Monthly reduction with PIT-2 statement: official text of Dz.U. 2026 poz. 592 (Sejm ELI) | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf | 2026-11-14 |

Not yet confirmed: current PIT employer scope, scale, costs, reliefs, statements, deadlines, electronic forms, PPK income timing and health deductibility; full contribution coverage, wage-component exclusions and current amendment chains; FEP rate/base/coverage (source unreadable); PPK remuneration and enrolment conditions; current interest effective dates/rates; full cross-border/treaty/A1 treatment; actual calendar rollovers and all legal example outcomes, including the 31 December 2021-law health cap. The 2027 minimum wage remains outside this 2026 Guide. These are non-usable holds, not cleared findings.

Selected new reads on 1 December 2026: ZUS arts. 16–20, 22–24 and 47; Budget arts. 24–27; full wage Decree1242 and cap notice1206; Accident Act arts. 28–31/33 and Regulation1874 rounding/activity table; Labour Market Act arts. 259–265; Solidarity Fund arts. 4–5; FGŚP arts. 9–10/28–29; PPK arts. 26–28; Health Act arts. 79/81/83/85. Matching completed companion quotes were reused for Tax Ordinance arts. 56/56c–d/63, KKS arts. 77–78/80, Health employee provisions and ZUS art. 98. Historical source rows are not fresh whole-law verification.

Not yet confirmed: original unverified rate rows, retained as non-usable historical content:

- PIT scale, first band: **Unverified; not usable:** 12% up to PLN 120,000, minus the tax-reducing amount PLN 3,600 (original year 2026). Source locator: PIT Act art. 27(1), https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000592 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf)  Not read for this current claim; gap recorded 2026-12-01.
- PIT scale, second band: **Unverified; not usable:** PLN 10,800 + 32% of the excess over PLN 120,000 (original year 2026). Source locator: PIT Act art. 27(1); https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf  Not read for this current claim; gap recorded 2026-12-01.
- Tax-free amount (effect of the PLN 3,600 reduction): **Unverified; not usable:** PLN 30,000 a year (3,600 / 12%) (original year 2026). Source locator: PIT Act art. 27(1); https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf  Not read for this current claim; gap recorded 2026-12-01.
- Monthly advance rate: **Unverified; not usable:** 12% until cumulative income from this payer exceeds PLN 120,000; split in the crossing month; 32% after (original year 2026). Source locator: PIT Act art. 32(2); https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf  Not read for this current claim; gap recorded 2026-12-01.
- Monthly reduction with PIT-2 statement: **Unverified; not usable:** 1/12 of PLN 3,600 = PLN 300 (or 1/24 or 1/36 if split across up to three payers) (original year 2026). Source locator: PIT Act art. 31b(1)-(3); https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf  Not read for this current claim; gap recorded 2026-12-01.
- Standard employee costs (KUP), one job: **Unverified; not usable:** PLN 250 a month, max PLN 3,000 a year (original year 2026). Source locator: PIT Act art. 22(2)(1); https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf  Not read for this current claim; gap recorded 2026-12-01.
- Standard costs, commuter from another town: **Unverified; not usable:** PLN 300 a month, max PLN 3,600 a year (original year 2026). Source locator: PIT Act art. 22(2)(3); https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf  Not read for this current claim; gap recorded 2026-12-01.
- Standard costs, several jobs: **Unverified; not usable:** max PLN 4,500 a year (PLN 5,400 for commuters) (original year 2026). Source locator: PIT Act art. 22(2)(2) and (4); https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf  Not read for this current claim; gap recorded 2026-12-01.
- Author's costs (creative work): **Unverified; not usable:** 50% of revenue after employee social contributions; with exempt revenue, capped at PLN 120,000 a year in total (original year 2026). Source locator: PIT Act art. 22(9)(3), 22(9a), 22(9aa); https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf  Not read for this current claim; gap recorded 2026-12-01.
- Reliefs: under 26, relocation to Poland, parents of 4+ children, working seniors: **Unverified; not usable:** exempt revenue, PLN 85,528 a year in total for all four (original year 2026). Source locator: PIT Act art. 21(1)(148), (152)-(154), 21(44); https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf  Not read for this current claim; gap recorded 2026-12-01.
- Bridging Pension Fund (FEP): **Unverified; not usable:** 1.5%, employer, only for work in special conditions or of a special nature; base is the pension base under ZUS Act art. 18 and 21, with no reference to the art. 19 cap (original year 2026). Source locator: Bridging Pensions Act art. 35-36, https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001696 (text: https://api.sejm.gov.pl/eli/acts/DU/2024/1696/text.pdf)  Not read for this current claim; gap recorded 2026-12-01.
