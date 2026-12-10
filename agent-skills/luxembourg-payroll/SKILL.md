---
name: luxembourg-payroll
description: "Luxembourg payroll for employees for tax year 2026: monthly wage withholding (retenue d'impôt sur les salaires) from the electronic tax card using the ACD monthly scale built on the art. 118 LIR scale (23 bands, 0% to 42%) for tax classes 1, 1a and 2; the employment fund surcharge (7%, or 9% above EUR 150,000 in classes 1 and 1a and EUR 300,000 in class 2); the CIS, CI-CO2 and CISSM credits paid through payroll; CCSS contributions (pension 8.5% + 8.5%, sickness, dependency 1.4% after a quarter-SSM abatement, accident 0.65%, Mutualité des employeurs classes, occupational health); the 1 January and 1 June 2026 parameter sets; withholding and CCSS deadlines and penalties. Trigger on: Luxembourg payroll, gross to net Luxembourg, fiche de retenue, RTS, retenue d'impôt salaires, CCSS cotisations 2026, MDE classe, salaire social minimum 2026. Out of scope: luxembourg-income-tax, luxembourg-social-contributions, lu-cross-border, lu-corporate-tax."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/luxembourg-payroll"
  jurisdiction: "LU"
  tax_year: "2026"
  last_updated: "2026-12-06"
---

# Luxembourg payroll: wage withholding and CCSS contributions (2026) v1.0

> **Working draft for tax year 2026.** Apply the employee's actual tax card and established tax/social-security position. The examples are conditional calculations, not evidence that a person satisfies every eligibility or filing condition.

What matters for 2026:

- **Pension contribution is 8.5% for the employee and 8.5% for the employer** (17% in total, up from 16% in 2025). Source: CCSS notice to employers of 16 January 2026.
- **Accident insurance base rate fell to 0.65%** (from 0.70%), and the Mutualité des employeurs classes are now 0.23% / 0.95% / 1.56% / 2.66%.
- **Two parameter sets in 2026.** From 1 January: social minimum wage (SSM) EUR 2,703.74, ceiling EUR 13,518.68. From 1 June (index 992.24): SSM EUR 2,771.33, ceiling EUR 13,856.63.
- **Use the applicable wage scale.** The 2026 coordinated LIR retains the art. 118 tariff, and ACD lists the withholding scales applicable from tax year 2025 under the regulation of 20 December 2024, Mémorial A 590. Annual adjusted taxable income, monthly semi-net pay and a constant rate on a secondary card are distinct bases; this is not a certificate that no later amendment exists.
- **CI-CO2 for employees rose to EUR 216 a year** (EUR 192 in 2025), by the budget law of 19 December 2025 (art. 154quater LIR).

This skill covers what the employer computes and pays each month. For the employee's annual tax computation, classes and deductions use `luxembourg-income-tax`. For the full contribution rules (self-employed, voluntary insurance, non-periodic pay) use `luxembourg-social-contributions`. For frontier workers, non-resident classes and the impatriate regime use `lu-cross-border`.

## Who this applies to

- **Employers** paying salaries for work done under an employment contract (art. 95 LIR). The employer must withhold income tax at each payment (art. 136(1) and (3) LIR) and is personally liable for tax withheld. For tax it should have withheld, art. 136(4) excepts a failure or insufficiency established not to be attributable to it. If cash pay cannot cover tax on third-party pay or benefits in kind, the employee must supply the shortfall; in the latter case a refusal permits a corresponding reduction of the benefit.
- **Employees** whose pay Luxembourg has the right to tax, holding an electronic tax card (fiche de retenue d'impôt). Since 1 January 2022 the employee no longer hands the card to the employer; ACD makes it available electronically. Under art. 143 the employer must access cards at least monthly and retrieve all unconsulted cards; apply actual class, any constant rate, deductions and credit entries.
- **No valid card:** the employer must withhold as for class 1, at a rate of at least 33% (Guichet.lu, retenue d'impôt).
- **Tax classes (art. 119 LIR):**
  - Class 1: anyone not in class 1a or class 2.
  - Class 1a: widowed persons, persons who get the child tax reduction, and persons who had completed their 64th year at the start of the tax year, unless they are in class 2.
  - Class 2: persons jointly assessed under arts. 3 or 3bis; persons widowed in the three preceding years; and persons divorced or separated legally or in fact under a legal/judicial dispensation in those years, provided they did not benefit from that separation provision or a similar prior rule during the five years before that divorce/separation. These are tariff categories; obtain the actual issued card rather than determining a residence, joint-assessment or child entitlement here.
- **Specific boundaries:** the household regime in art. 137(5) concerns qualifying private household work, a 10% charge on the net wage borne by the employer and collected by CCSS; it is not a 10% deduction from gross ordinary pay. The art. 137(5a) 7.5% rule concerns its defined temporary-agency population, Luxembourg taxing right and total hourly remuneration not above EUR 25, with statutory gross/hour and contribution rules. This Guide does not execute either special flat-rate/gross-up regime, self-employed contributions, or nonresident class/election eligibility (art. 157bis; `lu-cross-border`). A job label alone establishes none of them.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Income tax scale | 23 bands: 0% to EUR 13,230, then 8% rising to 42% above EUR 234,870 | 2025 and 2026 | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf (art. 118) |
| Class 1a | Scale on adjusted taxable income reduced by a quarter of its shortfall to EUR 79,380, maximum marginal rates of 39% from EUR 51,804 through 117,450, 40% through 176,160, 41% through 234,870 and 42% above (art. 120bis) | 2026 | LIR art. 120bis; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Class 2 | Twice the tax on half the income (splitting) | 2026 | LIR art. 121; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Monthly withholding, class 1 | 0% to EUR 1,185 a month; 39% band from EUR 4,595 to 9,870 (formula 0.39 x R - 1,052.775); 42% from EUR 19,660 | 2025 and 2026 | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2024/12/20/a590/jo/fr/pdfa/eli-etat-leg-rgd-2024-12-20-a590-jo-fr-pdfa.pdf (annex, calcul automatisé) |
| Monthly withholding, class 1a | 0% to EUR 2,290 a month; 10% from EUR 2,295; 39% band from EUR 4,405 to 9,870 (formula 0.39 x R - 1,246.23); 42% from EUR 19,660; above R of EUR 12,585 add I x 0.09 - 73.78 instead of 7% | 2025 and 2026 | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2024/12/20/a590/jo/fr/pdfa/eli-etat-leg-rgd-2024-12-20-a590-jo-fr-pdfa.pdf |
| Monthly withholding, class 2 | 0% to EUR 2,290 a month; 20% band from EUR 5,280 to 5,655 (formula 0.20 x R - 687.65); 42% from EUR 39,235 | 2025 and 2026 | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2024/12/20/a590/jo/fr/pdfa/eli-etat-leg-rgd-2024-12-20-a590-jo-fr-pdfa.pdf |
| Employment fund surcharge | 7% of the tax; 9% above adjusted taxable income of EUR 150,000 (classes 1, 1a) or EUR 300,000 (class 2) | since 2013 | https://impotsdirects.public.lu/fr/az/f/fond_empl.html |
| Surcharge in the monthly scale | 7% up to monthly R of EUR 12,585 (classes 1 and 1a) or EUR 25,085 (class 2); above that, add I x 0.09 - 77.65 (class 1) or I x 0.09 - 155.30 (class 2) | 2025 and 2026 | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2024/12/20/a590/jo/fr/pdfa/eli-etat-leg-rgd-2024-12-20-a590-jo-fr-pdfa.pdf (annex, calcul automatisé) |
| No valid tax card | Class 1, at least 33% | 2026 | https://guichet.public.lu/fr/entreprises/ressources-humaines/remuneration/fiche-retenue-impot/retenue-impot.html |
| Lump-sum deductions built into the scale | Expenses EUR 540 a year (art. 107); special expenses EUR 480 a year (art. 113); one twelfth each month (art. 138(2)) | 2026 | LIR; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| CIS (employee tax credit) | Gross EUR 936–11,265: 300 + (gross - 936) x 0.029 a year; EUR 11,266–40,000: 600; EUR 40,001–79,999: 600 - (gross - 40,000) x 0.015; eligibility and period rules below | 2026 | LIR art. 154quater; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| CI-CO2 for employees | Gross EUR 936–40,000: 216 a year; EUR 40,001–79,999: 216 - (gross - 40,000) x 0.0054; eligibility and period rules below. The original 2025 EUR 192 / 0.0048 comparison is a non-operational historical reference, not a 2026 formula or an award of historical eligibility | 2026 | LIR art. 154quater; https://impotsdirects.public.lu/fr/az/c/credit-impot-salaries/cis2026.html |
| CIM (unmarried person in class 1a under art. 119 no. 2 b; request and card conditions below) | EUR 3,504 a year below adjusted taxable income of EUR 60,000; 3,504 - (income - 60,000) x 0.0612 through EUR 105,000; EUR 750 above; reduced by 50% of relevant child allowances above EUR 2,712 a year / EUR 226 a month (family benefits and orphan pensions excluded); full conditions below | 2026 | LIR art. 154ter; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| CISSM (minimum wage credit) | EUR 81 a month on monthly gross EUR 1,800 to 3,000; 81 / 600 x (3,600 - gross) from 3,000 to 3,600; nil from 3,600 | 2026 | LIR art. 139quater; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Pension | 8.50% employee, 8.50% employer | 2026 | https://ccss.public.lu/dam-assets/publications/2026/ccss-20260116-avis-80-99-fr-de.pdf |
| Pension, State statutory financing | Global rate 25.5% for 2026–2032; State pays one third and the ordinary employee/employer split the remaining charge equally (arts. 238–240) | 2026 | https://data.legilux.public.lu/filestore/eli/etat/leg/code/securite_sociale/20260101/fr/pdf/eli-etat-leg-code-securite_sociale-20260101-fr-pdf.pdf |
| Pension, State share; computed | Computed: 25.5% / 3 = 8.50%. This is additional State financing, not an employer cost | 2026 | https://data.legilux.public.lu/filestore/eli/etat/leg/code/securite_sociale/20260101/fr/pdf/eli-etat-leg-code-securite_sociale-20260101-fr-pdf.pdf |
| Sickness, benefits in kind | 2.80% employee, 2.80% employer | 2026 | https://ccss.public.lu/dam-assets/publications/2026/ccss-20260116-avis-80-99-fr-de.pdf; https://data.legilux.public.lu/filestore/eli/etat/leg/code/securite_sociale/20260101/fr/pdf/eli-etat-leg-code-securite_sociale-20260101-fr-pdf.pdf |
| Sickness, cash benefit surcharge | 0.25% employee, 0.25% employer (only insured persons entitled to cash sickness benefit) | 2026 | https://ccss.public.lu/dam-assets/publications/2026/ccss-20260116-avis-80-99-fr-de.pdf; https://data.legilux.public.lu/filestore/eli/etat/leg/code/securite_sociale/20260101/fr/pdf/eli-etat-leg-code-securite_sociale-20260101-fr-pdf.pdf |
| Dependency insurance | 1.40%, employee only, on pay less a quarter of the SSM; no minimum or ceiling | 2026 | https://ccss.public.lu/dam-assets/publications/2026/ccss-20260116-avis-80-99-fr-de.pdf; https://data.legilux.public.lu/filestore/eli/etat/leg/code/securite_sociale/20260101/fr/pdf/eli-etat-leg-code-securite_sociale-20260101-fr-pdf.pdf |
| Dependency abatement | EUR 675.93 a month (1 January 2026); EUR 692.83 from 1 June 2026 | 2026 | https://ccss.public.lu/dam-assets/publications/2026/ccss-20260116-avis-80-99-fr-de.pdf (1 January); https://ccss.public.lu/dam-assets/publications/2026/ccss-20260814-avis-80-99.pdf (1 June) |
| Accident insurance | 0.65% employer only at bonus-malus factor 1.00 (0.5525% at 0.85 up to 0.975% at 1.50) | 2026 | https://ccss.public.lu/dam-assets/publications/2026/ccss-20260116-avis-80-99-fr-de.pdf |
| Mutualité des employeurs (MDE) | Class 1 0.23%, class 2 0.95%, class 3 1.56%, class 4 2.66% (employer only, by financial absenteeism rate) | 2026 | https://ccss.public.lu/dam-assets/publications/2026/ccss-20260116-avis-80-99-fr-de.pdf; https://data.legilux.public.lu/filestore/eli/etat/leg/code/securite_sociale/20260101/fr/pdf/eli-etat-leg-code-securite_sociale-20260101-fr-pdf.pdf |
| Occupational health (STM) | 0.14%, private employers using the multi-sector service | 2026 | https://ccss.public.lu/dam-assets/publications/2026/ccss-20260116-avis-80-99-fr-de.pdf |
| Family benefits | 1.70%, public sector employers only | 2026 | https://ccss.public.lu/dam-assets/publications/2026/ccss-20260116-avis-80-99-fr-de.pdf |
| SSM, unskilled, 18 and over | EUR 2,703.74 a month (1 January 2026); EUR 2,771.33 from 1 June 2026 | 2026 | https://ccss.public.lu/fr/parametres-sociaux.html |
| Contribution minimum | Equal to the SSM; 80% at 17 to 18 and 75% at 15 to 17: EUR 2,162.99 and EUR 2,027.80 from 1 January 2026, EUR 2,217.06 and EUR 2,078.49 from 1 June 2026 | 2026 | CCSS notices of 16 January and 14 August 2026; https://ccss.public.lu/dam-assets/publications/2026/ccss-20260116-avis-80-99-fr-de.pdf ; https://ccss.public.lu/dam-assets/publications/2026/ccss-20260814-avis-80-99.pdf |
| Contribution ceiling (5 x SSM) | EUR 13,518.68 a month (1 January 2026); EUR 13,856.63 from 1 June 2026 | 2026 | https://ccss.public.lu/fr/parametres-sociaux.html; https://ccss.public.lu/dam-assets/publications/2026/ccss-20260814-avis-80-99.pdf |

The ceiling from 1 June 2026 is **EUR 13,856.63**. Computed reconciliation: the unrounded parameter product (279.30 x 9.9224 x 5) reproduces the published ceiling; it is not a separately proved CCSS rounding algorithm. Five times the rounded SSM gives EUR 13,856.65, which is not the CCSS figure. The same pattern holds in January: 5 x 2,703.74 = 13,518.70, but the CCSS publishes 13,518.68.

## The taxable base

**Contributions base.** Classify each actual pay element before applying a rate. CCSS's remuneration table charges ordinary base pay and monthly cash supplements across the listed risks. Unenhanced overtime pay is included for sickness benefits in kind and dependency, but excluded from cash sickness, MDE, pension, accident and STM; overtime premiums are excluded. Non-monthly bonuses/benefits in kind enter sickness benefits in kind, pension, accident, dependency and STM, but not cash sickness or MDE. The specified unemployment-replacement pay is excluded from accident and STM. Pension/accident have their own replacement-income exceptions; do not cap every risk on one undifferentiated gross figure. The sickness, pension and accident minima use the unqualified adult SSM with statutory age/apprentice exceptions; part-time minima are reduced against a normal 173 hours. Their five-SSM annual cap is adjusted to the actual affiliation period, with the published monthly values used for a normal full month. Multiple occupations and annual ceilings may require regularisation. Dependency uses the art. 33 base without that minimum or ceiling, less the quarter-SSM abatement; below 150 declared hours per employer/calendar month prorate that abatement by hours / 173. It is not a fiscal deduction. [CSS arts. 29–39, 155–158, 238–241, 376–377 and the 2016 abatement regulation](https://data.legilux.public.lu/filestore/eli/etat/leg/code/securite_sociale/20260101/fr/pdf/eli-etat-leg-code-securite_sociale-20260101-fr-pdf.pdf); [actual risk-by-risk table](https://ccss.public.lu/fr/employeurs/secteur-prive/remuneration.html).

**Employer and benefit populations.** The cash-sickness surcharge is confined to insured persons entitled to cash sickness benefit: CSS art. 15 includes the specified art. 1 categories and the under-68 condition, with its pension/incapacity ending provisions. Do not infer entitlement from the rate table alone. MDE has statutory public-employer/household and qualifying pre-2009 insurance exemptions. Its financial-absenteeism ratio uses reimbursements over the relevant contribution base, with the listed exclusions, over the three exercises preceding the contribution year by one year. The class boundaries are below 0.65%, 0.65% to below 1.60%, 1.60% to below 2.50%, and at least 2.50%. A genuinely new affiliate (less than twelve months of base in that observation period) starts in class 2; a continuation of an existing enterprise is not new. Use the actual notification, annual class and accident factor. STM and public-family rates apply only to their stated employer populations. [CSS art. 15, arts. 52–56 and MDE statutes arts. 1–8](https://data.legilux.public.lu/filestore/eli/etat/leg/code/securite_sociale/20260101/fr/pdf/eli-etat-leg-code-securite_sociale-20260101-fr-pdf.pdf).

**Contribution rounding.** CSS art. 428 rounds each individual contribution to cents: fractions at least EUR 0.005 round up, smaller fractions down. The unchanged example workpapers below use their stated ordinary-pay inputs; they do not establish another employee's risk coverage or annual cap.

**Withholding base, step by step.**

1. Start from gross pay for the month, including benefits in kind.
2. Deduct permitted employee pension and sickness contributions, including a cash surcharge only where applicable, exempt pay, and qualifying personal supplementary-pension contributions (art. 110 no. 3: annual EUR 1,200 cap; the scheme's legal qualification must be established). Mandatory foreign contributions require the specified bilateral/multilateral social-security instrument. Contributions relating to exempt pay are not generally deductible: the statutory exception concerns exempt overtime/night/Sunday/holiday supplements, not exempt ordinary overtime pay. The **dependency contribution is not deducted**. These are actual allowable deductions, not a presumption that every pension plan qualifies.
3. Deduct the deduction shown on the tax card (art. 139 LIR; regulation of 20 December 2024, art. 3(1) no. 3).
4. Round down to a multiple of EUR 5. This is R. The monthly scale in Mémorial A 590 is set on monthly pay "arrondi au multiple inférieur de 5 EUR".
5. Apply the monthly formula for the class: rate x R minus the deduction for the band. Round down to 10 cents. This is I.
6. Add the employment fund surcharge: I x 1.07 through R of EUR 12,585 (classes 1/1a) or EUR 25,085 (class 2); above that use I + I x 0.09 minus EUR 77.65, 73.78 or 155.30 respectively. Round down to EUR 0.10 again. A final monthly tax below EUR 1 is zero. This does not extinguish a refundable credit.
7. Subtract the monthly CIS and CI-CO2 (annual amount / 12, rounded up to the cent, art. 154quater(2) LIR), the CISSM where due, and the CIM where the card carries it. The employer pays these to the employee through payroll and offsets them against tax withheld; if the credits exceed the tax, the employer pays the excess to the employee (arts. 139quater, 154ter and 154quater LIR; regulation of 20 December 2024, art. 3(5) and (6)).

The monthly scale already includes one twelfth of the EUR 540 and EUR 480 lump sums (art. 138(2) LIR), so do not deduct them again.

**CIS and CI-CO2 conditions and payroll calculation.** The employee must have art. 95/95a income taxable by Luxembourg and be personally compulsorily affiliated for it to a Luxembourg or specified foreign social-security regime. Each credit is allowed once over all wages, for the eligible income period, and cannot be cumulated with its independent/pension counterpart. Calculate only with the required card entry. Gross includes benefits and exemptions; art. 134 foreign-exempt pay enters payroll calculations where the employer knows its amount. At each payment use all available and foreseeable information (including known bonuses, indexation and entry/exit) to project annual gross; floor that annual gross to euros. Monthly gross x 12 is the stable-pay illustration, not a universal substitute for known annual pay. Apply the annual bands, then divide by 12 for monthly or 300 for daily credits and round up to cents. At the last payment regularise all that employer's payments in the same year, including its CIS-NON card periods, subject to the annual caps of EUR 600 and EUR 216 from 2026. Prior payments remain provisional. No credit below annual/monthly/daily gross EUR 936 / 78 / 3.12 or from EUR 80,000 / 6,667 / 267. The published EUR 3,500 / EUR 47.50 example is expressly dated 1 January 2025; its pension, dependency and CO2 amounts are not 2026 parameters. [Full art. 154quater](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf); [2026 rates and populations](https://impotsdirects.public.lu/fr/az/c/credit-impot-salaries/cis2026.html); [19 October 2026 employer circular, printed date controlling the differently dated filename](https://impotsdirects.public.lu/content/dam/acd/fr/archive/newsletter/2026/lir-154quater-1-du-19102025.pdf).

**CISSM and CIM.** CISSM requires the actual Luxembourg taxing right, compulsory affiliation and card/population conditions of art. 139quater. Use actual whole-month/full-time gross; for part-month/part-time employment calculate the fictive equivalent from actual gross / paid hours x whole-month full-time hours, then prorate the credit. Include the stated emoluments/exemptions; nonperiodic pay up to EUR 3,000 a year is excluded except pay replacing ordinary remuneration. Round the credit up to cents and offset/refund through the prescribed employer mechanism. A negative wage and a net-pay contract have their regulatory treatment; the credit is not retained by the employer. CIM additionally requires an unmarried taxpayer in art. 119 no. 2 b, a request and the card entry; it is not available where both parents live with the child in one household. For part-year entitlement use full months; apply the allowance reduction and, with several children, the lowest relevant allowances. Child and class eligibility are independently established inputs. CISSM implementing conditions are read with the [2019 regulation](https://legilux.public.lu/eli/etat/leg/rgd/2019/04/26/a279/jo), [2021 agency incorporation](https://legilux.public.lu/eli/etat/leg/rgd/2021/12/17/a911/jo) and [2022 threshold amendment, effective 2023](https://legilux.public.lu/eli/etat/leg/rgd/2022/12/23/a659/jo). [Arts. 139quater and 154ter](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

**Part-month ordinary pay.** For the annex’s incomplete monthly period of n working days, keep the period semi-net unrounded, convert it by x 25 / n, floor the monthly equivalent to EUR 5, use the monthly formula, divide its unmajorated tax by 25 and floor to cents. Apply the daily fund calculation (7%, or above EUR 503.40 in classes 1/1a and EUR 1,003.40 in class 2, I x 0.09 minus 3.106 / 2.9512 / 6.212 respectively), floor to cents, disregard daily tax below EUR 0.04, multiply by n and floor the period withholding to EUR 0.10. Period credits follow their own statutory fractions. A monthly period is deemed 25 working days; actual pay-period classification and the regulation’s working-day rules matter. [A590 art. 4 and annex part 6.1](https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2024/12/20/a590/jo/fr/pdfa/eli-etat-leg-rgd-2024-12-20-a590-jo-fr-pdfa.pdf).

**Non-periodic pay (bonus, 13th month).** Do not run it through the monthly formula. Before choosing either branch, exclude constant-rate secondary-card remuneration from this scale method and reduce each pay component to semi-net using its permitted actual deductions. Deduct the full annual card deduction from ordinary pay, applying a negative excess to the bonus; allocate other permitted deductions to the pay they concern. Project ordinary annual pay from the last normal pay period, plus earlier nonperiodic pay when its sum exceeds EUR 250, excluding extraordinary pay. For a bonus in the first pay period use the last period of the previous year; replace an abnormally low/high last period with the closest preceding normal period. After more than one pay period has elapsed, annualisation of ordinary pay already served may instead be used only if it gives lower withholding. Use 300 working days for a wage-year conversion. These common prerequisites govern both branches below.

1. After those permitted semi-net deductions, round the bonus down to a multiple of EUR 5 if it relates to a monthly pay period (EUR 50 for a yearly period, EUR 0.20 for a daily one) (regulation of 20 December 2024, art. 3(3)).
2. If annual ordinary semi-net pay is EUR 60,000 or less and the semi-net bonus is under EUR 5,600: withholding = the rounded semi-net bonus x the published percentage in the table "Taux de la retenue sur les rémunérations non périodiques" in Mémorial A 590, read at the employee's class and BOTH the ordinary-pay and bonus table echelons at or below the respective semi-net amounts. Use the published table rate, not an invented general rate-rounding formula (regulation, arts. 1(1) no. 3 and 2(2); RGD9January1974 art. 32(3)).
3. Otherwise (annual ordinary semi-net pay over EUR 60,000, or a semi-net bonus of EUR 5,600 or more), calculate T(annual ordinary pay + bonus) - T(annual ordinary pay), flooring each annual input to EUR 50. T is the annual **wage** scale for the card class, including its fund calculation, euro rounding and under-EUR 12 rule; it is not simply art. 118 on gross wages. [Art. 141 and A590 arts. 2–3/annex](https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2024/12/20/a590/jo/fr/pdfa/eli-etat-leg-rgd-2024-12-20-a590-jo-fr-pdfa.pdf).
4. Round the withholding down to EUR 0.10 for a monthly period (regulation, art. 3(4)).

Non-periodic pay up to EUR 3,000 a year in total is left out of CISSM gross except where it replaces ordinary remuneration (art. 139quater(2)). Extraordinary pay under art. 132 LIR (for example severance above the exempt amount) has its own rules in art. 141(2) and is outside this skill.

## Deadlines and filing

| Obligation | Deadline | Source |
|---|---|---|
| Employer registration with the CCSS | Within 8 days of the first employee starting | Guichet.lu, déclaration d'entrée |
| Declaration of entry (each new employee) | Within 8 days of the start | Guichet.lu, déclaration d'entrée |
| Declaration of exit (each leaver) | Within 8 days of the end of the contract; the exit date is the last day of the working relationship or of the legal notice period | CCSS, engager du personnel |
| Monthly pay and hours declaration to the CCSS | Each month, for the previous month | CCSS, rémunération |
| CCSS account statement | Issued two months after the month charged (March contributions on the May statement); pay within 10 days of issue | CCSS, facturation |
| Withholding declaration and payment (MyGuichet.lu) | Monthly withholding of EUR 750 or more: by the 10th of the next month. EUR 75 inclusive to below 750: quarterly, by the 10th after the quarter. Under EUR 75: yearly, by 10 January | Guichet.lu, retenue d'impôt |
| Electronic salary statements (extraits de compte salaire) | Before 1 March of the following year (2026 pay: before 1 March 2027) | Guichet.lu, extrait de compte salaire |

For the tax thresholds use withholding after bonified credits but before annual excess-withholding refunds. The 2009 coordinated procedure expressly permits a shorter period; when the period shortens, outstanding tax for the old period must be declared separately on the first shorter deadline. Its specific ministerial frequency powers do not establish a granted exception for an employer. A zero-withholding period still needs a return; cessation relieves that duty only on request. Paper/model references in that old coordination are not a 2026 schema: current official instructions describe electronic filing. [Procedure arts. 13–15](https://impotsdirects.public.lu/dam-assets/fr/archive/newsletter/2009/nl_210109/RGD_du_27_d__cembre_1974_concernant_la_proc__dure_de_la_retenue_d__imp__t_sur_les_salaires_et_les_pensions.pdf), [current intervals](https://impotsdirects.public.lu/fr/az/v/versement.html), [current filing guidance](https://guichet.public.lu/fr/entreprises/ressources-humaines/remuneration/fiche-retenue-impot/retenue-impot.html). CCSS salary reporting uses actual paid hours, not automatically 173; the paper salary list must be returned within ten days of receipt and checked/corrected. During sickness/maternity no exit is made while the absence is indemnified by a sickness fund. Annual extracts cover all the employer’s pay for one fiscal year/debtor and allow prescribed correction/cancellation; the deadline above does not prove a live accepted submission.

## Penalties and interest

- **Late CCSS payment:** ordinary interest is 0.6% per full calendar month from the first day of the first month after due date; fractions of months are ignored. A CCSS-granted payment plan carries the regulatory reduced 0.0% rate, with ordinary interest restored on failure to meet its deadlines. Partial payments go first to interest; accrued interest does not itself bear interest. This is not a late wage-withholding tax rate.
- **Unpaid CCSS statements:** after 4 unpaid monthly statements, the CCSS starts forced recovery (CCSS, facturation).
- **Late declaration of entry:** official Guichet guidance states EUR 50 per month beyond a 30-day tolerance, capped at EUR 2,500. CSS art. 445 makes the employer administrative fine discretionary within that ceiling; an actual charge is not awarded merely from the example policy.
- **Late withholding declaration:** the regulation invokes general-tax-law §168(2) supplements and §202 coercive penalties; ACD states a supplement of up to 10%. Its astreinte guidance requires a final compliance deadline, a previously specified amount and written notification. These are conditional administration powers, not an automatic combined charge.
- **Tax-interest boundary:** the original 0.6% tax-interest reference concerns ACD's assessed-tax/advance wording. This Guide does not apply that rate automatically to a late wage-withholding payment; that particular charge remains non-usable here. The independently supported CCSS 0.6% rule above remains operative for its own population.
- **Wrong withholding:** art. 136(4) responsibility includes retained tax; liability for tax that should have been withheld has the non-attributability exception stated above. Art. 136(5) separately limits direct employee enforcement. Do not infer an actual tax or penalty assessment.

## Cross-border points

- Preserve the nonresident/frontier topic (France, Belgium and Germany; arts. 157bis/157ter): apply an actual issued card and independently established Luxembourg taxing right. This payroll method does not determine a residence category or election. See `lu-cross-border`.
- Workdays abroad and treaty allocation need their actual applicable rules and facts. Apply established exemption/card instructions; no treaty day threshold or exemption is awarded here. See `lu-cross-border`.
- The original EU Regulation 883/2004, 25%, under-50% telework and A1 topics remain specifically outside this calculation's coverage determination. Those numerical references are non-operational here; they do not establish a framework-agreement entitlement or an applicable state. Establish the actual competent-system/A1 decision and covered risks independently before applying Luxembourg charges; no foreign-coverage award is made. See `lu-cross-border` and `luxembourg-social-contributions`.
- Impatriates (art. 115 no. 13b) remain a specific eligibility/exemption-execution boundary. The label does not itself reduce the taxable base; only an independently established allowable exemption/card instruction enters this ordinary calculation. See `lu-cross-border`.

## Worked examples

The following are conditional illustrations. In addition to the original stated inputs, the actual card/class, cash-sickness entitlement, social coverage, applicable employer notifications and full-year credit projection must support the chosen branches. The original presumed annual gross of EUR 72,000 is a modelling premise, not a finding that no other pay is known. No actual client credit, tax or net-payment award is inferred; both complete arithmetic blocks are preserved unchanged.

Both examples use July 2026 pay, so the 1 June 2026 parameters apply: ceiling EUR 13,856.63 (not reached) and dependency abatement EUR 692.83. The employer is in the private sector, uses the STM, has accident factor 1.00 (0.65%) and MDE class 2 (0.95%). The employee works full time, has no extra card deductions and no benefits in kind.

### Example 1: class 1 employee on EUR 6,000 a month

**Contributions.** Pension 8.5% = 510.00. Sickness 2.8% = 168.00. Cash surcharge 0.25% = 15.00. Dependency 1.4% x (6,000 - 692.83) = 1.4% x 5,307.17 = 74.30. Employee contributions: 767.30.

**Withholding.** Semi-net = 6,000 - 510 - 168 - 15 = 5,307.00. Rounded down to EUR 5: R = 5,305. Class 1, 39% band: 0.39 x 5,305 - 1,052.775 = 1,016.175, rounded down to 10 cents = 1,016.10. R is under EUR 12,585, so the surcharge is 7%: 1,016.10 x 1.07 = 1,087.227, rounded down to 1,087.20. The printed monthly scale in Mémorial A 590 shows the same figure at EUR 5,305 (class 1: 1,087.2).

**Credits.** Presumed annual gross = 72,000. CIS = 600 - (72,000 - 40,000) x 0.015 = 120 a year, 10.00 a month. CI-CO2 = 216 - 32,000 x 0.0054 = 43.20 a year, 3.60 a month. No CISSM (gross is over EUR 3,600). Net withholding = 1,087.20 - 13.60 = 1,073.60.

**Net pay** = 6,000 - 767.30 - 1,073.60 = **EUR 4,159.10**.

**Employer cost.** Pension 510.00 + sickness 168.00 + cash surcharge 15.00 + accident 39.00 + occupational health 8.40 + MDE 57.00 = 797.40. Total cost = **EUR 6,797.40**.

```oa-check
name: LU class 1, EUR 6,000 a month, July 2026
inputs:
  gross: 6000
  abatement: 692.83
  ceiling: 13856.63
steps:
  - base: min(gross, ceiling)
  - pension_ee: base * 0.085
  - sick_ee: base * 0.028
  - cash_ee: base * 0.0025
  - dependency: round((gross - abatement) * 0.014, 2)
  - ee_contrib: pension_ee + sick_ee + cash_ee + dependency
  - semi_net: gross - pension_ee - sick_ee - cash_ee
  - r: floor(semi_net / 5) * 5
  - tax_raw: floor((0.39 * r - 1052.775) * 10) / 10
  - tax_surcharged: floor(tax_raw * 1.07 * 10) / 10
  - cis_month: ceil((600 - (gross * 12 - 40000) * 0.015) / 12 * 100) / 100
  - co2_month: ceil((216 - (gross * 12 - 40000) * 0.0054) / 12 * 100) / 100
  - withholding: tax_surcharged - cis_month - co2_month
  - net_pay: gross - ee_contrib - withholding
  - er_contrib: base * 0.085 + base * 0.028 + base * 0.0025 + base * 0.0065 + base * 0.0014 + base * 0.0095
  - employer_cost: gross + er_contrib
expected:
  ee_contrib: 767.30
  r: 5305
  tax_surcharged: 1087.20
  withholding: 1073.60
  net_pay: 4159.10
  er_contrib: 797.40
  employer_cost: 6797.40
```

### Example 2: class 2 employee on the same pay

Contributions do not depend on the tax class, so they are the same: 767.30 for the employee and 797.40 for the employer. The semi-net and R are also the same: R = 5,305.

**Withholding.** Class 2, 20% band (EUR 5,280 to 5,655): 0.20 x 5,305 - 687.65 = 373.35, rounded down to 10 cents = 373.30. R is under EUR 25,085, so the surcharge is 7%: 373.30 x 1.07 = 399.431, rounded down to 399.40 (the printed scale at EUR 5,305 shows 399.4 for class 2). CIS and CI-CO2 are the same as in Example 1 (13.60). Net withholding = 399.40 - 13.60 = 385.80.

**Net pay** = 6,000 - 767.30 - 385.80 = **EUR 4,846.90**. Class 2 leaves the employee EUR 687.80 a month better off than class 1 on the same gross. Employer cost is unchanged at EUR 6,797.40.

The edge case: when both spouses taxed jointly earn salaries, art. 137(2)(b) LIR leaves the withholding on the second salary to a grand-ducal regulation, and the tax card shows the result. Use the card; never apply the full class 2 table to both jobs.

```oa-check
name: LU class 2, EUR 6,000 a month, July 2026
inputs:
  gross: 6000
  abatement: 692.83
steps:
  - pension_ee: gross * 0.085
  - sick_ee: gross * 0.028
  - cash_ee: gross * 0.0025
  - dependency: round((gross - abatement) * 0.014, 2)
  - ee_contrib: pension_ee + sick_ee + cash_ee + dependency
  - r: floor((gross - pension_ee - sick_ee - cash_ee) / 5) * 5
  - tax_raw: floor((0.20 * r - 687.65) * 10) / 10
  - tax_surcharged: floor(tax_raw * 1.07 * 10) / 10
  - credits: 10.00 + 3.60
  - withholding: tax_surcharged - credits
  - net_pay: gross - ee_contrib - withholding
  - gain_vs_class_1: net_pay - 4159.10
expected:
  tax_raw: 373.30
  tax_surcharged: 399.40
  withholding: 385.80
  net_pay: 4846.90
  gain_vs_class_1: 687.80
```

## Ask the client first

1. What does the employee's electronic tax card show: class, any tax rate, extra deductions, and the CIS entry? No card means class 1 at 33% or more.
2. Which pay month? Before 1 June 2026 use SSM 2,703.74, ceiling 13,518.68 and abatement 675.93; from 1 June use 2,771.33, 13,856.63 and 692.83.
3. Which MDE class and accident bonus-malus factor has the employer been notified? Is it public or private sector, and does it use the STM?
4. Does the employee live outside Luxembourg, work days abroad, or hold an A1 for another state?
5. Is there pay beyond basic salary: bonus, 13th month, benefits in kind, a company car?
6. Does the employee work full time? Part-time pay changes the CISSM and the dependency abatement.

## Sources

| Source | URL | Read on |
|---|---|---|
| LIR, consolidated text in force on 1 January 2026 (ACD): arts. 107, 110, 113, 118 to 121, 136 to 139quater, 154ter, 154quater | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| Règlement grand-ducal of 20 December 2024 publishing the withholding scales (Mémorial A 590 of 24 December 2024): arts. 1 to 4, monthly scale, non-periodic pay rates, automated-calculation formulas; applies from tax year 2025, in force | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2024/12/20/a590/jo/fr/pdfa/eli-etat-leg-rgd-2024-12-20-a590-jo-fr-pdfa.pdf | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| Read for ACD current listing of scales applicable from 2025 (no universal amendment-absence claim) | https://impotsdirects.public.lu/fr/baremes.html | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| Historical informational workbook pointer; not newly read or required for the linked authentic A590 formulas | https://impotsdirects.public.lu/dam-assets/fr/baremes/bareme-2025-format-excel.xlsx | 2026-10-23 |
| ACD, calcul d'une rémunération mensuelle nette (worked example at 1 January 2025: EUR 5 rounding, CIS on monthly gross x 12) | https://impotsdirects.public.lu/fr/salpens/calcul_rem.html | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| ACD, CIS and CI-CO2 from tax year 2026 | https://impotsdirects.public.lu/fr/az/c/credit-impot-salaries/cis2026.html | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| ACD, fonds pour l'emploi | https://impotsdirects.public.lu/fr/az/f/fond_empl.html | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| ACD, prélèvements supplémentaires (late filing supplement, interest) | https://impotsdirects.public.lu/fr/az/p/prelev.html | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| CCSS, avis aux employeurs, taux de cotisation au 01.01.2026 (16 January 2026) | https://ccss.public.lu/dam-assets/publications/2026/ccss-20260116-avis-80-99-fr-de.pdf | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| CCSS, avis aux employeurs, minima et maximum cotisables au 01.06.2026 (14 August 2026; dependency abatement EUR 692.83) | https://ccss.public.lu/dam-assets/publications/2026/ccss-20260814-avis-80-99.pdf | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| CCSS, paramètres sociaux (rates 2014 to 2026; SSM, minimum and ceiling from 1 June 2026) | https://ccss.public.lu/fr/parametres-sociaux.html | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| CCSS, facturation (statement, 10 days, 0.6% interest) | https://ccss.public.lu/fr/employeurs/secteur-prive/facturation.html | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| CCSS, engager du personnel (declaration of exit within 8 days) | https://ccss.public.lu/fr/employeurs/secteur-prive/engager-personnel.html | 2026-12-05 (selected scope); 2026-10-27 (historical review) |
| Code de la sécurité sociale, arts. 238 and 239 (pension financing, State share) | https://data.legilux.public.lu/filestore/eli/etat/leg/code/securite_sociale/20260101/fr/pdf/eli-etat-leg-code-securite_sociale-20260101-fr-pdf.pdf | 2026-12-05 (selected scope); 2026-10-27 (historical review) |
| CCSS, rémunération (monthly declaration of pay and hours) | https://ccss.public.lu/fr/employeurs/secteur-prive/remuneration.html | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| Guichet.lu, retenue d'impôt sur les salaires | https://guichet.public.lu/fr/entreprises/ressources-humaines/remuneration/fiche-retenue-impot/retenue-impot.html | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| Guichet.lu, extrait de compte salaire ou pension | https://guichet.public.lu/fr/entreprises/ressources-humaines/remuneration/fiche-retenue-impot/extrait-compte-salaire-pension.html | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| Guichet.lu, déclaration d'entrée | https://guichet.public.lu/fr/entreprises/ressources-humaines/securite-sociale/declaration-entree.html | 2026-12-05 (selected scope); 2026-10-23 (historical review) |
| Read for employer payroll CIS/CI-CO2 projection, rounding and final-pay regularisation; printed 19 October 2026 | https://impotsdirects.public.lu/content/dam/acd/fr/archive/newsletter/2026/lir-154quater-1-du-19102025.pdf | 2026-12-05 |
| Read for 2009 coordinated RGD9January1974 ordinary/bonus definitions only, jointly with current LIR/A590 | https://impotsdirects.public.lu/dam-assets/fr/archive/newsletter/2009/nl_210109/RGD_du_9_janvier_1974_relatif____la_d__termination_de_la_retenue_d__imp__t_sur_les_salaires_et_les_pensions_pdf.pdf | 2026-12-05 |
| Read for 2009 coordinated RGD27December1974 declaration/payment framework, jointly with current ACD/Guichet instructions | https://impotsdirects.public.lu/dam-assets/fr/archive/newsletter/2009/nl_210109/RGD_du_27_d__cembre_1974_concernant_la_proc__dure_de_la_retenue_d__imp__t_sur_les_salaires_et_les_pensions.pdf | 2026-12-05 |
| Read for current withholding payment intervals | https://impotsdirects.public.lu/fr/az/v/versement.html | 2026-12-05 |
| Read for CISSM full ordinary implementation, agency incorporation and amended threshold effects | https://legilux.public.lu/eli/etat/leg/rgd/2019/04/26/a279/jo; https://legilux.public.lu/eli/etat/leg/rgd/2021/12/17/a911/jo; https://legilux.public.lu/eli/etat/leg/rgd/2022/12/23/a659/jo | 2026-12-05 (completed PIT scope reused) |
| Read for June2026 qualified/unqualified parameter table; no worker-qualification award | https://igss.gouvernement.lu/dam-assets/publications/param%C3%A8tres-sociaux/2026/par-soc-202606.pdf | 2026-12-05 |

Not yet confirmed (specific non-usable outputs): an actual worker's qualified/unqualified wage classification, the unproved January skilled-minimum amount, special flat-regime execution, crossborder/treaty/A1/impatriate eligibility, a granted deadline extension or actual portal/schema availability, and an automatic 0.6% late-withholding tax charge. The June IGSS table actually prints an 18-and-over qualified parameter of 120% (the original SSM plus 20% topic), EUR 3,325.59; that does not establish a worker's qualification or replace the CSS ordinary unqualified contribution-minimum rule. [Read June parameters](https://igss.gouvernement.lu/dam-assets/publications/param%C3%A8tres-sociaux/2026/par-soc-202606.pdf). The Guide states its source editions; informative 2009/2026 coordinations are not a certificate that every later amendment is absent.

> Contributed by OpenAccountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-06. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `luxembourg-payroll` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/luxembourg-payroll. If neither is available, confirm every figure against the official source pages cited above before relying on it.
