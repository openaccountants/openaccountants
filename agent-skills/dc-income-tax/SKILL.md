---
name: dc-income-tax
description: "District of Columbia Individual Income Tax Return (Form D-40) for sole proprietors and single-member LLCs. Covers the seven-bracket graduated system (4%–10.75%), DC standard deduction computation, Schedule I additions and subtractions, Schedule S deductions, estimated tax (D-40ES), and the Earned Income Tax Credit. Trigger: taxpayer is domiciled in DC or maintains an abode for 183+ days during the tax year. Includes enacted 2027 transitions."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/dc-income-tax"
  jurisdiction: "US-DC"
  tax_year: "2026"
  last_updated: "2026-12-19"
---

# District of Columbia individual income tax (2026)

**Professional review.** Review the facts, assumptions and outputs with a qualified tax professional before filing.


## Scope

This skill covers the District of Columbia (DC) individual income tax return, **Form D-40**, for **tax year 2026** (returns filed in 2027), with a dated section for **2025 returns**. It is for DC residents and part-year residents, including sole proprietors and single-member LLC owners whose business profit reaches DC through federal adjusted gross income (AGI).

**For 2026 and 2027** use [D.C. Law 26-189, §§7112–7113](https://code.dccouncil.gov/us/dc/council/laws/26-189), effective 2 October 2026. A DC basic deduction still applies in 2027. Separate federal amounts apply for age or blindness. The qualifying-child EITC match is 85% for both years. Use the actual year’s forms to settle indexed figures and filing mechanics.

It does **not** cover the unincorporated business franchise tax return (Form D-30) beyond a pointer, the corporate franchise tax (D-20), fiduciary returns (D-41), withholding, real property tax, or estate tax. See "When to refuse or refer".

**Who is a resident** ([D.C. Code § 47-1801.04](https://code.dccouncil.gov/us/dc/council/code/sections/47-1801.04), paragraph 42):
- anyone **domiciled** in DC **at any time** during the tax year; or
- anyone who maintains a **place of abode in DC for an aggregate of 183 days or more** during the year, whether or not domiciled in DC.
- **Excluded unless domiciled in DC at some time in the year:**
  - elected officers of the US government;
  - staff of an elected legislative official who are bona fide residents of that official's state;
  - presidential appointees confirmed by the Senate who serve at the President's pleasure;
  - Supreme Court justices.
- A temporary or transitory absence from DC does not change domicile or place of abode.

**Nonresidents are not taxed on their income.** The Home Rule Act bars the Council from imposing "any tax on the whole or any portion of the personal income ... of any individual not a resident of the District" ([D.C. Code § 1-206.02](https://code.dccouncil.gov/us/dc/council/code/sections/1-206.02)). A Maryland or Virginia commuter who meets neither DC residence test does not file a D-40. Some commuters have DC tax withheld from their pay, or pay DC estimated tax, in error. They claim it back on **Form D-40B, Nonresident Request for Refund** (see "Filing and payment").

## Ask the client first

1. Tax year, domicile/move dates, days a DC home was maintained, and any congressional, appointed-official or military exclusion?
2. Federal filing status, AGI, standard/itemized choice, each spouse's income, age and blindness?
3. Business gross income, owners' personal-service share, material capital, franchise income/loss and depreciation history?
4. Federal/state differences: other-state bonds, small-business stock, interest limitation and Schedule 1-A items?
5. Qualifying children, federal EITC eligibility, ITINs, childcare/licensing/subsidies, rent/property tax and household income?
6. Withholding and dated estimates, prior full-year DC residency/tax, extensions and federal-return changes?

## The method, step by step

The line references in this method are from the [2025 D-40](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D40_Form_030526.pdf) and its separate schedules. Apply them only to that return. Use the corresponding fields on later final forms.

1. **Decide residency** using the tests in "Scope". Nonresidents stop here. They file no D-40 and use D-40B to recover DC tax withheld.
2. **Decide whether a return is needed.**
   - For tax years beginning after 31 December 2024 and ending before 1 January 2030, file if resident gross income **equals or exceeds** the applicable DC basic standard deduction even if federal filing is unnecessary. Separately check OTR’s filing directions for part-year and 183-day filers, federal filers and military households. Resolve any conflict for a below-threshold filer before advising against filing. [§7112(f)](https://code.dccouncil.gov/us/dc/council/laws/26-189) and [OTR filing FAQ](https://otr.cfo.dc.gov/page/individual-filings-faqs).
   - Also file to get a refund of withholding, or to claim a refundable credit: DC EITC, Schedule N, Schedule H or Schedule ELC.
   - If no federal return is required, prepare a mock federal return to get federal AGI.
3. **Line 4, federal AGI.** Start from federal AGI, not federal taxable income.
   - Reconcile Schedule C profit, the deductible portion of self-employment tax, health insurance and retirement contributions against the federal AGI actually determined. Check DC differences before carrying over a federal deduction.
   - Federal computations and indexed figures remain in `us-schedule-c-and-se-computation`, `us-self-employed-health-insurance`, `us-self-employed-retirement` and `us-child-tax-credit-and-eitc`. DC disallows the federal qualified business income deduction under §199A. [§7112(e), new §47-1803.04(d)(4)](https://code.dccouncil.gov/us/dc/council/laws/26-189).
4. **Line 5, franchise tax.** Add back DC franchise tax deducted on federal forms, including the relevant amounts from 1065 or 1120-S if reflected in AGI.
5. **Line 6, other additions (Schedule I, Calculation A).**
   - Section 168 additional (bonus) depreciation.
   - For 2025, [Schedule I, Calculation A line 6](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_Schedule_I_021226.pdf) identifies losses reported federally from DC unincorporated businesses exceeding the $12,000 threshold. Review the D-30 separately.
   - Check the 2025 stock-gain and business-interest adjustments in Federal conformity. Attach a statement for Calculation A line 7. For years beginning after 31 December 2024, include state and political subdivision interest, except DC obligations and bonds of DC Water, WMATA and the DC Housing Finance Agency. Avoid counting amounts already in federal AGI twice. [§47-1803.02(a)(1)](https://code.dccouncil.gov/us/dc/council/code/sections/47-1803.02).
6. **Lines 8 to 15, subtractions.**
   - Line 8: part-year residents subtract income received while domiciled outside DC.
   - Line 9: taxable refunds of state and local income tax.
   - Line 10: the **taxable amount of Social Security and tier 1 railroad retirement**, so DC does not tax it.
   - Line 11: income taxed on a DC franchise or fiduciary return, such as the D-30.
   - Line 12: DC and federal government survivor benefits, for survivors aged 62 or older by year end.
   - Line 13 applies to unemployment insurance benefits provided by DC or another state. [§47-1803.02, exclusions](https://code.dccouncil.gov/us/dc/council/code/sections/47-1803.02).
   - Line 14: Schedule I, Calculation B items.
7. **Line 16, DC AGI** = Line 7 minus Line 15.
8. **Lines 17 and 18, deduction.** Follow the federal deduction type under [§7112(e), new §47-1803.04(b)–(e)](https://code.dccouncil.gov/us/dc/council/laws/26-189).
   - **Federal standard deduction taken:** take the DC standard deduction. That is the basic amount, plus any additional amount for age 65 or blindness.
   - **Itemized federally:** itemize on the DC return. If one spouse or registered domestic partner itemizes on a separate return, neither person may take the standard deduction.
   - **Itemized taxes.** Exclude income taxes and DC franchise taxes. Disregard the federal §164(b)(6) cap for otherwise allowable state and local taxes such as qualifying real estate taxes. Other restrictions still apply.
   - **High income.** After other limits, reduce affected itemized deductions by 5% of DC AGI above $200,000 ($100,000 married filing separately). Spare §213 medical and dental expenses, §163(d) investment interest, casualty or theft losses under §165(c)(2)–(3) and §165(d) losses. Confirm the applicable annual worksheet before using the former Calculation F or part-year Calculation D.
9. **Line 19, taxable income** = Line 16 minus Line 18.
10. **Tax.** Use the annual tax table where directed. The [2025 Schedule S, Calculation J](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_Schedule_S_0002_030526.pdf) uses the tables at $100,000 or less and the calculation above that for separate filers on one return. Check the actual line 20 instructions for other filers. The rate schedule below gives an arithmetic cross-check.
11. **Credits and payments.** Take non-refundable credits first. Then add:
    - withholding and estimated payments;
    - refundable credits: the DC EITC, Schedule U refundable credits such as the Keep Child Care Affordable credit, and Schedule H.

    Then add any D-2210 underpayment interest.
12. **Part-year residents.** Reconcile income and adjustments to the DC period. Line 8 removes nonresident income and Schedule I, Calculation A line 1 restores adjustments attributable to nonresidence.
    - [§47-1801.04(44)(D)](https://code.dccouncil.gov/us/dc/council/code/sections/47-1801.04) prorates the standard deduction by resident months. Check each credit separately, including §47-1806.04(f)(2) for a return covering less than a full year.
    - Do not assume a move automatically creates a short taxable year or use a blanket day fraction. Reconcile any day-based annual worksheet before filing.


**Sole proprietors and the D-30.** DC taxes an unincorporated business on a separate return, the D-30.
- **When to check it.** Review each activity, including rent and royalties, under the [2025 D-30 instructions, pp. 5–6](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D30_Book_Final_wLinks_02232026.pdf). Test gross income above $12,000 before expenses and review any exemptions. At $12,000 or less check D-30N and other returns. Nonexempt distinct DC businesses under the same individual or group go on one D-30. Escalate final asset sales or special filing duties separately. Subtract on D-40 line 11 only income already included and reported and taxed on the franchise or fiduciary return.
- **Businesses outside the D-30.** Some businesses are excluded altogether ([D.C. Code § 47-1808.01](https://code.dccouncil.gov/us/dc/council/code/sections/47-1808.01)). The main exclusion for sole proprietors has two conditions, and both must be met:
  - **more than 80%** of gross income comes from personal services actually rendered by the owners ([§ 47-1808.01](https://code.dccouncil.gov/us/dc/council/code/sections/47-1808.01), paragraph 3); and
  - capital is not a material income-producing factor.
- **Out of scope.** Whether a D-30 is due, and the tax on it, are outside this skill.

## Figures by year

### Tax rates, 2025 through 2027 ([D.C. Code §47-1806.03](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.03))

For taxable years beginning after 31 December 2021 use the resident schedule below, subject to the filing exceptions in §47-1806.03(c)–(e). [2026 D-40ES](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2026_D40ES_Book_wLinks04012026.pdf) also contains an estimate worksheet.

| Taxable income | Tax  Official source |
| --- | --- |
| Not over $10,000 | 4% of taxable income  [Official source](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.03) |
| Over $10,000, not over $40,000 | $400 plus 6% of the excess over $10,000  [Official source](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.03) |
| Over $40,000, not over $60,000 | $2,200 plus 6.5% of the excess over $40,000  [Official source](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.03) |
| Over $60,000, not over $250,000 | $3,500 plus 8.5% of the excess over $60,000  [Official source](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.03) |
| Over $250,000, not over $500,000 | $19,650 plus 9.25% of the excess over $250,000  [Official source](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.03) |
| Over $500,000, not over $1,000,000 | $42,775 plus 9.75% of the excess over $500,000  [Official source](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.03) |
| Over $1,000,000 | $91,525 plus 10.75% of the excess over $1,000,000  [Official source](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.03) |

For this section, treat a person living apart from their spouse or domestic partner on the last day as single. Spouses or partners living together who file separate returns each use single treatment. Refer the special §47-1806.03(d) case where the couple lived together at any time and the other filer computes tax outside this section.

### Standard deduction and filing threshold, 2025 ([Law 26-189 §7112(b), (f)](https://code.dccouncil.gov/us/dc/council/laws/26-189))

| Filing status | 2025 basic standard deduction | 2025 D-40 filing threshold (gross income at least)  Official source |
| --- | --- | --- |
| Single, married filing separately | $15,000 | $15,000  [Official source](https://code.dccouncil.gov/us/dc/council/laws/26-189) |
| Head of household | $22,500 | $22,500  [Official source](https://code.dccouncil.gov/us/dc/council/laws/26-189) |
| Married filing jointly or separately on a combined return, or surviving spouse | $30,000 | $30,000  [Official source](https://code.dccouncil.gov/us/dc/council/laws/26-189) |

- **Additional standard deduction (2025).** Count each applicable condition separately for age 65 or older (born before 2 January 1961) and blindness under [Schedule S, Calculation G-1](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_Schedule_S_0002_030526.pdf).
  - The amount is $1,600.
  - It is $2,000 for someone who is single, head of household, or a dependent claimed by someone else, and who is not married.
  - Compute it on Schedule S, Calculation G-1, and attach it.
  - The spouse or registered partner boxes apply to joint or separate-on-one-return filing. Confirm the treatment of dependents, domestic partners and any spouse claim on a separate return (check income, filing and dependent status) before using the basic table or spouse additions.
- **Personal exemptions.** Law 26-189 §7112(g)–(h) removes the §47-1806.02 exemption rule.

### Standard deduction, 2026 and 2027

Under [Law 26-189 §7112(b)](https://code.dccouncil.gov/us/dc/council/laws/26-189), for years beginning in 2026 through 2029 use the three DC basic amounts above as starting figures. Apply the annual DC cost-of-living adjustment, rounding down to a multiple of $50. Use the §47-1801.04(11) index formula with the special base year in (3A), the later of 2025 or the year before the new basic amount takes effect. Verify OTR’s indexed results before computing the return. The [2026 estimate worksheet](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2026_D40ES_Book_wLinks04012026.pdf) entries of $16,100, $24,150 and $32,200 do not settle the DC basic amounts.

Add the applicable IRC §63(c)(3) age or blindness amount. The [2026 federal increment](https://www.irs.gov/irb/2025-45_IRB) is $1,650, or $2,050 for someone unmarried who is not a surviving spouse. The [2027 increment](https://www.irs.gov/irb/2026-48_irb) rises to $1,700 or $2,100 respectively. This is separate from the enhanced senior deduction. For years beginning after 31 December 2029 the statute returns to §63(c), subject to later changes.

### DC earned income tax credit (EITC) ([§47-1806.04(f)–(g)](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.04) and [Law 26-189 §7112(i)](https://code.dccouncil.gov/us/dc/council/laws/26-189))

| Tax year | DC EITC for a filer **with** a qualifying child | Status  Official source |
| --- | --- | --- |
| 2022 to 2024 | 70% of the federal EITC | [OTR EITC schedule](https://otr.cfo.dc.gov/page/eitc-faqs) |
| 2025 | 100% of the federal EITC | [§7112(i)](https://code.dccouncil.gov/us/dc/council/laws/26-189) |
| 2026 to 2028 | 85% of the federal EITC | [§7112(i)](https://code.dccouncil.gov/us/dc/council/laws/26-189) |
| 2029 onward | 100% of the federal EITC | [OTR EITC schedule](https://otr.cfo.dc.gov/page/eitc-faqs) |

- Apply the amended §47-1806.04(f)(1)(B-2) for a full calendar or fiscal year ending 31 December 2025 or starting in 2026 through 2028. The 2024 budget history and temporary act do not control these amended rates. Treat 2029 as the published OTR schedule, subject to confirmation before use.
- **Percentage match.** Require a qualifying child and eligibility for the federal §32 credit, subject to DC exceptions. The credit is refundable.
- **No qualifying child.** Apply §47-1806.04(f)(1)(C) separately. It has a federal eligibility test disregarding §32(a)(2), a DC phaseout on the greater of AGI or earnings and its own indexed threshold. Check federal investment-income eligibility and the annual DC maximum before claiming.
- **ITIN filers.** For years beginning after 2022, check DC’s separate otherwise-eligible exceptions for noncitizen residents who lack US resident-alien status and for the §32(m) identification test. IRS-issued ITINs can cover the filer, spouse or qualifying child.
- **Short returns.** Use months covered divided by 12 under (f)(2). The old day-based illustration of $649 × 0.1945 gives $126.2305 before rounding. It establishes neither the annual maximum nor the permitted proration method.
- **Noncustodial parents.** Check Schedule N if otherwise outside (f)(1)(C) or federal §32(b). Under (g) require DC residency, age between 18 and 30 and a minor child living apart throughout the claim period. Require a court order payable through a government-sponsored support collection unit in effect at least half the tax year and payments at least equal to current support due for the year. [OTR filing FAQ](https://otr.cfo.dc.gov/page/individual-filings-faqs).

### Keep Child Care Affordable tax credit (Schedule ELC) ([§47-1806.15](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.15) and [OTR child care FAQ](https://otr.cfo.dc.gov/page/individual-filings-faqs))

- **Amount.** Take the lesser of eligible expenses paid and the per-child limit multiplied by eligible children. The 2025 maximum is **$1,200 per eligible child**. The limit is indexed annually and rounded down to a multiple of $5. Check each year’s schedule before applying it.
- **Eligible child:** a dependent claimed by the taxpayer who **has not reached age 4 by 30 September** of the tax year.
- **Eligible expenses:** payments to a licensed child development facility (or one exempt from licensing under the statute). Care after 31 August does not count for a child old enough to enrol in pre-kindergarten.
- **Refundable.** For a fractional-year return use the months in the return period divided by 12.
- **No credit if any of these applies:**
  - the child is not claimed as a dependent on both the federal and DC returns;
  - someone else claims the child;
  - DC child care subsidies were received or paid for the child;
  - someone else got this credit for the same child;
  - DC **taxable income exceeds** the limit. The statutory limit is $150,000 (single, head of household or joint) or $75,000 (married filing separately), indexed and rounded down to a multiple of $100. Use the Schedule ELC figure for the year.

### Homeowner and renter property tax credit (Schedule H) ([§47-1806.06](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.06) and [OTR relief schedule](https://otr.cfo.dc.gov/page/real-property-tax-reliefs-credits-and-deductions))

- **2025 limits:**
  - the maximum credit is $1,425;
  - the tax filing unit's federal AGI must not exceed $66,000 for claimants under 70, or $90,000 for claimants 70 or older.

  For 2026 amounts, check the 2026 Schedule H.
- **Who can claim:**
  - The claimant must be an owner of record of a DC home, or a tenant paying rent on one, **during the entire calendar year** before the year of the claim.
  - Only one claimant per tax filing unit.
  - No credit for a year in which the claimant was a dependent, unless they were or became 65 or older that year.
  - Require a home subject to DC real property tax. Check government, religious and nonprofit property for exemption.
- **How it works.**
  - Renters use **20% of qualifying rent** for the calendar year of occupancy. Exclude deposits, advances for another period, medical or food charges, exempt property and covered rental supplements. For qualifying Title III supplements also reduce the calculated credit by the supplement, to a minimum of zero.
  - The credit is the property tax (or 20% of rent) that exceeds a percentage of the filing unit's federal AGI, up to the maximum.
  - In the lowest band (AGI under $25,000), the percentage is 3.0%.
  - Eligible senior claimants aged 70 or older at any time in the tax year use 3%. Use the annual worksheet for other bands. Refer shared units, moves or part-business use.
- **Filing:** attach Schedule H to the D-40. Someone who is not required to file a D-40 can file Schedule H as a standalone return.

### Federal conformity under Law 26-189

[Law 26-189 §§7112–7113 and 9003](https://code.dccouncil.gov/us/dc/council/laws/26-189) became effective on 2 October 2026. The conformity subtitle generally applies from 1 January 2025. It supersedes reliance on the February interpretation, temporary act, April proposal and August emergency legislation for these rules.

- For calendar 2025, restore excluded §1202(a) income or gain where the stock sale or exchange occurred on or after 3 December 2025. This specific adjustment does not extend to 2026 or 2027.
- For 2025 DC disallows the federal qualified tips, overtime, personal car-loan interest and enhanced senior deductions under the new §47-1803.04(d)(6)–(9). For years beginning after 2025 subsection (e)(3)–(6) allows federally permitted amounts. Use the federal eligibility and limits for each year. Resolve annual placement and any standard-deduction interaction under subsections (a) and (b) before entering these amounts. Do not duplicate them in AGI.

- Apply §47-1803.04(d)(5) to business deductions. For years beginning in 2022 through 2027, capitalize domestic §174A research and amortize over five years from the midpoint of the year paid or incurred. Section 7112(d)(2)(A) applies from 1 January 2022 and bars the §70302(f)(1)–(2) federal transition elections.
- For years beginning in 2025 through 2029, exclude §163(j)(8)(A)(v) from adjusted taxable income for the business-interest limit and do not apply §163(j)(9) floor-plan financing interest. Disallow §168(n) production-property depreciation for those years. DC also bars §168(k) bonus depreciation. Reconcile federal depreciation against the DC basis schedule.
- Keep nonitemizer charity, individual child credit and disputed return treatment on hold. The business-contribution carryforward restriction in §7112(d) cannot determine a personal charitable deduction.

## Boundary and exception table

| Situation | Rule  Official source |
| --- | --- |
| Domiciled in Virginia, keeps a DC apartment for exactly 183 days | Resident unless excluded. Test D-40 filing and any claim of dual residence. [Official source](https://code.dccouncil.gov/us/dc/council/code/sections/47-1801.04) |
| Domiciled in Maryland, DC apartment for 182 days, works in DC | Nonresident on these facts. Check D-40B category A before claiming withholding. [Official source](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D40B_Form_012026.pdf) |
| Moved into DC with intent to stay on 1 July | Assuming no earlier statutory residency, use the DC domicile period and check each proration separately. [Official source](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D40_Form_030526.pdf) |
| Single resident, 2025 gross income exactly $15,000 | Must file at equality. [Official source](https://code.dccouncil.gov/us/dc/council/laws/26-189) |
| Itemized on the federal return, DC standard deduction would be larger | Must itemize on the DC return. [Official source](https://code.dccouncil.gov/us/dc/council/laws/26-189) |
| DC AGI exactly $200,000 (joint) | No reduction at equality. [Official source](https://code.dccouncil.gov/us/dc/council/laws/26-189) |
| Consultant whose income is almost all personal services, no material capital | Check that the qualifying services actually exceed 80% of gross income and capital is immaterial. [Official source](https://code.dccouncil.gov/us/dc/council/code/sections/47-1808.01) |
| Client moved into DC in March of the prior year | Do not rely on the 110% route. Use 90% of current tax for the ordinary calculation. [Official source](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D-2210_021226.pdf) |
| DC tax after withholding and credits is below $100 | No underpayment interest if the balance after applicable credits and timely estimates is below $100. [Official source](https://code.dccouncil.gov/us/dc/council/code/titles/47/chapters/42/index.full.html) |
| Taxpayer with no qualifying child, 2025 | Use the separate childless rules. Confirm that year’s eligibility and maximum. [Official source](https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.04) |

## Worked cases

Amounts described as client facts are hypothetical inputs.

**Case 1: 2025, single, full-year resident.**

Client facts: federal AGI of $80,000, no DC additions or subtractions, federal standard deduction, under 65, not blind.
- DC AGI is $80,000. The 2025 DC standard deduction is $15,000, so taxable income is $65,000.
- Rate calculation only. $3,500 plus 8.5% of $5,000 ($425) gives $3,925. Check the prescribed annual table and line 20 instructions before using a filing amount.


**Recomputation for Case 1 (2025-2026 filing cycle).**

```oa-check
name: DC prior-cycle single 65000 taxable
inputs:
  agi: 80000
  deduction: 15000
steps:
- taxable: agi - deduction
- tax: 3500 + (taxable - 60000) * 0.085
expected:
  taxable: 65000
  tax: 3925
```

**Case 2: 2025, married filing jointly, full-year residents.**

Client facts: federal AGI of $150,000, federal standard deduction, both under 65.
- Assuming no DC adjustments or blindness additions, the 2025 DC standard deduction is $30,000, so taxable income is $120,000.
- Tax: $3,500 plus 8.5% of the $60,000 over $60,000 ($5,100) = $8,600.


**Recomputation for Case 2 (2025-2026 filing cycle).**

```oa-check
name: DC prior-cycle married taxable 120000
inputs:
  agi: 150000
  deduction: 30000
steps:
- taxable: agi - deduction
- tax: 3500 + (taxable - 60000) * 0.085
expected:
  taxable: 120000
  tax: 8600
```

**Case 3: 2026 estimated tax, the 110% rule.**

Client facts: the Case 2 couple were DC residents for all of 2025, with a 2025 DC tax of $8,600. They expect 2026 DC tax of $9,000 and have no DC withholding.
- Current-year route: 90% of $9,000 = $8,100.
- Prior-year route assuming a filed 12-month DC return, no other credits and the ordinary equal-installment method. 110% of $8,600 = $9,460.
- This example assumes the tax recomputed from the prior return’s facts matches the tax shown and annualization gives no lower installment. Meet the smaller required amount by each due date. A later catch-up alone may leave interest.
- The 2026 tax is unknown in April, so the safe plan is the prior-year route: $9,460 divided by 4 = $2,365 on each of 15 April, 15 June and 15 September 2026 and 15 January 2027.


**Recomputation for Case 3:** If the $9,000 current-year estimate is reliable, $8,100/4 = $2,025 per quarter suffices; the prior-year route buys protection against an underestimated current-year liability for an additional $340 per quarter. If actual 2026 tax rises to $12,000, 90% becomes $10,800 and the $9,460 prior-year route is then the smaller amount. Choose by the reliability of the estimate and prior-year residency, not by always preferring one route.

```oa-check
name: DC 2026 estimated tax decision
inputs:
  prior_tax: 8600
  estimated_current: 9000
  higher_actual: 12000
steps:
- current_route: estimated_current * 0.9
- prior_route: prior_tax * 1.1
- minimum_current: min(current_route, prior_route)
- quarter_current: minimum_current / 4
- quarter_prior: prior_route / 4
- extra_quarter: quarter_prior - quarter_current
- higher_current_route: higher_actual * 0.9
- higher_minimum: min(higher_current_route, prior_route)
expected:
  current_route: 8100
  prior_route: 9460
  quarter_current: 2025
  quarter_prior: 2365
  extra_quarter: 340
  higher_current_route: 10800
  higher_minimum: 9460
```

**Case 4: DC EITC, 2025 and 2026.**

Client facts: a full-year resident with one qualifying child, allowed a federal EITC of $4,000.
- 2025: DC EITC = 100% of $4,000 = $4,000, refundable.
- 2026: the published OTR match is 85%, so DC EITC = 85% of $4,000 = $3,400. [Current OTR FAQ](https://otr.cfo.dc.gov/page/eitc-faqs). The same assumed eligible $4,000 gives $3,400 for 2027 under [§7112(i)](https://code.dccouncil.gov/us/dc/council/laws/26-189).


**Recomputation for Case 4:** use an independently determined eligible federal credit; this is not its federal calculation.

```oa-check
name: DC 2026 EITC qualifying child
inputs:
  federal_credit: 4000
steps:
- prior_cycle: federal_credit * 1
- dc2026: federal_credit * 0.85
expected:
  prior_cycle: 4000
  dc2026: 3400
```

**Case 5: commuter refund (D-40B).**

Client facts: domiciled in Maryland all of 2025 and never had a DC place of abode. The client's only DC income was wages, and the employer withheld $2,000 of DC tax in error.
- Not a DC resident, so no D-40.
- Assuming the wages are taxable by Maryland, file an individual D-40B under the Commuter/Domiciliary State Exemption to request $2,000. Attach the W-2s and a copy of the Maryland return.


**Recomputation for Case 5 (2025-2026 filing cycle).**

```oa-check
name: DC nonresident wage refund
inputs:
  withheld: 2000
  dc_liability: 0
steps:
- refund: withheld - dc_liability
expected:
  refund: 2000
```

**Case 6: Schedule H renter credit, 2025.**

Client facts: a single renter aged 40, not anyone's dependent, who rented the same DC apartment all of 2024 and 2025. Federal AGI is $20,000. Rent paid in 2025 is $12,000.
- Assume a taxable DC home, one eligible claimant, no supplements, qualifying occupancy rent only, and no other filing-unit income. Rent treated as property tax is 20% of $12,000 = $2,400.
- Threshold: 3.0% of $20,000 = $600 (lowest AGI band).
- Excess: $2,400 minus $600 = $1,800. This is capped at the 2025 maximum, so the credit is $1,425.


**Recomputation for Case 6 (2025-2026 filing cycle).**

```oa-check
name: DC prior-cycle renter credit cap
inputs:
  rent: 12000
  agi: 20000
  cap: 1425
steps:
- deemed_tax: rent * 0.2
- threshold: agi * 0.03
- credit: min(max(deemed_tax - threshold, 0), cap)
expected:
  deemed_tax: 2400
  threshold: 600
  credit: 1425
```

## When to refuse or refer

- **Residency in doubt**, for example:
  - a DC place of abode close to 183 days;
  - a disputed change of domicile;
  - dual residency with Maryland or Virginia;
  - members of Congress, congressional staff, Senate-confirmed appointees and their families.
- **D-30.** Refer uncertain owner-service, royalty and multiple-activity cases to the [D-30 instructions](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D30_Book_Final_wLinks_02232026.pdf) and confirm the filing requirements before finalizing D-40.
- **Annual form details needing separate confirmation**
  - indexed DC basic amounts and dependent or spouse exceptions
  - placement of allowed tips, overtime, vehicle interest and senior deductions
  - the child tax credit;
  - the charitable deduction for non-itemizers.

  Check OTR's 2026 forms before filing. Warn clients that 2026 estimates based on the D-40ES may differ from the final rules.
- **Business depreciation history:** bonus or special depreciation add-backs across several years, or the sale of an asset with a different DC basis.
- **Part-year residents** where an annual worksheet uses days instead of the statutory months, or the filer’s return period is unclear.
- **Other credits:** credit for tax paid to another state, the DC Low-Income Housing Tax Credit, and other Schedule U credits.
- **Military members and spouses** (combat zone extensions, Military Spouse Residency Relief Act).
- **Health care shared responsibility (Schedule HSR)** where coverage was not full-year.
- **Outside this skill:** fiduciary returns (D-41), corporate franchise tax (D-20), the ballpark fee (a business-level fee), estate tax and real property tax.

## Filing and payment

- **Due date.** Under the [OTR filing FAQ](https://otr.cfo.dc.gov/page/individual-filings-faqs), the ordinary calendar deadline is 15 April to file and pay, moving to the next business day for a weekend or legal holiday. That gives 15 April 2026 for 2025 and 15 April 2027 for 2026 absent special relief.
- **Extension.** A federal extension request alone is insufficient. Use [FR-127 instructions in D-40ES](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2026_D40ES_Book_wLinks04012026.pdf) for the 2025 return and request by 15 April 2026 for six months to 15 October 2026.
  - If a balance is expected, pay it with the FR-127.
  - The FR-127 is not required if no balance is expected and the tax was reasonably estimated and paid through withholding or estimates.
  - An extension to file is not an extension to pay. Interest and penalties run on tax not paid by 15 April.
  - After a timely initial extension, request an additional six months if living or travelling outside the US. Check special combat-zone rules separately.
- **Late filing and late payment penalties** ([D.C. Code § 47-4213](https://code.dccouncil.gov/us/dc/council/code/sections/47-4213)). Neither applies if there is reasonable cause and no willful neglect.
  - **Failure to file.** Allow filing extensions. Apply 5% per month or fraction up to 25% of required tax less timely payments and allowable credits.
  - **Failure to pay tax shown.** Allow payment extensions. Apply 5% for each month or fraction up to 25%, reducing the monthly base by credits and payments made by the start of that month. Separately test any unreported amount unpaid 30 calendar days from notice and demand under §47-4213(a)(3).
  - **Overlap:** the failure-to-file addition is reduced by the failure-to-pay addition for the same months. Section 47-4213 does not cover estimated-tax nonpayment.
- **Interest** on unpaid tax runs from the original due date, disregarding any extension to file. The rate is **10% a year, compounded daily** ([D.C. Code § 47-4201](https://code.dccouncil.gov/us/dc/council/code/sections/47-4201)).
- **Estimated tax.** [§47-1812.08(i)](https://code.dccouncil.gov/us/dc/council/code/sections/47-1812.08) tests persons residing or domiciled in DC at the declaration dates, subject to the federal-official exclusions, who expect income outside withholding producing more than $100 of tax. The [2026 D-40ES](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2026_D40ES_Book_wLinks04012026.pdf) instructs required return filers expecting to owe $100 or more to submit vouchers. At exactly $100 use the protective voucher approach and reconcile the difference before omitting payment.
  - The ordinary declaration date is 15 April. If the test is first met 2 April–1 June, file by 15 June. If first met 2 June–1 September, file by 15 September. After 1 September file by 15 January of the next year. Recalculate remaining vouchers if the estimate changes significantly.
  - Full-year 2026 vouchers fall due 15 April, 15 June and 15 September 2026 and 15 January 2027. Move weekend or legal holiday dates to the next business day.
  - If the D-40 is filed and the balance paid by 15 January, do not send the last voucher.
- **Underpayment interest.** [§47-4203](https://code.dccouncil.gov/us/dc/council/code/titles/47/chapters/42/index.full.html) tests each installment. Use tax after credits other than wage withholding. Count withholding equally on each due date unless all actual dates are established. Apply payments to oldest unpaid installments first. Use the §47-4201 rate of 10% compounded daily on the shortfall from each due date until payment or the 15th day of the fourth month after year end, whichever is earlier. Apply the statutory month-end convention to a partial month.
  - For ordinary installments take 25% of the lowest applicable amount under §47-4203(b)(1)(B). Compare 90% of current tax with both prior-year measures where a return was filed for a full 12-month prior year. Those measures are 110% of the tax shown on that return and 110% of tax computed from the facts shown on it. Require evidence of full prior-year DC residence for reliance on the prior route under the 2025 D-2210 instructions. Confirm the current form if facts differ.
  - Compare the lower applicable annualized-income calculation. Cumulative targets use 22.5%, 45% and 67.5% of tax on income annualized from months 1–3, 1–5 and 1–8 respectively, then 90% of actual annual tax. Do not apply to a short return without applicable regulations.

  Section 47-4203(e) exempts amounts below $100 after credits and timely estimates, prior-year zero liability and death during the year. For prior-year zero tax check the additional full-year residency condition in the [2025 D-2210](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D-2210_021226.pdf). Seek a determination for qualifying retirement after age 62 or disability in the current or prior year with reasonable cause and no willful neglect, or inequitable casualty, disaster or other unusual circumstances.
- **Electronic payment.** The $5,000 electronic-payment provision in [§47-4402(c)](https://code.dccouncil.gov/us/dc/council/code/sections/47-4402) covers non-individual taxpayers. It does not impose that threshold on D-40 filers. For MyTax.DC.gov estimated payments use an eligible US bank account. Allow time for DC to receive funds.
- **Nonresident refunds.** Use [2025 D-40B](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D40B_Form_012026.pdf) for erroneous DC withholding or estimates. Do not submit a joint request. For category A confirm daily commuting or legal residence or domicile elsewhere, no 183-day DC abode, only DC wages and salaries subject to home-state tax, and erroneous withholding.
  - Attach all W-2s and 1099s showing DC withholding.
  - Attach the home-state income tax return for category A. For no-income-tax states reconcile the proof instructions before filing. Assemble a state ID or driver’s licence and an additional listed document.
  - For the military spouse exemption confirm eligibility and attach the nonresident service member’s January 2018 DD Form 2058 and the claimant’s or spouse’s military ID.
  - Confirm MyTax.DC.gov filing support for the specific refund category and year.
- **Federal copy.** For the 2026 filing season covering tax years beginning after 31 December 2024, [OTR Notice 2025-01](https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/page_content/attachments/OTR%20Notice%20030625.pdf) requires an electronic federal return including schedules and other IRS material with the DC return for single or married separate filers above $500,000 gross income. Use above $1,000,000 for married couples or registered domestic partners filing jointly or separately on a combined return. Confirm other statuses and later seasons separately.

## Completion checklist

- **Year.** Use 2025 figures only for 2025. Verify the current annual forms, indexed amounts and enacted conformity dates.
- **Residency:** the domicile and 183-day abode tests are applied and the excluded groups considered; part-year dates are documented.
- **Filing need:** gross income is compared with the DC threshold ("at least").
- **Federal AGI** is on Line 4, not taxable income.
- **Additions.** Check franchise tax, Schedule I, business adjustments, state bond exceptions and the exact 2025 stock transaction date.
- **Subtractions:** taxable Social Security (Line 10), income reported and taxed on a D-30 (Line 11), and Schedule I, Calculation B items.
- **Deduction type** matches the federal return. Itemized deductions exclude income taxes, and the 5% reduction applies above $200,000 ($100,000 MFS).
- **Credits:** DC EITC at the correct percentage for the year; the Schedule ELC, Schedule H and Schedule N conditions are checked.
- **D-30:** the need is considered for any business with DC-source gross income over $12,000.
- **Estimates and interest:** the D-2210 is reviewed. The 110% prior-year route is used only if the client was a full-year DC resident in the prior year.
- **Extension:** the FR-127 is filed with payment if a balance was expected.

## Sources

| Source and reading scope | URL | Read on |
| --- | --- | --- |
| Read for D.C. Law 26-189 §§7112–7113, 9003, effective, applicability and deduction, conformity and credit clauses | https://code.dccouncil.gov/us/dc/council/laws/26-189 | 2026-12-19 |
| Read for §47-1801.04(11), (42), (44)(D), index, residence and proration | https://code.dccouncil.gov/us/dc/council/code/sections/47-1801.04 | 2026-12-19 |
| Read for Home Rule Act §1-206.02(a)(5), personal income restriction | https://code.dccouncil.gov/us/dc/council/code/sections/1-206.02 | 2026-12-19 |
| Read for §47-1803.02, state bonds, benefits and part-year AGI | https://code.dccouncil.gov/us/dc/council/code/sections/47-1803.02 | 2026-12-19 |
| Read for §47-1808.01(3), services exclusion | https://code.dccouncil.gov/us/dc/council/code/sections/47-1808.01 | 2026-12-19 |
| Read for §47-1806.03(a)(11)–(e), rates and exceptions | https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.03 | 2026-12-19 |
| Read for §47-1806.04(f)–(g), EITC conditions, amended B-2 controlled by Law 26-189 | https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.04 | 2026-12-19 |
| Read for §47-1806.15, ELC conditions and indexing | https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.15 | 2026-12-19 |
| Read for §47-1806.06, property credit requirements and calculation | https://code.dccouncil.gov/us/dc/council/code/sections/47-1806.06 | 2026-12-19 |
| Read for §47-4213, monthly additions and overlap | https://code.dccouncil.gov/us/dc/council/code/sections/47-4213 | 2026-12-19 |
| Read for §47-4201, interest rate and period | https://code.dccouncil.gov/us/dc/council/code/sections/47-4201 | 2026-12-19 |
| Read for §47-4402, electronic payments and receipt | https://code.dccouncil.gov/us/dc/council/code/sections/47-4402 | 2026-12-19 |
| Read for Chapter 42 §47-4203, installments, interest and exemptions | https://code.dccouncil.gov/us/dc/council/code/titles/47/chapters/42/index.full.html | 2026-12-19 |
| Read for §47-1812.08(i), estimate declarations | https://code.dccouncil.gov/us/dc/council/code/sections/47-1812.08 | 2026-12-19 |
| Read for OTR EITC FAQ, year schedule, applications and eligibility | https://otr.cfo.dc.gov/page/eitc-faqs | 2026-12-19 |
| Read for OTR individual filing FAQ, refunds, filing, extensions and 2025 care limits | https://otr.cfo.dc.gov/page/individual-filings-faqs | 2026-12-19 |
| Read for OTR property relief page, 2025 Schedule H amounts and filing | https://otr.cfo.dc.gov/page/real-property-tax-reliefs-credits-and-deductions | 2026-12-19 |
| Read for OTR Notice 2025-01, electronic copies in the 2026 season | https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/page_content/attachments/OTR%20Notice%20030625.pdf | 2026-12-19 |
| Read for 2025 D-40 standalone, readable lines 4–40 and credit sequence | https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D40_Form_030526.pdf | 2026-12-19 |
| Read for 2025 Schedule S, Calculation G-1 and Calculation J | https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_Schedule_S_0002_030526.pdf | 2026-12-19 |
| Read for 2025 Schedule I, readable Calculations A and B fields | https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_Schedule_I_021226.pdf | 2026-12-19 |
| Read for 2025 D-30 instructions, gross income test and exclusions | https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D30_Book_Final_wLinks_02232026.pdf | 2026-12-19 |
| Read for 2026 D-40ES, due dates, payments, worksheet and 2025 extension | https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2026_D40ES_Book_wLinks04012026.pdf | 2026-12-19 |
| Read for 2025 D-2210, prior-year and estimated tax tests | https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D-2210_021226.pdf | 2026-12-19 |
| Read for 2025 D-40B, claimant declaration, supporting documents and refund | https://otr.cfo.dc.gov/sites/default/files/dc/sites/otr/publication/attachments/2025_D40B_Form_012026.pdf | 2026-12-19 |
| Read for IRS Bulletin 2025-45 standard deduction §.14(3), 2026 increment | https://www.irs.gov/irb/2025-45_IRB | 2026-12-19 |
| Read for IRS Bulletin 2026-48 standard deduction §.15(3), 2027 increment | https://www.irs.gov/irb/2026-48_irb | 2026-12-19 |

Not yet confirmed for filing are the final 2026 and 2027 annual layouts, indexed DC figures, childless EITC limits, part-year discrepancies, disputed deduction placement, nonitemizer charity and individual child credit. Use no prior-cycle figures as substitutes. Check this point with one of our partner accountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-19. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `dc-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/dc-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
