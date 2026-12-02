---
name: us-ira-and-roth-conversions-8606
description: "Work out 2026 traditional and Roth IRA contributions, deduction and direct-Roth income limits, conversions, documented basis and the aggregate pro-rata calculation. Includes the published 2026 Form 8606 Parts I and II, backdoor Roth conditions and two conditional conversion examples. Trigger on Roth conversion, backdoor Roth, pro-rata rule, Form 8606, nondeductible IRA, IRA deduction, Roth income limit or IRA basis. Federal individual guidance; inherited, excess-contribution and exceptional distribution computations require a partner accountant."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-ira-and-roth-conversions-8606"
  jurisdiction: "US"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# Traditional and Roth IRAs, conversions and Form 8606, tax year 2026

Use this for an individual's ordinary calendar-year US federal IRA position. Establish compensation, filing status, plan coverage, documented basis and every relevant account before calculating. A conversion is distinct from a new annual contribution; a later Roth withdrawal has separate tax tests.

## Scope

This covers personal traditional/Roth IRA contributions, traditional IRA deductions, conversions of eligible traditional IRAs (including traditional SEP and traditional SIMPLE IRAs), the backdoor Roth and the published 2026 Form 8606 Parts I and II. Roth SEP/SIMPLE balances are Roth balances, not traditional balances. Each spouse required to file Form 8606 files separately. [2026 Form 8606](https://www.irs.gov/pub/irs-pdf/f8606.pdf)

| Topic | Companion Guide |
| --- | --- |
| 401(k), 403(b), SIMPLE and catch-up limits, Roth catch-up for high earners | `us-secure-2-and-retirement-updates` |
| Required minimum distributions, inherited IRAs, qualified charitable distributions | `us-secure-2-and-retirement-updates` |
| SEP and Solo 401(k) for the self-employed | `us-self-employed-retirement` |
| How a conversion changes taxable Social Security | `us-social-security-benefits-taxation` |
| Tax brackets and the rest of Form 1040 | `us-federal-income-tax-return-1040` |
| The senior deduction phase-out a conversion can trigger | `us-new-deductions-tips-overtime-senior-car-loan` |
| 529 to Roth IRA rollovers | `us-secure-2-and-retirement-updates` |

## Ask the client first

Before using the method, establish:

- Age at 31 December 2026, filing status, and whether spouses lived together at any time during 2026.
- IRA-eligible compensation for each spouse; self-employed compensation requires the retirement-plan and deductible self-employment-tax adjustments. Joint spousal IRA capacity also accounts for the other spouse's contributions.
- Active workplace-plan participation for each spouse; inspect W-2 box 13 and plan records rather than assuming an unchecked or unavailable record settles coverage.
- Traditional-IRA and Roth-IRA modified AGI separately, including the treatment of the proposed conversion.
- Every owned traditional, traditional SEP and traditional SIMPLE IRA, outstanding rollovers, distributions and expected 31 December values. Keep spouse and beneficiary accounts distinct; identify any surviving-spouse ownership election.
- Prior Forms 8606 and supporting contribution/rollover/distribution records; any current contributions made in 2027 for 2026; SIMPLE participation start date; and any required minimum distribution.
- Conversion/distribution dates, any proposed eligible employer-plan roll-in, tax-funding method and intended withdrawal date.

**Missing data:** stop the affected calculation. Missing basis is not established zero basis; reconstruct it with records and correct omitted forms. A current account balance may be used only as a labelled planning estimate, with final results held until year-end data are known. Do not choose a future tax rate for the client. Check this point with one of our partner accountants.

## Rates, bands and thresholds

The following are personal IRA limits, not employer SEP/SIMPLE contribution limits. Compensation and the shared traditional/Roth cap remain applicable. [Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf), [section 219](https://uscode.house.gov/us/usc/t26/s219/) and [section 408A(c)](https://uscode.house.gov/us/usc/t26/s408A/).

| Item | 2026 amount / condition | Official authority |
|---|---|---|
| Traditional and Roth personal contribution cap combined | USD 7,500; additional USD 1,100 if age 50 before year-end, giving USD 8,600 (computed: 7,500 + 1,100); subject to eligible compensation | [Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf); [219(b), (c)](https://uscode.house.gov/us/usc/t26/s219/) |
| Traditional deduction: contributor covered, single / head of household | MAGI phase-out USD 81,000–91,000 | [Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf) |
| Traditional deduction: contributor covered, joint / qualifying surviving spouse | MAGI phase-out USD 129,000–149,000 | [Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf) |
| Traditional deduction: contributor not covered, spouse covered, joint | MAGI phase-out USD 242,000–252,000 | [Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf) |
| Traditional deduction: married filing separately, lived together during year, either spouse covered | MAGI phase-out USD 0–10,000; lived apart all year uses the single-status rules for this test | [219(g)(4), (7)](https://uscode.house.gov/us/usc/t26/s219/); [Pub. 590-A](https://www.irs.gov/publications/p590a) |
| Direct Roth: joint / qualifying surviving spouse | MAGI phase-out USD 242,000–252,000 | [Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf) |
| Direct Roth: single / head of household / married filing separately and apart all year | MAGI phase-out USD 153,000–168,000 | [Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf); [408A(c)(3)](https://uscode.house.gov/us/usc/t26/s408A/) |
| Direct Roth: married filing separately and lived together during year | MAGI phase-out USD 0–10,000 | [Notice 2025-67](https://www.irs.gov/pub/irs-drop/n-25-67.pdf); [408A(c)(3)](https://uscode.house.gov/us/usc/t26/s408A/) |
| Failure to file required nondeductible-contribution Form 8606 | USD 50 per failure, unless reasonable cause shown | [6693(b)(2)](https://uscode.house.gov/us/usc/t26/s6693/) |
| Overstated designated nondeductible contribution | USD 100 per overstatement, unless reasonable cause shown | [6693(b)(1)](https://uscode.house.gov/us/usc/t26/s6693/) |
| Early-distribution additional tax | Generally 10% of taxable early distributions; conversion recapture has separate five-year rules and statutory exceptions | [72(t)](https://uscode.house.gov/us/usc/t26/s72/); [408A(d)(3)(F)](https://uscode.house.gov/us/usc/t26/s408A/) |

## The method, step by step

### 1. Contributions and traditional deduction

The personal cap is constrained by IRA-eligible compensation; a joint spousal IRA uses combined eligible compensation after accounting for the other spouse's traditional and Roth contributions. Self-employment compensation is adjusted for the deductible part of self-employment tax and deductible owner retirement-plan contributions. Special deemed-compensation cases require separate verification. There is no maximum age for making traditional IRA contributions. Ordinary 2026 contributions may be made through **15 April 2027**, excluding filing extensions. [219(b), (c), (f)](https://uscode.house.gov/us/usc/t26/s219/); [Pub. 590-A](https://www.irs.gov/publications/p590a).

If neither spouse is an active participant, no income phase-out restricts the traditional deduction, but contribution and compensation limits still apply. Otherwise use the applicable traditional range above. At or below its lower boundary the income test causes no reduction; at or above its upper boundary it permits no deduction. Within the range, reduce the indexed dollar limit (including any catch-up) by `limit × (MAGI − lower boundary) / range width`; round that **reduction down** to the next USD 10. The phased dollar limit is not reduced below USD 200 until complete phase-out. The deduction still cannot exceed actual eligible contributions and the compensation limit. The width is USD 20,000 for a covered joint/qualifying-surviving-spouse contributor and USD 10,000 for the other listed ranges. [219(g)(2), (7)](https://uscode.house.gov/us/usc/t26/s219/).

Traditional IRA MAGI is determined after taxable Social Security and passive-loss rules, without the IRA deduction and the specified student-loan, savings-bond, adoption and foreign-income exclusions/deductions. Use the applicable MAGI worksheet rather than ordinary AGI. A permitted contribution that is not deducted becomes basis and must be designated on Form 8606; it is not automatically an excess contribution. [219(g)(3)](https://uscode.house.gov/us/usc/t26/s219/); [408(o)](https://uscode.house.gov/us/usc/t26/s408/).

### 2. Direct Roth contribution

Roth contributions are not deductible. First establish the compensation/spousal base limit. Apply the Roth MAGI phase-out to that limit, using USD 15,000 width for single-status taxpayers and USD 10,000 for joint/qualifying-surviving-spouse or cohabiting separate-return taxpayers; the section 219 rounding and minimum rules apply. The actual Roth allowance is also limited by the shared cap remaining after other personal IRA contributions. Thus an existing traditional contribution can reduce the Roth allowance even when the Roth income test permits more. Roth MAGI excludes taxable conversion income; use its own worksheet. A conversion does not itself use the ordinary annual contribution cap. [408A(c)(1)–(3), (5)](https://uscode.house.gov/us/usc/t26/s408A/).

### 3. Conversion and the aggregate basis calculation

An eligible conversion is included in gross income except for the return of documented basis; section 72(t) does not tax the amount validly converted merely because it is converted. An amount retained or withheld rather than converted requires separate treatment. There is no conversion income ceiling, but eligibility restrictions remain: a required minimum distribution cannot be rolled over, a non-spouse inherited IRA cannot be converted, and a traditional SIMPLE-to-non-SIMPLE Roth IRA conversion generally requires completion of the two-year period beginning with first participation in the employer's SIMPLE arrangement. Destination-SIMPLE and statutory plan-conversion exceptions require separate analysis. [408(d)(3)](https://uscode.house.gov/us/usc/t26/s408/); [408A(d)(3), (e)](https://uscode.house.gov/us/usc/t26/s408A/); [Pub. 590-A rollover chart](https://www.irs.gov/publications/p590a).

For basis allocation, aggregate the person's owned traditional, traditional SEP and traditional SIMPLE IRAs; annual distributions and year-end values both matter. A spouse's IRAs are separate. Beneficiary basis is kept separately unless a surviving spouse validly treats the account as their own. Qualified-plan balances are not traditional IRA balances. [408(d)(2)](https://uscode.house.gov/us/usc/t26/s408/); [Pub. 590-B](https://www.irs.gov/publications/p590b).

Use the **published 2026 Form 8606**, not an assumed future line layout:

1. Lines 1–3: current nondeductible contributions, prior basis, then their sum. Line 4 removes contributions made in January–15 April 2027 for 2026 from the current distribution allocation; line 5 is line 3 minus line 4.
2. Line 6: all relevant 31 December 2026 traditional IRA values plus outstanding rollovers, with the form's specified repayment adjustments. Line 7 excludes rollovers, QCDs, the one-time HSA transfer, conversions, specified returned contributions and recharacterizations, but includes the form's specified repayments treated as rollovers. Line 8 is the net conversion.
3. Line 9 adds lines 6, 7 and 8. Line 10 divides line 5 by line 9, rounds to at least three decimal places and caps the ratio at 1.000. Lines 11 and 12 allocate that ratio to conversion and other distributions; line 13 adds them; line 14 subtracts line 13 from line 3 for carried basis.
4. In Part II, use lines 8 and 11 for lines 16 and 17 **if Part I was completed**; otherwise follow the separate line-16/17 entries. Line 18 is line 16 minus line 17 and, if positive, is included on 2026 Form 1040 line 4b.

Authority: [2026 Form 8606](https://www.irs.gov/pub/irs-pdf/f8606.pdf). Disaster and other special repayments, QCD/HSA transfers, inherited-account and Roth-plan rollovers require their own treatment; do not use the simplified examples below for them. Check this point with one of our partner accountants.

### 4. Backdoor Roth and a plan roll-in

A permitted nondeductible contribution followed by an eligible conversion is subject to the same aggregate calculation. No year-end pre-tax balance alone does not establish a tax-free result: current earnings, other distributions, prior basis, outstanding rollovers and contributions excluded by line 4 can change it. Pre-tax balances can make **part**, not necessarily most, of the conversion taxable.

A valid roll-in of pre-tax IRA funds to an eligible employer plan that accepts them can remove those funds from the year-end IRA balance. Only the otherwise-taxable amount is eligible for that IRA-to-plan rollover; section 408(d)(3)(H) allocates the rolled amount to pre-tax funds first. It may occur after the conversion if completed by 31 December and all rollover conditions are satisfied; after-year-end completion does not remove the year-end amount and an outstanding rollover must still be considered. Confirm plan acceptance and completion; do not send IRA basis into the plan. [408(d)(3)(A), (H)](https://uscode.house.gov/us/usc/t26/s408/); [2026 Form 8606, line 6](https://www.irs.gov/pub/irs-pdf/f8606.pdf).

### 5. Recharacterization and later withdrawals

A Roth conversion made in 2018 or later cannot be recharacterized. A regular annual contribution can qualify for recharacterization by the return due date including extensions, using the required trustee transfer of the contribution and attributable net income. [408A(d)(6)](https://uscode.house.gov/us/usc/t26/s408A/); [Pub. 590-A](https://www.irs.gov/publications/p590a).

The conversion recapture clock is separate for each conversion and begins with its tax year. A nonqualified withdrawal within that five-taxable-year period may attract 10% additional tax on the portion taxable when converted, subject to section 72(t) exceptions. Apply Roth ordering first: regular contributions, conversions/rollovers oldest first (taxable portion before nontaxable portion for each), then earnings. Do not tax every under-59½ withdrawal as though it immediately came from a recent conversion. [408A(d)(3)(F), (4)](https://uscode.house.gov/us/usc/t26/s408A/); [Pub. 590-B](https://www.irs.gov/publications/p590b).

A qualified Roth distribution requires the first-Roth-contribution five-taxable-year period **and** age 59½, death, statutory disability, or the qualifying first-home rules (USD 10,000 lifetime limit). Return of excess contributions/earnings is not a qualified distribution. Owner Roth IRAs have no lifetime RMD requirement. A conversion decision must distinguish these tests; anticipated early access requires a partner accountant to determine ordering, recapture and exceptions. [408A(c)(4), (d)(2), (5)](https://uscode.house.gov/us/usc/t26/s408A/); [Pub. 590-B](https://www.irs.gov/publications/p590b).

### 6. Convert now or not

With tax paid from the IRA, identical growth, qualified tax-free Roth withdrawals, no additional distribution tax, and constant marginal rates, compare `amount × (1 − rate now) × growth` with `amount × growth × (1 − rate later)`. Under **those assumptions** later higher tax rates favor conversion; equal rates give equal results. Outside tax funding needs a whole-wealth comparison including the outside funds' opportunity cost; it does not automatically make a conversion better.

The effect on Social Security, the senior deduction, premium tax credits, Medicare premiums and future RMDs is not computed here. Use the companion Guides and the client's actual facts before recommending a conversion. Check this point with one of our partner accountants.

## Exceptions, corrections and filing

| Situation | Treatment |
|---|---|
| Excess personal contributions | Section 4973 generally imposes an annual 6% tax on statutory excess, capped by 6% of year-end account value. Timely corrective distributions and other adjustments affect excess. The Form 5329/correction computation is a non-usable hold. Check this point with one of our partner accountants. [4973(a), (b), (f)](https://uscode.house.gov/us/usc/t26/s4973/) |
| Roth contribution when income is too high | Establish whether timely recharacterization or a corrective distribution with attributable earnings is available; do not simply leave it in the Roth or assume conversion reversibility. [408A(d)(6)](https://uscode.house.gov/us/usc/t26/s408A/); [Pub. 590-A](https://www.irs.gov/publications/p590a) |
| Missing earlier Forms 8606 or after-tax plan money | Reconstruct documented basis and correct omitted forms; do not equate absent paperwork with proof that basis is zero. [Pub. 590-A, nondeductible contributions](https://www.irs.gov/publications/p590a). Check this point with one of our partner accountants. |
| Inherited IRA, first-two-year SIMPLE transfer, after-tax employer-plan/mega-backdoor conversion, nonresident or foreign pension | Non-usable specialist hold; the ordinary examples do not decide these cases. Check this point with one of our partner accountants. |
| QCD, HSA transfer, special repayment or Roth 401(k) rollover | Preserve its separate reporting/eligibility rules; Part II here concerns traditional-IRA-to-Roth conversions, not a universal rollover worksheet. Check this point with one of our partner accountants. |

For an ordinary calendar-year 2026 return without special relief, filing/payment is due **15 April 2027**. A valid ordinary filing extension gives **15 October 2027** to file, not to pay, and does not extend the IRA contribution deadline. Attach Form 8606 where required; separate-spouse and standalone-form rules apply. [219(f)(3)](https://uscode.house.gov/us/usc/t26/s219/); [IRS extension guidance](https://www.irs.gov/filing/get-an-extension-to-file-your-tax-return); [2026 Form 8606](https://www.irs.gov/pub/irs-pdf/f8606.pdf).

Reconcile the custodian's Forms 1099-R and 5498 to actual contributions, conversions, withholding and year-end values. Establish the actual withholding election and net amount transferred into the Roth. Plan additional withholding/estimated payments using `us-quarterly-estimated-tax`; any retained distribution may have its own additional tax. [Pub. 590-A, conversions](https://www.irs.gov/publications/p590a); [Pub. 590-B, withholding](https://www.irs.gov/publications/p590b).

## Worked cases

**Case 1, a backdoor Roth caught by the pro-rata rule.** a single filer above the Roth range, no prior basis, USD 7,500 nondeductible contribution and USD 7,500 conversion during 2026; an old rollover IRA worth USD 67,500 at 31 December 2026. The illustration assumes no other distributions, earnings, outstanding rollovers or special adjustments, and an eligible conversion.

Lines 1, 3 and 5 are USD 7,500. Line 6 is USD 67,500; line 7 zero; line 8 USD 7,500; line 9 USD 75,000. Line 10 is 0.100; line 11 is USD 750; taxable line 18 is **USD 6,750**; line 14 carries **USD 6,750** basis forward. If a valid pre-tax-only rollover of the USD 67,500 into an accepting eligible 401(k) plan were completed by 31 December, with the other assumptions unchanged and no outstanding rollover, the ratio would instead be 1.000 and the conversion would have no taxable amount. [2026 Form 8606](https://www.irs.gov/pub/irs-pdf/f8606.pdf); [408(d)(3)(H)](https://uscode.house.gov/us/usc/t26/s408/).

```oa-check
name: Backdoor Roth with a pre-tax IRA, Form 8606 (2026)
inputs:
  nondeductible_2026: 7500
  prior_basis: 0
  year_end_ira_value: 67500
  other_distributions: 0
  converted: 7500
steps:
  - line_3: nondeductible_2026 + prior_basis
  - line_9: year_end_ira_value + other_distributions + converted
  - line_10: min(line_3 / line_9, 1)
  - line_11: converted * line_10
  - line_18: converted - line_11
  - line_14: line_3 - line_11 - other_distributions * line_10
expected:
  line_10: 0.10
  line_11: 750.00
  line_18: 6750.00
  line_14: 6750.00
```

**Case 2, convert USD 50,000 now or not?** The couple asks about USD 50,000, at 22% now versus 24% later, with the money doubling and tax funded from the IRA. These facts contain a funding ambiguity: the calculation below is valid only if USD 50,000 is the gross IRA withdrawal, with USD 11,000 funding tax and USD 39,000 actually converted. It does not model a full USD 50,000 Roth deposit. Keep the requested USD 50,000 and funding facts; hold the recommendation until that ambiguity is resolved.

On the qualified-withdrawal/no-additional-tax assumptions in step 6, USD 39,000 doubles to **USD 78,000**. Keeping USD 50,000 traditional produces USD 100,000 before 24% withdrawal tax, or **USD 76,000**, so the conditional difference is **USD 2,000**. Equal marginal rates give equal results; a later rate below 22% favors keeping the money traditional on the same assumptions. Ages, distribution-tax exceptions, holding periods and other income effects were not supplied: this is a conditional projection, not a usable filing or conversion recommendation until those facts are established. Check this point with one of our partner accountants.

```oa-check
name: Convert now or not, same growth (2026)
inputs:
  conversion: 50000
  rate_now: 0.22
  rate_later: 0.24
  growth_factor: 2
steps:
  - roth_value: conversion * (1 - rate_now) * growth_factor
  - traditional_after_tax: conversion * growth_factor * (1 - rate_later)
  - advantage_of_converting: roth_value - traditional_after_tax
expected:
  roth_value: 78000.00
  traditional_after_tax: 76000.00
  advantage_of_converting: 2000.00
```

## When to refuse or refer

Confirm the cap/compensation, both spouses' coverage and cohabitation status, separate MAGI tests, supported basis, complete year-end account and distribution data, SIMPLE timing and rollover eligibility, Form 8606 entries, tax-funding method and withdrawal clocks. Keep special-case results held until resolved; do not release a recommendation from either arithmetic example alone.

## Sources

| Source and read scope | URL | Read on |
|---|---|---|
| Notice 2025-67, read for 2026 indexed contribution/catch-up and status-specific income limits | https://www.irs.gov/pub/irs-drop/n-25-67.pdf | 2026-11-30 |
| Sections 219, 408 and 408A, read for compensation, phase-out rounding, aggregation, eligible conversions/roll-ins, recharacterization and withdrawal tests | https://uscode.house.gov/us/usc/t26/s219/; https://uscode.house.gov/us/usc/t26/s408/; https://uscode.house.gov/us/usc/t26/s408A/ | 2026-11-30 |
| Published 2026 Form 8606, read for Parts I/II, actual lines 1–18, exclusions, special repayment adjustments and positive line-18 reporting | https://www.irs.gov/pub/irs-pdf/f8606.pdf | 2026-11-30 |
| Instructions download, read for its observed 2025 label and unchanged contribution/conversion definitions; not presented as 2026 instructions | https://www.irs.gov/pub/irs-pdf/i8606.pdf | 2026-11-30 |
| Publications 590-A and 590-B, read for basis evidence, inherited-account separation, SIMPLE rollover chart, Roth qualification/ordering and withholding; matching completed proof reused | https://www.irs.gov/publications/p590a; https://www.irs.gov/publications/p590b | 2026-11-30 |
| Sections 72(t), 6693(b) and 4973, read for conversion recapture/early-tax exceptions, reasonable-cause penalties and excess-contribution/value-cap rules | https://uscode.house.gov/us/usc/t26/s72/; https://uscode.house.gov/us/usc/t26/s6693/; https://uscode.house.gov/us/usc/t26/s4973/ | 2026-11-30 |
| IRS extension guidance, read for October filing extension and April payment obligation; IRA contribution deadline remains separate | https://www.irs.gov/filing/get-an-extension-to-file-your-tax-return | 2026-11-30 |

Not yet confirmed for usable outputs: special repayment adjustments, the specialist computations above and Case 2 without its missing facts. These remain explicit non-usable holds. Check this point with one of our partner accountants. The observed instructions download is labelled 2025; no final 2026 instructions beyond the published form are assumed.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-ira-and-roth-conversions-8606` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-ira-and-roth-conversions-8606. If neither is available, confirm every figure against the official source pages cited above before relying on it.
