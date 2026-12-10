---
name: on-individual-return
description: 'Ontario personal income tax on Form ON428 for an individual resident in Ontario on 31 December, for tax year 2026, with the full 2025 figures kept for 2025 returns still being filed or amended. Covers the five Ontario brackets, the basic personal amount and the main non-refundable credits at 5.05%, the Ontario surtax, the Ontario tax reduction, the LIFT credit for low earners, the dividend tax credit, and the Ontario Health Premium chart step by step. Applies to employees, the self-employed and retirees. Trigger on "Ontario tax", "ON428", "Ontario income tax", "Ontario surtax", "Ontario Health Premium", "OHP", "Ontario tax reduction", "LIFT credit", "Ontario basic personal amount", "Ontario tax brackets 2026". Out of scope: Ontario refundable credits and the Trillium Benefit (on-tax-credits), Employer Health Tax (on-eht), the federal T1 (ca-fed-t1-return), CPP and EI (ca-fed-cpp-ei), residency (ca-tax-residency), corporations and trusts.'
version: 2.3
jurisdiction: CA
tax_year: 2026
last_updated: 2026-12-10
depends_on:
  - income-tax-workflow-base
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
type: computation
---

# Ontario personal income tax (Form ON428), 2026 and 2025

## Who this applies to

- An individual who is resident in Ontario on the last day of the tax year (31 December, or the date of death, or the date they left Canada). Ontario taxes their taxable income from line 26000 of the federal return. Use the province of residence determined under ca-tax-residency; departure and deceased returns require the applicable final-return rules.
- A non-resident of Canada for the year completes ON428 if they earned employment income only in Ontario, or business income from a permanent establishment only in Ontario (CRA, Ontario tax information 2025, "Who should complete Form ON428").
- The tax is on the same T1 return as the federal tax, and CRA administers it. On the 2025 form, line 90 goes on line 42800 of the return.
- It covers employees, the self-employed and retirees alike. The income type also affects credit eligibility (in particular LIFT requires employment income): business income comes from ca-fed-t2125, CPP and EI amounts from ca-fed-cpp-ei.
- Not covered here:
  - Someone resident in another province on 31 December. Use that province's skill. The province on 31 December decides, even if the person lived in Ontario for most of the year.
  - Corporations and trusts. Their rates, and the historical trust Health Premium exclusion, are outside this individual calculation; do not use it for an entity.
  - Ontario refundable credits on ON479, the Ontario Trillium Benefit (OEPTC, OSTC, NOEC) and the CARE credit. See on-tax-credits.
  - Employer Health Tax. See on-eht.
- Status Indians: the historical off-reserve income and $20,000 premium assertion has not been independently established here. On-reserve exemptions, mixed income and premium treatment are a non-usable hold. Check this point with one of our partner accountants.

## Rates, bands and thresholds

Ontario tax on taxable income (ON428 Part A). Each rate applies only to the slice inside the band. The 2025 return forms establish the line references below. The 2026 figures are supported separately by the CRA 2026 rate/TD1/payroll publications and Ontario’s 2026 Fall Statement; TD1 is a withholding form, not the final return. Confirm the final 2026 form and any later amendments before filing. Specialist holds below are not filing instructions.

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| Band 1: taxable income up to $53,891 | 5.05% | 2026 | https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html |
| Band 2: $53,891.01 to $107,785 | 9.15% | 2026 | https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html |
| Band 3: $107,785.01 to $150,000 | 11.16% | 2026 | https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html |
| Band 4: $150,000.01 to $220,000 | 12.16% | 2026 | https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html |
| Band 5: over $220,000 | 13.16% | 2026 | https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html |
| Band 1: taxable income up to $52,886 | 5.05% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Band 2: $52,886.01 to $105,775 (tax on lower bands $2,670.74) | 9.15% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Band 3: $105,775.01 to $150,000 (tax on lower bands $7,510.09) | 11.16% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Band 4: $150,000.01 to $220,000 (tax on lower bands $12,445.60) | 12.16% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Band 5: over $220,000 (tax on lower bands $20,957.60) | 13.16% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Indexation rate for Ontario amounts | 1.9% (2026), 2.8% (2025) | 2026, 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pub/t4127-jan/t4127-01-26e.pdf |
| Non-refundable credit rate for ordinary Part B base amounts (donations calculated separately) | 5.05% | 2026, 2025 | https://budget.ontario.ca/2026/fallstatement/provisions.html |
| Basic personal amount | $12,989 | 2026 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/td1on/td1on-26e.pdf |
| Basic personal amount | $12,747 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Spouse or common-law partner amount, and eligible dependant amount | base $12,132 less the other person's net income, maximum $11,029 | 2026 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/td1on-ws/td1on-ws-26e.pdf |
| Spouse or common-law partner amount, and eligible dependant amount | base $11,905 less the other person's net income, maximum $10,823 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Age amount (65 or older on 31 December) | maximum $6,342, reduced by 15% of net income over $47,210, nil from $89,490 | 2026 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/td1on-ws/td1on-ws-26e.pdf |
| Age amount (born in 1960 or earlier) | maximum $6,223, reduced by 15% of net income over $46,330, nil from $87,817 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-d/5006-d-25e.pdf |
| Pension income amount | maximum $1,796 | 2026 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/td1on/td1on-26e.pdf |
| Pension income amount | maximum $1,762 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Disability amount for self | $10,494 | 2026 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/td1on/td1on-26e.pdf |
| Disability amount for self | $10,298 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Ontario caregiver amount, per eligible infirm adult dependant | base $27,066 less net income, maximum $6,122, then subtract the eligible-dependant amount claimed for that person | 2026 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/td1on-ws/td1on-ws-26e.pdf |
| Ontario caregiver amount, per eligible infirm adult dependant | base $26,562 less net income, maximum $6,008, then subtract the eligible-dependant amount claimed for that person | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-d/5006-d-25e.pdf |
| Medical expenses: part not claimable | lesser of 3% of net income and $2,885 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Donations and gifts credit, for eligible amounts claimable on federal Schedule 9 | 5.05% on the first $200, 11.16% on the rest | 2026, 2025 | https://budget.ontario.ca/2026/fallstatement/provisions.html |
| Dividend tax credit (share of the taxable amount of dividends) | eligible 10%, other than eligible 2.9863% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-d/5006-d-25e.pdf |
| Dividend tax credit (share of the taxable amount of ordinary Canadian dividends, as established on the federal return) | eligible 10%, other than eligible 2.9863% | 2026 | https://www.ontario.ca/page/ontario-dividend-tax-credit |
| Ontario surtax | 20% of basic Ontario tax over $5,818, plus 36% of basic Ontario tax over $7,446 | 2026 | https://www.canada.ca/content/dam/cra-arc/formspubs/pub/t4127-jan/t4127-01-26e.pdf |
| Ontario surtax | 20% of basic Ontario tax over $5,710, plus 36% of basic Ontario tax over $7,307 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Ontario tax reduction | basic $300, plus $554 per qualifying dependent child aged 18 or under and qualifying impaired dependant; twice that total minus tax, not below zero, with the remaining tax also floored at zero | 2026 | https://www.canada.ca/content/dam/cra-arc/formspubs/pub/t4127-jan/t4127-01-26e.pdf |
| Ontario tax reduction | basic $294, plus $544 for each dependent child born in 2007 or later and each dependant with an impairment | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| LIFT credit (eligibility and adjusted-income conditions below) | lesser of $875 and 5.05% of employment income, less 5% of the greater of adjusted net income over $32,500 and adjusted family net income over $65,000 | 2026, 2025 | https://budget.ontario.ca/2026/fallstatement/provisions.html |
| LIFT credit: computed zero-credit bounds at the maximum starting credit | individual adjusted net income $50,000 = $32,500 + $875 / 5%, family $82,500 = $65,000 + $875 / 5%; can reach zero earlier | 2026, 2025 | https://budget.ontario.ca/2026/fallstatement/provisions.html |
| Community food program donation credit for farmers | 25% of qualifying donations | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| Ontario Health Premium | chart below, corroborated for each year | 2026, 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pub/t4127-jan/t4127-01-26e.pdf |

Use the printed amounts for the actual year, rather than indexing already-rounded amounts yourself. T4127 Tables 8.2 and 8.23 report Ontario index rates of 1.9% and 2.8%; they do not make every threshold an indexed threshold. The statutory indexing list has not been read successfully in this proof.

Tax on the lower bands for 2026, computed from the CRA brackets the way ON428 line 7 shows it: $2,721.50 at $53,891, $7,652.80 at $107,785, $12,363.99 at $150,000, $20,875.99 at $220,000. These are derived cent-rounded amounts, not amounts read from a final 2026 ON428; check that edition before filing.

### Ontario Health Premium chart (ON428, line 89)

For ordinary taxable income from line 26000. The 2025 ON428 prints these steps, and the 2026 T4127 Ontario V2 factors independently reproduce them. Split-income, bankruptcy and non-resident cases require the specialist treatment below.

| Taxable income | Ontario Health Premium | Source URL |
|---|---|---|
| $20,000 or less | $0 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| more than $20,000, not more than $25,000 | 6% of the amount over $20,000 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| more than $25,000, not more than $36,000 | $300 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| more than $36,000, not more than $38,500 | $300 plus 6% of the amount over $36,000 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| more than $38,500, not more than $48,000 | $450 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| more than $48,000, not more than $48,600 | $450 plus 25% of the amount over $48,000 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| more than $48,600, not more than $72,000 | $600 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| more than $72,000, not more than $72,600 | $600 plus 25% of the amount over $72,000 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| more than $72,600, not more than $200,000 | $750 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| more than $200,000, not more than $200,600 | $750 plus 25% of the amount over $200,000 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |
| more than $200,600 | $900 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf |

2026 corroboration: https://www.canada.ca/content/dam/cra-arc/formspubs/pub/t4127-jan/t4127-01-26e.pdf (Ontario V2).

## Credit conditions and limits

These figures are not automatic entitlements. For 2025 use the ON428 instructions and worksheet; for the ordinary 2026 estimate use the confirmed amounts above with the eligibility checks, and confirm the final return edition before filing.

- **Spouse and eligible dependant:** the 2025 claims require the corresponding federal line 30300 or 30400 eligibility, not merely low net income. Support, relationship, household and competing/support-payment claims must be resolved first. The 2026 TD1ON separately specifies support/co-residence for the spouse claim, and the related, supported, co-resident dependant and spouse-status restrictions. Floor a negative amount at zero and cap it at the printed maximum.
- **Caregiver:** the dependant must be an eligible infirm adult relative; the worksheet deducts the eligible-dependant amount claimed for that same person after calculating the income-tested caregiver maximum. Do not claim both full amounts. For 2025, the eligible adult is your or your spouse’s child/grandchild, or a parent, grandparent, sibling, aunt, uncle, niece or nephew resident in Canada at some time in the year; the corresponding federal line 30400 or 30450 conditions also apply. Do not impose that Canadian-residence test on every child merely by analogy.
- **Age, pension and disability:** age is tested at year-end; age amounts cannot be negative. For 2025 pension credit use the eligible federal line 31400 amount capped at $1,762, and Ontario residence is required. The 2026 TD1ON pension amount covers qualifying pension-plan/fund payments, excludes CPP/QPP/OAS/GIS, and caps the amount at $1,796. Disability requires actual DTC eligibility/T2201, not a diagnosis alone; the base disability figure is not the complete under-18 calculation. Transfers require the applicable worksheet, ON(S2) or ON(S11), not an assumed full unused amount.
- **Medical:** use eligible expenses, the same qualifying 12-month period as federally, no double claim or reimbursement, and the correct person's net-income threshold. The 2025 own/spouse/minor-child threshold is the lesser of 3% of your net income and $2,885. Other dependants use their own threshold and a maximum $15,551 each. Ontario exceptions to federal limits include attendant care $17,627 ($35,253 in the year of death), adapted van $8,813 and qualifying moving expenses $3,525. Do not use those 2025 caps in 2026. Ontario's 2026 Fall Statement confirms the 2026 medical threshold $2,940 and other-dependant maximum $15,846; the 2026 special attendant/van/moving limits remain non-usable pending primary confirmation. Check this point with one of our partner accountants.
- **LIFT:** employment income means lines 10100 plus 10400; self-employment alone does not establish it. Adjusted net income is not always line 23600: add UCCB repayments (21300) and RDSP repayments included in 23200; subtract UCCB income (11700) and RDSP income included in 12500; floor at zero. Apply the same adjustments to a spouse and use both the individual and family tests. Each employed spouse can qualify separately. The 2025 instructions require Canadian residence at the beginning and Ontario residence at year-end, exclude Ontario additional minimum tax and bankruptcy, and exclude confinement on December 31, 2024 plus the first 179 days of 2025. A deceased spouse is treated as single for that schedule. The ordinary 2026 illustration assumes full-year residence, no additional minimum tax, bankruptcy or confinement; specialist/changed-year eligibility is not established by the 2025 form. Check this point with one of our partner accountants if any such issue applies. A lower initial employment-based credit can run out before the stated $50,000/$82,500 thresholds.

### Narrow non-usable holds

- **Statutory dividend provisions and 2027:** the earlier 36.3158% / 22.895% / 15.2283% federal-gross-up-share assertions remain unproved statutory history; the denied statute has not been recovered. The ordinary 2026 taxable-dividend rates now have separate current Ministry guidance below. Do not infer the statutory gross-up-share provisions or a 2027 computation from that limited proof. Check this point with one of our partner accountants.
- **Under-18 disability supplement:** the 2025 worksheet, rather than the base amount alone, controls. The 2026 Fall Statement identifies a maximum supplement $6,121 reduced, not below zero, by child/attendant-care claims above $3,585; the actual child's eligibility and complete final-year worksheet remain required. Do not infer the full supplement from age alone. Check this point with one of our partner accountants.
- **Historical entity wording:** a single-member LLC or “equivalent” is not established to be a Canadian sole proprietor by its name. Corporations, partnerships, trusts and disputed entity classification remain outside this individual computation. Check this point with one of our partner accountants.

### Ordinary 2026 dividend credit rates

For an ordinary resident individual with correctly established taxable Canadian-corporation dividends on the federal return, Ontario's Ministry of Finance explicitly lists **10% for eligible dividends** and **2.9863% for other Canadian dividends** for taxation years **2020–2026**. Use the taxable dividend inputs, not the cash amount or an automatic 5.05% ordinary credit. The existing worksheet method distinguishes taxable other-than-eligible dividends from the eligible balance; avoid a second federal gross-up. The Ministry directs the claim through provincial worksheet line 61520 and Form ON428. [Current Ministry guidance](https://www.ontario.ca/page/ontario-dividend-tax-credit).

For the ordinary 2026 estimate, keep this credit separate from base non-refundable credits and apply the existing sequence below: surtax first, dividend credit next, then the tax reduction/LIFT steps, and the Health Premium separately. The new source proves the current published rate table; the final 2026 form's line numbering, specialist distributions/designations, attribution/TOSI/minimum-tax cases and the unread statutory gross-up-share/2027 provisions remain held. This is no generic credit for foreign dividends or every payment labelled a distribution. Federal eligibility/taxable amounts remain controlled by `ca-fed-t1-return`.

## The taxable base

Ontario starts from the finished federal return: complete steps 1 to 5 of the T1 first, then ON428 (CRA, Ontario tax information 2025). The order of ON428 is the method.

1. **Part A, tax on taxable income (line 8).** Take line 26000. Find the band, take the amount over the band floor, multiply by the band rate, round to the cent, add the tax on the lower bands.
2. **Part B, non-refundable credits (line 50).** Add the Ontario amounts that apply: basic personal amount, age, spouse or eligible dependant, caregiver, CPP or QPP contributions (lines 30800 and 31000), EI premiums (lines 31200 and 31217), adoption, pension, disability, interest on student loans, unused tuition and education amounts carried forward (Schedule ON(S11)), amounts transferred from a spouse (Schedule ON(S2)), and medical expenses over the threshold. Multiply the total by 5.05%. Add the donations credit: 5.05% on the first $200 and 11.16% on the rest.
   - Ontario amounts differ from the federal ones. Never copy a federal amount across. The eligibility rules are mostly the same as federal; the amounts are Ontario's (CRA, Ontario tax information 2025).
   - If a federal claim was reduced, for example for a newcomer or an emigrant, reduce the matching Ontario claim the same way.
3. **Basic Ontario tax (lines 53 to 61).** Line 8 minus line 50, not below zero. Add Ontario tax on split income from Form T1206 (line 54). Deduct any Ontario minimum tax carryover (line 60).
4. **Surtax (lines 63 to 68).** Take line 62 minus the tax on split income. If that is more than the first threshold, the surtax is 20% of the excess over the first threshold plus 36% of the excess over the second. Surtax is worked on Ontario tax after the non-refundable credits, but before the dividend tax credit, the tax reduction and LIFT.
5. **Dividend tax credit (line 70).** Deduct it after the surtax. Then add any Ontario additional minimum tax at line 72 to reach line 73. Do not use the ordinary examples for TOSI, minimum-tax carryover or additional minimum tax; use T1206/T691 and the year’s Ontario worksheet with an accountant.
6. **Ontario tax reduction (lines 74 to 80).** Personal amount = basic reduction plus the per-dependant amount for each qualifying dependent child aged 18 or younger at year-end (born in 2008 or later for 2026, in 2007 or later for 2025), and each qualifying dependant with an impairment. Reduction = twice the personal amount minus line 73, not below zero. It is nil if the person was not resident in Canada at the start of the year, not resident in Ontario on 31 December, had Ontario additional tax for minimum tax purposes, or was bankrupt in the year. With a spouse or common-law partner on 31 December, only the one with the higher net income claims the dependant amounts (2025 ON428 lines 75 and 76). The basic reduction is not reserved to that spouse. Subtract line 80 from line 73, then floor the remaining tax at zero. A qualifying child must live with you during the year and be your or your spouse’s child; exclude a child whose spouse claims the spouse amount for them or for whom Children’s Special Allowances are received. The impairment reduction requires the relevant eligible-dependant/caregiver/disability-transfer claim; a qualifying impaired child can attract both child and impairment amounts. Death/bankruptcy/part-year cases need their own form rules.
7. **Provincial foreign tax credit (line 82)** from Form T2036, where federal non-business foreign tax credit is less than the related foreign tax paid; availability is not automatic. Complete T2036, attach it to a paper return, and refer the actual foreign-tax calculation.
8. **LIFT credit (line 85)** from Schedule ON428-A. Start with the lesser of $875 and 5.05% of employment income (lines 10100 and 10400). Reduce it by 5% of the greater of (a) adjusted net income over $32,500 and (b) adjusted family net income over $65,000. Single people use only (a). It reduces Ontario tax but never the Health Premium, and it is non-refundable, so any part not used is lost.
9. **Community food program donation credit for farmers (line 87)**: 25% of qualifying donations also claimed on federal Schedule 9 and Ontario line 58969. The donor must meet the Ontario year-end residence and farmer conditions; the donation must be Ontario-produced eligible agricultural products to an eligible Ontario community food program. Product processing, charity/program eligibility, spouse sharing and bankruptcy require the CRA conditions, not a blanket credit for all food gifts.
10. **Ontario Health Premium (line 89)** from the chart, on taxable income. The historical assertion of a split-income adjustment from 2024 is not established in this proof: that calculation is a non-usable hold. Check this point with one of our partner accountants. No credit, reduction or LIFT reduces the premium. For a 2025 bankruptcy, the CRA instructions test total taxable income from all pre-, in- and post-bankruptcy returns for the calendar year, rather than testing each return separately.
11. **Line 90** = line 88 plus line 89. Enter it on line 42800 of the return.

Rounding: work each ON428 line to the cent. The surtax is worked on basic Ontario tax, not on taxable income. The premium is worked on taxable income, not on tax.

## Deadlines and filing

- Ontario tax is filed on the federal T1 return to CRA, with Form ON428 (and Schedule ON428-A for LIFT). There is no separate Ontario return. The premium is part of the Ontario tax calculated on that return.
- 2025 return: file by April 30, 2026, or by June 15, 2026 if the person or their spouse or common-law partner carried on a qualifying business; businesses whose expenditures were primarily tax-shelter investment costs do not get that extension. Any balance owing was due April 30, 2026 in both cases.
- 2026 return: file by April 30, 2027, or June 15, 2027 for the qualifying business/spouse case, with payment due April 30, 2027. The tax-shelter-cost exception still applies. Death and bankruptcy returns require separate deadline checks.
- Employers deduct Ontario tax and the Health Premium from pay (T4127, Form TD1ON). For self-employed instalments see ca-fed-instalments. For filing channels and the federal return itself see ca-fed-t1-return.

## Penalties and interest

These are federal rules. CRA applies them to the whole balance owing on the T1, Ontario tax included.

- Late filing with a balance owing: 5% of tax unpaid when filing was due, plus 1% of that amount per complete month late, up to 12 months. Do not substitute the balance at the earlier payment date.
- Repeat late filing: 10% of the balance owing, plus 2% for each full month late, up to 20 months, only where a penalty was payable before the failure for a return for one of the three preceding years and CRA sent a demand to file for the current year. Use the statutory unpaid-at-filing-deadline base.
- Interest: compound daily interest on any unpaid amount from the day after the due date, at the applicable prescribed rate. Reassessments and the actual interest amount require the applicable dates and rates; do not infer a rate here.

## Cross-border points

- **Residence on 31 December decides.** For moves between Canadian provinces by a continuing Canadian resident, Ontario year-end residence normally means Ontario provincial tax for the year; residence in another province normally means that province’s tax. Permanent-establishment allocation and Canadian arrival/departure are separate branches. For how residence is decided see ca-tax-residency.
- **Newcomers and emigrants.** A person who arrived in or left Canada during the year may have to reduce some Ontario credits, the same way as the federal claims. A newcomer arriving on January 1, or an emigrant leaving on December 31, may still claim the tax reduction and LIFT if resident in Ontario on December 31 and the other conditions are met (CRA, Ontario tax information 2025). Departure tax: see leaving-canada-departure-tax.
- **Business in more than one province.** Retain Form T2203 as the allocation route. The historical assertions that basic tax, surtax and the basic reduction all scale by the same Ontario factor are not established here. Multi-province permanent establishments require an actual allocation calculation; non-usable hold. Check this point with one of our partner accountants.
- **Non-residents with Ontario income.** The CRA’s 2025 instructions permit ON428 for employment income only in Ontario or a business permanent establishment only in Ontario. Do not infer entitlement to resident-only credits. The premium is described by CRA as payable by an Ontario resident; disputed residence/premium treatment is a non-usable hold. Check this point with one of our partner accountants.
- **Foreign tax.** Foreign non-business income tax not fully credited against federal tax may give a provincial foreign tax credit on Form T2036 (CRA Ontario tax information 2025).

## Worked examples

### Example 1: 2026, single employee on a low income (tax reduction, LIFT and the Health Premium)

Amira is 30, single, with no dependants, and lives in Toronto all of 2026. Her only income is employment income of $34,000. This ordinary illustration assumes no other credits, adjustments, UCCB/RDSP amounts, minimum tax, bankruptcy or confinement; all relevant residence and credit eligibility checks above are met. The 2026 result is an estimate using separately confirmed 2026 figures, not a claim to have read final 2026 ON428 line numbers. Her T4 shows base CPP contributions of $1,509.75 (line 30800) and EI premiums of $554.20 (line 31200). After the enhanced CPP deduction of $305 on line 22215, her net income (line 23600) and taxable income (line 26000) are both $33,695.

- Part A: $33,695 is in band 1. $33,695 x 5.05% = $1,701.60 (line 8).
- Part B: $12,989 + $1,509.75 + $554.20 = $15,052.95. Times 5.05% = $760.17 (line 50).
- Basic Ontario tax: $1,701.60 - $760.17 = $941.43. That is below $5,818, so no surtax. Line 73 is $941.43.
- Tax reduction: 2 x $300 = $600, minus $941.43, is negative, so the reduction is nil.
- LIFT: the lesser of $875 and 5.05% x $34,000 ($1,717.00) is $875. Her adjusted net income of $33,695 is $1,195 over $32,500, and 5% of that is $59.75. LIFT = $875 - $59.75 = $815.25. Ontario tax after LIFT: $941.43 - $815.25 = $126.18.
- Health Premium: taxable income of $33,695 is in the $25,000 to $36,000 step, so $300.
- Ontario tax, line 90 (to line 42800): $126.18 + $300 = $426.18. Most of what she pays is the premium, which LIFT cannot reduce.

```oa-check
name: Ontario 2026, single employee, taxable income 33,695
inputs:
  taxable_income: 33695
  employment_income: 34000
  adjusted_net_income: 33695
  cpp_30800: 1509.75
  ei_31200: 554.20
  bpa: 12989
  reduction_basic: 300
steps:
  - line8: round(taxable_income * 0.0505, 2)
  - line50: round((bpa + cpp_30800 + ei_31200) * 0.0505, 2)
  - line53: max(line8 - line50, 0)
  - surtax: round(max(line53 - 5818, 0) * 0.20, 2) + round(max(line53 - 7446, 0) * 0.36, 2)
  - line73: line53 + surtax
  - reduction: max(2 * reduction_basic - line73, 0)
  - line83: max(line73 - reduction, 0)
  - lift_max: min(875, round(employment_income * 0.0505, 2))
  - lift: max(lift_max - round(max(adjusted_net_income - 32500, 0) * 0.05, 2), 0)
  - line86: max(line83 - lift, 0)
  - ohp: 300
  - ontario_tax: line86 + ohp
expected:
  line8: 1701.60
  line50: 760.17
  line53: 941.43
  reduction: 0
  lift: 815.25
  ontario_tax: 426.18
```

### Example 2: 2025, married high earner with surtax and donations

Daniel lives in Ottawa all of 2025. He is 45 and married, and his spouse had no income in 2025. His taxable income (line 26000) is $180,000, all from employment. He paid base CPP of $3,356.10 (line 30800) and EI of $1,077.48 (line 31200), and gave $1,000 to registered charities. He has no children. This illustration assumes he supports his spouse and meets the spouse-credit conditions, the donations are eligible and claimable on Schedule 9, and there are no other credits, TOSI, minimum-tax amounts, foreign credits or adjustments. His slip amounts are given inputs, not extra deductions from the stated taxable income.

- Part A: $180,000 is in band 4. ($180,000 - $150,000) x 12.16% = $3,648.00, plus $12,445.60 = $16,093.60 (line 8).
- Part B: $12,747 basic, plus the spouse amount ($11,905 - $0 = $11,905, capped at $10,823), plus $3,356.10 and $1,077.48, makes $28,003.58. Times 5.05% = $1,414.18. Donations: $200 x 5.05% = $10.10, plus $800 x 11.16% = $89.28, total $99.38. Line 50 = $1,513.56.
- Basic Ontario tax: $16,093.60 - $1,513.56 = $14,580.04.
- Surtax: ($14,580.04 - $5,710) x 20% = $1,774.01, plus ($14,580.04 - $7,307) x 36% = $2,618.29. Surtax $4,392.30. Line 69 = $18,972.34.
- Tax reduction: 2 x $294 = $588 is far below his tax, so nil. LIFT is nil at his income.
- Health Premium: $180,000 is in the $72,600 to $200,000 step, so $750.
- Ontario tax, line 90: $18,972.34 + $750 = $19,722.34. The surtax adds about 30% to his basic Ontario tax.

```oa-check
name: Ontario 2025, married, taxable income 180,000, donations 1,000
inputs:
  taxable_income: 180000
  bpa: 12747
  spouse_base: 11905
  spouse_net_income: 0
  spouse_max: 10823
  cpp_30800: 3356.10
  ei_31200: 1077.48
  donations: 1000
  reduction_basic: 294
steps:
  - line8: round((taxable_income - 150000) * 0.1216, 2) + 12445.60
  - spouse_amount: min(max(spouse_base - spouse_net_income, 0), spouse_max)
  - line46: round((bpa + spouse_amount + cpp_30800 + ei_31200) * 0.0505, 2)
  - line49: round(min(donations, 200) * 0.0505, 2) + round(max(donations - 200, 0) * 0.1116, 2)
  - line50: line46 + line49
  - line53: max(line8 - line50, 0)
  - surtax: round(max(line53 - 5710, 0) * 0.20, 2) + round(max(line53 - 7307, 0) * 0.36, 2)
  - line69: line53 + surtax
  - reduction: max(2 * reduction_basic - line69, 0)
  - ohp: 750
  - ontario_tax: line69 - reduction + ohp
expected:
  line8: 16093.60
  line50: 1513.56
  line53: 14580.04
  surtax: 4392.30
  line69: 18972.34
  ontario_tax: 19722.34
```

## Historical 2025 examples retained and corrected

The earlier Guide's five tests retain their original inputs below. They are isolated provincial illustrations; missing employment, CPP/EI, support and other-credit facts must not be invented. The subtotals use only the 2025 basic personal amount unless stated; they are not a completed return for a sole proprietor with unprovided CPP facts. Use the method above for the actual return.

| Original 2025 case inputs | Corrected calculation and usable limit |
|---|---|
| Low income: taxable income $18,000; net income $18,000; single, no dependants | Gross tax $909.00; BPA credit $643.72; basic tax $265.28; no surtax or premium. If the tax-reduction eligibility conditions are met, line 80 is $322.72 and the remaining tax is floored at zero: Ontario tax $0. Without established reduction eligibility, hold the final outcome. |
| Mid-range: taxable income $75,000; net income $75,000; single | Gross tax $4,694.17; BPA credit $643.72; basic tax $4,050.45; no surtax; premium $750. BPA-only subtotal $4,800.45, before any additional substantiated credits. |
| High income: taxable income $200,000; net income $200,000; single | Gross tax $18,525.60; BPA credit $643.72; basic tax $17,881.88; surtax $2,434.38 plus $3,806.96 = $6,241.34; premium $750. BPA-only subtotal $24,873.22, before any additional substantiated credits. |
| Below BPA: taxable income $8,000; net income $8,000; single | Gross tax $404.00; BPA credit $643.72; basic tax floored at $0, surtax $0, premium $0; Ontario tax $0 in this isolated ordinary case. |
| Maximum premium: taxable income $250,000 | Premium $900. This original case establishes only the premium, not total Ontario tax. |

The obsolete 2025 BPA $11,865, spouse/age amounts, surtax $5,315/$6,802 and inaccurate cumulative bracket amounts in the old examples must not be used. The historical Trillium/CARE/occupancy-cost topics remain routed to on-tax-credits for their own tax and benefit years; the former estimated maxima were not established 2025 entitlements.

## Working papers and original handoffs

Keep the confirmed residence/year, completed T1 inputs, gross Ontario tax, separate base credits and donation credit, basic tax, minimum-tax/TOSI flags, surtax, dividend credit, reduction, T2036, LIFT, farmer credit and premium as separate lines. Reconcile the final ON428 amount to T1 line 42800; retain the worksheets, slips, receipts and eligibility support. Bank transactions alone do not establish the federal taxable income or the credit claims; use ca-fed-t2125 for business classification. Do not default an unknown year to 2025. For the historical Trillium handoff also retain property tax/rent, municipality/Northern Ontario, home energy costs, family and child-care facts; on-tax-credits controls that calculation. This Guide produces working papers; it does not authorize filing or signing a return. Obtain professional review of the actual filing.

## Ask the client first

1. Which province did you live in on 31 December (or on the date you left Canada)? Were you resident in Canada on 1 January?
2. Your federal figures once the T1 is done: taxable income (line 26000), net income (line 23600), employment income (lines 10100 and 10400), CPP and EI amounts (lines 30800, 31000, 31200, 31217), dividends (lines 12000 and 12010), and any split income on Form T1206.
3. Did you have a spouse or common-law partner on 31 December, and what was their net income? This decides the spouse amount, the LIFT family test and who claims the tax reduction for dependants.
4. How many children born in 2008 or later (2007 or later for a 2025 return), or dependants with an impairment, did you support, and what is each one's net income?
5. Your age on 31 December, pension income, disability tax credit certificate, medical expenses, donations, and unused tuition carried forward.
6. Any business with a place of business outside Ontario, foreign tax paid, bankruptcy in the year, or minimum tax (Form T691)? Each changes the method; refer these to an accountant.

## Sources

The following table preserves the original November 8 source-reference/read-date entries as historical provenance. The actual November 30 reads and remaining holds are distinguished below.

| Source | URL | Read on |
|---|---|---|
| CRA, Form ON428 Ontario Tax 2025 (5006-C), read for Parts A, B and C and the line 89 chart | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-c/5006-c-25e.pdf | 2026-11-08 |
| CRA, Worksheet ON428 2025 (5006-D), read for the age amount, caregiver amount and dividend tax credit lines | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-d/5006-d-25e.pdf | 2026-11-08 |
| CRA, Schedule ON428-A, LIFT credit 2025 (5006-A), read for Parts A and B | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-a/5006-a-25e.pdf | 2026-11-08 |
| CRA, Ontario tax information 2025 (5006-PC), read for who completes ON428, newcomers and emigrants, tax reduction, line 89 | https://www.canada.ca/en/revenue-agency/services/forms-publications/tax-packages-years/general-income-tax-benefit-package/ontario/5006-pc.html | 2026-11-08 |
| CRA, Tax rates and brackets, current year (2026), read for the Ontario rate table | https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html | 2026-11-08 |
| CRA, Tax rates and brackets, last year (2025), read for the Ontario rate table | https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/last-year.html | 2026-11-08 |
| CRA, T4127 Payroll Deductions Formulas, 122nd edition, effective January 1, 2026, read for the Ontario factors V1, V2, S and Tables 8.2 and 8.23 | https://www.canada.ca/content/dam/cra-arc/formspubs/pub/t4127-jan/t4127-01-26e.pdf | 2026-11-08 |
| CRA, Form TD1ON 2026, Ontario Personal Tax Credits Return, read for lines 1 to 6 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/td1on/td1on-26e.pdf | 2026-11-08 |
| CRA, Worksheet TD1ON-WS 2026, read for the age, spouse, eligible dependant and caregiver parts | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/td1on-ws/td1on-ws-26e.pdf | 2026-11-08 |
| CRA, Due dates and payment dates, personal income tax, read for the filing and payment due dates | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/important-dates-individuals.html | 2026-11-08 |
| CRA, Interest and penalties on late taxes, read for the late-filing penalty and interest | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/interest-penalties/late-filing-penalty.html | 2026-11-08 |
| CRA, CPP contribution rates, maximums and exemptions, read for the 2025 row (example 2 input) | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll/payroll-deductions-contributions/canada-pension-plan-cpp/cpp-contribution-rates-maximums-exemptions.html | 2026-11-08 |
| CRA, EI premium rates and maximums, read for the 2025 row (example 2 input) | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll/payroll-deductions-contributions/employment-insurance-ei/ei-premium-rates-maximums.html | 2026-11-08 |
| Ontario, Taxation Act, 2007, S.O. 2007, c. 11, Sch. A consolidation from July 1, 2026, read for ss. 3, 4, 6, 9, 16, 19.1, 20, 21, 21.1, 23 and 24 | https://www.ontario.ca/laws/statute/07t11 | 2026-11-08 |
| Ontario, Low-income Individuals and Families Tax (LIFT) Credit, read for eligibility and the 2022 onward calculation | https://www.ontario.ca/page/low-income-individuals-and-families-tax-credit | 2026-11-08 |
| Ontario, Ontario Tax Reduction, read for eligibility and the spouse rule | https://www.ontario.ca/page/ontario-tax-reduction | 2026-11-08 |
| Ontario, Health premium, read for who pays and Status card holders | https://www.ontario.ca/page/health-premium | 2026-11-08 |

Proof update, November 30, 2026: the CRA 2025 ON428, worksheet, LIFT schedule and Ontario instructions, CRA 2026 rate table/TD1ON/TD1ON-WS and the relevant T4127 factors/tables were actually read. Ontario's 2026 Fall Statement was read for the matching personal-credit and LIFT provisions: https://budget.ontario.ca/2026/fallstatement/provisions.html . The earlier source table's November 8 dates are historical provenance, not claims of a successful fresh law read. The linked Ontario statute returned 403 Forbidden and was not retried; its dependent unproved statutory indexing, 2026 dividend, 2024 split-income, trust/entity and multi-province assertions are held above. Final 2026 return lines and specialist outcomes remain subject to the stated limits; filing channels stay with ca-fed-t1-return.

Not yet confirmed: final 2026 ON428 lines; the held statutory gross-up-share/2027 dividend provisions, 2024 split-income premium adjustment, statutory allocation/exemption issues and 2026 special medical limits described above. These holds must not be used as filing outcomes. Check this point with one of our partner accountants.

Additional proof, 10 December 2026: the distinct Ministry of Finance dividend-credit guidance https://www.ontario.ca/page/ontario-dividend-tax-credit was actually read in the normal browser after its original tool-only error. Published 27 March 2022, updated 27 April 2026; its rate table expressly includes 2026. This does not recover or certify the previously denied Taxation Act or its statutory gross-up-share provisions.
