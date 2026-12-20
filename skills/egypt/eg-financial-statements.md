---
name: eg-financial-statements
description: Use this skill whenever asked about Egyptian financial statements, financial reporting, or the accounting standards an Egyptian business must follow. Trigger on phrases like "Egypt financial statements", "Egyptian Accounting Standards", "EAS", "القوائم المالية", "المعايير المحاسبية المصرية", "do I file accounts Egypt", "audit Egypt company", "audited financial statements Egypt", "balance sheet Egypt", "IFRS Egypt", "EGX listed company accounts", "FRA filing", or any request to explain who must prepare, audit, or file financial statements in Egypt and what a self-employed person files instead. ALWAYS read this skill before advising on Egyptian financial reporting or audit.
version: 1.4
jurisdiction: EG
tax_year: 2026
last_updated: 2026-12-20
depends_on:
  - income-tax-workflow-base
category: financial-statements
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: financial-statements
type: situation-rules
---

# EG Financial Statements v1.4

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

Prepare a 2026 brief in the user's language using `income-tax-workflow-base`. Separate the annual income tax return, the company's annual accounts, the audit and any market disclosures. Do not issue an audit opinion.

**Who needs accounts?** For a sole proprietor or professional, establish the applicable books and return rules. Check any separate reporting duty before ruling out statements or assurance. For a joint-stock company, LLC or one-person company under [Companies Law 159/1981](https://fra.gov.eg/wp-content/uploads/1981/10/%D9%82%D8%A7%D9%86%D9%88%D9%86-%D8%B1%D9%82%D9%85-159-%D9%84%D8%B3%D9%86%D8%A9-1981-%D8%A8%D8%B4%D8%A3%D9%86-%D8%A7%D8%B5%D8%AF%D8%A7%D8%B1-%D9%82%D8%A7%D9%86%D9%88%D9%86-%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D8%A7%D9%87%D9%85%D9%87-%D9%88%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D9%88%D8%B5%D9%8A%D9%87-%D8%A8%D8%A7%D9%84%D8%A7%D8%B3%D9%87%D9%85-%D9%88.docx.pdf), plan for financial statements and an auditor even when the tax computation uses turnover. The tax return signature test is separate. For the auditing standards change, use the start of the financial year.

## Who this applies to

- **Covered** are sole proprietors (منشأة فردية), professionals (مهنة حرة), limited liability companies (ش.ذ.م.م), one-person companies and joint-stock companies (شركة مساهمة).
- Refer banks, insurers, specialist financial entities, group consolidation and market reporting beyond the checks below. See `eg-bookkeeping`, `eg-income-tax`, `eg-corporate-tax` and `eg-sme-tax` for their respective workflows.
- Identify which documents go to the Egyptian Tax Authority (ETA). Separately check the company file with GAFI and the commercial register, and any Financial Regulatory Authority (FRA) or Egyptian Exchange (EGX) requirements.
- For an individual trading personally use the natural-person return. For an incorporated business confirm the legal person, its reporting period and any special regime. Do not use the owner's individual deadline for the company.

## Rates, bands and thresholds

| Item | Amount | Tax year | Conditions | Official URL |
|---|---|---|---|---|
| Law 6 turnover below EGP 500,000 | 0.4% of turnover | 2026 | Eligible projects only, art. 10(1). Apply the selected rate to total turnover. See entry and overrun conditions below | https://eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf |
| Law 6, EGP 500,000 to under EGP 2,000,000 | 0.5% | 2026 | same conditions, art. 10(2) | https://eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf |
| Law 6, EGP 2,000,000 to under EGP 3,000,000 | 0.75% | 2026 | same conditions, art. 10(3) | https://eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf |
| Law 6, EGP 3,000,000 to under EGP 10,000,000 | 1% | 2026 | same conditions, art. 10(4) | https://eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf |
| Law 6, EGP 10,000,000 to EGP 20,000,000 | 1.5% | 2026 | same conditions, art. 10(5) | https://eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf |
| Delay in filing and payment up to 60 days beyond art. 31 deadlines, or incorrect return data where the tax proves higher than reported | EGP 3,000 to 50,000 plus tax and other sums due | 2026 | Law 206 art. 69(a)–(b). Both limits triple on repeat | https://eta.gov.eg/sites/default/files/2024-03/law_no.206-2020.pdf |
| Art. 31 return over 60 days overdue | EGP 50,000 to 2,000,000 | 2026 | Law 211/2020 art. 1 replaced art. 70. See repeat offence below | https://eta.gov.eg/sites/default/files/2026-05/law_no.211-2020.pdf |
| Breach of art. 38 paragraphs 1–3 | EGP 20,000 to 100,000 | 2026 | Art. 71 first sentence, also covers arts. 24, 28, 35 paras. 1–2 and 37 paras. 1 and 4 | https://eta.gov.eg/sites/default/files/2024-03/law_no.206-2020.pdf |
| Failure to retain paper or electronic books and records for the required period | Up to EGP 50,000 | 2026 | Art. 71 second sentence. Check the applicable retention rule below | https://eta.gov.eg/sites/default/files/2024-03/law_no.206-2020.pdf |
| Egyptian audit and limited review standards | Financial years starting on or after 1 January 2027 | 2027 | Prime Minister Decree 3725/2025, art. 1 period test. See the changeover below | https://fra.gov.eg/regulations/%D9%82%D8%B1%D8%A7%D8%B1-%D8%B1%D8%A6%D9%8A%D8%B3-%D9%85%D8%AC%D9%84%D8%B3-%D8%A7%D9%84%D9%88%D8%B2%D8%B1%D8%A7%D8%A1-%D8%B1%D9%82%D9%85-3725-%D9%84%D8%B3%D9%86%D8%A9-2025/ |

## The base

**What each taxpayer prepares.**

1. Identify the taxpayer: natural person or company.
2. **General system.** Reconcile revenue, costs, depreciation and net profit to the books. From 29 July 2026 [Law 150/2026](https://eta.gov.eg/sites/default/files/2026-08/law.no_.150.of_.2026.pdf) arts. 1 and 3 replace the first paragraph of Unified Tax Procedures Law 206/2020 art. 38. Commercial, industrial, craft and professional taxpayers must keep the regular books under Commercial Law 17/1999 by hand or electronically, preserving Law 6 and company-law requirements. The former art. 38 first paragraph used annual turnover above EGP 500,000. The separate electronic revenue and cost accounts rule continues subject to ministerial controls. The Minister can set simplified rules for designated classes.
3. **Law 6.** [Art. 13](https://eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf) substitutes simplified tax records. Under [Minister of Finance Decision 420/2025](https://eta.gov.eg/sites/default/files/2025-12/mof.decision.no_.420.of_.2025.pdf) art. 3 keep the fixed-asset and raw-materials stock registers, daily sales and purchase books, tax summary book and applicable e-invoices or e-receipts. Paper or electronic recordkeeping does not remove electronic issuance obligations. Use the turnover rate for tax, keeping company reporting separate.
4. **Companies.** Under [Law 159](https://fra.gov.eg/wp-content/uploads/1981/10/%D9%82%D8%A7%D9%86%D9%88%D9%86-%D8%B1%D9%82%D9%85-159-%D9%84%D8%B3%D9%86%D8%A9-1981-%D8%A8%D8%B4%D8%A3%D9%86-%D8%A7%D8%B5%D8%AF%D8%A7%D8%B1-%D9%82%D8%A7%D9%86%D9%88%D9%86-%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D8%A7%D9%87%D9%85%D9%87-%D9%88%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D9%88%D8%B5%D9%8A%D9%87-%D8%A8%D8%A7%D9%84%D8%A7%D8%B3%D9%87%D9%85-%D9%88.docx.pdf) art. 64, the joint-stock board prepares annual financial statements and a report on activity and financial position in time for the general meeting within three months of year end. Art. 103 requires one or more auditors meeting the professional law's conditions. The founders appoint the first and the general meeting appoints the auditor thereafter. Check incompatibilities under art. 104. Under art. 106 the auditor reports to the general meeting.
5. **LLC or one-person company.** Art. 128 extends the joint-stock rules on the auditor, inventory and financial statements. Show debts between company and partners in each direction. The article provides for balance-sheet deposit at the commercial register after 15 days from preparation. Confirm the procedure for the specific entity before filing.
6. **Retention.** Under [Law 206](https://eta.gov.eg/sites/default/files/2024-03/law_no.206-2020.pdf) art. 38, keep general-system books, records and documents including invoice copies for five years after the tax period covered by the return. Check special retention duties for Law 6 and preserve records for open disputes.

**Egyptian Accounting Standards (EAS).** Establish the required framework from the entity's law and regulator. For a full EAS set, [EAS 1](https://fra.gov.eg/wp-content/uploads/2024/03/%D9%85%D8%B9%D9%8A%D8%A7%D8%B1-%D8%A7%D9%84%D9%85%D8%AD%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D9%85%D8%B5%D8%B1%D9%8A-%D8%B1%D9%82%D9%85-1-%D8%B9%D8%B1%D8%B6-%D8%A7%D9%84%D9%82%D9%88%D8%A7%D8%A6%D9%85-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9.pdf) paras. 10–12, 16, 36, 38 and 40A require the following checks.

- Prepare the statement of financial position (قائمة المركز المالي), a separate income statement immediately before comprehensive income (قائمة الدخل الشامل), changes in equity, cash flows and notes including significant accounting policies. Give the statements equal prominence. Present the complete set at least annually.

- Include previous-period comparatives unless EAS permits or requires otherwise, with narrative comparisons where relevant. Include a third statement of financial position at the start of the preceding period if retrospective application, restatement or reclassification materially affects its opening information.

- Make an explicit, unreserved EAS compliance statement in the notes only when all requirements are met. Do not assume an IFRS group pack establishes local compliance.
**Auditor and return signatures.** Under [Law 206 art. 31](https://eta.gov.eg/sites/default/files/2024-03/law_no.206-2020.pdf) the taxpayer or legal representative signs the annual return. An independent accountant who prepared it must also sign or the return does not count. For each of the following classes, a registered accountant must also sign if the taxpayer’s annual turnover exceeds EGP 2 million. The classes are capital companies, cooperatives, individuals and partnerships. This threshold does not decide the company audit duty.
For listed securities issuers, public subscription companies, securities firms and investment funds established by banks and insurance companies, check the [FRA auditor register](https://fra.gov.eg/auditors-portal/) under Capital Market Law art. 11. Check any additional sector conditions separately.
**2027 audit changeover.** The [FRA announcement](https://fra.gov.eg/fra_news/%D8%B1%D8%A6%D9%8A%D8%B3-%D8%A7%D9%84%D9%88%D8%B2%D8%B1%D8%A7%D8%A1-%D9%8A%D9%8F%D8%B5%D8%AF%D8%B1-%D8%A7%D9%84%D9%86%D8%B3%D8%AE%D8%A9-%D8%A7%D9%84%D9%85%D9%8F%D8%AD%D8%AF%D8%AB%D8%A9-%D9%85%D9%86/) confirms the January 2027 changeover. For audits or limited reviews, article 1 of [Decree 3725/2025](https://fra.gov.eg/regulations/%D9%82%D8%B1%D8%A7%D8%B1-%D8%B1%D8%A6%D9%8A%D8%B3-%D9%85%D8%AC%D9%84%D8%B3-%D8%A7%D9%84%D9%88%D8%B2%D8%B1%D8%A7%D8%A1-%D8%B1%D9%82%D9%85-3725-%D9%84%D8%B3%D9%86%D8%A9-2025/) uses financial years beginning on or after 1 January 2027. A calendar year that started on 1 January 2026 remains outside that test even if the audit report is signed in 2027. Confirm which standards apply to earlier periods and any gap in the Egyptian standards before scheduling the work.
**Law 6 entry.** Under [Law 6/2025](https://eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf) arts. 1–4, check annual turnover up to EGP 20 million and the request, timely returns and phased electronic system and document obligations. Exclude professional consultancy deriving at least 90% of annual turnover from professional consultancy fees charged to one or two persons unless a ministerial exception applies. Exclude abusive entry including splitting without an economic reason. ETA bears the burden of proving abuse.
For projects actually covered by Law 152/2020, check [ETA's transition](https://eta.gov.eg/sites/default/files/2025-08/guide.of_.the_.egyptian.tax_.authority.services.second%20edition.pdf) on page 251 before requiring a new request. Refer timing questions for transferred projects. Use `eg-sme-tax` to validate turnover evidence and the effective period.
Art. 10 allows a single overrun of up to 20% within five years from the request at 1.5%. A larger or repeated overrun within those years ends benefits the following year. Refer the tax calculation for a disqualifying breach year.

**Sole proprietor against company.**

| Point | Sole proprietor or professional | Company |
|---|---|---|
| Legal person | Natural person | Separate legal entity |
| Formal financial statements | Check applicable trade and professional duties | Annual statements for the covered forms under Law 159 |
| Statutory audit | Check any special duty and lender terms | Auditor required for the covered forms under Law 159 |
| Filing | ETA return and required schedules | ETA return and attachments, separate company and any market filings |
| Return deadline | Before 1 April after the year (Law 206 art. 31) | Before 1 May, or within four months of the year end (Law 206 art. 31) |
| Standards | Determine whether separate reporting requirements apply | Check the applicable EAS framework and regulator rules |

For a sole proprietor, first identify the books, return schedules and signatures required. A bank request for an accountant's review needs a separate engagement check.

## Deadlines and filing

| Taxpayer | What is filed | Deadline | Source |
|---|---|---|---|
| Individual, general system | Annual return with every table; a return missing tables does not count | Before 1 April of the following year (tax year 2026: by 31 March 2027) | [Law 206 of 2020](https://eta.gov.eg/sites/default/files/2024-03/law_no.206-2020.pdf) art. 31(c) |
| Individual, Law 6 | Form 20 إقرارات for commercial, industrial or professional activity | Same dates: before 1 April of the following year | [Law 6 of 2025](https://eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf) art. 12; [MoF 420 of 2025](https://eta.gov.eg/sites/default/files/2025-12/mof.decision.no_.420.of_.2025.pdf) art. 2 |
| Company | Annual return with all required schedules and attachments. Use form 20 for qualifying commercial, industrial or professional activity under Law 6 | Before 1 May or within four months after financial year end | [Law 206](https://eta.gov.eg/sites/default/files/2024-03/law_no.206-2020.pdf) art. 31(c) and [Decision 420](https://eta.gov.eg/sites/default/files/2025-12/mof.decision.no_.420.of_.2025.pdf) art. 2 |
| Listed or FRA-regulated company | Confirm the issuer's periodic FRA and EGX disclosures separately | Obtain the current issuer calendar and any applicable extensions before giving dates | Refer for a listing and sector check |

For these business returns, the first return counts as notice of starting the activity. Exempt periods still require returns (art. 31). For [Law 6](https://eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf) applicants, income tax and VAT returns are examined after five years from the request (art. 12). This is separate from the company audit.

## Penalties and interest

Law 206 art. 68 preserves harsher penalties. [Amended art. 70](https://eta.gov.eg/sites/default/files/2026-05/law_no.211-2020.pdf) applies a repeat test of more than six monthly or three annual returns. Exposure is the stated fine and imprisonment of six months to three years, or either. Obtain advice on the count and any enforcement action. [Law 7/2025](https://www.eta.gov.eg/sites/default/files/2025-02/law_no.7.of_.2025.pdf) added art. 45 bis capping the delay charge or additional tax at 100% of the underlying tax concerned. Do not apply that cap to fines. Late filing also breaches the timely return condition for Law 6.

## Cross-border points

Ask separately about local statements and the parent's IFRS consolidation pack. Do not assume one satisfies the other. See `eg-cross-border`, `eg-withholding-tax` and `eg-transfer-pricing` for treaties, withholding and related parties.

## Two worked examples that recompute

**Example 1. Freelance developer in Law 6, turnover EGP 1,200,000.** Assume confirmed Law 6 coverage for this professional activity in calendar 2026, including a check on the consultancy exclusion. Tax at 0.5% is EGP 6,000. Use form 20 by 31 March 2027 and keep the Decision 420 records. Check professional reporting obligations separately.

```oa-check
name: Developer, Law 6 tax
inputs:
  turnover: 1200000
  rate: 0.005
steps:
  - tax: turnover * rate
expected:
  tax: 6000.00
```

**Example 2. Decision to incorporate.** Compare an LLC for the same developer. If it independently qualifies on the same EGP 1,200,000 of turnover, Law 6 tax is EGP 6,000. Illustrative incremental annual accounts and audit costs of EGP 40,000 plus filings of EGP 10,000 give EGP 50,000 of added cost. A company-only contract generating EGP 80,000 of incremental margin leaves EGP 30,000 before any tax or other changes. Below EGP 50,000 the margin fails to cover these costs. Recalculate turnover and tax for the contract before deciding.

```oa-check
name: Decision, incorporate if company-only margin exceeds added cost
inputs:
  audit_cost: 40000
  filing_cost: 10000
  extra_margin: 80000
steps:
  - added_cost: audit_cost + filing_cost
  - net_gain: extra_margin - added_cost
expected:
  added_cost: 50000.00
  net_gain: 30000.00
```

**Example 3. EGX-listed joint-stock company.** Prepare the tax return and annual statements, check the FRA auditor register and obtain the issuer's FRA and EGX reporting calendar. For the year starting 1 January 2027 apply the new audit standards date test.

**Example 4. Layla, sole proprietor developer, EGP 1,200,000 approximate 2025 turnover, general system.** The amount already exceeded the former books threshold. Reconcile revenue, costs, depreciation and taxable profit. The ordinary calendar 2025 return was due by 31 March 2026. From 29 July 2026 the regular books rule no longer depends on that threshold. Check any separate assurance requirement. Turnover alone cannot establish Law 6 eligibility.

**Example 5. Layla incorporates a one-person company or LLC for larger contracts.** Arrange the company statements and auditor under art. 128. Check the reporting framework, commercial register deposit, GAFI record and any IFRS pack separately. File the annual return with the required attachments before 1 May or within four months after the company's year end. Verify the current return's attachment list before treating the full audit pack as mandatory for ETA.

## Ask the client first

1. Natural person or company, and which company form?
2. Commercial, industrial, craft or professional activity?
3. In Law 6 (request date), or on the general system?
4. Financial year end, and does it start on or after 1 January 2027 for the audit standards?
5. Listed on EGX, or regulated by the FRA or the Central Bank?
6. Does a bank, lender, partner or foreign parent require audited, reviewed or IFRS statements?

Obtain Egyptian professional review for auditor qualifications and appointment, sector or lender requirements, partnerships, public-interest entities, any standard-specific comparison with IFRS, the audit changeover, SME standards, group reporting, business combinations and transfer pricing.

Self-checks before handing over: inputs trace to source documents; the taxpayer type matches its row in the deadlines table; the deadline matches Law 206 art. 31; Law 6 status is confirmed before form 20 is used; no statement that EAS equals IFRS and no audit opinion given; the referral list above has been applied.

Never assume a blanket exemption for an individual or partnership. Do not sign, certify or imply an audit opinion. Refer banks, insurers and other specialist regulated entities.

## Sources

| Source | URL | Read on |
|---|---|---|
| Law 150/2026, arts. 1 and 3 | https://eta.gov.eg/sites/default/files/2026-08/law.no_.150.of_.2026.pdf | 2026-12-19 |
| Companies Law 159/1981, arts. 64, 103–106 and 128 as amended | https://fra.gov.eg/wp-content/uploads/1981/10/%D9%82%D8%A7%D9%86%D9%88%D9%86-%D8%B1%D9%82%D9%85-159-%D9%84%D8%B3%D9%86%D8%A9-1981-%D8%A8%D8%B4%D8%A3%D9%86-%D8%A7%D8%B5%D8%AF%D8%A7%D8%B1-%D9%82%D8%A7%D9%86%D9%88%D9%86-%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D9%85%D8%B3%D8%A7%D9%87%D9%85%D9%87-%D9%88%D8%B4%D8%B1%D9%83%D8%A7%D8%AA-%D8%A7%D9%84%D8%AA%D9%88%D8%B5%D9%8A%D9%87-%D8%A8%D8%A7%D9%84%D8%A7%D8%B3%D9%87%D9%85-%D9%88.docx.pdf | 2026-12-19 |
| Law 206/2020, arts. 31, 38 and 68–71 as originally enacted | https://eta.gov.eg/sites/default/files/2024-03/law_no.206-2020.pdf | 2026-12-19 and 2026-11-26 |
| Law 211/2020, arts. 1 and 3, replacement art. 70 | https://eta.gov.eg/sites/default/files/2026-05/law_no.211-2020.pdf | 2026-12-19 |
| Law 7/2025, arts. 1–2, art. 45 bis | https://www.eta.gov.eg/sites/default/files/2025-02/law_no.7.of_.2025.pdf | 2026-12-19 |
| Law 6/2025, arts. 1–4, 10, 12 and 13 | https://eta.gov.eg/sites/default/files/2025-02/law_no.6.of_.2025.pdf | 2026-11-26 |
| Minister of Finance Decision 420/2025, arts. 2–3 | https://eta.gov.eg/sites/default/files/2025-12/mof.decision.no_.420.of_.2025.pdf | 2026-11-26 |
| ETA services guide, Law 152 transition, p. 251 | https://eta.gov.eg/sites/default/files/2025-08/guide.of_.the_.egyptian.tax_.authority.services.second%20edition.pdf | 2026-11-26 |
| Decree 3725/2025 art. 1, financial year start. Original Gazette text read on 16 November 2026. Link to the FRA register entry only | https://fra.gov.eg/regulations/%D9%82%D8%B1%D8%A7%D8%B1-%D8%B1%D8%A6%D9%8A%D8%B3-%D9%85%D8%AC%D9%84%D8%B3-%D8%A7%D9%84%D9%88%D8%B2%D8%B1%D8%A7%D8%A1-%D8%B1%D9%82%D9%85-3725-%D9%84%D8%B3%D9%86%D8%A9-2025/ | 2026-12-19 (index) |
| FRA announcement of Decree 3725/2025, 2 November 2025, issuance and January 2027 changeover | https://fra.gov.eg/fra_news/%D8%B1%D8%A6%D9%8A%D8%B3-%D8%A7%D9%84%D9%88%D8%B2%D8%B1%D8%A7%D8%A1-%D9%8A%D9%8F%D8%B5%D8%AF%D8%B1-%D8%A7%D9%84%D9%86%D8%B3%D8%AE%D8%A9-%D8%A7%D9%84%D9%85%D9%8F%D8%AD%D8%AF%D8%AB%D8%A9-%D9%85%D9%86/ | 2026-12-20 |
| EAS 1, paras. 10–12, 16, 36, 38 and 40A | https://fra.gov.eg/wp-content/uploads/2024/03/%D9%85%D8%B9%D9%8A%D8%A7%D8%B1-%D8%A7%D9%84%D9%85%D8%AD%D8%A7%D8%B3%D8%A8%D8%A9-%D8%A7%D9%84%D9%85%D8%B5%D8%B1%D9%8A-%D8%B1%D9%82%D9%85-1-%D8%B9%D8%B1%D8%B6-%D8%A7%D9%84%D9%82%D9%88%D8%A7%D8%A6%D9%85-%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9.pdf | 2026-12-19 |
| FRA auditor register, Capital Market Law art. 11 | https://fra.gov.eg/auditors-portal/ | 2026-12-19 |

Not yet confirmed. Do not rely on this Guide to determine the following obligations. Check individual and partnership audit duties, regulated and listed reporting periods and extensions, GAFI procedures and exact ETA attachments. Do not infer universal EAS or IFRS scope, SME concessions, equivalence with IFRS 9, 15, 16 or 17, the proposed 1 July 2024 insurance transition, or ISA and ISQM application from 2025 from a list of legislation. Obtain the relevant versions of the standards and decisions, including Decisions 110/2015 and 69/2019, later amendments and the committee decisions 2115/2023 and 712/2026. Confirm Decision 166/2008 cancellation, international fallback and detailed audit provisions before applying them.
