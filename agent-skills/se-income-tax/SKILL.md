---
name: se-income-tax
description: "Use for Swedish personal income tax for income year 2026 (return filed in 2027), with the full computation for a sole trader (enskild firma, enskild näringsidkare). Covers municipal and regional tax (2026 average 32.38%), state tax of 20% above the SEK 643,000 skiktgräns, the basic deduction (grundavdrag) and the higher amount from 66, the job tax credit (jobbskatteavdrag), the 7% pension contribution and its credit, capital income at 30%, ISK standard income, capital-insurance yield tax and the conditional SEK 300,000 combined deduction, ROT and RUT, business income on the NE form (schablonavdrag for egenavgifter, räntefördelning, expansionsfond, depreciation, home office, representation), F-tax instalments, the 2 May deadline (3 May 2027), final tax dates, late-filing fees, tax surcharge and cost interest. Trigger on: Swedish income tax, kommunalskatt, statlig inkomstskatt, grundavdrag, jobbskatteavdrag, NE-bilaga, enskild firma, F-skatt, ISK, rot, rut, kvarskatt. Out of scope: se-em"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/se-income-tax"
  jurisdiction: "SE"
  tax_year: "2026"
  last_updated: "2026-12-02"
---

# SE Income Tax

This Guide sets out Swedish income tax for income year 2026 and a conditional sole-trader workpaper. The income-tax subtotals below exclude stated fees and do not determine the final assessment or tax-account balance. The return of a person with only pay and pension is worked in [se-employee-income-tax](se-employee-income-tax.md). Self-employed contributions (egenavgifter) in detail are in [se-social-contributions](se-social-contributions.md). Monthly withholding is in [sweden-payroll](sweden-payroll.md). Gains on shares and homes are in [se-capital-gains](se-capital-gains.md). Dividends from a close company are in [se-closely-held-company-312](se-closely-held-company-312.md). Companies are in [se-corporate-tax](se-corporate-tax.md). Moving in or out is in [se-cross-border](se-cross-border.md).

## Who this applies to

- Individuals with unlimited Swedish tax liability under IL 3 kap. 3 §: resident, habitually present, or formerly resident with essential ties, subject to the statutory exclusions and applicable domestic/treaty exemptions. The attributed six-month habitual-stay guidance is not the whole residence test; classify the actual position through [se-cross-border](se-cross-border.md).
- Sole traders (enskild näringsidkare). Classify active and passive business under IL 2 kap. 23 § before applying contributions or work-income credits: real work in the business matters, and independently carried business outside the EEA is statutorily passive for that classification. Do not infer insurance coverage, contribution liability or a work credit merely from income-tax residence or a business surplus.
- Apply every filing trigger in SFL 30 kap. 1 §: the ordinary tjänst/business 42.3%-of-PBB threshold (Skatteverket states SEK 25,042 for 2026), specified special/passive income of SEK 100, capital receipts of SEK 200 subject to the precise control-statement exclusions, limited-liability receipts of SEK 100, and the listed tax/fee-base or shell-company-disclosure cases. When a return is required, SFL 31 kap. 2–3 §§ require the relevant income/cost and assessment information. This method computes the business surplus; it does not certify every NE field or a bank-statement classification without its supporting facts.
- Out of scope here: aktiebolag (the owner's dividends and salary go to se-closely-held-company-312 and sweden-payroll), partnerships (handelsbolag, kommanditbolag), which allocate income between partners under their own rules, and SINK taxpayers.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Price base amount (prisbasbelopp, PBB) | SEK 59,200 | 2026 | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Income base amount (inkomstbasbelopp) | SEK 83,400 | 2026 | same page |
| Municipal plus regional tax | Apply the actual IL 65 kap. 3 § home-municipality population and fallback rules below. Average 32.38%; original Stockholm example uses components 18.22% + 12.33%, excluding burial/church fees | 2026 | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html ; https://skatteverket.entryscape.net/rowstore/dataset/c67b320b-ffee-4876-b073-dd9236cd2a99?%C3%A5r=2026&kommun=STOCKHOLM |
| State tax on earned income | 20% of taxable earned income above SEK 643,000 (skiktgräns), every age | 2026 | IL 65 kap. 5 §; same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Brytpunkt (income before the basic deduction where state tax starts) | SEK 660,400 under 66; SEK 760,500 from 66 | 2026 | same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Basic deduction, under 66 at 1 January 2026 | SEK 25,100 at low income, at most SEK 45,600, at least SEK 17,400; band formula in IL 63 kap. 3 § | 2026 | IL 63 kap. 3 §; same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Basic deduction, 66 or over at 1 January 2026 (born 1959 or earlier) | 3 § amount plus the special amount in IL 63 kap. 3 a §: SEK 65,800 at low income, at most SEK 179,100, at least SEK 117,500 | 2026 | IL 63 kap. 3 a § (Lag 2025:1376); same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Job tax credit, under 66 | Four-band formula, flat above 8.08 PBB; set against municipal tax only | 2026 | IL 67 kap. 2 and 7 §§ (Lag 2025:1376); https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Job tax credit, 66 or over | 22% of work income up to 1.75 PBB; 0.2635 PBB plus 7% of work income up to 5.24 PBB; 0.6293 PBB above | 2026 | IL 67 kap. 8 §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Earned income credit | SEK 1,500; 0.75% of taxable earned income above SEK 40,000 when it is between SEK 40,000 and 240,000 | 2026 | IL 67 kap. 46-47 §§; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| General pension contribution | 7% of the qualifying insured statutory work-income base, with cap/rounding/exclusions below; maximum SEK 47,100. The separate 100% credit is limited by qualifying tax and, for own contributions, the statutory payment condition | 2026 | Lag (1994:1744) 2-4 §§; IL 67 kap. 4 §; same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Egenavgifter (sole trader) | Ordinary seven-day full-rate covered active business: 28.97%, subject to age/pension and sickness conditions; pension-only branch 10.21%; no egenavgifter for the pre 1938 branch. Swedish passive-business income has its separate tax. IL passive status alone does not determine contributions on foreign activity | 2026 | same page; detail in se-social-contributions; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Egenavgift reduction | 7.5% of qualifying business base, at most SEK 15,000; business base strictly above SEK 40,000, under 67 at year start and not the pension-only 3:16 branch. Apply to contribution/levy sum, social contributions first, with the old-age contribution floor | 2026 | Lag (2023:748) 3 § (as amended by 2023:754, in force 1 January 2026); https://data.riksdagen.se/dokument/sfs-2023-748.text |
| Schablonavdrag for egenavgifter | Statutory provision: at most 25% of the adjusted base; passive-special-tax branch at most 20%. The authority’s ordinary pension-only workpaper method uses 10%; age/pension/coverage and the reconciliation matter | 2026 | IL 16 kap. 29-30 §§; same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Tax on capital income | 30% of the surplus | 2026 | IL 65 kap. 7 §; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Capital deficit credit | 30% of a deficit up to SEK 100,000; 21% of the rest; always 30% on the part that comes from the capital insurance and PEPP deduction or the investor deduction | 2026 | IL 67 kap. 10 §; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| ISK standard income | Capital base × (government borrowing rate 30 November 2025 of 2.55% + 1 point) = 3.55%; floor 1.25% | 2026 | IL 42 kap. 36-37 §§; same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Capital insurance (kapitalförsäkring) yield tax | 30% of the statutory yield-tax base, with the 3.55% 2026 factor, 1.25% floor and downward-hundred rounding. Determine the liable insurer or policyholder under Act 1990:661 §2; foreign policies are not universally taxed only on an insurer | 2026 | Lag (1990:661) 3 d and 9 §§; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Tax-free amount for ISK, capital insurance and PEPP | Standard income on the first SEK 300,000 of combined savings, ISK first | 2026 | IL 42 kap. 48 § (Lag 2024:1132, from 1 January 2026); https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| RUT credit (household services) | 50% of the labour cost | 2026 | IL 67 kap. 19 § (Lag 2025:322); https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| ROT credit (repair and extension of own home) | 30% of the labour cost | 2026 | IL 67 kap. 19 § (Lag 2025:322); Lag (2009:194) 7 §; https://data.riksdagen.se/dokument/sfs-2009-194.text |
| ROT and RUT cap | SEK 75,000 a person a year in total, ROT at most SEK 50,000 | 2026 | IL 67 kap. 19 §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Positive räntefördelning | 8.55% of a positive capital base (2.55% + 6 points); optional | 2026 | IL 33 kap. 2-3 §§; same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Negative räntefördelning | 3.55% of the capital base; required only below minus SEK 500,000 | 2026 | IL 33 kap. 3-4 §§; same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Expansionsfond | 20.6% on a qualifying allocation, credited on reversal; adjusted-result limit AND fund ceiling of 125.94% of the statutory year-end capital base, not an unrestricted net-assets division | 2026 | IL 65 kap. 8 §; same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Low-value equipment (expense at once) | Cost excluding VAT below half a PBB: SEK 29,600 (derived: 0.5 × SEK 59,200) | 2026 | IL 18 kap. 4 §; https://data.riksdagen.se/dokument/sfs-1999-1229.text; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Equipment depreciation | Up to 30% a year (book depreciation) or 25% (reducing balance); 20% straight-line backstop | 2026 | IL 18 kap. 13 and 17 §§; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Own car used in the business | SEK 2.50 per km (SEK 25 per mil) if the car is not a business asset | 2026 | IL 16 kap. 27 §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Home office without a fitted-out room (at least 800 hours) | SEK 2,000 a year on own or spouse's property; SEK 4,000 otherwise | 2026 | IL 16 kap. 35 §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Representation | Meals SEK 0; simple refreshments SEK 60 per person; theatre, golf and similar SEK 180 per person; all excluding VAT | 2026 | IL 16 kap. 2 §; same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| VAT exemption for small turnover | Swedish domestic annual turnover not above SEK 120,000 this year AND each of the preceding two; establishment, registration/decision, turnover-definition and excluded-supply conditions apply below | 2026 | ML (2023:200) 18 kap. 4 §; https://data.riksdagen.se/dokument/sfs-2023-200.text |
| Burial fee | 0.292%; Stockholm 0.07%; Tranås 0.285% | 2026 | same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Public service fee | At most SEK 1,184 a person a year, charged with the final tax | 2026 | same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Late filing fee | SEK 1,250; again after three months; again after two more months | 2026 | SFL 48 kap. 6-7 §§; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Tax surcharge | 40% of the final tax that would have been lost; 10% for a timing error | 2026 | SFL 49 kap. 11 §; same page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Cost interest | Base rate 2.5% since 1 December 2024; late payment base rate + 15 points = 17.5% | 2026 | SFL 65 kap. 3-4, 13 §§; https://www.skatteverket.se/rantapaskattekontot |

## The taxable base

**Three income types.** Employment (tjänst), business (näringsverksamhet) and capital (kapital). Employment and business together are earned income (förvärvsinkomst). Capital is taxed on its own at 30%.

**Earned income to taxable income.** Sum the relevant employment and business surpluses, deduct eligible general deductions, and round down to whole SEK 100 for assessed earned income. Deduct the basic deduction and applicable sea-income deduction in the statutory order (IL 1 kap. 5 §). Apply the actual municipality/region rate under IL 65 kap. 3 §: normally registration on 1 November 2025; the first residence/habitual-stay municipality where the prior registration is absent; or the strongest previous-year municipality for essential-ties liability. The average is an explicit example assumption. State tax is 20% above SEK 643,000 of taxable earned income.

**Basic deduction.** Apply the IL 63 kap. 3/3 a § formula to assessed earned income and the price base amount, then round the deduction up to the next whole SEK 100 under 63 kap. 2 §:

- up to 0.99 price base amounts: 0.423 PBB;
- 0.99 to 2.72 PBB: 0.423 PBB plus 20% of income above 0.99 PBB;
- 2.72 to 3.11 PBB: 0.77 PBB;
- 3.11 to 7.88 PBB: 0.77 PBB less 10% of income above 3.11 PBB;
- above 7.88 PBB (SEK 466,496): 0.293 PBB, which is SEK 17,400 after rounding.

A person who was 66 at 1 January 2026 (born 1959 or earlier) adds a special amount from the 12-band table in IL 63 kap. 3 a §. For 2027 the age moves to 67 (the version of 3 a § in force from 1 January 2027). The deduction cannot exceed the earned income (IL 63 kap. 5 §).

**Credits.** Credits come off in this order (IL 67 kap. 2 §): sea-income credit, pension contribution, job tax credit, sickness and activity compensation, earned income credit, regional credit, capital deficit, household work, green technology, gifts, unemployment fund fee. The job tax credit and the earned income credit come off municipal tax only. Credits are in whole kronor (IL 67 kap. 1 §). A credit larger than the tax it can be set against is lost. Credits never reduce the pension contribution itself.

**Job tax credit, under 66.** Apply IL 67 kap. 5–7 §§ only to the qualifying work-income classes and exclusions in 6 §. Taxable pension and social benefits are not made work income merely by being included in tjänst. Work income W is the qualifying surplus, less applicable general and sea-income deductions, rounded down to SEK 100. With GA the basic deduction and K the municipal rate, the statutory formula is:

- W up to 0.91 PBB: (W − GA) × K;
- 0.91 to 3.24 PBB: (0.91 PBB + 38.74% of W between 0.91 and 3.24 PBB − GA) × K;
- 3.24 to 8.08 PBB: (1.813 PBB + 25.1% of W between 3.24 and 8.08 PBB − GA) × K;
- above 8.08 PBB: (3.027 PBB − GA) × K.

Apply the formula as a reduction of available municipal income tax only, in the statutory order; it is not an additional tax or a refundable payment. The top band has no income phase-out. Keep the PBB products through the rate multiplication and state the resulting credit in whole kronor, dropping öre under IL 67 kap. 1 §. A pensioner with no qualifying work income gets no job tax credit.

**Job tax credit, 66 or over at the start of 2026.** Under IL 67 kap. 8 §, use 22% of W when W is at most 1.75 PBB; when 1.75 PBB < W ≤ 5.24 PBB, use 0.2635 PBB plus 7% of the **whole W**, not merely the portion above 1.75 PBB; above 5.24 PBB use 0.6293 PBB. Apply the same qualifying-work-income definition, whole-krona credit rule and municipal-tax limitation. The future age change noted for the enhanced basic deduction is not silently applied to this separate 2026 job-credit formula.

**Pension contribution.** Use the insured statutory earnings population incorporated by Act (1994:1744) 3 § and SFB 59 kap.; income-tax residence alone does not establish that population. This is not a flat 7% charge on every receipt taxed as tjänst. Ordinary retirement pension is excluded from work remuneration under SFB 59 kap. 9 §; income-related sickness/activity compensation is separately exempt under Act 4 §. [Pension Act](https://data.riksdagen.se/dokument/sfs-1994-1744.text) [SFB 59 kap.](https://data.riksdagen.se/dokument/sfs-2010-110.text)

For the ordinary covered individual, compute the qualifying employment and other-work bases separately and round each down to SEK 100. In the employment base, deduct the employee’s statutory work costs net of reimbursement only to the extent they exceed SEK 5,000; do not substitute the income-tax commuting deduction for this separate base test. Cap the total at 8.07 income base amounts (SEK 673,038 for 2026), excluding other-work earnings first. Apply 7%, round the contribution to the nearest SEK 100, and round an exact SEK 50 tie down. No contribution is payable below the statutory 42.3%-of-PBB threshold. The former 4 § rule remains relevant under the transition for a working person born in 1937 or earlier: this ordinary contribution worksheet is non-usable for that specific case until a Swedish tax partner confirms the applicable older-rule treatment. Check this point with one of our partner accountants.

The pension-contribution credit is separate. Its rate is 100%, but the credit cannot exceed available municipal/state income tax and property tax/fee; it cannot be offset against the pension contribution itself, and does not guarantee a zero net contribution for every low-income taxpayer. For a person paying their own contribution on other-work income, IL 67 kap. 4 § additionally requires payment within SFL 62 kap. 17 § third paragraph’s period. Under that rule, deemed and proportionally allocated payments matter: later payments count only in the statutory proportion before the end of June in the second year after the tax year, or before the end of the fourth month after the decision month where the contribution is separately decided. That is not simply the ordinary final-tax due date. Detailed self-employed coverage and contribution cases belong with [se-social-contributions](se-social-contributions.md).

**Business income (NE form).** Determine taxable business receipts and eligible costs from the underlying transaction and the accounting-period rules, not from a bank credit or debit alone (IL 13–16 kap.). Owner funding, drawings, borrowing, repayment and transfers need their actual transaction classification; this Guide supplies no automatic bank-statement posting rule. Swedish general income taxes are not deductible under IL 9 kap. 4 §; do not extend that prohibition to every tax paid by a business. Output VAT is excluded from income under IL 15 kap. 6 §, subject to its adjustment rules. Classify interest through the actual asset: returns on a business-connected credit-institution balance can be business income under IL 13 kap. 7 § and 15 kap. 1 §. Do not send all interest to capital merely because the owner is a sole trader. Input VAT the business can deduct or recover is not an income-tax deduction. For nonrecoverable VAT, test the underlying expense and its deduction restrictions; nonrecoverability alone does not make an otherwise disallowed expense deductible (IL 16 kap. 1/2/16 §§). Then:
- **Contribution provision and reconciliation.** Deduct the assessed business-related egenavgifter covered by IL 16 kap. 29 §; a later reduction of the assessment reverses the corresponding deduction in that year. The current-year provision is separately reversed next year. IL 16 kap. 30 § limits it to 25% of the adjusted surplus, excluding the listed sickness receipts and employment-classified amounts; the passive special-tax branch has a 20% ceiling. A 10% pension-only authority workpaper method is not a universal statutory 10% ceiling. Confirm the applicable social-insurance/rate population and actual prior-year reconciliation before applying the original examples. SAL 3 kap. 2/3/12/14 §§ require the covered-work and contribution-base tests, including no egenavgifter where the base is below SEK 1,000. Independently carried activity outside the EEA is passive for IL classification, but Swedish-insured foreign work can still attract egenavgifter; the Swedish special-payroll-tax territorial test is separate. [IL16:29–30](https://data.riksdagen.se/dokument/sfs-1999-1229.text)
- Equipment: a purchase below SEK 29,600 excluding VAT, or with a life of three years or less, is deducted at once. Test naturally linked items and components of a larger acquisition together; immediate low-value/short-life deduction excludes the acquired rights in 18 kap. 1 § second paragraph (IL 18 kap. 4 §). For the remaining depreciable equipment, the 30% book-linked method requires orderly accounts and a matching year-end depreciation deduction; the 25% residual-value method is separate. Apply the statutory base, disposals and fiscal-period adjustment. The 20% supplementary method belongs to the book-linked route. Simplified annual accounts have the separate whole-pool half-PBB rule (IL 18 kap. 3/13/14/17 §§). Goodwill, patents, licences, trademarks and similar rights bought from someone else are treated as equipment and go into the same pool (IL 18 kap. 1 §). A building uses its economic-life depreciation plan from completion/acquisition, or completion of an improvement; no unsupported blanket 2–5% rate is supplied (IL 19 kap. 4–5 §§).
- Own car: SEK 2.50 per km for business trips in a car that is not a business asset (IL 16 kap. 27 §). For a business-asset car, apply the eligible-cost, depreciation and private-use rules to the actual facts; this mileage rule does not authorise deduction of every payment connected with that car.
- Home office: either a reasonable share of rent and heating for a part of the home fitted out for the business (IL 16 kap. 34 §), or the flat SEK 2,000 or SEK 4,000 if the person worked at least 800 hours at home (IL 16 kap. 35 §). For a tax year longer or shorter than 12 months, the 800 hours and the flat amount are adjusted in proportion (IL 16 kap. 35 §). Count only work justified at home by its nature; a child’s work counts only from 16, and a spouse’s only where the business is jointly carried on. Do not duplicate the same housing expense under both routes.
- Representation: deductible only if directly linked to the business; meals SEK 0 (IL 16 kap. 2 §).
- **Räntefördelning.** For 2026, the positive amount uses the previous-November borrowing rate plus 6 points, with a 0% borrowing-rate floor:8.55%. The negative amount uses that rate plus 1 point with a 0.5% borrowing-rate floor:3.55%. Adjust for a fiscal period longer or shorter than 12 months. Positive allocation is optional and cannot exceed the statutory adjusted result; unused positive amount carries forward and offsets a later negative amount. Negative allocation is mandatory only where the combined negative bases exceed SEK 500,000. The sole-trader base starts with previous-year-end tax-valued assets less debts, then applies the required deficit/saved-amount/expansion-fund/temporary-contribution and other adjustments; it is not raw bank equity. The original SEK 500,000 capital-base example gives 42,750 and reduces the stated 400,000 business amount to 357,250 ONLY if the capital base and adjusted-result eligibility are established. Special inherited-property or reorganisation calculations need their specific method before use. [IL33:1–12](https://data.riksdagen.se/dokument/sfs-1999-1229.text)
- **Periodiseringsfond.** The ceiling is 30% of the positive result adjusted under IL 30:6, including the specified contribution/pension/expansion-fund additions and sickness/reversal deductions. Keep each year’s fund separately. Reverse oldest first by the sixth following tax year (2032 for the ordinary annual 2026 allocation), or earlier under the cessation/liability/bankruptcy rules and applicable EEA exception; do not promise an unconditional six-year deferral. [IL30:4/6/7/9](https://data.riksdagen.se/dokument/sfs-1999-1229.text)
- **Expansionsfond.** Apply BOTH the positive adjusted-result ceiling and the fund ceiling of 125.94% of the statutory year-end capital base (IL 34:4–7), including required asset/debt/deficit/temporary-contribution adjustments. Tax a qualifying allocation at 20.6%, credited on reversal. Reverse excess amounts and the listed cessation/liability/death/bankruptcy cases, subject to a genuinely qualifying transfer rule; no blanket promise of uninterrupted deferral. The original hypothetical allocation 200,000 out of 500,000 gives 41,200 expansion-fund tax and 300,000 remaining business amount, conditional on both ceilings and eligibility. No missing capital-base fact is invented. [IL34:3–7/14–16 and65:8](https://data.riksdagen.se/dokument/sfs-1999-1229.text)
- **Losses and business perimeter.** IL 40:2 deducts a remaining previous-year deficit subject to its listed limitations and reorganisation provisions. All sole-trader activities ordinarily form one business; independently carried business outside the EEA forms its separate business (IL 14:12). Screen the specifically listed same-year offsets and the remaining loss of a ceased business under IL 14:22 before applying an ordinary annual carryforward. Do not promise that every loss is unrestricted or trapped in an arbitrarily separated activity.
- Records: books and vouchers are kept until the end of the seventh year after the year the financial year ended (BFL 7 kap. 2 §).

**Small-turnover VAT exemption.** For a Swedish-established business, domestic annual turnover must not exceed SEK 120,000 in the current year or either of the preceding two calendar years. Apply ML 18 kap. 19–23 §§ to turnover; this is not simply bank receipts. Check the non-EU-establishment, specified artwork, voluntary property/investment-gold and excluded-supply rules in 6–7 §§. An unregistered Swedish-established qualifying business is exempt without an application; an already registered business needs a decision, with the timing and prior-option restriction in 9 §. Exemption ends immediately when the threshold is exceeded. The exemption denies the ordinary input-VAT deduction and the invoice must not state VAT. A business established in another EU state needs the additional 5 § identification and EU-turnover conditions; this domestic test alone does not establish its exemption. [ML 18 kap.](https://data.riksdagen.se/dokument/sfs-2023-200.text)

**Capital income.** Bring interest, dividends and gains into the statutory capital computation, applying the proper taxable fraction before calculating 30% of the surplus. Do not treat every cash dividend or disposal gain as fully taxable: share/property classification and the applicable inclusion fractions are in [se-capital-gains](se-capital-gains.md); qualified close-company shares remain outside this method.

**Interest deductions for 2026.** Apply IL 42 kap. 6 a–6 g and 8 §§, not a general deduction for every interest payment. Qualifying property-security loans require an authorised credit institution/mortgage lender; the construction-finance branch also covers a loan intended to become the specified property-secured loan on completion. Securities-backed loans require a qualifying credit institution/securities firm and the specified regulated-market, EEA-MTF or fund-unit security. Pawnbroker loans require the statutory permission, or a corresponding supervised foreign lender. Vehicle/boat acquisition finance requires a business seller and lender, security in the acquired asset, identification of asset and borrower in the agreement and, where required, registration to the borrower/co-borrower in a listed qualifying register. The corresponding ship/aircraft rules are statutory special branches. Foreign lenders must satisfy the applicable equivalent-business/supervision conditions; 6 f also requires an EEA home, an information-exchange treaty state, or an attributable permanent establishment in such a state. Ordinary unsecured consumer or credit-card interest that meets none of these statutory branches is not deductible. Special interest-equivalent amounts and ground rent follow 6 g/8; do not extend the security rule to override those exceptions. Retain the loan agreement, lender jurisdiction/permission and security/purpose evidence before allowing the deduction. Historically, qualifying other interest paid in 2025 retained 50% of the deduction under the older rules under the 2024:1177 transition; this does not extend that half-deduction to 2026. [IL 42 kap. 6 a–6 g/8 §§](https://data.riksdagen.se/dokument/sfs-1999-1229.text)

For the ordinary capital deficit, the credit is 30% up to SEK 100,000 and 21% on the rest. Apply the statutory separate 30% treatment for investor deductions and the qualifying tax-free capital-insurance/PEPP-saving deduction portions before applying the ordinary tiers; confirm usable tax and the statutory order of credits.

Apply the separate business-income and expense classification under IL 13/15/16 before treating an item as private capital interest.

**ISK.** The capital base is one quarter of the statutory sum: market values at the beginning of each quarter, qualifying cash payments during the year, and the investment-asset transfers counted by IL 42 kap. 37 §. Apply 38–41 §§ before finalising it. Ordinary returns credited inside the account, disposal proceeds of the specified account assets, transfers from another own ISK and the specified currency conversions are not cash contributions under 39 §; 40 § separately adjusts transfers that straddle a quarter opening. Screen non-investment assets and the statutory exceptions, rather than treating every bank credit as a contribution. Each valuation/payment/transfer counts only if the holder is unlimited taxable at that event.

Standard income is the verified base times 3.55% for 2026 (statutory floor 1.25%). The deduction is capped at 300,000 × 3.55% = SEK 10,650 for the combined ISK/capital-insurance/PEPP population, with ISK applied first; 150,000 was the historical 2025 level. Apply the holder and death-year rules before allocating a mixed-product deduction. Ordinary qualifying ISK returns are not separately included and associated expenses/losses are not deducted, but 42 § excludes specified non-investment assets, deemed disposals and high-rate cash interest from that treatment. Such exception cases need the specific capital-gains/cross-border analysis before claiming exemption. [IL 42 kap. 36–48 §§](https://data.riksdagen.se/dokument/sfs-1999-1229.text)

**Capital insurance and PEPP yield tax.** These have a separate statutory base and payer under Act 1990:661. A Swedish insurer’s liability does not establish that every foreign policy is taxed only on an insurer: an unlimited-liability holder can be liable under 2 § (7/9/13). For the covered capital-insurance/PEPP base, use the actual opening value and eligible premiums/payments, counting second-half-year payments at half; allocate a transferred foreign policy under 3 c §. The 2026 standard factor is 3.55%, subject to the 1.25% floor; round the tax base down to whole SEK 100 before applying 30%. Distinguish the insurer-level asset/liability rules from policyholder valuation and the pre 1997-policy rule. Any foreign-tax reduction requires the separate 10 a § conditions and supporting facts. The combined 300,000 saving deduction under IL 42:45–48 is separate from this yield-tax computation. [Act 1990:661 §§ 2/3a–d/9/10a](https://data.riksdagen.se/dokument/sfs-1990-661.text)

**ROT and RUT.** Check the qualifying labour, payer and home first: the taxpayer must be 18 by year end and meet the residence/income test; the work must relate to the taxpayer’s or their Swedish-resident parent’s household, in a qualifying EEA home, and not be performed by the taxpayer or a relative. ROT additionally requires the ownership/tenant-owner and responsibility conditions in 13 a/13 b §§. Check the exclusions for insurance/public support, green-technology relief, the specified early-year new-house extension and other excluded services. Material, equipment and travel are outside the eligible labour base. For the ordinary invoice model, the contractor must have F-tax at agreement or payment; a qualifying foreign contractor has the equivalent tax-control-document branch. Pay electronically through the statutory payment-service-provider trail. The contractor applies after the work is performed and the buyer has paid; the signed electronic request is normally due by 31 January after the payment year, subject to the ordinary statutory weekend/holiday rule. Payment date determines the tax year in this model. Act (2009:194) 7 § caps the RUT refund at the buyer’s paid labour amount and ROT at 3/7 of that amount; equivalent to 50% and 30% of total eligible labour consideration. Combined annual relief is at most SEK 75,000, including at most SEK 50,000 ROT, and is limited by available tax. Household-work benefits and an A-tax worker reported through a simplified employer return have their separate bases/procedures; electronic payment is not indiscriminately required under every mode. Confirm the preliminary relief against the return. [IL 67 kap. 11–19 §§](https://data.riksdagen.se/dokument/sfs-1999-1229.text) [Procedure Act 6–9/17 §§](https://data.riksdagen.se/dokument/sfs-2009-194.text)

**Fees and the final assessment.** Burial fee follows registration on 1 November 2025 and is based on municipally taxable earned income: 0.292% ordinarily, 0.07% in Stockholm and 0.285% in Tranås. Church fee requires Church of Sweden membership on that date; establish the actual applicable parish rate, including a non-territorial parish where relevant. Under the Public Service Act 5 kap. 3–6 §§, public-service liability requires unlimited liability under IL 3 kap. 3–5 §§ and age 18 at the start of the tax year. The fee is 1% of taxable earned income, with the base capped at 1.42 income base amounts; Skatteverket publishes a 2026 maximum of SEK 1,184. The death-year rule continues through that year and applies to the estate for it. Apply these conditions before including the fee. These fees are excluded from both original examples, so their income-tax subtotals are not complete final assessments or amounts to pay. [Church-fee guidance](https://www.skatteverket.se/privat/skatter/arbeteochinkomst/askattsedelochskattetabeller/kyrkoavgift) [Public-service guidance](https://www.skatteverket.se/privat/skatter/arbeteochinkomst/askattsedelochskattetabeller/publicserviceavgift.4.22501d9e166a8cb399f31dd.html) [Public Service Act 5 kap. 3–7 §§](https://data.riksdagen.se/dokument/sfs-2025-986.text)

## From the workpaper to the assessed balance

Do not treat an income-tax subtotal as kvarskatt. SFL 56 kap. 6–9 §§ require the applicable taxes/fees and reductions to be established, then reconcile the assessment with deducted A-tax and other qualifying paid/transferred tax and the statutory additions, including preliminary household/green-technology relief and any applicable penalties. Confirm the final assessment and actual tax-account balance before reporting an amount to pay or refund. Neither original example supplies all those facts. The selected clauses do not establish a general assessment-rounding rule, so no fractional workpaper result below is presented as an assessed charge. [SFL 56 kap. 6–9 §§](https://data.riksdagen.se/dokument/sfs-2011-1244.text)

## Deadlines and filing

- Return for income 2026: SFL 32:1 sets 2 May after the year. Sunday 2 May 2027 moves to Monday 3 May 2027 under the Time Act 2. Follow the actual filing-year instructions and business appendix; the declaration page actually read concerns the 2026 filing round for income 2025. Approval codes do not establish that a changed return can be approved without eID or that the interface will be identical in 2027.
- Obtain an actual extension decision. SFL 36:1–3 permits the business declaration-helper application route for individuals/estates; prior mismanagement can justify refusal, and 15 June is its maximum. The individual special-reason route ordinarily ends by 31 May unless exceptional reasons permit longer. These maxima are not automatic client filing dates.
- Follow the actual F-tax approval and debit decisions. SFL 9:1–3 conditions approval and FA-tax restrictions. Qualifying F-tax at agreement or payment can remove withholding/contribution duties, but absence of approval does not make every payment liable regardless of payer, recipient, amount or coverage; apply the SFL 10 and SAL 2 exceptions. The ordinary calendar-year preliminary-tax schedule runs February–January under SFL 62:4, due on the 12th except 17 January/17 August, with applicable weekend/holiday moves. Seasonal/new-business decisions under 62:6–7 and other specific debit decisions need their own schedule. The original January 2027 instalment is therefore due Monday 18 January under the ordinary rule. Report a significant forecast increase within SFL 28:4’s 14-day test and final-month exception; 28:5 also permits a revised preliminary declaration in other cases. Keep following the operative decision until changed.
- SFL 56:10 requires the individual final-tax notice by 15 December after the tax year. The old 2026 dispatch/refund windows are historical, not a 2027 promise. Reconcile all taxes/fees, credits, qualifying payments and additions under 56:6–9 before describing kvarskatt or a refund.
- Ordinary final tax uses the first statutory due date after 90 days from the decision (SFL 62:8–9), not simply decision date plus 90 days. The actual decision and reassessment/court exceptions control. To avoid ordinary calendar-year pre-due-date interest, pay the excess over SEK 30,000 by 12 February 2027; the up-to 30,000 interest exclusion runs 13 February through 3 May under 65:4. Apply 65:6’s subtraction of special fees and listed pension-yield tax first. Those are interest-avoidance dates, not the final payment deadline.

## Penalties and interest

- **Late filing:** the ordinary individual income-return fee is SEK 1,250; for a filing duty without an order, a second fee follows after three months and a third after a further two months. A return too deficient to support assessment does not count as filed. A person resident or habitually staying abroad on the due date is protected from this fee if filing by 31 May; that does not change the ordinary filing deadline. An unsigned-return fee requires a signature order and non-compliance with it. Full/partial relief under 51 kap. 1 § must also be considered. [SFL 48 kap. 1–4/6–7 §§](https://data.riksdagen.se/dokument/sfs-2011-1244.text)
- **Tax surcharge:** for a qualifying incorrect statement, the ordinary final-tax rate is 40% of the tax that would not have been assessed if the statement were accepted. An incorrect statement must meet 49 kap. 4–5 §§; sufficient disclosed/approved facts for a correct decision, or an obviously unusable statement, are not treated as incorrect under 5 §. The 10 § exclusions include qualifying reconciliation information available within one year after the tax year, a qualifying voluntary correction, and an insignificant tax amount. A correction linked to an announced general check must also satisfy the statutory timing test; an amendment is not automatically voluntary. A wrong-year/period final-tax error has the separate 10% rate under 13 §. A falsely created unused deficit has the quarter-deficit base under 14 § rather than an assumed immediate tax-loss base. Do not apply 40% indiscriminately to every error. [SFL 49 kap. 4–5/10–14 §§](https://data.riksdagen.se/dokument/sfs-2011-1244.text)

- **Relief:** Skatteverket must grant full or partial relief from a special fee where charging it in full would be unreasonable. The assessment particularly considers age/health/similar causes, a mistaken rule/fact assessment, misleading control or employer-payee information, disproportionality, or an unreasonably long authority delay not attributable to the person. No case here establishes that a relief ground is actually satisfied. [SFL 51 kap. 1 §](https://data.riksdagen.se/dokument/sfs-2011-1244.text)
- **Interest:** ordinary cost interest uses the statutory base rate. The actually read Skatteverket guidance shows a 2.5% base and 17.5% high rate since 1 December 2024; those rates can change and are not a guarantee for 2027. If tax/fees are unpaid on time, interest starts the day after the due date at base plus 15 percentage points through the day the enforcement/security-enforcement referral decision is registered at Kronofogden; afterwards the base rate applies (SFL 65 kap. 13 §). Calculate from the actual tax-account balance and applicable dates; cost interest is not deductible. [Interest guidance](https://www.skatteverket.se/rantapaskattekontot)

## Cross-border points

- For whole-year limited tax liability under ordinary IL taxation,65:4 has a 25% municipal-rate baseline, but the specified 3:18 first-paragraph 1/2/6 population uses the annual average municipal/region rate; diplomatic cases use 65:3. Do not substitute SINK’s separate tax or equate an ordinary-tax election with unlimited residence. The original 2026 average is 32.38%.
- Test limited-liability basic-deduction eligibility under 63:2 and the separate job/earned-credit conditions in 67:5/46. The basic-deduction rule requires the listed 3:18 first-paragraph 1/2/3 population and all or almost all worldwide earned surplus to be Swedish; an election alone is insufficient.
- Someone unlimitedly tax liable for only part of the year gets a basic deduction of one twelfth of 0.293 PBB for each month or part month of unlimited tax liability, and one twelfth of the full-year job tax credit and earned income credit for each such month, unless all or almost all earned income is Swedish, in which case the full-year rules apply (IL 63 kap. 4 §, 67 kap. 9 and 48 §§).
- Self-employment carried on abroad counts as work income for the job tax credit if the person worked in it to a real extent (IL 67 kap. 6 §).
- ROT and RUT can cover a home anywhere in the EEA; work for a parent needs the parent to live in Sweden; a foreign contractor with no Swedish business needs a home-country certificate equal to F-tax (IL 67 kap. 14-15 and 17 §§).
- SINK, the expert tax relief and treaty relief are in [se-cross-border](se-cross-border.md).

## Worked examples

These preserve the original financial inputs and arithmetic as conditional income-tax workpapers. They presume the stated rate’s covered active-business population and no additional prior-year contribution reconciliation; eligibility and timely payment within the statutory pension-credit period must be established. They omit burial, church and public-service fees and the tax-account reconciliation. No fractional subtotal below is an assessed charge or amount payable.

### Example 1: sole trader in Stockholm, profit SEK 600,000

Born 1985, registered in Stockholm on 1 November 2025 (30.55%). Booked net profit SEK 600,000. No räntefördelning, periodiseringsfond or expansionsfond. No other income.

- Schablonavdrag 25%: SEK 150,000. Assessed earned income SEK 450,000.
- Basic deduction: 450,000 is between 3.11 and 7.88 PBB, so 0.77 × 59,200 − 10% × (450,000 − 3.11 × 59,200) = 18,995.20, rounded up to SEK 19,000.
- Taxable earned income SEK 431,000. Below SEK 643,000, so no state tax.
- Municipal tax: 431,000 × 30.55% = SEK 131,670.50.
- Pension contribution 7% × 450,000 = SEK 31,500, credited only when the actual statutory payment and available-tax conditions above are met.
- Job tax credit: (1.813 × 59,200 + 25.1% × (450,000 − 3.24 × 59,200) − 19,000) × 30.55% = 46,782.98, given as SEK 46,782.
- Earned income credit SEK 1,500.
- Income-tax workpaper subtotal before burial, church and public-service fees and final assessment: 131,670.50 + 31,500 − 31,500 − 46,782 − 1,500 = SEK 83,388.50.
- Egenavgifter: 28.97% × 450,000 = 130,365, less the reduction of 7.5% × 450,000 capped at SEK 15,000, so SEK 115,365.

```oa-check
name: Sole trader born 1985, Stockholm, net profit SEK 600,000 (2026)
inputs:
  net_profit: 600000
  pbb: 59200
  municipal_rate: 0.3055
  skiktgrans: 643000
steps:
  - schablonavdrag: net_profit * 0.25
  - earned_income: net_profit - schablonavdrag
  - basic_deduction: ceil((0.77 * pbb - 0.10 * (earned_income - 3.11 * pbb)) / 100) * 100
  - taxable_earned: earned_income - basic_deduction
  - municipal_tax: taxable_earned * municipal_rate
  - state_tax: max(taxable_earned - skiktgrans, 0) * 0.20
  - pension_contribution: round(earned_income * 0.07 / 100) * 100
  - work_income: floor(earned_income / 100) * 100
  - job_credit: floor((1.813 * pbb + 0.251 * (work_income - 3.24 * pbb) - basic_deduction) * municipal_rate)
  - earned_income_credit: 1500
  - income_tax_subtotal: municipal_tax + state_tax + pension_contribution - pension_contribution - job_credit - earned_income_credit
  - egenavgifter: earned_income * 0.2897 - min(earned_income * 0.075, 15000)
expected:
  schablonavdrag: 150000.00
  earned_income: 450000.00
  basic_deduction: 19000.00
  taxable_earned: 431000.00
  municipal_tax: 131670.50
  state_tax: 0.00
  pension_contribution: 31500.00
  job_credit: 46782.00
  income_tax_subtotal: 83388.50
  egenavgifter: 115365.00
```

### Example 2: sole trader born 1958, credits capped by the tax

Born 1958, so 66 or over at 1 January 2026 and in the 1938-1958 group for egenavgifter. Average municipal rate 32.38%. Net profit SEK 300,000. No other income.

- Schablonavdrag 10%: SEK 30,000. Assessed earned income SEK 270,000 (4.56 PBB).
- Basic deduction: 3 § part 0.77 × 59,200 − 10% × (270,000 − 3.11 × 59,200) = 36,995.20; 3 a § special amount, band 3.24 to 5.00 PBB, 35.6% × 270,000 − 0.073 × 59,200 = 91,798.40. Total 128,793.60, rounded up to SEK 128,800.
- Taxable earned income SEK 141,200. Municipal tax 141,200 × 32.38% = SEK 45,720.56. No state tax.
- Pension contribution 7% × 270,000 = SEK 18,900. Its credit comes first and uses SEK 18,900 of the municipal tax.
- Job tax credit from 66 (IL 67 kap. 8 §), work income between 1.75 and 5.24 PBB: 0.2635 × 59,200 + 7% × 270,000 = SEK 34,499. The remaining municipal-tax capacity supports SEK 26,820 in whole-krona job credit. The earned-income credit formula is 0.75% × (141,200 −40,000)=SEK 759, but less than one whole krona of municipal capacity remains, so the whole-krona credit is zero.
- Income-tax workpaper subtotal before burial, church and public-service fees and final assessment: 45,720.56 + 18,900 − 18,900 − 26,820 = SEK 18,900.56, This is a workpaper subtotal, not the final charged assessment.
- Egenavgifter: only the old-age pension contribution, 10.21% × 270,000 = SEK 27,567, with no 7.5% reduction (the person was 67 or over at the start of the year, Lag 2023:748 3 §).

```oa-check
name: Sole trader born 1958, average rate, net profit SEK 300,000 (2026)
inputs:
  net_profit: 300000
  pbb: 59200
  municipal_rate: 0.3238
steps:
  - schablonavdrag: net_profit * 0.10
  - earned_income: net_profit - schablonavdrag
  - ga_main: 0.77 * pbb - 0.10 * (earned_income - 3.11 * pbb)
  - ga_extra: 0.356 * earned_income - 0.073 * pbb
  - basic_deduction: ceil((ga_main + ga_extra) / 100) * 100
  - taxable_earned: earned_income - basic_deduction
  - municipal_tax: taxable_earned * municipal_rate
  - pension_contribution: round(earned_income * 0.07 / 100) * 100
  - pension_credit: min(pension_contribution, municipal_tax)
  - work_income: floor(earned_income / 100) * 100
  - job_credit_formula: floor(0.2635 * pbb + 0.07 * work_income)
  - job_credit: min(job_credit_formula, floor(municipal_tax - pension_credit))
  - eic_formula: floor(min(1500, max(taxable_earned - 40000, 0) * 0.0075))
  - earned_income_credit: min(eic_formula, floor(municipal_tax - pension_credit - job_credit))
  - income_tax_subtotal: municipal_tax + pension_contribution - pension_credit - job_credit - earned_income_credit
  - egenavgifter: earned_income * 0.1021
expected:
  earned_income: 270000.00
  basic_deduction: 128800.00
  taxable_earned: 141200.00
  municipal_tax: 45720.56
  pension_contribution: 18900.00
  job_credit_formula: 34499.00
  job_credit: 26820.00
  eic_formula: 759.00
  earned_income_credit: 0.00
  income_tax_subtotal: 18900.56
  egenavgifter: 27567.00
```

## Ask the client first

1. Year of birth. It sets the basic deduction table, the job tax credit table, the egenavgift rate and the schablonavdrag.
2. The kommun where they were registered on 1 November 2025, and whether they belong to the Church of Sweden.
3. Did they live in Sweden all of 2026? If not, what share of earned income was Swedish.
4. For a sole trader: the booked result, whether VAT-registered, the net business assets at the start and end of the year (räntefördelning, expansionsfond), prior-year deficits, home office hours and whether they own or rent, and whether F-tax was paid on time.
5. Savings: ISK, capital insurance and PEPP balances, sales outside an ISK, loan interest and the security behind each loan.
6. ROT or RUT work paid in 2026, with the invoices showing the credit already given.

## Sources

The first table preserves the original 24 October review records; it is not a claim that every paragraph of each instrument was read then. The second table identifies completed quotations used for this revision. Selected clauses and authority guidance establish only their actual scope, not an entire instrument or amendment chain. Displayed future versions are not applied to 2026. The Stockholm example uses the verified 2026 municipal and regional components, excluding burial and church fees.

| Historical source/review record | URL | Recorded date |
|---|---|---|
| Inkomstskattelag (1999:1229), as amended to SFS 2026:1393: 16 kap. 2, 27, 29-30, 34-35 §§; 18 kap. 4, 13, 17 §§; 33 kap. 2-4 §§; 34 kap. 16 §; 40 kap. 2 §; 42 kap. 6 a, 36-37, 48 §§; 63 kap. 2-3 a §§; 65 kap. 3-8 §§; 67 kap. 1-12, 14-19, 46-48 §§; transitional rules 2024:1132, 2025:322, 2025:1374, 2025:1376 | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-10-24 |
| Skatteförfarandelag (2011:1244), as amended to SFS 2026:1305: 32 kap. 1 §; 48 kap. 3, 6-7 §§; 49 kap. 11 §; 56 kap. 10 §; 62 kap. 4, 8-9 §§; 65 kap. 3-6, 13 §§ | https://data.riksdagen.se/dokument/sfs-2011-1244.text | 2026-10-24 |
| Lag (1994:1744) om allmän pensionsavgift, 2-4 §§ | https://data.riksdagen.se/dokument/sfs-1994-1744.text | 2026-10-24 |
| Lag (2023:748) om särskilt avdrag vid beräkning av egenavgifter, 3 § (as amended by 2023:754) | https://data.riksdagen.se/dokument/sfs-2023-748.text | 2026-10-24 |
| Socialavgiftslag (2000:980), 3 kap. 12-16 §§, and Lag (1994:1920) om allmän löneavgift, 2-3 §§ | https://data.riksdagen.se/dokument/sfs-2000-980.text ; https://data.riksdagen.se/dokument/sfs-1994-1920.text | 2026-10-24 |
| Lag (2009:194) om förfarandet vid skattereduktion för hushållsarbete, 7 § | https://data.riksdagen.se/dokument/sfs-2009-194.text | 2026-10-24 |
| Lag (1990:661) om avkastningsskatt på pensionsmedel, 3 d and 9 §§ | https://data.riksdagen.se/dokument/sfs-1990-661.text | 2026-10-24 |
| Mervärdesskattelag (2023:200), 18 kap. 4 § | https://data.riksdagen.se/dokument/sfs-2023-200.text | 2026-10-24 |
| Bokföringslag (1999:1078), 7 kap. 2 § | https://data.riksdagen.se/dokument/sfs-1999-1078.text | 2026-10-24 |
| Lag (1930:173) om beräkning av lagstadgad tid, 2 § | https://data.riksdagen.se/dokument/sfs-1930-173.text | 2026-10-24 |
| Skatteverket, belopp och procent inkomstår 2026 | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html | 2026-10-24 |
| Skatteverket, skattesatser per kommun 2026 (open data) | https://skatteverket.entryscape.net/rowstore/dataset/c67b320b-ffee-4876-b073-dd9236cd2a99 | 2026-10-24 |
| Skatteverket, ränta på skattekontot | https://www.skatteverket.se/rantapaskattekontot | 2026-10-24 |
| Skatteverket, deklaration | https://www.skatteverket.se/privat/deklaration | 2026-10-24 |
| Skatteverket, få skatteåterbäring (2026 notice and refund dates) | https://www.skatteverket.se/privat/deklaration/faskatteaterbaring.4.12815e4f14a62bc048f10101.html | 2026-10-24 |
| Skatteverket, betala kvarskatt | https://www.skatteverket.se/privat/deklaration/betalakvarskatt.4.12815e4f14a62bc048f106ca.html | 2026-10-24 |

| Selected completed scope used in this revision | Official source | Actual read date |
|---|---|---|
| IL: selected residence, business classification, deductions, equipment/buildings, allocation/funds, capital/ISK, basic deduction, rates and credits, with relevant printed version/commencement notes; not the whole Act | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-12-02 |
| SFL: selected filing/extension, F-tax/preliminary declarations, assessment/payment, fees/relief and interest clauses | https://data.riksdagen.se/dokument/sfs-2011-1244.text | 2026-12-02 |
| Pension Act 2–4 and relevant transitions; SFB 59 kap. selected work-income populations/exclusions, not the whole Code | https://data.riksdagen.se/dokument/sfs-1994-1744.text ; https://data.riksdagen.se/dokument/sfs-2010-110.text | 2026-12-02 |
| SAL 2 kap. 1/4/5/14 payer/F-tax/amount dependencies and 3 kap. contribution population/base/rates with relevant transitions; levy 2–3; special deduction 1–3 | https://data.riksdagen.se/dokument/sfs-2000-980.text ; https://data.riksdagen.se/dokument/sfs-1994-1920.text ; https://data.riksdagen.se/dokument/sfs-2023-748.text | 2026-12-02 |
| 2026 amounts: bases, bands, contribution/provision rates, representation, saving deduction and fees; own-contribution seven-day composition and reconciliation guidance | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html ; https://www.skatteverket.se/egenavgifter | 2026-12-02 |
| Selected business classification, including foreign activity and distinct insurance/territorial tests | https://www.skatteverket.se/foretag/drivaforetag/foretagsformer/enskildnaringsverksamhet/inkomstavnaringsverksamhet.4.361dc8c15312eff6fd2b612.html | 2026-12-02 |
| Stockholm 2026: all 27 returned parish rows have municipality 18.22% and region 12.33%; parish church fee is not assumed | https://skatteverket.entryscape.net/rowstore/dataset/c67b320b-ffee-4876-b073-dd9236cd2a99?%C3%A5r=2026&kommun=STOCKHOLM | 2026-12-02 |
| ML 18 kap. 4–9/11/14–15/19–23/41: matched completed domestic SME conditions reused from the VAT review | https://data.riksdagen.se/dokument/sfs-2023-200.text | 2026-11-27 |
| Yield Tax Act selected 2/3 a–d/8/9/10 a clauses; household-work procedure selected 6–9/17 and relevant transitions | https://data.riksdagen.se/dokument/sfs-1990-661.text ; https://data.riksdagen.se/dokument/sfs-2009-194.text | 2026-12-02 |
| Public Service Act 5 kap. 3–7 and transitions; church-fee membership guidance | https://data.riksdagen.se/dokument/sfs-2025-986.text ; https://www.skatteverket.se/privat/skatter/arbeteochinkomst/askattsedelochskattetabeller/kyrkoavgift | 2026-12-02 |
| BFL 7 kap. 2 record retention; Time Act 2 ordinary weekend/holiday move | https://data.riksdagen.se/dokument/sfs-1999-1078.text ; https://data.riksdagen.se/dokument/sfs-1930-173.text | 2026-12-02 |
| Variable interest rates and calculation; declaration page expressly concerns income 2025/filing 2026, not a 2027 interface release | https://www.skatteverket.se/rantapaskattekontot ; https://www.skatteverket.se/privat/deklaration | 2026-12-02 |

Not yet confirmed: the actual client’s municipality/parish, insurance and active-business position, pension/fee payments, contribution reconciliation, qualifying capital bases and account events, and actual filing/assessment decisions. These examples do not establish those facts. Take the 2027 administrative interface and variable interest rate from the applicable instructions, not from assumptions about the 2026 page. This Guide does not supply an unverified NE R 1–R 47 field map, an automatic bank-statement classification, regional-relief eligibility or nonstandard waiting-period rates: those affected computations require their established method/evidence before use. No unsupported 2–5% building-depreciation range is retained. The specific pre 1938 working-person pension case remains non-usable with the partner-accountant referral above.

> Contributed by OpenAccountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-02. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `se-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/se-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
