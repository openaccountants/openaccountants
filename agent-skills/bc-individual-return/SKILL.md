---
name: bc-individual-return
description: "British Columbia provincial personal income tax for an individual resident in BC on 31 December, computed on Form BC428 with the federal T1 return. Written for tax year 2026, with a dated section of full 2025 figures for returns being filed now. Covers the seven BC brackets and rates (lowest rate back to 5.6% for 2026), the basic personal amount and main non-refundable credits, the BC tax reduction for low incomes, dividend, political contribution and minimum tax lines, the BC479 refundable credits and the end of the climate action tax credit. Trigger on \"BC tax\", \"BC428\", \"British Columbia income tax\", \"BC tax brackets\", \"BC basic personal amount\", \"BC tax reduction\", \"BC renter's tax credit\". Out of scope: the federal return (ca-fed-t1-return), business income (ca-fed-t2125), CPP and EI (ca-fed-cpp-ei), instalments (ca-fed-instalments), residence (ca-tax-residency), BC PST (bc-pst), Employer Health Tax (bc-eht)."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/bc-individual-return"
  jurisdiction: "CA"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# British Columbia individual income tax (Form BC428), 2026 and 2025

## Who this applies to

This skill computes British Columbia (BC) tax for an individual who was resident in BC on 31 December of the tax year. CRA's BC tax information tells you to complete Form BC428 if "You were a resident of British Columbia at the end of the year." For an ordinary individual resident in Canada throughout the year with no multi-province business allocation, year-end province normally decides the provincial package. Departure, death and non-resident cases have separate rules. A person who moved into BC during 2026 and lived there on 31 December 2026 pays BC tax on the whole year's taxable income; a person who left BC for another province before 31 December uses the form of the province they lived in on that date.

BC tax is collected by the Canada Revenue Agency (CRA) on the federal T1 return. Form BC428 is filed with the T1 and its result goes on line 42800 of the return. The law is the Income Tax Act of British Columbia, RSBC 1996, chapter 215 (the BC Act), Part 1, Division 2, read with the federal Income Tax Act. BC uses federal taxable income (line 26000) and federal net income (line 23600) as its starting points.

Year covered: **2026** is the main year (calendar 2026, return filed in 2027). CRA has not yet published the 2026 Form BC428, so the 2026 amounts below come from BC's own pages, CRA's 2026 rate page and the BC Act, laid out on the 2025 form's lines. A dated section gives the **2025** figures exactly as printed on the 2025 Form BC428.

Who is out, and where to go:

- Resident in another province at year end: use that province’s package, with T2203 where business income is allocated across provinces. Do not deny BC-source relief merely because the individual is not a BC year-end resident. A non-resident of Canada with employment income only in BC or a business permanent establishment only in BC may need BC428; verify the actual annual non-resident package.
- A BC resident with business income allocated to a permanent establishment outside BC: CRA says to use Form T2203 instead of BC428 (see Cross-border points).
- Trusts, estates and corporations: out of scope. The BC Act has special trust rules, with qualified disability trust and graduated rate estate exceptions (BC Act s. 4.1(3)–(4)); corporations are not covered here.
- Income that may be exempt under section 87 of the Indian Act: refer to a specialist. This skill does not apply the exemption.
- The federal return, federal credits, CPP and EI, instalments and self-employment income are in their own skills: `ca-fed-t1-return`, `ca-fed-cpp-ei`, `ca-fed-instalments`, `ca-fed-t2125`. Residence questions go to `ca-tax-residency`.

## Rates, bands and thresholds

### What changed for 2026

- The lowest BC rate went from 5.06% (2025) to **5.6%** (2026). The BC Act, s. 4.1(1)(a), now reads "5.6% of the taxable income". Ordinary basic credit bases use the lowest rate (the "appropriate percentage", BC Act s. 4), 5.6% rather than 5.06%; donations, dividends, political and other special credits have their own formulas.
- Brackets and credit amounts were indexed by BC CPI of 2.2% for 2026. BC's Budget 2026 paused indexation of brackets and basic credits for 2027 to 2030 (BC Act s. 4.52(4.25)); the renter's tax credit amounts are the only ones still indexed in those years.
- The BC tax reduction rose from $562 (2025) to **$690** for 2026 to 2030 (BC Act s. 4.301).
- BC additional minimum tax uses 40% of the relevant federal amount under section 120.2(3) for 2026; the 2025 form used 34.9%.
- The climate action tax credit has ended. Its April 2025 payment was the last.

### 2026 brackets and rates

Rates apply on a cumulative basis to taxable income (T1 line 26000). The 2026 annual form and its printed bracket-base amounts are not established here. Current Act section 4.1(2) says prior-band maxima are rounded to whole dollars, whereas the dated 2025 BC428 prints cents. The operative temporal application and reconciliation of those methods are not settled by this read of the current consolidation. Do not treat extrapolated cent-based bracket totals or affected higher-band examples as a final filing calculation. Check this point with one of our partner accountants.

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| Taxable income $0 to $50,363 | 5.6% | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/tax-rates |
| $50,363.01 to $100,728 | 7.7% | 2026 | https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html |
| $100,728.01 to $115,648 | 10.5% | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/tax-rates |
| $115,648.01 to $140,430 | 12.29% | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/tax-rates |
| $140,430.01 to $190,405 | 14.7% | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/tax-rates |
| $190,405.01 to $265,545 | 16.8% | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/tax-rates |
| Over $265,545 | 20.5% | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/tax-rates |
| Credit rate for non-refundable credits (lowest rate) | 5.6% | 2026 | https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/96215_01 |
| Brackets and basic credits indexed | 2.2% (BC CPI) | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/tax-rates |
| Indexation of brackets and basic credits | paused | 2027 to 2030 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |

### 2026 basic non-refundable credits (base amounts; credit = base amount x 5.6%)

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| Basic personal amount (BC428 line 16) | $13,216 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Spouse or common-law partner amount | $11,317, reduced by the partner's net income above $1,132 (TD1BC payroll income limit $12,449) | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic; https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/td1bc/td1bc-26e.pdf |
| Eligible dependant amount | $11,317, reduced by the dependant's net income above $1,132 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| BC caregiver amount | $5,784, reduced when the dependant's income exceeds $19,572 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Age amount (65 or older at year end) | $5,927, reduced by 15% of net income above $44,119 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Pension income amount | up to $1,000 (not indexed) | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Adoption expenses | actual, up to $19,972 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Volunteer firefighters and search and rescue volunteers | $6,000 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Disability amount | $9,913 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Disability supplement for a child under 18 | $5,783, reduced by care expenses above $3,358 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Medical expenses | actual, less the lesser of 3% of net income and $2,748 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| CPP base contributions | up to $3,519.45 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| EI premiums | up to $1,123.07 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Tuition, student loan interest | actual (BC education credit ended in 2019; old unused amounts carry forward) | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Charitable gifts | 5.6% on first $200; 20.5% on the part above $200 that matches taxable income above $265,545; 16.8% on the rest | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic; https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/96215_01; https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html |

### 2026 BC tax reduction and other credits

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| BC tax reduction, basic amount | $690 | 2026 to 2030 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| BC tax reduction, net income threshold where it starts to fall | $25,570 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| BC tax reduction, rate of reduction | 3.56% of net income above the threshold | 2026 | https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/96215_01 |
| BC tax reduction, net income where it reaches zero | $44,952 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Dividend tax credit, eligible dividends | 12% of the taxable (grossed-up) amount | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Dividend tax credit, other than eligible dividends | Published rounded taxable-amount rate 1.96%; section 4.69(a) uses 15% of the federal gross-up amount | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| BC minimum tax | 40% of the relevant federal additional/minimum-tax amount under section 120.2(3), not 40% of total federal tax | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/tax-rates |
| BC minimum tax credit | 40% of the federal minimum tax credit | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Political contribution credit | 75% of first $100; $75 + 50% of $100 to $550; $300 + 33 1/3% above $550; maximum $500 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/political-contribution; https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/96215_01 |
| Renter's tax credit (refundable, BC479) | up to $400; reduced by 2% of adjusted income above $66,189; zero at $86,189 | 2026 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/renters-tax-credit |
| Home renovation credit for seniors and persons with disabilities (refundable, BC479) | Ordinary 10% / $10,000 expense base / $1,000 maximum established in the dated 2025 instructions; final 2026 claim requires the year’s operative conditions and form, held below | 2026 planning | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/seniors-renovation |

### 2025 figures (for 2025 returns), as printed on Form BC428 2025

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| Taxable income $0 to $49,279 | 5.06% | 2025 | https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/last-year.html |
| $49,279.01 to $98,560 (tax on first $49,279: $2,493.52) | 7.7% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf; https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/last-year.html |
| $98,560.01 to $113,158 (tax on first $98,560: $6,288.15) | 10.5% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf; https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/last-year.html |
| $113,158.01 to $137,407 (tax on first $113,158: $7,820.94) | 12.29% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf; https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/last-year.html |
| $137,407.01 to $186,306 (tax on first $137,407: $10,801.15) | 14.7% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf; https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/last-year.html |
| $186,306.01 to $259,829 (tax on first $186,306: $17,989.30) | 16.8% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf; https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/last-year.html |
| Over $259,829 (tax on first $259,829: $30,341.16) | 20.5% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| Credit rate (line 55) | 5.06% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| Basic personal amount (line 16) | $12,932 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| Spouse or eligible dependant: base amount (lines 18, 21) and maximum | base $12,181 less the person's net income; maximum $11,073 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| Age amount (born 1960 or earlier) | maximum $5,799, reduced when income exceeds $43,169 | 2025 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| BC caregiver amount | $5,659, reduced when the dependant's income exceeds $19,151 | 2025 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Disability amount (line 38) | $9,699 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| Disability supplement for a child under 18 | $5,659, reduced by care expenses above $3,285 | 2025 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Pension income amount (line 36) | maximum $1,000 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| Adoption expenses | actual, up to $19,580 | 2025 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Volunteer firefighters and search and rescue volunteers | $3,000 | 2025 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Medical expenses threshold (line 50) | lesser of 3% of net income and $2,689 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| CPP base contributions / EI premiums | up to $3,356.10 / up to $1,077.48 | 2025 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| Charitable gifts | 5.06% on first $200; 20.5% on the part above $200 that matches taxable income above $259,829; 16.8% on the rest | 2025 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic; https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/96215_01; https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/last-year.html |
| Farmers' food donation credit (line 59) | 25% of qualifying gifts also claimed on line 57 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| BC tax reduction: basic reduction (line 73) | $562 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| BC tax reduction: base amount (line 75), where it starts to fall | $25,020 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| BC tax reduction: rate (line 77) | 3.56% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| BC tax reduction: zero at net income of | $40,807 | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| BC minimum tax carryover and additional tax (lines 66, 69) | 34.9% | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| Dividend tax credit, eligible / other than eligible | 12% / 1.96% of the taxable amount | 2025 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic |
| ESOP and EVCC credits (line 88) | maximum $2,000 combined | 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf |
| Renter's tax credit | up to $400; reduced by 2% of adjusted income above $64,764; zero at $84,764 | 2025 | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/renters-tax-credit |

### The climate action tax credit (ended)

The BC climate action tax credit "has ended", and the April 2025 payment was the final one. It was a quarterly payment paid with the GST/HST credit. For the last benefit year (July 2024 to June 2025, based on 2023 income) the maximums were $504 for the individual, $252 for a spouse or common-law partner (or the first child of a single parent) and $126 for each other child, reduced by 2% of adjusted family net income above $41,071 (individuals) or $57,288 (families). These earlier stated historical maxima and thresholds are retained as the old period’s figures, but their prescribed amounts, exact eligibility, shared-custody and late-claim entitlement were not established by the current Act/page read. They are not a usable historical benefit calculation or promise of an arrears payment. Check this point with one of our partner accountants. Do not compute it for 2025 or 2026. Source: https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/climate-action

## The base

BC tax is a tax on the federal taxable income from T1 line 26000. The ordinary starting taxable income is federal; the provincial form still applies its own tax additions, credit restrictions and allocation. Federal income, deductions, the capital gains inclusion and losses follow federal rules (see `ca-fed-t1-return` and `ca-capital-gains`).

The following line map is **the actual 2025 BC428**, retained for historical returns and as a planning bridge. It does not establish final 2026 line numbers. Resolve the bracket-rounding hold before using a higher-band final amount. The order is:

1. **Part A, lines 1 to 15.** Pick the column for the taxable income, subtract the column's threshold, multiply by the rate and add the tax on lower brackets. The result is BC tax on taxable income (line 61).
2. **Part B, lines 16 to 60.** Add the credit base amounts (basic personal, age, spouse or eligible dependant, caregiver, CPP and EI, volunteer amounts, adoption, pension, disability, student loan interest, tuition, transfers, medical) to line 54. Multiply by the 2025 credit rate on line 55 (5.06%). The ordinary 2026 rate is 5.6%, with final 2026 mapping held. Add donations (line 57) and the farmers' food donation credit (line 59). The total is BC non-refundable credits (line 60, line 61500).
3. **Part C, lines 61 to 91.** Add BC tax on split income from Form T1206 (line 62). Subtract non-refundable credits, the BC dividend tax credit (line 65) and the minimum tax carryover (line 66); the result cannot go below zero (line 68). Add BC additional tax for minimum tax (line 69). Subtract the provincial foreign tax credit from Form T2036 (line 71). Then subtract the BC tax reduction (line 79), the logging tax credit (line 81), the political contribution credit (line 84, maximum $500), ESOP and EVCC credits (line 88, maximum $2,000) and the mining flow-through share credit (line 90). Line 91 goes on line 42800 of the return.

**The BC tax reduction.** BC Act s. 4.301 gives the formula A minus B, where A is $690 (for 2026) and B is 3.56% of net income above the indexed threshold ($19,400 in the Act, indexed to $25,570 for 2026). On the 2025 form it is line 73 ($562) minus 3.56% of net income (line 23600) above $25,020 (lines 74 to 78), not below zero. If net income is $40,807 or more for 2025 ($44,952 or more for 2026), the reduction is zero. It uses the individual's own net income only; the formula has no add-on for a spouse or dependants. It is non-refundable: it reduces BC tax to zero but does not create a refund.

**Credit conditions come before amounts.** The spouse/eligible-dependant claims require the corresponding federal support/status/household conditions and no duplicate claim. Caregiver relief requires an eligible adult dependant with impairment; reduce the maximum dollar for dollar above the stated dependant-income threshold. Age credit uses the statutory modified income, including its debt-forgiveness gain exclusion. Pension, adoption, disability and volunteer claims require their incorporated federal eligibility and applicable BC-residence conditions; claiming the volunteer-services income exemption under federal section 81(4) bars the BC volunteer credit. Disability supplements reduce for the relevant care/supervision deductions, not every expense. Medical expenses use the same federal eligible amounts and claim period, with separate other-dependant thresholds. Current tuition transfers require designation, use by the student first and the applicable cap; prior carryovers cannot be transferred. CPP credit bases exclude additional CPP already deducted. Do not assume that a maximum applies because a numeric row lists it.

**Dividends.** The 12% eligible and published 1.96% other-than-eligible rates concern taxable Canadian dividends, not foreign or every corporate distribution. Section 4.69 actually credits 43 11/19% of the eligible federal gross-up and 15% of the other gross-up for the qualifying year-end resident. Use the actual slip and the operative worksheet; do not double-gross-up taxable boxes or silently treat rounded 1.96% as the exact statutory fraction.

**Credits use net income, the brackets use taxable income.** The tax reduction, the age amount, the medical expense threshold and the spouse and dependant amounts are tested against net income (line 23600 of the person concerned). The brackets apply to taxable income (line 26000).

**Refundable BC credits are on Form BC479**, not BC428: the renter's tax credit, the home renovation credit for seniors and persons with disabilities, and others (training, clean buildings, sales tax, venture capital, mining exploration). The actual 2025 BC479 total on line 45 goes separately to T1 line 47900; eligible excess can be refunded. Do not deduct the same refundable amount again on BC428.

- Renter's tax credit: the individual rented and lived in an eligible rental unit in BC for at least six one-month periods, paid rent, and on 31 December was a BC resident aged 19 or older, a parent, or living with a spouse or common-law partner. Only one person of a cohabiting couple claims. Rent to a non-arm's length landlord, rent-to-own payments, and campsite, moorage or pad rent do not count. The credit depends on adjusted family income, not on the rent paid; use the section 8.3 adjustments, not raw salary. Rent paid on the tenant’s behalf can qualify, but exclude untaxed employer-provided accommodation and prescribed exclusions. Death before year end, specified foreign-government exempt status and year-end prison confinement exceeding six months exclude the claimant. Bankruptcy and part-year rules require their actual return route. The 2026 threshold follows the statutory indexation of the 2025 threshold, not indexation of the $400 credit. A claimed interaction with home-office expenses remains unverified: do not deny or grant a combined claim on that assumption. Check this point with one of our partner accountants.
- Home renovation credit: for a resident who on the last day of the year is 65 or older, a person with a disability, or a family member living with either. The renovation must be to the principal residence and improve access or mobility or reduce the risk of harm; its main purpose cannot be to add value. For the historical 2025 method, reduce eligible expenses by government assistance; the cap is shared across eligible family claimants and homes. The instructions permit separate caps for qualifying spouses living apart for medical reasons or a relationship breakdown lasting at least 90 days. Improvements must be enduring and integral, and federal disability-credit eligibility is required for the disability branch. Medical-credit coordination, deceased/bankrupt claimants and particular expenses require their actual rules. Final 2026 entitlement or a special renovation outcome is non-usable until its operative conditions are established. Check this point with one of our partner accountants.

## Deadlines and filing

BC tax is filed and paid with the federal T1. There is no separate BC return.

| Item | 2025 return | 2026 return |
|---|---|---|
| Filing deadline, most individuals | 30 April 2026 | 30 April 2027 (same rule) |
| Filing deadline, self-employed and their spouses or common-law partners | 15 June 2026 | 15 June 2027 (same rule) |
| Ordinary balance-payment deadline | 30 April 2026 | 30 April 2027 (same rule) |

These ordinary dates have now been confirmed against CRA’s actual 2026-return/2027-deadline page. The June filing extension requires qualifying business activity and does not apply where business expenditures were primarily tax-shelter investment costs. Death, departure and other special-return payment/filing clocks differ; the table’s payment date is not a universal rule for every special return. Instalments are federal and include BC tax: see `ca-fed-instalments`.

What to file:

- Form BC428, attached to the T1 (paper) or produced by the certified software for NETFILE or EFILE. The result goes on T1 line 42800.
- Form BC479 for the refundable BC credits. For the renter's credit, enter the rental address, total rent paid, months of tenancy and the landlord's name.
- Schedule BC(S2) for amounts transferred from a spouse, Schedule BC(S11) for tuition, Form T1206 for split income, Form T2036 for the provincial foreign tax credit, Form T691 for minimum tax.
- The Provincial Worksheet (Worksheet BC428) is for your records (age, caregiver, donations, dividends, political contributions); it does not need to be attached.
- Form T2203 instead of BC428 when business income is allocated to a permanent establishment outside BC.

## Penalties and interest

BC tax is part of the T1 balance owing, so the federal penalty and interest rules apply to it.

- Ordinary late filing with tax owing: 5% of the balance owing, plus 1% of the balance owing for each full month late, up to 12 months.
- Repeated late filing: 10% of the balance owing, plus 2% for each full month late, up to 20 months. For a 2025 return this applies if you were penalized in 2022, 2023 or 2024 and received a demand to file.
- Interest: CRA charges compound daily interest on unpaid tax starting the day after the due date. The rate follows the prescribed rate and can change every three months.

Source: https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/interest-penalties/late-filing-penalty.html. Other penalties are federal and sit in `ca-fed-t1-return`.

## Cross-border points

- **Moving into or out of BC within Canada.** The province of residence on 31 December decides the provincial tax for the whole year (CRA 2026 rate page: "The rate is determined by your province or territory of residence on December 31"). For an ordinary full-year Canadian resident without multi-province business allocation there is no split merely because they moved. Do not extend that shortcut to departure, death or special returns. Check residence with `ca-tax-residency`.
- **BC resident with business income earned outside BC.** BC Act s. 4.1(5) scales BC tax by the share of income earned in BC: tax x (income minus income earned outside BC) / income. CRA's form package says to use Form T2203 instead of BC428 when a BC resident has business income allocated to a permanent establishment outside BC.
- **Not resident in BC on 31 December but with income earned in BC.** BC Act s. 4.1(6) charges BC tax on the share of income earned in BC: tax x income earned in BC / income. The correct form depends on Canadian residence and the source/allocation facts; a Canadian resident with multi-province business allocation uses T2203, while the annual instructions allow BC428 for specified non-residents with income only in BC.
- **Foreign tax.** Where the federal foreign tax credit on non-business income is less than the foreign tax paid, a provincial foreign tax credit may be claimed on Form T2036 and entered on BC428 line 71.
- **Emigrants and immigrants.** CRA's package refers to residence in BC "on December 31, 2025 (or your departure date)": a person who leaves Canada uses the province of residence on the departure date. Departure tax and part-year rules are in `ca-tax-residency` and `leaving-canada-departure-tax`.

## Two worked examples that recompute

### Example 1: 2026, single BC resident, taxable income $42,000

A single BC resident has net income and taxable income of $42,000 for 2026. No spouse, no dependants, and for this example no claim other than the basic personal amount (CPP and EI credits are left out to keep the lines clear; in practice add them on lines 27 to 30).

- Part A, first column (taxable income is $50,363 or less): $42,000 x 5.6% = $2,352.00 (line 61).
- Part B: basic personal amount $13,216 x 5.6% = $740.10 (line 60).
- Line 68: $2,352.00 minus $740.10 = $1,611.90.
- BC tax reduction: net income is below $44,952, so compute it. $42,000 minus $25,570 = $16,430. $16,430 x 3.56% = $584.91. $690 minus $584.91 = $105.09 (line 79).
- BC tax, line 91: $1,611.90 minus $105.09 = **$1,506.81**.

This is a 2026 first-bracket planning slice using the dated 2025 line map, not final 2026 form evidence or a T1 balance. The higher-band rounding conflict does not change this first-bracket calculation.

```oa-check
name: BC 2026, single, taxable and net income 42000
inputs:
  taxable_income: 42000
  net_income: 42000
  bpa: 13216
  reduction_basic: 690
  reduction_threshold: 25570
steps:
  - tax_on_income: round(taxable_income * 0.056, 2)
  - credits: round(bpa * 0.056, 2)
  - line_68: max(tax_on_income - credits, 0)
  - reduction_clawback: round(max(net_income - reduction_threshold, 0) * 0.0356, 2)
  - reduction: max(reduction_basic - reduction_clawback, 0)
  - bc_tax: max(line_68 - reduction, 0)
expected:
  tax_on_income: 2352.00
  credits: 740.10
  reduction: 105.09
  bc_tax: 1506.81
```

### Example 2: 2025 return, employee with a low-income spouse and donations

A BC resident employee has 2025 net income and taxable income of $120,000. Their spouse's net income is $5,000. CPP base contributions on T1 line 30800 are $3,356.10, EI premiums on line 31200 are $1,077.48, and charitable donations are $1,000. Taxable income is below $259,829, so donations above $200 get 16.8%.

- Part A, fourth column (more than $113,158, not more than $137,407): line 4 is $120,000 minus $113,158 = $6,842. Line 6: $6,842 x 12.29% = $840.88. Line 8: $840.88 plus $7,820.94 = $8,661.82.
- Part B: line 16 $12,932. Line 20: $12,181 minus $5,000 = $7,181 (within the $11,073 maximum). Line 25: $20,113. Line 33: $3,356.10 plus $1,077.48 = $4,433.58. Line 54: $24,546.58. Line 56: $24,546.58 x 5.06% = $1,242.06.
- Donations (line 57): $200 x 5.06% = $10.12, plus $800 x 16.8% = $134.40, total $144.52. Line 60: $1,242.06 plus $144.52 = $1,386.58.
- Part C, line 68: $8,661.82 minus $1,386.58 = $7,275.24.
- BC tax reduction: net income is $40,807 or more, so line 79 is zero.
- BC tax, line 91: **$7,275.24**.

This preserves the published 2025 form’s cent-based illustration. The current consolidation’s whole-dollar prior-band rule and its operative temporal application remain unresolved: **$7,275.24 is not a usable final filing result until that point is settled.** Check this point with one of our partner accountants. The edge in this case is that the BC tax reduction gives nothing at this income, while the spouse amount still does: the spouse amount is tested against the spouse's net income, not the claimant's.

```oa-check
name: BC 2025, taxable income 120000, spouse income 5000, donations 1000
inputs:
  taxable_income: 120000
  net_income: 120000
  spouse_income: 5000
  cpp_base: 3356.10
  ei: 1077.48
  donations: 1000
steps:
  - line_8: round((taxable_income - 113158) * 0.1229, 2) + 7820.94
  - line_20: min(max(12181 - spouse_income, 0), 11073)
  - line_54: 12932 + line_20 + cpp_base + ei
  - line_56: round(line_54 * 0.0506, 2)
  - line_57: round(min(donations, 200) * 0.0506, 2) + round(max(donations - 200, 0) * 0.168, 2)
  - line_60: line_56 + line_57
  - line_68: max(line_8 - line_60, 0)
  - line_79: max(562 - round(max(net_income - 25020, 0) * 0.0356, 2), 0)
  - bc_tax: max(line_68 - line_79, 0)
expected:
  line_8: 8661.82
  line_56: 1242.06
  line_60: 1386.58
  line_79: 0
  bc_tax: 7275.24
```

## Earlier 2025 cases retained from the original Guide

These preserve the four cases that predate the November rewrite, using their original years, income and family facts. They show only the stated provincial components, not a complete T1 refund or a finding that every other credit is zero. Higher-band cent-based results below follow the actual dated 2025 form and are **not usable final filing amounts** while the statutory/form rounding and temporal-applicability hold remains. Check this point with one of our partner accountants.

### Historical case 1: $25,000 taxable and net income, single, no dependants

Keep both income inputs at $25,000. The ordinary BPA-only 2025 slice is gross tax $1,265.00, BPA credit $654.36 ($12,932 × 5.06%), basic tax $610.64 and tax reduction $562 because net income is below $25,020. The slice is **$48.64**, replacing the old $628.45 result that incorrectly applied clawback to all income. Other credit/refundable or special-tax facts still require their own calculation.

### Historical case 2: $80,000 taxable income, single

Keep taxable income $80,000 and single status; net income was not supplied and is not invented. Under the dated 2025 form, gross tax is $2,493.52 + round(($80,000 − $49,279) × 7.7%, 2) = $4,859.04. The BPA-only credit is $654.36, leaving **$4,204.68 before any tax reduction or other adjustments**. The former $4,257.91 is not current arithmetic. Both the final tax-reduction decision and the higher-band rounding outcome are held. Check this point with one of our partner accountants.

### Historical case 3: $300,000 taxable income, married, spouse income $0

Keep taxable income $300,000, married status and spouse income $0. Under the dated 2025 form, gross tax is $30,341.16 + round(($300,000 − $259,829) × 20.5%, 2) = $38,576.22. If the original intended spouse claim satisfies the statutory support/status conditions, the BPA plus spouse bases are $12,932 + $11,073 and their combined credit is $1,214.65. This gives **$37,361.57 before any other adjustment**, replacing the old $37,927.74. Claimant net income and complete credit eligibility were not supplied; do not infer a final reduction, spouse entitlement or T1 balance. The higher-band rounding outcome is also held. Check this point with one of our partner accountants.

### Historical case 4: $10,000 taxable income

Keep taxable income $10,000; no missing net-income or family fact is supplied. Gross 2025 first-band tax is $506.00 and the ordinary BPA-only credit is $654.36, leaving **$0 in that ordinary provincial slice** because the non-refundable credit cannot create a refund. This does not establish the complete return or a cash benefit.

## Working paper, intake and original referral subjects

Retain A1 taxable income and A2 net income separately, the year/province/source records, and B1 gross tax, B2 allowed credits, B3 non-negative basic tax, B4 tax reduction and B5 remaining provincial tax. Carry B6 dividends and B7 political/investment adjustments in the actual form order above before B8 provincial tax payable; do not reproduce the old template’s wrong ordering or confuse refundable BC479/T1 payments with non-refundable credits. Bank transactions remain in `ca-fed-t2125`; this Guide consumes the reconciled federal income outputs. The historical year/medical/donation defaults are not permission to substitute 2025 for an unknown year or silently use zero for missing evidence.

- R-BC-1: Residence/source: determine the ordinary provincial package and actual BC-source exceptions; no automatic denial solely on a non-BC December address.
- R-BC-2: Entity: corporate, partnership-entity, trust and estate returns need their own route; a partner’s personal allocated income is not automatically excluded merely because it came from a partnership.
- R-BC-3: Part-year or multi-province: obtain actual arrival/departure/death and permanent-establishment facts, proration and allocation; stop an unsupported final answer. Check this point with one of our partner accountants.
- R-BC-4: Indigenous exemption: no guessed section 87 amount or blanket denial. Check this point with one of our partner accountants.

## Ask the client first

1. Where did you live at year end, departure or death, as applicable? Obtain Canadian residence and each permanent-establishment location; do not deny a BC-source claim solely because the year-end province is elsewhere.
2. Which year is the return for, 2025 or 2026? The lowest rate, the credit rate and the tax reduction changed between them.
3. Your net income (T1 line 23600) and taxable income (line 26000), and your spouse's or common-law partner's net income.
4. Did you earn business income through a fixed place of business outside BC, or in BC while living elsewhere? That moves the computation to Form T2203.
5. Dependants, age 65 or over, disability certificate (T2201), pension income, medical expenses, donations, political contributions to BC parties or candidates, and dividends.
6. Did you rent your home in BC for at least six months, or make accessibility renovations to your home if 65 or over or living with a person with a disability? Those are BC479 refundable credits.

## Sources
| Source | URL | Read on |
|---|---|---|
| Income Tax Act (BC), RSBC 1996, c. 215, ss. 1, 4.1, 4.3, 4.301, 4.31, 4.4, 4.52, 4.69, 4.722 (current to 3 November 2026) | https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/96215_01 | 2026-11-08 |
| Government of BC, Personal income tax rates (updated 17 April 2026), read for 2026 and 2025 brackets, indexation, minimum tax | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/tax-rates | 2026-11-08 |
| Government of BC, B.C. basic personal income tax credits (updated 20 April 2026), read for 2026 and 2025 credit amounts, tax reduction, dividend credit | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic | 2026-11-08 |
| Government of BC, Political contribution personal income tax credit, read for the credit bands and $500 cap | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/political-contribution | 2026-11-08 |
| Government of BC, B.C. renter's tax credit, read for eligibility and 2025 and 2026 thresholds | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/renters-tax-credit | 2026-11-08 |
| Government of BC, Home renovation tax credit for seniors and persons with disabilities, read for eligibility, 10% rate and $10,000 cap | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/seniors-renovation | 2026-11-08 |
| Government of BC, Climate action tax credit, read for the end of the program and last-year amounts | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/climate-action | 2026-11-08 |
| CRA, Form BC428 British Columbia Tax 2025 (5010-C), Part A, Part B and Part C, lines 1 to 91 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf | 2026-11-08 |
| CRA, British Columbia Tax Information 2025 (5010-PC), read for who completes BC428 and the BC479 credits | https://www.canada.ca/en/revenue-agency/services/forms-publications/tax-packages-years/general-income-tax-benefit-package/british-columbia/5010-pc.html | 2026-11-08 |
| CRA, British Columbia 2025 income tax package, read for the T2203 rule | https://www.canada.ca/en/revenue-agency/services/forms-publications/tax-packages-years/general-income-tax-benefit-package/british-columbia.html | 2026-11-08 |
| CRA, Current year tax rates and income brackets (2026), read for the BC 2026 brackets and residence rule | https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/current-year.html | 2026-11-08 |
| CRA, Last year tax rates and income brackets (2025), read for the BC 2025 brackets | https://www.canada.ca/en/revenue-agency/services/tax/individuals/tax-rates-brackets/last-year.html | 2026-11-08 |
| CRA, Important dates for individuals, read for 2025 filing and payment dates | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/important-dates-individuals.html | 2026-11-08 |
| CRA, Interest and penalties on late taxes, read for late-filing penalties and interest | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/interest-penalties/late-filing-penalty.html | 2026-11-08 |
| Read for: current Act sections 1–4.3, 4.301–4.52, 4.64, 4.68–4.69, 4.722, 4.8, 8 and 8.3: operative conditions, indexation, statutory rounding conflict, dividend base and renter exclusions | https://www.bclaws.gov.bc.ca/civix/document/id/complete/statreg/96215_01 | 2026-11-30 |
| Read for: current paired 2025/2026 credit table, rate conversion, tax-reduction and dividend/minimum-tax guidance | https://www2.gov.bc.ca/gov/content/taxes/income-taxes/personal/credits/basic | 2026-11-30 |
| Read for: actual 2025 BC428 all three pages, dated rates/credit/ordering and cent-prefill illustration; current consolidation does not alone settle its temporal rounding application | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-c/5010-c-25e.pdf | 2026-11-30 |
| Read for: 2025 CRA BC instructions: residence/source exceptions, eligible credits, rental exclusions, renovation assistance/shared caps and form routes; no silent 2026 form substitution | https://www.canada.ca/en/revenue-agency/services/forms-publications/tax-packages-years/general-income-tax-benefit-package/british-columbia/5010-pc.html | 2026-11-30 |
| Reused for: actual 2026-return/2027 ordinary deadlines and tax-shelter business exception, actual page heading 2027 | https://www.canada.ca/en/services/taxes/resources-for-small-and-medium-businesses/2026-tax-deadlines-canadian-businesses-self-employed-individuals.html | 2026-11-30 |
| Read for: dated 2025 late/repeated filing penalty conditions and compound-daily interest; no current quarterly rate invented | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/about-your-tax-return/interest-penalties/late-filing-penalty.html | 2026-11-30 |
| Read for: actual 2025 BC479 page 3: rental declaration, adjusted income and final line 45 to T1 47900; catalogue still 2025 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5010-tc/5010-tc-25e.pdf | 2026-11-30 |

Not yet confirmed: the temporal applicability and reconciliation of statutory whole-dollar prior-band rounding versus the 2025 form’s cent figures, so affected higher-band final outputs are non-usable; the 2026 Form BC428 and its exact printed line amounts (not yet published by CRA; no future cent-based bracket prefill is authorised here); the final 2026 home-renovation and other BC479 figures/conditions beyond the renter's credit (training, clean buildings, sales tax, venture capital, mining exploration credit rates); the BC logging tax credit and mining flow-through share credit rates; how the section 87 Indian Act exemption is applied on BC428; historical climate-benefit prescribed amounts/late claims; whether the renter's tax credit interacts with a home office claim for the same space (the old skill said both cannot be claimed for the same space; no official source found).

The held outcomes above are not filing, payment, investment or benefit instructions. Check this point with one of our partner accountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `bc-individual-return` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/bc-individual-return. If neither is available, confirm every figure against the official source pages cited above before relying on it.
