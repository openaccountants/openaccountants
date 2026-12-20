---
name: nz-kiwisaver-esct
description: "New Zealand employer KiwiSaver and ESCT for paydays in 2026–27. Check enrolment, employee and employer contribution bases, temporary reductions, suspension, leave, opt-outs, refunds and the verified ESCT calculation steps. Refer historical defaults, uncertain boundaries and fractional-cent ESCT before payroll."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/nz-kiwisaver-esct"
  jurisdiction: "NZ"
  tax_year: "2026"
  last_updated: "2026-12-19"
---

# New Zealand KiwiSaver for employers and ESCT (2026-27)

Figures are for tax year 2026, meaning payroll paid from 1 April 2026 to 31 March 2027 (the New Zealand 2026-27 tax year, which Inland Revenue calls the 2027 income year). All amounts are New Zealand dollars. Written by Ryan Duguid on his fork (ryanduguid/openaccountants, rules checked 12 and 13 November 2026) and imported on 14 November 2026. It has not been reviewed by an accountant.

## Scope and who this is for

This skill covers what a New Zealand employer does for KiwiSaver from 1 April 2026: enrolment, employee deductions, compulsory employer contributions, suspensions, opt-outs and refunds, and the ESCT deducted from each employer contribution.

- Use `nz-employer-payroll` for PAYE, `nz-payroll-notices-filing-penalties` for filing and penalties, and `nz-employee-share-schemes` for share schemes.
- **Does not cover:** complying funds other than as named below, scheme provider rules, cross-border employment and an agreed PAYE alternative to ESCT.

## Ask the client first

- Gross pay and each payment's character. Determine PAYE income and KiwiSaver gross salary or wages separately; allowances, reimbursements and special payments need their own treatment.
- KiwiSaver membership and eligibility, valid deduction-rate instruction, employer contribution agreement (including whether it promises a gross or net-of-ESCT amount) and any valid opt-out, savings-suspension or temporary-rate-reduction notice.
- For ESCT, employment start date, whether the employee worked for this employer throughout the preceding tax year and the relevant salary/wages plus gross employer superannuation contributions.
- Annual PAYE and ESCT, connected employers and the established payment schedule. Check electronic filing and remittance frequency separately.
- Has the employee asked for a temporary rate reduction, or given a savings suspension or opt-out notice, and when?

## The method, step by step

1. **Establish membership and eligibility** for automatic enrolment, with the exceptions.
2. **Confirm the employee rate.** Use an effective instruction or the ordinary default only after excluding historical cases.
3. **Identify the contribution base** (gross salary or wages, which is not the same as PAYE income).
4. **Work out the compulsory employer contribution**, then its ESCT at the employee's ESCT rate.
5. **Handle suspensions, leave, ACC, opt-outs and refunds** as set out below.
6. **Report contributions and ESCT.** Pay KiwiSaver with total employer deductions. Pay complying-fund contributions to the fund itself. Check the separate filing Guide for deadlines.

### Rates, bands and thresholds

Key figures for payroll paid from 1 April 2026 to 31 March 2027. The detail and conditions are in the sections below.

| Item | Figure | Condition | Source |
| --- | --- | --- | --- |
| Ordinary employee default | 3.5% | From 1 April 2026, previously 3%. Refer legacy cases. | https://www.ird.govt.nz/kiwisaver-changes |
| Minimum employer contribution | 3.5% | Eligible contributing members, subject to temporary reduction and scheme tests | https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/contributions-and-deductions/employer-contributions-to-kiwisaver-and-complying-funds |
| Default rate from 1 April 2028 | 4% | Employee and employer | https://www.ird.govt.nz/kiwisaver-changes |
| Temporary reduction | 3% | Use the approved dates. Refer any dispute over the minimum period. | https://www.ird.govt.nz/kiwisaver/kiwisaver-individuals/making-changes-to-my-kiwisaver/changing-my-kiwisaver-contribution-rate/temporary-rate-reduction |
| ESCT rate, threshold amount $0 to $18,720 | 10.5% | Threshold amount is salary or wages plus gross employer contributions | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| ESCT rate, $18,721 to $64,200 | 17.5% | same | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| ESCT rate, $64,201 to $93,720 | 30% | same | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| ESCT rate, $93,721 to $216,000 | 33% | same | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| ESCT rate, $216,001 upwards | 39% | same | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |


### KiwiSaver from 1 April 2026

The ordinary employee default and matching employer minimum rose from 3% to **3.5% on 1 April 2026**. Apply the rate to the whole payment even when work spans the change. Existing higher employee rates continue. No ordinary default increase occurs on 1 April 2027. The next IRD stage is 4% from 1 April 2028. Check the applicable pay date and any valid exception. [IRD KiwiSaver changes](https://www.ird.govt.nz/kiwisaver-changes)

### Establish membership and automatic-enrolment eligibility

Check whether the person lives or normally lives in New Zealand and is a citizen or entitled to stay indefinitely. A temporary, visitor, student or work permit alone is insufficient. Refer State services overseas and any employer exemption. Membership, automatic enrolment and employer contributions each have separate conditions. [KS4 pp 4–8](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326)

Ordinarily auto-enrol eligible new employees aged **18 or over and under 65** unless they are already members or an exception applies. Under-18s join through providers. A person aged 65 or over can opt in. Obtain the KS2 and any valid stop instruction for existing members. [KS4 pp 4 and 8](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326) and [IRD auto-enrolment](https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/starting-employees-in-kiwisaver/auto-enrol-employees-into-kiwisaver)

Count calendar days of temporary employment, including successive engagements arranged before the earlier one ends. The ordinary exclusion covers up to 28 continuous days. If extended beyond this, enrol on day 29 and start contributions from the next pay. Check the separate exceptions for casual agricultural workers and irregular, intermittent workers receiving holiday pay with wages. Refer the agricultural three-month boundary, private domestic service, election work, secondment, no-PAYE arrangements and changes on the same payroll before enrolling. [KS4 pp 4–5 and 8](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326)

For ordinary automatic enrolment, give the information pack within seven days of starting. If temporary employment extends beyond 28 continuous days and automatic enrolment applies, give the pack on day 29 and start member and employer contributions from the next pay. Provide the disclosure statement for any employer-chosen scheme. Retain the KS2. Send IR346K before the first payday or with the employment information covering that pay. For new hires already in KiwiSaver, send IR346K and deduct from first pay unless a valid savings suspension or other applicable stop instruction applies. Start deductions from first pay for ordinary automatic enrolment and first pay after notice for opt-ins. [IRD enrolment](https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/starting-employees-in-kiwisaver/auto-enrol-employees-into-kiwisaver) and [IRD deductions](https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/contributions-and-deductions/kiwisaver-deductions-from-employee-pay) and [KS4 pp 5–7](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326)

### Employee rates, changes and temporary reductions

Use a valid KS2, written instruction or IRD notification. Employee choices are 3.5%, 4%, 6%, 8% or 10%. Apply an accepted change from the next pay. IRD describes a three-month interval unless the employer agrees otherwise. Refer any disputed day count. Follow a missed-start notice without automatically backdating employee deductions. Check employer arrears separately. [IRD employee rates](https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/contributions-and-deductions/kiwisaver-deductions-from-employee-pay) and [KS4 pp 10 and 12](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326)

Do not apply the ordinary 3.5% default to an unresolved historical record. Obtain the employer-specific history, any previous 4% default, earlier election or transitional arrangement and the effective date of each later instruction. Refer eligibility for legacy treatment before deducting anything on that basis.

Use **3%** only for an effective temporary reduction. Check the approval, affected job and dates. IRD describes a period of three to twelve months and permits back-to-back approvals. A person on a savings suspension cannot apply. A notice for one employer does not automatically apply to another. [IRD temporary reduction](https://www.ird.govt.nz/kiwisaver/kiwisaver-individuals/making-changes-to-my-kiwisaver/changing-my-kiwisaver-contribution-rate/temporary-rate-reduction)

KS4 allows an early increase with employer agreement. Keep that agreement and any later reapplication. Follow IRD’s expiry notice. Where exact elapsed days or an instruction conflict could affect a payment, pause for review. [KS4 p 16](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326)

### Identify the contribution base

Classify each payment before applying a rate. Confirm the full circumstances and fund deed. [KS4, gross salary and wages](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326)

| Payment already correctly classified | KiwiSaver gross salary or wages | Complying-fund gross base salary or wages | Source |
|---|---|---|---|
| Ordinary salary, wages and overtime | Included | Included, subject to the fund's applicable definition | https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/contributions-and-deductions/gross-pay-for-kiwisaver-and-complying-funds |
| Bonus and commission | Included | Excluded | https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/contributions-and-deductions/gross-pay-for-kiwisaver-and-complying-funds |
| Redundancy payment | Excluded | Excluded | https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/contributions-and-deductions/gross-pay-for-kiwisaver-and-complying-funds |
| Board/lodging, use of a house or an allowance instead | Excluded | Excluded | https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/contributions-and-deductions/gross-pay-for-kiwisaver-and-complying-funds |
| Overseas accommodation/living-cost allowance or reimbursement within the stated exclusion | Excluded | Excluded | https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/contributions-and-deductions/gross-pay-for-kiwisaver-and-complying-funds |
| Qualifying voluntary bonding payment or employee-share-scheme shares within the stated exclusion | Excluded | Excluded | https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/contributions-and-deductions/gross-pay-for-kiwisaver-and-complying-funds |

Check the complying fund's trust deed for other excluded amounts. KiwiSaver also excludes the specified Fire and Emergency New Zealand volunteer honoraria. Keep evidence supporting an exclusion. These exclusions do not determine PAYE, FBT, ESS, employment-law or cross-border treatment. For a person contributing to both KiwiSaver and a complying fund, establish each employee deduction rate and its own base; do not silently reuse one base for both. [IRD gross pay](https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/contributions-and-deductions/gross-pay-for-kiwisaver-and-complying-funds)

### Compulsory employer contributions

For the ordinary age test, check each payday for a contributing KiwiSaver or complying-fund member aged at least 16 and under 65 with deductions from pay, outside the defined-benefit exclusion. The ordinary minimum is 3.5% of qualifying gross pay. Apply the change to eligible 16- and 17-year-olds from 1 April 2026. [IRD employer contributions](https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/contributions-and-deductions/employer-contributions-to-kiwisaver-and-complying-funds) and [IRD effective dates](https://www.ird.govt.nz/kiwisaver-changes)

The employer may match an approved temporary reduction at 3% or retain the higher rate. Respect any contract requiring more. Turning 65 alone is insufficient to stop ongoing employer contributions. Wait for IRD’s letter confirming the withdrawal date. If it is missing, have the employee check with the provider. Continue any agreed or voluntary payments and account for applicable ESCT. [KS4 p 12](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326) [Employer options and notices](https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/contributions-and-deductions/employer-contributions-to-kiwisaver-and-complying-funds)

The ordinary minimum is shared across KiwiSaver and a complying fund. Confirm the allocation, bases and any required top-up. Refer legacy contributions, other-scheme offsets and hybrid arrangements rather than automatically reducing the minimum. [Contributions to both funds](https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/contributions-and-deductions/employer-contributions-to-kiwisaver-and-complying-funds)

Pay employer contributions on top of ordinary wages unless a valid remuneration package includes them. Ensure minimum pay excluding the employer contribution. Deduct ESCT on employer amounts unless an agreed salary or wages treatment applies. Report employer contributions and ESCT in the return. Pay KiwiSaver contributions with total employer deductions for that period. Send complying-fund contributions directly to the employee’s complying fund. If contributions are split, pay each part to its own destination. [Agreed employment packages](https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/contributions-and-deductions/employer-contributions-to-kiwisaver-and-complying-funds) and [KS4 pp 12–13](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326)

Establish whether the promised amount is gross or net. A promised net amount requires grossing up. Refer the exact calculation before payment. [IR335 p 27](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

### Savings suspensions, ACC and leave

Require the valid savings suspension notice and track restart instructions. Required contributions can stop during suspension, but a voluntary employer contribution can continue and is subject to ESCT unless agreed salary or wages treatment applies. Refer eligibility and hardship separately. [KS4 savings suspension](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326)

If the employer continues paying under an ACC partnership programme or employer reimbursement agreement, continue employee KiwiSaver deductions unless a valid suspension applies; employer contributions in that situation are voluntary. When ACC pays weekly compensation directly, the employer can stop its own deductions and contributions. If the employer continues salary or wages during parental leave, continue required employee and employer contributions unless a valid suspension applies. This does not determine deductions from government parental-leave payments or leave entitlements. [IRD employer instructions](https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/contributions-and-deductions/employees-with-special-circumstances)

Contributions normally stop on unpaid leave, but the employer may contribute voluntarily. IRD's current instructions permit including the contribution in employment information with **zero gross earnings**, or paying a lump sum through IRD after the employee returns. ESCT still applies unless the agreed salary/wages treatment applies. For a voluntary $52.50 contribution with an established 30% ESCT rate, the whole-dollar base is $52, tax is $15.60 and the fund receives $36.90. [IRD employer instructions](https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/contributions-and-deductions/employees-with-special-circumstances)

### Opt-outs and separate refund streams

Only an automatically enrolled employee can use the ordinary opt-out process. A timely request is made on **days 14 to 56 inclusive** after starting employment, using KS10. When the employee gives you a valid, timely KS10, send it and IR346K to IRD if not already filed. Stop member deductions and compulsory employer contributions from the next pay. When the employee applies directly to IRD, follow IRD’s stop instruction. [KS4 pp 14, 16](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326) A voluntary joiner or existing member cannot use KS10 merely because they started a new job. A qualifying later withdrawal or KS51 stop instruction is a separate process. [IRD employer instructions](https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/employees-who-want-to-opt-out-of-kiwisaver)

Forward any late request to IRD. After day 56, IRD decides whether to accept a late request. Its stated window is up to 3 months **after IRD received the first contribution**, subject to its specified reasons; it is not a blanket 3-month extension from employment commencement. Continue employee deductions, employer contributions and ESCT until IRD's acceptance/stop instruction applies. Do not approve the late request yourself. [IRD employer instructions](https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/employees-who-want-to-opt-out-of-kiwisaver/employees-who-opt-out-late-from-kiwisaver)

Reconcile each stream before refunding. If employee deductions have not been filed and paid to IRD, the employer may refund them and report the amounts actually deducted/retained. If they have already been sent, IRD refunds the employee; avoid a second employer refund. Reconcile mixed or partly forwarded amounts with IRD before acting. Employer contributions already sent are refunded to the employer subject to amounts owing to IRD. **ESCT is a separate refund request**, using the applicable IR344 amendment/contact route; do not assume an automatic employer-contribution refund also refunds ESCT. Retain the accepted request, filing amendments, employee refund and employer/ESCT reconciliation. [IRD employer instructions](https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/employees-who-want-to-opt-out-of-kiwisaver)

Keep the future 4% ordinary default separate from the historical 4% question and from current voluntary elections. [IRD changes from 1 April 2028](https://www.ird.govt.nz/kiwisaver-changes)


### ESCT rate and calculation

### Set the employee's rate

At 1 April calculate the ESCT rate for each employee. For employment throughout the previous tax year, use that year’s salary or wages plus gross employer contributions. Otherwise estimate both for the current tax year through 31 March. At 1 April 2027 reassess that history and verify the new year’s table. An ordinary pay change does not reset the rate mid-year. [IR335 pp 26–27](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131)

| ESCT threshold amount, whole-dollar cases | ESCT rate | Source |
|---|---:|---|
| $0 to $18,720 | 10.5% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| $18,721 to $64,200 | 17.5% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| $64,201 to $93,720 | 30% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| $93,721 to $216,000 | 33% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |
| $216,001 upwards | 39% | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 |

Use one rate for the contribution. Refer amounts between the listed whole-dollar boundaries, defined-benefit options and former employees. Do not resolve a threshold ambiguity by rounding up.

### Calculate each contribution

Use the [IRD per-contribution instruction](https://www.ird.govt.nz/employing-staff/deductions-from-income/employer-superannuation-contribution-tax/deduct-esct-from-each-employer-contribution) with [IR335 p 26](https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131).

1. Calculate the gross employer contribution using dollars and cents.
2. Drop cents from that contribution to obtain the whole-dollar ESCT base. **Do not round up.**
3. Multiply that whole-dollar base by the employee's ESCT rate.
4. **Stop if the tax contains a fraction of a cent.** The worked examples below do not settle the payroll rounding rule.
5. Subtract that tax from the **original contribution including cents** to obtain the net employer contribution.

IR335 p 27 shows $35.73 on $204.17 at 17.5%. The dedicated instruction and p 26 require whole dollars. Using $204 gives $35.70 tax and leaves $168.47 of the original contribution. This calculation needs no fractional-cent rule. [IRD whole-dollar instruction](https://www.ird.govt.nz/employing-staff/deductions-from-income/employer-superannuation-contribution-tax/deduct-esct-from-each-employer-contribution)


## Worked cases

All twelve original checks use stated facts. **Cases 1 and 6 are arithmetic comparisons only. Do not use the assumed truncation for payroll.** Cases 4 and 5 assume independently established historical status. Case 12 uses actual stipulated remittances.

**Case 1. Held rounding comparison.** On $3,000 at 3.5%, a $105 employer contribution gives $18.375 at 17.5%. Truncation would give $18.37 tax and $86.63 net. Hold the actual payroll result. KS4 employer example rounds its own $91 × 17.5% example to $15.93, so the two approaches cannot be treated as interchangeable.

```oa-check
name: nz-2026-employer-esct-half-cent
tolerance: 0
inputs:
  salary: 3000
  contribution_rate: 3.5
  esct_rate: 17.5
steps:
  gross_contribution: pct(salary, contribution_rate)
  esct_base: floor(gross_contribution)
  esct: floor(pct(esct_base, esct_rate) * 100) / 100
  net_contribution: gross_contribution - esct
expected:
  gross_contribution: 105
  esct: 18.37
  net_contribution: 86.63
```

**Case 2: retaining contribution cents.** A confirmed $204.17 gross employer contribution at 17.5% uses a $204 ESCT base. Tax is **$35.70**, leaving **$168.47**. Dropping the contribution's cents from the amount paid to the fund would also be wrong.

```oa-check
name: nz-2026-employer-esct-whole-dollar-base
tolerance: 0
inputs:
  gross_contribution: 204.17
  esct_rate: 17.5
steps:
  esct_base: floor(gross_contribution)
  esct: floor(pct(esct_base, esct_rate) * 100) / 100
  net_contribution: gross_contribution - esct
expected:
  esct_base: 204
  esct: 35.70
  net_contribution: 168.47
```

**Case 3: different contribution bases.** Assume $1,000 ordinary wages, $50 overtime, $200 bonus, $100 commission, $300 redundancy and $100 accommodation all validly classified as above. At a stated 3.5% employee rate, the KiwiSaver base is $1,350 and the complying-fund base is $1,050. The complying fund has no additional deed exclusions. These are alternative base calculations, not an instruction to enrol in both funds.

```oa-check
name: nz-2026-kiwisaver-distinct-bases
tolerance: 0
inputs:
  ordinary: 1000
  overtime: 50
  bonus: 200
  commission: 100
  redundancy: 300
  accommodation: 100
  rate: 0.035
steps:
  total_pay: ordinary + overtime + bonus + commission + redundancy + accommodation
  kiwisaver_base: total_pay - redundancy - accommodation
  complying_base: kiwisaver_base - bonus - commission
  kiwisaver_deduction: kiwisaver_base * rate
  complying_deduction: complying_base * rate
expected:
  total_pay: 1750
  kiwisaver_base: 1350
  complying_base: 1050
  kiwisaver_deduction: 47.25
  complying_deduction: 36.75
```

**Case 4. Established historical default.** Assume an independent determination of a legacy 4% default for this employer and employee, with no overriding election or reduction. On $1,000 that yields $40. Do not infer this status from a joining date alone.

```oa-check
name: nz-2026-kiwisaver-legacy-default
tolerance: 0
inputs:
  base: 1000
  rate: 0.04
steps:
  employee: base * rate
expected:
  employee: 40
```

**Case 5: valid election overrides the legacy default.** For the same established historical case, assume the employer has received a valid election of 3.5% applying to this calculated payment. On a $1,000 base, deduct $35.

```oa-check
name: nz-2026-kiwisaver-legacy-election
tolerance: 0
inputs:
  base: 1000
  rate: 0.035
steps:
  employee: base * rate
expected:
  employee: 35
```

**Case 6. Held rounding comparison.** With approved 3% employee and unchanged 3.5% employer rates on $1,000, contributions are $30 and $35 respectively. At 17.5%, tax is $6.125 before rounding. The assumed truncation yields $6.12 and $28.88 net. Hold the payroll result.

```oa-check
name: nz-2026-kiwisaver-trr-employer-unchanged
tolerance: 0
inputs:
  base: 1000
  employee_rate: 0.03
  employer_rate: 0.035
  esct_rate: 0.175
steps:
  employee: base * employee_rate
  employer_gross: base * employer_rate
  esct: floor(floor(employer_gross) * esct_rate * 100) / 100
  employer_net: employer_gross - esct
expected:
  employee: 30
  employer_gross: 35
  esct: 6.12
  employer_net: 28.88
```

**Case 7: employer chooses the permitted reduced rate.** Assume the same valid temporary reduction and base, but the employer chooses 3% and no agreement requires more. At 17.5% ESCT, gross employer $30 becomes $24.75 net after $5.25 ESCT.

```oa-check
name: nz-2026-kiwisaver-trr-employer-reduced
tolerance: 0
inputs:
  base: 1000
  employer_rate: 0.03
  esct_rate: 0.175
steps:
  employer_gross: base * employer_rate
  esct: floor(floor(employer_gross) * esct_rate * 100) / 100
  employer_net: employer_gross - esct
expected:
  employer_gross: 30
  esct: 5.25
  employer_net: 24.75
```

**Case 8: shared employer minimum across 2 funds.** Assume both funds qualify, each relevant base is $1,000, the ordinary minimum is 3.5% and a valid allocation contributes 2.5% to one fund and 1% to the other. Gross contributions of $25 and $10 meet the $35 aggregate minimum. This does not establish the employee deduction rates or any legacy offset.

```oa-check
name: nz-2026-kiwisaver-two-fund-minimum
tolerance: 0
inputs:
  base: 1000
  minimum_rate: 0.035
  first_rate: 0.025
  second_rate: 0.01
steps:
  minimum: base * minimum_rate
  first: base * first_rate
  second: base * second_rate
  total: first + second
  shortfall: max(0, minimum - total)
expected:
  minimum: 35
  first: 25
  second: 10
  total: 35
  shortfall: 0
```

**Case 9: voluntary unpaid-leave contribution.** Assume zero actual wages, a voluntary employer contribution of 3.5% of usual weekly pay of $1,500 and an established 30% ESCT rate. The $52.50 contribution uses a $52 ESCT base, producing $15.60 tax and $36.90 net. Usual pay is not reported as actual gross earnings.

```oa-check
name: nz-2026-kiwisaver-unpaid-leave
tolerance: 0
inputs:
  usual_pay: 1500
  contribution_rate: 0.035
  esct_rate: 0.3
steps:
  employer_gross: usual_pay * contribution_rate
  esct_base: floor(employer_gross)
  esct: floor(esct_base * esct_rate * 100) / 100
  employer_net: employer_gross - esct
expected:
  employer_gross: 52.5
  esct_base: 52
  esct: 15.6
  employer_net: 36.9
```

**Case 10: voluntary employer contribution during a suspension.** Assume an approved suspension stops required employee deductions and the employer voluntarily contributes $30. With an established 17.5% ESCT rate and no agreed PAYE treatment, tax is $5.25 and net employer contribution $24.75. Suspension does not make the voluntary contribution tax free.

```oa-check
name: nz-2026-kiwisaver-suspension-voluntary
tolerance: 0
inputs:
  employer_gross: 30
  esct_rate: 0.175
steps:
  esct: floor(floor(employer_gross) * esct_rate * 100) / 100
  employer_net: employer_gross - esct
expected:
  esct: 5.25
  employer_net: 24.75
```

**Case 11: unforwarded employee deductions refunded once.** Assume a valid timely opt-out and 2 employee deductions of $35 each, neither filed nor paid to IRD. An employer refund of $70 clears this employee-deduction balance. It does not give the employee the employer contribution or ESCT.

```oa-check
name: nz-2026-kiwisaver-optout-unforwarded
tolerance: 0
inputs:
  first: 35
  second: 35
  refund: 70
steps:
  held: first + second
  remaining: held - refund
expected:
  held: 70
  remaining: 0
```

**Case 12: reconcile employer contribution and ESCT separately.** Assume an accepted opt-out and 2 previously remitted gross employer contributions of $35, each with $6.12 ESCT and $28.88 net to the fund. The employer-side gross total $70 reconciles to $57.76 fund contributions plus $12.24 ESCT. These are separate refund/amendment streams, subject to IRD processing and debts; they are not an employee refund and no automatic ESCT refund is assumed.

```oa-check
name: nz-2026-kiwisaver-optout-employer-streams
tolerance: 0
inputs:
  count: 2
  per_contribution: 35
  per_esct: 6.12
  per_net: 28.88
steps:
  gross_total: count * per_contribution
  fund_total: count * per_net
  esct_total: count * per_esct
  reconciled: fund_total + esct_total
expected:
  gross_total: 70
  fund_total: 57.76
  esct_total: 12.24
  reconciled: 70
```

## When to refuse or refer

Refer: complying funds and legacy scheme offsets, historical rate evidence, mixed or late refunds, enrolment exceptions beyond those listed, and any agreed alternative to ESCT. An unknown classification, contribution base or notice is an input gap. Do not invent a resident tax code, a pension exemption or a flat PAYE percentage. Ordinary salary rules do not establish the treatment of contractors, non-residents, offshore employers, IR56 workers, benefits or paid parental leave. Refer all fractional-cent tax, legacy defaults, day-count boundaries and disputed notices before applying them.


## Sources

| IRD source and scope | URL | Read on |
|---|---|---|
| IR335, September 2026, pp 26–27. Rate bands, first-year estimates, whole-dollar base and conflicting example | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir300---ir399/ir335/ir335.pdf?modified=20250811232131 | 2026-12-19 |
| Read for KiwiSaver changes, pay dates and staged defaults | https://www.ird.govt.nz/kiwisaver-changes | 2026-12-19 |
| Read for KS4 April 2026, selected enrolment, base, contributions, opt-out and suspension rules and ESCT example | https://www.ird.govt.nz/-/media/project/ir/home/documents/forms-and-guides/ir1---ir99/ks4/ks4.pdf?modified=20260129195326 | 2026-12-19 |
| Read for Automatic enrolment, forms and timing | https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/starting-employees-in-kiwisaver/auto-enrol-employees-into-kiwisaver | 2026-12-19 |
| Read for Employee rates, start and stop instructions | https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/contributions-and-deductions/kiwisaver-deductions-from-employee-pay | 2026-12-19 |
| Read for Temporary reduction approval, revocation and renewal | https://www.ird.govt.nz/kiwisaver/kiwisaver-individuals/making-changes-to-my-kiwisaver/changing-my-kiwisaver-contribution-rate/temporary-rate-reduction | 2026-12-19 |
| Read for Gross pay and complying-fund differences | https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/contributions-and-deductions/gross-pay-for-kiwisaver-and-complying-funds | 2026-12-19 |
| Read for Employer contribution tests, shared minimum and contracts | https://www.ird.govt.nz/kiwisaver/kiwisaver-for-employers/contributions-and-deductions/employer-contributions-to-kiwisaver-and-complying-funds | 2026-12-19 |
| Read for ESCT scope | https://www.ird.govt.nz/esct | 2026-12-19 |
| Read for ACC, parental leave and unpaid leave | https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/contributions-and-deductions/employees-with-special-circumstances | 2026-12-19 |
| Read for Opt-outs, worker and employer refunds | https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/employees-who-want-to-opt-out-of-kiwisaver | 2026-12-19 |
| Read for Late opt-outs and response instructions | https://www.ird.govt.nz/kiwisaver/kiwisaver-employers/employees-who-want-to-opt-out-of-kiwisaver/employees-who-opt-out-late-from-kiwisaver | 2026-12-19 |
| Read for ESCT whole-dollar base | https://www.ird.govt.nz/employing-staff/deductions-from-income/employer-superannuation-contribution-tax/deduct-esct-from-each-employer-contribution | 2026-12-19 |

Not yet confirmed. Do not use this Guide to decide the historical default, the exact 92-day statutory boundary, an ESCT threshold falling between bands, fractional-cent ESCT, or the separate electronic filing and payment thresholds. Refer those points before payroll. Check this point with one of our partner accountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-19. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `nz-kiwisaver-esct` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/nz-kiwisaver-esct. If neither is available, confirm every figure against the official source pages cited above before relying on it.
