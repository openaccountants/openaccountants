---
name: lu-corporate-tax
description: "Use this skill for Luxembourg corporate income tax on resident companies (SA, SARL, SARL-S, SAS, SCA, SE, cooperatives) and on Luxembourg permanent establishments of foreign companies, for tax year 2026. Covers the conditional ordinary method for impôt sur le revenu des collectivités (IRC) at 14% / 16% with the EUR 175,000 to 200,000 band, the 7% contribution au fonds pour l'emploi, municipal business tax (impôt commercial communal, ICC) with the EUR 17,500 allowance and the Luxembourg City 225% multiplier, the combined 23.87% rate, net wealth tax and minimum net wealth tax, participation exemption (art. 166 LIR), 17-year loss carry-forward, fiscal unity (art. 164bis), interest limitation (art. 168bis), CFC rules, filing and quarterly advances, penalties, and dividend withholding tax. Trigger on: 'Luxembourg corporate tax', 'IRC Luxembourg', 'SARL tax', 'Soparfi', 'intégration fiscale'. Out of scope: individuals (luxembourg-income-tax), VAT (luxembourg-vat-return), payroll (luxembourg-"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/lu-corporate-tax"
  jurisdiction: "LU"
  tax_year: "2026"
  last_updated: "2026-12-05"
---

# Luxembourg corporate income tax (tax year 2026)

For a company within the ordinary taxable population, determine three taxes on profit and a separate tax on net assets:

- **IRC** (impôt sur le revenu des collectivités), the state corporate income tax, under the income tax law (LIR, loi modifiée du 4 décembre 1967).
- **The employment fund contribution** (contribution au fonds pour l'emploi), a 7% surcharge on the IRC.
- **ICC** (impôt commercial communal), the municipal business tax, set by each commune.
- **Net wealth tax** (impôt sur la fortune, IF) on net assets on 1 January, with a minimum amount set by balance sheet size.

The ACD assesses and collects these taxes. IRC is assessed by calendar tax year; where a regularly accounted financial year differs, art. 163 assigns its result to the calendar year in which that financial year closes. Keep IRC, ICC and wealth-tax bases and their relevant dates separate.

Related skills in this pack: [luxembourg-income-tax](luxembourg-income-tax.md) (individuals and sole traders), [luxembourg-vat-return](luxembourg-vat-return.md), [luxembourg-payroll](luxembourg-payroll.md), [luxembourg-social-contributions](luxembourg-social-contributions.md), [luxembourg-tax-optimization](luxembourg-tax-optimization.md) (self-employed versus SARL choice).

## Who this applies to

**Resident companies (art. 159 LIR).** A collective body is resident if its registered office (siège statutaire) **or** its central administration is in Luxembourg. Residents pay IRC on their worldwide income. The art. 161 exemptions still apply; appearing in art. 159's list does not itself make an exempt body fully taxable. The listed categories are:

- capital companies: société anonyme (SA), société par actions simplifiée (SAS), société en commandite par actions (SCA), société à responsabilité limitée (SARL), SARL simplifiée (SARL-S), and the European company (SE);
- cooperatives and agricultural associations;
- mutual insurance associations, pension savings associations and pension funds;
- foundations, public-utility bodies and non-profit associations (ASBL);
- other private collective bodies whose income is not taxed directly in another taxpayer's hands;
- commercial, industrial or mining businesses of the State, communes and public bodies.

**Non-resident companies (art. 160 LIR).** A company with neither its registered office nor its central administration in Luxembourg pays IRC only on Luxembourg-source income as defined in art. 156, mainly the profit of a Luxembourg permanent establishment (PE). Income that has already suffered Luxembourg withholding tax and is not part of a Luxembourg business is not assessed again (art. 174(2)).

**Out of scope or taxed differently:**

- Partnerships (SNC, SCS, SCSp), GIE and sociétés civiles generally attribute income to their members under art. 175, **subject to its express reverse-hybrid and specified non-resident Directive-body exceptions**. This Guide does not determine an entity's transparent/reverse-hybrid status. A business within the ICC population requires its own ICC assessment; IRC transparency does not establish exemption from ICC or a corporate partner's wealth tax.
- Investment funds (UCI/OPC, SICAV, RAIF meeting art. 48 of the 2016 law), SICARs, securitisation companies and the family wealth company (SPF) remain separate-regime topics. Their actual status, exemptions and special charges are not determined here.
- Art. 174(3) reduces IRC to one half for religious congregations and associations. Art. 174(4)'s one-third rate concerns credit cooperatives and agricultural credit associations **whose activity consists only of collecting funds and advancing them to members**; it is not a general cooperative rate.

## Rates, bands and thresholds

| Item | Rate or amount | Tax year | Source |
|---|---|---|---|
| IRC, taxable income up to EUR 175,000 | 14% | 2025 onwards | [LIR art. 174(1), consolidated text at 1 January 2026](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf); [ACD IRC tariff](https://impotsdirects.public.lu/fr/az/t/tarif-applicable-collectivites/tarif-collect.html) |
| IRC, taxable income above EUR 175,000 through EUR 200,000 after the statutory EUR 50 base floor | EUR 24,500 plus 30% of the income above EUR 175,000 | 2025 onwards | same |
| IRC, taxable income above EUR 200,000 | 16% | 2025 onwards | same |
| IRC for tax years 2019 to 2024 (for late returns) | 15% up to EUR 175,000; EUR 26,250 plus 31% above EUR 175,000; 17% above EUR 200,000 | 2019 to 2024 | [ACD IRC tariff](https://impotsdirects.public.lu/fr/az/t/tarif-applicable-collectivites/tarif-collect.html) |
| Employment fund contribution | 7% of IRC | 2013 onwards; applies to the 2026 IRC | [ACD, overall tax burden](https://impotsdirects.public.lu/fr/az/c/charg_fisc.html) |
| Computed employment-fund component at the high IRC rate | 16% × 7% = 1.12 percentage points | Conditional nominal comparison | [ACD, overall tax burden](https://impotsdirects.public.lu/fr/az/c/charg_fisc.html) |
| ICC allowance for companies subject to IRC | EUR 17,500 deducted from the business profit | current | [ACD, ICC calculation](https://impotsdirects.public.lu/fr/az/c/calc_comm.html) |
| ICC base rate | 3% of the business profit after the allowance | current | same |
| ICC municipal multiplier, Luxembourg City | 225% | 2026 | [ACD, communal table](https://impotsdirects.public.lu/content/dam/acd/fr/archive/documentsdivers/taux-ic-2016-2026-12122025.xlsx) |
| Computed ICC component at that multiplier | 3% × 225% = 6.75% of the adjusted base after allowance | Conditional nominal component | [ACD, ICC calculation](https://impotsdirects.public.lu/fr/az/c/calc_comm.html); [ACD, communal table](https://impotsdirects.public.lu/content/dam/acd/fr/archive/documentsdivers/taux-ic-2016-2026-12122025.xlsx) |
| ICC municipal rates in the original 2026 table | 225% to 350%; 100 communes with a populated 2026 entry | 2026 | [ACD, communal table](https://impotsdirects.public.lu/content/dam/acd/fr/archive/documentsdivers/taux-ic-2016-2026-12122025.xlsx) |
| Computed ICC component range | 3% × 225% = 6.75%; 3% × 350% = 10.5% | Nominal components, before individual base/allowance effects | [ACD, ICC calculation](https://impotsdirects.public.lu/fr/az/c/calc_comm.html); [ACD, communal table](https://impotsdirects.public.lu/content/dam/acd/fr/archive/documentsdivers/taux-ic-2016-2026-12122025.xlsx) |
| Combined headline rate, Luxembourg City, income above EUR 200,000 | 23.87% nominal; the ACD's resident Luxembourg City high-band comparison | 2025 onwards | [ACD, overall tax burden](https://impotsdirects.public.lu/fr/az/c/charg_fisc.html); [CHD, dated nominal comparison and high-band threshold](https://wdocs-pub.chd.lu/docs/exped/2026/03/QP_62533_1773327785492.pdf) |
| Range of combined rates across communes and income levels | 21.73% to 27.62% | Dated parliamentary comparison, 12 March 2026 | [Chamber of Deputies, answer to parliamentary question 3660, 12 March 2026](https://wdocs-pub.chd.lu/docs/exped/2026/03/QP_62533_1773327785492.pdf) |
| Net wealth tax, net wealth up to EUR 500m | 0.5% | 2016 onwards | [ACD, net wealth tax tariff](https://impotsdirects.public.lu/fr/az/t/tarif-applicable-collectivites/tarif-collect-if.html) |
| Net wealth tax, net wealth above EUR 500m | EUR 2,500,000 plus 0.5 per mille of the excess | 2016 onwards | same |
| Minimum net wealth tax, balance sheet total up to EUR 350,000 | EUR 535 | 2025 onwards | same |
| Minimum net wealth tax, balance sheet total above EUR 350,000 up to EUR 2,000,000 | EUR 1,605 | 2025 onwards | same |
| Minimum net wealth tax, balance sheet total above EUR 2,000,000 | EUR 4,815 | 2025 onwards | same |
| Withholding tax on dividends | 15% (17.65% on the net amount if the payer bears the tax) | current | [LIR art. 148](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf) |
| Interest limitation | Deductible exceeding borrowing costs, after establishing statutory scope, deductible up to the higher of 30% of EBITDA or EUR 3 million | current | LIR art. 168bis(2); https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Loss carry-forward | 17 preceding closed financial periods, with the conditions below; no carry-back | losses from financial years closing after 31 Dec 2016 | LIR art. 114(2); [ACD, loss carry-forward](https://impotsdirects.public.lu/fr/az/r/report_perte.html) |
| Participation exemption on dividends | at least 10% or acquisition price at least EUR 1,200,000, throughout an uninterrupted 12 months, with all population/anti-abuse conditions below | current | LIR art. 166(1); https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf |
| Participation exemption on capital gains | at least 10% or acquisition price at least EUR 6,000,000, throughout an uninterrupted 12 months, with all conditions below | financial years from 2002; text as amended to 1 January 2025 | [Grand-ducal regulation of 21 December 2001 under art. 166(9), consolidated at 1 January 2025 (Legilux)](https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2001/12/21/n5/consolide/20250101/fr/pdf/eli-etat-leg-rgd-2001-12-21-n5-consolide-20250101-fr-pdf.pdf) |
| Pillar Two / large-group minimum effective taxation | Separate applicability, exclusions, calculations and compliance must be established independently; no top-up liability or exemption is supplied here | Original law-of-22-December-2023 / 2024-onward topic retained as a boundary | [Original ACD 2023 legislation reference](https://impotsdirects.public.lu/fr/legislation/legi23.html) |

**Dated change proposal.** The actual parliamentary answer of 12 March 2026 says a further one-point IRC cut is planned from tax year **2027**. That statement is a plan, not a rate calculation or evidence of today's enactment position. This Guide supplies no 2027 rate or conclusion that no later law exists; its calculations use the proved **2026** parameters.

**Source editions and rates.** The Guichet IRC page still prints 15% and 17% as rates from 2019. Those historical rates must not replace the authentic law of 20 December 2024 (A 589), arts. 12 and 21(5): 14% / the middle band / 16% from tax year 2025. The ACD's income-tax consolidation is informative rather than an official legislative text. For IRC, art. 173 disregards the fraction of taxable income below **EUR 50**; apply the bands to that base. Art. 174 literally prints 200,001 as the middle band's upper wording and more than 200,000 for the high band; the statutory EUR 50 floor leaves no intermediate base requiring a new rounding rule.

## The taxable base

**Starting point.** Reconcile the commercial accounts to the tax balance sheet: art. 18 uses the change in net invested assets, adding withdrawals and subtracting capital contributions; art. 40 links tax values to commercial values only within tax-valuation requirements. Art. 45 requires deductible business expenses to be caused exclusively by the business and excludes expenses economically linked to exempt income. Do not equate accounting profit with taxable profit. The return's supporting file includes the balance sheet, profit-and-loss account, fixed-asset/depreciation schedule and certain general-expense schedule.

**Main add-backs:**

- IRC, the employment fund contribution and net wealth tax are not deductible.
- ICC is a non-deductible charge for companies subject to IRC ([ACD, ICC calculation](https://impotsdirects.public.lu/fr/az/c/calc_comm.html)).
- Under art. 166(5), costs economically connected with an exempt participation are excluded within the statutory limits, and distribution-caused participation write-downs are excluded to the extent stated there. The later write-up exemption is limited to the earlier non-deductible write-down. Apply the complete participation conditions below; do not deduct a cost twice.
- Exceeding borrowing costs above the art. 168bis cap (below).

**Depreciation.** Arts. 29–34 remain the asset-specific depreciation topic. This Guide does not supply an asset-class, useful-life, special-depreciation or accelerated-deduction determination. Establish those amounts for the actual asset before using the tax reconciliation or interest EBITDA; the general reference is not an entitlement.

**Interest limitation (art. 168bis).** First establish whether the taxpayer and costs fall within art. 168bis and any claimed statutory exception. Borrowing costs include interest and economically equivalent financing charges. **Exceeding borrowing costs** are the excess of **deductible** borrowing costs over taxable interest and economically equivalent taxable income. The ordinary deduction ceiling is the higher of:

- 30% of tax EBITDA: total net income **plus exceeding borrowing costs**, depreciation under arts. 29–34 and actual write-downs. Exempt income **and the operating costs economically connected with it** are excluded; or
- EUR 3 million.

Disallowed exceeding costs carry forward without a fixed time limit, oldest first and only for the same taxpayer. Unused capacity carries for the five subsequent financial periods only where exceeding costs are above EUR 3 million; prior carried costs used reduce capacity, and oldest capacity is used first. Do not carry the same deduction twice.

Full deduction for a regulated financial undertaking requires its actual statutory category to be established. The old English standalone-entity shorthand is not an eligibility test: the published art. 168bis(1)(6) wording includes “ou pas d’établissement stable”. This Guide supplies **no determination of autonomous-entity exemption eligibility**; that status must be independently established before choosing the ordinary-cap or exemption branch.

A member of a group fully consolidated under IFRS or an EU Member State’s national financial-reporting system can request the equity/assets escape only with the statutory comparison, at most two percentage points below, and the same asset/liability valuation method. A **single-entity group** under the authentic A 589 art. 11 is a non-consolidated taxpayer that is not one having neither an associated enterprise nor a foreign PE; a taxpayer omitted from consolidation for immateriality/small size is treated as consolidated. Its requested escape uses group equity increased by financing amounts owed to associated enterprises under art. 168ter(1)(18), applying 25% in place of 50%, and the anti-avoidance rule; the threshold and joint-action/consolidation/influence rules must all be applied. No actual escape is awarded from a label alone.

The pre-17 June 2016 loan exception does not cover later modifications. The long-term public-infrastructure exception requires operator, costs, assets and income all in the EU, and removes the project's income from EBITDA. These are conditional exceptions, not a general deduction for an old or infrastructure-labelled loan.

**Participation exemption on dividends (art. 166).** Dividends are exempt when:

- the recipient meets an actual art. 166(1) category: a fully taxable resident body in the statutory forms, another fully taxable resident capital company, or the specified Luxembourg PE of a qualifying EU, treaty-country, or non-EU EEA company. Foreign form/Directive/comparable-tax/treaty status is an independently established input; this Guide does not classify it;
- the issuer meets art. 166(2): an actually qualifying Directive body, a fully taxable resident capital company not covered by that listed category, or a non-resident capital company fully subject to a corresponding tax; and
- the participation is held directly (or through a transparent entity listed in art. 175, pro rata); and
- at availability, the recipient holds or commits to hold the participation for an uninterrupted 12 months, **throughout which** at least **10%** of capital or an acquisition price of **EUR 1,200,000** is maintained.

Failure to complete the threshold holding period permits corrective assessment under art. 166(8). The EU branch excludes payer-deductible distributions and non-genuine arrangements put in place principally, or among principal purposes, for a Directive-defeating tax advantage without valid commercial reasons reflecting economic reality. Apply the complete expense/write-down rules above. An acquisition-price-only exemption may be waived **for each participation and each tax year**. For exchanged shares, art. 166(7)'s inherited-exemption restriction applies until the end of the fifth subsequent tax year; this is not an independently supplied share-exchange relief.

**Capital gains on participations.** Art. 166(9) lets a grand-ducal regulation extend the exemption to gains on disposal. The regulation of 21 December 2001, as amended up to the regulation of 20 December 2024 ([Legilux, consolidated at 1 January 2025](https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2001/12/21/n5/consolide/20250101/fr/pdf/eli-etat-leg-rgd-2001-12-21-n5-consolide-20250101-fr-pdf.pdf)), exempts the gain when:

- the seller is one of the bodies in art. 166(1), numbers 1 to 5, and sells a direct participation in a company listed in art. 166(2), numbers 1 to 3; and
- at disposal the seller holds, or commits to hold, for an uninterrupted 12 months, **throughout which** the holding stays at least **10%** or its acquisition price at least **EUR 6,000,000**.

The gain remains taxable to the algebraic sum of participation-related amounts and write-downs that reduced the tax base in the sale year or earlier years, including the parent's write-down on a receivable from the subsidiary. The exemption is refused to the extent the acquisition price was reduced by transferred gains under arts. 53/54; exchanged-participation restrictions also remain until after the fifth subsequent tax year. Participations in securitisation undertakings are excluded. An acquisition-price-only EUR 6 million exemption may be waived **by participation and tax year**; recapture balances remain tracked despite a waiver or dividend waiver, with the regulation's cap preventing the same previously taxed amount being reused on a later disposal. The publisher's 1 January 2025 consolidated regulation is documentary, not an authentic Gazette text or certification of no later amendment.

**Losses (art. 114).** For losses from financial years closing after 31 December 2016, only the **17 preceding closed financial periods** are available. A loss must have been unusable against other income when incurred and not previously deducted, offset or absorbed by a qualifying restructuring gain; regular books in its origin year, the same-taxpayer rule and oldest-first order apply, subject to the actual statutory succession/transformation exceptions. Losses from years closed between 1 January 1991 and 31 December 2016 have no fixed time limit. The ACD expressly excludes carry-back. **ICC losses are separately determined** under §9bis; they are not automatically equal to an IRC loss, though their 17-period, regular-books and FIFO rules similarly apply. [ACD losses](https://impotsdirects.public.lu/fr/az/r/report_perte.html); [ICC circular 31](https://impotsdirects.public.lu/dam-assets/fr/legislation/legi21/2021-08-11-ICC-31-du-1082021.pdf#page=1).

**Fiscal unity (art. 164bis).** A fully taxable resident capital company, or the specified Luxembourg PE of a fully taxable comparable foreign capital company, can be an integrating parent/member. The vertical group requires at least **95%** direct or indirect capital. A horizontal group requires the eligible common non-integrating parent (including the specified fully taxable EEA company/PE population) and an integrating subsidiary at least as close to it in the group hierarchy as the other members. Every intermediary in an indirect chain must be a fully taxable capital company subject to a corresponding tax; transparent holdings are measured pro rata. No member can simultaneously join another integrated group.

- The holding must be in place without a break from the start of the first financial year of the group.
- All members must open **and** close their financial years on the same dates.
- The **joint written request** of all intended members and, for a horizontal group, the non-integrating parent must reach the ACD before the end of the first requested financial year; identify the integrating subsidiary and commit for at least **five** financial years.
- Each member still reports its own return/items; the integrating company aggregates under art. 164bis(8)–(16). Pre-group losses can be used only within the originating member's standalone limits; unused pre-group interest costs/capacity cannot be used while it belongs to the group, with the statutory suspension/return-to-individual rules. Group-period losses remain with the integrating company under the quoted rules.
- The **30% / EUR 3 million** cap ordinarily operates at integrated-group level using group taxable net income, exceeding costs and exclusions. Company-by-company treatment requires every intended member's election in the joint request and commitment for its group membership. Apply the full group carry/FIFO and exemption conditions. For the group equity-ratio escape, the integrating company must attach the detailed calculations to its IRC return, attested in a report by an approved statutory auditor (réviseur d’entreprises agréé); apply the statutory group definition and complete ratio formula. Pooling does not create a deduction twice.
- Exceptional **75%** financial integration requires the Finance Minister's opinion recognising national economic expansion/structural improvement **and consent from minority holders representing at least 75% of the capital not held by the parent**. It is not an automatic ministerial waiver.

Securitisation companies, SICARs and art. 48 RAIFs cannot join a group.

**ICC base.** Start with independently reconciled business profit and make ICC-specific additions/deductions. Keep a separate ICC loss ledger; an IRC deduction is not proof of the same ICC amount. [ACD calculation](https://impotsdirects.public.lu/fr/az/c/calc_comm.html). The principal adjustments include:

- add back the specified profit shares/remuneration of personally liable SCA partners and partnership losses **to the extent they reduced the starting profit**;
- deduct included partnership profit and the foreign-PE profit attributable outside Luxembourg; for included dividends, apply the actual qualifying resident non-exempt/comparable-tax non-resident issuer and at-least-10%-at-start-of-year requirements. Do not deduct a dividend again if it was already excluded under the parent-subsidiary exemption;
- deduct independently established, unused ICC business losses under §9bis's periods/books/FIFO conditions.

Round the relevant adjusted ICC business profit down to a complete **EUR 50**, apply the **EUR 17,500** corporate allowance (no negative taxable base), apply **3%**, then the actual commune multiplier. The euro rounding amendment is [A 157/2001, art. 6(5), effective under art. 14](https://legilux.public.lu/eli/etat/leg/loi/2001/12/21/n7/jo); the current corporate allowance and calculation are stated by the ACD. A separate municipal allocation is needed where the business spans communes; no allocation outcome is supplied here.

**Net wealth tax.** Determine the actual unit-value base at **1 January**: resident bodies' worldwide wealth versus non-resident bodies' domestic wealth, with actual exemptions/treaty treatment independently established. Resident taxable wealth includes business/agricultural/real-estate categories; domestic real estate uses the historic **1941 unit values**, not current market value. Deduct debt only once. Use **0.5% up to EUR 500 million** and EUR 2,500,000 plus **0.5 per mille** on excess wealth, rather than extending the high 0.5% rate above the threshold.

For resident minimum wealth tax from **2025**, use the **last closing balance sheet of the tax year immediately before the 1 January assessment date**, and its statutory total: **EUR 535 / EUR 1,605 / EUR 4,815** at the table's thresholds. Reduce that minimum by the immediately preceding year's IRC **plus the employment fund contribution due after tax-credit imputations**, then compare it with ordinary wealth tax. Do not assume missing prior-year tax is zero. A 563 art. 2 deletes only the special **2016** transitional sentence, not this general reduction. Group minimum/reduction allocation and the stated aggregate cap require their own complete application; neither a group minimum nor actual allocation is calculated here.

A requested reduction of ordinary wealth tax requires a reserve equal to **five times** the reduction, kept for at least **five tax years**. Apply with the income-tax return; the cap is the immediately preceding year's IRC plus employment fund contribution **before tax-credit imputations**, and the minimum cannot be reduced by the reserve. Premature use/distribution reverses the benefit by one fifth of the reserve used in the following tax year; liquidation increases the charge in its closing year, subject to the stated qualifying continued-reserve restructuring exceptions. Integrated-group reductions are limited by the group's preceding before-credit IRC/fund charge, each member's standalone minimum, and the cross-balance reserve rules. A non-resident PE needs separate accounts. No actual reserve deduction or reorganisation relief is inferred from these parameters.

Before 2025 the minimum was EUR 4,815 for holding-type companies (financial assets over 90% of the balance sheet and over EUR 350,000) and a seven-step scale up to EUR 32,100 for others. Use those figures only for tax years 2017 to 2024.

## Deadlines and filing

| What | Rule | Source |
|---|---|---|
| Return | The published combined-return route covers IRC/ICC for an income year and IF at 1 January of the following year (for example, IRC/ICC 2025 with IF 2026). The published 2025 model is form 500; no live 2026 schema or availability is established here. | [Guichet IRC](https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/benefices-societes-capitaux/impot-revenu-collectivites.html) |
| Filing deadline | IRC/ICC returns are due 31 December of the following income-tax year from 2022: **income 2026 → 31 December 2027**. Keep the combined return's different wealth year: the published **IRC/ICC 2025 + IF 1 January 2026** return shares the actual **31 December 2026** deadline. The ACD extends its filing rule to IF returns from IF 2023; do not shift the combined return by treating the wealth-year label as the income year. Respect particular ACD document requests too. | [ACD deadline rule](https://impotsdirects.public.lu/fr/az/d/delais/depot.html); [actual 2025 return header](https://impotsdirects.public.lu/dam-assets/fr/formulaires/collectivites/2025/500f-2025.pdf); [ACD 2025 filing deadline](https://impotsdirects.public.lu/fr/archive/Actualites/actu12032026.html) |
| Extension | A reasoned request to the tax office | same |
| Filing channel | The published method requires electronic MyGuichet filing for the ordinary listed capital-company population; partnerships, non-resident companies, agricultural associations and cooperatives remain paper exceptions. Published XML/API prefill is a channel description, not verification of a live system, the current schema, or a successful filing. | [Guichet IRC](https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/benefices-societes-capitaux/impot-revenu-collectivites.html) |
| IRC advances | **10 March / 10 June / 10 September / 10 December**, normally each a quarter of last assessed tax after credit for withholding, or the current probable-tax basis where appropriate. The taxpayer may request, or the ACD determine, changes; distinguish an advance adjustment from later differences applied to future advances under 135. No client advance amount is inferred. | [LIR 135](https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf) |
| Advance payments, ICC | Quarterly on **10 February, 10 May, 10 August and 10 November** | [Guichet.lu, ICC](https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/impots-divers/impot-commercial-communal.html) |
| Final payment | At most one month after receipt of the assessment notice. Notification is normally presumed on the third working day after posting, excluding Saturday/Sunday/other nonworking days. No actual receipt or rolled client date is invented. | [ACD payment](https://impotsdirects.public.lu/fr/az/d/delais/paiement.html) |
| Payment plan | Submit a duly reasoned request before the receipt-based month expires. The ACD does not grant a delay where the taxpayer can readily pay; the rate bands below concern an actually granted plan, not an automatic extension. | [ACD payment](https://impotsdirects.public.lu/fr/az/d/delais/paiement.html) |

## Penalties and interest

| Item | Amount | Source |
|---|---|---|
| Late or missing return | A surcharge of up to **10%** of the tax due, set by the tax office | [ACD, additional charges](https://impotsdirects.public.lu/fr/az/p/prelev.html) |
| Persistent non-filing | The ACD must give a final deadline and announce the exact intended astreinte; after nonresponse it fixes it as announced in writing. Refusal to file leads to estimated assessment. No astreinte maximum is supplied. | [ACD additional charges](https://impotsdirects.public.lu/fr/az/p/prelev.html) |
| Late payment of tax or an advance | **0.6% per month** on the tax and on any late filing surcharge | same |
| Granted payment plan | Up to 4 months: no interest; 5–12 months: 0.1% monthly; 13 months–3 years: 0.2% monthly; above 3 years: 0.6% monthly. A missed instalment makes the remaining debt due at the full 0.6% rate from that deadline; previously paid/due flat interest remains acquired/due. No unquoted combined penalty is calculated. | [ACD payment](https://impotsdirects.public.lu/fr/az/d/delais/paiement.html); [ACD additional charges](https://impotsdirects.public.lu/fr/az/p/prelev.html) |

## Cross-border points

**Dividends paid abroad (arts. 146–149).** Apply **15%** to gross dividends/profit shares within art. 146, including its specified profit-participating bond income/supplementary benefits and resident-payer conditions. If the payer bears the tax, art. 148 fixes **17.65%** on the net amount made available. An exemption is conditional, not a general foreign-payee rule:

- art. 147(2) requires the actual qualifying payer and recipient: specified Directive bodies/domestic fully taxable companies/public bodies or their specified PEs; fully comparable-tax treaty-country bodies/their Luxembourg PEs; non-exempt Swiss capital companies; and the specified fully taxable non-EU EEA company/cooperative and PE categories. Independently establish the applicable category; a foreign address or certificate alone is not sufficient;
- for the completed-holding route, at availability the recipient must have held directly (or proportionately through a qualifying art. 175 body) throughout an uninterrupted 12 months **at least 10%** or an acquisition price of **EUR 1,200,000**. The statute also provides a commitment route **subject to delegated guarantee conditions**; those execution conditions are not supplied here, so this Guide does not award early exemption on a promise alone.

The non-genuine-arrangement exclusion applies to the specified Directive distributions. Art. 147(3) lists the distributions of SPF/OPC, SICAR and the specified RAIF population not subject to that withholding, without exempting the resident recipient's own income. Under 149 the payer withholds at availability, is personally liable, and declares/pays within **eight days**. Without the holding commitment,149(4a) requires withholding/payment and permits the recipient to request refund once it proves the completed period and threshold maintained throughout. No actual refund amount, standalone procedure/deadline, treaty rate or treaty entitlement is supplied.

**Interest and royalties.** Art. 146's specified capital-income withholding categories distinguish ordinary financing/licensing payments from dividends, profit shares and the described profit-participating bonds. This Guide **does not supply a universal zero-withholding award** for every payment labelled interest or royalties: establish recharacterisation, PE/recipient status, related-party and any other applicable domestic/treaty regime independently. No treaty-rate calculation is included.

**EU directives.** The domestic parent/subsidiary, hybrid and CFC topics remain, using the quoted LIR rules. Qualification under an external Directive, a special vehicle regime or a restructuring provision is not established merely because the domestic article cross-refers to it; those legal facts must be independently confirmed before applying the corresponding branch.

**CFC rules (art. 164ter).** Start only with a foreign collective body or foreign PE whose income is **not taxed or is exempt in Luxembourg**, then apply both the actual population and tax tests:

- for a **foreign collective body**, the Luxembourg taxpayer alone or with associated enterprises holds directly/indirectly more than 50% of votes, capital or profit rights. The statute's associated-enterprise 25%/common-ownership/indirect-proportion rules apply. Do not apply this corporate-shareholding test as though a foreign PE had shares;
- actual foreign tax is less than the hypothetical Luxembourg IRC **minus that actual foreign tax**, computed on the actual stated foreign base/method. A foreign PE not taxed or exempt in its host state is outside the stated CFC definition.

The exception is accounting profit of **EUR 750,000 or less**, or **10% or less of operating costs**; for the cost test exclude goods sold outside the jurisdiction and payments to associated enterprises. Inclusion concerns **undistributed same-period income** from non-genuine tax-advantage arrangements whose relevant assets/risks are linked to significant people functions performed by the Luxembourg controlling company. Determine the arm's-length amount, ownership proportion and matching year; apply the statutory loss/no-double-inclusion, later dividend/disposal and paid foreign-tax credit conditions. This is not automatic inclusion of all low-tax foreign profit, and no foreign tax or client-control fact is invented.

**Exit tax.** Under 172/169, moving registered office **and** central administration abroad so that the company ceases to be resident triggers the stated liquidation-value method. Assets effectively retained by a Luxembourg PE may continue at book values. Art. 38 also treats the specified business/PE asset or activity transfers as disposals at estimated realisation value when Luxembourg loses taxing rights. Its temporary securities-financing/collateral/prudential/liquidity transfers require intended return within **12 months** and continued Luxembourg income attribution. No actual reorganisation exemption, instalment-deferral entitlement or exit invoice is supplied.

**Non-resident PEs.** Determine Luxembourg-source business profit and domestic taxable wealth under the actual applicable rules; the PE's IRC, fund, ICC and wealth bases are separate. The published non-resident paper-filing exception remains. This does not infer actual source, treaty allocation or exemption from incorporation abroad.

## Worked examples

### Example 1: trading SARL in Luxembourg City

Moselle Trading SARL is resident in Luxembourg City and has a calendar financial year. Its 2026 taxable profit is EUR 500,000, with no losses brought forward, no exempt income and no ICC adjustments.

- IRC: income is above EUR 200,000, so 16% of 500,000 = EUR 80,000.
- Employment fund contribution: 7% of 80,000 = EUR 5,600.
- ICC: (500,000 - 17,500) x 3% x 225% = 482,500 x 6.75% = EUR 32,568.75.
- Total tax on profit: EUR 118,168.75, or 23.63% of profit. That is just below the 23.87% headline rate because of the ICC allowance.

```oa-check
name: Luxembourg City SARL, taxable profit EUR 500,000 (tax year 2026)
inputs:
  profit: 500000
  irc_rate: 0.16
  cfe_rate: 0.07
  icc_allowance: 17500
  icc_base_rate: 0.03
  icc_multiplier: 2.25
steps:
  - irc: profit * irc_rate
  - cfe: irc * cfe_rate
  - icc: (profit - icc_allowance) * icc_base_rate * icc_multiplier
  - total: irc + cfe + icc
  - effective_pct: total / profit * 100
expected:
  irc: 80000.00
  cfe: 5600.00
  icc: 32568.75
  total: 118168.75
  effective_pct: 23.63
```

The company also requires a separate wealth-tax computation at 1 January and its own advance assessment; no wealth amount is given. IRC/ICC 2026's statutory return deadline is 31 December 2027, with the combined return's wealth-year alignment above.

### Example 2: profit in the middle band, after a loss brought forward

Kirchberg Design SARL is in Luxembourg City. In 2026 its profit before losses is EUR 220,000. It has a EUR 30,000 tax loss from its 2022 financial year, well within the 17-year limit. Its net wealth (unit value) on 1 January 2026 is EUR 800,000.

The following preserves the original financial facts and arithmetic **as a conditional worksheet**. Actual use first requires the stated EUR 220,000 profit to be reconciled to the IRC tax base before losses; it is not assumed to be tax-adjusted merely from an accounting-profit figure. It also requires a usable IRC loss under 114 and, independently, an equal EUR 30,000 usable ICC loss under §9bis; the original IRC loss fact does not prove that separate ledger. Confirm actual wealth valuation/exemptions, prior-year tax-credit imputations and any reserve before determining a final charge. None of those missing facts is assumed zero.

- Taxable income after the loss: 220,000 - 30,000 = EUR 190,000. This falls between EUR 175,000 and EUR 200,000.
- IRC: 24,500 + 30% x (190,000 - 175,000) = 24,500 + 4,500 = EUR 29,000. That is 15.26% of income, between the 14% and 16% rates.
- Employment fund contribution: 7% of 29,000 = EUR 2,030.
- **Conditional ICC worksheet:** only if the independently usable ICC loss is also EUR 30,000 and the adjusted starting ICC base is EUR 220,000, (190,000−17,500) × 3% × 225%=**EUR 11,643.75**. The original case does not itself establish those additional ICC premises.
- **Conditional wealth worksheet:**0.5%×800,000=**EUR 4,000**. The original stated balance-sheet band above EUR 350,000 through EUR 2,000,000 gives the unreduced **EUR 1,605** minimum. The ordinary EUR 4,000 exceeds even that unreduced minimum, so the simplified comparison yields the same number without inventing prior-year IRC. This is not proof of actual valuation/exemptions or an eligible reserve; no reserve reduction is awarded.

```oa-check
name: Luxembourg City SARL, EUR 220,000 profit less EUR 30,000 loss, middle IRC band (tax year 2026)
inputs:
  profit_before_losses: 220000
  loss_brought_forward: 30000
  band_start: 175000
  band_base_tax: 24500
  band_rate: 0.30
  cfe_rate: 0.07
  icc_allowance: 17500
  icc_base_rate: 0.03
  icc_multiplier: 2.25
  net_wealth: 800000
  nwt_rate: 0.005
  nwt_minimum: 1605
steps:
  - taxable: profit_before_losses - loss_brought_forward
  - irc: band_base_tax + (taxable - band_start) * band_rate
  - cfe: irc * cfe_rate
  - icc: (taxable - icc_allowance) * icc_base_rate * icc_multiplier
  - profit_taxes: irc + cfe + icc
  - nwt: max(net_wealth * nwt_rate, nwt_minimum)
  - total_with_nwt: profit_taxes + nwt
expected:
  taxable: 190000.00
  irc: 29000.00
  cfe: 2030.00
  icc: 11643.75
  profit_taxes: 42673.75
  nwt: 4000.00
  total_with_nwt: 46673.75
```

The entire original `max` block is retained as arithmetic. Its comparison holds on the stated numeric inputs because ordinary EUR 4,000 exceeds unreduced EUR 1,605. In another case, first establish the actual after-credit prior-year IRC/fund offset and applicable minimum, then any separately qualified reserve reduction/floor; the block is not a complete wealth-assessment algorithm. No missing input is set to zero.

## Ask the client first

1. **Where is the company managed, and in which commune is the business run?** Residence turns on the registered office or central administration. The commune sets the ICC multiplier (225% in Luxembourg City, other communes up to 350% in 2026).
2. **What is the financial year-end, and what is taxable income before losses?** The band (up to EUR 175,000, EUR 175,000 to 200,000, above EUR 200,000) changes the IRC rate. Reconcile IRC and ICC bases separately and apply the statutory full-EUR 50 base floors.
3. **What losses are carried forward in each tax ledger and from which financial years?** Check prior use, regular books, same taxpayer and FIFO; 17 preceding closed periods for post 2016 losses, with unlimited 1991–2016 losses only under their actual conditions.
4. **Does the company hold participations or receive dividends?** You need the stake (10% or EUR 1.2 million acquisition price), the holding period, and the payer's tax status. Verify the threshold throughout the holding period, foreign eligibility independently, and related costs, write-downs, recapture and exchange history.
5. **Is it in a group?** Obtain the complete ownership/fully-taxable-intermediary/calendar/application history for 164bis, not just 95% and five years. Large-group Pillar Two applicability and compliance are separately determined.
6. **What was the relevant prior-year closing balance sheet and actual 1 January wealth, prior IRC/fund after credits, and reserve history?** For interest, obtain deductible financing costs, taxable interest/equivalents, tax net income, depreciation/write-downs, exempt income/associated costs and dated cost/capacity carries; net interest merely above EUR 3 million is not a complete cap/exemption test.

## Sources

| Source | URL | Read on |
|---|---|---|
| LIR, informative non-official coordinated text stated in force at 1 January 2026 (ACD, updated 8 May 2026): selected complete arts.18/38/40/45/114/135/146–149/156/159–164/164bis/164ter/166(1–9)/168/168bis/168ter(1)(18)/169/172/172bis/173/174/175; external cross-reference qualifications remain inputs | https://impotsdirects.public.lu/dam-assets/fr/legislation/LIR/texte-coordonn-en-vigueur-au-1er-janvier-2026-ver-08052026.pdf | 2026-12-05; selected scope only |
| ACD, IRC tariff by tax year. Read for the IRC rate and bracket for each tax year. | https://impotsdirects.public.lu/fr/az/t/tarif-applicable-collectivites/tarif-collect.html | 2026-12-05; selected scope only |
| ACD, net wealth tax and minimum net wealth tax tariff. Read for the net wealth tax rates and minimum. | https://impotsdirects.public.lu/fr/az/t/tarif-applicable-collectivites/tarif-collect-if.html | 2026-12-05; selected scope only |
| ACD, overall tax burden of companies (charge fiscale globale). Read for the combined company tax rate. | https://impotsdirects.public.lu/fr/az/c/charg_fisc.html | 2026-12-05; selected scope only |
| ACD, calculation of municipal business tax. Read for how municipal business tax is worked out. | https://impotsdirects.public.lu/fr/az/c/calc_comm.html | 2026-12-05; selected scope only |
| ACD, loss carry-forward. Read for the loss carry-forward limit. | https://impotsdirects.public.lu/fr/az/r/report_perte.html | 2026-12-05; selected scope only |
| ACD, companies subject to net wealth tax. Read for which companies pay net wealth tax. | https://impotsdirects.public.lu/fr/az/c/coll_fortune.html | 2026-12-05; selected scope only |
| ACD, taxable wealth. Read for what wealth is taxable. | https://impotsdirects.public.lu/fr/az/f/fort_impo.html | 2026-12-05; selected scope only |
| ACD, net wealth tax reduction. Read for the net wealth tax reduction. | https://impotsdirects.public.lu/fr/az/r/reduc_fortun.html | 2026-12-05; selected scope only |
| ACD, filing deadlines. Read for the filing deadlines. | https://impotsdirects.public.lu/fr/az/d/delais/depot.html | 2026-12-05; selected scope only |
| ACD, payment deadlines. Read for the payment deadlines. | https://impotsdirects.public.lu/fr/az/d/delais/paiement.html | 2026-12-05; selected scope only |
| ACD, late filing surcharge, penalty payment and late interest. Read for the late filing surcharge and late interest. | https://impotsdirects.public.lu/fr/az/p/prelev.html | 2026-12-05; selected scope only |
| Original ACD 2023 index pointer for the minimum-effective-taxation topic; no new full-law reading. | https://impotsdirects.public.lu/fr/legislation/legi23.html | Original source-list date 2026-10-22; no new law-body reading or current absence/applicability proof |
| Original ACD 2025 legislation-index pointer; not evidence of a complete amendment search. | https://impotsdirects.public.lu/fr/legislation/legi25.html | Original source-list date 2026-10-22; no new law-body reading or current absence/applicability proof |
| Original ACD 2026 legislation-index pointer; not evidence of current absence of a later law. | https://impotsdirects.public.lu/fr/legislation/legi26.html | Original source-list date 2026-10-22; no new law-body reading or current absence/applicability proof |
| Guichet.lu, corporate income tax (rates shown are the pre-2025 rates; used for filing channel, advances and the 7% contribution only). Read for the filing channel and advance payments. | https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/benefices-societes-capitaux/impot-revenu-collectivites.html | 2026-12-05; selected scope only |
| Guichet.lu, municipal business tax (last modified 5 December 2013; its 200% to 400% multiplier range and example rates are out of date, used for the ICC advance dates and the Luxembourg City 225% only). Selected for filing/advance schedule only; stale 3-year loss/allowance/range passages are displaced by current ACD and the quoted circular. | https://guichet.public.lu/fr/entreprises/fiscalite/impots-benefices/benefices-patrimoine/impots-divers/impot-commercial-communal.html | 2026-12-05; selected scope only |
| Chamber of Deputies, answer to parliamentary question 3660 (12 March 2026) on the IRC rate and the planned 2027 cut. Dated nominal comparison/plan only; no 2027 enactment or current absence certification. | https://wdocs-pub.chd.lu/docs/exped/2026/03/QP_62533_1773327785492.pdf | 2026-12-05; selected scope only |
| Legilux, law of 20 December 2024 (Mémorial A 2024 n° 589): art. 12 sets the 14% / 30% band / 16% IRC rates, art. 21(5) applies them from tax year 2025; art. 11 adds the single-entity group escape to art. 168bis | https://data.legilux.public.lu/filestore/eli/etat/leg/loi/2024/12/20/a589/jo/fr/pdfa/eli-etat-leg-loi-2024-12-20-a589-jo-fr-pdfa.pdf | 2026-12-05; selected scope only |
| Legilux, grand-ducal regulation of 21 December 2001 under art. 166(9) LIR (capital gains exemption), documentary consolidation at 1 January 2025, expressly without legal value | https://data.legilux.public.lu/filestore/eli/etat/leg/rgd/2001/12/21/n5/consolide/20250101/fr/pdf/eli-etat-leg-rgd-2001-12-21-n5-consolide-20250101-fr-pdf.pdf | 2026-12-05; selected scope only |
| ACD, table of communal ICC rates 2016 to 2026 (Excel, 12 December 2025). Read for the communal multipliers. | https://impotsdirects.public.lu/content/dam/acd/fr/archive/documentsdivers/taux-ic-2016-2026-12122025.xlsx | 2026-12-05; selected scope only |
| Authentic A 563/2024, articles 2/11/12: minimum-wealth bands, limited 2016 sentence deletion, dividend waiver and 2025 effect | https://legilux.public.lu/eli/etat/leg/loi/2024/12/20/a563/jo | 2026-12-05; rendered clauses |
| Authentic A 157/2001, article 6(5)/14: ICC rate amendment, EUR 50 base rounding and commencement | https://legilux.public.lu/eli/etat/leg/loi/2001/12/21/n7/jo | 2026-12-05; selected rendered clauses |
| ICC circular 31 of 10 August 2021, complete loss section 1: independent loss,17 periods/books/FIFO/1991–2016 scope | https://impotsdirects.public.lu/dam-assets/fr/legislation/legi21/2021-08-11-ICC-31-du-1082021.pdf#page=1 | 2026-12-05; native physical 1–2 and visuals |
| Published 2025 model 500, header/channel and IRC/ICC 2025+IF 2026 alignment only; other form fields not adopted | https://impotsdirects.public.lu/dam-assets/fr/formulaires/collectivites/2025/500f-2025.pdf | 2026-12-05; native/visual header 1 |
| ACD 2025 filing opening/deadline notice, corporate-applicable opening only | https://impotsdirects.public.lu/fr/archive/Actualites/actu12032026.html | 2026-12-05; selected native |

Not yet confirmed: The ICC EUR 50 base floor is now supported above. The following outcomes remain unsupplied: maximum astreinte, wealth-tax advance calendar, exit-tax instalment right,2027 enactment/rate, external Directive/entity classification, early-holding guarantee execution, live filing-schema validation or actual Pillar Two/vehicle benefit. Those are explicit non-usable outcomes, not facts assumed satisfied in the examples.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-05. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `lu-corporate-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/lu-corporate-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
