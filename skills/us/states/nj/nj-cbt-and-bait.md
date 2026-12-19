---
name: nj-cbt-and-bait
description: New Jersey Corporation Business Tax (CBT) and the elective Pass-Through Business Alternative Income Tax (BAIT, also called PTE) for tax year 2026. Covers nexus (more than 100,000 dollars of receipts or 200 transactions), mandatory unitary combined reporting, entire net income and the dividend exclusion, single sales factor allocation, PNOL and NOL with the 80% limit and temporary $1 million cap, the 6.5%, 7.5% and 9% rates on the whole base, the minimum tax tables, the 2.5% Corporate Transit Fee above 10 million dollars (periods beginning 2024 to 2028), CBT-150 estimates and extensions, and the BAIT election, brackets (5.675%, 6.52%, 10.9%), estimates and the owner's refundable credit. Trigger on "New Jersey corporate tax", "NJ CBT", "CBT-100", "CBT-100U", "CBT-100S", "Corporate Transit Fee", "NJ BAIT", "NJ PTE", "PTE-100", "New Jersey pass-through entity tax".
version: "1.1"
jurisdiction: US-NJ
tax_year: 2026
last_updated: 2026-12-19
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: corporate-tax
type: computation
---

# New Jersey Corporation Business Tax (CBT) and Pass-Through Business Alternative Income Tax (BAIT), tax year 2026

> **Source-cited draft.** Have a qualified tax professional review the facts and return before filing.

**For periods ending July 31, 2026 through July 30, 2030**, an ordinary separate filer’s annual loss deduction is capped at $1 million after the usual loss calculation. Apply this additional test to the 2027 period too. See [2026 CBT-100 instructions, Form 500 Section C](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) and case 4.

## Scope and who this is for

General C corporations, ordinary combined groups, partnerships and New Jersey S corporations assessing BAIT. Use [CBT-100 for 2026](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) for periods ending July 31, 2026 through June 30, 2027. The [CBT-100U](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100uins.pdf) and [PTE-100](https://www.nj.gov/treasury/taxation/pdf/current/pte-bait/pte100instr.pdf) copies reviewed are 2025 editions. They illustrate continuing mechanics, subject to the current Division notices and later changes below. Refer annual CBT-100S rates and minimums, specialized entities, group loss calculations, credits and federal planning. Individual returns belong to `nj-income-tax`.

## Ask the client first

- What is the entity for federal tax purposes (C corporation, S corporation, partnership, disregarded entity)? If a federal S corporation, does it file as a **New Jersey S corporation** (Form CBT-100S) or as a New Jersey C corporation?
- What does it have or do in New Jersey: office, employees, property, inventory (including in a marketplace warehouse), and New Jersey receipts? How many separate transactions are delivered to New Jersey customers?
- Does it sell only tangible goods, and is soliciting orders its only New Jersey activity? What does its website or app do after the sale?
- Is it more than 50% commonly owned with other corporations, and are they in a unitary business? Which filing method is the group using (water's-edge, world-wide or affiliated group), and when was it elected? ([CBT-100U instructions (2025)](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100uins.pdf))
- What is the allocated taxable net income (after allocation and NOLs)? Is it near $50,000, $100,000 or $10 million? ([CBT-100 instructions (2026)](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf))
- New Jersey gross receipts, and the **total payroll of the whole affiliated or controlled group** (is it $5,000,000 or more)? ([CBT-100 instructions (2026)](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf))
- Loss history: PNOLs from periods ending before 31 July 2019, post-allocation NOLs, and which of those arose in periods beginning after 31 July 2023?
- Last year's total CBT liability and the prior year's gross receipts (for estimated tax).
- For a pass-through entity: who the owners are (resident or nonresident individuals, estates, trusts, corporations, partnerships, tax-exempt owners), each owner's share of distributive proceeds, whether it files NJ-1065 or CBT-100S, whether BAIT has been elected for the year, and whether it files a composite return (NJ-1080-C).
- For owners: do they also pay another state's pass-through entity tax, and do they have other income that BAIT will not cover?

## The method, step by step

### Rates, bands and thresholds

| Full-year item | Rate or amount | Authority |
| --- | --- | --- |
| General CBT base through $50,000 | 6.5% of whole base | [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) |
| Over $50,000 through $100,000 | 7.5% of whole base | [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) |
| Over $100,000 | 9% of whole base | [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) |
| Separate NJ receipts under $100,000 | $500 minimum | [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) |
| $100,000 through below $250,000 | $750 minimum | [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) |
| $250,000 through below $500,000 | $1,000 minimum | [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) |
| $500,000 through below $1 million | $1,500 minimum | [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) |
| At least $1 million | $2,000 minimum | [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) |
| Combined taxable member | $2,000 each | [CBT-100U](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100uins.pdf) |
| Corporate Transit Fee, taxable net income above $10 million | 2.5% of whole taxable net income | [Division notice](https://www.nj.gov/treasury/taxation/cbt/corporatetransitfee.shtml) |
| BAIT through $250,000 | 5.675% | [BAIT](https://www.nj.gov/treasury/taxation/baitpte/index.shtml) |
| BAIT over $250,000 through $1 million | 6.52% less $2,112.50 | [BAIT](https://www.nj.gov/treasury/taxation/baitpte/index.shtml) and [worksheet](https://www.nj.gov/treasury/taxation/pdf/current/pte-bait/pte100instr.pdf) |
| BAIT over $1 million | 10.9% less $45,912.50 | [BAIT](https://www.nj.gov/treasury/taxation/baitpte/index.shtml) and [worksheet](https://www.nj.gov/treasury/taxation/pdf/current/pte-bait/pte100instr.pdf) |

### Nexus and reporting group

For periods ending from July 31, 2023, check incorporation, authority to operate, business activity, property, capital, office, inventory and other contacts. Economic nexus separately requires **over $100,000** of New Jersey receipts or **at least 200** separate delivered transactions in the year. For services use location of benefit. Exactly $100,000 and 150 transactions fail both economic tests. Check other links before concluding no filing. [TB-108](https://www.nj.gov/treasury/taxation/pdf/pubs/tb/tb108.pdf) and [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf).

For interstate tangible goods examine solicitation and ancillary activity, out-of-state approval and shipment or delivery from outside the state. P.L. 86-272 excludes services and intangibles from protection. Even protected registered or otherwise connected corporations file and pay the minimum. Refer web activity and group protection separately. [Nexus](https://www.nj.gov/treasury/taxation/pdf/pubs/tb/tb108.pdf) and [historical group policy](https://www.nj.gov/treasury/taxation/cbt/combinedgroupsrevision.shtml).

Combined reporting is mandatory for eligible unitary groups for years ending from July 31, 2019. Check more than 50% direct or indirect common voting control including attribution, at least one taxable company and specific membership exclusions. The managerial member acts for the group. Include disregarded attributes with the owner. [TB-86](https://www.nj.gov/treasury/taxation/pdf/pubs/tb/tb86r.pdf), [CBT-100U](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100uins.pdf), [TB-109](https://www.nj.gov/treasury/taxation/pdf/pubs/tb/tb109.pdf).

Water’s edge is the default. Choose worldwide or affiliated on the timely original return. A 2023 election normally binds through 2028, the election year plus five. A reasonable-cause request to the Director can seek prospective revocation only. For periods ending from July 31, 2023 use Finnigan allocation, including all combined members’ qualifying unitary receipts in the numerator regardless of individual nexus. [TB-109](https://www.nj.gov/treasury/taxation/pdf/pubs/tb/tb109.pdf).

### Entire net income and allocation

1. Attach the federal corporate return and related schedules. Reconcile Schedule A Part I line 28 to Part II. Review federal exclusions, treaty exceptions, previously taxed earnings and exempt interest. Complete additions before deducting the Schedule R exclusion. Multiply entire net income by Schedule J allocation for line 19. [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf).
2. For tax years beginning after December 31, 2025 read GILTI as NCTI and FDII as FDDEI. NJ treatment continues. For periods ending from July 31, 2023 treat NCTI as dividend income, include gross FDDEI and disallow federal §250 deductions. [Renaming notice](https://www.nj.gov/treasury/taxation/cbt/obbba-gilti-fdii-renaming.shtml) and [TB-110](https://www.nj.gov/treasury/taxation/pdf/pubs/tb/tb110.pdf).
3. Before allocation, test qualifying subsidiary dividends in income for the 100% exclusion at both 80% voting power and 80% of other shares, excluding limited nonvoting preferred shares as specified. For qualifying holdings above 50% but below 80% use 50% of dividends. Check voting and other classes separately. At exactly 50% stop because [Schedule R](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) uses inclusive language and [TB-110](https://www.nj.gov/treasury/taxation/pdf/pubs/tb/tb110.pdf) uses a strict threshold. Below 50% no exclusion. Reduce the exclusion by 5% of all relevant dividends and deemed dividends. Exclude already eliminated intercompany dividends from both calculations.
4. Use operational New Jersey receipts divided by corresponding everywhere receipts to six decimals, 100% for NJ-only receipts. Separate nonoperating and nonunitary partnership items. Check shipping or transfer of possession, including common-carrier pickups for out-of-state delivery. Use customer benefit for services, location for rented property and place of use for royalties. Capital assets generally use net gain, with gross treatment for real estate or securities trading businesses as specified. Remove excluded dividends from both sides. [Schedule J](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf).

### Losses and tax

1. Convert unused unexpired pre-July 31, 2019 year-end losses (PNOL) using the Schedule J factor for the last period ending before that date. Multiply each carryover by that factor. Apply converted amounts first. Qualifying excluded debt discharge reduces PNOL first then newer balances after allocation. [Worksheet 500-P](https://www.nj.gov/treasury/taxation/pdf/current/cbt/500-p.pdf) and [Form 500](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf).
2. Losses for periods ending from July 31, 2019 are post-allocation. Track their ordinary 20-period life. For periods ending from July 31, 2023, separate post-allocation amounts generated before the August 1, 2023 start-date boundary. Apply those older balances first, then limit newer losses to 80% of remaining positive income. Cap the deduction at available income. [Section B](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf).
3. Combine both deductions in Section C. Apply the temporary **$1 million** limit above, enacted by P.L. 2026, c.21. Track amounts disallowed by this rule for six additional privilege periods. Public utilities and eligible purchased losses under the Emerging Technology and Biotechnology Financial Assistance Program are exceptions. Refer those and combined loss pools before use. Subtract the permitted amount from line 19. [Section C and Schedule A](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf).
4. Compare the rate tax with the minimum before eligible credits. A separate member of an affiliated or controlled group with total group payroll at least $5 million uses a $2,000 minimum. Attach payroll by member and federal Form 851. No minimum proration. Refer short-period base and payroll tests. For combined tax compare the group rate amount with the total minima for taxable members only. [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) and [CBT-100U](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100uins.pdf).
5. For periods **beginning January 1, 2024 through December 31, 2028**, add the fee after credits. No credit offsets it. Test group taxable net income including utility and S members. Separate qualifying public utilities and New Jersey S corporations are exempt. [Transit fee notice](https://www.nj.gov/treasury/taxation/cbt/corporatetransitfee.shtml).

### BAIT election, owners and federal treatment

Register and elect electronically each year. Eligible partnerships, New Jersey S corporations and qualifying LLCs taxed that way need a member who is an individual, estate or trust subject to NJ gross income tax. Sole proprietors and single-member LLCs cannot elect. Elect before filing or paying estimates and no later than the original deadline. Revoke electronically by that deadline and use the revocation and refund process. [Division](https://www.nj.gov/treasury/taxation/baitpte/index.shtml) and [FAQ](https://www.nj.gov/treasury/taxation/baitpte/baitpte-faq.shtml).

For partnerships include all income of resident individual, estate and trust members. For other partners and all S shareholders use NJ source amounts. Include exempt members. An overall loss gives no BAIT but still requires the elected return. Apply the marginal schedule above using one multiplication and subtraction. The offsets make the tax continuous and match the 2025 worksheet. Allocate to positive shares proportionately, reversing negative shares out of the denominator. Issue PTE-K-1 to every member. [BAIT](https://www.nj.gov/treasury/taxation/baitpte/index.shtml), [FAQ](https://www.nj.gov/treasury/taxation/baitpte/baitpte-faq.shtml), [PTE-100](https://www.nj.gov/treasury/taxation/pdf/current/pte-bait/pte100instr.pdf).

- Reconcile paid shares to NJ-1040, NJ-1040NR, NJ-1041 or CBT as applicable. Since 2022 C members have refundable credit subject to the minimum. S members may reach the minimum tax itself. Preserve 2020–21 minimums and up-to-20-year carryovers without retroactive refunds. Check tiered choices, including partnership fee and nonresident liabilities, separately. Only eligible BAIT reported on PTE-K-1 counts toward upper-tier BAIT. [Credits](https://www.nj.gov/treasury/taxation/baitpte/baitpte-faq.shtml) and [Division](https://www.nj.gov/treasury/taxation/baitpte/index.shtml).
- Nonresident remittance remains a separate test even with an entity loss. From 2022 a partner expecting full refund from the BAIT credit can qualify for remittance relief. Check filing thresholds or eligible composite participation. Composite payments do not fund BAIT. [FAQ](https://www.nj.gov/treasury/taxation/baitpte/baitpte-faq.shtml) and [Division](https://www.nj.gov/treasury/taxation/baitpte/index.shtml).
- For another jurisdiction’s substantially similar tax require partnership or NJ S payment, income sourced there and also taxed by NJ in the same year. Use the individual-level ceiling and Schedule NJ-COJ limit. [FAQ](https://www.nj.gov/treasury/taxation/baitpte/baitpte-faq.shtml) and [resident instructions](https://www.nj.gov/treasury/taxation/pdf/current/1040i.pdf).
- [IRS Notice 2020-75](https://www.irs.gov/pub/irs-drop/n-20-75.pdf) describes qualifying state or local entity income taxes paid by a partnership or S corporation, including elective taxes. Its payment-year deduction flows through nonseparately, outside the individual SALT limit. The notice covers payments from November 9, 2020 with a conditional earlier rule. Confirm federal applicability before election planning.

## Boundary and exception table

- At $10 million exactly no fee arises. At $10,000,001 apply 2.5% to all taxable net income. If $14 million becomes $8 million after adjustments the fee would be zero, but do not assume $6 million of ordinary 2026 losses can be used. [Fee](https://www.nj.gov/treasury/taxation/cbt/corporatetransitfee.shtml), [loss limit](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf).
- A CBT extension funded to 85% fails the 90% condition. A BAIT filing extension never moves the election date. [CBT](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf), [BAIT](https://www.nj.gov/treasury/taxation/baitpte/baitpte-faq.shtml).

## Worked cases

Hypothetical full years. Use eligible credits only. Amounts show arithmetic before return rounding. The combined and partnership examples assume continuing mechanics from the editions specified above. Verify the actual filing-year forms before submission.

### Case 1 · Small separate filer, 2026 [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) and [CBT-150](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt150ins.pdf)

- Facts: calendar 2026, all receipts in New Jersey, tax base $80,000, New Jersey gross receipts $1,200,000, not in an affiliated or controlled group. Its 2025 total liability was $5,000. Assume prior gross receipts below $50 million.
- Rate: $80,000 is more than $50,000 and not more than $100,000, so 7.5% × $80,000 = **$6,000**.
- Minimum tax: receipts of $1,000,000 or more give $2,000. The tax is the greater: **$6,000**. No fee (far below $10 million).
- Estimated tax for 2026: the 2025 liability of $5,000 is more than $1,500, so four 25% installments were due 15 April, 15 June, 15 September and 15 December 2026. The prior-year benchmark gives $1,250 each, meeting the general prior-year amount test if paid on time. A full current-year estimate would be $1,500 each.
- Return: 15 May 2027 falls on a Saturday, so it is due Monday 17 May 2027.

```oa-check
name: NJ CBT 2026, small separate filer, rate tax against minimum tax
inputs:
  tax_base: 80000
  minimum_tax: 2000
  prior_year_liability: 5000
steps:
  - rate_tax: tax_base * 0.075
  - cbt: max(rate_tax, minimum_tax)
  - installment: prior_year_liability * 0.25
expected:
  rate_tax: 6000.00
  cbt: 6000.00
  installment: 1250.00
```

### Case 2 · Whole-base threshold [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf)

- Tax base $100,000: 7.5% × $100,000 = $7,500.
- Tax base $100,001: 9% × $100,001 = $9,000.09. One more dollar of income adds $1,500.09 of tax. Check year-end accruals near the line.

### Case 3 · Combined group [CBT-100U](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100uins.pdf) and [fee notice](https://www.nj.gov/treasury/taxation/cbt/corporatetransitfee.shtml)

- Facts: water's-edge group, three members with New Jersey nexus. Group taxable net income (after allocation and NOLs) $12,000,000. A $100,000 tax credit is available.
- CBT: 9% × $12,000,000 = $1,080,000. Minimum tax: 3 × $2,000 = $6,000, which is lower. CBT after the credit: $1,080,000 − $100,000 = $980,000.
- Fee: $12,000,000 is over $10 million, so 2.5% × $12,000,000 = **$300,000**, on the whole amount. The credit cannot be used against it.
- Total: $980,000 + $300,000 = **$1,280,000**.
- At exactly $10,000,000 of taxable net income there would be no fee. Do not assume a $2 million group loss deduction is available in 2026.

```oa-check
name: NJ combined group 2026, CBT plus Corporate Transit Fee
inputs:
  taxable_net_income: 12000000
  members_with_nexus: 3
  credits: 100000
steps:
  - rate_tax: taxable_net_income * 0.09
  - minimum: members_with_nexus * 2000
  - cbt_after_credits: max(rate_tax, minimum) - credits
  - transit_fee: taxable_net_income * 0.025
  - total: cbt_after_credits + transit_fee
expected:
  cbt_after_credits: 980000.00
  transit_fee: 300000.00
  total: 1280000.00
```

### Case 4 · 2026 loss ceiling [Form 500 instructions](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf) and [conversion](https://www.nj.gov/treasury/taxation/pdf/current/cbt/500-p.pdf)

- Facts: separate filer with ordinary unexpired losses, no utility or purchased-loss exception and no other limitation. Allocated entire net income before NOLs (line 19) $5,000,000. Converted PNOL $1,000,000 (a pre-2019 carryover of $4,000,000 × a 2018 allocation factor of 25%). Post-allocation NOL of $6,000,000 from a period beginning after 31 July 2023.
- PNOL first: $5,000,000 − $1,000,000 = $4,000,000.
- Provisional newer loss deduction at 80% × $4,000,000 = $3,200,000.
- Form 500 Section C compares $1,000,000 + $3,200,000 with the **$1,000,000 ceiling**. The converted loss alone fills it. Taxable income is $5,000,000 − $1,000,000 = **$4,000,000**. At 9% the income-based tax is **$360,000** before credits. The $6,000,000 newer pool remains unused. Track the $3,200,000 displaced by the temporary cap separately for the extended period.

### Case 5 · Mixed partnership [BAIT](https://www.nj.gov/treasury/taxation/baitpte/index.shtml) and [estimates](https://www.nj.gov/treasury/taxation/pdf/current/pte-bait/pte150instr.pdf)

- Facts: calendar 2026 partnership, elected BAIT before its first 2026 estimated payment (15 April 2026), and in any case no later than 15 March 2027. Partner A, a New Jersey resident individual: share of all income $700,000. Partner B, a New York resident individual: New Jersey source share $400,000. Partner C, a C corporation: New Jersey source share $100,000.
- Base: $700,000 + $400,000 + $100,000 = $1,200,000.
- Tax: over $1,000,000, so 10.9% × $1,200,000 − $45,912.50 = $130,800 − $45,912.50 = **$84,887.50**.
- Shares: A 7/12 = $49,517.71; B 1/3 = $28,295.83; C 1/12 = $7,073.96.
- Assuming payment and matching PTE-K-1s, A claims $49,517.71 as a refundable credit on the NJ-1040. B files an NJ-1040NR (or joins a composite return if eligible) and claims $28,295.83; the partnership need not remit nonresident tax for B if B reasonably expects a full refund of it. C claims $7,073.96 against CBT, but not below its minimum tax.
- Estimated BAIT: 25% of $84,887.50 = $21,221.88 (rounded) on 15 April, 15 June and 15 September 2026 and 15 January 2027. The exact installment is $21,221.875. Four displayed payments total $84,887.52, so reconcile the two-cent difference to actual payments. Return PTE-100 due 15 March 2027.

```oa-check
name: NJ BAIT 2026, partnership with mixed owners
inputs:
  share_a: 700000
  share_b: 400000
  share_c: 100000
steps:
  - base: share_a + share_b + share_c
  - bait: base * 0.109 - 45912.50
  - credit_a: round(bait * share_a / base, 2)
  - credit_b: round(bait * share_b / base, 2)
  - credit_c: round(bait * share_c / base, 2)
  - quarterly: round(bait * 0.25, 2)
expected:
  bait: 84887.50
  credit_a: 49517.71
  credit_b: 28295.83
  credit_c: 7073.96
  quarterly: 21221.88
```

### Case 6 · New York credit [FAQ](https://www.nj.gov/treasury/taxation/baitpte/baitpte-faq.shtml) and [NJ-COJ](https://www.nj.gov/treasury/taxation/pdf/current/1040i.pdf)

- A New Jersey resident's New York partnership elects the New York pass-through entity tax (Tax Law §862), which appears on the Division’s October 2023 list of taxes substantially similar to BAIT.
- After confirming continued similarity and payment, the resident claims the Schedule NJ-COJ credit for their share of that tax on New York-derived income that New Jersey also taxes, capped at what would have been allowed had the income been taxed to them, with the usual NJ-COJ limit. Keep the partnership's statement of their share of the income and the tax.

### Case 7 · Election date [2025 PTE-100](https://www.nj.gov/treasury/taxation/pdf/current/pte-bait/pte100instr.pdf) and [current rules](https://www.nj.gov/treasury/taxation/baitpte/baitpte-faq.shtml)

- In September 2026 a calendar-year S corporation asks to elect BAIT for 2025. It is too late: the 2025 election had to be made electronically before the original due date of the 2025 PTE-100 (16 March 2026). It cannot be made retroactively or with an extension.
- Assuming eligible ownership, it can still elect for 2026 (by 15 March 2027), and must elect before making any 2026 estimated payment. It must be a New Jersey S corporation (files CBT-100S), and the base is New Jersey source income only.

## When to refuse or refer

- Banking or financial business corporations, insurers, public utilities, REITs, RICs, investment companies, casino licensees (TB-117) and cannabis licensees.
- Group composition (unitary status, foreign members, captives, members joining or leaving; TB-95(R), TB-102(R)), and choosing or revoking a world-wide or affiliated group election.
- Rebuilding a PNOL pool or disputing a 500-P conversion; ownership changes and section 382; debt cancellation adjustments.
- P.L. 86-272 positions resting on website or app activity; nexus questionnaires and voluntary disclosure.
- Multi-tier NCTI and dividend exclusion computations.
- BAIT for tiered structures, part-year residents, hedge fund status or consolidated PTE returns (N.J.S.A. 54A:12-3(c)), and whether to elect when many owners are tax-exempt or corporate.
- The Corporate Transit Fee for any period beginning after 31 December 2028, until the law is confirmed.

## Filing and payment

- File and pay CBT electronically by the 15th of the month after the original federal corporate deadline month, moving weekends or legal holidays to the next business day. Timely electronic CBT-200-T with at least 90% paid gives six months to file. Pay on time including applicable professional fees and installments. [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf).
- Late filing generally costs 5% per month or portion up to 25% of underpayment. After the 30-day delinquency notice threshold check the total-liability basis. An additional $100 monthly and 5% late payment charge may apply. Check prevailing prime plus three percentage points, monthly or partial months and annual compounding. [CBT-100](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf).
- For 2026 ordinary separate estimates, prior liability over $1,500 triggers four 25% payments on the 15th of months four, six, nine and twelve. At least $50 million prior receipts instead means 25%, 50%, 25% in months four, six and twelve. Check both 90% current and 100% prior tests and installment timing. For 2027 the 2026 CBT-100 directs installments above $1,500 of 2026 liability and allows a 50% payment with that return instead at or below $1,500, credited to 2027. [CBT-150](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt150ins.pdf) and [2026 return](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf).
- BAIT estimates above $400 expected liability use electronic PTE-150 at 25% each. Calendar 2026 dates are in case 5. Keep NJ-1040-ES separate. First-election-year relief can allow full March 15 payment with even member credit. For later years refer the [PTE-150](https://www.nj.gov/treasury/taxation/pdf/current/pte-bait/pte150instr.pdf) underpayment test, which connects 80% current and 100% prior with “or”. Do not promise protection based on one benchmark. [FAQ](https://www.nj.gov/treasury/taxation/baitpte/baitpte-faq.shtml).
- PTE-100 and payment are due by the 15th of the third month after year end. Electronic PTE-200-T by the original deadline with at least 80% paid gives six months for filing only. Carry an overpayment forward only with a following-year election. [BAIT](https://www.nj.gov/treasury/taxation/baitpte/index.shtml) and [FAQ](https://www.nj.gov/treasury/taxation/baitpte/baitpte-faq.shtml).

### Earlier returns

Use the [2021 four-band worksheet](https://www.nj.gov/treasury/taxation/pdf/other_forms/pte/2021/pte100instr.pdf) for 2021, including 9.12% over $1 million through $5 million and 10.9% above. Preserve separate early-year owner credit rules. Calendar 2025 PTE-100 was due March 16, 2026. Keep the 2025 CBT filing and extension calendar separate from the [2026 form period](https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf). [2025 PTE instructions](https://www.nj.gov/treasury/taxation/pdf/current/pte-bait/pte100instr.pdf).

## Completion checklist

Confirm nexus, group and filing-year forms, ENI, sourcing and loss vintages, temporary cap and extension balances, rate and minimum, fee, election receipt, K-1 totals, estimated payments and filing confirmations.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Read for 2026 CBT including Form 500 and 2027 installments | https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100ins.pdf | 2026-12-19 |
| Read for 2025 combined mechanics | https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt100uins.pdf | 2026-12-19 |
| Read for 2026 estimated CBT | https://www.nj.gov/treasury/taxation/pdf/current/cbt/cbt150ins.pdf | 2026-12-19 |
| Read for loss conversion | https://www.nj.gov/treasury/taxation/pdf/current/cbt/500-p.pdf | 2026-12-19 |
| Read for nexus | https://www.nj.gov/treasury/taxation/pdf/pubs/tb/tb108.pdf | 2026-12-19 |
| Read for dividend and clawback | https://www.nj.gov/treasury/taxation/pdf/pubs/tb/tb110.pdf | 2026-12-19 |
| Read for group election and allocation | https://www.nj.gov/treasury/taxation/pdf/pubs/tb/tb109.pdf | 2026-12-19 |
| Read for membership | https://www.nj.gov/treasury/taxation/pdf/pubs/tb/tb86r.pdf | 2026-12-19 |
| Read for fee period and exemptions | https://www.nj.gov/treasury/taxation/cbt/corporatetransitfee.shtml | 2026-12-19 |
| Read for historical group policy | https://www.nj.gov/treasury/taxation/cbt/combinedgroupsrevision.shtml | 2026-12-19 |
| Read for 2026 federal labels | https://www.nj.gov/treasury/taxation/cbt/obbba-gilti-fdii-renaming.shtml | 2026-12-19 |
| Read for 2025 election and member worksheets | https://www.nj.gov/treasury/taxation/pdf/current/pte-bait/pte100instr.pdf | 2026-12-19 |
| Read for 2021 tax table | https://www.nj.gov/treasury/taxation/pdf/other_forms/pte/2021/pte100instr.pdf | 2026-12-19 |
| Read for 2026 estimated BAIT | https://www.nj.gov/treasury/taxation/pdf/current/pte-bait/pte150instr.pdf | 2026-12-19 |
| Read for current BAIT bands and credit | https://www.nj.gov/treasury/taxation/baitpte/index.shtml | 2026-12-19 |
| Read for owner exceptions and dates | https://www.nj.gov/treasury/taxation/baitpte/baitpte-faq.shtml | 2026-12-19 |
| Read for 2026 resident credit | https://www.nj.gov/treasury/taxation/pdf/current/1040i.pdf | 2026-12-19 |
| Read for entity income tax payment treatment | https://www.irs.gov/pub/irs-drop/n-20-75.pdf | 2026-12-19 |

Not yet confirmed: annual 2026 CBT-100U, CBT-100S and PTE-100 filing details, combined and purchased losses, earlier CBT filing dates, exact 50% dividend qualification, interest safe harbor and prevailing prime rate, and fee continuation after 2028. Refer before relying on these.
