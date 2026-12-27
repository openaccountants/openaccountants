---
name: ca-personal-credits
description: "California personal income tax credits, reliefs and allowances for a Form 540 resident filer, tax year 2026. Who qualifies and how each is figured for the child and dependent care expenses credit (FTB 3506), joint custody head of household, dependent parent, senior head of household, child adoption costs and the nonrefundable renter's credit, with pointers for the exemption credits, CalEITC, the young child and foster youth credits, and the order credits are applied on Schedule P (540). Deductions and the standard deduction are routed to ca-income-tax and ca-540-individual-return."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ca-personal-credits"
  jurisdiction: "US-CA"
  tax_year: "2026"
  last_updated: "2026-12-03"
  reviewed_by: "Raz Gasparyan"
---

# California personal credits on Form 540 – tax year 2026

> **Source-cited, accountant-approved.** Built from the 2025 Form 540 and its booklet, the 2025 form FTB 3506 and its instructions, the 2025 Schedule P (540) instructions and the 2025 FTB 3514 booklet, read on 2026-12-03. Reviewed and approved by Raz Gasparyan on 2026-12-03. The FTB had not published the final 2026 forms on 2026-12-03 (drafts of the 2026 Form 540 instructions, FTB 3506 and Schedule P are listed on its draft forms page, can be requested by email, and were not read), so every amount below is the 2025 amount, shown for the 2025-2026 filing cycle. All outputs must be reviewed by a qualified tax professional before filing.

**Answer first.** California gives a resident filer a set of personal credits that reduce tax on Form 540. The ones most often missed are the **child and dependent care expenses credit** (federal AGI $100,000 or less, care provided in California, figured on form FTB 3506, Form 540 line 40), the **joint custody head of household** or **dependent parent** credit (30% of tax, capped at $610 for 2025; claim one, not both), the **senior head of household** credit (2% of taxable income, capped at $1,860 for 2025, for a filer 65 or older whose qualifying individual died in one of the two prior years), the **child adoption costs** credit (50% of costs, capped at $2,500 per child) and the **nonrefundable renter's credit** (line 46). All of these are nonrefundable: they reduce tax to nil but are not paid out, and only the adoption credit carries forward. The refundable CalEITC, young child and foster youth credits are claimed on form FTB 3514; their amounts are in `ca-income-tax`.

## Scope and who this is for

In scope: full-year California residents filing Form 540 for 2026 who ask "which credits can I claim, and how much". Part-year residents and nonresidents file Form 540NR, whose credit rules differ; refer those (see "When to refuse or refer").

Out of scope, and where it lives:

- The standard deduction, itemized deductions and the other deductions and allowances: `ca-income-tax` (figures) and `ca-540-individual-return` (method).
- Exemption credit amounts and their phase-out, the renter's credit income limits and amounts, and the CalEITC, young child and foster youth credit amounts: `ca-income-tax`. This skill gives the conditions and links there for the figures.
- The pass-through entity elective tax credit: `ca-pte-elective-tax`. Business credits (research, College Access, others): not covered in this pack.
- The rest of the return, payments and assembly: `ca-540-individual-return` and `us-ca-return-assembly`.

This Guide provides information and computations for professional review before filing. For any federal point that touches it, [Circular 230 §10.37](https://www.ecfr.gov/current/title-31/subtitle-A/part-10/subpart-B/section-10.37) requires the advice to rest on the client's actual facts and documents; do not assume a return will escape examination. No professional approval is asserted here.

## Ask the client first

1. **Filing status for 2026, and if married or in a registered domestic partnership (RDP), did you live apart?** For all of 2026, or for the last six months? Several credits turn on this.
2. **Children and other dependents:** names, dates of birth, SSN or ITIN, how many nights each lived with you, and any custody decree or written agreement.
3. **Child or dependent care paid in 2026:** provider name, address and taxpayer ID, where the care was given (it must be in California), amounts, and any employer dependent care benefits (Form W-2 box 10).
4. **Earned income of each spouse**, and whether a spouse was a full-time student or unable to care for themselves for any month.
5. **Federal AGI and California AGI for 2026** (Form 540 lines 13 and 17), and Form 540 line 35 tax: the caps and the tax the credits can offset.
6. **Age on December 31, 2026**, and whether a person you kept a home for as head of household died in 2024 or 2025.
7. **An adoption made final in 2026?** Was the child in the custody of a California public agency? Costs paid.
8. **Did you rent your main home in California for at least half of 2026?** Was anyone in your household granted a homeowner's property tax exemption?
9. **A parent you support:** did you pay more than half the cost of your dependent mother's or father's home?

## The method, step by step

1. **Settle filing status first.** Joint custody head of household and dependent parent are barred on a joint, head of household or qualifying surviving spouse return; the dependent care credit generally requires a joint return if married. A status change can win or lose a credit.
2. **Child and dependent care expenses credit (FTB 3506, code 232).** Test the eight qualifications in the FTB 3506 instructions, Section C: joint return if married (unless the separate-return test in Section E is met), care in California for a qualifying person, care paid so you could work or look for work, earned income for you and your spouse, a home shared with the qualifying person for more than half the year, a provider who is not your spouse, the child's parent or your dependent (your own child only if 19 or older at year end), provider and person details reported, and federal AGI $100,000 or less. Then:
   - line 3: qualifying expenses, capped at $3,000 for one qualifying person or $6,000 for two or more (reduced by deductible and excluded employer benefits through Part IV, which also caps line 3 at the federal Form 2441, Part III, line 31 amount);
   - line 6: the smallest of line 3, your earned income and your spouse's earned income (for each month a spouse was a full-time student or incapable of self-care, use the larger of that month's actual earned income or $250, $500 with two or more qualifying persons);
   - line 7: the decimal for your federal AGI from the line 7 chart (0.35 down to 0.20);
   - line 9: the decimal for your federal AGI from the line 9 chart (0.50, 0.43 or 0.34);
   - credit = line 6 × line 7 × line 9, plus any credit for prior-year expenses paid in 2026 (line 11 worksheet). Enter on Form 540 line 40.
3. **Joint custody head of household (code 170) or dependent parent (code 173).** Test the conditions in the boundary table, including that you paid more than half the household expenses of a home that was the child's main home for 146 to 219 days (joint custody head of household). Both use the same worksheet: Form 540 line 35 × 30%, capped at $610 (2025). Claim only one.
4. **Senior head of household (code 163).** Taxable income (Form 540 line 19) × 2%, capped at $1,860 (2025), if the filer was 65 or older at year end, qualified as head of household in one of the two prior years for a qualifying individual who died in one of those years, and had AGI not over $98,652 (2025). Head of household status is not needed in the current year.
5. **Child adoption costs (code 197).** For a child who was a US citizen or legal resident and in the custody of a California public agency or a California political subdivision, in the year the adoption becomes final: qualifying costs × 50%, capped at $2,500 per minor child; one worksheet per adoption. Reduce any deduction for the same costs by the credit. Carry any excess forward until used.
6. **Nonrefundable renter's credit (line 46).** Work through the qualification record in the Form 540 booklet (conditions in the boundary table). Income limits and amounts: `ca-income-tax`.
7. **Exemption credits (lines 7 to 10, line 32).** Personal, blind, senior and dependent credits are figured on the face of Form 540 and reduced above the AGI thresholds on the line 32 worksheet. Amounts and thresholds: `ca-income-tax`.
8. **CalEITC, young child and foster youth credits (FTB 3514).** Refundable; claimed on form FTB 3514 after the nonrefundable credits. Conditions: a valid SSN or ITIN for the filer, spouse and any qualifying child; earned income and federal AGI inside the FTB 3514 limits; investment income not over the limit; the young child credit needs CalEITC eligibility (or zero or negative earned income within the FTB 3514 limits) and a qualifying child under 6 at year end; the foster youth credit needs the filer to be allowed CalEITC, 18 to under 26 at year end, and to have been placed in California foster care at 13 or older. Amounts and limits: `ca-income-tax`.
9. **Place the credits on the return.** One or two special credits go on Form 540 lines 43 and 44 with name, code and amount; three or more go on Schedule P (540), Part III, with the total on line 45. A filer with alternative minimum tax, or with credits that cannot go below tentative minimum tax, completes Schedule P to apply them in the right section. The $5,000,000 business credit limit for 2024 to 2026 does not apply to any credit in this skill; these are applied after any business credits.

### Rates, bands and thresholds

| Item | Figure (2025-2026 filing cycle) | Conditions | Source |
| --- | --- | --- | --- |
| Dependent care: federal AGI limit | $100,000 or less | Over $100,000: no credit (line 9 chart) | [2025 FTB 3506 instructions](https://www.ftb.ca.gov/forms/2025/2025-3506-instructions.html) |
| Dependent care: expense cap | $3,000 for one qualifying person; $6,000 for two or more | Form FTB 3506 line 3 | [2025 form FTB 3506](https://www.ftb.ca.gov/forms/2025/2025-3506.pdf) |
| Dependent care: deemed earned income of a student or disabled spouse | $250 a month; $500 with two or more qualifying persons | Line 5; one spouse only in the same month | [2025 FTB 3506 instructions](https://www.ftb.ca.gov/forms/2025/2025-3506-instructions.html) |
| Dependent care: line 7 decimal | 0.35 at federal AGI $15,000 or less, falling by 0.01 for each $2,000 band, to 0.20 over $43,000 | Federal AGI, Form 540 line 13 | same |
| Dependent care: line 9 decimal | 0.50 at federal AGI $40,000 or less; 0.43 over $40,000 to $70,000; 0.34 over $70,000 to $100,000 | Federal AGI, Form 540 line 13 | same |
| Dependent care: employer benefits limit | $5,000; $2,500 if married or an RDP filing separately and required to enter the spouse's earned income | Part IV line 22 | [2025 form FTB 3506](https://www.ftb.ca.gov/forms/2025/2025-3506.pdf) |
| Joint custody head of household or dependent parent | 30% of Form 540 line 35, capped at $610 | Claim one only | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Joint custody head of household: days in the home | At least 146 and not more than 219 days | Your home, for which you paid more than half the household expenses, was the main home of your child, stepchild or grandchild | same |
| Senior head of household | 2% of Form 540 line 19, capped at $1,860; AGI not over $98,652 | Age 65 or older at year end | same |
| Child adoption costs | 50% of qualifying costs, capped at $2,500 per minor child | Year the adoption is final; carryover until used | same |

## Boundary and exception table

| Situation | Rule | Source |
| --- | --- | --- |
| Qualifies for both joint custody head of household and dependent parent | Claim only one; the booklet says to select the credit that allows the maximum benefit. Both use the same 30% worksheet and $610 cap | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Joint custody head of household, filing status | Not on a joint, head of household or qualifying surviving spouse return. Single, or married or an RDP who lived apart all year and files separately | same |
| Joint custody head of household, custody | Must be in a decree of dissolution or legal separation, or in a written agreement between the parents while proceedings are under way. A married child must be one you can claim a dependent exemption credit for | same |
| Joint custody head of household, household expenses | You must have furnished more than one-half the household expenses for the home | same |
| Joint custody head of household, child in the home 220 days or more | Outside the 146 to 219 day range: the credit is not available. Test head of household status instead (`ca-540-individual-return`) | same |
| Dependent parent | Only on a married or RDP separate return; spouse not in the household for the last six months; over half the household costs of a dependent parent's home paid, whether or not the parent lived with you | same |
| Senior head of household, filer not head of household this year | Allowed: current-year head of household status is not required | same |
| Senior head of household, 65th birthday on January 1 | Treated as 65 on the previous December 31 | same |
| Adoption from another state or country, a child not in the custody of a California public agency or political subdivision, or a child who is not a US citizen or legal resident | No credit | same |
| Adoption, costs that count | Fees for the Department of Social Services or a licensed adoption agency, unreimbursed medical expenses and the adoptive family's travel, if directly related to the adoption | same |
| Earlier failed adoption followed by a successful one | Treated as one effort; earlier costs count | same |
| Dependent care, married filing separately | Allowed only if you lived apart for the last six months, the qualifying person lived in your home more than half the year, and you paid over half the cost of the home | [2025 FTB 3506 instructions](https://www.ftb.ca.gov/forms/2025/2025-3506-instructions.html) |
| Dependent care, shared custody | Only one parent can claim the child as a qualifying person. A parent with 50% or less physical custody does not qualify | same |
| Dependent care, child turns 13 during the year | Counts only for the part of the year the child was 12 | same |
| Dependent care, care given outside California | Does not qualify | same |
| Dependent care, costs that do not count | School tuition for kindergarten and up; overnight camp; amounts paid to your spouse, to the child's parent, or to your own child under 19 | same |
| Renter's credit, conditions | Full-year resident (part-year use Form 540NR); California AGI within the limit; rent paid on a California main home for at least half the year (a mobile home on rented land counts); not living more than half the year in the home of someone who can claim you as a dependent; property not exempt from property tax for more than half the year; neither you nor your spouse received a homeowner's property tax exemption at any time in the year, unless you lived apart all year and only your spouse received it, for a separate residence | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf), renter's credit qualification record |
| Renter's credit, spouses on separate returns | Spouses sharing a rental may put the full amount on one return or half on each; a spouse who lived apart all year and qualifies may claim only half the credit. Amounts in `ca-income-tax` | same |
| Credit larger than tax | Nonrefundable: the excess is lost, except the adoption credit, which carries forward | [2025 Schedule P (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html) |
| Alternative minimum tax | Complete Schedule P (540). Dependent care is in Section A1 (credits that reduce excess tax); joint custody head of household, dependent parent, senior head of household and the renter's credit are in Section B1; the adoption credit is in Section B2 | [2025 Schedule P (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html) |

### Red flags to raise with the client

- A joint custody or dependent parent claim on a return marked head of household.
- Dependent care paid to a grandparent who is also claimed as a dependent, or to the other parent.
- A renter's credit where the client or spouse also claims a homeowner's exemption on any property.
- Federal Form 2441 credit figures carried straight onto form FTB 3506: the California form uses its own charts and limits, and takes from Form 2441 only the Part IV inputs its lines 14 and 32 name.

## Worked cases

### Case 1: married couple, two children in daycare

A married couple filing jointly has two children aged 3 and 6 in a licensed daycare in Los Angeles. They paid $7,000 for the year. Each spouse earned $45,000 in wages. Federal AGI and California AGI are both $90,000 and they take the standard deduction. No employer benefits.

Line 3 is capped at $6,000 for two qualifying persons. Line 6 is $6,000, the smallest of $6,000 and each spouse's earned income. Federal AGI over $43,000 gives line 7 of 0.20, so line 8 is $1,200. Federal AGI over $70,000 and not over $100,000 gives line 9 of 0.34. The credit is $1,200 × 0.34 = $408 on Form 540 line 40.

Check that there is tax for it to reduce. Taxable income is $90,000 less the 2025 joint standard deduction of $11,412 (`ca-income-tax`) = $78,588, and the 2025 tax table gives $1,872 for a joint return. Less exemption credits of $1,256 (two personal and two dependent credits at the 2025 amounts in `ca-income-tax`), Form 540 line 35 is $616. The $408 credit is below that, so all of it is used. These are 2025 form and table amounts, pending the 2026 FTB 3506 and tax table.

```oa-check
name: CA FTB 3506 joint filers, two children, federal AGI 90000 (2025 form amounts)
inputs:
  expenses: 7000
  cap_two_or_more: 6000
  earned_you: 45000
  earned_spouse: 45000
  line7: 0.20
  line9: 0.34
  agi: 90000
  std_deduction: 11412
  line31_tax_table: 1872
  exemption_credits: 1256
steps:
  - line3: min(expenses, cap_two_or_more)
  - line6: min(line3, earned_you, earned_spouse)
  - line8: line6 * line7
  - credit: round(line8 * line9, 0)
  - taxable: agi - std_deduction
  - line35: max(line31_tax_table - exemption_credits, 0)
  - used: min(credit, line35)
expected:
  line3: 6000
  line6: 6000
  line8: 1200
  credit: 408
  taxable: 78588
  line35: 616
  used: 408
```

### Case 2: the $70,000 step on line 9, worked both ways (decision)

A single parent files as head of household with one child aged 4 in daycare in California, at a cost of $5,000. Wages are $70,500, which is also federal AGI and California AGI; standard deduction; no employer benefits. The parent is weighing a $1,000 adjustment that lowers federal and California AGI alike, such as a deductible IRA contribution. Should they make it before filing?

Line 3 is capped at $3,000 for one qualifying person, line 6 is $3,000, and federal AGI over $43,000 gives line 7 of 0.20, so line 8 is $600.

- **Without it:** federal AGI $70,500 is over $70,000, so line 9 is 0.34 and the credit is $600 × 0.34 = $204. Taxable income $59,088 gives $1,092 from the 2025 tax table (head of household); less $628 of exemption credits (one personal, one dependent, 2025 amounts in `ca-income-tax`), line 35 is $464, so all $204 is used. Tax after the credit: $260.
- **With it:** federal AGI $69,500 is not over $70,000, so line 9 is 0.43 and the credit is $600 × 0.43 = $258. Taxable income $58,088 gives $1,052; line 35 is $424, so all $258 is used. Tax after the credit: $166.

The adjustment is worth $54 more in this credit and $94 less California tax in all ($40 of it from the lower taxable income). Its federal effect comes on top and is figured in `ca-540-individual-return`. The figure that decides it is the line 9 step at $70,000 federal AGI. Test line 35 before relying on any step: at this income a joint return with two dependents has no tax left after exemption credits, so the credit is worth nothing there. The same kind of step at $100,000 takes the credit to nil. These are 2025 form and table amounts.

```oa-check
name: CA FTB 3506 line 9 step at federal AGI 70000, head of household, one child, with and without a 1000 adjustment (2025 form amounts)
inputs:
  expenses: 5000
  cap_one: 3000
  earned: 70500
  line7: 0.20
  agi_without: 70500
  adjustment: 1000
  std_deduction: 11412
  tax_without: 1092
  tax_with: 1052
  exemption_credits: 628
steps:
  - line3: min(expenses, cap_one)
  - line6: min(line3, earned)
  - line8: line6 * line7
  - agi_with: agi_without - adjustment
  - taxable_without: agi_without - std_deduction
  - taxable_with: agi_with - std_deduction
  - credit_without: round(line8 * 0.34, 0)
  - credit_with: round(line8 * 0.43, 0)
  - line35_without: tax_without - exemption_credits
  - line35_with: tax_with - exemption_credits
  - used_without: min(credit_without, line35_without)
  - used_with: min(credit_with, line35_with)
  - credit_gain: used_with - used_without
  - net_without: line35_without - used_without
  - net_with: line35_with - used_with
  - total_ca_saving: net_without - net_with
expected:
  line3: 3000
  line6: 3000
  line8: 600
  agi_with: 69500
  taxable_without: 59088
  taxable_with: 58088
  credit_without: 204
  credit_with: 258
  line35_without: 464
  line35_with: 424
  used_without: 204
  used_with: 258
  credit_gain: 54
  net_without: 260
  net_with: 166
  total_ca_saving: 94
```

## When to refuse or refer

- Part-year residents and nonresidents (Form 540NR): the credit rules differ on that form; dependent care needs California-source earned income for a nonresident, and earned income while resident or California-source earned income while nonresident for a part-year resident. Refer to `ca-residency-leaving-california` and an accountant.
- Military personnel domiciled outside California: dependent care uses federal AGI less military pay. Refer.
- A custody arrangement with no decree or written agreement, or where both parents claim the same child: refer before claiming joint custody head of household or dependent care.
- Adoptions of a child who was not in the custody of a California public agency or political subdivision, or from other states or abroad: not this credit. Federal adoption credit questions go to the federal return.
- Alternative minimum tax with business credits or credit carryovers: complete Schedule P (540) and refer the credit ordering for review.
- Do not state a 2026 amount as final until the 2026 FTB forms are published.

## Filing and payment

| Step | Where | Source |
| --- | --- | --- |
| Dependent care credit | Form FTB 3506, attached; result on Form 540 line 40 | [2025 form FTB 3506](https://www.ftb.ca.gov/forms/2025/2025-3506.pdf) |
| One or two special credits | Form 540 lines 43 and 44, with credit name, code and amount | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Three or more special credits, or AMT | Schedule P (540), Part III, attached; total on Form 540 line 45 | [2025 Schedule P (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html) |
| Renter's credit | Form 540 line 46, after the qualification record; keep landlord and address records | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| CalEITC, young child and foster youth credits | Form FTB 3514, attached | [2025 FTB 3514 booklet](https://www.ftb.ca.gov/forms/2025/2025-3514-booklet.html) |
| Due | With the 2026 return, April 15, 2027 | `ca-540-individual-return` |

## Completion checklist

- [ ] Filing status settled before any credit is tested.
- [ ] FTB 3506: eight qualifications met, care in California, provider details complete, line 3 cap, line 6 smallest-of, line 7 and line 9 decimals from federal AGI.
- [ ] Joint custody head of household or dependent parent: conditions tested; only one claimed.
- [ ] Senior head of household, adoption and renter's credit tested against their conditions.
- [ ] Exemption credits, CalEITC, young child and foster youth credits taken from `ca-income-tax`.
- [ ] Credits placed on lines 40, 43 to 46 or Schedule P (540); total nonrefundable credits not more than tax.
- [ ] Every 2025 amount flagged for replacement once the 2026 forms are out.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| 2025 Form 540 and Personal Income Tax Booklet. Read for lines 40 and 43 to 46, the joint custody head of household (code 170), dependent parent (173), senior head of household (163) and child adoption costs (197) conditions and worksheets ($610, 30%, 146 to 219 days, $1,860, 2%, $98,652, $2,500, 50%), and the nonrefundable renter's credit qualification record, the 2025 tax table (rows 58,051, 59,051 and 78,551) and Form 540 lines 7, 10 and 18 for the worked cases. | https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf | 2026-12-03 |
| 2025 form FTB 3506, Child and Dependent Care Expenses Credit. Read for Part III lines 3 to 12 ($3,000 and $6,000) and Part IV line 22 ($5,000 and $2,500). | https://www.ftb.ca.gov/forms/2025/2025-3506.pdf | 2026-12-03 |
| 2025 Instructions for form FTB 3506. Read for Sections C to F (qualifications, qualifying person, separate returns, nonresidents), the line 5 deemed income ($250 and $500), the line 7 and line 9 charts, the 50% physical custody rule and the costs that do not qualify. | https://www.ftb.ca.gov/forms/2025/2025-3506-instructions.html | 2026-12-03 |
| 2025 Schedule P (540) instructions. Read for the credit sections A1, B1 and B2, the Form 540 lines 43 to 45 rule and the $5,000,000 business credit limitation and the credits it does not apply to. | https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html | 2026-12-03 |
| 2025 FTB 3514 booklet. Read for the CalEITC, young child and foster youth credit conditions. | https://www.ftb.ca.gov/forms/2025/2025-3514-booklet.html | 2026-12-03 |
| FTB draft tax forms page. Read for the listing of the 2026 drafts (Form 540 instructions dated 11/20/2026, FTB 3506 dated 09/09/2026, Schedule P (540) dated 09/15/2026) and the statement that drafts "can be requested by email" and are not to be relied on. The drafts themselves were not read. | https://www.ftb.ca.gov/forms/draft-tax-forms.html | 2026-12-03 |

Not yet confirmed: every 2026 amount in this skill (the $610 and $1,860 caps, the $98,652 AGI limit, and the FTB 3506 charts and limits); the FTB had not published the final 2026 Form 540 booklet, form FTB 3506 or Schedule P (540) on 2026-12-03; the 2026 drafts on its draft forms page (FTB 3506 dated 09/09/2026, Form 540 instructions dated 11/20/2026) were not read; so the 2025 amounts are shown for the 2025-2026 filing cycle. Any federal change to the dependent care credit or the employer benefit exclusion applies in California only to the extent California conforms; FTB 3506 Part IV lines 14 and 32 take amounts from federal Form 2441, so a federal change can reach the California figure through them, and the 2026 FTB 3506 charts and Part IV limit are unconfirmed until the FTB publishes them. The Revenue and Taxation Code sections behind these credits were not opened (leginfo.legislature.ca.gov blocked the automated read); the rules here are as the FTB forms and instructions state them.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ca-personal-credits` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ca-personal-credits. If neither is available, confirm every figure against the official source pages cited above before relying on it.
