---
name: pl-income-tax
description: "Polish personal income tax (PIT) for individuals and the self-employed for tax year 2026. Covers residence, the three tax forms for a sole trader (the 12% and 32% scale with the PLN 30,000 tax-free amount and PLN 120,000 threshold; the 19% flat tax with the PLN 14,100 health deduction limit; ryczałt on revenue at 2% to 17% with the 2026 eligibility limit of EUR 2 million, PLN 8,517,200), the 4% solidarity levy above PLN 1 million, IP Box at 5%, joint filing for spouses and single parents, the main reliefs (child relief, the PLN 85,528 reliefs, losses), the PIT-36, PIT-36L, PIT-28 and PIT-37 returns due 30 April 2027, and monthly or quarterly advances. Trigger on: PIT 2026, skala podatkowa, podatek liniowy, ryczałt, danina solidarnościowa, wspólne rozliczenie, zaliczki PIT, PIT-36. Out of scope: ZUS in pl-zus-contributions; employee withholding in pl-payroll; mandate contracts in pl-civil-law-contracts; non-residents and foreign income in pl-cross-border; shares, crypto and property gai"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/pl-income-tax"
  jurisdiction: "PL"
  tax_year: "2026"
  last_updated: "2026-12-05"
---

# Poland: personal income tax for individuals and the self-employed (2026)

This skill covers the annual PIT for an individual resident in Poland, and the choice of tax form for a sole trader (jednoosobowa działalność gospodarcza). It links to the other Poland skills and does not repeat them:

- [pl-zus-contributions](pl-zus-contributions.md): social and health contributions of the self-employed.
- [pl-payroll](pl-payroll.md): monthly withholding on employees, PIT-2, PIT-11.
- [pl-civil-law-contracts](pl-civil-law-contracts.md): mandate and specific-task contracts and board fees.
- [pl-cross-border](pl-cross-border.md): residence tests in detail, non-residents, foreign income and the return relief.
- [pl-capital-gains](pl-capital-gains.md): 19% tax on shares, dividends, interest, crypto and property (PIT-38, PIT-39).

**Which text of the law.** PIT Act (ustawa o podatku dochodowym od osób fizycznych), consolidated text Dz.U. 2026 poz. 592, legal position at 1 April 2026, with later amendments applied to the relevant provisions. In particular, Dz.U. 2026 poz. 779 changes electronic-book deadlines from July 2026; poz. 1098 replaces the prefilled-return provision from January 2027. Ryczałt Act: Dz.U. 2025 poz. 843, with the electronic-signing amendment in Dz.U. 2026 poz. 779. Tax Ordinance: Dz.U. 2026 poz. 622. The 2026 income computation and the procedure for filing it in 2027 must be distinguished.

## Who this applies to

- **Residents.** A person who has their centre of personal or economic interests in Poland, or stays in Poland more than 183 days in the tax year, is taxed on worldwide income (PIT Act art. 3 ust. 1 and 1a), subject to the applicable tax treaty (art. 4a).
- **Non-residents.** They are taxed only on Polish-source income (art. 3 ust. 2a-2b). See [pl-cross-border](pl-cross-border.md).
- **Sole traders.** Business income (art. 10 ust. 1 pkt 3, art. 14) is taxed on the scale unless the person validly elects the flat tax or ryczałt (art. 9a). A partner in a tax-transparent partnership reports their proportionate share under art. 8; a partnership that is itself a CIT taxpayer is a different population.
- **Employees and pensioners.** Taxable employment and pension income normally uses the scale, with monthly payer advances (arts. 32 and 34; [pl-payroll](pl-payroll.md)). PIT-37 requires eligible Polish-source scale income reported by the designated payer, no scale-taxed business/special agricultural production (including suspended activity), no minor-child income aggregation, prior-loss deduction or building-tax deduction; otherwise use PIT-36. Both spouses must meet the relevant requirements when both have scale income. A pension body's annual calculation can instead be the final tax under art. 34 ust. 9. Review prefilled data and confirm submission rather than assuming every return is automatically filed.
- **Out of scope.** Companies (pl-cit-corporate-tax), capital gains (pl-capital-gains), tonnage-tax and tax-card calculations. The tax-form exclusions from joint filing still apply below.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Scale, income up to PLN 120,000 | 12% minus a tax-reducing amount of PLN 3,600, with no negative tax (so PLN 30,000 is tax-free) | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 27 ust. 1) |
| Scale, income over PLN 120,000 | PLN 10,800 + 32% of the excess | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 27 ust. 1) |
| Flat tax on business income (podatek liniowy) | 19%, no tax-free amount | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 30c ust. 1) |
| Flat tax: health contribution deductible from income or as a cost | up to PLN 14,100 | 2026 | https://api.sejm.gov.pl/eli/acts/MP/2025/1274/text.pdf |
| IP Box: qualified income from qualified IP rights | 5% | 2026 | PIT Act art. 30ca ust. 1; https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf |
| Solidarity levy (danina solidarnościowa) | 4% of income above PLN 1,000,000 | 2026 | PIT Act art. 30h; https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf |
| Ryczałt rates on revenue (main ones) | 17% defined personally performed liberal professions; 15% listed services (including specified legal/accounting outside those liberal professions, advertising and management consulting); 14% specified health care, architecture and engineering; 12% listed IT/software activities, not every IT service; 10% buying and selling real estate on own account; 8.5% residual services subject to other categories, and private rental up to PLN 100,000 (12.5% above; PLN 200,000 threshold for spouses making the art. 12 ust. 6 one-spouse election); 5.5% production and construction; 3% trade and catering excluding alcoholic drinks above 1.5%; 2% the processed farm income specified in art. 6 ust. 1d | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2025/843/text.pdf (art. 4 ust. 1 pkt 11, art. 12 ust. 1 and 13) |
| Ryczałt eligibility: statutory prior-year revenue limit | EUR 2,000,000; source, partnership and excluded-adjustment conditions apply | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2025/843/text.pdf (art. 6 ust. 4) |
| Ryczałt: statutory prior-year revenue limit for quarterly payment | EUR 200,000; separate qualifying-new-business route and other conditions apply | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2025/843/text.pdf (art. 21 ust. 1a–1c) |
| NBP EUR/PLN mid rate | 4.2586 | 2025-10-01 | https://api.nbp.pl/api/exchangerates/rates/a/eur/2025-10-01/?format=json |
| Ryczałt eligibility: computed PLN limit | Computed: EUR 2,000,000 × 4.2586 = PLN 8,517,200; no rounding to PLN 1,000 | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2025/843/text.pdf (arts. 4 ust. 2 and 6 ust. 4); https://api.nbp.pl/api/exchangerates/rates/a/eur/2025-10-01/?format=json |
| Ryczałt quarterly payment: computed PLN limit | Computed: EUR 200,000 × 4.2586 = PLN 851,720; no rounding to PLN 1,000 | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2025/843/text.pdf (arts. 4 ust. 2 and 21 ust. 1a–1c); https://api.nbp.pl/api/exchangerates/rates/a/eur/2025-10-01/?format=json |
| Small taxpayer (quarterly advances): prior-year sales including VAT not over EUR 2,000,000 | Convert at the first working day of October of the preceding year and round to PLN 1,000; separate new-business conditions apply below | 2026 | PIT Act art. 5a pkt 20; https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf |
| Child relief (scale only), per month | PLN 92.67 each for the first and second child; PLN 166.67 for the third; PLN 225 for the fourth and each next | 2026 | PIT Act art. 27f ust. 2; https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf |
| Child relief, one child only: income limit | PLN 112,000 (married couple or single parent); PLN 56,000 (other) | 2026 | PIT Act art. 27f ust. 2 pkt 1; https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf |
| Reliefs for under-26s, returners, parents of four or more, working seniors | PLN 85,528 shared annual cap on qualifying revenue; the personal and income-category tests below apply | 2026 | PIT Act art. 21 ust. 1 pkt 148, 152-154 and ust. 39, 43-48; https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf |
| Internet deduction | Actual qualifying expenditure up to PLN 760 in each of two consecutive tax years, if no deduction was used in the years before that two-year period | 2026 | PIT Act art. 26 ust. 1 pkt 6a and ust. 6h; https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf |
| Late payment interest | Twice the NBP lombard rate plus 2 percentage points, minimum 8%; split the calculation when the rate changes | Applicable accrual period | https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf (arts. 56 and 56c) |

## The taxable base

**Scale and flat tax.** Income is revenue minus costs of earning it, for each source (art. 9). Business income is booked in the tax ledger (KPiR) or full accounts. Then:
- **Social contributions** (pension, disability, sickness, accident) paid in the year may be deducted under art. 26 ust. 1 pkt 2 or art. 30c ust. 2 pkt 1, or booked as qualifying business costs, once only. Exclude contributions on statutorily exempt income or income for which collection was waived, and refunded or already deducted amounts. Compulsory contributions paid from the taxpayer's funds in another EU/EEA state or Switzerland require the art. 26 ust. 13b-13c tests: no treaty-exempt income base, no deduction in that foreign state and a legal information-exchange basis. Paid business FP/FS contributions must satisfy the general cost rule in art. 22 and the exclusions in art. 23.
- **Health contribution.** The scale has no health-contribution deduction from income, costs or tax. Flat-tax business contributions paid in the year, including for cooperating persons, can reduce income or qualifying costs subject to one combined PLN 14,100 cap in 2026. Keep payment evidence; do not deduct refunded contributions or take the same amount twice (art. 30c ust. 2-3, art. 23 ust. 1 pkt 58 and M.P. 2025 poz. 1274).
- **Losses** reduce income from the same source over the next five consecutive years: up to 50% of the original loss in any year, or once up to PLN 5,000,000, with the remainder subject to the 50% rule in the remaining years (art. 9 ust. 3). Art. 9 ust. 3a excludes specified private disposals, virtual-currency losses, exit-tax losses and exempt-source losses, subject to its express exceptions. A loss is not a deduction from an unrelated source.
- **Reliefs by tax form.** Child relief reduces scale tax. Ryczałt Act art. 11 also imports specified art. 26 income deductions and losses, so internet, rehabilitation and qualifying donations are not all scale-only. Flat tax permits qualifying IKZE payments within their separate statutory ceiling and vocational-education donations under art. 26 ust. 1 pkt 9 lit. d, capped at 6% of income, with evidence and no double deduction (art. 30c ust. 2-3b). Thermal-modernisation relief also applies to scale and flat-tax bases and Ryczałt revenue: it is not excluded merely because flat tax was elected (art. 26h; Ryczałt Act art. 11).
- **Rounding.** The general rule rounds bases and tax to whole złoty, with 50 grosze and above rounded up. Tax Ordinance art. 63 has exceptions: art. 30a ust. 1 pkt 1–3 bases and tax round upwards to whole grosze; local fees and allocation of payments/overpayments/refunds also have separate treatment.

**Ryczałt.** Tax is on revenue, with no costs (Ryczałt Act art. 12 ust. 2). Art. 11 permits specified social contributions, losses and income deductions without taking them twice as a cost or deduction. Its 50% health deduction reduces non-agricultural business revenue under art. 6 ust. 1, including eligible contributions for cooperating persons; it does not reduce private-rental revenue under art. 6 ust. 1a. Contributions must be actually paid and not refunded, with payment evidence; allocate deductions proportionately where different revenue rates apply. The rate depends on the precise activity classification (PKWiU), including narrower ex entries. The EUR 2 million limit is not the whole eligibility test: art. 8 excludes tax-card users, specified exempt/excise activities, pharmacies, currency trade and motor-parts trade, among others. Revenue from sales of trading goods or products, or services, to a current or former employer ends Ryczałt where those supplies correspond to employment functions performed by the taxpayer or at least one partner in the current or previous tax year. The loss runs from the date of that receipt through year-end, with tax on general rules for that period (art. 8 ust. 2). New-activity, separate sole-business/partnership limits and statutory adjustments in art. 6 also matter.

**Relief checks.** Internet expenditure needs payment evidence and is available only in two consecutive tax years, provided no deduction was used in the years before that pair. Using the first year does not exclude the second year (art. 26 ust. 6h). Rehabilitation requires an eligible disabled person or qualifying dependent, a listed expense, the applicable individual expense limit and documentary/disability evidence; reimbursed or subsidised amounts are excluded (art. 26 ust. 7-7g). Donations need an eligible purpose, recipient and evidence, with the combined statutory income limit and exclusions (art. 26 ust. 5-7). Thermal-modernisation relief requires ownership/co-ownership of a single-family residential building, listed expenditure and qualifying VAT invoices, completion within three years from the end of the first expenditure year, and no subsidy/refund/double use. The cap is PLN 53,000 per taxpayer across projects; unused relief can carry for six years from that first year-end, with add-back if refunded or the project is not completed on time (art. 26h).

**Child relief.** The monthly table amounts apply while parental authority, qualifying guardianship or foster care is exercised. The one-child income test includes scale, art. 30b and flat-tax income after the listed social/health deductions; the married limit requires marriage throughout the year, with statutory separation/parental-rights exceptions. The income ceiling does not apply for one child with the specified disability certificate/decision. Relief ceases from the month of marriage or court-ordered full-time institutional care. Parents share one allowance and agree its allocation; the statutory residence/shared-care rules govern disagreement. Qualifying dependent adult children follow art. 6 ust. 4c-4e and art. 27f ust. 6-7. Claim in the annual return with child identifiers and supporting evidence; the additional refund of unused relief is limited by eligible contributions under art. 27f ust. 8-11.

**The PLN 85,528 exemptions.** This is one combined revenue cap across art. 21 ust. 1 pkt 148 and 152-154, not a separate allowance for each. Youth relief covers listed employment, qualifying mandate contracts, graduate/student placements and maternity benefit received before age 26; it does not cover sole-trader revenue. Returner relief, four-child relief and working-senior relief also cover the specified business regimes and maternity benefit. Returners must become Polish residents after the required three preceding calendar years and pre-move part-year abroad, meet the citizenship/Karta Polaka or specified prior-country/earlier-Polish-residence test, retain residence evidence and not have used the relief before; the election covers four consecutive years beginning with the move year or the next. Four-child relief requires the qualifying parental/guardianship/foster or adult-maintenance relationship, the adult-child income/tax-form tests and required annual child information; a child in court-ordered full-time institutional care is excluded. Working seniors must be at least 60 (women) or 65 (men), insured socially on the qualifying revenue and not receive any of the old-age/survivor pensions, retirement pay or other benefits listed in pkt 154. Age alone is insufficient. Exclude revenue already exempt, subject to a collection waiver or taxed at the PIT Act's final lump-sum rates (art. 21 ust. 39, 43-48).

**IP Box.** The 5% rate concerns qualified income from the protected rights listed in art. 30ca ust. 2, including patents and copyrighted software, created, developed or improved through the taxpayer's R&D. Calculate qualifying income using the nexus fraction, `(a + b) × 1.3 / (a + b + c + d)`, capped at 1, with the statutory related/unrelated R&D and purchased-right cost categories; exclude costs not directly related to the right. Qualifying licence, sale, embedded-product/service and qualifying infringement-compensation income is reported in the annual return. Keep the separate right/income/cost records required by art. 30cb; if the records cannot establish qualified income, scale or flat tax applies. The special loss and pending/protected-right rules in art. 30ca remain relevant; do not apply 5% to all IT turnover.

**Choosing the form.** The flat tax or ryczałt is chosen by written notice to the tax office by the 20th of the month after the month of the first revenue in the year, or by the end of the year if that revenue comes in December (PIT Act art. 9a ust. 2; Ryczałt Act art. 9 ust. 1). The choice carries over to later years unless it is changed by the same deadline. Without a choice the scale applies.

For flat tax, corresponding services for a current or former employer performed by the taxpayer or a partner in employment during the same tax year cause loss of the election for that year, scale advances from the year's start and arrears interest (art. 9a ust. 3). The election covers all the taxpayer's relevant sole-business and transparent-partnership activities (art. 9a ust. 5). This employment test differs from Ryczałt's current-or-previous-year test.

**Joint filing.** Polish-resident spouses married and in community of property throughout the year, or from a wedding during that year through year-end, may request joint taxation in the return. Deduct each spouse's own income deductions first; tax is twice the scale tax on half their combined eligible income, including when one has no scale income (art. 6 ust. 2-3). Art. 6 ust. 8 excludes joint filing where either spouse applies flat tax or the Ryczałt Act, including relevant tax-card activity, in respect of actual year revenue, costs, obligations or entitlements to increase or reduce the base/revenue, or other additions/deductions. Private-rental art. 6 ust. 1a is excepted; a dormant election alone is not the test. Tonnage/shipbuilding regimes also exclude joint filing. Separately taxed capital income is not pooled but does not itself bar the election. The EU/EEA/Swiss nonresident route requires the 75% Polish taxable-revenue test, residence certificate and information-exchange basis (art. 6 ust. 3a, 11-13).

A qualifying single parent or guardian applies twice the scale tax on half their own eligible income (art. 6 ust. 4c-4d), with the specified marital/legal status and actual sole upbringing of a minor, qualifying disabled adult or student under 25. The student-income test includes the specified income plus youth/returner exempt revenue, excluding family pension, and uses twelve times the December social pension. Shared upbringing, including the statutory alternating-care case, is excluded. The tax-form exclusions in art. 6 ust. 8 and the additional nonresident tests also apply (ust. 4e-4h). Check the actual child-income ceiling for the year rather than assuming that student status is enough.

**Solidarity levy.** Apply 4% to the excess over PLN 1,000,000 of the income specified in art. 30h ust. 2: scale income under art. 27 ust. 1, 9 and 9a, art. 30b capital income, flat-tax income and CFC income. Deduct the social and flat-business health contributions and the art. 30f ust. 5 amounts actually deducted from those incomes. Treaty-exempt income used only for progression, Ryczałt revenue and IP Box income are not added to this statutory list. Art. 30h ust. 3 determines which annual calculations/returns fall into the declaration period; the return and payment are due by 30 April under ust. 4.

## Deadlines and filing

| What | When | Rule |
|---|---|---|
| Choice of flat tax or ryczałt | by the 20th of the month after the first revenue of the year, or year-end if first revenue is in December | PIT Act art. 9a ust. 2; Ryczałt Act art. 9 ust. 1 |
| Monthly advance (scale, flat tax) or ryczałt | by the 20th of the following month | PIT Act art. 44 ust. 6; Ryczałt Act art. 21 ust. 1 |
| Quarterly advance (qualifying small/new businesses; Ryczałt has its separate EUR 200,000/new-activity test) | by the 20th of the month after the quarter | PIT Act art. 44 ust. 3g-3i, 6; Ryczałt Act art. 21 ust. 1a-1c |
| Advance for December 2026 or Q4 2026 | 20 January 2027 | PIT Act art. 44 ust. 6 |
| Annual return for 2026: PIT-36 (scale with business), PIT-36L (flat tax), PIT-28 (ryczałt), PIT-37 (income only through payers) | 15 February to 30 April 2027; tax due by the same date | PIT Act art. 45 ust. 1 and 1a; Ryczałt Act art. 21 ust. 2 |
| Solidarity levy return (DSF-1) and payment | 30 April 2027 | PIT Act art. 30h ust. 4 |

Where a statutory deadline falls on Saturday or a public holiday, Tax Ordinance art. 12 § 5 normally moves it to the next day after the days off, unless tax law provides otherwise. Apply this to the statutory electronic-book dates too.

On the scale, ordinary business advances begin when cumulative income exceeds the tax-free threshold; calculate cumulative scale tax less earlier advances due. Flat-tax advances use cumulative art. 30c tax less earlier advances due. Quarterly elections are reported in the annual return; the new-business route excludes the taxpayer's or community-property spouse's business in the preceding two-year statutory period (arts. 44 ust. 3-3i and 22k ust. 11). Art. 44 ust. 15 permits deferral while cumulative tax less advances actually paid does not exceed PLN 1,000; once exceeded, pay the full difference. Statutory suspension and bad-debt adjustments require separate attention.

The startup tax credit in art. 44 ust. 7a-7k is not an automatic tax exemption. It concerns the next year only if the startup year contained at least ten full business months; otherwise it is the second following year. The first-time test also covers a community-property spouse and the preceding three-year period. It requires the prior average EUR 1,000 monthly revenue, small-enterprise status, five full-time-equivalent employees each month, restrictions on significant free family assets, notice by 31 January and scale taxation in the credit year. Income is subsequently brought into the next five returns at 20% a year, with ongoing revenue/employment/no-arrears conditions and clawback rules. Before using this unusual credit, check this point with one of our partner accountants.

Twój e-PIT in e-Urząd Skarbowy supports the listed PIT returns. Check the prefilled income, business data, deductions and submission outcome. Dz.U. 2026 poz. 1098 art. 32 replaces art. 45cd and repeals arts. 45ce-45cf from 1 January 2027: the old automatic-acceptance paragraph is not by itself authority for leaving a 2026 return unsubmitted. For reliance on automatic acceptance in the 2027 filing service, check this point with one of our partner accountants. The statutory annual filing/payment dates above remain applicable.

Electronic books are a separate obligation. Art. 66 ust. 1 of the 2021 amending Act, as amended by Dz.U. 2023 poz. 1059 art. 13, phases the art. 24a ust. 1e obligation into years starting after 31 December 2025 for the monthly-JPK_V7M population and after 31 December 2026 for the remaining population. Qualifying 2026 KPiR/fixed-asset records are therefore first transmitted in 2027. Under Dz.U. 2026 poz. 779, KPiR and the fixed-asset register follow the PIT-return deadline, while accounting books follow 31 July. Determine the applicable population and statutory/regulatory exemptions before assigning a reporting duty; these are not monthly income-tax returns.

## Penalties and interest

- **Late payment interest.** The general annual rate is 200% of the NBP lombard rate plus 2 points, at least 8% (Tax Ordinance art. 56 § 1). Art. 56c changes the rate on the day the lombard rate changes, so use the actual rates for the accrual periods rather than a frozen March rate. The reduced rate is 50% of the applicable ordinary rate, requiring a legally effective correction within 6 months of the return deadline and payment within 7 days of that correction. Art. 56a also covers specified settlement methods requested within 7 days and excludes corrections after audit notice (or after audit where notice is not required), after customs/fiscal audit authorisation, or resulting from checking activities.
- **Fiscal Penal Code.** Evasion by non-disclosure or missing return which endangers tax, and false returns endangering tax, have amount-dependent criminal or petty-offence treatment (art. 54, 56). Art. 56 § 4 separately addresses late or improperly electronic returns. Persistent late payment is a petty offence; pre-proceedings full payment lets the court consider waiving punishment, rather than automatically extinguishing liability (art. 57). The ordinary petty-offence court-fine range is 1/10 to 20 times minimum wage unless the Code provides otherwise; a penalty ticket has a separate maximum (art. 48).
- **Correction and voluntary disclosure.** Art. 16a requires a legally effective correction concerning the return/book offence, prompt payment no later than the authority's deadline, and no disqualifying preparatory proceedings or prior disclosure of the offence in such proceedings. Art. 16 instead requires disclosure of material circumstances and participants, payment/forfeiture conditions and timely notification before specified official knowledge or investigative activity. Directing execution of the disclosed offence, ordering it by exploiting another person's dependence, and instigating it to bring proceedings against that person are separate exclusions under § 6. Organisers or directors of a group/association formed to commit a fiscal crime are also excluded, unless they make the notification with all members of that group/association (§ 6 pkt 3). That exception does not remove the separate exclusions. Paying tax alone, or simply acting before any authority action, is not a universal immunity test.

## Cross-border points

- **Foreign income of a resident.** Determine the applicable treaty and current method first. Where the foreign income is treaty-exempt and there is taxable scale income, calculate scale tax on their sum, derive its percentage rate and apply that percentage only to taxable income (art. 27 ust. 8). Otherwise the credit method in art. 27 ust. 9-9a includes foreign income and credits foreign tax actually paid up to the proportionate Polish tax; it also covers the no-treaty and foreign-income-only cases. Flat tax has its own equivalent credit rules in art. 30c ust. 4-5. Details, abolition relief and returner relief are in [pl-cross-border](pl-cross-border.md); no claim that one method governs most treaties is needed.
- **Non-residents.** They file on Polish-source income only. Withholding on payments to non-residents is in [pl-cross-border](pl-cross-border.md).
- **Social contributions abroad** follow the compulsory EU/EEA/Swiss and no-double-use conditions above (art. 26 ust. 1 pkt 2a and ust. 13b-13c). See [pl-zus-contributions](pl-zus-contributions.md) for which country insures.

## Worked examples

Both cases assume the stated social contributions were actually paid, are deductible and were neither refunded nor used as costs or another deduction. The monthly social amount assumes the applicable accident rate is 1.67% and no voluntary sickness contribution; it is an input to these cases, not a universal ZUS bill. Determine actual contribution liability separately in pl-zus-contributions.

### Example 1: sole trader on the scale

Marek pays tax on the scale (PIT-36) and files alone. In 2026 his business revenue is PLN 300,000 and his costs are PLN 100,000, including FP and FS. He paid social contributions of PLN 19,797.84 (12 months of pension, disability and accident on the standard base, PLN 1,649.82 a month) and deducts them from income. His health contribution is not deductible on the scale. He has no children or other reliefs.

Income is PLN 200,000. Less social contributions the base is PLN 180,202.16, rounded to PLN 180,202. Tax is PLN 10,800 plus 32% of the PLN 60,202 above PLN 120,000: PLN 30,064.64, rounded to PLN 30,065. His advances during the year count against this.

```oa-check
name: PL PIT 2026, scale, sole trader, income PLN 200,000
inputs:
  revenue: 300000
  costs: 100000
  social: 19797.84
steps:
  - income: revenue - costs
  - base: round(income - social, 0)
  - tax: round(10800 + (base - 120000) * 0.32, 0)
expected:
  income: 200000
  base: 180202
  tax: 30065
```

### Example 2: flat tax with the health cap and the solidarity levy

Ewa uses the flat tax (PIT-36L). Her 2026 business income is PLN 1,300,000. She paid the same social contributions, PLN 19,797.84, and health contributions far above the cap. Only PLN 14,100 of health is deductible.

The flat-tax base is 1,300,000 - 19,797.84 - 14,100 = PLN 1,266,102.16, rounded to PLN 1,266,102. Tax at 19% is PLN 240,559.38, rounded to PLN 240,559. The solidarity levy base is the same income after those deductions, minus PLN 1,000,000: PLN 266,102.16, rounded to PLN 266,102. The levy at 4% is PLN 10,644, due with DSF-1 by 30 April 2027. She cannot file jointly with her husband because she uses the flat tax.

```oa-check
name: PL PIT 2026, flat 19%, health capped at PLN 14,100, solidarity levy
inputs:
  income: 1300000
  social: 19797.84
  health_cap: 14100
steps:
  - base_exact: income - social - health_cap
  - base: round(base_exact, 0)
  - tax: round(base * 0.19, 0)
  - levy_base: round(base_exact - 1000000, 0)
  - levy: round(levy_base * 0.04, 0)
expected:
  base: 1266102
  tax: 240559
  levy_base: 266102
  levy: 10644
```

## Ask the client first

1. Were they resident in Poland in 2026 (home, family, business, days in Poland)? Did they earn anything abroad?
2. Which tax form did they choose for the business in 2026, and when? What did the business earn in 2025 (ryczałt limit, quarterly advances)?
3. What is the business activity (PKWiU), for the ryczałt rate?
4. Are they married with community of property, or a single parent? Does the spouse use the flat tax or ryczałt?
5. How many children, and the family income, for the child relief? Age under 26, a recent move to Poland, four or more children, or past retirement age?
6. Social and health contributions paid in 2026, losses from 2021-2025, and advances paid.

## Sources

| Source | URL | Read on |
|---|---|---|
| PIT Act, Dz.U. 2026 poz. 592: selected operative residence, partnership, income, deduction, family, rate, IP Box, advance and filing provisions cited above; not a whole-Act read | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf | 2026-12-05 |
| Electronic books: art. 1 and commencement art. 5; distinct KPiR/accounting-book deadlines | https://api.sejm.gov.pl/eli/acts/DU/2026/779/text.pdf | 2026-12-05 |
| Prefilled-return amendment: art. 32 and commencement art. 46, effective January 2027 | https://api.sejm.gov.pl/eli/acts/DU/2026/1098/text.pdf | 2026-12-05 |
| First-year electronic-books gateway: art. 66 ust. 1 substituted by art. 13 of the 2022 Act, then date/year changes in art. 13 of the 2023 Act | https://eli.gov.pl/api/acts/DU/2022/1265/text.html ; https://api.sejm.gov.pl/eli/acts/DU/2023/1059/text.html | 2026-12-05 |
| KAS: monthly-JPK_V7M population and first 2027 transmission of 2026 books | https://www.gov.pl/web/kas/nowe-zasady-dokumentacji-ksiegowej-w-podatku-pit-od-2026-r-wazne-informacje | 2026-12-05 |
| Twój e-PIT: service, supported returns and checking/accepting/modifying/submitting prefilled data; current service guidance is not a guarantee of future automatic acceptance | https://podatki.gov.pl/twoj-e-pit-rozlicz-roczny-pit-online | 2026-12-05 |
| Current work-income guidance and the linked 2025 PIT-37 brochure, section 1.1: return classification only, applied to the unchanged statutory population; not 2026 form boxes or future automatic acceptance | https://podatki.gov.pl/podatki-osobiste/pit/informacje-podstawowe/co-jest-opodatkowane/dochody-z-pracy ; https://podatki.gov.pl/media/zzfhmt2c/broszura-pit-37-za-2025-r.pdf | 2026-12-05 |
| ZUS 2026 standard-base table: components behind the case input, with the case's accident-rate eligibility assumed | https://www.zus.pl/baza-wiedzy/skladki-wskazniki-odsetki/skladki/wysokosc-skladek-na-ubezpieczenia-spoleczne | 2026-12-01 |
| Ryczałt Act, Dz.U. 2025 poz. 843: selected art. 4, 6, 8, 9, 11, 12 and 21 clauses; completed quotations reused | https://api.sejm.gov.pl/eli/acts/DU/2025/843/text.pdf | 2026-12-01 |
| Minister of Finance notice: flat-tax health deduction limit for 2026, M.P. 2025 poz. 1274; completed quotation reused | https://api.sejm.gov.pl/eli/acts/MP/2025/1274/text.pdf | 2026-12-01 |
| NBP EUR mid rate, table 190/A/NBP/2025 of 1 October 2025 (4.2586); completed quotation reused | https://api.nbp.pl/api/exchangerates/rates/a/eur/2025-10-01/?format=json | 2026-12-01 |
| Ministry of Finance, PIT rates and limits (scale, ryczałt quarterly limit 2026) | https://www.podatki.gov.pl/podatki-osobiste/pit/stawki-i-limity | 2026-10-23 |
| Ministry of Finance, PIT forms (PIT-28, PIT-36, PIT-36L, PIT-37) | https://www.podatki.gov.pl/podatki-osobiste/pit/formularze-pit | 2026-10-23 |
| Tax Ordinance, Dz.U. 2026 poz. 622: art. 56, 56a, 56c-56d and 63; completed quotations reused | https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf | 2026-12-01 |
| Historical March interest notice, not evidence of the rate for a later accrual period | https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf | 2026-12-01 |
| Fiscal Penal Code, Dz.U. 2025 poz. 633: art. 16, 16a, 48, 54, 56 and 57; completed quotations reused | https://api.sejm.gov.pl/eli/acts/DU/2025/633/text.pdf | 2026-12-01 |

The PLN 8,517,200 and PLN 851,720 Ryczałt limits are computed from the quoted NBP rate of 4.2586; do not substitute a conflicting webpage's exchange-rate label. The rates table lists main Ryczałt groups; the full activity classifications and conditions in art. 12 govern the actual rate. The worked cases use the original stated inputs, rather than determining every contribution or relief from scratch.

Not yet confirmed: the automatic-acceptance procedure applicable to 2026 returns in the 2027 filing service. The specific partner-accountant referral above applies; do not rely on the superseded automatic-acceptance paragraph to leave a return unsubmitted.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-05. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `pl-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/pl-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
