---
name: fr-crypto-tax
description: "French cryptocurrency and digital asset taxation for individuals. Trigger on phrases like \"crypto France impôt\", \"fiscalité crypto\", \"bitcoin impôt France\", \"ethereum déclaration France\", \"plus-value crypto\", \"PAMC crypto\", \"prix d'acquisition moyen pondéré\", \"formulaire 2086\", \"déclaration 2086\", \"cession crypto-actifs\", \"staking impôt France\", \"mining fiscalité\", \"airdrop fiscalité\", \"exonération 305 euros\", \"crypto flat tax France\", \"échange crypto-to-crypto\", \"stablecoin fiscalité\", \"Koinly France\", \"Waltio\", \"déclaration crypto France\", \"BNC staking\". Covers the PAMC method, the EUR 305 exemption threshold, PFU 31.4%, barème option, form 2086, staking/mining/airdrops, and documentation obligations."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/fr-crypto-tax"
  jurisdiction: "FR"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# Crypto-asset tax in France (actifs numériques)

How France taxes an individual on digital assets: the flat tax on occasional disposals, the option for the progressive scale, the exemption for small yearly proceeds, what counts as a disposal, the habitual and professional cases, mining and staking, foreign account declarations, and the gain formula. Figures are for tax year 2026, meaning disposals made in 2025 and declared in 2026, and disposals made in 2026. The selected evidence below preserves the actual 29 and 31 October readings. The tax administration's page, modified 17 July 2026, was checked again on 30 November for the private-disposal rate/category and the limited mining/staking classification it actually states. The micro-BNC allowance is not an automatic entitlement for every receipt. BOI-RPPM-PVBMC-30-10 and -30-20 are in force since 2 September 2019. BOI-RPPM-PVBMC-30-30, in force since 23 April 2024, still prints an older combined rate because it was not rewritten for the 2026 social levy rise, so every rate here comes from impots.gouv.fr.

> Based on work by Romain Simon (@romainsimon), licensed under MIT. Adapted for the OpenAccountants format.

## Scope

Three regimes. The first question in any crypto engagement is which the client is in.

- **Occasional disposals in private wealth management: CGI, art. 150 VH bis.** The regime the rest of this Guide describes. It covers individuals tax-resident in France within CGI, art. 4 B, managing their private wealth, directly or through an interposed person. Disposals of every member of the foyer fiscal are added together. See https://bofip.impots.gouv.fr/bofip/11967-PGP.html
- **Habitual buying for resale: BIC.** Gains from "l'exercice habituel d'une activité d'achat en vue de la revente d'actifs numériques" stay in industrial and commercial profits. The administration ties this to a commercial activity within Code de commerce, art. L. 110-1.
- **Professional-like conditions: BNC, not BIC.** Since 1 January 2023 a third case sits between the two: buying, selling or exchanging digital assets "dans des conditions analogues à celles qui caractérisent une activité professionnelle", without it being the client's profession, is taxed as non-commercial profits. The case named is investors making "des opérations nombreuses et sophistiquées" all year with professional traders' tools. They pay the progressive scale plus social levies, with either the micro-BNC allowance in Section 8 or actual expenses under the déclaration contrôlée. Source: the page linked in Section 8.
- **Partnerships.** A société within CGI, art. 8, art. 8 bis or art. 8 ter, seated in France with a non-professional activity such as holding a portfolio, is an interposed person and each partner is taxed on their share. One with an industrial, commercial, artisanal, agricultural or non-commercial object falls under the professional gains regime instead, whether its disposals are habitual or occasional.

**What the official pages do NOT print.** No page read here gives a transaction count, a frequency or a share of household income that turns an occasional investor into a habitual or professional one. The only wording given is the "opérations nombreuses et sophistiquées" test above. Treat any rule of thumb as untested.

## Ask the client first

- How do you actually trade: bots, arbitrage, professional traders' tools, and how often? This decides between CGI art. 150 VH bis, BIC and BNC, and changes the rate, the forms and the social charges.
- Did anyone else in your household sell, spend or exchange digital assets this year? The exemption and the portfolio value cover the whole foyer fiscal.
- Did you pay for anything with crypto, swap crypto for a physical item, or take cash on top of a swap? Each is a taxable disposal clients rarely report.
- Do you have every platform and wallet export back to your first purchase, including swaps you never cashed out? Without them the acquisition price cannot be built.
- Do you hold an account with a platform established outside France, including one opened and closed this year? A separate declaration, with its own fines.
- Did you receive coins from mining, staking, a gift or an inheritance? Identify the activity, terms, availability date and supported euro valuation. The agency classifies mining/staking profits as BNC; the precise timing and later-sale basis are held in Section 8. A gift or inheritance has the separate Section 4 acquisition-value rule.

## The method, step by step

1. **Place the client in one of the three regimes in Scope.** Habitual buying for resale as a commercial activity within Code de commerce, art. L. 110-1 is BIC. Conditions analogous to a professional activity are BNC. Everything else in private wealth management is CGI, art. 150 VH bis, at https://bofip.impots.gouv.fr/bofip/11967-PGP.html If BIC or BNC, stop: Sections 4 to 7 do not apply.
2. **List every operation of the year for the whole foyer fiscal and mark each taxable or not,** using Section 3. Sales for money, payments for goods or services and exchanges with a soulte are taxable. Exchanges between digital assets without a soulte are not, and are not declared. Then add up the statutory III-A disposal prices with the evidenced-fee/soulte treatment and express contrary agency wording in Section 6, and test the exemption in Section 6: at or under the limit the year is exempt and only the prices are filed; over it, every taxable disposal is taxed. Same page as step 1.
3. **Build the running portfolio record and compute each disposal with the formula in Section 4,** then add the year's gains and losses to one net figure. Use the supported 1 January 2019 opening record in Section 4 for older holdings; for a portfolio first acquired after 2018 start with its first acquisition. Apply subsequent additions, less fractions of initial capital already used and soultes received. The portfolio value is taken at each taxable disposal across every platform and wallet of the foyer fiscal. See https://bofip.impots.gouv.fr/bofip/11968-PGP.html
4. **Choose the rate.** The ordinary flat rate and personal-affiliation conditions in Section 5 apply. Model the progressive scale on the client's numbers. For the published 2026 filing route, the election uses box 3CN on the déclaration n° 2042-C before the deadline; final 2027 form instructions remain held in Section 9. It is irrevocable afterwards and separate from the option for investment income. The box is on https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-plus-ou-moins-values-sur-cessions-dactifs-numeriques and the conditions are on https://bofip.impots.gouv.fr/bofip/11969-PGP.html
5. **Use the dated filing route in Section 9.** The published 2026 route uses annexe n° 2086, one line per taxable disposal, total carried to box 3AN or 3BN of the déclaration n° 2042-C; do not treat that as confirmation of final 2027 forms. See https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-plus-ou-moins-values-sur-cessions-dactifs-numeriques
6. **Declare the foreign accounts, portfolios and assets within the applicable dated scope** in Section 9. For the historical account filing route use imprimé n° 3916-3916 bis or the online annex; check the reserved 2027 procedure before extending that route to the enlarged population. Fines and their statutory unit are in Section 9.

## France: Crypto-Asset Taxation (Particuliers) v2.1

## Section 1: Quick Reference

| Field | Detail |
| --- | --- |
| Country | France |
| Tax | Income tax plus social levies on gains from disposing of digital assets |
| Currency | EUR. Preserve the original currency, dates, rate evidence and euro working. A final FX conversion method is non-usable here until the applicable valuation/conversion rule is established. Check this point with one of our partner accountants. |
| Tax year | Calendar year, over the whole foyer fiscal |
| Primary legislation | CGI, art. 150 VH bis. Rate and scale option in CGI, art. 200 C. Foreign accounts in CGI, art. 1649 bis C |
| What a digital asset is | For 2025 disposals: the historical CoMoFi art. L. 54-10-1 definition. The quoted current MiCA wording is in force from 1 July 2026; do not silently apply that terminology to the whole year. The separate art. 150 VH ter rule applies to disposals from 1 January 2026. An unresolved asset classification for a January–June 2026 transaction is non-usable here until its operative version is established. Check this point with one of our partner accountants. |
| Key forms | Published 2026 filing references: annexe n° 2086, déclaration n° 2042-C (3AN, 3BN, 3CN), imprimé n° 3916-3916 bis. These references do not establish final 2027 forms for 2026 transactions; see Section 9 |
| Exemption and default rate | See the tables in Section 6 and Section 5 |
| Tax authority | Direction générale des Finances publiques |
| Verified by | Pending. A French expert-comptable or avocat fiscaliste must sign off |

## Section 3: Taxable Events (Fait Générateur)

The taxable event is a disposal for consideration. The doctrine lists four kinds: legal tender money, a good that is not a digital asset, a digital asset exchanged with a soulte, and a service.

| Operation | Taxable? | Notes |
| --- | --- | --- |
| Source | all figures below | https://bofip.impots.gouv.fr/bofip/11967-PGP.html |
| Buy digital assets with legal tender money | No | Acquisition only |
| Sell digital assets for legal tender money | Yes | "de monnaie ayant cours légal" |
| Pay for a service with digital assets | Yes | "d'un service" |
| Exchange digital assets for a good that is not a digital asset | Yes | "de l'échange d'un bien autre qu'un actif numérique" |
| Exchange digital assets for other digital assets, no soulte | No | Sursis d'imposition, CGI art. 150 VH bis, II-A. Intercalary: no taxable event, not declared |
| Exchange digital assets for other digital assets WITH a soulte | Yes | "l'échange avec soulte entre actifs numériques est une opération imposable" |
| Digital asset to stablecoin, no soulte | No, if both units qualify within the applicable dated definition | The unit must meet the Section 1 definition; the commercial label stablecoin does not replace that test |
| Stablecoin to legal tender money | Yes | A disposal for legal tender money |
| Mining, staking | Not this regime | See Section 8 |

- **Crypto-to-crypto is a deferral, not an exemption.** An exchange without soulte gets a sursis d'imposition: the gain is not cancelled, it is carried in the portfolio and taxed when the client sells for money, a good or a service. The reference is CGI, art. 150 VH bis, II-A, not the paragraph the earlier version cited.
- **A soulte breaks the deferral.** A cash balancing payment received or paid makes the exchange taxable. A soulte received is added to the disposal price, one paid is deducted.
- **Fees paid in crypto.** Paying a platform or miner fee in digital assets is consideration for a service, so a taxable operation. As a simplification the disposal and its fees count as one operation with one gain; on a sursis exchange the fees get the same sursis.

## Section 4: PAMC Method (Prix d'Acquisition Moyen Pondéré en Continu)

### Official formula

CGI, art. 150 VH bis, III sets the gross gain as the disposal price less the product of the total acquisition price of the whole portfolio by the ratio of the disposal price to the total value of that portfolio. The doctrine prints it:

~~~
Plus ou moins-value brute = Prix de cession - [Prix total d'acquisition x Prix de cession / Valeur globale du portefeuille]
~~~

In English: gain = disposal price, less (total acquisition price x disposal price / portfolio value just before the disposal). See https://bofip.impots.gouv.fr/bofip/11968-PGP.html

### The three inputs

- **Disposal price.** The price received, plus a soulte received, less a soulte paid, then reduced on evidence by the seller's costs of that disposal. Those costs come off the first term only: not off the disposal price used inside the ratio.
- **Total acquisition price.** Everything paid or given for the portfolio, including consideration in kind and soultes paid. An asset received by inheritance or gift takes the value used for the droits de mutation à titre gratuit, or failing that its real value when it entered the client's estate. Where the client cannot produce the supporting documents for a price or value of acquisition, those assets are deemed acquired for a nil value. The total is then reduced by the fractions of initial capital contained in the price or value of each earlier disposal, whether for consideration or by gift, leaving out exchanges that got the sursis, and by soultes received on earlier exchanges. That stops one cost being counted twice. For holdings predating 2019, first establish the separate opening record below; do not include every historical acquisition indiscriminately.

**Opening on 1 January 2019.** BOI-RPPM-PVBMC-30-20, I-B-4, includes only acquisition prices of assets still held on that date. Exclude the cost of assets disposed of before 2019, whether the old disposal was taxed, exempt or wrongly undeclared. For a crypto-to-crypto exchange before 2019, even without soulte, the opening acquisition price of the assets received and still held is the value of the asset surrendered at that historical exchange; exclude the surrendered asset's earlier acquisition cost. Then apply the subsequent pooled additions, capital-fraction reductions and soultes above. For example, an asset bought for EUR 1,000 and exchanged in 2018 when the surrendered asset was worth EUR 3,000 gives EUR 3,000 opening cost for the received holding still held on 1 January 2019. With no other holdings, additions or costs, its later full sale for EUR 5,000 gives EUR 2,000 gain, not EUR 4,000. Keep the original acquisition, exchange-date valuation and opening-holding evidence. Source: https://bofip.impots.gouv.fr/bofip/11968-PGP.html
- **Portfolio value.** Every digital asset held by the foyer fiscal before the disposal, valued at that moment, whatever the storage: exchange platforms including foreign ones, personal servers, offline devices. Re-measured at every taxable disposal.

### A worked example from the doctrine

| What | Value | Note |
| --- | --- | --- |
| Source | all figures below | https://bofip.impots.gouv.fr/bofip/11968-PGP.html |
| January: acquisition price, the client held nothing before | EUR 1,000 | "acquiert pour 1 000 € d'actifs numériques" https://bofip.impots.gouv.fr/bofip/11968-PGP.html |
| March: portfolio value before the disposal | EUR 1,200 | "la valeur globale de son portefeuille est de 1 200 €" https://bofip.impots.gouv.fr/bofip/11968-PGP.html |
| March: disposal price | EUR 450 | "Il réalise alors une cession pour un prix de 450 €" https://bofip.impots.gouv.fr/bofip/11968-PGP.html |
| March: fraction of the acquisition price used against this disposal | EUR 375 | The doctrine works 1000 x 450 / 1200 https://bofip.impots.gouv.fr/bofip/11968-PGP.html |
| March: the gain | EUR 75 | 450 less 375 https://bofip.impots.gouv.fr/bofip/11968-PGP.html |

At the next disposal the acquisition price is reduced by the fraction already used, so that figure is carried forward for the life of the portfolio.

### Practical consequences

- Each disposal draws on the whole portfolio, not on a chosen lot. It is not FIFO and it is not LIFO.
- It needs the complete history from the first acquisition for a post-2018 starting portfolio, or the supported 1 January 2019 opening record above and subsequent history for older holdings, and a portfolio valuation at every taxable disposal. Untaxed crypto-to-crypto exchanges still have to be traced, because they move both.

### Recommended tools

Koinly, CoinTracking, Waltio and Cryptio are commercial products, not official ones, and no page read here endorses any of them. If one is used, check it applies the formula above, including the reduction for fractions of initial capital, and keep its working.

## Section 5: Tax Rates

### Default: the prélèvement forfaitaire unique

| Component | Rate | Note |
| --- | --- | --- |
| Source | all figures below | https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-plus-ou-moins-values-sur-cessions-dactifs-numeriques |
| Total flat rate on an occasional disposal | 31.4% | "prélèvement forfaitaire unique (PFU) de 31,4 %" https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-plus-ou-moins-values-sur-cessions-dactifs-numeriques |
| Income tax part | 12.8% | "12,8 % d'impôt" https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-plus-ou-moins-values-sur-cessions-dactifs-numeriques |
| Social levies part | 18.6% | "18,6 % de prélèvements sociaux" https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-plus-ou-moins-values-sur-cessions-dactifs-numeriques |

The total rate above is the ordinary private-disposal rate the administration itself prints, whatever the number of transactions. It is charged on the net gain for the year after eligible same-year losses (Section 7), subject to the individual's social-affiliation and exemption conditions. It is not a professional BIC/BNC contribution rate. BOI-RPPM-PVBMC-30-30's older combined figure is not substituted for this current rate.

**Which income years the rate above covers.** An occasional crypto gain bears the social levies on revenus du patrimoine, not those on produits de placement. The rise in the contribution sociale généralisée brought in by the social security financing law for 2026 applies to revenus du patrimoine from the income of 2025 declared in 2026, and only from 1 January 2026 to produits de placement such as dividends and interest. So the total above is the rate for a disposal made in 2025 and declared in 2026, and for a disposal made in 2026. A lower social levy figure quoted for investment income of 2025 belongs to produits de placement and must not be carried across to a crypto gain. The category dependency is CSS art. L136-6, I(e): income-taxable capital gains/profits enter revenus du patrimoine, excluding income already charged under the listed activity/placement provisions. The completed French capital/social proof supplies that clause, L136-8 I(2)'s rate and loi n° 2025-1403 art. 12 II's actual commencement. See https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051218166/2026-05-15 and https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000053265270/2026-10-29.

**Personal affiliation exception.** French tax residence alone does not establish every social levy. The completed French proof distinguishes persons covered by the EEA/Swiss coordination rules and outside the French compulsory scheme; the competent guidance states that qualifying foreign-affiliated residents escape CSG/CRDS while solidarity remains due. This Guide does not determine an individual's coordination entitlement from a country label. A final personal levy rate in such a case is non-usable until affiliation, applicable legislation and the income category are established. Check this point with one of our partner accountants.

### Option barème (since revenus 2023)

- **How it is made.** Tick box 3CN. The option must be made expressly on the déclaration d'ensemble des revenus (déclaration n° 2042-C), at the latest before the filing deadline. Made late it does not exist and the flat income tax rate applies. It may still be changed before that deadline. The box is on https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-plus-ou-moins-values-sur-cessions-dactifs-numeriques and the conditions are on https://bofip.impots.gouv.fr/bofip/11969-PGP.html
- **What it covers.** It is global for all gains of the same year within the flat rate of the first paragraph of CGI, art. 200 C, and irrevocable once the deadline passes. It is NOT the option for investment income: "Cette option est définitive et indépendante de celle qui concerne les revenus de capitaux mobiliers". The earlier version of this Guide said it was shared with dividends and interest. That is wrong.
- **Effect.** The gains join the net global income taxed on the progressive scale. No page read here prints a marginal rate below which the option always wins, so model it on the client's figures. Basis: loi n° 2021-1900, art. 79.

## Section 6: EUR 305 Exemption Threshold

| Annual total of disposal prices | Treatment | Note |
| --- | --- | --- |
| Source | all figures below | https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-plus-ou-moins-values-sur-cessions-dactifs-numeriques |
| Not more than EUR 305 | Exempt for the year | "n'excède pas 305 € au cours de l'année d'imposition" |
| More than EUR 305 | Every taxable disposal of the year is taxed, the small ones included | See the cliff example below |

- **Measured on statutory disposal prices, not on the gain.** CGI art. 150 VH bis, II-B, expressly uses the prices defined in III-A: actual consideration, including a soulte received or less one paid, reduced by evidenced seller disposal fees. The official agency page also says "montant annuel brut des cessions". This worksheet follows the statute's express III-A incorporation for the threshold, while retaining that contrary administrative gross wording. It does not reduce the price by acquisition cost. The gross disposal price remains the numerator of the portfolio quotient under the separate BOFiP fee rule in Section 4. Thus EUR 310 consideration less EUR 10 evidenced seller fees gives EUR 300 for this threshold interpretation, while the quotient numerator remains EUR 310. Without fees, EUR 305 is within the exemption and EUR 306 is over it. This is a source-combined statutory interpretation, not a printed agency example resolving its gross wording.
- **A yearly cliff, not an allowance.** Pass it by one euro and the whole year's gain is taxed, not the excess only.
- **Measured per foyer fiscal**, adding disposals made directly and through an interposed person, counting every consideration: money, a good, a service. For a disposal through an interposed person, count the client's share of the disposal price. Crypto-to-crypto exchanges without soulte are left out.
- **Exempt does not mean nothing to file.** Each disposal price still goes on the annexe. Only the gain calculation is dropped.

**The cliff, as the doctrine's own examples show it**

| Case | Value | Note |
| --- | --- | --- |
| Source | all figures below | https://bofip.impots.gouv.fr/bofip/11967-PGP.html |
| Three disposals, each of | EUR 100 | "un montant de 100 € chacune" https://bofip.impots.gouv.fr/bofip/11967-PGP.html |
| Those three added up, under the limit, so exempt | EUR 300 | "est de 300 € (3 x 100 €)" https://bofip.impots.gouv.fr/bofip/11967-PGP.html |
| Their gain, not taxed | EUR 90 | "s'élève à 90 €. Ainsi, le contribuable est exonéré" https://bofip.impots.gouv.fr/bofip/11967-PGP.html |
| Four disposals of the same size, added up, over the limit | EUR 400 | "est de 400 € (4 x 100 €)" https://bofip.impots.gouv.fr/bofip/11967-PGP.html |
| Their gain, taxed in full | EUR 120 | "s'élève à 120 €. Ainsi, le contribuable est imposé" https://bofip.impots.gouv.fr/bofip/11967-PGP.html |

## Section 7: Loss Offsetting

- **Within the year, yes.** Losses on taxable disposals of digital assets are set against gains on such disposals in the same year. The net figure is taxed.
- **Against other assets, no.** A crypto loss "n'est pas imputable sur les plus-values de cession d'autres biens", securities included.
- **Carry forward, no.** A net loss for the year is lost: "elle ne se reporte pas sur les années suivantes". Source: the page linked in the rate table in Section 5.
- **Losses before 2019 are dead.** Losses on disposals before 1 January 2019 cannot be set against any later gain. See https://bofip.impots.gouv.fr/bofip/11968-PGP.html

## Section 8: Staking, Mining, Airdrops

The agency classifies profits from mining and staking activities as non-commercial profits (BNC). That classification does not supply every protocol's recognition date, receipt valuation or later-sale basis, and does not make the private-disposal flat rate a professional contribution rate.

| Activity | Category | Note |
| --- | --- | --- |
| Source | all figures below | https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-plus-ou-moins-values-sur-cessions-dactifs-numeriques |
| Mining (minage) | BNC | "Les bénéfices issus des activités de minage ou de staking sont imposés dans la catégorie des bénéfices non commerciaux (BNC)" |
| Staking | BNC | Same sentence |
| Micro-BNC allowance, printed for the professional-conditions case in Scope | 34% | "un abattement de 34 % (régime micro‑BNC)" |
| Actual expenses instead, same case | Déclaration contrôlée | "soit la déduction des frais réels" |
| Habitual buying to resell, as a commercial activity | BIC | Scope |
| Professional-like conditions | BNC | Scope |

- **Why BNC and not BIC for mining.** The doctrine applies the non-commercial category, by exception, where the gains are not a capital return on an investment but the consideration for taking part in the creation or operation of the virtual unit-of-account system. See https://bofip.impots.gouv.fr/bofip/11967-PGP.html The earlier version of this Guide put mining in BIC. That is wrong.
- **Recognition and later disposal.** Ordinary BNC receipts use amounts actually received unless the CGI art. 93 A election applies; remuneration in kind for professional acts is also relevant (https://bofip.impots.gouv.fr/bofip/4650-PGP.html). Record the receipt/availability facts and euro valuation evidence. The agency's category sentence does not establish a universal recognition date or valuation method for each staking/mining arrangement. Nor does it automatically award a receipt-value private-portfolio basis on later sale: professional/private asset allocation and the applicable later-disposal regime must first be established. Those final receipt valuations, timing and basis-transition outcomes are non-usable here. Check this point with one of our partner accountants.
- **Airdrops and other unestablished rewards.** No completed operative proof here settles the receipt, valuation and disposal treatment of every airdrop, hard fork, lending or liquidity-pool reward. Those outcomes are non-usable here. Check this point with one of our partner accountants.

**Where the allowance above comes from.** The page prints it for the professional-conditions case, in the sentence before the one that puts mining and staking in non-commercial profits. It does not say in terms that a miner or a staker takes the same allowance. The printed 34% and turnover ceiling do not by themselves prove an individual miner's or staker's eligibility, every exclusion, minimum deduction or professional social regime. An automatic 34% deduction or final micro-BNC liability for those receipts is non-usable here. Check this point with one of our partner accountants.

**The micro-BNC regime has a ceiling**

| Item | Value | Note |
| --- | --- | --- |
| Source | all figures below | https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |
| Receipts ceiling for the micro-BNC regime, income received in 2026, tested on 2025 or on 2024, so the regime is lost only where both years are over | EUR 83,600 | "Activité libérale (BNC) … n’a pas dépassé 83 600 €" https://entreprendre.service-public.gouv.fr/vosdroits/F23267 |

## Section 9: Form 2086 (Mandatory Disclosure)

**Dated forms.** The published filing references below describe the 2026 return route used for 2025 income. The underlying annual annex obligation remains in the quoted statute. Final 2027 forms, boxes, deadlines and implementation for 2026 transactions, including the enlarged foreign-asset population,are non-usable filing instructions here until actually published and established. Check this point with one of our partner accountants.

- **What goes where.** Online, fill annexe n° 2086 at step 3 under "Déclarations annexes"; the total carries itself into box 3AN for a gain or 3BN for a loss. On paper, enter it in box 3AN of the déclaration n° 2042-C, or 3BN for a loss, and attach the annexe. See https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-plus-ou-moins-values-sur-cessions-dactifs-numeriques
- **One line per taxable disposal.** Each line carries the disposal price with any costs and any soulte received or paid, the acquisition price split into acquisition prices and fractions of initial capital, soultes received on earlier exchanges, the portfolio value at the moment of the disposal, and that disposal's gain or loss. The annexe then shows the year's gains and losses added together. Basis: CGI, ann. III, art. 41 duovicies J. See https://bofip.impots.gouv.fr/bofip/11969-PGP.html
- **Exempt year, reduced filing.** Where Section 6 exempts the year, only the price of each disposal, with its costs and any soulte, goes on the annexe. Sursis exchanges are not declared at all. Through a partnership, the interposed person files its own annexe plus the split between partners, and the individual reports only their share and that person's identity.
- **Foreign accounts and portfolios must be declared.** The 2025 version of CGI art. 1649 bis C already covers digital-asset portfolios opened, held, used or closed with an enterprise, legal person, institution or organisation established abroad. The current text from 1 July 2026 uses MiCA crypto-asset portfolios and also expressly covers unique/nonfungible crypto-assets held or used abroad. Do not reduce that statutory population to a platform-account label or apply it to every self-custody wallet without checking the statutory foreign-provider or asset limb. The administration’s 2026 filing instructions use the online procedure or imprimé n° 3916-3916 bis; the specific 2027 procedure for the enlarged population is not yet confirmed here.

**Current statutory fines and historical account wording**

The older BOFiP uses account wording for historical returns; the table below now uses the quoted current statutory unit. Current CGI art. 1736, X, from 1 July 2026, applies EUR 750 per undeclared portfolio or unique/nonfungible crypto-asset and EUR 125 per omission or inaccuracy, within EUR 10,000 per declaration. It doubles those two amounts to EUR 1,500 and EUR 250 if the specified foreign assets or portfolios exceed EUR 50,000 at any moment in the year. Use that current statutory unit, not a universal per-platform count; exact enlarged-population filing mechanics remain reserved.

| Case | Fine | Note |
| --- | --- | --- |
| Source | current statutory units and amounts below | https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054373979/2026-10-29 |
| Per undeclared portfolio or unique/nonfungible asset | EUR 750 | "750 € par portefeuille ou par crypto-actif unique et non fongible non déclarés" https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054373979/2026-10-29 |
| Per omission or inaccuracy | EUR 125 | "125 € par omission ou inexactitude" https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054373979/2026-10-29 |
| Cap per declaration | EUR 10,000 | "dans la limite de 10 000 € par déclaration" https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054373979/2026-10-29 |
| Specified foreign portfolios/assets worth more than this at any moment in the reporting year: the two amounts double | EUR 50,000 | "est supérieure à 50 000 € à un moment quelconque de l'année concernée" https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054373979/2026-10-29 |
| Then, per undeclared statutory unit | EUR 1,500 | "respectivement portés à 1 500 € et 250 €" https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054373979/2026-10-29 |
| Then, per omission or inaccuracy | EUR 250 | "respectivement portés à 1 500 € et 250 €" https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054373979/2026-10-29 |

The doubling test is market value at any moment in the year, not value at 31 December and not the gain.

## Section 10: Documentation Requirements

The client must be able to rebuild the whole portfolio history: the formula in Section 4 needs the acquisition price and the portfolio value at every taxable disposal. Keep:

- The complete transaction history from every platform and wallet, exported.
- Proof of the date and price of every acquisition, including gifts and inheritances and the value used for the droits de mutation à titre gratuit.
- Crypto-to-crypto exchanges, untaxed though they are, because they move the acquisition price and the portfolio value, and wallet-to-wallet transfers, showing a movement was not a disposal.
- A portfolio valuation at each taxable disposal, covering every holding of the foyer fiscal on every platform, server and offline device.
- Mining/staking receipt and availability dates, terms, valuations and currency evidence, without treating the documentation request as proof of the held recognition/basis outcome.

A final legal retention or destruction date is non-usable here until the applicable record-keeping and assessment rules are established. Preserve the evidence meanwhile. Check this point with one of our partner accountants.

## Section 11: Conservative Defaults

| Ambiguity | Default |
| --- | --- |
| Activity classification unclear | Establish the Scope facts before choosing the regime. Use CGI art. 150 VH bis only for qualifying private wealth management; do not presume that an unclear activity is occasional |
| Flat rate or scale unclear | The flat rate in Section 5: the scale option is irrevocable after the deadline |
| Stablecoin to stablecoin, no soulte | Apply the dated definition in Sections 1 and 3 to both assets or rights. Only an exchange between qualifying units without soulte gets the Section 3 sursis; a stablecoin label alone does not establish either unit's statutory scope |
| A fee paid in crypto | Treat the sale and its fees as one operation, as the doctrine allows |
| Whether a foreign account, portfolio or unique/nonfungible asset must be declared | Apply the actual dated Section 9 population: foreign-provider portfolios and, under the current text, unique/nonfungible crypto-assets held or used abroad. The current Section 9 fine is per undeclared portfolio or unique/nonfungible asset, not automatically per platform account. Establish those facts before deciding the obligation; the specific enlarged-population 2027 form procedure remains reserved |
| Acquisition price cannot be evidenced | Treat only the unsupported acquisition amounts as nil, retain the documented acquisition price of the household portfolio, and apply Section 4. The whole price before selling costs is gain only if the remaining total acquisition price is zero. Keep looking for the missing evidence |
| Airdrop received | Final receipt/valuation/disposal treatment is non-usable here. Check this point with one of our partner accountants. |

## Section 12: Key Legal References

| Rule | Reference |
| --- | --- |
| Occasional disposals by individuals; residence | CGI, art. 150 VH bis; CGI, art. 4 B |
| Sursis; exemption; gain formula; portfolio value | CGI, art. 150 VH bis, II-A; II-B; III; III-C |
| Flat income tax rate and the option for the scale | CGI, art. 200 C |
| What a digital asset is | Historical CoMoFi art. L. 54-10-1/L. 552-2 for 2025; current CGI art. 150 VH bis, I, MiCA scope for 2026; unique/nonfungible assets separately in art. 150 VH ter |
| Content of the annexe to the return | CGI, ann. III, art. 41 duovicies J and K |
| Foreign digital-asset accounts, and the fines | CGI, art. 1649 bis C and art. 1736, X |
| Commercial activity, for the BIC case | Code de commerce, art. L. 110-1 |
| Statutes: the regime, then the scale option | loi n° 2018-1317, art. 41; loi n° 2021-1900, art. 79 |
| Doctrine: scope, tax base, charge and filing | BOI-RPPM-PVBMC-30-10, -30-20, -30-30 |
| Social levies on revenus du patrimoine, and the rate rise | CSS, art. L136-8; loi n° 2025-1403, art. 12 |
| Mining/staking classification; ordinary BNC receipts | DGFiP private-disposal page; BOI-BNC-BASE-20-20. Protocol timing, valuation and later-sale transition held in Section 8 |

## Worked cases

### Worked examples that recompute

**Example 1: the existing doctrine portfolio example, at the default rate.** For a qualifying private disposal, acquisition cost EUR 1,000, portfolio value EUR 1,200 and gross proceeds EUR 450 with no fees give capital used EUR 375 and gain EUR 75. The annual proceeds exceed EUR 305. At the stated 31.4% default rate the derived tax is EUR 23.55, assuming no other disposals, losses or scale election. The gain inputs and formula are the existing BOFiP11968 example; the tax is a conditional computation at the ordinary current agency rate, not a determination of an individual's affiliation exemption.

```oa-check
name: FR crypto pooled gain, existing doctrine example
inputs:
  cost: 1000
  portfolio: 1200
  proceeds: 450
steps:
  - capital_used: cost * proceeds / portfolio
  - gain: proceeds - capital_used
  - remaining_cost: cost - capital_used
  - tax: gain * 0.314
expected:
  capital_used: 375
  gain: 75
  remaining_cost: 625
  tax: 23.55
```

**Example 2: the existing annual cliff examples.** Three EUR 100 disposals, gain EUR 90, produce EUR 300 proceeds and no tax. Four EUR 100 disposals, gain EUR 120, produce EUR 400 proceeds, so the whole EUR 120 gain is taxable. At 31.4% the derived tax is EUR 37.68, assuming the private regime, no other disposals or losses and no scale election. This is the existing BOFiP11967 three-versus-four-disposal example, not a EUR 305 allowance.

```oa-check
name: FR crypto annual proceeds cliff, existing doctrine cases
inputs:
  disposal_price: 100
  exempt_count: 3
  taxable_count: 4
  taxable_gain: 120
steps:
  - exempt_proceeds: disposal_price * exempt_count
  - taxable_proceeds: disposal_price * taxable_count
  - taxable_tax: taxable_gain * 0.314
expected:
  exempt_proceeds: 300
  taxable_proceeds: 400
  taxable_tax: 37.68
```

## When to refuse or refer

- The client is habitual or professional (BIC or BNC). This Guide covers the occasional regime only: profits, expenses, VAT and social contributions are all outside it.
- The acquisition history cannot be rebuilt. The doctrine treats unsupported acquisitions as made for a nil value; it does not erase other documented acquisition cost in the household portfolio. Apply Section 4 with the supported remaining total, deduct evidenced selling costs as stated there, and refer where the missing history prevents a reliable calculation.
- Airdrops, hard forks, lending rewards, liquidity pool rewards and other DeFi positions: no complete treatment is supplied here. For unique/nonfungible crypto-assets, CGI art. 150 VH ter expressly routes gains to the regime of the underlying assets or rights, with art. 150 VI for the listed precious objects; it applies to disposals from 1 January 2026 (loi n° 2026-534, art. 91, II). Those underlying-asset computations remain outside this Guide, while the foreign-declaration scope in Section 9 still needs checking.
- The client is not tax-resident in France within CGI, art. 4 B, or moved in or out during the year. Residence and any treaty come first.
- An IS-taxed company or a partnership with a professional object does not use this private-disposal method. A qualifying non-IS civil interposed entity is different: apply the Scope and Section 9 partner/allocation rules. The historical CoMoFi definition excludes tokens meeting the financial-instrument characteristics in art. L. 211-1; apply the actual dated definition to a later transaction.
- Past years not declared, or an unestablished residence/treaty, professional regime, unique/nonfungible underlying-asset computation, fee conflict outside the stated statutory interpretation, FX, retention or future-form outcome: the specific final answer is non-usable here. Check this point with one of our partner accountants.
- The supported private-disposal classification, pooled-cost method, dated rate, threshold, same-year losses and annual statutory annex method remain usable within their stated conditions; a specialist hold is not a reason to ignore a real filing deadline.

## Sources

Selected official readings are listed by their true original dates. The completed French-only 31 October source/calculation review and its exact quotations are reused for unchanged rules. Source titles, form identifiers and article numbers are not extra tax figures.

| Official source URL | Actual selected read dates |
|---|---|
| https://bofip.impots.gouv.fr/bofip/11967-PGP.html | 2026-10-29 |
| https://bofip.impots.gouv.fr/bofip/11968-PGP.html | 2026-10-29; 2026-10-31 |
| https://www.impots.gouv.fr/particulier/questions/comment-declarer-les-plus-ou-moins-values-sur-cessions-dactifs-numeriques | 2026-10-29; 2026-10-31 |
| https://bofip.impots.gouv.fr/bofip/11969-PGP.html | 2026-10-29 |
| https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069577/LEGISCTA000037943229/2026-10-29 | 2026-10-31; 2026-10-29 |
| https://www.legifrance.gouv.fr/loda/id/LEGIARTI000054312191/2026-06-27 | 2026-10-29 |
| https://www.legifrance.gouv.fr/codes/section_lc/LEGITEXT000006069577/LEGISCTA000006162758/2025-12-31 | 2026-10-31 |
| https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054339286/2026-10-29 | 2026-10-31 |
| https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054336623/2026-10-29 | 2026-10-29 |
| https://www.legifrance.gouv.fr/loda/article_lc/LEGIARTI000053265270/2026-10-29 | 2026-10-29 |
| https://entreprendre.service-public.gouv.fr/vosdroits/F23267 | 2026-10-29 |
| https://bofip.impots.gouv.fr/bofip/4650-PGP.html | 2026-10-29 |
| https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000054373979/2026-10-29 | 2026-10-31 |
| https://www.legifrance.gouv.fr/codes/article_lc/LEGIARTI000051218166/2026-05-15 | 2026-10-29 |
| https://www.service-public.gouv.fr/particuliers/vosdroits/F2329 | 2026-10-29 |

The private-disposal agency page above was checked again on 30 November: its stated category/rate, BNC mining/staking sentence and published filing route remain the same. This does not make that sentence proof of every protocol's receipt timing, basis or professional contributions, and does not establish a final 2027 form. The completed current French capital/social proof is reused for the actual levy population, rates, affiliation conditions and effective-year clauses; the historical source dates remain visible.

The current MiCA wording quoted in CGI art. 150 VH bis is in force from 1 July 2026. The saved loi n° 2026-534 art. 91 II clause applies its 2°/3° changes to disposals from 1 January 2026, including the separate underlying-asset route in art. 150 VH ter. No unsupported blanket January application of July terminology is made. Historical foreign-account guidance is not substituted for the current portfolio/unique-asset statute or current fine unit.

Not yet confirmed: the exact January–June 2026 classification of an asset where the operative version has not been established; mining/staking timing, valuation and professional/private basis transition; complete personal micro-BNC entitlement; foreign-affiliation application; reserved rewards/underlying-asset outcomes; FX/retention; and final 2027 filing implementation. These specific final outcomes are non-usable here. Check this point with one of our partner accountants. Previously restricted direct routes were not reopened or worked around.

> **Disclaimer:** This Guide is for informational purposes only and does not constitute tax advice. All positions must be reviewed and signed off by a qualified expert-comptable or avocat fiscaliste before filing.

> Contributed by OpenAccountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `fr-crypto-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/fr-crypto-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
