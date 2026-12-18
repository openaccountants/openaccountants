---
name: ca-fed-t2125
description: "Use this skill whenever asked about Canadian self-employment business income reported on Form T2125 (Statement of Business or Professional Activities). Trigger on phrases like \"T2125\", \"business income Canada\", \"self-employed expenses\", \"CCA\", \"capital cost allowance\", \"home office Canada\", \"motor vehicle expenses CRA\", \"business-use-of-home\", \"sole proprietor Canada\", \"net business income\", \"business number BN\", \"fiscal year end\", \"GST ITC\", or any question about computing, classifying, or reporting business income and expenses for a Canadian sole proprietor. Covers T2125 identification, income, expense and net-income reporting, allowable expenses, CCA classes and rates, AccII, business-use-of-home, motor vehicle expenses, GST/HST interaction, and net income computation. ALWAYS read this skill before touching any T2125 work."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ca-fed-t2125"
  jurisdiction: "CA"
  tax_year: "2025"
  last_updated: "2026-11-30"
  reviewed_by: "Nathan Wiebe"
---

# CA Fed T2125

## Canada Self-Employment (T2125) -- Sole Proprietor Guide v2.1

## Scope

**Tax year 2025**, using the 2025 T2125 and Schedule 8; the ordinary return/payment dates are in 2026. This is a sole-proprietor working-paper method, not a 2026 return or a completed filing. The separately dated 2026 vehicle announcement below does not replace a 2025 acquisition limit. Retain source records and get the professional review required by the disclaimer.

Prepare a separate T2125 for each business or profession. Select the actual business or professional branch; do not infer it from a bank merchant description. General business income is profit under ITA 9, normally using accrual accounting, so bank deposits/withdrawals alone do not establish earned income and incurred expenses. Farmers, fishers and self-employed commission agents have their own cash-method conditions. [2025 T2125](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2125/t2125-25e.pdf), [CRA accounting methods](https://www.canada.ca/en/revenue-agency/services/tax/businesses/small-businesses-self-employed-income/business-income-tax-reporting/accounting-your-earnings.html).

## Ask the client first

Read the existing client record and documents before asking for missing facts. Confirm the business/profession, residence/province, fiscal period/accounting method, actual GST/HST registration dates/method, revenue adjustments, expense purpose/receipts, inventory/subcontract scope, assets/acquisition/available-for-use dates/prior pools, home use, vehicle records, employment/QPP/CPP elections and other jobs. A missing fact is unresolved, not evidence of non-registration, personal use, zero income or a valid tax deduction.

## The method, step by step

1. Establish the taxpayer, 2025 period, business/professional route and accounting method. Load the declared income-tax workflow and applicable T1 content; the router supplies no tax rates or national eligibility.
2. Reconcile invoices, receivables and other earned income to bank settlements. Use the actual Part 3A or 3B sales/fee and GST/HST adjustments; apply the Quick Method inside that selected branch when it actually applies.
3. Take adjusted sales/fees to 8000, then reserves/other income to 8299. For an applicable goods business, complete Part 3D and carry 8519 into Part 4; otherwise use 8299. Never deduct cost of goods sold twice.
4. Classify only reasonable, substantiated business expenses. Separate recoverable tax, personal use, capital costs, meals restrictions and CCA; bank wording is a clue, not legal entitlement.
5. Reconcile CCA separately, then Part 4 total 9368/9369 and applicable Part 5 adjustments. Deduct eligible home-workspace costs separately at 9945, with the income cap, to reach 9946.
6. Route net business/professional/commission income to 13500/13700/13900. Compute actual CPP in Schedule 8 and its separate T1 deduction/credit/payable lines; do not deduct CPP again in T2125. Review every unresolved outcome before filing.

## Rates and thresholds

Historical attribution record, preserved verbatim; it is not a renewed approval of these corrections or an active instruction to edit a retired facts table:

```text
Reviewed against the cited tax authorities by Nathan Wiebe on 2026-06-21. Items flagged for further clarification are tracked separately and excluded here. This block is generated from verified `skill_facts` — edit the facts, not the prose.
```

### T2125 (Business)

- **GST/HST registration threshold:** ordinary CAD 30,000 worldwide taxable-supply test for the person and associates, before expenses, with capital-property sales/financial-services/goodwill exclusions and separate single-quarter/four-quarter timing. Actual registration and small-supplier status must be established; annual revenue alone does not supply the date.
- **CCA:** discretionary from zero to the actual class maximum, after acquisition/use, pool, disposition and regime restrictions. Unclaimed qualifying UCC remains in the pool; a cost above CAD 500 is not a universal capital/current test.
- **Home workspace:** principal place of business OR exclusive business use plus regular/continuous client/customer/patient meetings; no creation/increase of that business loss.
- **Meals:** ordinary allowable part is 50% of the lesser of actual/reasonable amount, subject to statutory exceptions; not a universal ceiling for every meal.
- **Motor vehicle:** substantiate actual business/total kilometres and costs;9281 excludes CCA.
- **Fiscal period:** generally calendar-year reporting; an eligible, valid 249.1(4) election/T1139 can change the route, with its conditions. Actual alternative-method reconciliation requires review.
- **Form mapping:**8910 rent;9180 property taxes;9220 utilities;8860 professional fees;8710 interest/bank charges;8810 office expenses;8811 stationery/supplies;8523 allowable meals;8871 management/administration;8760 business taxes/licences/memberships;9200 travel. Subcontracts in the applicable business COGS branch are 8360, not 8340 direct wages.

## Section 1 -- Quick Reference

| Guide field | Scope or provenance |
|---|---|
| Country | Canada -- Federal |
| Tax | Federal business income and applicable self-employed CPP; provincial tax is separate |
| Currency | CAD working-paper examples; reconcile actual foreign-currency records rather than infer conversion |
| Tax year | 2025 calendar-year route; valid non-calendar alternative requires actual election/reconciliation |
| Primary legislation | Income Tax Act, R.S.C.1985,c.1(5th Supp.) |
| Supporting legislation | Income Tax Regulations; Excise Tax Act; CRA T4002 |
| Tax authority | Canada Revenue Agency |
| Filing route | T2125 with T1; actual My Account/NETFILE/EFILE eligibility, software and acceptance are not demonstrated here |
| Filing deadline | Ordinary qualifying self-employed 2025 return 15 June 2026; balance 30 April 2026; [CRA dates](https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/important-dates-individuals.html) |
| Form | T2125 -- Statement of Business or Professional Activities |
| Contributor | Open Accountants Community |
| Validated by | Verified by Nathan Wiebe on 2026-06-21 |
| Skill version | 2.1 |

The Validated by row is the preserved historical attribution, not a new sign-off.

### Federal Tax Brackets (2025) [T1]

Apply to taxable income, not gross sales or business profit; credits and provincial tax are separate. The annual first rate is 14.5%, not 15% or the later ongoing 14%.

| Taxable income CAD | 2025 marginal rate | Official source |
|---|---|---|
| Up to 57,375 | 14.5% | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf |
| Above 57,375 through 114,750 | 20.5% | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf |
| Above 114,750 through 177,882 | 26% | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf |
| Above 177,882 through 253,414 | 29% | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf |
| Above 253,414 | 33% | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf |

The earlier nationwide combined-rate approximation is not a usable calculation: establish province, income, credits and applicable additional taxes with the T1/provincial Guides.

### Basic Personal Amount (2025) [T1]

For the ordinary full-year resident, use net income at 23600: maximum 16,129 at or below 177,882; minimum 14,538 at or above 253,414; between them,16,129−1,591×(net income−177,882)/75,532. These are amount bases, not tax refunds. [2025 return](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf), [worksheet](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-d1/5000-d1-25e.pdf). Nonstandard residence/credit entitlement requires the applicable T1 route.

### CPP Self-Employed Contributions (2025) [T1]

This shortcut requires twelve contributory months, age 18–64 throughout, pensionable self-employment only, residence outside Quebec on 31 December 2025, no employment income/contributions or Quebec earnings/QPP, disability, election or proration adjustment. Otherwise use actual Schedule 8 parts/RC381 and professional review.

| Item | 2025 value | Official source |
|---|---|---|
| Base CPP rate | 9.9%; maximum 6,712.20 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-s8/5000-s8-25e.pdf |
| First additional CPP rate | 2%; maximum 1,356 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-s8/5000-s8-25e.pdf |
| Combined first tier, computed | 11.9% (2×5.95%); maximum 8,068.20, computed as 6,712.20+1,356 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-s8/5000-s8-25e.pdf |
| CPP2 | 8% (2×4%), maximum 792 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-s8/5000-s8-25e.pdf |
| First/second earnings ceilings; exemption | 71,300 /81,200;3,500 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-s8/5000-s8-25e.pdf |

Let B=max(0,min(pensionable earnings,71,300)−3,500) and A=max(0,min(earnings,81,200)−71,300). Payable is B×9.9%+B×2%+A×8%. Line 22200 deducts **half the base plus all first and second additional contributions**, not half the total. The remaining half-base amount goes to 31000 and actual CPP payable to 42100; no double T2125 expense.

### Key T2125 Thresholds [T1]

The GST threshold, CCA discretion and home conditions above govern. No CCA enhancement is labelled CEBA. Use the actual AIIP/RIIP rules in Section 5.4; a bank label does not establish an instant write-off.

### Conservative Defaults [T1]

Unknown purpose, category, business percentage, capital class, GST status or kilometre split means hold the affected output and request the missing evidence from the existing record/client. Do not invent non-registration, zero entitlement or a personal expense. A zero pending-claim placeholder must be clearly distinct from a legal finding that a deduction is forbidden.

## Section 2 -- Required Inputs and Refusal Catalogue

### Required Inputs

Minimum intake: full-period bank statements, activity and industry code. These alone are not enough to finish the return. Reconcile invoices, receipts, accruals, actual GST/HST accounts/returns and method, prior T2125/CCA pools, asset additions/disposals/use dates, home measurements/use, vehicle costs/logs, employment slips and Notice of Assessment. Do not invent a missing document or fact.

For a paper return, use the appropriate six-digit NAICS code; electronic filing uses the codes supplied by the tax-preparation software. A sole proprietor does not automatically need a BN merely for the first T2125: an unincorporated business needs it when registering for CRA program accounts; add accounts to its existing BN. The historical universal fifteen-day/first-T2125 rule is not used. Preserve the actual BN/program-account identity, not a guessed registration from a bank label. [CRA industry codes](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4002/t4002-4.html), [BN](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/business-registration/business-number-program-account/need-bn.html).

### Refusal Catalogue

- **R-CA-1 -- Corporations:** the corporate/T2 route is outside this individual working paper; do not reuse sole-proprietor rates or call the result a corporate return.
- **R-CA-2 -- Partnerships:** partner allocations, T5013 and Parts 5/6/8 require their own review. The form does not justify the old claim that a partnership simply files a partnership-level T2125.
- **R-CA-3 -- Non-residents:** non-/part-year residence, LLC/equivalent entity classification and cross-border business results require the applicable content and facts.
- **R-CA-4 -- SR&ED:** specialist claim and interaction with expense/asset bases require review.
- **R-CA-5 -- Farming/fishing:** preserve T2042/T2121 routes; their accounting, instalment and other special rules are outside this ordinary T2125 calculation.

These individual outcomes are NON-USABLE here. Check this point with one of our partner accountants.

## Section 3 -- Transaction Pattern Library

Merchant strings are candidate reconciliation clues. Every entry below remains subject to the actual income nature, purpose, reasonable/current versus capital treatment, business portion, substantiation and GST/HST method. No vendor name proves deductibility. [ITA 18](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-18.html), [ITA 67](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-67.html), [CRA Part 4 expenses](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/report-business-income-expenses/completing-form-t2125/expenses-section-form-t2125.html).

### 3.1 Income Patterns (Credits on Bank Statement)

| Original pattern | Required treatment/review |
|---|---|
| CLIENT DEPOSIT, CLIENT PAYMENT, client name | Reconcile earned sales/fees and receivables; a receipt may be an advance or another item. Use selected 3A/3B then 8000/8299. |
| STRIPE PAYOUT, STRIPE TRANSFER; PAYPAL TRANSFER, PAYPAL PAYOUT; ETRANSFER, INTERAC | Reconcile gross underlying transactions, processor fees, taxes, returns and settlement timing; net cash is not automatically gross revenue. |
| GST/HST REFUND, CRA GST REFUND | Reconcile actual ITCs, rebates and previous expense/asset treatment. No automatic taxable-income or tax-free-refund conclusion from the label. |
| INTEREST, SAVINGS INTEREST; DIVIDEND | Review income nature and actual slips; possible T1 interest 12100/dividend 12000/12010 routes are not universal bank-label rules. |
| EMPLOYMENT INCOME, SALARY | Reconcile actual T4/employment nature and T1 route; no business-income inference from direct deposit alone. |
| CRA REFUND, TAX REFUND; RENTAL INCOME | Establish actual tax/refund or rental/business nature; T776 and other T1 routes require their own facts. |
| OWN TRANSFER, SAVINGS TRANSFER | Remove only a proved internal transfer; reconcile both accounts rather than assume a receipt is untaxed. |

The unresolved refund/investment/rental/transfer classifications are NON-USABLE until established. Check this point with one of our partner accountants.

### 3.2 Expense Patterns (Debits on Bank Statement)

Use the actual 2025 form labels after the legal tests, not an unconditional “fully deductible” merchant rule.

| Original pattern/category | Candidate field or route, conditional on actual nature |
|---|---|
| RENT, OFFICE RENT, COMMERCIAL LEASE |8910 for qualifying current business rent; home portion goes through Part 7. |
| PROPERTY TAX, business premises |9180; home amount belongs in Part 7. |
| HYDRO, ELECTRICITY, GAS, ENBRIDGE, HYDRO ONE; BELL, ROGERS, TELUS, SHAW; INTERNET, WIFI |9220 qualifying utilities/telephone business portion; home-use apportionment cannot be inferred from the payee. |
| INSURANCE, BUSINESS INSURANCE, LIABILITY |8690 for qualifying business insurance; separate home/vehicle categories and excluded products. |
| ACCOUNTING, BOOKKEEPER, CPA; LAWYER, LEGAL FEE |8860 for qualifying current professional fees; capital/personal litigation costs need actual classification. |
| OFFICE SUPPLIES, STAPLES, GRAND & TOY |8811 stationery/supplies, distinct from 8810 office expenses; asset purchases may be capital. |
| BANK FEE, MONTHLY FEE, NSF; STRIPE FEE, PAYPAL FEE, SQUARE FEE; business-loan INTEREST |8710 candidate; substantiate purpose and any specific financing restrictions. |
| ADVERTISING, GOOGLE ADS, META ADS, FACEBOOK |8521 for qualifying advertising; vendor name is insufficient. |
| MEALS, client entertainment/business travel |8523 allowable part only; ordinary 50% rule, eligible long-haul/other statutory exceptions separately tested. |
| SOFTWARE, SUBSCRIPTION, SAAS |Actual current operating category if eligible; capital/perpetual/system software follows its proper CCA classification. |
| TRAINING, COURSE, CONFERENCE |9270 only for otherwise eligible unlisted current costs; do not assume every course/convention is deductible. |
| GAS, FUEL, PETRO-CANADA, SHELL, ESSO; CAR INSURANCE; CAR REPAIR, SERVICE, OIL CHANGE |ChartA and 9281 business operating portion; CCA separately 9936. |
| PARKING, supplementary business insurance |ChartA separately attributable business items, not another general percentage of an already apportioned amount. |
| CRA INCOME TAX, TAX INSTALMENT |Not a T2125 business deduction under 18(1)(t); CPP likewise follows Schedule 8/T1, not this expense total. |
| CRA GST PAYMENT, GST REMITTANCE |Reconcile the separate tax account and actual method; not another deduction of tax already removed from revenue/cost. |
| PERSONAL, GROCERY, AMAZON personal |Personal/living part excluded; no business-purpose inference from a general merchant. |
| COMPUTER, LAPTOP, EQUIPMENT |Current/capital analysis and actual class; **no universal CAD 500 capital threshold**. |
| MEMBERSHIP, DUES, PROFESSIONAL BODY |8760 candidate for eligible memberships, not 8871 management. Dining/recreational/sporting-club dues are prohibited by 18(1)(l)(ii). |
| SUBCONTRACTOR, CONTRACTOR PAYMENT |8360 when included in the applicable business goods/COGS branch, not 8340 direct wages. For service costs outside COGS, use the actual applicable Part 4 category;9270 is the residual for eligible expenses not already included elsewhere. Never deduct twice. Check actual information-return type. |

CRA’s Part 3D guide limits that discussion to goods bought/made for sale and 8360 to outside help related to those goods. This qualification controls over a blanket “every subcontract is 8360” shortcut; it is not proof that every service invoice belongs on one other fixed line. [CRA Part 3D](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4002/t4002-4.html), [other expenses 9270](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/report-business-income-expenses/completing-form-t2125/other-business-expenses.html).

### 3.3 SaaS Subscriptions

Original examples retained: GOOGLE WORKSPACE, MICROSOFT365, ADOBE; SLACK, ZOOM, NOTION, FIGMA, GITHUB; AWS, HEROKU, DIGITAL OCEAN; QUICKBOOKS, XERO, FRESHBOOKS, WAVE. Establish the actual service, period and business purpose. Recurring current services follow the current-expense tests; the brand does not prescribe 8810/8860, prove full business use or convert a capital/perpetual licence into a subscription. Specific unresolved classification is NON-USABLE. Check this point with one of our partner accountants.

### 3.4 Internal Transfers and Exclusions

OWN TRANSFER/SAVINGS/TFSA/RRSP, personal MORTGAGE/RENT, ATM/CASH WITHDRAWAL and DONATION/CHARITY are retained review destinations. Trace the transaction, capital/principal versus expense and any actual home or gift-credit conditions. An ATM withdrawal is not itself proof of an expense; a charitable/payee label is not an automatic T1 credit or business deduction. Hold unestablished outcomes with the partner referral above.

## Worked cases

### Section 4 -- Worked Examples

All original amounts and 2025 context remain. Conditional arithmetic is separate from an actual filed result, particularly where GST registration, home eligibility or asset dates are missing.

### Example 1 -- Standard Sole Proprietor (Web Developer)

Original inputs: revenue CAD 95,000; stated not GST registered because under CAD 30,000 last year, now over. Annual revenue does **not** establish registration dates, taxable supplies or GST-adjusted income. That actual GST outcome is NON-USABLE pending supply timing and method. Check this point with one of our partner accountants.

Original expenses: software 2,400; accounting 1,500; subcontractor 8,000; travel 3,000; meals 1,200, ordinary allowable part 600; home 1,200sqft/office 150sqft. Mortgage interest 8,000+property tax 4,000+utilities 3,600+insurance 1,800=17,400; area fraction 12.5%; conditional home amount 2,175. Apply the actual workspace tests/use and income cap. Subcontract field placement depends on actual COGS/service classification above; it does not change this isolated eligible-cost sum.

If these are the correct adjusted revenue/otherwise eligible costs and the home amount qualifies: expenses 17,675; profit 77,325. This is not a final GST-adjusted filing result. Under the full-year self-employment-only CPP conditions in Section 1: base 6,712.20; first additional 1,356; CPP2(77,325−71,300)×8%=482; total **8,550.20**, with line 22200 deduction **5,194.10**. Old 8,068.20/4,034.10 outputs omitted CPP2/used the wrong split; they are superseded outputs, not changed inputs.

```oa-check
name: T2125 original 2025 web developer conditional profit and CPP
inputs:
  revenue: 95000
  software: 2400
  accounting: 1500
  subcontract: 8000
  travel: 3000
  meal_receipts: 1200
  home_costs: 17400
  business_area: 150
  total_area: 1200
steps:
  - home: home_costs * business_area / total_area
  - expenses: software + accounting + subcontract + travel + meal_receipts * 0.5 + home
  - profit: revenue - expenses
  - base: (min(profit, 71300) - 3500) * 0.099
  - first_additional: (min(profit, 71300) - 3500) * 0.02
  - second_additional: max(0, min(profit, 81200) - 71300) * 0.08
  - cpp: base + first_additional + second_additional
  - deduction: base / 2 + first_additional + second_additional
expected:
  home: 2175
  expenses: 17675
  profit: 77325
  cpp: 8550.20
  deduction: 5194.10
```

### Example 2 -- Vehicle (Km-Based Apportionment)

Original inputs: total 25,000km; business 15,000km=60%; fuel 3,600+insurance 2,400+repairs 800+licence 120=6,920; stated Class 10 car cost 36,000. Operating amount=**4,152**, separately from CCA. Full-rate arithmetic 36,000×30%×60%=6,480 is not a universal first-year maximum. If 36,000 is the correct eligible capital-cost base and the 2025 acquisition/use and RIIP/net-addition conditions apply with no other pool/disposition adjustment, the general 1.5 full-rate calculation gives **9,720** business CCA. Otherwise calculate actual class maximum; do not infer eligibility from the missing dates. The actual unproved CCA outcome is NON-USABLE. Check this point with one of our partner accountants.

```oa-check
name: T2125 original vehicle conditional operating and CCA arithmetic
inputs:
  total_km: 25000
  business_km: 15000
  fuel: 3600
  insurance: 2400
  repairs: 800
  vehicle_licence_cost: 120
  capital_cost: 36000
steps:
  - business_fraction: business_km / total_km
  - operating: (fuel + insurance + repairs + vehicle_licence_cost) * business_fraction
  - full_rate_cca: capital_cost * 0.30 * business_fraction
  - conditional_riip_cca: full_rate_cca * 1.5
expected:
  business_fraction: 0.60
  operating: 4152
  full_rate_cca: 6480
  conditional_riip_cca: 9720
```

### Example 3 -- Meals (50% Rule)

Original CAD 2,500 restaurant receipts for client meetings: assuming otherwise deductible/reasonable ordinary meals and no special exception, allowable amount **1,250** goes on 8523. Keep gross 2,500 and disallowed 1,250 in working papers; do not enter 2,500 then add back half a second time.

```oa-check
name: T2125 original ordinary eligible meal receipts
inputs:
  receipts: 2500
steps:
  - allowable: receipts * 0.5
expected:
  allowable: 1250
```

### Example 4 -- CCA on Computer Equipment

Original laptop cost CAD 2,800, stated Class 50/55%/first year. Keep 2,800×55%×1.5=**2,310**, and 2,800−2,310=**490**, as the original conditional discretionary-claim arithmetic. It is **not** the automatic 2025 maximum. For an isolated eligible RIIP Class 50 asset acquired/available for use in 2025 with no pool/disposition/expenditure restriction, the current 1100(2) factor 9/11 gives 55%×(1+9/11)=100%, or 2,800 maximum; a chosen 2,310 claim can be below that maximum. Actual acquisition/use, asset class, adjusted cost and regime must be established before certifying either claim. Otherwise the actual claim/UCC outcome is NON-USABLE. Check this point with one of our partner accountants.

```oa-check
name: T2125 original laptop chosen lower claim arithmetic
inputs:
  cost: 2800
steps:
  - chosen_claim: cost * 0.55 * 1.5
  - remaining_ucc: cost - chosen_claim
  - conditional_maximum: cost * 0.55 * (1 + 9 / 11)
expected:
  chosen_claim: 2310
  remaining_ucc: 490
  conditional_maximum: 2800
```

## Section 5 -- Tier 1 Rules (When Data Is Clear)

### 5.1 Business Income [T1]

ITA 9 starts from profit, not bank-credit totals. For 2025, select Part 3A business or 3B professional; do the applicable GST/HST/returns/discount adjustments and any Quick Method assistance there. Bring 3G/3N to 8000, then actual prior reserves 8290/other income 8230 to 8299. Do not subtract GST a second time from an already adjusted 8299. Business goods/COGS uses Part 3D,8518 and 8519 before Part 4; other costs must not be deducted there and again in Part 4. [2025 form, pp 2–3](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2125/t2125-25e.pdf).

### 5.2 Deductible Expenses [T1]

The cost must be incurred for earning business income, otherwise allowable, reasonable and limited to its business part. Capital outlays, personal/living expenses, qualifying recreational/sporting/dining-club dues and amounts barred by 18(1)(t) do not become ordinary current deductions. Section 67.6 bars a fine/penalty imposed under law by an authorised body, other than a prescribed exception; do not equate every contractual charge with such a fine. An unclear invoice remains a review item, not a guessed fully deductible amount. Ordinary subscriptions can be current expenses when the actual purpose/period tests are met; perpetual licences, systems software and hardware require actual asset classification. [ITA 18](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-18.html), [67](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-67.html), [67.6](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-67.6.html).

### 5.3 Meals and Entertainment [T1]

For ordinary eligible costs,50% of the lesser of actual/reasonable food, beverage or entertainment expenditure is the allowable part; enter that part on 8523. Section 67.1(2) contains exceptions, so “never more than 50%” is false. Eligible long-haul-driver meals use 80% after 2010 under 67.1(1.1)/(5): the statutory driver/truck, eligible travel period, specified-place, duration/distance and reasonable-cost conditions must all be established. The individual special-case outcome is NON-USABLE until those conditions are checked. Check this point with one of our partner accountants. [ITA 67.1](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-67.1.html).

### 5.4 Capital Cost Allowance (CCA) [T1]

The following are **base declining-balance class rates**, not automatic first-year deductions. Class membership, available-for-use, adjusted capital cost, additions/disposals and the applicable incentive/short-year rules control the maximum. Claim zero to that maximum; reconcile opening UCC, additions, assistance/recoverable taxes, dispositions and the chosen claim. Do not require a nonexistent prior-year schedule from a genuinely new business, or assume an unsupported opening pool is zero.

| Class | Base rate | Actual class scope | Official source |
|---|---|---|---|
|1|4%|Most qualifying buildings acquired after 1987 unless another class applies; elected additional building allowances have separate conditions, not a universal March 2007 cutoff.|https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1100.html|
|8|20%|Qualifying furniture/fixtures/equipment not included elsewhere.|https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1100.html|
|10|30%|Qualifying motor vehicles/other class property; passenger cost and class rules separately apply.|https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1100.html|
|10.1|30%|Qualifying passenger vehicles above the acquisition-year prescribed amount, with separate treatment;2025 base limit 38,000 before relevant tax adjustment.|https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1100.html; https://gazette.gc.ca/rp-pr/p2/2025/2025-10-08/html/sor-dors193-eng.html|
|12|100%|Specified small tools/cutlery and non-systems software, with exclusions and distinct half-year exceptions; not every purchase below 500.|https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1100.html; https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/report-business-income-expenses/claiming-capital-cost-allowance/classes-depreciable-property.html|
|43|30%|Eligible Canadian manufacturing/processing equipment not in 29/53; not all 2025 manufacturing additions.|https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1100.html|
|50|55%|Qualifying general-purpose data-processing equipment/systems software and ancillary equipment acquired after 18 March 2007; exclusions apply. Network infrastructure is not automatically 50.|https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1100.html|
|54|30%|Eligible zero-emission vehicles otherwise in 10/10.1; prescribed passenger cap 61,000 before tax adjustment for the stated 2025 route.|https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1100.html; https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-7307.html|
|55|40%|Eligible zero-emission vehicles otherwise in 16, not a residual class for everything outside 54.|https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1100.html|

[CRA class inclusions/exclusions](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/report-business-income-expenses/claiming-capital-cost-allowance/classes-depreciable-property.html) supplement the rate provisions. An actual unclear class/election/vehicle qualification is a non-usable review outcome.

**First-year regimes:**1104(4) AIIP requires acquisition after 20 November 2018 and before 2025, use before 2028 and its used-property/rollover conditions.1104(4.01) RIIP instead requires acquisition after 2024, use before 2034 and its own conditions. Apply 1100(2), including its net-addition/disposition and excluded-expenditure rules; it is not one multiplier for every property. For an isolated ordinary eligible RIIP Class 8/10 addition available for use in 2025, the 0.5 addition to the full-rate base gives 1.5 times the **full-rate** amount, not 1.5 times an ordinary half-year amount. Class 50 has the separate 9/11 factor before 2027 discussed in Example 4. A pre-2025 acquisition first used in 2025 has different A-factor/phase rules, so the generic 1.5 assertion cannot determine it. The ordinary half-year component, where applicable, is also class/transaction-specific. [1100](https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1100.html), [1104](https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1104.html).

The current consolidated regulations contain those rules; stale “proposed” labels in a 2025 form/summary do not override enacted text. Historical designated immediate-expensing relief and its 1.5million group-limit/election route are distinct from RIIP and are not an automatic 2025 individual write-off. Actual availability/allocations under that older regime are NON-USABLE here. Check this point with one of our partner accountants.

**Short periods/disposals:** ordinary short-tax-year CCA maxima are prorated by days/365 under 1100(3), subject to its listed exceptions; the historical blanket “no short-year proration” is withdrawn. The 1100(2.5) Class 10.1 disposition concession requires ownership at the preceding year end; it does not prove “no further tax consequences” for every sale. The 2025 T2125 endnote 3 says recapture and terminal loss do not apply to Class 10.1 unless it is a DIEP; that qualification must be checked. Actual sale amounts, principal-residence implications and special disposal results need their own established facts/provisions.

**Dated vehicle limits:**2025 passenger capital-cost base 38,000, zero-emission passenger base 61,000, prescribed new-lease parameter 1,100/month and interest parameter 350/month are subject to the acquisition/lease dates, tax adjustments and full ChartsB/C calculations. They are not automatic full deductions; replace the old 2025 new-lease 1,050 figure. [7307](https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-7307.html), [2025 amendment/application](https://gazette.gc.ca/rp-pr/p2/2025/2025-10-08/html/sor-dors193-eng.html), [2025 form ChartsB/C](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2125/t2125-25e.pdf).

The separately dated 14 January 2026 Finance announcement states 39,000 before tax for 2026 acquisitions. The consolidated 7307 actually read, current to 12 November 2026, still prints 38,000 “after 2024”. The actual 2026 application is a precise NON-USABLE HOLD pending reconciliation of operative authority, not a reason to use 39,000 in 2025. Check this point with one of our partner accountants. [Announcement](https://www.canada.ca/en/department-finance/news/2026/01/government-announces-the-2026-automobile-deduction-limits-and-expense-benefit-rates-for-businesses.html).

Historical 2025 employee-allowance references are kept separate: provinces 0.72/km first 5,000 and 0.66 thereafter; territories 0.76/0.70. These are employer-to-employee allowance references, not the sole proprietor’s own per-km deduction method. Use actual costs/business use here. [Dated 2025 Finance notice](https://www.canada.ca/en/department-finance/news/2024/12/government-announces-the-2025-automobile-deduction-limits-and-expense-benefit-rates-for-businesses.html).

### 5.5 Business-Use-of-Home [T1/T2]

Meet 18(12)’s principal-place OR exclusive-use/regular-continuous-meetings test. The business-area fraction is a starting computation, not proof of actual qualifying use; shared/personal use needs evidence. Use eligible heat/electricity, insurance, maintenance, mortgage interest/property taxes or rent as applicable, remove personal use and duplicate claims, and follow Part 7. The otherwise deductible workspace amount cannot create/increase that business’s loss; unused amount carries only subject to continuing eligibility and the next year’s income cap. Enter allowable amount 9945, not in Part 4 again. Home CCA and its eventual residence/disposal consequences require separate review. [18(12)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-18.html), [T2125 Part 7](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2125/t2125-25e.pdf).

### 5.6 Filing Deadlines [T1]

| Item | Ordinary 2025 position | Source |
|---|---|---|
| Qualifying self-employed/qualifying spouse T1 filing |15 June 2026; tax-shelter-cost and other special cases excluded |https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/important-dates-individuals.html|
| Balance payment |30 April 2026 despite the June filing route |https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/important-dates-individuals.html|
| Ordinary instalments |Nominal 15 March/15 June/15 September/15 December;2025 first two move to 17 March/16 June |https://www.canada.ca/en/revenue-agency/services/payments/payments-cra/individual-payments/income-tax-instalments/due-dates.html|
| T4A reporting |Nominal last February day after the payment year;2025 ordinary return due 2 March 2026 after weekend adjustment. Verify actual return type/special situations |https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll/file-information-returns-slip-summaries/when-to-file.html|
| GST/HST annual return |15 June 2026 only for qualifying individual/calendar-year business/June 15 T1 filing route; its net-tax payment 30 April 2026. Other annual filers differ |https://laws-lois.justice.gc.ca/eng/acts/E-15/section-238.html; https://laws-lois.justice.gc.ca/eng/acts/E-15/section-228.html|

Ordinary instalment liability is not universal: statutory net tax owing exceeds 3,000 (1,800 for a Quebec year-end resident) in 2025 **and** either 2024 or 2023, with the actual statutory adjustments. Use valid CRA reminders/prior/current-year method including applicable CPP/EI; do not simply quarter federal income tax. Farming/fishing and actual interest/penalty computations are separate review outcomes.

For ordinary fees for services, calendar-year payments exceeding 500 are reportable in prescribed form, usually T4A. Do not turn that into a universal T4A rule for every contractor, or assume payments below that amount can never need reporting. Check actual recipient/form/exceptions, including construction/nonresident routes. [CRA fees-for-service fact sheet](https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/reporting-fees-for-service/fact-sheet-reporting-fees-services.html).

### 5.7 Penalties [T1]

| Issue | Conditional rule | Source |
|---|---|---|
| Ordinary late filing |5% of statutory tax unpaid **when the return was required to be filed**, plus 1% for each complete month, maximum 12 |https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-162.html|
| Repeated late filing |Current demand to file AND a qualifying penalty payable before failure for one of 3 preceding years; then 10% plus 2% per complete month, maximum 20 |https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-162.html|
| Knowing/grossly negligent false statement or omission |Greater of 100 and 50% of the statutory tax/credit total under 163(2), not 50% of omitted revenue or an automatic second-late-return penalty |https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-163.html|
| Unpaid balance/instalments |Prescribed interest rules; ordinary unpaid 2025 tax begins accruing from 1 May 2026, compound daily. Actual rate/interest and any penalty require payment/rate facts |https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-161.html|

## Section 6 -- Tier 2 Catalogue (Reviewer Judgement Required)

### 6.1 Home Office [T2]

Confirm eligibility, actual area/use, costs, personal allocation, available income and carryforward; no automatic claim from a floor plan or a loss increase.

### 6.2 Motor Vehicle [T2]

Record each trip’s date/destination/purpose/km, start/end odometers and changes of vehicle. CRA calls a full-year log best evidence and allows a qualifying three-month sample after a full base year, within its stated 10% range and representativeness/formula conditions. No log is not a legal proof of 0% business use or a guaranteed audit disallowance; hold the claim for adequate evidence. Vehicle/seating/goods-use and tax status need actual classification, not the historical simplified definition. [CRA vehicle evidence](https://www.canada.ca/en/revenue-agency/services/tax/businesses/small-businesses-self-employed-income/business-income-tax-reporting/business-expenses/motor-vehicle-expenses.html).

### 6.3 Reasonableness (s67) [T2]

Flag disproportionate/unclear costs and document the facts; use the actual reasonable amount, not a merchant-based deduction or arbitrary zero.

### 6.4 CCA vs Expense [T2]

Analyse the asset/service, lasting improvement, actual class, cost and use; a price above 500 or a useful life beyond one year is not a complete universal rule. Escalate unresolved capital/current classifications, incentive eligibility, dispositions and home CCA.

### Preserved historical edge cases (2025 context)

These retain the original situations, not the superseded automatic outputs. Any unestablished individual tax/filing result is NON-USABLE. Check this point with one of our partner accountants.

| Original case | Inputs retained; corrected method or hold |
|---|---|
|EC1 GST included|113,000 gross including 13,000 GST/HST gives 100,000 adjusted sales in the ordinary non-Quick branch, absent other adjustments. It reaches 8000 and then 8299 through the form sequence.|
|EC2 nonregistrant supplies|Below 30,000, stated nonregistered;1,000 office supplies+130 HST=1,130 cost if no ITC/rebate recovery and otherwise eligible current business cost. No registration status inferred from threshold alone.|
|EC3 excess meals|4,000 receipts: ordinary eligible 50% gives 2,000 allowable, reduction 2,000; actual exception must be tested.|
|EC4 golf club|3,000 annual golf-club membership: prohibited qualifying recreational/sporting-club dues under 18(1)(l)(ii), not a client-entertainment deduction.|
|EC5 laptop expensed|3,000 laptop was charged to 8810. Remove capital cost from current expenses; actual Class 50 regime applies. Preserve conditional chosen-claim arithmetic 2,475 and ordinary-half-year illustration 825; neither proves the actual maximum. An eligible isolated 2025 RIIP 100% maximum can instead be 3,000.|
|EC6 home loss|Income before home 2,000; otherwise eligible home costs 5,000: allowable 2,000/carry 3,000 subject to later eligibility/cap.|
|EC7 absent log|Claimed 70% vehicle use, no log: actual claim held for evidence; no guaranteed audit result or substituted 0%.|
|EC8 disposed Class 10.1|Original cost 45,000, entered at 38,000. Preserve the stated class/cost. Confirm preceding-year ownership, actual UCC/dates and special rules; no calculated disposal amount or universal “no further consequences” conclusion.|
|EC9 principal-residence CCA|Home worker asks to claim house-workspace CCA: actual claim and later principal-residence/recapture consequences held for review; no automatic recommendation or outcome.|
|EC10 Quick Method|Revenue 105,000, GST 5,250, stated rate 3.6%, stated remittance 3,780 all retained. If that rate/branch is valid, form tax-included base 110,250 gives 3E 3,969, assistance 1,281 and adjusted 8000 of 106,281. If 3,780 is actual payment, cash difference 1,470 is not automatically form assistance; the 189 difference needs reconciliation. Actual eligibility/rate/credit/payment outcome held.|
|EC11 non-calendar year|March 31 year-end with claimed T1139 election; April 1–December 31 reconciliation topic retained. Actual election validity/additional income requires the source documents, not a guessed stub-period amount.|
|EC12 mixed vehicle|One vehicle, claimed 80% business: establish from actual records; percentage alone is not a risk rating or proven deduction.|

### Preserved historical tests (2025)

- **Test 1 graphic designer:** revenue 95,000; advertising 2,000; supplies 1,500; subscriptions 3,600; professional 2,500; internet 1,200×75%=900; meals 2,000→1,000; no COGS; laptop 2,800 acquired 2025; stated registrant/ITCs and net expenses. Current costs total 11,500. If 2,310 is a permitted chosen lower CCA claim under the established class/regime, deductions 13,810 and net 81,190 remain valid conditional arithmetic; do not certify 2,310 as maximum.
- **Test 2 home cap:** before-home income 3,500; rent 1,200/month, insurance 100/month, internet 100/month, utilities 200/month, each 20% for twelve months. Costs 2,880+240+240+480=3,840; conditional allowable 3,500/carry 340/net 0.
- **Test 3 vehicle:** Class 10 cost 32,000;25,000 total/18,000 business km=72%; fuel 4,500, insurance 2,400, repairs 800, licence 120. Costs 7,820×72%=5,630.40 (not rounded 5,630 as a precise equality). Conditional eligible 2025 RIIP full CCA 14,400/business 10,368; aggregate deductions 15,998.40, split between 9281 operating and 9936 CCA, not all on 9281.
- **Test 4 Quick Method:** revenue 80,000, GST 4,000, stated 3.6% rate; conditional remittance(80,000+4,000)×3.6%=3,024; assistance 976; adjusted 8000=80,976, not 80,000 plus 976 at prior-reserves 8290. Actual rate/method/credits require validation.
- **Test 5 furniture:** desk/chair 6,000 wrongly expensed; if actual eligible Class 8/new 2025 RIIP base with no pool/short-year restriction, chosen maximum illustration 6,000×20%×1.5=1,800; net income rises 4,200 versus the wrong 6,000 expense. No actual claim without asset facts.
- **Test 6 printer:** stated nonregistrant, printer 565 including 65 HST. Preserve 565 adjusted cost where no recovery applies; there is no universal 500 net/gross capitalisation test. Actual current/capital/class outcome requires the actual equipment/use facts.

Keep reviewer flags with client, situation, issue, options and required professional decision. For an out-of-scope item, document the gap and refer; no return is represented as approved by these tests.

### Original reviewer-brief templates

```
ONBOARDING QUESTIONS -- CANADA T2125
1. What is your business name and NAICS code?
2. Do you have a Business Number (BN)?
3. Are you GST/HST registered?
4. Do you work from home? Is it your principal place of business?
5. Do you use a vehicle for business? Do you have a km log?
6. Any capital purchases this year? (computers, equipment, vehicles)
7. Do you have subcontractors you paid over $500?
8. Are you also employed (T4 income)?
9. Province of residence?
10. Prior year T2125 / CCA schedule available?
```

```
REVIEWER FLAG
Tier: T2
Client: [name]
Situation: [description]
Issue: [what is ambiguous]
Options: [possible treatments]
Recommended: [most likely correct treatment and why]
Action Required: CPA/CA must confirm before filing.
```

```
ESCALATION REQUIRED
Tier: T3
Client: [name]
Situation: [description]
Issue: [outside skill scope]
Action Required: Do not advise. Refer to CPA/CA. Document gap.
```

## Section 7 -- Excel Working Paper Template

T2125 WORKING PAPER -- Tax Year 2025. This ordinary sole-proprietor template assumes no partnership/rebate or other Part 5 adjustments; stop that branch if those apply. Attach a separate asset schedule and actual form reconciliation. No workbook is generated here.

```text
A. INCOME AND GOODS COSTS
  A0. Raw sales/fees including collected/collectible GST/HST: 3A or3H
  A1. Actual tax/returns/allowances/discount adjustments: 3B or3I
  A2. Subtotal after adjustments: 3C or3J
  A3. Actual Quick Method assistance, if applicable: 3F or3M
  A4. Adjusted sales/fees ->8000
  A5. Actual8290 reserves plus8230 other income ->8299
  A6. Applicable business goods COGS8518 ->8519 (not professional-only/universal)
  A7. Part4 opening4A:8299 or8519 as applicable
B. CURRENT EXPENSES (BUSINESS PART ONLY, NO CCA/HOME/COGS DUPLICATION)
  B1. Advertising8521
  B2. Allowable meals8523 (gross and restriction tracked separately)
  B3. Subcontract MEMO: correct goods/Part4 classification; not summed here
  B4. Insurance8690
  B5. Eligible interest/bank charges8710
  B6. Management/administration8871 (8760 is business taxes/licences/memberships)
  B7. Office expenses8810 and stationery/supplies8811, separately itemised
  B8. Professional fees8860
  B9. Rent8910
  B10. Telephone/utilities9220
  B11. Travel9200
  B12. Other9270 and other actual Part4 lines, individually itemised; eligible
       service costs included once in their proper field, not both B3 and B12
  B13. Sum actual current Part4 expense fields; EXCLUDE non-summed B3 memo
C. NET BEFORE CCA AND HOME
  C1. A7 - B13
D. CCA (ACTUAL CLASS MAXIMUM AND CHOSEN BUSINESS CLAIM)
  D1. Class8 base20%
  D2. Class10/10.1 base30%
  D3. Class50 base55%
  D4. Other actual classes
  D5. Total Part4 CCA9936, excluding home/personal CCA
  Reconcile B13 + D5 ->9368; A7 -9368 ->9369
E. BUSINESS-USE-OF-HOME (PART7)
  E1. Established qualifying business-use calculation
  E2. Eligible costs/carryforward, removing personal/duplicate amounts
  E3. Allowable income-capped claim ->9945 (not merely E1 x all home costs)
F. NET BUSINESS INCOME
  F1. C1 - D5 - E3 ->9946, only under the stated no-Part5-adjustment model
  T1: business13500 / professional13700 / commission13900
REVIEWER FLAGS
  [ ] Vehicle records and business percentage supported?
  [ ] Home eligibility/use/income cap confirmed?
  [ ] Opening UCC/additions/dispositions/regime reconciled?
  [ ] Actual meals restriction/exception applied?
  [ ] Actual form branches, tax treatment and all T2 judgement items reviewed?
```

## Section 8 -- Bank Statement Reading Guide

### Canadian Bank Statement Formats

Original bank/export examples are retained as intake references, **not verified current product schemas**. Read the supplied file and bank legend before interpreting dates, signs, credits/debits, balances, currency or missing transactions. The earlier assumed CSV/PDF capabilities and universal columns are not operational guarantees.

| Original bank/provider group | What must actually be established |
|---|---|
|RBC, TD, BMO, Scotiabank, CIBC|Supplied CSV/PDF or other format, period, columns and reconciliation|
|Desjardins|Actual export/date/direction/amount semantics|
|Tangerine, Simplii, EQ Bank|Actual supplied transactions, amount/currency and balances|
|Wise, Revolut|Actual account/currency/export and transfer/FX reconciliation|

Actual unsupported format/parser results are NON-USABLE. Check this point with one of our partner accountants.

### Key Canadian Banking Terms

Preserve e-Transfer/Interac, PAD, POS, Direct Deposit, NSF and Service Charge as original labels to investigate. Verify the bank’s meaning and the actual transaction; none is an automatic tax classification. The same applies to a processor’s merchant description or a transaction labelled donation, salary or refund.

## Section 9 -- Onboarding Fallback

Read what is already in the client record, then request only the missing business/name/activity/industry-code, BN/program account, GST/HST method/dates, home-use, vehicle/log, capital purchase/disposal, contractor reporting, employment/T4, residence/province and prior T2125/CCA information. Preserve fiscal year and accounting-method questions; do not assume every sole proprietor may choose cash accounting. The illustrative 9-digit BN 123456789 plus 2-letter RT and 4-digit account reference 0001 gives 123456789RT0001 for GST/HST; it is not a verified client identifier. [CRA account format](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/business-registration/business-number-program-account/need-program-accounts.html).

Hand over a reviewer brief naming the actual Guides/versions,2025 taxpayer/period, source documents, reconciliation, computations, unresolved facts and decisions required. Do not call a working paper a filed/approved return.

## Section 10 -- Reference Material

### Key Legislation

ITA 9/18/67 govern profit and expense limits;67.1 meals;20(1)(a) and Regulations 1100/1104/ScheduleII CCA;18(12) home workspace;7307 and actual automobile provisions the limits; CPPAct/Schedule 8 the contributions;150/162/163 and relevant payment/instalment rules the ordinary T1 obligations; ETA 148/228/238/240 the GST branches. Use the exact source scope, not the name alone.

### Actual 2025 form structure

Parts 1/2 are identification and internet activities;3A business/3B professional,3C gross income and 3D goods costs;4 net before adjustments;5 your net income;6 partnership-share deductions;7 home expenses;8 other-partner details;9 equity. Motor expenses are **ChartA**, with interest/leasing ChartsB/C, not the historical “Part 8 motor” label. Applicable partner/equity data are not silently declared nil by this sole-proprietor template. [2025 T2125](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2125/t2125-25e.pdf).

### Interaction with GST/HST [T1]

Use actual registration and the ordinary or Quick Method. Remove actual recoverable/claimed tax as the form instructs; eligible nonrecoverable tax may form part of the relevant business cost, not a personal deduction. In Parts 3D/4/5 the form expressly tells Quick Method users to include paid/payable GST/HST in cost calculations. Rebates/grants/assistance reduce the relevant expense/capital cost; if not allocable there, the CRA guide directs the relevant other-income route. No blanket “registrants always use net expense amounts” or “every refund is untaxed” rule survives. Do not subtract tax again from adjusted 8299.

### Fiscal period and records retained from history

Generally report on the calendar-year basis. A non-calendar election under 249.1(4) has actual conditions/deadline and the tax-shelter restriction in(5); T1139 is not an automatic option for every business. The original March 31/April 1–December 31 case remains a specific review outcome. Historical loss-offset/carryback 3-year/carryforward 20-year claims require actual loss character/restrictions and the applicable T1 provisions; no automatic offset or carry is certified here.

Keep source invoices/receipts, bank records, contracts, loans, vehicle records and asset/pool history. CRA’s ordinary retention is six years from the end of the last tax year concerned, with longer requirements for capital/historical records, late returns, objections/appeals or an actual CRA direction. The old blanket recordkeeping-penalty quantum is not supplied as law. [Fiscal 249.1](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-249.1.html), [T1139](https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t1139.html), [CRA retention](https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/keeping-records/where-keep-your-records-long-request-permission-destroy-them-early.html).

## PROHIBITIONS

- Do not turn a merchant, bank label, missing fact or unknown registration into a tax conclusion.
- Exclude personal/living parts and otherwise barred costs; test reasonable/current/capital classification.
- Apply actual meals exceptions; no universal 50% ceiling or duplicate add-back.
- Reconcile CCA and actual incentive/cost/pool/disposition limits; no universal 500 threshold or 1.5 factor.
- Enforce home eligibility and the business-income cap; no duplicate home expense.
- Establish vehicle business use/costs without inventing 0%,70% or 80% from missing records.
- Keep CPP outside T2125; use the correct half-base plus all-enhanced T1 deduction.
- Apply actual GST/HST method, recoverability, adjustments and registration dates; no gross/net shortcut.
- Preserve unknowns and all original case inputs/years; label conditional estimates, not approved filings.

## When to refuse or refer

The specific unsettled outcomes above and actual partnership/corporate/LLC/nonresident/SR&ED/farm-fishing/credit or loss-carry cases, fiscal elections, asset/disposition/home-residence consequences, ambiguous transaction/fee classifications,2026 announced vehicle application and unsupported bank/filing acceptance are NON-USABLE until resolved. Check this point with one of our partner accountants. Ordinary proved income/expense/form and conditional-case methods remain available.


## Sources

Completed source reads are reused for unchanged matching claims. Dates distinguish the original audit, bounded follow-up and missing-word completion; a current URL alone is not a completed read. No accountant reapproval or repeated whole-source review is claimed.

| Source/scope | URL | Read on |
|---|---|---|
| 2025 T2125 selected form structure/fields/tax/vehicle/home instructions | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t2125/t2125-25e.pdf | 2026-11-21 whole form;2026-11-25 pp 2–4;2026-11-30 selected quotation completion |
| 2025 Schedule 8, CPP scope/calculation/deduction/payable | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-s8/5000-s8-25e.pdf | 2026-11-21;bounded 2026-11-25;matching completed 2026-11-27 proof reused |
| 2025 federal return/rates/BPA | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf | 2026-11-27 completed proof reused |
| 2025 annual rate commencement | https://laws-lois.justice.gc.ca/eng/annualstatutes/2026_2/page-1.html | 2026-11-27 completed 2025 application proof reused |
| BPA worksheet | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-d1/5000-d1-25e.pdf | 2026-11-27 completed proof reused |
| Profit and expense conditions | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-9.html; https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-18.html; https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-67.html; https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-67.6.html | 2026-11-30 selected clauses;18(12) prior 2026-11-21/27 reads retained |
| Meals and eligible long-haul/exception scope | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-67.1.html | 2026-11-21;2026-11-30 selected exact clauses/definitions |
| CCA rates and first-year/net-addition/short-year/disposition clauses | https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1100.html | 2026-11-21;2026-11-30 selected exact clauses |
| AIIP/RIIP definitions | https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-1104.html | 2026-11-21;2026-11-30 selected exact clauses |
| Class inclusions/exclusions | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/report-business-income-expenses/claiming-capital-cost-allowance/classes-depreciable-property.html | 2026-11-21;2026-11-30 selected classes |
| 2025 automobile amendment/application | https://gazette.gc.ca/rp-pr/p2/2025/2025-10-08/html/sor-dors193-eng.html | 2026-11-21;bounded 2026-11-25;2026-11-30 selected clauses |
| Prescribed automobile parameters | https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-7307.html | 2026-11-30 selected operative amounts;2026 conflict held |
| Dated 2025 employee allowance reference | https://www.canada.ca/en/department-finance/news/2024/12/government-announces-the-2025-automobile-deduction-limits-and-expense-benefit-rates-for-businesses.html | 2026-11-30 |
| Dated 2026 vehicle announcement, not 2025 law | https://www.canada.ca/en/department-finance/news/2026/01/government-announces-the-2026-automobile-deduction-limits-and-expense-benefit-rates-for-businesses.html | 2026-11-21;2026-11-30; actual 2026 application held |
| Vehicle evidence/full and simplified logs | https://www.canada.ca/en/revenue-agency/services/tax/businesses/small-businesses-self-employed-income/business-income-tax-reporting/business-expenses/motor-vehicle-expenses.html | 2026-11-30 selected record/range clauses |
| Part 4 current expenses and tax adjustments | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/report-business-income-expenses/completing-form-t2125/expenses-section-form-t2125.html | 2026-11-21;2026-11-30 selected exact words |
| T4002 identification/industry codes and Part 3D scope | https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4002/t4002-4.html | 2026-11-30 selected clauses |
| Residual other expenses 9270 | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/sole-proprietorships-partnerships/report-business-income-expenses/completing-form-t2125/other-business-expenses.html | 2026-11-30 opening paragraph |
| BN/program-account format | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/business-registration/business-number-program-account/need-program-accounts.html | 2026-11-30 structure/example |
| BN/program accounts | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/business-registration/business-number-program-account/need-bn.html | 2026-11-30 selected clauses |
| Accounting methods | https://www.canada.ca/en/revenue-agency/services/tax/businesses/small-businesses-self-employed-income/business-income-tax-reporting/accounting-your-earnings.html | 2026-11-30 selected clauses |
| Record retention | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/keeping-records/where-keep-your-records-long-request-permission-destroy-them-early.html | 2026-11-30 selected retention/extension clauses |
| Fiscal period/election | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-249.1.html; https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t1139.html | 2026-11-21;2026-11-30 selected exact conditions |
| GST small-supplier/registration | https://laws-lois.justice.gc.ca/eng/acts/E-15/section-148.html; https://laws-lois.justice.gc.ca/eng/acts/E-15/section-240.html | 2026-11-21 original;matching exact 2026-11-26 proof reused |
| GST annual filing/payment | https://laws-lois.justice.gc.ca/eng/acts/E-15/section-238.html; https://laws-lois.justice.gc.ca/eng/acts/E-15/section-228.html | 2026-11-26 completed exact proof reused |
| 2025 ordinary T1 filing/payment | https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/important-dates-individuals.html; https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-150.html | 2026-11-27 completed exact proof reused |
| Instalment liability/dates/amounts | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-156.1.html; https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-156.html; https://www.canada.ca/en/revenue-agency/services/payments/payments-cra/individual-payments/income-tax-instalments/due-dates.html | 2026-11-27 completed exact proof reused |
| Late-filing/interest provisions | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-162.html; https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-161.html | 2026-11-27 completed exact proof reused |
| Knowing/gross-negligent statement penalty | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-163.html | 2026-11-21;2026-11-30 selected introductory conditions/base |
| Fees-for-service reporting | https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/reporting-fees-for-service/fact-sheet-reporting-fees-services.html | 2026-11-21;2026-11-30 selected exact conditions |
| Information-return due dates/weekends | https://www.canada.ca/en/revenue-agency/services/tax/businesses/topics/payroll/file-information-returns-slip-summaries/when-to-file.html | 2026-11-30 selected ordinary due-date clauses |

Not yet confirmed: no individual filing entitlement, unknown GST timing, actual incentive/CCA maximum or parser/bank acceptance is certified by this Guide.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, CGA, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ca-fed-t2125` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ca-fed-t2125. If neither is available, confirm every figure against the official source pages cited above before relying on it.
