---
name: luxembourg-income-tax
description: "Luxembourg resident personal income tax for 2026: full progressive scale, classes 1/1a/2, statutory rounding, employment-fund surcharge, self-employed credits, business costs, depreciation, compulsory contributions, Form 100, annual adjustment and advances. Trigger on impôt sur le revenu, indépendant, modèle 100, barème, classe d'impôt. Includes employee/pension credits, assessment eligibility and ordinary deductions; specific boundaries cover social/VAT determinations and delegated specialist applications."
version: 0.9
jurisdiction: LU
tax_year: 2026
last_updated: 2026-12-05
depends_on:
  - income-tax-workflow-base
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
type: computation
---

# Luxembourg personal income tax: residents and the self-employed (2026)

Compute the resident's annual income tax using the full scale below, the confirmed class, statutory rounding and applicable credits. Collect residence, family situation, all income, expense evidence, CCSS component statements and payments first. Unknown inputs stay unresolved; do not invent a tax class, VAT status or business-use percentage.

## Who this applies to

Residents have their fiscal domicile or habitual stay in Luxembourg and are taxed on domestic and foreign income (LIR art. 2). The income year is the calendar year (art. 1). This Guide covers individuals, including sole operators in trade, farming/forestry and liberal professions; salary, pensions, investment, rent and miscellaneous income remain separate categories (art. 10). [LIR](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

| Class | Eligibility and computation | Source |
|---|---|---|
| 1 | Anyone outside 1a and 2; apply the scale to adjusted taxable income | LIR arts. 119–120; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 1a | Unless in class 2: widowed; entitled to the child tax reduction under arts. 122–123; or completed the 64th year at the start of the year. Apply the scale to income reduced by one quarter of its complement to EUR 79,380, subject to maximum incremental rates of 39% for EUR 51,804–117,450, then 40%, 41%, 42% for the remaining upper bands | LIR arts. 119, 120bis; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 2 | Jointly taxed under arts. 3/3bis; or widowed within the preceding three years; or divorced/judicially or legally separated within those years, without using that concession during the preceding five years. Twice the unrounded scale tax on half the adjusted taxable income; apply art. 124 to the resulting class-2 tax | LIR arts. 119, 121, 124; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |

**Joint assessment and elections.** Article 3 covers resident spouses married at the year's start who are not separated under a legal provision or judicial dispensation; spouses marrying during the year; and spouses becoming resident during the year who meet that separation condition. The article 3(d) resident/non-resident branch instead requires their joint request, at least 90% of household professional income taxable in Luxembourg and the non-resident spouse's annual income documents. Do not infer any of these facts from the bank account. Registered partners under article 3bis need a joint request, a partnership throughout the tax year and a shared home throughout that year; the statutory rules also cover becoming resident. For this collective assessment, article 3bis applies articles 4–155bis except its stated exclusions, including article 48(2)–(3) and articles 136–145. It does not turn the partnership certificate alone into a joint-tax award.

For article 3ter individual assessment, obtain the joint request and allocation choice by 31 December of the following year. An election submitted before or during the tax year may be changed by that deadline; after the deadline it is irrevocable. Ordinary individual assessment uses class 1 and the statutory half allocations of common child relief. Under the income-reallocation alternative, use the expressly requested amount; absent an explicit amount the statute reallocates equally. Do not invent an election or a spouse's income. [LIR arts. 3, 3bis, 3ter](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

**Child-related class gateway.** Articles 122–123 cover descendants, a spouse's children even after the marriage ends, adopted children and their descendants, and children durably taken into the home; jointly assessed spouses/partners count both persons' children. Establish an actual article 123 household child who was under 21 at the year's start, an older child continuously in full-time professional studies lasting more than one year, or the specified older child receiving continued disability family benefit. A temporary stay elsewhere counts only under the statutory non-essentially-lucrative-occupation condition. The detailed delegated application of that condition is not supplied as an employment-income safe harbour here.

If the child opens a right to the specified family benefit, higher-education aid or volunteer aid for the year, the tax reduction is already integrated into that benefit, even if it exceeds the parent's tax. Otherwise, on request after year-end, the EUR 922.50 relief is limited to tax due, through assessment or the qualifying employee/pension annual-adjustment route; it is not a second benefit or an unconditional refundable payment. Establish the actual benefit/aid evidence without awarding the underlying social/student entitlement.

A child belongs to only one household for a year. On a permanent change, use the household receiving the first family-benefit payment for that year; if paid directly to the adult child or under article 122(3), use the household at year-start, birth/adoption or commencement of the taxpayer's liability. Non-separated married/partnered children have their own household even if under 21 and sharing another person's home; a person with children forms a household with those children even in another taxpayer's dwelling. For alternating residence with joint parental authority, retain the prior-year household unless it expressly renounces relief to the other parent; after a prior joint/individual-spouse household or neither parent's household, obtain the parents' joint designation. Delegated supplementary allocation cases require independent determination, not an invented tie-breaker. Do not also claim article 127 maintenance/education costs for a child already giving rise to this reduction. [LIR arts. 122–123](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

## Rates, bands and thresholds

LIR art. 118 in force for 2026 retains the scale applicable from 2025. The cumulative column is **computed, unrounded tariff arithmetic**, not the assessed basic tax. Round adjusted taxable income down to a multiple of EUR 50 before applying the tariff; then round the class tax down to a whole euro and treat a basic tax below EUR 12 as zero (arts. 124, 126). [LIR](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

| Taxable income (EUR) | Rate | Source |
|---|---|---|
| 0 to 13,230 | 0% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 13,230 to 15,435 | 8% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 15,435 to 17,640 | 9% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 17,640 to 19,845 | 10% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 19,845 to 22,050 | 11% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 22,050 to 24,255 | 12% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 24,255 to 26,550 | 14% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 26,550 to 28,845 | 16% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 28,845 to 31,140 | 18% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 31,140 to 33,435 | 20% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 33,435 to 35,730 | 22% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 35,730 to 38,025 | 24% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 38,025 to 40,320 | 26% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 40,320 to 42,615 | 28% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 42,615 to 44,910 | 30% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 44,910 to 47,205 | 32% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 47,205 to 49,500 | 34% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 49,500 to 51,795 | 36% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 51,795 to 54,090 | 38% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 54,090 to 117,450 | 39% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 117,450 to 176,160 | 40% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 176,160 to 234,870 | 41% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| above 234,870 | 42% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |

**Computed cumulative tariff worksheet.** These unrounded running totals reuse the literal bands and rates immediately above; they are not assessed tax or a replacement for checking those operands.

| Top of band (EUR) | Computed cumulative tax (EUR) | Source |
|---|---|---|
| 0 to 13,230 | 0.00 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 13,230 to 15,435 | 176.40 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 15,435 to 17,640 | 374.85 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 17,640 to 19,845 | 595.35 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 19,845 to 22,050 | 837.90 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 22,050 to 24,255 | 1,102.50 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 24,255 to 26,550 | 1,423.80 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 26,550 to 28,845 | 1,791.00 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 28,845 to 31,140 | 2,204.10 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 31,140 to 33,435 | 2,663.10 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 33,435 to 35,730 | 3,168.00 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 35,730 to 38,025 | 3,718.80 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 38,025 to 40,320 | 4,315.50 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 40,320 to 42,615 | 4,958.10 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 42,615 to 44,910 | 5,646.60 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 44,910 to 47,205 | 6,381.00 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 47,205 to 49,500 | 7,161.30 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 49,500 to 51,795 | 7,987.50 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 51,795 to 54,090 | 8,859.60 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 54,090 to 117,450 | 33,570.00 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 117,450 to 176,160 | 57,054.00 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 176,160 to 234,870 | 81,125.10 (computed) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |

**Employment fund:** 7% on basic income tax; the 9% rate applies to the tax attributable to the slice of adjusted taxable income above EUR 150,000 (classes 1/1a) or EUR 300,000 (class 2). It does not reprice all tax at 9% on crossing the boundary. Law of 30 June 1976 art. 6(1), as amended by law of 21 December 2012 art. 5: [2026 statutory collection, p. 419](https://igss.gouvernement.lu/dam-assets/publications/code-de-la-s%C3%A9curit%C3%A9-sociale/css2026.pdf), [enacted amendment](https://impotsdirects.public.lu/content/dam/acd/fr/legislation/legi12/M__morial_A_-_N___270_du_28_d__cembre_2012.pdf). The ACD's short [summary](https://impotsdirects.public.lu/fr/az/f/fond_empl.html) omits the slice condition; the statute controls.

**Self-employed credits (LIR art. 152ter).** Luxembourg must have the taxing right over the professional profit, with personal compulsory affiliation to a Luxembourg or qualifying treaty social-security scheme. Each credit is granted once for all self-employed income. A second spousal credit requires qualifying spouse-helper affiliation. Do not cumulate with employee or pensioner credits; simultaneous entitlements are regularised on assessment. [LIR](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

| Annual net profit, including art. 134 exempt profit | CII | Self-employed CI-CO2 | Source |
|---|---|---|---|
| Below EUR 936 | EUR 300 | None | LIR art. 152ter; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| EUR 936–11,265 | EUR 300 + (profit − 936) × 0.029 | EUR 216 | LIR art. 152ter; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| EUR 11,266–40,000 | EUR 600 | EUR 216 | LIR art. 152ter; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| EUR 40,001–79,999 | EUR 600 − (profit − 40,000) × 0.015 | EUR 216 − (profit − 40,000) × 0.0054 | LIR art. 152ter; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| From EUR 80,000 | None | None | LIR art. 152ter; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |

These are annual amounts limited to the qualifying activity period, with monthly amounts equal to annual amounts divided by 12 and rounding upward to the next cent. They are credited and refundable only through assessment; insufficient tax does not extinguish the balance (art. 152ter(2)–(4)). [LIR](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

**Salary and pension credits.** For the CIS and employee CI-CO2, article 154quater requires salary under article 95/95a taxable in Luxembourg and personal compulsory affiliation for that salary to Luxembourg social security or a qualifying international-instrument scheme. Each applies once to all salary income, not once per employer. Do not cumulate with CII or CIP; regularise overlapping categories on assessment. The annual CIS bands are EUR 936–11,265: 300 + (gross salary − 936) × 0.029; EUR 11,266–40,000: 600; EUR 40,001–79,999: 600 − (gross salary − 40,000) × 0.015. No CIS below EUR 936 or from EUR 80,000. Employee CI-CO2 is EUR 216 for EUR 936–40,000, then 216 − (gross salary − 40,000) × 0.0054 for EUR 40,001–79,999, and none outside those limits. Include the article 134 exempt salary for the relevant income measure. [LIR art. 154quater](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

CIP and pensioner CI-CO2 under article 154quinquies instead require qualifying article 96(1)(1)/(2) pension income, Luxembourg's taxing right and the specified personal compulsory affiliation. The CIP is EUR 300 for annual pension EUR 300–935; from EUR 936–11,265 it is 300 + (pension − 936) × 0.029; EUR 11,266–40,000: 600; EUR 40,001–79,999: 600 − (pension − 40,000) × 0.015; none below EUR 300 or from EUR 80,000. Pensioner CI-CO2 starts at EUR 300, not the employee's EUR 936: EUR 216 through EUR 40,000, then the same 0.0054 phase-out through EUR 79,999. Include article 134 exempt pension income, and apply each credit once across pensions. [LIR art. 154quinquies](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

The employee/pension annual amounts are divided by 12 for monthly amounts and by 300 for daily amounts, rounded upward to a cent and restricted to the eligible period. The statutes specify the corresponding lower income tests (salary EUR 936/78/3.12; pension EUR 300/25/1) and upper tests (EUR 80,000/6,667/267). Ordinary payroll/pension payment requires the proper withholding card and duly performed withholding; the statutes separately regulate no-card and multiple-category assessment regularisation, article 137(5) household employment and article 137(5a) temporary-agency populations. Do not infer a flat-tax regime or a card from an employer name. These are the printed whole-euro bands; an income falling strictly between adjacent printed endpoints is not assigned an invented rounding rule here.

**2026 overlapping-category regularisation.** Apply the ACD's 19 October 2026 instruction separately for each taxpayer, including each jointly assessed spouse. For each eligible salary, pension and independent-profit category, include article 134 exempt income, count its qualifying months and divide its annual category income by that count to obtain average monthly income. Annualise that average to calculate the relevant monthly credit. Allocate each calendar month only once: the category with the highest average takes all its qualifying months, the next takes only remaining eligible months, and so on. For equal averages, give priority to the longer eligible period. Multiply each category's monthly credit by its allocated months and sum; reconcile CIS/CIP already paid. A positive recovery of overpaid credits below EUR 12 is not collected, separately for each spouse. Do not add three full annual credits or allocate months by whichever credit gives the largest refund. [ACD implementation, sections 1–3 and annex](https://impotsdirects.public.lu/dam-assets/fr/archive/newsletter/2026/lir-152ter-1-154quater-2-154quinquies-2-du-19102026.pdf).

**CISSM.** Article 139quater requires eligible Luxembourg-taxable salary, the withholding-card gateway and personal compulsory affiliation. For a full month at full time, its monthly gross-pay base includes emoluments and benefits, including article 115 exemptions; non-periodic income is excluded only while its annual sum does not exceed EUR 3,000 and it does not replace ordinary pay. CISSM is EUR 81 for EUR 1,800–3,000 and 81 / 600 × (3,600 − monthly gross) above that through the EUR 3,600 cut-off; none below EUR 1,800 or from EUR 3,600. Round upward to a cent. For a shorter or part-time month, compute fictitious full-time monthly gross as actual monthly gross divided by actually remunerated hours, multiplied by the hours for which the same employee would have been remunerated for a full month at full time. Calculate CISSM on that fictitious gross, then multiply by actually remunerated hours divided by those full-month/full-time remunerated hours; round upward to a cent. Establish both hour measures from the actual contract/pay record, without inventing a universal monthly-hours denominator. Ordinary payment is exclusively through duly performed card-based employer withholding; article 139quater(5)/(5a)/(6) separately addresses CCSS, temporary-agency and requested post-year ACD payment populations. Apply it monthly irrespective of pay frequency, offset against withholding for the month's final pay period and refund an excess through the employer; it is additional to an agreed net-of-tax/social salary. The employer's return reports both withholding and credits and settles the net balance. Aggregate the CCSS household-employment credits or agency mission-contract credits within their respective monthly statutory cap. The CISSM is distinct from the annual CIS/CO2 regularisation above. [LIR art. 139quater](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf); [2019 implementing regulation](https://legilux.public.lu/eli/etat/leg/rgd/2019/04/26/a279/jo), [2021 agency amendment](https://legilux.public.lu/eli/etat/leg/rgd/2021/12/17/a911/jo), [2022 threshold amendment](https://legilux.public.lu/eli/etat/leg/rgd/2022/12/23/a659/jo).

## The base

Use a working paper showing receipts and allowable costs by category, net business profit, other net income, special expenses, abatements, adjusted taxable income, class tax, surcharge, credits and payments. Bank receipts alone do not establish the correct taxable year or complete profit.

1. Separate the eight income categories in art. 10. For business costs, art. 45 permits expenses caused exclusively by the business and excludes costs connected with exempt income. Private household/lifestyle costs, gifts outside special-expense rules, personal income/wealth tax and statutory fines/penalties are excluded under art. 12. Pay to the operator or jointly taxed spouse is excluded under art. 48(3). [LIR](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).
2. Use invoices, contracts and a documented allocation to establish business expenditure. Merchant names do not prove deductibility. Hold mixed car/phone/internet/home-office costs and meals until the business component and private element have been established. No flat entertainment percentage, dedicated-room test or automatic deduction follows from a bank label. Do not apply a deduction until the actual business/private facts and evidence establish it.
3. Deduct qualifying compulsory contributions as special expenses: employee health/pension; self-employed health/accident/pension (art. 110(1)–(2)). Contributions related to exempt income are excluded, subject to the employee salary-supplement exception in art. 110(1). Dependency insurance is not in these deductible components. Split the CCSS statement; do not deduct the whole payment automatically. [LIR](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).
4. The EUR 480 minimum for the special expenses enumerated in art. 113(1) is separate from compulsory contributions. It is a minimum for that basket, not an additional deduction on top of larger actual expenses. Prorate for whole months of tax liability when less than a full year. For jointly taxed spouses each earning salary, art. 113(2) provides the separate-forfait rule and limits the lower earner's amount; sole-earner example 2 uses EUR 480. [LIR](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).
5. Apply the ordinary expense, special-expense, loss and abatement rules below only after their conditions and actual balances have been established; a bank payment alone is not eligibility evidence.
6. Round the adjusted taxable base down to EUR 50; calculate the class tax; round it down to EUR 1 (zero below EUR 12); apply the statutory surcharge; then the applicable credits and established withholding/advances. [LIR arts. 124, 126, 152ter](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).


**Employment, pension and investment expense minimums.** Article 107 gives EUR 540 for employment expenses other than commuting, EUR 300 for pensions and EUR 25 for investment income. For part-year tax liability use EUR 45/25/2 per whole liable month. Different categories each receive their applicable minimum; jointly assessed spouses each receiving the relevant category can double it, and one spouse's forfait may be combined with the other's actual expenses. Cap the employment forfait at receipts after the commuting deduction, and each other forfait at that category's receipts. No delegated rental or special occupational forfait is awarded here. [LIR art. 107](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

**Employee commuting.** Article 105bis uses published straight-line commune-centre distance units, regardless of transport chosen, and the habitual/preponderant home where there is more than one. Disregard the first four units; for a distance above four through 30 units use EUR 99 for each remaining unit, capped at EUR 2,574 above 30. A change of home or work increases the deduction only if the units increase, effective at the start of that month. Prorate by whole liable months for part-year liability; qualifying jointly taxed employee spouses each receive their deduction. It covers all commuting expenses and cannot exceed receipts. Actual published units and the delegated multiple-workplace, irregular-period and absence rules must be established; this is not a road-kilometre or self-employed commuting calculator. Article 46(9) separately delegates the self-employed rule and prohibits creating a loss; no amount under that delegation is supplied here. [LIR arts. 105bis, 46(9)](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

**Special expenses and caps.** Article 109 applies only where the amount is not already a business or income-acquisition expense. Article 109(1)(1) requires an annuity/permanent charge under a particular obligation, unconnected with exempt income. Payments to article 12(2) family-maintenance recipients qualify only when stipulated on a property transfer and not excessive relative to its value; consideration-backed lifetime payments constituted after 31 December 1959 are limited to 50%, and divorce payments instead follow article 109bis. Debt interest shares its EUR 672 annual cap with article 111(1)(a)/(b) insurance/mutual contributions; this is not EUR 672 for each product, and that cap is not imposed on all annuities or article 110(4) contributions. Apply the statutory additions for the jointly assessed spouse and qualifying children, whole-month proration and exempt-income restriction. The specific interest-cap exception for an allottee's inheritance-balancing loan requires the qualifying business/agricultural succession under the cited articles 37/72; no actual exception is awarded here. Article 109bis divorce maintenance is capped at EUR 24,000 per former spouse, prorated by whole months: mutual-consent divorce, judicial divorce pronounced after 31 December 1997, and the pre-1998 judicial-divorce joint irrevocable annual-request branch are distinct. Do not assume a transfer to an ex-spouse qualifies. [LIR arts. 109–109bis](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

Article 111 requires a qualifying Luxembourg/EU-authorised insurer, recognised mutual or approved Luxembourg/EU home-saving fund and the specified covered person (taxpayer, spouse/partner or article 122 child). Home-saving must finance the owner's personal home construction/acquisition/maintenance/repair/transformation (including land), integrated solar installation, or repayment of obligations for those purposes. Its life-insurance minimum ten-year/actuarial conditions, loan-link exclusion and exceptions, and investment-linked death-cover tests apply; a bank debit does not prove them. For investment-linked life cover, use the statutory 60% regular-premium/death-cover test with at least five annual premiums or the 130%-of-paid-premiums alternative. Home-saving has a separate EUR 1,344 cap where the relevant youngest adult is 18–40 at the year's start, otherwise EUR 672; the spouse addition requires article 3 joint assessment and child additions require article 122 relief, with the family/month rules. Using matured home-saving funds for a purpose outside article 111(1)(c) bars contributions made after that date under other home-saving contracts in subsequent years; the exception requires a contract concluded before 31 December 2021 and a beneficiary under 18 when the matured funds were allocated. Cancellation, surrender, transfer or misuse that destroys prior deductibility triggers rectification; the home-saving cancellation exceptions are death, permanent incapacity for work or cancellation more than ten years after subscription. Higher delegated single-premium relief is not supplied. [LIR art. 111](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

Articles 111bis/111ter share a EUR 4,500 annual cap for qualifying individual pension-saving/registered Luxembourg-subaccount PEPP arrangements, reduced proportionately for whole months without tax liability; joint spouses have individual caps. Establish the approved product/provider, at least ten-year deferral, permitted age-60-to-75 payment window and permitted capital, monthly lifetime annuity, annual-withdrawal or combined design. Death before maturity permits restitution to the beneficiary. Retain the provider compliance statement with the year's incoming-payment amount where required. Early-release invalidity/severe-illness exceptions require their own statutory evidence and do not establish the tax treatment of a withdrawal here. Neither a merchant name nor this cap proves product qualification. Compare the actual eligible article 113 basket with its EUR 480 minimum; do not add both. [LIR arts. 111bis–111ter, 113](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

**Losses.** Article 114 permits eligible business, agricultural/forestry and liberal-profession losses from the seventeen preceding closed business periods only to the extent not already offset, deducted or used against a qualifying rehabilitation gain. Require regular accounts for the loss year and the same taxpayer; its natural-person inheritance-successor exception is separate. Use oldest losses first. Losses from periods closed between 1 January 1991 and 31 December 2016 have no time limit under article 114(3); establish the remaining balance and original vintage. The ACD states that carryback is not admitted. [LIR art. 114](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf); [ACD loss guidance](https://impotsdirects.public.lu/fr/az/r/report_perte.html).

**Extra-professional abatement.** Under article 129b, jointly taxed spouses may have EUR 4,500 (or EUR 2,250 each in its article 3ter(2) individual branch). Establish either both spouses' qualifying professional income and compulsory affiliation, a qualifying business/liberal-profession spouse with the other qualifying spouse-helper, or the requested professional/pension branch where the pension began less than 36 months before the year's start. Apply it once per couple, whole-month amounts EUR 375/187.50 and the relevant professional-income cap after article 110(1)/(2), the article 113 minimum and the relevant article 130 abatement. A marriage or the original sole-earner case does not establish the helper/pension facts. [LIR art. 129b](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

**Extraordinary and child costs.** On request, article 127 requires an actual unusual, unavoidable material/legal/moral burden relative to income, wealth and family circumstances, not already deducted elsewhere. Only the part above the applicable normal-burden percentage of taxable income is an abatement; use the matrix below and actual class/child-relief count. A half child relief counts as a full relief for this matrix. Where the taxpayer has designated exempt income, article 127(5)'s proportionate limitation and its implementing scope must be established; no unrestricted full-cost deduction is assumed. No delegated standard medical/disability/other forfait is supplied here. Article 127bis concerns a non-household child under 21 or an older child continuously in full-time professional studies lasting more than one year, with the taxpayer mainly bearing the qualifying maintenance/education costs; no relief where both parents live with the child or where the child's net income reaches 60% of the social minimum wage. For a taxpayer other than the parents, intervention is not necessary where the parents have the means to fulfil their obligations. The cap is EUR 5,424 per child/year, without duplicate article 127 relief. Its delegated 'mainly borne' application and the relevant SSM are independently established inputs, not supplied awards. [LIR arts. 127–127bis](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

**Article 127 normal-burden matrix.** The income-band labels follow the printed statute; no new next-cent boundary or rounding rule is supplied at a shared printed endpoint. The first percentage column is class 1 without the child-relief qualification; the remaining columns are the statutory class-1-with-child-relief/class-1a/class-2 population, by number of child reliefs. Apply it to qualifying costs, not ordinary child maintenance already governed by articles 122/127bis.

| Taxable income (EUR) | Class 1 | Other specified class: 0 children | 1 | 2 | 3 | 4 | 5 | Source |
|---|---|---|---|---|---|---|---|---|
| Below 10,000 | 2% | 0% | 0% | 0% | 0% | 0% | 0% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 10,000 to 20,000 | 4% | 2% | 0% | 0% | 0% | 0% | 0% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 20,000 to 30,000 | 6% | 4% | 2% | 0% | 0% | 0% | 0% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 30,000 to 40,000 | 7% | 6% | 4% | 2% | 0% | 0% | 0% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 40,000 to 50,000 | 8% | 7% | 5% | 3% | 1% | 0% | 0% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| 50,000 to 60,000 | 9% | 8% | 6% | 4% | 2% | 0% | 0% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Above 60,000 | 10% | 9% | 7% | 5% | 3% | 1% | 0% | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |

**Single-parent credit.** Article 154ter requires the article 119(2)(b) class-1a/qualifying-child population, a request, and the parents not both living with the child in the same home. CIM is EUR 3,504 below adjusted taxable income EUR 60,000; EUR 3,504 − (adjusted taxable income − 60,000) × 0.0612 from EUR 60,000 through EUR 105,000; EUR 750 above EUR 105,000. Prorate for whole liable months. Reduce it by 50% of the child's relevant allowances above EUR 2,712 annually/EUR 226 monthly, excluding orphan pensions and family benefits; for several children use the lowest allowance per child. It is refundable, through the proper card-based payroll/pension route or post-year assessment/annual-adjustment route according to the statutory population. No household/benefit/request fact is presumed from a payment label. [LIR art. 154ter](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

**Depreciation.** Under art. 32(1)–(2), divide the remaining net acquisition/production value less salvage value evenly over the remaining usual life, established from the asset's type and use; do not invent a statutory laptop/car rate. For tangible owner-used assets other than buildings, art. 32(3) caps declining balance at the lower of three times straight-line and 30%; exclusively scientific/technical research equipment has the four-times/40% limits. Article 30 requires normal depreciation to be deducted; article 29 caps total depreciation and write-downs at cost less salvage, subject to its specified reinvestment exceptions. Article 32(4) and the 3 December 1969 implementing regulation require a fixed-asset schedule recording acquisition/construction date, cost, usual useful life and annual depreciation. A separate schedule is unnecessary where those data already appear in the accounts. Verify the actual entries; saying 'booked on declining balance' alone does not establish all four fields. [Required entry schedule](https://legilux.public.lu/eli/etat/leg/rgd/1969/12/03/n2/jo). Switching from declining balance to linear is permitted (mandatory on extraordinary depreciation); switching from linear/deferred to declining balance is prohibited (art. 32(5)). [LIR](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

Art. 34 allows immediate depreciation for a useful life no longer than one year, or an owner-used independently functional asset costing no more than EUR 870; it excludes assets acquired with a business or autonomous business part. Test the functional asset, not an artificial invoice split. Acquisition cost includes transport, assembly and customs, less discounts/direct acquisition grants; include irrecoverable VAT and exclude deductible input VAT. Depreciation begins when the acquired asset is economically available, or a self-built asset is ready; actual payment/immediate use does not determine that date. [LIR art. 34](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf), [circular 34/1 pp. 3–4, historic franc threshold superseded by current art. 34](https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/circulaire-lir-n-34-1-du-19-juin-1998.pdf).

**Bank descriptions and destinations.** These are intake cues only; confirm direction, counterparty, invoice, ownership and economic nature before populating the working paper.

| Original pattern group | Working-paper destination / required evidence |
|---|---|
| Client VIREMENT/VIR/ÜBERWEISUNG/TRANSFER/PAIEMENT FACTURE; HONORAIRES/FEES/PRESTATIONS; Stripe, PayPal, Wise; Upwork/Fiverr/Malt/Toptal | Reconcile invoices, gross customer receipts, platform fees and VAT separately; never treat the net payout as complete turnover automatically |
| SALAIRE/TRAITEMENT/GEHALT/PAYROLL; LOYER REÇU/MIETE; INTÉRÊTS/ZINSEN/DIVIDENDE | Separate employment, rental and investment categories; obtain annual certificates |
| REMBOURSEMENT IMPÔT/ACD REFUND; AIDE/SUBVENTION/GRANT | Establish what is refunded or subsidised; capital-acquisition grant reduces asset cost where directly linked; other grant treatment needs confirmation |
| Office rent, RC Pro, fiduciaire/accountant/audit, legal/notary, supplies, marketing, training/CPD/conference, professional/chamber dues, bank/payment fees, postage | Business-causation and exclusions test above, not automatic deductibility |
| Google/Microsoft, Adobe/Canva/Figma/Notion/Slack/Zoom, Anthropic/OpenAI/GitHub/Atlassian/Dropbox; domain/hosting/AWS/OVH; perpetual software licence | Establish subscription versus acquired asset and business purpose |
| Enovos/Creos/Leo/electricity/water; Post/Tango/Orange/mobile; fuel/parking/vignette; flights/hotels/rail/bus/taxi | Document purpose and mixed-use component; commuting and home-office outcomes held |
| Restaurant/client meal; Cactus/Auchan/Delhaize/groceries; drawings; amende/pénalité; ACD/impôt/avance | Establish nature; apply exclusions/holds above; income-tax advances belong in payments, not expenses |
| CCSS; TVA; own-account/internal transfer; loan repayment; cash withdrawal | Reconcile statements and split components/principal/interest; cash movement alone cannot establish a deduction |
| Laptop/printer/scanner/furniture/chair/car | Asset register; cost, ownership, functional unit, availability, useful life, private share and method |

BCEE/Spuerkeess, BIL, BGL, ING and Revolut/Wise formats and French/German labels are parsing cues only. Keep original statement, currency and reconciliation; the former deterministic classifier, default assumptions, duplicate glossary and spreadsheet layout are not legal evidence.

## Deadlines and filing

| Item | Rule | Source |
|---|---|---|
| Form 100 | Assessment taxpayers use modèle 100; eligible filers use MyGuichet with LuxTrust, alternatively PDF through MyGuichet or printed forms by post/office letterbox; ordinary email is not accepted | https://impotsdirects.public.lu/fr/formulaires/pers_physiques.html |
| Annual return | 31 December of the following year: for 2026, 31 December 2027 (derived date). Also respect specific ACD correspondence deadlines | https://impotsdirects.public.lu/fr/az/d/delais/depot.html |
| Annual adjustment | Form 163 R for resident employees/pensioners; 163 NR is the non-resident form. Taxpayers subject to assessment use Form 100. The forms actually inspected on 27 November cover 2025 and give 31 December 2026; no live 2026 schema is established, and a 2025 form is not a 2026 return | https://impotsdirects.public.lu/fr/formulaires/decompte_annuel.html |
| Quarterly advances | 10 March, 10 June, 10 September, 10 December; normally one quarter of the last assessed tax after withholding. Probable current-year tax can replace it; a substantiated request requires adjustment and ACD can adjust of its own motion | LIR art. 135; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Assessment balance | Round the balance down to a whole euro; ordinarily pay within one month of notification, excluding the notification day. Article 154(2) separately makes the article 117(3) case and already-due unpaid advances immediately payable; do not extend them by a new month | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |

**Assessment selection.** Under articles 153 and the implementing regulation, assess salary/pension/other withholding populations where any applicable trigger is met: actual unrounded taxable income above EUR 100,000; other net non-withheld income above EUR 600 after the specified abatement references; taxable capital income above EUR 1,500; the article 3(d) joint-assessment population; or director's fees above EUR 1,500. The statute retains references to articles 128/128bis although those articles are marked repealed; this does not create a new deduction. Salary/pension cumulation has the separate EUR 36,000 class-1/2 and EUR 30,000 class-1a thresholds. Cumulation means simultaneous distinct remunerations with at least one positive-net supplementary remuneration; a simple change of employer or non-overlapping retirement is not enough, nor two payments from the same payer counted as distinct incomes. The regulation also covers specified withholding-exempt remuneration, including its foreign-payer branch. Apply its assessment-base exclusions and first-applicable-trigger ordering; do not test a rounded adjusted base against these limits. [LIR art. 153](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf); [ACD resident selection](https://impotsdirects.public.lu/fr/az/i/impot_assiet_revenu.html); [LG-A57](https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/lg-a-57-du-1912024.pdf); [2008 threshold amendment](https://impotsdirects.public.lu/dam-assets/fr/legislation/legi08/Loi_du_19_d__cembre_2008_portant_modification_de_certaines_dispositions_en_mati__re_des_imp__ts_directs.pdf).

Other statutory request/mandatory branches remain relevant: the director/capital/loss/qualifying foreign-retention request routes, ACD's request for a return, partners' joint request and individual-reallocation elections. Flat-taxed article 137(3)/(4)/(5)/(5a) pay is normally excluded under the 2021 regulation; a request to include article 137(5)/(5a) pay must include all such pay of the taxpayer and jointly assessed spouse, also in the specified article 3ter(3) branch. Do not use a foreign payer or flat-tax label as a blanket exemption. For an assessment within article 153(1)(2), where the relevant other net income exceeds EUR 600, if withholding income is mainly salary/pension and that other net income is below EUR 1,200, article 153(5) supplies its separate EUR 1,200-minus-other-income adjustment; the EUR 600 filing trigger and that adjustment are different tests. Voluntary assessment under article 153(4) uses a complete return by 31 December following the year; it is not a request under a different procedural refund provision. [LIR art. 153](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf); [2021 regulation](https://legilux.public.lu/eli/etat/leg/rgd/2021/12/17/a913/jo); [LG-A57](https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/lg-a-57-du-1912024.pdf).

Reconcile only the article 154 credits/payments actually applicable to the assessment. Its part-year refund restriction and documented annual-resident-equivalent request, capital-withholding refund restriction subject to article 149(4a), offset/refund mechanics and article 3ter(3) responsibility rule are separate conditions; neither this Guide nor a withholding entry creates an unconditional refund. [LIR art. 154](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

## Penalties and interest

ACD may impose a late-filing supplement up to 10% of the tax. For an astreinte, it first gives a final deadline and the announced amount, then fixes that amount if no response; refusal can lead to estimated assessment. No EUR 25,000 fine or automatic combined penalty is supplied. [ACD](https://impotsdirects.public.lu/fr/az/p/prelev.html).

Late-payment interest is 0.6% monthly at the due date, including late advances and late-filing supplements. Requested payment extensions can carry 0.1%/0.2% monthly interest. Missing a plan instalment makes full-rate interest due on the outstanding balance from that missed date; full rate also applies if the request was late or the granted extension exceeds three years. This calculation does not supply an enforcement appeal, waiver or litigation outcome. [ACD](https://impotsdirects.public.lu/fr/az/p/prelev.html).

## Cross-border points

Residency is not established by a bank address. Non-residents are taxable only on domestic income under art. 2(3), with special rules outside this computation. Residents' treaty-exempt income with a progression clause enters a fictitious base to set the global rate, but extraordinary foreign exempt income is excluded from that rate under art. 134(2). [LIR](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf).

For non-resident classes/assimilation and the 90% option, historical 34-day treaty thresholds, frontier workers, impatriates and multi-state social security/telework: use `lu-cross-border`; no outcome is authorised here. The corresponding outcome is not supplied here; establish the specified facts and applicable independent rules before using it.

## Two worked examples that recompute

Original 2026 inputs are unchanged. Retain the original no-advances/no-other-income premise as an illustration input; it is not a factual finding about a live taxpayer. These estimates show the retained rules and statutory basic-tax rounding, subject to confirmation of all stated eligibility facts and deductions; reconcile withholding/payments and the assessment before filing.

### Example 1: single self-employed consultant, class 1

Age 40, single, no children. Full-year qualifying activity/compulsory affiliation; profit EUR 60,000, paid compulsory deductible CCSS components EUR 13,000, separate dependency EUR 750, no other special expenses. Dependency is not deducted. Base = 60,000 − 13,000 − 480 = 46,520 → EUR 46,500. Raw tariff = 5,646.60 + 1,590 × 32% = 6,155.40; art. 124 basic tax = 6,155. Surcharge = 430.85; CII = 300 and CI-CO2 = 108. Result = **EUR 6,177.85** (computed). With no advances or withholding, the balance to pay is rounded down to EUR 6,177 (art. 154(2)).

```oa-check
name: LU class 1 original 2026 consultant with statutory rounding
inputs:
  profit: 60000
  contributions: 13000
  dependency: 750
  forfait: 480
steps:
  - taxable: floor((profit - contributions - forfait) / 50) * 50
  - raw_tax: 5646.60 + (taxable - 44910) * 0.32
  - tax: floor(raw_tax)
  - surcharge: round(tax * 0.07, 2)
  - cii: 600 - (profit - 40000) * 0.015
  - co2: 216 - (profit - 40000) * 0.0054
  - payable: tax + surcharge - cii - co2
expected:
  taxable: 46500
  raw_tax: 6155.40
  tax: 6155
  surcharge: 430.85
  cii: 300
  co2: 108
  payable: 6177.85
```

### Example 2: married sole earner, class 2, equipment

Original facts: jointly taxed spouses, sole self-employed engineer, profit before depreciation EUR 92,000, equipment EUR 12,000 net of deductible VAT put into service and available on 1 January 2026, useful life five years, booked on declining balance; monitor EUR 450 net of deductible VAT that day; paid deductible compulsory CCSS EUR 19,000. No spouse-helper activity or other abatement facts are supplied.

The statutory cap calculation is min(3 × 20%, 30%) = 30%; the proposed charge is EUR 3,600 and monitor write-off EUR 450. **Conditional arithmetic only:** no actual deductible charge or filing result is supplied. Article 32(4) regulation-compliant bookkeeping and the monitor's independent functionality have not been established for these original facts; the required acquisition date, cost, useful-life and annual-charge entries must actually appear in a schedule or the accounts, rather than be presumed from 'booked on declining balance'.

If those charges and the absence of another abatement are established: profit 87,950; base 87,950 − 19,000 − 480 = 68,470 → 68,450; half 34,225; raw half-tax 2,836.90; double 5,673.80 → whole-euro class tax 5,673; surcharge 397.11; profit exceeds the credit cut-off; conditional result **EUR 6,070.11**. Do not round each half separately. The former second-half acquisition variant (EUR 1,800) is held; its timing convention is not proven.

```oa-check
name: LU class 2 original 2026 inputs - conditional arithmetic only
inputs:
  profit_before_dep: 92000
  equipment: 12000
  life: 5
  monitor: 450
  contributions: 19000
  forfait: 480
steps:
  - db_rate: min(3 / life, 0.30)
  - depreciation: equipment * db_rate
  - profit: profit_before_dep - depreciation - monitor
  - taxable: floor((profit - contributions - forfait) / 50) * 50
  - half: taxable / 2
  - tax_half: 2663.10 + (half - 33435) * 0.22
  - raw_tax: tax_half * 2
  - tax: floor(raw_tax)
  - surcharge: round(tax * 0.07, 2)
  - payable: tax + surcharge
expected:
  depreciation: 3600
  profit: 87950
  taxable: 68450
  raw_tax: 5673.80
  tax: 5673
  surcharge: 397.11
  payable: 6070.11
```

**Historical cases retained with their original years and inputs:**

| Original case | Disposition |
|---|---|
| 15/03/2025 BCEE, STUDIO KREBS SARL, FACT 2025-003, +EUR 1,170; historical test 7 assumes 17% VAT | Arithmetic 1,170 / 1.17 = 1,000, difference 170. VAT eligibility/year/rate is not proven here; non-usable hold. The corresponding outcome is not supplied here; establish the specified facts and applicable independent rules before using it. |
| 01/04/2025 BIL, Adobe Creative Cloud AVR, −EUR 29.99 | No automatic deduction: business causation, invoice and VAT recovery must be established. Non-usable hold. The corresponding outcome is not supplied here; establish the specified facts and applicable independent rules before using it. |
| 22/04/2025 BGL, Restaurant Clairelune, déjeuner client, −EUR 85 | No invented entertainment percentage or automatic private-own-meal rule. Non-usable hold. The corresponding outcome is not supplied here; establish the specified facts and applicable independent rules before using it. |
| 10/01/2025 BCEE, CCSS indépendant T4 2024, −EUR 2,909.34; historical test 8 | Obtain the period-specific component statement, exempt-income position and timing; do not move the entire amount into deductions. Non-usable hold. The corresponding outcome is not supplied here; establish the specified facts and applicable independent rules before using it. |
| 03/06/2025 BGL, Apple Store Luxembourg, MacBook Pro, −EUR 1,899 | Cost/VAT, business/private use, useful life and method are missing; do not invent a depreciation rate. Non-usable hold. The corresponding outcome is not supplied here; establish the specified facts and applicable independent rules before using it. |
| 15/05/2025 BIL, internal savings transfer, −EUR 2,000 | Reconcile both accounts; identify as internal movement only once matched, without creating profit or a deduction. |
| Historical example 7/test 1: 2025 class 1 adjusted taxable income EUR 45,000 | Raw tariff 5,675.40 → basic 5,675; 7% surcharge 397.25; pre-credit total EUR 6,072.25 (computed). |
| Historical test 2: class 1 EUR 13,230 | Rounded base EUR 13,200; basic tax and surcharge zero (computed). |
| Historical test 3: class 1 EUR 60,000 | Raw tariff 11,164.50 → basic 11,164; surcharge 781.48; pre-credit total EUR 11,945.48 (computed). |
| Historical test 4: class 1 EUR 150,000 | Basic tax 46,590; surcharge 3,261.30; pre-credit total EUR 49,851.30 (computed). No whole-tax jump to 9% above the boundary. |
| Historical test 5: monthly employee gross EUR 4,000 (2025 and Jan–May 2026 variants) | Both original contribution estimates are non-usable holds, not interchangeable tax years. The corresponding outcome is not supplied here; establish the specified facts and applicable independent rules before using it. |
| Historical test 6: annual 2025 professional income EUR 60,000; later March 2026 monthly variant EUR 5,000 | Original income/year inputs retained. Dependency bases/abatements and amounts require year/month-specific proof; non-usable hold. The corresponding outcome is not supplied here; establish the specified facts and applicable independent rules before using it. |

## Ask the client first

Obtain residence and work locations for the whole year; age, children and family changes/elections; income in every category and country; invoices, asset register and mixed-use evidence; VAT status; CCSS components and dates; prior assessment, withholding, advance notices and payment dates. Read existing records first and ask only for missing facts. Preserve an unresolved-item list and do not finalise a case affected by a hold.

| Held current/historical topic | Destination and reason |
|---|---|
| Employee/pension/family credits, expense forfaits and travel | The ordinary rules are supplied above. Published commune-distance inputs and special travel/extraordinary-cost forfait applications are not supplied; no actual award follows from a bank label. |
| Employee/employer/self-employed CCSS rates, totals, accident factor, MDE classes/thresholds, STM, cash-benefit cover, SSM unskilled/skilled, ceiling/minimum, uncapped dependency, Jan–Apr/May 2025 and Jan–May/June 2026 changes, voluntary cover | `luxembourg-social-contributions`; no single-rate/default-factor estimate authorised. The corresponding outcome is not supplied here; establish the specified facts and applicable independent rules before using it. |
| VAT franchise, tolerance, registration and national rates, sales/input/foreign VAT and return payments | `luxembourg-vat-return`; former turnover-only registration/default-VAT assumptions are not proven. The corresponding outcome is not supplied here; establish the specified facts and applicable independent rules before using it. |
| Deferred depreciation, extraordinary write-down, exclusive-research equipment, sale/leaseback, building components (lifts/heating/sanitary/lighting/air-conditioning/IT cabling), half-year acquisition convention and self-employed commuting | Ordinary linear depreciation and the statutory declining-balance ceiling remain above. This Guide supplies no deferred-method election/execution, actual extraordinary-loss or research qualification, sale/leaseback or component charge, half-year convention or delegated self-employed commuting amount. Those outcomes are excluded, not presumed available or unavailable. |
| Losses (including pre-2017), interest/insurance/pension savings and family/extra-professional abatements | Ordinary statutory rules and caps are supplied above. Actual loss balances, qualified products, household/benefit evidence, helper or recent-pension facts and delegated extraordinary-cost applications remain required inputs; no default allowance is inserted. |
| Companies/partnerships/holdings, property or substantial-share gains, participative premium, options/profit-sharing, arrears/enforcement | Specialist outcome outside this resident sole-operator computation; use `lu-corporate-tax` where relevant. The corresponding outcome is not supplied here; establish the specified facts and applicable independent rules before using it. |

## Sources

| Source and passage actually read | URL | Read on |
|---|---|---|
| ACD 2026 coordinated LIR (updated 8 May): arts. 1–2, 10, 12, 31–34, 45, 48, 107, 110, 113–114, 118–124, 126, 129b, 134–135, 152ter–153. Read operative conditions, including those moved to explicit holds; this is an informative, non-authentic coordinated reference text | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf | 2026-11-27 |
| 2026 statutory collection, p. 419, law of 30 June 1976 art. 6(1), Read for the surcharge slice and thresholds | https://igss.gouvernement.lu/dam-assets/publications/code-de-la-s%C3%A9curit%C3%A9-sociale/css2026.pdf | 2026-11-27 |
| Enacted law of 21 December 2012 art. 5: Read for the surcharge amendment and commencement | https://impotsdirects.public.lu/content/dam/acd/fr/legislation/legi12/M__morial_A_-_N___270_du_28_d__cembre_2012.pdf | 2026-11-27 |
| ACD employment-fund summary, Read for the rate wording; statutory slice condition prevails | https://impotsdirects.public.lu/fr/az/f/fond_empl.html | 2026-11-27 |
| ACD Form 100 page, Read for the filing channels and currently available form years | https://impotsdirects.public.lu/fr/formulaires/pers_physiques.html | 2026-11-27 |
| ACD filing deadlines, Read for the annual rule and correspondence deadlines | https://impotsdirects.public.lu/fr/az/d/delais/depot.html | 2026-11-27 |
| ACD annual adjustment page, Read for the 2025 forms/deadline and assessment restriction | https://impotsdirects.public.lu/fr/formulaires/decompte_annuel.html | 2026-11-27 |
| ACD late-filing, astreinte and payment-interest sections, Read for the full conditions | https://impotsdirects.public.lu/fr/az/p/prelev.html | 2026-11-27 |
| ACD circular 34/1, pp. 1–4: Read for the functional unit, acquisition cost and commencement; current LIR controls euro threshold | https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/circulaire-lir-n-34-1-du-19-juin-1998.pdf | 2026-11-27 |
| ACD circular 32/1, pp. 1–3: Read for deferred-method applicability; its full application remains held | https://impotsdirects.public.lu/dam-assets/fr/legislation/legi18/circulairelir32-1du15052018-amortissement-differe.pdf | 2026-11-27 |
| ACD circular 32/2, pp. 1–2: Read for building-component conditions; specialist outcome held | https://impotsdirects.public.lu/dam-assets/fr/legislation/legi22/lir-32-2-du-3052022.pdf | 2026-11-27 |
| Guichet operating-result page, Read for the depreciation passage on the old half-year convention; 2018 text is not sufficient proof of current practice | https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/entreprise-individuelle-societe-personne/calcul-resultat-exploitation.html | 2026-11-27 |

| New necessary LIR scopes: arts. 3–3ter, 29–31, 46(9), 105bis, 107, 109–109bis, 111–111ter, 122–123, 127–127bis, 129b, 139quater, 153–154, 154ter–quinquies | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf | 2026-12-05 |
| Current assessment circular LG-A57, sections 1–3 and footnotes | https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/lg-a-57-du-1912024.pdf | 2026-12-05 |
| 2026 category-credit regularisation, full necessary sections and annex/tie rule | https://impotsdirects.public.lu/dam-assets/fr/archive/newsletter/2026/lir-152ter-1-154quater-2-154quinquies-2-du-19102026.pdf | 2026-12-05 |
| Resident assessment guidance; its stale class-1-minimum example does not replace the current tariff | https://impotsdirects.public.lu/fr/az/i/impot_assiet_revenu.html | 2026-12-05 |
| Implementing assessment threshold amendment, full necessary 2008 regulation | https://impotsdirects.public.lu/dam-assets/fr/legislation/legi08/Loi_du_19_d__cembre_2008_portant_modification_de_certaines_dispositions_en_mati__re_des_imp__ts_directs.pdf | 2026-12-05 |
| 2021 implementation amendment, flat-tax integration and effect | https://legilux.public.lu/eli/etat/leg/rgd/2021/12/17/a913/jo | 2026-12-05 |
| Original resident implementing clauses; historical amounts read with the admitted amendments | https://legilux.public.lu/eli/etat/leg/rgd/1990/12/28/n22/jo | 2026-12-05 |
| Necessary CISSM hour-conversion/payment rules and the enacted agency/threshold amendments | https://legilux.public.lu/eli/etat/leg/rgd/2019/04/26/a279/jo ; https://legilux.public.lu/eli/etat/leg/rgd/2021/12/17/a911/jo ; https://legilux.public.lu/eli/etat/leg/rgd/2022/12/23/a659/jo | 2026-12-05 |
| Declining-balance schedule/entry requirements and application | https://legilux.public.lu/eli/etat/leg/rgd/1969/12/03/n2/jo | 2026-12-05 |
| Loss carryforward scope, jointly with complete LIR article 114 | https://impotsdirects.public.lu/fr/az/r/report_perte.html | 2026-12-05 |

Not yet confirmed: the methods above do not establish missing client facts, a live filing schema, an eligible insurance/pension product, delegated specialist execution or a social/VAT outcome. Preserve the conditional equipment worksheet and reconcile the actual assessment/payment record before filing.

> Contributed by OpenAccountants.
