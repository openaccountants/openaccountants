---
name: il-income-tax
description: Compute an Illinois resident's 2026 individual income tax on Form IL-1040 for a sole proprietor or single-member LLC owner. Covers the flat 4.95% rate, Illinois base income from federal adjusted gross income with Schedule M additions and subtractions, the 2026 exemption allowance of $2,925 per exemption plus $1,000 for age 65 or blindness, the $250,000 and $500,000 income cut-offs that remove the exemption and the property tax and K-12 credits, the 5% property tax credit, the K-12 education expense credit, the refundable earned income tax credit at 20% of the federal credit, the child tax credit, and the bonus depreciation add-back. Trigger on "Illinois income tax", "IL-1040", "Schedule M Illinois", "Illinois exemption allowance", "Illinois property tax credit", "Illinois EITC". Load us-schedule-c-and-se-computation first for the federal profit.
version: "2.0"
jurisdiction: US-IL
tax_year: 2026
last_updated: 2026-12-19
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
type: computation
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

The annual instructions cited here cover 2025. Use them for the return structure, then confirm the final 2026 annual form before filing. In the [2025 instructions](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-instr.pdf) a resident files when required to file federally or when Illinois base income exceeds the exemption allowance.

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
| Eligible property taxes | 5% | [§208](https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=003500050K208) |
| Education | 25% above $250, family limit $750 | [Publication 112](https://tax.illinois.gov/research/publications/pubs/education-expense-credit-general-rules.html) |
| Refundable earned income credit | 20% of qualifying federal credit from 2023 | [§212](https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=003500050K212) |
| Child credit, historical 2025 only | 40% of Illinois EITC if eligible | [IDOR](https://tax.illinois.gov/individuals/credits/child-tax-credit.html) |

### From federal adjusted gross income to tax

1. Start with federal AGI. Leave below-AGI federal deductions, including standard, itemized and qualified business income deductions, out of this starting figure. Add federally exempt interest and dividends and check for Illinois exemptions. Include pass-through additions and special depreciation through Schedule M. [Income](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/step-2---income.html).
2. Review federally taxed qualifying pensions, IRAs, government plans, Social Security and railroad retirement benefits for subtraction. Reconcile the Illinois income tax refund included in AGI and retain plan records. Subtract qualifying U.S. Treasury interest included in the base. [Base income](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/step-3---base-income.html) and [Publication 101](https://tax.illinois.gov/research/publications/pubs/income-exempt-from-tax.html).
3. For years beginning January 1, 2025 onward, check Schedule M for eligible Medical Debt Relief Act amounts in AGI and for specified retired partner or beneficiary payments. The bulletin identifies lines 18 and 14 respectively. [FY 2026-15](https://tax.illinois.gov/research/publications/bulletins/fy-2026-15.html).
4. Reconcile §168(k) and, for years beginning on or after January 1, 2026, §168(n) on IL-4562. Reverse federal bonus treatment and calculate the applicable ordinary depreciation without the election. On sale or transfer reverse prior Illinois subtractions and prior bonus additions in the appropriate steps. [IL-4562](https://tax.illinois.gov/forms/incometax/currentyear/iit-bit-shared-forms/il-4562-instr.html) and [2026 change](https://tax.illinois.gov/research/publications/bulletins/fy-2026-15.html).
5. Base income is AGI plus additions less subtractions. Subtract the exemption allowance and apply the rate to positive net income. Review cannabis and gaming asset sale surcharges separately. For dependents reconcile Schedule IL-E/EITC. [Estimate worksheet](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-es.pdf) and [Step 4](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-instr/step-4---exemptions.html).
6. Apply eligible nonrefundable Schedule ICR credits within tax available. Check refundable credits separately. Reconcile tax with withholding and payments. [ICR](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-schedule-icr-instr.html), [§212](https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=003500050K212) and [estimate worksheet](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-es.pdf).

## Boundary and exception table

- **AGI cutoff.** At $500,000 joint or $250,000 otherwise, the income test still permits all three benefits if otherwise eligible. At $500,001 or $250,001 respectively, all three are lost. Test both outcomes when AGI is uncertain. [IDOR](https://tax.illinois.gov/questionsandanswers/answer.851.html), [Schedule ICR](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-schedule-icr-instr.html).
- **Claimable dependent.** For a single taxpayer claimable by another person, the 2026 basic allowance is $2,925 through $2,925 of Illinois base income and zero above it. Age 65 reached during the year counts. Verify legal blindness and joint spouse status separately. [Exemptions](https://tax.illinois.gov/questionsandanswers/answer.851.html).
- **Home.** Use qualifying Illinois real estate tax paid during the year on the owned principal residence, generally for the prior year. Allocate mixed-use property to the residence. [Publication 108](https://tax.illinois.gov/research/publications/pubs/illinois-property-tax-credit.html) and [§208](https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=003500050K208).
- **K–12.** Verify parent or legal guardian status, a full-time student under 21 at school-year end and Illinois residence of both when paid. Check qualifying Illinois public or nonpublic attendance or eligible home schooling. Review tuition, qualifying book rental and lab fees. Use the ICR worksheet, retain receipts and share the family cap across separate returns without duplication. Refer multiple-student allocations to that worksheet. [Publication 112](https://tax.illinois.gov/research/publications/pubs/education-expense-credit-general-rules.html) and [ICR](https://tax.illinois.gov/forms/incometax/currentyear/individual/il-1040-schedule-icr-instr.html).
- **EITC.** For otherwise eligible filers aged 18–24 or 65 and over who have no qualifying children, recalculate without the federal age barrier. For ITIN filers test eligibility without the specified federal SSN restriction. Refund any excess Illinois credit. [§212](https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=003500050K212).
- **Child credit.** For 2025 require Illinois EITC eligibility and at least one dependent child under 12 on December 31, 2025. The 2026 estimate worksheet has a child-credit entry but supplies no rate. Obtain current authority before including it. [Child credit](https://tax.illinois.gov/individuals/credits/child-tax-credit.html), [estimate worksheet](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-es.pdf).

### Net losses and other unresolved adjustments

Refer individual net losses before using any carryforward or cap. Reconcile federal NOLs independently. Stop for excluded §1202 gains, Illinois taxes deducted federally, full depreciation without a transfer, gambling losses or other uncertain adjustments. Require the applicable annual authority before calculating. Do not silently assume missing amounts are zero.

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

For 2025, Illinois gave April 15, 2026 for filing and payment, with automatic filing extension to October 15, 2026. Cover unpaid tax by the original deadline using IL-505-I. Check MyTax Illinois eligibility. [Bulletin](https://tax.illinois.gov/research/publications/bulletins/fy-2026-15.html) and [extension instructions](https://tax.illinois.gov/individuals/filingrequirements/extension.html).

For calendar 2026, use [IL-1040-ES](https://tax.illinois.gov/content/dam/soi/en/web/tax/forms/incometax/documents/currentyear/individual/il-1040-es.pdf) if expected liability after withholding and eligible credits exceeds $1,000. Exceptions cover permanent nursing home residents aged at least 65 and farmers deriving at least two thirds of federal gross income from farming. Pay the estimate in full April 15, 2026 or divide by four and round installments to whole dollars for April 15, June 15 and September 15, 2026 and January 15, 2027. For penalty protection consider four equal timely payments covering 90% of 2026 liability or 100% of 2025 liability. Rework changes in income and check IL-2210 annualization for uneven income. [Bulletin](https://tax.illinois.gov/research/publications/bulletins/fy-2026-15.html).

## Completion checklist

Trace AGI and adjustments to documents, test cutoffs before exemptions and credits, check proof of payment, reconcile estimates, and obtain the applicable annual instructions before filing.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Read for home credit and mixed use | https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=003500050K208 | 2026-12-19 |
| Read for earned credit and exceptions | https://www.ilga.gov/legislation/ilcs/fulltext.asp?DocName=003500050K212 | 2026-12-19 |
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

Not yet confirmed: final 2026 return deadline and line assignments, child credit rate for 2026, individual loss carryovers, §1202 and other unresolved adjustments listed above. Do not use prior-year values for those decisions.
