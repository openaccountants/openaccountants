---
name: ca-form-3853-coverage
description: California's individual health coverage mandate and the Individual Shared Responsibility Penalty on form FTB 3853 for California residents, tax year 2026 returns. Month by month test of minimum essential coverage for each household member, the exemption codes A to N (short coverage gap of 3 months or less, unaffordable coverage, income below the filing threshold, health care sharing ministry, part-year resident and others), the penalty as the larger of a flat dollar amount ($950 per adult, $475 per child, capped at $2,850 in 2025) or 2.5% of household income over the filing threshold, capped at the state average bronze premium, and where it lands on Form 540 line 92. The fixed mandate begins in 2020; actual 2026 indexed amounts, exemptions and form fields remain unverified here. The detailed 2025 procedure and examples are historical references only, never a 2026 fallback. Trigger on "California health insurance penalty", "FTB 3853", "California individual mandate", "Covered California penalty", "no health insurance California tax", "line 92".
version: "1.2"
jurisdiction: US-CA
tax_year: 2026
last_updated: 2026-12-11
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 1
reviewed_by: "Raz Gasparyan"
reviewed_on: 2026-12-03
domain: income-tax
type: situation-rules
---

# California health coverage mandate and form FTB 3853

> **Source and review history.** Built from the 2025 Instructions for form FTB 3853 (revised 03-26), the 2025 Form 540 and R&TC 61015, read on 2026-11-13. The earlier recorded review was by Raz Gasparyan on 2026-12-03; this historical record is not a new attestation of the update. All outputs must be reviewed by a qualified tax professional before filing.

**Answer first.** Every California resident, and each spouse and dependent, must have minimum essential coverage (MEC) for each month or an exemption for that month. A month with neither carries a penalty, paid with the return on Form 540 line 92. The annual penalty for a household uncovered all year is the **larger** of a flat amount ($950 per adult and $475 per child under 18, capped at $2,850) or **2.5%** of household income above the filing threshold, but never more than the state average bronze premium ($377 per penalised person-month, with at most five counted for that bronze cap; $4,524 for one person for a full year). Those are **tax-year 2025** amounts ONLY. The actual 2026 amounts, exemption/code applicability and fields have not been verified here; do not calculate or populate a 2026 return from the 2025 references. No current publication-absence claim is made. Coverage on any one day of a month counts for the whole month.

## Scope and who this is for

In scope: residents and part-year residents filing Form 540 or 540NR for 2026 who cannot tick the full-year coverage box. Out of scope: the federal premium tax credit and Form 8962 (`us-federal-return-assembly`), employer reporting duties on Forms 1094 and 1095 (employers; see the FTB 3853 instructions), and the rest of the return (`ca-540-individual-return`). Penalty figures are owned here; the tax figures are in `ca-income-tax`.

**Year and scope control.** The FTB's 2025 instructions state the MEC mandate for taxable years beginning on or after January 1, 2020. The calculations, codes, thresholds and line maps below, however, are the actual **2025 edition**, not verified 2026 instructions. The 2026 request may be used to collect supported facts and identify missing legal inputs; final 2026 exemption, penalty and transfer outcomes remain non-usable until that year's applicable method is established. Check an unresolved outcome with one of our partner accountants.

## Ask the client first

1. **Establish the actual applicable household, then for each member and each month of the requested year, what coverage did they have** (employer plan, Covered California, Medi-Cal, Medicare Part A, TRICARE, VA, a student plan)? Get Forms 1095-A, 1095-B or 1095-C and supporting coverage records; a plan label alone is not MEC. If a January gap may continue from the preceding year, obtain that earlier coverage history too.
2. **Any month with no coverage: why?** Cost (affordability), a short gap, being abroad, living in another state, a health care sharing ministry, incarceration, a birth or death in the household, a Marketplace hardship or religious exemption with an exemption certificate number (ECN).
3. **Legally established applicable household income and gross income**, filing status, ages and actual dependent/filing requirements. For the 2025 method, MAGI is California AGI plus California tax-exempt interest, adding the MAGI of household members required to file because their income meets the filing threshold, not every voluntary filer. Parent elections on FTB 3803 need the specific worksheet, not double counting.
4. **Who in the household was 18 or older in each month** (an individual turning 18 on the first of a month counts as 18 for that month).
5. **Actual coverage offers and premium assistance.** Obtain the lowest-cost eligible employer offers, salary reductions, wellness incentives, HRA/health-flex and opt-out terms, each part-year period, and independently established premium-assistance eligibility. Federal Form 8962 reconciliation is separate; a Form 1095-A or offer-code label alone does not establish the state exemption.

## The base

### Applicable household and income (2025 procedure)

The applicable household generally includes the responsible filer, a spouse/RDP on a joint return, claimed dependents, and people who **can but are not claimed** as dependents. Exclude a potential dependent properly claimed on another return or claimable by a higher-priority taxpayer under the tie-breaker rules; do not count a person twice. A person who can be claimed as a dependent does not separately file FTB 3853 or owe a separate penalty under these instructions. Actual dependency, priority, joint/RDP and residency classifications must be established, not inferred from an address or bank payment.

Establish household membership **month by month**, including birth, adoption and death. The instructions use full months alive and full months following adoption; if everyone had MEC for every month they were actually a member, the full-year box can apply without FTB 3853. It does not require twelve coverage months for a person who was not a member all year. The detailed code I/J field instructions and their summary-chart qualifications are discussed below.

For 2025, applicable household income starts with the responsible person's California AGI plus California tax-exempt interest. Include the same MAGI for each other applicable member required to file because their income meets the filing threshold; do not add a dependent's MAGI merely because they voluntarily filed. If income is reported through FTB 3803, the 2025 worksheet adds line 1b plus the smaller of line 4 or $2,700 only when line 4 exceeds $1,350; use that coordinated worksheet rather than adding the full child's income twice. The underlying AGI, tax-exempt-interest, filing and parent-election legal classifications remain prerequisites.

## The method, step by step

**Verified 2025 edition only.**

1. **Build the month grid.** For each person, mark each month Z (coverage), an exemption code, or X (no coverage and no exemption). Coverage for at least 1 day in a month counts as coverage for that month.
2. **MEC for all actual membership months?** Under the 2025 instructions, tick the Form 540 line 92 box and stop; FTB 3853 is not filed. If no return is legally required, the household is exempt without filing solely to claim that exemption. If a person files voluntarily, apply the next step; do not infer filing status from income alone.
3. **Part II threshold exemption.** In the 2025 instructions compare applicable household income to the California AGI filing threshold, OR applicable gross income to the California gross-income filing threshold for the actual status/ages/dependents. If either is strictly below its applicable threshold, check Part II when filing; Part III is then unnecessary. Other filing duties and dependent classifications still need their own tests. The two example thresholds below are not a complete filing-requirement chart.
4. **Coverage/exemptions.** Complete one 2025 FTB 3853 for the applicable household where required, with Part I members and Part III monthly Z, X or established exemption codes. Marketplace grants require actual applicable months and ECN information; use the documented pending-application route below, not an automatic refusal for every missing ECN.
5. **Compute the supported 2025 penalty for X months.** If the grid varies or a person turns 18, follow Worksheets A and B rather than a single annual maximum:
   - For each month count only members with neither MEC nor an exemption. Count all adults and half the under-18 count for the flat amount; multiply by $950 and cap that month's annual-equivalent flat amount at $2,850. Add those monthly amounts, divide by 12, and round as Worksheet A directs. The five-person count cap belongs to the **bronze premium**, not the flat child/adult count.
   - Calculate the annual percentage amount using applicable household income less the **gross-income filing threshold** selected in Step 4 of the instructions, times 2.5%, rounded to the nearest dollar. Do not substitute the CA AGI threshold used in the distinct Part II test. If the percentage base is nonpositive but Part II does not clearly settle the exemption, hold the actual outcome: the worksheet's stop instruction and the differently framed Part II thresholds need resolution; do not simply charge the flat amount or award zero from this Guide.
   - In each month with an X, compare that month's annual-equivalent flat amount with the annual percentage amount and take the larger. Months without an X contribute zero. Sum the monthly larger amounts and divide by 12 under Worksheet B. Taking one maximum AFTER averaging the year can give a different, wrong result when the household grid changes.
   - The bronze cap is $377 times the sum, across months, of the number of X members capped at five **in each month**. For a constant uncovered full-year household the published caps are $4,524 / $9,048 / $13,572 / $18,096 / $22,620 for one / two / three / four / five-or-more people.
   - The penalty is the smaller of the supported monthly-comparison result and the bronze cap. Preserve precision until the worksheet's stated rounding step. A fractional final transfer whose same-year rounding/field treatment is unresolved remains held; do not invent a rounding convention or a 2026 field.
6. **Report only a supported 2025 result.** The 2025 map is Form 540 line 92 (Form 540NR line 91; 540 2EZ line 27). Form 540 lines 95/96 net it against the payment balance. Actual 2026 fields, amounts and final transfer are unverified and must not be copied from this map.

## Rates, bands and thresholds

| Item | Figure (tax year 2025 ONLY) | Conditions | Source |
| --- | --- | --- | --- |
| Flat amount per adult | $950 | Each person at least 18; Step 2 line 1 | [2025 FTB 3853 instructions](https://www.ftb.ca.gov/forms/2025/2025-3853-instructions.pdf) |
| Flat amount per child | $475 | Each person under 18; Step 2 line 2 | same |
| Flat amount cap | $2,850 | Published Step 2 line 4; $2,850 is three times $950 as a numeric comparison, not a new reading of the statute | [2025 FTB 3853 instructions](https://www.ftb.ca.gov/forms/2025/2025-3853-instructions.pdf) |
| Percentage amount | 2.5% of applicable household income over the filing threshold | Step 4 line 5 | same |
| Bronze premium cap | $377 per individual per month; $4,524 (1 person), $9,048 (2), $13,572 (3), $18,096 (4), $22,620 (5 or more) for the year | Step 5 | [2025 FTB 3853 instructions](https://www.ftb.ca.gov/forms/2025/2025-3853-instructions.pdf) |
| Affordability exemption | Required contribution more than 7.28% of household income | Codes A and B | same |
| Short coverage gap | 3 continuous months or less; only the first gap in the year | Code C | same |
| Filing threshold, single or head of household under 65, no dependents | Gross income $22,941; California AGI $18,353 | Do I Have to File chart | same |
| Filing threshold, joint, both under 65, 2 or more dependents | Gross income $73,595 | same | same |

## Affordability (2025 only)

**Code A.** The strict test is required contribution **more than** 7.28% of the appropriate household income, not equal to it. Employer-plan eligibility for any day makes the employer route applicable for that month. For this test add back excluded salary-reduction premiums paid from wages of the members whose MAGI is included in household income. An employee's required cost is the lowest-cost eligible **self-only** offer, including salary reduction; a related nonemployee uses the lowest eligible offer covering the listed, eligible household members who cannot be claimed elsewhere and have no other exemption. Do not use the worker's self-only cost for every family member.

Test separately when employment or required cost changes. The published annualization is period required contribution divided by the number of full months in that period, times 12. Actual period/cost inputs and a valid nonzero full-month denominator are required; do not invent partial-month or zero-denominator treatment. Adjust the offer as the 2025 instructions require: tobacco-only wellness conditions are treated as satisfied; conditions involving other factors as not satisfied. An HRA that can pay premiums reduces the required cost by the offered/contributed amount only with the stated timely information before enrollment choice. Qualifying medical-only health-flex contributions reduce it; cash/taxable or nonmedical flex does not. Add an opt-out payment; where conditions beyond declining coverage apply, add it only if meeting those conditions can be demonstrated.

Without employer-plan eligibility, use the lowest-cost bronze plan covering the listed, non-claimable-elsewhere, non-employer-eligible household members without another exemption, **less the maximum premium assistance they could claim**, not just assistance actually received. Actual assistance, Medi-Cal or other MEC eligibility must be legally established; the full federal/Marketplace credit calculation and unresolved classifications are not awarded here. Hold an unresolved required-contribution input rather than treating the gross premium as the answer.

**Code B.** The 2025 detailed instructions allow the eligible listed members who cannot be claimed elsewhere to claim the exemption for the whole year if, for at least one month, ALL THREE hold: two or more members' self-only employer costs are individually no more than 7.28% of household income; the cost of employer coverage in which those members could enroll exceeds that percentage; AND their combined self-only costs exceed it. Do not grant B from the combined-cost condition alone or invent a cost where the legally applicable offer is unresolved.

## Boundary and exception table (2025 codes)

| Code | Exemption | Granted by | Source |
| --- | --- | --- | --- |
| (none, Part II) | Applicable household income or gross income below the filing threshold | Tax return | [2025 FTB 3853 instructions](https://www.ftb.ca.gov/forms/2025/2025-3853-instructions.pdf) |
| A | Coverage unaffordable: required contribution more than 7.28% of household income | Tax return | same |
| B | Aggregate self-only employer coverage: ALL THREE conditions in the 2025 affordability method above, not combined cost alone; the detailed route can cover the full year from one qualifying month | Tax return | same |
| C | Short coverage gap of 3 continuous months or less (first gap only) | Tax return | same |
| D | US citizen OR resident alien meeting 330 full days in a consecutive 12-month foreign period: only tax-year months included in that period; US citizen bona fide resident abroad for an uninterrupted period including the whole tax year; bona fide US-territory resident; or a non-US-citizen/non-national not lawfully present for the month. Actual legal status and day/residency tests must be established | Tax return | same |
| E | Non-resident or part-year resident: a bona fide resident of another state for that month | Tax return | same |
| F | Member of a legally qualifying tax-exempt health care sharing ministry, with common ethical/religious beliefs and continuous sharing of medical expenses by it or its predecessor since December 31, 1999, including after members develop conditions; not any provider using that name | Tax return | same |
| G | At least one day in the month as a member of a federally recognized Indian tribe, including an ANCSA Corporation Shareholder (regional or village), OR actual eligibility that month for services through an Indian health care provider or the Indian Health Service. A tribe or ancestry label alone does not establish this exemption | Tax return | same |
| H | Incarceration after disposition of charges | Tax return | same |
| I | Birth/adoption: detailed 2025 instructions permit months before AND including the joining month where FTB 3853 is required. If all actual members are covered for their membership months, use the full-year box instead. The summary chart adds an another-member coverage/exemption qualification; if that difference affects an actual code transfer, hold that transfer rather than invent a penalty for a nonmember month | Tax return | same |
| J | Death: the detailed instructions and example include the death month AND following months; the summary chart only says after. Build the actual full-month household first, and follow the detailed 2025 administrative route where applicable. An unresolved conflict affecting an actual field remains held; do not charge a nonmember month by default | Tax return | same |
| K | General hardship | Marketplace (ECN) | same |
| L | Recognized religious sect | Marketplace (ECN) | same |
| M | Unaffordable based on projected income | Marketplace (ECN) | same |
| N | Limited or restricted-scope Medi-Cal, or Share-of-Cost Medi-Cal while the share of cost was not met | Tax return | same |

**Monthly and Marketplace rules.** A coverage exemption granted for less than a full year generally covers a month if eligible for at least one day; a Marketplace grant must actually cover the months reported. If granted but the ECN is unknown, obtain it from the Marketplace. If the application has not been processed when filing, the 2025 instructions allow “pending” in ECN1, leaving ECN2/3 blank. That is a filing route, not a final exemption award: denial can lead to collection or an amended return. Religious-sect grants generally continue unless eligibility changes, but a grant made before age 21 ends on the last day of the first full month after the 21st birthday and requires reapplication thereafter. Do not infer permanent relief from an old number.

**Gap control.** Count a continuous gap entering 2025 from 2024 with its 2024 months. If there is more than one short gap, only the first short gap qualifies; no gap longer than three months is made exempt merely by taking its first three. The situations below assume the stated first qualifying gap and no preceding-year continuation unless stated otherwise. Actual unusual multi-gap or residency qualifications must be established before awarding C.

| Situation | Treatment |
| --- | --- |
| Gap of exactly 3 months (January to March) | Exempt under code C for all 3 months |
| Gap of 4 months (January to April) | Not exempt for any of the 4 months |
| Two gaps (February and March, then October and November) | Only February and March are exempt; October and November are penalty months |
| Coverage ended April 5 and resumed July 25 | April and July count as covered (at least 1 day); May and June are the gap, 2 months, code C |
| Qualifying health care sharing ministry only | Not MEC; exemption F applies only for months of actual membership in a ministry meeting all the legal conditions above. An unverified ministry label does not award it |
| Short-term or dental-only plan | Dental-only/other excepted-benefit coverage is not MEC. A short-term label needs its actual legal coverage classification, not an assumed Z or exemption; hold that classification if unproved |
| Medi-Cal for part of the year | Full-scope Medi-Cal is MEC; limited-scope or unmet share-of-cost months take code N |
| High income, no coverage | The 2.5% amount usually exceeds the flat amount; the bronze cap is the ceiling |
| 1095 form not received | Establish supported actual coverage months from available insurer/employer records. Missing paperwork alone is neither X nor Z and gives no automatic filing extension; do not invent coverage or an exemption |

### Red flags to raise with the client

| Flag | Why it matters |
| --- | --- |
| Ticking the full-year box without supported actual membership/coverage months | The test is actual coverage for membership months, not the mere presence or absence of a 1095; an unsupported tick can hide a penalty |
| Dependent/priority status unresolved | Include can-but-not-claimed dependents unless properly claimed elsewhere or a higher-priority claimant applies; do not assign duplicate responsibility or infer the answer solely from who happened to claim first |
| Turning 18 during the year | Use each month's age class. A birthday on the first day counts as 18 for that entire month; do not automatically shift every mid-month birthday to the adult amount for that month |

## Worked cases

**2025 illustrations only.** Both original financial cases/checks are preserved. Stipulate a required responsible filer not claimable elsewhere, legally established income and threshold selection, no Part II exemption, stable household membership/age classes, and no other applicable relief. The family has coverage in the other six months, both adults are under 65, and the October-enrollment alternative is its first qualifying short gap with no preceding-year continuation. These are illustration assumptions, not facts about an actual taxpayer or permission to reuse amounts for 2026.

### Case 1: single filer, no coverage all year

A single filer under 65 with no dependents had no coverage and no exemption for any month. Applicable household income is $80,000; the filing threshold is $22,941. Flat amount $950. Percentage amount: ($80,000 less $22,941) times 2.5% = $1,426 (rounded). The larger is $1,426, below the $4,524 bronze cap. Penalty $1,426 on Form 540 line 92 (tax-year 2025 illustration only; no 2026 result).

```oa-check
name: CA FTB 3853 single uncovered all year (2025 amounts)
inputs:
  income: 80000
  threshold: 22941
  adults: 1
  children: 0
  bronze_year: 4524
steps:
  - flat: min(adults * 950 + children * 475, 2850)
  - pct: round((income - threshold) * 0.025, 0)
  - larger: max(flat, pct)
  - penalty: min(larger, bronze_year)
expected:
  flat: 950
  pct: 1426
  larger: 1426
  penalty: 1426
```

### Case 2: family of four, uncovered 6 months, and whether a short gap would have helped (decision)

A married couple filing jointly with two children under 18 had no coverage for July to December (6 months, more than 3, so no code C). Household income is $150,000; the filing threshold for a joint return with 2 or more dependents is $73,595. Annual flat amount: 2 x $950 + 2 x $475 = $2,850, at the cap. Annual percentage amount: ($150,000 less $73,595) x 2.5% = $1,910. The larger is $2,850; for 6 months it is $1,425, against a bronze cap of $377 x 4 people x 6 months = $9,048. Penalty $1,425. Had they enrolled from October, the gap would have been July to September, 3 months, all exempt under code C: penalty nil.

```oa-check
name: CA FTB 3853 family of four, 6 uncovered months against a 3-month gap (2025 amounts)
inputs:
  income: 150000
  threshold: 73595
  adults: 2
  children: 2
  months: 6
  people: 4
steps:
  - flat: min(adults * 950 + children * 475, 2850)
  - pct: round((income - threshold) * 0.025, 0)
  - annual: max(flat, pct)
  - part_year: annual * months / 12
  - bronze_cap: 377 * people * months
  - penalty: min(part_year, bronze_cap)
  - penalty_if_3_month_gap: 0
  - saving: penalty - penalty_if_3_month_gap
expected:
  flat: 2850
  pct: 1910
  annual: 2850
  part_year: 1425
  bronze_cap: 9048
  penalty: 1425
  saving: 1425
```

## When to refuse or refer

- Hold affordability where the applicable offer, contribution adjustments, assistance or legal eligibility remains unresolved. Use the supported 2025 method above for established inputs; do not infer the required cost from a 1095 offer/safe-harbor code or an unverified line reference. Check an unresolved point with one of our partner accountants.
- For K/L/M distinguish an actual pending application, an unknown number for a granted exemption, and no application/grant. Apply the documented 2025 pending route only to a real pending application; it does not prove eligibility. Check an unresolved grant/status with one of our partner accountants.
- Refer part-year residents where the residency date itself is in doubt (`ca-residency-leaving-california`).
- Do not state an actual 2026 exemption, amount or line transfer as final unless its applicable 2026 authority is established. This is a verification hold, not a current claim that instructions are unpublished. The statutory base/indexing, conflicting field instructions, nonpositive-percentage/Part II interaction, unusual partial-period annualization and unresolved fractional final-transfer treatment are also non-usable here where material; check the affected result with one of our partner accountants.

## Deadlines and filing

### Filing and payment

| Step | Where | Source |
| --- | --- | --- |
| Full-year coverage | Tick the box on Form 540 line 92; no FTB 3853 | [2025 Form 540](https://www.ftb.ca.gov/forms/2025/2025-540.pdf) |
| Not eligible for the full-year box | Apply the actual filing/dependent/Part II gates; file the required 2025 FTB 3853 parts/worksheets rather than invariably demanding all parts | [2025 FTB 3853 instructions](https://www.ftb.ca.gov/forms/2025/2025-3853-instructions.pdf) |
| Penalty | Form 540 line 92 (540NR line 91; 540 2EZ line 27); netted on lines 95 and 96 of Form 540 | same |
| Due | Ordinary 2026 calendar-year income-tax return date is April 15, 2027; that does not verify a 2026 penalty or field. The supported 2025 example belongs to the 2025 return, whose ordinary filing date is April 15, 2026. Actual payment/extension or special-relief outcomes require the established return method | `ca-540-individual-return`; [2025 Form 540 instructions](https://www.ftb.ca.gov/forms/2025/2025-540-instructions.html) |

## Penalties and interest

The supported historical mandate-penalty calculation is above. Separate late-filing or late-payment penalties and interest have not been established here; hold the dependent outcome and check it with one of our partner accountants.

## Cross-border points

Codes D and E require the actual legal citizenship, presence, residency or other-state classification described in the boundary table. A foreign plan label alone is insufficient. No treaty result or actual 2026 exemption is awarded here.

## Completion checklist

- [ ] Month grid built for every household member from 1095 forms or records.
- [ ] Filing-threshold exemption tested first (Part II).
- [ ] Actual household membership and each uncovered month tested under the established same-year codes, including preceding-year gap history and the applicable first-short-gap rule.
- [ ] Monthly flat/percentage comparisons and the separate five-person bronze cap computed using the actual grid; prescribed rounding only, with unresolved transfer treatment held.
- [ ] Supported same-year box/penalty and only the required form parts entered; no actual transfer from an unresolved year, status, code, threshold or precision assumption.
- [ ] Every 2025 amount/code/field remains labelled 2025 only; actual 2026 values require their own verified authority, not a publication-absence assumption.

## Mistakes to avoid

- **11 December 2026:** Claimed dependents are not the whole household test. Check pending Marketplace status, birth/death membership and birthday timing, count a continuing prior-year gap, and compare the penalty month by month when the grid changes. A 2025 amount or code is never a 2026 fallback.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| 2025 Instructions for form FTB 3853 (REV 03-26). Read for the exemption chart (codes A to N, 7.28%), the short gap rules, Step 2 ($950, $475, $2,850), Step 4 (2.5%), Step 5 ($377 and the household caps), the penalty worksheet and the Do I Have to File chart. | https://www.ftb.ca.gov/forms/2025/2025-3853-instructions.pdf | 2026-11-13 |
| 2025 Form 540. Read for lines 92, 95 and 96. | https://www.ftb.ca.gov/forms/2025/2025-540.pdf | 2026-11-13 |
| R&TC 61015 (California Legislative Information, through Firecrawl). Read for (a) the lesser-of rule and bronze premium, (b) the greater-of rule and 2.5%, (c) $695 and the half rate for children, (d) indexing. | https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=61015 | 2026-11-13 |

| Additional actual 11 December reads: 2025 FTB 3853 selected complete operative scopes for definitions, monthly procedure, offers/adjustments, pending exemptions, codes and worksheets; not a new 2026 map or a claim that all 19 pages were read. | https://www.ftb.ca.gov/forms/2025/2025-3853-instructions.pdf | 2026-12-11 |
| Additional actual 11 December 2025 Form 540 field/payment-balance scope and its own line 92 instructions; no embedded Schedule CA instructions or whole-return re-audit. | https://www.ftb.ca.gov/forms/2025/2025-540.pdf ; https://www.ftb.ca.gov/forms/2025/2025-540-instructions.html | 2026-12-11 |

Not yet confirmed: actual 2026 flat amounts/cap, bronze premium, affordability percentage, filing thresholds, exemption/code applicability and final field mapping. Do not use a 2025 value or map to complete that return; check this point with one of our partner accountants. No current publication-absence claim is made. The official search supplied no complete actual 2026 instructions body; draft-index snippets were not adopted or opened because that index has an existing refusal record.

**Non-usable statutory reference.** The original recorded base was $695, children half, indexed after 2019 under R&TC 61015. Its operative body was not read here: the original citation returned a tool-only InternalError on 11 December, with no HTTP status or publisher denial supplied. That reference is preserved as unverified, not used to derive a 2025 or 2026 amount. No alias, containing-code, format or consumer repair was attempted. The independently cited 2025 instructions were read for their own actual year; they are not a recovery of the unread statute.

**Material procedure holds.** Do not invent an actual household/priority/residency classification, premium-assistance or special-plan eligibility, an unresolved I/J code transfer, the nonpositive-percentage/Part II interaction, a zero-full-month annualization denominator, or an unsupported fractional final-transfer rule. Use the actual applicable source/form or hold the dependent outcome; check this point with one of our partner accountants. None is cleared merely by a client supplying an amount or a plan label.
