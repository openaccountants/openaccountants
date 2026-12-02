---
name: financial-reporting-workflow-base
description: "Foundation workflow base for financial-reporting (US GAAP and IFRS) content skills. Contains the universal runbook, the two-layer output contract (reference layer + executable computation layer), the journal-entry format, the dual-standard convention, the AUDIT FLASH POINT marker convention, conservative-default principle, the structured question form, and the universal self-checks. This skill provides workflow architecture only - it contains no standard-specific recognition or measurement content. It MUST be loaded alongside a topic content skill (e.g. us-gaap-asc606-revenue, ifrs15-revenue) that provides the actual recognition, measurement, presentation, and disclosure rules. This base is the foundation every financial-reporting content skill loads on top of."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/financial-reporting-workflow-base"
  jurisdiction: "GLOBAL"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# Financial Reporting Workflow Base

## Scope

This is the shared runbook for the OpenAccountants US GAAP / IFRS content skills. Load it with the financial-reporting router and the applicable topic edition. It specifies working-paper structure, evidence intake, citation traces, journal format, judgement escalation and checks. It does not supply its own recognition/measurement rules or produce accounting without a supported topic.

For this internal workflow, the intended preparer is a controller, financial accountant, audit associate or other qualified preparer, with a credentialed reviewer responsible for the actual engagement. Outputs are draft working papers, entries and a reviewer brief. They are not filed financial statements, an audit/assurance opinion or sufficient audit evidence merely because this workflow was followed.

**Currency:** workflow version 0.2 was dated 14 November 2026; this version 0.3 is dated 30 November 2026. These are document dates, not effective dates shared by the standards. Topic content states its own governing standard, edition, amendment, transition and local adoption. Recheck those and the current library inventory for the reporting period.

### Quick reference

| Stage | Required outcome |
|---|---|
| Before computation | Evidenced reporting basis, scope, documents, period and material missing facts |
| Reference layer | Applicable rule and paragraph, with source/version/conditions |
| Executable layer | Supported conclusion and only the entries/disclosures actually required |
| Incomplete facts | Targeted intake, supported estimates where allowed, or explicit conditional scenarios; hold unsupported final conclusions |
| Dual reporting | Separate supported runs and reconciliation; missing edition is a gap |
| Delivery | Self-checks, reviewer brief and honest authorship/review status |

## Ask the client first

Use the router's framework/scope handoff and first read the supplied documents and existing material. Obtain unresolved facts in one structured block, grouped by the rule/decision they unlock: contract parties and substance; reporting entity/basis/period; dates; consideration and terms; estimates/valuation inputs; elections/transition; related parties and existing accounting; required deliverable. Avoid asking again for facts already evidenced.

For each missing item state its purpose, the decision affected and the document/evidence needed. Do not promise to replace an unknown decisive fact with a preferred accounting treatment. Topic-specific questions belong here, after the router's initial framework gate.

## The method, step by step

The following sections are internal output and evidence policy unless an accounting-standard paragraph is explicitly cited. The applicable standard controls recognition, measurement, presentation and disclosure; the template does not create an entry or disclosure requirement.

### Section 1 - The two-layer output contract

Produce both layers unless the user requests only one, while still making limitations and governing rules clear.

#### Layer A - Reference layer (the rules)

State the applicable topic's recognition, measurement, presentation and disclosure rules in your own words, with the governing paragraph, version, effective/transition conditions and primary source. A rule number alone is not evidence that its scope fits the facts. Examples of citation identifiers are ASC 606-10-25-1, IFRS 15.31, IAS 32.16 and ASC 842-10-15-3; these examples are not a statement that all four apply to a transaction. The reference layer answers what the applicable standard requires and where it is written.

Use the topic's supported decision path. Check IFRS 15.5–6 scope first. For a customer contract partly governed by another Standard, IFRS 15.7(a) first applies that Standard's specified separation/initial measurement; paragraph 7(b) supplies IFRS 15 separation/initial measurement when the other Standard does not specify it. IAS 32.2–4 governs presentation, including issuer classification and offsetting, complementing IFRS 9 recognition/measurement and IFRS 7 disclosure, with specified exclusions. Sources: https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ifrs15.html; https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ias32.html.

#### Layer B - Executable layer (the computation)

Apply the evidenced facts through Layer A and link each step to its rule. Deliver the supported recognition/measurement/classification conclusion; initial and subsequent entries where needed; amounts and captions affected in the primary statements; and the transaction's disclosure checklist. A classification-only or disclosure-only task may require no journal entry or subsequent schedule: say why rather than inventing one. No computation without a supported cited rule. Preserve uncertainty and identify which missing facts prevent a final result.

### Section 2 - The dual-standard convention

US GAAP and IFRS editions are separate skills where both actually exist. Confirm the current inventory. For example the IFRS presentation skill and its worked companion do not establish a US GAAP twin.

For confirmed local/group bases, run each supported applicable edition separately and show conclusions, entries, statement/disclosure effects and reconciliation side by side. Distinguish group conversion work from separate statutory statements. A divergence section is an editorial requirement for comparable supported editions, not a requirement imposed by an accounting standard. Where a comparison or edition is absent, state the missing coverage and obtain supported sources/review for that leg. Do not merge incompatible frameworks or infer a second full reporting set from a foreign parent.

### Section 3 - Journal entry format

Use this template for every entry actually required by the supported topic:

```text
[Date / period] - [Event description] - driving rule: [standard / paragraph]
Dr  [Account caption]   [amount]
Cr  [Account caption]   [amount]
Memo: [inputs, calculation and rule producing each amount]
Check: [total debits] = [total credits]
Statement mapping: [caption to asset, liability, equity, revenue, expense or OCI]
```

Include multiple debit/credit lines where the transaction requires them. Every entry must balance and state that check. Map the captions to actual statement lines; distinguish cash-flow presentation from recognition. For present values, allocations and estimates show the rate/term, standalone selling prices, fair values or other inputs, their source/date and the Layer A rule used.

Show applicable subsequent periods, including discount unwinding, amortisation, remeasurement and reclassification. If one is not applicable, say so. The template does not require all of these effects for every transaction, and it supplies no measurement assumptions of its own.

### Section 4 - AUDIT FLASH POINT convention

Use the marker as an **internal reviewer checklist**, with factual support for any specific external regulator/auditor assertion:

> **⚑ AUDIT FLASH POINT -** [judgement; why sensitive; applicable rule; evidence; alternatives; statement/disclosure effect; unresolved facts and reviewer decision]

Retain the original families: estimates/significant judgements; related-party and non-arm's-length terms; cut-off/period-end timing; principal versus agent and gross versus net; classification affecting EBITDA, leverage or current ratio; movements between profit/loss and OCI or between periods. These are prompts, not an assertion that every item is actively challenged by SEC, FRC or ESMA. Surface each triggered point in the reviewer brief.

As a workflow control, do not accept disclosure as a substitute for supported accounting and evidence. For financial statements filed with the SEC, Regulation S-X 4-01(a)(1) presumes non-GAAP statements misleading or inaccurate despite disclosure, unless the Commission otherwise provides. Paragraph (a)(2) permits IFRS as issued by the IASB for foreign private issuers, subject to the applicable form; another comprehensive basis requires the specified US GAAP/Regulation S-X reconciliation unless the applicable form provides otherwise. Establish the permitted basis before drawing a compliance conclusion. Source: https://www.ecfr.gov/current/title-17/chapter-II/part-210/section-210.4-01.

### Section 5 - Conservative-default principle: evidence and neutral judgement

Use caution as an evidence control. If a decisive fact is missing, obtain evidence or stop the unsupported final conclusion. A permitted estimate can be prepared using the governing standard's required method and support; a conditional scenario must state its assumptions, effect and facts that would change it. Do not silently choose favourable or unfavourable accounting.

For IFRS, apply the specific Standard under IAS 8.7. If none applies, IAS 8.10–12 requires relevant, reliable policy judgements, considering similar IFRS requirements before Framework concepts; other literature cannot conflict with that hierarchy. Neutrality/prudence is not deliberate overstatement or understatement. The Conceptual Framework 2.12–2.19 explains the principle; SP1.2 prevents it overriding a Standard. The 2026 issued IAS 8 compilation includes IFRS 18 consequential amendments: IAS 8.54J applies them only when the entity applies IFRS 18. IFRS 18 applies for annual periods beginning on or after 1 January 2027, with early application permitted and disclosed; establish actual adoption rather than importing later provisions into 2026 work. Sources: https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ias8.html; https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/cf.html. IFRS 18 applicability source: https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ifrs18.html#IFRS18_C1. These are scoped IFRS anchors, not a complete topic treatment.

FASB identifies the Codification as authoritative GAAP for nongovernmental entities; an Accounting Standards Update communicates amendments but is not itself authoritative. Use the actual applicable current US GAAP topic text. No current Codification treatment is established by this base or by an ASU summary. Source: https://storage.fasb.org/ASU%202021-08.pdf (frontmatter only).

An instruction to take an "aggressive" position and a named reviewer cannot authorize noncompliance. Where a standard permits an option or significant judgement, record the lawful alternatives, evidence, selected policy and responsible reviewer. Escalate an unsupported requested result; never treat client preference as the governing rule.

### Section 6 - Structured intake (the question form)

Ask unresolved material facts together, not piecemeal. Example:

> "To apply [topic] under [basis/period], I still need [fact/document], used in [step/rule]. If unavailable, [specific conclusion] remains open; I can show [clearly conditional scenario] if useful. Any estimate must meet [governing rule]."

Group by the Layer A decision. State evidence already read and avoid repeating it. No essential fact is guessed.

### Section 7 - Universal self-checks

- [ ] Both requested layers produced; every executable step traces to an applicable reference rule.
- [ ] Every required journal entry balances, with total debits/credits shown.
- [ ] Every caption maps to a primary-statement line; no fabricated entry for a no-entry task.
- [ ] Applicable subsequent periods shown, or not-applicable reason stated.
- [ ] Every figure traces to an evidenced input or rule; no unsourced numbers.
- [ ] Standard edition, effective date/transition and local adoption match the reporting basis/period.
- [ ] Each confirmed dual basis has a separate supported run; divergence/reconciliation and missing coverage recorded.
- [ ] Every triggered AUDIT FLASH POINT appears in the reviewer brief.
- [ ] Missing facts, supported estimates and conditional assumptions are explicit; no unsupported conservative/aggressive accounting default.
- [ ] Transaction disclosure checklist produced with references, or not-applicable reason.
- [ ] Authorship/source-check/independent-review/attestation status described accurately; engagement reviewer sign-off remains separate.

### Section 8 - Output specification

Deliver in this order, marking a part not applicable where justified:

1. **Conclusion:** supported outcome, framework/period and driving rule; if incomplete, say which conclusion cannot yet be reached.
2. **Reference-layer trace:** decision path, conditions and citations.
3. **Journal entries:** Section 3 initial/subsequent entries and calculations where required.
4. **Statement impact:** balance sheet, profit/loss, OCI, cash flow and relevant metrics, without inventing effects.
5. **Disclosure checklist:** triggered requirements with paragraph references.
6. **Reviewer brief:** judgements, all triggered flash points, estimates/conditional assumptions, lawful options, missing facts/coverage and decisions the qualified reviewer must clear.
7. **Divergence note:** supported differences and reconciliation for relevant confirmed dual bases; otherwise state the limited comparison.

### Section 9 - Verification status and disclaimer

Describe who authored, which sources were checked, whether an independent source review occurred, and any actual accountant attestation separately. Neither the tier value nor an AI check proves human sign-off. Read this workflow's and each topic's current authorship and attestation status from the actual published record; this document does not set that status. Do not reuse the former two-label quality-tier definitions as evidence of professional review.

These skills provide computational and interpretive reference material. They are not an audit, an assurance engagement or a substitute for professional judgement. Recognition, measurement and disclosure often turn on entity-specific facts and significant judgement. Under this workflow's internal delivery policy, have the actual output reviewed and signed by a qualified accountant before incorporating it into financial statements relied on by third parties; an independent source-reading record is not that engagement sign-off.

## When to refuse or refer

Refuse an unsupported final conclusion when the framework, governing scope, decisive facts or required source/edition is missing. Preserve a supported bounded portion and explicit conditional outcomes where useful. Refer uncovered standards, complex interactions or requested noncompliant treatments; neither cautious wording, disclosure nor reviewer instruction cures missing support. Do not compute from this base alone or fabricate entries, rates or cases for template completeness.

For a treatment whose current authoritative text, supported topic edition or complex interaction remains unavailable, do not supply a final journal, measurement, disclosure or compliance conclusion for that point. Check this point with one of our partner accountants. The supported intake, reference trace and other unaffected parts may continue.

## Sources

Workflow format, intake, checklist and review markers are internal policy. The actual primary scopes below support the external accounting boundaries, with no full-standard review or complete topic approval implied.

| Official source | Actual read scope | Read date |
|---|---|---|
| https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ias8.html | Paragraphs 7–12 and 54J: applicable-standard/policy hierarchy and conditional IFRS 18 amendments | 2026-11-30 |
| https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/cf.html | SP1.2 and 2.12–2.19: faithful representation, neutrality, prudence, estimates and no override of Standards | 2026-11-30 |
| https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ifrs15.html | Paragraphs 5–8: customer-contract scope and other-standard separation/initial-measurement priorities | 2026-11-30 |
| https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ias32.html | Paragraphs 2–4: presentation, IFRS 9/7 relationship and scope exclusions; no classification conclusion for an actual instrument | 2026-11-30 |
| https://www.ifrs.org/content/dam/ifrs/publications/html-standards/english/2026/issued/ifrs18.html#IFRS18_C1 | Reused C1 effective-date/early-application proof; applicability to this base checked 30 November | 2026-11-26 |
| https://www.ecfr.gov/current/title-17/chapter-II/part-210/section-210.4-01 | 17 CFR 210.4-01(a)(1)–(2), including Commission exception and foreign-private-issuer basis conditions | 2026-11-30 |
| https://storage.fasb.org/ASU%202021-08.pdf | Public frontmatter only: authority of Codification versus status of an Update; no current topic requirements proved | 2026-11-30 |

Not yet confirmed: the entity's actual basis, local adoption/early application, transition and transaction evidence must be obtained through intake before the affected conclusion. Uncovered topics, unavailable current authoritative requirements and an absent parallel edition are non-usable holds, not alternative accounting instructions: do not produce the affected final treatment. Check this point with one of our partner accountants. Regulator-challenge allegations need their own specific official evidence; the internal flash-point list supplies none.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `financial-reporting-workflow-base` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/financial-reporting-workflow-base. If neither is available, confirm every figure against the official source pages cited above before relying on it.
