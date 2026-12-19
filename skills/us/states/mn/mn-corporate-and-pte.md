---
name: mn-corporate-and-pte
description: "Minnesota M4/M3/M8, 2026 minimum fee, corporate AMT/NOL, unitary and foreign income corrections, PTE election/credits and separate estimate calendars."
jurisdiction: US-MN
tax_year: 2026
last_updated: 2026-12-19
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: corporate-tax
type: computation
category: state-tax
version: "0.3"
---

# Minnesota corporate franchise and pass-through entity tax, 2026

> **General reference only.** Source-cited draft, not approved by an accountant. For US Treasury Circular 230 §10.37 purposes this is general reference material; a qualified professional must check the facts, current law and forms before filing or taking a position.

## Who this applies to

Use this Guide for Minnesota corporations (M4), S corporations (M8), partnerships including LLCs taxed as partnerships (M3), and qualifying entities considering Schedule PTE. Amounts are in USD. See `us-form-1120-c-corp` for federal corporation tax. The [annual form references](https://www.revenue.state.mn.us/sites/default/files/2025-12/m4-series-25.pdf) apply to the **2025 return filed in 2026**. Confirm the final forms for any later return before transferring line numbers.

Check filing for a corporation transacting business or owning property in Minnesota wherever incorporated. A filer protected by P.L. 86-272 with no Minnesota filing requirement owes no minimum fee. Resolve the protection and separate rules for insurance, exempt organizations, cooperatives, investment vehicles and financial institutions first.

## Rates, bands and thresholds

| Item | 2026 rate / boundary | Official source |
| --- | --- | --- |
| C-corporation franchise tax | 9.8% of Minnesota taxable net income | [290.06 subd. 1](https://www.revisor.mn.gov/statutes/cite/290.06); [M4](https://www.revenue.state.mn.us/sites/default/files/2026-07/m4-inst-25.pdf) |
| Corporate AMT | 5.8%; compute AMTI/AMTT separately and credit regular tax as prescribed | [290.0921](https://www.revisor.mn.gov/statutes/cite/290.0921) |
| Corporate AMT exemption | 40,000 reduced 25% of AMTI over 150,000; zero at 310,000 (derived: 150,000 plus 40,000 / 25%); statutory exceptions apply | [290.0921 subd. 2](https://www.revisor.mn.gov/statutes/cite/290.0921) |
| Regular corporate NOL limit/carry | 70% of taxable net income, 15 succeeding taxable years; use carryforwards here | [290.095 subds. 2-3](https://www.revisor.mn.gov/statutes/cite/290.095) |
| PTE ordinary income rate | 9.85% for qualifying owners' state base; no owner standard deduction/exemption at entity level | [289A.08 subd. 7a](https://www.revisor.mn.gov/statutes/cite/289A.08); [PTE page](https://www.revenue.state.mn.us/pass-through-entity-pte-tax) |
| C-corporation estimate trigger | Estimated tax more than 500 | [289A.26](https://www.revisor.mn.gov/statutes/cite/289A.26); [M4](https://www.revenue.state.mn.us/sites/default/files/2026-07/m4-inst-25.pdf) |
| Ordinary corporate required annual estimate | Lesser 100% current or 100% eligible full prior-year tax; large-corporation restriction | [289A.26 subd. 7](https://www.revisor.mn.gov/statutes/cite/289A.26) |
| PTE estimate additional-charge annual test | Revenue’s ordinary entity comparison uses 90% of current original liability after applicable credits or 100% of eligible prior liability, whichever is less. Check exceptions below | [PTE page](https://www.revenue.state.mn.us/pass-through-entity-pte-tax) |
| R&D credit | 10% first 2 million excess Minnesota QRE over base, 4% excess above 2 million | [290.068 subd. 1](https://www.revisor.mn.gov/statutes/cite/290.068) |
| R&D refundable portion | Elect 25% of otherwise unused current-year credit for 2026-2027 under statutory conditions; remainder carries 15 years | [290.068 subds. 3-3 b](https://www.revisor.mn.gov/statutes/cite/290.068) |

**2026 minimum fee**, using Minnesota property+payroll+sales/receipts after fee-specific adjustments, not the income-apportionment denominator:

| Minnesota PP&S total | FeeUSD | Official source |
| --- | --- | --- |
| Less than 1,280,000 | 0 | [2026 indexing,290.0922](https://www.revenue.state.mn.us/sites/default/files/2025-12/inflation-adjusted-amounts-2026.pdf) |
| 1,280,000 to less than 2,560,000 | 260 | [2026 indexing](https://www.revenue.state.mn.us/sites/default/files/2025-12/inflation-adjusted-amounts-2026.pdf) |
| 2,560,000 to less than 12,830,000 | 770 | [2026 indexing](https://www.revenue.state.mn.us/sites/default/files/2025-12/inflation-adjusted-amounts-2026.pdf) |
| 12,830,000 to less than 25,640,000 | 2,560 | [2026 indexing](https://www.revenue.state.mn.us/sites/default/files/2025-12/inflation-adjusted-amounts-2026.pdf) |
| 25,640,000 to less than 51,280,000 | 5,140 | [2026 indexing](https://www.revenue.state.mn.us/sites/default/files/2025-12/inflation-adjusted-amounts-2026.pdf) |
| 51,280,000 or more | 12,830 | [2026 indexing](https://www.revenue.state.mn.us/sites/default/files/2025-12/inflation-adjusted-amounts-2026.pdf) |

### Minimum fee for tax year 2027

Use the [2027 indexed schedule](https://www.revenue.state.mn.us/sites/default/files/2026-12/inflation-adjusted-amounts-2027.pdf) for 2027 income years. A return filed in 2027 for 2026 still uses the 2026 table.

| Adjusted Minnesota total | Fee in USD | Official source |
| --- | --- | --- |
| Below 1,320,000 | 0 | [2027 indexing](https://www.revenue.state.mn.us/sites/default/files/2026-12/inflation-adjusted-amounts-2027.pdf) |
| 1,320,000 to below 2,650,000 | 270 | [2027 indexing](https://www.revenue.state.mn.us/sites/default/files/2026-12/inflation-adjusted-amounts-2027.pdf) |
| 2,650,000 to below 13,240,000 | 790 | [2027 indexing](https://www.revenue.state.mn.us/sites/default/files/2026-12/inflation-adjusted-amounts-2027.pdf) |
| 13,240,000 to below 26,470,000 | 2,650 | [2027 indexing](https://www.revenue.state.mn.us/sites/default/files/2026-12/inflation-adjusted-amounts-2027.pdf) |
| 26,470,000 to below 52,940,000 | 5,300 | [2027 indexing](https://www.revenue.state.mn.us/sites/default/files/2026-12/inflation-adjusted-amounts-2027.pdf) |
| 52,940,000 or more | 13,240 | [2027 indexing](https://www.revenue.state.mn.us/sites/default/files/2026-12/inflation-adjusted-amounts-2027.pdf) |

## The base

**M4 bridge.** Under the [2025 instructions](https://www.revenue.state.mn.us/sites/default/files/2026-07/m4-inst-25.pdf), take federal income before NOL and special deductions to M4I line 1a, ordinarily Form 1120 line 28. Reconcile group differences on Schedule REC. Add back federally deducted net income taxes, related minimum taxes and the Minnesota minimum fee. Check conformity by year.

Under [Revenue’s 2026 guidance](https://www.revenue.state.mn.us/2026_tax_law_change_faq), qualified production property bonus depreciation needs no addition. Other bonus depreciation requires an 80% addition with one-fifth recovered in each subsequent year until exhausted. For domestic research and experimental expensing a C corporation adds 80% of the current deduction and subtracts a quarter of that addition in each of the next four tax years. S corporations and partnerships follow federal treatment here. Minnesota decouples C corporations from the federal catch-up deduction for previously capitalized domestic expenditure. Confirm the separate state calculation. After conversion to an S corporation, remaining C corporation subtractions are unavailable.

**Combined reporting.** Test flow of value, common management and interdependence. For corporations, require more than 50% common voting ownership under [290.17](https://www.revisor.mn.gov/statutes/cite/290.17). Combine domestic unitary members, eliminate intercompany transactions and use each member’s Minnesota numerator over the shared group denominator. Generally exclude foreign corporations. Check disqualified captive insurers separately and include required foreign non-C entity amounts flowing into domestic federal taxable income. Check separate returns for excluded filers. Do not decide membership from a location list, an 80/20 label or a presumed worldwide election.

**Apportionment and fee.** Use ordinary business receipts after excluding interest, dividends, capital assets, intercompany sales and other excluded amounts. Include the group’s Minnesota sales even when an individual member lacks nexus. Generally use real property location, purchaser receipt for goods and receipt of services. For corporate, partnership and trust customers test the fixed place of business. If receipt is unknown or outside such a state, use the ordering office, then the billed office if ordering is unknown. Check special industry rules and any alternative method petition first.

On M4A line 9 divide eligible Minnesota sales by eligible everywhere sales to six decimal places. Multiply apportionable income by this factor and reconcile separately assigned and partnership income. For the fee, average opening and closing inventories and average tangible property at original cost. Capitalize actual rent at eight times and include total Minnesota payroll. Add omitted property and deduct included partnership amounts and air carrier receipts. Reduce owned property for a short year by the fraction (365 minus days in the year) divided by 365. Attach line 10 details. Determine the fee separately for each liable corporation.

Check the [exemption list](https://www.revenue.state.mn.us/minimum-fee), including RICs, REITs, REMICs, partnerships with more than 80% farming income, qualifying JOBZ partnerships or S corporations with all property and payroll in the zone and single-member LLCs reporting solely on the member’s M1.

**NOL and dividends.** Track losses by corporation and vintage. Attach Schedule NOL separately, apply the 70% limit and use carryovers earliest first within the next 15 tax years. Exclude section 290.21 deductions when determining a loss. Use the loss-year apportionment ratio. Federal section 172(b) carrybacks do not apply to the [regular Minnesota deduction](https://www.revisor.mn.gov/statutes/cite/290.095). Check acquisition limits before use. Apply the section 382 limitation before apportionment. On M4T line 8 apply the factor to Schedule DIV line 19. For eligible stock test 50% where ownership reaches 20% by both vote and value, or 40% below 20% by either measure. Check stock exclusions, business restrictions and special additional deductions under [290.21](https://www.revisor.mn.gov/statutes/cite/290.21) before calculating.

**Foreign income.** [Revenue](https://www.revenue.state.mn.us/foreign-income) distinguishes the GILTI subtraction for years beginning in 2018–2022 from dividend treatment for years beginning after 2022. Check the section 250 addition for FDII and GILTI, dividend deduction and exclusion from the sales factor. Obtain current NCTI, QBAI and Schedule DIV guidance before using post-reform amounts. Do not use the former blanket 80% subtraction.

**AMT.** Compute state AMTI and AMTT on a [separate-company or unitary basis](https://www.revisor.mn.gov/statutes/cite/290.0921) matching the return. Check exemptions, adjustments including depreciation, preferences and adjusted current earnings. Reduce by the allowed exemption and apportion or allocate. Apply the alternative NOL and dividends-received rules, generally limited together to 90% of alternative minimum taxable net income subject to statutory exceptions. Add only the positive excess of the 5.8% calculation over regular tax. On M4T apply any supported AMT and nonrefundable research credits before adding the minimum fee. Reconcile remaining credits and payments separately.

**Research credit.** Apply [290.068](https://www.revisor.mn.gov/statutes/cite/290.068) to excess eligible Minnesota research over the base using Minnesota receipts. Check qualifying payments separately. Allocate excess to eligible unitary members before testing refundability. For a corporate partner, cap the credit at the lesser of the amount under subdivision 3(b) and the tax attributable to income allocable or apportionable to its interest. For years beginning in 2025 the refund rate is 19.2%. For years beginning in 2026 and 2027 it is 25% of unused eligible current credit after reducing liability to zero. Elect irrevocably on a return filed by the original or extended due date. Carry unused nonrefunded excess to the earliest of the next 15 years, then forward in sequence. Use it only against liability remaining after that year’s research credit. For 2028 use the lesser of 25% and the rate the commissioner must determine by 15 December 2027.

### PTE election and owner reconciliation

The [Revenue election guidance](https://www.revenue.state.mn.us/pass-through-entity-pte-tax) covers years beginning after 31 December 2020 and before 1 January 2028, including 2027. For 2021–22 at least one owner had to face the federal SALT limit. Owners controlling more than half of the entity could elect, the election bound all owners and the base was Minnesota-source income. Check historical eligibility separately.

For 2023 through 2027 the federal SALT limit is no longer an eligibility condition. Test partnerships, S corporations including qualified subchapter S subsidiaries, and LLCs taxed as either with at least one qualifying owner. Exclude publicly traded partnerships. Test individuals, estates, S shareholder trusts and disregarded entities with one qualifying owner. For grantor trusts confirm disregarded treatment and individual US citizen ownership. Exclude nonqualifying owners.

Only qualifying owners controlling more than half of qualifying ownership may elect. Use capital account percentages unless the agreement specifies the calculation. The election binds all qualifying owners. File Schedule PTE by the extended entity deadline, including on an amendment within that window. Treat the election as binding under [289A.08](https://www.revisor.mn.gov/statutes/cite/289A.08). Revenue describes replacement before the original deadline. Resolve any proposed revocation with Revenue before that date.

For partnerships from 2023, include resident qualifying owners’ full shares and nonresidents’ Minnesota amounts. Add PTE-RP for resident partners from 2023. For S corporations use Minnesota amounts for both. Calculate each owner’s ordinary liability without nonbusiness or standard deductions or personal exemptions and sum the results. Use only credits and deductions allowed to that owner and use the same amounts on the owner return. Determine the owner’s basis in the entity and the treatment of distributions as if no election were made. For individuals restore deducted Minnesota income tax to the extent required by [290.0131](https://www.revisor.mn.gov/statutes/cite/290.0131). Claim the refundable amount actually paid on the owner’s behalf on M1REF or M2 in the applicable owner year. Confirm timing where entity and owner years differ.

A resident at any time who must file federally files M1 or M2. A full nonresident may elect satisfaction through the PTE only with qualifying PTE or composite sources. An installment-sale profit or income share prevents this shortcut. From years beginning after 2023, compute owner NIIT separately at 1% on Minnesota net investment income above 1 million. Pay on M1 or M2, including M1 with Schedule NIIT when the election otherwise satisfies filing.

## Deadlines and filing

M4 follows the federal filing deadline, except that cooperatives other than IRC section 521 organizations use day 15 of month nine after year-end under the 2025 instructions. The 2025 instructions allow an automatic seven-month filing extension or a longer IRS extension. Pay on the original date. Use the designated group filer. If estimates paid in the twelve months ending 30 June reach 10,000, make future estimates electronically in [all subsequent calendar years](https://www.revisor.mn.gov/statutes/cite/289A.26). Also pay electronically if another Minnesota business tax requires electronic payment.

Use [289A.26](https://www.revisor.mn.gov/statutes/cite/289A.26) for corporate estimates over $500. The 2025 M4 instructions excuse first-year estimates for a corporation first subject to Minnesota tax. Subdivision 4 expressly removes the first-year underpayment charge. Confirm the applicable year’s instructions before skipping payments. Ordinarily pay 25% of the annual target on day 15 of months 3, 6, 9 and 12. Prior liability qualifies only on a filed 12-month return showing liability. At least 1 million taxable net income for the corporation or predecessor in any of the preceding three tax years generally requires current-year tax. Recover any first-installment prior-year reduction in the second installment. Check annualized or seasonal alternatives separately.

**Short tax years.** Under [289A.26 subd. 3](https://www.revisor.mn.gov/statutes/cite/289A.26) and [289A.25 subd. 14](https://www.revisor.mn.gov/statutes/cite/289A.25), corporations, S corporations and partnerships have no installments for periods under four months. For four to eleven months, pay only if liability can reasonably be expected to exceed $500 before the first day of the last month. Use equal installments on day 15 of months three, six, nine and the final month as applicable.

Calendar [M3](https://www.revenue.state.mn.us/partnership-due-dates) and [M8](https://www.revenue.state.mn.us/s-corporation-due-dates) filings and payments are ordinarily due 15 March 2027 for 2026. Fiscal filers generally use day 15 of month three after year-end. Check M8 against the federal deadline and review extensions separately. For a weekend or legal holiday, postmark or transmit by the next business day.

For a full calendar year make four equal [PTE estimates](https://www.revenue.state.mn.us/pass-through-entity-pte-tax) through e-Services on 15 April, 15 June, 15 September and 15 January of the next year. Shift months for fiscal years. For 2026 only, the first installment counts as timely if paid by the second deadline. The fourth falls on 15 January 2027 for calendar 2026. Payment does not itself elect PTE. Individual estimates cannot transfer to the business. Entity estimates paid under the composite rules satisfy the owner’s estimate obligation on covered income. Check remaining owner estimates separately.

**Additional charge.** Test each payment date. Revenue’s ordinary entity comparison uses the lower of 90% of current original liability after applicable credits and 100% of total prior Minnesota liability. Under [289A.25](https://www.revisor.mn.gov/statutes/cite/289A.25) the prior return must cover 12 months and show liability. Check Form EST before relying on prior tax, especially for the 110% rule where prior adjusted gross income exceeds $150,000 or for annualized income. Resolve applicability to the specific taxpayer before using those alternatives. No addition applies below $500 after allowable credits. Under subdivision 6(b), no addition applies if the entity was never subject to chapter 290 in a prior year and no composite income tax election applies under §289A.08, subdivision 7. Before using this exception for a first-year PTE filer, apply [§289A.08, subdivision 7a(h)](https://www.revisor.mn.gov/statutes/cite/289A.08). To the extent consistent with subdivision 7a, chapter 289A treats the PTE return as a composite return and the filer as a partnership filing one. Refer any uncertainty before ruling out a charge.

**Fourth installment.** For a calendar year, filing the return and paying the full amount shown as payable by 31 January of the following year removes the fourth-installment charge only. For calendar 2026 that date is a Sunday in 2027. Act beforehand unless an adjustment is confirmed. Fiscal filers must substitute the corresponding month under [§289A.25, subdivisions 9 and 11](https://www.revisor.mn.gov/statutes/cite/289A.25).

Keep payment confirmations. Use M4X within 180 days of IRS notice or filing a federal amendment when the Minnesota return is affected. Attach the IRS report or amended federal return. For [PTE conformity changes](https://www.revenue.state.mn.us/2026_tax_law_change_faq) amend on M3X or M8X and update affected owner and nonconformity schedules. Leave PTE credits on KS and KPI unchanged. Amend Schedule PTE only if owners elected to satisfy their filing obligation through the entity. Follow Revenue’s specified line limits and leave PTE-RP unchanged. If owners already claimed the credit, the entity cannot claim the refund. Individual owners use M1X.

## Penalties and interest

For the 2025 M4 cycle, paying under 90% by the regular date triggers 6% on unpaid tax. Pay at least 90% then and the balance by the extended date to avoid it. Filing after extension with tax due adds 5% of unpaid tax. Filing after the regular date without paying the balance at filing adds another 5% of unpaid tax. Missing required electronic payment adds 5% of the affected payment. Apply 7% annual interest for 2026 on unpaid tax plus penalty from the regular deadline until paid, using actual days divided by 365, even where timely payment of 90% avoids the late payment penalty. Confirm the business rate for days in 2027. For 2025 M4 line 1 less credits on lines 4 through 6 over $500, use M15C to calculate the estimate charge or show an exception.

## Cross-border points

Resolve protected activities, group scope, receipt locations, foreign classification, state credits and residency before computing. For a Wisconsin owner test Minnesota business income separately from any wage reciprocity. Refer disputed nexus, financial, mining, insurance, transport and acquisition cases.

## Worked examples

**A: Acme Manufacturing, Inc.** Assume 5 million income,100% factor and 43 million Minnesota PP&S. Assume no NOL/credits and no AMT preferences: regular tax 490,000 exceeds the illustrative 290,000 alternative computation;2026 fee is 5,140 because 43 million is below 51.28 million. Total 495,140, not the old 500,460. Four equal current-year corporate estimate installments are 123,785 if no exception. A real AMTI/AMTT calculation is still required. At unchanged 43 million adjusted property, payroll and sales the fee alone becomes 5,300 for 2027.

```oa-check
name: Minnesota Acme corrected 2026 fee
inputs:
  income: 5000000
  pps: 43000000
steps:
  - regular: income * 0.098
  - illustrative_alternative: income * 0.058
  - fee: 5140
  - total: max(regular, illustrative_alternative) + fee
  - quarter: total / 4
expected:
  regular: 490000
  illustrative_alternative: 290000
  total: 495140
  quarter: 123785
```

**B: TechParent/TechOps/TechIP decision.** Use the 50 million illustrative modified income,30 million Minnesota receipts/200 million eligible everywhere receipts and 80 million PP&S assigned to one liable member with no other member fee solely as **already-supported combined-group inputs**. Their arithmetic produces 735,000 regular tax plus 12,830 fee=747,830. The old legal premise forcing TechIP Cayman into the group is rejected. If a supported alternate eligible group instead has 40 million modified income, the same assumed 15% factor and the same fee, arithmetic is 600,830. Neither scenario determines actual foreign membership or promises a 100,000-300,000 saving; actual inputs must be rebuilt first.

```oa-check
name: Minnesota group-input decision after rejecting tax-haven premise
inputs:
  supported_income_a: 50000000
  supported_income_b: 40000000
  mn_sales: 30000000
  all_sales: 200000000
  fee: 12830
steps:
  - factor: mn_sales / all_sales
  - tax_a: supported_income_a * factor * 0.098 + fee
  - tax_b: supported_income_b * factor * 0.098 + fee
  - difference: tax_a - tax_b
expected:
  factor: 0.15
  tax_a: 747830
  tax_b: 600830
  difference: 147000
```

**C: Northstar ConsultingLLP, Anna and Ben.** Retain 1 million supported pre-state-tax base, all Minnesota source,60% resident Anna/40% nonresident Ben. Subject to qualifying-owner election and no additional modifications, ordinary PTE tax 98,500 allocates 59,100/39,400. If federal rules allow an entity deduction of 98,500, remaining distributive income 901,500 allocates 540,900/360,600; state additions restore 600,000/400,000 before owner deductions. An assumed independently computed Anna liability 58,000 gives a 1,100 refund when 59,100 credit was paid. No federal 37%/SALT-limit saving is assumed. Four equal full-liability PTE installments are 24,625, with the 2026 first-quarter timing relief above.

```oa-check
name: Minnesota Northstar paid PTE reconciliation
inputs:
  base: 1000000
  anna_share: 0.6
  assumed_anna_tax: 58000
steps:
  - pte: base * 0.0985
  - anna_credit: pte * anna_share
  - ben_credit: pte - anna_credit
  - federal_after_assumed_deduction: base - pte
  - anna_k1: federal_after_assumed_deduction * anna_share
  - anna_restored: anna_k1 + anna_credit
  - anna_refund: anna_credit - assumed_anna_tax
  - quarter: pte / 4
expected:
  pte: 98500
  anna_credit: 59100
  ben_credit: 39400
  anna_k1: 540900
  anna_restored: 600000
  anna_refund: 1100
  quarter: 24625
```

## Ask the client first

1. Tax/entity classification, tax year, Minnesota nexus, protected activities and all related/foreign entities?
2. Federal returns, group reconciliation, actual state modifications, NOL vintages/acquisitions, interest/depreciation/research records?
3. Minnesota/everywhere receipts, market/use locations, member property/payroll/rents and special-industry facts?
4. Owners' classifications/residency and percentages, election authority/date, income sourcing, other Minnesota income and actual PTE payments/credits?
5. Current/prior tax, large-corporation test, dated installments/extensions, certified credits, AMT schedules and notices?

## Sources

| Source and scope | URL | Read on |
| --- | --- | --- |
| Read for 2025 M4 instructions, annual computation, fee, estimates, penalties and filing | https://www.revenue.state.mn.us/sites/default/files/2026-07/m4-inst-25.pdf | 2026-12-19 |
| Read for 2026 corporate fee thresholds | https://www.revenue.state.mn.us/sites/default/files/2025-12/inflation-adjusted-amounts-2026.pdf | 2026-12-19 |
| Read for 290.17 unitary reporting and foreign entities | https://www.revisor.mn.gov/statutes/cite/290.17 | 2026-12-19 |
| Read for 290.095 NOL limitations | https://www.revisor.mn.gov/statutes/cite/290.095 | 2026-12-19 |
| Read for 290.0921 AMT, exemption and preferences | https://www.revisor.mn.gov/statutes/cite/290.0921 | 2026-12-19 |
| Read for 290.21 dividend deduction tests | https://www.revisor.mn.gov/statutes/cite/290.21 | 2026-12-19 |
| Read for 290.068 Minnesota research credit, refund election and carryover | https://www.revisor.mn.gov/statutes/cite/290.068 | 2026-12-19 |
| Read for 289A.08 qualifying owners and income allocation | https://www.revisor.mn.gov/statutes/cite/289A.08 | 2026-12-19 |
| Read for 289A.26 corporate installments | https://www.revisor.mn.gov/statutes/cite/289A.26 | 2026-12-19 |
| Read for 289A.25 installment dates | https://www.revisor.mn.gov/statutes/cite/289A.25 | 2026-12-19 |
| Read for Revenue PTE election, duration, owner credit, estimates and NIIT | https://www.revenue.state.mn.us/pass-through-entity-pte-tax | 2026-12-19 |
| Read for Foreign income classification and federal adjustments | https://www.revenue.state.mn.us/foreign-income | 2026-12-19 |
| Read for 2026 law changes, research expenses, depreciation and amendments | https://www.revenue.state.mn.us/2026_tax_law_change_faq | 2026-12-19 |
| Read for Fee exceptions and 2026 ranges | https://www.revenue.state.mn.us/minimum-fee | 2026-12-19 |
| Read for 2027 indexed corporate amounts | https://www.revenue.state.mn.us/sites/default/files/2026-12/inflation-adjusted-amounts-2027.pdf | 2026-12-19 |
| Read for 2025 Form M4 series, factor, fee and credit sequence | https://www.revenue.state.mn.us/sites/default/files/2025-12/m4-series-25.pdf | 2026-12-19 |
| Read for M3 filing calendar | https://www.revenue.state.mn.us/partnership-due-dates | 2026-12-19 |
| Read for M8 filing calendar | https://www.revenue.state.mn.us/s-corporation-due-dates | 2026-12-19 |
| Read for 290.06 corporate rate | https://www.revisor.mn.gov/statutes/cite/290.06 | 2026-12-19 |
| Read for 290.0131 individual tax additions | https://www.revisor.mn.gov/statutes/cite/290.0131 | 2026-12-19 |

Not yet confirmed: final 2026 M4, M3, M8, PTE, PTE-RP, DIV, AMTI, AMTT, M4NC and RD line mappings, the calculation for previously capitalized research costs, NCTI, QBAI, specialist computations, detailed owner limits and the 2027 business interest rate. Obtain current instructions before filing.
