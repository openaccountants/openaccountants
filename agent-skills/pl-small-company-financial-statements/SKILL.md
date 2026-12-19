---
name: pl-small-company-financial-statements
description: "Prepare and review Polish Accounting Act annual accounts for an ordinary standalone sp. z o.o. that qualifies as small but not micro and validly elects Annex 5. Covers the 2026 reporting framework, both profit and loss formats, balance sheet mapping, notes, measurement, depreciation, current and deferred tax, audit, management report relief, signatures, approval and KRS filing. Trigger on Polish small company accounts, załącznik 5, bilans, rachunek zysków i strat or sprawozdanie finansowe. Refuses regulated entities, groups, branches, MSR accounts and insolvency. This source cited draft requires professional review and does not establish filing readiness."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/pl-small-company-financial-statements"
  jurisdiction: "PL"
  tax_year: "2026"
  last_updated: "2026-12-05"
---

# Poland: small company financial statements, Annex 5, 2026

Load this with `financial-statements-workflow-base` and `workflow-base`. Their intake, confirmation checkpoints, 6 outputs and 14 self-checks apply. Use the local rules below where the generic base would give a different caption, classification, measurement or disclosure. This is a Tier 2 draft awaiting review by a Polish accounting professional.

Article references are to the Accounting Act of 29 September 1994, [Dz.U. 2026 poz. 522](https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf), unless stated. Its legal snapshot is **26 March 2026**. The selected later changes and their commencement are identified in the sources section. Recheck the law and technical filing rules for the actual preparation and submission dates.

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

The selected operative Accounting Act provisions and complete Annex 5 were read on 5 December 2026, with the later amendments and scope described in Sources. The consolidation's legal cutoff is distinct from that read date. Actual entity facts, accounting-policy choices, company resolutions and preparation/submission requirements must be established for the work being prepared.

It produces the retained accounting base workflow working papers and reviewer brief for the qualified 2026 Annex 5 case. It does not issue an audit opinion, establish a distribution entitlement or validate a filing.

The ordinary accounting method below has a quoted statutory basis within this scope. The two numerical cases retain their original hypothetical inputs and separately supplied tax expenses. They illustrate reconciliation and a conditional policy comparison; they do not establish a real company's eligibility, election, tax computation, signature validity or filing acceptance.

## Scope

### 1. Framework, eligibility and responsibilities

This companion covers a solvent, going concern, ordinary **spółka z ograniczoną odpowiedzialnością**, or **sp. z o.o.**, using Polish Accounting Act rules, standing alone and validly choosing Annex 5. It covers neither a micro entity nor the complete Polish reporting system.

**Stop and use an appropriate separately qualified workflow** for S.A., simple joint stock companies, financial or regulated activity, ASIs, groups or subsidiaries, consolidation, foreign branches, public or non-profit bodies, liquidation, bankruptcy, restructuring, succession, MSR/IFRS accounts or a material acquisition, merger or other transaction whose recognition rules have not been established. Do not treat this companion as an audit opinion or prepare a distribution from accounting profit alone.

#### Size and exclusions

Article 3(1)(1b) defines small as **not micro** and not exceeding at least 2 of these limits under its reporting-year and preceding-year tests:

| Measure | Small limit | Micro limit, for the exclusion screen | Source or qualification |
|---|---:|---:| --- |
| Balance-sheet assets at year end | PLN 33,000,000 | PLN 2,000,000 | Accounting Act Article 3(1)(1a)-(1b), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Annual net sales of goods and products | PLN 66,000,000 | PLN 4,000,000 | Accounting Act Article 3(1)(1a)-(1b), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Average annual full-time equivalent employment | 50 | 10 | Accounting Act Article 3(1)(1a)-(1b), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |

Read the complete status rules before classifying: the small definition tests the reporting and preceding year, uses the reporting year for a new activity or commencement of statutory books and separately preserves status until at least 2 limits are exceeded in **both** the reporting and preceding year. Apply the corresponding micro status and loss-of-status rules first. An election to use Annex 5 does not turn a micro entity into a small entity. Article 49c(2) separately permits micro entities to elect small-entity simplifications; this companion's scope remains small but not micro. Net sales have the Article 3(1)(30a)(a) definition, including discounts, grants and other adjustments and excluding VAT and other turnover taxes. These PLN size limits are distinct from the EUR audit thresholds.

Article 3(1h) treats specified entities as large for its listed simplifications regardless of size. Screen all 7 categories: Article 2(1)(3) regulated entities; entities intending to seek or seeking the relevant authorisation or ASI-manager registration; ASIs; regulated-market issuers including intended or pending admission; alternative-market issuers; domestic payment institutions; electronic-money institutions. 'Unlisted' alone is insufficient. The amendment in poz. 644 extends the deemed-large gate to Article 45(3)(1) and Article 49(6) from 29 May 2026. No simplification is established until the complete relevant gate is satisfied.

#### Decisions and required documents

A sp. z o.o. is a capital company under Commercial Companies Code, or **KSH**, Article 4 §1 point 2. The shareholders exercise the ordinary accounts approval function under KSH Articles 228 and 231; a sole shareholder exercises the meeting's powers under Article 156. Check the company agreement, representation, meeting procedure and actual resolutions. Management is not automatically the approving body. From 3 December 2026, Act 1440 keeps the ordinary registered-post/courier notice sent at least two weeks before the meeting and permits the alternative notice to an address for electronic service or by email with prior consent in documentary form and the supplied address; the company agreement may impose stricter consent conditions. Article 243 §2 proxies also use documentary form unless the agreement is stricter. Earlier consents and proxies retain the previous rules under Act 1440 art. 3. Establish their actual dates and formalities; this is not automatic consent to electronic notice.

Under Article 49c(1)(2), the approving body decides on the small balance sheet under 46(5)(5), P&L under 47(4)(5), additional information under 48(4) and management report relief under 49(5). Record each choice and its authority; do not infer all choices from a single size label. Management chooses the P&L variant. Other accounting-policy options have their own conditions and do not all require this same election.

For this qualified Annex 5 case, Article 45(2) requires **balance sheet, P&L and additional information**, comprising an introduction and notes. Audit alone does not add a cash flow statement or equity movement statement to this ordinary small entity's package. Article 45(3) has separate category tests; apply them before concluding those statements are unnecessary. Management report and audit report duties are assessed separately below.

Obtain the reporting period, prior statements, adjusted and unadjusted trial balances, actual chart and policies, asset register, inventory evidence, receivable/payable detail, bank and loan records, payroll/accrual support, tax working papers, events after year end, company agreement, size evidence, elections, audit assessment and all preparation/signature/approval dates. Missing necessary evidence produces **Needs Input**, with the affected statement or computation held.

## Ask the client first

- Total assets, net sales of goods and products and average full-time employment for 2025 and 2026 (both years count), and whether the company is a micro entity.
- Whether the owners' body has resolved to use Annex 5, and for which year.
- Whether the company is in a group, has a foreign branch, or is in liquidation, bankruptcy or restructuring.
- Whether an audit is required this year (the Article 64 test on the preceding year) and who the auditor is.
- The closing trial balance, fixed-asset register, inventory count and tax computation.
- Planned approval date and who will sign the statements.

## The method, step by step

Work through the filing timetable, the thresholds, the statement formats and the closing rules below, in that order.

## Filing requirements

### 8. Preparation, signatures, approval and filing

| Act | Responsible body and ordinary rule | Source or qualification |
|---|---| --- |
| Prepare annual statements | Management ensures preparation within 3 months from balance-sheet date and presents them to the competent bodies, Article 52(1) | Accounting Act Article 52(1), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Sign | Bookkeeper responsible for keeping the books and management sign, with signing dates; preserve refusals and written reasons. Apply the complete multi-person procedure below | Accounting Act Article 52(2), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Make documents available | For the sp. z o.o., provide annual statements and management report, and mandatory audit report where relevant, at least 15 days before the meeting, Article 68 | Accounting Act Article 68, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Audit, if required | Complete the required audit before approval, Article 53(1a); selection and contract must occur early enough for significant inventory attendance, Article 66 | Accounting Act Article 53(1a), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Approve | Competent shareholders approve within 6 months of balance-sheet date, Article 53(1); ordinary meeting within 6 months after financial year end, KSH 231 §1 | Accounting Act Article 53(1), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Allocate profit/cover loss | Separate competent decision. For a mandatory-audit entity, Article 53(3) requires approval preceded by an unmodified or qualified audit opinion; allocation/coverage without that condition is void by law. The unaudited route under 53(4) requires prior approval. Apply KSH/company-agreement distribution restrictions separately | Accounting Act Article 53(3)–(4); KSH 191–197, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| File approved package | Management files with the competent court register within 15 days of approval, Article 69(1) | Accounting Act Article 69(1), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| If not approved on time | File within 15 days after the Article 53 approval deadline, then again within 15 days after subsequent approval, Article 69(2) | Accounting Act Article 69(2), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |

KSH 231 §4¹ separately lets shareholders request the corresponding meeting documents from convening; provide them promptly and within 2 ordinary working days, electronically on request. Check those rights alongside Article 68's advance availability requirement.

These rules assume ordinary operating facts. The Act has separate bankruptcy, restructuring and succession routes, and KSH 231 §6 has a conditional full-year suspension/no-book-closure exception. Do not apply them to this case by inference. For a stipulated **31 December 2026** year end, the ordinary 3- and 6-month rules give **31 March 2027** and **30 June 2027**. If approval occurs on 30 June, the ordinary 15-day rule gives **15 July 2027**. These are conditional illustrations, not an extension to delay an earlier approval-triggered filing deadline or a verified live deadline.

#### Signature and format checks

Article 45 requires electronic statements with a qualified electronic signature, trusted signature or personal signature. A KRS-enterprise-register company using local Act rules uses the published ministerial logical structure and format. A scanned paper statement or a PDF working paper does not replace the required structured original.

Under Article 52(2b), multi-person management can use signature by at least one member **after** the other members give the specified compliance statements or refusals; refusal is equivalent to refusal of signature and requires reasons. The statements/refusals identify the accounts, including the date and time of the bookkeeper's signature. Attach and retain the required documents. Article 52(2d) permits the specified electronic signatures or handwritten paper originals for these statements/refusals; under 52(2e), a management member signing the accounts ensures electronic copies of paper originals. Check the procedure for each actual signatory. A single board signature without those conditions is insufficient. Management report signatures also apply 52(1)–(2e) correspondingly under 52(3), except that the bookkeeper does not sign that report, alongside Article 49(7).

The [official schema list](https://www.gov.pl/web/kas/struktury-e-sprawozdan) identifies **SFJMAZ(2), 2025/08/07/13818**, for small-entity statements in złoty and **SFJMAT(2), 2025/09/10/13846**, in thousands, for statements prepared from 1 January 2026. Verify the applicable current schema, rounding, technical validation and signatures on the actual preparation/submission date. This guide has not validated a completed XML file or a live submission.

#### Destination, package and consequences

Use the Ministry of Justice's **Repozytorium Dokumentów Finansowych, RDF**, through the official court-register service. [Ministry of Finance guidance](https://www.gov.pl/web/finanse/jakie-dokumenty-i-w-jakim-formacie-zgodnie-z-ustawa-o-rachunkowosci-jednostka-majaca-siedzibe-na-terytorium-rp-powinna-zlozyc-do-krs) identifies the annual accounts, approval/profit-allocation or loss-coverage resolution and applicable audit/management reports, in the form prepared and signed, plus required signature-related statements/refusals. Verify the authorised submitter and current RDF instructions; preparation, signing, approval and successful registration are separate events.

For this KRS-enterprise-register company, [current tax-authority guidance](https://podatki.gov.pl/e-sprawozdania-finansowe) routes the financial statements to **KRS**, without a duplicate statement submission to Szef KAS or the tax office. This does not remove the separate CIT return, payment, tax-book or other reporting duties. Establish their dates under the actual tax period and tax guide; do not substitute the accounts filing deadline for CIT-8.

Article 79 includes failure to submit required documents to the court register, arrange a mandatory audit or make Article 68 documents available, with a fine or restriction of liberty. Article 77 separately addresses unlawful/non-reliable books or statements, with a fine, imprisonment up to 2 years or both. Do not invent a flat late-filing fee or treat these criminal consequences as the complete set of court enforcement measures. Late filing, enforcement, possible liability and remedies require a qualified local reviewer.

## Rates and thresholds

| Item | Amount or rule | Conditions and official source |
|---|---|---|
| Small/micro size classification | See the complete PLN size table and both-year/new-activity/status rules in Scope | Accounting Act Article 3(1)(1a)/(1b)/(30a), with all exclusions retained: https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Mandatory audit | See the complete preceding-year 2-of-3 EUR/assets/sales/employment test under Audit assessment | distinguish at-least audit limits and Article 3(2) conversion from small-size not-exceeding limits: https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Book depreciation | No universal life, rate, value threshold or next-month start is established | company-supported Article 32/33/44b rules and capital-company exclusions remain under Computation rules: https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |

## Computation rules

Execute the retained sections in order: validate the actual chart and balances, make supported recognition/measurement and closing adjustments, reconcile the chosen P&L variant and balance sheet, assess current/deferred tax separately and complete every applicable note. The detailed sections retain both Annex 5 P&L formats, the balance hierarchy and all 18 note categories.

### 2. Profit and loss statement

Use the management-selected Annex 5 variant consistently, with current and preceding-year figures. The English captions below are working translations; preserve the official Polish captions and schema when producing statutory statements. Article 47(3) separately identifies the revenues and costs of planned discontinued operations affecting future periods where the company remains a going concern. Do not invent an extraordinary-item subtotal: assess the exceptional or incidental item note instead.

#### Functional variant: wariant kalkulacyjny

| Caption | Content or calculation | Source or qualification |
|---|---| --- |
| A | Net sales of products and goods | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| B | Cost of products and goods sold | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| C | Selling expenses | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| D | General administration expenses | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| E | Sales profit/loss: A − B − C − D | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| F | Other operating income, including revaluation of non-financial assets | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| G | Other operating expenses, including revaluation of non-financial assets | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| H | Financial income, with the subdivisions below | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| I | Financial expenses, with the subdivisions below | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| J | Gross profit/loss: E + F − G + H − I | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| K | Income tax allocated to this result | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| L | Net profit/loss: J − K | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |

Financial income H has I dividends/profit participations from entities in which an equity involvement is held, including related entities with that involvement; II interest, including from related entities; III financial-asset disposal gains, including in related entities; IV financial-asset revaluation. Financial expenses I has I interest, including to related entities; II financial-asset disposal losses, including in related entities; III financial-asset revaluation.

#### Nature variant: wariant porównawczy

| Caption | Content or calculation | Source or qualification |
|---|---| --- |
| A | Net sales and equivalents: I net sales; II change in products, increase positive and decrease negative; III production cost of products for own use | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| B | Operating costs: I depreciation/amortisation; II materials and energy; III external services; IV wages; V social insurance and other benefits, including retirement benefits; VI other costs, including goods sold | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| C | Sales profit/loss: A − B | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| D | Other operating income, including revaluation of non-financial assets | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| E | Other operating expenses, including revaluation of non-financial assets | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| F | Financial income, with the same 4 subdivisions as functional H | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| G | Financial expenses, with the same 3 subdivisions as functional I | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| H | Gross profit/loss: C + D − E + F − G | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| I | Income tax allocated to this result | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| J | Net profit/loss: H − I | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |

The nature worksheet's separate taxes/fees category is not an additional Annex 5 caption: map supported expensed taxes/fees to the appropriate statutory cost category and reconcile the combined total. Acquisition-related amounts first follow the applicable asset-cost rules.

Keep production changes and own-use production separate from sales. Reconcile expense-by-nature and functional cost records so that inventory production, capitalised work and cost of sales are not counted twice. Articles 46–50 and Annex 5 govern presentation; a convenient generic P&L template cannot replace them.

### 3. Balance sheet

Use Annex 5's **Aktywa / Pasywa** structure, retaining its hierarchy and comparative figures. These are statement captions, not ledger account codes.

| Assets, Aktywa | Equity and liabilities, Pasywa | Source or qualification |
|---|---| --- |
| A. Non-current assets | A. Equity | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| I. Intangible assets | I. Basic/share capital | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| II. Tangible non-current assets, including fixed assets and assets under construction | II. Supplementary capital, including issue proceeds above nominal value | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| III. Long-term receivables | III. Revaluation reserve, including fair-value revaluation | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| IV. Long-term investments, including property and long-term financial assets | IV. Other reserve capital | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| V. Long-term prepayments/accruals | V. Prior-years' profit/loss | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| B. Current assets | VI. Current net profit/loss | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| I. Inventories | VII. Interim deductions from net profit, negative | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| II. Short-term receivables, including trade receivables split up to and over 12 months | B. Liabilities and provisions | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| III. Short-term investments, including short-term financial assets and, within those, cash in hand/bank | I. Provisions, including retirement and similar benefits | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| IV. Short-term prepayments/accruals | II. Long-term liabilities, including loans/borrowings | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| C. Unpaid contributions to basic/share capital | III. Short-term liabilities, including loans/borrowings, trade liabilities split up to and over 12 months and special funds | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| D. Own shares | IV. Accruals/deferred items | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Total assets | Total equity and liabilities | Accounting Act Annex 5; Articles 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |

Follow Article 3(1)(18)/(22) and Annex 5: short-term receivables/payables include **all trade balances**, with the required up-to/over-12-month subcaptions. Other balances follow their separate nature and maturity tests. Unpaid capital and own shares are separate **asset** captions in this format; do not import a generic contra-equity presentation. Show accumulated depreciation and impairment in the relevant carrying values. Keep unlike balances separate; financial-asset/liability netting requires Article 46(2a)'s unconditional right and net/simultaneous settlement intention. Article 50 allows necessary detail and omission of positions absent in **both** years, not indiscriminate removal of statutory subdivisions.

### 4. Mapping the entity's chart

Article 10 requires management's written Polish accounting policies, including its own chart, event classifications, subsidiary-ledger links, books/data structures, processing system and protection. It does not prescribe universal numerical account codes.

Create an entity-specific mapping with **actual code, account name, debit/credit balance, source/subledger, statutory caption, note, comparative caption and any justified split**. Validate all trial-balance codes against that approved chart. An unfamiliar code requires evidence, not a guessed national code.

| Actual account content | Mapping rule | Source or qualification |
|---|---| --- |
| Fixed asset cost and accumulated depreciation/impairment | Net to the relevant A.I/A.II asset class; retain separate movement schedules | Accounting Act Annex 5; Articles 28, 37, 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Stock, product movements and goods sold | B.I inventory plus the selected P&L variant's distinct sales/cost/product-change captions; reconcile the cost system | Accounting Act Annex 5; Articles 28, 37, 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Trade and other debtors | Relevant receivable caption with statutory maturity and nature splits; reconcile impairment and tax separately | Accounting Act Annex 5; Articles 28, 37, 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Bank, cash and investments | B.III or A.IV as the statutory nature/classification requires; identify restricted balances and any separate valuation policy | Accounting Act Annex 5; Articles 28, 37, 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Share capital, reserves, prior and current results | Separate equity captions; match legal documents and the P&L result; identify unpaid capital and own shares separately | Accounting Act Annex 5; Articles 28, 37, 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Loans, trade creditors, tax, payroll and other obligations | Relevant liability/provision/deferred caption and required maturity subdivisions; do not offset unrelated debit balances | Accounting Act Annex 5; Articles 28, 37, 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Revenue, operating costs, interest and revaluations | Selected Annex 5 P&L caption; identify capitalised amounts, related-entity subdivisions and note disclosures | Accounting Act Annex 5; Articles 28, 37, 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Current/deferred income tax | P&L tax only for the part attributable there; identify equity-related tax separately and reconcile assets/liabilities | Accounting Act Annex 5; Articles 28, 37, 46–50, https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |

Every account must be mapped once, or split with a documented reconciliation whose total equals the account. Clear suspense, unexplained balances, inconsistent opening figures and unbalanced trial balances before final statements. A mapping table alone does not establish recognition or measurement.

### 5. Introduction and notes

The Annex 5 introduction gives the company's name, office/address and register number; limited duration where relevant; period; simplifications actually used; going concern basis and threats; chosen policies for valuation, depreciation, result and preparation. Do not list an unelected relief as an adopted policy.

Its additional information includes **in particular** all 18 categories below. Assess each, record the factual basis for inapplicability and add material information required by Articles 4(1a) and 48(1). Annex 5 is not an exhaustive safe harbour. Include proposed profit allocation/loss coverage under Article 48(1); approval of accounts does not itself authorise that distribution.

1. Movement schedules for tangible fixed assets, intangibles and long-term investments: opening value, revaluation/acquisition/disposal/internal-transfer movements, closing value and corresponding accumulated depreciation/amortisation movements.
2. Non-current-asset impairment during the year, separately financial and non-financial.
3. Goodwill and explanation of its amortisation period under Article 44b(10).
4. Where fair value is used: significant non-market assumptions; long-/short-term fair values and result/reserve effects; short-term derivative scope, nature and material terms; revaluation reserve movements.
5. Active deferred costs representing the difference between financial assets received and the payment obligation.
6. Long-term liabilities by balance-sheet position with contractual remaining maturity beyond 5 years; secured liabilities and nature/form of security.
7. Links between multiple balance-sheet positions for the same asset/liability, including long-/short-term splits.
8. Contingent liabilities, guarantees/sureties and bill guarantees, asset security and its form; separate pension/similar contingencies and related/associated-entity contingencies.
9. Assets under construction cost, including interest and exchange differences capitalised during the year.
10. Interest and exchange differences capitalised into goods or product cost during the year.
11. Amount and nature of individual exceptionally large or incidental income/expense items.
12. Average annual employment.
13. Loans/advances to management, supervisory and administrative bodies, principal terms and interest, repayments, write-downs/forgiveness and guarantees/sureties, totalled for each category.
14. Material subsequent events omitted from the statements and their financial-position/result effect.
15. Material policy and preparation-method changes with reasons.
16. Numerical information and explanations ensuring comparative consistency.
17. Lowest-level consolidating parent's name and office if a subsidiary. A group relationship triggers this companion's scope refusal, not an invented 'none'.
18. Complete own-share information where Article 49(5) management-report relief is used, as specified in section 10.

Cross-reference notes to statements and schedules. Assess securities, guarantees, commitments, related parties and events even if no corresponding trial-balance account exists. A zero balance does not prove absence of a disclosure.

### 6. Closing, measurement and depreciation

Apply economic substance, accrual and matching, prudence and materiality under Articles 4–8. Similar individually small items may be material in aggregate. Small status does **not** let this capital company elect the Article 7(2b) prudence relief: Article 7(2c)(2) excludes it. Nor can it elect Article 39(6)'s employee-benefit accrual relief, because 39(7)(2) excludes capital companies.

Article 28 supplies balance-date measurement, including fixed/intangible asset cost less depreciation/impairment, inventory capped at net selling price, prudent receivable valuation and reliable provision estimates. Assess permanent impairment under 28(7), probable/certain reliably measurable obligations under 35d and accrued service/employee/warranty obligations under 39. Establish the evidence and recognition destination before posting. Do not substitute a generic aged-debt percentage or spread an existing obligation merely over a lease term.

#### Inventory and evidence

Articles 26–27 distinguish physical counts, external confirmations and documentary verification. Cash outside banks, physical securities, tangible stock and qualifying fixed assets use the count route; bank/external financial assets, receivables/loans and entrusted assets use confirmation subject to verification exceptions. Inaccessible assets, land/property rights, disputed/doubtful balances, public-law balances, balances with persons without accounting books and justified impossibility of the normal method require documentary/value verification. Silence is not confirmation.

The 3-month-before-year-end to day-15-next-year window is conditional, with movement reconciliation and exclusions including cash, securities, work in progress and Article 17(2)(4) stock expensed on purchase/manufacture. Guarded stock with quantity/value records can qualify for the 2-year alternative; specified property and guarded fixed assets/construction equipment can qualify for 4 years. Verify every condition rather than treating these as small-company privileges. Count third-party property where required and notify owners. Document inventory results and explain/settle differences in the books of the year to which the inventory date belongs.

#### Depreciation and amortisation schedule

For every asset record its actual code/class, cost, acquisition and acceptance-for-use dates, residual value, method, economic useful life or rate, part-period convention, additions/disposals, impairment, accumulated charges, closing carrying value, initial recognition destination and later release from capitalised cost.

Article 32 requires systematic planned allocation over the established economic period. Start **no earlier than acceptance for use**; end **no later than** full allocation, designation for liquidation/sale or discovery of a shortage, with possible residual sale value. Determine method and period/rate on acceptance using utilisation, technological/economic change, capacity, restrictions and residual value. Verify periods/rates periodically and correct subsequent years prospectively. The Act does not supply a universal typical life, rate, straight-line method, annual review frequency or next-month start. Obtain the supported company policy and asset facts before calculating a charge.

Article 32(6) permits collective or one-off depreciation for assets of low individual value without setting a monetary threshold. **Do not apply tax depreciation automatically:** the 32(7) tax-rule option is barred to capital companies by 32(8)(2). Article 33 imports the relevant rules for intangibles. Completed development costs for own use, incurred before production or technology use, are capitalised only if the product/manufacturing technology is precisely identified and its development costs reliably measured; technical usefulness is established and documented and the entity has consequently decided to produce/use it; and expected product sales or technology use will recover those costs (33(2)(1)–(3)). Amortise over economic life; the 5-year maximum applies only where that life exceptionally cannot be estimated reliably. Acquired goodwill has its own 44b(10) straight-line charge to other operating expenses over economic useful life, with a 5-year maximum only if life cannot reliably be estimated. Acquisition recognition and negative-goodwill calculations require a separately qualified transaction workflow.

A policy change under Article 8(2) takes effect from the first day of the financial year regardless of the decision date. Give reasons, quantify its effect on the result, disclose the required effects and ensure prior-year comparability; recognise the change effects in equity as prior-years profit/loss. Distinguish that treatment from a prospective depreciation estimate correction under 32(3). Generic workflow formulas do not create a policy election.

#### Other ordinary measurement policies

Article 34(4) permits weighted average, FIFO, LIFO or the stated specific-identification method for qualifying similar inventories with differing costs. Use the documented, consistent company choice. Purchase-price, work-in-progress and standard-cost simplifications have separate non-distortion, timing and valuation conditions; do not omit work in progress solely because the company is small. Inventory write-downs to net selling price enter **other operating costs**, Article 34(5), rather than automatically the generic base's cost-of-sales entry. Article 35c governs reversal when the cause ceases.

Under Article 35b, use payment probability, debtor circumstances, security and reliable estimates for receivable impairment. This can include justified general impairment of overdue or not-yet-due balances with a significant non-collection probability. No statutory flat ageing percentage is established here. Charge operating or finance costs according to the receivable's nature; account for later write-off and reversal separately. A debtor's insolvency does not mean the reporting company itself fails this guide's solvency scope. Tax deductibility needs its own rules.

Article 30 generally uses the balance-date NBP mean rate for foreign-currency balance-sheet measurement, with express exceptions. Transaction-date entries distinguish the rate actually applied by the transaction's nature for currency dealings/settlements from the preceding-day NBP mean rate for other cases or where an actual rate is unjustified. Do not assume every quoted bank rate was applied, use one rate for every purpose or replace the statutory preceding-day wording with an unqualified 'previous working day'. Resolve publication-calendar and no-NBP-rate cases before computing. Exchange differences generally enter finance income/costs, but qualifying capitalisation and investment routes differ under Articles 28, 30 and 35.

For leases, Article 3(4) assigns the asset to the user if any of its 7 conditions holds: transfer of title; below-market purchase right; term at least 3/4 of economic life with the stated substantial-correspondence test; discounted contractual payments exceeding 90% of inception market value, including the terminal amount the user is obliged to pay for title and excluding ancillary-service payments to the provider, taxes and insurance paid separately from the use charges; favourable promised renewal; termination costs/losses borne by the user; or user-specific adaptation preventing other use without major change. Article 3(5) supplies the corresponding provider classification. Eligible small entities may instead elect tax-rule classification under **3(6)**, subject to 3(1h) and the actual tax rules/contracts. That option has no capital-company exclusion here and does **not** create entitlement to the barred tax-depreciation election.

Article 41 distinguishes advance receipts for future performance and conditional asset/development funding from earned revenue. Qualifying funding not required by separate law to enter equity is released to other operating income alongside depreciation/amortisation. Check grant terms and applicable law. Investment purpose, initial/subsequent valuation, disposal, reserve recycling and transfer rules under Articles 3(1)(17), 28 and 35 also differ by category. Article **28b** permits an eligible small entity to disapply regulations issued under **81(2)(4)**, subject to the deemed-large gate; record the actual policy choice and continuing Act obligations. Those regulations were not qualified here. If their applicability or the policy is unresolved, hold the affected financial-instrument measurement, including ordinary balances to which they may apply. Derivatives, hedge accounting, complex instruments, investment-property policy and production/service contracts under 34a–34d require their complete applicable rules and evidence before entries; hold those affected computations rather than extrapolating these ordinary rules.

#### Information after year end

Under Article 54, material information received after preparation but before approval, or information invalidating going concern, requires appropriate amendment and entries in the year concerned; notify the auditor where applicable. A later event not changing the balance-date condition receives the appropriate note. Effects of information received after approval enter the year received. A prior-year error that makes the prior statements fail Article 4(1) goes to equity as prior-year profit/loss under 54(3); that is not the route for every minor error.

### 7. Current and deferred tax

Establish Polish tax residence, ordinary CIT status, accounting/tax periods and the complete applicable computation before calculating current tax. Use the qualified period rules and holds in `pl-cit-corporate-tax`, then reconcile accounting profit to the separate tax-source bases, timing/permanent differences, losses, deductions, credits and advances. Do not equate small accounting status with 9% CIT eligibility, or apply a headline rate to book profit. Its minimum-tax, Estonian CIT, group, financial-sector and Pillar Two refusals continue to hold the affected entry here.

Articles 37 and 42 distinguish the income-tax charge from payment and payable balances. Separate current expense, advance payments, settlement payable/receivable and items recognised outside P&L. Do not book a tax payment itself as this year's P&L charge without the reconciliation.

Article 37 uses **carrying amount versus tax base** for temporary differences. Recognise deductible temporary differences and usable tax losses as deferred-tax assets subject to prudence, and taxable temporary differences as deferred-tax provisions. Use rates applicable when the obligation arises, with evidence for future utilisation. Show assets/provisions separately unless the legal simultaneous-settlement condition permits netting. Attribute equity-related deferred tax to equity; only the P&L portions enter the Annex 5 tax caption. Differences between accounting and taxable profit alone do not establish all temporary differences or their recognition.

Article 37(10) separately permits eligible micro/small entities to omit deferred-tax assets and provisions. There is no capital-company exclusion in that paragraph, but the Article 3(1h) gate still applies. Record and disclose the actual accounting-policy choice; it does not waive current CIT. Without an established choice, tax bases, utilisation evidence, applicable rates or complete current computation, return **Needs Input** and hold the affected entries and final statements. Article 37(12)'s specified minimum/top-up-tax deferred-balance prohibition is not a general current-CIT exemption.

## Edge cases and special rules

### 9. Audit assessment

Article 64 separately covers consolidated statements, named regulated/entity categories, certain special statements and annual statements of continuing entities. Do not label all small companies audit-exempt.

For an ordinary entity in the remaining-entity route, mandatory audit applies where the **preceding financial year** met at least **2 of 3**:

| Measure | At least | Source or qualification |
|---|---:| --- |
| Average annual full-time equivalent employment | 50 | Accounting Act Article 64(1)(4), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Balance-sheet assets | EUR 3,125,000 equivalent in PLN | Accounting Act Article 64(1)(4), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |
| Net sales of goods and products | EUR 6,250,000 equivalent in PLN | Accounting Act Article 64(1)(4), https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf |

Use Article 3(2)'s NBP average EUR rate at the relevant balance-sheet date. Do not import the first-working-day-of-October conversion applicable to a different books threshold. The amended financial thresholds first apply to financial years beginning after 31 December 2024, using the stated preceding-year transition. Test actual figures and all category/special-route requirements before recording the conclusion. Annex 5 eligibility and audit liability can coexist.

The approving body selects the audit firm unless the governing rules provide otherwise; management cannot make that selection. Management concludes the contract in time for significant inventory attendance; the first statutory audit contract lasts at least 2 years, with extensions of at least 2 years. Independence, validity and termination rules remain applicable. Poz. 640 changes the Article 66(6)(1) invalidity references from 28 May 2026 and applies to audits already begun but unfinished; use the amended provision, not the unamended consolidated text alone. A draft or purportedly signed report does not establish audit validity.

### 10. Management report

Article 49(1) normally requires the capital company's management report. Article 49(5), with the approving-body election under 49c, permits the eligible small entity to omit it **only if** the additional information includes all required own-share disclosures: reasons for acquisitions; numbers and nominal values, or carrying values where relevant, acquired/disposed and capital proportions; consideration; all acquired/retained own shares and proportions. Assess the required disclosure even where management reports no transactions. No-transaction facts do not themselves elect the relief.

If a report is prepared, cover the material financial position/result, risks and threats, significant events through approval, expected development, important R&D, current/expected financial situation, own shares, branches and financial-instrument risks/management. Include relevant financial KPIs and the Article 49(3a) statement cross-references/explanations. Article **49(6)** separately lets eligible micro/small entities omit **49(3)(2)** non-financial KPIs and employee/environment information from the report they do prepare. It does not omit financial KPIs, paragraph 2 risks or the entire report. The amended deemed-large gate includes paragraph 6. Do not import Article 49a's micro-only fair-presentation presumption into Annex 5.

### 11. Going concern

Management assesses all information available when preparing the statements under Article 5(2), looking forward **at least 1 year from the balance-sheet date**. Assess continuity without material reduction, liquidation or bankruptcy unless inconsistent with facts or law. Record forecasts, financing/repayment terms, legal/factual threats and management's evidence. The horizon starts at the balance-sheet date, not preparation or approval, and the assessment is updated for material subsequent information.

State the going concern basis and threats in the introduction and supply all material explanations. A threat is not resolved by writing a standard confirmation. If that basis is inappropriate, stop this going concern workflow and qualify the alternative measurement/reporting route; Article 29 and insolvency procedures are not established here.

## Worked cases

### 12. Currency, presentation and delivery

Books and statutory statements use Polish and **PLN**, Articles 9 and 45(5). Thousands of PLN are permitted only where they do not distort the picture. Label the unit consistently on statements, notes, mapping and movement schedules; reconcile exact ledger values before rounding and disclose any presentation rounding difference rather than altering a source balance. For human-readable working papers, document a consistent decimal-comma presentation; validate actual machine numbers against the chosen schema instead of inserting visual thousands separators into numeric fields. This working-paper convention is not an attestation of an XML schema's numeric rules. Foreign-currency transactions follow their separate measurement rules in section 6.

Deliver the base's **P&L, balance sheet, notes, year-end adjustment schedule, filing checklist and reviewer brief**. The brief must identify eligibility/elections, policies, mapping, currentness and technical schema checks, material estimates, audit/report decisions, subsequent events, signatures and outstanding facts. Reconcile all statement totals, comparatives, notes and tax recognition locations; account for every adjusted trial-balance balance. Hold final statements, signatures and filing where a mandatory fact, source or computation is unresolved. This companion supplies the scoped statutory method; apply the actual company facts, elections and supported measurements before finalisation. It supplies no professional sign-off, actual company classification or filing confirmation.

### Hypothetical case 1: both P&L variants reconcile

All amounts below are invented PLN working-paper amounts, not a sample statutory filing. Assume the ordinary small-but-not-micro Annex 5 scope, valid elections, complete current/prior-period records and all accounting recognition and classification decisions have already been qualified. Sales are 1,200,000; cost of sales 700,000, selling costs 50,000 and administration 100,000. Other operating income/costs are 20,000/30,000 and financial income/costs 10,000/20,000. Separately supported total P&L tax expense is supplied as 60,000, not computed from book profit or a presumed CIT rate. For the nature variant, supplied cost categories total 850,000; inventory change and own work capitalised are both zero, with no unexplained functional/nature difference. Sales profit is 350,000 in each variant, operating profit 340,000, gross profit 330,000 and net profit 270,000. The block checks arithmetic and variant reconciliation only; it does not qualify the ledger or notes.

```oa-check
name: PL Annex 5 hypothetical P and L reconciliation
inputs:
  sales: 1200000
  cost_of_sales: 700000
  selling: 50000
  administration: 100000
  other_operating_income: 20000
  other_operating_costs: 30000
  financial_income: 10000
  financial_costs: 20000
  tax_expense: 60000
  depreciation: 50000
  materials: 200000
  external_services: 100000
  taxes_fees: 20000
  wages: 300000
  social_other: 100000
  other_nature: 80000
  inventory_change: 0
  own_work: 0
steps:
  - functional_sales_profit: sales - cost_of_sales - selling - administration
  - functional_operating: functional_sales_profit + other_operating_income - other_operating_costs
  - gross_profit: functional_operating + financial_income - financial_costs
  - net_profit: gross_profit - tax_expense
  - nature_costs: depreciation + materials + external_services + taxes_fees + wages + social_other + other_nature
  - nature_sales_profit: sales + inventory_change + own_work - nature_costs
  - variant_difference: nature_sales_profit - functional_sales_profit
expected:
  functional_sales_profit: 350000
  functional_operating: 340000
  gross_profit: 330000
  net_profit: 270000
  nature_costs: 850000
  nature_sales_profit: 350000
  variant_difference: 0
```

### Hypothetical case 2: eligible deferred-tax omission policy

Compare only after Article 37(10) eligibility, all Article 3(1h) exclusions and a valid documented omission policy have been established. Assume separately qualified current tax expense of 60,000 and a deferred tax expense of 10,000 that belongs wholly in P&L, with no equity, OCI, uncertain recognition, prior-period or netting issue. These are supplied accounting amounts, not a CIT or temporary-difference computation. With gross profit 330,000, recognition gives net profit 260,000; valid omission gives 270,000, a 10,000 presentation difference. This does not change current tax payable or cash tax and is not a recommendation to choose the larger profit; unsupported eligibility or tax measurement holds the comparison.

```oa-check
name: PL Annex 5 hypothetical policy decision: deferred tax presentation
inputs:
  gross_profit: 330000
  current_tax_expense: 60000
  deferred_tax_expense: 10000
steps:
  - net_with_deferred: gross_profit - current_tax_expense - deferred_tax_expense
  - net_with_valid_omission: gross_profit - current_tax_expense
  - net_difference: net_with_valid_omission - net_with_deferred
expected:
  net_with_deferred: 260000
  net_with_valid_omission: 270000
  net_difference: 10000
```
## When to refuse or refer

| Situation | Action |
| --- | --- |
| S.A., simple joint stock company, financial or regulated activity, ASI, group member, consolidation, foreign branch, public or non-profit body | Refer: outside this skill |
| Liquidation, bankruptcy, restructuring, succession, or accounts under MSR/IFRS | Refer |
| Micro entity, or no valid owners' resolution for Annex 5 | Use the applicable annex; do not apply this skill |
| Audit required and no audit report before approval | Hold approval and any profit allocation (Article 53(1a) and (3)) |
| Any fact, policy or tax figure unsupported | Hold the affected statement; never insert an estimate |

## Sources

The dates below are actual completed reading dates for the stated passages. The consolidation's cutoff and publication date do not replace them. These were selected provision reads, not a whole-Act or all-practice review.

| Official source | Exact URL | Recorded date and event | Reading extent and limits |
|---|---|---|---|
| Accounting Act, Dz.U. 2026 poz. 522 | https://api.sejm.gov.pl/eli/acts/DU/2026/522/text.pdf | 2026-12-05: operative source read | Articles 3–10, 26–28, 28b, 30, 32–34, 35, 35b–35d, 37, 39, 41–42, 45–48, 49, 49a, 49c, 50, 52–54, 64, 66, 68–69, 77 and 79 within the clauses used here; Article 44b(10), Article 81(2)(4), reproduced 2024/1863 Article 14(1)–(3), and complete Annex 5. State of law 26 March 2026; not a whole Act reading. |
| Act 640 | https://api.sejm.gov.pl/eli/acts/DU/2026/640/text.pdf | 2026-12-01: complete one-page Act read | All four articles: Article 66(6)(1) audit-invalidity references, unfinished-audit transition and 28 May 2026 commencement. |
| Act 644 | https://api.sejm.gov.pl/eli/acts/DU/2026/644/text.pdf | 2026-12-05: selected complete provisions read | Accounting-changing Article 1, KSH-changing Article 6 and commencement Article 19. Current classification/reporting changes from 29 May 2026; Article 1(3) ESAP from 10 January 2028 and KSH Article 6 from 10 January 2030. Not the whole Act. |
| Act 1206 | https://api.sejm.gov.pl/eli/acts/DU/2026/1206/text.pdf | 2026-12-05: selected complete provisions read | Accounting-changing Article 2 and commencement Article 57. Article 2 starts 11 January 2027; its bank/financial/insurance branch and upper-parent routes do not extend ordinary Article 69(1)/(2)'s fifteen days to sixty. Not the whole Act. |
| KSH consolidation, Dz.U. 2024 poz. 18 | https://api.sejm.gov.pl/eli/acts/DU/2024/18/text.pdf | 2026-12-05: selected provisions read | Article 4 §1 points 1–3, Articles 151, 156, 191–197, 227–228, 231, 238 and 243 for the scoped company-law link. Includes changes published before 5 December 2023; apply later amendments below. Not whole-Code verification or validation of an actual meeting. |
| Act 1440 | https://api.sejm.gov.pl/eli/acts/DU/2026/1440/text.pdf | 2026-12-05: complete Act read | Current meeting-notice consent and proxy documentary-form changes from 3 December 2026, grandfathering earlier consents/proxies; separate Article 2 correction starts 18 February 2027. |
| Judgment 2024 poz. 96 | https://api.sejm.gov.pl/eli/acts/DU/2024/96/text.pdf | 2026-12-05: complete published judgment read | Public broadcasting liquidation provisions; outside this ordinary sp. z o.o. scope. |
| Act 176 | https://api.sejm.gov.pl/eli/acts/DU/2026/176/text.pdf | 2026-12-05: selected amendment targets and commencement read | KSH-changing Article 1's targets and Article 35 commencement screened for the ordinary approval link. Target KSH changes start 18 February 2027; the Act has separate early Articles 28/33. No entire-Act currentness claim. |
| Act 187 | https://api.sejm.gov.pl/eli/acts/DU/2026/187/text.pdf | 2026-12-05: selected complete provisions read | KSH-changing Article 138 changes the Article 88 professional-partnership list, from 19 May 2028 under Article 161; not the whole Act. |
| CIT Article 19(1d)–(1e) | https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf | 2026-12-05: selected clauses read | Separates the tax-law small-taxpayer/startup gateway from accounting size. No case's CIT expense or eligibility is inferred from that label. |
| Financial statements guidance | https://podatki.gov.pl/e-sprawozdania-finansowe | 2026-12-01: selected official guidance read | Preparation/signature overview, format and KRS routing; no completed XML or signature acceptance claimed. |
| KRS document guidance | https://www.gov.pl/web/finanse/jakie-dokumenty-i-w-jakim-formacie-zgodnie-z-ustawa-o-rachunkowosci-jednostka-majaca-siedzibe-na-terytorium-rp-powinna-zlozyc-do-krs | 2026-12-01: selected official guidance read | Documents, prepared/signed format, signature-related copies and filing route; no live submission validated. |
| Structured schema guidance | https://www.gov.pl/web/kas/struktury-e-sprawozdan | 2026-12-01: selected published list read | SFJMAZ(2)/13818 and SFJMAT(2)/13846 for preparation from 1 January 2026. Actual file, current schema, signature and submitter validation remain case-specific. |

### Actual 1 December source reads

The separately completed 1 December reads of Act 640 and the three official guidance pages above are reused for their unchanged clauses. Their source support does not by itself establish a company's classifications, elections or a completed filing.

### Sources and temporal limits

The earlier import's [upstream review](https://github.com/openaccountants/openaccountants/pull/2028#issuecomment-6883339448) reported zero legal figures checked and two hypothetical cases recomputed. Historical 1 November and 14 November source assertions and the 89-unit map were provenance summaries without a recovered complete quotation ledger. No legal approval is inherited from that import. The 5 December quoted statutory read above supplies the scoped rules now used.

The source audit established that the earlier Accounting PDF problem was the reader's compressed-PDF decoding limitation. Normal original-source reading then succeeded; this is not a claim that every other source or historical access hold was cleared.

The Article 3 classifications/simplifications and Annex 5 changes in 2024/1863 first apply to years beginning after 31 December 2023. The Article 64 financial audit thresholds have their separate first application to years beginning after 31 December 2024, using the stated preceding-year figures. Those application rules were read in the 522 notice's reproduced Article 14(1)–(3).

Current law and technical filing requirements must be checked for actual preparation/submission dates. Specific transaction policies, company evidence, tax computations and later legal changes require their own applicable support. The six workpaper groups and fourteen checks are the public base's preparation contract, not an assertion that a live XML/RDF implementation or an actual filing has passed.

Not yet confirmed: actual company size/exclusions, policies/elections, balances, estimates, full tax computation, auditor/report validity, consent/proxy dates, signatures, approval, authorised submitter, completed XML and filing acceptance, and professional clearance. These are actual-case prerequisites, not a blanket hold on the statutory method.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, EA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon. The upstream project is maintained at [openaccountants.com](https://www.openaccountants.com). The retained migration history came from [ryanduguid/openaccountants](https://github.com/ryanduguid/openaccountants). Its historical fork review does not establish current upstream verification or filing readiness.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-05. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `pl-small-company-financial-statements` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/pl-small-company-financial-statements. If neither is available, confirm every figure against the official source pages cited above before relying on it.
