---
name: luxembourg-form-100
description: "Luxembourg personal income tax return, Form 100 (modèle 100 F / Vordruck 100 D), for tax year 2025, the return due by 31 December 2026, box by box: who must file and who may file, the 20 pages and which column each person fills, the box for each kind of income, special expenses and their ceilings (insurance and loan interest, private pension, home savings, donations), extraordinary charges, childcare and household help, joint or individual taxation options, non-resident requests, attachments, MyGuichet assistant versus PDF or paper, deadline and late filing. This is a 2025 map; actual 2026 form fields have not been verified here. Trigger on: Form 100, modèle 100, déclaration pour l'impôt sur le revenu, déclaration d'impôt Luxembourg, Einkommensteuererklärung, Steuererklärung Luxemburg, dépenses spéciales, Sonderausgaben, charges extraordinaires, MyGuichet tax return, which box. Out of scope: the scale, credits and computing the tax (luxembourg-income-tax); payroll withholding (luxembourg-payroll); CCSS contributions (luxembourg-social-contributions); non-resident rules (lu-cross-border)."
version: 0.2
jurisdiction: LU
tax_year: 2025
tax_year_notes: "Income of calendar year 2025; return filed in 2026 (2025-2026 filing cycle)"
last_updated: 2026-12-11
depends_on:
  - income-tax-workflow-base
category: international
tier: 2
domain: income-tax
type: filing-howto
---

# Luxembourg: income tax return Form 100 (modèle 100), box by box (tax year 2025)

> This Guide is general tax reference material for AI-assisted work. It has not been reviewed for any person's facts. Do not rely on it to file or pay without review by a qualified professional in Luxembourg.

**Which form and which year.** This skill maps the official form "modèle 100 F, Déclaration pour l'impôt sur le revenu de l'année 2025" published by the Administration des contributions directes (ACD): 20 pages, due by 31 December 2026. Tax year: **2025**. The ACD put the 2025 forms online on 7 April 2026. Every box number below is a 2025 box number; the actual 2026 edition and its fields have not been verified here, and this Guide makes no current claim that it is unpublished. Box numbers can change from one year to the next: never use this map to fill another year's form. The ACD also publishes a German version (100 D).

**How box numbers work.** A box number starts with its page number: boxes 701 to 778 are on page 7, boxes 1601 to 1639 on page 16, boxes 2001 to 2038 on page 20. Most amount lines have two columns, "Contribuable" (the taxpayer) and "Contribuable conjoint/partenaire" (the spouse or partner), and the income pages repeat both for "Revenus non exonérés" (taxable) and "Revenus exonérés" (exempt income, such as income exempt under a tax treaty). A single filer uses the first column only.

**Sibling skills.** The scale, tax classes, credits and the computation of the tax are in [luxembourg-income-tax](luxembourg-income-tax.md). Wage withholding and the tax card are in [luxembourg-payroll](luxembourg-payroll.md). CCSS contributions are in [luxembourg-social-contributions](luxembourg-social-contributions.md). Non-residents, frontier workers and treaties are in [lu-cross-border](lu-cross-border.md). Planning choices are in [luxembourg-tax-optimization](luxembourg-tax-optimization.md). This skill says where things go on the form; it does not restate the scale and does not compute the tax.

**Quick answers.**

- Salary: page 7 (701 to 762); tax withheld: page 19 (1901, 1902); compulsory social contributions: page 16 (1601 to 1604).
- Business profit: page 5 (trade) or page 6 (liberal profession), from the business annex.
- Insurance and consumer loan interest: page 14. Private pension and home savings: page 15. Donations: page 16. Childcare and household help: page 17.
- The PDF does not apply the ceilings. The filer types the capped amount in boxes 1471, 1527, 1528, 1551 and 1552 and the deductible donations in 1633 and 1634.
- Married couples choose joint or individual taxation on page 3 (boxes 316 to 323).
- File through the MyGuichet assistant, as a PDF through MyGuichet, or on paper. Email is not accepted.

## Who this applies to

One form serves residents and non-residents. The form says so on page 1: it is "destiné aux personnes physiques résidentes et non résidentes".

**Residents who must file.** The ACD page "Imposition par voie d'assiette" and the ACD resident FAQ list the cases. A resident must file a Form 100 when any of these is true:

- Taxable income is above the amount in the rates table for one tax card, or for an additional tax card (fiche de retenue d'impôt additionnelle; two pensions from different bodies count as two cards).
- On top of salary or pension, the person has more than EUR 600 a year of net income that bears no withholding: business, farming or liberal profession profit, life annuities, rent, miscellaneous income or income from abroad (ACD FAQ). No income floor applies in this case.
- Salary or pension is paid by an employer or pension fund abroad that does not operate the Luxembourg withholding.
- Net income above EUR 1,500 bears the withholding tax on investment income or on directors' fees (tantièmes).
- A married couple with one resident and one non-resident spouse asks for joint taxation, partners ask for joint taxation, or spouses ask for individual taxation (pure or with reallocation).
- The person has investment, rental or certain pension income that bears the dependency insurance contribution.
- The person has only income that bears no withholding (for example only business profit) and taxable income is EUR 13,230 or more for 2025. Article 2, 2° of the règlement grand-ducal of 13 March 1970 dispenses with filing only BELOW the class 1 tax-free minimum; art. 118 LIR for 2025 sets the 0% band below EUR 13,230. The ACD page still prints EUR 12,438 and was last updated on 28 October 2024, before the 2025 scale. This is the 2025 statutory chain, not a threshold for another year. An individual request from the ACD still requires a return.
- The ACD asks for a return. Anyone asked individually must file, whatever the income (règlement grand-ducal of 13 March 1970, art. 3).

**Residents who may file.** A person with no duty to file can file on request, for example a person who pays interest on a loan for the home or for a rented property, or who receives dividends. The ACD does not take into account a voluntary return filed after 31 December of the following year.

**Employees and pensioners outside assessment who want their withholding adjusted.** The ACD directs employees and pensioners who are not assessed by voie d'assiette AND who want that adjustment to the annual adjustment (décompte annuel, modèle 163), by 31 December of the following year. This is not a duty for every employee with no Form 100 filing obligation, and it does not displace the requested-assessment route above. Establish which route applies before selecting the form. https://impotsdirects.public.lu/fr/az/i/impot_assiet_revenu.html

**Non-residents who must file.** The ACD page lists, among others: employees who worked in Luxembourg under withholding for at least 9 months of the year without a break and whose taxable income is above the same amounts as for residents; more than EUR 1,500 of net income under the withholding on investment income or on directors' fees; only Luxembourg income that bears no withholding; anyone asking to be treated like a resident (page 4, box 402). The rules behind these cases are in [lu-cross-border](lu-cross-border.md).

**Self-employed people.** Their profit bears no withholding, and the tax credit for the self-employed is given only through an assessment (ACD, "CII et CI-CO2 indépendant pour l'année d'imposition 2025"). So a self-employed person normally files Form 100 with the business annex.

**Refer:** a person married more than once in the year, a change of country of residence during the year, a death in the household, partnerships that file a joint determination of income (modèle 200), farming and forestry (models 141 and 144), and any exempt foreign income.

## Rates, bands and thresholds

These are the amounts printed on the 2025 form, or stated by the ACD for 2025, that a filer needs while filling the boxes. The scale and the credits are not here; they are in [luxembourg-income-tax](luxembourg-income-tax.md).

| Item and box | Amount or rule | Year | Source |
|---|---|---|---|
| Filing deadline (page 1) | Filled in and signed by 31 December 2026 for income of 2025 | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Duty to file, taxable income | Above EUR 100,000 with one tax card; above EUR 36,000 (classes 1, 2) or EUR 30,000 (class 1a) with an additional tax card | 2025 | https://impotsdirects.public.lu/fr/az/i/impot_assiet_revenu.html |
| Duty to file, only income without withholding | Taxable income of EUR 13,230 or more: the 0% band of the scale (art. 118 LIR), which the 1970 regulation uses as the limit. The ACD page still prints EUR 12,438 | 2025 | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2025.pdf |
| Duty to file, other income | More than EUR 600 of net income without withholding next to salary or pension; more than EUR 1,500 of net income under the withholding on investment income or on directors' fees | 2025 | https://impotsdirects.public.lu/fr/az/i/impot_assiet_revenu.html |
| Salary: flat costs of earning income (frais d'obtention), boxes 743 to 746 | Minimum EUR 540 per employee, higher in case of disability | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Salary: commuting (frais de déplacement), boxes 747 to 750 | EUR 99 per distance unit when the distance is more than 4 and not more than 30 units; the first 4 units do not count; at most EUR 2,574 | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Pensions: flat costs, boxes 852 to 855 | Minimum EUR 300 | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Monthly life annuity from a private pension contract, boxes 817 to 820 | 50% exempt (art. 115, no 14a LIR) | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Investment income: flat costs, boxes 927 to 930 | Minimum EUR 25; EUR 50 for spouses or partners taxed jointly; only when no actual costs are claimed | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Investment income: exempt slice (art. 115, no 15 LIR), boxes 931 to 934 | At most EUR 1,500, doubled for spouses or partners taxed jointly; never more than the income | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Dividends, boxes 901 to 906 | Gross less the 50% exemption ONLY where art. 115, no 15a eligibility is established; neither a dividend label nor a treaty-country address alone proves eligibility. See the page 9 conditions below | 2025 | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2025.pdf |
| Interest on the owner-occupied home, page 10, by the date the home became available | After 31/12/2023: full deduction. Between 31/12/2019 and 1/1/2024: ceiling EUR 4,000. Between 31/12/2014 and 1/1/2020: EUR 3,000. Before 1/1/2015: EUR 2,000. The ceiling counts once more for the spouse, for the partner and for every child who was part of the household | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Maintenance paid to a divorced spouse (art. 109bis LIR), boxes 1303 to 1309 | At most EUR 24,000 a year per divorced spouse | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Insurance premiums and consumer loan interest together, boxes 1470 and 1471 | Ceiling EUR 672, raised by EUR 672 for the spouse or partner taxed jointly and for each child with a child tax reduction | 2025 | https://impotsdirects.public.lu/fr/az/c/cotis_prim.html |
| Private pension (prévoyance-vieillesse, art. 111bis and 111ter LIR), boxes 1527 and 1528 | Ceiling EUR 3,200 for the taxpayer and EUR 3,200 for the spouse or partner. The ACD states EUR 4,500 from tax year 2026 | 2025 | https://impotsdirects.public.lu/fr/az/p/prevoyance_vieillesse.html |
| Home savings (épargne-logement), boxes 1551 and 1552 | Ceiling EUR 672, or EUR 1,344 when the subscriber is aged 18 to 40 at the start of the tax year; raised for the spouse or partner taxed jointly and each child | 2025 | https://impotsdirects.public.lu/fr/az/c/cotis-epargne-logement.html |
| Flat minimum for special expenses, box 1554 | EUR 480 a year; doubled for spouses and partners taxed jointly who each have a salary. Art. 113(2) LIR reduces the second EUR 480 when the lower salary, after costs of earning income and compulsory contributions, is below EUR 480 | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Employee's own contributions to an employer pension scheme, boxes 1605 to 1608 | Ceiling EUR 1,200 | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Donations (libéralités), boxes 1611 to 1634 | Yearly total at least EUR 120; not above EUR 1,000,000; not above 20% of total net income; the excess can be carried to the two following tax years | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Household help, care for dependence, childcare: flat abatement, boxes 1715 to 1723 | EUR 5,400 a year; never more than the actual costs, nor EUR 450 a month; granted once even when several kinds of cost are present | 2025 | https://impotsdirects.public.lu/fr/az/a/abat_forf_dom.html |
| Children not in the household, boxes 1724 to 1741 | Actual costs, at most EUR 5,424 per child a year from tax year 2025 | 2025 | https://impotsdirects.public.lu/fr/az/a/abat-enf-hors-menage.html |
| Child bonus (bonification d'impôt pour enfant), box 1828 | Not granted above an adjusted taxable income of EUR 76,600, unless the children counted are more than 5. Between EUR 67,400 and EUR 76,600 it is one tenth of the gap between EUR 76,600 and that income (art. 123bis(3) LIR) | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Non-resident treated like a resident, box 402 | At least 90% of world income taxable in Luxembourg (up to 50 treaty-exempt working days count as Luxembourg income), or net income not taxable in Luxembourg below EUR 13,000, or for residents of Belgium more than 50% of the household's professional income taxable in Luxembourg | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Split of common advances and of reallocated income, boxes 320 to 323 | 50% each when the boxes are left empty; each pair must add up to 100 | 2025 | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| Late filing supplement | Up to 10% of the tax | 2025 | https://impotsdirects.public.lu/fr/az/p/prelev.html |

The amounts printed on the form match the income tax law (LIR) in force for 2025: EUR 540, 300 and 25 (art. 107(1)); EUR 99 and 2,574 (art. 105bis(3)); EUR 1,500 (art. 115 no 15); EUR 24,000 (art. 109bis(2)); EUR 1,344 and 672 for home savings (art. 111(5)); EUR 3,200 (art. 111bis(7) and 111ter); EUR 1,200 (art. 110 no 3); EUR 480 (art. 113); 20% and EUR 1,000,000 for donations (art. 109(1) no 3); EUR 5,424 (art. 127bis); EUR 76,600 (art. 123bis); EUR 600 and 1,500 for the duty to file (art. 153(1)). The EUR 672 ceiling for premiums and consumer loan interest, the EUR 120 minimum for donations, the EUR 5,400 abatement and the own-home interest ceilings are set by grand-ducal regulations; they are taken from the 2025 form and the ACD pages on each row.

## The base

### The 20 pages at a glance

| Page | Code on the form | What it holds | Boxes |
|---|---|---|---|
| 1 | Signalétique | Names, national identification number, file number, profession, phone, email, address, earlier address if it changed in 2025; non-residents' foreign tax number | 101 to 141 |
| 2 | E | Children in the household; request for the single-parent tax credit | 201 to 237 |
| 3 | E/R | Civil status; residents: joint or individual taxation | 301 to 323 |
| 4 | NR | Non-residents: requests and options | 401 to 415 |
| 5 | C/A | Trading profit; farming and forestry profit | 501 to 568 |
| 6 | I | Liberal profession profit, attendance fees, directors' fees | 601 to 651 |
| 7 | S | Salary | 701 to 778 |
| 8 | P | Pensions and annuities | 801 to 865 |
| 9 | CM | Investment income | 901 to 940 |
| 10 | L | Rental income; interest on the owner-occupied home | 1001 to 1057 |
| 11 | D | Miscellaneous income; purchases and sales of property | 1101 to 1173 |
| 12 | EX | Extraordinary income taxed at special rates | 1201 to 1222 |
| 13 | DS | Special expenses: annuities and maintenance | 1301 to 1339 |
| 14 | DS | Special expenses: consumer loan interest, insurance premiums | 1401 to 1477 |
| 15 | DS | Special expenses: voluntary contributions, private pension, home savings, flat minimum | 1501 to 1554 |
| 16 | DS | Special expenses outside the flat minimum: compulsory contributions, employer pension schemes, donations, losses carried forward | 1601 to 1639 |
| 17 | CE | Extraordinary charges | 1701 to 1741 |
| 18 | DD | Various requests: depreciation, investment credits, hiring credit, child bonus | 1801 to 1845 |
| 19 | RD | Tax withheld at source; foreign tax; DAC 6 question | 1901 to 1921 |
| 20 | Revenu imposable 2025 | Summary of net income, special expenses, taxable income; signatures | 2001 to 2038 |

Every household fills page 1, the civil status part of page 3 and page 20. Residents use the rest of page 3 for their options; non-residents use page 4. Page 2 is for households with children. The other pages are filled only when the household has that income or expense.

### Pages 1 to 4: the household

**Page 1.** Pick the tax office (bureau d'imposition) from the list at the top of the PDF. Box 109 is the file number (numéro de dossier), compulsory if one has been given. Boxes 116 to 125 are the current address. Boxes 126 to 137 are used only when the address changed between 1 January and 31 December 2025. Non-residents give the tax identification number of their country of residence in 138 or 139 and the issuing country in 140 or 141.

**Page 2, children.** Section 1 lists the children who were part of the household: (a) under 21 on 1 January 2025 or born in 2025, boxes 201 to 212; (b) 21 or older and in continuous vocational training or studies, boxes 213 to 224, with the school or university; (c) 21 or older and receiving the continued family allowance (disabled children), boxes 225 to 227. The tick box on each row (203, 206, 209, 212, 215, 219, 223, 227) asks for the child tax reduction (modération d'impôt). Tick it only when the reduction was not already given as family allowance, State aid for higher education or volunteer aid. Unmarried parents living together with a common child for whom none of these was paid: one parent only gets the reduction, named on modèle 104.

**Page 2, single-parent tax credit.** Box 228 asks for the crédit d'impôt monoparental. The form reserves it for a person in class 1a with at least one child in the household, to whom the credit was not already paid through the employer or a pension fund, and refuses it when both parents share a home with the child. Boxes 229 to 236 take each child's name and the monthly amount of support received (maintenance, upkeep and schooling costs paid by the other parent; orphans' pensions and family allowances do not count). Box 237: if no income is declared on any income page, state the means of living.

**Page 3, civil status.** Tick one of 301 (single), 302 (married), 303 (divorced), 304 (widowed) with the date in 305, or one of the separation boxes 306 to 308 with the date in 309.

**Page 3, joint or individual taxation.** Married residents are taxed jointly unless they choose otherwise.

| Situation | Box | What it does |
|---|---|---|
| One resident spouse, one non-resident spouse | 310 | Asks for joint taxation (art. 3 d) LIR). The couple declares that the resident spouse earns in Luxembourg at least 90% of the household's professional income. Both sign; the non-resident's income must be proven |
| Going back to the default | 311 | Withdraws earlier choices for 2025 |
| Partners (registered partnership) | 312 to 315 | Asks for joint taxation (art. 3bis LIR). The partners declare a shared home and a partnership that lasted from the start to the end of 2025. Date of the partnership declaration in 313; the official document is attached (314) or already filed (315). Both partners sign |
| Married or jointly taxed: choice of method | 316, then one of 317, 318, 319 | 317 joint taxation (art. 3 LIR); 318 pure individual taxation (art. 3ter(2)); 319 individual taxation with reallocation of income (art. 3ter(3)) |
| Split of common advances | 320, 321 | Percentages for each person, for 318 and 319 |
| Split of the common adjusted taxable income | 322, 323 | Percentages for each person, for 319 only |

If boxes 316 and 317 to 319 are left empty, spouses are taxed jointly, unless they jointly chose otherwise by 31 December 2026. The choice counts only with both signatures on page 20. Empty percentage boxes mean 50% each. The MyGuichet assistant cannot be used to ask for individual taxation (see "Deadlines and filing").

**Page 4** is for non-residents; see "Cross-border points".

### Pages 5 to 12: income

Each income page ends with a net total that the form carries to page 20.

| Page | Lines | Boxes (taxpayer, spouse or partner; then the two exempt columns) | Carried to |
|---|---|---|---|
| 5 trade | A profit of a sole proprietorship 501 to 504; B share of profit in a partnership 505 to 508; C other profit: receipts such as insurance commissions 509 to 512, flat expenses 513 to 516, expenses per annex 517 to 520; D gain on sale or cessation 521 to 524; total 525 to 528; exemption under art. 50ter (attach annex 760) 529, 530 | Net 532 to 535 | 2001 to 2004 |
| 5 farming, forestry | A farm profit (modèle 141 or 144) 536 to 539; B share in a joint farm 540 to 543; C forestry receipts 544 to 547 and expenses 548 to 551; D gain on sale or cessation 552 to 555; deduction for new investment (art. 128ter) 560, 561; art. 50ter 562, 563 | Net 565 to 568 | 2005 to 2008 |
| 6 liberal profession | A.1 profit from a balance sheet and profit and loss account (attached) 601 to 604; A.2 receipts and expenses method, VAT included: receipts per annex 605 to 608, operating expenses per modèle 152, 609 to 612; B share in a joint practice 613 to 616; C gain on sale or cessation 617 to 620; D attendance fees (for example municipal councils) gross 621 to 624, expenses 625 to 628; E directors' fees (tantièmes) gross 633 to 636, expenses 637 to 640; art. 50ter 645, 646 | Net 648 to 651 | 2009 to 2012 |
| 7 salary | A first employment contract 701 to 704; B second contract 705 to 708; C sickness, maternity, accident and unemployment benefits 709 to 712; D other 714 to 717 (describe in 713); E gross salary under the flat-rate regime of art. 137(5) and 137(5a) 722 to 725; total 726 to 729 | Net 759 to 762 | 2013 to 2016 |
| 8 pensions | A pensions from former employers or pension funds, gross 801 to 808; B monthly life annuity from a private pension contract 813 to 816, less the 50% exemption 817 to 820; C other annuities 821 to 824, less exemption of 50% at most 825 to 828; other exemptions 829 to 843; flat costs 852 to 855 | Net 856 to 859 | 2017 to 2020 |
| 9 investment income | B income under Luxembourg withholding (dividends and similar) 901, 902; C income without Luxembourg withholding: a) securities from treaty countries 903 to 906, b) from other countries 907 to 910, c) from SPF, Luxembourg funds and SICAR 911 to 914, d) interest on bonds, savings deposits and other claims 915 to 918; D other 919 to 922; flat costs 927 to 930; exempt slice 931 to 934 | Net 935 to 938 | 2021 to 2024 |
| 10 rental | A rent from built property (modèle 190/210), land (modèle 195) and movable goods 1001 to 1004; B share in co-owned property (models 200 and 190/210) 1005 to 1008; C mineral extraction rights 1009 to 1012; D royalties for patents and copyright 1013 to 1016; E rental loss on a building under construction 1017 to 1020; F interest on the owner-occupied home 1021 to 1024 and the not yet deducted part of major costs 1025 to 1028 | Total 1029 to 1032 | 2025 to 2028 |
| 11 miscellaneous | A sale of a substantial shareholding: speculation gain 1101 to 1104, gain on sale 1105 to 1108; B gains on private assets (modèle 700): speculation gain 1109 to 1112, gain on sale 1113 to 1116; C occasional services: receipts 1117 to 1120, costs 1121 to 1124; D capital or yearly withdrawal from a private pension contract 1125 to 1128; E other repayment from such a contract 1129 to 1132 | 1133 to 1136 | 2029 to 2032 |

Points the form itself makes on these pages:

- **Salary page, deductions.** Line a) takes exempt pay: overtime 730 to 733, supplements for night, Sunday and public holiday work 734 to 737, other exemptions 738 to 741 (describe in 742). Line b) is the costs of earning income, boxes 743 to 746: the flat minimum, or actual costs with details attached. Line c) is commuting, boxes 747 to 750, with the place of work in 751 to 754. With more than one place of work, fill boxes 763 to 778 (commune, period, days a week or a month). The salary certificates are attached.
- **Salary and pension pages point elsewhere for two figures.** Compulsory contributions go on page 16 (1601 to 1604). Tax withheld goes on page 19 (1901, 1902 for salary; 1903, 1904 for pensions).
- **Investment income.** Interest that bore the Luxembourg final withholding tax on savings interest (law of 23 December 2005) is not declared (line A has no boxes). Costs directly linked to an investment are deducted from that income, with details on an annex or modèle 180.
- **Dividend exemption, page 9.** Article 115, no 15a covers the income types specified in art. 146(1), nos 1 and 3, and (2), within the stated art. 10 income categories, paid by a fully taxable resident capital company, a treaty-state capital company fully liable to a corresponding corporate income tax, or an EU-resident company within art. 2 of Directive 2011/96/EU. The share-exchange restriction also matters: where the original shares would not have qualified, the replacement shares do not gain the exemption merely by exchange under art. 22bis or 102(10); that restriction no longer covers distributions after the fifth tax year following the exchange. Establish the actual payer, income and share-history legal classifications first. An SPF, fund, SICAR or other security must not receive 50% relief merely because it appears on page 9. If those classifications or the exchange rule are unresolved, hold the exemption and the dependent net amount; check this point with one of our partner accountants. This form map does not determine the underlying classifications. https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2025.pdf
- **Owner-occupied home.** The rental value is set at 0% of the unit value. Line F deducts the interest, within the ceiling that depends on the date the home became available. Section L2 lists each loan (lender, purpose, debt at 31/12/2025, interest paid net of subsidies) in boxes 1033 to 1047, and the home's address and availability date in 1048 to 1051 (home A) and 1052 to 1055 (home B). Since tax year 2023 the rental value follows actual availability, not actual occupation.
- **Property bought or sold.** Section D2 on page 11 (boxes 1139 to 1173) lists every purchase and sale: date of the notarial deed, kind of property, location, area, the other party and the price. A sale also needs modèle 700.
- **Extraordinary income, page 12.** The filer names the income (1201 to 1212) and places the amount on the line of the rule that applies: spreading under art. 132(1) in 1215, 1216; half the global rate under art. 132(2) in 1217, 1218; a quarter of the global rate under art. 132(3) in 1219, 1220; art. 133 in 1221, 1222. These amounts stay included in total net income.
- **Extra-professional abatement, page 8.** Tick 860 to ask for the abatement of art. 129b(2)(c) LIR and give the date the pension started in 861. The form's condition: one of the two earns business, farming, professional or salary income, and the other's pension or annuity began less than 36 months before the tax year started.
- **Dependency contribution.** Pages 8, 9, 10 and 11 each end with a line for the income that bears the dependency insurance contribution (862, 863; 939, 940; 1056, 1057; 1137, 1138).

**Business annexes, by name only.** Trading profit: modèle 110 (declaration of trading profit and municipal business tax). Liberal profession on the receipts and expenses method: modèle 152 (operating expenses paid), plus a statement of receipts. Balance sheet method: the unabridged balance sheet and profit and loss account. Investment tax credit: modèle 800. Credit for hiring unemployed people: modèle 805. Intellectual property exemption: annex 760. What goes into the profit itself (deductible costs, depreciation, the self-employed credits) is in [luxembourg-income-tax](luxembourg-income-tax.md).

### Pages 13 to 16: special expenses (dépenses spéciales)

Only expenses that are neither business expenses nor costs of earning income, and that are not linked to exempt income, go here.

**Part 1, covered by the flat minimum (pages 13 to 15).**

| Item | Boxes | Rule |
|---|---|---|
| A.1 Annuities and permanent charges owed under a specific obligation | 1301, 1302 | Details of each payee in 1310 to 1339 |
| A.2 Maintenance paid to a divorced spouse: divorce by mutual consent | 1303, 1304 | At most EUR 24,000 a year per divorced spouse (art. 109bis(2) LIR; the ceiling covers all three cases) |
| A.2 Set by a court, divorce pronounced after 31/12/1997 | 1305, 1306 | Same ceiling |
| A.2 Set by a court, divorce pronounced before 1/1/1998 | 1308, 1309, with tick box 1307 | Same ceiling. Tick 1307: a joint request of the payer and the recipient is attached. The request counts for one tax year and cannot be withdrawn (art. 109bis(1) no 3 LIR) |
| B.a Interest on consumer loans (car, furniture and similar) | Rows 1401 to 1435 | Interest on built property does not go here; it goes on page 10 |
| B.b Premiums for life, death, accident, disability, health and liability insurance with approved insurers based in an EU member state; contributions to recognised mutual societies | Rows 1436 to 1467 | Not deductible: damage, theft, fire, glass breakage, comprehensive car cover |
| Total of B.a and B.b | 1468 (taxpayer), 1469 (spouse or partner) | The PDF adds the interest column and the premium column of each person into one total |
| Ceiling for B.a and B.b together | 1470 (ceiling), 1471 (amount allowed) | The filer enters the lower of the two totals added together and the ceiling |
| Single premium for decreasing term death cover securing a loan | Tick 1472, 1473 (professional equipment) or 1474, 1475 (own home); number of children 1476, 1477 | Raises the ceiling; each child's increase is used by one adult only |
| C Voluntary or continued health and pension insurance contributions, purchase of insurance periods | 1501, 1502 | No ceiling printed on the form |
| D Private pension, art. 111bis contracts | Rows 1503 to 1512; totals 1513, 1514 | Contract start and end dates on each row |
| D Payments under art. 111ter (pan-European pension product) | Rows 1515 to 1524; totals 1525, 1526 | |
| D Amount allowed | 1527, 1528 | Ceiling EUR 3,200 for each of the two people |
| E Home savings contributions to approved EU building societies | Rows 1529 to 1548; totals 1549, 1550; amount allowed 1551, 1552 | Ceiling in the rates table |
| Total of part 1 | 1553 | |
| Flat minimum | 1554 | Replaces 1553 when it is higher |

**Part 2, outside the flat minimum (page 16).**

| Item | Boxes | Rule |
|---|---|---|
| A Compulsory contributions to a Luxembourg or foreign social security body, of employees and of the self-employed, and the pension deduction in the public sector | 1601, 1602 (linked to taxable income); 1603, 1604 (linked to exempt income) | From the salary or pension certificate. A self-employed person takes the figure shown as "cotisations déductibles" on the CCSS statement (ACD tutorial) |
| B.1 Employee's own contributions to an employer pension scheme (law of 8 June 1999) | 1605 to 1608 | Ceiling EUR 1,200 |
| B.2 Contributions of a self-employed person to such a scheme | 1609, 1610 | Deductible within the limits of the law; attach the certificate of the approved manager |
| C Donations carried over from 2023 and from 2024 | 1611, 1612 and 1613, 1614 | |
| C Donations paid in 2025 | Rows 1615 to 1632; totals 1633, 1634 | Limits in the rates table; excess listed on an annex |
| D Business losses that can be carried forward (art. 114 LIR) | 1635 to 1638 | Detail on an annex |
| Total special expenses | 1639 | Carried to page 20, box 2037 |

**What the PDF does not calculate.** The fillable PDF adds up many totals, but its own notes say that several boxes are left to the filer:

- Box 1471: the total of 1468 and 1469 is not carried over. Enter the deductible amount, taking the ceiling in 1470 into account.
- Boxes 1527 and 1528: the totals in 1513, 1514, 1525 and 1526 are not carried over. Enter the deductible amounts within the limits.
- Boxes 1551 and 1552: the totals in 1549 and 1550 are not carried over. Enter the deductible amounts within the limits.
- Boxes 1633 and 1634: the deductible donations are not calculated. Enter the amount within the limits.
- Boxes 935 to 938: the net investment income is not calculated. Complete the boxes.

The PDF then builds box 1553 from 1301 to 1309, 1471, 1501, 1502, 1527, 1528, 1551 and 1552. It takes the higher of 1553 and 1554, adds 1601 and 1602, 1605 and 1606, 1609 and 1610, 1611 to 1614, 1633 and 1634, 1635 and 1636, and writes the result in 1639.

### Page 17: extraordinary charges (charges extraordinaires)

- **Actual charges (art. 127 LIR).** Tick 1701 and enter the amounts in 1702, 1703, with the detail in 1704 to 1707. For illness costs, attach the gross amount, the detail of the costs and of the refunds from third parties. For support of needy parents, give their names, their income, the period, the amount and the household they belong to.
- **Disability and infirmity (flat abatement).** Tick 1708. Medical certificate already filed (1709, 1712) or attached (1710, 1713); rate of reduction of working capacity in 1711, 1714.
- **Household help, care for dependence, childcare (flat abatement).** Tick 1715. Name of the payee (domestic worker, crèche and so on) in 1716, 1717; monthly cost in 1718, 1719; number of months in 1720, 1721; yearly cost in 1722, 1723. Enter the actual costs. The ACD grants the abatement within the yearly and monthly limits in the rates table. Domestic staff must be declared to social security. Childcare counts for children under 14 on 1 January of the tax year who give a child tax reduction (no age limit for disabled children), in approved crèches, day centres or with approved child minders.
- **Children not in the household.** Tick 1724. Children under 21 (or born in 2025) whose upkeep and schooling the filer paid for more than 50%: boxes 1725 to 1733. Children of 21 or older whose upkeep and study costs the filer paid for more than 50%: boxes 1734 to 1741, with the school or university. Not granted when both parents share a home with the child.

The filer does not subtract these abatements on page 20. They appear in the part of page 20 reserved for the administration.

### Page 18: various requests (diverses demandes)

- Depreciation under art. 32(1a) LIR: tick the income category (1801 to 1806) and give the depreciation not deducted in the 2025 tax balance sheet (1807, 1808) and the deferred depreciation deducted (1809, 1810). A tax balance sheet must support the request.
- Investment tax credits (art. 152bis LIR): tick 1811, 1814 or 1817 and carry the amounts from boxes 213, 214 and 215 of modèle 800 into 1812, 1813; 1815, 1816; 1818, 1819.
- Credit for hiring unemployed people: tick 1820, amounts from line 20 of modèle 805 in 1821, 1822; attach the ADEM certificate for each employee.
- Special farming abatement: tick 1823, amounts in 1824, 1825.
- Overtime tax credit (CIHS): tick 1826 (taxpayer) or 1827 (spouse or partner).
- Child bonus: tick 1828 for a child whose right to the child tax reduction ended in 2023 or 2024, and list the child in 1829 to 1836. Tick 1837 for a child who is not part of the household and lives in alternating residence with two people who share parental authority and both receive the family allowance; list the child in 1838 to 1845.
- The page has no box for the tax credit for the self-employed. See "Not yet confirmed".

### Page 19: tax withheld, foreign tax, DAC 6

| Line | Boxes |
|---|---|
| Tax withheld on salary | 1901, 1902 |
| Tax withheld on pensions | 1903, 1904 |
| Tax withheld on investment income (dividends and similar) | 1905, 1906 |
| Foreign tax creditable under a tax treaty | 1907, 1908 |
| Foreign tax creditable where there is no treaty (per annex) | 1909, 1910 |
| Luxembourg withholding on savings interest (art. 6 of the law of 23 December 2005) on interest that belongs to business profit | 1911, 1912 |
| Tax withheld on directors' fees | 1913, 1914 |

The DAC 6 question asks whether the taxpayer used a reportable cross-border arrangement during the year: yes 1915, no 1916, with the arrangement reference numbers in 1917, 1918 and remarks in 1919 to 1921.

### Page 20: taxable income and signatures

Boxes 2001 to 2032 repeat the net total of each income page. Boxes 2033 to 2036 are total net income. Box 2037 is the special expenses from box 1639. Box 2038 is taxable income (revenu imposable): the PDF computes it as 2033 plus 2034 less 1639.

The part "Réservé à l'Administration" shows what the ACD applies after box 2038: the abatements for extraordinary charges (art. 127 and 127bis LIR), the abatement of art. 153(5) LIR, the extra-professional abatement (art. 129b), the special property abatements (art. 129e, 129f), the adjusted taxable income (art. 126), extraordinary income at a special rate, the income taxed on the scale and the single-parent tax credit. The filer leaves this part empty.

The form has no box for income tax advances already paid. Sign and date at the bottom. An unsigned return counts as not filed. Both spouses or partners sign when a joint request or a choice of method is made.

**Working-paper control.** In any supporting working paper, keep source amounts as labelled inputs and link every total and capped deduction to its source lines with formulas. Recalculate and reconcile those formulas before transfer. This does not change the official PDF: its manual fields still require the supported deductible result, and a box must not be filled from an unresolved sign, eligibility or certificate-component assumption.

## Deadlines and filing

**Deadline.** The return for income of 2025 is due by 31 December 2026. The forms have been online since 7 April 2026. The rule since tax year 2022 is 31 December of the year after the tax year.

**No extension.** The ACD resident FAQ (question 1.3) says an extension of the deadline for the income tax return beyond 31 December is not possible, and that a missing document does not justify one: attach last year's document, or file without it and note that it will follow.

**Three ways to file.**

| Channel | What it needs | Notes |
|---|---|---|
| MyGuichet electronic assistant ("ACD (Modèle 100)" procedure) | A 13-digit national identification number, and a LuxTrust product or a Luxembourg electronic identity card to sign. An eIDAS identity from another country cannot sign | Since tax year 2024 every category of income can be declared. Guichet describes automated processing for this route, with possible subsequent ACD control for 5 years; this is not proof of acceptance or of the processing of a particular return. The filer must consent to automated processing; a filer who does not consent uses the PDF or paper |
| PDF Form 100 F sent through MyGuichet (PDF filing procedure) | A LuxTrust product | For people the assistant excludes, and for anyone who prefers the form |
| Paper | Post to the competent tax office, or its letterbox | Email is not accepted |

**Who cannot use the assistant** (Guichet.lu): a person married more than once in the tax year; a person who changed country of residence in the year; a couple taxed jointly whose two members do not live in the same country; anyone asking, or who asked earlier, for joint taxation of a resident with a non-resident spouse (box 310), or for individual taxation, pure or with reallocation (boxes 318, 319). These people file the PDF or paper form.

**Signatures in MyGuichet.** For joint taxation without an agent, both people sign. If both have their own certificate, the first signs and sends the return to the other's private space for the second signature. If only one has a certificate, that person signs twice and attaches the mandate (modèle 101) for the other.

**Agents.** An agent (a tax adviser, or a relative) needs a mandate from the taxpayer and attaches modèle 101 to the electronic return. A lawyer does not need it. When one of two jointly taxed people died in the year, the death certificate replaces the mandate.

**Attachments.** Apply the ACD list to the actual situation; these are conditional requirements, not four documents every filer always has to supply:

1. The yearly salary and/or pension certificate where that income is declared.
2. The bank certificate for a mortgage taken out during the tax year, showing the balance at year end, the interest paid and any housing aid subsidies.
3. The partnership declaration, in the first year of joint taxation of partners.
4. The mandate (modèle 101) for the applicable digital representation route, subject to the signature and agent exceptions above.

The ACD annexes (for example modèle 110, 152, 190/210, 700, 800) are compulsory when the situation calls for them. In the assistant, the compulsory uploads are selected from the answers given. The ACD can always ask for more supporting documents, so keep certificates for insurance, loan interest, private pension, home savings, donations, childcare and social contributions.

**Pre-filled simple return.** The ACD sent an eligible group of people a pre-filled simple return on 30 March 2026. If its data are right, they check and sign it. Otherwise they file through one of the three channels above.

**XML pre-fill.** The MyGuichet procedure can be pre-filled with an XML file in the ACD's schema for the tax year. The ACD offers no test platform; the assistant checks the content online.

**After filing.** The ACD issues an assessment notice (bulletin). Paying the balance, advances and objections are in [luxembourg-income-tax](luxembourg-income-tax.md).

## Penalties and interest

- **Late filing or no filing.** The form itself warns of a tax supplement. The tax office can set a supplement of up to 10% of the tax (ACD, "Prélèvements supplémentaires").
- **Penalty payment (astreinte).** The office first grants a last deadline and announces the amount, then fixes it if nothing arrives.
- **Refusal to file.** The office must fix the tax by estimate (taxation d'office).
- **Unsigned return.** Counts as not filed (page 20).
- **Voluntary returns.** A person with no duty to file who files after 31 December of the following year is not taken into account.
- Late payment interest is in [luxembourg-income-tax](luxembourg-income-tax.md).

## Cross-border points

- **Part-year residents, box 401.** A person resident for part of the year only can ask to be taxed as a resident for the whole year, on proof of the year's income. Tax withheld in excess is then refunded.
- **Treated like a resident, box 402.** The request under art. 157ter LIR, or art. 24 § 4a of the Belgium treaty, needs one of the three conditions in the rates table. For a married non-resident couple it is enough that one spouse meets the condition; both sign on page 20. All income, Luxembourg and foreign, of both must then be declared: income independently established as exempt goes in the "Revenus exonérés" columns. Foreign origin alone does not establish treaty exemption or a foreign tax credit; unresolved source, treaty or credit classification blocks the dependent allocation and calculation. Box 403 withdraws an earlier request.
- **Non-resident partners, boxes 404 to 407.** Joint taxation under art. 157ter(5) LIR, with the same shared-home and whole-year conditions as box 312.
- **Options for non-residents treated like residents, boxes 408 to 415.** 409 joint taxation, 410 pure individual taxation (split of advances in 412, 413), 411 individual taxation with reallocation (split in 414, 415). Without a choice, the couple is taxed jointly.
- **Address for notices.** A non-resident can elect a domicile in Luxembourg for the delivery of tax notices with annex 102 F.
- **Exempt columns.** The "Revenus exonérés" columns exist on every income page and for contributions linked to exempt income (1603, 1604), employee pension scheme contributions (1607, 1608) and losses (1637, 1638).
- **Foreign tax.** Creditable foreign tax goes on page 19 (1907 to 1910).
- **Non-residents and special expenses.** The ACD states that a non-resident with special expenses other than social contributions above the flat minimum must file Form 100, under the conditions of art. 157ter LIR.

Which country may tax, the 90% test, frontier workers and treaty days are in [lu-cross-border](lu-cross-border.md).

## Two worked examples that recompute

The examples stop at box 2038. The tax itself is computed with [luxembourg-income-tax](luxembourg-income-tax.md). All input amounts are invented.

### Example 1: single self-employed consultant, receipts and expenses method

A single resident runs a liberal profession and keeps a receipts and expenses record. Receipts for 2025, VAT included: EUR 92,000 (box 605, with a statement of receipts). Operating expenses paid, per modèle 152: EUR 31,000 (box 609). The CCSS statement shows EUR 8,400 of deductible contributions (box 1601). Liability and health insurance premiums: EUR 900 (row starting at 1436, total in 1468). Private pension contract payments: EUR 3,600 (row starting at 1503, total in 1513). Donations to an approved body: EUR 500 (row starting at 1615).

1. Page 6: net profit 648 = 92,000 less 31,000 = 61,000. It is repeated in 2009.
2. Page 14: ceiling 1470 = 672 (one adult, no child). Box 1471 = the lower of 900 and 672 = 672.
3. Page 15: box 1527 = the lower of 3,600 and 3,200 = 3,200.
4. Box 1553 = 672 + 3,200 = 3,872. The flat minimum in 1554 is 480, so 3,872 stands.
5. Page 16: donations 500 are at least 120 and below 20% of net income (12,200), so 1633 = 500.
6. Box 1639 = 3,872 + 8,400 + 500 = 12,772, carried to 2037.
7. Page 20: box 2038 = 61,000 less 12,772 = 48,228.

```oa-check
name: Example 1, single liberal profession, boxes 648 to 2038 (2025 form)
inputs:
  receipts_605: 92000
  expenses_609: 31000
  ccss_1601: 8400
  premiums_1468: 900
  ceiling_1470: 672
  pension_paid_1513: 3600
  pension_cap: 3200
  donations_paid: 500
  flat_minimum_1554: 480
steps:
  - profit_648: receipts_605 - expenses_609
  - box_1471: min(premiums_1468, ceiling_1470)
  - box_1527: min(pension_paid_1513, pension_cap)
  - box_1553: box_1471 + box_1527
  - covered: max(box_1553, flat_minimum_1554)
  - donation_limit: profit_648 * 0.20
  - box_1633: min(donations_paid, donation_limit)
  - box_1639: covered + ccss_1601 + box_1633
  - box_2038: profit_648 - box_1639
expected:
  profit_648: 61000.00
  box_1471: 672.00
  box_1527: 3200.00
  box_1553: 3872.00
  donation_limit: 12200.00
  box_1639: 12772.00
  box_2038: 48228.00
```

### Example 2: married couple, both employed, one child in a crèche

A married resident couple is taxed jointly and has one child aged 3. Gross salaries on the certificates: EUR 68,000 (box 701) and EUR 41,000 (box 702). Distance from home to work: 12 units for the first, 35 units for the second. Compulsory contributions on the certificates: EUR 7,820 (box 1601) and EUR 4,715 (box 1602). Insurance premiums of the household: EUR 2,400 (total of 1468 and 1469). Private pension payments: EUR 3,200 (box 1513) and EUR 2,000 (box 1514). Crèche: EUR 600 a month for 12 months.

1. Page 7, costs of earning income: 540 in 743 and 540 in 744.
2. Page 7, commuting: first spouse (12 less 4) x 99 = 792 in 747. Second spouse: the distance is above 30 units, so the limit applies: 2,574 in 748.
3. Net salary: 759 = 68,000 less 540 less 792 = 66,668. 760 = 41,000 less 540 less 2,574 = 37,886.
4. Page 14: ceiling 1470 = 672 x 3 (two adults and one child) = 2,016. Box 1471 = the lower of 2,400 and 2,016 = 2,016.
5. Page 15: 1527 = 3,200; 1528 = 2,000.
6. Box 1553 = 2,016 + 3,200 + 2,000 = 7,216. The flat minimum in 1554 is 960 (480 doubled, both have a salary), so 7,216 stands.
7. Box 1639 = 7,216 + 7,820 + 4,715 = 19,751, carried to 2037.
8. Page 20: box 2038 = 66,668 + 37,886 less 19,751 = 84,803.
9. Page 17: tick 1715, crèche name in 1716, 600 in 1718, 12 in 1720, 7,200 in 1722. The abatement the ACD can grant is the lower of the actual cost and EUR 450 for each month: 5,400. It is not subtracted in box 2038; the ACD applies it afterwards.

```oa-check
name: Example 2, married couple both employed, boxes 759 to 2038 and childcare abatement (2025 form)
inputs:
  salary_701: 68000
  salary_702: 41000
  flat_costs: 540
  units_1: 12
  units_2: 35
  free_units: 4
  max_units: 30
  per_unit: 99
  contributions_1601: 7820
  contributions_1602: 4715
  premiums_total: 2400
  ceiling_unit: 672
  ceiling_persons: 3
  pension_1513: 3200
  pension_1514: 2000
  pension_cap: 3200
  flat_minimum_1554: 960
  creche_month: 600
  creche_months: 12
  abatement_month: 450
steps:
  - commute_747: (min(units_1, max_units) - free_units) * per_unit
  - commute_748: (min(units_2, max_units) - free_units) * per_unit
  - net_759: salary_701 - flat_costs - commute_747
  - net_760: salary_702 - flat_costs - commute_748
  - ceiling_1470: ceiling_unit * ceiling_persons
  - box_1471: min(premiums_total, ceiling_1470)
  - box_1527: min(pension_1513, pension_cap)
  - box_1528: min(pension_1514, pension_cap)
  - box_1553: box_1471 + box_1527 + box_1528
  - covered: max(box_1553, flat_minimum_1554)
  - box_1639: covered + contributions_1601 + contributions_1602
  - box_2038: net_759 + net_760 - box_1639
  - creche_1722: creche_month * creche_months
  - childcare_abatement: min(creche_month, abatement_month) * creche_months
expected:
  commute_747: 792.00
  commute_748: 2574.00
  net_759: 66668.00
  net_760: 37886.00
  ceiling_1470: 2016.00
  box_1471: 2016.00
  box_1553: 7216.00
  box_1639: 19751.00
  box_2038: 84803.00
  creche_1722: 7200.00
  childcare_abatement: 5400.00
```

## Ask the client first

1. **Which tax year, and resident or non-resident for the whole of it?** This map is for 2025 only. A move in or out during the year changes the pages used (box 401, page 4) and rules out the MyGuichet assistant.
2. **Civil status on 1 January and any change in the year** (marriage, partnership, separation, divorce, death), and whether the couple wants joint or individual taxation. Individual taxation and the resident with non-resident spouse request cannot go through the assistant.
3. **Children:** dates of birth, whether they live in the household, whether family allowance or study aid was paid, support received from the other parent, childcare costs by month.
4. **Every kind of income, per person:** salary and pension certificates (how many tax cards), business or professional activity and its accounting method, investment income, rent, property bought or sold, foreign income.
5. **Certificates for deductions:** CCSS statement, insurer certificates, loan interest, private pension and home savings statements, donation receipts, mortgage certificate and the date the home became available.
6. **How the return will be filed and by whom:** LuxTrust or eID for each signer, or an agent with modèle 101; the file number (box 109) and the competent tax office.

## Mistakes to avoid

- **11 December 2026:** Form 163 is conditional on being outside assessment and wanting an adjustment; it does not replace a valid requested assessment. Apply the 2025 filing boundary, dividend eligibility and attachments to their actual conditions, and never reuse a 2025 box or an unproved sign for another return.

## Sources

| Source | URL | Read on |
|---|---|---|
| ACD, modèle 100 F for tax year 2025, blank fillable PDF. Read for every box on its 20 pages, and for the notes and calculation rules built into the PDF (boxes 935 to 938, 1471, 1527, 1528, 1551 to 1554, 1633, 1634, 1639, 2038) | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf | 2026-12-04 |
| Loi modifiée du 4 décembre 1967 concernant l'impôt sur le revenu (LIR), ACD coordinated text in force at 1 January 2025. Read for art. 105bis(3), 107(1), 109(1) no 3, 109bis, 110 no 3, 111(5), 111bis(7), 111ter, 113, 115 no 15, 118, 123bis, 127bis and 153(1) | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2025.pdf | 2026-12-04 |
| ACD, forms for individuals. Read for the list of forms and annexes (100 F, 100 D, 101, 102, 104, 110, 152, 180, 190/210, 195, 200, 700) and the filing channels | https://impotsdirects.public.lu/fr/formulaires/pers_physiques.html | 2026-12-04 |
| ACD, Imposition par voie d'assiette (page last updated 28/10/2024). Read for who must file and who files on request, residents and non-residents | https://impotsdirects.public.lu/fr/az/i/impot_assiet_revenu.html | 2026-12-04 |
| ACD, FAQ for residents. Read for questions 1.1, 1.3, 1.4, 1.8 and 1.9: filing duty table, deadline, no extension, channels, ceiling example of 672 per person | https://impotsdirects.public.lu/fr/support/foire-aux-questions/faq-fr/residents.html | 2026-12-04 |
| Règlement grand-ducal of 13 March 1970 implementing art. 116 LIR. Read for art. 1 to 3, 7 and 8 | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/1970/03/13/n2/jo/fr/html/eli-etat-leg-rgd-1970-03-13-n2-jo-fr-html.html | 2026-12-04 |
| ACD, news of 12 March 2026. Read for the date the 2025 forms went online, the deadline and the pre-filled simple return | https://impotsdirects.public.lu/fr/archive/Actualites/actu12032026.html | 2026-12-04 |
| ACD, Dépôt / Remise (page last updated 18/11/2024). Read for the deadline rule since tax year 2022 | https://impotsdirects.public.lu/fr/az/d/delais/depot.html | 2026-12-04 |
| ACD, Pièces justificatives obligatoires, Modèle 100. Read for the four compulsory attachments | https://impotsdirects.public.lu/fr/az/p/pieces-justificatives-obligatoires-modele-100.html | 2026-12-04 |
| ACD, electronic exchanges, Déclaration des personnes physiques. Read for the MyGuichet procedure, the agent mandate, the PDF alternative and the XML schema | https://impotsdirects.public.lu/fr/echanges_electroniques/decl_pph.html | 2026-12-04 |
| Guichet.lu, Déclaration pour l'impôt sur le revenu pour personnes physiques (last changed 07.04.2026). Read for the assistant, exclusions, prerequisites, mandate, signatures, attachments and consent | https://guichet.public.lu/fr/citoyens/fiscalite/declaration-impot-decompte/activite-professionnelle/declaration-revenus/declaration-impot-electronique.html | 2026-12-04 |
| ACD, 123easy tutorial for the MyGuichet assistant (English). Read for the consent page, the eligibility questions and the CCSS line for the self-employed | https://123easy.public.lu/dam-assets/tutorials/english-version-tutorial-screenshots.pdf | 2026-12-04 |
| ACD, Prélèvements supplémentaires. Read for the late filing supplement, the astreinte and the estimated assessment | https://impotsdirects.public.lu/fr/az/p/prelev.html | 2026-12-04 |
| ACD, Dépenses spéciales. Read for the list, the flat minimum and the non-resident rule | https://impotsdirects.public.lu/fr/az/d/depens_spe.html | 2026-12-04 |
| ACD, Cotisations et primes d'assurance. Read for deductible premiums, the ceiling of 672 and its increases | https://impotsdirects.public.lu/fr/az/c/cotis_prim.html | 2026-12-04 |
| ACD, Prévoyance-vieillesse. Read for the ceiling for tax years 2017 to 2025 and from tax year 2026 | https://impotsdirects.public.lu/fr/az/p/prevoyance_vieillesse.html | 2026-12-04 |
| ACD, Cotisations d'épargne-logement. Read for the two ceilings and their increases | https://impotsdirects.public.lu/fr/az/c/cotis-epargne-logement.html | 2026-12-04 |
| ACD, Abattement forfaitaire pour frais de domesticité, frais d'aides et de soins, frais de garde d'enfant. Read for the yearly and monthly limits and the conditions | https://impotsdirects.public.lu/fr/az/a/abat_forf_dom.html | 2026-12-04 |
| ACD, Abattement pour enfants à charge ne faisant pas partie du ménage. Read for the ceiling per child from tax year 2025 | https://impotsdirects.public.lu/fr/az/a/abat-enf-hors-menage.html | 2026-12-04 |
| ACD, CII et CI-CO2 indépendant pour l'année d'imposition 2025. Read for the sentence that the credit is given only through an assessment | https://impotsdirects.public.lu/fr/az/c/CII/credit-indep-2025.html | 2026-12-04 |

| LIR art. 115, no 15a, complete dividend-exemption paragraph. Additional retained 2025 official-text context read 11 December; original PDF obtained 4 December, not fetched again | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2025.pdf | 2026-12-11 |

Topic outline adapted from the Luxembourg skills by BravoLisa (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/; text rewritten and every figure re-read from the official sources above). Tax and accounting knowledge: BravoLisa - https://bravolisa.lu

Not yet confirmed:

- **The 2026 form.** The actual tax-year 2026 Form 100 edition, box numbers, pages and printed amounts have not been verified here. Do not populate a 2026 return from this 2025 map. The separately read private pension ceiling is EUR 4,500 from tax year 2026; it does not validate any 2026 field mapping or establish whether a form is currently published. Check this point with one of our partner accountants.
- **Filing threshold scope.** The 2025 boundary above follows art. 2, 2° of the 1970 regulation together with the actual 2025 scale in art. 118 LIR; a single administrative sentence repeating the combined amount is not necessary to that chain. The original journal text does not certify every later amendment or another tax year. Later-year thresholds require their own applicable text; do not roll this amount forward.
- **Tax credit for the self-employed on the paper form.** Page 18 has no request box. Automatic grant from profit without a request is unproved here: do not promise it or invent a request field. Hold the unresolved request/award outcome and check this point with one of our partner accountants.
- **Certificate lines.** The exact salary-certificate (modèle 160) line feeding 701 and 1601, and the contribution components included or excluded from 1601 to 1604, are not established here. Do not transfer a gross or combined contribution amount by assumption. Use the actual-year certificate notes and a proven contribution method, or hold the affected transfer and check this point with one of our partner accountants.
- **Own-home interest sign.** A negative entry in boxes 1021 to 1024 has not been established by an official instruction here. The PDF's summing operation is not enough to decide that input convention. Do not populate those boxes, their total or dependent taxable income from a guessed sign; hold the affected transfer and check this point with one of our partner accountants.
- **MyGuichet behaviour.** Current upload size, compulsory uploads per branch, amount caps, civil-status entries in a year of change, and the meaning of current address have not been verified here. Do not invent a limit or claim a submission passed. Keep the affected step non-usable until the actual supported procedure is established; check this point with one of our partner accountants.
- **Minimum-wage credit (CISSM) claimed after the year** and **benefit certificates with no place of work in the XML file:** the official procedure remains unproved here. Do not invent a request, XML location or entitlement; hold that step and check this point with one of our partner accountants.

> Contributed by OpenAccountants.
