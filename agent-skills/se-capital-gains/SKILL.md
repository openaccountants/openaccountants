---
name: se-capital-gains
description: "Sweden capital gains tax: 30% on capital income, ISK investment savings account (schablonbeskattning), departure and deferred-gain checks. Trigger on: \"Sweden CGT\", \"capital gains Sweden\", \"Sweden 30% capital gains\", \"ISK account Sweden\", \"investeringssparkonto\", \"sell shares Sweden\", \"Sweden exit tax\", \"Sweden capital income tax\"."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/se-capital-gains"
  jurisdiction: "SE"
  tax_year: "2026"
  last_updated: "2026-12-02"
---

# Sweden capital gains v1.3

Built from the law. Not yet approved.

## Who this applies to

Use for a Swedish individual's private shares, securities, investment savings account and home disposals in income year 2026. Qualified closely held shares use [se-closely-held-company-312](se-closely-held-company-312.md); companies, business inventory and treaty residence need their own methods. Establish ownership, residence, asset classification and transaction dates before calculating.

## Rates, bands and thresholds

| Item | Value |
| --- | --- |
| CGT rate | **30%** on capital income (kapitalinkomst)  [IL and 2026 figures](https://data.riksdagen.se/dokument/sfs-1999-1229.text) |
| ISK (investment savings account) | Standard income of 3.55% of the capital base for 2026, taxed at 30% (1.065%), after a tax-free amount on the first SEK 300,000 of combined ISK, capital insurance and PEPP savings  [IL and 2026 figures](https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html) |
| Capital loss offset | Losses on listed shares are deducted in full against gains on listed and unlisted shares and fund units in the same year; 70% of any remainder against other capital income (IL 48 kap. 20-20 a §§)  [IL and 2026 figures](https://data.riksdagen.se/dokument/sfs-1999-1229.text) |
| Home sale | 22/30 of the gain on a privatbostad is taxed at 30% (22% of the gain); 90% of the gain on a näringsfastighet (27%) (IL 45 kap. 33 §, 46 kap. 18 §)  [IL and 2026 figures](https://data.riksdagen.se/dokument/sfs-1999-1229.text) |
| Legislation | Inkomstskattelagen (IL), chapter 41-48  [IL and 2026 figures](https://data.riksdagen.se/dokument/sfs-1999-1229.text) |
| Tax authority | Skatteverket (skatteverket.se)  [Skatteverket](https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html) |

## The base

### Capital gains on shares and securities

Calculate the gain in SEK as proceeds less disposal costs and allowable acquisition/improvement basis (IL 44 kap. 13-14 §§). For ordinary securities use the adjusted average basis for the same kind and class, respecting the nominee-fund and ISK-pooling exceptions in 48 kap. 7 §; special restructuring rules need their own method. Do not include expenditure already credited under the tax-reduction exclusion in 44 kap. 14 §. Only real losses count, and a loss must be definitive before deduction; gains are recognised in the disposal year (44 kap. 23 and 26 §§).

- **Rate**: Gains on shares and other securities are capital income taxed at 30%. Gains on eligible unlisted shares in Swedish aktiebolag, Swedish non-cooperative economic associations and foreign legal entities meeting the comparable-income-taxation test are taken up at five sixths, an effective 25% (IL 42 kap. 15 a §). The section excludes qualified shares, private housing companies, and companies whose listing ended in connection with redemption, merger, demerger, liquidation, bankruptcy or simplified dissolution. It also excludes a company that directly or through subsidiaries held at least 10% of votes or capital in a listed Swedish or foreign company in the current or four preceding tax years, and gains taxed under 49 a kap. A company is listed for this test if any interest in it is listed; route these exclusions before applying five sixths. Qualified shares in a closely held company (3:12 rules) are in [se-closely-held-company-312](se-closely-held-company-312.md).
- **Losses on listed shares**: Losses on listed shares and other listed delägarrätter (for example equity fund units, excluding the separate 21 § class) are deducted in full against same-year taxable gains on the asset categories covered by IL 48 kap. 20 §, including covered listed equity rights and unlisted shares in Swedish aktiebolag or foreign legal entities. A recaptured investor deduction also counts as a taxable gain for this offset. Only the part that cannot be used that way is cut to 70% and deducted against other capital income (IL 48 kap. 20 a §, first paragraph).
- **Losses on unlisted shares**: For unlisted shares in Swedish aktiebolag or foreign legal entities covered by IL 48 kap. 20 §, five sixths is deductible against the covered taxable gains. Do not assume every interest receiving five-sixths gain treatment under 42 kap. 15 a § has the same loss rule. Any remainder: five sixths of 70% against other capital income (20 a §, second paragraph). Qualified close-company shares instead use their two-thirds fraction and the separate close-company method; do not apply five sixths to them.
- **Order**: Full-deductible losses first, then five-sixths losses, then two-thirds qualified-share losses using the close-company method for those amounts (48 kap. 20 §, second paragraph).
- **Other assets**: Losses on listed units in funds holding only SEK-denominated receivables, and on other listed SEK-denominated receivables apart from premium bonds, are deductible in full (48 kap. 3, 21 and 23 §§); this is a currency classification, not the issuer's nationality. Other losses within 48 kap. 24 §: 70%. Do not extend this securities rule to a personal-use asset or another asset category with its own loss rule.
- **Net deficit**: A net capital deficit gives a tax reduction of 30% on the first SEK 100,000 and 21% above that, in the same year only, limited to available tax. The capital-insurance/PEPP and investor-deduction components keep their specific 30% treatment under IL 67 kap. 10 §. That credit is in [se-employee-income-tax](se-employee-income-tax.md).

**Example (2026).** Gains on listed shares SEK 50,000. Losses on listed shares SEK 80,000. No other capital items. SEK 50,000 of the loss is deducted in full against the gains. The remaining SEK 30,000 is cut to 70%: SEK 21,000, a capital deficit. The calculated tax reduction is 30% × 21,000 = SEK 6,300, subject to the same-year available-tax limit above.

```oa-check
name: Listed share losses above listed share gains (2026)
inputs:
  listed_gains: 50000
  listed_losses: 80000
steps:
  - full_offset: min(listed_gains, listed_losses)
  - remainder: listed_losses - full_offset
  - deficit: remainder * 0.70
  - tax_reduction: min(deficit, 100000) * 0.30 + max(deficit - 100000, 0) * 0.21
expected:
  full_offset: 50000.00
  remainder: 30000.00
  deficit: 21000.00
  tax_reduction: 6300.00
```

## ISK: investment savings account (investeringssparkonto)

- **ISK**: The ISK is a tax wrapper for investments that replaces ordinary per-transaction CGT with an annual standard-income charge, subject to the exceptions below.
- **Annual schablonbeskattning**: Standard income (schablonintäkt) = capital base × (government borrowing rate at 30 November of the year before + 1 point), at least 1.25% (IL 42 kap. 36 §). For 2026: 2.55% + 1 = 3.55%. The capital base is one quarter of the sum of quarter-start asset values, qualifying cash payments and qualifying investment-asset transfers, valued when counted (IL 42 kap. 37-41 §§). Apply the statutory exclusions for internal returns and own-ISK transfers; adjust transfers that are in transit at a quarter boundary. Values count only where the holder was fully tax-liable at the relevant valuation/payment/transfer time. Standard income is capital income taxed at 30%. A transfer from another person's ISK is not counted under 37 § 4 when made in connection with the holder's acquisition on a regulated market, a corresponding non-EEA market or an EEA MTF under ISK Act 13 § first paragraph 1. Eligible internal cash sale proceeds under that Act's 22 § first paragraph 1-7 (market sale, fund redemption, issuer/provider sale, public takeover, share exchange or minority redemption) are not fresh deposits under 39 §. Do not treat an arbitrary withdrawal and redeposit as such proceeds.
- **Tax-free amount (from 2026)**: A deduction removes the standard income on the first SEK 300,000 of combined ISK, capital insurance and PEPP savings, ISK first (IL 42 kap. 48 §; SEK 150,000 in 2025). Skatteverket gives it automatically. So for 2026 the tax is 1.065% of the capital base above SEK 300,000, and nil on a base of SEK 300,000 or less.
- **ISK tax treatment of disposals, dividends, contributions**: No CGT on individual disposals within the ISK (IL 42 kap. 42 §). Ordinary dividends within the ISK are not separately taxed. No deduction is allowed for its investment losses or expenses. The exemption does not cover excluded assets under 42 kap. 38 §, deemed disposals under 44 kap. 8 a-8 b §§ or cash interest where its rate at any time in the year exceeds the greater of the preceding November government rate plus 1 percentage point and 1.25% (42 kap. 42 §). SEK cash deposits and withdrawals do not themselves realise a capital gain, but deposits can increase the capital base. Foreign currency paid into the ISK is a deemed disposal under IL 44 kap. 8 b §, subject to its listed transfer/return exceptions. A transfer of investments from an ordinary account into the ISK is a deemed disposal at market value under IL 44 kap. 8 a §; do not treat that transfer as tax-free. Transfers out and excluded/non-investment assets need the specific rules in IL 42 kap. 38-42 §§ and 44 kap. 8 b §.

Classify transferred assets when the transfer starts (ISK Act 11 §). Investment assets are instruments traded on a regulated market or corresponding non-EEA market, an EEA MTF, or securities/special-fund units; instruments in an issuer where the holder and related persons directly or indirectly hold at least 10% of votes or capital, and qualified shares, are excluded (6-8 §§). The quarter-start exclusion in IL 42 kap. 38 § has an exception for assets legitimately retained under ISK Act 17 §: assets that were eligible when transferred into the account, or specified corporate-action receipts under 14 § 2-5, can normally remain until 60 days after the relevant quarter ends. The 7 § major-holding/qualified-share class instead follows 19 §'s 30-day removal rule; new-issue assets under 18 § use their own 60-day-from-issue rule. Do not apply the 17 § tax exception to every temporarily permitted asset. For an active investor the ISK replaces ordinary Swedish 30% tax on each gain and dividend with one annual charge on the account value.

**Example (2026).** An ISK with a capital base of SEK 800,000, no capital insurance or PEPP. Standard income 800,000 × 3.55% = SEK 28,400. Deduction 300,000 × 3.55% = SEK 10,650. Taxable capital income SEK 17,750. Tax at 30% = SEK 5,325.

```oa-check
name: ISK capital base SEK 800,000 (2026)
inputs:
  capital_base: 800000
  borrowing_rate: 0.0255
  tax_free_base: 300000
steps:
  - schablon_rate: max(borrowing_rate + 0.01, 0.0125)
  - standard_income: capital_base * schablon_rate
  - deduction: min(standard_income, tax_free_base * schablon_rate)
  - taxable_capital: standard_income - deduction
  - tax: taxable_capital * 0.30
expected:
  standard_income: 28400.00
  deduction: 10650.00
  taxable_capital: 17750.00
  tax: 5325.00
```

## Interest on loans (from 2026)

- **Qualifying lender and security**: For income year 2026, apply IL 42 kap. 6 a-6 g and 8 §§ before deducting interest. The ordinary qualifying loans are: a credit institution or authorised mortgage lender loan secured on real property, a site-leasehold, a tenant-owner flat or corresponding building rights, including construction finance intended to convert to that secured loan when construction ends (6 b §); a credit institution or securities firm loan secured on instruments traded on a regulated market or corresponding non-EEA market, an EEA MTF, or securities/special-fund units (6 c §); an authorised pawnbroker loan (6 d §); or a loan financing a vehicle, boat, ship or aircraft, secured on that identified asset, with a business seller and lender and the asset and borrower identified in the credit agreement. For a vehicle, ship or aircraft, the specified Swedish or equivalent EEA register must record the borrower or co-borrower (6 e §).
- **Foreign lenders**: When relying on the foreign-lender extensions in 6 b-6 d §§, verify their corresponding-business and adequate home-country supervision conditions. For loans under 6 b-6 e §§, the lender must be in the EEA, in a state with a tax treaty with Sweden containing an information-exchange article, or lend through a permanent establishment in such a state to which the loan is attributable (6 f §).
- **Separate interest-like amounts**: Compensation for lost interest on early redemption is treated as interest and follows the qualifying-loan test (6 g-7 §§). Accrued-interest compensation under 8 § and site-leasehold charges follow the separate deduction rule in 6 g §; do not deny them merely by using an unsecured-consumer-loan label. Ordinary unsecured consumer-loan and credit-card interest does not qualify.
- **Limited tax liability**: In addition to these restrictions, 6 a § ordinarily requires an expense to acquire or preserve income. Its special EEA relief for the taxpayers specified in 3 kap. 18 § first paragraph 1-3 requires that the interest cannot be deducted in the home state, residence in the EEA, all or almost all earned-income surplus arising in Sweden, and payment while resident in the EEA. Establish that status before applying a resident's deduction.
- **Effect on a share sale**: Interest on a margin loan secured on listed shares is deductible only where the applicable tests above are met. It then enters the capital balance or deficit-credit calculation (30% up to SEK 100,000, 21% above); see [se-employee-income-tax](se-employee-income-tax.md).

## Real property

- **Privatbostad**: A house, owner flat (ägarlägenhet) or tenant-owner flat (bostadsrätt) used or meant to be used mainly by the owner or a close relative (a two-family house instead requires a substantial part) as a permanent home or holiday home (IL 2 kap. 8 §). A holiday home counts. A private or business bostadsrätt also requires a qualifying privatbostadsföretag (an äkta housing association); for the disposal tax classification it must qualify at the start of the sale year. Otherwise use the oäkta-association rules. For the distinct uppskov test, an association that was oäkta at the start of the year can qualify if it became äkta by the sale-contract date; this does not change the ordinary disposal classification.
- **Gain on a privatbostad**: 22/30 of the gain is taken up in capital and taxed at 30%, so the tax is 22% of the gain. A loss is 50% deductible (IL 45 kap. 33 § for houses and owner flats; 46 kap. 18 § for bostadsrätter, same fractions). Apply required prior-deferral recapture and the current deferral deduction before these fractions.
- **Gain on other property (näringsfastighet, näringsbostadsrätt)**: When an individual sells it, 90% of the gain is taken up in capital and taxed at 30%, so 27% of the gain. A loss is 63% deductible (45 kap. 33 §; 46 kap. 18 §).
- **Deferral eligibility (uppskov)**: The individual must report a gain on an original private home in the EEA, acquire or intend to acquire an eligible replacement home in the EEA, and occupy or intend to occupy it (IL 47 kap. 2-5 §§). The original home must be the seller's permanent home: occupied for at least the year immediately before sale, or three of the last five years. If the replacement was bought before the sale, the seller may request that this test instead use the facts at that purchase. The specific compulsory-disposal cases in 4 § can qualify if the seller is resident there but has not yet lived there for a year; do not extend that exception to an ordinary voluntary sale.
- **Replacement and timing**: Use the eligible housing categories in 47 kap. 5 §. The ordinary purchase window is the year before through the year after sale. An earlier-owned property can qualify through new construction, extension or reconstruction between 1 January of the year before sale and 2 May of the second year after sale (5 a §); this is not a general exception for an earlier-owned bostadsrätt. For final deferral under 7 §, purchase must occur by the sale-year end **and** occupation by 2 May the next year. If either condition is not met, the preliminary route in 8-9 §§ requires reversal the next year unless purchase is completed by the end of the year after sale and occupation by 2 May the second year. The special later-construction request in 7 § 3 also follows the next-year reconciliation in 9 §.
- **Amount**: The minimum is SEK 50,000, or SEK 10,000 for the specific compulsory-disposal cases in 4 §. The maximum is SEK 3,000,000 times the seller's ownership share. Include any previous deferral in the gain. A cheaper replacement reduces the deferral in the proportion specified in 7 and 9 §§; establish both statutory consideration amounts before calculating, including selling/buying commissions, stamp duty and similar costs. For a replacement property, include qualifying construction, extension and reconstruction costs from acquisition to the latest applicable occupation date (12-13 §§). Reverse any excess when reconciling a preliminary deferral. If foreign-tax credit has already been granted under a treaty or the Foreign Tax Credit Act, 2 § permits deferral only for the gain attributable to tax that was not credited; obtain that allocation first.
- **Retention and reversal**: There has been no annual deferral charge since income year 2021. Under 47 kap. 11 §, disposal of the replacement home recaptures the deferral; a partial disposal recaptures the corresponding amount under that section's consideration/market-value formulas. Inheritance, testament, gift and division of property are treated as disposals except inheritance or testament to a spouse, cohabiting partner or a child under 18 living at home, and division because a cohabiting relationship ends, divorce, or the spouse/partner dies. These exceptions do not make every family transfer exempt. Voluntary partial reversal is at least SEK 20,000 per year; the whole remaining deferral can be reversed if smaller (9 a §).

**Example (2026).** A single owner sells a privatbostad with a gain of SEK 1,000,000 and claims no deferral. Taxable 22/30 × 1,000,000 = SEK 733,333.33. Tax at 30% = SEK 220,000, which is 22% of the gain. This illustrates tax on the stated gain; a real return must also include any prior deferral that must be recaptured.

```oa-check
name: Privatbostad gain SEK 1,000,000, no deferral (2026)
inputs:
  gain: 1000000
steps:
  - taxable: gain * 22 / 30
  - tax: taxable * 0.30
expected:
  taxable: 733333.33
  tax: 220000.00
```

## Leaving Sweden

- **Private gains and departure**: Ordinary private gains are recognised on disposal, not by treating a move date as a sale (IL 44 kap. 3 and 26 §§). First check for an actual or deemed disposal and any separate deferred gain. A later covered share disposal can remain taxable under 3 kap. 19 § if the person was resident or habitually present in Sweden during the disposal year or any of the preceding ten calendar years. That section has asset and acquisition-history exclusions, including its fund/ISK and foreign-issued-share conditions; apply them before the treaty screen in [se-cross-border](se-cross-border.md).
- **Home sale deferral after moving**: Skatteverket states that a final deferral can remain while the replacement home is owned. Apply the specific disposal and deemed-transfer events and exceptions in 47 kap. 11 § above; the current 11 b § display states repeal by SFS 2020:1068. This is the ordinary retention/recapture path, not a universal absence of migration consequences. If a move involves an ownership reorganisation, uncertain deemed-transfer status or a different deferred-gain regime outside these verified private-asset rules, send the exact ownership history, transaction documents and move date to a qualified Swedish partner accountant before issuing that separate conclusion. Check this point with one of our partner accountants.

## Deadlines and filing

Report an ordinary share disposal on K4, preserving proceeds, allowable cost and the correct share category. Home sales use K5 for a private house or K6 for a private tenant-owner flat, including any deferral claim; do not file a home gain as an ordinary listed-share gain. Check any pre-filled ISK standard income and the automatic deduction against the annual statement. Reconcile every entry to the working paper before approval. [Skatteverket: K4 and netting](https://www.skatteverket.se/privat/skatter/vardepapper/deklareraaktierochovrigavardepapper/kvittningochkvotering.4.7be5268414bea0646945a21.html); [K5](https://www.skatteverket.se/blanketterbroschyrer/blankett/info/2105.4.39f16f103821c58f680006252.html); [K6](https://www.skatteverket.se/privat/fastigheterochbostad/forsaljningavbostad/raknautvinstforlustochskatt/forsaljningavbostadsratt.4.233f91f71260075abe8800033855.html)

Inkomstdeklaration 1 is due 2 May after the income year (SFL 32 kap. 1 §). Under the weekend rule, income year 2026 is due 3 May 2027. File the correct year's return with its attachments and retain the acknowledgement. Ordinary final tax is due on the first statutory due date after 90 days from the decision (SFL 62 kap. 8-9 §§); use the notified due date, including any special decision. Reassessments and other charges have separate rules, so do not equate the filing date with payment. [SFL](https://data.riksdagen.se/dokument/sfs-2011-1244.text); [time-limit Act 2 §](https://data.riksdagen.se/dokument/sfs-1930-173.text).

## Penalties and interest

Late-return fees, tax surcharges and tax-account interest follow the income-return rules in [se-cross-border](se-cross-border.md), not a separate capital-gains schedule. A gain working paper does not establish the whole-return credit or payment balance.

## Cross-border points

Apply the departure and treaty screen under Leaving Sweden above before stating a non-resident's tax. Foreign holdings still require Swedish SEK proceeds and cost. If foreign-currency disposal proceeds are converted to SEK within 30 days, 44 kap. 16 § uses the conversion-day rate. Never import another country's gain or cost figure without reconciling its Swedish treatment.

## Two worked examples that recompute

The three complete prose examples and recomputing blocks above cover listed-share loss restriction, the ISK deduction and a private-home gain. Their inputs are hypothetical and their expected values remain unchanged.

## Ask the client first

1. Residence and any move abroad, ownership share and disposal date.
2. Listed, unlisted, qualified closely held shares, ISK, private home or business property.
3. Complete proceeds, acquisition costs, fees, improvements and same-year gains and losses.
4. ISK quarterly balances and deposits, plus capital insurance and PEPP savings.
5. Loan lender, security and use, and whether a replacement-home deferral is sought.

## Sources

| Source and selected scope | URL | Recorded reads |
|---|---|---|
| IL (1999:1229): prior selected capital, ISK, loan, property, loss and deferral provisions through SFS 2026:1393; new complete selected 2:8, 3:19, 41:12, 42:6 a-8/15 a/36-42/45-48, 44:3/8 a/8 b/13-14/16/21/23/26, 45:33, 46:18, 47:2-9 a/11-13, 48:2-3/7/20-21/23-24 and 65:7, with the relevant 2020/2024 transition provisions from the consolidation through SFS 2026:1929 | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-11-16; selected clauses 2026-12-02 |
| Incorporated transfer/holding/payment conditions and definitions: ISK Act (2011:1268), selected 2, 6-8, 11-19 and 22-23 §§, consolidation through SFS 2026:909 | https://data.riksdagen.se/dokument/sfs-2011-1268.text | 2026-12-02 |
| Read for the 2026 amounts and capital/ISK/property fractions: Skatteverket, belopp och procent inkomstår 2026 (schablonintäkt på investeringssparkonto, statslåneränta, försäljning privatbostad, försäljning näringsfastighet, uppskov, skattereduktion vid underskott av kapital) | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html | 2026-11-16; selected guidance 2026-12-02 |
| Read for home-sale deferral, its retention and filing steps: Skatteverket, begär uppskov | https://www.skatteverket.se/privat/fastigheterochbostad/forsaljningavbostad/begaruppskov.4.6d02084411db6e252fe80009532.html | 2026-11-16; selected guidance 2026-12-02 |
| Ordinary personal-return deadline and final-tax payment: SFL 32:1 and 62:8-9; ordinary weekend adjustment: time-limit Act 2 § | https://data.riksdagen.se/dokument/sfs-2011-1244.text ; https://data.riksdagen.se/dokument/sfs-1930-173.text | 2026-11-16; selected clauses 2026-12-02 |
| Read for ordinary securities K4 reporting and netting | https://www.skatteverket.se/privat/skatter/vardepapper/deklareraaktierochovrigavardepapper/kvittningochkvotering.4.7be5268414bea0646945a21.html | 2026-11-16; selected guidance 2026-12-02 |
| Read for K5 private-house and owner-flat reporting and the deferral claim | https://www.skatteverket.se/blanketterbroschyrer/blankett/info/2105.4.39f16f103821c58f680006252.html | 2026-11-16; selected guidance 2026-12-02 |
| Read for K6 private tenant-owner-flat reporting, and K8/K9 alternatives outside that classification | https://www.skatteverket.se/privat/fastigheterochbostad/forsaljningavbostad/raknautvinstforlustochskatt/forsaljningavbostadsratt.4.233f91f71260075abe8800033855.html | 2026-11-16; selected guidance 2026-12-02 |

These dates record selected cited provisions and guidance, not whole-instrument certification. Consolidations can include future-effective text; this method uses the applicable 2026 rules. Separately scoped specialist cases are identified in the method.

Not yet confirmed by this Guide: only the separately scoped specialist migration outcome. The partner referral under Leaving Sweden applies only to the separately identified reorganisation/deemed-transfer/deferred-gain question. It does not replace the ordinary disposal, ten-year, ISK or home-deferral methods above, and does not permit a blanket tax-free departure statement.

> Working paper only. ISK standard income rates change every year; confirm the
> current year rate from Skatteverket. Have a qualified Swedish tax adviser (skatterådgivare)
> review.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-02. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `se-capital-gains` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/se-capital-gains. If neither is available, confirm every figure against the official source pages cited above before relying on it.
