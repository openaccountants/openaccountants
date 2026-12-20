---
name: gr-income-tax
description: "Greek personal income tax for 2026, filed in 2027. Compute employee and freelancer tax, rent, electronic spending and credits. Check enacted 2027 transitions separately from the announced prepayment change."
version: 2.7
type: computation
jurisdiction: GR
tax_year: 2026
last_updated: 2026-12-19
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
---

# Greece: personal income tax, tax year 2026

**Use the year income was earned.** For the 2026 return filed in 2027, three qualifying children still give a 9% second band under the family scale, subject to the age rules below. For income earned in 2027 they bring the first two bands to zero under [Law 5355, articles 4 and 53(3), as set out in AADE O.3055](https://www.aade.gr/sites/default/files/2026-11/ADA%20O3055.pdf). The advance-tax rate needs a separate check before quoting an amount due.

- Moving to or from Greece, non-residents, the 5A, 5B and 5C regimes, withholding on payments abroad: `gr-cross-border`
- EFKA social contributions for the self-employed: `gr-efka`
- EFKA contributions on employees' pay: `gr-employee-contributions`
- Company income tax: `gr-corporate-income-tax`
- VAT: `gr-vat-return`
- Overview of the system: `gr-tax-overview`

## Who this applies to

This covers ordinary individual income under the Greek Income Tax Code (Law 4172/2013). Start with the calendar year. Greek tax residents generally report worldwide income, non-residents only taxable Greek-source income. Check special regimes and treaties first.

Separate employment and pensions, business profits, capital income and capital gains (arts. 7–8). Use `gr-capital-gains` for property and securities. For property transfers Law 5355/2026 art. 13 extends the art. 41 suspension through 31 December 2027.

## Rates, bands and thresholds

Apply the following marginal rates for 2026 to ordinary taxable employment and pension income, then add non-farm business profit on top (arts. 15 and 29).

| Income slice in EUR | Standard | With qualifying children under art. 11(1)(β) | 2026 source |
|---|---|---|---|
| First 10,000 | 9% | 0% for four or more | [Art. 15](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |
| Over 10,000 to 20,000 | 20% | 18%, 16%, 9%, 0% for one, two, three, four or more respectively | [Art. 15](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |
| Over 20,000 to 30,000 | 26% | 24%, 22%, 20%, 18% for one to four, then reduce by two percentage points per extra child | [Art. 15](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |
| Over 30,000 to 40,000 | 34% | Same | [Art. 15](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |
| Over 40,000 to 60,000 | 39% | Same | [Art. 15](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |
| Over 60,000 | 44% | Same | [Art. 15](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |

For ages up to 25 the first two bands are zero. For ages 26–30 both are 9% unless the zero rate applies. **From tax year 2027** three or more qualifying children give 0% in both bands (Law 5355/2026 arts. 4 and 53(3)). Confirm age cut-offs for birthdays at a boundary.

Individual farm profits use a separate scale calculation. From 2026 professional farmers receiving at least 50% of their income from farming get zero in the first two bands on those profits. Check legal farmer status and the income test. Verify the separate art. 29(3) conditions and income exclusions before allowing art. 16 for farming. Apply the reduction only once to qualifying combined income.

### Dependants and reductions

- Check unmarried children under art. 11(1)(β), including minors up to 18 and adults through 25 in qualifying education or training, on the unemployment register or in military service. Check co-residence and the EUR 3,000 taxable income limit. Refer non-cohabitation. A separate route under art. 11(1)(γ) covers unmarried, divorced or widowed children with at least 67% mental or physical disability and an annual income limit of EUR 6,000. Do not automatically count a child qualifying only under (γ) in the (β) bands.
- Disregard qualifying documented maintenance for a minor and specified state disability benefits for the income test. From 2026 disregard survivor pensions paid to a (β) child too. Check the child's own filing position separately.
- Art. 16 reduces the tax on qualifying employment and pensions, capped at that tax. For zero through five dependants the stated figures are EUR 777, 900, 1,120, 1,340, 1,580 and 1,780. The same text adds EUR 220 per additional child **after the fourth**. That gives EUR 1,800 for five, conflicting with the express EUR 1,780. Refer five or more before calculating. Reduce relief by EUR 20 per EUR 1,000 of taxable pay and pensions above EUR 12,000, down to zero. No taper from five children. Ordinary business profits receive no art. 16 credit.
- Art. 17 allows an additional EUR 200 for a taxpayer or dependant with at least 67% disability certified by KEPA or ASYE. Occupational or insurance disability alone does not qualify. Check other protected groups separately.
- Art. 19 allows 20% of donations over EUR 100 in aggregate for the year to designated bodies, with qualifying gifts capped at 5% of taxable income. For public-benefit foundations and registered civil society organisations, the credit and ceiling are each 40%, with the same threshold. Require eligible status and deposits into dedicated accounts at banks operating lawfully in the EU or EEA.

## The taxable base

### Employment and pensions

Reconcile salary, bonuses, allowances, benefits and pensions. Check occupational and special pension payments separately. Exclude compulsory employee contributions. Under art. 14 verify business-only subsistence and travel reimbursements and documentation, meal vouchers up to EUR 6 per working day, trivial benefits up to EUR 27 a year and reimbursement of monthly or annual unlimited public transport passes. The EUR 1,500 annual limit per employee concerns qualifying medical and hospital cover for employee, spouse and children and employee life or incapacity cover under the specified occupational fund or insurance arrangements.

Under art. 13(1) include only the excess over EUR 300 yearly at market value for ordinary benefits in kind. Check exclusions and special valuations first, including the car scale based on pre-tax retail price. Employers generally annualise monthly taxable pay for withholding under arts. 15, 16 and 60.

From tax year 2026 the exempt limit for voluntary customer tips for service is EUR 6,000 a year, replacing EUR 300 monthly. It covers direct and employer-routed tips. Exclude agreed regular salary supplements such as fixed sums or wage percentages. For individuals contracted independently for delivery or transport of goods through qualifying art. 68 platforms, check voluntary tips on platform transactions under art. 21(8) and the separate EUR 6,000 annual limit (Law 5355 arts. 5–6 and 53).

Under art. 15(1A) check actual income up to EUR 6,000 and deemed income up to EUR 9,500, with no activity requiring business registration or personal farm activity. Apply the scale and art. 16(1) to qualifying income and the added deemed difference, excluding capital income and capital gains. The provision sends excess actual income over EUR 6,000 to art. 29(1) without that credit and covers qualifying post-cessation income. Check the gateway before splitting mixed cases.

### Sole traders and freelancers

1. Compute profit from business revenue after eligible costs. Require genuine market-value transactions in the business interest or ordinary course, recorded for the right period with proper evidence (arts. 21–23). Exclude goods or services above EUR 500 if full or partial payment fails the banking rule. Check electronic or payment-provider settlement for rent and employment expenses. Exclude income tax, personal consumption, penalties, surcharges and entertainment except qualifying entertainment businesses' own activity costs.
2. Reconcile category payments under `gr-efka`. Unpaid insurance contributions are excluded. Test paid amounts under art. 22 as business expenses before claiming. Confirm the current category selection window separately. Carry eligible losses into the next five years against business profits, oldest first. Check restrictions and the deemed floor separately.
3. For an eligible individual first registering from 1 January 2013, halve the first-band rate in the first three years of operation if annual gross business income is at most EUR 10,000. Confirm interactions with youth rates separately.
4. For a Greek-resident individual receiving qualifying technical, management, consulting or similar fees from a withholding business, check the 20% rule for transactions **above EUR 300**. Refer construction contracts and other special regimes. Reconcile actual withholding and any permitted advance-tax offset (arts. 61–64, 67, 69).
5. For machinery and equipment acquired from tax year 2027, excluding computers and software, check Law 5355 arts. 7 and 53(4). The depreciation schedule gives 10% in years one and two, 15% in years three and four and 25% in years five and six. Confirm classification, start month and exceptions before posting.

### Minimum deemed business income

Check arts. 28Α–28Δ before using reported profit. For ordinary sole traders apply the following method, subject to reliefs. Do not count formal cessation periods in testing duration under art. 28Δ.

1. Begin with the annual gross minimum wage in force at year-end. Multiply by 1.10 for years 7–9, 1.21 for years 10–12 and 1.331 thereafter. The white-collar minimum from 1 April 2026 was EUR 920 monthly. Confirm the year-end amount and annualisation before filing.
2. Ordinarily add 10% of annual payroll capped at EUR 15,000 and 5% of turnover above the previous year's average for the second-level activity code (KAD) with highest revenue. Use AADE's benchmark published by 30 September, excluding zero-turnover traders from the average. Skip the turnover uplift if the average is at most EUR 10,000 or the population at most 30. Check the kiosk, general small-goods and tobacco exceptions (47.19.10.01, 47.19.10.02, 47.26) and the market codes below.
3. If the sum is below EUR 30,000 and annual gross pay of the best-paid employee is higher, substitute that pay up to EUR 30,000. The overall statutory cap is EUR 50,000.
4. **From 2026**, art. 28Α(2Α) can remove both uplifts in step 2 and the employee comparison. Require all applicable records transmitted under procedure art. 16, POS reporting under art. 17 where required or used and interconnection when obligatory. Check no tax, labour or card-acceptance sanctions for the preceding five tax years, counting acts issued through the filing-window start. All required income and VAT returns for those five years must have been filed by 31 December before the filing year. For the 2026 assessment check 2021–2025 by 31 December 2026. Verify implementing criteria under art. 28Α(9) before awarding this relief.
5. Apply applicable exclusions, proration and reductions. Offset employment, pension and agricultural business income under art. 28Β. Compare the resulting floor with actual business income. Do not stack reductions without confirming their interaction.

**Exclusions.** Check three initial years, then reduce the minimum by two thirds in year four and one third in year five. Art. 28Α(6) excludes farm profits, qualifying art. 12(2)(στ) contractors with up to three counterparties, people with at least 80% disability, mothers in the year of childbirth, adoption or fostering and the following two years and, from 2026, minors holding a taxi operating licence. Check specialised insurance, café, press and lottery exclusions separately.

**Reductions from 2026.** Check half relief for qualifying large families, disability of at least 67%, single parents with minors, parents of qualifying dependent disabled children and school canteen operators. Canteens do not also use art. 28Α(7) time proration. Taxi operators use their vehicle ownership percentage, summed across vehicles up to 100%, replacing the earlier half-relief test for shares up to 25%.

For geographic half relief require both main residence and business activity in the qualifying locality. Check communities or settlements below 500 inhabitants, or 500–2,000 outside Attica except its Islands unit. Check the higher 2,200 ceiling for Western Macedonia and specified border units of Central Macedonia, Eastern Macedonia and Thrace and Epirus. Islands qualify below 3,100. Verify the applicable classification and population.

**Street markets.** For 2026 Law 5355 art. 9 lists 47.81.10.02 and 47.89.10.02 for the 30% reduction and preserves statutory time proration when regulations restrict the permitted operating period. Verify current code mapping. Refer the separate turnover exception, the earlier 2025 treatment and any discrepancy before applying relief.

Support a challenge with evidence of military service, imprisonment, hospitalisation, inability to work due to pregnancy, disabling disaster, licence withdrawal, public closure order, or force majeure. Refer minority during the year separately. For other grounds request a tax audit. Verify current procedure separately.

Separately check homes, cars, boats, staff, school fees and asset purchases under `gr-living-expense-presumptions`. An uncovered excess of deemed over declared income can increase the taxable base under arts. 30–34.

### Electronic spending

For ordinary residents, art. 15(6) requires qualifying electronic spending of 30% of real pay, pensions and business income up to EUR 20,000 of spending. Check the applicable business minimum and exclude qualifying electronically paid maintenance. Art. 40(4) applies this rule analogously to rental income. Verify the rental computation separately. Add 22% of any positive shortfall to the tax.

- Count qualifying goods or services in Greece or the EU/EEA paid by card, payment account or electronic wallet. Exclude rent, road tax and vehicle purchases other than bicycles. Check art. 15(6)(δ) categories and exclusions.
- Use 20% if electronically paid personal income tax, ENFIA, financial-institution loan obligations and rents together exceed 60% of the relevant real income. The cap falls to EUR 5,000 for qualifying account seizures by 31 December, excluding the protected account.
- Check exemptions including age 70 or older, disability of at least 80%, non-residence, residents living or working abroad, minors required to file, conscripts and permanent residents of non-tourist villages up to 500 people or islands below 3,100 per the last census. Check other art. 15(6)(γ) groups. Report individually and transfer eligible surplus only on a joint return.
- For 2022–2027 inclusive, specified group 6 health spending counts double. Separately deduct 30% of qualifying electronic service costs in groups 4, 5, 7, 9, 10 and 12 proportionally from pay, pensions, business and property income for income tax only, capped at EUR 5,000 annually and actual income from those sources. Confirm each subcategory (Law 5355 art. 4).

### Capital income

| Taxable amount | Rate | Authority |
|---|---|---|
| Ordinary dividends | 5% | [Art. 40(1)](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |
| Interest | 15% ordinarily | [Arts. 37 and 40(2)](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |
| Royalties | 20% | [Art. 40(3)](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |
| Net rent up to EUR 12,000 | 15% | [Art. 40(4)](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |
| Next EUR 12,000 | 25% | [Art. 40(4)](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |
| Next EUR 12,000 | 35% | [Art. 40(4)](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |
| Rent above EUR 36,000 | 45% | [Art. 40(4)](https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf) |

Withholding under arts. 36–37 settles the corresponding dividend or interest liability for individuals where applicable. Greek government bond and Treasury bill interest is exempt for individuals. Resident individuals can qualify for 5% on qualifying corporate bonds under art. 37(5). Verify the EU trading venue, non-EU organised market supervision by an IOSCO-accredited authority or qualifying credit cooperative instrument.

For remuneration in any form paid from the profits of a legal person or legal entity to board members, managers or staff **from 1 January 2027**, apply 5% up to EUR 60,000 annually per recipient and 15% on the excess. For withholding, article 64(1)(a) makes the ordinary 5% dividend rate subject to the same special rule in article 40(1A). Use the payment date under [Law 5355, articles 10–11 and 53(5)](https://www.aade.gr/sites/default/files/2026-11/ADA%20O3055.pdf). Keep regular salary separate.

For an individual landlord, check the 5% allowance against gross rent. Art. 39(5) specifies payment into the landlord's AADE-notified account for non-business-expense rents or loss of the allowance. Verify commencement and any deferral for the particular payment. For unpaid rent require by the filing deadline a payment or possession order, eviction or rent judgment, or filed eviction or rent action. Use the separate unpaid-rent code and tax the amount actually recovered in its collection year. For furnished short-term lets by individuals, up to two properties with only linen service produce rental income. Three or more properties or extra services produce business income.

**Check long-term relief before taxing the flat.** Art. 72(91), extended by Law 5355 art. 13, covers qualifying contracts from 8 September 2024 through 31 December 2027. For an individual landlord check a residential lease of at least three years, up to 120 m² plus 20 m² per qualifying tenant child beyond two at signing. Relief covers the first 36 months after the signing month.

- Require qualifying E1/E2 vacancy or unused history for the preceding three tax years (2022 and 2023 for a 2024 lease), or exclusive declared short-term rental in the preceding year. Check no rental information declaration in the signing year up to commencement except the statutory short-term declaration route. Require timely information and tax filings, with 2022–23 returns filed by 5 December 2024.
- Vacancy normally ends relief from its year. Check continuation for the balance after one vacancy and qualifying re-letting within the period. Short-term use in the three years reverses relief from the first lease year. Check the six-consecutive-month alternative for specified public medical, nursing, teaching, military and security personnel, including the remaining eligibility conditions.

## Deadlines and filing

From age 18 report taxable and exempt income electronically, including applicable withholding. Check exceptional paper filing, special regimes and exemptions separately. Confirm the current E1 and any E2 rental or E3 business schedules in myAADE/TAXISnet.

- Spouses ordinarily file jointly from the marriage year with separate liability. Either may elect separate returns by the statutory 28 February date. This binds both, cannot be revoked for the first year and continues unless revoked by 28 February. In 2027 that date is Sunday. Confirm the operational cut-off before relying on an extension. Civil partners may elect joint filing. Check mandatory separation grounds. Do not offset one partner's losses against the other's income.
- The ordinary window under art. 67(3), (8) runs from 15 March to 15 July of the following year. Weekend or public holiday openings move to the next working day. [**15 March 2027 is Clean Monday**](https://eures.europa.eu/eures-services/chat-eures-advisers/public-holidays-calendar_en?prefLang=el), so use 16 March to 15 July 2027 on the statutory calendar. Individuals participating in entities keeping single-entry books may file through the last working day of July. On death or transfer of residence abroad, check the responsible filer and supporting documents for the year-long filing rule.
- Credit tax withheld, advances and qualifying foreign tax. Excess advances or withholding are refundable. Pay in eight equal monthly instalments by the last working day of July and each subsequent month through February. For returns due 31 December, use the last working day of the next January, or the month following a later assessment issued on a timely return submitted to the competent service.
- Pay the full timely assessment by the first instalment deadline for a discount on the tax and co-assessed amounts. Filing cut-offs are 30 April for 4%, 15 June for 3% and 15 July for 2% (last working day of July for eligible single-entry participants). The [EURES calendar for Greece](https://eures.europa.eu/eures-services/chat-eures-advisers/public-holidays-calendar_en?prefLang=el) lists Orthodox Good Friday on 30 April 2027. File ahead of that date and verify any deadline adjustment.

### Business tax prepayment

**Confirm the governing rate before quoting a payment.** The Ministry compilation of art. 69(1) has 55%. [Law 5355/2026 arts. 12 and 53(6)](https://www.aade.gr/sites/default/files/2026-11/ADA%20O3055.pdf) replace it with 50% for the advance assessed with the income tax assessment for tax year 2027 and later. The Ministry subsequently announced 45% for 2026 income filed in 2027 and further annual reductions. No implementing enactment for that announcement was verified here. Do not use any of these percentages as a final filing instruction without resolving the applicable law.

Use the tax on business income including applicable deemed income. Check deductible withholding or prior payments under art. 69, half advance on first receipt of business income and the EUR 30 or less exception. If income falls by more than 25%, request reduction by the end of September in the assessment year for instalments not overdue when applying. Support it with comparable receipts, expense ratios and gross-profit changes. Check the authority's three-month response period before taking any action.

## Penalties and interest

The electronic-spending shortfall charge above is part of the computation. For late, missing or inaccurate returns and late payment, refer Tax Procedure Code arts. 52–54 for a current check. Record the original due date, original or amended return, book type, nil or positive liability, small-balance exception, tax difference as a percentage of declared tax and interest period. Do not quote the previous fixed penalties, percentage tiers, exemptions or interest start or rate from this Guide. The prior procedure compilation was unavailable for this check.

## Cross-border points

- **Non-residents** are taxed only on Greek-source income (salary for work in Greece, Greek pensions, rent from Greek property). They do not get the art. 16 to 19 reductions unless they live in another EU or EEA state and either earn at least 90% of their worldwide income in Greece or show their income is low enough to get the reduction at home (art. 20). The electronic spending rule does not apply to them (art. 15(6)(γ)(iv)). A non-resident with only qualifying Greek government bond or Treasury bill interest or art. 37(5) interest does not have to file (art. 67(1)). Full rules: `gr-cross-border`.
- For residents document foreign tax paid on the same income and cap the art. 9 credit at Greek tax on that income. Check treaties, foreign withholding and EU exemptions separately. Use `gr-cross-border` to test 5A lump-sum, 5B pension and 5C worker relief eligibility and amounts.
- Art. 43A solidarity contribution ceased for covered income from 1 January 2023 (art. 72(74)).
- For income through **tax year 2026**, screen domestic changes to a one-person company under art. 28Ε. After audit the rule can apply to a sole trader closing after its commencement who continues through a single-member company as sole owner. Check the company's highest-revenue second-level KAD against the former activity. Compare the hypothetical personal minimum tax with company income tax plus dividend tax assuming full distribution. If the combined company and dividend tax is lower, deduct the company and dividend tax from the minimum tax calculation. Apply special adjustments and challenge rights and isolate the company period in a split year. Check any later extension before applying to 2027.

## Worked examples

### Example 1: employee with two children

Maria is a Greek-resident employee, aged 40, married, with 2 dependent children. Her 2026 salary after employee social contributions is EUR 30,000. She paid EUR 7,000 by card during 2026 on qualifying spending. She has no other income. Assume both children qualify under art. 11(1)(β), no enhanced expenditure or other deductions, no relevant exemptions or reduced spending target, no deemed uplift and no transferred spending surplus.

With 2 children the scale is 9% on the first 10,000 (900), 16% on the second band (1,600) and 22% on the third band (2,200) for EUR 4,700. The art. 16 reduction for 2 children is EUR 1,120, minus EUR 20 for each EUR 1,000 over EUR 12,000. She is EUR 18,000 over, so the reduction falls by EUR 360 to EUR 760. Tax after the reduction is EUR 3,940.

Required spending is EUR 9,000. The EUR 2,000 shortfall costs EUR 440, giving EUR 4,380 before payroll credits. Reconcile monthly withholding before calculating any refund or balance. The 4% discount requires a timely filing by the April cut-off and full settlement by the first instalment deadline.

```oa-check
name: GR employee, salary EUR 30,000, 2 children, 2026 scale and art. 16 reduction
inputs:
  salary: 30000
  card_spend: 7000
steps:
  - b1: min(salary, 10000) * 0.09
  - b2: max(min(salary, 20000) - 10000, 0) * 0.16
  - b3: max(min(salary, 30000) - 20000, 0) * 0.22
  - b4: max(min(salary, 40000) - 30000, 0) * 0.34
  - b5: max(min(salary, 60000) - 40000, 0) * 0.39
  - b6: max(salary - 60000, 0) * 0.44
  - scale_tax: b1 + b2 + b3 + b4 + b5 + b6
  - reduction: max(1120 - max(salary - 12000, 0) / 1000 * 20, 0)
  - tax_after_reduction: max(scale_tax - reduction, 0)
  - required_spend: min(salary * 0.30, 20000)
  - shortfall_tax: max(required_spend - card_spend, 0) * 0.22
  - total_tax: tax_after_reduction + shortfall_tax
expected:
  scale_tax: 4700.00
  reduction: 760.00
  tax_after_reduction: 3940.00
  required_spend: 9000.00
  shortfall_tax: 440.00
  total_tax: 4380.00
```

### Example 2. Freelancer with rent and an assumed advance

Nikos is a Greek-resident freelance physiotherapist, aged 45, no children, in his 10th year of activity, with no staff. His clients are private individuals, so no tax was withheld at source. His turnover is below the average for his KAD. His 2026 business profit after expenses and EFKA is EUR 40,000. He also lets a flat for EUR 6,000 a year, paid into his bank account. He has filed business income before and met the card-spending test. Assume the flat is taxable, the account properly notified, the 5% allowance available and no other relief or deemed uplift. Check the rental spending interaction separately.

No staff and no turnover excess leave the year-ten factor of 1.21. For illustration only, EUR 920 × 14 × 1.21 = EUR 15,584.80, below EUR 40,000. This does not establish a statutory multiplier. Tax is EUR 900 + 2,000 + 2,600 + 3,400 = EUR 8,900. EUR 6,000 × 95% × 15% gives EUR 855 on rent, or EUR 9,755 combined before credits and advance.

**Comparison only.** The original 55% input gives EUR 4,895 advance and EUR 14,650 including that advance before any prior credit. Do not use this total to pay or file. Resolve the rate above and reconcile prior-year advances.

```oa-check
name: GR freelancer, profit EUR 40,000 plus rent EUR 6,000, 2026, with 55% prepayment
inputs:
  profit: 40000
  gross_rent: 6000
  prepay_rate: 0.55
steps:
  - b1: min(profit, 10000) * 0.09
  - b2: max(min(profit, 20000) - 10000, 0) * 0.20
  - b3: max(min(profit, 30000) - 20000, 0) * 0.26
  - b4: max(min(profit, 40000) - 30000, 0) * 0.34
  - b5: max(min(profit, 60000) - 40000, 0) * 0.39
  - b6: max(profit - 60000, 0) * 0.44
  - business_tax: b1 + b2 + b3 + b4 + b5 + b6
  - net_rent: gross_rent * (1 - 0.05)
  - r1: min(net_rent, 12000) * 0.15
  - r2: max(min(net_rent, 24000) - 12000, 0) * 0.25
  - r3: max(min(net_rent, 36000) - 24000, 0) * 0.35
  - r4: max(net_rent - 36000, 0) * 0.45
  - rent_tax: r1 + r2 + r3 + r4
  - prepayment: business_tax * prepay_rate
  - total_assessed: business_tax + rent_tax + prepayment
expected:
  business_tax: 8900.00
  net_rent: 5700.00
  rent_tax: 855.00
  prepayment: 4895.00
  total_assessed: 14650.00
```

## Ask the client first

1. Where did you live, work and pay tax during 2026?
2. Which income categories, expenses, credits and withholding certificates apply?
3. What are the household's ages, dependent status, residence, income and marital or partnership elections?
4. When did business start or stop, which activity earned most, and what payroll, turnover, location and compliance evidence is available?
5. What electronic spending, qualifying payments, exemptions and partner surplus can you substantiate?
6. For rent, what were the prior uses, returns, collection method, lease dates and tenant details?

## Sources

| Source and scope checked | URL | Read on |
|---|---|---|
| Finance Ministry Income Tax Code through 5264/2025, arts. 3, 5, 7–9, 11–17, 19–23, 27–30, 36–40, 60–64, 67, 69–70, 72(74), selected provisions only | https://minfin.gov.gr/wp-content/uploads/2026/04/%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%9F%CE%A0%CE%9F%CE%99%CE%97%CE%A3%CE%97-%CE%A4%CE%9F%CE%A5-%CE%9A%CE%A9%CE%94%CE%99%CE%9A%CE%91-%CE%A6%CE%9F%CE%A1%CE%9F%CE%9B%CE%9F%CE%93%CE%99%CE%91%CE%A3-%CE%95%CE%99%CE%A3%CE%9F%CE%94%CE%97%CE%9C%CE%91%CE%A4%CE%9F%CE%A3-%CE%9C%CE%95%CE%A7%CE%A1%CE%99-%CE%A4%CE%9F-%CE%9D-5264-2025.pdf | 2026-12-19 |
| Labour Ministry, decision 8934 of 27 March 2026 | https://ypergasias.gov.gr/en/labour-relations/collective-employment-relations/minimum-wage/ | 2026-12-19 |
| AADE O.3055 of 19 November 2026, Law 5355/2026 articles 3–13 and commencement under article 53(1)–(6) | https://www.aade.gr/sites/default/files/2026-11/ADA%20O3055.pdf | 2026-12-20 |
| Public service holidays, Decree of 29 December 1980 art. 1(11) as ratified and amended by Law 1157/1981 | https://www.apdkritis.gov.gr/el/%CE%B1%CF%81%CE%B3%CE%AF%CE%B5%CF%82 | 2026-12-19 |
| EURES, Greek public holiday dates for 2027. Apply the public service rules separately. | https://eures.europa.eu/eures-services/chat-eures-advisers/public-holidays-calendar_en?prefLang=el | 2026-12-20 |
| Finance Ministry announcement of advance-tax proposal, no enactment inferred | https://minfin.gov.gr/stadiaki-katargisi-tis-prokatavolis-forou-gia-eleftherous-epangelmaties-kai-epicheiriseis-meiosi-kata-10-posostiaies-monades-etisios-apo-to-2027/ | 2026-12-19 |

Not yet confirmed for reliance are the final advance rate after the announcement, five-child credit conflict, wage annualisation, exact rent-payment commencement, rental spending calculation, implementing conditions, procedural sanctions, current EFKA selection window, final E1 instructions and any later amendments beyond the cited provisions. The earlier AADE E.2109, E1 instructions and E.2035 and the EFKA circular and window document were not reopened.
