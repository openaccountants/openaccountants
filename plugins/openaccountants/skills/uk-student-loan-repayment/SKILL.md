---
name: uk-student-loan-repayment
description: "Use this skill whenever asked about UK Student Loan repayment for self-employed individuals. Trigger on phrases like \"student loan repayment\", \"Plan 1\", \"Plan 2\", \"Plan 4\", \"Plan 5\", \"Plan 5 student loan\", \"Postgraduate loan repayment\", \"postgraduate loan\", \"April 2026 student loan threshold\", \"student loan self-employed\", \"student loan Self Assessment\", \"SLC repayment\", \"student loan deduction\", or any question about student loan obligations for a self-employed client. Also trigger when classifying bank statement transactions showing SLC repayments via SA, PAYE student loan deductions, or direct SLC payments. This skill covers Plan 1-5 and Postgraduate Loan thresholds across three tax years (2024-25, 2025-26, 2026-27), self-employed SA calculation, multiple plan interaction, bank statement classification patterns, overseas earnings, write-off periods, and edge cases. ALWAYS read this skill before touching any UK student loan repayment work."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/uk-student-loan-repayment"
  jurisdiction: "GB"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# UK Student Loan Repayment

UK Student Loan Repayment for the self-employed, tax year 2026/27 (6 April 2026 to 5 April 2027), with the 2024/25 and 2025/26 figures for earlier returns. Historical thresholds were checked on 30 November 2026; the applicable 2026/27 payroll-source proof read on 27 November 2026 is reused. Annual Self Assessment rules, not payroll-period rounding, govern these illustrations.

## Scope

**Read this whole skill before computing or classifying anything.**

This skill computes the student loan repayment a self-employed borrower makes through Self Assessment, offsets PAYE deductions, handles more than one plan, and classifies student loan items on a bank statement. It does not cover loan balances, interest, disputes with the Student Loans Company, or the overseas income assessment (refer, see When to refuse or refer).

### Quick reference

- **Country:** United Kingdom
- **Primary legislation:** Teaching and Higher Education Act 1998; Education (Student Loans) (Repayment) Regulations 2009 (SI 2009/470), especially regulations 15, 19, 20 and 29–35; the applicable Scottish/Northern Irish loan rules also matter to entitlement and cancellation.
- **Administering Body:** Student Loans Company (SLC); collected by HMRC via Self Assessment
- **Tax Years Covered:** 2024-25, 2025-26, 2026-27
- **Currency:** GBP only
- **Payment method:** Via Self Assessment, with the balancing payment normally due 31 January after the tax year (Rule 6 exceptions). Not part of payments on account
- **Not tax-deductible:** Student loan repayments are NOT business expenses
- **Contributor:** Open Accountants
- **Review status:** Source-cited draft: not reviewed by an accountant.

### Student loan repayment, tax year 2026/27, at a glance

- **Plan 1, 2026/27:** GBP 26,900 a year, 9% above it
- **Plan 2, 2026/27:** GBP 29,385 a year, 9% above it
- **Plan 4, 2026/27:** GBP 33,795 a year, 9% above it
- **Plan 5, 2026/27:** GBP 25,000 a year, 9% above it
- **Postgraduate Loan, 2026/27:** GBP 21,000 a year, 6% above it
- **Tax-deductible?** No. Repayments are not a business expense.
- **Capital gains included?** No.
- **Unearned income included?** Only if total unearned income is over GBP 2,000.

## Ask the client first

### Required inputs

**Required before finalising**: plan type(s), tax year, SLC notice confirming repayment is due for that year, income by source, statutory exclusions and reliefs, actual payroll deductions separated between student and Postgraduate Loans, and any repayment/cancellation or overseas notices.

**Supporting records**: all employers’ payslips/P60s, complete return data and tax calculation, HMRC account/payment allocation and SLC account/notices. A final employer’s P60 does not include earlier employers’ loan deductions.

**Ideal**: complete SA100 return data, SLC repayment schedule, confirmation of plan type from SLC.

### Conservative defaults

| Ambiguity | Default |
| --- | --- |
| Unknown plan type | STOP: do not guess; direct client to SLC |
| Unknown total income | Ask: threshold comparison requires total relevant income |
| Unknown PAYE deductions | Ask: PAYE offset affects SA balance |
| Unknown unearned income | Ask if total unearned > GBP 2,000 (GBP 2,000 or below = excluded) |
| Unknown overseas status | Flag for reviewer: SLC applies country-specific thresholds |
| 2027-28 or later calculation | Outside this three-year table; obtain that year’s official rules before use, without carrying forward an old threshold |

### Onboarding fallback (bank statement only)

If the client provides only a bank statement:

1. **Identify HMRC SA payments**: these contain the student loan component (if any).
2. **Look for direct SLC payments**: they may be voluntary, overseas or other repayments. Confirm their nature from SLC records; do not treat them as PAYE deductions.
3. **Flag:** "Student loan repayments for self-employed are collected through Self Assessment and combined with income tax and NIC in a single HMRC payment. The bank statement cannot isolate the student loan component. Please provide the SA302 tax calculation and confirm the plan type with SLC."

## The method, step by step

1. **Confirm the plan type(s) and SLC repayment-start notice** (eligibility below). Never infer them from graduation year alone. Check any stop, settlement or cancellation notice before charging the year.
2. **Pick the tax year's thresholds** from the rates table. If the year's threshold is not yet published, stop and flag (Rule 10).
3. **Build repayment income under regulation 29** (Rule 2), including the specified exclusions, loss relief and pension-relief adjustments. Do not use net bank receipts or simply copy taxable income after the personal allowance.
4. **Apply the formula** (Rule 1) for one plan, or the multiple-plans rule (Rule 4).
5. **Deduct PAYE student loan deductions** already made (Rule 3).
6. **Put the balance on the 31 January balancing payment**, not the payments on account (Rule 6).
7. **Check write-off proximity** before any advice on voluntary overpayments (Rule 7, T2-3).

### Rates, bands and thresholds

| Plan and year | Repayment threshold and rate | Applies | Official source |
| --- | --- | --- | --- |
| Plan 1, 2026/27 | GBP 26,900 a year, 9% | Income over the threshold | https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027 |
| Plan 2, 2026/27 | GBP 29,385 a year, 9% | Income over the threshold | same |
| Plan 4, 2026/27 | GBP 33,795 a year, 9% | Income over the threshold | same |
| Plan 5, 2026/27 | GBP 25,000 a year, 9% | Income over the threshold; collections from April 2026 | same |
| Postgraduate Loan, 2026/27 | GBP 21,000 a year, 6% | Income over the threshold | same |
| Plan 1, 2025/26 | GBP 26,065 a year, 9% | 2025/26 returns | https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2025-to-2026 |
| Plan 2, 2025/26 | GBP 28,470 a year, 9% | 2025/26 returns | same |
| Plan 4, 2025/26 | GBP 32,745 a year, 9% | 2025/26 returns | same |
| Postgraduate Loan, 2025/26 | GBP 21,000 a year, 6% | 2025/26 returns | same |
| Plan 1, 2024/25 | GBP 24,990 a year, 9% | 2024/25 returns | https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2024-to-2025 |
| Plan 2, 2024/25 | GBP 27,295 a year, 9% | 2024/25 returns | same |
| Plan 4, 2024/25 | GBP 31,395 a year, 9% | 2024/25 returns | same |
| Postgraduate Loan, 2024/25 | GBP 21,000 a year, 6% | 2024/25 returns | same |
| Rates, all plans 2026/27 | 9% over the threshold on Plan 1, 2, 4 or 5; 6% over the threshold on a Postgraduate Loan | Borrower's yearly income | https://www.gov.uk/repaying-your-student-loan/what-you-pay |
| Unearned income | Excluded unless it exceeds GBP 2,000 for the year | Total income for repayment | https://www.legislation.gov.uk/uksi/2009/470/regulation/29 |
| Combination of plan 1, 2, 4 or 5 loans | The threshold of the loan with the lowest threshold applies | SI 2009/470 reg 29(5A) | same |

Plan 5 has no 2024/25 or 2025/26 row: collections began in 2026/27, so no Plan 5 repayment is due for those years (Rule 8). Thresholds change on 6 April each year: check the next year's figures before using them.

### Which plan the client is on

- **Plan 1 eligibility**: Student Finance England or Wales courses started before 1 September 2012; all Student Finance Northern Ireland borrowers (undergraduate and postgraduate).
- **Plan 2 eligibility**: Student Finance England undergraduate or PGCE courses started 1 September 2012 to 31 July 2023; Student Finance Wales undergraduate or PGCE courses started on or after 1 September 2012. Advanced Learner Loans and other loan/course products require confirmation from the SLC account; do not classify an English postgraduate loan as Plan 2 just from its start date.
- **Plan 4 eligibility**: all Student Awards Agency Scotland borrowers, undergraduate or postgraduate.
- **Plan 5 eligibility**: Student Finance England undergraduate or PGCE courses started on or after 1 August 2023 (collections began April 2026).
- **Postgraduate Loan (PGL) eligibility**: England/Wales master's and doctoral loans.

Plan eligibility source: [Which repayment plan you’re on](https://www.gov.uk/repaying-your-student-loan/which-repayment-plan-you-are-on), read in the [official complete guidance](https://www.gov.uk/repaying-your-student-loan/print) on 2026-11-30. These are ordinary course categories, not a substitute for the SLC account. Repayment ordinarily starts no earlier than the April after leaving the course; part-time, doctoral and other special start rules require the actual SLC notice ([regulation 15](https://www.legislation.gov.uk/uksi/2009/470/regulation/15)).

### Rule 1: single plan formula

Annual repayment = max(0, repayment income after Rule 2 adjustments − threshold) × rate. The income in the simple examples is already the adjusted repayment base. Keep the annual Self Assessment calculation in pounds and pence; do not import the PAYE rule that ignores pence in each payroll-period deduction. [Regulation 29](https://www.legislation.gov.uk/uksi/2009/470/regulation/29); [SA110 notes for 2025/26, K37–K45](https://assets.publishing.service.gov.uk/media/69c4fc274a06660f0854422a/SA110-Notes-2026.pdf).

### Rule 2: what income counts

| Income Type | Included? |
| --- | --- |
| Self-employment profits (SA103) | Yes |
| Employment income | Yes, subject to the statutory benefit exclusions; actual payroll deductions offset separately |
| Savings income | Yes, if total unearned > GBP 2,000 |
| Dividend income | Yes, if total unearned > GBP 2,000 |
| Ordinary rental income | Yes, if total unearned > GBP 2,000; special property classifications need statutory reconciliation |
| Pension income | Yes |
| Capital gains | No |

Regulation 29(4) starts with total income at Step 1 of section 23 Income Tax Act 2007, before the personal allowance. Exclude unearned income unless its aggregate exceeds GBP 2,000; when it does, include the whole amount, not only the excess. Also exclude the specified Incapacity Benefit, Employment and Support Allowance and benefits in kind under ITEPA Part 3 Chapters 5, 6, 7 and 10. Deduct qualifying losses relieved under ITA sections 64, 83, 118, 120 and 128, post-cessation payments relieved under section 96, and qualifying FA 2004 pension-relief amounts not already deducted at Step 1. Do not deduct the same item twice. Ordinary savings, dividends and rental income are examples of unearned income; pension income is included as specified by the income rules. Special income classifications or reliefs must be reconciled to the statute before use. An unresolved special-property or relief outcome is non-usable; refer to a partner accountant before acting. [Regulation 29(4)–(5)](https://www.legislation.gov.uk/uksi/2009/470/regulation/29).

### Rule 3: PAYE offset

Assess the annual charge, then subtract the actual deductions from earnings for that year, keeping the student and Postgraduate Loan streams separate. Do not estimate the credit as 9% or 6% of annual employment income: payroll uses pay-period thresholds and ignores pence. Do not include direct overseas or voluntary SLC payments in the payroll-deduction credit. [Regulation 31](https://www.legislation.gov.uk/uksi/2009/470/regulation/31); [HMRC return guidance](https://www.gov.uk/guidance/tell-hmrc-about-a-student-loan-in-your-tax-return).

A negative difference is not authority to promise a refund of every deduction. SLC handles qualifying payroll overpayment refunds, including annual income below the relevant threshold; voluntary extra repayments are not refundable merely because income was low. Where the loan is repaid in full, SLC/HMRC must reconcile the loan cap and any Self Assessment charge; regulation 20 distinguishes payroll/direct refunds from excess Self Assessment payments returned to HMRC for the borrower’s account. Obtain the notices and corrected account rather than asserting all refunds come only from SLC.

### Rule 4: multiple plans

Plans 1, 2, 4 and 5 together give one 9% repayment above the lowest of their thresholds, not one charge per plan (Education (Student Loans) (Repayment) Regulations 2009, reg 29(5A); [GOV.UK: repaying your student loan](https://www.gov.uk/repaying-your-student-loan/print)). A Postgraduate Loan is a separate 6% charge above its own threshold, paid at the same time (reg 29(3A)).

| Combination (2025-26 figures) | Calculation | Source |
| --- | --- | --- |
| Plan 2 + Postgraduate Loan | 9% above GBP 28,470 AND 6% above GBP 21,000 | https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2025-to-2026 |
| Plan 1 + Postgraduate Loan | 9% above GBP 26,065 AND 6% above GBP 21,000 | same |
| Plan 1 + Plan 2 | One 9% charge above GBP 26,065 (the lower threshold). SLC splits it between the loans | same |

**Maximum combined rate**: 15% (9% + 6%) where the income is above both the undergraduate plan threshold and the Postgraduate Loan threshold.

### Rule 5: not tax-deductible

Student loan repayments are personal loan repayments, not a deduction from trading profits. Keep any owner payment in the accounts with the appropriate personal/drawings treatment; do not erase the bank entry. [HMRC expenses guidance](https://www.gov.uk/expenses-if-youre-self-employed/legal-financial) excludes loan repayments; [ITTOIA 2005 section 34](https://www.legislation.gov.uk/ukpga/2005/5/section/34) restricts deductions to expenses wholly and exclusively for the trade.

### Rule 6: payment schedule (via Self Assessment)

The student loan balance remaining after verified payroll deductions is normally due with the balancing payment on 31 January after the tax year. Regulation 35(2) provides a special three-month deadline where timely notification of chargeability was followed by a return notice issued after 31 October; amendments/enquiries also follow their statutory deadlines. It is not included in payments on account, so it never goes into the 31 January or 31 July POA ([payments on account](https://www.gov.uk/understand-self-assessment-bill/payments-on-account): the balancing payment "will also include anything you owe for capital gains or student loans"). See uk-payments-on-account.

### Rule 7: write-off periods

| Plan | Write-off | Source |
| --- | --- | --- |
| Plan 1 (first loan paid before 1 September 2006) | Age 65 | https://www.gov.uk/repaying-your-student-loan/print |
| Plan 1 (first loan paid on or after 1 September 2006) | 25 years after the April first due to repay | same |
| Plan 2 | 30 years after the April first due to repay | same |
| Plan 4 (first loan paid on or after 1 August 2007) | 30 years after the April first due to repay | same |
| Plan 4 (first loan paid before 1 August 2007) | Age 65 or 30 years, whichever comes first | same |
| Plan 5 | 40 years after the April first due to repay | same |
| Postgraduate Loan (England or Wales) | 30 years after the April first due to repay | same |

The table gives the ordinary published periods, not a settlement certificate. Regulation 19 makes cancellation for Plans 1, 2, 3 and 5 conditional on not being in breach of repayment obligations, defines the post-2006 Plan 1 cohort more precisely than first-payment date alone, and preserves liabilities for earlier tax years/pay periods. Confirm the cohort, due-start date, compliance, arrears and cancellation with SLC; special course cancellation is outside the simple age/time table. Do not stop a return charge solely because the borrower has reached the age or anniversary. Historical death/disability queries and individual cancellation/interest advice are non-usable without SLC evidence and professional review. Refer to a partner accountant before acting. Do not infer cancellation from a bank description. [Regulation 19](https://www.legislation.gov.uk/uksi/2009/470/regulation/19).

### Rule 8: Plan 5 timing

Plan 5 collections began April 2026. For 2024-25 SA, no Plan 5 repayment is due. For 2025-26 SA, no Plan 5 repayment is due either (collections only begin in tax year 2026-27). From 2026-27 onwards, Plan 5 repayments apply at 9% above the published threshold.

### Rule 9: unearned income rule

Total unearned income (savings + dividends + rent) only counts if it exceeds GBP 2,000 a year (SI 2009/470 reg 29).

### Rule 10: threshold publication timing

This Guide proves only 2024/25, 2025/26 and 2026/27. For 2027/28 or later, obtain the exact year’s official threshold and operative rules before computing. If unavailable, the result is non-usable; do not substitute a prior year or present a provisional filing amount. This does not assert whether a later year’s threshold has already been announced.

## Boundary and exception table

### Tier 2 catalogue

| Code | Trigger | Action |
| --- | --- | --- |
| T2-1 Multiple plan interaction | Client has more than one plan type simultaneously | Confirm plan types with SLC before computing. Undergraduate plans (1, 2, 4, 5) share one 9% charge above the lowest threshold; a Postgraduate Loan adds 6% above its own threshold |
| T2-2 Overseas earnings | Client lives outside the UK for more than 3 months | SLC applies country-specific thresholds. Do not use UK thresholds. Escalate |
| T2-3 Approaching write-off date | Client is within 2 years of write-off | This is a review trigger, not a statutory two-year rule. Confirm SLC cancellation eligibility and explain extra payments cannot normally be reclaimed; no blanket recommendation. Refer to a partner accountant before acting |
| T2-4 Mid-year overseas move | Client was UK-resident part of the year, then moved abroad | Non-usable for an automatic time split: do not divide annual thresholds or income by months. Obtain HMRC/SLC assessment and payment records. Refer to a partner accountant before acting |
| T2-5 Early repayment decision | Client asks whether to make voluntary overpayments | Flag for reviewer. Consider interest rates, write-off proximity, and opportunity cost |
| T2-6 Later year outside the table | Computation requires 2027-28 or later | Non-usable until that year’s official rules are proved. No old-year placeholder. Refer to a partner accountant before acting |

### Payment pattern library (bank statements)

These descriptions identify candidates for reconciliation, not proof of tax type, plan or amount. **EXCLUDE means exclude a confirmed personal loan/tax item from trading profit and loss, while retaining the bank entry and reconciliation.** Generic HMRC debits may concern other taxes; obtain the account allocation first.

**Student loan repayments via Self Assessment**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| HMRC SELF ASSESSMENT | Candidate SA payment | Confirm allocation; any loan component needs the tax calculation/account, not the description |
| HMRC, HM REVENUE & CUSTOMS | Unresolved HMRC payment | Do not assume Self Assessment or a student loan component |
| SA PAYMENT, SA BALANCING | Candidate SA payment | Confirm against HMRC records; then exclude the owner’s personal payment from trading expenses |

**Direct SLC payments (voluntary overpayments or overseas)**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SLC, STUDENT LOANS COMPANY | EXCLUDE: student loan repayment | Direct payment to SLC (voluntary overpayment or overseas repayment) |
| STUDENT LOAN, STUDENT LOANS | Candidate personal loan | Confirm purpose and recipient before classification |
| ERUDIO STUDENT LOANS | Candidate legacy personal loan | Confirm agreement and creditor statement; no income-contingent-plan computation from this label |

**PAYE deductions (visible on payslips, not bank statement)**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SALARY, WAGES (incoming credit) | Candidate salary receipt, not a loan-payment amount | A net credit proves neither gross earnings nor whether any loan deduction occurred; obtain payslips |

**SLC refunds**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| SLC REFUND, STUDENT LOANS REFUND | Candidate refund | Reconcile principal and any interest separately; no blanket tax-free classification |

### How student loan payments appear on UK bank statements

Self Assessment payments can combine tax, NIC and loan repayments. A debit or its date does not establish the component: obtain the return/software or HMRC tax calculation and account allocation. Student loan repayments are excluded from payments on account, but a generic July or January transfer can settle other debts too.

Direct SLC payments may be voluntary or required overseas repayments. Neither is an employer deduction for the Self Assessment payroll-credit box. Confirm them from SLC records. Employment loan deductions appear on payroll records, not as an identifiable amount in a net salary bank credit. Use all employers’ records; the final P60 alone can omit earlier employers’ deductions. Refunds require the SLC breakdown, particularly because an excess repayment may include interest under regulation 20. Do not assume the entire receipt is non-taxable.

## Worked cases

All amounts are illustrations, not client data.

### Checked examples

```oa-check
name: Plan 2 and Postgraduate Loan, income GBP 42,000 (2024/25)
inputs:
  income: 42000
  plan2: 27295
  pgl: 21000
steps:
  - p2: pct(income - plan2, 9)
  - pg: pct(income - pgl, 6)
  - total: p2 + pg
expected:
  p2: 1323.45
  pg: 1260
  total: 2583.45
```

```oa-check
name: Plan 2 and Postgraduate Loan, income GBP 42,000 (2026/27)
inputs:
  income: 42000
  plan2: 29385
  pgl: 21000
steps:
  - p2: pct(income - plan2, 9)
  - pg: pct(income - pgl, 6)
  - total: p2 + pg
expected:
  p2: 1135.35
  pg: 1260
  total: 2395.35
```

### Three-year worked example: Plan 2 + PGL SA filer

Hypothetical: a self-employed UK consultant with both a Plan 2 undergraduate loan and a Postgraduate Loan. Trading profits are the only relevant income (no employment, no unearned income above GBP 2,000). Demonstrates how the SA deduction shifts as thresholds rise. Assume trading profits of **GBP 42,000** in each of the three years (held constant to isolate the threshold effect).

**Year 1: 2024-25**

| Component | Threshold | Income above | Rate | Repayment | Source |
| --- | --- | --- | --- | --- | --- |
| Plan 2 | GBP 27,295 | GBP 14,705 | 9% | GBP 1,323.45 | https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2024-to-2025 |
| PGL | GBP 21,000 | GBP 21,000 | 6% | GBP 1,260.00 | same |
| **Total via SA** |  |  |  | **GBP 2,583.45** | same |

**Year 2: 2025-26**

| Component | Threshold | Income above | Rate | Repayment | Source |
| --- | --- | --- | --- | --- | --- |
| Plan 2 | GBP 28,470 | GBP 13,530 | 9% | GBP 1,217.70 | https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2025-to-2026 |
| PGL | GBP 21,000 | GBP 21,000 | 6% | GBP 1,260.00 | same |
| **Total via SA** |  |  |  | **GBP 2,477.70** | same |

Change from 2024-25: **down GBP 105.75** (Plan 2 threshold rose by GBP 1,175; GBP 1,175 x 9% = GBP 105.75 less on Plan 2; PGL threshold unchanged).

**Year 3: 2026-27**

| Component | Threshold | Income above | Rate | Repayment | Source |
| --- | --- | --- | --- | --- | --- |
| Plan 2 | GBP 29,385 | GBP 12,615 | 9% | GBP 1,135.35 | https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027 |
| PGL | GBP 21,000 | GBP 21,000 | 6% | GBP 1,260.00 | same |
| **Total via SA** |  |  |  | **GBP 2,395.35** | same |

Change from 2025-26: **down GBP 82.35** (Plan 2 threshold rose by GBP 915; GBP 915 x 9% = GBP 82.35 less on Plan 2; PGL threshold unchanged).

**Key takeaway:** With constant profits of GBP 42,000, the SA deduction shifts modestly year-on-year as Plan 2 thresholds rise. The PGL threshold is unchanged in these three covered years; this is not a forecast for later years.

### Bank statement classifications

Six bank statement classifications for a hypothetical UK self-employed graphic designer with a Plan 2 loan and Postgraduate Loan.

**Example 1: SA balancing payment candidate.** Input line: `31.01.2027 ; HMRC SELF ASSESSMENT ; DEBIT ; BALANCING PAYMENT ; -5,800.00 ; GBP`. The date and description suggest a balancing payment, but do not prove its allocation or loan amount. Reconcile GBP 5,800.00 to HMRC and the tax calculation; exclude the confirmed owner payment from trading expenses. Do not invent a loan component.

**Example 2: stated voluntary overpayment.** Input line: `15.05.2026 ; STUDENT LOANS COMPANY ; DEBIT ; VOLUNTARY OVERPAYMENT ; -500.00 ; GBP`. Confirm the stated purpose against SLC. If confirmed, GBP 500.00 is a personal extra repayment, not a business deduction or payroll credit in Self Assessment. Do not recommend it solely from this description.

**Example 3: employment salary candidate.** Input line: `28.02.2026 ; DESIGN AGENCY LTD ; CREDIT ; FEB SALARY ; +2,400.00 ; GBP`. Preserve the GBP 2,400.00 net receipt. It is not an identifiable student loan payment and does not prove that any PAYE loan deduction occurred. Obtain the payslip and gross earnings/deduction details.

**Example 4: SLC refund candidate.** Input line: `20.06.2026 ; SLC REFUND ; CREDIT ; OVERPAYMENT REFUND ; +320.00 ; GBP`. Reconcile GBP 320.00 to SLC’s refund notice. Principal and any interest must be distinguished; the original blanket “not taxable” result is non-usable without that breakdown. Refer to a partner accountant before acting.

**Example 5: stated payment on account.** Input line: `31.07.2026 ; HMRC ; DEBIT ; 2ND PAYMENT ON ACCOUNT ; -2,900.00 ; GBP`. If HMRC confirms allocation as the second payment on account, it contains no student loan charge: that charge belongs to the balancing calculation. The bank label alone does not prove allocation. Retain and reconcile GBP 2,900.00; exclude the confirmed personal tax payment from trading expenses.

**Example 6: legacy-loan candidate.** Input line: `01.04.2026 ; ERUDIO STUDENT LOANS ; DEBIT ; MONTHLY REPAYMENT ; -180.00 ; GBP`. Preserve GBP 180.00 and obtain the agreement/statement. The label alone does not establish a pre-1998 origination, fixed-payment obligation or any current plan. A confirmed owner loan repayment is not a trading expense. Legacy-contract computation is non-usable here; refer to a partner accountant before acting.

### Test suite (2025-26 figures unless stated)

- **Test 1:** Plan 2, self-employed, income GBP 35,000. (GBP 35,000 - GBP 28,470) x 9% = GBP 587.70.
- **Test 2:** Plan 1, self-employed, income GBP 60,000. (GBP 60,000 - GBP 26,065) x 9% = GBP 3,054.15.
- **Test 3:** Plan 4, self-employed, income GBP 40,000. (GBP 40,000 - GBP 32,745) x 9% = GBP 652.95.
- **Test 4:** Plan 5 (2026-27), income GBP 30,000. (GBP 30,000 - GBP 25,000) x 9% = GBP 450.00.
- **Test 5:** PGL only, income GBP 28,000. (GBP 28,000 - GBP 21,000) x 6% = GBP 420.00.
- **Test 6:** Plan 2 + PGL, income GBP 45,000 (2025-26). Plan 2 = GBP 1,487.70, PGL = GBP 1,440.00. Total = GBP 2,927.70.
- **Test 7:** Plan 2, income GBP 25,000. Below threshold. Repayment = GBP 0.
- **Test 8:** Plan 1, employed GBP 28,000 (PAYE deductions made) + self-employed GBP 12,000. Total GBP 40,000 (2025-26). Total = GBP 1,254.15. Reported PAYE input GBP 174.15; subtraction gives GBP 1,080.00. **Credit hold:** the original input is preserved, but PAYE deductions ignore pence per pay period, so this cannot be accepted as an ordinary payroll total without reconciliation. Do not replace it with a guessed whole-pound credit. The annual charge is proved; the final balance is non-usable until actual payroll records resolve the credit. Refer to a partner accountant before acting.
- **Test 9 (3-year sensitivity):** Plan 2 + PGL, profits GBP 42,000 each year. 2024-25: Plan 2 GBP 1,323.45 + PGL GBP 1,260.00 = GBP 2,583.45. 2025-26: Plan 2 GBP 1,217.70 + PGL GBP 1,260.00 = GBP 2,477.70. 2026-27: Plan 2 GBP 1,135.35 + PGL GBP 1,260.00 = GBP 2,395.35.

### Historical cases retained

These original 2025/26 cases predate the current layout. The same Rule 2 adjustments and due-start conditions apply; no new client facts are assumed.

- **EC2:** Plan 2 plus PGL, total repayment income GBP 40,000: GBP 1,037.70 plus GBP 1,140.00 = GBP 2,177.70 before actual payroll credits.
- **EC3:** Plan 2, repayment income GBP 20,000: below GBP 28,470, annual charge GBP 0; this does not remove the need to answer the loan questions correctly.
- **EC4:** Plan 1, employment GBP 30,000 plus self-employment GBP 15,000 = GBP 45,000: annual charge GBP 1,704.15. The original GBP 354.15 payroll estimate and GBP 1,350.00 balance are preserved as historical arithmetic, not verified credits: GBP 1,704.15 − GBP 354.15 = GBP 1,350.00. Actual period deductions must replace the estimate before filing; otherwise the balance is non-usable. Refer to a partner accountant before acting.
- **EC5:** UK-resident for 6 months then abroad: retain those facts, with T2-4’s non-usable time-split hold.
- **EC6:** Plan 1 post-2006, 2 years from the 25-year anniversary: retain the facts; apply T2-3, not an automatic instruction against overpayment.
- **EC7:** Loan fully repaid during the year while HMRC still calculates a charge: obtain SLC confirmation and ask HMRC to reduce/remove the charge as appropriate. Do not use the old unsupported rule counting income only up to the repayment date.
- **EC8 and original Test 4:** Plan 5 course started September 2023, left June 2025; income GBP 30,000 in 2025/26. No Plan 5 repayment is due for 2025/26. The old GBP 450.00 result belonged to a premature threshold calculation and is corrected to GBP 0 for that year; the separately retained 2026/27 Test 4 gives GBP 450.00 once repayment is due.
- **Historical payment dates:** 31 January 2026 and 31 July 2026 are not student-loan payments on account for 2025/26; its normal loan balancing deadline is 31 January 2027. The old 50% loan-payment-on-account rule is removed.

## When to refuse or refer

### Refusal catalogue

- **R-UK-SL-1: plan type unknown.** Trigger: client does not know plan type. Message: "Do not guess the plan type. Direct the client to check at repaymentplan.studentloanrepayment.co.uk or call SLC directly."
- **R-UK-SL-2: overseas borrower.** Trigger: client will be outside the UK for more than 3 months. Message: "SLC conducts an overseas income assessment with country-specific thresholds. Do not use UK thresholds. Escalate to SLC directly."
- **R-UK-SL-3: loan cancellation or SLC error.** Trigger: client disputes loan balance or believes SLC has made an error. Message: "Loan balance disputes and administrative errors must be resolved directly with SLC. Out of scope."
- **R-UK-SL-4: next year's thresholds not yet published.** Trigger: a 2027-28 or later computation requires a specific threshold that HMRC has not yet announced. Message: "A later year is outside this proved table. Obtain its official rules before use; no prior-year placeholder. Refer to a partner accountant before acting."

### Prohibitions

- NEVER guess the client's plan type
- NEVER include capital gains in the repayment income calculation
- NEVER treat student loan repayments as tax-deductible
- NEVER apply UK thresholds to the SLC overseas assessment; do not infer a UK Self Assessment/overseas time split
- NEVER advise voluntary overpayments without checking write-off proximity
- NEVER charge 9% twice for two undergraduate plans: one 9% charge applies above the lowest threshold; only a Postgraduate Loan adds a second (6%) charge
- NEVER assume PAYE deductions have been made: verify with payslips or P60
- NEVER present figures without noting that SLC manages the loan balance and interest
- NEVER finalise a year's figures without confirming HMRC has published that year's thresholds
- NEVER include unearned income if total unearned is GBP 2,000 or less

### Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, EA, tax attorney, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

## Filing and payment

- The repayment is computed through the Self Assessment return and normally paid with the **balancing payment on 31 January** after the tax year, subject to Rule 6’s statutory exceptions. It is never in a payment on account.
- Verify actual payroll credits separately for student and Postgraduate Loans. Follow Rule 3 for refunds, settlement and HMRC/SLC reconciliation; no automatic negative balance refund.
- The SA302 tax calculation shows the student loan line; it is the evidence for the amount.

### Working paper template

```
UK STUDENT LOAN REPAYMENT: WORKING PAPER
Client: [name]
Tax Year: [2024-25 / 2025-26 / 2026-27]
Prepared: [date]

INPUT DATA
  Plan type(s):                    [Plan 1/2/4/5/PGL]
  SLC due-start / stop notices:    [____]
  Step 1 total income:             GBP [____]
  Statutory exclusions / reliefs:  GBP [____] (Rule 2; no double deduction)
  Total relevant income:           GBP [____]
  Employment income:               GBP [____]
  Self-employment profits:         GBP [____]
  Unearned income (if > GBP 2,000): GBP [____]
  PAYE student loan deductions:    GBP [____]

PLAN [X] CALCULATION
  Threshold:                       GBP [____]   (flag if the year's threshold is not yet published)
  Income above threshold:          GBP [____]
  Rate:                            [9% / 6%]
  Gross repayment:                 GBP [____]
  Less PAYE deductions:            GBP [____]
  Net repayment via SA:            GBP [____]

[ONE 9% GROUP AT LOWEST THRESHOLD; REPEAT SEPARATELY ONLY FOR PGL]

TOTAL STUDENT LOAN VIA SA:         GBP [____]

PAYMENT SCHEDULE
  Balancing payment (31 Jan):      GBP [____]   (student loan is not in POAs)

REVIEWER FLAGS
  [List any Tier 2 flags, including threshold confirmation for any unpublished year]
```

## Completion checklist

- [ ] Plan type(s) confirmed with the client or SLC.
- [ ] Thresholds taken from the right tax year's row, and that year is published.
- [ ] SLC due-start/stop/settlement notices checked; Rule 2 exclusions and reliefs reconciled, without double deduction; unearned income included in full only above GBP 2,000; no capital gains.
- [ ] One 9% charge for undergraduate plans above the lowest threshold; 6% Postgraduate Loan added separately.
- [ ] Actual deductions checked for all employers, student and PGL streams separately; no annual-income estimate, voluntary or overseas payment in the payroll credit.
- [ ] Balance placed on the 31 January balancing payment, not the POAs.
- [ ] Overseas, write-off and voluntary overpayment flags raised where they apply.
- [ ] Not deducted as a business expense.

## Sources

| Source | What was read | URL | Read on |
|---|---|---|---|
| HMRC, Rates and thresholds for employers 2026 to 2027 | Applicable completed 27 November payroll proof reused for the Plan 1, 2, 4 and 5 and Postgraduate Loan thresholds and the 9% and 6% deduction rates for 2026/27 | https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027 | 2026-11-27 |
| HMRC, Rates and thresholds for employers 2025 to 2026 | Read for the Plan 1, 2 and 4 and Postgraduate Loan thresholds for 2025/26 | https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2025-to-2026 | 2026-11-30 |
| HMRC, Rates and thresholds for employers 2024 to 2025 | Read for the Plan 1, 2 and 4 and Postgraduate Loan thresholds for 2024/25 | https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2024-to-2025 | 2026-11-30 |
| GOV.UK, Repaying your student loan, section 4 | Read in the complete official guidance for the 2026/27 thresholds table and rates | https://www.gov.uk/repaying-your-student-loan/print | 2026-11-30 |
| GOV.UK, Repaying your student loan (print version) | Read for the lowest-threshold rule, the 3-month overseas rule and the write-off periods | https://www.gov.uk/repaying-your-student-loan/print | 2026-11-30 |
| GOV.UK, Which repayment plan you’re on, section 2 | Read in the complete official guidance for course dates and Northern Ireland/Scotland plans | https://www.gov.uk/repaying-your-student-loan/print | 2026-11-30 |
| GOV.UK, Payments on account | Read for student loans paid with the balancing payment | https://www.gov.uk/understand-self-assessment-bill/payments-on-account | 2026-11-30 |
| Education (Student Loans) (Repayment) Regulations 2009, reg 29 | Read for the GBP 2,000 unearned income rule, reg 29(3A) and the lowest-threshold rule in reg 29(5A) | https://www.legislation.gov.uk/uksi/2009/470/regulation/29 | 2026-11-30 |

Not yet confirmed: individual mid-year overseas allocations, the unreconciled payroll credits in Test 8 and historical EC4, refund interest/tax breakdowns, legacy-contract terms, and any later-year computation. These are non-usable holds requiring a partner accountant; the three covered years’ ordinary annual method remains usable. No assertion is made about later thresholds’ publication status.

Additional operative sources read on 2026-11-30: [repayment-start and notices, regulation 15](https://www.legislation.gov.uk/uksi/2009/470/regulation/15); [cancellation, regulation 19](https://www.legislation.gov.uk/uksi/2009/470/regulation/19); [refund routing, regulation 20](https://www.legislation.gov.uk/uksi/2009/470/regulation/20); [Self Assessment credits, regulation 31](https://www.legislation.gov.uk/uksi/2009/470/regulation/31); [payment deadlines, regulation 35](https://www.legislation.gov.uk/uksi/2009/470/regulation/35); [HMRC loan-return guidance](https://www.gov.uk/guidance/tell-hmrc-about-a-student-loan-in-your-tax-return); [2025/26 annual calculation notes](https://assets.publishing.service.gov.uk/media/69c4fc274a06660f0854422a/SA110-Notes-2026.pdf); [2025/26 SA110 pounds-and-pence fields](https://assets.publishing.service.gov.uk/media/69c4fc1123fcbcd838a6f6e8/SA110-2026.pdf); [personal loan repayments and expenses](https://www.gov.uk/expenses-if-youre-self-employed/legal-financial); [ITTOIA section 34](https://www.legislation.gov.uk/ukpga/2005/5/section/34).

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `uk-student-loan-repayment` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/uk-student-loan-repayment. If neither is available, confirm every figure against the official source pages cited above before relying on it.
