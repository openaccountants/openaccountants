---
name: us-net-operating-loss-172
description: "Compute a US federal net operating loss for tax year 2026 under section 172, for individuals and for C corporations. Covers the 80 percent of taxable income limit on post-2017 losses used in a year after 2020, the indefinite carryforward, the two-year farming-loss carryback and the waiver election, and the excess business loss under section 461(l) (USD 256,000, or USD 512,000 on a joint return) which is carried forward as an NOL. Partnerships and S corporations do not have their own NOL. Trigger on \"net operating loss\", \"NOL\", \"section 172\", \"Form 172\", \"Form 1045\", \"excess business loss\", \"Form 461\", \"farming loss carryback\"."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-net-operating-loss-172"
  jurisdiction: "US"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# US net operating loss under section 172, tax year 2026

> **Source-cited draft.** Built from 26 U.S.C. 172, the Instructions for Form 172 (revised December 2024), Rev. Proc. 2025-32, and Public Law 119-21 section 70601, read on 2026-11-13. No accountant has reviewed it. All outputs must be reviewed by a qualified tax professional before filing.

**Answer first.** An ordinary loss arising in a tax year beginning after 31 December 2020 generally cannot be carried back; farming losses and the separate non-life-insurance rule below are exceptions. It carries forward indefinitely. In a year after 2020, the deduction for losses that arose after 2017 is limited to 80 percent of taxable income computed without the NOL deduction and without the section 199A and section 250 deductions. A farming loss can be carried back two years, and the taxpayer can waive that carryback. For a noncorporate taxpayer, a 2026 business loss larger than USD 256,000 (USD 512,000 on a joint return) is an excess business loss. The excess is disallowed in 2026 and carried forward as an NOL.

## Scope and who this is for

In scope: a net operating loss of an individual, an estate, a trust, or a C corporation for a loss year beginning in 2026, and the deduction in 2026 for an NOL carried to 2026. That includes the 80 percent limit, the farming carryback, and the section 461(l) excess business loss of a noncorporate taxpayer.

Out of scope, and where it goes:

| Topic | Skill |
| --- | --- |
| The qualified business income deduction that section 172(d)(8) removes when the NOL is computed | `us-qbi-deduction` |
| The corporate return the NOL deduction is claimed on | `us-form-1120-c-corp` |
| A section 382 ownership change, which can limit how much of a corporate NOL is used each year | refer; this skill does not compute the section 382 limit |
| State NOL rules, which often do not follow section 172 | the state's income tax skill |

## Ask the client first

Use the available client records and prior returns first; ask only for the specific missing facts below.

1. **Who had the loss.** Individual (and filing status), estate, trust, or C corporation. A partnership or an S corporation does not carry its own NOL. The partner or shareholder uses their share.
2. **The loss year's beginning and ending dates,** and whether any of it is a farming loss. An ordinary nonfarm loss from a tax year beginning after 2020 has no carryback; non-life insurers have the separate rule below.
3. **Other income in the loss year.** Nonbusiness income and deductions, separately classified business/nonbusiness capital gains/losses, and any section 1202 exclusion. These change the NOL of an individual.
4. **What is already carried in.** Pre-2018 NOLs (the 20 taxable years following the loss year, no 80 percent limit) and post-2017 NOLs, each year's remaining amount, and the order they arose.
5. **For a noncorporate taxpayer,** total business income and total business deductions for 2026, after all applicable upstream deductibility limits, then the at-risk and passive-loss limits. Do not treat an unestablished allowable owner loss as zero or as automatically deductible. This is the excess business loss test.
6. **For a farmer who wants the carryback,** whether they will waive it. The ordinary waiver deadline is the loss-year return due date including extensions; qualified six-month relief is described below. An effective election is irrevocable.

## The method, step by step

### Rates, bands and thresholds

| Item | Amount | Who it applies to | Source |
| --- | --- | --- | --- |
| Deduction for post-2017 NOLs in a year beginning after 2020 | 80 percent of taxable income computed without the NOL deduction and without sections 199A and 250, after pre-2018 NOLs | Individuals and C corporations. Losses that arose before 2018 are not in this 80 percent cap | [26 U.S.C. 172(a)(2)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVI-sec172.htm) |
| Carryforward of a loss arising after 2017 | Indefinite, until used | Ordinary taxpayers; non-life insurers have the separate 20-year rule below. A loss from a tax year beginning before 2018 carries to each of the 20 following taxable years | same |
| Carryback of an ordinary loss from a tax year beginning after 2020 | None, except a farming loss; non-life-insurance exception below | A farming loss carries back 2 years. The taxpayer may waive by the loss-year due date including extensions; qualified six-month relief below | [26 U.S.C. 172(b)(1)(B)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVI-sec172.htm) |
| Insurance company other than life | The 80 percent cap does not apply. Carryback 2 years and carryforward 20 years | An insurance company as defined in section 816(a), other than a life insurance company | [26 U.S.C. 172(f)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVI-sec172.htm) |
| Excess business loss threshold, 2026, other than a joint return | USD 256,000 | Noncorporate taxpayers. At-risk and passive-loss limits apply first | [Rev. Proc. 2025-32](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Excess business loss threshold, 2026, joint return | USD 512,000 | Married filing jointly | same |
| Form 1045 deadline | On or after the day the loss-year return is filed, and not later than one year after the end of the loss year | An individual, estate, or trust carrying a farming loss back and wanting a tentative refund | [Instructions for Form 172](https://www.irs.gov/instructions/i172) |

Section 461(l) is in force for 2026. Public Law 119-21 section 70601(a) removes the old expiration date for taxable years beginning after 31 December 2026. The 2026 dollar amounts above already reflect the inflation adjustment in section 70601(b), which applies to years beginning after 31 December 2025.

### Figure the 2026 NOL

An NOL is the excess of the deductions allowed for the year over gross income, after the modifications in section 172(d). Source: [26 U.S.C. 172(c) and (d)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVI-sec172.htm) and [Instructions for Form 172](https://www.irs.gov/instructions/i172).

1. **Individuals, estates, and trusts use Form 172, Part I.** Do not deduct an NOL from another year. Use Form 172's separate nonbusiness/business capital-loss limits, not simply the return's net capital-loss amount, and add back any section 1202 exclusion. Do not deduct personal exemptions. Allow nonbusiness deductions only up to nonbusiness income. Only an otherwise allowable casualty/theft deduction under section 165(c)(2) or (3) is treated as business for this modification; this does not create a deduction for a nondeductible personal loss. A section 404 contribution for a self-employed individual is treated as nonbusiness under 172(d)(4)(D). A section 199A deduction is not allowed. A section 250 deduction is not allowed.
2. **Apply the excess business loss before the NOL of a noncorporate taxpayer.** Combine allowable trade/business items from the applicable Schedules C, F, E, D and Form 4797, after upstream deductibility, at-risk and passive limits. For this test exclude NOL and section 199A deductions and all employee-service deductions, income and gains. Capital-loss deductions are excluded; count capital gains only up to the lesser of trade/business capital gain net income or overall capital gain net income. These EBL exclusions differ from Form 172, whose NOL business-income classification includes wages and unemployment compensation. The excess over business income/gains plus the 2026 threshold (USD 256,000, or USD 512,000 on a joint return) is disallowed in 2026 and carried forward as an NOL, not carried back. Report the positive EBL adjustment on the filer's applicable return; final 2026 box numbers are not certified here. See [IRS Form 461 definitions/ordering](https://www.irs.gov/instructions/i461) and [2026 threshold](https://www.irs.gov/irb/2025-45_IRB). The 2025 instructions' 313,000/626,000 amounts are not used for 2026.
3. **The loss that remains** after step 2, computed with the step 1 modifications, is the 2026 NOL. For an ordinary nonfarming loss, carry it forward only; non-life insurers have the separate rule below. For a farmer, split out the farming loss: the smaller of the actual NOL and the separate NOL computed from farming income/deductions only, with applicable limitations. Where farming and nonfarming business losses exceed the EBL threshold, allocate that threshold to farming losses first to the extent there is an NOL; no disallowed EBL is carried back. Only the farming loss can be carried back.
4. **C corporations** use the same section 172(a) and (b) rules. For a C corporation exclude the NOL deduction and sections 199A/250 deductions; compute the sections 243/245 dividends-received deductions without section 246(b). Do not apply the noncorporate-only capital/nonbusiness modifications to a C corporation. A partnership or S corporation does not take an NOL deduction. Each owner uses its actually allowable share in its own taxpayer-level NOL computation. Individuals, estates and trusts use Form 172; a corporate partner uses the corporate computation, not Form 172.
5. **Carry a farming loss back** to the second preceding year first (2024 for a 2026 loss), then 2025, then forward. The statutory waiver relinquishes the entire carryback and is irrevocable. Individuals, estates and trusts ordinarily attach the section 172(b) waiver statement to the original loss-year return by its due date including extensions. If the original return was timely filed without it, the IRS permits an amended-return election within six months of the UNEXTENDED due date, with the statement marked "Filed pursuant to section 301.9100-2". This is not six months after an extended deadline.
Corporations follow their applicable return/election-box or statement procedure; IRS Form 1139 instructions also describe the timely-original/six-month amended-return route. A consolidated group needs its additional required group statement. Do not copy a 2021 checkbox line into an unverified 2026 form. A waiver outside the demonstrated relief conditions or an unestablished group procedure is nonusable. Check this point with one of our partner accountants.

### Use an NOL in 2026, or in a later year

For a tax year beginning after 2020, the ordinary NOL deduction is the statutory sum below. Use a nonnegative excess in step 2; the separate insurance exception follows:

1. Pre-2018 NOLs carried to the year, in full (they are outside the 80 percent cap), plus
2. The smaller of the post-2017 NOLs carried to the year, or 80 percent of the excess (if any; not below zero) of taxable income (computed without the NOL deduction and without sections 199A and 250) over the pre-2018 NOLs in step 1.

Compute the post-2017 limitation for the combined eligible pool, not a separate 80% limit for each vintage. Use the oldest loss first; for section 172(b)(2) the farming portion of a same-year NOL is a separate loss taken after its remaining portion. A pre-2018 amount is not automatically used up merely because it was carried or claimed; compute absorption separately. An individual lists the carryforward as a negative figure on Schedule 1 (Form 1040) and attaches Form 172. An estate or trust uses Form 1041. Source: [26 U.S.C. 172(a)(2)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVI-sec172.htm).

**What is left to carry on.** For each loss vintage, use section 172(b)(2): carry first to the earliest legally available year; compute that year's taxable income with section 172(d) modifications OTHER THAN (d)(1), (4) and (5), and exclude the loss being measured and all later NOLs from the NOL deduction. Floor modified taxable income at zero. For a use year beginning after 2020, subtract 20% of the section 172(a)(2)(B)(ii) excess (the base before its 80% multiplier). Earlier NOLs and the full statutory excess must be reconciled; do not apply 80% independently to each remaining-vintage balance.

Noncorporate Form 172 Part II supplies the capital-loss/section 1202 and AGI-sensitive adjustments; apply the statute's 20% absorption reduction and attach the required limitation computation rather than treating an old form's unadjusted line difference as the whole rule. Only where all other modifications are zero, no earlier loss affects the calculation, and there is no pre-2018 NOL does absorption simplify to 80% of that input income, limited to the available loss. Non-life insurers do not apply section 172(b)(2)(C). Carry unused amounts forward under their own remaining life. Use each affected year's law under 172(e).

**Insurance companies other than life** deduct the sum of the carrybacks and carryovers, with no 80 percent cap, under section 172(f).

### Boundary and exception table

| Situation | Result |
| --- | --- |
| Ordinary loss year beginning after 2020, not a farming loss | No carryback; ordinary post-2017 carryforward until used. Non-life-insurance exception below |
| Farming loss | Two-year carryback of the farming portion only, unless a valid waiver is made by the ordinary deadline or demonstrated late-relief route |
| Pre-2018 NOL still alive | Allowed in full, ahead of the 80 percent computation. Twenty-year life, not indefinite |
| Post-2017 NOL used in a year after 2020 | Capped at 80 percent of the taxable-income base above |
| Excess business loss | Disallowed this year and carried forward as an NOL. Not a carryback |
| Partnership or S corporation | No entity-level NOL. The owner computes their own |
| Insurance company other than life | No 80 percent cap. Two-year carryback and 20-year carryforward |
| Married filing status changed across the loss year and the use year | NOL ownership, eligible-income/refund allocation and separate/joint computations need the specific Form 172 rules. An unestablished allocation is nonusable; do not give one spouse the whole joint amount. Check this point with one of our partner accountants. |

## Worked cases

**Case 1, a decision: carry a farming loss back, or waive it?** A single farmer has a 2026 NOL of USD 20,000, all of it a farming loss. The loss is under the USD 256,000 excess business loss threshold, so section 461(l) does not disallow any of it. Taxable income in 2024, computed without an NOL deduction and without sections 199A and 250, is USD 100,000. Assume no further statutory absorption/AGI-sensitive adjustment. There is no pre-2018 NOL.

Carried back, the 2024 deduction is the smaller of USD 20,000 and 80 percent of USD 100,000. That is USD 20,000. Nothing is left to carry forward. Waived, the 2024 deduction from this loss is zero, and the whole USD 20,000 carries forward until it is used. The ordinary waiver route is the original 2026 return by its due date including extensions; qualified timely-return/six-month relief is described above. Absent a valid waiver, the statutory carryback applies. These inputs establish deductions, not which election produces the greatest tax saving. The tax in 2024 is recomputed with the USD 20,000 deduction; this skill stops at the deduction.

```oa-check
name: Farming loss, carry back or waive (2026 loss)
inputs:
  farming_nol: 20000
  income_2024: 100000
steps:
  - limit_2024: income_2024 * 0.80
  - deduction_if_carried_back: min(farming_nol, limit_2024)
  - deduction_if_waived: 0
  - carryforward_if_carried_back: farming_nol - deduction_if_carried_back
  - carryforward_if_waived: farming_nol
expected:
  deduction_if_carried_back: 20000.00
  deduction_if_waived: 0.00
  carryforward_if_carried_back: 0.00
  carryforward_if_waived: 20000.00
```

**Case 2, excess business loss, then the 80 percent limit.** A single filer has one 2026 Schedule C loss of USD 400,000 and no other income. The excess business loss is USD 400,000 minus USD 256,000 = USD 144,000. That USD 144,000 is disallowed in 2026 and is an NOL carryover to 2027. The remaining USD 256,000 is a 2026 NOL. It is not a farming loss, so it cannot be carried back. The total carried to 2027 is USD 400,000.

In 2027, taxable income computed without the NOL deduction and without sections 199A and 250 is USD 200,000. There is no pre-2018 NOL. This is a hypothetical 2027 use-year computation under the currently stated rule, not certification of a 2027 filing form or all future law. Assume no other modified-taxable-income adjustment. The 2027 deduction is the smaller of USD 400,000 and 80 percent of USD 200,000, which is USD 160,000. Section 172(b)(2)(C) absorbs the same USD 160,000 (taxable income reduced by 20 percent of that income). The carryover to 2028 is USD 240,000.

```oa-check
name: Excess business loss and the 80 percent limit
inputs:
  business_loss: 400000
  threshold: 256000
  later_income: 200000
steps:
  - excess_business_loss: business_loss - threshold
  - allowed_loss: threshold
  - carry_to_next_year: excess_business_loss + allowed_loss
  - limit_80: later_income * 0.80
  - deduction: min(carry_to_next_year, limit_80)
  - absorbed: later_income - later_income * 0.20
  - still_carried: carry_to_next_year - absorbed
expected:
  excess_business_loss: 144000.00
  carry_to_next_year: 400000.00
  deduction: 160000.00
  still_carried: 240000.00
```

## When to refuse or refer

| Code | Situation | Action |
| --- | --- | --- |
| R-172-382 | A C corporation had an ownership change | The ordinary amount is not a usable corporate deduction until the section 382 limitation is established. This Guide does not compute it. Check this point with one of our partner accountants. |
| R-172-REIT | The taxpayer is a REIT | Section172(d)(6)special computation is nonusable here. Check this point with one of our partner accountants. |
| R-172-LIFE | Life insurance company | Do not use the non-life exception for a life insurer; its unverified result is nonusable. Check this point with one of our partner accountants. |
| R-172-MARITAL | Filing status is not the same in the loss year and the year of use | Specific NOL ownership, income/refund allocation and separate/joint steps must be established. An unverified allocation is nonusable; do not give one spouse the whole joint NOL. Check this point with one of our partner accountants. |
| R-172-ENTITY | The question is an S corporation's or a partnership's own NOL | There is none. Compute the owner's NOL |
| R-172-STATE | A state return | Do not use a federal result as the state result. An unverified state outcome is nonusable. Check this point with one of our partner accountants. |

## Filing and payment

Individuals, estates, and trusts figure the NOL on Form 172. A carryforward is a negative amount on Schedule 1 (Form 1040), or on Form 1041 for an estate or trust, with Form 172 attached. A C corporation takes the deduction allowed by section 172 on its income tax return. The 2026 Form 1120 line for that deduction was not confirmed for this skill; see `us-form-1120-c-corp`.

For an individual with an eligible farming carryback, the tentative route is Form 1045 or the amended route Form 1040-X. Estates/trusts can use Form 1045; otherwise use an amended Form 1041 for EACH carryback year, not Form 1040-X. Form 1045 is generally filed on/after the loss-year return and within one year after the loss-year end. It is not a claim for credit/refund; preserve the amended-claim deadline if the application is disallowed. The individual amended carryback claim is generally due within three years after the loss-year return due date including extensions. A filing does not extend the statutory two-year carryback reach. Attach Form 172 for each applicable NOL. An excessive tentative refund may be assessed/collected immediately.

A corporation instead uses Form 1139 for an eligible tentative refund, or Form 1120-X/the appropriate amended corporate return. Form 1139 is generally due within 12 months after the loss-year end, and the corporation must have filed its income-tax return no later than its 1139 filing. IRS Form 1139 instructions describe the general amended-claim period as three years after the loss-year return was due (or, if later, filed). Confirm the actual claim statute, extensions and any disaster relief before giving a final last day; an unverified claim deadline is nonusable. Check this point with one of our partner accountants.

The return is filed in the filer's ordinary way. The carryback refund, if Form 1045 is used, is a tentative adjustment of the earlier year, not a final assessment.

Keep a loss-vintage rollforward with the originating return, allowable amount, farming/nonfarming/EBL portions, elections, previous-year absorption and expiry. Reconstruct older carryback history using each affected year's law, not these 2026 rules; an unverified opening balance and its dependent deduction are nonusable. Check this point with one of our partner accountants.

## Completion checklist

- Loss year identified, and farming loss split from any nonfarm loss.
- Section 172(d) modifications applied before the NOL is treated as final.
- Excess business loss tested for a noncorporate taxpayer, using USD 256,000 or USD 512,000.
- Post-2017 losses capped at 80 percent. Pre-2018 losses not put under that cap.
- Carryover reduced only by the absorbed amount under section 172(b)(2), including the 20 percent reduction.
- Farming waiver uses the ordinary timely procedure or evidenced six-month relief, and any required corporate/group statement; no unverified late waiver is assumed.
- Use taxpayer-appropriate Form 172/1045/1041/1139/amended-return routes and actual deadlines. Keep a vintage-by-vintage absorption/carryover worksheet; a filed or claimed amount is not automatically used up.

## Sources

The table preserves the original 13 November read records. On 30 November, the operative 172 clauses, the IRS instructions and the specified 70601/2026 threshold passages were actually read. The 2025 Form 461 instructions support definitions/ordering, not their 313,000/626,000 dollar figures for 2026. Generic Form 172 instructions are revised 12/2024; no specific 2026 final return field is certified merely from that revision.


| Source | URL | Read on |
| --- | --- | --- |
| 26 U.S.C. 172 (govinfo, United States Code 2024). Read for (a)(2) the 80 percent limit, (b) the indefinite carryforward and the 2-year farming carryback, (b)(2)(C) the 20 percent absorption reduction, (d) the modifications, and (f) non-life insurance companies. | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVI-sec172.htm | 2026-11-13 |
| Instructions for Form 172 (December 2024). Read for who files, the 80 percent limit, farming losses, the waiver statement, Form 1045 timing, Schedule 1 reporting, and the excess business loss worksheet. | https://www.irs.gov/instructions/i172 | 2026-11-13 |
| Rev. Proc. 2025-32. Read for section 4.31: the section 461(l) amount for 2026 is $256,000 ($512,000 for joint returns). | https://www.irs.gov/pub/irs-drop/rp-25-32.pdf | 2026-11-13 |
| Public Law 119-21, section 70601. Read for making section 461(l) permanent for years beginning after 31 December 2026, and for the inflation-base change that applies to years beginning after 31 December 2025. | https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm | 2026-11-13 |
| IRS Instructions for Form 461(2025): employee exclusion, capital items, ordering, mixed farming allocation. Its 2025 amounts are not used for 2026. | https://www.irs.gov/instructions/i461 | 2026-11-30 |
| RevProc 2025-32 section 4.31 and 5.02, official IRB text:2026 threshold and applicability. | https://www.irs.gov/irb/2025-45_IRB | 2026-11-30 |
| IRS Form 1139/current instructions: corporate tentative/amended routes, waiver relief, group statement and filing window. | https://www.irs.gov/instructions/i1139 | 2026-11-30 |

Not yet confirmed: final 2026 Form 461, Schedule 1 and Form 1120 box numbers or tax-year-specific changes to generic Form 172; precise filer deadlines/relief outside the demonstrated rules; special ownership/group/REIT/life-insurance/state and changed-status allocations identified above. Each affected unverified output is nonusable. Check this point with one of our partner accountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-net-operating-loss-172` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-net-operating-loss-172. If neither is available, confirm every figure against the official source pages cited above before relying on it.
