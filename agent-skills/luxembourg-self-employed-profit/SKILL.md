---
name: luxembourg-self-employed-profit
description: "Luxembourg self-employed business profit for tax year 2026: how a sole trader, craftsperson or liberal professional (a natural person) works out taxable profit and reports it. Covers the choice between balance sheet comparison (art. 18(1) LIR) and the simplified receipts-and-payments method (art. 18(3)), the EUR 100,000 turnover bookkeeping duty, deductible and non-deductible expenses, home office, car costs and the commuting flat deduction (EUR 99 per unit, cap EUR 2,574), depreciation and the EUR 870 immediate write-off, loss carry-forward, Forms 110, 112, 113 and 152, advances, and municipal business tax (3% base, EUR 40,000 allowance, communal multiplier). Trigger on: indépendant, bénéfice commercial, profession libérale, recettes-dépenses, comptabilité régulière, amortissement, modèle 110, modèle 152, impôt commercial communal, Selbstständige, Gewinnermittlung, Einnahmenüberschussrechnung, Abschreibung, Gewerbesteuer. Out of scope: tax scale, classes and credits (luxembourg-income"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/luxembourg-self-employed-profit"
  jurisdiction: "LU"
  tax_year: "2026"
  last_updated: "2026-12-11"
---

# Luxembourg self-employed business profit: method, expenses, annexes and municipal business tax (2026)

> **General reference only.** This skill is general tax reference material for AI-assisted work. It has not been reviewed for any person's facts. Do not rely on it to file, pay or take a tax position without review by a qualified professional in Luxembourg.

What matters for 2026:

- **Two profit methods.** The legal default is the change in net business assets between two year-ends, plus private withdrawals, minus new contributions (art. 18(1) LIR). The simplified method, receipts minus expenses, is allowed only when the conditions in the regulation of 3 December 1969 are met.
- **EUR 100,000 of turnover is the bookkeeping line.** The full trigger below depends on the assessment notice and the following business year; it is not an immediate switch when turnover crosses the line. One exceptional year does not trigger it alone, and falling below the line does not end an existing duty without the tax office's prior agreement.
- **Commercial or liberal decides the forms and municipal business tax scope.** Commercial and craft profit follows the Form 110 route and the municipal business tax screen, including its allowance and other conditions. A commercial classification alone does not establish a positive tax bill. Liberal profession profit follows Form 100 (with Form 152 under the simplified method) and is outside municipal business tax.
- **Form references are historical 2025 references.** This Guide has not verified the actual 2026 editions or their field mapping and makes no current claim that they are unpublished. Do not populate a 2026 return with a 2025 line or box number; obtain a verified actual-year map first, or hold the affected transfer and check this point with one of our partner accountants.

This skill stops at the business profit and the municipal business tax. The personal tax on that profit is in `luxembourg-income-tax`. VAT is in `luxembourg-vat-return`. The owner's own CCSS contributions are in `luxembourg-social-contributions`.

## Who this applies to

A natural person who runs a business alone in Luxembourg and is taxed on its profit in their own name. Two income categories are covered.

| Category | Who | Source |
|---|---|---|
| Commercial profit (bénéfice commercial) | Any independent, profit-seeking activity carried on permanently and taking part in general economic life, unless it is farming, forestry or a liberal profession. This covers trade, industry, mining and crafts | LIR art. 14 no. 1; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Liberal profession profit (bénéfice provenant de l'exercice d'une profession libérale) | Independent scientific, artistic, literary, teaching or educational work; doctors, dentists, vets, midwives, physiotherapists, masseurs, lawyers, notaries, bailiffs, executors, property administrators, accountants and tax experts, engineers, architects, chemists, inventors, consulting experts, journalists, press photographers, interpreters and translators; and similar professional activities. Fees of company directors also count, except pay for day-to-day management | LIR art. 91(1); https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |

The profit rules for commercial businesses (arts. 16 to 60 LIR) also apply to liberal professions as far as they fit the profession (art. 93(1) LIR).

Not covered: partners in a partnership (société en nom collectif, société en commandite simple, société civile), farming and forestry, companies (`lu-corporate-tax`), non-residents (`lu-cross-border`), and the sale or closing down of the business beyond the short note under "The base".

## Rates, bands and thresholds

The LIR figures are those of the coordinated text in force on 1 January 2026.

| Item | Figure for 2026 | Conditions | Source |
|---|---|---|---|
| Bookkeeping duty for tax (§ 161 AO) | Turnover above EUR 100,000 in a business year | Turnover excludes VAT and includes exempt turnover. Applies to traders, farmers and liberal professions. Double-entry accrual books, a yearly inventory and a balance sheet are then required. The duty starts on the first day of the business year after the one in which the assessment notice for a year above the line was notified. One exceptional year above the line does not trigger it. Falling back below the line does not end it: the tax office must agree first, on a reasoned request | ACD circular L.G.-A n° 63 of 15 September 2017, points 3 to 3.4; https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/LGA6315092017.pdf |
| Simplified books for small traders (Code de commerce) | Turnover of the last financial year not above EUR 100,000, VAT excluded | A trader who is a natural person may keep simplified books instead of double-entry books. A full yearly inventory of assets and debts is still required whatever the bookkeeping system | ACD circular L.G.-A n° 63, point 2.1.2 (arts. 11, 13 and 15 Code de commerce); https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/LGA6315092017.pdf |
| Simplified method: stability test | A change of about 25% is "significant" | The net current items (stock, work in progress, trade receivables, prepayments, trade debts, accrued charges, customer deposits) must not usually change significantly between the start and end of the year. An exceptional change does not count | ACD circular L.I.R. n° 18/5 of 6 December 2021, point 2.1.2; https://impotsdirects.public.lu/dam-assets/fr/legislation/legi21/2021-12-06-LIR-18-5-du-6122021.pdf |
| Simplified method: size test | 150% of taxable profit | The same net current items must not usually exceed 150% of taxable profit at year-end. An occasional excess in a weak year does not count. Once they exceed 150% of the average profit of the last few years, the simplified method must be given up | Règlement grand-ducal of 3 December 1969, art. 1; circular 18/5, point 2.1.3; https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/1969/12/03/n1/jo/fr/html/eli-etat-leg-rgd-1969-12-03-n1-jo-fr-html.html |
| Immediate write-off of a low-value asset | Cost not above EUR 870 per asset | The owner must also be the user. One asset is an item that can be valued and used on its own; parts that only work together are one asset (circular L.I.R. n° 34/1). Also allowed for any asset with a usual life of one year or less. Not allowed for assets taken over with a business or an autonomous part of one. It is an option, not a duty | LIR art. 34; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Declining-balance depreciation | Rate at most three times the straight-line rate and at most 30% | Tangible assets other than buildings, and only when the owner is the user. Allowed only when it is recorded in the entries a grand-ducal regulation specifies (art. 32(4)). For equipment used only for scientific or technical research: four times and 40% | LIR art. 32(3) and (4); https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Commuting flat deduction, home to place of business | EUR 99 per distance unit; the first 4 units do not count; at most EUR 2,574 | The only deduction allowed for travel between home and the place of activity, whatever the transport. Units are straight-line kilometres between the chief towns of the two communes. Reduced to one twelfth per month when the person was not taxable all year. It may not create a loss | LIR art. 46 no. 9; règlement grand-ducal of 28 December 1990, arts. 1 to 3, as amended on 28 February 1999 and 21 December 2012; https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2012/12/21/n1/jo/fr/html/eli-etat-leg-rgd-2012-12-21-n1-jo-fr-html.html |
| Part of the owner's building as a business asset | Value above one fifth of the whole building, or above EUR 100,000 | A part of a building, even one used only and directly for the business, enters the net business assets only above one of these two limits. EUR 100,000 applies from tax year 2018 and not to parts already included before. Applies to traders and to liberal professions | Règlement grand-ducal of 11 August 1970, arts. 2 and 6; règlement grand-ducal of 15 December 2017; https://impotsdirects.public.lu/dam-assets/fr/legislation/legi17/a1102-2017.pdf |
| Loss carry-forward | Losses of the last 17 business years | Only losses of years in which regular accounts were kept. Only the person who made the loss may deduct it (an heir who takes over the business may). Oldest losses first. Losses of years closed between 1 January 1991 and 31 December 2016 have no time limit | LIR art. 114; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Flat-rate expenses for an independent side activity | Receipts up to EUR 2,000: 30%. EUR 2,000 to 6,000: EUR 600 plus 25% of the part above 2,000. EUR 6,000 to 15,000: EUR 1,600 plus 20% of the part above 6,000. Above EUR 15,000: EUR 3,400 | Optional. Only for an independent activity carried on beside a main activity and not covered by another ACD circular. Higher actual expenses can be claimed instead if proven | ACD circular L.I.R. n° 18/3, 64bis/1, 94/3 of 24 June 2008, point 3; https://impotsdirects.public.lu/dam-assets/fr/legislation/legi08/Circulaire_LIR_94-3_du_24_juin_2008.pdf |
| Allowance on a sale or closing-down gain | EUR 10,000; EUR 25,000 when the gain includes a gain on a building | A proportional share when only an autonomous part or a fraction is sold. The extra allowance cannot exceed the building gain. Also applies to liberal professions | LIR art. 130(1) and (2); https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Investment tax credit, general investment | 12% | On request, for investments in a business within art. 14 LIR (commercial, industrial, mining, craft) in an establishment in Luxembourg. Qualifying: depreciable tangible assets other than buildings, livestock and mineral deposits; sanitary and central heating installations in hotel buildings; buildings of a social character; software bought from an unrelated business (for software the credit cannot exceed 10% of the tax due for the year). Excluded: assets normally depreciated in under 3 years, assets bought with a business, used assets (with a first-establishment exception up to EUR 250,000) and certain motor vehicles | LIR art. 152bis; ACD, "Bonification d'impôt pour investissement"; https://impotsdirects.public.lu/fr/az/b/bonif_invest.html |
| Municipal business tax: base rate | 3% of the adjusted operating profit after the allowance | Only commercial, industrial, mining and craft businesses located in Luxembourg. Liberal professions and individual farms are outside it | ACD, "Calcul de l'impôt commercial (IC)"; https://impotsdirects.public.lu/fr/az/c/calc_comm.html |
| Municipal business tax: allowance | EUR 40,000 | For taxpayers not subject to corporate income tax, so sole traders and partnerships. Companies get EUR 17,500 (see `lu-corporate-tax`) | ACD, "Calcul de l'impôt commercial (IC)"; https://impotsdirects.public.lu/fr/az/c/calc_comm.html |
| Municipal business tax: communal multiplier 2026 | Luxembourg 225%, Strassen 250%, Esch-sur-Alzette 275%, Bertrange 300%, Differdange 350%, Dudelange 350% | Set by each commune. Use the commune where the business is located. The ACD table lists every commune for 2026 | ACD, table of communal rates 2016 to 2026; https://impotsdirects.public.lu/content/dam/acd/fr/archive/documentsdivers/taux-ic-2016-2026-12122025.xlsx |
| Quarterly income tax advances | 10 March, 10 June, 10 September, 10 December | Amounts and changes: see `luxembourg-income-tax` | LIR art. 135(1); https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Municipal business tax advances | Historical Guichet reference: 10 February, 10 May, 10 August, 10 November | The cited page dated 5 December 2013 gives those dates and a balance after the assessment notice. Their current applicability and the actual notice/payment calendar are not established here: non-usable as current payment instructions | Guichet.lu, "Impôt commercial communal"; https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/impots-divers/impot-commercial-communal.html |

## The base

### 1. Decide the category

Test the activity against art. 14 and art. 91 LIR (table above). The category decides the annex and whether municipal business tax is due. Where the activity could be either (IT work and consulting are common cases), do not guess: see "Not yet confirmed".

### 2. Decide the method

**Balance sheet comparison (default).** Profit is closing net business assets, minus opening net business assets, plus private withdrawals, minus new contributions during the year (LIR art. 18(1)). Opening assets must equal the closing assets of the year before, except in the first year (art. 18(2)). [LIR](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf)

**Simplified receipts-and-payments method.** Profit is operating receipts minus operating expenses. It is open to traders, craftspeople and liberal professionals only when all three conditions hold at once ([regulation of 3 December 1969, art. 1](https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/1969/12/03/n1/jo/fr/html/eli-etat-leg-rgd-1969-12-03-n1-jo-fr-html.html)):

1. The person is not bound to keep regular accounts under § 161 AO and does not in fact keep them. Someone who keeps regular accounts by choice is also excluded.
2. The net current items do not usually change significantly over the year (about 25%).
3. The net current items do not usually exceed 150% of taxable profit at year-end.

A trader bound only by the Code de commerce, and not by § 161 AO, may still use the simplified method if they in fact keep no regular accounts in the tax sense ([circular 18/5](https://impotsdirects.public.lu/dam-assets/fr/legislation/legi21/2021-12-06-LIR-18-5-du-6122021.pdf), point 2.1.1). A business or practice bought as a whole is excluded unless its net current items are insignificant (same circular, section on businesses acquired as a whole). The simplified method never applies to the gain on selling or closing the business.

### 3. Rules of the simplified method

Source for this block: circular 18/5, point 3, and the regulation of 3 December 1969, art. 2.

- Receipts and expenses are taken gross, VAT included.
- VAT paid to the VAT authority (AED) is an operating expense. VAT due on private withdrawals or on private use of business assets is not.
- Timing is cash: receipts count in the year they are put at the person's disposal, expenses in the year they are paid. Art. 108 LIR applies by analogy: a recurring receipt or expense received or paid shortly before or after the year it belongs to is counted in that year.
- Money borrowed or lent, and its repayment, is left out of receipts and of expenses. Interest is taken in the year it is paid or received.
- A fixed asset that cannot be depreciated (land, for example) is deducted only when it is sold or lost. The sale price is then a receipt.
- A depreciable fixed asset is deducted through depreciation, not when paid. The undepreciated balance is deducted when the asset is sold or scrapped.
- Input VAT on a fixed asset is deductible when paid, to the extent it would go to the VAT account in regular accounts. VAT that cannot be recovered is part of the asset's cost and follows the asset.
- Withdrawals in kind (goods, products, benefits, services taken for private use) are added to profit, without VAT.

### 4. Changing method

Source: regulation of 3 December 1969, arts. 3 and 4; circular 18/5, points 4 to 6.

- **From simplified to balance sheet.** Add to the profit of the first balance-sheet year the net current items as they stand at the start of that year. If they are negative, deduct them. On request, a large amount can be spread over five years at most: that year and the next four.
- **From balance sheet to simplified.** Allowed only if operating conditions justify it (circular 18/5 gives the example of a business for which keeping accounts costs more than it can reasonably carry) and the net current items are insignificant. Deduct them from the profit of the first simplified year.
- **Sale or closing down.** Treated as a switch to the balance sheet method just before. An addition goes on the sale or closing-down gain and the art. 130 allowance cannot reduce it. A reduction goes against the current profit.

### 5. What is deductible

An operating expense is one caused exclusively by the business (LIR art. 45(1)). Expenses linked to exempt income are not deductible (art. 45(2)).

| Expense | Treatment | Source |
|---|---|---|
| Mixed private and business costs | Private by default. A share is deductible only when the business part and the private part can be separated clearly, by objective and traceable criteria. The owner carries the proof | Guichet.lu, "Résultat d'exploitation d'une entreprise individuelle"; https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/entreprise-individuelle-societe-personne/calcul-resultat-exploitation.html |
| Household and lifestyle costs, including those that go with the person's social or economic position even if they help the business | Never deductible | LIR art. 12 no. 1; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Gifts and donations | Not operating expenses (special-expense rules are separate: `luxembourg-income-tax`) | LIR art. 12 no. 2; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Personal income tax, wealth tax | Never deductible | LIR art. 12 no. 3 a); https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Fines and penalties, criminal or administrative | Never deductible, even when linked to the business | LIR art. 12 no. 4; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Pay to the owner, or to the spouse taxed jointly with the owner | Not an expense: it is a private withdrawal | LIR art. 48 no. 3; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Pay to other close relatives | Deductible when it is normal pay for necessary and actual work and all compulsory withholdings and contributions are paid | LIR art. 46 no. 3; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Rent, interest on own capital, or fees the owner charges the business for assets used in it | Not an expense. A notional rent for the owner's own building is a private withdrawal | LIR art. 48 nos. 1 and 2; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Life insurance on the owner or close relatives | Not an expense | LIR art. 48 no. 4; https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| The owner's own compulsory social security contributions | Private: they do not enter the commercial profit. They are deducted elsewhere (special expenses in `luxembourg-income-tax`; municipal business tax base below) | ACD circular I.C.C. n° 31 of 10 August 2021, part 2; https://impotsdirects.public.lu/dam-assets/fr/legislation/legi21/2021-08-11-ICC-31-du-1082021.pdf |
| Property tax, VAT and other taxes on the business itself | Apply the established profit method and actual tax treatment. The simplified method's gross/AED-payment and asset-VAT rules are those in step 3; do not copy recoverable VAT into a second expense or deduct VAT on private use. This row does not establish an unresolved deduction or capital treatment | Guichet.lu, "Résultat d'exploitation d'une entreprise individuelle"; https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/entreprise-individuelle-societe-personne/calcul-resultat-exploitation.html; [circular 18/5](https://impotsdirects.public.lu/dam-assets/fr/legislation/legi21/2021-12-06-LIR-18-5-du-6122021.pdf); LIR art. 12 no. 3 b) |
| Municipal business tax | An operating expense for sole traders and partnerships | ACD, "Calcul de l'impôt commercial (IC)"; https://impotsdirects.public.lu/fr/az/c/calc_comm.html |
| Cost of preparing the owner's personal tax return | Not an operating expense | Guichet.lu, "Résultat d'exploitation d'une entreprise individuelle"; https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/entreprise-individuelle-societe-personne/calcul-resultat-exploitation.html |
| Repairs and maintenance of premises and equipment | Deductible. Investment spending is not: it is depreciated | Guichet.lu, "Résultat d'exploitation d'une entreprise individuelle"; https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/entreprise-individuelle-societe-personne/calcul-resultat-exploitation.html |

No special form is needed to deduct an expense: record it correctly and keep the supporting documents for the tax office (Guichet.lu page above). Forms 112 and 152 (2025) warn that commissions, accounting fees, building rent and work done by third parties may be refused if the recipient is not named.

**Keep the evidence.** For an individual trader within the Commercial Code's scope, art. 16 requires the ordinary books, chart, supporting documents and letters, inventory and annual accounts to be kept for 10 years from the end of the related financial year. This does not establish the separate tax-record rule for a liberal professional, VAT storage or retention duties, or a shorter period on cessation. Do not dispose of a record while its applicable obligations remain unresolved. [Commercial Code, arts. 8 and 16](https://data.legilux.public.lu/filestore/eli/etat/leg/code/commerce/20260803/fr/pdf/eli-etat-leg-code-commerce-20260803-fr-pdf.pdf); see `luxembourg-bookkeeping` for the established bookkeeping scope and record method.

### 6. Home office

- **General rule.** Housing costs are mixed costs. Only a share separated by objective and traceable criteria is deductible, and the owner must prove it (row 1 of the table above).
- **Owned home.** The owner cannot charge the business a rent: a notional rent is a private withdrawal (LIR art. 48 no. 2). A room enters the net business assets only if its value exceeds one fifth of the building or EUR 100,000 (rates table).
- **The ACD's published test is written for employees.** [Circular L.I.R. n° 105/2 of 4 June 2021](https://impotsdirects.public.lu/dam-assets/fr/legislation/legi21/2021-06-04-LIR-105-2-du-462021.pdf), section 2, accepts a home study only when it is a separate room used exclusively or almost exclusively (90% or more) for work. A room not closed by a door, a room that must be crossed to reach other rooms, or a study that leaves the family short of living space fails. A person with an office at the workplace gets nothing. Where the study is accepted, costs of the whole home (rent, interest, depreciation, repairs, heating, electricity) are split by floor area: study area over total living area including the study, ignoring cellar, garage, laundry and attic. Costs of the study alone are deducted in full. Whether the ACD applies this same test to self-employed people is not confirmed. The employee-specific room, 90% and floor-area tests are non-usable as a self-employed deduction method until that legal applicability is established; do not infer it from the room dimensions alone. Check this point with one of our partner accountants.

### 7. Car

- **Business share only.** Car costs are deductible only to the extent of business use, and the owner must prove that use, for example with a logbook (Guichet.lu page above).
- **What the forms ask.** Form 112 lines 47 to 57 and Form 152 lines 43 to 53 (2025 forms) list fuel and lubricants, repairs and maintenance, tyres, leasing or rental, garage rent, taxes and insurance, then total kilometres for the year, business kilometres, the resulting percentage and the deductible amount. [Form 112](https://impotsdirects.public.lu/dam-assets/fr/formulaires/entreprises_annexes/2025/112f-2025.pdf), [Form 152](https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/152f-2025.pdf)
- **Commuting is not business travel.** Travel between home and the place of activity is deductible only through the flat deduction in the rates table. It covers every cost of that travel. Any such cost already included in the accounts must be added back ([regulation of 28 December 1990](https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/1990/12/28/n7/jo/fr/html/eli-etat-leg-rgd-1990-12-28-n7-jo-fr-html.html), arts. 1 and 3). So commuting kilometres are not counted as business kilometres. With several businesses, use the place of activity furthest from home. A move during the year counts only if it raises the number of units, from the start of that month ([regulation of 28 February 1999](https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/1999/02/28/n3/jo/fr/html/eli-etat-leg-rgd-1999-02-28-n3-jo-fr-html.html)).
- **Formula.** Units above 30 are capped, so the annual full-year starting amount is `(min(units, 30) - 4) x 99`, never below zero. Apply the stated taxable-month reduction where the person was not taxable throughout the year, counting the current month in full, and limit the deduction so it cannot create a loss. Commuting costs already included in the accounts must first be added back; there is no second business-kilometre deduction for them. The 2025 references are Form 112 lines 58 to 61 or Form 152 lines 54 to 57, not a verified 2026 field map.
- **Private use of a business car** is a private withdrawal (LIR art. 42(2)). VAT due on that private use is not deductible (art. 12 no. 3 b)).
- **Leasing.** After actual tax ownership and the deductible business-use share have been independently established, the stated treatment is rental expense when the lessee is not the tax owner; when the lessee is the tax owner, depreciation and the interest part apply, not repayment of the debt. Do not infer the tax owner from the word "lease" or deduct a private share or principal repayment as rent. The higher initial instalment and tax-owner tests remain held below. [Guichet.lu](https://guichet.public.lu/fr/entreprises/fiscalite/creation-reprise/impacts-fiscaux/acquisition-location.html).

### 8. Depreciation

Source: LIR arts. 29 to 34, unless another source is given.

- **Straight line** is the normal method: the remaining net cost, less any estimated recovery value, spread evenly over the remaining usual life (art. 32(1)). Depreciation must be deducted (art. 30).
- **Usual life** depends on the kind of asset and how it is used, in whole years (art. 32(2)). The law fixes no table. Guichet.lu gives office furniture 10 years and vehicles 4 years as examples of usage. Circular 105/2 takes three years in general for computer hardware and software (written for employees' work tools).
- **Declining balance**: see the rates table. A switch from declining balance to straight line is allowed, and compulsory when extraordinary depreciation is taken. The reverse is not allowed (art. 32(5)).
- **Deferred depreciation**: on a request filed with the return, the yearly amount may be lower than the straight-line amount and the unused part taken later, at the latest in the last year of the usual life (art. 32(1a)).
- **Extraordinary depreciation** is allowed for exceptional technical or economic loss of value (art. 31).
- **Cost** includes transport, assembly and customs costs. Rebates and public subsidies tied to the purchase reduce it. VAT is left out when deductible as input VAT and included when not ([circular L.I.R. n° 34/1](https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/circulaire-lir-n-34-1-du-19-juin-1998.pdf)).
- **When it starts.** On a purchase, from delivery, that is from the moment the person can dispose of the asset economically. On an asset the person builds, from the moment it is ready for use. Immediate use is not needed, and the date the price is paid does not matter (circular L.I.R. n° 34/1).
- **First year.** Apply the ordinary pro-rata principle using the established start of economic availability described above and the supported period convention. Circular 61 of 23 April 1976 describes a simplification allowing a full annual amount for first-half acquisitions and a half annual amount for second-half acquisitions. Its present application is unresolved here and disputed by the sibling method: that tolerance is **non-usable for an actual claim** until independently established. Do not turn the examples' stipulated month fraction into a general day-count or rounding rule. [Circular 61, point 2](https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/circulaire-lir-n-61-du-23-avril-1976.pdf).
- **Form 113** lists each purchase (date, description, price with and without VAT, subsidies received, value to depreciate) and carries the depreciation table (rate, opening book value, additions, disposals, depreciation of the year, closing book value, private and business share). [Form 113](https://impotsdirects.public.lu/dam-assets/fr/formulaires/entreprises_annexes/2025/113fd-2025.pdf)

### 9. Losses

A loss of the year is first set against the person's other net income of the same year. What is left can be carried forward as a special expense under the conditions in the rates table (LIR art. 114). The key condition for this skill: **no regular accounts in the loss year, no carry-forward.** A loss computed on the simplified method is lost if other income of that year does not absorb it. The same condition applies to municipal business tax (below).

### 10. Municipal business tax (impôt commercial communal, ICC)

Only for commercial, industrial, mining and craft businesses. Source: [ACD, "Calcul de l'impôt commercial (IC)"](https://impotsdirects.public.lu/fr/az/c/calc_comm.html) and [circular I.C.C. n° 31](https://impotsdirects.public.lu/dam-assets/fr/legislation/legi21/2021-08-11-ICC-31-du-1082021.pdf).

1. Start from the commercial profit as computed for income tax.
2. Establish the applicable additions and deductions under §§ 8 and 9 of the municipal business tax law. The ACD describes, among other items, foreign-establishment profit and qualifying cash donations. For that donation limit, apply **20%** to the operating profit **increased by the specified additions**, subject also to EUR 1,000,000; do not use an arbitrary post-deduction profit as the base. Actual recipient/donation eligibility, any foreign-establishment classification and other adjustments must be independently established; this summary does not award them. The result is the operating profit (bénéfice d'exploitation).
3. Deduct operating losses of earlier years: the last 17 years, and only losses recorded in regular accounts.
4. Deduct the owner's own compulsory social security contributions actually paid to a Luxembourg social security body between 1 January and 31 December of the tax year, dependency contribution included. Contributions paid by a spouse as co-owner or helper count too. This deduction comes after the operating profit is set, so it never creates or increases a loss to carry forward.
5. Deduct the EUR 40,000 allowance.
6. Multiply by 3% to get the base (base d'assiette).
7. Multiply the base by the communal multiplier.

The tax is itself an operating expense of the sole trader (see the table under "What is deductible"). This is a conditional computation sequence, not a complete assessment or payment instruction. Establish the legally correct base and rounding before finalising an actual amount. A zero, negative or unresolved base/allowance result must not be turned into a negative tax, refund or definitive nil liability by this formula: the governing low-base treatment is not proved here. Keep that result non-usable and check it with one of our partner accountants. The examples below stipulate positive exact bases; they do not prove these unresolved rules.

### 11. Sale or closing down

The gain on selling or closing the business is commercial or liberal profit (LIR arts. 15 and 92), is never computed on the simplified method, and gets the allowance in the rates table. Its computation and the reduced rate are outside this skill: refer.

## Deadlines and filing

The business profit is reported inside the personal income tax return, Form 100, with its applicable annexes. Every line and box number in this table is a **historical 2025 reference only**. This Guide has not verified the corresponding 2026 forms or field mapping and does not assert whether they are published. Before any actual-year transfer or filing, establish the verified map and applicable channel; otherwise hold that transfer and ask one of our partner accountants.

| Step | What to file or pay | Detail | Source |
|---|---|---|---|
| 1 | Choose the channel | MyGuichet.lu online assistant, PDF upload on MyGuichet.lu, or paper | ACD, "Déclarations d'impôt pour l'année d'imposition 2025"; https://impotsdirects.public.lu/fr/archive/Actualites/actu12032026.html |
| 2 | Commercial or craft profit: Form 110 | Section II A (lines 11 to 18): balance sheet comparison; attach the balance sheet and the profit and loss account. Section II B (lines 19 to 47): for filers without regular accounts, receipts adjusted for customer receivables, work in progress, stock and expenses still to pay at both year-ends; general expenses from Form 112 go on line 41, depreciation from Form 113 on line 42. Section II C (lines 48 to 58): simplified method; receipts VAT included on line 49, withdrawals in kind on line 50, purchases of goods on line 53, general expenses paid (detail attached) on line 54, deductible VAT on depreciable assets on line 55, depreciation from Form 113 on line 56. Section III (lines 59 to 68): cash, bank, receivables, work in progress, stock and debts at both year-ends, required from B and C filers. Section IV: sale or closing-down gain. The profit is carried to Form 100, boxes 501 to 504 (profit of an individual commercial business) | Form 110 (2025); https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/110f-25-100.pdf |
| 3 | Municipal business tax return: Form 110, section V | Lines 72 to 95: profit under the LIR (line 73), additions (77 to 79), deductions including foreign establishments (82) and donations (83 to 85), operating profit (89), losses carried forward (91 to 93), and on line 95 the owner's compulsory social contributions paid in the year, per the CCSS certificate. Form 115 F splits the tax between communes where needed | Form 110 (2025); https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/110f-25-100.pdf |
| 4 | Liberal profession: Form 100, liberal profession page (page 6 according to Form 152) | Boxes 601 to 604: profit from the attached balance sheet and profit and loss account. Or boxes 605 to 608: receipts, VAT included, per an attached list, and boxes 609 to 612: expenses per Form 152 | Form 100 (2025); https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf |
| 5 | Form 152 (liberal profession, simplified method only) | Expenses paid, total and professional share, VAT included where it applies. Line 22: VAT paid to the AED, less VAT on private withdrawals and private use. Line 42: new purchases of tools and fittings not above EUR 870. Lines 43 to 53: car. Lines 54 to 57: commuting flat deduction. Line 58: depreciation per Form 113. Line 59: total, carried to Form 100 boxes 609 to 612 | Form 152 (2025); https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/152f-2025.pdf |
| 6 | Form 112 (commercial, expense detail) | Total and business share, without VAT, with the invoiced VAT in its own column. Line 26: municipal business tax. Line 46: purchases not above EUR 870. Lines 47 to 57: car. Lines 58 to 61: commuting. Line 62: total, carried to Form 110 line 41 | Form 112 (2025); https://impotsdirects.public.lu/dam-assets/fr/formulaires/entreprises_annexes/2025/112f-2025.pdf |
| 7 | Form 113 | Purchases of depreciable assets and the depreciation table | Form 113 (2025); https://impotsdirects.public.lu/dam-assets/fr/formulaires/entreprises_annexes/2025/113fd-2025.pdf |
| 8 | Deadline | The income tax return and the municipal business tax return for year N are due by 31 December of year N+1. For 2026 that gives 31 December 2027 (derived date). No extension beyond 31 December is possible | ACD FAQ for residents, question 1.3; https://impotsdirects.public.lu/fr/support/foire-aux-questions/faq-fr/residents.html |
| 9 | After filing | The ACD issues the assessment notice. The municipal business tax balance is payable after it arrives. Income tax advances follow the verified rule in the rates table. The historical municipal-business-tax dates are held pending actual current applicability and notice/payment requirements | Guichet.lu, "Impôt commercial communal"; https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/impots-divers/impot-commercial-communal.html |

A person with any bookkeeping must attach a full copy of the closing balance sheet to the return, and a full profit and loss account when the books are double-entry (circular L.G.-A n° 63, quoting art. 8 of the regulation of 13 March 1970).

## Penalties and interest

Late filing supplements, the astreinte and late payment interest are the same as for any personal income tax return: the figures are in `luxembourg-income-tax` and are not repeated here. The ACD FAQ confirms that the 31 December deadline is enforced by a late-filing supplement, an astreinte, or both ([FAQ, question 1.3](https://impotsdirects.public.lu/fr/support/foire-aux-questions/faq-fr/residents.html)).

Three costs are specific to business profit:

- **No regular accounts, no loss carry-forward**, for income tax (LIR art. 114(2) no. 2) and for municipal business tax (circular I.C.C. n° 31).
- **Unnamed recipients.** Commissions, accounting fees, building rent and third-party work may be refused as expenses when the recipient is not named on Form 112 or 152 (footnote 3 of both 2025 forms).
- **No turnover record on the simplified method.** Without a detailed record, turnover for the EUR 100,000 test can only be set on cash receipts (circular L.G.-A n° 63, point 3.3).

## Cross-border points

- **Non-residents** with a business in Luxembourg: for the EUR 100,000 bookkeeping test, only turnover from activities taxable in Luxembourg counts (circular L.G.-A n° 63, point 3.3). Their return and tax class are in `lu-cross-border`.
- **Foreign permanent establishment.** The share of profit that belongs to an establishment abroad is deducted from the municipal business tax base (Form 110, line 82 on the 2025 form).
- **Foreign personal taxes** are operating expenses only under the conditions of art. 13 LIR (art. 46 no. 6). Refer.
- **Municipal business tax** applies only to businesses located in Luxembourg (ACD page above).

**Example limits.** The unchanged examples test stipulated arithmetic and a method comparison. They assume the required income category, all simplified-method conditions where used, allowable expense/business shares, ownership/use and loss entitlements; they do not establish those facts for a taxpayer. The laptop's three-year life and ten-month fraction are illustrative inputs, not a universal useful life, half-year tolerance or filing convention. Their 2025 box references are not usable as a 2026 map. Stop dependent actual results when any legal or factual prerequisite is unresolved.

## Two worked examples that recompute

Both examples use invented facts. They stop at the business profit and the municipal business tax. Income tax on the profit is computed in `luxembourg-income-tax`.

### Example 1: translator on the simplified method (liberal profession)

Facts for 2026. Independent translator, no regular accounts, turnover under EUR 100,000 excluding VAT, VAT-registered. Receipts received in 2026: EUR 96,000, VAT included. General expenses paid (office rent, phone, insurance, subcontractors), VAT included: EUR 14,300. VAT paid to the AED in 2026: EUR 9,800. Car: total costs EUR 6,400, 20,000 km driven, of which 9,000 km for clients (commuting not counted): 45%. Rented office in another commune, 11 distance units from home. Laptop bought on 2 March 2026 for EUR 1,800 without VAT, three-year life, straight line, pro rata for 10 months. Printer bought for EUR 450 without VAT. Deductible VAT invoiced on the two purchases and paid: EUR 382.50.

Walk-through:

1. Car: 6,400 x 9,000 / 20,000 = EUR 2,880.
2. Commuting: (11 - 4) x 99 = EUR 693.
3. Laptop: 1,800 / 3 x 10 / 12 = EUR 500. The laptop costs more than EUR 870, so it cannot be written off at once.
4. Printer: EUR 450, not above EUR 870, written off in full.
5. Profit: 96,000 - 14,300 - 9,800 - 382.50 - 2,880 - 693 - 500 - 450 = **EUR 66,994.50**.

No municipal business tax: liberal profession. The profit goes to Form 100, boxes 605 and 609 (2025 form), with Forms 152 and 113.

```oa-check
name: LU 2026 translator, receipts-and-payments method
inputs:
  receipts_gross: 96000
  general_expenses_gross: 14300
  vat_paid_to_aed: 9800
  vat_on_assets: 382.50
  car_costs: 6400
  total_km: 20000
  business_km: 9000
  units: 11
  laptop_cost: 1800
  laptop_life_years: 3
  months_owned: 10
  printer_cost: 450
steps:
  - car: car_costs * business_km / total_km
  - commuting: max((min(units, 30) - 4) * 99, 0)
  - laptop_depreciation: laptop_cost / laptop_life_years * months_owned / 12
  - expenses: general_expenses_gross + vat_paid_to_aed + vat_on_assets + car + commuting + laptop_depreciation + printer_cost
  - profit: receipts_gross - expenses
expected:
  car: 2880
  commuting: 693
  laptop_depreciation: 500
  expenses: 29005.50
  profit: 66994.50
```

### Example 2 (a decision): keep regular accounts in a loss-making first year, or not?

Facts. A sole trader opened a shop in Luxembourg City in 2025 and made a loss of EUR 15,000 that year. She had no other income in 2025, so nothing absorbed the loss. In 2026 the commercial profit is EUR 90,000 and she pays EUR 11,000 of her own compulsory social contributions during the year. No assessment notice had put her above the EUR 100,000 turnover line, so regular accounts were a choice in 2025. Multiplier for Luxembourg City in 2026: 225%.

**Option A: regular accounts were kept in 2025.** The loss is carried forward.

- Municipal business tax 2026: (90,000 - 15,000 - 11,000 - 40,000) = 24,000. Base: 24,000 x 3% = 720. Tax: 720 x 225% = **EUR 1,620.00**.
- Income tax 2026: the EUR 15,000 loss is also a special expense (art. 114).

**Option B: simplified method in 2025.** The loss is not carried forward.

- Municipal business tax 2026: (90,000 - 11,000 - 40,000) = 39,000. Base: 39,000 x 3% = 1,170. Tax: 1,170 x 225% = **EUR 2,632.50**.
- Income tax 2026: no deduction for the 2025 loss.

The figure that decides: regular accounts in the loss year save EUR 1,012.50 of municipal business tax in 2026, plus the income tax on EUR 15,000 at her marginal rate (compute it in `luxembourg-income-tax`). Set that against the cost of keeping regular accounts for 2025. Had she had other income in 2025 that absorbed the whole loss, nothing would be left to carry and the simplified method would cost nothing on this point.

```oa-check
name: LU 2026 sole trader, municipal business tax with and without the loss carry-forward
inputs:
  profit_2026: 90000
  loss_2025: 15000
  contributions_paid: 11000
  allowance: 40000
  base_rate: 0.03
  multiplier: 2.25
steps:
  - adjusted_a: profit_2026 - loss_2025 - contributions_paid - allowance
  - icc_a: adjusted_a * base_rate * multiplier
  - adjusted_b: profit_2026 - contributions_paid - allowance
  - icc_b: adjusted_b * base_rate * multiplier
  - saving: icc_b - icc_a
expected:
  adjusted_a: 24000
  icc_a: 1620.00
  adjusted_b: 39000
  icc_b: 2632.50
  saving: 1012.50
```

## Ask the client first

1. What exactly is the activity, and has the tax office already treated it as commercial or as a liberal profession?
2. Turnover excluding VAT for each of the last three years, and has an assessment notice for a year above EUR 100,000 been received? When?
3. Are regular (double-entry) accounts kept, by duty or by choice? Which method was used last year?
4. Stock, work in progress, receivables and trade debts at the start and end of the year (the 25% and 150% tests).
5. Home: rented or owned, is there a separate closed room used only for work, floor areas, and is there another office elsewhere?
6. Car: who owns or leases it, total and business kilometres with the record that proves them, and the communes of home and of the place of business.
7. Assets bought in the year (date, price without VAT, subsidies), and whether VAT is deductible.
8. For a trader: the commune of the business, the CCSS certificate of contributions paid in the year, and any loss of an earlier year with the accounts kept that year.

**Mistakes to avoid (11 December 2026).** Crossing EUR 100,000 is not an immediate notice-free bookkeeping switch. A 2025 form field, an employee home-study test, a historical half-year tolerance or an old ICC payment date is not a verified 2026 instruction. Keep the affected result non-usable rather than inventing the missing condition.

## Sources

| Source | URL | Read on |
|---|---|---|
| LIR, coordinated text in force on 1 January 2026 (ACD, updated 8 May 2026): arts. 12, 14, 15, 18 to 21, 28 to 34, 42, 43, 45, 46, 48, 91 to 93, 108, 114, 130, 135, 152bis § 1 | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf | 2026-12-04 |
| Règlement grand-ducal of 3 December 1969 (simplified method), arts. 1 to 4, original text. Amended once, by the regulation of 26 July 1986 (next row); the current reading was checked against circular 18/5 | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/1969/12/03/n1/jo/fr/html/eli-etat-leg-rgd-1969-12-03-n1-jo-fr-html.html | 2026-12-04 |
| Règlement grand-ducal of 26 July 1986 amending it, art. 1 (farming taken out; wording on fixed assets) | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/1986/07/26/n2/jo/fr/html/eli-etat-leg-rgd-1986-07-26-n2-jo-fr-html.html | 2026-12-04 |
| ACD circular L.I.R. n° 18/5 of 6 December 2021, read in full, for the simplified method | https://impotsdirects.public.lu/dam-assets/fr/legislation/legi21/2021-12-06-LIR-18-5-du-6122021.pdf | 2026-12-04 |
| ACD circular L.G.-A n° 63 of 15 September 2017: read for points 1, 2.1.1, 2.1.2 and 3 to 3.4 (bookkeeping duty, EUR 100,000) | https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/LGA6315092017.pdf | 2026-12-04 |
| Règlement grand-ducal of 28 December 1990 (commuting flat deduction), arts. 1 to 3, original text | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/1990/12/28/n7/jo/fr/html/eli-etat-leg-rgd-1990-12-28-n7-jo-fr-html.html | 2026-12-04 |
| Règlement grand-ducal of 28 February 1999 amending it, arts. 1 and 2 | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/1999/02/28/n3/jo/fr/html/eli-etat-leg-rgd-1999-02-28-n3-jo-fr-html.html | 2026-12-04 |
| Règlement grand-ducal of 21 December 2012 amending it, art. 1 (EUR 99, 4 units, EUR 2,574) | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2012/12/21/n1/jo/fr/html/eli-etat-leg-rgd-2012-12-21-n1-jo-fr-html.html | 2026-12-04 |
| Règlement grand-ducal of 11 August 1970 (buildings in business assets), arts. 1 to 6, original text | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/1970/08/11/n1/jo/fr/html/eli-etat-leg-rgd-1970-08-11-n1-jo-fr-html.html | 2026-12-04 |
| Règlement grand-ducal of 15 December 2017 (Mémorial A n° 1102), arts. 1 and 2 (EUR 100,000 from 2018) | https://impotsdirects.public.lu/dam-assets/fr/legislation/legi17/a1102-2017.pdf | 2026-12-04 |
| ACD circular L.I.R. n° 105/2 of 4 June 2021: read for sections 1 and 2 (work tools, home study; addressed to employees) | https://impotsdirects.public.lu/dam-assets/fr/legislation/legi21/2021-06-04-LIR-105-2-du-462021.pdf | 2026-12-04 |
| ACD circular L.I.R. n° 34/1 of 19 June 1998: read for acquisition cost, VAT, the owner-user condition, what counts as one asset and when depreciation starts; the euro amount comes from art. 34 LIR | https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/circulaire-lir-n-34-1-du-19-juin-1998.pdf | 2026-12-04 |
| ACD circular L.I.R. n° 61 of 23 April 1976, point 2 (historical pro-rata/tolerance text; current full-year/half-year tolerance held) | https://impotsdirects.public.lu/dam-assets/fr/legislation/circulaires/circulaire-lir-n-61-du-23-avril-1976.pdf | 2026-12-04 |
| ACD circular L.I.R. n° 18/3, 64bis/1, 94/3 of 24 June 2008, read in full (independent side activities) | https://impotsdirects.public.lu/dam-assets/fr/legislation/legi08/Circulaire_LIR_94-3_du_24_juin_2008.pdf | 2026-12-04 |
| ACD circular I.C.C. n° 31 of 10 August 2021, read in full (losses and social contributions for municipal business tax) | https://impotsdirects.public.lu/dam-assets/fr/legislation/legi21/2021-08-11-ICC-31-du-1082021.pdf | 2026-12-04 |
| ACD, "Calcul de l'impôt commercial (IC)" (page updated 19 December 2025): read for the scope, the base, 3% and the allowances | https://impotsdirects.public.lu/fr/az/c/calc_comm.html | 2026-12-04 |
| ACD, table of communal rates 2016 to 2026 (Excel linked from the page above): read for the 2026 column | https://impotsdirects.public.lu/content/dam/acd/fr/archive/documentsdivers/taux-ic-2016-2026-12122025.xlsx | 2026-12-04 |
| ACD, "Taux multiplicateurs 2026 en matière d'impôt commercial": read for the publication of the 2026 communal rates (Mémorial A 553 of 11 December 2025) | https://impotsdirects.public.lu/fr/archive/Actualites/actu161220251.html | 2026-12-04 |
| ACD, "Amortissement": read for the methods and the EUR 870 rule | https://impotsdirects.public.lu/fr/az/a/amortiss.html | 2026-12-04 |
| ACD, "Bonification d'impôt pour investissement": read for the rules from tax year 2024 | https://impotsdirects.public.lu/fr/az/b/bonif_invest.html | 2026-12-04 |
| ACD, "Abattement en raison d'un bénéfice de cession ou de cessation": read for the allowance | https://impotsdirects.public.lu/fr/az/a/abat_benef.html | 2026-12-04 |
| ACD, "Assurance dépendance (CADEP)": read for the municipal business tax treatment of the dependency contribution | https://impotsdirects.public.lu/fr/az/a/assur_depen.html | 2026-12-04 |
| ACD, "Dépôt / Remise": read for the 31 December filing deadline | https://impotsdirects.public.lu/fr/az/d/delais/depot.html | 2026-12-04 |
| ACD FAQ for residents: read for question 1.3 (deadline, no extension, sanctions) and the filing channels | https://impotsdirects.public.lu/fr/support/foire-aux-questions/faq-fr/residents.html | 2026-12-04 |
| ACD, "Déclarations d'impôt pour l'année d'imposition 2025" (12 March 2026): read for the filing channels | https://impotsdirects.public.lu/fr/archive/Actualites/actu12032026.html | 2026-12-04 |
| Legilux, official journal database (acts recorded as amending the regulations of 3 December 1969, 11 August 1970 and 28 December 1990, and the Abgabenordnung): queried for amendments up to 4 December 2026 | https://data.legilux.public.lu/sparqlendpoint | 2026-12-04 |
| ACD, legislation published in 2026 (and the 2025 list beside it): read for any act amending the rules used here | https://impotsdirects.public.lu/fr/legislation/legi26.html | 2026-12-04 |
| ACD Form 110, year 2025, all four pages | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/110f-25-100.pdf | 2026-12-04 |
| ACD Form 112, year 2025, both pages | https://impotsdirects.public.lu/dam-assets/fr/formulaires/entreprises_annexes/2025/112f-2025.pdf | 2026-12-04 |
| ACD Form 113, year 2025, both pages | https://impotsdirects.public.lu/dam-assets/fr/formulaires/entreprises_annexes/2025/113fd-2025.pdf | 2026-12-04 |
| ACD Form 152, year 2025, both pages | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/152f-2025.pdf | 2026-12-04 |
| ACD Form 100, year 2025: read for the commercial profit and liberal profession pages (boxes 501 to 520 and 601 to 624) | https://impotsdirects.public.lu/dam-assets/fr/formulaires/pers_physiques/2025/100f-2025.pdf | 2026-12-04 |
| Guichet.lu, "Résultat d'exploitation d'une entreprise individuelle" (page dated 11 June 2018): read for mixed expenses, car, rent to oneself, taxes, proof and depreciation. Where it differs from the LIR text (it says depreciation cannot be deferred), the law is followed | https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/entreprise-individuelle-societe-personne/calcul-resultat-exploitation.html | 2026-12-04 |
| Guichet.lu, "Impôt commercial communal" (page dated 5 December 2013): read for who is liable and the advance dates. Its three-year loss period is out of date and not used | https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/impots-divers/impot-commercial-communal.html | 2026-12-04 |
| Guichet.lu, buying or leasing business assets: read for the tax treatment of lease rents | https://guichet.public.lu/fr/entreprises/fiscalite/creation-reprise/impacts-fiscaux/acquisition-location.html | 2026-12-04 |
| Commercial Code, consolidated 3 August 2026 (arts. 8 and 16): ordinary trader bookkeeping scope and 10-year retention, reused from the completed bookkeeping proof | https://data.legilux.public.lu/filestore/eli/etat/leg/code/commerce/20260803/fr/pdf/eli-etat-leg-code-commerce-20260803-fr-pdf.pdf | 2026-12-04 |

Topic outline adapted from the Luxembourg skills by BravoLisa (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/; text rewritten and every figure re-read from the official sources above). Tax and accounting knowledge: BravoLisa - https://bravolisa.lu

**Not yet confirmed: non-usable holds.** Do not decide any unresolved entitlement, legal classification, method, form field, payment date or retention/disposal outcome from a label or the examples. Stop the affected result and its dependencies and check this point with one of our partner accountants. Already established ordinary rules remain usable only within their verified scope.

Not yet confirmed: (1) The actual 2026 form editions and field mapping have not been verified here; line and box numbers are historical 2025 references only, not current filing authority or a claim that the 2026 forms are unpublished. (2) In the original 4 December 2026 research, no official consolidated text of the regulations of 3 December 1969, 11 August 1970 and 28 December 1990 was found. The Legilux database records as amending acts only the regulation of 26 July 1986 (for 1969), those of 1 August 2001 and 15 December 2017 (for 1970) and those of 28 February 1999, 1 August 2001 and 21 December 2012 (for 1990), and the ACD lists of legislation for 2025 and 2026 show no later one; the regulation of 1 August 2001 (conversion to euro) was not read. The EUR 100,000 line of § 161 AO is taken from the 2017 circular: the text of § 161 itself was not read, but none of the laws recorded as amending the Abgabenordnung since then, up to the law of 18 November 2026, mentions § 161. (3) Whether the ACD applies the employee home-study test of circular 105/2 to self-employed people; how mortgage interest on a home with an office is treated; which form line takes a home-office share of rent. (4) Whether a self-employed person may use a per-kilometre rate (such as EUR 0.30) instead of actual car costs, or a daily allowance for the owner's own business trips. (5) When a car used for both purposes becomes a business asset, and how the gain on its sale is taxed. (6) Whether the tax offices still apply the full-year and half-year tolerance of circular 61, which dates from 1976 (the sibling `luxembourg-income-tax` does not allow it to be used); and which entries the regulation under art. 32(4) LIR requires for declining-balance depreciation (regulation not read). (7) How IT developers and consultants holding a commercial business permit are classified between art. 14 and art. 91 LIR; the administrative court decisions were not read. (8) How line 95 of Form 110 is split when one person has both a commercial and a liberal activity, and how two commercial activities of one person are declared. (9) Whether the investment tax credit is available on an asset also used privately, on an asset written off at once under the EUR 870 rule, or to liberal professions; the special rates of 14%, 18% and 6% and Form 800 were not worked through. (10) The rounding of the municipal business tax base, the text of the municipal business tax law itself (the ACD pages and circular were read instead), and whether the 10 February, May, August and November advance dates on the 2013 Guichet page are still current. (11) The flat-rate expenses of insurance agents (circular L.I.R. n° 18/1, not read). (12) Leasing: the first higher instalment, and the tests for who is the tax owner. (13) The ordinary trader Commercial Code period is supplied above. Separate tax duties for liberal professionals, VAT storage/retention, cessation and the interaction of other applicable duties remain unresolved; the trader period is not a universal permission to dispose of records. (14) Purchase subsidies for electric cars and how they reduce cost when paid in a later year. (15) Contributing the business or its equipment to one's own company.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-11. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `luxembourg-self-employed-profit` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/luxembourg-self-employed-profit. If neither is available, confirm every figure against the official source pages cited above before relying on it.
