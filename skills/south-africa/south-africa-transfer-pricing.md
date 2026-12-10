---
name: south-africa-transfer-pricing
description: Use this skill whenever asked about South Africa transfer pricing rules, documentation requirements, or SARS transfer pricing compliance. Trigger on phrases like "transfer pricing South Africa", "SA TP documentation", "SARS transfer pricing", "master file South Africa", "local file South Africa", "CbCR South Africa", "Section 31 ITA", "arm's length South Africa", or any question about intercompany pricing for South African entities.
version: 1.1
jurisdiction: ZA
tax_year: 2026
tax_year_notes: "2026-27, the 2027 year of assessment; apply each company financial year and reporting-fiscal-year anchor separately"
last_updated: 2026-12-08
depends_on:
  - transfer-pricing-workflow-base
category: transfer-pricing
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
reviewed_by: "Werner Britz"
reviewed_on: 2026-11-03
tier: 1
domain: transfer-pricing
---

# South Africa Transfer Pricing

## South Africa Transfer Pricing Skill v1.1

## 2027 scope and current-law controls

For an individual ordinary year, YoA 2027 runs from 1 March 2026 to 28 February 2027. A company’s financial year and an MNE reporting fiscal year need not coincide with that period. Do not replace those statutory anchors with the individual calendar. Existing human review metadata is preserved; this update does not claim a new professional approval.

Separate **record retention** under Notice 1334 from **submission** under Notice 1117. Notice 1117 paragraphs 2.1/2.2 identify reporting-entity branches independently of the R100 million transaction branch. Paragraph 2.3 requires a resident, the defined potentially affected transactions, aggregation without offsetting and an amount exceeding or reasonably expected to exceed R100 million. The local file is required there; the master file has the additional paragraph 2.3.1 group conditions. Exact equality with R100 million does not itself meet the exceeds limb. Notice 1334’s R5 million individual-transaction records sit within its paragraph 2 gateway, not an independent universal filing rule. [Notice 1117](https://www.sars.gov.za/lapd-lsec-tadm-pn-2017-02-notice-1117-gg-41186-20-october-2017/); [Notice 1334](https://www.sars.gov.za/wp-content/uploads/Legal/SecLegis/LAPD-LSec-TAdm-PN-2016-05-Notice-1334-GG-40375-28-October-2016.pdf).

**Current section 31 scope.** The SARS-linked consolidation (header Government Gazette 55220, 19 August 2026), section 31(1)–(7), was actually read on 8 December. The parties must be **connected persons or associated enterprises**, and the terms must differ from independent arm’s-length terms. Section 31(2) additionally requires the specified tax benefit before recalculating taxable income or tax payable. The four party routes are: resident/non-resident; non-resident/non-resident with a relevant South African PE; resident/resident with a relevant foreign PE; and non-resident/CFC in relation to a resident. The relevant transaction must relate to the stated PE where that branch says so. This is broader than a simple cross-border related-company sale, but not an automatic adjustment to every payment.

Section 31(4) modifies the connected-person definition for financial assistance and intellectual property/knowledge. Sections 31(5)–(7) contain distinct headquarter-company, qualifying CFC and specified long-term debt exclusions. Their conditions must be applied together, not inferred from a loan label: section 31(6) includes a qualifying foreign business establishment and a 67.5% comparative foreign-tax test with its treaty/credit and loss adjustments; section 31(7) requires the specified company relationship, no full redemption obligation within 30 years, the asset/liability redemption condition and no interest accrued in the year. **NON-USABLE for an actual exclusion** until the complete conditions and underlying records are established. Check an unresolved exclusion with one of our partner accountants. [Current section 31](https://sars.mylexisnexis.co.za/#/content-view;domainId=no9if).

**Secondary adjustment:** do not use the former current deemed-loan/official-interest/repayment-cure rule. Section 31(3), as reproduced in IN127’s statutory annexure, instead provides a deemed dividend in specie for a qualifying resident company or a deemed donation for a qualifying other resident, only where the resident and counterparty fall within the specified branches, on the last day of the six-month period following the affected assessment year. Its pre-1-January-2015 loan transition is historical. Primary adjustment, secondary event and actual dividends/donations tax are distinct; establish all current statutory conditions and the particular transaction before computing liability. [IN127 annexure and section 9.2](https://www.sars.gov.za/wp-content/uploads/Legal/Notes/Legal-IN-127-Determination-of-the-taxable-income-of-certain-persons-from-international-transactions-Intra-group-loans.pdf#page=43).

**APA:** the legislative framework is enacted and SARS describes a phased pilot beginning 1 September 2026. This is not universal availability or an assurance of acceptance, rollback or retrospective coverage. Read the current notices, qualifying DTA and pilot restrictions before advising an applicant. Ordinary advance tax rulings are not an assured substitute for a related-party pricing agreement. [Current SARS implementation](https://www.sars.gov.za/businesses-and-employers/large-business-and-international/implementation-of-advance-pricing-agreements-apas/).

**Thin capitalisation:** IN127 is dated 17 January 2023. Apply the factual arm’s-length debt/rate analysis; do not use a 3:1 starting point or safe harbour attributed to that note. Its background records withdrawal of PN2 for years commencing on or after 1 April 2012. Its dated APA statements do not override the later enacted framework/current pilot.

**Not yet confirmed / NON-USABLE:** actual application of section 31(4)–(7) exclusions and section 1 definitions to ownership/treaty/PE/CFC facts, complete CbC schema and local-filing exceptions, actual penalty behaviour, voluntary-disclosure eligibility and remission entitlement, APA notice eligibility/fees and any taxpayer’s actual filing or admission. Unproved historical trend/first-ever claims and universal absence of any safe harbour are not usable guidance. Check these points with one of our partner accountants.

## Section 1 -- Quick Reference

**Quick Reference table**

| Field | Value | Source |
| --- | --- | --- |
| Country | South Africa (Republic of South Africa) | [Official source](https://www.oecd.org/en/countries/south-africa.html) |
| Tax authority | South African Revenue Service (SARS) | [Official source](https://www.sars.gov.za/businesses-and-employers/companies/) |
| Key TP legislation | Section 31, Income Tax Act 58 of 1962 | [Official source](https://sars.mylexisnexis.co.za/#/content-view;domainId=no9if) |
| Documentation | Public Notice 1117 (under Tax Administration Act, 2011); CbC Regulations (GN R.1598, Dec 2016) | [Official source](https://www.sars.gov.za/lapd-lsec-tadm-pn-2017-02-notice-1117-gg-41186-20-october-2017/) |
| Interpretation Note | SARS Interpretation Note 127 (thin capitalisation and TP for loans) | [Official source](https://www.sars.gov.za/wp-content/uploads/Legal/Notes/Legal-IN-127-Determination-of-the-taxable-income-of-certain-persons-from-international-transactions-Intra-group-loans.pdf) |
| OECD relationship | OECD lists South Africa as a Key Partner; apply the South African law’s specific OECD references | [Official source](https://www.oecd.org/en/countries/south-africa.html) |
| OECD/G20 Inclusive Framework membership | South Africa is listed in the membership document updated 5 December 2025; membership is distinct from signing or ratifying a treaty | [Official source](https://www.oecd.org/content/dam/oecd/en/topics/policy-issues/beps/inclusive-framework-on-beps-composition.pdf) |
| Currency | ZAR (South African Rand) | [Official source](https://www.sars.gov.za/lapd-lsec-reg-2016-07-regulation-r1598-gg40516-23-december-2016/) |
| Documentation language | English official workflow; an exclusive legal language mandate is unproved and NON-USABLE until checked | [Official source](https://www.sars.gov.za/lapd-lsec-tadm-pn-2017-02-notice-1117-gg-41186-20-october-2017/) |

Guide version: 1.1.

## Section 2 -- Documentation Requirements

### 2.1 Documentation Threshold

**Documentation Threshold table**

| Item | Detail |
| --- | --- |
| Mandatory TP documentation (Master File + Local File) | Distinguish Notice 1334 retention from Notice 1117 submission. Apply all reporting-entity and paragraph 2.3 resident/defined-transaction gates above; master file has an additional group condition |
| Individual transaction records | Notice 1334 paragraph 4: exceeds or reasonably expected to exceed R5 million within the paragraph 2 recordkeeping gateway; not a standalone filing rule |
| Below threshold | Must still substantiate arm's length pricing; TP policy/strategy recommended |

### 2.2 Master File

**Master File table**

| Item | Detail |
| --- | --- |
| Required? | Master: apply Notice 1117 paragraph 2.3.1 additional group conditions or the independent reporting-entity branch. Local: apply paragraph 2.3 or the independent reporting-entity branch |
| Format | OECD-aligned (BEPS Action 13) |
| Filing | 12 months from the correct Notice 1117 paragraph 3.1/3.2 anchor; see deadlines below |
| Size limit | SARS May 2026 guide: 5MB per document, at most 20 documents, 100MB combined. PDF conversion recommendation is not proof of an exclusive statutory format; actual portal constraints must be checked |

### 2.3 Local File

**Local File table**

| Item | Detail |
| --- | --- |
| Required? | Master: apply Notice 1117 paragraph 2.3.1 additional group conditions or the independent reporting-entity branch. Local: apply paragraph 2.3 or the independent reporting-entity branch |
| Format | OECD-aligned; entity-specific analysis of material transactions |
| Filing | 12 months from the correct Notice 1117 paragraph 3.1/3.2 anchor, not an interchangeable assessment/financial year |
| Content | All material transactions, FAR analysis, method selection, comparables, financial data |

### 2.4 Country-by-Country Report (CbCR)

**CbCR table**

| Item | Detail |
| --- | --- |
| Threshold | Ordinary R10 billion group-revenue test uses the immediately preceding fiscal year. Identify the SA reporting entity and applicable UPE/constituent/surrogate/exchange exceptions; the constituent-entity branch can involve EUR750 million. Full application is held pending the current regulations and facts |
| Filing deadline | 12 months after last day of reporting FY of MNE group |
| Filing method | Electronic (CbC01 form via SARS eFiling) |
| Format | Per BEPS Action 13 / OECD Annex III |
| Effective | From fiscal years beginning on/after 1 January 2016 |

## Section 3 -- Arm's Length Standard

### 3.1 Definition

- **Arm's length definition** — Section 31(2): establish an affected transaction, differing arm’s-length terms and the statutory tax-benefit conditions. Include applicable associated-enterprise, PE and CFC branches rather than assuming connected persons alone. The four statutory party routes are set out above; actual structure and exclusion entitlement remain held.  _(Section 31(2), Income Tax Act 58 of 1962)_

### 3.2 Connected Persons

- **Connected persons definition** -- Do not use a universal greater-than-50% test. Section 1 includes relatives and qualifying trusts/beneficiaries, partnership relationships (with the qualifying-investor exception), company group/ownership/control relationships and close-corporation relationships, plus reciprocal connection. The company branches distinguish the modified group threshold of more than 50%, specified at-least-20% interests and management/control conditions. Paragraph (d)(v)'s ordinary 20% company branch also has a no-majority-voting-holder condition; section 31(4) disregards that condition for the specified financial-assistance/IP/knowledge transactions. Apply the entire relevant branch, indirect/connected-person aggregation and the separate associated-enterprise test to the actual structure. [Current section 1, connected person](https://sars.mylexisnexis.co.za/#/content-view;domainId=xj9if).

### 3.3 Accepted Methods

**Accepted Methods table**

| Method | Accepted |
| --- | --- |
| Comparable Uncontrolled Price (CUP) | Yes |
| Resale Price Method (RPM) | Yes |
| Cost Plus Method (CPM) | Yes |
| Transactional Net Margin Method (TNMM) | Yes |
| Profit Split Method (PSM) | Yes |

### 3.4 Preferred Method

- **Preferred method rule** — SARS follows OECD "most appropriate method" principle. CUP preferred where reliable comparables available. The ABD Limited Tax Court case (2024) confirmed CUP methodology based on prior independent party agreements.  _(ABD Limited Tax Court case (2024))_

### 3.5 Deemed Loan Rule (Secondary Adjustment)

- **Deemed loan rule** — Former deemed-loan treatment is historical. Apply the current qualifying company dividend-in-specie / other resident donation branch and timing above; actual liability and current full conditions remain held. No general repayment cure or official-interest rule is certified.  _(Section 31(3), Income Tax Act 58 of 1962)_

## Section 4 -- Filing Obligations

**Filing Obligations table**

| Obligation | Detail |
| --- | --- |
| Master File + Local File | SARS eFiling; independent reporting-entity branches and the qualified R100m branch above, not amount alone |
| CbCR (CbC01 form) | Annual electronic filing via eFiling |
| Income Tax Return (ITR14) | Annual; current related-party field triggers and complete return are NON-USABLE until checked for the entity |
| International Tax compliance | Establish current supplementary schedules and triggers before filing; no complete current schema certified |
| Below-threshold entities | Arm’s-length records remain necessary; being below R100m does not exclude independent CbC/reporting-entity filing obligations |

## Section 5 -- Deadlines

**Deadlines table**

| Item | Deadline |
| --- | --- |
| Master File + Local File filing | Notice 1117 paragraph 3.1: 12 months after Reporting Fiscal Year for paragraphs 2.1/2.2; paragraph 3.2: 12 months after person’s financial year for paragraph 2.3 |
| CbCR filing | 12 months after last day of reporting FY of MNE group |
| ITR14 corporate tax return | 12 months after end of year of assessment |
| Provisional tax | Ordinary full-year company: first six months from start, second year-end; establish exemptions and short-year rules separately |
| Secondary adjustment (former deemed-loan rule) | Historical loan transition only; current qualifying dividend/donation event and six-month timing above. No current repayment cure certified |

## Section 6 -- Penalties

### 6.1 Understatement Penalty (Section 222-223, Tax Administration Act)

**Understatement Penalty table**  _(Section 222-223, Tax Administration Act)_

| Behaviour | Standard case | Obstructive/repeat | Qualifying voluntary disclosure after audit/investigation notification | Qualifying voluntary disclosure before notification | Source |
| --- | --- | --- | --- | --- | --- |
| Substantial understatement | 10% | 20% | 5% | 0% | [TAA 223(1)](https://sars.mylexisnexis.co.za/#/content-view;domainId=xo2je) |
| Reasonable care not taken in completing return | 25% | 50% | 15% | 0% | [TAA 223(1)](https://sars.mylexisnexis.co.za/#/content-view;domainId=xo2je) |
| No reasonable grounds for tax position | 50% | 75% | 25% | 0% | [TAA 223(1)](https://sars.mylexisnexis.co.za/#/content-view;domainId=xo2je) |
| Impermissible avoidance arrangement | 75% | 100% | 35% | 0% | [TAA 223(1)](https://sars.mylexisnexis.co.za/#/content-view;domainId=xo2je) |
| Gross negligence | 100% | 125% | 50% | 5% | [TAA 223(1)](https://sars.mylexisnexis.co.za/#/content-view;domainId=xo2je) |
| Intentional tax evasion | 150% | 200% | 75% | 10% | [TAA 223(1)](https://sars.mylexisnexis.co.za/#/content-view;domainId=xo2je) |

Section 221 defines a repeat case as a second or further case of a listed behaviour within five years of the previous case. A substantial understatement requires prejudice **exceeding the greater of 5% of properly chargeable/refundable tax and R1 million**; this is not every tax shortfall. [Current section 221](https://sars.mylexisnexis.co.za/#/content-view;domainId=vo2je).

Section 222 applies the **highest applicable** percentage to each statutory shortfall. The base can include tax chargeable, excess refunds and tax-valued carry-forward losses/benefits, with duplicate tax/refund amounts removed. For a failure to file, the accepted-understatement tax is treated as nil. The statutory maximum-rate rule for valuing the loss/benefit and the same-ETI-amount penalty offset must also be considered. Voluntary-disclosure columns require qualification for that relief; merely writing to SARS early does not award them. No actual behaviour, relief or penalty assessment is determined. [Current section 222](https://sars.mylexisnexis.co.za/#/content-view;domainId=wo2je).

### 6.2 Administrative Penalties

**Administrative Penalties table**

| Offence | Penalty |
| --- | --- |
| Late/non-filing of returns | Section 211: R250–R16,000 bands use preceding-year assessed loss/taxable income, with special classifications and unknown-income adjustment. Recurrence follows the address/notice branches and 35/47-month limits below. Actual prescribed incidence and remission remain held |
| Failure to file CbCR | NON-USABLE as an automatic penalty trigger: establish the applicable public notice, section 210 exclusions and actual case first |
| Inadequate documentation on audit | Apply TAA sections 95/102 conditions; taxpayer deduction/position onus does not displace SARS’s burden for reasonable estimation and understatement facts |

Section 210 requires an obligation imposed by or under a tax Act **and listed in a Commissioner’s public notice**. It excludes the specified percentage-based payment penalties, non-compliance already subject to an understatement penalty, and reportable-arrangement/mandatory-disclosure penalties. Section 211(2) increases the fixed amount for each month or part-month of unremedied non-compliance after its one-month trigger: the deliverable-assessment/current-address branch is limited to 35 months from assessment; the no-current-address/unable-to-deliver branch to 47 months after non-compliance. Special section 211(3) company/group/exempt-entity classifications and section 211(4)–(5) unknown-income estimates/adjustments also matter. These are statutory limits, not an actual penalty award. [Section 210](https://sars.mylexisnexis.co.za/#/content-view;domainId=ko2je); [section 211](https://sars.mylexisnexis.co.za/#/content-view;domainId=lo2je).

Section 95 permits estimation for a missing return, incorrect/inadequate return or relevant material, or an unanswered relevant-material request after more than one request. The estimate must use information readily available to SARS. Estimation does not remove the return/material obligation; the specific correction, objection and extension conditions still apply. Section 102 places the listed deduction/position onus on the taxpayer, while SARS bears the burden for the reasonableness of a section 95 estimate and the facts supporting an understatement penalty. [Section 95](https://sars.mylexisnexis.co.za/#/content-view;domainId=dl2je); [section 102](https://sars.mylexisnexis.co.za/#/content-view;domainId=kl2je).

### 6.3 Bona Fide Defence

- **Bona fide inadvertent error -- 2026 change:** current section 223(3)(a), substituted by Act 4 of 2026 (general commencement 1 April 2026 under section 26(2)), requires remission of a penalty imposed for a **substantial understatement** where it results from a bona fide inadvertent error. Do not treat older section 222 wording or a 2024 judgment as a general current exemption from every understatement penalty. Section 223(3)(b) has a separate full-disclosure and timely independent-tax-practitioner-opinion route, with all its conditions. Earlier-event/transition questions, actual behaviour, remission, administrative penalties, tax and interest require their own legal analysis; check an unresolved case with one of our partner accountants. [Current section 223](https://sars.mylexisnexis.co.za/#/content-view;domainId=xo2je).

## Section 7 -- Advance Pricing Agreements (APA)

**APA table**

| Item | Detail |
| --- | --- |
| Availability | Enacted framework; phased pilot from 1 September 2026, subject to notices, DTA and transaction/applicant eligibility |
| Current mechanism | APA programme under TAA Part IA; ordinary ATR is not an assured related-party pricing substitute |
| MAP | Available under South Africa's DTA network |
| Bilateral APA | May be achieved through MAP/competent authority negotiations |
| Formal APA legislation | Act 18 of 2023 introduced the framework; SARS dates effect to 22 December 2023. Actual admission/terms are not established here |
| Alternative | Proper documentation and qualifying treaty dispute routes; no promise that an ordinary ATR covers related-party pricing |

## Section 8 -- Safe Harbours

No universal absence of every current safe harbour is certified. Do not infer a fixed safe-harbour debt ratio from IN127; establish the actual category and law.

## Section 8 -- Safe Harbours

**Safe Harbours table**

| Area | Detail |
| --- | --- |
| Low-value services | No automatic safe harbour established here; current simplifications/category conditions held |
| Interest rates | No automatic safe harbour established by this Guide; apply IN127 and the actual statutory debt/rate conditions |
| Thin capitalisation | No 3:1 starting point from IN127. Establish actual arm’s-length debt amount and interest; old PN2 regime withdrawn for post-1-April-2012 years |
| General | Apply section 31 affected-transaction, party, differing-term, tax-benefit and exception conditions above; documentation thresholds do not replace the substantive test |

## Section 9 -- Recent Developments

**Recent Developments table**

| Date | Development |
| --- | --- |
| February 2024 | ABD Limited v CSARS -- internal CUP accepted on the case’s historical facts; first-ever/current precedent status unconfirmed |
| 17 January 2023 | IN127: guidance on intra-group loans; later operational developments require current sources |
| 2024 | Historical audit-focus assertion on royalties, fees and IP: unverified, NON-USABLE as a current enforcement trend |
| 2023 | Historical pre-enactment discussion only; this is not a claim that Pillar Two remains unlegislated. Current Global Minimum Tax application is outside this Guide and referred |
| 2017 | CbCR reporting effective; Public Notice 1117 documentation requirements |
| 2016 | CbC Regulations published (GN R.1598) |
| Ongoing | Historical enforcement-trend assertion retained as unverified, NON-USABLE |
| 2026 | Phased APA pilot from 1 September; actual eligibility/admission held |

## Section 10 -- Interaction with Other Skills

**Interaction with Other Skills table**

| Related skill | Interaction |
| --- | --- |
| south-africa-corporate-tax | TP adjustments under s.31 directly affect taxable income |
| south-africa-vat | TP adjustments may affect open market value for VAT purposes |
| south-africa-bookkeeping | TP documentation builds on IFRS-compliant accounting records |
| Thin capitalisation (IN 127) | Interacts with TP for intercompany loan pricing |
| Secondary adjustment (s.31(3)) | Qualifying dividend in specie/donation and timing; former-loan transition is historical |
| Exchange control | Cross-border pricing has exchange control implications (SARB) |
| CbCR | SARS uses CbCR for risk assessment and audit selection |

## Rates and thresholds

> Reviewed against the cited tax authorities by **Werner Britz** on 2026-06-12.
> Items flagged for further clarification are tracked separately and excluded here.
> This block is generated from verified `skill_facts` — edit the facts, not the prose.

## Sources

Not yet confirmed: actual exclusion, CbC schema/local-filing exception, penalty notice/case, APA admission, language exclusivity and safe-harbour claims identified above remain NON-USABLE and referred.

- 2026-12-08: OECD South Africa relationship paragraph and current linked Inclusive Framework membership document (updated 5 December 2025), actual relevant paragraph/English membership row read on 8 December 2026: https://www.oecd.org/en/countries/south-africa.html ; https://www.oecd.org/content/dam/oecd/en/topics/policy-issues/beps/inclusive-framework-on-beps-composition.pdf
- 2026-12-08: Current Tax Administration Act consolidation, header Government Gazette 54447, 1 April 2026: sections 221, 222(1)–(6) and 223(1)–(3) actual definitions, shortfall/highest-rate provisions, full table and remission conditions read on 8 December 2026, sections 80(1), 95, 102, 210 and 211 also actually read 2026-12-08; including Act 4 of 2026 sections 20–21 and 26(2) actually read in the amending Act: https://sars.mylexisnexis.co.za/#/content-view;domainId=xo2je ; https://sars.mylexisnexis.co.za/#/content-view;domainId=wo2je ; https://sars.mylexisnexis.co.za/#/content-view;domainId=vo2je ; https://www.sars.gov.za/wp-content/uploads/Legal/AmendActs/Legal-LPrim-AA-2026-02-Tax-Administration-Laws-Amendment-Act-4-of-2026-GG-54447-1-April-2026.pdf

- 2026-12-08: Current Income Tax Act consolidation, header Government Gazette 55220, 19 August 2026: section 31(1)–(7) and section 1 connected-person definition actually read on 8 December 2026. Sections 31(5)–(7) actual exemption entitlements remain held pending complete taxpayer facts: https://sars.mylexisnexis.co.za/#/content-view;domainId=no9if ; https://sars.mylexisnexis.co.za/#/content-view;domainId=xj9if

- 2026-11-22 completed read; 2026-12-08 applicability check: IN127 dated 17 January 2023: completed 22 November 2026 selected-section proof reused; 8 December targeted actual background and statutory annexure sections 31(1)–(3) read for missing literal provenance. Not a full current-law consolidation: https://www.sars.gov.za/wp-content/uploads/Legal/Notes/Legal-IN-127-Determination-of-the-taxable-income-of-certain-persons-from-international-transactions-Intra-group-loans.pdf
- 2026-11-22 completed read reused, applicability checked 2026-12-08: Notice 1117 operative English paragraphs 2–4: https://www.sars.gov.za/lapd-lsec-tadm-pn-2017-02-notice-1117-gg-41186-20-october-2017/
- Notice 1334, CbC Regulations R1598, May 2026 filing guide, Act 18 of 2023, TAA penalty tables and ABD judgment: bounded completed 22 November proof reused with its scope/holds; not a new full-source read. PN7’s recorded direct-capture 403 is preserved and not retried or worked around.
- 2026-11-22 completed read reused, applicability checked 2026-12-08: Current SARS APA implementation actual overview/pilot/eligibility text read 8 December 2026: https://www.sars.gov.za/businesses-and-employers/large-business-and-international/implementation-of-advance-pricing-agreements-apas/

## Threshold arithmetic controls

These check amount comparisons only, not residency, statutory aggregation, reporting-entity status or an actual filing obligation. Expected-to-exceed is an independent limb even where the actual amount equals the threshold.

```oa-check
name: Actual aggregate exactly R100 million does not exceed R100 million
inputs:
  actual_aggregate: 100000000
  threshold: 100000000
steps:
  - excess: actual_aggregate - threshold
expected:
  excess: 0
```

```oa-check
name: Netting cannot replace gross aggregation in the threshold comparison
inputs:
  first_potentially_affected_transaction: 60000000
  second_potentially_affected_transaction: 50000000
steps:
  - aggregate_without_offset: first_potentially_affected_transaction + second_potentially_affected_transaction
expected:
  aggregate_without_offset: 110000000
```

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional before filing or acting upon.
