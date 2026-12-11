---
name: za-provisional-tax
description: Use this skill whenever asked about South African provisional tax (IRP6) for self-employed individuals. Trigger on phrases like "IRP6", "provisional tax", "SARS provisional", "estimated tax South Africa", "first provisional period", "second provisional period", "third provisional", "underestimation penalty", or any question about South African provisional tax obligations for self-employed persons. Covers first period (Aug 31), second period (Feb 28), voluntary third period (Sep 30), underestimation penalties, basic amount rules, and edge cases. ALWAYS read this skill before touching any South African provisional tax work.
version: 2.1
jurisdiction: ZA
tax_year: 2026
tax_year_notes: "2026-27, the 2027 year of assessment (1 March 2026 to 28 February 2027); paragraph 20 transition held"
last_updated: 2026-12-08
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
reviewed_by: "Werner Britz"
reviewed_on: 2026-11-03
tier: 1
domain: income-tax
---

# ZA Provisional Tax

## South Africa Provisional Tax (IRP6) -- Self-Employed Skill v2.1

## 2027 computation controls and legislative transition

**Scope:** ordinary individual year of assessment 2027, 1 March 2026 to 28 February 2027. The original case inputs and historical dates are retained; do not roll a 2024 start/cessation case into 2027 silently.

**Paragraph 20 implementation HELD:** B33-2026 proposes a R1.8 million gateway, with clause 3(2) making only clauses 3(1)(a)/(b) retrospective to years commencing on or after 1 March 2026. SARS still lists it as a Bill. Current enactment and all relevant commencement provisions are unproved. Every R1.8 million branch below is conditional and NON-USABLE for an actual penalty or safe-harbour conclusion.

Late-payment change HELD: B33-2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.

**Payment order.** Let A be normal tax on estimated annual taxable income after the applicable section 6 rebates and section 6A/6B medical credits. First payment: **A/2 − employees' tax for the first six months − qualifying section 6quat credit proved payable by the end of that period**. PAYE is deducted after halving, not before. Second payment: full-year A less eligible full-year PAYE/foreign credit and the first provisional amount actually paid. Section 6quin is not an available current credit. Actual period-specific credits, payment dates, short years and residence splits must be established. [SARS provisional guide, revision 28, section 9](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/GEN-PT-01-G01-Guide-for-Provisional-Tax-External-Guide.pdf#page=7).

**Basic amount.** Paragraph 19(1)(d)/(e) uses the latest preceding assessed year for which the relevant assessment notice was **issued at least 14 days before the estimate is submitted**. Subtract taxable capital gains; the taxable portion of retirement fund lump-sum benefits, withdrawal benefits and severance benefits, subject to the paragraph (eA) gross-income exception; and other paragraph (d) gross-income termination amounts. The escalation trigger is an estimate made **more than 18 months after the end of that assessed year**. Increase the resulting basic amount by **simple 8% per annum from that assessed year end to the end of the target year**, not from the notice date and not compounded. Paragraph 19(1)(c)'s basic-amount minimum applies to the **first-period** estimate unless circumstances justify a lower estimate; the second-period paragraph 20 test is separate. No prior assessment or a prior loss authorises an unsupported nil current-year estimate. [Current Fourth Schedule, paragraphs 19–21](https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf).

**Current printed paragraph 20 and the Bill are separate.** The current consolidation still uses **R1 million**: above it, an estimate below 80% of actual taxable income triggers paragraph 20(1)(a); at or below it, paragraph 20(1)(b) requires an estimate below **both** 90% of actual taxable income **and** the valid basic amount. Meeting either lower-branch estimate limb prevents that underestimation trigger under the current text. It does not prove payment or remove a separate late-payment liability. B33-2026 proposes R1.8 million and a payment-deeming provision; its final enactment and commencement remain unproved here. Do not apply the proposed gateway or deeming rule as enacted law.

**Penalty amount after a trigger.** Under current paragraph 20, compare the tax benchmark (after statutory rebates) with employees' tax and provisional tax **paid by year end**, not tax on the estimate. The lower branch uses the lesser of tax on 90% of actual taxable income and tax on the valid basic amount; the higher branch uses tax on 80% of actual taxable income. Exclude the specified retirement lump-sum/withdrawal and severance benefits. The penalty is 20% of the resulting statutory shortfall. Paragraph 20(2B) reduces it by a paragraph 27(1) penalty for the **second** payment; it is not a blanket offset for every penalty. Paragraph 20(2) permits discretionary full/partial remission for an estimate seriously calculated with relevant factors and no deliberate or negligent understatement. Paragraph 27(1) separately imposes **10% of unpaid provisional tax** when the statutory payment period is missed, under TAA Chapter 15. Actual liability requires payment records, the applicable enacted version and any remission decision.

**Missing estimate and short years.** Subject to the Commissioner's estimate power, paragraph 19(6) deems a nil estimate if none is submitted by four months after year end. This is a penalty exposure, not permission to choose zero. Paragraph 20(2C) allows discretionary remission if the failure was not intended to evade or postpone provisional or normal tax. Paragraph 21(1A) removes the first payment where the **actual year of assessment does not exceed six months**. Starting a business in October does not itself shorten an individual's ordinary March–February assessment year. [Current Fourth Schedule, paragraphs 19–21, 27](https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf).

**Ordinary February-year dates:** first payment 31 August 2026; second payment **26 February 2027**, the preceding business day because 28 February is Sunday; optional top-up date 30 September 2027. Confirm any exceptional assessment period, public holiday or SARS extension before applying these dates. A top-up can reduce interest; it does not rewrite second-period facts or remove a penalty automatically.

**Interest:** Table 1 publishes 10.25% for 1 March–31 August 2026 and **10.50% from 1 September 2026 until a change**; Table 2 publishes section 89quat(4) credit rates 6.25% and **6.50%** for those respective periods. These are distinct tax categories; an old Budget FAQ is not a current rate determination. Establish the actual accrual basis, effective date and all rate periods before quantifying interest. [Table 1](https://www.sars.gov.za/wp-content/uploads/Legal/Rates/Legal-Pub-IRT-01-Interest-Rates-Table-1.pdf); [Table 2](https://www.sars.gov.za/wp-content/uploads/Legal/Rates/Legal-Pub-IRT-02-Interest-Rates-Table-2.pdf).

**Mistakes to avoid -- 8 December 2026:** do not halve PAYE, use 14-month/compound escalation, apply the wrong bracket to R600,000, equate tax on an estimate with payment, or turn a Bill into an enacted penalty.

## Rates and thresholds

> Reviewed against the cited tax authorities by **Werner Britz** on 2026-06-12.
> Items flagged for further clarification are tracked separately and excluded here.
> This block is generated from verified `skill_facts` — edit the facts, not the prose.

### Provisional Tax

- **Country** — South Africa
- **Authority** — SARS
- **Primary legislation** — Income Tax Act 58 of 1962, Fourth Schedule
- **Supporting legislation** — Tax Administration Act 28 of 2011
- **Year of assessment** — 1 March to 28/29 February  _(Income Tax Act s 1, definition)_
- **First period due** — 31 August  _(Fourth Schedule para 21)_
- **Second period due** — 28/29 February  _(Fourth Schedule para 21)_
- **Third period (voluntary)** — 30 September  _(Fourth Schedule para 23A)_
- **Underestimation threshold (<= R1M)** — The AND logic in the skill is correct as a description of the penalty TRIGGER. Para 20(1)(b) imposes the penalty only where BOTH conditions are breached: estimate < 90% of actual AND estimate < basic amount. To AVOID penalty, the taxpayer needs EITHER condition met. In practice, estimating at least the valid basic amount meets one lower-branch limb and the 90% rule is largely irrelevant - it only matters where the taxpayer deliberately estimates BELOW the basic amount (for instance, a genuine drop in income from prior year) and needs a fallback. Two corrections remain: (1) threshold moves from R1m to R1.8m [PROPOSED; gateway held] for years of assessment commencing on or after 1 March 2026 (Budget 2026); (2) the skill's phrasing "90% of actual AND >= basic amount" is ambiguous - it reads as a single composite test where the >= sign attaches to the basic amount. Clearer rewrite: "Penalty applies if estimate < 90% of actual income AND estimate < basic amount. To avoid penalty: estimate >= basic amount (safe harbour), or estimate >= 90% of actual."  _(Fourth Schedule para 20(1)(b); SARS Budget 2026 Tax Guide; SARS Guide to Provisional Tax; SARS IN 1 (Provisional Tax Estimates))_
- **Underestimation threshold (> R1M)** — Threshold raised to R1.8m [PROPOSED; gateway held] for years of assessment commencing on or after 1 March 2026. Above the threshold, no basic-amount safe harbour: the estimate must be at least 80% of actual to avoid penalty. Para 20(1)(a) applies.  _(Fourth Schedule para 20(1)(a); SARS Budget 2026 Tax Guide)_
- **Penalty rate** — 20% of shortfall  _(Fourth Schedule para 20)_
- **Interest rate (s89quat)** -- Apply the dated Table 1/Table 2 controls above. 10.25%/6.25% are March–August 2026 figures, not current universal rates; 10.50%/6.50% are the published September rates until changed. Full accrual and category conditions remain required.
- **Tax threshold (under 65, YoA 2027)** -- R99,000 is the published ordinary-year normal-tax threshold, not an automatic exemption from provisional status. Apply the no-business and paragraph 1 exclusion tests.
- **Filing method** — SARS eFiling (IRP6)
- **Currency** — ZAR only

Update after sign-off.

- **Is client a provisional taxpayer?** — Receives income not subject to PAYE?  _(Fourth Schedule para 1)_

- **Prior year taxable income** -- Use the basic-amount control above: eligible latest preceding assessment, statutory exclusions, assessment notice issued at least 14 days before submission, and simple 8% escalation only after the 18-month assessed-year-end gate.

- **PAYE credits?** — Offset against provisional tax  _(Fourth Schedule para 21)_
- **Expected taxable income above R1,000,000?** — R1.8m [PROPOSED; gateway held] from 1 March 2026.  _(Fourth Schedule para 20; SARS Budget 2026)_
- **R-ZA-PROV-1: Tax dispute / objection** — Objections to SARS penalties require qualified tax practitioner review. Escalate.  _(TAA Chapter 9; Dispute Resolution Rules)_
- **R-ZA-PROV-2: Company provisional tax** — This skill covers individuals only. Companies have different rules.  _(Fourth Schedule para 19 and para 20)_
- **NEVER estimate without asking about ALL income sources** — NEVER estimate without asking about ALL income sources
- **NEVER tell a client with income > R1M that basic amount protects them - it does not** — Substantively correct as a rule. Update threshold to R1.8m [PROPOSED; gateway held] from 1 March 2026. Above the threshold, the basic-amount safe harbour does not apply; the only path is to estimate within 80% of actual.  _(Fourth Schedule para 20(1)(a); SARS Budget 2026)_
- **NEVER ignore PAYE credits** — NEVER ignore PAYE credits
- **NEVER confuse underestimation penalty with s89quat interest** — NEVER confuse underestimation penalty with s89quat interest  _(Fourth Schedule para 20; Income Tax Act s 89quat)_
- **NEVER assume third period is mandatory - it is voluntary** — NEVER assume third period is mandatory - it is voluntary  _(Fourth Schedule para 23A)_
- **NEVER present provisional tax as a separate tax - it is a prepayment** — NEVER present provisional tax as a separate tax - it is a prepayment
- **NEVER compute penalties without both estimate AND actual** — NEVER compute penalties without both estimate AND actual
- **NEVER use outdated SARS interest rates** — NEVER use outdated SARS interest rates  _(TAA s 187)_
- **MISSING prohibition: late payment** -- Late-payment change HELD: B33-2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.
- **Self-employed / sole proprietor** — YES  _(Fourth Schedule para 1)_
- **Freelancer / contractor** -- Establish actual business/non-remuneration income and paragraph 1 exclusions; the title alone is insufficient.
- **Rental income recipient** -- Apply paragraph 1 and the no-business/normal-tax-threshold or specified R30,000 tests. Rent above a label-specific threshold is not itself conclusive.
- **Director receiving director's fees** -- Determine executive/non-executive status, residence, common-law employment and the applicable Fourth Schedule/BGR40 conditions. Resident-NED classification and the VAT enterprise/turnover gateway remain held; do not infer provisional status, no PAYE or VAT registration from a fee label alone. Route unresolved current conditions to a partner accountant.
- **Salaried employee ONLY (all PAYE)** -- For the natural-person exclusion in paragraph 1, first require no income from carrying on any business. Then test either total taxable income not exceeding the applicable normal-tax threshold, or taxable income from interest, dividends, foreign dividends, letting fixed property and remuneration from an employer not registered under paragraph 15 not exceeding R30,000. The R30,000 measure is specified taxable income, not gross receipts. Salary or rental labels alone do not establish the full test.
- **Under 65, taxable income <= R95,750** — R99,000 for 2026/27. The threshold matches the income tax threshold.  _(Income Tax Act s 6)_
- **Exemption (additional)** -- For the natural-person exclusion in paragraph 1, first require no income from carrying on any business. Then test either total taxable income not exceeding the applicable normal-tax threshold, or taxable income from interest, dividends, foreign dividends, letting fixed property and remuneration from an employer not registered under paragraph 15 not exceeding R30,000. The R30,000 measure is specified taxable income, not gross receipts. Salary or rental labels alone do not establish the full test.
- **First (IRP6): first 6 months, 31 Aug** -- Compute annual A net of rebates/medical credits, halve A, THEN subtract the full eligible six-month PAYE and period-qualified section 6quat credit. Do not halve PAYE. Ordinary 2027 first date is 31 August 2026.
- **Second (IRP6): full year, 28 Feb** — Refinement: estimate annual taxable income; compute annual tax; less rebates and credits; less PAYE; less first provisional payment. The first-period minimum in paragraph 19(1)(c) and the second-period paragraph 20 trigger are separate; use the current printed/proposed-law controls above.  _(Fourth Schedule para 21(2) and para 19)_
- **Third (voluntary): top-up, 30 Sep** — Avoids interest on underpayment  _(Fourth Schedule para 23A)_
- **Basic amount = prior year's assessed taxable income. Safe harbour benchmark.** -- Use the basic-amount control above: eligible latest preceding assessment, statutory exclusions, assessment notice issued at least 14 days before submission, and simple 8% escalation only after the 18-month assessed-year-end gate.
- **Prior year assessed** — See above. Specifically taxable income EXCLUDING taxable capital gains, retirement lump sums, and severance benefits.  _(Fourth Schedule para 19(1)(d))_
- **No prior assessment** -- Establish the eligible assessment and paragraph 19 conditions. No unsupported nil estimate, safe harbour or penalty follows from this label; unresolved current-law treatment is held.
- **Prior year loss** -- Establish the eligible assessment and paragraph 19 conditions. No unsupported nil estimate, safe harbour or penalty follows from this label; unresolved current-law treatment is held.

Retained assessment-date example: latest assessed YoA 2024 ended February 2024 and notice issued January 2025; estimates considered are YoA 2026 first period (August 2025), YoA 2027 first period (August 2026) and YoA 2028 first period (August 2027). Recompute using the assessed-year-end 18-month gate and simple 8% applicable-year rule above, not a 14-month comparison with January 2024/2025. The earlier categorical no-escalation conclusions are superseded; actual assessment/notice and estimate dates must be established.

- **First period: no underestimation penalty** — Penalty applies only to second period  _(Fourth Schedule para 20)_

- **Threshold <= R1,000,000 (historical branch)** -- If the applicable lower branch is established, both underestimation limbs must fail: estimate below 90% of actual AND below valid basic amount. The current printed threshold is R1m; the proposed R1.8m change remains held. Payment affects a triggered shortfall and separate late-payment liability.
- **Threshold > R1,000,000** — Threshold R1.8m [PROPOSED; gateway held] from 1 March 2026. Para 20(1)(a): estimate must be at least 80% of actual to avoid penalty. No basic-amount safe harbour above the threshold.  _(Fourth Schedule para 20(1)(a); SARS Budget 2026)_
- **Safe harbour <= R1M (historical branch)** -- The current printed lower branch is at or below R1m. A valid estimate meeting either the basic-amount limb or the 90% limb prevents that underestimation trigger. Confirm final B33 implementation before extending the lower branch to R1.8m; separate late-payment rules still apply.
- **Safe harbour > R1M** — Threshold R1.8m [PROPOSED; gateway held]. Above this, no basic-amount safe harbour; estimate must be at least 80% of actual.  _(Fourth Schedule para 20(1)(a); SARS Budget 2026)_
- **Penalty calculation: 20% x (tax on 80% of actual - tax on estimated)** -- Apply the statutory benchmark less actual qualifying payments/credits, with the paragraph 20 gateway held pending operative-law confirmation. Do not substitute tax on the estimate for actual tax paid; apply offsets/remission separately.

- **Effect: reduces interest, NOT the underestimation penalty** —   _(Fourth Schedule para 20)_
- **s89quat interest rate ~10.75% p.a. (verify current)** -- Apply the dated Table 1/Table 2 controls above. 10.25%/6.25% are March–August 2026 figures, not current universal rates; 10.50%/6.50% are the published September rates until changed. Full accrual and category conditions remain required.
- **Registration** -- A separate provisional-tax registration is not required; establish paragraph 1 status and activate/request the correct IRP6 periods. Automatic creation of every eFiling period is not proved.
- **Payment calculation formula** -- First = A/2 less full eligible first-period PAYE and qualifying section 6quat credit; second = annual A less eligible annual credits and first provisional tax actually paid; optional top-up = remaining actual liability after eligible payments/credits. A is annual normal tax net of applicable rebates/medical credits. Apply the payment-order control above.

No prior eligible assessment/basic amount is established on these facts. Verify paragraph 19 and the actual record; do not infer a nil estimate, valid safe harbour or penalty. Estimate the full year reasonably and refer any unresolved gateway.

Retained R1,050,000 case: the R1.8m proposal would change its branch compared with the older R1m gateway. Do not recast its inputs or award safe-harbour protection before proving the operative law, valid basic amount and actual payments. The separate R1,900,000 illustration has an 80% comparison amount of R1,520,000; this arithmetic does not establish its legal branch.

No prior eligible assessment/basic amount is established on these facts. Verify paragraph 19 and the actual record; do not infer a nil estimate, valid safe harbour or penalty. Estimate the full year reasonably and refer any unresolved gateway.

Retained R1.2m mixed-income case: PAYE on salary does not itself settle provisional status. Determine paragraph 1 status and eligible credits; the R1.8m proposal changes the possible penalty branch, so actual safe-harbour treatment is NON-USABLE until operative law and a valid basic amount are proved.

Retained R400k basic / R350k estimate / R700k actual illustration: conditional lower-branch comparisons are R400k and R630k. Both triggers would fail on those estimates, but a penalty also requires operative law and actual payments/credits. R450k was not the original basic amount and must not replace R400k.

Realises in August that second estimate too low. Third payment by Sep 30 reduces interest but not penalty. (Fourth Schedule para 20; Income Tax Act s 89quat)

Started business October 2024. Establish the actual assessment year and provisional status. A business start alone does not satisfy the paragraph 21(1A) six-month assessment-year exception; assess first and second periods separately. (Fourth Schedule para 21)

Closes business November 2024. Still files second provisional by Feb 28. (Fourth Schedule para 21)

EC9 (retained): property gain R500k and originally stated taxable capital gain R200k. Forty-percent inclusion explains R200k only if R500k is the relevant net amount after applicable exclusions/losses; a bare disposal gain is insufficient. Include the correctly determined taxable capital gain in the current estimate and exclude it from the basic amount. The ordinary-year 2027 annual exclusion is R50,000 under the temporary Budget mechanism described in za-capital-gains; its separate short-year aggregate hold remains.

EC10 (suggested): client receives a retirement lump sum mid-year. The lump sum is taxed separately under the retirement fund lump sum tables (not at marginal rates) and EXCLUDED from the basic amount and from the provisional tax estimate base. (Fourth Schedule para 19; Income Tax Act Second Schedule)

Late-payment change HELD: B33-2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.

Tier T2 format with client, situation, issue, options, recommended, action required

Tier T3 format for outside scope

Corrected 2026/27 R600,000 illustration: gross normal tax = R125,599 + 36% x (R600,000 − R530,200) = R150,727; under-65 primary rebate R17,820 gives R132,907; first half with no PAYE/other credits = R66,453.50. Age/credit assumptions are explicit, not facts added to the original client input.

Retained R500k basic / R500k estimate / R700k actual case: equality meets a valid basic-amount limb if the lower branch applies. A final no-penalty outcome is held pending the operative gateway and actual timely-payment facts.

Under-threshold retained example inputs: actual R800,000, basic amount R400,000 and estimate R350,000. If the lower branch legally applies, both triggers are tested; the benchmark is the LESSER of tax on R720,000 and tax on R400,000. Subtract eligible actual payments/credits by the deadline, not tax on R350,000 merely because that was estimated. Actual liability remains held without the operative gateway and payment facts.

Retained R2m actual / R1.5m estimate / R1.2m basic case: conditional higher-branch benchmark income is R1.6m (80% of R2m). Do not substitute tax on the R1.5m estimate for actual payments. No recasting to a different basic amount or unconditional penalty is permitted.

Second R500k. Actual R800k. Third R100k by Sep 30. Reduces interest, not penalty.

Retained R1.2m mixed-income case: PAYE on salary does not itself settle provisional status. Determine paragraph 1 status and eligible credits; the R1.8m proposal changes the possible penalty branch, so actual safe-harbour treatment is NON-USABLE until operative law and a valid basic amount are proved.

No prior eligible assessment/basic amount is established on these facts. Verify paragraph 19 and the actual record; do not infer a nil estimate, valid safe harbour or penalty. Estimate the full year reasonably and refer any unresolved gateway.

Late-payment change HELD: B33-2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.

The disclaimer template references "CPA, EA, tax attorney" - these are US/general qualifications. For a SA skill, the wording should be "registered tax practitioner (SAIT/SAICA), CA(SA), or registered legal practitioner".

## Section 1 -- Quick reference

**Section 1 -- Quick reference table**

| Field | Value |
| --- | --- |
| Country | South Africa |
| Authority | SARS (South African Revenue Service) |
| Primary legislation | Income Tax Act 58 of 1962, Fourth Schedule |
| Supporting legislation | Tax Administration Act 28 of 2011 |
| Year of assessment | 1 March to 28/29 February |
| First period due | 31 August |
| Second period due | Ordinary year end, adjusted to preceding business day; YoA 2027: 26 February 2027 [Source](https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf) |
| Third period (voluntary) | 30 September |
| Underestimation threshold (conditional lower branch; implementation held) | Trigger requires estimate below BOTH 90% of actual and the valid basic amount; protection can follow EITHER satisfied limb, subject to the applicable enacted estimate rules; payment and late-payment liabilities are separate [Source](https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf) |
| Underestimation threshold (> R1,800,000 [PROPOSED; gateway held]) | 80% of actual (no safe harbour) [Source](https://www.sars.gov.za/wp-content/uploads/Legal/Bills/Legal-LPrep-Bills-2026-02-Tax-Administration-Laws-Amendment-Bill-B33%E2%80%942026-21-October-2026.pdf) |
| Penalty rate | 20% of shortfall |
| Interest rate (s89quat) | Dated-category method above: published September 2026 rates 10.50% Table 1 / 6.50% Table 2 until changed; actual interest held [Source](https://www.sars.gov.za/wp-content/uploads/Legal/Rates/Legal-Pub-IRT-01-Interest-Rates-Table-1.pdf) |
| Tax threshold (under 65, YoA 2027) | R99,000 [Source](https://www.sars.gov.za/tax-rates/income-tax/rates-of-tax-for-individuals/) |
| Filing method | SARS eFiling (IRP6) |
| Currency | ZAR only |
| Contributor | Open Accountants |
| Validated by | Werner Britz CA(SA), Spurwing CFO |
| Validation date | May 2026 |

## Section 2 -- Required inputs and refusal catalogue

### Required inputs

- **Required inputs list** — Before computing, you MUST obtain: 1. Is client a provisional taxpayer? -- receives income not subject to PAYE? 2. Year of assessment 3. Prior year taxable income -- determines "basic amount" 4. Estimated current year taxable income 5. PAYE credits? -- offset against provisional tax 6. Expected taxable income above R1,800,000 [PROPOSED; gateway held]? -- different threshold

### Refusal catalogue

- **R-ZA-PROV-1 -- Tax dispute / objection** — Trigger: client wants to object to SARS penalty. Message: "Objections to SARS penalties require qualified tax practitioner review. Escalate."
- **R-ZA-PROV-2 -- Company provisional tax** — Trigger: question about company (not individual) provisional tax. Message: "This skill covers individuals only. Companies have different rules."

### Prohibitions

- **Prohibitions list** -- Obtain all income and actual payments/credits; use the applicable enacted gateway; never treat a Bill as law, halve PAYE, confuse penalties with interest, assume a compulsory third payment, or promise a late-payment outcome without the operative conditions.

## Section 3 -- Who is a provisional taxpayer

- **Legislation** — ITA Fourth Schedule, paragraph 1  _(ITA Fourth Schedule, paragraph 1)_

**Who is a provisional taxpayer table**

| Category | Provisional taxpayer? |
| --- | --- |
| Self-employed / sole proprietor | YES |
| Freelancer / contractor | Establish actual business/non-remuneration income and paragraph 1 exclusions; the title alone is insufficient [Source](https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf) |
| Rental income recipient | Test the paragraph 1 no-business and specified-taxable-income exclusions; not a blanket yes above the normal-tax threshold [Source](https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf) |
| Non-executive director fees | Establish residence, BGR 40 scope and actual relationship; non-resident and voluntary-withholding branches need separate checks [Source](https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf) |
| Executive director (salary + director fees, PAYE deducted) | NO (not solely on account of director fees) |
| Salaried employee ONLY (all PAYE) | NO |
| Under 65, taxable income <= R99,000 | Not automatic: confirm no-business and paragraph 1 exclusion conditions [Source](https://www.sars.gov.za/tax-rates/income-tax/rates-of-tax-for-individuals/) |

- **Natural-person exclusion (paragraph 1)** -- For the natural-person exclusion in paragraph 1, first require no income from carrying on any business. Then test either total taxable income not exceeding the applicable normal-tax threshold, or taxable income from interest, dividends, foreign dividends, letting fixed property and remuneration from an employer not registered under paragraph 15 not exceeding R30,000. The R30,000 measure is specified taxable income, not gross receipts. Salary or rental labels alone do not establish the full test.

## Section 4 -- Payment periods, basic amount, and estimation

### Payment periods

**Payment periods table**

| Period | Covers | Due date | Requirement |
| --- | --- | --- | --- |
| First (IRP6) | First 6 months | 31 August | Estimate full year; pay half of estimated tax |
| Second (IRP6) | Full year | 26 February 2027 for ordinary YoA 2027 | Estimate full year; pay balance; preceding-business-day rule [Source](https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf) |
| Third (voluntary) | Top-up | 30 September | Avoids interest on underpayment |

### Basic amount

- **Basic amount definition** -- Apply the full paragraph 19(1)(d)/(e) conditions above, including the notice issue date, all statutory exclusions and the 18-month/simple escalation rule. The first-period minimum and second-period estimate protection are separate.
- **18-month escalation rule** -- Apply the basic-amount control above. Measure from the assessed year end, distinguish notice timing, and use simple 8% per applicable year; no compounding or 14-month notice-age test.

**Basic amount table**

| Situation | Basic amount |
| --- | --- |
| Prior year assessed | Prior year taxable income (excl. capital gains, retirement lump sums, severance) |
| No prior assessment | Current paragraph 19 treatment held; establish actual eligible assessment and estimate reasonably. No unsupported nil estimate or safe harbour [Source](https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf) |
| Prior year loss | Current paragraph 19 treatment held; establish actual eligible assessment and current estimate. Loss label alone grants no safe harbour [Source](https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf) |
| Estimate more than 18 months after the eligible assessed year end | Simple 8% per applicable year; first establish the notice and exclusions [Source](https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf) |

### Estimation rules

- **First period penalty rule** — First period: no underestimation penalty (penalty applies only to second period).
- **Second period accuracy thresholds** — Second period: accuracy thresholds apply (see Section 5).

## Section 5 -- Underestimation penalties

- **Legislation** — ITA Fourth Schedule, paragraph 20  _(ITA Fourth Schedule, paragraph 20)_

### Thresholds

**Thresholds table**

| Taxable income | Penalty trigger |
| --- | --- |
| <= R1,800,000 [PROPOSED; gateway held] | If estimate < 90% of actual AND estimate < basic amount [Source](https://www.sars.gov.za/wp-content/uploads/Legal/Bills/Legal-LPrep-Bills-2026-02-Tax-Administration-Laws-Amendment-Bill-B33%E2%80%942026-21-October-2026.pdf) |
| > R1,800,000 [PROPOSED; gateway held] | If estimate < 80% of actual [Source](https://www.sars.gov.za/wp-content/uploads/Legal/Bills/Legal-LPrep-Bills-2026-02-Tax-Administration-Laws-Amendment-Bill-B33%E2%80%942026-21-October-2026.pdf) |

### Safe harbour

**Safe harbour table**

| Income | Safe harbour |
| --- | --- |
| <= R1.8M [PROPOSED; gateway held] | Valid basic-amount limb only if the lower branch legally applies; confirm the applicable enacted estimate rules; payments affect a triggered shortfall and separate late-payment liability [Source](https://www.sars.gov.za/wp-content/uploads/Legal/Bills/Legal-LPrep-Bills-2026-02-Tax-Administration-Laws-Amendment-Bill-B33%E2%80%942026-21-October-2026.pdf) |
| > R1.8M [PROPOSED; gateway held] | No safe harbour -- must estimate within 80% [Source](https://www.sars.gov.za/wp-content/uploads/Legal/Bills/Legal-LPrep-Bills-2026-02-Tax-Administration-Laws-Amendment-Bill-B33%E2%80%942026-21-October-2026.pdf) |

### Penalty calculation

- **Penalty calculation <= R1.8M [PROPOSED; gateway held]** -- Apply the statutory benchmark less actual qualifying payments/credits, with the paragraph 20 gateway held pending operative-law confirmation. Do not substitute tax on the estimate for actual tax paid; apply offsets/remission separately.
- **Penalty calculation > R1.8M [PROPOSED; gateway held]** -- Apply the statutory benchmark less actual qualifying payments/credits, with the paragraph 20 gateway held pending operative-law confirmation. Do not substitute tax on the estimate for actual tax paid; apply offsets/remission separately.
- **Late payment note** -- Late-payment change HELD: B33-2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.

## Section 6 -- Third period and interest

### Third provisional payment (voluntary)

**Third provisional payment table**

| Item | Detail |
| --- | --- |
| Due | 30 September |
| Purpose | Reduce s89quat interest |
| Mandatory? | NO |
| Effect | Reduces interest, NOT the underestimation penalty |

### Interest on underpayment (s89quat)

- **Interest rate on underpayment** -- Apply the dated Table 1/Table 2 controls above. 10.25%/6.25% are March–August 2026 figures, not current universal rates; 10.50%/6.50% are the published September rates until changed. Full accrual and category conditions remain required.

## Section 7 -- Registration, filing, and payment calculation

### Registration

- **Registration rule** -- Provisional status follows the legal definition; separate registration is not required merely to acquire that status. Ensure the correct IRP6 is available/requested and filed; do not assume that a missing profile tile removes liability.

### Payment calculation

- **Payment calculation formula** -- First = A/2 less full eligible first-period PAYE and qualifying section 6quat credit; second = annual A less eligible annual credits and first provisional tax actually paid; optional top-up = remaining actual liability after eligible payments/credits. A is annual normal tax net of applicable rebates/medical credits. Apply the payment-order control above.

## Section 8 -- Edge case registry

### EC1 -- New self-employed, no prior assessment

Situation: First year, no basic amount.
No prior eligible assessment/basic amount is established on these facts. Verify paragraph 19 and the actual record; do not infer a nil estimate, valid safe harbour or penalty. Estimate the full year reasonably and refer any unresolved gateway.

### EC2 -- Just above R1.8M [PROPOSED; gateway held]

Situation: Actual R1,900,000.
Resolution: conditional higher-branch comparison is R1,520,000 (80% of R1,900,000). The legal gateway and actual payment conditions remain held; no actual penalty or protection is established.

### EC3 -- Loss year followed by profit

Situation: Prior year loss, current R500,000.
No prior eligible assessment/basic amount is established on these facts. Verify paragraph 19 and the actual record; do not infer a nil estimate, valid safe harbour or penalty. Estimate the full year reasonably and refer any unresolved gateway.

### EC4 -- Employee with side income (below R1.8M [PROPOSED; gateway held])

Situation: Salary R800,000 + freelance R400,000 = R1,200,000.
Resolution: establish provisional status for the freelance business and credit eligible PAYE. The R1.8m proposal would change the branch; do not assert a safe harbour without current operative law, valid basic amount and payment facts.

### EC5 -- Underestimation below R1.8M [PROPOSED; gateway held]

Situation: Basic amount R400,000, estimate R350,000, actual R700,000.
Resolution: if the lower branch applies, R350,000 is below both R400,000 and 90% x R700,000 = R630,000. Liability still depends on operative law and actual timely payments/credits. A R400,000 estimate alone does not prove tax was paid.

### EC6 -- Third period timing

Situation: Realizes in August that second estimate too low.
Resolution: Third payment by Sep 30 reduces interest but not penalty.

### EC7 -- Mid-year commencement

Situation: Started business October 2024.
Resolution: establish provisional status and the actual assessment period. An October business start alone does not create a short assessment year or erase a first-period duty. Paragraph 21(1A) removes the first payment only if the actual assessment year is no longer than six months; the second-period obligation is separate.

### EC8 -- Cessation mid-year

Situation: Closes business November 2024.
Resolution: Still files second provisional by February 28.

### EC9 -- Capital gain in current year

Situation: Client sells property mid-year with R500,000 capital gain. Taxable capital gain (40% inclusion = R200,000).
Resolution: retain the stated R200,000 taxable amount as a case assumption, not proof that a R500,000 disposal gain always yields it. Establish exclusions/losses and current implementation first. Include correctly computed taxable capital gain in the estimate; exclude taxable capital gains from the basic amount.

### EC10 -- Late payment penalty

Situation: Estimate within 90% of actual (compliant) but payment one day late.
Late-payment change HELD: B33-2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.

## Section 9 -- Reviewer escalation protocol

When a situation requires reviewer judgement:

```
REVIEWER FLAG
Tier: T2
Client: [name]
Situation: [description]
Issue: [what is ambiguous]
Options: [possible treatments]
Recommended: [most likely correct treatment and why]
Action Required: Qualified tax practitioner must confirm before advising client.
```

When a situation is outside skill scope:

```
ESCALATION REQUIRED
Tier: T3
Client: [name]
Situation: [description]
Issue: [outside skill scope]
Action Required: Do not advise. Refer to qualified tax practitioner. Document gap.
```

## Section 10 -- Test suite

### Test 1 -- Standard first period (2026/27 rates)

Input: Estimated annual taxable income R600,000. No PAYE.
Expected output: conditional on an under-65 taxpayer and no medical/foreign credits, gross R150,727 = R125,599 + 36% x (R600,000 − R530,200); less R17,820 primary rebate = R132,907; first period with the stated no PAYE = R66,453.50. Without the missing age/credit facts, hold the actual payment.

### Test 2 -- Second period, basic amount safe harbour

Input: Prior year R500,000. Actual R700,000. Estimate = R500,000.
Expected output: equality with a valid R500,000 basic amount meets that limb if the lower branch legally applies. Under the current printed lower branch, a valid estimate equal to the valid basic amount prevents the underestimation trigger. This does not certify timely payment or clear separate late-payment penalties.

### Test 3 -- Second period penalty (below R1.8M [PROPOSED; gateway held])

Input: Basic amount R400,000. Estimate R350,000. Actual R800,000.
Expected output: test both lower-branch conditions if that branch legally applies. Tax benchmark is the lesser of tax on basic R400,000 and tax on 90% of actual R720,000; subtract actual eligible PAYE/provisional credits. R350,000 is an estimate, not proof of payment. No actual penalty can be awarded without the operative gateway and actual-credit facts.

### Test 4 -- Above R1.8M [PROPOSED; gateway held], no safe harbour

Input: Actual R2,000,000. Estimate R1,500,000. Basic amount R1,200,000.
Expected output: conditional higher branch benchmark is 80% x R2,000,000 = R1,600,000; estimate R1,500,000 is lower. Penalty base uses tax on R1,600,000 less actual eligible payments/credits, not automatically tax on R1,500,000. Gateway, payment facts, offsets and remission remain to be proved.

### Test 5 -- Third period reducing interest

Input: Second estimate R500,000. Actual R800,000. Third payment R100,000 by Sep 30.
Expected output: Third reduces interest, not penalty.

### Test 6 -- Employee with side income (below R1.8M [PROPOSED; gateway held])

Input: Salary R900,000 (PAYE) + freelance R300,000 = R1,200,000.
Resolution: establish provisional status for the freelance business and credit eligible PAYE. The R1.8m proposal would change the branch; do not assert a safe harbour without current operative law, valid basic amount and payment facts.

### Test 7 -- New taxpayer

Input: First year. No prior. Estimated R400,000.
No prior eligible assessment/basic amount is established on these facts. Verify paragraph 19 and the actual record; do not infer a nil estimate, valid safe harbour or penalty. Estimate the full year reasonably and refer any unresolved gateway.

### Test 8 -- Late payment penalty

Input: Estimate R700,000. Actual R750,000 (estimate within 90%). Payment submitted one day after due date.
Late-payment change HELD: B33-2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.


## Checked computation controls

These synthetic controls check the corrected operation order and the stated conditional rate assumption. They do not supply missing age/credit facts or legal paragraph 20 commencement.

```oa-check
name: First-period PAYE is deducted after halving annual net normal tax
inputs:
  annual_net_normal_tax: 100000
  six_month_paye: 20000
steps:
  - first_payment: annual_net_normal_tax / 2 - six_month_paye
expected:
  first_payment: 30000
```

```oa-check
name: Conditional 2027 R600000 under-65 no-credit first payment
inputs:
  estimated_taxable_income: 600000
  band_floor: 530200
  band_base: 125599
  band_rate: 0.36
  primary_rebate: 17820
steps:
  - gross_normal_tax: band_base + (estimated_taxable_income - band_floor) * band_rate
  - annual_net_tax: gross_normal_tax - primary_rebate
  - first_payment_no_credits: annual_net_tax / 2
expected:
  gross_normal_tax: 150727
  annual_net_tax: 132907
  first_payment_no_credits: 66453.50
```

## Sources

- 2026-12-08: Current SARS-linked Income Tax Act consolidation (header Government Gazette 55220, 19 August 2026), Fourth Schedule paragraph 1 provisional-taxpayer definition and paragraphs 19–21, 23, 23A and 27 actually read on 8 December 2026: https://sars.mylexisnexis.co.za/#/content-view;domainId=xq9kf

- 2026-12-08: SARS Guide for Provisional Tax revision 28, effective 16 October 2026: completed 22 November selected-section proof reused; 8 December targeted actual sections 2, 5, 9 and 10 read for missing literal provenance. Its cover/date does not cure its internal 29 February 2027 typo, unreconciled proposed R1.8 million transition or historical example defects: https://www.sars.gov.za/wp-content/uploads/Ops/Guides/GEN-PT-01-G01-Guide-for-Provisional-Tax-External-Guide.pdf
- 2026-12-08: Introduced B33-2026, clause 3 threshold/payment provisions, application and general commencement; actual targeted text read 22 November and 8 December 2026, no final enactment established on the SARS register: https://www.sars.gov.za/wp-content/uploads/Legal/Bills/Legal-LPrep-Bills-2026-02-Tax-Administration-Laws-Amendment-Bill-B33%E2%80%942026-21-October-2026.pdf
- 2026-12-08: SARS Bills register, actual status rows read 8 December 2026: https://www.sars.gov.za/legal-counsel/preparation-of-legislation/bills/
- 2026-12-08: SARS Interest Rates Tables 1 and 2, September 2026, actual current-document rate rows and applicability read 8 December 2026: https://www.sars.gov.za/wp-content/uploads/Legal/Rates/Legal-Pub-IRT-01-Interest-Rates-Table-1.pdf ; https://www.sars.gov.za/wp-content/uploads/Legal/Rates/Legal-Pub-IRT-02-Interest-Rates-Table-2.pdf
- Completed 26 November za-income-tax-tables claims T005/T009–T015/T030–T042/T052–T056 reused for unchanged 2027 ordinary-year brackets, temporary-rate mechanism, rebates and payment-order/deadline proof. No new annual-rate verification or accountant approval is inferred.
- Completed 22 November 78-group provisional examination and source receipts reused for IN 1, BGR 40/41 and unchanged bounded principles. The current Fourth Schedule paragraph 1 definition of provisional taxpayer and paragraphs 19–21, 23, 23A and 27 were actually read on 8 December 2026; no entire Act or personal payment/penalty award.

Not yet confirmed: final B33 enactment/commencements and the operative paragraph 20 gateway, actual basic-amount assessment records, unresolved no-prior-assessment/loss edge cases, individual NED classification, full interest/penalty accrual and actual taxpayer credits/payments. Every dependent actual outcome is NON-USABLE until those facts and legal conditions are established. Check this point with one of our partner accountants.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a registered tax practitioner, CA(SA), or registered legal practitioner) before filing or acting upon.
