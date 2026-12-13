---
name: au-land-tax
description: >
  Estimate Australian state and territory land tax for 2026 and 2026-27.
  Use for ownership and aggregation, company and trust thresholds, home
  exemptions, foreign and absentee surcharges, Victorian vacant residential
  land tax, Perth MRIT, objections and rental property deductions.
version: "2.0"
jurisdiction: AU
tax_year: 2026
last_updated: 2026-12-13
category: international
type: computation
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
reviewed_by: "Ryan Duguid"
reviewed_on: 2026-11-03
tier: 1
domain: income-tax
---

# Australian land tax for 2026 and 2026-27

## Scope

Work out land tax separately for each state or territory where the owner holds land. Identify the owner, the capacity in which they hold the land and its use on the taxing date before applying a threshold. All amounts are in Australian dollars.

Land tax is a recurring tax on ownership. Keep it separate from transfer duty on acquisition, council rates and federal income tax. The [Northern Territory has no land tax](https://business.gov.au/finance/tax/taxes-on-your-property).

### Companies, trusts and joint ownership at a glance

Only Queensland sets a lower ordinary threshold for a standalone company than for a resident individual. Grouping, trust status and exemptions can still change the assessment elsewhere. Never combine land across state borders.

| Jurisdiction and taxing date | Individuals and companies | Trusts | Joint ownership and aggregation | Official source |
| --- | --- | --- | --- | --- |
| NSW, midnight 31 December 2025 | General threshold of $1,075,000. Related companies share one threshold. | Qualifying trusts receive the threshold. Special trusts have none. | Assess the joint owners together, then each owner's share with their other land. Apply the secondary deduction. | [Thresholds](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/thresholds-and-rates), [companies](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/types-of-landowners/companies), [trusts](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/types-of-landowners/trusts) and [joint owners](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/types-of-landowners/individuals-and-joint-owners) |
| VIC, midnight 31 December 2025 | General scale starts at $50,000. | Trust surcharge scale starts at $25,000 where applicable. | Assess the joint holding first. If an owner has other taxable holdings, include their share in the individual assessment and check the joint ownership deduction. | [Rates](https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/land-tax-current-rates) and [joint ownership deduction](https://www.sro.vic.gov.au/owning-property/land-tax/ownership-structures-and-changes/joint-owners/understanding-joint-ownership-deduction) |
| QLD, midnight 30 June 2026 | Individuals from $600,000. Companies and absentees from $350,000. | Generally $350,000. Special disability trusts use the individual scale. | Add each owner's share to their sole holdings in the same capacity. Assess separate trusts separately unless cloned. | [Individuals](https://qro.qld.gov.au/land-tax/calculate/individual/), [companies and trusts](https://qro.qld.gov.au/land-tax/calculate/company-trust/) and [absentees](https://qro.qld.gov.au/land-tax/calculate/absentee/) |
| SA, midnight 30 June 2026 | General threshold of $936,000. Group qualifying related corporations. | Trust threshold of $25,000 unless general rates apply. | Assess the joint ownership first, then each owner's share with their other land. Deduct their share of joint tax to prevent double taxation. | [Rates](https://www.revenuesa.sa.gov.au/landtax/rates-and-thresholds), [ownership](https://www.revenuesa.sa.gov.au/landtax) and [assessments](https://www.revenuesa.sa.gov.au/tools-and-resources/resources/publications/guides-to-legislation/guide-to-legislation-land-tax-land-held-on-trust/2026-27-guide-to-legislation-land-tax-land-held-on-trust) |
| WA, midnight 30 June 2026 | General threshold of $300,000 per ownership. | Each separately assessed trust gets the same threshold and rates. | Each combination of joint owners has its own threshold. Keep sole holdings separate. | [RevenueWA](https://www.wa.gov.au/organisation/department-of-treasury-and-finance/land-tax-assessment) |
| TAS, 1 July 2026 | General Land scale for individuals and companies. Group related companies. | Aggregate trustee holdings separately from land held personally. | Aggregate by registered ownership and land classification. Check eligibility for principal residence land, including for companies. | [Rates](https://www.sro.tas.gov.au/land-tax/rates-of-land-tax), [aggregation](https://www.sro.tas.gov.au/Documents/land-tax-guideline.pdf) and [residence](https://www.sro.tas.gov.au/land-tax/land-classifications/principal-residence-land) |
| ACT, first day of each quarter | Fixed and valuation charges per taxable residential property. | Corporate and trustee holdings generally taxable unless exempt. | No portfolio aggregation. Check the use of each property and any rented secondary dwelling. | [Liability](https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/about-land-tax) and [calculation](https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/how-land-tax-is-calculated) |
| NT | No land tax | No land tax | No aggregation required | [Australian Government](https://business.gov.au/finance/tax/taxes-on-your-property) |

## Ask the client first

1. Where is each parcel, which year or quarter is in dispute and what values appear on the valuation and assessment notices?
2. Who owned it on the taxing date? Obtain settlement dates, title shares, other holdings in that jurisdiction and details of related companies.
3. Did each owner hold the land personally, as trustee or as an estate representative? Obtain executed trust deeds, amendments, beneficiary and unit registers, nominations and any will or estate documents.
4. Who lived there and when? Record any other home, rental periods, private or business use, primary production, vacancy, building permits and occupancy dates.
5. Which owners or beneficiaries could be foreign or absentee? Check citizenship, visa status, ordinary residence, travel dates and control of entities.
6. When were notices issued and received? Obtain any prior assessments, payments, settlement adjustments and rental deductions already claimed.

## The method, step by step

1. Start with the statutory valuation for each parcel. Remove exempt land and reduce partially exempt values as the local rules require. Keep evidence of occupation and use. A federal main residence exemption does not establish a state principal place of residence (PPR) exemption.
2. Group the remaining interests as shown above. For each assessment, use the single row containing the taxable value. Add the stated base amount once and apply the marginal rate only to the excess specified in that row. An upper limit expressed as ‘to’ includes that amount unless the row says ‘under’.
3. Check joint ownership deductions, surcharges and separate taxes. A nil ordinary assessment can still leave a surcharge payable. Reconcile the estimate to the notice before recording the liability.

### New South Wales (NSW), 2026

Use the [3-year average unimproved value](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/how-land-tax-is-calculated) of each taxable parcel owned at midnight on 31 December 2025. For a newly created parcel use the available years since creation. Add the averages for the relevant ownership. The full year's tax applies even if the owner sells during 2026. There is no pro rata reduction.

Both thresholds are frozen. The general calculation reaches $88,036 at the premium threshold.

| Combined taxable value | NSW general land tax for 2026 | Official source |
| --- | --- | --- |
| Up to $1,075,000 | Nil | [Revenue NSW](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/thresholds-and-rates) |
| Over $1,075,000 to $6,571,000 | $100 + 1.6% of the excess over $1,075,000 | same |
| Over $6,571,000 | $88,036 + 2% of the excess over $6,571,000 | same |

#### Trusts and the general threshold

A qualifying trust receives the $1,075,000 threshold whether or not it qualifies for a PPR exemption. Eligible trusts include fixed trusts, bare trusts, complying or pooled superannuation trusts, concessional trusts and qualifying family unit trusts. For a unit trust to qualify as fixed, check s 3A(3B) of the *Land Tax Management Act 1956* (NSW). For a family unit trust, check the land held at midnight on 31 December 2005, the $1 million value limit, fixed distribution rights and at least 95% family ownership under Schedule 1AA. A discretionary testamentary trust may receive the threshold for 2 years from death. It then becomes a special trust. [Revenue NSW trust classifications](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/types-of-landowners/trusts).

Discretionary trusts (including family trusts) and non-fixed unit trusts are generally special trusts unless a specific exception applies. They receive no threshold and pay no $100 base charge. Apply 1.6% from the first dollar up to $6,571,000 and 2% only to the excess. For fixed trusts, check whether a beneficiary's share must also enter their own assessment with a secondary deduction.

#### Companies and related groups

A standalone company receives the full $1,075,000 threshold. In a [related group](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/types-of-landowners/companies), only the concessional company or joint concessional companies receive the one threshold. Assess non-concessional companies without a threshold. Check common voting control and board appointments. Separate a corporate trustee's trust holdings from its own land.

#### Joint assessments and the secondary deduction

The [primary assessment](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/types-of-landowners/individuals-and-joint-owners) allows one threshold for the joint holding. The secondary assessment combines each owner's share with their other taxable land. For each joint holding, deduct the smaller of the owner's share of the primary tax and the part of their secondary tax attributable to that interest. Calculate the latter as secondary tax × value of the joint interest ÷ total secondary taxable value.

#### Principal place of residence

From the 2026 land tax year, the occupants must collectively own at least 25%. Normally the owner must have occupied the home continuously for residential purposes since the preceding 1 July. For a later purchase or move, establish actual occupation at the taxing date to the Chief Commissioner's satisfaction. Check the one-home and family limits, any absence concession and the restricted rules for trusts. A deceased owner's exemption generally continues for up to 2 years, subject to transfer and continuing occupancy rules. Check any right to occupy under the will. [Schedule 1A and PPR concessions](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/exemptions-and-concessions/principal-place-of-residence).

#### Foreign surcharge land tax

**AUDIT FLASH POINT** Check each owner's foreign status separately. From 2025, [surcharge land tax](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/surcharge-land-tax/what-is-surcharge-land-tax) is 5% of the foreign owner's share of each residential parcel's average unimproved value, with no threshold or secondary deduction. Test it even if ordinary land tax is nil. A permanent resident generally needs at least 200 days in Australia in the relevant calendar year.

Under s 5D of the *Land Tax Act 1956* (NSW), a discretionary trust must [irrevocably exclude foreign beneficiaries](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/types-of-landowners/trusts) to avoid the surcharge. Check that the deed removes named foreign beneficiaries, excludes potential foreign beneficiaries from income and capital and prevents amendments that could admit them. A decision to withhold distributions is insufficient.

### Victoria (VIC), 2026

Use the combined taxable site value at midnight on 31 December 2025. Both scales apply for the 2024 to 2033 land tax years. Use the general scale unless the trustee is subject to the trust surcharge scale. The trust scale replaces the general scale.

| Total taxable site value | VIC general rates, 2024 to 2033 | Official source |
| --- | --- | --- |
| Under $50,000 | Nil | [State Revenue Office Victoria](https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/land-tax-current-rates) |
| $50,000 to under $100,000 | $500 | same |
| $100,000 to under $300,000 | $975 | same |
| $300,000 to under $600,000 | $1350 + 0.3% over $300,000 | same |
| $600,000 to under $1,000,000 | $2250 + 0.6% over $600,000 | same |
| $1,000,000 to under $1,800,000 | $4650 + 0.9% over $1,000,000 | same |
| $1,800,000 to under $3,000,000 | $11,850 + 1.65% over $1,800,000 | same |
| $3,000,000 or more | $31,650 + 2.65% over $3,000,000 | same |

| Total taxable site value | VIC trust surcharge rates, 2024 to 2033 | Official source |
| --- | --- | --- |
| Under $25,000 | Nil | [State Revenue Office Victoria](https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/land-tax-current-rates) |
| $25,000 to under $50,000 | $82 + 0.375% over $25,000 | same |
| $50,000 to under $100,000 | $676 + 0.375% over $50,000 | same |
| $100,000 to under $250,000 | $1338 + 0.375% over $100,000 | same |
| $250,000 to under $600,000 | $1901 + 0.675% over $250,000 | same |
| $600,000 to under $1,000,000 | $4263 + 0.975% over $600,000 | same |
| $1,000,000 to under $1,800,000 | $8163 + 1.275% over $1,000,000 | same |
| $1,800,000 to under $3,000,000 | $18,363 + 1.1072% over $1,800,000 | same |
| $3,000,000 or more | $31,650 + 2.65% over $3,000,000 | same |

#### Home and deceased estate exemptions

Check [PPR eligibility](https://www.sro.vic.gov.au/owning-property/land-tax/exemptions-and-concessions-land-tax/principal-place-residence/principal-place-residence-exemption), including the usual 6 months of occupation from 1 July before assessment and any deferral for a later move. A company cannot claim merely because a shareholder lives there. Certain trustees can qualify through an occupying vested beneficiary. From 1 January 2026 an owner living in a temporary residence such as a caravan on land valued at less than $300,000 can apply in writing for a separate exemption if there is no qualifying fixed home.

After an owner or vested beneficiary dies, the PPR exemption generally ends at the earliest of 3 years after death, sale or transfer of the land or the interest passing to another person under a trust. Limited extensions require written approval. From 1 January 2026, income from a separate residence or substantial business activity can leave the home portion exempt and the income-producing part taxable. Other income from the land ends the continuing exemption.

#### Absentee owner surcharge

Once the applicable threshold is reached, add 4% of taxable site value attributable to the absentee owner to the general or trust calculation. If using the [combined absentee rates](https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/land-tax-current-rates), the surcharge is already included. Check [absentee corporations and trusts](https://www.sro.vic.gov.au/owning-property/land-tax/absentee-owner-surcharge) separately.

An [absentee individual](https://www.sro.vic.gov.au/owning-property/land-tax/absentee-owner-surcharge/absentee-individuals) is neither an Australian citizen nor a permanent or ordinary resident and was away from Australia on the preceding 31 December or for at least 6 months in total in the preceding calendar year. From 1 January 2026 a New Zealand citizen holding a Special Category Visa (SCV) no longer qualifies as a resident on that basis alone. Unless a permanent resident, they must ordinarily reside in Australia to qualify as a resident. Report absentee status at 31 December or a change in that status through the Absentee Owner Notification Portal **before 15 January** of the following year.

#### Vacant residential land tax (VRLT)

[VRLT](https://www.sro.vic.gov.au/owning-property/vacant-residential-land-tax/understanding-vacant-residential-land-tax) has applied statewide since 2025. Test the previous calendar year's use of each property. For 2026, check actual occupation in 2025. Advertising a home for rent does not count as occupation.

- For an existing home, add up the periods without qualifying occupation. More than 6 months in total can trigger VRLT. Count occupation by the owner or a permitted occupant as their home and occupation under genuine leases or short stays.
- At 31 December, check whether construction or substantial renovation has lasted at least 2 years from the building permit date or the home has been uninhabitable for at least 2 years. Check extensions and the specific exemption available from 2026 for qualifying work or uninhabitability in the preceding year.
- From 1 January 2026, include land in metropolitan Melbourne zoned for residential use that is capable of residential development and has remained undeveloped for at least 5 continuous years, including years before 2026. Check mixed-use land too, as only non-residential zones fall outside the zoning test. A genuine change of ownership can break the period under s 34C(4C) of the *Land Tax Act 2005* (Vic).

Apply the rate to **capital improved value (CIV)**, including improvements, with no tax-free threshold. Count consecutive years of VRLT liability. Ordinary land tax exemptions also exempt the land from VRLT. Check specific exemptions such as qualifying holiday homes, changes of ownership and work accommodation.

| Circumstance | Annual VRLT on CIV | Official source |
| --- | --- | --- |
| First consecutive year liable | 1% | [VRLT rates](https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/vacant-residential-land-tax-current-rates) |
| Second consecutive year liable | 2% | same |
| Third and later consecutive years liable | 3% | same |
| Qualifying undeveloped metropolitan Melbourne land from 2026 | Flat 1% | same |
| New residential land unused, unoccupied and unsold for more than 3 years | Flat 1% | same |

Notify the State Revenue Office through the VRLT portal **by 15 February**, including when claiming an exemption. After a previous notification, notify again only if circumstances change. Report assessment errors through the portal within 60 days of receipt.

### Queensland (QLD), 2026-27

For each freehold parcel owned at midnight on 30 June 2026, use the [lower of its statutory land value and its averaged value](https://qro.qld.gov.au/land-tax/about/taxable-value/). Normally, average the statutory values for this year and the previous 2 years. If the earlier values are unavailable, multiply the current statutory value by the Queensland Revenue Office (QRO) averaging factor for the year. For each owner and capacity, add sole holdings and shares of jointly owned land after exemptions. The scales below express marginal rates in **cents per dollar**. At the lower limit of a taxable band the base charge is payable.

#### Individuals and trustees of special disability trusts

Use this scale for Australian citizens, permanent visa holders and people who usually live in Australia. Trustees of special disability trusts also use it.

| Total taxable value | QLD individual tax for 2026-27 | Official source |
| --- | --- | --- |
| $0 to $599,999 | $0 | [Queensland Revenue Office](https://qro.qld.gov.au/land-tax/calculate/individual/) |
| $600,000 to $999,999 | $500 + 1c per $1 over $600,000 | same |
| $1,000,000 to $2,999,999 | $4,500 + 1.65c per $1 over $1,000,000 | same |
| $3,000,000 to $4,999,999 | $37,500 + 1.25c per $1 over $3,000,000 | same |
| $5,000,000 to $9,999,999 | $62,500 + 1.75c per $1 over $5,000,000 | same |
| $10,000,000 or more | $150,000 + 2.25c per $1 over $10,000,000 | same |

For the [individual home exemption](https://qro.qld.gov.au/land-tax/relief/home-exemption-individuals/), check occupation on or before 30 June, a single PPR and exclusive or substantial home use. Review any letting or mixed use for partial relief. Unless already granted, each eligible owner applies separately using form LT12, available through QRO Online. A trustee must check the separate trustee rules.

#### Companies and trustees

Include superannuation funds. Under the [trust aggregation rules](https://qro.qld.gov.au/land-tax/calculate/company-trust/), separate the trustee's own land and each trust's land. Combine cloned trusts held by the same trustee where the beneficiaries and their interests are identical at 30 June. Treat multiple trustees of one trust as one owner.

| Total taxable value | QLD company or trustee tax for 2026-27 | Official source |
| --- | --- | --- |
| $0 to $349,999 | $0 | [Queensland Revenue Office](https://qro.qld.gov.au/land-tax/calculate/company-trust/) |
| $350,000 to $2,249,999 | $1,450 + 1.7c per $1 over $350,000 | same |
| $2,250,000 to $4,999,999 | $33,750 + 1.5c per $1 over $2,250,000 | same |
| $5,000,000 to $9,999,999 | $75,000 + 2.25c per $1 over $5,000,000 | same |
| $10,000,000 or more | $187,500 + 2.75c per $1 over $10,000,000 | same |

#### Absentee individuals and foreign surcharges

An absentee is a foreign individual who has no permanent visa and does not usually live in Australia. Absentees cannot claim the home or primary production exemption. Foreign companies and trustees of foreign trusts use the company and trustee scale above.

| Total taxable value | QLD absentee tax for 2026-27 before surcharge | Official source |
| --- | --- | --- |
| $0 to $349,999 | $0 | [Queensland Revenue Office](https://qro.qld.gov.au/land-tax/calculate/absentee/) |
| $350,000 to $2,249,999 | $1,450 + 1.7c per $1 over $350,000 | same |
| $2,250,000 to $4,999,999 | $33,750 + 1.5c per $1 over $2,250,000 | same |
| $5,000,000 to $9,999,999 | $75,000 + 2.0c per $1 over $5,000,000 | same |
| $10,000,000 or more | $175,000 + 2.5c per $1 over $10,000,000 | same |

For [absentee individuals](https://qro.qld.gov.au/land-tax/calculate/absentee/), [foreign companies and trustees of foreign trusts](https://qro.qld.gov.au/land-tax/calculate/foreign-company-trust/), add **(taxable value − $350,000) × 3%** when the value exceeds $350,000. The surcharge is nil at or below that value.

For foreign companies and foreign trusts, administrative arrangements replace ex gratia relief for liabilities arising on or after 30 June 2026. Check whether the entity or a group entity qualifies under [LTA000.6.1](https://qro.qld.gov.au/resource/lta000-6/) for a significant contribution or as a significant contributor, or under [GEN012.1](https://qro.qld.gov.au/resource/gen012/) as a large residential land developer. [Apply for the exemption](https://qro.qld.gov.au/land-tax/foreign-surcharge/exemption/) when liability arises, even with pre-approval. Include the surcharge until QRO approves the exemption.

### South Australia (SA), 2026-27

Use the [total taxable site value](https://www.revenuesa.sa.gov.au/landtax) at midnight on 30 June 2026. The [new thresholds](https://www.revenuesa.sa.gov.au/latest-news/2026-27-land-tax-rates-and-thresholds) took effect on 1 July 2026. A later sale leaves the vendor liable for the year. Group related corporations where required. SA has no foreign owner land tax surcharge.

For both scales, charge the marginal amount for **each $100 or part of $100** above the specified boundary. Round the number of $100 units up before multiplying. RevenueSA issues no assessment if the calculated land tax is less than $20.

| Total taxable site value | SA general rates for 2026-27 | Official source |
| --- | --- | --- |
| Up to $936,000 | Nil | [RevenueSA](https://www.revenuesa.sa.gov.au/landtax/rates-and-thresholds) |
| Over $936,000 to $1,504,000 | $0.50 per $100 over $936,000 | same |
| Over $1,504,000 to $2,188,000 | $2,840 + $1.00 per $100 over $1,504,000 | same |
| Over $2,188,000 to $3,504,000 | $9,680 + $2.00 per $100 over $2,188,000 | same |
| Over $3,504,000 | $36,000 + $2.40 per $100 over $3,504,000 | same |

| Total taxable site value | SA trust rates for 2026-27 | Official source |
| --- | --- | --- |
| Up to $25,000 | Nil | [RevenueSA](https://www.revenuesa.sa.gov.au/landtax/rates-and-thresholds) |
| Over $25,000 to $936,000 | $125 + $0.50 per $100 over $25,000 | same |
| Over $936,000 to $1,504,000 | $4,680 + $1.00 per $100 over $936,000 | same |
| Over $1,504,000 to $2,188,000 | $10,360 + $1.50 per $100 over $1,504,000 | same |
| Over $2,188,000 to $3,504,000 | $20,620 + $2.40 per $100 over $2,188,000 | same |
| Over $3,504,000 | $52,204 + $2.40 per $100 over $3,504,000 | same |

#### Prior year comparison

For [2025-26](https://www.revenuesa.sa.gov.au/landtax/rates-and-thresholds), ownership at midnight on 30 June 2025 determined liability. The 4 general thresholds were $833,000, $1,338,000, $1,946,000 and $3,116,000. Use the prior year's entire scale for a late assessment for that year.

#### Trust notices and nominations

Notify RevenueSA **within one month** of acquiring land on trust or a reportable change to ownership, trust structure, beneficial interests, unit holdings or exemption status. Use [Trust Notification Advice](https://www.revenuesa.sa.gov.au/landtax/land-held-on-trust) and provide the deed, variations and transaction evidence.

Excluded trusts and other qualifying trusts use general rates. A fixed or unit trust can nominate all beneficiaries or unitholders for general rates. Specify whether recognition starts this financial year or next. Compare both outcomes before nominating. Each nominated person's share can increase their own aggregate, with a deduction for tax already assessed on the trust. New discretionary trust nominations have closed. A valid historic nomination can still affect land acquired by 16 October 2019. Check [mixed holdings and deductions](https://www.revenuesa.sa.gov.au/tools-and-resources/resources/publications/guides-to-legislation/guide-to-legislation-land-tax-land-held-on-trust/2026-27-guide-to-legislation-land-tax-land-held-on-trust) where the trust also acquired land later.

For a [home exemption](https://www.revenuesa.sa.gov.au/land-tax/LTExemptions/residential-home), establish ongoing occupation of a permanent home. One qualifying joint owner can suffice. Examine why a resident's interest below 50% was created. Below 5% the Commissioner must be satisfied the interest was unrelated to reducing land tax. From 5% to below 50%, the exemption can fail if the Commissioner considers land tax reduction a purpose.

### Western Australia (WA), 2026-27

For each non-exempt parcel held at midnight on 30 June 2026, use the **lower of current unimproved value (UV) and 150% of the previous year's UV**. Aggregate those capped values only within the same ownership and capacity. A sale during the year does not reduce that liability. WA has no foreign owner land tax surcharge. [RevenueWA assessment rules](https://www.wa.gov.au/organisation/department-of-treasury-and-finance/land-tax-assessment).

| Aggregated taxable value | WA land tax for 2026-27 | Official source |
| --- | --- | --- |
| $0 to $300,000 | Nil | [RevenueWA](https://www.wa.gov.au/organisation/department-of-treasury-and-finance/land-tax-assessment) |
| $300,001 to $420,000 | $300 | same |
| $420,001 to $1,000,000 | $300 + 0.0025 dollars per $1 over $420,000 | same |
| $1,000,001 to $1,800,000 | $1,750 + 0.009 dollars per $1 over $1,000,000 | same |
| $1,800,001 to $5,000,000 | $8,950 + 0.018 dollars per $1 over $1,800,000 | same |
| $5,000,001 to $11,000,000 | $66,550 + 0.02 dollars per $1 over $5,000,000 | same |
| $11,000,001 or more | $186,550 + 0.0267 dollars per $1 over $11,000,000 | same |

The marginal rates are 0.25% above $420,000, 0.9% above $1,000,000, 1.8% above $1,800,000, 2.0% above $5,000,000 and 2.67% above $11,000,000.

Add **Metropolitan Region Improvement Tax (MRIT)** on land liable to land tax in the Perth metropolitan region. Apply 0.14% ($0.0014 per $1) to the excess of the taxable metropolitan value over $300,000. Exclude land outside the region from this calculation. [RevenueWA MRIT scale](https://www.wa.gov.au/organisation/department-of-treasury-and-finance/land-tax-assessment).

Each distinct joint ownership gets its own $300,000 threshold. Combine lots held by the same joint owners, keeping them separate from sole holdings and other combinations of owners. Land held for different persons under separate trusts is assessed separately at general rates with a full $300,000 threshold for each trust. Send RevenueWA the endorsed purchase contract and trust deed if holdings have been combined incorrectly.

Check [residential exemptions](https://www.wa.gov.au/service/financial-management/taxation-and-duty/apply-land-tax-exemption) against use on 30 June. Mixed use or partial owner occupation may qualify for partial relief. The trustee's own occupation does not confer a PPR exemption. Check land held for a disabled beneficiary who lives there and land held by a deceased estate's executor or administrator where a beneficiary under the will occupies it as their primary residence.

### Tasmania (TAS), 2026-27

[Ownership and land classification](https://www.sro.tas.gov.au/land-tax) at 1 July 2026 determine liability. Aggregate assessed land values by registered ownership and classification. General Land can include rentals, holiday homes, vacant land and commercial property. The same scale applies for 2025-26 and 2026-27. Tax starts at $50 on $125,000 and reaches $1,737.50 at $500,000.

| Total assessed General Land value | TAS land tax from 1 July 2025 | Official source |
| --- | --- | --- |
| $0 to $124 999.99 | Nil | [State Revenue Office Tasmania](https://www.sro.tas.gov.au/land-tax/rates-of-land-tax) |
| $125 000 to $499 999.99 | $50 + 0.45% over $125 000 | same |
| $500 000 or more | $1 737.50 + 1.5% over $500 000 | same |

Group related companies. Under the [trustee aggregation rules](https://www.sro.tas.gov.au/Documents/land-tax-guideline.pdf), generally combine a trustee's taxable holdings in that capacity, keeping them separate from the trustee's own land. Check exceptions for registered trustee companies, estate representatives and court-appointed trustees.

#### Principal residence land (PRL)

[PRL](https://www.sro.tas.gov.au/land-tax/land-classifications/principal-residence-land) attracts neither ordinary land tax nor the foreign investor surcharge. Check the position on 1 July.

- Resident owners ordinarily need a combined interest of at least 50%.
- Where a company beneficially owns the land, a shareholder who lives there must hold at least 50% of its shares and own no other PRL for this concession.
- A special disability trust or an eligible fixed trust may claim through a beneficiary who lives there as their principal residence and owns no other PRL. For a fixed trust, all beneficiaries must be named or descendants of named beneficiaries. The occupant must be entitled on winding up to at least 50% of the value of the trust's income and capital.

#### Foreign Investor Land Tax Surcharge (FILTS)

Under Part 2 of the *Land Tax Act 2000* (Tas), test General Land lawfully usable solely or mainly for residential purposes. [FILTS](https://www.sro.tas.gov.au/land-tax/foreign-investor-land-tax-surcharge) can apply if a foreign person acquired the land or a further interest on or after 1 July 2022, or the owning company or trust became foreign on or after that date. Charge [2% of the assessed land value of the foreign-owned portion](https://www.sro.tas.gov.au/land-tax/foreign-investor-land-tax-surcharge/rate-of-surcharge). There is **no tax-free threshold** for FILTS. It can apply below $125,000 even when ordinary tax is nil.

For a foreign owner who acquired an interest before 1 July 2022, check [sections 16C(2) to (4)](https://www.legislation.tas.gov.au/view/whole/html/inforce/current/act-2000-074). If that owner acquires a further interest in the same land by a dutiable transaction or survivorship on or after 1 July 2022, treat **all of that owner's interest** as acquired on or after that date for this test. At the start of the financial year, include the qualifying foreign shares. A non-foreign co-owner's share stays outside the surcharge calculation. Under section 14, joint owners are jointly and severally liable for payment. See the [Tasmanian surcharge guideline](https://www.sro.tas.gov.au/Documents/foreign-investor-land-tax-surcharge-guideline.pdf) on mixed ownership.

### Australian Capital Territory (ACT), 2026-27

Under the *Land Tax Act 2004* (ACT), [assess each residential property separately](https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/about-land-tax). Crown leasehold does not exempt residential land. Rented and vacant dwellings and properties held by companies or trustees are generally taxable. Commercial properties are exempt. There is no portfolio aggregation or general tax-free threshold.

From 1 July 2026 add an annual fixed charge of **$1,778** to the valuation charge below. Use the property's average unimproved value (AUV) over up to 5 years, normally 2022 to 2026 for 2026-27. For a recent parcel use the available valuations. For a unit, calculate the valuation charge on the residential portion of the complex's AUV first, then multiply that charge by the unit entitlement percentage.

| Component or AUV | ACT annual amount for 2026-27 | Official source |
| --- | --- | --- |
| Fixed charge per taxable property | $1,778 | [ACT Revenue Office](https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/how-land-tax-is-calculated) |
| Up to $150,000 | 0.54% of AUV | same |
| Over $150,000 to $275,000 | $810 + 0.64% over $150,000 | same |
| Over $275,000 to $1,000,000 | $1,610 + 1.24% over $275,000 | same |
| Over $1,000,000 to $2,000,000 | $10,600 + 1.25% over $1,000,000 | same |
| Over $2,000,000 | $23,100 + 1.26% over $2,000,000 | same |

Determine liability on **1 July, 1 October, 1 January and 1 April**. Allocate the annual amount using the [quarter's share of days in the year](https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/how-land-tax-is-calculated). Each liable quarter is charged in full. There is no daily pro rata adjustment for a change during the quarter.

One owner occupying the property as their PPR can qualify it for [exemption](https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/land-tax-exemptions). On purchase, check that the owner moves in within 3 months of settlement without renting it out. The first full quarter after moving out may be exempt if the home remains vacant or is sold without being rented. A rented secondary dwelling on home land attracts proportionate tax based on rented floor area. Check [ownership and occupancy changes](https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/faqs) each quarter.

Test the [foreign ownership surcharge](https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/foreign-ownership-surcharge-for-land-tax) separately on the first day of each quarter. The annual rate is **0.75% of AUV**. A qualifying PPR generally escapes the surcharge. Nil or nominal rent can exempt the property from ordinary tax whilst leaving the foreign owner liable for the surcharge. The ACT excludes New Zealand citizens with a Special Category Visa from its foreign individual definition.

### Federal income tax deductions for rental property

Under s 8-1 of the *Income Tax Assessment Act 1997* (ITAA 1997), claim land tax to the extent the liability arises from earning assessable rental income. Exclude private use and identify who legally incurred each charge. Apply the [ATO's 2026 rental expenses guidance](https://www.ato.gov.au/forms-and-instructions/rental-properties-2026/rental-expenses) as follows.

1. **Find the income year of the liability.** Establish when the owner incurred it under the relevant state or territory law. The assessment, payment and instalment dates generally do not determine the deduction. For arrears, allocate each amount to its original income year and request an amendment of each affected return, subject to amendment limits. Do not claim the arrears in the year paid.
2. **Check the use that gave rise to the tax.** If the liability arose from income-producing use, a later sale or move into the property in the same income year does not require apportionment merely because of that change. Include any land tax credit or adjustment recovered at settlement in assessable rental income.
3. **Separate surcharges and vacancy taxes.** A foreign owner surcharge on a rental property is deductible to the owner on whom it is imposed. Do not split it amongst co-owners who were never liable. A vacant property tax such as Victorian VRLT is generally non-deductible.
4. **Apply the vacant land restriction.** Section 26-102 of the ITAA 1997 generally denies otherwise deductible holding costs, including land tax, for [vacant land](https://www.ato.gov.au/individuals-and-families/investments-and-assets/property-and-land/land-vacant-land-and-subdividing/deductions-for-vacant-land) without a substantial and permanent structure. A dwelling built or substantially renovated during ownership generally does not count until it is both lawfully occupiable and rented or genuinely available for rent. Keep the occupancy certificate, rental listing and lease.

Check exclusions for corporate tax entities including companies, managed investment trusts (MITs), public unit trusts and qualifying superannuation funds other than self-managed funds. Qualifying business use can also permit a deduction. Apportion mixed use on a reasonable basis. Exceptional circumstances beyond the owner's control, such as a fire destroying a previously qualifying building, may allow deductions for up to 3 years, with an extension available on application.

Keep records of denied costs. Eligible non-deductible ownership costs may form part of the third element of the capital gains tax (CGT) cost base. Exclude amounts already deducted or deductible. For other rental expenses, see `au-rental-property`.

### General ledger treatment

Reconcile the land tax payable account to the assessments by owner and year. Record the ordinary tax, any surcharge and any vacancy tax separately so the rental deduction can be reconciled to the ledger.

| Event | Debit | Credit |
| --- | --- | --- |
| Recognise liability or increase an existing accrual | Relevant land tax expense | Land tax payable |
| Pay an instalment or settle the assessment | Land tax payable | Bank |
| Receive a reduction of an unpaid assessment | Land tax payable | Relevant expense or prior period adjustment |
| Recognise an approved refund of tax already paid | Refund receivable | Relevant expense or prior period adjustment |
| Receive the refund | Bank | Refund receivable |
| Recover land tax from the buyer at settlement | Settlement clearing account | Rental income |

A valuation notice or an objection alone does not establish a refund. Match any assessment to amounts already accrued and adjust only the difference. Reconcile non-deductible expenses and timing differences in the tax workpapers.

## Worked cases

### 1. NSW portfolio crossing the premium threshold

An individual owns 2 taxable NSW rentals at midnight on 31 December 2025 with 3-year average unimproved values of $4,000,000 and $3,000,000. Neither property alone reaches the [premium band](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/thresholds-and-rates). Together they total $7,000,000. The tax at $6,571,000 is $100 + 1.6% × $5,496,000 = $88,036. Add 2% of $429,000, or $8,580. Estimated 2026 land tax is **$96,616** before any surcharge.

```oa-check
name: NSW 2026 aggregated rental portfolio
inputs:
  first: 4000000
  second: 3000000
  threshold: 1075000
  premium: 6571000
steps:
  total: first + second
  base: 100 + (premium - threshold) * 0.016
  tax: base + (total - premium) * 0.02
expected:
  total: 7000000
  base: 88036
  tax: 96616
```

### 2. Perth valuation cap and MRIT

An owner has one taxable Perth lot. Its current UV is $2,200,000 and its previous UV was $1,400,000. The [WA cap](https://www.wa.gov.au/organisation/department-of-treasury-and-finance/land-tax-assessment) limits the 2026-27 taxable value to $2,100,000. Land tax is $8,950 + 1.8% × $300,000 = $14,350. MRIT applies to the taxable value above $300,000, giving 0.14% × $1,800,000 = $2,520. The estimated total is **$16,870**.

```oa-check
name: Perth 2026-27 capped value and MRIT
inputs:
  current_uv: 2200000
  previous_uv: 1400000
steps:
  taxable: min(current_uv, previous_uv * 1.5)
  land_tax: 8950 + (taxable - 1800000) * 0.018
  mrit: (taxable - 300000) * 0.0014
  total: land_tax + mrit
expected:
  taxable: 2100000
  land_tax: 14350
  mrit: 2520
  total: 16870
```

### 3. Queensland and SA holdings in different assessments

A resident individual holds $4,000,000 of taxable Queensland land and $950,000 of taxable SA land at midnight on 30 June 2026. Both are held solely. The [Queensland individual scale](https://qro.qld.gov.au/land-tax/calculate/individual/) charges 1.25 cents per dollar above $3,000,000, giving $37,500 + 1.25% × $1,000,000 = **$50,000**. Apply the [SA general scale](https://www.revenuesa.sa.gov.au/landtax/rates-and-thresholds) separately. The excess over $936,000 is $14,000, so 140 units × $0.50 gives **$70**. At the same SA value in 2025-26, the $833,000 threshold gave $585. The SA liability fell by **$515**.

```oa-check
name: Queensland individual and separate SA assessment
inputs:
  qld_value: 4000000
  sa_value: 950000
steps:
  qld_tax: 37500 + (qld_value - 3000000) * 1.25 / 100
  sa_current: ceil((sa_value - 936000) / 100) * 0.50
  sa_prior: ceil((sa_value - 833000) / 100) * 0.50
  reduction: sa_prior - sa_current
expected:
  qld_tax: 50000
  sa_current: 70
  sa_prior: 585
  reduction: 515
```

### 4. Tasmania, a foreign owner acquires a further interest

A foreign individual bought 25% of a Tasmanian rental property in 2021 and a further 25% by a dutiable transfer in May 2026. At 1 July 2026 a non-foreign co-owner holds the other 50%. Assume the whole parcel is taxable residential General Land, with an assessed land value of $300,000 and no exclusion. Under [section 16C](https://www.legislation.tas.gov.au/view/whole/html/inforce/current/act-2000-074), both of the foreign owner's interests count. The surcharge for 2026-27 is [2%](https://www.sro.tas.gov.au/land-tax/foreign-investor-land-tax-surcharge/rate-of-surcharge) of $150,000, or **$3,000**. Calculate ordinary land tax separately.

```oa-check
name: Tasmania 2026-27 foreign owner's further acquisition
inputs:
  assessed: 300000
  original: 0.25
  additional: 0.25
steps:
  foreign_share: original + additional
  taxable_portion: assessed * foreign_share
  surcharge: taxable_portion * 0.02
expected:
  foreign_share: 0.5
  taxable_portion: 150000
  surcharge: 3000
```

## When to refuse or refer

- If the valuation, ownership shares, taxing date or property use is missing, explain which fact prevents an estimate. Refer disputed valuations to the relevant valuation authority and obtain comparable sales evidence.
- Refer uncertain deed construction, amendments, estate entitlements and foreign control to a suitably qualified adviser. Check the signed documents before assuming a threshold or exemption.
- For primary production, obtain evidence of actual farming use and commercial activity. Check local conditions for charitable land, retirement living, build-to-rent and other special concessions. Seek a ruling if eligibility remains unclear.

## Filing and payment

Check the assessment against the land register, exemption decisions and surcharge calculations. Use the due dates and instalment terms on the notice. Correct errors promptly and preserve the formal objection deadline whilst seeking a correction. Keep the notice, supporting records, grounds of objection and proof of lodgement.

| Jurisdiction | Notifications and corrections | Assessment objections and valuation disputes | Official source |
| --- | --- | --- | --- |
| NSW | Update land or ownership details by lodging a return in Land Tax Online before the payment due date. | Within 60 days of issue of the assessment notice, object to Revenue NSW about the application of the law or to the NSW Valuer General about land value. | [Revenue NSW](https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/your-assessment-notice/land-tax-objections) |
| VIC | Check My Land Tax and use the separate absentee and VRLT portals where required. | Lodge with the State Revenue Office within 60 days after receiving the assessment or reassessment. Follow the separate land valuation objection process for site value or CIV. | [State Revenue Office Victoria](https://www.sro.vic.gov.au/about-us/objections-and-appeals/lodge-objection) |
| QLD | Request reassessment by email or post to the Queensland Revenue Office. Supply corrected holdings and exemption forms. | Object within 60 days of the notice date. Take statutory valuation disputes to the Valuer-General. | [Queensland Revenue Office](https://qro.qld.gov.au/land-tax/reassessments/) |
| SA | Notify RevenueSA of trust changes and request an extended instalment arrangement if needed. | Address a written objection to the Treasurer within 60 days of service of the assessment or notification of the decision. For current site value, object to the Valuer-General within 60 days of receiving the first rate notice from any rating authority for that year. | [RevenueSA](https://www.revenuesa.sa.gov.au/information/objections-and-appeals) and [payment arrangements](https://www.revenuesa.sa.gov.au/landtax) |
| WA | Review holdings online and report errors to RevenueWA before the payment due date. | Write to the Commissioner of State Revenue within 60 days of assessment issue. Head the letter ‘OBJECTION’ and detail the grounds. Lodge UV objections with Landgate within 60 days of the issue date on the relevant notice. | [Online services](https://www.wa.gov.au/organisation/department-of-treasury-and-finance/about-land-tax), [RevenueWA](https://www.wa.gov.au/organisation/department-of-treasury-and-finance/revenuewa-objection-and-review-process) and [Landgate](https://www.landgate.wa.gov.au/valuations/valuations-for-rates-and-taxes/lodging-an-objection/) |
| TAS | Notify the Commissioner in writing within 30 days if land ceases to be PRL, primary production land or exempt land. | Object in writing to the Commissioner within 60 days of service of the assessment or decision. For value, object to the Valuer-General within 60 days of receiving the valuation notice. | [Land tax guideline](https://www.sro.tas.gov.au/Documents/land-tax-guideline.pdf) |
| ACT | Complete the Buyer Verification Declaration on purchase. Use the Land Tax Notification Form within 30 days of becoming liable, including for the foreign surcharge. | Write to the Commissioner within 60 days of receiving the assessment or decision. For a residential valuation, use Your property valuation within 60 days of receiving the valuation notice. Late valuation objections are barred. | [ACT notifications](https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/faqs) and [objections](https://www.revenue.act.gov.au/help-and-resources/object-to-an-assessment-or-decision) |

### Late SA assessments for 2020-21 to 2025-26

For a first assessment for any of those years issued after 1 July 2026 using a site value no longer in force, request [RevenueSA's administrative review](https://www.revenuesa.sa.gov.au/information/objections-and-appeals) at `RevData@sa.gov.au` within **60 days of receiving the first assessment for that year**. Explain how the delay prevented a valuation objection. The review is discretionary. A revised value applies only to land tax. The administrative outcome carries no further objection or review right under the *Valuation of Land Act 1971* (SA).

### Penalties and interest

An objection does not itself suspend payment. Pay by the due date or seek an approved arrangement. Late payment, failure to notify or an incorrect exemption can lead to reassessment, interest or penalty tax. For example, [Queensland reassessments](https://qro.qld.gov.au/land-tax/reassessments/) can attract unpaid tax interest and penalties. In [Tasmania](https://www.sro.tas.gov.au/Documents/land-tax-guideline.pdf), an assessment above $500 may allow 3 instalments. Missing one makes the balance payable within 14 days.

From **1 May 2026 to 30 April 2028**, the [ACT interest freeze](https://www.revenue.act.gov.au/help-and-resources/object-to-an-assessment-or-decision) can apply to unpaid amounts under objection once the 6-month decision period expires. Count from lodgement, excluding time the ACT Revenue Office spends waiting for requested information. Earlier interest remains payable. Interest resumes after the decision or 30 April 2028, whichever comes first.

## Completion checklist

- Reconcile the taxing date, owner, valuation basis and land use to the notice and supporting records.
- Confirm the applicable scale, any joint ownership deduction and each separate surcharge or vacancy tax.
- Record payment and objection dates, reconcile ledger entries and identify any earlier income tax returns that need amendment.

## Sources

Read on the dates in the table.

**Not yet confirmed for an individual assessment.** Check the actual land values, ownership shares, exemption decisions and payment dates against the assessment notice before relying on an estimate.

| Authority and scope read | Official URL | Read on |
| --- | --- | --- |
| Australian Government, land tax by jurisdiction and the Northern Territory exception | https://business.gov.au/finance/tax/taxes-on-your-property | 2026-12-12 |
| Revenue NSW, frozen thresholds and general and premium rates | https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/thresholds-and-rates | 2026-12-12 |
| Revenue NSW, unimproved values, averaging and the taxing date | https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/how-land-tax-is-calculated | 2026-12-12 |
| Revenue NSW, trust classifications, testamentary trusts and foreign beneficiaries | https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/types-of-landowners/trusts | 2026-12-12 |
| Revenue NSW, related companies and concessional assessments | https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/types-of-landowners/companies | 2026-12-12 |
| Revenue NSW, primary assessments and secondary deduction calculations | https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/understanding-land-tax/types-of-landowners/individuals-and-joint-owners | 2026-12-12 |
| Revenue NSW, PPR ownership, occupation and deceased estates | https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/exemptions-and-concessions/principal-place-of-residence | 2026-12-12 |
| Revenue NSW, foreign status, surcharge rate and ownership shares | https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/surcharge-land-tax/what-is-surcharge-land-tax | 2026-12-12 |
| Revenue NSW, returns, assessment objections and valuation objections | https://www.revenue.nsw.gov.au/taxes-duties-levies-royalties/land-tax/your-assessment-notice/land-tax-objections | 2026-12-12 |
| State Revenue Office Victoria, general, trust and combined absentee scales | https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/land-tax-current-rates | 2026-12-12 |
| State Revenue Office Victoria, temporary residences, trustees and deceased estates | https://www.sro.vic.gov.au/owning-property/land-tax/exemptions-and-concessions-land-tax/principal-place-residence/principal-place-residence-exemption | 2026-12-12 |
| State Revenue Office Victoria, joint ownership deduction | https://www.sro.vic.gov.au/owning-property/land-tax/ownership-structures-and-changes/joint-owners/understanding-joint-ownership-deduction | 2026-12-12 |
| State Revenue Office Victoria, absentee entities | https://www.sro.vic.gov.au/owning-property/land-tax/absentee-owner-surcharge | 2026-12-12 |
| State Revenue Office Victoria, absentee individuals, visa changes and notification | https://www.sro.vic.gov.au/owning-property/land-tax/absentee-owner-surcharge/absentee-individuals | 2026-12-12 |
| State Revenue Office Victoria, vacancy tests, exemptions and notifications | https://www.sro.vic.gov.au/owning-property/vacant-residential-land-tax/understanding-vacant-residential-land-tax | 2026-12-12 |
| State Revenue Office Victoria, CIV and consecutive or flat VRLT rates | https://www.sro.vic.gov.au/about-us/rates-and-statistics/current-rates/vacant-residential-land-tax-current-rates | 2026-12-12 |
| State Revenue Office Victoria, assessment objections and payment during review | https://www.sro.vic.gov.au/about-us/objections-and-appeals/lodge-objection | 2026-12-12 |
| Queensland Revenue Office, taxable value and averaging | https://qro.qld.gov.au/land-tax/about/taxable-value/ | 2026-12-12 |
| Queensland Revenue Office, individual thresholds and marginal rates | https://qro.qld.gov.au/land-tax/calculate/individual/ | 2026-12-12 |
| Queensland Revenue Office, company and trustee rates, special disability trusts and cloned trusts | https://qro.qld.gov.au/land-tax/calculate/company-trust/ | 2026-12-12 |
| Queensland Revenue Office, absentee status, rates and surcharge | https://qro.qld.gov.au/land-tax/calculate/absentee/ | 2026-12-12 |
| Queensland Revenue Office, foreign entity surcharge and conditional exemption from 30 June 2026 | https://qro.qld.gov.au/land-tax/calculate/foreign-company-trust/ | 2026-12-12 |
| Queensland Revenue Office, commercial activities and significant contributors | https://qro.qld.gov.au/resource/lta000-6/ | 2026-12-12 |
| Queensland Revenue Office, residential land developers | https://qro.qld.gov.au/resource/gen012/ | 2026-12-12 |
| Queensland Revenue Office, application and approval | https://qro.qld.gov.au/land-tax/foreign-surcharge/exemption/ | 2026-12-12 |
| Queensland Revenue Office, home use, joint applicants and form LT12 | https://qro.qld.gov.au/land-tax/relief/home-exemption-individuals/ | 2026-12-12 |
| Queensland Revenue Office, reassessments, valuation disputes and objections | https://qro.qld.gov.au/land-tax/reassessments/ | 2026-12-12 |
| RevenueSA, site value, ownership, grouping, settlement and payment | https://www.revenuesa.sa.gov.au/landtax | 2026-12-12 |
| RevenueSA, commencement of the 2026-27 thresholds | https://www.revenuesa.sa.gov.au/latest-news/2026-27-land-tax-rates-and-thresholds | 2026-12-12 |
| RevenueSA, 2026-27 general and trust scales, minimum assessment and 2025-26 comparison | https://www.revenuesa.sa.gov.au/landtax/rates-and-thresholds | 2026-12-12 |
| RevenueSA, trust notifications, eligibility and nominations | https://www.revenuesa.sa.gov.au/landtax/land-held-on-trust | 2026-12-12 |
| RevenueSA, 2026-27 trust guide, joint holdings, deductions and pre-existing trust land | https://www.revenuesa.sa.gov.au/tools-and-resources/resources/publications/guides-to-legislation/guide-to-legislation-land-tax-land-held-on-trust/2026-27-guide-to-legislation-land-tax-land-held-on-trust | 2026-12-12 |
| RevenueSA, permanent occupation and minority interests | https://www.revenuesa.sa.gov.au/land-tax/LTExemptions/residential-home | 2026-12-12 |
| RevenueSA, objections and administrative review of site values no longer in force | https://www.revenuesa.sa.gov.au/information/objections-and-appeals | 2026-12-12 |
| RevenueWA, taxable value cap, land tax and MRIT scales, joint and trustee holdings | https://www.wa.gov.au/organisation/department-of-treasury-and-finance/land-tax-assessment | 2026-12-12 |
| RevenueWA, assessment date, payment and online services | https://www.wa.gov.au/organisation/department-of-treasury-and-finance/about-land-tax | 2026-12-12 |
| RevenueWA, home, partial and trust exemptions | https://www.wa.gov.au/service/financial-management/taxation-and-duty/apply-land-tax-exemption | 2026-12-12 |
| RevenueWA, objections, payment and review | https://www.wa.gov.au/organisation/department-of-treasury-and-finance/revenuewa-objection-and-review-process | 2026-12-12 |
| Landgate, UV objections, supporting evidence and time limits | https://www.landgate.wa.gov.au/valuations/valuations-for-rates-and-taxes/lodging-an-objection/ | 2026-12-12 |
| State Revenue Office Tasmania, liability date and land classification | https://www.sro.tas.gov.au/land-tax | 2026-12-12 |
| State Revenue Office Tasmania, General Land rates and aggregation from 1 July 2025 | https://www.sro.tas.gov.au/land-tax/rates-of-land-tax | 2026-12-12 |
| State Revenue Office Tasmania, resident owners, shareholders and trust beneficiaries | https://www.sro.tas.gov.au/land-tax/land-classifications/principal-residence-land | 2026-12-12 |
| State Revenue Office Tasmania, residential use, acquisition and foreign status changes | https://www.sro.tas.gov.au/land-tax/foreign-investor-land-tax-surcharge | 2026-12-12 |
| State Revenue Office Tasmania, FILTS rate and liability below the ordinary threshold | https://www.sro.tas.gov.au/land-tax/foreign-investor-land-tax-surcharge/rate-of-surcharge | 2026-12-12 |
| Tasmania, Land Tax Act 2000 ss 14 and 16C, joint liability and the taxable share after a further acquisition | https://www.legislation.tas.gov.au/view/whole/html/inforce/current/act-2000-074 | 2026-12-13 |
| State Revenue Office Tasmania, FILTS guideline, pre-July 2022 holdings and later interests | https://www.sro.tas.gov.au/Documents/foreign-investor-land-tax-surcharge-guideline.pdf | 2026-12-13 |
| State Revenue Office Tasmania, 2026-27 land tax guideline on aggregation, changes in use, objections and instalments | https://www.sro.tas.gov.au/Documents/land-tax-guideline.pdf | 2026-12-12 |
| ACT Revenue Office, residential liability, commercial property and secondary dwellings | https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/about-land-tax | 2026-12-12 |
| ACT Revenue Office, 2026-27 fixed charge, AUV bands, quarters and unit entitlements | https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/how-land-tax-is-calculated | 2026-12-12 |
| ACT Revenue Office, principal residence, moving in and moving out | https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/land-tax-exemptions | 2026-12-12 |
| ACT Revenue Office, buyer declaration, co-owners and notification deadlines | https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/faqs | 2026-12-12 |
| ACT Revenue Office, foreign ownership surcharge, residence and exemptions | https://www.revenue.act.gov.au/rates-and-property-charges/land-tax/foreign-ownership-surcharge-for-land-tax | 2026-12-12 |
| ACT Revenue Office, assessment and valuation objections and conditional interest freeze | https://www.revenue.act.gov.au/help-and-resources/object-to-an-assessment-or-decision | 2026-12-12 |
| ATO, Rental properties 2026, land tax and other state and territory charges | https://www.ato.gov.au/forms-and-instructions/rental-properties-2026/rental-expenses | 2026-12-12 |
| ATO, vacant land holding costs, construction, exceptions and CGT cost base | https://www.ato.gov.au/individuals-and-families/investments-and-assets/property-and-land/land-vacant-land-and-subdividing/deductions-for-vacant-land | 2026-12-12 |

> Contributed by Ryan Duguid.
