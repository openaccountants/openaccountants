---
name: italy-payroll
description: "Italian payroll for employees, tax year 2026: employer IRPEF withholding and conguaglio, 2026 bands (23%, 33%, 43%), employment detrazione, cuneo fiscale, regional and municipal surcharge conditions, contribution-base boundaries, TFR accrual/revaluation, meal vouchers, payslip duties, supported 2026 penalties and leave rules. Special substitute taxes, temporary fringe-benefit eligibility, car valuation, generic employee INPS rates, F24 codes and future filing procedures are not determined here. Trigger on: busta paga, cedolino, ritenute IRPEF dipendenti, conguaglio, CU, 770, F24 1001, TFR, tredicesima, fringe benefit. See: it-employer-contributions, it-irpef-employees, it-income-tax, it-inps-contributions, it-impatriati, it-cross-border."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/italy-payroll"
  jurisdiction: "IT"
  tax_year: "2026"
  last_updated: "2026-12-03"
---

# Italian payroll for employees: IRPEF withholding, INPS, TFR, CU and F24 (2026)

> **General reference only.** This skill is general tax reference material for AI-assisted work. No accountant has reviewed it. Do not run a payroll, file or pay on it without review by a qualified Italian professional (consulente del lavoro or commercialista).

How an Italian employer runs payroll for its employees in tax year 2026 (the calendar year). The employer is the sostituto d'imposta: it withholds IRPEF, the regional and municipal surcharges and the employee's INPS share from pay, pays them by F24 and reports them through the CU and 770. The authority for tax is the Agenzia delle Entrate; for contributions, INPS. The original source dates below are retained; targeted completed quotations were reused or read on 1 December 2026.

**Scope boundary.** Use the supported 2026 IRPEF rules only with the actual employee facts and contribution inputs. This Guide supplies no special substitute-tax entitlement, temporary fringe-benefit eligibility, company-car valuation, generic employee contribution rate, F24 code selection or 2027 filing/payment/penalty method. Those outcomes are withdrawn. Both original examples remain arithmetic working papers, explicitly non-usable as completed payroll results; their assumed rates and exemptions are not established by passing calculations.

This skill does not repeat its siblings:

- employer INPS rates by sector and size, INAIL, the Fondo di Tesoreria, hiring reliefs, cost of an employee: `it-employer-contributions`;
- the employee's own return, family detrazioni, the trattamento integrativo in full, the 19% detrazioni: `it-irpef-employees`;
- self-employed IRPEF and the 20% withholding on fees in depth: `it-income-tax`; gestione separata: `it-inps-contributions`;
- inbound workers: `it-impatriati`; residence and treaties: `it-cross-border`.

## Who this applies to

- **Employers that pay employment income.** Companies, partnerships, sole traders, professionals and condominiums that pay employment income must withhold IRPEF on account when they pay (D.P.R. 600/1973 art. 23(1)).
- **Employees.** Employment income comes from work done for and under the direction of another, at any grade, including home workers treated as employees (TUIR art. 49(1)). Pay is everything received in the year in connection with the job, including pay for the year paid by 12 January of the next year (TUIR art. 51(1)).
- **The cuneo fiscale** goes to employees under TUIR art. 49, not to pensioners (L. 207/2024 art. 1 commi 4 and 6).
- **Out of scope:** dirigenti, apprentices in detail, agricultural, domestic, entertainment, construction and public-sector workers (special INPS schemes, see `it-employer-contributions`); termination packages, TFR advances and settlements; any payslip that will actually be paid without professional sign-off.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| IRPEF band 1, taxable income up to EUR 28,000 | 23% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art11!vig=2026-11-27 |
| IRPEF band 2, above EUR 28,000 through 50,000 (35% in 2024 and 2025) | 33% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art11!vig=2026-11-27 |
| IRPEF band 3, above EUR 50,000 | 43% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art11!vig=2026-11-27 |
| Gross tax on the first EUR 50,000 (was 14,140), computed from the bands | EUR 13,700 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art11!vig=2026-11-27 |
| Employment detrazione, total income up to EUR 15,000 (at least 690; 1,380 for fixed-term contracts) | EUR 1,955 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art13!vig= |
| Employment detrazione, above EUR 15,000 through 28,000 | EUR 1,910 + 1,190 x (28,000 - total income) / 13,000 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art13!vig= |
| Employment detrazione, above EUR 28,000 through 50,000; nil above 50,000 | EUR 1,910 x (50,000 - total income) / 22,000 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art13!vig= |
| Extra employment detrazione, total income above EUR 25,000 and not above 35,000 | EUR 65 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art13!vig= |
| Cuneo fiscale tax-free sum, total income up to EUR 20,000: share of employment income up to 8,500 / up to 15,000 / above 15,000 | 7.1% / 5.3% / 4.8% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2024-12-30;207~art1!vig= |
| Cuneo fiscale extra detrazione, total income above EUR 20,000 and up to 32,000 | EUR 1,000 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2024-12-30;207~art1!vig= |
| Same, total income above EUR 32,000 and up to 40,000; nil above 40,000 | EUR 1,000 x (40,000 - total income) / 8,000 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2024-12-30;207~art1!vig= |
| Cuneo wrongly granted: recovered in ten equal instalments if above | EUR 60 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2024-12-30;207~art1!vig= |
| Trattamento integrativo, total income up to EUR 15,000 (up to 28,000 under conditions) | EUR 1,200 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2020-02-05;3~art1!vig= |
| Addizionale regionale, base rate (regions may add up to 2.1 points) | 1.23% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2011-05-06;68~art6!vig=2026-12-01 |
| Addizionale comunale: maximum total variation of the rate; acconto as share of the prior-year surcharge | 0.8 points; 30% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1998-09-28;360~art1!vig=2026-12-01 |
| Extra employee contribution on pay above the first pension band of EUR 56,224 a year (EUR 4,685 a month) | 1% | 2026 | https://www.inps.it/content/dam/inps-site/it/scorporati/circolari-e-messaggi/2026/01/Circolare_15151/Allegati/16546_Circolare-numero-6-del-30-01-2026.pdf |
| Massimale, workers first insured from 1 January 1996 | EUR 122,295 | 2026 | https://www.inps.it/content/dam/inps-site/it/scorporati/circolari-e-messaggi/2026/01/Circolare_15151/Allegati/16546_Circolare-numero-6-del-30-01-2026.pdf |
| Minimum daily pay for contributions, subject to statutory exceptions (part-time on a 40-hour week: EUR 8.72 an hour) | EUR 58.13 | 2026 | https://www.inps.it/content/dam/inps-site/it/scorporati/circolari-e-messaggi/2026/01/Circolare_15151/Allegati/16546_Circolare-numero-6-del-30-01-2026.pdf |
| TFR accrual: yearly pay divided by 13.5 | 7.41% (computed: 1 / 13.5) | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2120!vig=2026-12-01 |
| Contribution deducted from the TFR accrual (computed: 0.30 + 0.20; net accrual about 6.91%) | 0.50% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1982-05-29;297~art3!vig=2026-12-01 |
| TFR revaluation each 31 December: fixed part, plus 75% of the ISTAT price rise since December | 1.5% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2120!vig=2026-12-01 |
| Substitute tax on the TFR revaluation (acconto: 90% of the prior year's revaluation) | 17% | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2000-02-18;47~art11!vig=2026-12-01 |
| Standing TUIR fringe-benefit provision; not proof of the applicable temporary threshold | EUR 258.23 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art51!vig=2026-12-01 |
| Meal vouchers exempt per day: paper / electronic (electronic was EUR 8) | EUR 4 / EUR 10 | 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art51!vig=2026-12-01 |
| Legal interest rate for ravvedimento | 1.60% | 2026 | https://www.gazzettaufficiale.it/atto/vediMenuHTML?atto.codiceRedazionale=25A06705&atto.dataPubblicazioneGazzetta=2025-12-13&tipoSerie=serie_generale&tipoVigenza=originario |

## The taxable base

**Employment detrazione.** The article 13(1) amounts above are related to the working period in the year and use total income net of the main home and its appurtenances. Its positive ratios are truncated to four decimal places. Its population is article 49 employment other than pensions and the specific assimilated classes listed in article 13(1); do not apply it to every assimilated receipt.

**Monthly withholding (D.P.R. 600/1973 art. 23(2)).**
- Each pay period the employer applies the IRPEF bands scaled to the pay period, less the art. 12 and 13 detrazioni scaled to the same period. Family detrazioni (art. 12) apply only if the employee declares the right and gives the codici fiscali.
- **Tredicesima and other extra months** are taxed on their own, with the yearly bands scaled to one month (art. 23(2)(b)). They then enter the conguaglio.
- **Arrears from earlier years** are taxed separately, using as total income the employment pay from this employer in the two prior years (art. 23(2)(c)). This does not select an F24 code.
- **TFR settlement boundary.** The accrual and revaluation method below is not a termination-tax calculation. No settlement withholding formula, final tax or code selection is provided here.

**What is taxed.**
- Taxable pay is gross pay less the employee's compulsory social contributions (TUIR art. 51(2)(a)) and less exempt items.
- **Tredicesima.** One extra month's pay, usually in December, set by the CCNL, not by statute. **Quattordicesima.** Only where the CCNL gives it, usually June or July. Both carry IRPEF and INPS.
- **Temporary fringe-benefit boundary.** No applicable temporary threshold, utility/rent/mortgage reimbursement exemption, dependent-child declaration or union procedure is determined here. Establish the full applicable temporary regime before excluding a benefit or reimbursement from taxable pay.
- TUIR art. 51(3) contains a standing EUR 258.23 threshold and whole-value taxation above that threshold. This does not establish which temporary threshold applies in 2026 or its conditions; do not use the standing amount or the original example's assumed threshold as a current exemption determination.
- **Contribution base.** L. 153/1969 art. 12 uses TUIR employment-income definitions with its own exclusions and timing rules; the bases are not identical in every case. The original fringe-benefit INPS treatment and both case assumptions remain conditional on establishing the applicable temporary exemption and the employee's contribution scheme. Exclusion of qualifying employer pension/welfare contributions from the ordinary base can still leave a separate 10% solidarity charge under art. 12(4)(f).
- **Meal vouchers** are exempt up to EUR 4 a day on paper and EUR 10 electronic (art. 51(2)(c)).
- **Company-car boundary.** No taxable car-benefit formula is supplied. The actual assignment and vehicle dates, applicable legacy regime, employee payments, accessories/fittings and relevant ACI table must be established before a valuation can be used.
- **Also outside pay, subject to the statutory conditions:** qualifying health-fund contributions up to one combined EUR 3,615.20 ceiling, counting employer/employee amounts and art. 10(1)(e-ter) payments. The fund must meet the contractual/regulatory, registration, mutuality and solidarity conditions in art. 51(2)(a). Welfare and education exclusions require the actual services/beneficiaries and generality-or-category conditions in art. 51(2)(f) and (f-bis); they do not exempt any cash payment labelled welfare.

**The cuneo fiscale (L. 207/2024 art. 1 commi 4 to 9).**
- **Total income up to EUR 20,000:** a tax-free sum, a share of employment income (7.1%, 5.3% or 4.8%). It is not income. Annualise employment income only to select the percentage, then apply that percentage to actual employment income (commi 4–5). The employer pays it in the payslip and recovers it by F24 offset (comma 8). This does not select a payment code.
- **Total income above EUR 20,000 and up to 40,000:** an extra detrazione from gross tax, pro rata to the period worked.
- The employer grants both automatically and checks them at the conguaglio. If a sum turns out not due, it recovers it; above EUR 60, in ten equal instalments (comma 7).
- Total income includes exempt impatriati income and excludes the main home (comma 9).

**Special payroll measures: no entitlement method supplied.** Pay-rise relief, night/holiday/rest-day/shift supplements, productivity bonuses/profit shares and tourism/food-service relief remain topics requiring their complete applicable legal conditions. No special rate, cap, income test, election/waiver, request or offset outcome is determined here. Use neither the former summaries nor their historical figures to reduce withholding.

**Trattamento integrativo (D.L. 3/2020 art. 1).** Up to EUR 1,200, proportionate to the working period, not income, for the article's specified employment/assimilated classes when total income is up to EUR 15,000 and gross tax on those qualifying receipts exceeds the article 13(1) detrazione less EUR 75, with that EUR 75 also proportionate to the working period. Between EUR 15,000 and 28,000 only the precisely listed family/employment and qualifying historic borrowing/medical/building instalment credits enter the test; any excess over gross tax is capped at EUR 1,200. The employer grants it automatically, checks it at conguaglio and recovers an excess above EUR 60 in eight equal instalments. This is separate from the cuneo's ten-instalment recovery. Full rules: `it-irpef-employees`.

**Surcharges.**
- The 1.23% regional base and ordinary-region power to increase it by up to 2.1 points are not a universal maximum: statutory health-deficit mechanisms and special-region rules remain. Municipal 0.8 points is the ordinary statutory variation limit. Both surcharges require the applicable local law/resolution and income/IRPEF conditions; do not insert a national default rate.
- **Regional.** Fixed at the conguaglio. Withheld in up to eleven instalments from the next pay period, ending no later than the pay whose withholding is paid in December. On leaving, all at once (D.Lgs. 446/1997 art. 50(4)).
- **Municipal.** The acconto (30% of the prior year's surcharge) is withheld in up to nine monthly instalments from March. The balance is fixed at the conguaglio and withheld like the regional one (D.Lgs. 360/1998 art. 1(5)).
- Use the employee's fiscal domicile on 1 January of the relevant year. Municipal advance uses 30% of the prior year's taxable-base calculation with the prior-year rate and exemption threshold. A local exemption threshold is not automatically an allowance deducted from every income. No actual regional/municipal rate or 2027 advance is selected here. The competent resolution and actual employee domicile/income are required inputs, not a national default.

**The conguaglio (art. 23(3)-(4)).** By 28 February of the next year, or when the job ends, the employer recomputes the year's tax on all pay and settles the difference. It also counts the detrazioni for oneri it withheld for. The employee can ask it to include pay from earlier jobs in the year by handing over that CU by 12 January.

**Employee INPS.**
- The employer withholds the employee share each pay period and pays both shares.
- This Guide selects no generic employee FPLD rate, FIS rounding or CIGS charge. Establish the actual contribution scheme, sector, employer class and applicable employee share; see `it-employer-contributions`. The examples retain 9.19% only as their original arithmetic assumption, not a current population rule.
- One more point is due above the monthly EUR 4,685 band only where the employee's pension scheme charges the employee less than 10% (annual band EUR 56,224; INPS Circolare 6/2026 para. 5).
- Respect the contractual and statutory minimum, EUR 58.13 daily in 2026, with the circular's exceptions, including qualifying employer supplements to mutual-insurance benefits below that floor (paras. 1 and 4).
- The EUR 122,295 pension cap applies to first insurance after 1995 and contributory-pension optants. It also caps the extra 1%; minor contributions continue on excess pay (para. 6).

**TFR (Civil Code art. 2120; L. 297/1982 art. 3).**
- Each year the employer sets aside TFR-base pay divided by 13.5. It deducts the additional pension contribution of 0.50% where due, distinct from the guarantee-fund contribution. Net accrual is about 6.91% when the two bases coincide, as assumed in the examples.
- On 31 December the prior accumulated fund, excluding the current year's accrual, is revalued at 1.5% plus 75% of the ISTAT price rise. The employer charges the 17% substitute tax to the fund. The advance uses 90% of prior-year revaluation, or the statute's current-year forecast alternative, at the applicable tax rate (D.Lgs. 47/2000 art. 11(3)–(4)).
- Where the TFR goes (employer, pension fund, or the INPS Fondo di Tesoreria) and the 2026 headcount rule are in `it-employer-contributions`.

**Leave pay and working time, as set by law.**
- Annual paid leave is at least four weeks: ordinarily two in the year (consecutive if requested) and the other two within the following 18 months, subject to the article's collective/category exceptions. The four-week minimum cannot be paid out except on termination (D.Lgs. 66/2003 art. 10).
- Maternity leave ordinarily covers two months before and three after birth, with the late/premature-birth and flexibility rules in art. 16. The five-month all-after-birth option requires the specified medical certifications. The statutory allowance is 80%; maternity leave counts for service, tredicesima and leave (D.Lgs. 151/2001 arts. 16 and 22).
- Compulsory paternity leave is ten working days (twenty for multiple births), not fractions of hours, within two months before and five months after birth, paid at 100%. Notify the employer in writing at least five days ahead where possible in relation to birth; the article also covers adoption/fostering and perinatal death. Apply art. 27-bis as interpreted by Constitutional Court judgment 115/2025 for the registered intended parent in a two-mother family (arts. 27-bis and 29).
- Parental leave under art. 34 ordinarily provides three non-transferable months per working parent at 30%, plus three shared months; a sole parent can have nine months. The enhanced allowance of up to three shared months at 80% before age six is subject to the maternity/paternity end-date transitions in notes 48, 49 and 51; it is not automatic for every older child. The age-14 rule and further income-tested periods do not create an unlimited 30% entitlement. Verify the article 32 leave entitlement and the child's/parents' actual leave history before paying.
- The statutory normal week is 40 hours, with collective agreements able to set a shorter contractual duration/averaging rule (D.Lgs. 66/2003 art. 3). Average working time including overtime is at most 48 hours over four months; collective agreements may extend the reference period to six months, or twelve for the specified objective, technical or organisational reasons (art. 4). Without collective regulation, overtime ordinarily requires agreement and a 250-hour annual limit, with the statutory exceptional situations in art. 5. Use the actual CCNL for supplements and compensatory rest.
- **Contract and minimum-pay boundary.** Obtain the actual applicable legal/CCNL minimum, extra-month entitlement, overtime, night-pay and paid-holiday rules before calculating contractual pay. This Guide supplies no universal minimum wage or one-twelfth accrual entitlement.

## Deadlines and filing

**Filing and code boundaries.** The quoted 2026 law supplies the ordinary F24 nominal 16th-of-following-month rule, with the statutory Saturday/holiday adjustment, and UniEmens following-month-end rule. This is not a determination of the governing rules for a payment or filing in 2027. Obtain the actual applicable calendar, form and procedure before filing or paying.

CU delivery/transmission, professional-fee/agent CU, Modello 770 and the employee's 730 remain separate obligations to establish for the actual return year. No 2027 date or approved-form workflow is supplied here. The conguaglio rule above does not by itself establish the later filing/payment regime.

No F24 code is selected here for ordinary pay, arrears, TFR/termination, professional fees, regional/municipal surcharges or cuneo offset. Nor does this Guide determine a professional fee's withholding rate or final-versus-on-account treatment. Use the actual current code/rate authority and payment record. Employer INPS and INAIL procedures are routed to `it-employer-contributions`.

**The payslip (busta paga).** Law 4/1953 art. 1 requires delivery with payment to employees other than dirigenti, identifying the employee and grade, pay period, family allowances and other remuneration elements, deductions separately, and the applicable CCNL's unique code; the employer or representative signs, initials or stamps it. In addition, reconcile hours/overtime, gross and net pay, INPS/IRPEF/surcharges, credits/cuneo, TFR and leave/permits against the payroll records. This reconciliation checklist does not assert that every item is separately mandated by that one article. No electronic-delivery method or compliance conclusion is supplied here.

**Bank-statement reconciliation hints.** Credits may be labelled STIPENDIO, EMOLUMENTI, BUSTA PAGA (net pay); TREDICESIMA or 13A MENSILITA; QUATTORDICESIMA; TFR or LIQUIDAZIONE; INDENNITA MALATTIA or MATERNITA INPS; RIMBORSO 730. Employer debits may say F24 IRPEF or RITENUTE; F24 INPS; INAIL PREMIO; FONDO TESORERIA INPS; FONDO PENSIONE. Descriptions alone do not prove the amount's tax treatment or that a filing/payment was correct.

**Accounting boundary.** No definitive posting template or accounting-framework classification for payroll costs, withholding debts or retained TFR is supplied here. Determine those classifications under the applicable framework before posting. Reconcile CU data with the employee's return and UniEmens with F24/CU records; reconciliation alone does not establish accounting or tax treatment.

## Penalties and interest

These are the supported 2026 statutory regime summaries; their application to a 2027 filing/payment breach remains under the procedure hold. Do not select a penalty solely from the pay year.

- **Withholding not paid on time:** 25% of the amount. Paid within 90 days, half (12.5%). Paid within 15 days, 1/15 of the halved rate for each day late (D.Lgs. 471/1997 art. 13(1)).
- **Withholding not made:** 20% of the amount not withheld (art. 14(1)).
- **770 not filed:** 120% of the withholding not paid, at least EUR 250. If all withholding was paid, EUR 250 to 2,000. Plus EUR 50 for each payee left out (art. 2(1) and (4)).
- **770 filed more than 90 days late:** within the article 43 assessment period and before formal knowledge of access, inspections, checks or any administrative assessment activity, the art. 13(1) penalty is tripled on unpaid withholding; if none is due, the statutory fixed penalty applies (art. 2(1-bis)).
- **Pay understated in the 770:** ordinarily 70% of unpaid withholding attributable to the difference, at least EUR 250. Article 2 also specifies fraud increases, a one-third reduction only below both the 3% and EUR 30,000 tests, and a distinct qualifying corrective-return rule; the base rate is not every outcome.
- **CU missing, late or wrong:** EUR 100 per certificate, up to EUR 50,000 per employer. For an incorrect transmission, the five-day correction window runs from the statutory deadline, not from any later erroneous filing. Correct transmission within the applicable 60-day window reduces the penalty to a third, capped at EUR 20,000 (D.P.R. 322/1998 art. 4(6-quinquies)).
- **Ravvedimento:** the ordinary penalty reductions are 1/10 within 30 days, 1/9 within 90 days and 1/8 by the relevant return deadline (or a year where no periodic return is required), followed by the statute's later bands. For Agenzia taxes, an inspection is not by itself a blanket bar; notified assessment/liquidation and the specified statutory communications do bar relief. Settle tax, reduced penalty and daily legal interest together; 1.60% is the verified 2026 rate (D.Lgs. 472/1997 art. 13).
- **Employee INPS withheld and not paid:** see `it-employer-contributions`.

## Cross-border points

**Cross-border boundary.** This Guide does not decide non-resident employment source/treaty treatment or a professional fee's withholding rate, finality or code. Establish those outcomes separately using `it-cross-border` and `it-income-tax`; do not treat an Italian employer or work location alone as the full treaty test.

- **Residents working abroad.** TUIR art. 51(8-bis) concerns employment performed abroad continuously and as the exclusive object of the employment relationship, with a stay exceeding 183 days in twelve months; it uses the annually decreed conventional remuneration. Its first sentence does not apply to maritime employment aboard ships. The relevant employer withholding obligation is in D.P.R. 600/1973 art. 23(1-bis). This Guide does not supply the annual decree amount or establish the actual employee's eligibility.
- **Impatriati.** The specified exempt inbound-worker income still counts in total income for the cuneo fiscale (L. 207/2024 comma 9). Regime rules: `it-impatriati`.
- **Social security.** Which country's contributions apply, A1 certificates and postings: `it-employer-contributions`. No coverage result is inferred here.

## Worked examples

**Arithmetic only, not usable payroll results.** Both original 2026 worksheets preserve all financial inputs, calculations and expected values. The assumed 9.19% employee contribution rate, temporary benefit exemption and applicable contribution treatment are not established by these examples. No withholding, net-pay, credit or contribution result below may be used for payroll until those legal inputs and the actual employee facts are independently established.

### Example 1: Office employee, gross EUR 32,000, small industrial firm (2026)

An impiegato at an industrial firm with 10 staff works the whole of 2026 for gross pay of EUR 32,000. The original scenario assumes no CIGS or FIS employee share and uses 9.19% solely for arithmetic; ten staff and the job description do not establish that rate. No other income, no family detrazioni.

Employee INPS: 9.19% of 32,000 = EUR 2,940.80. Taxable pay and total income: EUR 29,059.20. Gross tax: 23% of 28,000 = 6,440, plus 33% of 1,059.20 = 349.54, total EUR 6,789.54. Employment detrazione: (50,000 - 29,059.20) / 22,000 = 0.951854, kept to four decimals as 0.9518, times 1,910 = EUR 1,817.94. Total income is between 25,000 and 35,000, so add EUR 65. Total income is between 20,000 and 32,000, so the cuneo extra detrazione is EUR 1,000. Net IRPEF at the conguaglio: 6,789.54 - 1,817.94 - 65 - 1,000 = EUR 3,906.60, before the surcharges. TFR set aside: 32,000 / 13.5 = 2,370.37, less 0.50% of 32,000 = 160, so EUR 2,210.37.

```oa-check
name: Employee EUR 32,000 gross, industrial firm up to 15 staff, IRPEF and TFR (2026)
inputs:
  gross: 32000
steps:
  - inps_ee: round(gross * 0.0919, 2)
  - taxable: gross - inps_ee
  - band_23: min(taxable, 28000) * 0.23
  - band_33: (min(taxable, 50000) - 28000) * 0.33
  - gross_tax: round(band_23 + band_33, 2)
  - ratio: floor((50000 - taxable) / 22000 * 10000) / 10000
  - detrazione: round(1910 * ratio, 2)
  - extra_65: 65
  - cuneo_detrazione: 1000
  - net_irpef: gross_tax - detrazione - extra_65 - cuneo_detrazione
  - tfr_gross: round(gross / 13.5, 2)
  - tfr_net: tfr_gross - gross * 0.005
expected:
  inps_ee: 2940.80
  taxable: 29059.20
  gross_tax: 6789.54
  ratio: 0.9518
  detrazione: 1817.94
  net_irpef: 3906.60
  tfr_gross: 2370.37
  tfr_net: 2210.37
```

### Example 2: Low earner with a child, cuneo tax-free sum and the fringe-benefit cliff (2026)

Same kind of firm. An employee earns gross pay of EUR 17,000 for the whole year and has one dependent child. The employer refunds EUR 1,800 of home electricity and gas bills. The employee has declared the child's codice fiscale. The original worksheet assumes an EUR 2,000 threshold and treats the refund as outside income; those are unverified legal assumptions, not an exemption conclusion.

Employee INPS under the assumed 9.19%: EUR 1,562.30. Taxable pay and total income: EUR 15,437.70. Total income is up to EUR 20,000, so the conditional worksheet uses the cuneo tax-free sum. Employment income is above 15,000, so the share is 4.8%: EUR 741.01. Gross tax: 23% = EUR 3,550.67. Employment detrazione: (28,000 - 15,437.70) / 13,000 = 0.966331, kept as 0.9663, times 1,190 = 1,149.90, plus 1,910 = EUR 3,059.90. The resulting EUR 490.77 IRPEF and EUR 15,687.94 cash (17,000 - 1,562.30 - 490.77 + 741.01), plus the EUR 1,800 refund, are before any additional eligible credits or trattamento integrativo. Income above EUR 15,000 and employment detrazione below gross tax do not alone exclude that supplement: its EUR 15,000–28,000 test includes specified other credits. The original child facts do not establish age-dependent family-credit eligibility or allocation. Keep the final tax, supplement and cash outcome non-usable until those facts and the temporary fringe exemption are settled. 

The edge-case arithmetic assumes that, at EUR 2,100 of refunds, all EUR 2,100 rather than the EUR 100 excess enters both tax and contribution bases. This is a preserved worksheet assumption, not proof of the applicable temporary threshold or contribution exclusion. Under that assumption, employee INPS becomes 9.19% of 19,100 = EUR 1,755.29. Taxable income becomes 19,100 - 1,755.29 = EUR 17,344.71. The tax-free sum rises to 4.8% of it, EUR 832.55. Gross tax becomes EUR 3,989.28. The detrazione ratio is (28,000 - 17,344.71) / 13,000 = 0.819637, kept as 0.8196, so the detrazione falls to 1,910 + 975.32 = EUR 2,885.32, and net IRPEF rises to EUR 1,103.96.

```oa-check
name: Employee EUR 17,000 gross, cuneo tax-free sum, fringe benefit within and over EUR 2,000 (2026)
inputs:
  gross: 17000
  fringe_over: 2100
steps:
  - inps_ee: round(gross * 0.0919, 2)
  - taxable: gross - inps_ee
  - cuneo_sum: round(taxable * 0.048, 2)
  - gross_tax: round(taxable * 0.23, 2)
  - ratio: floor((28000 - taxable) / 13000 * 10000) / 10000
  - detrazione: 1910 + round(1190 * ratio, 2)
  - net_irpef: gross_tax - detrazione
  - net_cash: gross - inps_ee - net_irpef + cuneo_sum
  - inps_ee_over: round((gross + fringe_over) * 0.0919, 2)
  - taxable_over: gross + fringe_over - inps_ee_over
  - cuneo_sum_over: round(taxable_over * 0.048, 2)
  - gross_tax_over: round(taxable_over * 0.23, 2)
  - ratio_over: floor((28000 - taxable_over) / 13000 * 10000) / 10000
  - detrazione_over: 1910 + round(1190 * ratio_over, 2)
  - net_irpef_over: gross_tax_over - detrazione_over
expected:
  inps_ee: 1562.30
  taxable: 15437.70
  cuneo_sum: 741.01
  gross_tax: 3550.67
  ratio: 0.9663
  detrazione: 3059.90
  net_irpef: 490.77
  net_cash: 15687.94
  inps_ee_over: 1755.29
  taxable_over: 17344.71
  cuneo_sum_over: 832.55
  gross_tax_over: 3989.28
  ratio_over: 0.8196
  detrazione_over: 2885.32
  net_irpef_over: 1103.96
```

## Ask the client first

- Which CCNL applies, and what grade and contract does the employee have (permanent, fixed-term, part-time, apprentice)? This sets pay, extra months, the detrazione floor and the INPS class.
- How many staff does the firm have, and in which sector? This sets the employee's extra INPS share and where the TFR goes.
- When was the employee first insured with INPS: before 1996, or from 1996 (massimale)?
- What were the employee's 2025 employment income and other 2026 income? Keep those original scenario questions, but establish the actual income tests for any separately verified relief; this Guide supplies no special substitute-tax entitlement.
- Where is the employee's tax domicile, and do they have dependent children? These facts do not by themselves establish a local rate or temporary fringe-benefit exemption.
- Did the employee work for another employer earlier in 2026, and do they want that pay in the conguaglio?

## Sources

The dates below identify the completed selected quotations used here, not a reading of every provision of each instrument. Earlier recorded October dates remain historical; these entries distinguish the full selected clauses read or reused on 1 December. No new official-source read was made on 3 December.

| Source and actual retained scope | URL | Read on |
|---|---|---|
| TUIR art. 11, quoted 2026 bands | https://www.normattiva.it/uri-res/N2Ls?urn:nir:presidente.repubblica:decreto:1986-12-22;917~art11!vig=2026-11-27 | 2026-11-27 |
| TUIR art. 13, full operative credit and notes | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art13!vig= | 2026-12-01 |
| DPR600 art. 23, employer withholding and conguaglio | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1973-09-29;600~art23!vig=2026-12-01 | 2026-12-01 |
| TUIR art. 49, employment definition | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art49!vig=2026-12-01 | 2026-12-01 |
| TUIR art. 51, selected base/meal/health/welfare/foreign-work provisions; no temporary-fringe or car outcome | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1986-12-22;917~art51!vig=2026-12-01 | 2026-12-01 |
| Law207/2024 art. 1, selected cuneo clauses only; not commi390/391 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2024-12-30;207~art1!vig= | 2026-12-01 |
| DL3/2020 art. 1, full operative supplement and notes | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2020-02-05;3~art1!vig= | 2026-12-01 |
| DL314/1997 art. 6, contribution-base provisions | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1969-04-30;153~art12!vig=2026-12-01 | 2026-12-01 |
| DL68/2011 art. 6, regional surcharge conditions | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2011-05-06;68~art6!vig=2026-12-01 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-15;446~art50!vig=2026-12-01 | 2026-12-01 |
| DL360/1998 art. 1, municipal provisions including full paragraph5 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1998-09-28;360~art1!vig=2026-11-27 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1998-09-28;360~art1!vig=2026-12-01 | 2026-12-01 |
| INPS Circular6/2026, quoted minimum/extra1%/cap populations | https://www.inps.it/content/dam/inps-site/it/scorporati/circolari-e-messaggi/2026/01/Circolare_15151/Allegati/16546_Circolare-numero-6-del-30-01-2026.pdf | 2026-12-01 |
| Civil Code2120 and Law297/1982 art. 3, quoted accrual provisions | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:regio.decreto:1942-03-16;262:2~art2120!vig=2026-12-01 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1982-05-29;297~art3!vig=2026-12-01 | 2026-12-01 |
| DL47/2000 art. 11, TFR revaluation tax | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2000-02-18;47~art11!vig=2026-12-01 | 2026-12-01 |
| DL66/2003 art. 10, full leave provisions | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-04-08;66~art10!vig=2026-12-01 | 2026-12-01 |
| DL66/2003 arts. 3–5, full selected working-time provisions | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-04-08;66~art3!vig=2026-12-01 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-04-08;66~art4!vig=2026-12-01 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-04-08;66~art5!vig=2026-12-01 | 2026-12-01 |
| DL151/2001 arts. 16/22, maternity provisions | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2001-03-26;151~art16!vig=2026-12-01 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2001-03-26;151~art22!vig=2026-12-01 | 2026-12-01 |
| DL151/2001 arts. 27bis/29, paternity provisions | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2001-03-26;151~art27bis!vig=2026-12-01 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2001-03-26;151~art29!vig=2026-12-01 | 2026-12-01 |
| DL151/2001 art. 34 and quoted transitions, parental allowance | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2001-03-26;151~art34!vig=2026-12-01 | 2026-12-01 |
| Law4/1953 art. 1, payslip duties | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1953-01-05;4~art1!vig=2026-12-01 | 2026-12-01 |
| Quoted current nominal F24/UniEmens/weekend provisions; no2027 bridge | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-07-09;241~art18!vig=2026-12-01 ; https://www.inps.it/content/dam/inps-site/it/scorporati/circolari-e-messaggi/2026/02/Circolare_15160/Allegati/16559_Circolare-numero-12-del-05-02-2026.pdf ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legge:2003-09-30;269~art44!vig=2026-12-01 | 2026-12-01 |
| DL471/1997 art. 13, quoted payment penalties | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art13!vig=2026-11-27 ; https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;472~art13!vig=2026-11-27 | 2026-11-27 |
| DL471/1997 art. 14, withholding-not-made penalty | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art14!vig=2026-12-01 | 2026-12-01 |
| DL471/1997 art. 2, quoted770penalties | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;471~art2!vig=2026-12-01 | 2026-12-01 |
| DPR322/1998 art. 4, quotedCUpenalties; no future calendar | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.del.presidente.della.repubblica:1998-07-22;322~art4!vig=2026-12-01 | 2026-12-01 |
| DL472/1997 art. 13 and 2026interest decree, quoted relief/rate | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:1997-12-18;472~art13!vig=2026-11-27 ; https://www.gazzettaufficiale.it/atto/vediMenuHTML?atto.codiceRedazionale=24A06721&atto.dataPubblicazioneGazzetta=2024-12-16&tipoSerie=serie_generale&tipoVigenza=originario ; https://www.gazzettaufficiale.it/atto/vediMenuHTML?atto.codiceRedazionale=25A06705&atto.dataPubblicazioneGazzetta=2025-12-13&tipoSerie=serie_generale&tipoVigenza=originario | 2026-11-27 |

Not yet confirmed:

- **Future procedure.** No 2027 code commencement, replacement article numbers, calendar, approved forms or filing/payment/penalty procedure is determined here. Do not infer the future regime from the pay year or the current nominal dates.
- **Sick pay and contracts.** No sickness allowance rate, waiting period, duration, employer top-up, medical-certificate workflow, extra-month accrual or paid-holiday entitlement is supplied. Establish the actual statutory population and CCNL before payment.
- **Payslip delivery.** The quoted Law 4/1953 delivery-with-pay and contents rules do not supply an electronic-delivery compliance method.
- **Specific amounts and classifications.** Actual local rates, employee contribution class, temporary fringe-benefit eligibility, car valuation and accounting classifications require their actual authority and facts; no outcome is selected here.
- **Criminal liability.** No unpaid-withholding criminal threshold or liability outcome is supplied.
- **Moved, not dropped.** Employer INPS sector rates, Fondo di Tesoreria/headcount, INAIL and hiring reliefs: `it-employer-contributions`. Family and other return credits: `it-irpef-employees` and `it-income-tax`. The personal return deadline: `it-income-tax`.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `italy-payroll` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/italy-payroll. If neither is available, confirm every figure against the official source pages cited above before relying on it.
