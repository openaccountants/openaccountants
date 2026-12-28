---
name: us-ca-return-assembly
description: Final assembly of the 2026 federal and California return package for a full-year California resident sole proprietor or single-member LLC owner. Runs the skills in dependency order (bookkeeping, Schedule C and SE, retirement, health insurance, QBI, federal assembly, federal estimates, 1099-NEC, California Form 540, Form 568, California estimates, form FTB 3853), then checks that each figure lands where the next form expects it, that federal and California agree where they must and differ only where California law says so, and produces three files for a credentialed reviewer (master workbook, reviewer brief, taxpayer action list). Trigger after us-ca-freelance-intake on "assemble the return", "finish my federal and California return", "reviewer package", "complete return package California".
version: "1.2"
jurisdiction: US-CA
tax_year: 2026
last_updated: 2026-12-11
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 1
reviewed_by: "Raz Gasparyan"
reviewed_on: 2026-12-03
domain: income-tax
type: router
---

# Federal and California return assembly for a California freelancer, tax year 2026

> **Source-cited, accountant-approved.** Built from the 2025 Form 540 and its booklet, the 2026 Form 540-ES instructions and the FTB extension page, read on 2026-11-13, and from the skills it routes to. Reviewed and approved by Raz Gasparyan on 2026-12-03. All outputs must be reviewed by a qualified tax professional before filing.

**Answer first.** This skill computes nothing new. It runs the federal and California skills in the order below, checks that every figure carries to the right line, records every refusal and judgment call, and hands a credentialed reviewer (enrolled agent, CPA or attorney) three files: a master workbook, a reviewer brief and a taxpayer action list. If an upstream skill did not run or a check fails, it says which one and carries on to the end rather than stopping to ask how to proceed.

**11 December correction scope.** The approval statement above describes the 3 December version, not a new attestation of these amendments. All existing review fields and examples are preserved. This assembly method carries independently supported upstream results; it cannot turn an upstream legal or calculation hold into a usable return figure.

## Scope and who this is for

A full-year California resident, sole proprietor or single-member LLC disregarded for federal tax, tax year 2026 (or an explicitly identified historical 2025 return, with that year's figures and any actual valid extension independently established), filing Form 1040, Form 540 and, for an LLC, Form 568. Out of scope: multi-state returns, foreign income, partnerships and corporations, e-filing itself (the reviewer files), and paying (the taxpayer pays).

## The method, step by step

### How it runs

Confirm actual return-filing requirements, legal entity classification and the applicable year through intake and the owning methods before selecting the forms. An unresolved requirement is a non-usable hold, not an instruction to file every listed form.

- Use what intake (`us-ca-freelance-intake`) collected. Ask the user again only where something is missing or contradicts itself; do not re-interrogate filing status, residency or entity.
- Do not ask how deep to go, which deliverables to prioritize, or announce a tool budget. Produce the package.
- Run the skills in order without status messages between them; one status line at the end.
- A failed self-check is a flag in the reviewer brief. Continue unaffected work, but stop the affected calculation or transfer and all dependent results. Deliver an explicit exception draft with missing figures and dependencies, never a final-ready package with an unresolved material check. Do not invent a fallback result or bypass an upstream refusal.
- Cite sources once, in the reviewer brief, not in the middle of each computation.
- State once, in the final output, that a credentialed reviewer must sign off before filing.
- If context runs short, finish the numbers, positions and flags first, then state which files are missing or partial.

### Order of the skills

| Step | Skill | Needs |
| --- | --- | --- |
| 1 | `us-sole-prop-bookkeeping` | Intake package |
| 2 | `us-schedule-c-and-se-computation` | Step 1 |
| 3 | `us-self-employed-retirement` | Step 2 |
| 4 | `us-self-employed-health-insurance` | Step 2 |
| 5 | `us-qbi-deduction` | Steps 2 to 4 |
| 6 | `us-federal-return-assembly` | Steps 2 to 5 |
| 7 | `us-quarterly-estimated-tax` | Federal total tax from step 6 |
| 8 | `us-1099-nec-issuance` | Step 1 (can run beside 2 to 7) |
| 9 | `ca-540-individual-return` (figures from `ca-income-tax`) | Federal AGI from step 6 |
| 10 | `ca-smllc-form-568` and `ca-llc-fee-and-tax` | LLC only; beside step 9 |
| 11 | `ca-estimated-tax-540es` | California total tax from step 9 |
| 12 | `ca-form-3853-coverage` | Coverage by month from intake; beside step 9 |
| 13 | This skill | Steps 1 to 12 |

### Checks that figures carry

**Federal.** Carry independently established Schedule C profit and regular Schedule SE tax through the owning federal method to the actual-year Schedules 1 and 2 and Form 1040. The deductible half excludes Additional Medicare Tax; retirement and health-insurance deductions each need their own upstream entitlement and limitation computation. QBI is below federal AGI, not an AGI adjustment or a generic percentage shortcut. Carry total tax, any properly computed Form 2210 penalty and payments only after their dependencies resolve. Obtain verified actual-year line numbers from `us-federal-return-assembly`; a missing or held form map blocks that transfer rather than authorizing the use of an older line number.

**California: 2025 reference map only.** The following rows identify the admitted 2025 form locations, not usable 2026 form fields. No claim is made here about whether a final 2026 form has been published. The authority’s draft-form page warns against filing draft forms or relying on draft instructions; its listing alone is not a final field map. Verify the actual-year Form 540 and Schedule CA map through the owning method before populating a return; otherwise hold that transfer and ask one of our partner accountants.

| From | To |
| --- | --- |
| Federal AGI | Form 540 line 13 |
| Schedule CA (540) Part I line 27 column B and column C | Lines 14 and 16 |
| Bonus depreciation and section 179 differences (FTB 3885A) | Schedule CA Section B line 3 |
| HSA deduction and employer HSA | Schedule CA Section C line 13 column B; line 1h column C |
| QBI deduction | Nothing: it is below federal AGI |
| California AGI | Line 17 |
| Tax | Line 31; exemption credits line 32 |
| Behavioral Health Services Tax | Line 62 (taxable income over $1,000,000) |
| Use tax | Line 91 and applicable checkbox instructions; obtain the actual treatment rather than assuming zero |
| FTB 3853 penalty or full-year coverage box | Line 92 |
| FTB 5805 penalty | Line 113 |
| Form 568 balance | Separate from Form 540 |

For this 2025 reference map, positive Schedule CA line 27 column B goes to Form 540 line 14 and positive column C to line 16. A negative column B total transfers as a positive amount to line 16; a negative column C total transfers as positive to line 14. Do not lose that sign reversal. These are admitted 2025 instructions, not authority to populate unverified 2026 fields.

**Federal and California together.** Check actual state/federal filing status and dependents rather than forcing equality; establish and document any RDP or other legally permitted difference through the owning method. Ordinary alignment is a reconciliation check, not a legal status election; standard or itemized may differ but the choice is documented; the Schedule C profit used federally is the start of Schedule CA; California depreciation recomputed where bonus or section 179 differs; reconcile the 1099-NEC payee list to Schedule C contract labor with traceable explanations for differences under the owning method’s reportability rules; do not force equal populations or totals or issue forms from ledger labels alone. List W-9 gaps with the ordinary February 1, 2027 deadline for 2026 Forms 1099-NEC (January 31 is Sunday), subject to independently established applicable relief. Reportability and transmission remain with the owning Guide.

### The three output files

1. **`<taxpayer>_2026_master.xlsx`**: one workbook with every worksheet and form (cover, income, Schedule C, Form 4562, Form 8829, Schedule SE, retirement, SE health, Form 8962, Form 8995 or 8995-A, Schedules 1 and 2, Form 1040, Form 2210, Form 540, Schedule CA (540), FTB 5805, Form 568, FTB 3853, 1099-NEC batch, 2027 estimates). Build the cross-sheet anchors first. Every summary and tax figure must be a live formula linked to the source schedules; only genuine inputs are typed, shaded yellow and labeled. Recalculate, check there is no #REF!, and trace every summary figure to its source lines. Reconcile amounts exactly under the established form rounding rules, with any display rounding documented; a blanket $1 tolerance must not hide a wrong carry or plug. Clearly label incomplete sheets and stop dependent formulas instead of substituting zero for missing legal results.
2. **`reviewer_brief.md`**: taxpayer summary; each computation (Schedule C, SE tax, retirement, SE health, QBI, federal tax, California tax, Form 568); federal and California reconciliation; reviewer attention flags; refusals triggered; positions taken; self-check results; sources.
3. **`taxpayer_action_list.md`**: what the taxpayer must do only after the applicable obligation, date and amount are independently established: corrective actions now (late 1099s, DE 542), ordinary 2026 return-signing and payment actions by their supported deadline, and the year ahead. Keep unresolved 2027 estimates and any unproved date or amount in a clearly labeled hold list; a planning illustration must not become a taxpayer payment instruction.

Do not fragment the package into more files.

## When to refuse or refer

| Code | Situation | Action |
| --- | --- | --- |
| R-FINAL-1 | An upstream skill did not run | Name it; produce unaffected work as an exception draft and block dependent results |
| R-FINAL-2 | An upstream self-check failed | Name the check and failed dependency; do not mark the affected figures or package final-ready |
| R-FINAL-3 | A carry-forward check fails | Name both figures and the difference |
| R-FINAL-4 | An upstream refusal was not surfaced | Surface it and force a decision in the brief |
| R-FINAL-5 | Intake is incomplete | List the missing items |
| Out of scope | Part-year residence, another state's income, foreign income, partnership or corporation | Refer (`ca-residency-leaving-california`, `us-multi-state-residency-and-allocation`) |

## Case scope and future-year calendar hold

Both unchanged worked cases use stipulated figures to test the assembly mechanics; they do not prove deduction eligibility, a final 2026 form map or an actual liability. The 2027 estimates in Case 2, including its printed January 2028 dates and early-filing choice, remain a **non-usable planning illustration**, not taxpayer payment instructions. The ordinary 30/40/0/30 shares have statutory support, but this Guide has not completed the applicable 2027/2028 holiday-adjusted calendar or year-specific early-filing conditions. Check this point with one of our partner accountants before using any of those dates or skipping an installment. An estimate computation and required annual payment must first come from the owning method. Do not infer the final 2027 form or current law from the 2026 form alone.

## Worked cases

### Case 1: the carry-forward check catches a missing Schedule CA entry

Federal AGI is $142,000. The federal return took $18,000 of bonus depreciation; California allows $2,400 of depreciation on the same asset, so Schedule CA column C should carry an addition of $15,600. The client's $4,300 federal HSA deduction is not allowed in California: it goes on Schedule CA Section C line 13, column B, which takes it back out of the adjustments and so raises California AGI by $4,300. The draft Form 540 shows line 17 of $142,000. Expected California AGI is $142,000 plus $15,600 plus $4,300 = $161,900, so the check fails by $19,900 (R-FINAL-3).

```oa-check
name: CA assembly check, California AGI carry-forward
inputs:
  federal_agi: 142000
  federal_depreciation: 18000
  ca_depreciation: 2400
  hsa_deduction: 4300
  draft_line_17: 142000
steps:
  - depreciation_addition: federal_depreciation - ca_depreciation
  - expected_line_17: federal_agi + depreciation_addition + hsa_deduction
  - difference: expected_line_17 - draft_line_17
expected:
  depreciation_addition: 15600
  expected_line_17: 161900
  difference: 19900
```

### Case 2: the action list dates for 2027 estimates (decision on the fourth installment)

California 2026 tax is $10,000 and the 2027 required annual payment is set at $10,000 by `ca-estimated-tax-540es`. The action list shows $3,000 by April 15, 2027, $4,000 by June 15, 2027, nothing in September and $3,000 by January 15, 2028. If the client will file the 2027 return and pay in full by January 31, 2028, the fourth installment can be skipped, so the action list carries the choice: pay $3,000 in January, or file and pay the balance by January 31.

```oa-check
name: CA assembly action list, 2027 installments from a 10,000 required payment
inputs:
  required: 10000
steps:
  - april: required * 0.3
  - june: required * 0.4
  - september: required * 0
  - january: required * 0.3
  - total: april + june + september + january
expected:
  april: 3000
  june: 4000
  september: 0
  january: 3000
  total: 10000
```

### Self-checks for the brief

- All applicable upstream skills ran; inapplicable routes have a documented basis. Failed or missing checks block affected results and final-ready status even when unaffected work is delivered.
- Federal and California carry-forward checks pass.
- Federal and California coordination checks pass.
- 1099-NEC and DE 542 reconciliation done.
- Taxpayer action list complete, with dates, amounts and payment methods.
- Planning notes cover the 2027 changes the upstream skills flagged.
- Every refusal catalogue was tested against the facts, and every flag is in the brief.

## Filing and payment

| Item | Date | Source |
| --- | --- | --- |
| Ordinary calendar-year federal and California 2026 returns, within the stated domestic scope and without special relief | April 15, 2027; determine any exceptional deadline separately | `us-federal-return-assembly`; [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| California automatic extension to file (not to pay) | October 15, 2027 | [FTB extension to file](https://www.ftb.ca.gov/file/when-to-file/extension-to-file.html) |
| 2027 California estimates | The unchanged Case 2 pattern is a held planning illustration, not an approved 2027/2028 calendar or authority to skip payment. Establish the applicable year, required annual payment, holiday-adjusted deadlines and early-filing conditions first. | `ca-estimated-tax-540es`; [2026 Form 540-ES instructions](https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.pdf) |
| Ordinary Form 1099-NEC for 2026 reportable payments, without special relief | February 1, 2027 (January 31 is Sunday) | `us-1099-nec-issuance` |

## Mistakes to avoid

- **11 December 2026:** January 31, 2027 falls on Sunday: do not copy it as the ordinary 2026 Form 1099-NEC deadline. Do not turn a failed upstream check into a completed return, copy a 2025 line map into 2026, assume a future estimate calendar from an older form, or hide a bad carry within a $1 tolerance. Keep summary amounts as traceable formulas.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| 2025 Form 540. Read for lines 13 to 17, 31, 32, 62, 91, 92 and 113. | https://www.ftb.ca.gov/forms/2025/2025-540.pdf | 2026-11-13 |
| 2025 California 540 Personal Income Tax Booklet. Read for the due date and line instructions. | https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf | 2026-11-13 |
| 2026 Instructions for Form 540-ES. Read for the installment shares and the January 31 early-filing rule. | https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.pdf | 2026-11-13 |
| FTB extension to file. Read for the automatic six-month extension. | https://www.ftb.ca.gov/file/when-to-file/extension-to-file.html | 2026-11-13 |

Not yet confirmed: the final 2026 Form 540 and Schedule CA mapping, the 2027/2028 estimate calendar and early-filing conditions, and any underlying special status, deduction, penalty or deadline held by an upstream method. These are explicit non-usable holds, not missing bank facts or an assertion that the forms are unpublished. Check this point with one of our partner accountants. The earlier Source rows and read dates remain historical; the following completed primary contexts were reused with their original dates. No new successful read of the holiday statutes is claimed.


| Reused official source | Exact scope | Read on |
| --- | --- | --- |
| https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleF-chap61-subchapA-partV-sec6071.htm | Ordinary nonemployee-compensation January 31 deadline; admitted NEC24 | 2026-11-27 |
| https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleF-chap77-sec7503.htm | Federal weekend/holiday rule; ordinary 2026 NEC date, not California 2028 holiday classification | 2026-11-27 |
| https://uscode.house.gov/us/usc/t26/s6072/ | Ordinary calendar-year federal filing date; special relief excluded | 2026-11-26 |
| https://uscode.house.gov/us/usc/t26/s164/ | Deductible half of ordinary SE tax excludes Additional Medicare Tax | 2026-11-22 |
| https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=18566. | Ordinary calendar-year California return date; admitted CA54032 | 2026-11-27 |
| https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19001. | Payment without regard to filing extension; admitted CA54032 | 2026-11-27 |
| https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html | 2025 AGI transfer signs, personal and employer HSA mapping only; no final 2026 field award | 2026-11-27 |
| https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19136.1 | Ordinary 30/40/0/30 shares; not a completed 2027/2028 calendar | 2026-11-27 |
| https://www.ftb.ca.gov/forms/draft-tax-forms.html | Authority warning against draft reliance; selected draft-list metadata only, not a final 2026 form map or full form read | 2026-12-11 |
