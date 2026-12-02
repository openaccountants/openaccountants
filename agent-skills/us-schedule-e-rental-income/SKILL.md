---
name: us-schedule-e-rental-income
description: "Compute 2026 Schedule E Part I for an individual's residential or commercial rental real estate: rents, repairs, the split of land and building, GDS straight-line depreciation over 27.5 years (residential) or 39 years (nonresidential) with the mid-month convention, the section 280A vacation-home tests, and the section 469 passive loss limit including the USD 25,000 active-participation allowance and Form 8582. Trigger on \"Schedule E\", \"rental income\", \"vacation home\", \"27.5 year depreciation\", \"39 year property\", \"Form 8582\", \"passive loss allowance\". Real estate professional status and the seven-day rental rule are in us-real-estate-professional-and-short-term-rentals. A rental of fewer than 15 days is in us-augusta-rule-home-rental-to-your-business. Federal only."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-schedule-e-rental-income"
  jurisdiction: "US"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# Schedule E rental real estate, tax year 2026

> **Source-cited draft.** Built from 26 U.S.C. 168 and 469 (U.S. Code, 2024 edition, on govinfo.gov), Publication 527 (2025), Publication 925 (2025) for the point where the special allowance reaches zero, and the early-release draft Instructions for Schedule E (Form 1040) (2026), read on 2026-11-13. The draft is marked not for filing. No accountant has reviewed this skill. All outputs must be reviewed by a qualified tax professional before filing.

Proof update, 2026-11-30: the ordinary rental rules were checked against the scoped primary passages below, reusing matching completed rental-law reads of 2026-11-27. The original 2026 case inputs and the Publication 527 historical example are retained. This update does not certify final 2026 forms or the expressly held outcomes.

**Answer first.** Report for-profit ordinary real-estate rent on Schedule E (Form 1040), Part I; substantial tenant-convenience services generally require Schedule C. A not-for-profit rental is a separate Schedule 1 income route, not Schedule C merely because it lacks a profit motive. Under the general depreciation system (GDS), depreciate the building, never the land, on the straight-line method: **27.5 years** if the building is residential rental property, **39 years** if it is nonresidential real property, using the mid-month convention. For a dwelling used as a home (personal use more than the greater of 14 days or 10 percent of the fair-rental days), section 280A(c)(5) prevents capped rental-use deductions from creating a loss against other income; independently allowable deductions are excepted as explained below. Otherwise a rental loss is passive. A natural person who actively participates may use up to **USD 25,000** of rental real estate loss against non-passive income. That allowance is reduced by 50 percent of modified AGI over **USD 100,000** and is gone at **USD 150,000**.

## Scope and who this is for

In scope: one individual's Schedule E, Part I, for U.S. rental real estate in calendar year 2026, including ordinary GDS depreciation of the building, the vacation-home limits in section 280A, and the passive-loss computation through the special allowance. A single-member domestic LLC that is disregarded reports the in-scope rental on the owner's Schedule E; a corporate election or another activity changes that route. The building examples assume GDS applies, an ordinary purchase basis, no personal-to-rental conversion, and a full calendar tax year. ADS, a section 163(j) real-property-business election, special section 168(n) treatment or another special depreciation regime requires a separate determination; do not use the ordinary GDS output for it. Check this point with one of our partner accountants.

Out of scope, and where it goes:

| Topic | Skill |
| --- | --- |
| Real estate professional tests, material participation, and the seven-day average-stay rule | `us-real-estate-professional-and-short-term-rentals` |
| Renting a dwelling for fewer than 15 days | `us-augusta-rule-home-rental-to-your-business` |
| Section 179 and bonus depreciation on personal property inside the unit | `us-section-179-and-bonus-depreciation` |
| Qualified business income deduction on the rental | `us-qbi-deduction` |
| A nonresident owner's section 871(d) election | `us-form-1040-nr-nonresident-return` |
| Sale of the property | `us-nonresident-cgt` for a nonresident; Form 4797 for a resident is not computed here |

## Ask the client first

1. **Each property:** address, residential or nonresidential, date placed in service, cost split between land and building, and prior depreciation allowed or allowable.
2. **Days in 2026:** days rented at a fair price, days of personal use (including family use and below-fair-rent use, subject to the exceptions below), and days the unit was available but empty. Identify repair-only days, principal-residence rentals and co-owner/shared-equity arrangements before classifying days.
3. **Who participates.** Does the owner (or spouse) approve tenants, set terms, or approve repairs, and do the owner and spouse together own at least 10 percent by value throughout the relevant period? Is anyone claiming real estate professional status? If yes, stop and use `us-real-estate-professional-and-short-term-rentals`.
4. **Modified AGI** for the section 469(i) test, before the passive loss, and filing status. Married filing separately and living with the spouse at any time gets no special allowance.
5. **At-risk facts:** financing documents, nonrecourse debt and any claimed qualified nonrecourse financing, guarantees and protection against loss. Do not classify a guarantee or debt as at risk from its label alone. Resolve Form 6198 before the passive loss; the financing-specific result is not computed here.
6. **Services.** Heat and light only (Schedule E), or substantial services such as a hotel (Schedule C)?

## The method, step by step

### Rates, bands and thresholds

| Item | Amount, 2026 | Source |
| --- | --- | --- |
| Residential rental property under GDS, recovery period, straight line | 27.5 years | [26 U.S.C. 168(c) and 168(b)(3)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVI-sec168.htm) |
| Nonresidential real property under GDS, recovery period, straight line | 39 years | [26 U.S.C. 168(c) and 168(b)(3)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVI-sec168.htm) |
| Convention for both real-property classes | mid-month | [26 U.S.C. 168(d)(2) and (d)(4)(B)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVI-sec168.htm) |
| Residential rental property test | 80 percent of gross rental income from dwelling units | [26 U.S.C. 168(e)(2)(A)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVI-sec168.htm) |
| Dwelling used as a home if personal use exceeds the greater of | 14 days, or 10 percent of fair-rental days | [Publication 527 (2025), chapter 5](https://www.irs.gov/publications/p527) |
| Rent excluded, and no rental deductions, if used as a home and rented | less than 15 days | [Publication 527 (2025), chapter 5](https://www.irs.gov/publications/p527) |
| Special allowance, active participation, single or joint | USD 25,000 | [26 U.S.C. 469(i)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapE-partII-subpartC-sec469.htm) |
| Special allowance starts to fall at modified AGI above | USD 100,000 | [26 U.S.C. 469(i)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapE-partII-subpartC-sec469.htm) |
| Reduction of the allowance per dollar over that start | 50 percent | [26 U.S.C. 469(i)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapE-partII-subpartC-sec469.htm) |
| Allowance fully gone at modified AGI of | USD 150,000 | [Publication 925 (2025)](https://www.irs.gov/pub/irs-pdf/p925.pdf) |
| Married filing separately, lived apart all year, maximum allowance | USD 12,500 | [26 U.S.C. 469(i)(5)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapE-partII-subpartC-sec469.htm) |

The section 469(i) allowance amounts above are statutory fixed amounts, not annual indexed thresholds. The ordinary GDS periods above remain applicable to the stated 2026 facts; they do not establish ADS or special-election treatment. On 2026-11-30, the IRS Schedule E current-revision page linked to the final 2025 form/instructions, and the separately read 2026 instructions were marked draft, not for filing. Publication 527 read here is the 2025 edition. All 2026 draft line references below are provisional filing aids, not final filing instructions.

### Income and expenses

1. **Rents.** Report rent received for real estate, including a room, on Schedule E, Part I. The early-release 2026 draft puts that income on line 3, one column per property. Do not use this Schedule E computation for a not-for-profit activity. Publication 527 (2025) reports that rental income on Schedule 1, line 8j, and disallows rental expenses; otherwise-allowable itemized deductions have their own conditions. The 2025 line is historical guidance, not a certified 2026 line. Substantial services primarily for the tenant's convenience (regular cleaning, linen changes or maid service) generally use Schedule C; heat, light, public-area cleaning and trash collection alone are not such services. Source: [Publication 527 (2025), chapter 3](https://www.irs.gov/publications/p527) and the [2026 draft Instructions for Schedule E](https://www.irs.gov/pub/irs-dft/i1040se--dft.pdf).
2. **Repairs versus improvements.** Repairs that keep the property in ordinarily efficient operating condition (a broken lock, painting a room) are generally deductible only if capitalization is not required. Betterments, restorations and adaptations to a new or different use are improvements and are capitalized; a new HVAC system or substantial insulation may be such an improvement. A repair label alone does not settle a larger improvement project or a safe-harbor election. For an unsettled unit-of-property, project or election classification, no deduction is usable from that label alone. Check this point with one of our partner accountants. The draft puts repairs on line 14 and says improvements go to the depreciation line.
3. **Other operating expenses** that are ordinary and necessary (insurance, utilities, management fees) go on the listed lines or on line 19 of the draft for amounts not listed on lines 5 through 18.
4. **Land is not depreciated.** Divide the purchase price between land and building by the ratio of fair market values at purchase. If those values are not known, the draft allows the assessed-value ratio used for real estate tax. Depreciate only the building portion of the applicable depreciable basis, not necessarily unadjusted purchase cost. On a personal-to-rental conversion, Publication 527 uses the lower of adjusted basis and fair market value on the conversion date. Establish that basis and the actual placed-in-service date before using the method; prior depreciation and basis changes must also be accounted for.

### Depreciation

Under GDS, residential rental property and nonresidential real property use the straight-line method, salvage value zero, and the mid-month convention. Depreciation starts when the property is ready and available for rental use, not merely when purchased. Property placed in service in any month is treated as placed in service on the midpoint of that month. For a building placed in service in January and held all year, that is 11.5 months of a full year: half of January plus February through December.

A full year of straight-line depreciation is the building's basis divided by 27.5 (residential) or 39 (nonresidential). The first-year deduction is that full-year amount times the months in service under the mid-month convention, divided by 12. Publication 527 permits either the applicable method/convention computation or the optional MACRS percentage tables; their rounded percentages can produce a small rounding difference. Once a percentage table is used, continue it over the recovery period unless a disqualifying basis adjustment occurs. The January case below uses the direct method, not a rounded table percentage. Publication 527 (2025)'s Table 2-2d builds the same convention into a percentage. Its February, year-1 residential percentage is 3.182 percent: a USD 160,000 building placed in service on 8 February is USD 160,000 times 3.182 percent, which equals USD 5,091.20 before whole-dollar rounding and which Publication 527 prints as USD 5,091. This is the publication's historical example, not a changed-year 2026 taxpayer case.

The building is residential rental property for the year only if 80 percent or more of the gross rental income from the building is rental income from dwelling units. A unit in a hotel, motel, or other establishment where more than half the units are used on a transient basis is not a dwelling unit. Include the rental value of a taxpayer-occupied portion in gross rental income for this classification test. If the test fails, the building is nonresidential real property under section 168(e)(2)(B) only if it is section 1250 property and is not property with a class life of less than 27.5 years; the ordinary GDS recovery period is then 39 years. Appliances and other personal property are not the building: their recovery period and any bonus depreciation are in `us-section-179-and-bonus-depreciation`.

Publication 527 puts the depreciation deduction on Schedule E, line 18, and says Form 4562 is attached when it is required. The 2026 draft still directs depreciation to line 18.

### Vacation home (section 280A)

For rental-use expenses subject to section 280A(e), allocate by fair-rental days divided by total days actually used (fair-rental plus personal-use days); empty available days are not used days. Deductions otherwise allowable without the rental use are excepted from that allocation rule and retain their own limitations.

The unit is used as a home if personal use is more than the greater of 14 days or 10 percent of the days rented at a fair price. Personal use includes use by the owner, by a family member who does not use it as a main home at a fair rent, use under a reciprocal arrangement, and days rented below a fair price. A day rented at a fair price on which the owner also uses the unit counts as personal use, not as a rental day, for this test. Apply the statutory exceptions before counting: a fair-rent principal-residence rental is excepted, but a co-owner rental requires the shared-equity conditions; substantially full-time repair/maintenance days are not made personal merely because others present are not repairing. Section 280A(d)(4) also has a qualified-rental-period rule for certain principal-residence days, specifically for the section 280A(c)(5) limit. Do not assume that rule changes every day-count test. The special employee-use exception and disputed family, co-owner or qualified-period facts are not determined here: no resulting allocation or loss is usable until resolved. Check this point with one of our partner accountants. Source: [26 U.S.C. 280A(d)–(e)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partIX-sec280A.htm).

- **Used as a home and rented fewer than 15 days.** Do not report the rent and do not deduct rental expenses on Schedule E. See `us-augusta-rule-home-rental-to-your-business`.
- **Used as a home and rented 15 days or more.** Report the rent. Capped rental-use deductions cannot create a loss against other income; this does not disallow the independently allowable deductions subtracted in applying the cap. Publication 527 says this rental is not a passive activity. Section 280A(c)(5) caps rental-use deductions at rental income less otherwise-allowable allocable deductions and allocable business/rental deductions not attributable to the use itself; disallowed rental-use deductions carry to the next year, subject to that year's limit. Section 469(j)(10) excludes the income and deductions attributable to that use from the passive computation. Publication 527's Worksheet 5-1 illustrates the ordering, including operating expenses before depreciation. Its 2025 itemized-deduction amounts are not substituted for 2026 limits.
- **Personal use, but not used as a home.** Divide expenses, report the rent, and a rental loss is possible. Then apply the passive-loss limits.

### Passive loss and the USD 25,000 allowance

Apply limits in this order. The 2026 draft says: at-risk rules (Form 6198) first, then passive activity rules, then the excess business loss on Form 461. Form 461 does not change the Schedule E line. It adds any disallowed excess business loss to income on Schedule 1.

An in-scope ordinary rental activity is passive even if the owner works in it, unless an exception applies, including real estate professional status with material participation. Short-stay/non-rental and other exceptions require the linked real-estate-professional/short-term-rental Guide. Those tests are not computed here.

A natural person who actively participated may deduct rental real estate loss against non-passive income up to the allowance. Active participation requires significant and bona fide management decisions or arranging services, such as approving tenants, setting rental terms or approving capital/repair expenditures. The owner's and spouse's interests together must be at least 10 percent by value throughout the relevant period, and spouse participation counts. Limited-partner interests generally do not qualify (subject to the statutory regulatory exception). For carried losses, active participation is required both in the current year and in the year the loss arose. The allowance is USD 25,000, reduced (not below zero) by 50 percent of the amount by which modified AGI exceeds USD 100,000. Publication 925 prints the result: the allowance is gone at modified AGI of USD 150,000 (USD 75,000 if married filing separately). A married person who files separately and lived with the spouse at any time during the year gets no allowance. A married person who files separately and lived apart all year uses USD 12,500 in place of USD 25,000 and USD 50,000 in place of USD 100,000.

First net passive income and losses across the taxpayer's passive activities; the statutory passive activity loss is the aggregate excess loss. Only the eligible rental-real-estate portion of that remaining loss can use the special allowance, which is an annual aggregate allowance, not a separate allowance per property. Subject to other limits and available allowance after other eligible claims, the extra deduction against non-passive income is the smaller of that eligible remaining loss and the allowance. Disallowed passive losses carry forward and may later be allowed against passive income, an eligible allowance or a qualifying entire-interest disposition; a sale computation is outside this Guide.

**Compute modified AGI, do not use ordinary AGI unadjusted.** Section 469(i)(3)(E) determines AGI without: amounts included under section 86; exclusions under sections 85(c), 135 and 137; deductions under sections 219, 221 and 250; any passive activity loss; and any loss allowed by section 469(c)(7). Recompute AGI with those adjustments; for example, ignoring an exclusion and ignoring taxable section 86 income have opposite effects. The case below supplies the resulting statutory MAGI, not the underlying components. No unverified component amount may be assumed.

Run Form 8582 unless the complete instruction exception applies. The 2025 final Form 8582 instructions require active-participation rental real estate to be the only passive activities; no prior-year unallowed passive losses; total rental loss no more than USD 25,000 (USD 12,500 for a separate-return spouse living apart all year); no current or prior unallowed passive credits; MAGI no more than USD 100,000 (USD 50,000 in that separate-return case); and no rental interest held as a limited partner or estate/trust beneficiary. The 2026 Schedule E draft also addresses the exception, but final 2026 filing mechanics must be checked before omitting an attachment. The real estate professional computation, if it is in play, is on Schedule E line 43 in Publication 527's discussion, and the tests are in `us-real-estate-professional-and-short-term-rentals`.

## Boundary and exception table

| Situation | Treatment |
| --- | --- |
| Land | Never depreciated. Split cost before computing the building basis |
| Building, 80 percent or more of gross rents from dwelling units | Ordinary GDS: 27.5-year straight line, mid-month; apply the complete classification test above |
| Building that fails that test | Ordinary GDS: 39-year straight line, mid-month, only if it meets the nonresidential-real-property definition above |
| Personal use above the 14-day or 10 percent test, rented 15 days or more | Apply section 280A(c)(5): capped rental-use deductions cannot create a loss; independently allowable deductions retain their own treatment. Disallowed rental-use expenses carry forward |
| Personal use above that test, rented fewer than 15 days | Rent not reported. No Schedule E deductions |
| Personal use at or under the test | Allocate expenses first; a tentative loss may arise, then apply at-risk, passive and any excess-business-loss limits |
| Active participation, modified AGI USD 100,000 or below | Annual maximum USD 25,000, subject to the separate-return rules and other conditions above |
| Active participation, modified AGI USD 150,000 or more | Allowance zero. Loss is suspended unless there is other passive income |
| Married filing separately and lived together at any time | Allowance zero |
| Not at risk | Form 6198 before Form 8582 |
| Real estate professional who materially participates | Not this computation. Use the linked skill |

## Worked cases

**Case 1, a decision: stay under the vacation-home line, or go over it.** An unmarried owner, not a real estate professional, actively participates and owns 100 percent. Modified AGI before the rental loss is USD 120,000. The cottage is rented at a fair price for 200 days. Gross rent is USD 24,000. Rental-portion expenses, including depreciation, are USD 32,000, so the tentative rental loss is USD 8,000. These are stipulated already-allocated expenses; do not allocate them a second time. Assume full at-risk basis, no other passive income or losses, no competing allowance/credit claims and no further excess-business-loss restriction. The zero-loss comparison for use as a home concerns the capped rental-use expenses; assume no independently allowable deductions create a separate loss.

The home threshold is the greater of 14 days and 10 percent of 200 days, which is 20 days. At 10 personal days the cottage is not used as a home. The loss is passive. The allowance is USD 25,000 minus 50 percent of (USD 120,000 minus USD 100,000), which is USD 15,000. The deductible loss against other income is the smaller of USD 8,000 and USD 15,000, so USD 8,000.

At 30 personal days the cottage is used as a home (30 is more than 20) and it was rented more than 14 days. Publication 527 says that rental is not a passive activity; section 280A(c)(5) caps the rental-use deductions. Under the stated assumptions the deductible loss against wages is zero, and the unused expenses carry forward on Worksheet 5-1. The figure that decides the year is USD 8,000 of loss allowed, or none. Staying at or under 20 personal days is what makes the allowance available.

```oa-check
name: Vacation home personal-use decision against the passive allowance (2026)
inputs:
  gross_rent: 24000
  rental_expenses: 32000
  fair_rental_days: 200
  magi: 120000
steps:
  - tentative_loss: rental_expenses - gross_rent
  - ten_percent_days: fair_rental_days * 0.10
  - home_threshold: max(14, ten_percent_days)
  - allowance: max(25000 - 0.5 * max(magi - 100000, 0), 0)
  - loss_if_not_a_home: min(tentative_loss, allowance)
  - loss_if_used_as_a_home: 0
expected:
  tentative_loss: 8000.00
  ten_percent_days: 20.00
  home_threshold: 20.00
  allowance: 15000.00
  loss_if_not_a_home: 8000.00
  loss_if_used_as_a_home: 0.00
```

**Case 2, January placement, residential, no personal use.** The owner buys a rental house and places it in service in January 2026. The contract allocates USD 330,000 to the building and the rest to land. It is residential rental property, held all year, with no personal use. Gross rents are USD 36,000. Operating expenses other than depreciation are USD 18,000. The owner is not asking about a passive loss, because the result is profit.

A full straight-line year is USD 330,000 divided by 27.5, which is USD 12,000. Mid-month for a January placement is 11.5 months. Depreciation is USD 12,000 times 11.5 divided by 12, which is USD 11,500. Schedule E net income is USD 36,000 minus USD 18,000 minus USD 11,500, which is USD 6,500. The draft depreciation line is 18; final 2026 filing placement remains subject to final instructions. Land is not in the USD 330,000.

```oa-check
name: Residential rental placed in service in January, straight line mid-month (2026)
inputs:
  building_basis: 330000
  recovery_years: 27.5
  months_in_service: 11.5
  gross_rents: 36000
  other_expenses: 18000
steps:
  - full_year: building_basis / recovery_years
  - depreciation: full_year * months_in_service / 12
  - schedule_e_net: gross_rents - other_expenses - depreciation
expected:
  full_year: 12000.00
  depreciation: 11500.00
  schedule_e_net: 6500.00
```

## When to refuse or refer

| Code | Situation | Action |
| --- | --- | --- |
| R-E-REP | The owner may be a real estate professional, or the average stay is seven days or less | `us-real-estate-professional-and-short-term-rentals` |
| R-E-14 | Rented fewer than 15 days and used as a home | `us-augusta-rule-home-rental-to-your-business` |
| R-E-ATR | Part of the investment is not at risk | Form 6198 before this loss |
| R-E-163J | Business interest may be over the section 163(j) limit | Form 8990. Do not deduct the limited interest in full |
| R-E-HOTEL | Substantial services for guests | Schedule C, not Schedule E |
| R-E-K1 | The rental is inside a partnership or S corporation | Page 2 of Schedule E from the Schedule K-1, after basis. Not Part I |

## Filing and payment

Schedule E is attached to the owner's 2026 Form 1040, 1040-SR, or 1040-NR. It is not a separate return. Each Schedule E has three property columns. The 2026 draft says that more than three properties require as many additional Schedules E as needed; answer A and B and enter the combined lines 23a through 26 on only one Schedule E, also using that sheet for page 2 if needed. This is not one Schedule E for every property. Form 4562 is attached for depreciation of property placed in service in 2026. Form 8582 is attached when the passive-loss computation is required. Form 6198 comes before Form 8582 when the owner is not fully at risk.

The ordinary section 6651(a)(1) failure-to-file addition is 5 percent per month or fraction, capped at 25 percent; the ordinary section 6651(a)(2) failure-to-pay addition is 0.5 percent per month or fraction, capped at 25 percent. Both have a reasonable-cause/not-willful-neglect exception. Section 6651(b) reduces the relevant tax bases for applicable payments and credits. For a month in which both additions apply, section 6651(c)(1) reduces the filing addition by the payment addition; do not simply add both full rates. An actual bill may also involve an indexed minimum, changed payment rate, fraud or another special rule. Those outcomes and interest are not computed here; no actual penalty total is usable from these ordinary rates alone. Check this point with one of our partner accountants. Source: [26 U.S.C. 6651(a)–(c)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleF-chap68-subchapA-partI-sec6651.htm).

## Completion checklist

- Land removed from depreciable basis before the 27.5-year or 39-year computation.
- Month placed in service recorded, and the mid-month fraction used (11.5 months for January, held all year).
- Personal-use days compared with the greater of 14 and 10 percent of fair-rental days.
- If the unit is a home and was rented 15 days or more, section 280A(c)(5) ordering applied without denying independently allowable deductions; capped rental-use expenses do not create a loss against wages.
- If it is not a home, at-risk first, then aggregate passive income/losses and the available allowance at the statutory modified AGI actually computed; complete Form 8582 when required.
- Real estate professional status asked, and handed to the other skill if it is claimed.
- Depreciation on line 18 of the draft, rent on line 3, and improvements not deducted as repairs.

## Sources

The original source/read-date record below is preserved. Additional operative reads on 2026-11-30: section 168(b)–(e) at the same GPO URL; section 6651(a)–(c) at the same GPO URL; Publication 527 (2025), repairs, services, basis, direct/table depreciation, not-for-profit reporting and the historical February example; [2025 Schedule E instructions](https://www.irs.gov/instructions/i1040se); [IRS Schedule E current revisions](https://www.irs.gov/forms-pubs/about-schedule-e-form-1040); and the separately marked 2026 draft at the existing URL. Sections 469 and 280A and matching IRS loss-order/exception quotations are reused from the completed rental proof read on 2026-11-27 after checking the same operative rule, period and conditions; the full section 469(i)(3)(E) passage was also read on 2026-11-30. Draft-only filing placement remains provisional.

| Source | URL | Read on |
| --- | --- | --- |
| 26 U.S.C. 168 (govinfo, U.S. Code 2024 edition). Read for (b)(3) straight line for residential rental property and nonresidential real property, (c) the 27.5-year and 39-year recovery periods, (d)(2) and (d)(4)(B) the mid-month convention, and (e)(2) the 80 percent dwelling-unit test. | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVI-sec168.htm | 2026-11-13 |
| 26 U.S.C. 469 (govinfo, U.S. Code 2024 edition). Read for (i) the USD 25,000 allowance, the 50 percent reduction above USD 100,000, and the USD 12,500 and USD 50,000 figures for a married person filing separately who lived apart all year. | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapE-partII-subpartC-sec469.htm | 2026-11-13 |
| 26 U.S.C. 6651 (govinfo, U.S. Code 2024 edition). Read for (a)(1) 5 percent a month capped at 25 percent and (a)(2) 0.5 percent a month capped at 25 percent. | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleF-chap68-subchapA-partI-sec6651.htm | 2026-11-13 |
| Publication 527 (2025), Residential Rental Property. Read for chapter 2 (straight line, mid-month, Table 2-2d February year-1 rate 3.182 percent on a USD 160,000 building), chapter 3 (Schedule E line 18 and Form 8582), and chapter 5 (14 days or 10 percent, the fewer-than-15-day rule, and Worksheet 5-1). | https://www.irs.gov/publications/p527 | 2026-11-13 |
| Publication 925 (2025). Read for the sentence that the special allowance is gone when modified AGI is USD 150,000 or more (USD 75,000 if married filing separately). | https://www.irs.gov/pub/irs-pdf/p925.pdf | 2026-11-13 |
| Instructions for Schedule E (Form 1040) (2026), early-release draft, catalog number 24332T, marked draft, not for filing. Read for line 3 (rents), line 14 (repairs versus improvements), line 18 (depreciation), line 19 (other expenses), the land-and-building split, and the order of at-risk, passive, and Form 461 limits. | https://www.irs.gov/pub/irs-dft/i1040se--dft.pdf | 2026-11-13 |

Not yet confirmed: final 2026 filing placement and attachment decisions. The IRS current-revision links actually read on 2026-11-30 led to 2025 Schedule E and 2025 instructions; the separate 2026 draft remains marked not for filing. Do not file from draft-only line mappings or use the 2025 worksheet's year-specific amounts as 2026 amounts. The draft alone does not prove that a final document is absent elsewhere. The original omission of 2026 rental mileage and net investment income tax computations is retained as a scope hold, not an assertion that official rates or thresholds do not exist. Their amounts, eligibility and resulting tax are not determined here. The complete statutory section 469(i)(3)(E) MAGI adjustments are now set out above; actual unverified component amounts, final 2026 attachment decisions and the held special outcomes cannot be used for filing. Check this point with one of our partner accountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-schedule-e-rental-income` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-schedule-e-rental-income. If neither is available, confirm every figure against the official source pages cited above before relying on it.
