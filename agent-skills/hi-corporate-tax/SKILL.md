---
name: hi-corporate-tax
description: "Compute Hawaii corporate income tax under HRS 235-71, the net-capital-gain alternative and sales-only election and prepare N-30 state adjustments, estimates and payment workflow for ordinary C corporations."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/hi-corporate-tax"
  jurisdiction: "US-HI"
  tax_year: "2026"
  last_updated: "2026-12-21"
---

# Hawaii corporation income tax, tax year 2026

> **General reference only.** Built from the official sources identified below. Written by Codex. Not reviewed by an accountant. Obtain qualified professional review before filing, paying or taking a tax position.

> **Circular 230 section 10.37:** Apply this material to the taxpayer's actual facts and the law for the relevant period, evaluate reasonable assumptions and relevant circumstances, and obtain professional review of any federal tax implications. Federal computations belong to the linked federal Guides.

**For a calendar-year 2026 corporation, the regular N-30 filing and balance deadline is April 20, 2027.** Compute the ordinary tax in bands. [July 2026 tax outline](https://files.hawaii.gov/tax/news/pubs/26outline.pdf) If there is an eligible net capital gain, compare the alternative below. Keep general excise tax (GET) on business receipts separate in `hi-sales-tax`. [HRS §§235-71, 235-71.5 and 235-97(b)](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) · [GET](https://tax.hawaii.gov/get/)

## Scope

Check both filing tests. Doing business in Hawaii can require a return even with no taxable income. A nonexempt domestic or foreign C corporation with Hawaii-source gross income files N-30. A nonexempt domestic corporation must also check income from outside Hawaii unless it is subject to income tax thereon in another jurisdiction. Federal tax alone does not count. [HRS §235-92(1)–(2)](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) · [N-30, Who Must File](https://files.hawaii.gov/tax/forms/current/n30ins.pdf)

Use this method for an ordinary C corporation. The N-30 instructions cover the **2025 return and fiscal years starting in 2025**. N-220 references use the 2025 revision. The separate short form N-310 is the 2020 revision. Confirm the final 2026 edition before entering figures. For the **2026 tax year**, Act 35 updates Hawaii’s federal conformity rules for years beginning after December 31, 2025, subject to state exceptions. Use `us-form-1120-c-corp` and `us-section-179-and-bonus-depreciation` for the federal computations. [N-30, Period Covered](https://files.hawaii.gov/tax/forms/current/n30ins.pdf) · [N-220](https://files.hawaii.gov/tax/forms/current/n220ins.pdf) · [N-310](https://files.hawaii.gov/tax/forms/current/n310_i.pdf) · [Act 35, §§2–3 and 7](https://data.capitol.hawaii.gov/sessions/session2026/bills/GM1135_.PDF)

## Ask the client first

1. Entity classification, domestic/foreign status, federal election, tax year and whether a bank, insurer, REIT or investment company.
2. Federal taxable income, Hawaii modifications, state depreciation/basis schedules and net capital gain.
3. All states of operation, unitary group relationships, property, payroll and sales sourcing.
4. Loss carryforwards, acquisition history, credits and supporting schedules.
5. Estimated payments, withholding, prior-year tax and whether a prior-year safe harbor is available.
6. For the sales-only election, Hawaii gross sales, in-state activities and any real estate or tangible personal property owned or rented anywhere.

## The method, step by step

### Rates, bands and thresholds

| Item | Amount and conditions | Official source |
|---|---|---|
| Ordinary taxable income through $25,000 | 4.4% | [HRS §235-71(a)](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) |
| Over $25,000 through $100,000 | 5.4% of taxable income less $250 | [Schedule J, line 15](https://files.hawaii.gov/tax/forms/current/n30ins.pdf) |
| Over $100,000 | 6.4% of taxable income less $1,250 | [Schedule J, line 15](https://files.hawaii.gov/tax/forms/current/n30ins.pdf) |
| Net capital gain in 2026 | Compare ordinary tax with tax on the remaining taxable income plus 4% of eligible gain. Use the alternative only if lower. | [HRS §235-71.5](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) |
| Sales-only election | Multiply annual gross sales in or into Hawaii by .005, as on N-310 line 2. Gross sales must not exceed $100,000 and all conditions below must be met. | [N-310, lines 1–3](https://files.hawaii.gov/tax/forms/current/n310_i.pdf) · [HRS §235-71(e)](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) |
| Estimated tax | Generally required from $500 of expected tax after credits | [Tax Facts 2020-1, questions 3–4](https://files.hawaii.gov/tax/legal/taxfacts/tf2020-1.pdf) |
| Losses from tax years beginning after December 31, 2017 | Limit the deduction to 80% of taxable income after special deductions and adjustments | [Schedule J, line 9](https://files.hawaii.gov/tax/forms/current/n30ins.pdf) |

1. **Establish the filing basis.** Separate a domestic consolidated return from combined unitary reporting. Complete N-30 even if you have federal Form 1120. Simply attaching it and referring to it does not complete the state return. [Filing Requirements](https://files.hawaii.gov/tax/forms/current/n30ins.pdf)
2. **Reconcile N-30 Schedule J.** Start with federal Form 1120 taxable income before the net operating loss deduction and special deductions and reconcile state additions, exempt income, dividends, depreciation and basis. If claiming Hawaii depreciation, complete and attach a federal Form 4562 calculated for Hawaii, attach the adjustment worksheet and track both bases. [Schedule J, lines 1–7](https://files.hawaii.gov/tax/forms/current/n30ins.pdf)
3. **Apply the state depreciation limits.** For 2026, do not import the allowances in federal §168(k) or §168(n). Hawaii caps §179 expensing at $25,000. Apply the reduction when qualifying cost exceeds $200,000. The federal computer software expansion and inflation adjustment do not apply. [Act 35, §3, amended HRS §235-2.4(l) and (o)](https://data.capitol.hawaii.gov/sessions/session2026/bills/GM1135_.PDF)
4. **Separate loss years.** Hawaii uses §172 as of December 31, 2019, subject to Hawaii modifications. For losses from years **ending** after December 31, 2017, unused amounts generally carry forward indefinitely with no carryback, except a two-year farming carryback. The 80% limit uses the **beginning** date in the table. Track earlier losses separately, exclude losses from an electing small business corporation year and attach the deduction and carryforward calculation. Refer farming elections, mixed vintages and any losses incurred before entering business in Hawaii. [Act 35, §3](https://data.capitol.hawaii.gov/sessions/session2026/bills/GM1135_.PDF) · [HRS §235-7(d)](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) · [N-30, amended returns and Schedule J, line 9](https://files.hawaii.gov/tax/forms/current/n30ins.pdf)
5. **Determine Hawaii income.** For an ordinary Hawaii-only business, Schedule J line 12 is taxable income or loss. For a unitary business using allocation and apportionment, work through Schedules O and P. Check property, payroll and sales sourcing before computing tax. Do not assume sales-only apportionment. [N-30, Schedule J, lines 1, 7 and 12–13](https://files.hawaii.gov/tax/forms/current/n30ins.pdf)
6. **Compare the tax amounts.** For an ordinary corporation filing separately, use Schedule J lines 13–16. Compute the ordinary tax on all taxable income. For eligible net capital gain, check Hawaii Schedule D, reduce the ordinary base by the eligible gain and add the gain tax. Choose the smaller total. [HRS §235-71.5](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) · [N-30, Schedule J, line 15](https://files.hawaii.gov/tax/forms/current/n30ins.pdf)
7. **Screen for the sales election.** The corporation must operate as a business in more than one state, have a Hawaii return obligation and conduct only sales in Hawaii. Use annual gross sales in or into Hawaii for both the ceiling and the tax. The statute says the corporation must not own or rent real estate or tangible personal property. Use the N-310 short form only after confirming eligibility and the filing deadline. Identify N-30 as the return otherwise required. Refer service activity, unitary operations and any owned or rented property, including property outside Hawaii, for separate review. Compare the elective tax with ordinary tax and obtain a professional review before electing. The election supplies neither a GET exemption nor a general nexus threshold. [N-310, General Information](https://files.hawaii.gov/tax/forms/current/n310_i.pdf) · [HRS §235-71(e)](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf)
8. **Reconcile the return.** Review recapture, attach Schedule CR and supporting forms for credits, and reconcile estimated and extension payments, withholding and other payments. Check the balance due or overpayment before requesting a refund. [N-30, lines 12–19 and Schedule J, line 17](https://files.hawaii.gov/tax/forms/current/n30ins.pdf)

## Boundary and exception table

| Situation | Treatment |
|---|---|
| Valid federal S election | Use [Hawaii N-35](https://files.hawaii.gov/tax/forms/current/n30ins.pdf). |
| Partnership or disregarded LLC | Check [partnership filing](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) or owner treatment separately. Confirm classification before using N-30. |
| Affiliated group including non-Hawaii corporations operating a unitary business | Compute on a combined basis. Skip Schedule J line 15 on the combined return, calculate each member separately, attach the schedule and combine at line 16. [N-30, Who Must File and Schedule J](https://files.hawaii.gov/tax/forms/current/n30ins.pdf) |
| Net capital gain or sales-only activity | Run the applicable comparison above. Sales at the ceiling can qualify if all other conditions hold. [HRS §§235-71(e) and 235-71.5](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) |
| Net loss or GET account | Test the income tax return and estimates independently. [HRS §§235-92 and 235-97](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) |
| REIT or regulated investment company | Check the N-30 requirement and refer the special calculation. [HRS §235-71(b) and (d)](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) |
| Banks and other financial entities | Check whether the entity is taxable under chapter 241 before applying the exemption. [N-30, Exemptions](https://files.hawaii.gov/tax/forms/current/n30ins.pdf) |
| Insurance companies, agricultural cooperative associations and fish marketing associations | Check that they are exclusively taxable under other laws before applying the exemption. [N-30, Exemptions](https://files.hawaii.gov/tax/forms/current/n30ins.pdf) |

## Worked cases

**Case 1: ordinary Hawaii C corporation.** Invented corporation has USD 200,000 Hawaii taxable income after verified adjustments and losses, no capital gain or credits. Tax is USD 200,000 x 6.4% minus USD 1,250 = USD 11,550. Equivalently: USD 1,100 on first USD 25,000, USD 4,050 on next USD 75,000 and USD 6,400 on remaining USD 100,000. [Schedule J, line 15](https://files.hawaii.gov/tax/forms/current/n30ins.pdf)

```oa-check
name: Hawaii corporation ordinary tax
inputs:
  taxable: 200000
steps:
  - tax: taxable * 0.064 - 1250
  - bands: min(taxable,25000) * 0.044 + min(max(taxable-25000,0),75000) * 0.054 + max(taxable-100000,0) * 0.064
expected:
  tax: 11550
  bands: 11550
```

**Case 2, a decision: capital-gain alternative.** Invented corporation has taxable income USD 200,000 including eligible net capital gain USD 50,000. Ordinary tax is USD 11,550. Tax on ordinary balance USD 150,000 is USD 8,350, plus USD 2,000 on the gain = USD 10,350. Choose the alternative, saving USD 1,200 before credits. The capital-gain amount must be supported by Hawaii Schedule D, not taken unadjusted from federal gain. [HRS §235-71.5](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) · [Schedule D and Schedule J](https://files.hawaii.gov/tax/forms/current/n30ins.pdf)

```oa-check
name: Hawaii corporation capital gain alternative decision
inputs:
  taxable: 200000
  capital_gain: 50000
steps:
  - ordinary_tax: taxable * 0.064 - 1250
  - ordinary_balance: taxable - capital_gain
  - balance_tax: ordinary_balance * 0.064 - 1250
  - alternative: balance_tax + capital_gain * 0.04
  - chosen: min(ordinary_tax,alternative)
  - saving: ordinary_tax - chosen
expected:
  ordinary_tax: 11550
  ordinary_balance: 150000
  balance_tax: 8350
  alternative: 10350
  chosen: 10350
  saving: 1200
```

**Case 3, sales at the ceiling.** Assume an otherwise eligible multistate corporation has only sales of goods in Hawaii and meets every other election condition. At $100,000 of annual gross sales in or into Hawaii the ceiling is met. Form N-310 line 2 gives .005, equivalent to 0.5%. Multiplying line 1 by that rate gives $500 of elective tax. At $100,001, the election is unavailable. [N-310, lines 1–3](https://files.hawaii.gov/tax/forms/current/n310_i.pdf) · [HRS §235-71(e)](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf)

```oa-check
name: Hawaii gross sales election at the ceiling
inputs:
  sales: 100000
  form_rate: 0.005
steps:
  - rate_percent: form_rate * 100
  - tax: sales * form_rate
expected:
  rate_percent: 0.5
  tax: 500
```

## When to refuse or refer

Refer multistate allocation, combined and unitary groups, foreign income, contribution adjustments, complex credits, reorganizations, mixed or acquired losses and special entities. A domestic corporation with only out-of-state income should document where that income is taxed. Check the applicable state return edition and any later amendments before filing.

## Filing and payment

**Calendar 2026.** The regular return and balance fall due on the twentieth day of the fourth month after year end, April 20, 2027. A valid six-month filing extension does not move the payment deadline. Use N-201V for a separate payment by the regular due date. Federal Form 7004 cannot replace it. [HRS §§235-97(b) and 235-98](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) · [N-30, extension and payment](https://files.hawaii.gov/tax/forms/current/n30ins.pdf)

**Extension conditions.** For N-30 or N-310, pay 100% of a properly estimated liability by the regular deadline, using a good-faith, reasonable estimate. File by the end of the six months and pay any remaining balance with the return. There must be no court order requiring filing by the original deadline. Failure of any condition invalidates the extension. Payment of at least 90% of the tax shown on the return by the original deadline establishes a presumption for the estimate condition only. Below that level, the taxpayer must prove the estimate was proper. [Tax Facts 2021-1, questions 1–7 and 12](https://files.hawaii.gov/tax/legal/taxfacts/tf2021-1.pdf)

**Filing N-30.** Complete the corporation identity and filing classification, Schedule J and applicable O, P, D and CR schedules. For electronic filing of N-30 use approved software or a tax professional supporting N-30 through Modernized e-File. The software list read covers 2025, so check year and attachment support before submitting. Announcement 2022-07 suspended both mandatory N-30 e-filing and the failure-to-e-file penalty for years beginning on or after January 1, 2022. Confirm any later notice before relying on the suspension. [DOTAX e-services](https://tax.hawaii.gov/eSERVICES/) · [Approved software](https://tax.hawaii.gov/eservices/software/) · [Announcement 2022-07](https://files.hawaii.gov/tax/news/announce/ann22-07.pdf)

Use [Hawaii Tax Online](https://hitax.hawaii.gov/) for the N-201V business income tax payment voucher and payment. Use Quick Links, then Make Payment. For a payment sent with the return, no separate voucher is required. Match the form and tax year, check any mandatory electronic funds transfer notice and keep payment confirmation separately from return acceptance. [N-201V](https://files.hawaii.gov/tax/forms/current/n201v_i.pdf) · [Payment instructions, question 14](https://files.hawaii.gov/tax/legal/taxfacts/tf2021-1.pdf) · [N-30, Payment of Tax and EFT](https://files.hawaii.gov/tax/forms/current/n30ins.pdf)

**Estimates.** For calendar 2026, the standard quarterly dates are April 20, June 20 and September 20, 2026, then January 20, 2027. When a date falls on a weekend or legal holiday the next working day is timely. June 20 falls on Saturday and September 20 on Sunday, so the two adjusted 2026 dates are June 22 and September 21. Pay the full estimate by April 20 or use four equal installments under the ordinary method. Account for withholding or collection at source. [HRS §235-97(a)](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) · [Tax Facts 2020-1, question 7](https://files.hawaii.gov/tax/legal/taxfacts/tf2020-1.pdf) · [2026 calendar](https://files.hawaii.gov/tax/images/CY-2026-DoTax-Calendar-of-Due-Dates.pdf)

For a foreign corporation the Department **may** excuse the estimate and payments if satisfied that less than 15% of its business is attributable to Hawaii. The test treats at least 15% of entire gross income attributable to Hawaii as sufficient to reach the threshold. Confirm relief before omitting payments. [HRS §235-97(a)(5)](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf) · [N-220, page 1](https://files.hawaii.gov/tax/forms/current/n220ins.pdf)

**Underpayment.** Test each installment separately. For an ordinary corporation compare 100% of current tax with 100% of prior tax and use the smaller amount only if a full twelve-month prior return showing positive tax was filed. Otherwise use current tax. A large corporation can use the prior tax only for the first installment, with the shortfall made up in the second under the regular method. Check whether the corporation or its predecessor had at least $1 million of taxable income in any of the three preceding years, excluding net operating and capital loss carrybacks and carryovers for this test. [N-30, line 17](https://files.hawaii.gov/tax/forms/current/n30ins.pdf) · [N-220, box c and lines 4 and 7](https://files.hawaii.gov/tax/forms/current/n220ins.pdf)

Use N-220 to check underpayment and Schedule A for annualized income or adjusted seasonal installments. Attach N-220 even if no penalty is due when either method applies or a large corporation uses prior tax for the first installment. [N-30, line 17](https://files.hawaii.gov/tax/forms/current/n30ins.pdf) · [N-220](https://files.hawaii.gov/tax/forms/current/n220ins.pdf)

**Late returns and payments.** The N-30 instructions specify 5% of tax due per month or part for late filing, capped at 25%. For a timely return, the late-payment penalty is 20% of tax remaining unpaid 60 days after the prescribed due date. Interest on unpaid tax and penalties starts the next calendar day after the prescribed payment date at two-thirds of 1% per month or part. Assess any estimated-tax underpayment separately. [N-30, Penalty and Interest](https://files.hawaii.gov/tax/forms/current/n30ins.pdf) · [HRS §235-97(f)](https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf)

## Completion checklist

- Entity and N-30 obligation established separately from GET and payroll.
- Hawaii modifications, depreciation, losses and any unitary allocation documented.
- Ordinary and eligible alternative calculations compared; credits supported on Schedule CR.
- Final-year form revision, deadlines, estimated payment credits and portal acceptance checked.

## Sources

| Source and scope actually read | URL | Read on |
|---|---|---|
| HRS chapter 235 through December 31, 2025. Filing, state adjustments, rates, sales election, alternative tax and estimates | https://files.hawaii.gov/tax/legal/hrs/hrs_235.pdf | 2026-12-21 |
| Approved Act 35 of 2026, §§2–3 and 7. Hawaii conformity, depreciation, losses and effective date | https://data.capitol.hawaii.gov/sessions/session2026/bills/GM1135_.PDF | 2026-12-21 |
| July 2026 tax outline, page 1. Corporate rate bands and due dates | https://files.hawaii.gov/tax/news/pubs/26outline.pdf | 2026-12-21 |
| N-30 Rev. 2025. Scope, adjustments, schedules, credits, extension, payment and penalties | https://files.hawaii.gov/tax/forms/current/n30ins.pdf | 2026-12-21 |
| N-220 Rev. 2025. Estimated tax, prior return, large corporation test and installment rules | https://files.hawaii.gov/tax/forms/current/n220ins.pdf | 2026-12-21 |
| Tax Facts 2020-1, February 2026 revision. Ordinary estimate threshold and calendar | https://files.hawaii.gov/tax/legal/taxfacts/tf2020-1.pdf | 2026-12-21 |
| 2026 state tax calendar. Holidays and quarterly dates | https://files.hawaii.gov/tax/images/CY-2026-DoTax-Calendar-of-Due-Dates.pdf | 2026-12-21 |
| Announcement 2022-07. N-30 electronic filing and penalty suspension | https://files.hawaii.gov/tax/news/announce/ann22-07.pdf | 2026-12-21 |
| DOTAX e-services. Modernized e-File and payment services | https://tax.hawaii.gov/eSERVICES/ | 2026-12-21 |
| Approved e-file software, tax year 2025. N-30 support | https://tax.hawaii.gov/eservices/software/ | 2026-12-21 |
| GET, business receipts. Separate tax | https://tax.hawaii.gov/get/ | 2026-12-19 |
| N-310 Rev. 2020, General Information and lines 1–3. Corporate election and gross sales calculation | https://files.hawaii.gov/tax/forms/current/n310_i.pdf | 2026-12-21 |
| N-201V Rev. 2025, Purpose of Form. Separate payments | https://files.hawaii.gov/tax/forms/current/n201v_i.pdf | 2026-12-21 |
| Tax Facts 2021-1 revised April 2025. Extension conditions and payment | https://files.hawaii.gov/tax/legal/taxfacts/tf2021-1.pdf | 2026-12-21 |

Not yet confirmed: final 2026 N-30 and N-220 editions, 2026 software availability, N-310 election timing and special eligibility issues, taxpayer-specific elections, contribution and foreign-income adjustments, complete Schedules O/P factors and sourcing, or specialist bank, franchise, REIT and insurance calculations. Check these separately before relying on them.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-21. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `hi-corporate-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/hi-corporate-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
