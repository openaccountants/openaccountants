---
name: us-social-security-benefits-taxation
description: "Calculate taxable US Social Security and equivalent tier 1 railroad retirement benefits for tax year 2026 under section 86. Covers modified AGI, tax-exempt interest counted once, net benefits and repayments, statutory 50% and 85% tiers, the USD 25,000/32,000 and 34,000/44,000 parameters and actual zero-base conditions, the lump-sum election, and coordination with eligible traditional IRA contributions when employer-plan coverage applies. Filing category, residency, contribution eligibility and coverage must already be established. Trigger on taxable Social Security, provisional income, combined income, SSA-1099, RRB-1099 or the Social Security tax torpedo. Federal only."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-social-security-benefits-taxation"
  jurisdiction: "US"
  tax_year: "2026"
  last_updated: "2026-12-04"
---

# Taxable Social Security benefits, tax year 2026

> **Working draft.** Uses the selected statutory provisions and IRS publications listed below. Establish the recipient, filing category, residency and applicable eligibility facts before computing a filing result.

**Answer first.** For the domestic method here, section 86 includes up to 85% of qualifying benefits. Its modified AGI already includes tax-exempt interest: add half the benefits to that amount, not the interest a second time. Compare this provisional income with the applicable base and adjusted base. Apply the 50%/85% formula and benefits cap below; these percentages are inclusion percentages, not tax rates. No category, treaty or deduction entitlement is inferred from missing facts.

## Scope and who this is for

Compute the federal taxable amount of qualifying Social Security retirement, survivor or disability benefits and the social-security-equivalent benefit (SSEB) portion of tier 1 railroad retirement benefits. Use the actual beneficiary's benefits, not another person's benefits merely paid through the same account. Non-SSEB tier 1, tier 2, vested dual and supplemental annuity benefits are outside this method. Treaty or other special exclusions must be independently established before applying a domestic result. [Section 86(d)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm); [Pub. 915, Introduction](https://www.irs.gov/pub/irs-pdf/p915.pdf).

Out of scope, and where it goes:

| Topic | Guide / boundary |
| --- | --- |
| The rest of Form 1040, standard deduction and tax brackets | `us-federal-income-tax-return-1040` |
| Senior deduction and other deductions or phase-outs | `us-new-deductions-tips-overtime-senior-car-loan`; no eligibility, phase-out or resulting deduction is calculated here |
| IRA distribution/Roth qualification and Form 8606 | `us-ira-and-roth-conversions-8606`; the contribution coordination below does not establish account or distribution eligibility |
| Required minimum distributions and qualified charitable distributions | `us-secure-2-and-retirement-updates` |
| Nonresident alien benefits and treaty applications | Specific partner-accountant boundary below; `us-form-1040-nr-nonresident-return` |
| State tax on benefits | The state's income-tax Guide |

## Ask the client first

1. Independently established **filing category and residency for 2026**. For the zero-base test, establish the actual married-at-year-close/nonjoint and cohabitation facts required by section 86(c); do not determine underlying filing-status eligibility here or assume spouses lived together.
2. **All SSA-1099 and RRB-1099 statements**, including current corrected statements, box 3 benefits, box 4 repayments and box 5 net benefits. For a joint return combine both spouses' incomes and benefits, even if only one receives benefits.
3. All other income and applicable adjustments entering section 86 modified AGI. Use the actually includible component of a pension, IRA receipt or conversion, not an assumed taxable gross withdrawal.
4. **Tax-exempt interest** and the actual exclusions/adjustments in section 86(b)(2), including student loan interest and the specified savings-bond, adoption, foreign and possession provisions. Do not decide those separate entitlements here.
5. Any payment received in 2026 attributable to earlier years, the actual year-by-year information and earlier returns. The election can reduce included benefits; it does not guarantee a lower final tax.
6. Any traditional IRA contributions and actual employer-plan coverage. Obtain independently established eligible compensation/contribution amounts and, where needed, each spouse's amounts and **age at 31 December 2026**. The age input is used for the IRA cap below; no senior-deduction award is supplied.

Sources: [section 86(b)–(e)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm); [Pub. 915, pp. 3–7, 12 and 16](https://www.irs.gov/pub/irs-pdf/p915.pdf); [Pub. 590-A, Appendix B](https://www.irs.gov/publications/p590a).

## The method, step by step

### Rates, bands and thresholds

The category must already be established. Section 86(c)'s special zero-base gateway overrides the otherwise-applicable amounts.

| Item | Amount | Source |
| --- | --- | --- |
| Base, otherwise (including the independently established single, head-of-household, qualifying-surviving-spouse or separate/apart-all-year populations in Pub. 915) | USD 25,000 | [86(c)(1)(A)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm) |
| Base, joint return | USD 32,000 | [86(c)(1)(B)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm) |
| Base, married at year close within section 7703, not filing jointly and not living apart from the spouse throughout the year | zero | [86(c)(1)(C)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm) |
| Adjusted base, otherwise and excluding that zero-base population | USD 34,000 | [86(c)(2)(A)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm) |
| Adjusted base, joint return | USD 44,000 | [86(c)(2)(B)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm) |
| Adjusted base, the same statutory zero-base population | zero | [86(c)(2)(C)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm) |
| Benefits included in provisional income | one-half (50%) | [86(b)(1)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm) |
| First-tier inclusion | one-half (50%), subject to the formula | [86(a)(1)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm) |
| Second-tier excess inclusion and overall positive-benefit cap | 85% | [86(a)(2)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm) |

These are the statutory parameters used by the actual 2026 Pub. 915 worksheet. This is not a certification of rules for every earlier or later return.

### Step 1: modified AGI for section 86

Start with AGI determined **without section 86 and sections 85(c), 135, 137, 221, 911, 931 and 933**, as required by [86(b)(2)(A)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm). Add tax-exempt interest under 86(b)(2)(B). Call the result **M**. Do not add exempt interest again in Step 2. Establish the actual applicable adjustments and income components; this step does not grant an underlying exclusion or deduction.

For eligible traditional IRA contributions with own or spouse employer-plan coverage, complete the coordination branch next before finalising M. Pub. 915 requires the special Pub. 590-A worksheets in that situation; the ordinary worksheet is not a shortcut around them. For the listed savings-bond/adoption/foreign/possession exclusions, use Pub. 915 Worksheet 1 rather than assuming the Form 1040 worksheet suffices. [Pub. 915, Which worksheet to use](https://www.irs.gov/pub/irs-pdf/p915.pdf).

### Traditional IRA contribution and employer-plan coordination

Use this branch only where benefits, taxable compensation, an eligible traditional IRA contribution and actual own/spouse employer-plan coverage are independently established. It does not determine filing category, compensation eligibility, coverage or Roth eligibility. Follow **Appendix B Worksheet 1 → Worksheet 2 separately for each spouse → Worksheet 3**. The published Appendix B is headed 2025; use the actual 2026 update for amounts and the statutory reduction mechanism, not its printed 2025 percentages. [Pub. 590-A, Appendix B and What's New for 2026](https://www.irs.gov/publications/p590a); [219(b), (g)(2), (g)(3)(A), (g)(7)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVII-sec219.htm).

1. **Worksheet 1, tentative benefits for IRA modified AGI.** Its line 1 AGI excludes benefits, any IRA deduction, student loan interest deduction and the savings-bond exclusion. Follow its separate benefit, exclusion and exempt-interest lines to compute tentative included benefits **without an IRA deduction**. IRA modified AGI on line 19 is line 1 plus tentative benefits on line 17 plus the specified adoption/foreign add-backs on line 18. Do not substitute section 86 M or add all of its components directly to IRA modified AGI. Section 219(g)(3)(A) applies sections 86 and 469, but disregards the IRA deduction and its specified provisions.
2. **Worksheet 2, each spouse separately.** For 2026 the statutory cap **C** is USD 7,500, increased to USD 8,600 if age 50 is attained before the taxable year closes. Independently establish the relevant coverage/category inputs and select the 2026 lower and upper phase-out amounts:

| Actual parameter group | Lower L | Upper U | Width U − L |
| --- | --- | --- | --- |
| Covered joint-return / qualifying-surviving-spouse group shown in the IRS update | USD 129,000 | USD 149,000 | USD 20,000 |
| Covered single / head-of-household group | USD 81,000 | USD 91,000 | USD 10,000 |
| Separate-filer group with applicable own/spouse coverage, subject to the worksheet's actual cohabitation/category conditions | zero | USD 10,000 | USD 10,000 |
| Joint return: taxpayer not covered, but spouse covered | USD 242,000 | USD 252,000 | USD 10,000 |

For this branch the independently established separate/apart-all-year category follows Appendix B's single-category instruction. Do not infer this from missing facts. The uncovered-spouse width is USD 10,000, not the USD 20,000 joint width. [2026 parameters](https://www.irs.gov/publications/p590a); [219(g)(2), (7)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVII-sec219.htm).

3. If IRA modified AGI is no more than L, the phase-out cap is C. At or above U it is zero. Inside the interval, calculate **raw reduction = C × (IRA modified AGI − L) / (U − L)**. Round the **reduction down to a multiple of USD 10**; subtract it from C. Before complete phase-out the resulting dollar limit cannot be below USD 200. This is equivalent to rounding the remaining limit up when C is a multiple of USD 10; it is not permission to round another subtotal. At complete phase-out the USD 200 protection does not apply. [219(g)(2)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVII-sec219.htm); [Appendix B Worksheet 2](https://www.irs.gov/publications/p590a).
4. The deduction cannot exceed that phase-out cap, actual eligible contributions or the applicable compensation cap. Follow Worksheet 2 line 5's deductible self-employment-tax/pension adjustments and applicable lower-income-spouse contribution adjustments using independently established amounts. A contribution or compensation below USD 200 can limit the actual deduction below USD 200. Worksheet 2 line 7 also permits a smaller chosen deduction; retain the actual choice. Do not turn the cap into guaranteed entitlement. Its nondeductible remainder is a separate Form 8606 input, not a qualification or filing result determined here.
5. **Worksheet 3, final benefits.** Subtract the **sum of the separately computed actual IRA deductions** from its line 1 income. Then follow its half-benefit, exclusion and exempt-interest lines and section 86 formula to compute final included benefits. Worksheet 1's tentative amount is for the IRA calculation, not final benefits. Do not solve a simultaneous fixed point or subtract the deduction twice. [Appendix B Worksheets 1–3](https://www.irs.gov/publications/p590a).

### Step 2: provisional income

Use **B**, the aggregate qualifying net benefits after repayments, and **P = M + B / 2**. A negative amount on one statement offsets positive amounts on others, including the joint-return combination. If aggregate B is zero or negative, no benefits are taxable; do not apply a negative 85% cap. For positive B continue below. Do not reduce box 5 again for Medicare premiums. Respect section 86(d)(5)'s deemed receipt month for early-delivered checks and the separate election for earlier-year payments. [86(b), (d)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm); [Pub. 915, Worksheet A and Repayments More Than Gross Benefits](https://www.irs.gov/pub/irs-pdf/p915.pdf).

### Step 3: the taxable amount

For ordinary positive B after the preceding conditions, let base and adjusted base be the applicable statutory parameters.

1. If P is no more than base, taxable benefits are zero.
2. **First tier:** T1 = min(B / 2, max(P − base, 0) / 2). If P is no more than adjusted base, T1 is taxable.
3. **Second tier:** taxable benefits are the smaller of:
   - 85% × (P − adjusted base) + min(T1, (adjusted base − base) / 2), with that half-gap USD 4,500 or USD 6,000 for the ordinary nonzero groups; or
   - 85% × B.

Within this ordinary scope the combined expression is min(85% × max(P − adjusted base, 0) + min(T1, (adjusted base − base) / 2), 85% × B). The nonpositive-benefit, contribution-coordination and lump-sum rules remain separate steps, not exceptions silently solved by this expression. [86(a)–(c)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm); [2026 Pub. 915 Worksheet 1](https://www.irs.gov/pub/irs-pdf/p915.pdf).

### Step 4: where it goes and what it changes

- Form 1040 or 1040-SR line 6a receives **net benefits**, the aggregate box 5 amount, not gross box 3. Line 6b receives the taxable part; enter zero if none is taxable. Follow the actual 2026 line 6c election and line 6d separate/apart-all-year instructions where applicable. [Pub. 915, How To Report Your Benefits](https://www.irs.gov/pub/irs-pdf/p915.pdf).
- Included benefits enter AGI. The IRA coordination above supplies the actual deduction/benefits ordering. No senior-deduction, medical-expense, NIIT or other deduction/phase-out computation is supplied here; those require their own applicable analysis.
- In an **uncapped 85%-inclusion segment**, an extra USD 1 of included other income can add USD 0.85 of benefits: a USD 1.85 gross-income subtotal before other deductions. It is not a universal multiplier for an actual marginal tax rate. Test the formula and remaining cap, not an assumed USD 10,000-wide zone. [86(a), (b)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm).

## Boundary and exception table

| Situation | Treatment |
| --- | --- |
| Actual statutory zero-base population | After the net-benefit gate, taxable = min(85% × max(P, 0), 85% × B); no assumed cohabitation |
| Independently established separate/apart-all-year population | USD 25,000 / USD 34,000 parameters |
| Benefits repaid during 2026 | Net repayments against current benefits regardless of the benefit's original year; combine all statements before concluding B is nonpositive. Excess relating to previously taxed benefits has the specific claim-of-right boundary below |
| Lump-sum back payment for earlier years | Use the complete election procedure below; not a guaranteed reduction in final tax |
| Workers' compensation substituted for benefits | Include the amount equal to the reduction under the actual statutory 86(d)(3) gateway, not every workers' compensation payment |
| Supplemental Security Income (SSI) | Not included in this benefit base; Pub. 915 states SSI is not taxable |
| Medicare premiums withheld | Do not reduce net box 5 again; no medical-expense deduction entitlement is determined here |
| IRA receipt, conversion or capital gain | Only the actually includible component changes M; model that change through the formula, not an automatic tax-cost forecast |
| Qualified Roth alternative in Case 2 | Its legal qualification/exclusion outcome is not supplied. The retained alternative is expressly conditional arithmetic, not a tax-free withdrawal recommendation |
| Nonresident alien | The domestic tiers here are not the recipient's nonresident/treaty tax method. Check this point with one of our partner accountants. |

Sources: [86(d), (e)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm); [Pub. 915, Introduction, pp. 5–7, 12, 16 and 22](https://www.irs.gov/pub/irs-pdf/p915.pdf).

### Defaults when a fact is missing

| Missing fact | Action |
| --- | --- |
| Whether a separate filer lived with the spouse | Establish the actual facts; no threshold result until resolved, not an assumption of zero bases |
| Tax-exempt interest | Obtain the amount; do not assume zero |
| Benefit amount | Obtain all actual/current corrected statements; do not estimate from monthly net cash |
| Spouse's joint-return amounts | Obtain both spouses' income and benefit amounts, even if one has no benefits |
| Contribution/coverage/compensation inputs | Establish actual inputs before the covered-IRA branch; do not award eligibility from a label |

### Red flags to raise with the client

| Flag | Why it matters |
| --- | --- |
| An income change while benefits are not fully included | Recompute both tiers and the cap; the USD 1.85 subtotal applies only within its actual uncapped segment |
| Negative box 5 | Aggregate all forms before the ordinary no-tax conclusion; separate excess-repayment relief may need analysis |
| Earlier-year benefits in box 3 | Compare the actual lump-sum election with the ordinary method |
| Planned Roth conversion, IRA receipt or capital gain | Establish the includible amount first; this Guide does not award Roth qualification or a senior phase-out result |

## Worked cases

The following retain the original hypothetical categories, financial inputs and arithmetic. They do not determine underlying category, residency, account eligibility or unprovided adjustments. Apply them only within the independently established section 86 premises above.

**Case 1,single, in the 85% tier.** A single retiree has USD 30,000 of Social Security benefits (box 5), USD 40,000 of other AGI (pension and IRA) and USD 2,000 of tax-exempt municipal bond interest.

Provisional income: 40,000 + 2,000 + 15,000 = USD 57,000. That is over the USD 25,000 base, so T1 = the lesser of 15,000 or half of 32,000 (16,000) = USD 15,000. It is over the USD 34,000 adjusted base by USD 23,000: 85% of that is USD 19,550. Add the lesser of T1 or USD 4,500: USD 4,500. Total USD 24,050, below the cap of 85% x 30,000 = USD 25,500. Taxable benefits: **USD 24,050** on line 6b.

```oa-check
name: Taxable Social Security, single, 85% tier (2026)
inputs:
  benefits: 30000
  other_agi: 40000
  tax_exempt_interest: 2000
  base: 25000
  adjusted_base: 34000
steps:
  - provisional: other_agi + tax_exempt_interest + benefits / 2
  - tier1: min(benefits / 2, max(provisional - base, 0) / 2)
  - taxable: min(0.85 * max(provisional - adjusted_base, 0) + min(tier1, (adjusted_base - base) / 2), 0.85 * benefits)
expected:
  provisional: 57000.00
  tier1: 15000.00
  taxable: 24050.00
```

**Case 2, a decision: take an extra USD 10,000 from the traditional IRA or the Roth IRA?** A married couple filing jointly has USD 40,000 of benefits and USD 30,000 of other AGI. They need USD 10,000 more cash in 2026.

Without the extra withdrawal: provisional income 30,000 + 20,000 = USD 50,000, over the USD 44,000 adjusted base by USD 6,000. Taxable = 85% x 6,000 + the lesser of T1 (USD 9,000) or USD 6,000 = **USD 11,100**.

From the traditional IRA: provisional income becomes USD 60,000, USD 16,000 over the adjusted base. Taxable = 13,600 + 6,000 = **USD 19,600**, so USD 8,500 more of the benefits becomes taxable. The withdrawal plus additional included benefits adds USD 18,500 to the gross-income/AGI subtotal for USD 10,000 of cash, before separately applicable deductions. This is not a final taxable-income or tax-liability calculation.

Original alternative: a qualified Roth IRA distribution excluded from gross income. This Guide does **not** establish that legal qualification or exclusion for an actual withdrawal, and supplies no tax-free withdrawal or future-bracket recommendation. The unchanged alternative of provisional income remaining at USD 50,000 and taxable benefits USD 11,100 is conditional arithmetic only, usable for a filing only after the actual exclusion from modified AGI is independently established. No senior-deduction result is supplied.

The block's original `added_taxable_income` key records the USD 18,500 arithmetic subtotal described above; it is not a certified final taxable-income or tax-liability result. All original inputs and expected values remain unchanged.

```oa-check
name: Extra withdrawal decision, joint, traditional against Roth (2026)
inputs:
  benefits: 40000
  other_agi: 30000
  extra_traditional: 10000
  base: 32000
  adjusted_base: 44000
steps:
  - p_without: other_agi + benefits / 2
  - t1_without: min(benefits / 2, max(p_without - base, 0) / 2)
  - taxable_without: min(0.85 * max(p_without - adjusted_base, 0) + min(t1_without, (adjusted_base - base) / 2), 0.85 * benefits)
  - p_with: other_agi + extra_traditional + benefits / 2
  - t1_with: min(benefits / 2, max(p_with - base, 0) / 2)
  - taxable_with: min(0.85 * max(p_with - adjusted_base, 0) + min(t1_with, (adjusted_base - base) / 2), 0.85 * benefits)
  - extra_taxable_benefits: taxable_with - taxable_without
  - added_taxable_income: extra_traditional + extra_taxable_benefits
expected:
  taxable_without: 11100.00
  taxable_with: 19600.00
  extra_taxable_benefits: 8500.00
  added_taxable_income: 18500.00
```

## When to refuse or refer

| Code | Situation | Action |
| --- | --- | --- |
| R-SS-NRA | Independently established nonresident alien recipient (SSA-1042S) | No nonresident/treaty result here. Check this point with one of our partner accountants. |
| R-SS-1341 | Net repayment exceeds current benefits and relates to benefits taxed earlier | Keep the ordinary net-benefit calculation; a deduction/claim-of-right credit is not awarded here. Check this point with one of our partner accountants. |
| R-SS-LUMP | Lump-sum benefits attributable to earlier years | Complete the election method below, with the actual prior-year inputs; not a generic referral |
| R-SS-FOREIGN | Foreign social security, for example a UK State Pension | Do not assume it is always outside section 86: treaty treatment can differ. No actual treaty entitlement is determined here. Check this point with one of our partner accountants. |

**Lump-sum election.** First obtain the correctly coordinated ordinary current-year baseline and inputs: use Pub. 915 Worksheet 1 only where permitted, and the Appendix B IRA coordination where required by the earlier worksheet-selection gateway. Then apply the applicable election worksheets. For each earlier year attributable under section 86(e), refigure that year's benefits including the attributable payment and subtract its previously included benefits. Use Worksheet 2 for years after 1993 and Worksheet 3 for earlier years. Worksheet 4 combines those additional amounts with current-year benefits computed without the earlier-year payment. Elect only if its included-benefit amount is lower than the ordinary calculation. The income remains in the receipt-year return; do not amend the earlier return **for this election**. Follow the current return's line 6c election instructions, retain rather than attach the worksheets, and obtain IRS consent to revoke an election. Pre-1984 portions and lump-sum death benefits have the actual exclusions described in Pub. 915; do not invent attribution or prior taxable amounts. [86(e) and effective notes](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm); [Pub. 915 pp. 7, 12, 17–20](https://www.irs.gov/pub/irs-pdf/p915.pdf).

## Filing and payment

Report the actual 2026 net/taxable benefits on Form 1040 or 1040-SR lines 6a/6b, including zero on 6b when none is taxable. Voluntary federal withholding uses Form W-4V; without it, additional withholding from other income or estimated tax may need separate analysis. This Guide does not supply an actual return/extension/payment due date or estimated-tax result. Establish those requirements before filing or paying; see `us-quarterly-estimated-tax` for that separate method. [Pub. 915, pp. 5–6](https://www.irs.gov/pub/irs-pdf/p915.pdf).

## Completion checklist

- Actual beneficiary and all current/corrected statements identified; net box 5 amounts and joint-return incomes combined.
- Category, residency, cohabitation and contribution/coverage/compensation facts independently established; no missing-fact default.
- Section 86 add-backs included and exempt interest counted once.
- Where applicable, Worksheet 1 → separate Worksheet 2 for each spouse → Worksheet 3 completed with actual 2026 amounts and statutory rounding/caps.
- Nonpositive aggregate benefits give zero taxable benefits; positive benefits remain subject to the 85% cap.
- Back payments considered under the full year-by-year election procedure.
- No unproved Roth exclusion, senior/other-deduction, treaty, filing-date or actual tax-liability output treated as a filing result.

## Sources

| Source and actual selected scope | Official URL | Read on |
| --- | --- | --- |
| 26 U.S.C. 86, 2024 Code: full (a)–(f) and own relevant effective notes. Statutory calculation, populations, benefit/repayment/receipt and election conditions; used with actual 2026 IRS guidance, not a later-amendment-absence certificate | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partII-sec86.htm | 2026-12-04 |
| 26 U.S.C. 219, 2024 Code: (b)(1)/(5), (g)(2), (g)(3)(A), (g)(7). Cap/indexing, phase-out reduction/rounding/minimum, IRA modified AGI and uncovered-spouse width; underlying eligibility not determined here | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapB-partVII-sec219.htm | 2026-12-04 |
| IRS Pub. 915 for 2026 returns, printed 13 November 2026: selected ordinary benefit/reporting/repayment/election paragraphs and full Worksheets 1–4 | https://www.irs.gov/pub/irs-pdf/p915.pdf | 2026-12-04 |
| IRS Pub. 590-A (2025): complete blank Appendix B Worksheets 1–3 plus actual What's New for 2026 contribution/phase-out parameters. Use those updated amounts with the statutory mechanism, not the printed 2025 coefficients | https://www.irs.gov/publications/p590a | 2026-12-04 |

Not yet confirmed: client-specific eligibility and facts are not established by this Guide. It supplies no actual Roth qualification, treaty entitlement, senior/other-deduction award or separate filing/payment deadline.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-04. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-social-security-benefits-taxation` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-social-security-benefits-taxation. If neither is available, confirm every figure against the official source pages cited above before relying on it.
