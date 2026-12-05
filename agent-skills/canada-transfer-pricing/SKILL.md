---
name: canada-transfer-pricing
description: "Use this skill whenever asked about Canada transfer pricing rules, documentation requirements, or CRA transfer pricing compliance. Trigger on phrases like \"transfer pricing Canada\", \"Canadian TP documentation\", \"CRA transfer pricing\", \"master file Canada\", \"local file Canada\", \"CbCR Canada\", \"APA Canada\", \"Section 247\", \"Form T106\", \"contemporaneous documentation Canada\", or any question about intercompany pricing for Canadian entities."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/canada-transfer-pricing"
  jurisdiction: "CA"
  tax_year: "2025"
  last_updated: "2026-11-30"
  reviewed_by: "Nathan Wiebe"
---

# Canada Transfer Pricing

## Canada Transfer Pricing Skill v1.1

For this 2025 workpaper, record the actual taxation-year or fiscal-period beginning before selecting the rule. The existing later-regime discussion is conditional: the amendments enacted on 26 March 2026 apply to taxation years and fiscal periods beginning **after 4 November 2025**. A year beginning on that date remains in the older regime. This is not a new tax-year certification. [CRA enactment notice](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing.html); [enacted section 93(19)](https://www.parl.ca/documentviewer/en/45-1/bill/C-15/royal-assent).

## Rates and thresholds

Reviewed against the cited tax authorities by **Nathan Wiebe** on 2026-06-21.
Items flagged for further clarification are tracked separately and excluded here.

That attribution records the historical review; these revisions do not record a new review by the named accountant. A point marked **HOLD** is not usable for the affected conclusion. Check this point with one of our partner accountants.

### Transfer Pricing

- **TP provision and standard:** section 247 of the Income Tax Act (ITA); match the older or amended operative provisions in section 3.
- **Documentation:** section 247(4) is the contemporaneous-documentation test for reasonable efforts. T106's aggregate CAD 1 million filing exception is not a documentation exemption, whether measured across all relevant counterparties or incorrectly against a single counterparty.
- **Written CRA request:** paragraph 247(4)(c), not (b); older three months or later 30 days, after the specified service of a written request.
- **T106:** the statutory reporting population and business-related transactions must first qualify; total relevant fair market value must **exceed** CAD 1 million. Exactly CAD 1 million does not exceed the gate.
- **CbCR:** section 233.8 in **Part XV**, not Part XVIII; prior-fiscal-year group revenue and the Canadian UPE, constituent-entity and surrogate branches all matter.
- **TP penalty:** the applicable gate is the lesser of CAD 5 million / 10% of statutory revenue in the older regime, or CAD 10 million / 10% in the later regime. Once exceeded, the rate is 10% of the statutory penalty base, without deducting the gate.
- **Other penalties:** late T106 can attract CAD 25 per day, minimum CAD 100 and maximum CAD 2,500 per failure. Knowing/gross-negligence non-filing has a separate formula, demand multiplier and offset; see section 6.
- **APA:** unilateral, bilateral and multilateral arrangements; usually five prospective years. Rollback, costs, processing time and penalty protection have the conditions in section 7.
- **Safe harbours / low-value services:** no blanket entitlement is established here. The original 5% cost-plus permission and a fixed five-prior-year rollback are not usable rules.

Authorities for these summaries: [older 247](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247-20210629.html), [amended 247](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html), [233.1](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.1.html), [233.8](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.8.html), [162](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-162.html), [IC94-4R2](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/ic94-4/international-transfer-pricing-advance-pricing.html).

## Section 1 -- Quick Reference

| Field | Value |
| --- | --- |
| Country | Canada. [CRA](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing.html) |
| Tax authority | [Canada Revenue Agency (CRA)](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing.html) |
| Key TP legislation | [ITA section 247](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html) |
| Documentation | [Contemporaneous records under 247(4)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html); version and reasonable-efforts conditions below |
| CbCR | RC4649; [section 233.8 in Part XV](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.8.html) |
| Currency | CAD ([T106](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t106/t106-25e.pdf)); CbCR group threshold expressed in euros ([233.8](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.8.html)) |

Guide version: 1.1 (frontmatter). OECD/BEPS membership labels are background and do not decide a filing or pricing result here.

Documentation language: **HOLD** a blanket English/French language entitlement for a particular request; this proof does not establish it. Check this point with one of our partner accountants.

## Section 2 -- Documentation Requirements

### 2.1 Contemporaneous Documentation (Section 247(4))

Section 247(4) deems the taxpayer or partnership **not** to have made the relevant reasonable efforts (or participated in a qualifying cost contribution arrangement) unless the preparation, updating and request requirements are met. Having records is necessary under that test, but does not by itself prove sufficient reasonable efforts. It is not restricted to cases where T106 is filed. [247(1), (4)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html); [older version](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247-20210629.html).

| Item | Detail |
| --- | --- |
| Required? | Apply section 247 to the actual taxpayer/partnership and non-arm's-length non-resident participants, including the specified partnership relationships; see section 3. The T106 filing gate does not limit this test. |
| Threshold | No CAD 1 million exemption follows from 247(4). T106 has its own aggregate reporting exception and Part III detail policy. |
| Timing | A person's documentation-due date is its filing-due date. A partnership uses the actual or hypothetical section-229 information-return date, including its member-composition/discontinuance rules below. |
| Older content | Complete and accurate in all material respects: (i) property/services; (ii) terms and their relationship to other transactions between participants; (iii) participant identities and relationships; (iv) functions, property used/contributed and risks; (v) data, methods and analysis for prices/profit-loss allocations/cost contributions; (vi) influential assumptions, strategies and policies. |
| Amended content | The same six headings must capture the full amended descriptions: linked contractual terms involving participants or other group members; actual conduct, assets and risks, wider group value generation, surrounding circumstances and industry practice; data, methods and analysis for arm's-length amounts and the most appropriate method; and influential economic circumstances, assumptions, policies and business strategies. |
| Subsequent years | Where the transaction (or amended transaction/series) continues, make/obtain complete and accurate records of each material change to those matters by that year's or period's documentation-due date. |
| Provision to CRA | Older 247(4)(c): within three months after service personally or by registered/certified mail of a written request. Amended (4)(c): within 30 days after that service. Paragraph (b) concerns material-change updates. |

The summaries are checklists for the full descriptions in [older 247(4)(a)-(c)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247-20210629.html) and [amended 247(4)(a)-(c)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html); a six-heading template alone is not evidence of complete records.

### 2.2 Form T106 -- Information Return

[Section 233.1](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.1.html) and the [2025 T106 instructions](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t106/t106-25e.pdf) govern this separate return.

| Item | Detail |
| --- | --- |
| Reporting person | A person resident in Canada at any time in the year, or a non-resident carrying on business in Canada other than as a partnership member. |
| Reporting partnership | A partnership with a Canadian-resident member during the period, or carrying on business in Canada during the period. Nested membership also has a statutory deeming rule. |
| Reportable transaction | For a wholly non-resident reporter / partnership with no resident member, a transaction or series related in any manner to its Canadian business in that or a preceding year/period. Otherwise, related in any manner to a business carried on by the reporter (excluding its business as a partnership member) or partnership. Not every cross-border payment qualifies. |
| Non-arm's-length participants | Apply 233.1(2)/(3) to the relevant non-resident person and partnerships of which that person is a member, including the reporting partnership/member relationship specified there. |
| Aggregate exception | Under 233.1(4), the total relevant fair market value of property/services across all reportable transactions must exceed CAD 1 million; aggregate all relevant non-residents, not one counterparty at a time. |
| Filing deadline | Under 233.1(2), a person's filing-due date; under (3), the partnership's actual/hypothetical section-229 date. Ordinary corporation six months after year-end; estate/trust 90 days; individual following 30 April, or 15 June where the statutory business/spouse/common-law-partner branch applies. See exceptions and partnership timing in section 5. |
| Content | One T106 Summary and a separate Slip for each relevant non-resident; file for the partnership, not each partner. For years/periods beginning in 2022 or later, the instructions allow omission of Part III transaction detail where the total with a particular non-resident is below CAD 100,000. That is not the CAD 1 million aggregate filing exemption or a documentation exemption. |

### 2.3 Master File / Local File

The amended 247(4) requires the actual expanded descriptions, including relevant wider-group context; it does not become satisfied merely by naming a document “Master File” or “Local File”. The absence of those labels from the six headings does not establish a universal separate-filing exemption. **HOLD** a categorical no-separate-filing conclusion until the actual applicable obligation is established. Check this point with one of our partner accountants. [247(4)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html); [enacted-regime notice](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing.html).

### 2.4 Country-by-Country Report (Form RC4649)

Apply the [section 233.8 definitions and branches](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.8.html) and [RC4651 guidance](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/rc4651/guidance-on-country-country-reporting-canada.html) together.

| Item | Detail |
| --- | --- |
| Group / threshold | An MNE group must meet the consolidation (including hypothetical public-listing) and cross-jurisdiction definitions. An excluded MNE group has consolidated revenue **less than EUR 750 million in the immediately preceding fiscal year**; equality is not excluded by that amount test. Include constituent entities omitted solely for size/materiality. |
| Canadian UPE | A Canadian-resident ultimate parent entity of the qualifying MNE group files under 233.8(3)(a). UPE requires the relevant controlling/consolidating interest and no higher constituent entity holding such an interest. For a partnership UPE, apply the residence deeming rule in (2). |
| Canadian local filing | A Canadian-resident non-UPE constituent entity files under (3)(b) if the UPE is not obliged to file in its jurisdiction, that jurisdiction lacks a qualifying agreement with Canada by the filing time, or systemic failure has occurred and the Minister has notified the entity. |
| Multiple Canadian entities | One entity may be designated by the filing deadline to file for all the Canadian entities caught by (3)(b), under (4). |
| Surrogates | A Canadian constituent entity appointed SPE for a foreign UPE files as if it were a Canadian UPE, identifying its SPE status at filing. Separately, (5) relieves (3)(b) local filing if an SPE files on time in its jurisdiction, which requires CbCR, has a qualifying agreement with Canada by the filing time, has no systemic failure and has been notified of the SPE status. A Canadian SPE duty is not the same as foreign-SPE relief. |
| Deadline | Under **233.8(6)**, the later of 12 months after reporting fiscal year-end and, if systemic-failure notification was received, 30 days after receipt. The notice branch is not a general extension. |
| Notification | No advance Canadian notification of the UPE/SPE reporting entity or its identity/jurisdiction is required; a Canadian SPE identifies itself at filing. The historical “CBC2 annual notification” is not the Canadian rule. |
| Currency | Do not replace the euro test with an assumed CAD amount. RC4651 accepts period-average Bank of Canada conversion rates and sets a conditional foreign-UPE near-equivalent January-2015 domestic-threshold policy for secondary reporting; establish the actual jurisdiction and threshold before relying on it. |

## Section 3 -- Arm's Length Standard

### 3.1 Definition

In the older rule, 247(2) applies to the specified taxpayer/partnership and non-arm's-length non-resident participants where the terms/conditions differ from those of arm's-length persons or the full paragraph (b) test applies. In the amended rule, (2)/(2.01) identify differing actual/arm's-length conditions (including an absent condition that would exist at arm's length), and **(2.02)** adjusts the quantum or nature of amounts. [older 247(2)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247-20210629.html); [amended 247(1.1)-(2.04)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html).

Delineate the amended transaction/series from its economically relevant characteristics: contractual terms insofar as consistent with conduct, actual functions/assets/risks and wider-group value generation, property/services, economic circumstances and business strategies. The statutory interpretation and method rules refer to the defined Transfer Pricing Guidelines. Do not merely reprice a written contract while ignoring conduct.

### 3.2 Accepted Methods

| Method | Accepted approach |
| --- | --- |
| Comparable Uncontrolled Price (CUP) | Recognised method; assess reliability and appropriateness |
| Resale Price Method (RPM) | Recognised method; assess reliability and appropriateness |
| Cost Plus Method (CPM) | Recognised method; assess reliability and appropriateness |
| Transactional Net Margin Method (TNMM) | Recognised method; assess reliability and appropriateness |
| Profit Split Method (PSM) | Recognised method; assess reliability and appropriateness |

The [T106 method codes](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t106/t106-25e.pdf) recognise these methods. Selection is not permission to choose whichever gives the preferred answer.

### 3.3 Preferred Method

Amended 247(2.04) requires selection and application of the most appropriate method in accordance with the defined Guidelines. CRA's TPM-14 explains the earlier guidance: consider strengths/weaknesses, functional suitability, reliable information and comparability. Where equally reliable, a traditional transaction method is preferred to a transactional profit method; CUP is preferred to another equally reliable method. That is different from universal interchangeability. TPM-14 carries a warning about subsequent legislative changes; the amended statute controls later-regime work. [247(2.03)-(2.04)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html); [TPM-14](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing/14-2010-update-oecd-transfer-pricing-guidelines.html).

### 3.4 Recharacterization Power

The older 247(2)(b) requires **both** that arm's-length persons would not have entered the transaction/series **and** that it can reasonably be considered not to have been entered primarily for bona fide purposes other than obtaining a tax benefit; paragraph (d) supplies the corresponding adjustment. Paragraph (c) addresses the case where only (a) applies. Do not omit the purpose limb.

The amended single adjustment structure can still involve **no transaction/series or a different transaction/series** in comparable arm's-length circumstances. It does not abolish that possibility. Select the actual year/period regime before applying the tests. [older 247(2)(a)-(d)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247-20210629.html); [amended definitions and (2)-(2.02)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html); [CRA explanation](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing.html).

## Section 4 -- Filing Obligations

| Obligation | Detail |
| --- | --- |
| Contemporaneous documentation | Prepare/obtain, update and provide on the conditions in 247(4); this is separate from sending an information return. |
| Form T106 | Annual Summary/Slips where the actual 233.1 population, transactions and aggregate gate qualify. |
| Form T1134 | Separate foreign-affiliate return, not triggered merely by filing T106. **HOLD** an actual T1134 filing/exemption/deadline conclusion pending the relevant 233.4 and case conditions. Check this point with one of our partner accountants. |
| Form RC4649 (CbCR) | Apply the group, Canadian UPE/local/SPE and qualifying-surrogate relief branches above. |
| CbC notification | No advance UPE/SPE notification; Canadian SPE status is identified at filing, not an annual Canadian CBC2 form. |
| Corporate tax return (T2) | Separate corporate return under 150(1)(a), including its Canadian-residence/business/property/tax conditions and charity exception; do not infer T2 scope from T106 alone. |

Sources: [247](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html), [233.1](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.1.html), [233.8](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.8.html), [RC4651](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/rc4651/guidance-on-country-country-reporting-canada.html), [CRA foreign-return overview](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing.html), [150(1)-(1.1)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-150.html).

## Section 5 -- Deadlines

| Item | Deadline |
| --- | --- |
| Documentation preparation | Person's filing-due date; partnership's actual/hypothetical section-229 date; subsequent material changes updated by the next applicable date. |
| Provision to CRA on request | Older three months / later 30 days after specified service of a written request under 247(4)(c); use the actual year/period beginning and service date. |
| Form T106 | Person's filing-due date under 233.1(2); partnership section-229 date under (3). Ordinary corporation six months; estate/trust 90 days; individual following 30 April or the qualifying 15 June business/spouse/common-law-partner branch. |
| Partnership timing | Regulation 229(5): all corporate members throughout the period, five months after period-end; all individual members throughout, following calendar year's 31 March; other composition, earlier of those dates. Under (6), discontinuance uses the earlier of 90 days after discontinuance and the ordinary (5) date for unfiled periods/parts. |
| Individual exceptions | The 15 June business branch excludes businesses whose expenditures were primarily the cost/capital cost of tax-shelter investments. For an individual dying after October and on/before the filing date that would otherwise apply, 150(1)(b) gives the later of that date and six months after death. The qualifying cohabiting spouse/common-law-partner branch in 150(1)(d)(iii) also uses the later of the ordinary date and six months after that death. Match the statutory relationship and death-date facts before applying either extension. |
| CbCR (RC4649) | Later of 12 months after reporting fiscal year-end and the applicable 30-day systemic-failure-notice date, under 233.8(6). |
| T2 corporate tax return | Within six months after taxation year-end under 150(1)(a). Filing and payment dates differ. |
| T2 tax payment | Generally two months after year-end. The three-month balance rule for Parts I, VI, VI.1 and XIII.1 needs CCPC status throughout the year, current-year claimed or prior-year allowed small business deduction, and the applicable prior-year taxable-income/business-limit test (including associated corporations). Use income before loss carrybacks. Amalgamation/winding-up cases require their special rules; **HOLD** that special-case date here. Check this point with one of our partner accountants. Instalments are separate. |

Authorities: [247](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html), [older 247](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247-20210629.html), [233.1](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.1.html), [Regulation 229(5)-(6)](https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-229.html), [150(1)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-150.html), [233.8(6)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.8.html), [T4012 balance-due conditions](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-before-you-start.html).

For an unassociated corporation, the prior year's taxable income must not exceed its business limit for that year. For an associated corporation, aggregate taxable incomes for all associated corporations' last tax years ending in the previous calendar year must not exceed their aggregate business limits for those years. Do not grant three months from the CCPC label alone.

## Section 6 -- Penalties

### 6.1 Transfer Pricing Penalty (s.247(3))

Use the applicable statutory definitions, not ordinary bookkeeping net adjustments. A taxpayer whose entire taxable income for the year is exempt from Part I is excluded from this subsection. [older 247(1), (3)-(5), (9)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247-20210629.html); [amended corresponding provisions](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html).

| Item | Detail |
| --- | --- |
| Capital / income components | Use the defined transfer pricing capital and income adjustments. Capital includes one-half of relevant non-depreciable-property ACB reductions and full relevant depreciable-property capital-cost reductions, with the statutory partnership allocation. Income adjustments exclude amounts included in capital adjustments; defined setoff adjustments use the corresponding increases/decreases. |
| Statutory base | Start with total capital plus income adjustments. Subtract the portions tied to qualifying cost contribution arrangements or the relevant reasonable efforts, and subtract only the defined capital/income setoffs meeting those same qualifying-arrangement/efforts conditions. It is not unrestricted netting of every upward and downward adjustment. |
| Trigger threshold | The resulting 247(3)(a) amount must be **greater than** the lesser of the applicable fixed amount (older CAD 5 million / later CAD 10 million) and 10% of the statutory gross revenue. Equality does not trigger this penalty. |
| Statutory revenue | Compute revenue without the adjustments/provisions specified in (3)(b)(i), apply the partnership allocation in (5), and disregard revenue-inflating transactions with the purpose in (9). The zero-income/loss partnership deemed-income rule is an allocation device, not a new filing threshold. |
| Penalty rate | 10% of the 247(3)(a) amount when the gate is exceeded; the gate is **not subtracted**. |
| Reasonable efforts defence | Apply the qualifying-arrangement/efforts exclusions to the relevant portions; the amended language concerns arm's-length-condition-based amounts and the relevant transaction/series. Complete documentation does not itself prove sufficient efforts. |
| Documentation impact | The deeming test is **247(4)**, not the (3)(b) gate. It includes due date, full content, continuing-year changes and written-request service/response. |

### 6.2 Other Penalties

[Section 162(7) and (10)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-162.html) controls the calculation; the [T106 instructions](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t106/t106-25e.pdf) warn that multiple Slip failures can be penalised. Simplified form headlines do not replace the statute.

| Offence | Penalty |
| --- | --- |
| Late T106 | Under 162(7), greater of CAD 100 and CAD 25 × days of continuing failure, capped at 100 days (CAD 2,500), per failure; subject to the statutory charity/other-penalty exclusions. |
| Knowing/gross-negligence T106 non-filing | Under 162(10)(a), or its mutually exclusive (b) knowing/gross-negligence demand-failure branch, use **(CAD 500 × A × B) − C**. A is at most 24 months, counting each month/part beginning with the due-date month under (a), or demand-service month under (b). B is 2 if a section-233 demand has not been complied with, otherwise 1. C is the 162(7) penalty for that return. CAD 12,000 / 24,000 are gross formula maxima before that offset, not automatic extra flat penalties. |
| Late / non-filed CbCR | Section 233.8 is expressly included in 162(10); the same applicable 162(7)/(10) late/non-filing conditions and offset must be assessed. RC4651 also discusses missing/incomplete information; this is not a calculation of every false-statement/omission or other sanction. |

Do not import the 162(10.1) asset-based sanctions from other foreign returns into T106; that subsection expressly excludes a 233.1 information return. Assess the actual return, each failure, knowledge/gross negligence, demand and dates before using a penalty result.

## Section 7 -- Advance Pricing Agreements (APA)

| Item | Detail |
| --- | --- |
| Availability / types | CRA's discretionary APA programme includes unilateral, bilateral and multilateral APAs; an application is not acceptance. |
| Governing guidance | IC94-4R2, 22 February 2024, replacing IC94-4R and its special release. |
| Application | Contact Competent Authority Services Division (CASD) for the prefiling process; treaty jurisdiction/programme and covered-transaction suitability matter. |
| Duration | Usually five prospective years, not a guarantee. Rollback is conditional, not automatically “up to five prior years”. |
| Rollback | IC94-4R2 paragraph 9 requires consistency of facts/circumstances and treaty time limits and incorporates TPM-11 criteria. TPM-11 describes open years, no prior TSO documentation request, matching facts, foreign administration and TSO acceptance, and appropriate waivers. It excludes unilateral rollback. It carries a legislative-change warning; do not infer an unconditional entitlement. |
| Fees / costs | The cited cost passages do not establish a zero application fee. **HOLD** the exact application-fee conclusion. Check this point with one of our partner accountants. CRA bears its officials' travel; taxpayer bears its own employees'/representatives' travel and independent-expert costs. Extraordinary critical costs may also be requested. |
| Processing time | Historical **2024** completed bilateral/multilateral cohort: **13** cases, mean **40.8 months** acceptance to completion (18.9 due diligence + 14.3 negotiations + 7.6 post-negotiations). This does not describe all 16 completions or predict a current case. The older “2–4 years” was not a service standard. |
| Annual compliance report | Required under the APA; IC94-4R2 paragraphs 94–98 specify reporting content/timing and potential cancellation for failure. |
| Key benefit | Protection from 247 transfer-pricing penalties for covered transactions depends on an effective APA and compliance with its terms/critical assumptions. It is not immunity from all administrative penalties or transactions outside coverage. |

Sources: [IC94-4R2 paragraphs 9–25, 36, 64, 94–103](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/ic94-4/international-transfer-pricing-advance-pricing.html), [TPM-11](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing/11.html), [CRA 2024 report, completion paragraph and table 2](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/competent-authority-services/advance-pricing-arrangements/2024-apa-program-report.html). The dated 2024 figures are retained as historical evidence, without asserting this is the latest report.

## Section 8 -- Safe Harbours

A general “no safe harbour / no exception” statement is too broad for this Guide. Distinguish actual statutory exclusions, separate information-return thresholds and the enabling prescribed simplification. None creates a universal 5% service-markup permission. [247(4.1), (7)-(7.1)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html); [233.1(4)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.1.html).

## Section 8 -- Safe Harbours

| Area | Detail |
| --- | --- |
| Low-value services | **HOLD** the original Canadian acceptance of 5% cost-plus: OECD guidance alone does not establish that permission in Canada. Do not use that markup as a Canadian safe harbour. Check this point with one of our partner accountants. |
| Interest rates | Section 247(7) excludes adjustment of specified interest on certain loans to controlled foreign affiliates where its Canadian-corporation, continuous-CFA and 17(8)(a)/(b) conditions are met; (7.1) separately covers qualifying guarantees. Do not infer a universal market-benchmark-only result. **HOLD** a particular loan/guarantee exclusion or interest/thin-cap result until the linked statutory and case conditions are established. Check this point with one of our partner accountants. |
| Simplified documentation (years beginning after 4 Nov 2025) | Amended 247(4.1) enables relief from (4) where prescribed conditions are met and prescribed documentation is made/obtained/provided in the prescribed manner. **HOLD** current prescribed eligibility/operational availability: the enabling clause alone does not prove an applicable prescription. Check this point with one of our partner accountants. |
| Small transactions | The T106 aggregate filing exception and Part III detail policy are separate. Neither establishes a blanket exemption from section 247 or reasonable-efforts documentation. |
| Form T106 threshold | Aggregate relevant fair market value ≤ CAD 1 million does not require T106 under the 233.1(4) gate; first establish statutory scope. |

### 8.1 Practical Risk Assessment

Use the original five areas as an **internal investigation checklist**, not as an asserted current CRA audit-priority list:

- Large/complex transactions and jurisdictions requiring closer investigation.
- Intangibles and cost-sharing arrangements.
- Intercompany loans and guarantees.
- Thin-capitalisation concerns.
- Canadian losses sustained over multiple years.

No audit likelihood or entitlement follows from ticking a box. The unsupported assertion of a current CRA increase or this exact ranking has been removed.

### 8.2 2025 Simplified Documentation

The 2025 reform topic now needs the enacted timing: Bill C-15 received Royal Assent on 26 March 2026; section 93(19) applies the amendments to taxation years and fiscal periods beginning after 4 November 2025. Section 247(4.1) is the prescribed-condition/documentation mechanism. Its enactment does not establish an individual taxpayer's eligibility or the present state of consultation. **HOLD** those unverified prescribed/operational outcomes. Check this point with one of our partner accountants. [CRA notice](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing.html); [enacted application provision](https://www.parl.ca/documentviewer/en/45-1/bill/C-15/royal-assent); [247(4.1)](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html).

## Section 9 -- Recent Developments

| Date / original topic | Treatment |
| --- | --- |
| August 2025 draft documentation | Historical draft background is not used as operative authority; use the enacted text and application provision. |
| November 2025 commencement / penalty topic | The operative boundary is a year/period beginning **after 4 November 2025**, enacted in March 2026; older CAD 5 million and later CAD 10 million fixed penalty gates remain subject to the 10%-revenue comparison. |
| 2025 written-request topic | Do not apply 30 days to every 2025 return: older three months / later 30 days depends on the same year/period boundary. |
| 2024 Pillar Two topic | **HOLD** a Pillar Two implementation, scope or filing conclusion here; the TP sources do not establish it. Check this point with one of our partner accountants. |
| Ongoing audit activity | Unsubstantiated growth/ranking claim removed; section 8.1 is only an investigation checklist. |
| Simplified documentation | Enabling provision retained, actual prescribed eligibility/operational status held in section 8.2. |

## Section 10 -- Interaction with Other Skills

| Related skill | Interaction |
| --- | --- |
| canada-bookkeeping | Workflow: retain and reconcile the records used in the actual TP analysis. |
| canada-corporate-tax | Section 247 adjusts relevant tax amounts; reconcile the actual adjustments into the corporate computation. |
| canada-gst-hst | **HOLD** a customs-value/GST consequence of a TP adjustment; an income-tax adjustment alone does not establish that separate treatment. Check this point with one of our partner accountants. |
| Thin capitalisation | Separate section 18(4) topic; this Guide does not establish a debt-to-equity limit or its application to a particular loan. **HOLD** that outcome. Check this point with one of our partner accountants. |
| Form T106 | Separate annual information return, with scope and aggregate gateway in section 2.2. |
| CbCR | RC4651 permits high-level TP risk assessment, other BEPS-risk assessment and economic/statistical analysis; the report alone is not conclusive pricing evidence or a substitute for detailed functional/comparability analysis. CRA says it will not use CbCR alone to reassess income. |

[247 adjustment provisions](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html); [RC4651, appropriate use](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/rc4651/guidance-on-country-country-reporting-canada.html).

## Conditional arithmetic diagnostics

The baseline had no numeric client case. These examples assume the relevant statutory scope and definitions are already established; they do not determine a reporting or penalty outcome. The gate example assumes the stated amount is the correct statutory penalty base after all required exclusions/adjustments, and the stated revenue is the applicable defined revenue. Actual statutory amounts and the reasonable-efforts/APA conditions must be established before applying the diagnostics to a case.

```oa-check
name: T106 aggregate arithmetic does not determine scope
inputs:
  first_relevant_counterparty: 600000
  second_relevant_counterparty: 400000
  additional_relevant_amount: 1
steps:
  - initial_aggregate: first_relevant_counterparty + second_relevant_counterparty
  - revised_aggregate: initial_aggregate + additional_relevant_amount
expected:
  initial_aggregate: 1000000
  revised_aggregate: 1000001
```

Exactly one million does not exceed the T106 filing gate; the second assumed aggregate does. Neither result excuses documentation or proves the underlying transactions are reportable. [ITA 233.1](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.1.html).

```oa-check
name: Conditional older and later penalty gates are not deductions
inputs:
  assumed_statutory_revenue: 60000000
  assumed_statutory_penalty_base: 7000000
  older_fixed_gate: 5000000
  later_fixed_gate: 10000000
steps:
  - revenue_gate: assumed_statutory_revenue * 0.10
  - older_gate: min(older_fixed_gate, revenue_gate)
  - later_gate: min(later_fixed_gate, revenue_gate)
  - conditional_penalty_after_gate_exceeded: assumed_statutory_penalty_base * 0.10
expected:
  revenue_gate: 6000000
  older_gate: 5000000
  later_gate: 6000000
  conditional_penalty_after_gate_exceeded: 700000
```

The assumed seven-million base exceeds either gate; once the applicable gate is exceeded the conditional result is 700,000, not ten percent of only the excess. This is not an individual assessment or permission to use ordinary gross netting. [Older 247](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247-20210629.html); [amended 247](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html).

```oa-check
name: Historical 2024 APA completion-stage mean reconciliation
inputs:
  due_diligence_months: 18.9
  negotiation_months: 14.3
  post_negotiation_months: 7.6
steps:
  - reported_combined_mean: due_diligence_months + negotiation_months + post_negotiation_months
expected:
  reported_combined_mean: 40.8
```

The original source's stage labels and actual cohort must govern interpretation; the arithmetic above is a reconciliation of its three reported means, not a new processing standard. [CRA 2024 APA report](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/competent-authority-services/advance-pricing-arrangements/2024-apa-program-report.html).

## Sources

The completed 21 November investigation and 25 November corrective work are reused. Bounded 30 November reads supply missing operative quotations and conditions; the private claims ledger records the actual scope and dates. Older administrative memoranda carry their own legislative-change warnings. The original 2025 coverage and historical accountant attribution remain unchanged.

Primary sources: [older section 247](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247-20210629.html); [amended section 247](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-247.html); [Bill C-15, section 93(19)](https://www.parl.ca/documentviewer/en/45-1/bill/C-15/royal-assent); [CRA transfer pricing](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing.html); [2025 T106 instructions](https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/t106/t106-25e.pdf); [233.1](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.1.html); [Regulation 229](https://laws-lois.justice.gc.ca/eng/regulations/C.R.C.,_c._945/section-229.html); [150](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-150.html); [233.8](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-233.8.html); [RC4651](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/rc4651/guidance-on-country-country-reporting-canada.html); [162](https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-162.html); [TPM-14](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing/14-2010-update-oecd-transfer-pricing-guidelines.html); [IC94-4R2](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/ic94-4/international-transfer-pricing-advance-pricing.html); [TPM-11](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/information-been-moved/transfer-pricing/11.html); [2024 APA report](https://www.canada.ca/en/revenue-agency/services/tax/international-non-residents/competent-authority-services/advance-pricing-arrangements/2024-apa-program-report.html); [T4012](https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4012/t2-corporation-income-tax-guide-before-you-start.html).

**Not yet confirmed:** Non-usable outcomes are limited to a blanket documentation-language entitlement, categorical Master/Local separate-filing exemption, actual prescribed simplification availability, the exact APA application fee, the unsupported 5% markup, case-specific linked loan/guarantee/thin-cap relief, T1134 scope/exemptions/deadline, amalgamation/winding-up payment dates, separate Pillar Two conclusions and customs/GST consequences. The supported TP, T106, CbCR, penalty and APA methods above remain usable within their stated conditions.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional before filing or acting upon.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `canada-transfer-pricing` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/canada-transfer-pricing. If neither is available, confirm every figure against the official source pages cited above before relying on it.
