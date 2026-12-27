---
name: se-employee-income-tax
description: "Use for the Swedish personal income tax return (Inkomstdeklaration 1) of an employee or a pensioner for income year 2026, filed in 2027. Covers who must file and the pre-filled return, the 3 May 2027 deadline, municipal tax (2026 average 32.38%, set by each kommun), state tax of 20% above SEK 643,000, the basic deduction (grundavdrag) and the higher amount from age 66, the job tax credit (jobbskatteavdrag), the qualifying 7% general pension contribution and its available-tax-limited credit, commuting and other work expense deductions, ROT and RUT credits, capital income at 30% and the deficit credit, the ISK standard income with the new SEK 300,000 tax-free amount, late-filing fees and cost interest. Trigger on: Swedish tax return, deklaration, kvarskatt, grundavdrag, jobbskatteavdrag, allmän pensionsavgift, reseavdrag, ROT, RUT, ISK tax, Sweden pensioner tax. Out of scope: se-income-tax (sole traders), se-social-contributions, sweden-payroll, se-capital-gains, se-cross-border, se-corp"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/se-employee-income-tax"
  jurisdiction: "SE"
  tax_year: "2026"
  last_updated: "2026-12-02"
---

# Sweden: employee and pensioner income tax v0.4 (2026)

This Guide computes income tax for a person whose income is pay, pension and savings, subject to the stated assessment and fee conditions. Business income of a sole trader is in [se-income-tax](se-income-tax.md). Self-employed contributions are in [se-social-contributions](se-social-contributions.md). Monthly withholding and employer contributions are in [sweden-payroll](sweden-payroll.md). Gains on shares and property are in [se-capital-gains](se-capital-gains.md). Moving in or out of Sweden is in [se-cross-border](se-cross-border.md).

## Who this applies to

- People who are unlimited taxable in Sweden throughout 2026 under IL 3 kap. 3 §: resident, habitually present, or formerly resident with essential ties. Skatteverket describes habitual presence as at least six consecutive months, with short interruptions not breaking the stay. The statutory diplomatic exclusions and domestic/treaty exemptions still matter; residence and cross-border classification are in [se-cross-border](se-cross-border.md). This method covers employment income (tjänst), pension and capital income within that population.
- Check every applicable filing trigger under SFL 30 kap. 1 §, not just the salary threshold. Ordinary tjänst/business receipts of at least 42.3% of PBB trigger filing (Skatteverket states SEK 25,042 or more for 2026). The specified special tjänst receipts and passive-business income have a SEK 100 trigger. Capital receipts of at least SEK 200 count subject to the precise third-party-statement exclusions in point 3; persons with limited tax liability have the separate SEK 100 taxable/chargeable-receipt trigger. Filing is also required where the listed property-tax/property-fee, pension-yield-tax or special-pension-cost-tax bases must be established, or a shell-company disclosure must be made. The business/special-income computations themselves remain outside this employee method. [SFL 30 kap. 1 §](https://data.riksdagen.se/dokument/sfs-2011-1244.text)
- Before 15 April after the tax year, SFL 31 kap. 4 § requires Skatteverket to notify individuals/estates presumed liable about received control statements, employer-payee information and other known assessment/pension information. Review that information against all reportable income and deductions; do not assume receipt of a pre-filled document proves completeness. The page actually read for the 2026 filing round (income 2025) permits unchanged approval with e-ID or codes and requires e-ID for changes/additions. For the 2027 round, use its applicable published filing instructions rather than assuming an unchanged interface. [SFL 31 kap. 4 §](https://data.riksdagen.se/dokument/sfs-2011-1244.text) [Dated filing guidance](https://www.skatteverket.se/privat/deklaration)
- Out of scope: active business income, partnership income, close-company (fåmansföretag) dividends under 57 kap. IL, and SINK taxpayers.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Price base amount (prisbasbelopp) | SEK 59,200 | 2026 | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Income base amount (inkomstbasbelopp) | SEK 83,400 | 2026 | same page |
| Average municipal tax rate (kommun plus region) | 32.38%; each kommun and region sets its own rate | 2026 | same page; IL 65 kap. 3 § |
| State tax on earned income | 20% of taxable earned income above SEK 643,000 (skiktgräns) | 2026 | same page; IL 65 kap. 5 § |
| Point where state tax starts (brytpunkt), before the basic deduction | SEK 660,400 if under 66 at the start of the income year; SEK 760,500 if 66 or over then | 2026 | same page |
| Basic deduction, under 66 | SEK 25,100 at low income, at most SEK 45,600, at least SEK 17,400 at high income | 2026 | same page; IL 63 kap. 3 § |
| Basic deduction, 66 or over at 1 January 2026 | SEK 65,800 at low income, at most SEK 179,100, at least SEK 117,500 at high income | 2026 | same page; IL 63 kap. 3 a § |
| General pension contribution (allmän pensionsavgift) | 7% of the qualifying statutory earnings base, subject to the population, expenses, rounding and exclusions below; total base capped at 8.07 income base amounts; at most SEK 47,100 | 2026 | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html; Lag (1994:1744) 2–4 §§; https://data.riksdagen.se/dokument/sfs-1994-1744.text |
| Credit for the pension contribution | 100% rate, limited by available qualifying tax; not a guaranteed refund or automatic zero net contribution | 2026 | IL 67 kap. 4 §; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Job tax credit (jobbskatteavdrag), under 66 | Formula in IL 67 kap. 7 §; flat above 8.08 price base amounts; no phase-out | 2026 | IL 67 kap. 7 § (Lag 2025:1376); https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Earned income credit (skattereduktion för förvärvsinkomst) | SEK 1,500 when taxable earned income is SEK 240,000 or more; 0.75% of the excess over SEK 40,000 between SEK 40,000 and 240,000 | 2026 | IL 67 kap. 46-47 §§; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Commuting to work | SEK 25 per mil (SEK 2.50 per km) by own car; only the part of the year's costs above SEK 15,000 | 2026 | same page; IL 12 kap. 2 and 27 §§; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Other work expenses | Only the residual expense class in IL 12 kap. 2 § has the SEK 5,000 floor; the listed no-floor classes retain their separate eligibility rules | 2026 | https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Tax on capital income | 30% of the statutory taxable capital surplus, after applicable inclusion fractions and deductions | 2026 | IL 65 kap. 7 §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Capital deficit credit | Ordinary deficit: 30% up to SEK 100,000, 21% of the rest. The investor-deduction and qualifying tax-free capital-insurance/PEPP-saving portions retain 30% treatment as specified below | 2026 | IL 67 kap. 10 §; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| ISK standard income | Government borrowing rate at 30 November 2025 (2.55%) plus 1 point = 3.55%, floor 1.25% | 2026 | same page; IL 42 kap. 36 §; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| ISK, capital insurance and PEPP tax-free amount | First SEK 300,000 of the combined capital base | 2026 | same page; IL 42 kap. 48 § (Lag 2024:1132); https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| RUT credit (household services) | Ordinary invoice/eligible-benefit labour base: up to 50%, subject to the full conditions below; simplified-employer mode has its separate base | 2026 | IL 67 kap. 11–19 §§; https://data.riksdagen.se/dokument/sfs-2009-194.text |
| ROT credit (repair, maintenance, extension of qualifying home) | Ordinary invoice/eligible-benefit labour base: up to 30%, subject to ownership, work and payment conditions below | 2026 | IL 67 kap. 11–19 §§; https://data.riksdagen.se/dokument/sfs-2009-194.text |
| ROT and RUT cap | SEK 75,000 combined annual maximum, including at most SEK 50,000 ROT; available-tax restriction also applies | 2026 | IL 67 kap. 19 §; https://data.riksdagen.se/dokument/sfs-2009-194.text |
| Unemployment fund fee credit | 25% of the eligible paid-fee base, subject to the residence, Swedish/foreign-fund and request conditions below | 2026 | IL 67 kap. 49–51 §§; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Burial fee (begravningsavgift) | For persons registered on 1 November before the income year: 0.292% of municipally taxable earned income; Stockholm 0.07%, Tranås 0.285% | 2026 | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Public service fee | At most SEK 1,184 per person a year | 2026 | same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Late filing fee (individual) | Ordinary first charge SEK 1,250 after a missed filing obligation; second and third charges after three and five months, subject to the statutory populations, cure, exceptions and relief below | 2026 | SFL 48/51 kap.; https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Base interest rate on the tax account | 2.5% since 1 December 2024 (cost interest); 17.5% high rate | 2026 | https://www.skatteverket.se/rantapaskattekontot |

## The taxable base

**Earned income (förvärvsinkomst).** Include salary, pension and other taxable employment benefits/receipts under IL 11 kap. 1 §, applying their specific exemptions and valuation rules first. Deduct only independently eligible work expenses. Under IL 12 kap. 2 §, commuting/initial-journey costs are subject to the combined SEK 15,000 floor and residual other expenses to SEK 5,000; the listed business-travel, temporary-work/double-residence, home-journey and other statutory classes are not subject to those monetary floors, but still need their own eligibility analysis. Then sum the relevant tjänst/business surpluses, subtract applicable general deductions and round down to a whole SEK 100 to obtain assessed earned income (fastställd förvärvsinkomst). Deduct the basic deduction and any applicable sea-income deduction in that order to obtain taxable earned income (IL 1 kap. 5 §). Business and specialised sea-income calculations remain with their applicable methods; do not assume gross pay equals every tax or contribution base.

**Commuting.** IL 12 kap. 26 § requires reasonable travel costs and sufficient distance to need transport. For an own car, the ordinary test is at least 5 km between home/work and a demonstrated regular total saving of at least two hours against public transport. The alternative business-use test requires at least 300 mil (3,000 km) a year in business use: at least 160 business-use days allows the work journeys generally; at least 60 business-use days allows the journeys on those business-use days. If public transport is absent, 27 § first paragraph’s distance/time-saving test does not apply; the 26 § reasonable-transport test still matters. For the ordinary own-car branch, deduct SEK 2.50/km plus qualifying road, bridge, ferry and congestion charges, then apply the annual SEK 15,000 floor. Benefit cars follow 29 § rather than the own-car rate. A person forced to use a car because of age, illness or disability has the separate 30 § exception to 27 § first–third paragraphs; do not force that case into the ordinary test/rate. Obtain the actual route, days, business mileage, transport availability and time evidence before claiming a deduction. [IL 12 kap. 26–30 §§](https://data.riksdagen.se/dokument/sfs-1999-1229.text)

**Basic deduction.** Apply the IL 63 kap. 3/3 a § formula to assessed earned income and the price base amount, then round the deduction up to the next whole SEK 100 under 63 kap. 2 §:

- up to 0.99 price base amounts: 0.423 PBB;
- 0.99 to 2.72 PBB: 0.423 PBB plus 20% of income above 0.99 PBB;
- 2.72 to 3.11 PBB: 0.77 PBB;
- 3.11 to 7.88 PBB: 0.77 PBB less 10% of income above 3.11 PBB;
- above 7.88 PBB (SEK 466,496): 0.293 PBB, which is SEK 17,400 after rounding.

A person who was 66 at 1 January 2026 (born 1959 or earlier) adds a special amount from the 12-band table in IL 63 kap. 3 a §. For 2027 the age moves to 67 (the version of 3 a § in force from 1 January 2027). The deduction cannot exceed the earned income (IL 63 kap. 5 §).

**Taxable earned income** is assessed earned income less the basic deduction. For a person unlimited taxable during some part of the year, municipal tax uses the sum of municipal and regional rates of the home municipality. Normally that is where the person was registered on 1 November 2025. If they were resident or habitually present during 2026 but not registered in Sweden on that earlier date, use the first municipality where they were resident or habitually present. For unlimited liability based on essential ties, use the municipality to which those ties were strongest in the preceding year. Confirm the actual population and municipality rather than applying the average by default (IL 65 kap. 3 §). State tax is 20% of taxable earned income above SEK 643,000 for 2026.

**Pension contribution.** Use the insured statutory earnings population incorporated by Act (1994:1744) 3 § and SFB 59 kap.; income-tax residence alone does not establish that population. This is not a flat 7% charge on every receipt taxed as tjänst. Ordinary retirement pension is excluded from work remuneration under SFB 59 kap. 9 §; income-related sickness/activity compensation is separately exempt under Act 4 §. [Pension Act](https://data.riksdagen.se/dokument/sfs-1994-1744.text) [SFB 59 kap.](https://data.riksdagen.se/dokument/sfs-2010-110.text)

For the ordinary covered employee, compute the qualifying employment and other-work bases separately and round each down to SEK 100. In the employment base, deduct the employee’s statutory work costs net of reimbursement only to the extent they exceed SEK 5,000; do not substitute the income-tax commuting deduction for this separate base test. Cap the total at 8.07 income base amounts (SEK 673,038 for 2026), excluding other-work earnings first. Apply 7%, round the contribution to the nearest SEK 100, and round an exact SEK 50 tie down. No contribution is payable below the statutory 42.3%-of-PBB threshold. The former 4 § rule remains relevant under the transition for a working person born in 1937 or earlier: this ordinary contribution worksheet is non-usable for that specific case until a Swedish tax partner confirms the applicable older-rule treatment. Check this point with one of our partner accountants.

The pension-contribution credit is separate. Its rate is 100%, but the credit cannot exceed available municipal/state income tax and property tax/fee; it cannot be offset against the pension contribution itself, and does not guarantee a zero net contribution for every low-income taxpayer. For a person paying their own contribution on other-work income, IL 67 kap. 4 § additionally requires payment within SFL 62 kap. 17 § third paragraph’s period. Under that rule, deemed and proportionally allocated payments matter: later payments count only in the statutory proportion before the end of June in the second year after the tax year, or before the end of the fourth month after the decision month where the contribution is separately decided. That is not simply the ordinary final-tax due date; self-employed cases belong with [se-social-contributions](se-social-contributions.md).

**Job tax credit, under 66.** Apply IL 67 kap. 5–7 §§ only to the qualifying work-income classes and exclusions in 6 §. Taxable pension and social benefits are not made work income merely by being included in tjänst. Work income W is the qualifying surplus, less applicable general and sea-income deductions, rounded down to SEK 100. With GA the basic deduction and K the municipal rate, the statutory formula is:

- W up to 0.91 PBB: (W − GA) × K;
- 0.91 to 3.24 PBB: (0.91 PBB + 38.74% of W between 0.91 and 3.24 PBB − GA) × K;
- 3.24 to 8.08 PBB: (1.813 PBB + 25.1% of W between 3.24 and 8.08 PBB − GA) × K;
- above 8.08 PBB: (3.027 PBB − GA) × K.

Apply the formula as a reduction of available municipal income tax only, in the statutory order; it is not an additional tax or a refundable payment. The top band has no income phase-out. Keep the PBB products through the rate multiplication and state the resulting credit in whole kronor, dropping öre under IL 67 kap. 1 §. A pensioner with no qualifying work income gets no job tax credit.

**Job tax credit, 66 or over at the start of 2026.** Under IL 67 kap. 8 §, use 22% of W when W is at most 1.75 PBB; when 1.75 PBB < W ≤ 5.24 PBB, use 0.2635 PBB plus 7% of the **whole W**, not merely the portion above 1.75 PBB; above 5.24 PBB use 0.6293 PBB. Apply the same qualifying-work-income definition, whole-krona credit rule and municipal-tax limitation. The future age change noted for the enhanced basic deduction is not silently applied to this separate 2026 job-credit formula.

**Capital income.** Bring interest, dividends and gains into the statutory capital computation, applying the proper taxable fraction before calculating 30% of the surplus. Do not treat every cash dividend or disposal gain as fully taxable: share/property classification and the applicable inclusion fractions are in [se-capital-gains](se-capital-gains.md); qualified close-company shares remain outside this method.

**Interest deductions for 2026.** Apply IL 42 kap. 6 a–6 g and 8 §§, not a general deduction for every interest payment. Qualifying property-security loans require an authorised credit institution/mortgage lender; the construction-finance branch also covers a loan intended to become the specified property-secured loan on completion. Securities-backed loans require a qualifying credit institution/securities firm and the specified regulated-market, EEA-MTF or fund-unit security. Pawnbroker loans require the statutory permission, or a corresponding supervised foreign lender. Vehicle/boat acquisition finance requires a business seller and lender, security in the acquired asset, identification of asset and borrower in the agreement and, where required, registration to the borrower/co-borrower in a listed qualifying register. The corresponding ship/aircraft rules are statutory special branches. Foreign lenders must satisfy the applicable equivalent-business/supervision conditions; 6 f also requires an EEA home, an information-exchange treaty state, or an attributable permanent establishment in such a state. Ordinary unsecured consumer or credit-card interest that meets none of these statutory branches is not deductible. Special interest-equivalent amounts and ground rent follow 6 g/8; do not extend the security rule to override those exceptions. Retain the loan agreement, lender jurisdiction/permission and security/purpose evidence before allowing the deduction. Historically, qualifying other interest paid in 2025 retained 50% of the deduction under the older rules under the 2024:1177 transition; this does not extend that half-deduction to 2026. [IL 42 kap. 6 a–6 g/8 §§](https://data.riksdagen.se/dokument/sfs-1999-1229.text)

For the ordinary capital deficit, the credit is 30% up to SEK 100,000 and 21% on the rest. Apply the statutory separate 30% treatment for investor deductions and the qualifying tax-free capital-insurance/PEPP-saving deduction portions before applying the ordinary tiers; confirm usable tax and the statutory order of credits.

**ISK.** The capital base is one quarter of the statutory sum: market values at the beginning of each quarter, qualifying cash payments during the year, and the investment-asset transfers counted by IL 42 kap. 37 §. Apply 38–41 §§ before finalising it. Ordinary returns credited inside the account, disposal proceeds of the specified account assets, transfers from another own ISK and the specified currency conversions are not cash contributions under 39 §; 40 § separately adjusts transfers that straddle a quarter opening. Screen non-investment assets and the statutory exceptions, rather than treating every bank credit as a contribution. Each valuation/payment/transfer counts only if the holder is unlimited taxable at that event.

Standard income is the verified base times 3.55% for 2026 (statutory floor 1.25%). The deduction is capped at 300,000 × 3.55% = SEK 10,650 for the combined ISK/capital-insurance/PEPP population, with ISK applied first; 150,000 was the historical 2025 level. Apply the holder and death-year rules before allocating a mixed-product deduction. Ordinary qualifying ISK returns are not separately included and associated expenses/losses are not deducted, but 42 § excludes specified non-investment assets, deemed disposals and high-rate cash interest from that treatment. Such exception cases need the specific capital-gains/cross-border analysis before claiming exemption. [IL 42 kap. 36–48 §§](https://data.riksdagen.se/dokument/sfs-1999-1229.text)

**Order of credits** (IL 67 kap. 2 §): sea-income credit where applicable, pension contribution, job tax credit, sickness/activity compensation, earned-income credit, regional credit, capital deficit, household work, green technology, gifts and a-kassa fees, in that order. State each credit in whole kronor with öre dropped. Job/sickness, regional and earned-income credits in the specified statutory provisions offset municipal income tax only; other reductions follow the statutory municipal/state/property-tax limits. Unused tax capacity is not a cash refund. The earned-income credit requires taxable earned income above SEK 40,000; it is 0.75% of the excess up to SEK 240,000 and SEK 1,500 thereafter. Apply the separate 67 kap. 48 § part-year rule where necessary. A-kassa credit is 25% of eligible paid Swedish fees; equivalent foreign fees must be requested under 50 §, with the residence/income population in 49 § checked first.

**Fees and the final assessment.** Burial fee follows registration on 1 November 2025 and is based on municipally taxable earned income: 0.292% ordinarily, 0.07% in Stockholm and 0.285% in Tranås. Church fee requires Church of Sweden membership on that date; establish the actual applicable parish rate, including a non-territorial parish where relevant. Under the Public Service Act 5 kap. 3–6 §§, public-service liability requires unlimited liability under IL 3 kap. 3–5 §§ and age 18 at the start of the tax year. The fee is 1% of taxable earned income, with the base capped at 1.42 income base amounts; Skatteverket publishes a 2026 maximum of SEK 1,184. The death-year rule continues through that year and applies to the estate for it. Apply these conditions before including the fee. These fees are excluded from both original examples, so their income-tax subtotals are not complete final assessments or amounts to pay. [Church-fee guidance](https://www.skatteverket.se/privat/skatter/arbeteochinkomst/askattsedelochskattetabeller/kyrkoavgift) [Public-service guidance](https://www.skatteverket.se/privat/skatter/arbeteochinkomst/askattsedelochskattetabeller/publicserviceavgift.4.22501d9e166a8cb399f31dd.html) [Public Service Act 5 kap. 3–7 §§](https://data.riksdagen.se/dokument/sfs-2025-986.text)

## From the workpaper to the assessed balance

Do not treat an income-tax subtotal as kvarskatt. SFL 56 kap. 6–9 §§ require the applicable taxes/fees and reductions to be established, then reconcile the assessment with deducted A-tax and other qualifying paid/transferred tax and the statutory additions, including preliminary household/green-technology relief and any applicable penalties. Confirm the final assessment and actual tax-account balance before reporting an amount to pay or refund. Neither original example supplies all those facts. The selected clauses do not establish a general assessment-rounding rule, so no fractional workpaper result below is presented as an assessed charge. [SFL 56 kap. 6–9 §§](https://data.riksdagen.se/dokument/sfs-2011-1244.text)

## Deadlines and filing

- Return for income year 2026: due 2 May 2027 (SFL 32 kap. 1 §). 2 May 2027 is a Sunday, so filing on Monday 3 May 2027 is on time (Lag (1930:173) 2 §).
- **Early payment to avoid ordinary residual-tax interest:** where the calendar-year final-tax reconciliation shows tax payable, interest normally starts on 13 February 2027. SFL 65 kap. 4 § excludes interest on up to SEK 30,000 from 13 February through 3 May 2027. Thus pay the excess over SEK 30,000 by 12 February 2027 and the remaining ordinary interest-bearing amount by 3 May 2027 to avoid that pre-due-date interest. First subtract the special fees and listed pension-yield tax required by 65 kap. 6 §. These are interest-avoidance dates, not the final payment deadline; an actual extension or other special decision requires its own rule. [SFL 65 kap. 4/6 §§](https://data.riksdagen.se/dokument/sfs-2011-1244.text)
- Final tax due: for the ordinary final-tax calculation, use the first statutory due date after 90 days from the decision (SFL 62 kap. 8–9 §§), not simply decision date plus 90 days. The due-date list is 17/26 January; 12/26 February–July; 12/17/26 August; 12/26 September–November; and 12/27 December, subject to applicable non-working-day rules and a specific Skatteverket decision. Reassessment/court and other listed decisions have their separate 30-day rules and statutory minimum-date safeguards; use the actual decision, not an assumed date.
- **ROT and RUT.** Check the qualifying labour, payer and home first: the taxpayer must be 18 by year end and meet the residence/income test; the work must relate to the taxpayer’s or their Swedish-resident parent’s household, in a qualifying EEA home, and not be performed by the taxpayer or a relative. ROT additionally requires the ownership/tenant-owner and responsibility conditions in 13 a/13 b §§. Check the exclusions for insurance/public support, green-technology relief, the specified early-year new-house extension and other excluded services. Material, equipment and travel are outside the eligible labour base. For the ordinary invoice model, the contractor must have F-tax at agreement or payment; a qualifying foreign contractor has the equivalent tax-control-document branch. Pay electronically through the statutory payment-service-provider trail. The contractor applies after the work is performed and the buyer has paid; the signed electronic request is normally due by 31 January after the payment year, subject to the ordinary statutory weekend/holiday rule. Payment date determines the tax year in this model. Act (2009:194) 7 § caps the RUT refund at the buyer’s paid labour amount and ROT at 3/7 of that amount; equivalent to 50% and 30% of total eligible labour consideration. Combined annual relief is at most SEK 75,000, including at most SEK 50,000 ROT, and is limited by available tax. Household-work benefits and an A-tax worker reported through a simplified employer return have their separate bases/procedures; electronic payment is not indiscriminately required under every mode. Confirm the preliminary relief against the return. [IL 67 kap. 11–19 §§](https://data.riksdagen.se/dokument/sfs-1999-1229.text) [Procedure Act 6–9/17 §§](https://data.riksdagen.se/dokument/sfs-2009-194.text)

## Penalties and interest

- **Late filing:** the ordinary individual income-return fee is SEK 1,250; for a filing duty without an order, a second fee follows after three months and a third after a further two months. A return too deficient to support assessment does not count as filed. A person resident or habitually staying abroad on the due date is protected from this fee if filing by 31 May; that does not change the ordinary filing deadline. An unsigned-return fee requires a signature order and non-compliance with it. Full/partial relief under 51 kap. 1 § must also be considered. [SFL 48 kap. 1–4/6–7 §§](https://data.riksdagen.se/dokument/sfs-2011-1244.text)
- **Tax surcharge:** for a qualifying incorrect statement, the ordinary final-tax rate is 40% of the tax that would not have been assessed if the statement were accepted. An incorrect statement must meet 49 kap. 4–5 §§; sufficient disclosed/approved facts for a correct decision, or an obviously unusable statement, are not treated as incorrect under 5 §. The 10 § exclusions include qualifying reconciliation information available within one year after the tax year, a qualifying voluntary correction, and an insignificant tax amount. A correction linked to an announced general check must also satisfy the statutory timing test; an amendment is not automatically voluntary. A wrong-year/period final-tax error has the separate 10% rate under 13 §. A falsely created unused deficit has the quarter-deficit base under 14 § rather than an assumed immediate tax-loss base. Do not apply 40% indiscriminately to every error. [SFL 49 kap. 4–5/10–14 §§](https://data.riksdagen.se/dokument/sfs-2011-1244.text)

- **Relief:** Skatteverket must grant full or partial relief from a special fee where charging it in full would be unreasonable. The assessment particularly considers age/health/similar causes, a mistaken rule/fact assessment, misleading control or employer-payee information, disproportionality, or an unreasonably long authority delay not attributable to the person. No case here establishes that a relief ground is actually satisfied. [SFL 51 kap. 1 §](https://data.riksdagen.se/dokument/sfs-2011-1244.text)
- **Interest:** ordinary cost interest uses the statutory base rate. The actually read Skatteverket guidance shows a 2.5% base and 17.5% high rate since 1 December 2024; those rates can change and are not a guarantee for 2027. If tax/fees are unpaid on time, interest starts the day after the due date at base plus 15 percentage points through the day the enforcement/security-enforcement referral decision is registered at Kronofogden; afterwards the base rate applies (SFL 65 kap. 13 §). Calculate from the actual tax-account balance and applicable dates; cost interest is not deductible. [Interest guidance](https://www.skatteverket.se/rantapaskattekontot)

## Cross-border points

- For a person unlimited taxable for only part of 2026, the ordinary part-year basic deduction is one twelfth of 0.293 PBB for each calendar month or part-month of unlimited liability, not a prorating of the ordinary income-band or enhanced annual deduction. If all or almost all worldwide earned surplus is Swedish, apply the full 3/3 a § rules instead (IL 63 kap. 4 §). Under 67 kap. 9 §, the job credit is one twelfth of the otherwise applicable full-year credit per month or part-month of unlimited liability, unless all or almost all worldwide earned surplus is Swedish.
- A person with limited tax liability within IL 3 kap. 18 § first paragraph 1, 2 or 3 has the basic deduction under 63 kap. 3/3 a/5 §§ only if all or almost all worldwide earned surplus is Swedish. The SINK/A-SINK election and credit eligibility are separate conditions; do not turn an election into unlimited residence (IL 63 kap. 2 §).
- For ISK, test unlimited liability at each valuation, contribution and transfer event under 42 kap. 37/40/41 §§; the rule does not simply count or exclude whole quarters.
- SINK, the expert relief and treaty relief are in [se-cross-border](se-cross-border.md).

## Worked examples

### Example 1: employee on SEK 600,000, average municipal rate

Anna is 40, works in Sweden all year for SEK 600,000 and has no other income or deductions. Her kommun charges the 2026 average of 32.38%.

This illustrative workpaper is conditional on the ordinary insured employee population described above; it does not determine social-security coverage or the omitted fee facts.

- Basic deduction: income is above 7.88 PBB, so 0.293 × 59,200 = 17,345.60, rounded up to SEK 17,400.
- Taxable earned income: 600,000 − 17,400 = SEK 582,600. It is below SEK 643,000, so no state tax.
- Municipal tax: 582,600 × 32.38% = SEK 188,645.88.
- Pension contribution: 7% × 600,000 = SEK 42,000, credited back in full.
- Job tax credit: income is above 8.08 PBB, so (3.027 × 59,200 − 17,400) × 32.38% = 52,390.32, given as SEK 52,390.
- Earned income credit: SEK 1,500.
- Income-tax workpaper subtotal before burial, church and public-service fees and the final assessment: 188,645.88 + 42,000 − 42,000 − 52,390 − 1,500 = SEK 134,755.88. This is not a charged/payable final-tax amount. The examples do not supply all fee facts, and no separate assessment-rounding rule is inferred here.

```oa-check
name: Employee income-tax workpaper subtotal, SEK 600,000 pay, average municipal rate 2026
inputs:
  pay: 600000
  pbb: 59200
  municipal_rate: 0.3238
  skiktgrans: 643000
steps:
  - basic_deduction: ceil(0.293 * pbb / 100) * 100
  - taxable_earned: pay - basic_deduction
  - municipal_tax: taxable_earned * municipal_rate
  - state_tax: max(taxable_earned - skiktgrans, 0) * 0.20
  - pension_contribution: pay * 0.07
  - pension_credit: pension_contribution
  - job_credit: floor((3.027 * pbb - basic_deduction) * municipal_rate)
  - earned_income_credit: 1500
  - income_tax_subtotal: municipal_tax + state_tax + pension_contribution - pension_credit - job_credit - earned_income_credit
expected:
  basic_deduction: 17400.00
  taxable_earned: 582600.00
  municipal_tax: 188645.88
  state_tax: 0.00
  pension_contribution: 42000.00
  job_credit: 52390.00
  income_tax_subtotal: 134755.88
```

### Example 2: ISK with a capital base of SEK 800,000

Erik has one ISK. The four quarterly values plus deposits average SEK 800,000. He has no capital insurance or PEPP, and no other capital income.

- Standard income: 800,000 × 3.55% = SEK 28,400.
- Tax-free deduction: at most 300,000 × 3.55% = SEK 10,650.
- Taxable capital income: 28,400 − 10,650 = SEK 17,750.
- Tax at 30%: SEK 5,325. That is 1.065% of the SEK 500,000 above the tax-free amount.
- The edge case: had the base been SEK 300,000 or less, the deduction would equal the standard income and no tax would be due.

```oa-check
name: ISK capital base SEK 800,000, income year 2026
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

## Ask the client first

1. Date of birth. At 66 by 1 January 2026 (born 1959 or earlier), the higher basic deduction and the older job tax credit apply.
2. The kommun where they were registered on 1 November 2025, and whether they belong to the Church of Sweden.
3. Did they live in Sweden all of 2026? If not, how much of their earned income was Swedish.
4. Commuting: distance, days, car or public transport, and the time saved by car.
5. Savings: ISK, capital insurance and PEPP balances; sales of shares or funds outside an ISK; loan interest paid.
6. ROT or RUT work paid in 2026, with invoices showing the credit already given.

## Sources

The 23 October dates below preserve the original completed review record. The selected 2 December readings are listed separately: they do not represent a full reread of each instrument, and displayed future versions are not applied to 2026. Current amounts guidance supports its own published 2026 facts. The declaration page actually read concerns the 2026 filing round for income 2025, not a confirmed 2027 interface.

| Source and actual scope | Official URL | Read date / record |
|---|---|---|
| Original income-tax, pension, procedure, time-limit and Skatteverket review scopes recorded in the previous edition | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-10-23; prior scope record retained |
| IL: selected full clauses 1:5/13, 3:3/7/8/18, 11:1, 12:2/26–30, 42:6a–8/15a/36–48, 63:2–5, 65:3/5/7, 67:1/2/4–19/46–51 and the relevant printed transitions; current and future versions distinguished | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-12-02 |
| General Pension Contribution Act 2–4 and printed transitions; first limited read and disclosed same-original follow-on for complete 3–4 | https://data.riksdagen.se/dokument/sfs-1994-1744.text | 2026-10-23 original record; 2026-12-02 selected full clauses |
| Social Insurance Code: selected full 59:1–13/22–31 for the incorporated earnings population; not the whole Code | https://data.riksdagen.se/dokument/sfs-2010-110.text | 2026-12-02 |
| SFL: selected full filing, assessment, special-fee and payment provisions in 30:1, 31:4, 32:1–2, 48, 49, 51:1, 56:4/6–10, 62:4/8/9/17 and 65:3–7/13 | https://data.riksdagen.se/dokument/sfs-2011-1244.text | 2026-10-23 original record; 2026-12-02 selected full clauses |
| Time Act 2: ordinary weekend/holiday rule, with the printed criminal-procedure version distinction retained | https://data.riksdagen.se/dokument/sfs-1930-173.text | 2026-10-23 original record; 2026-12-02 |
| Skatteverket: selected complete 2026 amounts/population paragraphs used above, including the later selected burial, breakpoint, commuting and filing-threshold paragraphs | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html | 2026-10-23 original record; 2026-12-02 selected scopes |
| Skatteverket: residence, six-month habitual stay and short interruptions, domestic/treaty exceptions | https://www.skatteverket.se/privat/skatter/arbeteochinkomst/sabeskattasdinlon/skattskyldighet.4.65fc817e1077c25b8328000206.html | 2026-12-02 |
| Skatteverket: current tax-account interest rates, variable-rate qualification and daily calculation; not a confirmed future personal calendar | https://www.skatteverket.se/rantapaskattekontot | 2026-10-23 original record; 2026-12-02 selected paragraphs |
| Skatteverket: declaration 2026 (income 2025), approval/change and agent paragraphs only | https://www.skatteverket.se/privat/deklaration | 2026-10-23 original record; 2026-12-02 dated scope |
| Skatteverket: household-work cap and invoice procedure | https://www.skatteverket.se/privat/fastigheterochbostad/rotochrutarbete.4.2e56d4ba1202f95012080002966.html | 2026-10-23 original record; 2026-12-02 selected paragraphs |
| Household Procedure Act: full selected 1–3/6–9/17 and printed transitions; invoice-model rate derivation and claim conditions | https://data.riksdagen.se/dokument/sfs-2009-194.text | 2026-12-02 |
| Skatteverket: Church of Sweden membership date and non-territorial parish | https://www.skatteverket.se/privat/skatter/arbeteochinkomst/askattsedelochskattetabeller/kyrkoavgift | 2026-12-02 |
| Public Service Act: selected full 5:3–7 and applicable transitions, including exact age-at-year-start, unlimited-liability population, base/cap and death year | https://data.riksdagen.se/dokument/sfs-2025-986.text | 2026-12-02 |
| Skatteverket: 2026 public-service maximum and printed base/eligibility paragraphs; statutory age boundary supplied separately above | https://www.skatteverket.se/privat/skatter/arbeteochinkomst/askattsedelochskattetabeller/publicserviceavgift.4.22501d9e166a8cb399f31dd.html | 2026-12-02 |

## Facts and special cases still required

Not yet confirmed: the actual client municipality/parish, insurance position, paid fees, eligible work, loan/security documents, account events and tax-account decision. An average church rate is not supplied. The working-person case born in 1937 or earlier is outside the ordinary pension worksheet pending the specific Swedish tax-partner confirmation described above. Unknown client eligibility is not established by these examples. Interest rates can change before 2027; use the rate actually in force, and follow the applicable 2027 filing instructions when available without treating the dated 2026 interface as proof of that future interface.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-02. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `se-employee-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/se-employee-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
