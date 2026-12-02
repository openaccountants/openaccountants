---
name: nl-income-tax-special-groups
description: "Dutch individual income tax for three groups the main Guide does not compute, tax year 2026. (1) People at state pension (AOW) age: the lower first box 1 band rate (17.85%), the longer first band for people born before 1 January 1946, the month-by-month rate for people reaching AOW age in 2026, and the AOW-age general credit, labour credit, ouderenkorting and alleenstaande ouderenkorting. (2) Non-residents: the qualifying non-resident test (Wet IB 2001 art. 7.8) and which tax credits a non-resident gets, including the tax-part-only rule (art. 2.7 and 8.3). (3) Box 3: the actual-return route (tegenbewijsregeling, art. 5.25 to 5.31) against the 2026 deemed return, and the status of the Wet werkelijk rendement box 3. Trigger on: AOW, pensioner, ouderenkorting, gepensioneerd, non-resident tax credits, kwalificerende buitenlandse belastingplichtige, 90% test, belastingdeel heffingskorting, werkelijk rendement, tegenbewijsregeling, opgaaf werkelijk rendement. Out of scope: ordinary residents"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/nl-income-tax-special-groups"
  jurisdiction: "NL"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# Netherlands: income tax at AOW age, for non-residents, and the box 3 actual-return route (2026) v0.4

> Working paper for tax year 2026. Establish residence, insurance, income and credit eligibility before using a table. Source reads and reused proof are identified below; the specific holds are not usable filing calculations.

This Guide fills three gaps in the Dutch individual income tax (IT-IND) pack. It does not repeat:

- the ordinary box 1, box 2 and box 3 computation, the below-AOW credit tables and the zzp profit bridge: [nl-income-tax](nl-income-tax.md), [nl-zzp-deductions](nl-zzp-deductions.md), [nl-deductions](nl-deductions.md);
- residence, the M return for a migration year, the expat scheme, exit tax and treaties: [nl-cross-border](nl-cross-border.md);
- substantial interest (box 2): [nl-box2-substantial-interest](nl-box2-substantial-interest.md).

Tax year: the calendar year 2026.

## Who this applies to

**1. People at AOW (state pension) age.** The AOW age in 2026 is 67 (Belastingdienst box 1 page: "In 2026 wordt u 67 jaar? Dan bereikt u de AOW-leeftijd"). From the first day of the month in which a person reaches AOW age, the AOW premium (17.90%) stops (Wet financiering sociale verzekeringen, Wfsv, art. 10(2)). Anw 0.10% and Wlz 9.65% continue only while the person is insured and liable for those schemes. The combined AOW-age rates below assume full-year liability for Anw and Wlz; establish cross-border or part-year insurance separately. Three branches:

- reached AOW age before 2026 and born on or after 1 January 1946: first band to €38,883 at 17.85%;
- born before 1 January 1946: first band to €41,123 at 17.85% (Wet IB 2001 art. 2.10a);
- reaches AOW age during 2026: a first-band rate set by the month (table below).

**2. Non-residents** (buitenlandse belastingplichtigen) with Dutch income. A non-resident is a **qualifying non-resident** (kwalificerende buitenlandse belastingplichtige) when they live in another EU state, an EEA state (Liechtenstein, Norway, Iceland), Switzerland or on Bonaire, Sint Eustatius or Saba, and their income is wholly or almost wholly taxed in the Netherlands (Wet IB 2001 art. 7.8(6)). The Belastingdienst applies this as at least 90% of world income, counting box 2 and box 3 income too. A pension, annuity or similar-benefit recipient who fails the 90% test can still qualify under the special rule if the other geographic/status conditions are met and the low income prevents income-tax liability in the residence state; low home-state tax alone is not enough. Test own and potentially joint income under art. 7.8(6): the joint test can qualify both people, but passing the individual test does not automatically qualify a partner or establish fiscal partnership. UK residents covered by the Brexit Withdrawal Agreement count as EU residents for this test (art. 10a.22).

**3. Box 3 taxpayers whose actual return is below the deemed benefit.** The taxpayer must demonstrate the complete statutory actual return across the relevant assets and debts; a single losing asset is not enough. If lower, that return replaces the deemed benefit, with remaining personal deductions applied afterwards (Wet IB 2001 art. 5.25).

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Box 1 first band, reached AOW age before 2026, born on or after 1 Jan 1946 | 17.85% to €38,883 (8.10% tax + 0.10% Anw + 9.65% Wlz) | 2026 | [Belastingdienst box 1](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_1/box_1); [Wet IB 2001 art. 2.10](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0011353/2026-02-21_0/xml/BWBR0011353_2026-02-21_0.xml) ; https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/heffingskortingen |
| Box 1 first band, born before 1 Jan 1946 | 17.85% to €41,123 | 2026 | same; [Wet IB 2001 art. 2.10a](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0011353/2026-02-21_0/xml/BWBR0011353_2026-02-21_0.xml) ; https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_1/box_1 |
| Box 1 second and third band, all AOW-age branches | 37.56% to €78,426; 49.50% above | 2026 | same |
| First-band rate for someone reaching AOW age in 2026, by month | Jan 17.85%, Feb 19.34%, Mar 20.83%, Apr 22.33%, May 23.82%, Jun 25.31%, Jul 26.80%, Aug 28.29%, Sep 29.78%, Oct 31.28%, Nov 32.77%, Dec 34.26% (band to €38,883). The Toelichting 2026 ch. 29 prints six of these 0.01 point lower: Apr 22.32%, May 23.81%, Jun 25.30%, Oct 31.27%, Nov 32.76%, Dec 34.25%. **The six conflicting months are on hold: do not select either rate for filing. Check this point with one of our partner accountants.** | 2026 | [Belastingdienst box 1](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_1/box_1); [Belastingdienst, belastingberekening 2026](https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/belastingberekening) |
| Premium income maximum (premie-inkomen) | €38,883; €41,123 if born before 1 Jan 1946 | 2026 | [Belastingdienst, premie volksverzekeringen 2026](https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/premie_volksverzekeringen) |
| General tax credit, AOW age all of 2026 | €1,556, reduced by 3.195% of verzamelinkomen above €29,736; nil above €78,426 | 2026 | [Belastingdienst, heffingskortingen 2026](https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/heffingskortingen) |
| Labour credit, AOW age all of 2026 (published indicative table) | to €11,965: 4.156%; to €25,845: €498 + 15.483% of excess over €11,965; to €45,592: €2,647 + 0.974% of excess over €25,845; to €132,920: €2,840 − 3.250% of excess over €45,592; nil above | 2026 | same |
| Income-dependent combination credit (IACK), AOW age all of 2026, eligibility below required | 5.72% of work income above €6,239, maximum €1,514 | 2026 | same |
| Ouderenkorting (elderly credit) | €2,067 if verzamelinkomen up to €46,002; reduced by 15% of the excess; nil above €59,782 | 2026 | [Wet IB 2001 art. 8.17](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0011353/2026-02-21_0/xml/BWBR0011353_2026-02-21_0.xml); Belastingdienst heffingskortingen 2026 ; https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/heffingskortingen |
| Alleenstaande ouderenkorting (single elderly credit) | €540 | 2026 | [Wet IB 2001 art. 8.18](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0011353/2026-02-21_0/xml/BWBR0011353_2026-02-21_0.xml) |
| Ordinary general/labour/IACK credit tax part (belastingdeel; exceptions below) | 8.10/35.75 of the credit; premium parts 17.90 (AOW), 0.10 (Anw), 9.65 (Wlz) over 35.75 | 2026 | [Wet IB 2001 art. 8.3 to 8.6](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0011353/2026-02-21_0/xml/BWBR0011353_2026-02-21_0.xml); Belastingdienst heffingskortingen 2026, §21.9 |
| Tax part of ouderenkorting and alleenstaande ouderenkorting | 8.10/17.85 (the AOW premium is left out of the combined rate; the AOW part is nil) | 2026 | [Wet IB 2001 art. 8.7](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0011353/2026-02-21_0/xml/BWBR0011353_2026-02-21_0.xml) |
| Payout of the general credit to a non-earning partner | Born before 1 January 1963; partnership and partner-tax limits below also required | 2026 | Belastingdienst heffingskortingen 2026, §21.8; https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/heffingskortingen |
| Box 3 deemed return: bank balances | 1.28% (provisional; fixed early 2027) | 2026 | [Belastingdienst, box 3 2026](https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/berekening-box-3-inkomen-2026) |
| Box 3 deemed return: investments and other assets | 6.00% (fixed) | 2026 | same |
| Box 3 deemed return: debts | 2.70% (provisional) | 2026 | same |
| Box 3 debt threshold | €3,800; €7,600 for partners together | 2026 | [Wet IB 2001 art. 5.3(3)(f)](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0011353/2026-02-21_0/xml/BWBR0011353_2026-02-21_0.xml) |
| Box 3 tax-free allowance (heffingvrij vermogen) | €59,357 per person; none in the actual-return route | 2026 | [Wet IB 2001 art. 5.5](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0011353/2026-02-21_0/xml/BWBR0011353_2026-02-21_0.xml); [Belastingdienst, belastingberekening 2026](https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/belastingberekening) |
| Box 3 rate | 36% | 2026 | [Wet IB 2001 art. 2.13](https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0011353/2026-02-21_0/xml/BWBR0011353_2026-02-21_0.xml) |

The published AOW-age general-credit table uses €1,556 and 3.195%. Do not derive a final credit merely by multiplying the under-AOW €3,115 by 17.85/35.75: that product is €1,555.34 before any component rounding and is not the published credit. The labour-credit amounts above are the authority's rounded table, not a replacement for the statutory cumulative caps in art. 8.11 and credit-component rules. At a credit band boundary or where a withheld labour credit affects the statutory minimum, do not use the rounded endpoints as a new entitlement. Check this point with one of our partner accountants.

The first-band percentages include premiums. Above the first band, use the statutory fixed tax amounts and applicable premium maximum, rather than reconstructing every fixed amount from rounded percentages. For taxpayers born before 1946, art. 2.10a prints tax €3,330 plus 37.56% of the excess over €41,123 through €78,426, then €17,341 plus 49.50% of the excess; the applicable Anw/Wlz premium is separate. Other cohorts use art. 2.10. Part-year AOW credits and the six conflicting monthly rates are not finalised here. Check this point with one of our partner accountants.

## The taxable base

### AOW age

- **What is taxed.** The AOW benefit and occupational pensions are box 1 income. They are not work income (arbeidsinkomen), so they do not earn the labour credit (Wet IB 2001 art. 8.1(1)(e)). A pensioner who still works, employed or self-employed, gets the AOW-age labour credit on that work income.
- **Credits for the whole year at AOW age.** Use the AOW-age tables only after testing eligibility: pension income alone does not earn labour credit or IACK. The ouderenkorting applies to someone who has reached AOW age at year end, or at the earlier end of their tax liability (art. 8.17(1)). The alleenstaande ouderenkorting applies to someone entitled to the single person's AOW benefit, or who would qualify but for the AOW insurance condition in AOW art. 7(1)(b), including the qualifying reduced/no-AOW cases (art. 8.18(1)).
- **IACK eligibility before the formula.** Labour income must exceed €6,239. A child must be under 12 at the start of 2026 (born after 31 December 2013) and belong to the household for at least six months. The claimant has no relevant fiscal partner or has lower labour income; at equal income only the older claimant qualifies. The authority disregards a fiscal partnership lasting less than six months for this test. For co-parents, the statutory test is at least 156 days in each parent's household; where co-parenting starts/ends during the year and exists for at least six months, the day requirement is proportionate. If only the claimant’s or child’s death prevents the six-month child condition, art. 8.14a(4) deems it met. Multiple/deemed-partner cases under art. 8.14a(5), disputed household facts and exact component rounding are not decided here. Check this point with one of our partner accountants.
- **Reaching AOW age in 2026.** Apply the month rate to the first band for the whole year. The annual ouderenkorting formula is available because the person is at AOW age at year end; its income taper, credit cap and any applicable non-resident tax-part limit still apply. The Belastingdienst says the general credit and labour credit change too, but the 2026 Toelichting publishes no part-year table. The online return computes it, but no exact part-year credit amount is established in this Guide. Check this point with one of our partner accountants.
- **Credit cap.** Total credits cannot exceed the combined tax and premium due (art. 8.8). Unused credits do not create an unrestricted refund. For the least-earning partner, art. 8.9 requires birth before 1 January 1963, more than six months with the same fiscal partner (with the statutory exception where only the claimant’s or partner’s death prevents that duration), and sufficient partner tax after their own credits. Treaty relief can reduce the increase; the special non-insured increase in art. 8.9a has its own cap. Do not promise a payout from the birth year alone.

### Non-residents

- **What is taxed.** Only Dutch income in each box (art. 7.1 to 7.7); see [nl-cross-border](nl-cross-border.md). A non-resident not insured for Dutch national insurance pays only the 8.10% tax part of the first band.
- **Qualifying non-resident.** Treated like a resident for: the tax part of every credit, personal deductions (gifts, medical costs, alimony), mortgage interest on the home abroad, income provisions such as annuity premiums, fiscal partnership (art. 7.8(1) to (3); Belastingdienst §30.2.2). A deduction is excluded to the extent it can be taken into account in the residence state for the taxpayer, partner or would-be resident partner; actual use is not the only test (art. 7.8(4)). The status can apply to part of the year; time apportionment must follow the specific rule: art. 2.7(2) excludes the labour-credit and IACK tax parts from its general apportionment rule. Do not apply one blanket fraction to every credit; unproved part-year computations are on hold. Check this point with one of our partner accountants. Other benefits can be time-apportioned (Belastingdienst §30.2.1.1).
- **Non-qualifying non-resident living in the EU, EEA, Switzerland or BES**, or one with Dutch business profit who can rely on a treaty clause against discrimination of permanent establishments: only the tax part of the **labour credit** and of the **IACK** (art. 2.7(1), third sentence). This is the ordinary income-tax position, subject to the specific treaty-country exceptions below; it does not decide premium-part rights or premium-purpose partnership. Each labour credit/IACK still requires its own eligibility conditions.
- **Non-qualifying non-resident living anywhere else**: no ordinary income-tax credit under this residence branch; first check the permanent-establishment treaty branch and country exceptions above/below. Premium parts are a separate test. Article 2.7(1) gives the credit only to residents, qualifying non-residents and the group in the bullet above.
- **Belgium, Suriname and Aruba.** Non-qualifying residents of these states get extra benefits (Belastingdienst §30.2.4): Belgium, the tax part of the general credit, labour credit and IACK, some personal deductions pro rata, and a fiscal partner; Suriname and Aruba, the tax part of the general credit and labour credit, some deductions and a fiscal partner. Belgian pro-rata deductions are the listed alimony, disabled-child weekend and carried personal-deduction items; the residence-state and partnership conditions still matter. Aruba/Suriname have their own listed deductions. A specific treaty deduction, fiscal-partner allocation or payout amount is not determined here. Check this point with one of our partner accountants.
- **Box 3.** The deemed route permits the €59,357 allowance against otherwise taxable Dutch box 3 assets; the actual-return route has no such allowance (Belastingdienst §30.2: "U hebt recht op het heffingsvrij vermogen voor uw bezittingen in box 3").
- **Income statement.** The law now requires a statement from the home tax authority when the inspector asks for it; after that request, the inspector may also allow another means of proving the conditions (art. 7.8(6)). The Belastingdienst Toelichting says the general requirement was abolished from 2026.
- **Premium parts.** Someone insured for Dutch national insurance, resident or not, gets the premium parts of the credits for the insured schemes, time-apportioned for part-year insurance (Wfsv art. 12; Belastingdienst §21.9.1).

Income averaging is not a 2026 relief: it was abolished from 2023, with 2022–2024 the last possible averaging period. No historical averaging refund is calculated here. [Belastingdienst](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/werk_en_inkomen/bijzondere_situaties/teruggaaf_door_middeling_berekenen/teruggaaf-door-middeling-berekenen).

### Box 3 actual return (tegenbewijsregeling)

- **The rule.** If the taxpayer shows that the actual return is lower than the deemed benefit from savings and investments (voordeel uit sparen en beleggen), box 3 income is the actual return, less personal deductions (art. 5.25(1)). The actual return is set at nil at least (art. 5.25(2)). Whole-year fiscal partners, including a valid whole-year election where applicable, share the joint actual return in the same ratio as the deemed base (art. 5.25(4)).
- **What counts.** The actual return is all benefits from box 3 assets and debts (art. 5.26):
  - **regular benefits:** interest, rent, dividends, profit distributions, licence and user fees, and the economic rental value of property held for own use (art. 5.27, 5.27a). Interest owed on eligible box 3 debts, and negative interest on a bank balance or loan made, can be negative regular benefits (art. 5.27(2)); non-commercial terms are adjusted to arm’s-length terms under art. 5.27(3);
  - **capital growth (vermogensaanwas):** net asset value at 31 December less net asset value at 1 January, less deposits plus withdrawals (art. 5.28 to 5.30). Unrealised gains and losses count. For a dwelling within art. 5.20, use this year’s statutory value at the start and next year’s at the end, with the art. 5.31 improvement adjustment. An intermediate date uses the statutory daily interpolation of those values, not an unqualified market valuation. Special let-property, foreign-dwelling or leasehold valuation is not computed here. Check this point with one of our partner accountants.
- **Own-use property.** From 2026 include the annual economic rental value, apportioned by whole days available for own use. A part let to others, under construction, or unusable through fire or rebuilding is not available for own use for this purpose (art. 5.27a).
- **Cash-flow reconciliation.** In the net-asset movement subtract statutory deposits and add statutory withdrawals at their transaction-date values (arts. 5.28–5.30). Reconcile received income, reinvestment and private withdrawals so each receipt is counted once; do not simply add bank-balance growth to the same interest again.
- **No allowance, no costs, no carry-forward.** The tax-free allowance does not apply. Costs are not deductible (for example dealing costs on shares, or maintenance on a second home). Two exceptions: interest paid on a box 3 debt, and an investment in a second home that raised its WOZ value and was reported to the municipality. The deemed-route debt threshold also does not apply to actual return (art. 5.26(3)). Ordinary maintenance is not a deposit; qualifying dwelling improvements adjust the year-end value under art. 5.31(3), rather than being a general expense deduction. Gains and losses across assets are netted within the year; a negative total becomes nil and cannot be carried to another year (Belastingdienst, belastingberekening 2026).
- **Assets bought during the year count.** The deemed return looks only at 1 January; the actual return includes assets bought or sold during the year.
- **Special assets and attribution.** Check art. 5.26 before carrying a deemed-route exemption into actual return; green investments and the specified art. 5.10 exemptions have different treatment. Minority-child attribution, disputed exemptions and special property valuations are not computed here. Check this point with one of our partner accountants.
- **Coming system.** As checked on 30 November 2026, bill 36.748 remains before the Eerste Kamer; the Tweede Kamer adopted it on 12 February 2026. A changing bill (novelle 37.053) was introduced on 3 November 2026. Entry into force is to be set by royal decree; 1 January 2028 is the stated target, not a guaranteed operative date. The proposed new system is not the 2026 counter-evidence method. Do not substitute it for the current deemed/actual comparison. [Eerste Kamer dossier](https://www.eerstekamer.nl/wetsvoorstel/36748_wet_werkelijk_rendement_box).

## Deadlines and filing

- **Return date.** File by the date in the invitation to file (aangiftebrief). The Belastingdienst says this is usually 1 May. The grant and its stated deadline control. The page about the 2025 return says a granted extension gives four extra months; this is not a promise of 1 September 2027 for the 2026 return. For a 2025 invitation due 1 May 2026 the request deadline was 1 May 2026 ([Belastingdienst, uitstel](https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/kan-ik-nog-uitstel-aanvragen-belastingaangifte)).
- **Non-residents** file online in Mijn Belastingdienst or on the paper C form. Without an invitation, they must still file if the remaining tax due is above the assessment threshold (€57 for 2025; €58 for 2026, Toelichting 2026 ch. 29). The authority permits filing up to five years back, including the 2025 return until 31 December 2030; that outer limit does not postpone an invitation deadline. Prior provisional assessments can remove the assessment threshold, so do not use €58 as a universal no-filing exemption ([Belastingdienst, buitenlands belastingplichtig](https://www.belastingdienst.nl/wps/wcm/connect/nl/buitenland/content/buitenlands-belastingplichtig-hoe-doe-ik-aangifte-inkomstenbelasting)). The currently published 2025 non-resident extension page permits the signed postal form or BelastingTelefoon Buitenland, before the individual deadline; establish the channel and granted deadline for the actual year. Until then do not treat a request as a grant. Check this point with one of our partner accountants.
- **Actual return, 2025 onwards.** It is part of the income tax return. When box 3 assets exceed the tax-free allowance, the online return asks whether the taxpayer wants to give the actual return. Giving it is optional; the Belastingdienst then computes both and uses the lower ([Belastingdienst, werkelijk rendement in aangifte](https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/werkelijk-rendement-belastingaangifte)).
- **Actual return, 2024 and earlier.** Use the form "Opgaaf werkelijk rendement" through the authority’s year-specific route. The forms for 2017–2019 are not in Mijn Belastingdienst; use its linked instructions for those years. For 2021 to 2024 it can be filed without a letter; for 2017 to 2020 only after a letter, and all those letters have been sent ([Belastingdienst, opgaaf zonder brief](https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/zonder-brief-formulier-opgaaf-werkelijk-rendement-invullen)). Supporting documents may follow within 6 weeks of sending the separate form (art. 5.25(7)); that separate-form rule does not apply where the inspector requests these data as part of the income-tax return invitation (art. 5.25(8)).
- **Provisional assessment 2026.** The 2026 provisional assessment uses only the deemed return; the actual return is applied in the 2026 return.

## Penalties and interest

- **Late return:** reminder, then a demand with 10 working days; after that a default penalty of €469, rising to €6,709 for repeat lateness ([Belastingdienst, te laat aangifte](https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/wat-gebeurt-er-als-ik-geen-aangifte-doe-of-te-laat-of-onvolledig)). For a living taxpayer these are policy amounts, not automatic fines without the statutory/default conditions; no penalty is imposed where all fault is absent. The legal maximum is AWR art. 67a; see [nl-cross-border](nl-cross-border.md).
- **Tax interest (belastingrente):** may run from 1 July following the tax year, subject to the assessment type, timely conforming return/request and statutory exceptions ([AWR art. 30fc](https://wetten.overheid.nl/BWBR0002320/2026-01-01/0)). The 5% rate applies from 1 January 2026, not automatically to an interest period in 2027. A specific accrual period, cap, refund entitlement or collection-interest amount is not established here. Check this point with one of our partner accountants. See [nl-cross-border](nl-cross-border.md).
- **Wrong actual-return figures:** a too-low assessment caused by intent or gross negligence may attract an AWR art. 67e penalty: the ordinary ceiling is 100% of its statutory base, but **300% for the Box 3 portion**, not 100%. Losses and carried personal deductions can affect that base. The actual penalty is not automatically the ceiling ([AWR art. 67e](https://wetten.overheid.nl/BWBR0002320/), [Belastingdienst penalties](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/boete); see [nl-cross-border](nl-cross-border.md)).

## Cross-border points

- **Pensioner living abroad.** If the Netherlands has the taxing right, a Dutch AOW or pension paid to a non-resident not liable for Dutch national insurance uses the 8.10% tax rate in the applicable first band; it does not automatically carry the resident 17.85% combined rate. Whether the Netherlands may tax a private pension depends on the treaty; see [nl-cross-border](nl-cross-border.md).
- **Tax part example.** A full under-AOW labour credit of €5,300 has a tax part of €5,300 × 8.10/35.75 = €1,200.84. This is unrounded proportional arithmetic, not a final rounded credit or the total entitlement. The employee may also qualify for IACK and insured-scheme premium parts; check eligibility and any statutory rounding before filing. Check this point with one of our partner accountants.
- **Qualifying test includes foreign wealth.** Large foreign savings can break the 90% test even when all work income is Dutch: the Belastingdienst example has €50,000 Dutch wages and €6,000 deemed foreign box 3 benefit, 89.3% in the Netherlands, so not qualifying.
- **Social security.** Establish applicable insurance separately from income-tax residence. No individual allocation under the EU/EEA/Swiss coordination rules, including Regulation (EC) 883/2004, is established here. Check this point with one of our partner accountants. See see [nl-cross-border](nl-cross-border.md) and [nl-social-contributions](nl-social-contributions.md).
- **Box 3 for non-residents** covers only Dutch real estate, rights relating to it, and non-security, non-employment profit rights in a business managed in the Netherlands, to the extent not taxed in box 1 or box 2, less related debts (art. 7.7); the actual-return comparison applies to that Dutch asset/debt set (art. 7.7(5)). A part-year Dutch asset position requires art. 7.7(4) time apportionment; do not apply an unproved migration-year result from this Guide. Check this point with one of our partner accountants.

## Worked examples

### Example 1: a single pensioner born in 1955 with €30,000 AOW and pension

She was born in 1955, reached AOW age before 2026, lives alone in the Netherlands and receives the single AOW benefit. In 2026 her AOW plus occupational pension totals €30,000. No other income, no deductions. Assume full-year Dutch residence, Anw/Wlz liability throughout 2026, no fiscal partner, no treaty relief and no other credits. The original inputs are unchanged.

1. Box 1: all €30,000 is in the first band. Tax and premiums: €30,000 × 17.85% = €5,355.00.
2. General credit at AOW age: €1,556 − 3.195% × (€30,000 − €29,736) = €1,556 − €8.43 = €1,547.57.
3. Labour credit: nil. Pension and AOW are not work income.
4. Ouderenkorting: verzamelinkomen €30,000 is below €46,002, so €2,067 in full.
5. Alleenstaande ouderenkorting: she gets the single AOW benefit, so €540.
6. Total credits €4,154.57. Tax and premiums after credits: €5,355.00 − €4,154.57 = €1,200.43, before the return's rounding. The SVB and pension fund will have withheld wage tax during the year; the return reconciles the two. The income-dependent Zvw health contribution is separate.

```oa-check
name: Single pensioner born 1955, AOW and pension EUR 30,000 (2026 box 1)
inputs:
  income: 30000
steps:
  - box1: income * 0.1785
  - general_credit: max(1556 - 0.03195 * max(income - 29736, 0), 0)
  - elderly_credit: max(2067 - 0.15 * max(income - 46002, 0), 0)
  - single_elderly_credit: 540
  - credits: general_credit + elderly_credit + single_elderly_credit
  - tax_after_credits: round(box1 - credits, 2)
expected:
  box1: 5355.00
  general_credit: 1547.5652
  credits: 4154.5652
  tax_after_credits: 1200.43
```

### Example 2: €300,000 of savings and investments, deemed against actual return

A single resident holds on 1 January 2026: €100,000 in bank accounts and €200,000 in listed shares. No debts, no partner, no personal deductions. During 2026 the bank pays €1,200 interest, the shares pay €3,000 dividends (both paid out and spent), and the share prices rise so the portfolio is worth €202,000 on 31 December with no purchases or sales. Dealing and custody costs of €400 are not deductible.

**Deemed route.**

1. Deemed return: €100,000 × 1.28% + €200,000 × 6.00% = €1,280 + €12,000 = €13,280.
2. Base (rendementsgrondslag): €300,000. Taxable base after allowance: €300,000 − €59,357 = €240,643.
3. Deemed benefit: €13,280 × €240,643 / €300,000 = €10,652.46. This is the statutory unrounded ratio method; do not replace it with a rounded percentage as a new rule. The final assessment may round monetary components.
4. Tax: 36% × €10,652.46 = €3,834.89.

**Actual route.**

1. Regular benefits: €1,200 interest + €3,000 dividends = €4,200.
2. Capital growth: shares €202,000 − €200,000 = €2,000. Reconcile the interest and dividends as receipts and the paid-out/spent amounts as cash movements under arts. 5.29–5.30. They do not create a second capital gain; the separate share-price movement is €2,000. The €400 costs remain non-deductible, and a private cash withdrawal to pay them is not another loss.
3. Actual return €6,200. No allowance and no cost deduction. Tax: 36% × €6,200 = €2,232.00.

The actual return (€6,200) is below the deemed benefit (€10,652.46), so box 3 income is €6,200 (art. 5.25(1)). Illustrative saving against this provisional deemed calculation: €1,602.89; this is not a final 2026 assessment. The bank rate of 1.28% is provisional; the final 2026 percentage is set early in 2027 and changes the deemed side.

```oa-check
name: Box 3 EUR 300,000, deemed versus actual return (2026)
inputs:
  bank: 100000
  shares: 200000
  allowance: 59357
  interest: 1200
  dividends: 3000
  shares_end: 202000
steps:
  - deemed_return: bank * 0.0128 + shares * 0.06
  - base: bank + shares
  - taxable_base: max(base - allowance, 0)
  - deemed_benefit: round(deemed_return * taxable_base / base, 2)
  - tax_deemed: round(deemed_benefit * 0.36, 2)
  - actual_return: max(interest + dividends + (shares_end - shares), 0)
  - box3_income: min(actual_return, deemed_benefit)
  - tax_final: round(box3_income * 0.36, 2)
  - saving: tax_deemed - tax_final
expected:
  deemed_return: 13280
  taxable_base: 240643
  deemed_benefit: 10652.46
  tax_deemed: 3834.89
  actual_return: 6200
  tax_final: 2232.00
  saving: 1602.89
```

## Ask the client first

1. Date of birth, and the month AOW age was or will be reached. Born before 1 January 1946 changes the first band.
2. Does the client receive the single or the couple AOW benefit, and is there a fiscal partner? This decides the alleenstaande ouderenkorting and the payout rules.
3. Does the client still have work income (wages, profit, freelance) after AOW age? That earns the AOW-age labour credit.
4. For a non-resident: country of residence, Dutch income, world income including foreign savings and investments (for the 90% test), and whether they are insured for Dutch national insurance.
5. For box 3: values of every asset and debt on 1 January and 31 December, all interest, dividends and rent received, interest paid, and every purchase, sale, deposit and withdrawal during the year with dates.
6. For a second home or let property: the WOZ values for this year and next, and any improvement reported to the municipality.

## Sources

| Source | URL | Read on |
|---|---|---|
| Wet inkomstenbelasting 2001 (official consolidated edition effective 21 February 2026; applicable provisions checked for 2026), arts. 2.7, 2.10, 2.10a, 2.13, 5.2, 5.3, 5.5, 5.25 to 5.31, 7.8, 8.1 to 8.8, 8.10, 8.11, 8.17, 8.18, 10a.22 | https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0011353/2026-02-21_0/xml/BWBR0011353_2026-02-21_0.xml | 2026-11-30 for new special-group provisions; unchanged ordinary rules reused from 2026-11-22 proof and 2026-11-26 XML match |
| Wet financiering sociale verzekeringen (text valid 1 January 2026), arts. 9 to 12 | https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0017745/2026-01-01_0/xml/BWBR0017745_2026-01-01_0.xml | 2026-11-30 |
| Belastingdienst, Box 1 uitleg en tarieven (2026 and 2025, AOW tables) | https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_1/box_1 | 2026-11-30 |
| Belastingdienst, Toelichting 2026, ch. 21 Heffingskortingen. Read for the 2026 tax credits and their payout. | https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/heffingskortingen | 2026-11-30 |
| Belastingdienst, Toelichting 2026, ch. 27 Premie volksverzekeringen. Read for the national insurance premiums. | https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/premie_volksverzekeringen | 2026-11-30 |
| Belastingdienst, Toelichting 2026, ch. 29 Belastingberekening (box 3 and actual return) | https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/belastingberekening | 2026-11-30 |
| Belastingdienst, Toelichting 2026, ch. 30 U woont buiten Nederland. Read for the rules for people living abroad. | https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/u_woont_buiten_nederland | 2026-11-30 |
| Belastingdienst, Berekening box 3-inkomen voorlopige aanslag 2026 | https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/berekening-box-3-inkomen-2026 | Completed 2026-11-22/26 proof reused 2026-11-30 |
| Belastingdienst, Werkelijk rendement in belastingaangifte 2025. Read for claiming the actual box 3 return. | https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/werkelijk-rendement-belastingaangifte | 2026-11-30 |
| Belastingdienst, Opgaaf werkelijk rendement zonder brief. Read for the actual return form. | https://www.belastingdienst.nl/wps/wcm/connect/nl/box-3/content/zonder-brief-formulier-opgaaf-werkelijk-rendement-invullen | 2026-11-30 |
| Belastingdienst, Aangifte als buitenlands belastingplichtige. Read for how a non-resident files. | https://www.belastingdienst.nl/wps/wcm/connect/nl/buitenland/content/buitenlands-belastingplichtig-hoe-doe-ik-aangifte-inkomstenbelasting | 2026-11-30 |
| Belastingdienst, Uitstel aanvragen belastingaangifte 2025. Read for the extension for residents. | https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/kan-ik-nog-uitstel-aanvragen-belastingaangifte | 2026-11-30 |
| Belastingdienst, Uitstel aangifte buitenland. Read for the extension for non-residents. | https://www.belastingdienst.nl/wps/wcm/connect/nl/buitenland/content/uitstel-aanvragen-belastingaangifte-buitenland-hoe-doe-ik-dat | 2026-11-30 |
| Belastingdienst, Te laat of geen aangifte. Read for late or missing returns. | https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/wat-gebeurt-er-als-ik-geen-aangifte-doe-of-te-laat-of-onvolledig | Completed 2026-11-22 proof reused 2026-11-30 |
| Eerste Kamer, Wet werkelijk rendement box 3 (36.748) | https://www.eerstekamer.nl/wetsvoorstel/36748_wet_werkelijk_rendement_box | 2026-11-30 |

Not yet confirmed: the six conflicting monthly AOW first-band rates (April, May, June, October, November, December); exact part-year AOW credits and component/boundary rounding; specific non-resident treaty/partner/migration computations and special property/exemption/child-attribution cases; interest accrual/collection-interest outputs; final 2026 bank/debt percentages and the individual 2026 return deadline. These are specific non-usable holds. Do not file an outcome using an unresolved parameter. Check this point with one of our partner accountants. The future Box 3 bill and its commencement are not 2026 law.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `nl-income-tax-special-groups` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/nl-income-tax-special-groups. If neither is available, confirm every figure against the official source pages cited above before relying on it.
