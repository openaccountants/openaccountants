---
name: ca-personal-credits
description: California personal income tax credits, reliefs and allowances for a Form 540 resident filer. This tax-year-2026 Guide supplies dated 2025 reference methods; actual 2026 parameters, form transfers and credit-use outcomes remain held where unverified. Who qualifies and how each is figured for the child and dependent care expenses credit (FTB 3506), joint custody head of household, dependent parent, senior head of household, child adoption costs and the nonrefundable renter's credit, with pointers for the exemption credits, CalEITC, the young child and foster youth credits, and the order credits are applied on Schedule P (540). Deductions and the standard deduction are routed to ca-income-tax and ca-540-individual-return.
version: "1.1"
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

# California personal credits on Form 540 – tax year 2026

> **Source and review history.** The original Guide was built from the 2025 Form 540 and its booklet, the 2025 form FTB 3506 and its instructions, the 2025 Schedule P (540) instructions and the 2025 FTB 3514 booklet, recorded as read on 2026-12-03. The earlier recorded review was by Raz Gasparyan on 2026-12-03; that history is not a new attestation of this update. The FTB had not published the final 2026 forms on 2026-12-03 (drafts of the 2026 Form 540 instructions, FTB 3506 and Schedule P are listed on its draft forms page, can be requested by email, and were not read), that dated publication observation is not a current absence claim. The 2025 amounts and field references below are historical reference material, not 2026 defaults. All outputs must be reviewed by a qualified tax professional before filing.

**Answer first, with the year established.** This Guide implements the bounded 2025 dependent-care calculation and admitted 2025 renter/refundable-credit screens below. It does not award an actual 2026 credit. The original overview of personal credits follows as dated reference material; unretained eligibility, current-year values and offset-order conditions remain non-usable. California gives a resident filer a set of personal credits that reduce tax on Form 540. The ones most often missed are the **child and dependent care expenses credit** (federal AGI $100,000 or less, care provided in California, figured on form FTB 3506, Form 540 line 40), the **joint custody head of household** or **dependent parent** credit (30% of tax, capped at $610 for 2025; claim one, not both), the **senior head of household** credit (2% of taxable income, capped at $1,860 for 2025, for a filer 65 or older whose qualifying individual died in one of the two prior years), the **child adoption costs** credit (50% of costs, capped at $2,500 per child) and the **nonrefundable renter's credit** (line 46). Nonrefundable means that the credit is not itself paid out; it does not mean every credit can reduce every tax component to nil. Actual offset floors, ordering, carryover and allowable use must be established separately. The original statement that only adoption carries forward remains an unverified legacy topic here, not a carryover award. The refundable CalEITC, young child and foster youth credits are claimed on form FTB 3514; their amounts are in `ca-income-tax`.

## Current applicability and non-usable outcomes

The new ordinary 3506 read is the **2025** form and instructions. The renter and refundable-credit clauses are the exact admitted 2025 contexts read earlier; their original dates/readers are retained. The methods do not prove unchanged 2026 legislation, issued 2026 fields or actual eligibility. Establish the applicable year before using a number, chart, field or prior-year worksheet. Do not use the phrase “2025–2026 filing cycle” to compute a 2026 return filed in 2027 from 2025 figures.

The full operative joint-custody, dependent-parent, senior-head-of-household and adoption clauses are not retained in this packet. Their formulas, conditions and boundary entries below are **historical, NON-USABLE for an actual claim here**, including a 2025 claim, until that ordinary legal context is established. This is a missing-rule hold, not merely a request for taxpayer facts. No containing Form 540 booklet request was made to recover excluded Schedule CA pages. The stopped Schedule P and 3514 documents, October announcement and unknown legacy statute failures were not re-requested.

The Schedule P floor/order and current investment-income legal bridge are also unresolved. Do not equate a form-stage computed credit, an old minimum-of-line-35 calculation, or an income threshold alone with the credit actually allowed. Actual 2026 amounts and form mapping remain non-usable; the original cases retain their financial history under the explicit case wrapper below. A named historical reviewer is not a new approval of this changed candidate.

## Scope and who this is for

In scope: full-year California residents filing Form 540 for 2026 who ask "which credits can I claim, and how much". Part-year residents and nonresidents file Form 540NR, whose credit rules differ; refer those (see "When to refuse or refer").

Out of scope, and where it lives:

- The standard deduction, itemized deductions and the other deductions and allowances: `ca-income-tax` (figures) and `ca-540-individual-return` (method).
- Exemption credit amounts and their phase-out, the renter's credit income limits and amounts, and the CalEITC, young child and foster youth credit amounts: `ca-income-tax`. This skill gives the conditions and links there for the figures.
- The pass-through entity elective tax credit: `ca-pte-elective-tax`. Business credits (research, College Access, others): not covered in this pack.
- The rest of the return, payments and assembly: `ca-540-individual-return` and `us-ca-return-assembly`.

The following Circular 230 citation is a legacy professional-review pointer; its body was not read for this update and does not certify current federal regulatory applicability. This Guide provides information and computations for professional review before filing. For any federal point that touches it, [Circular 230 §10.37](https://www.ecfr.gov/current/title-31/subtitle-A/part-10/subpart-B/section-10.37) requires the advice to rest on the client's actual facts and documents; do not assume a return will escape examination. No professional approval is asserted here.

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

1. **Use a legally established filing status and the correct year.** This Guide does not determine the filer’s federal or state status from raw household facts. For the dated 2025 care method, married/RDP filers generally need a joint return unless ALL the separate-return requirements below apply. The CalEITC separated-spouse rule is different; do not transfer one credit’s test to another. The legacy joint-custody/dependent-parent status statements remain subject to the missing-operative-context hold above.
2. **Dated 2025 child and dependent care form-stage calculation (FTB 3506, code 232).** This is not a verified 2026 worksheet or actual credit-use determination. Test ALL eight qualifications in the FTB 3506 instructions, Section C: joint return if married (unless the separate-return test in Section E is met), care in California for a qualifying person, care paid so you could work or look for work, earned income for you and your spouse, a home shared with the qualifying person for more than half the year, a provider who is not your spouse, the child's parent or your dependent (your own child only if 19 or older at year end), provider and person details reported, and federal AGI $100,000 or less. Then:
   - line 3: qualifying expenses, capped at $3,000 for one qualifying person or $6,000 for two or more (reduced by deductible and excluded employer benefits through Part IV, which also caps line 3 at the federal Form 2441, Part III, line 31 amount);
   - line 6: the smallest of lines 3, 4 and 5. On a joint return line 5 is the spouse/RDP’s applicable earned income; otherwise the form copies line 4. Use the complete monthly student/incapable-of-self-care rule below rather than inventing a spouse-income entry;
   - line 7: the decimal for your federal AGI from the line 7 chart (0.35 down to 0.20);
   - line 9: the decimal for your federal AGI from the line 9 chart (0.50, 0.43 or 0.34);
   - line 10 = line 6 × line 7 × line 9. The 2025 line 11 concerns 2024 expenses paid in 2025 and requires the actual 2024 return/instructions; no prior-year amount is computed here from current charts. Line 12 adds lines 10 and 11. The form’s line-40 transfer is a 2025 reference only; establish the actual tax-floor/order and year before claiming any calculated amount.
3. **Joint custody head of household (code 170) or dependent parent (code 173).** **Historical 2025 reference subject to the missing-operative-context hold above; not a usable claim determination.** Test the conditions in the boundary table, including that you paid more than half the household expenses of a home that was the child's main home for 146 to 219 days (joint custody head of household). Both use the same worksheet: Form 540 line 35 × 30%, capped at $610 (2025). Claim only one.
4. **Senior head of household (code 163).** **Historical 2025 reference subject to the missing-operative-context hold above; not a usable claim determination.** Taxable income (Form 540 line 19) × 2%, capped at $1,860 (2025), if the filer was 65 or older at year end, qualified as head of household in one of the two prior years for a qualifying individual who died in one of those years, and had AGI not over $98,652 (2025). Head of household status is not needed in the current year.
5. **Child adoption costs (code 197).** **Historical 2025 reference subject to the missing-operative-context hold above; not a usable claim determination.** For a child who was a US citizen or legal resident and in the custody of a California public agency or a California political subdivision, in the year the adoption becomes final: qualifying costs × 50%, capped at $2,500 per minor child; one worksheet per adoption. Reduce any deduction for the same costs by the credit. Carry any excess forward until used.
6. **Dated 2025 nonrefundable renter screen.** Apply the admitted qualification record and the corrected spouse/possessory-tax conditions below. Amounts and income limits remain in `ca-income-tax`, with the actual year and that Guide’s holds preserved. Do not silently resolve its admitted $107,987-versus-$107,988 joint-limit boundary conflict or copy a 2025 value into 2026. A permitted preliminary screen is not an actual credit award.
7. **Exemption-credit workflow, dated field references only.** The original lines 7 to 10 and 32 route personal, blind, senior and dependent credits and their limitation worksheet. Use `ca-income-tax` only for its actual verified year/scope; 2025 amounts are not 2026 defaults. The filer/dependent legal classifications, actual phase-out and current fields must be established before an amount is used; this Guide does not add a dependency/status calculator.
8. **Dated 2025 CalEITC, young child and foster youth screens.** The full gates below are from completed prior reads, reused without another request of the now-stopped 3514 document. Establish legally correct earned income and federal AGI, required valid IDs, age/qualifying-child and residence/dependency conditions; do not assume eligibility from low wages alone. The applicable investment-income threshold has an unresolved worksheet/statutory-announcement bridge, so actual CalEITC eligibility and dependent YCTC/FYTC outcomes remain held wherever that rule is material. No credit amount, refund or complete qualifying-child classification is awarded. Amounts/limits remain in `ca-income-tax` for their actual verified year only.
   - CalEITC: BOTH earned income AND federal AGI must satisfy the dated limit; the ordinary positive-earned-income route starts at $1. The filer must be at least 18 OR have a qualifying child, have the required SSN/ITIN for filer/spouse/qualifying children, live in California more than half the year, not be another taxpayer’s qualifying child, and not be claimable as another taxpayer’s dependent unless having a qualifying child. Wage income must satisfy the California-withholding condition. A joint spouse’s half-year-or-more nonresidency is a separate bar. Special military, IHSS/Medicaid elections, income definitions and the full CalEITC qualifying-child rules need their own established conditions; the care credit’s under-13 test is not a substitute.
   - Separated spouses/RDPs: a qualifying child must have lived with the filer more than half the year AND either the spouses lived apart for the last six months OR the specified California-law written-separation/decree-of-separate-maintenance rule applies AND they were not in the same household at year end. This is not the care credit’s three-part separate-return rule.
   - YCTC: BOTH routes require a qualifying child under six at the end of 2025. The allowed-CalEITC route is distinct from the otherwise-eligible-but-nonpositive-earned-income route. The latter ALSO requires no net losses above the dated $35,640 limit AND no wages/salaries/tips/other employee compensation above $35,640. These are 2025 parameters, not 2026 defaults. Require independently correct legal income/loss/compensation measures and the remaining “otherwise allowed” conditions; do not infer them from a negative earned-income number. The unresolved investment rule still matters.
   - FYTC: each claimant must be age 18 through 25 at the end of 2025, allowed CalEITC, and have been in foster care at age 13 or older through the California foster-care system. One spouse’s qualification does not automatically qualify the other. The full actual-year calculation and actual allowed-CalEITC predicate remain required.
9. **Placement and allowable use remain distinct.** Original 2025 pointers for one/two special credits (lines 43/44), three-or-more (Schedule P/line 45), AMT sections and business-credit-limit exceptions are retained below as unverified routing history. The exact Schedule P source is stopped, and no complete applicable offset/order proof was imported. Do not assert that every listed credit reduces tax to zero, use min(credit, line 35) as a universal allowed-credit rule, or award carryover/nonapplication of a limit. Hold actual allowable use and current-year transfers until the governing rules are established.

### Dated 2025 care prerequisites and worksheet boundaries

- **Qualifying person:** use ALL the 3506 requirements, not age alone. A child under 13 must satisfy ALL six tests: the specified relationship; under age 13; living with you for more than half the year; not providing more than half their own support; not filing a joint FEDERAL OR STATE income tax return with their spouse/RDP; and being a citizen or national of the U.S. OR a resident of the U.S., Canada or Mexico. The relationship list includes the specified child/sibling/descendant, lawful adoptive placement and authorized foster placement. A spouse/RDP incapable of self-care is another category. A person incapable of self-care may qualify as a dependent or under the listed would-be-dependent exceptions for gross income, joint return or the filer/spouse being claimable; do not invent a universal dependent-exemption requirement for that category. Actual legal classifications remain prerequisites.
- **Multiple claimants/parents:** when a child is a qualifying child of multiple taxpayers, with ALL other qualifying-child tests satisfied: if only one eligible claimant is the child’s parent, the parent prevails; if both claimants are parents but do not file jointly, the parent with longer residence prevails, or the higher-AGI parent if residence is equal; if eligible parents can claim but neither does, the highest-AGI claimant prevails ONLY if that claimant’s AGI exceeds the highest AGI of the eligible parents; if no parent can claim, the highest-AGI claimant prevails. For the separated-parent special rule, ALL four conditions must hold: qualifying age/incapacity when cared for; the listed divorce/legal-separation/terminated-RDP/written-separation OR last-six-months-apart condition; one/both parents’ custody for more than half the year; and one/both parents providing more than half the child’s support. A qualifying custodial parent may retain the care qualification despite release of the dependent exemption; the noncustodial parent does not qualify under that rule. Otherwise return to the ordinary rules. Custodial nights, the higher-AGI tie and the stated night-worker/school-residence qualification are not replaced by a decree alone. Line 2(d) also expressly denies a child credit at 50% or less physical custody. If these measures or their legal interaction do not establish the result, the actual shared-custody outcome is NON-USABLE; do not silently override one rule with another.
- **Married/RDP separate return:** ALL three home tests (apart throughout the last six months, qualifying person in the home more than half the year, filer paying over half the home cost) AND ALL other Section C qualifications are required. No status or custody award follows from a single six-month fact.
- **Care/provider/expense conditions:** required provider/person details, physical care address and payment evidence matter. Missing provider information is not automatic permanent denial: retain the request/explanation and the instructions’ due-diligence route. A care center must meet applicable state/local regulations. Current-credit expenses must be incurred AND paid in 2025 for California care; prior-year payments, current-year unpaid amounts and future-year prepayments use their proper separate-year rules. Exclude subsidized/reimbursed expenses, child support, prohibited related providers, kindergarten-or-higher tuition and overnight camp. Preschool and qualifying day camp are stated categories, not an exemption from all other tests.
- **Earned income/monthly deeming:** establish the legal earned-income components. For the student route the spouse must be a full-time student during ANY five months; a night/correspondence school is excluded. For each eligible student/incapable-of-self-care month, use the larger of actual income or $250 ($500 with two-or-more qualifying persons). Only ONE spouse can receive the deemed amount in the same month when both qualify; other months use actual income. Do not annualize one month or deem both spouses. Active-duty compensation is included in earned income under these instructions; separate military chart/MSRRA/current-year questions remain held.
- **Benefits before Part III:** if benefits were received, complete the 2025 Part IV first. Establish actual benefits excluding amounts already reported as wages, eligible incurred expenses, own/spouse earned income and the applicable plan limit. Line 22 is the smaller of the stated $5,000/$2,500 branch and the ACTUAL plan maximum. Section E item-1 filers use own income/$5,000; otherwise the separate-return branch uses spouse income/$2,500. This does not independently award a benefit exclusion, business deduction or care credit.
- **Ordinary employee-only Part IV profile:** only where actual lines 14/15 (grace-period carry/forfeit/carryforward) and line 23 (self-employment/partnership benefits) are independently zero, first set line 16=line 13 and line 24=line 16−line 23=line 16, because actual lines 14/15/23 are independently zero. Then follow the printed lines: 18=min(16,17); 21=min(18,19,20); apply actual-plan-capped line 22; line 25=0; line 26=max(min(21,22)−25,0); line 27=max(24−26,0). Reduce the $3,000/$6,000 expense cap by lines 25+26 on line 30; stop if nonpositive, subject to the separately held prior-year worksheet. Line 33 is the smallest of lines 30, 31 and the independently lawful federal Form 2441 Part III line-31 amount on line 32, then feeds Part III line 3. Do not default unknown inputs to zero. Nonzero carry/forfeit/self-employed benefits, their legal netting/definitions and unverified federal inputs require their complete rules before a dependent outcome.
- **Prior-year expenses:** the form’s 2024-expenses-paid-in-2025 worksheet requires the actual 2024 return and 2024 instructions/factors. Its line 14 explicitly refers to the 2024 California-AGI chart, whereas the newly read 2025 line-9 chart uses federal AGI. No earlier-year factor, grace-period result or 2026 worksheet is extrapolated here. The printed line-7 chart begins over $0; zero/negative chart treatment is not established by extrapolation and its actual dependent calculation remains held. The original prior-year topic is retained as a precise non-usable calculation hold, not dropped.

### Rates, bands and thresholds

| Item | Dated 2025 reference figure; not a 2026 default | Conditions | Source |
| --- | --- | --- | --- |
| Dependent care: federal AGI limit | $100,000 or less | Over $100,000: no credit (line 9 chart) | [2025 FTB 3506 instructions](https://www.ftb.ca.gov/forms/2025/2025-3506-instructions.html) |
| Dependent care: expense cap | $3,000 for one qualifying person; $6,000 for two or more | Form FTB 3506 line 3 | [2025 form FTB 3506](https://www.ftb.ca.gov/forms/2025/2025-3506.pdf) |
| Dependent care: deemed earned income of a student or disabled spouse | $250 a month; $500 with two or more qualifying persons | Actual qualifying monthly profile; student during any five months, no night/correspondence school; one spouse only in the same month | [2025 FTB 3506 instructions](https://www.ftb.ca.gov/forms/2025/2025-3506-instructions.html) |
| Dependent care: line 7 decimal | 0.35 at federal AGI over $0 through $15,000, falling by 0.01 for each $2,000 band, to 0.20 over $43,000 | Federal AGI, Form 540 line 13 | same |
| Dependent care: line 9 decimal | 0.50 at federal AGI $40,000 or less; 0.43 over $40,000 to $70,000; 0.34 over $70,000 to $100,000 | Federal AGI, Form 540 line 13 | same |
| Dependent care: employer benefits limit | $5,000; $2,500 if married or an RDP filing separately and required to enter the spouse's earned income | Part IV line 22 also cannot exceed the actual dependent-care plan maximum; full branch/eligibility required | [2025 form FTB 3506](https://www.ftb.ca.gov/forms/2025/2025-3506.pdf) |
| Joint custody head of household or dependent parent | 30% of Form 540 line 35, capped at $610 | Claim one only | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Joint custody head of household: days in the home | At least 146 and not more than 219 days | Your home, for which you paid more than half the household expenses, was the main home of your child, stepchild or grandchild | same |
| Senior head of household | 2% of Form 540 line 19, capped at $1,860; AGI not over $98,652 | Age 65 or older at year end | same |
| Child adoption costs | 50% of qualifying costs, capped at $2,500 per minor child | Year the adoption is final; carryover until used | same |

The joint-custody/dependent-parent/senior/adoption values and related boundaries remain historical unverified references under the explicit hold above; reading this table does not remove that hold. All form/line labels are dated 2025 references.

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
| Dependent care, shared custody | Apply the complete ordinary/special-parent and custodial rules above; line 2(d) states no credit at 50% or less physical custody. Do not replace nights/tie/night-work/all-other-qualification tests with a decree or a percentage alone; unresolved actual interaction is non-usable | same |
| Dependent care, child turns 13 during the year | Counts only for the part of the year the child was 12 | same |
| Dependent care, care given outside California | Does not qualify | same |
| Dependent care, costs that do not count | School tuition for kindergarten and up; overnight camp; amounts paid to your spouse, to the child's parent, or to your own child under 19 | same |
| Renter's credit, conditions | Full-year resident (part-year use Form 540NR); California AGI within the limit; rent paid on a California main home for at least half the year (a mobile home on rented land counts); not living more than half the year in the home of someone who can claim you as a dependent; property not exempt from property tax for more than half the year, with the stated exception where you OR your landlord paid possessory interest taxes; apply the booklet’s homeowner-exemption and whole-year separate-residence flow for each spouse/status. Both spouses claiming a homeowner exemption does not clear the credit. An otherwise qualifying separate-residence exception, including the joint-return half-credit entry where one spouse claimed the exemption, is not blanket permission for every married filer; hold an unresolved profile | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf), renter's credit qualification record |
| Renter's credit, spouses on separate returns | Spouses/RDPs filing separately who lived in the SAME rental may put the full amount on one return or half on each ONLY if BOTH qualify. A spouse who lived apart for the ENTIRE year and otherwise qualifies may claim only half. Preserve the joint-return homeowner/separate-residence exception rather than assuming a full credit. Amounts in `ca-income-tax` | same |
| Credit larger than tax | Nonrefundability does not establish the credit-specific offset floor/order or carryover. The original excess-lost/adoption-carry statement is historical and non-usable until its governing rules are established | [2025 Schedule P (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html) |
| Alternative minimum tax | Original 2025 routing history: dependent care A1/excess tax; joint custody/dependent parent/senior/renter B1; adoption B2. These sections/floors/order are unverified here and cannot be used to award an actual credit; do not collapse them into a universal tax-to-zero rule | [2025 Schedule P (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html) |

### Red flags to raise with the client

- A joint custody or dependent parent claim on a return marked head of household.
- Dependent care paid to a grandparent who is also claimed as a dependent, or to the other parent.
- A renter's credit where the client or spouse also claims a homeowner's exemption on any property.
- Federal Form 2441 credit figures carried straight onto form FTB 3506: the California form uses its own charts and limits, and takes from Form 2441 only the Part IV inputs its lines 14 and 32 name.

## Worked cases

**Original financial history, not actual claims.** Both whole cases, all financial inputs/outputs and their complete check blocks below remain exact. The care-form arithmetic uses dated 2025 factors, but the cases do not establish every eligibility fact, an actual 2025 tax-table-row match, Schedule P offset/order or any 2026 form/rate/parameter. The tax-table amounts, deduction/exemption inputs and min-of-line-35 usage are historical worksheet inputs, not newly verified legal amounts or a universal credit-use method. An IRA-type adjustment is not an allowance/deduction-timing determination. Actual dependent eligibility, tax, used credit and the stated total saving are NON-USABLE until those governing facts AND rules are established; do not add fictional premises to force the old outputs.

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
- Military personnel domiciled outside California: the dated 2025 instructions adjust federal AGI for the line-7/line-9 charts while separately including active-duty pay as earned income. This is not a universal exclusion from earned income or a complete military/MSRRA/current-year method. The actual special outcome remains held.
- A custody arrangement with no decree or written agreement, or where both parents claim the same child: refer before claiming joint custody head of household or dependent care.
- Adoptions of a child who was not in the custody of a California public agency or political subdivision, or from other states or abroad: not this credit. Federal adoption credit questions go to the federal return.
- Alternative minimum tax with business credits or credit carryovers: complete Schedule P (540) and refer the credit ordering for review.
- Do not state a 2026 amount, credit-use result or field map as verified unless its applicable primary context is actually established. The old draft listing does not prove current nonpublication. The investment-income legal bridge, unretained ordinary credit clauses, special classifications and current offset/order remain explicit non-usable rules, not merely missing client figures.

## Filing and payment

| Step | Where | Source |
| --- | --- | --- |
| Dependent care credit | Form FTB 3506, attached; result on Form 540 line 40 | [2025 form FTB 3506](https://www.ftb.ca.gov/forms/2025/2025-3506.pdf) |
| One or two special credits | Form 540 lines 43 and 44, with credit name, code and amount | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Three or more special credits, or AMT | Schedule P (540), Part III, attached; total on Form 540 line 45 | [2025 Schedule P (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html) |
| Renter's credit | Form 540 line 46, after the qualification record; keep landlord and address records | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| CalEITC, young child and foster youth credits | Form FTB 3514, attached | [2025 FTB 3514 booklet](https://www.ftb.ca.gov/forms/2025/2025-3514-booklet.html) |
| Due | Ordinary calendar-2026 return date is April 15, 2027 on the admitted fixed-date rule; this does not establish current credit forms, a refund-claim window or actual entitlement | `ca-540-individual-return` |

## Completion checklist

- [ ] Actual year and legally established status first; unverified 2026 fields/amounts and unretained ordinary credit branches remain non-usable.
- [ ] FTB 3506: eight qualifications met, care in California, provider details complete, line 3 cap, line 6 smallest-of, line 7 and line 9 decimals from federal AGI.
- [ ] Joint custody head of household or dependent parent: conditions tested; only one claimed.
- [ ] Senior head of household, adoption and renter's credit tested against their conditions.
- [ ] Exemption credits, CalEITC, young child and foster youth credits taken from `ca-income-tax`.
- [ ] Actual credit-use floor/order and current forms established before any placement or amount used; no universal min(credit, line 35) or tax-to-zero shortcut.
- [ ] Every 2025 reference stays dated; actual 2026 law/form scope is established rather than assumed from a publication date or draft listing.

## Mistakes to avoid

- **11 December 2026:** a 2025 calculation is not a 2026 entitlement. Do not skip BOTH-spouse renter qualification, the possessory-tax exception, the complete nonpositive-income YCTC conjunction or the actual-plan cap. A calculated nonrefundable credit is not automatically usable against all tax. Preserve old outputs as history when their legal/tax-table/order predicates are unproved.

## Sources

The original 3 December source rows and dates below are preserved as history, not a new full-body read or renewed accountant approval. This writer newly read only the original 2025 3506 instructions and two-page form on 11 December. The previously read precise renter and refundable-credit contexts were reused with their original reader/date; no new request of the now-stopped 3514 document or a containing Form 540 booklet was made. Full source-version/stop/native-output boundaries are in the sole claims ledger.

| Source | URL | Read on |
| --- | --- | --- |
| 2025 Form 540 and Personal Income Tax Booklet. Read for lines 40 and 43 to 46, the joint custody head of household (code 170), dependent parent (173), senior head of household (163) and child adoption costs (197) conditions and worksheets ($610, 30%, 146 to 219 days, $1,860, 2%, $98,652, $2,500, 50%), and the nonrefundable renter's credit qualification record, the 2025 tax table (rows 58,051, 59,051 and 78,551) and Form 540 lines 7, 10 and 18 for the worked cases. | https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf | 2026-12-03 |
| 2025 form FTB 3506, Child and Dependent Care Expenses Credit. Read for Part III lines 3 to 12 ($3,000 and $6,000) and Part IV line 22 ($5,000 and $2,500). | https://www.ftb.ca.gov/forms/2025/2025-3506.pdf | 2026-12-03 |
| 2025 Instructions for form FTB 3506. Read for Sections C to F (qualifications, qualifying person, separate returns, nonresidents), the line 5 deemed income ($250 and $500), the line 7 and line 9 charts, the 50% physical custody rule and the costs that do not qualify. | https://www.ftb.ca.gov/forms/2025/2025-3506-instructions.html | 2026-12-03 |
| 2025 Schedule P (540) instructions. Read for the credit sections A1, B1 and B2, the Form 540 lines 43 to 45 rule and the $5,000,000 business credit limitation and the credits it does not apply to. | https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html | 2026-12-03 |
| 2025 FTB 3514 booklet. Read for the CalEITC, young child and foster youth credit conditions. | https://www.ftb.ca.gov/forms/2025/2025-3514-booklet.html | 2026-12-03 |
| FTB draft tax forms page. Read for the listing of the 2026 drafts (Form 540 instructions dated 11/20/2026, FTB 3506 dated 09/09/2026, Schedule P (540) dated 09/15/2026) and the statement that drafts "can be requested by email" and are not to be relied on. The drafts themselves were not read. | https://www.ftb.ca.gov/forms/draft-tax-forms.html | 2026-12-03 |

**Original 3 December unresolved-source record (historical, not a current absence claim):** every 2026 amount in this skill (the $610 and $1,860 caps, the $98,652 AGI limit, and the FTB 3506 charts and limits); the FTB had not published the final 2026 Form 540 booklet, form FTB 3506 or Schedule P (540) on 2026-12-03; the 2026 drafts on its draft forms page (FTB 3506 dated 09/09/2026, Form 540 instructions dated 11/20/2026) were not read; so the 2025 amounts are shown for the 2025-2026 filing cycle. Any federal change to the dependent care credit or the employer benefit exclusion applies in California only to the extent California conforms; FTB 3506 Part IV lines 14 and 32 take amounts from federal Form 2441, so a federal change can reach the California figure through them, and the 2026 FTB 3506 charts and Part IV limit are unconfirmed until the FTB publishes them. The Revenue and Taxation Code sections behind these credits were not opened (leginfo.legislature.ca.gov blocked the automated read); the rules here are as the FTB forms and instructions state them.


### Actual 11 December read/reuse boundary

| Primary context | URL | Actual original read date |
| --- | --- | --- |
| Newly read complete relevant 2025 qualifications/definitions, separate-return/provider/expense/monthly-income charts and Part IV/prior-year limits; no 2026 or linked federal-body certification | https://www.ftb.ca.gov/forms/2025/2025-3506-instructions.html | 2026-12-11 |
| Newly read complete two-page 2025 form, field/order/plan-cap and worksheet text; only the stated ordinary employee profile implemented, not unproved carry/forfeit/special/federal calculations | https://www.ftb.ca.gov/forms/2025/2025-3506.pdf | 2026-12-11 |
| REUSE ONLY: previously read 2025 renter record L2394–2450, original reader/date preserved; no new booklet request or excluded Schedule CA body recovery | https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf | 2026-12-11 |
| REUSE ONLY: previously read 2025 CalEITC/separate-spouse/YCTC/FYTC gates; exact document now stopped after an actual403, no retry or format/consumer recovery | https://www.ftb.ca.gov/forms/2025/2025-3514-booklet.html | 2026-12-11 |

Not yet confirmed: current non-usable boundaries include actual 2026 parameters/fields; credit offset/order/AMT/carryover and business-limit exceptions; full joint-custody/dependent-parent/senior/adoption operative context; current CalEITC investment-income bridge (2025 worksheet $4,814 versus the statutory-announcement $3,400 description), full CalEITC qualifying-child/income-definition calculations and the consequential allowed-credit predicates; renter exact joint-limit boundary; unresolved shared-custody interactions; 2024 worksheet factors, nonzero carry/forfeit/self-employed benefit rules, lawful federal inputs, actual tax-table-row matches, special residence/military/classifications and actual claim/submission outcomes. These require law or version context where stated, not simply more bank facts. Actual stopped Schedule P/3514/October and unknown legacy statute histories remain unchanged. No new read of Book540 or blocked Schedule CA pages, no current 2026 publication-absence claim and no professional attestation.
