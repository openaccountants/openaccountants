---
name: dk-income-tax
description: "Danish personal income tax for income year 2026, for residents who are employees or self-employed (selvstændig erhvervsdrivende). Covers statutory AM-bidrag bases and the 2026 age-year rule, bundskat 12.01%, kommuneskat and kirkeskat (2026 averages), the new 2026 bands from the personal tax reform: mellemskat 7.5% over DKK 641,200, topskat 7.5% over DKK 777,900 and toptopskat 5% over DKK 2,592,700, personfradrag DKK 54,100, beskæftigelsesfradrag, jobfradrag, the enacted 2026 senior and quarterly single-parent allowances, skatteloft 44.57% and 42%, share income at 27% and 42% over DKK 79,400, business deductions, depreciation, private car, virksomhedsordningen and kapitalafkastordningen, B-skat, årsopgørelse, the 1 July deadline, restskat and skattetillæg. Trigger on: Danish income tax, topskat 2026, mellemskat, toptopskat, AM-bidrag, personfradrag, beskæftigelsesfradrag, B-skat, årsopgørelse, restskat, self-employed tax Denmark. Out of scope: companies (dk-corporate-tax), share and pro"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/dk-income-tax"
  jurisdiction: "DK"
  tax_year: "2026"
  last_updated: "2026-12-04"
---

# Denmark: personal income tax, income year 2026

Tax year: the calendar year (indkomståret 2026). Currency: Danish kroner (DKK). Authority: Skattestyrelsen (skat.dk). This is the ordinary personal-income calculation for full residents with an independently established employee or self-employed category. Special regimes and foreign relief require their own method.

The 2026 personal-tax reform is enacted by Law 482 of 22 May 2024: mellemskat replaces the old topskat and new topskat and toptopskat layers apply. Read the dated PSL consolidation with its applicable amendments, including the unified personal allowance, the reduced bundskat, the share threshold and enacted Law 1000 of 17 November 2026 senior change. Rates below are 2026 figures; separately labelled historical and 2027 references must not be used as 2026 inputs. The sources identify the editions and sections read; they do not certify the absence of every later amendment.

## Who this applies to

- **Full tax liability.** Residence in Denmark or a continuous six-month stay generally brings worldwide earned and capital income into Danish taxation. Brief holidays abroad do not break that stay, and liability under that stay rule runs from its beginning. Buying a house alone does not start full liability before moving in. Holiday stays of no more than three consecutive months or 180 days in twelve months depend on the stay being a holiday without employment. Diplomats, EU employees and seamen have special rules. Establish the actual residence and liability period before calculating.
- **Limited liability.** PSL § 8 c provides a substitute for municipal tax for its listed KSL § 2 populations, and specified elective seamen/hydrocarbon cases. It uses the year's average municipal rate rounded down to a whole percentage: 25% for 2026. This is not a determination that any nonresident, PE, receipt or AM base qualifies. Use dk-cross-border for that separate population and treaty method.
- **Employees and the self-employed.** Use the statutory AM base and age-year rule below, not an unconditional percentage of every cash receipt. Established business profit is reported annually; VSO/KAO and actual B-tax depend on the chosen scheme and assessment.
- **Business or employment.** Classification must be independently established. This Guide supplies no invoice/instruction/risk test, binding-answer procedure or classification result. If the category is unresolved, do not use a salary or business worksheet to decide it.
- **Companies are out.** Use dk-corporate-tax for an ApS or A/S. An owner's independently classified salary and share income can enter the personal calculation; this does not classify every payment by an owner-managed company.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| AM-bidrag on the statutory salary, B-income or business base below | 8% | 2026 | https://skat.dk/en-us/individuals/b-income |
| AM-bidrag age rule under Law 96/2025 | 0% through 31 December in the year of the 17th birthday; 8% from the year of the 18th birthday | 2026 | https://www.retsinformation.dk/api/pdf/247917 |
| Bundskat (PSL § 6) | 12.01% | 2026 | https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/personskatteloven |
| Reduced bundskat for the no-municipal/no-PSL § 8 c population (including qualifying Christiansø residents) | 4.01% | 2026 | https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/personskatteloven |
| Personfradrag (PSL § 10), ordinary full-resident rule | DKK 54,100 (2025: DKK 51,600) | 2026 | https://svmn.dk/tal-og-metode/satser/regulering-af-beloebsgraenser/beloebsgraenser-i-skattelovgivningen-der-reguleres-efter-personskattelovens-20-2025-2026 |
| Mellemskat (PSL § 7), rate | 7.5% | 2026 | https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/personskatteloven |
| Mellemskat threshold (personal income after AM-bidrag, plus capital income over the amount below) | DKK 641,200 | 2026 | https://skat.dk/hjaelp/bundskat-mellemskat-topskat-og-toptopskat |
| Positive-capital exclusion, individual / qualifying full-year spouse calculation | DKK 55,000 / DKK 110,000 | 2026 | https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/personskatteloven |
| Topskat (PSL § 7 a), rate and threshold (personal income after AM-bidrag) | 7.5% over DKK 777,900 | 2026 | https://skat.dk/hjaelp/bundskat-mellemskat-topskat-og-toptopskat |
| Toptopskat (PSL § 8), rate and threshold (personal income after AM-bidrag) | 5% over DKK 2,592,700 | 2026 | https://skat.dk/hjaelp/bundskat-mellemskat-topskat-og-toptopskat |
| Kommuneskat, national average | 25.049% (rounded 25.0%) | 2026 | https://svmn.dk/tal-og-metode/satser/statistik-i-kommunerne/kommuneskatter-gennemsnitsprocenten-i-2026 |
| Kirkeskat, average for Folkekirken members | 0.867% | 2026 | https://svmn.dk/tal-og-metode/satser/statistik-i-kommunerne/kommuneskatter-gennemsnitsprocenten-i-2026 |
| Skatteloft I, personal income (PSL § 19, stk. 1) | 44.57% | 2026 | https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/personskatteloven |
| Skatteloft II, positive net capital income (PSL § 19, stk. 2) | 42.0% | 2026 | https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/personskatteloven |
| Skatteloft I, personal-income ceiling in the ceiling guidance | 44.57% | 2026 | https://info.skat.dk/data.aspx?oid=1948928 |
| Municipal rate above which skatteloft I cuts mellemskat (44.57 − 12.01 − 7.5) | 25.06% (computed: 44.57% − 12.01% − 7.5%) | 2026 | https://info.skat.dk/data.aspx?oid=1948928; https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/personskatteloven |
| Share income (aktieindkomst, PSL § 8 a) | 27% up to DKK 79,400, 42% above (2025: DKK 67,500) | 2026 | https://skat.dk/en-us/individuals/shares-and-securities/buying-and-selling-shares-and-securities; https://svmn.dk/tal-og-metode/satser/regulering-af-beloebsgraenser/beloebsgraenser-i-skattelovgivningen-der-reguleres-efter-personskattelovens-20-2025-2026 |
| Share income threshold, married couple living together at year end | DKK 158,800 | 2026 | https://skat.dk/en-us/individuals/shares-and-securities/buying-and-selling-shares-and-securities |
| Compensation for reduced tax value of negative net capital income (PSL § 11) | 8% on up to DKK 50,000 | 2026 | https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/personskatteloven |
| Beskæftigelsesfradrag on the qualified LL § 9 J base below | 12.75%, max DKK 63,300 (full at DKK 496,471) | 2026 | https://skat.dk/borger/fradrag/arbejdsrelaterede-fradrag/beskaeftigelses-og-jobfradrag |
| Jobfradrag on that same qualified base | 4.5% of income over DKK 235,200, max DKK 3,100 (full at DKK 304,089) | 2026 | https://skat.dk/borger/fradrag/arbejdsrelaterede-fradrag/beskaeftigelses-og-jobfradrag |
| Senior beskæftigelsesfradrag, each of the 5 income years before the pension-age year | 8.5%, max DKK 37,000 | 2026 | https://skat.dk/borger/fradrag/arbejdsrelaterede-fradrag/beskaeftigelses-og-jobfradrag |
| Single-parent beskæftigelsesfradrag, entitlement AND receipt of extra child allowance | One quarter of 11.5% for each qualifying quarter; max DKK 50,600 | 2026 | https://skat.dk/borger/fradrag/arbejdsrelaterede-fradrag/beskaeftigelses-og-jobfradrag |
| Single-parent full-year reference base; same quarterly conditions, not an eligibility award | DKK 440,000 (computed: DKK 50,600 ÷ 11.5%) | 2026 | https://skat.dk/borger/fradrag/arbejdsrelaterede-fradrag/beskaeftigelses-og-jobfradrag |
| Virksomhedsskat on profit kept in VSO | 22% (provisional) | 2026 | https://skat.dk/en-us/businesses/own-business/tax-on-own-business |
| Working spouse allocation, only under the full KSL § 25 A conditions below | up to 50% of adjusted profit, max DKK 295,900 | 2026 | https://info.skat.dk/data.aspx?oid=1976883 |
| Minor assets, immediate deduction | DKK 36,000 or less (2025: DKK 34,400) | 2026 | https://skat.dk/en-us/businesses/own-business/deduction-for-business-expenses |
| Plant and equipment pool, diminishing balance | up to 25% a year | 2026 | https://skat.dk/en-us/businesses/own-business/deduction-for-business-expenses |
| Write-off of a small mixed-use asset balance | below DKK 16,900 | 2026 | https://skat.dk/en-us/businesses/own-business/deduction-for-business-expenses |
| Green asset uplift, only the qualifying electric/battery asset classes and conditions below, acquired 1 Jan 2025 to 31 Dec 2026 | 108% depreciation base | 2026 | https://skat.dk/en-us/businesses/own-business/deduction-for-business-expenses |
| Qualifying buildings/installations, acquired from 1 Jan 2023 / earlier; full exclusions below | up to 3% / up to 4% a year | 2026 | https://info.skat.dk/data.aspx?oid=2083987 |
| Purchased goodwill, subject to acquisition/basis/year conditions below | up to 1/7 a year | 2026 | https://info.skat.dk/data.aspx?chk=220619&oid=2083994 |
| Private car used for business, rate method | DKK 3.94/km to 20,000 km, DKK 2.28/km above | 2026 | https://skat.dk/en-us/businesses/own-business/deduction-for-business-expenses |
| Business phone available for private use | DKK 3,500 added to profit | 2026 | https://skat.dk/en-us/businesses/own-business/deduction-for-business-expenses |
| Entertainment (repræsentation) | 25% deductible | 2026 | https://skat.dk/en-us/businesses/own-business/deduction-for-business-expenses |
| Return filing deadline, self-employed | 1 July of the following year | 2026 | https://info.skat.dk/data.aspx?oid=2284485 |
| B-skat instalments | 10, none in June and December | 2026 | https://skat.dk/en-us/individuals/b-income |
| Skattetillæg for late return (Skattekontrolloven § 73) | DKK 400 a day, max DKK 10,000; DKK 200 a day, max DKK 5,000 if taxable income is not above the mellemskat threshold | 2026 | https://info.skat.dk/data.aspx?oid=2284578 |
| Restskat surcharge (KSL § 61, stk. 2) | Opkrævningsloven § 7, stk. 2 rate plus 1.5 percentage points, rounded to one decimal; historical 2025-income rate 5.7%, not a 2026 rate | 2026 | https://info.skat.dk/data.aspx?oid=2169090; https://skat.dk/restskat |

Use the taxpayer's actual municipality and church membership/rate. The 25.049% municipal and 0.867% member church figures are national averages, not automatic taxpayer rates. The all-taxpayer church average has a different population. PSL § 20-indexed base amounts are rounded up to the next DKK 100; not every figure in the table is indexed. Separately published 2027 references are mellemskat DKK 659,900, topskat DKK 800,500, toptopskat DKK 2,668,200, personfradrag DKK 55,700 and share threshold DKK 89,600.

## The taxable base

Keep the four ordinary calculation buckets separate. PSL also recognizes CFC income; this is not an exhaustive investment-classification method.

1. **Personal income (personlig indkomst).** Taxable income not classified as capital income, with the deductions permitted by PSL § 3, including qualifying business costs, tax depreciation, AM and eligible pension items. Salary, B-income and business profit are not necessarily equal to the final personal-income base.
2. **Net capital income (kapitalindkomst).** Include the applicable PSL § 4 categories and deductible costs of earning them. Interest is a common example; securities, funds, trading, passive participations and business-scheme returns can have different categories. Do not classify them by a bank label. Positive net capital enters bundskat and, above the applicable exclusion, the separate mellemskat capital calculation. It does not enter the new topskat or toptopskat base.
3. **Share income (aktieindkomst).** Apply PSL § 4 a to the actual dividends/gains/losses. Its trading, fund and other exclusions matter: not every investment return is share income. Qualifying share income is outside ordinary taxable income and uses PSL § 8 a's separate scale and negative-share rules below.
4. **Taxable income (skattepligtig indkomst).** Combine the relevant personal and capital income and deduct the eligible ligningsmæssige fradrag, including the work/job/senior/single-parent allowances. Travel, union fees and other deductions require their own established legal eligibility; listing them is not a deduction award. Municipal and church tax use this base. Negative personal income and negative taxable income are different loss pools.

**The computation.** First establish the bases, actual residence/category, loss pools, spouse conditions and eligible allowances. For the ordinary full-year positive-income case:

- **AM-bidrag.** The rate is 8%, or 0% through 31 December in the year of the 17th birthday, effective from 1 January 2026. The employee/B-income base is the remuneration, benefits and pension items covered by AM §§ 2–3, with its actual taxable-benefit list, exempt remuneration, seamen/library-payment and pension/obligatory-pension exclusions. Employer pension contributions have their own statutory treatment; do not equate the complete AM base with gross cash salary. For a business outside VSO, use PSL § 3 personal business income before deducting its own AM and qualifying pension contributions. Deduct eligible carried negative personal income, excluding the part originating in pension contributions. Under VSO, use transferred taxable profit less capital return, plus withdrawn accumulated profit grossed up by its corresponding business tax and the personal-income interest correction; the statutory capital-return election and carried-loss/pension adjustments also apply (AM §§ 4–5).
- **Bundskat.** Compute 12.01% of the nonnegative personal-plus-positive-net-capital base, after applicable loss rules. For spouses cohabiting at year end, first offset one spouse's negative net capital against the other's positive net capital. Apply the personfradrag tax credit below; do not subtract it again after using it as a credit.
- **Mellemskat.** Personal component: 7.5% × max(personal income − 641,200, 0), subject to the personal ceiling. Capital component: calculate the difference between middle tax on personal income plus positive net capital above its DKK 55,000 exclusion and the personal-only middle tax, with the DKK 641,200 floor and capital ceiling. The spouse rules below can change the exclusion and allocation. A raw percentage of a negative difference is not tax.
- **Topskat.** 7.5% × max(personal income − 777,900, 0).
- **Toptopskat.** 5% × max(personal income − 2,592,700, 0).
- **Kommuneskat and kirkeskat.** Apply the actual rates to positive taxable income, then the corresponding personfradrag tax value. A simple subtraction must not create negative municipal/church tax. Treat a genuine negative taxable-income pool under PSL § 13 instead of losing it through a zero clamp.
- **Share income.** For a positive ordinary share base, 27% up to the available DKK 79,400 threshold and 42% above it. A year-end-cohabiting spouse's unused threshold can transfer, capped at one threshold; establish both spouses' actual income before using DKK 158,800. For negative share income, calculate the negative tax on the two bands and offset it against final tax, carrying an unused balance forward. A year-end-cohabiting spouse's positive share income is offset first; the remaining negative-tax computation uses the double threshold, proportionately if both are negative, and unused negative tax can offset the spouse's final tax. This does not replace any source-specific loss-eligibility test.
- **Skatteloft.** For personal income, reduce the mellemskat personal rate by the excess of bundskat + mellemskat + actual municipal rate over 44.57%. With 12.01% and 7.5%, the municipal trigger is 25.06%. Use the separate 42% ceiling for the incremental capital limb. Church tax is excluded; the new topskat and toptopskat are not reduced. VSO retained profit enters this personal calculation only when actually withdrawn, including its corresponding business tax.

**Spouses and capital.** For the DKK 55,000 exclusion, year-end cohabitation permits unused exclusion to transfer after offsetting negative capital against the other spouse's positive capital. The joint middle-tax capital calculation additionally requires cohabitation throughout a full income year. Compute each spouse's personal middle tax separately. Calculate joint incremental capital tax using the spouse with the higher personal base and DKK 110,000; allocate to the only spouse above the individual capital exclusion, or proportionately to their respective capital amounts above it if both exceed it. The statutory equal-personal-base tie uses the spouse with the larger deductions allowed only in taxable income. Spouse tax cohabitation follows actual KSL § 4 dates: separation/divorce and end of full liability can end it immediately, informal separation at the year's end, and reunion when it occurs. No case below supplies those missing facts.

**Personfradrag and negative capital.** The DKK 54,100 personfradrag is a tax credit valued at the municipal/church rates and bundskat rate, not a deduction that lowers every personal-income band. Apply it after the statutory loss adjustments. Unused bundskat-valued credit goes in order to mellemskat, topskat, toptopskat and the PSL § 8 a(2) share tax; unused municipal/church tax value is applied as provided by §§ 9/12. Year-end-cohabiting spouses can use the other's genuinely unused value under current § 10(2). Special researcher-regime and part-year/nonresident qualifications remain separate. Do not use both credit and a second subtraction. The 8% negative-net-capital compensation applies to the first DKK 50,000 only for persons liable to municipal/§ 8 c tax; offset in the statutory state/share/municipal/church order. Year-end spouses first offset positive capital, can transfer unused DKK 50,000 capacity, and then unused credit subject to § 11.

**Work allowances.** For LL § 9 J/9 K, construct the qualified AM base rather than copying a cash-wage figure. It includes the listed AM § 2(1) remuneration/pension items, subject to AM § 3, and business bases under §§ 4–5. Include eligible ratepension/terminating-annuity amounts to the extent of PBL § 19 disregard and the employer-reported ATP contributions; exclude the specified PBL § 19(2)/(4) amounts. The foreign-employer/foreign-work/treaty-resident-abroad exception applies. A negative result gives zero allowance. Then calculate 12.75%, capped at DKK 63,300, and 4.5% of the amount above DKK 235,200, capped at DKK 3,100. They reduce taxable income, not AM or the personal-income bands.

The enacted 2026 senior allowance is 8.5% of that qualified base, capped at DKK 37,000, in each of the five income years before the pension-age year. It does not apply in the pension-age year. The earlier senior table and proposal-only description are superseded and must not be used for 2026. The single-parent allowance requires both entitlement to and receipt of ekstra børnetilskud: apply one quarter of 11.5% of the qualified annual base for each qualifying quarter, capped at DKK 50,600. Do not award a full year's percentage from one quarter's receipt.

**Business profit.** Deduct documented costs of acquiring, securing and maintaining the business income to the actual business share, subject to their legal category. Adjust the accounts for private and nondeductible amounts before using the profit base.

- Entertainment of business contacts, including restaurant meals and gifts: 25% deductible with vouchers and the business occasion recorded; add back the other 75%. Advertising is a separate category.
- One-off business-establishment costs are not deductible under this running-cost rule. Ordinary rent, phone or wage costs paid within the six months before starting can qualify item by item; the actual payment timing matters.
- A home office must be arranged so that it cannot be used privately; merely not using it privately is insufficient. Allocate qualifying furniture by actual business use.
- Phone/internet: deduct eligible costs and add DKK 3,500 for actual taxable private availability. A home internet connection giving the required near-work access to the business network is excepted. Taxable phone plus internet gives one combined value, not two. For a married/registered-partner couple cohabiting at year end, the 25% discount requires the actual combined taxable value to reach DKK 4,600: each applicable DKK 3,500 value becomes DKK 2,625 in the accounts. The cited source's field 462 is the gross DKK 3,500, not the discounted amount; its field description is a source model, not a future-schema assurance.
- Assets costing DKK 36,000 or less, or with a life of no more than three years, can be deducted immediately under the stated asset rule. Use VAT-exclusive cost only where entitled to deduct that VAT, otherwise VAT-inclusive cost; test items designed to function together together. Other qualifying plant/equipment goes to a pool with depreciation up to 25%. A mixed-use asset has a separate schedule: when its balance is below DKK 16,900, only the business fraction is immediately deductible.
- The 108% green base is restricted to qualifying brand-new, electric/battery-operated business-only plant/equipment acquired 1 January 2025–31 December 2026. Passenger cars, ships, software and fossil-capable assets are excluded. Use its separate balance; do not combine the uplift with immediate deduction or an immediate small-balance write-off.
- Buildings/installations require actual business use and completion and are treated separately for each building. AL § 14 excludes offices; the specified banking/credit/insurance/securities/financial-payment businesses; postal operations except industrial-style sorting; dwellings and related uses except the stated hotels/camping cabins, residential institutions and social-service/child-law buildings subject to equivalent wear; hotels/care homes divided into owner-occupied units; and hospitals, maternity/medical/dental/physiotherapy and other disease-treatment clinics. An excluded office/finance/post ancillary building or room can qualify only when attached to an eligible business building and serving that same business. Under the same conditions, qualifying excavations/roads/yards/parking/fences can qualify, but not land cost. Ancillary structures serving an excluded business building are also excluded, except garages/laboratories under the statutory provision. Do not equate the word commercial with eligibility.
- Installations exclusively serving eligible buildings generally follow the building, except installations already separately depreciable under AL § 15(2)/(3). Other exclusively business installations are separate assets (same-building/same-year acquisitions can be grouped). For mixed business/private installations, calculate on total cost and deduct only that year's business fraction. No installation depreciation is allowed in one/two-family dwellings or, for owners of residential condominium units, installations in that building.
- The ordinary building/installation maximum is 3% of acquisition cost from the acquisition year, or 4% for acquisitions before 1 January 2023. Actual physical deterioration despite normal maintenance that exhausts value within 33 years permits the corresponding straight-line life rate; the older-acquisition branch uses its separate 25-year test and 3% plus the corresponding life rate. Apply the statutory associated-building/vintage branches separately. On disposal of mixed pre-/post-2023 fractional interests, the earliest acquired fraction is treated as disposed of first. Do not depreciate in the disposal/demolition year or a year wholly outside business use.
- Purchased goodwill: AL § 40(1) permits up to 1/7 annually from the year of a final binding transfer agreement on the actual cash-equivalent acquisition cost. No depreciation is allowed in the sale/abandonment year. The excluded seller is the actual SEL § 3(1)(9)/(18) entity: a pension fund under the specified supervision (or an individually exempted other fund), or the specified labour-market-related life insurance company; not any person receiving a pension. For a controlled person/company or company/company transfer, reduce the buyer's goodwill basis by the seller's non-depreciable acquisition cost. Control includes the statutory more-than-50% capital/vote/ownership tests and agreement/articles/common-management control; person-to-person transfers are not that § 40(5) rule. Cash conversion, acquisition expenses attributable to completing the purchase and later contractual price reductions affect the basis. For pre-1998 assets, apply § 60's separate maximum 10%/remaining-protection rule and the actual historic eligibility; do not award that eligibility here.
- Listed purchased intangibles ordinarily use the binding-agreement-year 1/7 rule, no disposal-year depreciation, and their actual cash-equivalent basis. A shorter legally protected period uses the corresponding remaining-period rate; hydrocarbon rights have their separate right-period rule, and the § 12 B(7) identical recipient/payer transfer exception prevents the ordinary deduction. An unlimited software-use right belongs to the plant/equipment method, not automatically to this intangible rule. Reduce an asset's acquisition basis to the extent an LL § 8 N(6) software-wage deduction was actually claimed; this does not establish that separate deduction's eligibility.
- The dated AL consolidation still prints the old § 40(7) payment-deferral provision. Law 749 § 2/§ 5 repeals it and renumbers the former (8) to (7) for the stated mutually binding transfer agreements entered into on or after 1 January 2026. Do not use that old deferral paragraph for a qualifying 2026 agreement. The purchaser's § 40(1)/(4)/(5) rules above remain distinct. This Guide supplies no self-created-goodwill deduction or universal non-deductibility result.
- Private car: choose the actual business share of eligible costs or DKK 3.94/km for the first 20,000 business km and DKK 2.28/km above, with a mileage log. Do not add fuel or insurance again to the rate. No employee-reimbursement entitlement is determined here. A VSO car available privately has the separate company-car benefit treatment.
- Private costs are excluded. Keep the actual VAT treatment out of the income-tax profit basis. This Guide supplies no universal deduction/non-deduction result for fines, income-tax payments or drawings; establish the category before making any adjustment, rather than treating their removal from this list as permission to deduct.

**VSO and KAO.** VSO requires separate business/private finances from the start. It permits qualifying retained profit at provisional 22%; actual later withdrawal brings personal taxation with credit for the corresponding business tax. Business interest can be treated in the personal-income calculation under that scheme. KAO puts the calculated capital return in capital income; its cap is the higher of the relevant business profit or total negative net capital income excluding that return. The source describes preliminary field 184 and final boxes 147 (VSO)/141 (KAO); these are read source-model instructions, not a 2027 interface guarantee. Establish the actual choice and accounting facts. For bespoke restructuring, scheme succession, exit or a large withdrawal's consequences, check this point with one of our partner accountants; this does not suspend the ordinary calculation above.

For a **working spouse**, business income ordinarily belongs to the predominant operator, with the capital-return ownership rule separately applied. The requested § 25 A(3) allocation requires both spouses to work substantially and cohabit at year end; it cannot exceed 50% of adjusted profit or DKK 295,900 and cannot be manifestly disproportionate to actual work. Adjust profit by adding included interest expenses and losses on both receivables and debt (kurstab), and subtracting included interest/dividend receipts and gains on both receivables and debt (kursgevinster). Reduce the operator's personal/taxable/AM income by the transfer; it enters those bases for the receiving spouse. Cessation of cohabitation during the year disapplies this route; the statute separately addresses pre-cessation income and death. A valid spouse wage agreement requires the withholding/payment duties and reasonable pay; if used for any part of the year, neither the 50% route nor § 25 A(8) applies. Under the distinct § 25 A(8) route, substantial equal work and equal liability permit a requested objectively justified result split with matching asset/liability proportions only if the spouses bear liability in the same extent throughout the entire income year and that liability condition is already met at the beginning of the income year. Both spouses must communicate any reversal of a (3)/(8) choice by 30 June in the second year after the income year. These alternatives cannot be mixed simply to maximize allowances.

**Losses.** Keep actual current and carried **negative taxable income**, **negative personal income** and any source-restricted share/business loss separate. Apply the PSL § 13 order before the personfradrag credit; use available losses in the earliest permitted year, not by choosing a later high-tax year.

- Negative taxable income: value it at the actual municipal/church rates (or the § 8 c substitute where applicable), offset that value against bundskat, mellemskat, topskat, toptopskat and § 8 a(2) share tax in that order, and carry the remaining loss against later taxable income only to the extent it could not be used earlier. For year-end-cohabiting spouses, the amount unused after the first current-year offset must be used as far as possible against the other's taxable income and then the specified state/share tax. Observe the statutory own-versus-spouse and older-loss priorities; do not claim a double reduction.
- Negative personal income under § 13(3): offset current positive capital before calculating bundskat/mellemskat; carry the remainder first against later capital and then personal income, only where it could not be used earlier. Apply the specific married branch in § 13(4) where its conditions hold: offset against the other spouse's personal income, then combined positive capital, own positive capital first. The later-year order is combined positive capital, own personal income, then the spouse's personal income, with the statutory priority for the spouse's own unused losses. Use the actual year-end cohabitation facts, not a presumed married worksheet.
- For spouse transfers, exclude personal income taxed abroad and not here and the loss portion corresponding to expenses deducted abroad, with the statutory LL § 33 A/seamen exceptions. The passive-business classes in PSL § 4(1)(9)/(11) are ring-fenced to the same business; the statutory old approved-ship exception is separate. Transparent-entity business losses are also ring-fenced unless the substantial-participation/current-or-36-month ownership-period exception applies; § 13(6) has priority over that branch. Do not turn a source-restricted loss into a general deduction.
- A reconstruction composition, debt relief or general voluntary creditor composition can reduce unused losses/negative share tax under § 13 a before later use. Establish that separate reduction and spouse-business facts; for the bespoke debt-settlement calculation, check this point with one of our partner accountants. This Guide does not certify hobby-loss eligibility or an unexamined investment's source-loss status.

## Deadlines and filing

- **Forskudsopgørelse (preliminary assessment).** The cited business source describes expected profit in field 221 or loss in field 435, recalculation and acceptance, then the actual card/B-tax result. Update a changed forecast. Those read field models do not certify future portal availability.
- **B-skat.** The actual assessment has ten instalments, none in June or December. Fixed B-income uses the source's applicable field 210 or 207; business profit is a separate category. For an eligible one-off amount, calculate AM on its actual base/age rule, then tax at the actual withholding rate on the amount after AM. Add B-tax and AM, then round the combined payable amount UP to the nearest whole DKK; do not round the two components separately. Do not infer a B-tax assessment from profit alone.
- **Årsopgørelse (tax assessment notice).** The source's 23 March 2026 statement concerns 2025 income; no March 2027 opening date is supplied here. Check the actual issued assessment. The statutory duty to provide income/property/foreign-asset and source-loss information remains; independent third-party information that is or should be reported and used/locked in the assessment can be excepted under SKL § 2(2). No paper/form arriving is not an exemption from a required oplysningsskema.
- **Return deadline.** The ordinary business/oplysningsskema deadline is 1 July following the income year: baseline **1 July 2027** for 2026. Ordinary annual-assessment recipients generally have 1 May; the specified business/servicemeddelelse/opt-in populations instead have 1 July. If a §§ 10–12 deadline falls the day before or on a Saturday, Sunday or holiday, information given by the next weekday at **09:00** is timely. An individual extension requires an actual request and special reasons, or an applicable authority group-extension decision. No mid-March request opening or automatic extension is supplied.
- **Restskat.** Start with the actual final-tax computation, including the statutory transferred restskat and applicable pension-tax charge, less the prepayments credited under KSL § 60. The ordinary annual surcharge is the OPKL § 7(2) rate plus 1.5 percentage points, rounded to one decimal. Timely assessments issued before the September system cutoff can carry the statutory principal limit plus its corresponding surcharge into next year's preliminary tax. The principal base DKK 18,300 is indexed to DKK 25,200 for income year 2026; the **DKK 25,368 historical 2025** amount includes that year's surcharge and is not the 2026 principal. Amounts collected for a year with transferred restskat cover that transferred amount first. The stated collection priority puts income tax before property-value/land taxes and the specified property-tax interest, and AM before A-tax/B-tax. Remaining ordinary restskat falls in three instalments due 1 August, 1 September and 1 October of the following year, timely through each month's 20th; no rolled 2027 payment calendar is certified. The statutory minimum-rate/collection rules are DKK 500, and only whole kroner are collected. Late assessments, departure and death have separate rules; use the actual notice rather than forcing this ordinary calendar on them.

## Penalties and interest

- **Late return (skattetillæg, Skattekontrolloven § 73).** For an actual § 5 taxpayer whose required § 2 information is late, the current charge is DKK 400 for each day late, at most DKK 10,000. For an individual whose actual **taxable income (skattepligtige indkomst)** does not exceed the 2026 PSL § 7 threshold DKK 641,200, it is DKK 200/day, at most DKK 5,000. This is not the personal-income band base or the new-top threshold DKK 777,900. Apply the actual deadline/§ 13 rule, actual granted extension and exclusions: an annual-assessment-only recipient, recipient only of reported assessment figures, or the guidance's timely voluntary oplysningsskema opt-in is excluded under the cited guidance. On application the authority can remit all or part in special cases; do not assume a grant. Missing timely information can also support an estimated assessment under § 74; where information is insufficient, its prior reasonable-time request and statutory unannounced-control exception matter. The § 74(1)–(3) estimation route does not apply to controlled transactions covered by § 46.
- **Late return and restskat.** Where the reporting duty was not met on time, the restskat and annual surcharge bear the OPKL § 7(2) rate plus 0.4 percentage points per started month from 1 September following the income year through issue of the assessment. Late payment has its separate OPKL-plus-0.4-per-started-month rule from the due date. Neither is a simple annual percentage or an invented current rate.
- **Restskat surcharge.** The ordinary annual surcharge does not depend on the return being late. The cited 5.7% is for **2025 income/2026 payment**. No actual 2026-income percentage is supplied. The 2025 voluntary-payment illustration uses 3.7% daily interest from 1 January through 1 July 2026 and the stated actual payment conditions; it is not an instruction to use that rate for 2026 income.
- **Wrong returns.** This Guide supplies no fine amount or offence determination. For suspected deliberate or grossly negligent under-reporting and its criminal/sanction consequences: Check this point with one of our partner accountants.

## Cross-border points

- For actual entry/exit from full tax liability, PSL § 14 generally annualizes personal, capital and taxable income, computes the full-year tax and reduces it by the statutory part-year ratio. Its alternative election uses whole-year information and removes tax attributable to the nonliable period; make the statutory election with the § 2 information for the year full liability ends, and observe the 30 June reversal deadline in the second calendar year after that income year. Do not substitute a full-year worksheet for missing residence-period facts; use dk-cross-border for the separate foreign method.
- Limited liability retains the listed-population PSL § 8 c substitute context above. This Guide supplies no complete nonresident AM/PE/treaty result.
- A full resident must include applicable foreign income, but no treaty exemption or foreign-credit award/computation is supplied here. Establish that separate relief under dk-cross-border; a sibling link is not proof of eligibility.
- Share-income exit-tax questions belong in dk-capital-gains; no trigger, valuation or deferral is determined here.
- Researchers/key employees under KSL §§ 48 E–48 F are outside the ordinary calculation, including its stated special personfradrag restriction; use dk-payroll/dk-cross-border for actual eligibility.

## Worked examples

### Example 1: sole trader, average municipality

Mette runs a personally owned design business outside VSO. Her 2026 profit is DKK 500,000. She has no other income, no capital income, is not a church member and lives in a municipality at the 2026 average rate of 25.049%.

**Worksheet conditions:** IF Mette is a full-year ordinary resident in the year-of-18-or-later AM population, the stated profit is the correct statutory business and allowance base, and no additional applicable pension, senior, single-parent, spouse or credit adjustment changes this worksheet, the following arithmetic applies. These are unproved scenario premises, not added client facts or an assessed bill.

AM-bidrag is 8% of DKK 500,000, so DKK 40,000. Personal income is DKK 460,000. Beskæftigelsesfradrag is 12.75% of 500,000 = 63,750, capped at DKK 63,300. Jobfradrag is 4.5% of (500,000 − 235,200) = 11,916, capped at DKK 3,100. Taxable income is 460,000 − 63,300 − 3,100 = DKK 393,600.

Kommuneskat is 25.049% of (393,600 − 54,100), which is DKK 85,041.36. Bundskat is 12.01% of (460,000 − 54,100), which is DKK 48,748.59. Personal income is under DKK 641,200, so no mellemskat, topskat or toptopskat. Total tax including AM-bidrag is about DKK 173,789.95.

```oa-check
name: Example 1, sole trader, profit DKK 500,000, average kommuneskat (2026)
inputs:
  profit: 500000
  kommune_rate_pct: 25.049
steps:
  - am_bidrag: profit * 0.08
  - personal_income: profit - am_bidrag
  - employment_allowance: min(profit * 0.1275, 63300)
  - job_allowance: clamp((profit - 235200) * 0.045, 0, 3100)
  - taxable_income: personal_income - employment_allowance - job_allowance
  - kommuneskat: (taxable_income - 54100) * kommune_rate_pct / 100
  - bundskat: (personal_income - 54100) * 0.1201
  - mellemskat: max(personal_income - 641200, 0) * 0.075
  - total_tax: am_bidrag + kommuneskat + bundskat + mellemskat
expected:
  am_bidrag: 40000
  taxable_income: 393600
  kommuneskat: 85041.355
  bundskat: 48748.59
  total_tax: 173789.945
```

### Example 2: high earner, skatteloft and share income

Lars is self-employed outside VSO with a 2026 profit of DKK 1,000,000. He lives in a municipality at 26.30%, is not a church member, has no net capital income, and receives DKK 100,000 of dividends.

**Worksheet conditions:** IF Lars meets the ordinary full-year resident/year-of-18-or-later AM and statutory profit/allowance-base conditions, no additional adjustment/credit changes the worksheet, and DKK 79,400 is his actual available share threshold, the following arithmetic applies. His marital status, spouse income, other share losses and additional relief are not supplied; do not infer them from this example. These conditions are not new facts or an assessed bill.

AM-bidrag is DKK 80,000, so personal income is DKK 920,000. Both allowances are at their caps (DKK 63,300 and DKK 3,100), so taxable income is DKK 853,600.

Skatteloft: 12.01 + 7.5 + 26.30 = 45.81%, which is 1.24 points above 44.57%. Mellemskat is therefore charged at 6.26% instead of 7.5%: 6.26% of (920,000 − 641,200) = DKK 17,452.88. Topskat is 7.5% of (920,000 − 777,900) = DKK 10,657.50 and is not cut. Toptopskat does not apply. Bundskat is 12.01% of (920,000 − 54,100) = DKK 103,994.59. Kommuneskat is 26.30% of (853,600 − 54,100) = DKK 210,268.50.

The dividends are share income: 27% of DKK 79,400 plus 42% of DKK 20,600 = DKK 30,090. This is gross share-tax arithmetic, not a supplied withholding or payment fact. Under PSL § 8 a, withholding on the lower-band share income can be final tax; withholding attributable to the upper band and the specified excess-withholding cases is reconciled in final tax. Establish actual withholding before any amount due or refund.

```oa-check
name: Example 2, profit DKK 1,000,000 at 26.30% kommuneskat with skatteloft, plus DKK 100,000 dividends (2026)
inputs:
  profit: 1000000
  kommune_rate_pct: 26.30
  dividends: 100000
steps:
  - am_bidrag: profit * 0.08
  - personal_income: profit - am_bidrag
  - employment_allowance: min(profit * 0.1275, 63300)
  - job_allowance: clamp((profit - 235200) * 0.045, 0, 3100)
  - taxable_income: personal_income - employment_allowance - job_allowance
  - ceiling_excess_pct: max(12.01 + 7.5 + kommune_rate_pct - 44.57, 0)
  - mellemskat_rate_pct: 7.5 - ceiling_excess_pct
  - mellemskat: max(personal_income - 641200, 0) * mellemskat_rate_pct / 100
  - topskat: max(personal_income - 777900, 0) * 0.075
  - toptopskat: max(personal_income - 2592700, 0) * 0.05
  - bundskat: (personal_income - 54100) * 0.1201
  - kommuneskat: (taxable_income - 54100) * kommune_rate_pct / 100
  - share_tax: min(dividends, 79400) * 0.27 + max(dividends - 79400, 0) * 0.42
  - total_tax: am_bidrag + bundskat + mellemskat + topskat + toptopskat + kommuneskat + share_tax
expected:
  taxable_income: 853600
  mellemskat_rate_pct: 6.26
  mellemskat: 17452.88
  topskat: 10657.50
  bundskat: 103994.59
  kommuneskat: 210268.50
  share_tax: 30090
  total_tax: 452463.47
```

## Ask the client first

1. Actual residence and liability dates, municipality and church membership/rate; any part-year or special-regime facts.
2. Independently established employee/business/company category; actual salary/benefit/pension/ATP and statutory AM/allowance-base records. This Guide does not decide classification.
3. Actual VSO/KAO choice/accounts, and spouse work, cohabitation, liability, profit adjustments and any wage agreement/allocation request.
4. Actual personal/capital/share categories, interest, dividends/gains/losses and carried pools; both spouses' relevant income/unused thresholds and any independently established foreign relief.
5. Date of birth and the actual pension-age year; entitlement to AND receipt of extra child allowance in each qualifying quarter; other actual eligible deductions/credits.
6. The actual preliminary assessment, paid B-tax/other prepayments, information deadline/extensions and final assessment/payment notice. None of the original examples establishes those missing records.

## Sources

| Source / completed selected scope | URL | Read on |
|---|---|---|
| Read for Bundskat (PSL § 6), Bundskat on Christiansø, Personfradrag (PSL § 10), Mellemskat (PSL § 7), rate: Skatte- og Vækstministeriet, Personskatteloven rates and thresholds 2026 and 2027 | https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/personskatteloven | 2026-12-04 |
| Skatte- og Vækstministeriet, amounts indexed under PSL § 20, 2025-2026 | https://svmn.dk/tal-og-metode/satser/regulering-af-beloebsgraenser/beloebsgraenser-i-skattelovgivningen-der-reguleres-efter-personskattelovens-20-2025-2026 | 2026-12-04 |
| Read for Kommuneskat, national average, Kirkeskat, average for Folkekirken members: Skatte- og Vækstministeriet, average municipal and church tax 2026 | https://svmn.dk/tal-og-metode/satser/statistik-i-kommunerne/kommuneskatter-gennemsnitsprocenten-i-2026 | 2026-12-04 |
| Law 482/2024: actual PSL/LL reform, loss amendments and application provisions | https://www.retsinformation.dk/eli/lta/2024/482 | 2026-12-04 |
| PSL 1284/2021: selected bases, capital/share classification, credits/losses/part-year rules; dated baseline with actual amendments | https://www.retsinformation.dk/eli/lta/2021/1284 | 2026-12-04 |
| Read for Restskat surcharge (KSL § 61, stk. 2): Skattestyrelsen, restskat for 2025 (5.7%, DKK 25,368) | https://skat.dk/restskat | 2026-12-04 |
| Read for Mellemskat threshold (personal income after AM-bidrag, plus capital income over the amount below), Topskat (PSL § 7 a), rate and threshold (personal income after AM-bidrag), Toptopskat (PSL § 8), rate and threshold (personal income after AM-bidrag): Skattestyrelsen, bundskat, mellemskat, topskat and toptopskat 2026 | https://skat.dk/hjaelp/bundskat-mellemskat-topskat-og-toptopskat | 2026-12-04 |
| Read for Beskæftigelsesfradrag (LL § 9 J), Jobfradrag, enacted 2026 senior allowance, Single-parent beskæftigelsesfradrag (quarterly entitlement and receipt): Skattestyrelsen, beskæftigelses- og jobfradrag 2026 | https://skat.dk/borger/fradrag/arbejdsrelaterede-fradrag/beskaeftigelses-og-jobfradrag | 2026-12-04 |
| Read for the points the body cites to it: Skattestyrelsen, tax card and personal allowance | https://skat.dk/en-us/individuals/tax-card | 2026-12-04 |
| Read for AM-bidrag (labour market contribution) on salary, B-income and business profit, AM-bidrag age rule, B-skat instalments: Skattestyrelsen, B-income, AM-bidrag and B-skat instalments | https://skat.dk/en-us/individuals/b-income | 2026-12-04 |
| Read for Virksomhedsskat on profit kept in VSO: Skattestyrelsen, tax on own business (fields, VSO, KAO, 1 July) | https://skat.dk/en-us/businesses/own-business/tax-on-own-business | 2026-12-04 |
| Read for Minor assets, immediate deduction, Plant and equipment pool, diminishing balance, Write-off of a small mixed-use asset balance, Green asset uplift (new, no private use, bought 1 Jan 2025 to 31 Dec 2026): Skattestyrelsen, deduction for business expenses | https://skat.dk/en-us/businesses/own-business/deduction-for-business-expenses | 2026-12-04 |
| Read for Share income (aktieindkomst, PSL § 8 a): Skattestyrelsen, share income rates 2026 | https://skat.dk/en-us/individuals/shares-and-securities/buying-and-selling-shares-and-securities | 2026-12-04 |
| Read for the points the body cites to it: Skattestyrelsen, tax liability | https://skat.dk/en-us/individuals/taxation-in-denmark/tax-liability | 2026-12-04 |
| Den juridiske vejledning, skatteloft (PSL § 19) | https://info.skat.dk/data.aspx?oid=1948928 | 2026-12-04 |
| Den juridiske vejledning, skattetillæg under Skattekontrolloven § 73 | https://info.skat.dk/data.aspx?oid=2284578 | 2026-12-04 |
| Read for Return filing deadline, self-employed: Den juridiske vejledning, 1 July deadline for individuals | https://info.skat.dk/data.aspx?oid=2284485 | 2026-12-04 |
| Den juridiske vejledning, payment of restskat (KSL § 61) | https://info.skat.dk/data.aspx?oid=2169090 | 2026-12-04 |
| Den juridiske vejledning, spouses' tax calculation (KSL § 25 A) | https://info.skat.dk/data.aspx?oid=1976883 | 2026-12-04 |
| Read for Buildings bought from 1 Jan 2023 / earlier: Den juridiske vejledning, depreciation of buildings | https://info.skat.dk/data.aspx?oid=2083987 | 2026-12-04 |
| Purchased goodwill/selected intangibles, pinned 2026-1 guidance; apply actual statutory amendment below | https://info.skat.dk/data.aspx?chk=220619&oid=2083994 | 2026-12-04 |
| Unified personal allowance and application | https://www.retsinformation.dk/eli/lta/2023/1564#P1 | 2026-12-04 |
| Reduced bundskat and application | https://www.retsinformation.dk/eli/lta/2024/108 | 2026-12-04 |
| Share threshold amendment/application | https://www.retsinformation.dk/eli/lta/2024/1691#P4 | 2026-12-04 |
| Enacted 2026 senior change/effective limb | https://www.retsinformation.dk/eli/lta/2026/1000#P6 | 2026-12-04 |
| Full work/job allowance bases and quarterly qualification | https://www.retsinformation.dk/eli/lta/2025/1500 | 2026-12-04 |
| AM statutory base §§ 1–5 | https://www.retsinformation.dk/eli/lta/2020/121 | 2026-12-04 |
| Law 96/2025: AM age-year rule/application and SKL label amendment | https://www.retsinformation.dk/api/pdf/247917 | 2026-12-04 |
| KSL spouse cohabitation/allocation §§ 4/25 A | https://www.retsinformation.dk/eli/lta/2024/460 | 2026-12-04 |
| SKL duties/individual deadlines/roll/extensions/§§ 73–74 | https://www.retsinformation.dk/eli/lta/2024/12 | 2026-12-04 |
| Current surcharge rates/application, Law16/2025 | https://www.retsinformation.dk/eli/lta/2025/16 | 2026-12-04 |
| AL eligible buildings/installations/rates/indexation, §§ 14–17/46 | https://www.retsinformation.dk/eli/lta/2025/1222/xml | 2026-12-04 |
| AL goodwill/intangibles § 40 and historic § 60; actual agreement-date application below | https://www.retsinformation.dk/eli/lta/2025/1222 | 2026-12-04 |
| Actual excluded-seller entity definitions, SEL § 3(1)(9)/(18), not any pension recipient | https://www.retsinformation.dk/eli/lta/2026/984 | 2026-12-04 |
| Goodwill deferral repeal/renumbering and agreement-date application | https://www.retsinformation.dk/eli/lta/2025/749#P2 | 2026-12-04 |
| AL 40 C/42 amendment effective 2027; no 2026 goodwill-rule change supplied by it | https://www.retsinformation.dk/eli/lta/2026/615#P3 | 2026-12-04 |
| Actual software basis reduction / effective scope, Law 1000 § 3/§ 12 | https://www.retsinformation.dk/eli/lta/2026/1000#P3 | 2026-12-04 |

Not yet confirmed: the actual restskat percentage for 2026 income, the 2027 assessment-opening date, fine amounts, the full nonresident AM method, and hobby/source-restricted loss eligibility beyond the statutory conditions stated here. These outcomes are not supplied for execution. The actual 2026 indexed restskat principal and restored statutory loss order are supplied above; a final inclusive bill still needs its actual surcharge/assessment. The 2025 voluntary-payment references are historical, not a future-year rate instruction. The omitted invoice classifier and universal fines/income-tax/drawings deduction statements provide no legal result in either direction.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-04. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `dk-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/dk-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
