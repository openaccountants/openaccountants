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

**Paragraph 20 implementation HELD:** B33—2026 proposes a R1.8 million gateway, with clause 3(2) making only clauses 3(1)(a)/(b) retrospective to years commencing on or after 1 March 2026. SARS still lists it as a Bill. Current enactment and all relevant commencement provisions are unproved. Every R1.8 million branch below is conditional and NON-USABLE for an actual penalty or safe-harbour conclusion.

Late-payment change HELD: B33—2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.

**Payment order.** Let A be normal tax on estimated annual taxable income after the applicable section 6 rebates and section 6A/6B medical credits. First payment: **A/2 − employees' tax for the first six months − qualifying section 6quat credit proved payable by the end of that period**. PAYE is deducted after halving, not before. Second payment: full-year A less eligible full-year PAYE/foreign credit and the first provisional amount actually paid. Section 6quin is not an available current credit. Actual period-specific credits, payment dates, short years and residence splits must be established. [SARS provisional guide, revision 28, section 9](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/GEN-PT-01-G01-Guide-for-Provisional-Tax-External-Guide.pdf#page=7).

**Basic amount.** Use the eligible latest preceding assessed year, the notice-availability/14-day condition and statutory exclusions. The escalation trigger is an estimate made **more than 18 months after the end of that assessed year**, not an assessment notice 14 months old. Escalation is **simple 8% per applicable year**, not compounding; the SARS illustration is R195,000 + R195,000 x 8% x 4 = R257,400. The notice's issue date and assessed year's end are different inputs. A first year or prior loss is not a licence for an unsupported nil estimate. [SARS guide section 5](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/GEN-PT-01-G01-Guide-for-Provisional-Tax-External-Guide.pdf#page=5).

**Penalty payment base.** Once the applicable paragraph 20 gateway and trigger are proved, the percentage penalty compares the statutory tax benchmark with qualifying PAYE/provisional tax **actually paid by the deadline**, not automatically with tax on the submitted estimate. The lower-income branch uses the lesser of the tax on 90% of actual taxable income and tax on the valid basic amount; the higher branch uses tax on 80% of actual taxable income. Apply the actual payment-credit, late-payment-offset and remission rules. Neither formula establishes a penalty without the gateway and payment facts. [SARS guide section 14](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/GEN-PT-01-G01-Guide-for-Provisional-Tax-External-Guide.pdf#page=17).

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
- **Underestimation threshold (<= R1M)** — The AND logic in the skill is correct as a description of the penalty TRIGGER. Para 20(1)(b) imposes the penalty only where BOTH conditions are breached: estimate < 90% of actual AND estimate < basic amount. To AVOID penalty, the taxpayer needs EITHER condition met. In practice, paying at least the basic amount is the easy route and the 90% rule is largely irrelevant - it only matters where the taxpayer deliberately estimates BELOW the basic amount (for instance, a genuine drop in income from prior year) and needs a fallback. Two corrections remain: (1) threshold moves from R1m to R1.8m [PROPOSED; gateway held] for years of assessment commencing on or after 1 March 2026 (Budget 2026); (2) the skill's phrasing "90% of actual AND >= basic amount" is ambiguous - it reads as a single composite test where the >= sign attaches to the basic amount. Clearer rewrite: "Penalty applies if estimate < 90% of actual income AND estimate < basic amount. To avoid penalty: estimate >= basic amount (safe harbour), or estimate >= 90% of actual."  _(Fourth Schedule para 20(1)(b); SARS Budget 2026 Tax Guide; SARS Guide to Provisional Tax; SARS IN 1 (Provisional Tax Estimates))_
- **Underestimation threshold (> R1M)** — Threshold raised to R1.8m [PROPOSED; gateway held] for years of assessment commencing on or after 1 March 2026. Above the threshold, no basic-amount safe harbour: the estimate must be at least 80% of actual to avoid penalty. Para 20(1)(a) applies.  _(Fourth Schedule para 20(1)(a); SARS Budget 2026 Tax Guide)_
- **Penalty rate** — 20% of shortfall  _(Fourth Schedule para 20)_
- **Interest rate (s89quat)** -- Apply the dated Table 1/Table 2 controls above. 10.25%/6.25% are March–August 2026 figures, not current universal rates; 10.50%/6.50% are the published September rates until changed. Full accrual and category conditions remain required.
- **Tax threshold (under 65, YoA 2027)** -- R99,000 is the published ordinary-year normal-tax threshold, not an automatic exemption from provisional status. Apply the no-business and paragraph 1 exclusion tests.
- **Filing method** — SARS eFiling (IRP6)
- **Currency** — ZAR only

Update after sign-off.

- **Is client a provisional taxpayer?** — Receives income not subject to PAYE?  _(Fourth Schedule para 1)_

- **Prior year taxable income** -- Use the basic-amount control above: eligible latest preceding assessment, statutory exclusions, 14-day notice condition, and simple 8% escalation only after the 18-month assessed-year-end gate.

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
- **MISSING prohibition: late payment** -- Late-payment change HELD: B33—2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.
- **Self-employed / sole proprietor** — YES  _(Fourth Schedule para 1)_
- **Freelancer / contractor** — YES  _(Fourth Schedule para 1)_
- **Rental income recipient** — YES (if above threshold)  _(Fourth Schedule para 1)_
- **Director receiving director's fees** — Distinction needed. EXECUTIVE directors are common law employees with PAYE deducted from their remuneration - they would fall under the "salaried employee" row and are NOT provisional taxpayers solely on account of director's fees. NON-EXECUTIVE DIRECTORS (NEDs) are different: per BGR 40 (effective 1 June 2017), an NED is not a common law employee, no PAYE is to be deducted on NED fees, and the NED is a provisional taxpayer. Exception: non-resident NEDs - PAYE is compulsory for them under para 2(1A) of the Fourth Schedule. Cross-reference VAT angle: per BGR 41, an NED carrying on an enterprise must register for VAT if NED fees exceed the compulsory threshold (R2.3m from 1 April 2026; previously R1m); voluntary registration available above R120,000. This is an often-overlooked compliance trap - NEDs on multiple boards easily exceed the threshold without realising.  _(Fourth Schedule para 1 and para 2(1A); SARS BGR 40 (10 February 2017); SARS BGR 41 (Issue 2, 4 May 2017); SARS FAQs on BGRs 40 and 41)_
- **Salaried employee ONLY (all PAYE)** -- The provisional-taxpayer exclusion is in paragraph 1: first require no income from carrying on a business, then test the relevant normal-tax threshold OR the specified taxable-income R30,000 alternative. A salary, rental label or gross receipt alone does not settle it.
- **Under 65, taxable income <= R95,750** — R99,000 for 2026/27. The threshold matches the income tax threshold.  _(Income Tax Act s 6)_
- **Exemption (additional)** -- The provisional-taxpayer exclusion is in paragraph 1: first require no income from carrying on a business, then test the relevant normal-tax threshold OR the specified taxable-income R30,000 alternative. A salary, rental label or gross receipt alone does not settle it.
- **First (IRP6): first 6 months, 31 Aug** -- Compute annual A net of rebates/medical credits, halve A, THEN subtract the full eligible six-month PAYE and period-qualified section 6quat credit. Do not halve PAYE. Ordinary 2027 first date is 31 August 2026.
- **Second (IRP6): full year, 28 Feb** — Refinement: estimate annual taxable income; compute annual tax; less rebates and credits; less PAYE; less first provisional payment. The estimate at second period must comply with para 19 (basic amount or full-year estimate) to avoid penalty.  _(Fourth Schedule para 21(2) and para 19)_
- **Third (voluntary): top-up, 30 Sep** — Avoids interest on underpayment  _(Fourth Schedule para 23A)_
- **Basic amount = prior year's assessed taxable income. Safe harbour benchmark.** -- Use the basic-amount control above: eligible latest preceding assessment, statutory exclusions, 14-day notice condition, and simple 8% escalation only after the 18-month assessed-year-end gate.
- **Prior year assessed** — See above. Specifically taxable income EXCLUDING taxable capital gains, retirement lump sums, and severance benefits.  _(Fourth Schedule para 19(1)(d))_
- **No prior assessment** -- Establish the eligible assessment and paragraph 19 conditions. No unsupported nil estimate, safe harbour or penalty follows from this label; unresolved current-law treatment is held.
- **Prior year loss** -- Establish the eligible assessment and paragraph 19 conditions. No unsupported nil estimate, safe harbour or penalty follows from this label; unresolved current-law treatment is held.

Retained assessment-date example: latest assessed YoA 2024 ended February 2024 and notice issued January 2025; estimates considered are YoA 2026 first period (August 2025), YoA 2027 first period (August 2026) and YoA 2028 first period (August 2027). Recompute using the assessed-year-end 18-month gate and simple 8% applicable-year rule above, not a 14-month comparison with January 2024/2025. The earlier categorical no-escalation conclusions are superseded; actual assessment/notice and estimate dates must be established.

- **First period: no underestimation penalty** — Penalty applies only to second period  _(Fourth Schedule para 20)_

- **Threshold <= R1,000,000** — AND logic in skill is correct - both conditions must breach for penalty to trigger. Below R1.8m [PROPOSED; gateway held] (new threshold from 1 March 2026), penalty applies under para 20(1)(b) where estimate < 90% of actual AND estimate < basic amount. To avoid penalty: estimate >= basic amount (the practical safe harbour) OR estimate >= 90% of actual. The basic amount route is so much easier that the 90% rule is in practice a fallback for cases where the taxpayer intentionally estimates below basic (genuine drop in income, business cessation, illness, etc.).  _(Fourth Schedule para 20(1)(b); SARS IN 1; SARS Budget 2026)_
- **Threshold > R1,000,000** — Threshold R1.8m [PROPOSED; gateway held] from 1 March 2026. Para 20(1)(a): estimate must be at least 80% of actual to avoid penalty. No basic-amount safe harbour above the threshold.  _(Fourth Schedule para 20(1)(a); SARS Budget 2026)_
- **Safe harbour <= R1M** — Threshold R1.8m [PROPOSED; gateway held] from 1 March 2026. Substantively correct: estimating at least the basic amount is sufficient to avoid the para 20 underestimation penalty regardless of how much the actual income exceeds the estimate. This is the standard practitioner approach. The 90% of actual fallback exists for cases where the taxpayer reasonably estimates below basic amount (genuine income decline) and needs a second protective threshold.  _(Fourth Schedule para 20(1)(b); SARS Budget 2026)_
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

Started business October 2024. Must file second provisional by Feb 28. Flag for reviewer on first period. (Fourth Schedule para 21)

Closes business November 2024. Still files second provisional by Feb 28. (Fourth Schedule para 21)

EC9 (retained): property gain R500k and originally stated taxable capital gain R200k. Forty-percent inclusion explains R200k only if R500k is the relevant net amount after applicable exclusions/losses; a bare disposal gain is insufficient. Include the correctly determined taxable capital gain in the current estimate and exclude it from the basic amount. The 2027 annual-exclusion implementation hold in za-capital-gains applies.

EC10 (suggested): client receives a retirement lump sum mid-year. The lump sum is taxed separately under the retirement fund lump sum tables (not at marginal rates) and EXCLUDED from the basic amount and from the provisional tax estimate base. (Fourth Schedule para 19; Income Tax Act Second Schedule)

Late-payment change HELD: B33—2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.

Tier T2 format with client, situation, issue, options, recommended, action required

Tier T3 format for outside scope

Corrected 2026/27 R600,000 illustration: gross normal tax = R125,599 + 36% x (R600,000 − R530,200) = R150,727; under-65 primary rebate R17,820 gives R132,907; first half with no PAYE/other credits = R66,453.50. Age/credit assumptions are explicit, not facts added to the original client input.

Retained R500k basic / R500k estimate / R700k actual case: equality meets a valid basic-amount limb if the lower branch applies. A final no-penalty outcome is held pending the operative gateway and actual timely-payment facts.

Under-threshold retained example inputs: actual R800,000, basic amount R400,000 and estimate R350,000. If the lower branch legally applies, both triggers are tested; the benchmark is the LESSER of tax on R720,000 and tax on R400,000. Subtract eligible actual payments/credits by the deadline, not tax on R350,000 merely because that was estimated. Actual liability remains held without the operative gateway and payment facts.

Retained R2m actual / R1.5m estimate / R1.2m basic case: conditional higher-branch benchmark income is R1.6m (80% of R2m). Do not substitute tax on the R1.5m estimate for actual payments. No recasting to a different basic amount or unconditional penalty is permitted.

Second R500k. Actual R800k. Third R100k by Sep 30. Reduces interest, not penalty.

Retained R1.2m mixed-income case: PAYE on salary does not itself settle provisional status. Determine paragraph 1 status and eligible credits; the R1.8m proposal changes the possible penalty branch, so actual safe-harbour treatment is NON-USABLE until operative law and a valid basic amount are proved.

No prior eligible assessment/basic amount is established on these facts. Verify paragraph 19 and the actual record; do not infer a nil estimate, valid safe harbour or penalty. Estimate the full year reasonably and refer any unresolved gateway.

Late-payment change HELD: B33—2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.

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
| Second period due | Ordinary year end, adjusted to preceding business day; YoA 2027: 26 February 2027 |
| Third period (voluntary) | 30 September |
| Underestimation threshold (conditional lower branch; implementation held) | Trigger requires estimate below BOTH 90% of actual and the valid basic amount; protection can follow EITHER satisfied limb, subject to operative law/payment conditions |
| Underestimation threshold (> R1,800,000 [PROPOSED; gateway held]) | 80% of actual (no safe harbour) |
| Penalty rate | 20% of shortfall |
| Interest rate (s89quat) | Dated-category method above: published September 2026 rates 10.50% Table 1 / 6.50% Table 2 until changed; actual interest held |
| Tax threshold (under 65, 2026) | R99,000 |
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
| Freelancer / contractor | YES |
| Rental income recipient | Test the paragraph 1 no-business and specified-taxable-income exclusions; not a blanket yes above the normal-tax threshold |
| Non-executive director fees | Establish residence, BGR 40 scope and actual relationship; non-resident and voluntary-withholding branches need separate checks |
| Executive director (salary + director fees, PAYE deducted) | NO (not solely on account of director fees) |
| Salaried employee ONLY (all PAYE) | NO |
| Under 65, taxable income <= R99,000 | Not automatic: confirm no-business and paragraph 1 exclusion conditions |

- **Exemption (para 18)** -- The provisional-taxpayer exclusion is in paragraph 1: first require no income from carrying on a business, then test the relevant normal-tax threshold OR the specified taxable-income R30,000 alternative. A salary, rental label or gross receipt alone does not settle it.

## Section 4 -- Payment periods, basic amount, and estimation

### Payment periods

**Payment periods table**

| Period | Covers | Due date | Requirement |
| --- | --- | --- | --- |
| First (IRP6) | First 6 months | 31 August | Estimate full year; pay half of estimated tax |
| Second (IRP6) | Full year | 26 February 2027 for ordinary YoA 2027 | Estimate full year; pay balance; preceding-business-day rule |
| Third (voluntary) | Top-up | 30 September | Avoids interest on underpayment |

### Basic amount

- **Basic amount definition** — The "basic amount" = taxable income per the latest preceding ASSESSMENT, EXCLUDING taxable capital gains, retirement lump sums, and severance benefits. Safe harbour benchmark for underestimation.
- **18-month escalation rule** -- Apply the basic-amount control above. Measure from the assessed year end, distinguish notice timing, and use simple 8% per applicable year; no compounding or 14-month notice-age test.

**Basic amount table**

| Situation | Basic amount |
| --- | --- |
| Prior year assessed | Prior year taxable income (excl. capital gains, retirement lump sums, severance) |
| No prior assessment | Current paragraph 19 treatment held; establish actual eligible assessment and estimate reasonably. No unsupported nil estimate or safe harbour |
| Prior year loss | Current paragraph 19 treatment held; establish actual eligible assessment and current estimate. Loss label alone grants no safe harbour |
| Estimate more than 18 months after the eligible assessed year end | Simple 8% per applicable year; first establish the notice and exclusions |

### Estimation rules

- **First period penalty rule** — First period: no underestimation penalty (penalty applies only to second period).
- **Second period accuracy thresholds** — Second period: accuracy thresholds apply (see Section 5).

## Section 5 -- Underestimation penalties

- **Legislation** — ITA Fourth Schedule, paragraph 20  _(ITA Fourth Schedule, paragraph 20)_

### Thresholds

**Thresholds table**

| Taxable income | Penalty trigger |
| --- | --- |
| <= R1,800,000 [PROPOSED; gateway held] | If estimate < 90% of actual AND estimate < basic amount |
| > R1,800,000 [PROPOSED; gateway held] | If estimate < 80% of actual |

### Safe harbour

**Safe harbour table**

| Income | Safe harbour |
| --- | --- |
| <= R1.8M [PROPOSED; gateway held] | Valid basic-amount limb only if the lower branch legally applies; actual timely-payment and current-law conditions remain required |
| > R1.8M [PROPOSED; gateway held] | No safe harbour -- must estimate within 80% |

### Penalty calculation

- **Penalty calculation <= R1.8M [PROPOSED; gateway held]** -- Apply the statutory benchmark less actual qualifying payments/credits, with the paragraph 20 gateway held pending operative-law confirmation. Do not substitute tax on the estimate for actual tax paid; apply offsets/remission separately.
- **Penalty calculation > R1.8M [PROPOSED; gateway held]** -- Apply the statutory benchmark less actual qualifying payments/credits, with the paragraph 20 gateway held pending operative-law confirmation. Do not substitute tax on the estimate for actual tax paid; apply offsets/remission separately.
- **Late payment note** -- Late-payment change HELD: B33—2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.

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
Resolution: Still must file second provisional by February 28. Flag for reviewer on first period.

### EC8 -- Cessation mid-year

Situation: Closes business November 2024.
Resolution: Still files second provisional by February 28.

### EC9 -- Capital gain in current year

Situation: Client sells property mid-year with R500,000 capital gain. Taxable capital gain (40% inclusion = R200,000).
Resolution: retain the stated R200,000 taxable amount as a case assumption, not proof that a R500,000 disposal gain always yields it. Establish exclusions/losses and current implementation first. Include correctly computed taxable capital gain in the estimate; exclude taxable capital gains from the basic amount.

### EC10 -- Late payment penalty

Situation: Estimate within 90% of actual (compliant) but payment one day late.
Late-payment change HELD: B33—2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.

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
Expected output: equality with a valid R500,000 basic amount meets that limb if the lower branch legally applies. No final penalty clearance without operative law and actual timely-payment facts.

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
Late-payment change HELD: B33—2026 clause 3 proposes a one-month payment-deeming rule with distinct commencement provisions. No enacted automatic 20% charge from 25 February 2026, or for a one-day delay, is established. Keep ordinary late-payment, underestimation, interest, offset and remission questions separate.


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

- SARS Guide for Provisional Tax revision 28, effective 16 October 2026: completed 22 November selected-section proof reused; 8 December targeted actual sections 2, 5, 9 and 10 read for missing literal provenance. Its cover/date does not cure its internal 29 February 2027 typo, old R1 million threshold or historical example defects: https://www.sars.gov.za/wp-content/uploads/Ops/Guides/GEN-PT-01-G01-Guide-for-Provisional-Tax-External-Guide.pdf
- Introduced B33—2026, clause 3 threshold/payment provisions, application and general commencement; actual targeted text read 22 November and 8 December 2026, still a Bill on SARS register: https://www.sars.gov.za/wp-content/uploads/Legal/Bills/Legal-LPrep-Bills-2026-02-Tax-Administration-Laws-Amendment-Bill-B33%E2%80%942026-21-October-2026.pdf
- SARS Bills register, actual status rows read 8 December 2026: https://www.sars.gov.za/legal-counsel/preparation-of-legislation/bills/
- SARS Interest Rates Tables 1 and 2, September 2026, actual current-document rate rows and applicability read 8 December 2026: https://www.sars.gov.za/wp-content/uploads/Legal/Rates/Legal-Pub-IRT-01-Interest-Rates-Table-1.pdf ; https://www.sars.gov.za/wp-content/uploads/Legal/Rates/Legal-Pub-IRT-02-Interest-Rates-Table-2.pdf
- Completed 26 November za-income-tax-tables claims T005/T009–T015/T030–T042/T052–T056 reused for unchanged 2027 ordinary-year brackets, temporary-rate mechanism, rebates and payment-order/deadline proof. No new annual-rate verification or accountant approval is inferred.
- Completed 22 November 78-group provisional examination and source receipts reused for IN 1, BGR 40/41 and unchanged bounded principles. No current consolidated Fourth Schedule audit or personal payment/penalty award.

Not yet confirmed: final B33 enactment/commencements and the operative paragraph 20 gateway, complete current basic-amount/statutory exclusions and nil-basic cases, individual NED classification, full interest/penalty accrual and actual taxpayer credits/payments. Every dependent actual outcome is NON-USABLE until those facts and legal conditions are established. Check this point with one of our partner accountants.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a registered tax practitioner, CA(SA), or registered legal practitioner) before filing or acting upon.
