---
name: qc-individual-return
description: "Quebec personal income tax return (TP-1, filed with Revenu Québec) for an individual resident in Quebec on 31 December, tax year 2026, with a dated section of full 2025 figures for the return being filed now. Covers the four Quebec brackets, the basic personal amount and main non-refundable credits at 14%, the worker deduction, QPP and QPIP for employees and the self-employed (Schedules U and R, line 248 deduction), the health services fund contribution (Schedule F, line 446), the drug insurance premium, deadlines, instalments, penalties and interest, and the 16.5% Quebec abatement on the federal T1. Trigger on \"Quebec tax\", \"TP-1\", \"Revenu Québec\", \"impôt du Québec\", \"QPP self-employed\", \"RQAP\", \"FSS line 446\", \"Quebec abatement\". Out of scope: the federal T1 computation (ca-fed-t1-return), CPP and EI (ca-fed-cpp-ei), business income rules (ca-fed-t2125), QST (qc-qst-return), employer payroll (qc-employer-contributions), companies (qc-corporate-tax-co17)."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/qc-individual-return"
  jurisdiction: "CA"
  tax_year: "2026"
  last_updated: "2026-12-09"
  reviewed_by: "Nathan Wiebe"
---

# Quebec: individual income tax return (TP-1) v2.3

> **General reference only.** This skill is tax reference material for AI-assisted work. It has not been reviewed for any specific person's facts. Figures were read from Revenu Québec and canada.ca on 8 November 2026.

The dated block above is preserved from the original Guide. Its 8 November source-read assertion is historical provenance; the exact retained proof and new 30 November reads are identified in Sources below.

## Who this applies to

An individual who was resident in Quebec on 31 December of the tax year. The provincial TP-1 is filed with Revenu Québec separately from the federal T1 filed with the CRA. Compute Quebec income on its own: Quebec deductions (the worker deduction, the line 248 QPP and QPIP deduction) differ from the federal ones, so do not copy federal taxable income across.

The TP-1 guide (TP-1.G, 2025) says you must file if you were resident in Quebec on 31 December 2025 and you owe any of these: income tax, a QPP contribution, a QPIP premium or a health services fund (FSS) contribution. You must also file if, among other cases, you disposed of capital property, you owe the drug insurance premium, you were resident in Quebec on the day you stopped being resident in Canada, or you lived elsewhere in Canada, carried on a business/profession in Quebec and met the guide’s tax-due, capital-disposal or prior-reserve-gain condition. The guide has other filing and benefit triggers; this is not an exhaustive no-filing test.

Out of this skill: the federal tax computation (see `ca-fed-t1-return`), CPP and EI (see `ca-fed-cpp-ei`), how business income is measured (see `ca-fed-t2125`), QST (see `qc-qst-return`), employer contributions (see `qc-employer-contributions`), companies, which file the CO-17 (see `qc-corporate-tax-co17`), and residency tests (see `ca-tax-residency`).

## Rates, bands and thresholds

### Tax year 2026 (primary)

Revenu Québec indexed the personal tax system by 2.05% for 2026. Rates did not change; thresholds did. This proof does not establish a final 2026 TP-1 or its annex factors. Line references below identify the 2025 forms only; do not transfer their factors or fields automatically to 2026. The 2026 personal-credit table is a parameter reference, not confirmation of a particular claimant’s eligibility, transfer or credit. Establish annual age, dependency, study, impairment, income-reduction and transfer conditions before using an amount; an unsupported individual credit outcome is non-usable. Check this point with one of our partner accountants.

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| Indexation rate of the personal tax system | 2.05% | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Bracket 1: taxable income up to 54,345 $ | 14% | 2026 | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/taux-dimposition/ |
| Bracket 2: over 54,345 $ up to 108,680 $ | 19% | 2026 | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/taux-dimposition/ |
| Bracket 3: over 108,680 $ up to 132,245 $ | 24% | 2026 | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/taux-dimposition/ |
| Bracket 4: over 132,245 $ | 25.75% | 2026 | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/taux-dimposition/ |
| Basic personal amount (line 350) | 18,952 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Amount transferred from one spouse to the other | 18,952 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Amount for other dependants | 5,684 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Amount for a minor child in post-secondary studies, per term | 3,901 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Person living alone | 2,172 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Additional amount, person living alone (single-parent family) | 2,681 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Age amount (65 or over) | 3,986 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Retirement income amount (maximum) | 3,541 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Reduction threshold for the age, living-alone and retirement amounts (family income) | 42,955 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Severe and prolonged impairment amount | 4,208 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Career extension amount: first dollars excluded / maximum eligible work income / reduction threshold | 7,655 $ / 12,755 $ / 57,660 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| Worker deduction (line 201), maximum | 1,450 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| QPP: maximum pensionable earnings / basic exemption / maximum contributory earnings | 74,600 $ / 3,500 $ / 71,100 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| QPP employee rate (base 5.30% + first additional 1%), employee maximum | 6.30%, 4,479.30 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| QPP2 (second additional): additional maximum pensionable earnings / band / employee rate / employee maximum | 85,000 $ / 10,400 $ / 4% / 416 $ | 2026 | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| QPP self-employed: base 10.6% + first additional 2% = 12.6%; second additional 8% | 12.6% and 8% | 2026 | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/payer-ou-etre-rembourse/paiement-des-cotisations/cotisations-du-travailleur-autonome-ou-du-membre-dune-societe-de-personnes/cotisation-du-travailleur-autonome-ou-du-membre-dune-societe-de-personnes-au-regime-de-rentes-du-quebec/ |
| QPP self-employed maximums (computed: 71,100 $ x 12.6%; 10,400 $ x 8%) | 8,958.60 $; 832.00 $ | 2026 | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/travailleurs-autonomes-preparez-votre-declaration/travailleurs-autonomes-tables-dimpot-et-de-cotisations/ (computed from the rates above; the 2026 estimate table shows 9,791 $ in total at high income) |
| QPIP: maximum insurable earnings / employee rate / employee maximum | 103,000 $ / 0.430% / 442.90 $ | 2026 | https://www.revenuquebec.ca/fr/entreprises/retenues-a-la-source-et-cotisations-de-lemployeur/calcul-des-retenues-et-des-cotisations/cotisations-au-rqap/maximum-de-revenus-assurables-et-taux-de-cotisation/ |
| QPIP self-employed rate, maximum premium (on up to 103,000 $) | 0.764%, 786.92 $ | 2026 | https://www.quebec.ca/entreprises-et-travailleurs-autonomes/administrer-gerer/embauche-gestion-personnel/assurance-parentale/taux-cotisations; https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ |
| FSS (health services fund), illustrative 2026 estimate table only | 150 $ at middle listed income levels; 1,000 $ at high listed levels. Not a proved final 2026 formula | 2026 | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/travailleurs-autonomes-preparez-votre-declaration/travailleurs-autonomes-tables-dimpot-et-de-cotisations/ |
| Interest on amounts owed to Revenu Québec, compounded daily | 8% (Jan to Mar), 7% (Apr to Dec) | 2026 | https://www.revenuquebec.ca/fr/une-mission-des-actions/assurer-la-conformite-fiscale/penalites-et-interets/taux-dinteret-sur-les-creances/ |
| Quebec abatement on the federal T1 (line 44000) | 16.5% of basic federal tax | 2026 | https://www.canada.ca/en/department-finance/programs/federal-transfers/quebec-abatement.html |

Credit rate. The basic personal amount and the other amounts on lines 350 to 376 are added at line 377 and multiplied by 14% (line 377.1 of the TP-1). The 14% is the lowest bracket rate. On the 2025 return, the eligible medical/related amounts at line 388 are multiplied by 20% at line 389; eligible dues by 10% at line 397. The 2025 gift-credit calculation belongs to the dated 2025 section below; it does not establish a 2026 gift-credit calculation. Hold that 2026 result until its applicable annual conditions are established. These are rates applied after eligibility, limits and reductions, not automatic credits on gross costs.

2025 ordinary employee treatment: no separate base-QPP, QPIP or EI credit. Revenu Québec says the basic personal amount "tient compte des cotisations payées" to the QPP, QPIP, the FSS and EI. An employee's base QPP contributions and QPIP and EI premiums give no separate Quebec credit. Only the enhanced QPP parts and, for the self-employed, the employer-equivalent parts are deducted at line 248.

The line 248 factors below are 2025 figures, conditional on the appropriate annex part and actual contributions. The Schedule U factors (0.156250 for an employee; 0.421875 and 0.156250 for the self-employed) and the Schedule R share (43.736%) are on the 2025 forms and match the 2025 rates (6.4% employee QPP, 12.8% self-employed QPP, 0.878% self-employed QPIP). The 2026 rates differ (6.30%, 12.6%, 0.764%), so do not apply the 2025 factors to a 2026 contribution; the 2026 schedules are not yet published.

### Tax year 2025 (dated section: the return filed in 2026)

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| Bracket 1: taxable income up to 53,255 $ | 14% | 2025 | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/taux-dimposition/ |
| Bracket 2: over 53,255 $ up to 106,495 $ | 19% | 2025 | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/taux-dimposition/ |
| Bracket 3: over 106,495 $ up to 129,590 $ | 24% | 2025 | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/taux-dimposition/ |
| Bracket 4: over 129,590 $ | 25.75% | 2025 | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/taux-dimposition/ |
| Tax at the start of brackets 2, 3, 4 (grille de calcul 401) | 7,455.70 $; 17,571.30 $; 23,114.10 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.GR%282025-12%29.pdf |
| Basic personal amount (line 350) | 18,571 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.G%282025-12%29.pdf |
| Non-refundable credit rate (line 377.1) | 14% | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D%282025-12%29.pdf |
| Person living alone (Schedule B, line 20) | 2,128 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.B%282025-12%29.pdf |
| Age amount, born before 1 January 1961 (Schedule B, line 22) | 3,906 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.B%282025-12%29.pdf |
| Retirement income amount: eligible income x 1.25, maximum | 3,470 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.B%282025-12%29.pdf |
| Reduction of the Schedule B amounts: 18.75% of family income over | 42,090 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.B%282025-12%29.pdf |
| Additional amount, single-parent family | 2,627 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.G%282025-12%29.pdf |
| Severe and prolonged impairment amount | 4,123 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.G%282025-12%29.pdf |
| Worker deduction (line 201): 6% of eligible work income, maximum | 1,420 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.G%282025-12%29.pdf |
| QPP: maximum pensionable earnings / exemption / additional maximum | 71,300 $ / 3,500 $ / 81,200 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.U%282025-12%29.pdf |
| QPP self-employed rate (base 10.8% + first additional 2%), Schedule U line 48 | 12.8% | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.U%282025-12%29.pdf; https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/payer-ou-etre-rembourse/paiement-des-cotisations/cotisations-du-travailleur-autonome-ou-du-membre-dune-societe-de-personnes/cotisation-du-travailleur-autonome-ou-du-membre-dune-societe-de-personnes-au-regime-de-rentes-du-quebec/ |
| QPP self-employed second additional (Schedule U line 93) | 8% | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.U%282025-12%29.pdf |
| QPP self-employed maximums (computed: 67,800 $ x 12.8%; 9,900 $ x 8%) | 8,678.40 $; 792.00 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.U%282025-12%29.pdf (computed from the Schedule U figures above) |
| QPP employee maximum (Schedule U line 10) | 4,339.20 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.U%282025-12%29.pdf |
| Line 248 QPP deduction factors, self-employed (Schedule U lines 101, 103) | 0.421875 and 0.156250 of the line 48 contribution, plus the full second additional contribution (line 115) | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.U%282025-12%29.pdf |
| QPIP self-employed rate, maximum (Schedule R line 24) | 0.878%, 860.44 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.R%282025-12%29.pdf |
| QPIP maximum insurable earnings | 98,000 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.R%282025-12%29.pdf |
| QPIP deduction (Schedule R line 26), share of the self-employed premium | 43.736% | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.R%282025-12%29.pdf |
| QPIP employee rate (also used for work outside Quebec, Schedule R Part B), employee maximum | 0.494%, 484.12 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.R%282025-12%29.pdf |
| No QPIP if the Schedule R total of net business, insurable employment and relevant resource-provider remuneration is under | 2,000 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.R%282025-12%29.pdf |
| FSS (Schedule F): no contribution if income is 18,130 $ or less | 18,130 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.F%282025-12%29.pdf |
| FSS: income up to 63,060 $: 1% of income over 18,130 $, maximum | 150 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.F%282025-12%29.pdf |
| FSS: income over 63,060 $: 150 $ plus 1% of income over 63,060 $, maximum | 1,000 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.F%282025-12%29.pdf |
| Drug insurance premium (line 447), maximum for the year | 755 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.G%282025-12%29.pdf |
| No drug insurance premium if no spouse and line 275 does not exceed | 19,890 $ | 2025 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.G%282025-12%29.pdf |
| Interest on amounts owed, compounded daily | 9% (Jan to Mar), 8% (Apr to Dec) | 2025 | https://www.revenuquebec.ca/fr/une-mission-des-actions/assurer-la-conformite-fiscale/penalites-et-interets/taux-dinteret-sur-les-creances/ |
| Solidarity tax credit, July 2026 to June 2027 (based on 31 December 2025): no credit at family income of | 64,545 $ single; 70,395 $ couple; 64,545 $ single parent; plus 2,634 $ per child for couples and single parents | 2025 | https://www.revenuquebec.ca/fr/citoyens/credits-dimpot/credit-dimpot-pour-solidarite/calcul-du-credit-dimpot-pour-solidarite/ |
| Quebec abatement on the federal T1 (line 44000) | 16.5% of basic federal tax | 2025 | https://www.canada.ca/en/department-finance/programs/federal-transfers/quebec-abatement.html |

**2025 gifts only.** For qualifying 2025 cash gifts under grille 395, 20% applies to the first 200 $; above that, 25.75% applies only up to taxable income exceeding 129,590 $, with 24% on the remaining excess gifts. Other gifts/carryforwards require Schedule V. [Official 2025 grille 395](https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.GR%282025-12%29.pdf).

The 2025 Schedule B living-alone amount requires the specified full-year habitation/household conditions; single status alone is insufficient. Age uses the stated birth-date test. Retirement uses eligible lines 122/123 after the schedule’s exclusions/deductions, not QPP/CPP/OAS generally. The single-parent addition requires the line 361 conditions and can be reduced for Allocation famille months. Impairment requires the applicable certification, reductions and medical-expense interaction; the listed amount is not an automatic award. An unestablished special credit result is non-usable. Check this point with one of our partner accountants.

## The base

The TP-1 builds up in this order (2025 line numbers):

1. Total income, line 199. Employment income from the RL-1 at line 101. Net business income from Schedule L (Schedule L line 27 is part of the net business income that goes to line 164). Business income is measured under the business-income rules (see `ca-fed-t2125`); Quebec uses form TP-80 for the statement of business income.
2. Deductions, lines 201 to 252. The worker deduction at line 201 is 6% of eligible work income (employment income plus net business income), capped at 1,420 $ for 2025 and 1,450 $ for 2026. Line 248 holds the QPP and QPIP deduction (box 248.1 says which case applies).
3. Net income, line 275, follows line 256 plus any investment-expense adjustment at line 260. The taxable-income section adds lines 276 and 278 before deductions: not every line 276–297 is a subtraction. Schedule B and solidarity use their own spouse/family-income rules; Schedule K has its own premium calculation.
4. Taxable income, line 299: line 279 less line 298, floored at zero, using the actual adjustments and allowable deductions.
5. Tax on taxable income, line 401, from grille de calcul 401 (the four brackets).
6. Non-refundable credits, line 399: the line 377 amounts x 14% (line 377.1), plus medical expenses x 20%, donations, dues and the others. Line 413 is line 401 minus line 406.
7. Line 432 is Quebec income tax after the remaining credits.
8. Line 450 totals all applicable lines 432–447, including any registration duties, advance-credit repayments or special tax; it is not automatically the final balance at line 479 after withholding and credits. Contributions include: QPIP for self-employment or work outside Quebec (line 439, Schedule R), QPP for self-employment (line 445, Schedule U), FSS (line 446, Schedule F), drug insurance premium (line 447, Schedule K).

QPP for an employee. The employer withholds QPP on the RL-1. On the TP-1 the employee deducts at line 248 only the enhanced part: Schedule U Part B takes the smaller of the QPP contribution x 0.156250 (2025) and 1% of pensionable salary (capped at the maximum pensionable earnings) above the 3,500 $ exemption, plus the permitted second-additional deduction after the annex’s excess-contribution adjustment and caps (Part B lines 17–23). Do not replace the full annex with a universal shortcut. For 2026 the first additional rate is still 1% of contributory earnings (the 2026 employee rate is 5.30% base plus 1% first additional).

QPP for the self-employed (Schedule U Part C). Do not decide QPP/CPP coverage from residence alone; employment contributions and interprovincial coordination matter. For an ordinary full-year eligible case without employment overlap or adjustments, the annual model is 12.8% (2025) or 12.6% (2026) of contributory net business income above 3,500 $, up to that year’s maximum pensionable earnings, plus 8% on the second band. Actual overlap, age, election, exempt income and partial-year cases require the complete method. It goes on line 445. For 2025 only, Schedule U lines 101 and 103 use 0.421875 and 0.156250 of line 48; line 113 may add an employment component and line 115 uses the smaller of lines 93 and 99. The pure self-employment example below has no employment component. These are not certified 2026 deduction factors. If the client also had CPP earnings outside Quebec (lines 96 to 96.2), use form LE-35 instead.

QPIP for the self-employed (Schedule R). For 2025 Part A, apply 0.878% to the smaller of eligible business/resource income and the non-negative remainder of 98,000 $ after the schedule’s eligible employment income (including Part B where relevant); for 2026 the self-employed rate is 0.764% on up to 103,000 $ (maximum 786.92 $). For 2025 only, Schedule R line 26 uses 43.736% of its line 24 premium for the line 248 deduction, subject to the guide’s exempt-income and resource-provider restrictions. This is not a proved 2026 factor.

FSS (Schedule F). The base is total income less employment income and less listed amounts (old age security, the dividend gross-up (taxable minus actual dividends), support, social assistance and the other amounts actually listed), less some deductions, including the QPIP deduction (Schedule R line 26) and the QPP deduction amounts (Schedule U lines 101, 103 and 115). Employment income is never in the FSS base. Do not infer any separate medical-expense credit from paying FSS.

QPP stops. Since 1 January 2024 a worker aged 65 or over who receives a QPP or CPP retirement pension can elect to stop contributing; the annual obligation stops from 1 January of the year in which the worker turns 73. Actual election, partial-year and disability adjustments require the applicable method; an unsupported special result is non-usable. Check this point with one of our partner accountants.

## Deadlines and filing

- Return for 2025: file by 30 April 2026. If you or your spouse carried on a business in 2025, the filing deadline is 15 June 2026. The original anticipated 2026-return dates, 30 April 2027 / 15 June 2027, are not established here as final deadlines. That future filing output is non-usable until confirmed. Check this point with one of our partner accountants.
- Payment: any balance for 2025 was due 30 April 2026, even for the self-employed. Interest runs from 1 May 2026.
- Instalments: four nominal dates in the guide: 15 March, 15 June, 15 September and 15 December. An actual receipt-date/holiday extension is not established here; do not treat this list alone as a completed late-payment determination. Check this point with one of our partner accountants. They are required for 2026 if the net tax you expect to owe for 2026 is over 1,800 $ and your net tax payable for 2025 or 2024 was over 1,800 $ Use the guide’s net-tax calculation: tax less withholding/refundable credits, but exclude its specified TVQ/property-tax/municipal-senior refunds, retirement-income transfers and related withholding transfers. Do not test only the final balance. Revenu Québec sends form TPZ-1026.A in February and August; without it, compute instalments on form TP-1026. Instalments also cover QPP, QPIP, FSS and the drug insurance premium.
- Reassessment: Revenu Québec generally has three years from the notice of assessment.
- Refund or reduction requests: generally the ten preceding calendar years (in 2026, years 2016–2025); this rule does not apply to every credit, including solidarity.
- Foreign property: from 2025, report specified foreign property costing more than 100,000 $ CA at any time in the year on form TP-1079.8.BE (line 25). The definition excludes property used or held exclusively in an active business and personal-use property; the separate form can be due even if no TP-1 is otherwise required.

## Penalties and interest

- Late filing with a balance owing: 5% of the unpaid balance at the filing deadline, plus 1% for each full month late, up to 12 months. The guide's example: filed 20 July 2026, due 30 April 2026, penalty 7%.
- Interest on any balance owing, compounded daily, at the quarterly rate: 9% then 8% in 2025; 8% in January to March 2026, then 7% to 31 December 2026.
- Late or short instalments attract daily-compounded interest under the guide. The original additional-interest assertion (10% a year / 75% test) has not been source-bound in this proof; its actual calculation is non-usable. Check this point with one of our partner accountants.
- Refund interest for 2025 runs from 15 June 2026 if filed before 1 May 2026, or from the 46th day after filing if filed later.

## Cross-border points

- Year-end residence is a starting point, not an unconditional full-year rule for every allocation or part-year situation. A person resident in Quebec on the day they left Canada files a TP-1 for that year. Part-year residents of Canada prorate certain credits (Revenu Québec publication IN-119).
- Quebec resident with a business in Canada outside Quebec: tick box 403 and use form TP-22. The FSS is then Schedule F line 82 x the TP-22 line 35 percentage.
- Resident elsewhere in Canada with a business in Quebec: tick box 403 and use form TP-25.
- Federal side: the CRA gives a Quebec resident a refundable abatement of 16.5% of basic federal tax on line 44000 of the T1. Use form T2203 if the business has a permanent establishment outside Quebec, or if the person was not a Quebec resident on 31 December but the business has a permanent establishment in Quebec.
- Work outside Quebec without an RL-1: use 2025 Schedule R Part B, including the remaining 98,000 $ earnings ceiling, 0.494% rate and adjustment for federal lines 45000 minus 45100. Do not simply multiply all outside-Quebec pay.
- CPP contributions from work outside Quebec: compute QPP and the deduction on form LE-35, not Schedule U.
- Federal EI for Quebec employees is covered in `ca-fed-cpp-ei`.

## Two worked examples that recompute

Example 1 (2026, employee). A single employee under 65, not living alone, with 60,000 $ of salary on the RL-1, no other income, covered by a group drug plan. Worker deduction: 6% of 60,000 $ is 3,600 $, capped at 1,450 $. For this conditional arithmetic, the first-additional QPP component is 1% of (60,000 $ minus 3,500 $) = 565 $. The original example transferred the 2025 Schedule U Part B method to 2026; the final 2026 deduction/form mapping is not established here. Taxable income (line 299) is 57,985 $. Line 401: 14% of 54,345 $ is 7,608.30 $, plus 19% of the 3,640 $ above it, 691.60 $, total 8,299.90 $. Line 377.1: 18,952 $ x 14% = 2,653.28 $. The conditional tax-only estimate is 5,646.62 $; it is not an established 2026 line 432 or filing-ready result. No FSS: Schedule F takes out employment income. If the ordinary Quebec abatement applies to stipulated basic federal tax of 6,000 $, its arithmetic is 990 $. This preserves the original facts and outputs, not a new tax eligibility assumption. Actual final 2026 deduction, credits, contributions and filing lines are non-usable pending their operative annual method. Check this point with one of our partner accountants.

```oa-check
name: Quebec employee, salary 60,000 (2026 conditional arithmetic, not final form)
inputs:
  salary: 60000
  basic_federal_tax: 6000
steps:
  - line201: min(salary * 0.06, 1450)
  - line248: (min(salary, 74600) - 3500) * 0.01
  - line299: salary - line201 - line248
  - line401: min(line299, 54345) * 0.14 + max(min(line299, 108680) - 54345, 0) * 0.19 + max(min(line299, 132245) - 108680, 0) * 0.24 + max(line299 - 132245, 0) * 0.2575
  - line3771: 18952 * 0.14
  - line432: line401 - line3771
  - abatement: basic_federal_tax * 0.165
expected:
  line201: 1450.00
  line248: 565.00
  line299: 57985.00
  line401: 8299.90
  line432: 5646.62
  abatement: 990.00
```

Example 2 (2025, self-employed, ordinary full-year conditional computation). A single sole proprietor under 65, not living alone, with 50,000 $ of net business income (Schedule L) and no other income, covered by a private drug plan so line 447 is nil. For the arithmetic below, assume full-year contribution eligibility (age 18–64 throughout), no employment/CPP overlap, election, exempt income, resource-provider income or other adjustment, full basic amount, and qualifying private basic drug coverage all year. These are calculation conditions, not additional recovered client facts. Schedule U: QPP = 12.8% of (50,000 $ minus 3,500 $) = 5,952 $ on line 445; no second additional contribution below 71,300 $. Deduction: 5,952 $ x (0.421875 + 0.15625) = 3,441 $. Schedule R: QPIP = 0.878% of 50,000 $ = 439 $ on line 439; deduction 43.736% = 192 $. Line 248 = 3,633 $. Line 201 = 1,420 $ (the cap, since 6% is 3,000 $). Taxable income 44,947 $, all in the 14% bracket: line 401 = 6,292.58 $. Line 377.1 = 18,571 $ x 14% = 2,599.94 $. Line 432 = 3,692.64 $. Schedule F: 50,000 $ less 192 $ and 3,441 $ = 46,367 $; 1% of the part over 18,130 $ is 282.37 $, capped at 150 $. Line 450 = 3,692.64 $ + 439 $ + 5,952 $ + 150 $ = 10,233.64 $ before withholding/refundable credits or other line 450 items, not necessarily the final balance payable; an actual 2025 balance was due 30 April 2026 even though the return is due 15 June 2026.

```oa-check
name: Quebec sole proprietor, net business income 50,000 (2025 TP-1)
inputs:
  nbi: 50000
steps:
  - line445: (min(nbi, 71300) - 3500) * 0.128
  - qpp_ded: line445 * 0.421875 + line445 * 0.15625
  - line439: min(nbi, 98000) * 0.00878
  - qpip_ded: round(line439 * 0.43736, 2)
  - line248: qpp_ded + qpip_ded
  - line201: min(nbi * 0.06, 1420)
  - line299: nbi - line201 - line248
  - line401: min(line299, 53255) * 0.14 + max(min(line299, 106495) - 53255, 0) * 0.19 + max(min(line299, 129590) - 106495, 0) * 0.24 + max(line299 - 129590, 0) * 0.2575
  - line3771: 18571 * 0.14
  - line432: line401 - line3771
  - fss_base: nbi - qpip_ded - qpp_ded
  - line446: min(max(fss_base - 18130, 0) * 0.01, 150)
  - line450: line432 + line439 + line445 + line446
expected:
  line445: 5952.00
  line439: 439.00
  line248: 3633.00
  line299: 44947.00
  line401: 6292.58
  line432: 3692.64
  line446: 150.00
  line450: 10233.64
```


### Preserved earlier 2025 cases

Earlier published versions contained four 2025 cases, including a below-basic-amount test. The older test suite explicitly supplied net self-employment income for all four, even where a later shortened example omitted it. Their stated taxable-income inputs are preserved; they are not replaced by net-business-income inputs. For the tax-only arithmetic, assume entitlement to the full 2025 basic personal amount and no other credits or allocation. Single status alone does not establish all those conditions.

| Original case / facts (2025) | Recomputed tax-only result | Contribution / total boundary |
|---|---|---|
| Low: taxable income 30,000 $; net self-employment income 30,000 $; single | Gross tax 4,200 $; basic credit 2,599.94 $; tax-only 1,600.06 $ | Full-year eligible pure-self-employment arithmetic: QPP 3,392 $; QPIP 263.40 $. Actual age, coverage and FSS-base facts remain incomplete; no final combined total |
| Mid-range: taxable income 80,000 $; original earlier net self-employment income 80,000 $; single | Gross tax 12,537.25 $; basic credit 2,599.94 $; tax-only 9,937.31 $ | The earlier test expressly supplied the separate 80,000 $ net-business input: conditional QPP 8,678.40 $ plus QPP2 696 $; QPIP 702.40 $. Final eligibility/FSS/total remain unestablished |
| High: taxable income 200,000 $; original earlier net self-employment income 200,000 $; single | Gross tax 41,244.68 $; basic credit 2,599.94 $; tax-only 38,644.74 $ | The earlier test supplied the separate net-business input: conditional QPP 8,678.40 $ plus QPP2 792 $; QPIP 860.44 $. Final eligibility/FSS/total remain unestablished |
| Below basic amount: taxable income 15,000 $; net self-employment income 15,000 $; single | Gross tax 2,100 $; full basic credit 2,599.94 $; tax-only floored at zero | Conditional QPP 1,472 $; QPIP 131.70 $. This does not establish actual eligibility, FSS or an all-in balance |

The contribution figures in this historical table are conditional full-year eligible pure-self-employment arithmetic, without employment overlap, partial months, elections, exempt/resource-provider earnings or other adjustments. They do not add those missing facts to the historical records.

Sources for the tax-only arithmetic: [2025 grille 401](https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.GR%282025-12%29.pdf) and [2025 return/basic credit](https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D%282025-12%29.pdf). The four original final contribution/total outcomes remain non-usable until the missing facts are established. Check this point with one of our partner accountants.

### Boundaries retained from earlier versions

The earlier working paper remains the required reconciliation: separate TP-1 taxable income, net business earnings, gross tax, actual non-refundable credits, QPP/QPP2, QPIP, FSS, other additions, withholding/refundable credits and final balance. Use 2025 Schedule U for QPP, R for QPIP and F for FSS (line 446), not the earlier E/F/line-448 labels. Do not combine tax bases or assume a missing marital, residence, contribution or FSS fact.

Bank transactions are evidence for the TP-80 reconciliation, not their own income-tax classification. The historical Desjardins CSV field description is not verified current product documentation; actual import/export instructions are non-usable here. Check this point with one of our partner accountants.

Solidarity keeps its TVQ, housing and northern-village components, but no historical component amount or universal reduction formula is established here. For July 2026–June 2027, the current maximum-income table is based on 31 December 2025: 64,545 $ for a person without a spouse, 70,395 $ base for a couple, and 64,545 $ base for a single-parent family, with the eligible 2,634 $ child additions. It does not apply to a principal residence in a northern village. Eligible children include the specified December 2025 Allocation famille cases and December births/adoptions qualifying for January 2026. Income below the limit does not guarantee a credit: complete Schedule D. [Official calculation conditions](https://www.revenuquebec.ca/fr/citoyens/credits-dimpot/credit-dimpot-pour-solidarite/calcul-du-credit-dimpot-pour-solidarite/).

The historical Quebec Stock Savings Plan (QSSP) deduction question remains a non-usable special outcome; no current deduction entitlement is established. Check this point with one of our partner accountants.

The work premium (Schedule P), individual solidarity component/reduction amounts, specific credit eligibility, part-year residence, foreign-business allocation and age/election/partial-year contribution cases remain visible and non-usable unless their actual annual conditions are established. Check this point with one of our partner accountants.

## Ask the client first

1. Where did you live on 31 December, and did you arrive in or leave Canada during the year?
2. What income did you have: RL-1 employment, net business income (TP-80), pension, investment? Did any business have a place of business outside Quebec?
3. Did you have a spouse on 31 December, and what was their net income (line 275)? Any dependants, and their ages? Did you live alone all year? Your age? Your address and rent or property tax situation (for the solidarity credit)?
4. Are you covered by a private group drug plan all year, or by the RAMQ public plan?
5. Did you pay CPP outside Quebec, or have you elected to stop QPP at 65 or over?
6. Did you pay instalments, and did you hold foreign property costing over 100,000 $ CA?


## Mistakes to avoid

- **2026-12-09:** Do not use the 2025 grille 395 income threshold of 129,590 $ as a 2026 gift-credit threshold. The retained gift method is expressly for 2025; no 2026 replacement amount or formula is awarded here.

## Sources

The 8 November rewrite's URLs were starting points, not substitutes for exact proof. Relevant completed 2026 payroll quotes read 23–26 November were reused once for identical employee parameters. Missing passages below were actually read on 30 November 2026, in memory; only the cited portions, not whole Acts or every page, are claimed read.

| Source / scope | Official URL | Read on |
|---|---|---|
| Both years' four brackets | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/taux-dimposition/ | 2026-11-30 |
| Explicit successor 2026 page: indexation, credit parameters, worker cap; employee QPP/QPIP | https://www.revenuquebec.ca/en/businesses/source-deductions-and-employer-contributions/employers-principal-changes-for-2027/employers-principal-changes-for-2026-1/ | Credit/worker passages: 2026-11-30; employee proof reused: 2026-11-23 and 2026-11-26 |
| Both years' self-employed QPP rates and election boundary | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/payer-ou-etre-rembourse/paiement-des-cotisations/cotisations-du-travailleur-autonome-ou-du-membre-dune-societe-de-personnes/cotisation-du-travailleur-autonome-ou-du-membre-dune-societe-de-personnes-au-regime-de-rentes-du-quebec/ | 2026-11-30 |
| Both years' QPIP rates/maxima | https://www.quebec.ca/entreprises-et-travailleurs-autonomes/administrer-gerer/embauche-gestion-personnel/assurance-parentale/taux-cotisations | 2026-11-30 |
| 2025 filing, worker/248/credit/estate/allocation/premium passages | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.G%282025-12%29.pdf | Selected operative passages: 2026-11-30 |
| 2025 return: income/credit/additions/balance and foreign-property fields | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D%282025-12%29.pdf | 2026-11-30 |
| 2025 grilles 201/395/401 | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.GR%282025-12%29.pdf | 2026-11-30 |
| 2025 Schedule B age/living-alone/retirement and family reduction | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.B%282025-12%29.pdf | 2026-11-30 |
| 2025 QPP Schedule U, applicable parts/conditions/factors | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.U%282025-12%29.pdf | 2026-11-30 |
| 2025 QPIP Schedule R including federal adjustment | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.R%282025-12%29.pdf | 2026-11-30 |
| 2025 FSS Schedule F: complete listed base/deductions and caps | https://www.revenuquebec.ca/documents/fr/formulaires/tp/2025-12/TP-1.D.F%282025-12%29.pdf | 2026-11-30 |
| Illustrative 2026 estimates, explicitly not official calculations | https://www.revenuquebec.ca/fr/citoyens/declaration-de-revenus/produire-votre-declaration-de-revenus/travailleurs-autonomes-preparez-votre-declaration/travailleurs-autonomes-tables-dimpot-et-de-cotisations/ | 2026-11-30 |
| Quarterly debt rates and daily compounding | https://www.revenuquebec.ca/fr/une-mission-des-actions/assurer-la-conformite-fiscale/penalites-et-interets/taux-dinteret-sur-les-creances/ | 2026-11-30 |
| Solidarity period, income table and northern/child boundaries | https://www.revenuquebec.ca/fr/citoyens/credits-dimpot/credit-dimpot-pour-solidarite/calcul-du-credit-dimpot-pour-solidarite/ | 2026-11-30 |
| Federal abatement composition and actual 2025 return routing | https://www.canada.ca/en/department-finance/programs/federal-transfers/quebec-abatement.html; https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/tax-return/completing-a-tax-return/deductions-credits-expenses/line-44000-refundable-quebec-abatement.html | 2026-11-30 |

Not yet confirmed: final 2026 TP-1/annex fields and deduction factors, FSS formula/thresholds and annual drug premium, the anticipated 2027 filing dates, additional instalment-interest calculation, actual rare credit/part-year/TP-22/TP-25 results, and historical bank-product instructions. These are non-usable where stated. Check this point with one of our partner accountants. Historical statutory references (Taxation Act 750/752+/1029.8.116.12+, RAMQ34 and ITA120(2)) are not claimed as whole-Act proof: section120(2) alone describes only the 3% youth allowance portion, not the entire 16.5% abatement.

## Disclaimer

This Guide and its outputs are informational and computational reference material, not a completed return or a conclusion on a particular person’s liability. A qualified professional must review the actual facts, source records and annual filing method before filing or acting.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-09. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `qc-individual-return` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/qc-individual-return. If neither is available, confirm every figure against the official source pages cited above before relying on it.
