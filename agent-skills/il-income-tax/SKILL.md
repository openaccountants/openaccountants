---
name: il-income-tax
description: "Compute an Illinois resident's 2026 individual income tax on Form IL-1040 for a sole proprietor or single-member LLC owner. Covers the flat 4.95% rate, Illinois base income from federal adjusted gross income with Schedule M additions and subtractions, the 2026 exemption allowance of $2,925 per exemption plus $1,000 for age 65 or blindness, the $250,000 and $500,000 income cut-offs that remove the exemption and the property tax and K-12 credits, the 5% property tax credit, the K-12 education expense credit, the refundable earned income tax credit at 20% of the federal credit, the child tax credit, and the bonus depreciation add-back. Trigger on \"Illinois income tax\", \"IL-1040\", \"Schedule M Illinois\", \"Illinois exemption allowance\", \"Illinois property tax credit\", \"Illinois EITC\". Load us-schedule-c-and-se-computation first for the federal profit."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/il-income-tax"
  jurisdiction: "US-IL"
  tax_year: "2026"
  last_updated: "2026-12-19"
---

# Illinois individual income tax (Form IL-1040), tax year 2026

> **Source-cited draft.** Have a qualified tax professional review the facts and figures before filing.

Use **4.95%** of Illinois net income for the ordinary 2026 estimate. Check federal adjusted gross income (AGI) before counting exemptions or applying property and school credits. [2026 IL-1040-ES](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-es.pdf) and [IDOR exemption rules](https://tax.illinois.gov/questionsandanswers/answer.851.html).

## Scope and who this is for

In scope: a full-year Illinois resident filing Form IL-1040 for tax year 2026 whose business income is a Schedule C sole proprietorship or a single-member LLC disregarded for federal tax, with Schedule M, Schedule ICR (property tax and K-12 credits) and Schedule IL-E/EITC.

Out of scope, and where it goes:

| Topic | Guide |
| --- | --- |
| Federal Schedule C profit and self-employment tax (they set federal adjusted gross income) | `us-schedule-c-and-se-computation` |
| Federal Form 1040 and adjusted gross income | `us-form-1040-individual-return` |
| Illinois estimated payments during 2026 (Form IL-1040-ES) | `il-estimated-tax` |
| Illinois withholding by an employer | `il-payroll` |
| Partnerships, S corporations, corporations, replacement tax, the pass-through entity tax | `il-pprt` |
| Federal bonus depreciation figures | `us-section-179-and-bonus-depreciation` |
| Moving into or out of Illinois, multi-state residency | `us-multi-state-residency-and-allocation` |

The annual return instructions cited here cover 2025. IDOR’s [2026 year-end update](https://tax.illinois.gov/content/dam/soi/en/web/tax/taxprofessionals/forumsandseminars/documents/2026-q4-tew-presentation.pdf) supplies the specific 2026 changes and 2027 dates below. Use them for the return structure, then confirm the final 2026 annual form before filing. In the [2025 instructions](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-instr.pdf) a resident files when required to file federally or when Illinois base income exceeds the exemption allowance.

## Ask the client first

Collect federal filing status, final AGI, spouse and dependent details, age and blindness evidence and whether anyone else can claim the taxpayer. Reconcile Schedule C, bond interest, retirement distributions, prior tax refunds, medical debt relief, depreciation and disposals. Request ownership records, paid real estate bills, school receipts, federal earned credit information, estimates and withholding.

## The method, step by step

### Rates, bands and thresholds

| Item | Amount or rule | Authority |
| --- | --- | --- |
| Ordinary rate | 4.95% for 2026 | [Estimate](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-es.pdf) |
| Per allowable exemption | $2,925 for 2026, $2,850 for 2025 | [Exemptions](https://tax.illinois.gov/questionsandanswers/answer.851.html) |
| Additional age or blindness amount | $1,000 per eligible box for taxpayer or joint spouse | [IDOR](https://tax.illinois.gov/questionsandanswers/answer.851.html) and [Step 4](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/step-4---exemptions.html) |
| Federal AGI ceiling for exemptions, property and education credits | $500,000 joint, $250,000 otherwise | [Exemptions](https://tax.illinois.gov/questionsandanswers/answer.851.html) and [ICR](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-schedule-icr-instr.html) |
| Eligible property taxes | 5% | [Publication 108](https://tax.illinois.gov/research/publications/pubs/illinois-property-tax-credit.html) |
| Education | 25% above $250, family limit $750 | [Publication 112](https://tax.illinois.gov/research/publications/pubs/education-expense-credit-general-rules.html) |
| Refundable earned income credit | 20% of qualifying federal credit from 2023 | [Publication 132](https://tax.illinois.gov/research/publications/pubs/illinois-earned-income-tax-credit-information.html) and [FY 2024-18](https://tax.illinois.gov/content/dam/soi/en/web/taxarchive/research/publications/bulletins/2024/fy-2024-18.pdf) |
| Child credit, 2025 and 2026 | 40% of Illinois EITC if eligible | [2025 credit](https://tax.illinois.gov/individuals/credits/child-tax-credit.html) and [2026 update p. 12](https://tax.illinois.gov/content/dam/soi/en/web/tax/taxprofessionals/forumsandseminars/documents/2026-q4-tew-presentation.pdf) |

### From federal adjusted gross income to tax

1. Start with federal AGI. Leave below-AGI federal deductions, including standard, itemized and qualified business income deductions, out of this starting figure. Add federally exempt interest and dividends and check for Illinois exemptions. Include pass-through additions and special depreciation through Schedule M. [Income](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/step-2---income.html).
2. Review federally taxed qualifying pensions, IRAs, government plans, Social Security and railroad retirement benefits for subtraction. For 2025 attach the federal return’s first page, Schedule 1 and applicable W-2 and 1099 forms. Check extra documentation for income reported elsewhere. Reconcile Illinois income tax overpayments included in AGI, including amounts applied to other liabilities. Exclude other states’ refunds from this subtraction. Subtract qualifying U.S. Treasury interest included in the base, net of bond premium amortization. [Base income](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/step-3---base-income.html) and [Publication 101](https://tax.illinois.gov/research/publications/pubs/income-exempt-from-tax.html).
3. For years beginning January 1, 2025 onward, check Schedule M for eligible Medical Debt Relief Act amounts in AGI and for specified retired partner or beneficiary payments. The bulletin identifies lines 18 and 14 respectively. Keep the specified K-1-P and K-1-T amounts off the ordinary retirement line. [FY 2026-15](https://tax.illinois.gov/research/publications/bulletins/fy-2026-15.html).
4. Reconcile §168(k) and, for years beginning on or after January 1, 2026, §168(n) on IL-4562. Match each asset to the bonus percentage and service dates. For 100% bonus, line 16 uses the ordinary depreciation that would have applied after electing out of §168(k) or without electing §168(n). For §168(k), line 16 lists assets placed in service in 2021–22 or both acquired and placed in service after January 19, 2025. For §168(n), check that construction began after January 19, 2025 and before January 1, 2029, and service began after July 4, 2025 and before January 1, 2031. For 40% bonus on assets placed in service before 2025, defer the Illinois subtraction to the last year of regular depreciation. In the final regular depreciation year, including disposal or the end of the asset’s depreciable life, reverse prior state subtractions as additions and prior bonus additions as subtractions. Use the hypothetical regular life for 100% bonus. Omit final-year regular depreciation from lines 5a–17. [IL-4562](https://tax.illinois.gov/forms/incometax/currentyear/iit-bit-shared-forms/il-4562-instr.html) and [2026 change](https://tax.illinois.gov/research/publications/bulletins/fy-2026-15.html).
5. Base income is AGI plus additions less subtractions. For 2026, add back qualified small business stock gains excluded from federal AGI under §1202. Reconcile Form 8949 to Schedule M line 10 under [IDOR’s update, pp. 6 and 38](https://tax.illinois.gov/content/dam/soi/en/web/tax/taxprofessionals/forumsandseminars/documents/2026-q4-tew-presentation.pdf). Subtract the exemption allowance and apply the rate to positive net income. Review cannabis and gaming asset sale surcharges separately. For dependents reconcile Schedule IL-E/EITC. [Estimate worksheet](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-es.pdf) and [Step 4](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/step-4---exemptions.html).
6. Apply eligible nonrefundable Schedule ICR credits within tax available. Check refundable credits separately. Reconcile tax with withholding and payments. [ICR](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-schedule-icr-instr.html), [Publication 132](https://tax.illinois.gov/research/publications/pubs/illinois-earned-income-tax-credit-information.html) and [FY 2024-18](https://tax.illinois.gov/content/dam/soi/en/web/taxarchive/research/publications/bulletins/2024/fy-2024-18.pdf) and [estimate worksheet](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-es.pdf).

## Boundary and exception table

- **AGI cutoff.** At $500,000 joint or $250,000 otherwise, the income test still permits all three benefits if otherwise eligible. At $500,001 or $250,001 respectively, all three are lost. Test both outcomes when AGI is uncertain. [IDOR](https://tax.illinois.gov/questionsandanswers/answer.851.html), [Schedule ICR](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-schedule-icr-instr.html).
- **Claimable dependent.** For a single taxpayer claimable by another person, the 2026 basic allowance is $2,925 through $2,925 of Illinois base income and zero above it. Age 65 reached during the year counts. Verify legal blindness and joint spouse status separately. [Exemptions](https://tax.illinois.gov/questionsandanswers/answer.851.html).
- **Home.** Use qualifying Illinois real estate tax paid during the year on the owned principal residence, generally for the prior year. Record the property number on Schedule ICR. Limit mixed use to the residence and exclude fees, interest, penalties and federally deductible business use even if the federal deduction was skipped. A buyer cannot use taxes on a house acquired this year. For a prior-year purchase count only the period of ownership and occupancy. A seller can include prior-year tax paid and current tax prorated at closing for the qualifying period. Omit vacancies after moving out. Spouses filing separately cannot duplicate the tax. [Publication 108](https://tax.illinois.gov/research/publications/pubs/illinois-property-tax-credit.html).
- **K–12.** Verify parent or legal guardian status, a full-time student under 21 at school-year end and Illinois residence of both when paid. Check qualifying Illinois public or nonpublic attendance or eligible home schooling. Check the truancy-law requirements and Title VI where applicable. For ordinary schools count tuition, required book rentals and qualifying lab costs. Exclude purchased books, scholarship-funded costs and optional summer enrichment. Apply the separate home-school rules for consumable materials. Attach Schedule ICR, complete its worksheet, retain receipts and share the family cap across separate returns without duplication. Refer multiple-student allocations to that worksheet. [Publication 112](https://tax.illinois.gov/research/publications/pubs/education-expense-credit-general-rules.html) and [ICR](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-schedule-icr-instr.html).
- **EITC.** For otherwise eligible filers aged 18–24 or 65 and over who have no qualifying children, recalculate without the federal age barrier. For a filer using an IRS-issued ITIN instead of an SSN, check [Illinois eligibility](https://tax.illinois.gov/research/publications/pubs/illinois-earned-income-tax-credit-information.html) separately. The identification number alone does not qualify the filer. For 2026 check the expanded worksheet after the qualifications questionnaire if federal eligibility fails but Illinois eligibility holds, or children with ITINs were left out of a federal credit. For a line 29 claim, attach Schedule IL-E/EITC, federal Form 1040 or 1040-SR pages 1–2 and Schedule 1, plus required support. The credit can reduce tax or produce a refund. [IDOR update, pp. 9 and 11](https://tax.illinois.gov/content/dam/soi/en/web/tax/taxprofessionals/forumsandseminars/documents/2026-q4-tew-presentation.pdf). [Publication 132](https://tax.illinois.gov/research/publications/pubs/illinois-earned-income-tax-credit-information.html) and [FY 2024-18](https://tax.illinois.gov/content/dam/soi/en/web/taxarchive/research/publications/bulletins/2024/fy-2024-18.pdf).
- **Child credit.** For calendar 2025 and 2026, a taxpayer qualifying for the Illinois EITC with at least one dependent child under age 12 on December 31 qualifies for 40% of the Illinois EITC. The [2025 credit page](https://tax.illinois.gov/individuals/credits/child-tax-credit.html) also mentions a qualifying child who is not a dependent. Refer that case before claiming because [Step 5](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-schedule-il-e-eic-instr.pdf) asks for a dependent. For 2026 IDOR specifies Step 5, lines 10–12, carried to IL-1040 line 30. [IDOR update p. 12](https://tax.illinois.gov/content/dam/soi/en/web/tax/taxprofessionals/forumsandseminars/documents/2026-q4-tew-presentation.pdf).

### Net losses and other unresolved adjustments

Refer individual net losses before using any carryforward or cap. Reconcile federal NOLs independently. Refer federal §1202 eligibility, pass-through gains, Illinois taxes deducted federally, unusual depreciation, gambling losses or other uncertain adjustments. For the 2025 return, [Step 2](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/step-2---income.html) limits use of a partly unused federal NOL carryforward to the amount used to reduce federal taxable income that year. Exclude any loss carried back from the current loss and never deduct it twice. Require the applicable annual authority before calculating. When records are missing, flag the affected item and show conditional outcomes. Obtain federal Form 4562 for bonus assets, proof of home tax payment and the final federal credit or expanded worksheet before relying on an estimate.

## Worked cases

Use hypothetical federal AGI after all federal adjustments, eligible exemption counts, qualifying paid home taxes and documented tuition. Assume no other adjustments, taxes or credits. These are cent-level comparisons before return rounding. [Estimate](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-es.pdf), [exemptions](https://tax.illinois.gov/questionsandanswers/answer.851.html), [home](https://tax.illinois.gov/research/publications/pubs/illinois-property-tax-credit.html) and [school](https://tax.illinois.gov/research/publications/pubs/education-expense-credit-general-rules.html).

**Case 1, a single freelancer.** A single filer, under 65, has 2026 federal adjusted gross income of $100,000, all Schedule C profit, and no Schedule M items. She paid $6,000 of real property tax on her home.

Base income $100,000. Exemption $2,925 (adjusted gross income is under $250,000). Net income $97,075. Tax 4.95% = $4,805.21. Property tax credit 5% x $6,000 = $300. Tax after credits $4,505.21.

```oa-check
name: Illinois single filer, AGI 100,000 with property tax credit (2026)
inputs:
  agi: 100000
  exemptions: 1
  exemption_amount: 2925
  property_tax: 6000
steps:
  - exemption: exemptions * exemption_amount
  - net_income: max(agi - exemption, 0)
  - tax: round(net_income * 0.0495, 2)
  - property_credit: min(property_tax * 0.05, tax)
  - tax_after_credits: tax - property_credit
expected:
  exemption: 2925.00
  net_income: 97075.00
  tax: 4805.21
  property_credit: 300.00
  tax_after_credits: 4505.21
```

**Case 2, a decision: does a $2,000 deductible contribution that brings adjusted gross income under $500,000 pay off in Illinois?** A married couple filing jointly, both under 65, two dependents (four exemptions), one pupil with $3,250 of private school tuition, $10,000 of property tax on their home. Without the contribution their federal adjusted gross income is $501,000; a $2,000 SEP contribution takes it to $499,000. No Schedule M items.

Without: over $500,000, so no exemption and no property tax or K-12 credit. Tax 4.95% x $501,000 = $24,799.50.

With: exemption 4 x $2,925 = $11,700. Net income $487,300. Tax $24,121.35. Property tax credit $500. K-12 credit 25% x ($3,250 - $250) = $750, which is the $750 maximum. Tax after credits $22,871.35. Illinois tax falls by **$1,928.15**, before any federal saving on the contribution. Confirm SEP eligibility, allowable amount, funding date and cash needs separately before acting.

```oa-check
name: Illinois joint filers either side of the 500,000 cut-off (2026)
inputs:
  agi_without: 501000
  agi_with: 499000
  exemptions: 4
  exemption_amount: 2925
  property_tax: 10000
  tuition: 3250
steps:
  - tax_without: round(agi_without * 0.0495, 2)
  - net_with: agi_with - exemptions * exemption_amount
  - tax_with_before_credits: round(net_with * 0.0495, 2)
  - property_credit: property_tax * 0.05
  - k12_credit: min(max(tuition - 250, 0) * 0.25, 750)
  - tax_with: tax_with_before_credits - property_credit - k12_credit
  - illinois_saving: tax_without - tax_with
expected:
  tax_without: 24799.50
  net_with: 487300.00
  tax_with_before_credits: 24121.35
  k12_credit: 750.00
  tax_with: 22871.35
  illinois_saving: 1928.15
```

## When to refuse or refer

| Code | Situation | Action |
| --- | --- | --- |
| R-IL-NR | Part-year resident or nonresident (Schedule NR) | Refer: allocation of Illinois-source income is outside this Guide |
| R-IL-K1 | Partnership or S corporation income with Schedule K-1-P, or a pass-through entity tax credit | Use `il-pprt` for the entity; the individual credit is reviewed by a preparer |
| R-IL-1041 | Trust or estate return (IL-1041) | Refer |
| R-IL-X | Amended return (IL-1040-X) | Refer |
| R-IL-RES | Domicile in doubt (two homes, recent move) | Refer: residency is decided on facts outside this Guide |
| R-IL-1299 | Schedule 1299-C business credits (EDGE, REV, MICRO, film, apprenticeship) | Refer: certificate-based credits |

## Filing and payment

For calendar 2025, Illinois gave April 15, 2026 for filing and payment, with automatic filing extension to October 15, 2026. A federal extension longer than six months also applied to the Illinois filing. Cover unpaid tax by the original deadline using IL-505-I. Check MyTax Illinois eligibility. [Bulletin](https://tax.illinois.gov/research/publications/bulletins/fy-2026-15.html) and [extension instructions](https://tax.illinois.gov/individuals/filingrequirements/extension.html).

For calendar 2026, use [IL-1040-ES](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-es.pdf) if expected liability after withholding and eligible credits exceeds $1,000. Exceptions cover permanent nursing home residents aged at least 65 and farmers deriving at least two thirds of federal gross income from farming. Pay the estimate in full April 15, 2026 or divide by four and round installments to whole dollars for April 15, June 15 and September 15, 2026 and January 15, 2027. For penalty protection consider four equal timely payments covering 90% of 2026 liability or 100% of 2025 liability. Apply a prior overpayment elected by the prior return’s extended due date against installments in order. A later election counts as paid on its election date. Recalculate changes with the amended worksheet, including prior credits and payments once. Check IL-2210 annualization for uneven income or a midyear start. [Bulletin](https://tax.illinois.gov/research/publications/bulletins/fy-2026-15.html).

For **calendar 2026 returns**, file and pay by April 15, 2027. The extended filing deadline is October 15, 2027. For **2027 estimates**, IDOR gives four equal timely installments covering 90% of expected 2027 liability or 100% of 2026 liability for penalty protection. Dates are April 15, June 15 and September 15, 2027 and January 18, 2028. Check the 2027 worksheet before applying thresholds or credits. [IDOR update p. 4](https://tax.illinois.gov/content/dam/soi/en/web/tax/taxprofessionals/forumsandseminars/documents/2026-q4-tew-presentation.pdf).

## Completion checklist

Trace AGI and adjustments to documents, test cutoffs before exemptions and credits, check proof of payment, reconcile estimates, and obtain the applicable annual instructions before filing.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Read for earned income credit calculation, eligibility and the expanded worksheet | https://tax.illinois.gov/research/publications/pubs/illinois-earned-income-tax-credit-information.html | 2026-12-19 |
| Read for the 2023 expansion and rate change | https://tax.illinois.gov/content/dam/soi/en/web/taxarchive/research/publications/bulletins/2024/fy-2024-18.pdf | 2026-12-19 |
| Read for annual changes and 2025 deadlines | https://tax.illinois.gov/research/publications/bulletins/fy-2026-15.html | 2026-12-19 |
| Read for 2026 tax and installment worksheet | https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-es.pdf | 2026-12-19 |
| Read for 2025 and 2026 exemption amounts | https://tax.illinois.gov/questionsandanswers/answer.851.html | 2026-12-19 |
| Read for income bridge | https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/step-2---income.html | 2026-12-19 |
| Read for retirement and refunds | https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/step-3---base-income.html | 2026-12-19 |
| Read for bonus reversals | https://tax.illinois.gov/forms/incometax/currentyear/iit-bit-shared-forms/il-4562-instr.html | 2026-12-19 |
| Read for Treasury income | https://tax.illinois.gov/research/publications/pubs/income-exempt-from-tax.html | 2026-12-19 |
| Read for exemption mechanics | https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/step-4---exemptions.html | 2026-12-19 |
| Read for home ownership and timing | https://tax.illinois.gov/research/publications/pubs/illinois-property-tax-credit.html | 2026-12-19 |
| Read for school credit | https://tax.illinois.gov/research/publications/pubs/education-expense-credit-general-rules.html | 2026-12-19 |
| Read for nonrefundable credits | https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-schedule-icr-instr.html | 2026-12-19 |
| Read for 2025 child credit | https://tax.illinois.gov/individuals/credits/child-tax-credit.html | 2026-12-19 |
| Read for 2025 extension payment | https://tax.illinois.gov/individuals/filingrequirements/extension.html | 2026-12-19 |
| Read for 2025 annual filing trigger | https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-instr.pdf | 2026-12-19 |
| Read for 2025 child credit Step 5 dependent condition | https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-schedule-il-e-eic-instr.pdf | 2026-12-19 |
| Read for IDOR 2026 year-end guidance on estimates, filing, credits and excluded gains | https://tax.illinois.gov/content/dam/soi/en/web/tax/taxprofessionals/forumsandseminars/documents/2026-q4-tew-presentation.pdf | 2026-12-19 |

Not yet confirmed are final form lines, nondependent child claims, federal §1202 eligibility, individual loss carryovers, 2027 exemption and credit amounts and other unresolved adjustments above. Refer these before filing. Do not use prior-year values for those decisions.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-19. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `il-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/il-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
