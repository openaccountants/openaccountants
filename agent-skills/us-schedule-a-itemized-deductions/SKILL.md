---
name: us-schedule-a-itemized-deductions
description: "Compute a US individual's 2026 itemized deductions on Schedule A (Form 1040) and decide whether to itemize or take the standard deduction. Covers medical expenses above 7.5% of AGI, the state and local tax cap of $40,400 with the 30% phase-down above $505,000 of modified AGI and the $10,000 floor, the home mortgage interest limit of $750,000 ($375,000 married filing separately) of acquisition debt, mortgage insurance premiums, the 0.5% charitable floor and 60% cash limit, and the 2/37 reduction for itemizers in the 37% bracket under the One Big Beautiful Bill Act. Trigger on \"Schedule A\", \"itemize\", \"itemized deductions\", \"SALT cap\", \"mortgage interest deduction\", \"medical expense deduction\", \"charitable deduction\". Federal only."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-schedule-a-itemized-deductions"
  jurisdiction: "US"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# US Schedule A itemized deductions, tax year 2026

> **Source-cited draft.** The original 13 November 2026 source record is retained below. This correction reuses applicable completed 26/27 November primary-source proof and records new scoped reads on 30 November. No accountant approval is declared. All outputs need qualified professional review before filing; final 2026 field placement is held until the applicable final forms and instructions are established.

**Answer first.** Compute the eligible itemized deductions, then compare the actual permitted tax results with the non-itemizer alternative, including the eligible cash-charity deduction. A basic-standard-deduction comparison alone can give the wrong answer. For 2026, ordinary medical expenses count only above **7.5% of AGI**; the non-MFS SALT cap is **$40,400**, reduced by **30%** of positive modified AGI above **$505,000**, with a **$10,000** floor. For MFS, use half the threshold when calculating the phase-down of the unhalved cap, then halve the resulting cap. The principal post-15-December-2017 acquisition-debt limit is **$750,000** (**$375,000** MFS), subject to actual date/security/use and grandfather rules. Apply the **0.5%** contribution-base charitable floor and, after all other itemized limits, the section 68 **2/37** reduction. These are conditional rules, not permission to assume missing eligibility facts.

## Scope and who this is for

In scope: one individual's (or one married couple's) Schedule A for tax year 2026: medical and dental expenses, taxes paid, interest paid, gifts to charity, casualty losses from federally or state declared disasters, the section 68 reduction, and the choice between itemizing and the standard deduction.

Out of scope, and where it goes:

| Topic | Skill |
| --- | --- |
| Standard deduction amounts, rate schedules and the full Form 1040 | `us-federal-income-tax-return-1040` |
| Which filing status, and who is a dependent | `us-filing-status-and-dependents` |
| Planning charitable gifts (bunching, donor-advised funds, appreciated stock) | `us-charitable-giving-strategies` |
| Home office share of mortgage interest and taxes | `us-schedule-c-and-se-computation` |
| What else changed for 2026 | `us-2026-federal-tax-changes` |

## Ask the client first

Read the existing client record, prior returns, source documents and open items before asking again. Ask only for facts still missing.

1. Filing status, and if married filing separately, whether the other spouse itemizes (if so, the standard deduction is zero; establish the actual itemization election).
2. Adjusted gross income, the SALT modified AGI including the sections 911/931/933 addbacks, and the charitable contribution base for 2026. Also identify QBI and other deductions that can affect section 68 or the comparison.
3. Medical and dental costs paid in 2026 and not reimbursed, including health insurance premiums paid with after-tax money.
4. State and local income tax (or general sales tax instead), real estate tax and personal property tax paid in 2026, separately.
5. Form 1098 for each mortgage: interest, mortgage insurance premiums, the loan balance, the date the debt was taken on, and what the money was used for.
6. Gifts to charity: cash and property, the recipient, and receipts or written acknowledgements.
7. Any casualty loss, and whether it came from a federally declared or state declared disaster.
8. Expected taxable income, to see whether the 37% bracket and the 2/37 reduction apply.

## The method, step by step

### Rates, bands and thresholds

| Item | Amount, 2026 | Source |
| --- | --- | --- |
| Medical and dental expenses count above this share of AGI | 7.5 percent | [26 U.S.C. 213(a)](https://uscode.house.gov/us/usc/t26/s213/) |
| State and local tax maximum before phase-down, tax year 2026 | USD 40,400; MFS maximum USD 20,200 (derived by final halving) | [Public Law 119-21, section 70120](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Phase-down rate on modified AGI above the threshold | 30 percent | [Public Law 119-21, section 70120](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Phase-down threshold, tax year 2026 | USD 505,000; MFS USD 252,500 (derived: half threshold) | [Public Law 119-21, section 70120](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Final cap floor | USD 10,000; MFS USD 5,000 (derived by final halving) | [Public Law 119-21, section 70120](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Mortgage acquisition debt limit, debt incurred after 15 December 2017 | USD 750,000 (USD 375,000 married filing separately) | [26 U.S.C. 163(h)(3)(F)](https://uscode.house.gov/us/usc/t26/s163/); made permanent by [Public Law 119-21, section 70108](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Charitable floor for individuals | 0.5 percent | [Public Law 119-21, section 70425](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Cash gifts to public charities, limit | 60 percent | [Public Law 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Reduction of itemized deductions in the 37% bracket | 2/37 | [Public Law 119-21, section 70111](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Where the 37% bracket begins, married filing jointly | USD 768,700 | [Rev. Proc. 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Where the 37% bracket begins, single and head of household | USD 640,600 | [Rev. Proc. 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Where the 37% bracket begins, married filing separately | USD 384,350 | [Rev. Proc. 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |

The SALT cap rises to 101 percent of the prior year's amount each year through 2029 and falls back to USD 10,000 from 2030 (library, Public Law 119-21). The standard deduction to compare against is in `us-federal-income-tax-return-1040`.

### Step 1: medical and dental

Establish qualifying section 213 medical care for the taxpayer, spouse or a qualifying dependent, paid in 2026 and not compensated by insurance or otherwise. For ordinary positive AGI, the deduction is max(eligible unreimbursed cost − 7.5% of AGI, 0). Exclude pre-tax premiums and reduce premiums by any self-employed health-insurance deduction; do not duplicate tax-free HSA distributions for those costs. Unusual care, dependency, long-term-care premium limits, capital costs, decedent and negative-AGI applications need their actual method and are non-usable until established. Check this point with one of our partner accountants. [Current section 213](https://uscode.house.gov/us/usc/t26/s213/).

### Step 2: taxes paid

1. Add eligible state/local income taxes **or** elected general sales taxes, plus eligible state/local real-property and annual ad valorem personal-property taxes. Exclude assessments for value-increasing local benefits except any qualifying maintenance/interest portion. Personal foreign real-property tax is not a Schedule A deduction; business/rental taxes need their separate treatment. Eligible foreign income tax has its own deduction/credit election and is outside the personal SALT cap; do not claim the same tax as both credit and deduction.
2. Let T be USD 505,000, or USD 252,500 for MFS. Compute C = max(40,400 − 0.30 × max(SALT MAGI − T, 0), 10,000). The final cap is C, or C/2 for MFS. Thus MFS starts at USD 20,200 and floors at USD 5,000; do **not** halve the starting cap first and then subtract 30% of the excess. SALT MAGI is AGI plus amounts excluded under sections 911, 931 or 933.
3. Deduct the smaller of the taxes paid and the cap.

### Step 3: interest paid

1. Establish the actual qualified residence, security, use of proceeds, debt dates, balances and who paid the interest. Ordinarily acquisition debt finances buying, building or substantially improving the home securing it. A principal and one selected other qualifying residence can count; separate-return spouses have special residence-selection rules. Personal-use home-equity borrowing does not become deductible merely because secured on a home. Grandfathered debt has separate rules.
2. For a simple fully eligible post-15-December-2017 acquisition-debt pool, apply the USD 750,000 limit (USD 375,000 MFS) using the supported average balance and applicable mortgage worksheet. The unrounded analytical illustration is interest × min(limit, average qualifying balance) / average qualifying balance; do not use a zero divisor or apply it indiscriminately to mixed debt/rates. The older acquisition-debt limit is USD 1,000,000 (USD 500,000 MFS), with old debt reducing the available later-debt limit. Grandfathering for debt on or before 13 October 1987, the binding-contract/early-2018 exception, refinancing term/principal limits, shared borrowing, security/FMV issues and mixed-use allocations need their actual method before use. Check this point with one of our partner accountants.
3. From 2026, qualified mortgage insurance premiums can again be treated as qualified residence interest under section 70108. The contract must be issued on/after 1 January 2007 and cover acquisition indebtedness on a qualified residence; qualified coverage is VA/FHA/Rural Housing Service or the defined private mortgage insurance. Reduce the otherwise eligible amount, not below zero, by 10% for each USD 1,000 **or fraction** of AGI above USD 100,000 (MFS: USD 500 increments above USD 50,000). Prepaid premiums generally belong to the covered future periods rather than the payment year, with no deduction of an unamortized balance on early payoff; the statutory VA/Rural Housing exceptions must be distinguished. Actual allocation or uncertain debt/premium interactions remain non-usable pending the relevant method. Check this point with one of our partner accountants. [Current section 163(h)(3)(E)–(F), (5)(E)–(F)](https://uscode.house.gov/us/usc/t26/s163/).
4. Investment interest is limited by section 163(d) to net investment income; disallowed interest carries to the succeeding year. Use the actual Form 4952 method to determine the eligible amount. The net-investment-income definition, elections and excess computation are non-usable here until established. Check this point with one of our partner accountants.

### Step 4: gifts to charity

1. Establish a deductible gift to an eligible organization, its category, cash/property classification, value, benefits received and required substantiation. A gift is not deductible merely because the recipient is called a charity. Monetary gifts need the applicable written record; a contribution of USD 250 or more normally needs the timely contemporaneous written acknowledgement. Form 8283 generally applies when total noncash deductions exceed USD 500; appraisal/Section B requirements generally arise above USD 5,000 per item or similar-item group, but publicly traded securities and other specified categories have exceptions. Do not impose an appraisal on every gift of stock.
2. The contribution base is AGI **computed without an NOL carryback** under section 170(b)(1)(H), not necessarily SALT MAGI or final AGI. For the ordinary cash-only public-charity category under section 170(b)(1)(A)/(G), the percentage ceiling is 60% of that base. Other gifts/carryovers reduce available room under their actual statutory coordination rules; property, private-foundation and mixed-category computations need the relevant 2026 method.
3. Apply the 0.5% floor to otherwise allowable aggregate contributions after the applicable percentage limits. It is not a separate floor for each gift. For category allocation the statutory order is (D), (C), (B), (E), (A), then (G). Contributions disallowed by the floor enter a carryover only under section 170(d)(1)(C)’s applicable-rule conditions in a year from which an excess is otherwise carried forward; not every floor-disallowed gift gets five years. Ordinary percentage-limit excess can generally carry for up to five succeeding years, subject to actual ordering; conservation/special carryovers differ. Unsettled valuation, category, substantiation or carryover outputs are non-usable. Check this point with one of our partner accountants.

### Step 5: casualty and other

Personal casualty losses require the actual section 165 category, not merely a declaration. The ordinary restriction covers federally declared disasters and, from 2026, a defined **State declared disaster**: the Governor (DC Mayor) **and** the Secretary must determine sufficient severity/magnitude under the statute. The personal-casualty-gain exception can permit an otherwise restricted loss to the specified extent. Form 4684 measurement, reimbursement/gain offsets, ordinary versus qualified-disaster floors and elections are non-usable here until the actual method is established. Check this point with one of our partner accountants.

Miscellaneous itemized deductions remain disallowed, with the enacted 2026 eligible-educator-expense exception under sections 67(b)(13)/(g); it does not restore all employee expenses or permit a duplicate above-the-line deduction. Gambling losses for 2026 are limited to the smaller of 90% of otherwise allowable wagering losses (including otherwise allowable wagering-related expenses) and wagering gains. Other formerly grouped “line 16” categories retain their distinct tests; that is a 2025 locator, not a certified 2026 field. Unresolved educator, other-item or special gambling applications are non-usable. Check this point with one of our partner accountants.

### Step 6: the 37% bracket reduction (section 68)

Let D be the itemized deductions after every other applicable limit and T be taxable income computed without section 68. Compute E = max(T + D − the applicable 37% bracket threshold, 0); reduce D by (2/37) × min(D, E). Do not substitute AGI for T + D unless the actual facts justify it. The QBI computation itself disregards section 68 under section 199A; use the full Form 1040 method for that interaction. The 35%-versus-37% value illustration assumes deductions otherwise entirely in the ordinary 37% band; it is not a universal tax-savings promise.

### Step 7: itemize or standard

Compare the actual eligible alternatives, including basic standard deduction plus applicable age/blindness additions **and** any eligible non-itemizer cash-charity deduction. Under section 170(p), non-itemizers can deduct up to USD 1,000 (USD 2,000 joint) of qualifying current-year cash gifts to the specified eligible public organizations; supporting organizations and donor-advised funds are excluded. The 0.5% floor and the specified carryovers do not apply to that deduction. It reduces taxable income, not AGI, and cannot also be claimed as an itemized gift. Apply actual substantiation and other conditions.

MFS with an itemizing spouse has zero standard deduction; other eligibility restrictions also matter. A taxpayer can elect to itemize a lower amount, for example where combined federal/state benefits justify it. Preferential-income, AMT, QBI and other deduction interactions require the full tax comparison. Schedule 1-A topics stay with `us-federal-income-tax-return-1040`; do not infer eligibility or add the same benefit twice.

## Boundary and exception table

| Situation | Treatment |
| --- | --- |
| Married filing separately, spouse itemizes | Standard deduction is zero; establish the itemization election. [Section 63(c)(6)(A)](https://uscode.house.gov/us/usc/t26/s63/) |
| Non-MFS SALT floor boundary | Computed exact threshold is 505,000 + (40,400 − 10,000)/0.30 = USD 606,333 1/3. At MAGI USD 606,333 the cap is USD 10,000.10; with whole-dollar MAGI the first floor value is USD 606,334. [Section 164(b)(6)–(7)](https://uscode.house.gov/us/usc/t26/s164/) |
| Historical MAGI USD 639,000 boundary input | Computed unfloored cap 40,400 − 0.30 × (639,000 − 505,000) = USD 200, so the non-MFS USD 10,000 floor binds. This preserves the earlier revision’s original input. [Section 164(b)(7)](https://uscode.house.gov/us/usc/t26/s164/) |
| State tax refund received in 2026 for 2025 | Apply the tax-benefit recovery rule to the actual 2025 deduction/tax effect; do not automatically tax the whole refund or exclude it all. [Section 111(a)](https://uscode.house.gov/us/usc/t26/s111/) |
| Pass-through entity tax | For a Notice 2020-75 Specified Income Tax Payment imposed on and paid by the partnership/S corporation on its income, the deduction enters non-separately stated entity income/loss and is not counted in the individual SALT cap. Do not duplicate it on Schedule A or extend this to every tax paid through an entity. [Notice 2020-75, sections 3–4](https://www.irs.gov/pub/irs-drop/n-20-75.pdf) |
| Mortgage refinanced above the old balance | Replacement principal and term/date rules must be traced. Additional proceeds can qualify if actually used for eligible acquisition/construction/improvement of the securing residence; they do not inherit old status merely because refinanced. The actual mixed/refinance computation remains non-usable pending its method. Check this point with one of our partner accountants. [Section 163(h)(3)](https://uscode.house.gov/us/usc/t26/s163/) |
| Home equity loan used to build an addition | Can be acquisition debt if used for the qualifying substantial improvement of the residence securing it; actual debt/date/residence limits still apply. [Section 163(h)(3)(B)](https://uscode.house.gov/us/usc/t26/s163/) |
| Gift of appreciated stock held over a year | For eligible capital-gain property given to the relevant public-charity category without a basis-reduction election, FMV is generally subject to the 30% category limit and the 2026 aggregate floor/coordination rules. Recipient, valuation, mixed-category and election exceptions matter; unresolved output is non-usable. Check this point with one of our partner accountants. See `us-charitable-giving-strategies` and [Pub. 526](https://www.irs.gov/publications/p526). |

### Defaults when a fact is missing

| Missing fact | Default |
| --- | --- |
| Date the mortgage was taken on | No filing-use assumption. Obtain the original/refinance documents; an unknown date prevents selecting the applicable debt/grandfather limit. |
| Modified AGI | Obtain the actual sections 911/931/933 addbacks. AGI equals SALT MAGI only when the zero-addback conclusion is supported. Hold the cap calculation otherwise. |
| Charity records | Establish the applicable monetary record, acknowledgement, valuation and filing requirements and their timeliness. Do not assume every gift requires the same receipt or that a missing mandatory acknowledgement can be cured late. Hold the affected deduction until established. |

### Red flags to raise with the client

| Red flag | Why |
| --- | --- |
| Itemized total within USD 2,000 of the appropriate non-itemizer alternative | This is a workflow review prompt, not a statutory cutoff. Qualified timing/bunching choices may affect the actual comparison; see `us-charitable-giving-strategies`. |
| Large medical deduction claimed with high AGI | Check eligible costs against the actual 7.5% floor; size/AGI alone does not prove the result. |
| Two homes plus a home equity line | Use of funds decides deductibility; trace it |

## Worked cases

**Case 1, a decision: itemize or take the standard deduction?** A married couple filing jointly, both under 65, has AGI and modified AGI of USD 600,000. In 2026 they pay USD 45,000 of state income and property tax, USD 18,000 of mortgage interest on an average balance of USD 900,000 borrowed in 2021 to buy their home, USD 12,000 of cash gifts to public charities, and USD 20,000 of medical costs. Assume full-year ordinary resident calendar-year treatment, neither spouse blind/dependent, no other deduction/addition or tax interaction, no NOL carryback, eligible substantiated cash gifts under both itemizer and non-itemizer rules (no supporting organization/DAF), and a fully qualifying secured single acquisition-debt pool with the stated supported average balance.

SALT cap: 40,400 less 30% of (600,000 less 505,000) = 40,400 less 28,500 = USD 11,900, above the USD 10,000 floor. Taxes deducted: USD 11,900. Mortgage interest in the original exact-ratio analytical illustration: 18,000 x 750,000 / 900,000 = USD 15,000. Charity: 12,000 less 0.5% of 600,000 = USD 9,000. Medical: 20,000 is below 7.5% of 600,000 (USD 45,000), so nil. Itemized total USD 35,900. Taxable income of about USD 564,100 is below USD 768,700, so no section 68 reduction. The 2026 joint standard deduction is USD 32,200 (`us-federal-income-tax-return-1040`). The USD 3,700 excess is over the basic standard deduction alone. The non-itemizer route also permits USD 2,000 of these eligible cash gifts, giving USD 34,200 of deductions and taxable income USD 565,800. Itemizing therefore wins by **USD 1,700 of deductions**, under the stated assumptions.

```oa-check
name: Itemize or standard, married filing jointly with SALT phase-down (2026)
inputs:
  magi: 600000
  salt_paid: 45000
  mortgage_interest: 18000
  average_balance: 900000
  cash_gifts: 12000
  medical: 20000
  standard: 32200
steps:
  - salt_cap: max(40400 - 0.30 * max(magi - 505000, 0), 10000)
  - salt: min(salt_paid, salt_cap)
  - interest: mortgage_interest * min(750000, average_balance) / average_balance
  - charity: max(cash_gifts - 0.005 * magi, 0)
  - med: max(medical - 0.075 * magi, 0)
  - itemized: salt + interest + charity + med
  - excess_over_basic_standard: itemized - standard
  - nonitemizer_charity: min(cash_gifts, 2000)
  - nonitemizer_total: standard + nonitemizer_charity
  - itemizing_wins_by: itemized - nonitemizer_total
  - worksheet_ratio_2025: round(min(750000, average_balance) / average_balance, 3)
  - worksheet_interest_2025: mortgage_interest * worksheet_ratio_2025
  - worksheet_itemized_bridge: salt + worksheet_interest_2025 + charity + med
  - worksheet_advantage_bridge: worksheet_itemized_bridge - nonitemizer_total
expected:
  salt_cap: 11900.00
  interest: 15000.00
  charity: 9000.00
  med: 0.00
  itemized: 35900.00
  excess_over_basic_standard: 3700.00
  nonitemizer_charity: 2000.00
  nonitemizer_total: 34200.00
  itemizing_wins_by: 1700.00
  worksheet_ratio_2025: 0.833
  worksheet_interest_2025: 14994.00
  worksheet_itemized_bridge: 35894.00
  worksheet_advantage_bridge: 1694.00
```

The first block preserves the original unrounded analytical model, not a final filing amount. The current **2025** Pub. 936 Table 1 lines 14–15 instead round the ratio to three decimal places: 0.833 × 18,000 = **USD 14,994**, making that worksheet bridge USD 35,894 itemized, USD 564,106 taxable and USD 1,694 above the USD 34,200 non-itemizer alternative. Both models favor itemizing. Final **2026** worksheet precision and the filing amount remain NON-USABLE until its applicable instructions are established; do not silently carry a 2025 worksheet into 2026. Check this point with one of our partner accountants. [Pub. 936, Table 1](https://www.irs.gov/publications/p936). The older temporary regulation’s fraction method concerns its adjusted-purchase-price debt limit and does not itself certify the modern 2026 worksheet rounding.

**Case 2, the 37% bracket reduction, single.** A single filer has AGI of USD 900,000 and USD 100,000 of itemized deductions after every other limit (the SALT cap is at its USD 10,000 floor). Assume no QBI or other deduction changes the original taxable-income bridge, and all relevant income is ordinary with no AMT/other tax interaction. Taxable income before section 68 is USD 800,000; plus the deductions, USD 900,000, which is USD 259,400 above USD 640,600. The lesser of USD 100,000 and USD 259,400 is USD 100,000. Reduction: 2/37 x 100,000 = USD 5,405.41. Allowed: USD 94,594.59. At 37%, that saves USD 35,000, which is 35% of the USD 100,000 spent.

```oa-check
name: Section 68 reduction for a single top-bracket itemizer (2026)
inputs:
  agi: 900000
  itemized_before: 100000
  bracket_37_start: 640600
steps:
  - excess: max(agi - bracket_37_start, 0)
  - reduction: round(2 / 37 * min(itemized_before, excess), 2)
  - allowed: itemized_before - reduction
  - tax_value: round(allowed * 0.37, 2)
expected:
  excess: 259400.00
  reduction: 5405.41
  allowed: 94594.59
  tax_value: 35000.00
```

## When to refuse or refer

Each referral below is a NON-USABLE HOLD on the affected outcome until the actual method and facts are established. Check this point with one of our partner accountants. Supported routine preparation and the two conditional worked cases continue.

| Code | Situation | Action |
| --- | --- | --- |
| R-SA-NRA | Nonresident alien (Form 1040-NR) | Refer: Schedule A (Form 1040-NR) rules differ; see `us-form-1040-nr-nonresident-return` |
| R-SA-INVINT | Investment interest above net investment income | Refer: Form 4952 computation |
| R-SA-CASUALTY | Disaster casualty loss | Refer: Form 4684 and disaster rules |
| R-SA-PROPERTY | Noncash gifts over USD 5,000 or uncertain valuation/category | Establish actual appraisal/record/Form 8283 branch; publicly traded securities and other statutory exceptions differ. Hold the affected output, not an automatic appraisal mandate. |
| R-SA-MIXEDDEBT | Mortgage debt partly pre-2017, partly later, refinanced or mixed-use proceeds | Hold the actual result until the date/principal/term/security/use and applicable worksheet are established. |

## Filing and payment

The ordinary calendar-year 2026 federal individual deadline is **15 April 2027**; actual exception/extension/payment rules are in `us-federal-income-tax-return-1040`. Attach the applicable final Schedule A when itemizing. The original Form 1040 **line 12e** and Schedule A **line 16** locators belong to the 2025 final form evidence; they are not certified 2026 field instructions. The IRS current Schedule A revision read on 30 November is 2025. Final 2026 field placement, worksheets and filing are NON-USABLE until established from the applicable final forms; drafts are not for filing. Check this point with one of our partner accountants. [IRS current Schedule A](https://www.irs.gov/forms-pubs/about-schedule-a-form-1040).

## Completion checklist

- Filing status confirmed, and the spouse's choice known if separate.
- Medical floor at 7.5% of AGI applied.
- SALT cap computed from actual MAGI, with statutory MFS ordering and USD 10,000 / USD 5,000 floors.
- Mortgage debt date and use of proceeds recorded; limit applied by average balance.
- 0.5% charitable floor applied after the percentage limits; carryforwards recorded.
- Section 68 run if taxable income plus deductions passes where the 37% bracket begins.
- Actual itemizer and eligible non-itemizer alternatives compared, including section 170(p), age/blindness and other affected tax computations.

## Sources

The original source log dated 13 November 2026 listed Public Law 119-21, Rev. Proc. 2025-32 and the then-cited govinfo sections 213, 163 and 63. That historical log is preserved as provenance, not a claim that a current replacement URL was read on that date.

| Source and operative scope | URL | Completed read reused / new read |
| --- | --- | --- |
| Public Law 119-21, sections 70108–70111, 70120, 70424–70425; effective-date conditions distinguished | https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm | 2026-11-26/27 reused |
| Rev. Proc. 2025-32, actual 2026 standard amounts and ordinary brackets | https://www.irs.gov/pub/irs-drop/rp-25-32.pdf | 2026-11-26 reused |
| Current sections 213, 163, 164, 111, 275 and 223: medical, mortgage/insurance, SALT, recoveries, foreign-tax election and HSA no-double-deduction | [213](https://uscode.house.gov/us/usc/t26/s213/), [163](https://uscode.house.gov/us/usc/t26/s163/), [164](https://uscode.house.gov/us/usc/t26/s164/), [111](https://uscode.house.gov/us/usc/t26/s111/), [275](https://uscode.house.gov/us/usc/t26/s275/), [223](https://uscode.house.gov/us/usc/t26/s223/) | 2026-11-30 |
| Sections 63, 170 and 199A; same operative 2026 election, charity and QBI claims | [63](https://uscode.house.gov/us/usc/t26/s63/), [170](https://uscode.house.gov/us/usc/t26/s170/), [199A](https://uscode.house.gov/us/usc/t26/s199A/) | 2026-11-26/27 reused |
| Notice 2020-75, sections 3–4, defined entity-imposed-and-paid income tax | https://www.irs.gov/pub/irs-drop/n-20-75.pdf | 2026-11-30 |
| IRS charitable substantiation, monetary record and timely USD 250 acknowledgement | https://www.irs.gov/charities-non-profits/charitable-organizations/charitable-organizations-substantiation-and-disclosure-requirements | 2026-11-30 |
| Pub. 526 and Form 8283 instructions: unchanged categories/records only, not a wholesale transfer of the 2025 mixed-gift computation to 2026 | https://www.irs.gov/publications/p526 | 2026-11-26 reused |
| Pub. 936 Table 1 lines 14–15, current 2025 worksheet precision; not certified final 2026 instructions | https://www.irs.gov/publications/p936 | 2026-11-30 |
| Current Schedule A revision is 2025; final 2026 mapping held | https://www.irs.gov/forms-pubs/about-schedule-a-form-1040 | 2026-11-30 |
| Ordinary calendar-year 2026 filing deadline | https://www.irs.gov/individual-tax-filing | 2026-11-27 reused |

Not yet confirmed for use: final 2026 field placement and worksheet precision; actual medical special cases, mixed mortgage/refinance/prepaid-premium allocations, complex gifts/valuation/carryover coordination, investment-interest, casualty/disaster, educator and other-item outcomes beyond the supported rules above. Each affected result remains a NON-USABLE HOLD. Check this point with one of our partner accountants. MFS SALT amounts are derived from the enacted statute and are not held merely because an older form does not print them.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-schedule-a-itemized-deductions` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-schedule-a-itemized-deductions. If neither is available, confirm every figure against the official source pages cited above before relying on it.
