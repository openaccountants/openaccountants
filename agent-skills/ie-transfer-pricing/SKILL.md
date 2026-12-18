---
name: ie-transfer-pricing
description: "Use this skill for Irish transfer pricing under Part 35A of the Taxes Consolidation Act 1997 (TCA), as substituted by Finance Act 2019 and amended since. It covers who is associated (s.835B), the arm's length rule and the 2022 OECD Guidelines (s.835C, s.835D), Pillar One Amount B (s.835DA, from 2025), the domestic non-trading exclusion (s.835E), the SME exclusion (s.835EA) and the uncommenced SME regime (s.835F), documentation, master file EUR 250m and local file EUR 50m thresholds, the 30-day request and the EUR 4,000 or EUR 25,000 penalties (s.835G), corresponding adjustments (s.835H), the EUR 25m capital asset thresholds (s.835HA, s.835HB), country-by-country reporting (s.891H, EUR 750m), APAs, MAP and the EU dispute regulations. Complete SME eligibility, the company-only EU-dispute shortcut and minimum-tax outcomes are not supplied. Tax year 2026. Trigger on: transfer pricing Ireland, Part 35A, Irish local file, master file Ireland, CbCR Ireland, Revenue APA, s.835G penalty. Out of"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ie-transfer-pricing"
  jurisdiction: "IE"
  tax_year: "2026"
  last_updated: "2026-12-03"
---

# Ireland transfer pricing (Part 35A TCA 1997), 2026

This Guide covers Irish transfer pricing for chargeable periods in 2026: scope, documentation, adjustments and double-tax relief. Part 35A TCA 1997 (sections 835A to 835HB) was substituted by Finance Act 2019 s.27 for periods starting on or after 1 January 2020, subject to its capital-expenditure commencement rule. Finance Act 2021 s.27 substituted s.835E; Finance Act 2022 s.35 adopted the 2022 OECD Guidelines; Finance Act 2024 s.45 inserted s.835DA for periods starting on or after 1 January 2025. Finance Act 2025 s.50 changed CbC reporting for accounting periods ending on or after 1 January 2026. Do not rely on an unverified claim that no later Act or Bill changes these rules; any later legislative effect not established below is held.

Revenue's main guidance is TDM Part 35A-01-01 (reviewed June 2024), alongside the Part 35A Notes for Guidance, Finance Act 2025 edition. The MAP manual is now updated November 2026. The operative law prevails over either manual; a newer explanatory note is not itself a statutory override.

See also: `ie-corporation-tax` (rates, CT1, preliminary tax, interest limitation), `ie-cross-border` (treaties, withholding, non-residents) and the method Guide `transfer-pricing-workflow-base` (functional analysis, method choice, benchmarking).

## Who this applies to

**Associated persons (s.835B).** Two persons are associated where one participates in the management, control or capital of the other, or the same person participates in both. For this test participation means the other person is a company controlled by that person; a minority investment alone is not enough. Aggregate an individual’s control with the relatives specified in s.433(3)(a): spouse, civil partner, ancestor, lineal descendant, brother or sister. “Control” follows s.11 TCA.

**Arrangements in scope (s.835C(1)).** Any arrangement for the supply and acquisition of goods, services, money, assets (including intangibles) or anything else of commercial value, where supplier and acquirer are associated at the time, and the profits, gains or losses of either side are within the charge to Irish income tax, corporation tax or capital gains tax. Since 2020 this covers trading, non-trading and capital transactions, domestic and cross-border.

**Pre-July 2010 arrangements.** The old grandfathering for terms agreed before 1 July 2010 ended for chargeable periods starting on or after 1 January 2020 (Finance Act 2019 s.27(5)). Those arrangements must now be priced at arm's length.

**Out of scope:**

- **SME exclusion framework (s.835EA).** The statutory exclusion continues on the commencement mechanism below, but **this Guide supplies no complete SME classification or exemption decision**. It does not implement linked/partner-enterprise aggregation or annualised staff/financial data under Commission Recommendation 2003/361/EC and the Irish modifications. Do not decide scope from an isolated company, group label or abbreviated headcount/financial screen. Establish actual Part 35A/non-SME scope independently before using the pricing/documentation method or conditional cases here.
- **The SME regime in s.835F has not started under Revenue's current published Notes.** Finance Act 2019 s.27(3)–(4) keeps the former SME exclusion as s.835EA until a ministerial order commences s.835F. The uncommenced regime would exempt small enterprises from documentation and simplify documentation for medium enterprises: the non-qualifying-counterparty / over-EUR 1 million arrangement test also has a separate over-EUR 25 million cross-border chargeable-asset branch. Do not apply those future duties as current law. The historical October 2026 directory assertion is not a new verification of every commencement instrument.
- **Domestic non-trading exclusion (s.835E, as substituted by Finance Act 2021).** It switches off s.835C for the eligible party's Case III, IV or V profits from the particular arrangement, where both parties are qualifying persons for the eligible party's whole chargeable period. Supplier consideration must be directly taken into account (or would be if payable) in non-trading Schedule D profits. Acquirer consideration must satisfy its Schedule D test; the alternative relevant-activities route has its own residence/section 129 conditions. An income-tax person must be Irish resident, and a section 110 company cannot qualify. Trading income and chargeable gains stay outside this exclusion. The eligible person's own direct-consideration test still matters; being a qualifying person alone does not make every activity eligible. Apply bona fide commercial reasons/no main tax-avoidance purpose, the domestic/foreign excess-deduction restriction and the back-to-back tax-advantage restriction. Keep records proving the exclusion (s.835E(1)–(9)).
- **Persons not chargeable on the profits.** Funds, IREFs and REITs (taxed on distribution), and non-resident companies with no Irish taxable presence, are outside the rules (TDM 35A-01-01, section 4.7).

**Irish branches of non-resident companies.** A non-resident company chargeable to corporation tax on an Irish branch trade is within the charge, so its arrangements with associated persons that feed into the branch profits are in scope, and it can be a qualifying person for s.835E on arrangements relating to the branch (TDM 35A-01-01, section 6.4.4). Attribution of profit between head office and branch is a separate question, not covered here.

## Rates, bands and thresholds

The original SME headline parameters (under 250 staff, EUR 50 million turnover and/or EUR 43 million balance sheet) are context only. They are **not a classification algorithm, exemption or case-scope conclusion** without the full incorporated definitions and aggregation.

| Item | Rate or amount | Tax year | Source |
|---|---|---|---|
| Corporation tax on trading income (where a TP adjustment hits a trade) | 12.5% | 2026 | https://www.revenue.ie/en/companies-and-charities/corporation-tax-for-companies/corporation-tax/basis-of-charge.aspx |
| Corporation tax on non-trading income and excepted trades | 25% | 2026 | same page |
| Master file: MNE group total revenue in the relevant period | EUR 250 million or more | 2026 | s.835G(1), (3)(a); https://www.irishstatutebook.ie/eli/2019/act/45/section/27/enacted/en/html |
| Local file: MNE group total revenue in the relevant period | EUR 50 million or more | 2026 | s.835G(1), (3)(b); https://www.irishstatutebook.ie/eli/2019/act/45/section/27/enacted/en/html |
| Capital allowances: TP applies to the acquirer's allowances only if capital expenditure on the asset exceeds, and to the supplier's balancing allowance or charge only if the asset's market value exceeds | EUR 25 million | 2026 | s.835HA(1)(a), (c); https://www.irishstatutebook.ie/eli/2019/act/45/section/27/enacted/en/html |
| Chargeable gains: TP applies only if market value of the asset exceeds | EUR 25 million | 2026 | s.835HB(2)(a), (3)(a); https://www.irishstatutebook.ie/eli/2019/act/45/section/27/enacted/en/html |
| Low-value-adding intra-group services, simplified approach mark-up | 5% on relevant costs, no benchmarking needed | 2026 | TDM 35A-01-01 section 8.7 (2022 OECD Guidelines Ch. VII D); https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-35a/35a-01-01.pdf |
| Pillar One Amount B: tested party operating expenses must be within | 3% to 30% of net revenues | chargeable periods from 1 Jan 2025 | s.835DA(2)(b)(iii); Finance Act 2024 s.45; https://www.irishstatutebook.ie/eli/2024/act/43/section/45/enacted/en/html |
| Documentation produced on request | within 30 days of a written request | 2026 | s.835G(5)(b); https://www.irishstatutebook.ie/eli/2019/act/45/section/27/enacted/en/html |
| Fixed penalty, failure to produce documentation | EUR 4,000 | 2026 | s.835G(6)(a); https://www.irishstatutebook.ie/eli/2019/act/45/section/27/enacted/en/html |
| Fixed penalty if the local file threshold is met | EUR 25,000 plus EUR 100 a day while the failure continues | 2026 | s.835G(6)(b); https://www.irishstatutebook.ie/eli/2019/act/45/section/27/enacted/en/html |
| Country-by-country report: group revenue in the preceding fiscal year | EUR 750 million or more, subject to the statutory short-year/reorganisation/revenue rules below | 2026 | TDM 38-03-21 paragraphs 2 and 8 (s.891H); https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-38/38-03-21.pdf |
| CbC report penalty | Failure without reasonable excuse: EUR 19,045 plus EUR 2,535 a day; EUR 19,045 for an incorrect or incomplete report | 2026 | TDM 38-03-21 paragraph 30 (s.891H(7)); https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-38/38-03-21.pdf |
| Late payment interest on corporation tax | 0.0219% per day | 2026 | https://www.revenue.ie/en/companies-and-charities/corporation-tax-for-companies/corporation-tax-payment-and-filing/payment-and-filing.aspx |

**Separate minimum-tax assessment.** No Pillar Two applicability, effective-tax or top-up amount is supplied here. A CbC revenue screen or ordinary TP corporation-tax adjustment does not determine that separate result; use the corporate-tax assessment within its actual proved scope (`ie-corporation-tax`).

## The taxable base

**The two rules (s.835C(2)).** If the consideration an acquirer pays is more than the arm's length amount, the acquirer's taxable profits are computed as if the arm's length amount were paid. If the consideration a supplier receives is less than the arm's length amount (including nothing at all), the supplier's taxable profits are computed as if the arm's length amount were received. The rules only increase Irish profits or reduce Irish losses. They never reduce Irish taxable profit on their own initiative.

**Finding the arm's length amount (s.835C(3) to (5)).** First identify the actual commercial and financial relations (the "identified arrangement"), based on substance where it differs from the written form. Then apply the most appropriate method from the OECD Guidelines. An arrangement that independent parties acting rationally would not have entered into can be disregarded or replaced (Chapter I, D.2). For loans, this includes testing the amount of debt, not only the interest rate (TDM 35A-01-01, section 4.4.2).

**OECD Guidelines (s.835D).** Part 35A is construed, as far as practicable, consistently with the OECD Transfer Pricing Guidelines. Since chargeable periods starting on or after 1 January 2023 that means the January 2022 edition (Finance Act 2022). The Minister can designate later OECD guidance by order.

**Pillar One Amount B (s.835DA).** For periods starting on or after 1 January 2025, the rule can apply with an Irish resident company as supplier or acquirer and the associated tested distributor, sales agent or commissionaire resident and taxed in a covered treaty jurisdiction. It is not a general Irish distribution safe harbour. The arrangement must meet the specified wholesale/independent-customer structure, be reliably priced one-sided with that distributor/agent as tested party, and meet the foreign-law and actual Amount B taxation conditions. Non-distribution activities must be reliably separable; non-tangible goods, services and commodities are excluded. Operating expenses must be at least 3% and no more than 30% of net revenue. Bona fide commercial reasons/no main avoidance purpose are required. The local-file material includes the paragraph 60 information, foreign financial statements, annual confirmations and the stated three-year intention/cessation-or-business-change exception. Notify Revenue by the return date in the prescribed manner (Finance Act 2024 s.45).

**Amounts treated as distributions (s.835C(7)).** If part of an excess payment is already treated as a distribution (for example, interest recharacterised under s.130), the TP comparison uses the payment net of that amount, so the same excess is not hit twice.

**Low-value-adding services.** Revenue accepts the OECD Chapter VII D.1–D.4 simplified approach without a separate election: 5% on qualifying relevant costs without benchmarking that mark-up, with the required benefit, allocation and documentation tests. It is for supporting activity outside the group’s core business, without unique valuable intangibles or significant risk. Financial transactions, R&D, production, sales/marketing/distribution, raw-material purchasing, natural resources and insurance are excluded; senior-management services are excluded subject to the OECD supervision exception. Services also supplied to outsiders need the applicable internal-comparable analysis. Exclude shareholder costs and pass-through amounts from a marked-up pool as required; a service label or invoice alone proves neither benefit nor cost base. Revenue's loan example denies penalty protection where the simplified service approach is misapplied (TDM 8.7/8.14.2).

**Capital transactions.** Section 835HA uses acquisition expenditure exceeding EUR 25 million for acquirer allowances and asset market value exceeding EUR 25 million for supplier balancing adjustments; section 835HB uses market value exceeding EUR 25 million for chargeable gains/acquisition-basis rules. Equality does not pass either threshold. Aggregate split assets only under the statutory former-single-asset/avoidance-scheme conditions. Specified carry-over intangible bases, elections, trade transfers and reconstruction reliefs can disapply TP; an individual's disposal to a company is excluded on the supplier side if the asset remains chargeable in that company. The balancing charge cannot exceed the supplier's capital expenditure. Other allowance/gains rules prevail where TP would increase an allowance/base cost or loss, or reduce a charge/gain, beyond the statutory comparator. A qualifying acquirer's corresponding gain-base adjustment also needs the supplier's tax due to be paid. Check the actual provision for the transfer, rather than treating EUR 25 million as the only test.

**Corresponding adjustment, domestic scope (s.835H).** The affected counterparty must itself be within the Irish Schedule D charge on the relevant activities. It must claim the matching adjustment; it is not automatic. Any tax due and payable on the first party's adjustment must have been paid, but Revenue says absence of any tax due does not itself block a claim. Closing trading stock values are unchanged and foreign-tax relief adjusts with the reduced profits. Relevant statutory group/development-land elections remain separate. Different rates, losses, timing and credit conditions mean the result is not necessarily tax-neutral. Cross-border treaty relief has its own gateway below.

**Documentation (s.835G).** Every relevant person in scope must have records reasonably required to show its profits follow Part 35A. On top of that, a constituent entity of an MNE group must hold:

- a **master file** (Annex I to Chapter V of the OECD Guidelines) if group revenue for the relevant period is EUR 250 million or more;
- a **local file** (Annex II to Chapter V) if group revenue is EUR 50 million or more.

The "relevant period" is the group's fiscal year that corresponds to (or substantially coincides with) the Irish company's chargeable period, not the preceding year. For this test an "MNE group" has entities in two or more jurisdictions, or a foreign permanent establishment, with no CbC-style exclusion for small groups. A purely domestic group is not an MNE group, so the master and local file duties do not apply to it, but the general records duty in s.835G(2) does.

Revenue accepts an Irish country file only if entity-level qualitative and financial information remains readily accessible; consolidated totals alone do not comply. Counterparty documentation must be complete from the Irish perspective, filling any gaps locally. Abroad-held documentation must meet the same content and return-date preparation/30-day production requirements. Review actual implementation and reconcile financial results annually. Revenue generally expects a new TNMM study every 3 years and annual comparables financial refresh; earlier work can be reused only while reasonably contemporaneous and relevant, without materially changed economic circumstances (TDM 8.8–8.9).

Arrangements agreed before 1 July 2010, unchanged since, between two qualifying persons are excluded from the documentation duty (s.835G(4)).

## Deadlines and filing

| What | When | Where |
|---|---|---|
| TP documentation (records, master file, local file) prepared | By the statutory return date (s.835G(5)(a)); ordinary electronic return and payment within nine months, capped at day 23 of the ending month, so an earlier nine-month date still governs | Held by the company, not routinely filed |
| Documentation provided to Revenue | Within 30 days of a written request from a Revenue officer (s.835G(5)(b)) | As the request directs |
| Amount B notification | No later than the CT1 return filing date for the period (s.835G(3 A), as read with s.835DA(5)(b)) | Revenue, in the form Revenue prescribes |
| CbC notification (who files the report) | By the last day of the group's fiscal year, every year (TDM 38-03-21 paragraph 32) | ROS |
| CbC report | Within 12 months after the end of the fiscal year (TDM 38-03-21 paragraph 27) | ROS, in XML |
| Domestic corresponding adjustment claim (s.835H) | After any tax due and payable on the upward adjustment is paid; absence of tax due does not itself block the claim. Amend the CT1 within the normal time limits | ROS |
| Correlative adjustment claim for a foreign adjustment (treaty Article 9) | After the foreign tax is paid | Form CA1 |
| MAP request under a treaty | Within the time limit in the treaty. Treaties that follow Article 25 of the OECD Model allow 3 years from the first notification of the action; a few set a different period, so read the treaty and any MLI change. Revenue counts from the date the first assessment notice (or equivalent) is received (TDM 35-02-08 section 2.1.1) | Revenue competent authority |
| EU dispute complaint (S.I.306/2019, amended by S.I.673/2020) | Three years from first notification; decision within six months of the applicable latest complaint/additional-information/domestic-proceedings trigger, not invariably six months from initial submission | Competent authorities concerned; no company-only submission shortcut is supplied here |

Revenue works TP compliance through two programmes: the Transfer Pricing Compliance Review, a self-review that is a Level 1 intervention (an unprompted disclosure is still possible), and risk-driven audits by the Large Corporates Division, which are Level 2 (TDM 35A-01-01, section 12).

## Penalties and interest

**Failure to produce documentation (s.835G(6)).** EUR 4,000 if the records are not provided within 30 days of a written request. If the company meets the local file threshold (group revenue EUR 50 million or more), the penalty is EUR 25,000 plus EUR 100 for each day the failure continues. The higher penalty applies to a failure to produce any required TP documentation, not only the local file (TDM 35A-01-01, section 8.14.1).

**Penalty protection (s.835G(7)).** Its definition concerns an increase in profits or gains included in a return delivered by the specified return date. Subject to that timely-return condition, a TP adjustment is ignored for the applicable careless-behaviour tax-geared penalty (s.1077E(5) or s.1077F(2)(d)) only where all three documentation conditions are met:

1. the documentation was prepared by the return filing date;
2. it was provided within 30 days of the request; and
3. it is complete and accurate and shows reasonable efforts to comply with Part 35A.

Protection does not cover deliberate behaviour. Revenue gives two examples where protection fails: pricing a loan as a low-value service, and ignoring an internal comparable such as a third-party loan on similar terms (TDM 35A-01-01, section 8.14.2).

**Tax and interest.** An adjustment can bring additional corporation tax and daily late-payment interest at 0.0219% on the actual underpaid tax for the actual late days. Apply the proper statutory due date, including preliminary-tax consequences, rather than automatically using the assessment date.

**CbC reporting (s.891H(7)).** The incorporated s.898O failure-to-file penalty is EUR 19,045 plus EUR 2,535 a day while failure continues, subject to its reasonable-excuse condition. An incorrect/incomplete report carries EUR 19,045. A domestic constituent entity within secondary reporting that fails to request the necessary parent information is treated as failing to file. This is separate from the TP documentation penalty (TDM 38-03-21 paragraph 14/30).

## Cross-border points

**Treaty relief.** Apply the actual treaty’s associated-enterprises provision and relevant MLI effect. A treaty-resident Irish company can submit Form CA1 where the foreign associated company accepted the foreign adjustment and paid the resulting tax. Revenue reviews whether it is an appropriate arm’s-length adjustment in principle and amount; foreign payment does not guarantee Irish relief. Interest, penalties, secondary adjustments and repatriation are not relieved by this route. Form CA1 and supporting information go to the dealing Revenue Division/Branch, with a copy to the TP Branch under TDM 35-02-09. Disputed adjustments may need MAP under TDM 35-02-08; the competent-authority function is independent of audit.

**EU disputes.** The Arbitration Convention covers TP/profit attribution. The EU Directive route under S.I.306/2019, amended by S.I.673/2020, ordinarily covers income/capital in tax years starting on or after 1 January 2018 and complaints submitted from 1 July 2019; agreed earlier application is possible. A complaint terminates parallel MAP/Convention proceedings on the same dispute. Send the required information to all relevant competent authorities unless a valid special gateway applies. Following acceptance, the two-year mutual-agreement period can extend by one year and domestic proceedings can change its starting point. Advisory-commission access has its own request/admissibility conditions; expiry is not automatic repayment. **Company-only submission not supplied.** This Guide does not determine the special company-size gateway or authorise submission to Revenue alone. The ordinary route described here supplies the required information to all relevant competent authorities. Do not choose a smaller-company shortcut or a group-size definition from this Guide.

**Bilateral APAs.** Revenue has run a formal bilateral APA programme since 1 July 2016 (TDM 35-02-07, reviewed October 2026). Key points: no Revenue application fee; no unilateral APAs; a typical term of 5 years plus roll-back in suitable cases; never more than 5 years beyond the date the APA is agreed; target completion 24 months; pre-filing meeting, then application, then annual reports.

**Country-by-country reporting (s.891H).** The ordinary threshold uses EUR 750 million consolidated revenue in the preceding fiscal year, with a group/foreign-PE definition distinct from the TP local-file MNE test. Finance Act 2025 s.50 applies to accounting periods ending on or after 1 January 2026 and adds the OECD May 2024 guidance and three rules: reduce the threshold pro rata for a short preceding parent fiscal year; apply the stated first-independent-year deemed-below-threshold rule; include qualifying extraordinary investment income/gains shown in consolidated accounts, subject to the exact parent/surrogate-jurisdiction exception. An Irish ultimate parent reports here. Secondary reporting for an Irish subsidiary/branch depends on the specified absence-of-parent-filing/exchange/systemic-failure conditions and surrogate/EU-designated-entity exceptions. Do not infer it from foreign parentage alone. Annual constituent-entity notifications identify who reports; one domestic entity can notify for others only under the regulatory conditions, including the no-secondary-reporting restriction (TDM 38-03-21).

**Domestic and cross-border both count.** A trading arrangement between Irish companies is not excluded merely because both are Irish. Section 835H can provide a claimed corresponding adjustment where its conditions are met; neither automatic relief nor equal overall tax follows solely from a domestic counterparty.

## Worked examples

### Example 1: back-office service charge from a foreign parent, and an interest-free loan to a foreign sister company

Shannon Components Ltd is an Irish trading company, 100% owned by a German parent. The group has 1,400 staff and revenue of EUR 300 million. These original headcount/revenue facts do not establish the complete statutory SME aggregation/classification. The following worksheet assumes Part 35A scope and absence of an SME exclusion have independently been established; otherwise do not use its pricing/documentation outcomes. On that express condition, EUR 300 million revenue for the relevant fiscal year exceeds both documentation thresholds. Year ended 31 December 2026; no missing scope fact is invented.

1. **Back-office service charge.** The parent charges Shannon EUR 2,000,000 for payroll, IT help desk and accounting, against its stated EUR 1,500,000 cost of serving Shannon. These can be low-value services; for this computation the simplified approach is conditional on the actual services satisfying Chapter VII, the cost being the qualifying relevant cost attributable to Shannon, benefits/allocation being established and no excluded/pass-through/shareholder cost being marked up. A mixed management fee must be separated or priced appropriately. The OECD permits national review thresholds, but Revenue's published TDM 8.7 does not impose a EUR 2 million exclusion. Subject to those conditions and D.3 documentation, cost plus 5% is EUR 1,575,000; s.835C(2)(a) disallows EUR 425,000 and ordinary trading CT at 12.5% is EUR 53,125. The numerical inputs are unchanged; these are eligibility conditions, not new facts asserted about the company.
2. **Loan.** Shannon lent EUR 4,000,000 interest-free to a sister company in the Netherlands. The local file benchmark gives an arm's length rate of 5.0% (company-specific figure). For this calculation, assume the Dutch borrower is not chargeable to Irish tax on the relevant activities; on that condition it is not a qualifying person and the s.835E exclusion does not apply. Its location alone does not establish that tax fact. Shannon is the supplier and received less than arm's length (nothing), so s.835C(2)(b) imputes EUR 200,000 of Case III interest, taxed at 25%: EUR 50,000. The displayed amount assumes the EUR 4,000,000 is properly delineated as debt and the imputed interest falls in ordinary Case III rather than a financing trade or special regime; establish those classifications before using the tax result.

Total extra ordinary corporation tax on those stated assumptions: EUR 103,125. This is not a final Pillar Two computation. On the further assumption that the foreign counterparties have no Irish Schedule D charge on the relevant activities, s.835H supplies no Irish corresponding adjustment; their foreign location alone does not prove that condition. Any German/Dutch relief depends on the actual treaty and foreign rules. The original alternative; an Irish resident sister company within the Schedule D charge; can exclude Shannon's Case III interest imputation only if all s.835E supplier/acquirer/eligible-person, full-period and anti-avoidance conditions are met; residence alone is insufficient.

```oa-check
name: Shannon Components Ltd, 2026, back-office service charge and interest-free loan
inputs:
  fee_paid: 2000000
  service_cost: 1500000
  lvs_markup: 0.05
  loan: 4000000
  arm_length_rate: 0.05
  trading_rate: 0.125
  non_trading_rate: 0.25
steps:
  - arm_length_fee: service_cost * (1 + lvs_markup)
  - fee_disallowed: max(fee_paid - arm_length_fee, 0)
  - ct_on_fee: fee_disallowed * trading_rate
  - imputed_interest: loan * arm_length_rate
  - ct_on_interest: imputed_interest * non_trading_rate
  - total_extra_ct: ct_on_fee + ct_on_interest
expected:
  arm_length_fee: 1575000
  fee_disallowed: 425000
  ct_on_fee: 53125
  imputed_interest: 200000
  ct_on_interest: 50000
  total_extra_ct: 103125
```

### Example 2: documentation thresholds and the late-documentation penalty

Liffey Distribution Ltd is an Irish distributor in a US-parented group. Revenue in the fiscal year matching its 2026 chargeable period is EUR 80 million and group staff are 600. Those original inputs do not establish complete SME status; the following documentation/penalty worksheet assumes actual Part 35A scope and absence of the SME exclusion have independently been established. On that condition, current-period revenue exceeds the EUR 50 million local-file threshold but not the EUR 250 million master-file threshold: local file required, master file not required on these facts. EUR 80 million is below EUR 750 million arithmetically, but it does not establish the preceding-year CbC test; obtain that year's data and apply the statutory short-year/group-reorganisation rules before concluding no CbC report is due.

A Revenue officer asks in writing for Liffey's TP documentation. Liffey does not produce it within 30 days, and the failure continues for 45 days after the deadline. Because Liffey meets the local file threshold, the s.835G(6)(b) penalty applies: EUR 25,000 plus EUR 100 for each of the 45 days, EUR 29,500. A company below the local file threshold would face the EUR 4,000 fixed penalty instead. Liffey also loses s.835G(7) penalty protection for any later adjustment, because it did not provide the records within 30 days.

```oa-check
name: Liffey Distribution Ltd, 2026, local file threshold and s.835G(6) penalty
inputs:
  group_revenue: 80000000
  local_file_threshold: 50000000
  master_file_threshold: 250000000
  base_penalty_local_file: 25000
  daily_penalty: 100
  days_continuing: 45
  base_penalty_other: 4000
steps:
  - headroom_over_local_file: group_revenue - local_file_threshold
  - shortfall_to_master_file: master_file_threshold - group_revenue
  - penalty_local_file_size: base_penalty_local_file + daily_penalty * days_continuing
  - extra_vs_smaller_company: penalty_local_file_size - base_penalty_other
expected:
  headroom_over_local_file: 30000000
  shortfall_to_master_file: 170000000
  penalty_local_file_size: 29500
  extra_vs_smaller_company: 25500
```

## Ask the client first

1. **Entity and group size evidence.** Obtain the actual staff, turnover, balance-sheet and enterprise/control facts for the relevant period, together with the complete applicable SME assessment. Those inputs and the headline figures alone do not establish the incorporated aggregation rules or a Part 35A exemption. No eligibility conclusion is supplied here.
2. **Group revenue for the fiscal year that matches the Irish chargeable period**, and whether the group has entities or branches in more than one country. This decides the local file (EUR 50 million) and master file (EUR 250 million).
3. **A list of every related-party arrangement**: goods, services, loans and balances, guarantees, IP, asset transfers, with amounts and counterparties' tax residence. For s.835E, establish the actual qualifying-person, consideration, full-period and anti-avoidance conditions; cross-border location or a non-trading label alone does not determine eligibility.
4. **Any asset transfers over EUR 25 million** between associated persons, and whether a group or reconstruction relief applies.
5. **Existing documentation and return dates.** Was the documentation ready by the actual CT1 deadline and any request met within 30 days? Was the return timely? Is the pricing supported by current facts, reconciliations and appropriate benchmarking? An old study alone does not automatically remove protection, but all s.835G(7) conditions must be met.
6. **Foreign adjustments, APAs or disputes** with the counterparty country, and the dates of first notification (for MAP and the 3-year limits).

## Sources

Historical October/November read dates below describe earlier work, not new independent approval. New operative-law and Revenue-condition reads on 1 December 2026 supplement the preserved prior work. Information provided courtesy of the Revenue Commissioners under its [CC BY 4.0 public-sector reuse licence](https://www.revenue.ie/en/corporate/using-revenue/reuse-of-public-sector-information/index.aspx). OECD (2022), *OECD Transfer Pricing Guidelines for Multinational Enterprises and Tax Administrations 2022*, OECD Publishing, Paris, https://doi.org/10.1787/0e655865-en; chapter references identify the conditions, with only a short quotation in the private evidence record. The 3 December withdrawals involve no new source reading. Unrelied stopped Bill/directory citations are removed from the served list; exact history and source stops remain private.

| Source | URL | Read on |
|---|---|---|
| Finance Act 2019, s.27 (substituting Part 35A TCA 1997, ss.835A to 835HB) | https://www.irishstatutebook.ie/eli/2019/act/45/section/27/enacted/en/html | 2026-12-01 (selected clauses/passages; earlier record retained privately) |
| Finance Act 2021 s.27 (current domestic exclusion and qualifying-person conditions) | https://www.irishstatutebook.ie/eli/2021/act/45/section/27/enacted/en/html | 2026-12-01 |
| Finance Act 2022 s.35 (2022 Guidelines commencement) | https://www.irishstatutebook.ie/eli/2022/act/44/section/35/enacted/en/html | 2026-12-01 |
| Finance Act 2021 Schedule (s.835G penalty reference amendment) | https://www.irishstatutebook.ie/eli/2021/act/45/schedule | 2026-12-01 |
| Finance Act 2024, s.45 (inserting s.835DA, Pillar One Amount B) | https://www.irishstatutebook.ie/eli/2024/act/43/section/45/enacted/en/html | 2026-12-01 (selected clauses/passages; earlier record retained privately) |
| Revenue, Notes for Guidance TCA 1997 Part 35A, Finance Act 2025 edition (December 2025) | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part35A.pdf | 2026-12-01 (selected clauses/passages; earlier record retained privately) |
| Revenue, TDM Part 35A-01-01 Transfer Pricing (reviewed June 2024) | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-35a/35a-01-01.pdf | 2026-12-01 (selected clauses/passages; earlier record retained privately) |
| OECD Transfer Pricing Guidelines, January 2022, Chapter VII section D (paras 7.43 to 7.65) | https://www.oecd.org/content/dam/oecd/en/publications/reports/2022/01/oecd-transfer-pricing-guidelines-for-multinational-enterprises-and-tax-administrations-2022_57104b3a/0e655865-en.pdf | 2026-12-01 (selected clauses/passages; earlier record retained privately) |
| Finance Act 2025, s.50 (amending s.891H, CbC reporting) | https://www.irishstatutebook.ie/2025/en/act/pub/0018/sec0050.html | 2026-12-01 (selected clauses/passages; earlier record retained privately) |
| Revenue, TDM Part 38-03-21 Country-by-Country Reporting (reviewed September 2025) | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-38/38-03-21.pdf | 2026-12-01 (selected clauses/passages; earlier record retained privately) |
| Revenue, TDM Part 35-02-07 Bilateral APA Guidelines (reviewed October 2026) | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-35/35-02-07.pdf | 2026-12-01 (selected clauses/passages; earlier record retained privately) |
| Revenue, TDM Part 35-02-08 MAP Guidelines (historical September reference; current November 2026 edition read 1 December) | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-35/35-02-08.pdf | 2026-12-01 (selected clauses/passages; earlier record retained privately) |
| S.I.306/2019, operative complaint and mutual-agreement rules, amended by S.I.673/2020 | https://www.irishstatutebook.ie/eli/2019/si/306/made/en/html ; https://www.irishstatutebook.ie/eli/2020/si/673/made/en/html | 2026-12-01 |
| Revenue, TDM Part 35-02-10 EU Tax Dispute Resolution Mechanisms Regulations 2019 (reviewed September 2026) | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-35/35-02-10.pdf | 2026-12-01 (selected clauses/passages; earlier record retained privately) |
| Revenue, Transfer pricing (including MAP requests) | https://www.revenue.ie/en/companies-and-charities/international-tax/transfer-pricing/index.aspx | 2026-10-22 |
| Revenue, Advance Pricing Agreement (APA) | https://www.revenue.ie/en/companies-and-charities/international-tax/transfer-pricing/advance-pricing-agreement-apa.aspx | 2026-10-22 |
| Revenue, Mutual Agreement Procedures (MAP) | https://www.revenue.ie/en/companies-and-charities/international-tax/transfer-pricing/mutual-agreement-procedures-map.aspx | 2026-10-22 |
| Revenue, Article 9 correlative adjustment claims (Form CA1) | https://www.revenue.ie/en/companies-and-charities/international-tax/transfer-pricing/article-9-correlative-adjustment-claims.aspx | 2026-10-22 |
| Revenue, Corporation tax basis of charge (12.5% and 25%) | https://www.revenue.ie/en/companies-and-charities/corporation-tax-for-companies/corporation-tax/basis-of-charge.aspx | 2026-11-27 (completed canonical scope) |
| Revenue, CT payment and filing (filing date, 0.0219% daily interest) | https://www.revenue.ie/en/companies-and-charities/corporation-tax-for-companies/corporation-tax-payment-and-filing/payment-and-filing.aspx | 2026-11-27 (completed canonical scope) |

Not yet confirmed (no outcome supplied): complete SME classification/aggregation, the company-only EU-dispute submission gateway, a Pillar Two assessment, exact s.1077E/F percentages, final 2026 CT1/AmountB notification format, later Bill/legislative effects and detailed head-office/Irish-branch attribution. None is granted by a generic referral or a headline screen. The supported ordinary pricing, documentation and all-authorities dispute route remain available within independently established actual scope. No future-law absence or fresh commencement-directory read is asserted.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ie-transfer-pricing` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ie-transfer-pricing. If neither is available, confirm every figure against the official source pages cited above before relying on it.
