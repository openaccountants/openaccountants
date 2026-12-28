---
name: za-foreign-employment-exemption
description: >
  South African section 10(1)(o)(ii) foreign employment income exemption for tax residents who render services outside the Republic as employees, for the 2027 year of assessment (1 March 2026 to 28 February 2027) and earlier years from 2021. Covers the day tests that gate the exemption (more than 183 full days and a continuous period of more than 60 full days in any 12-month period), the work-day apportionment, the R1.25 million cap per year of assessment, choosing the 12-month window, counting full days, IRP5 foreign service coding, the ITR12 claim and the section 6quat credit on the taxed balance. Use for questions about working abroad, seconded employees, expatriates still resident in South Africa, touring professionals, the 183 and 60 day tests or the R1.25 million cap.
version: 1.1
jurisdiction: ZA
tax_year: 2026
tax_year_notes: "2026-27, the 2027 year of assessment (1 March 2026 to 28 February 2027); the cap and tests are the same for every year of assessment commencing on or after 1 March 2020"
last_updated: 2026-12-08
depends_on:
  - workflow-base
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
type: computation
---

# South Africa: foreign employment income exemption, s 10(1)(o)(ii)

> **The most misunderstood point.** The exemption is not "the first R1,250,000 of foreign remuneration is exempt" in every case. The exemption covers the remuneration **for services rendered outside the Republic** during the qualifying period, and the result is then capped at R1,250,000 for the year of assessment. Remuneration for days worked in South Africa never qualifies, even inside a qualifying period. Where the payroll codes the whole assignment remuneration as foreign service income, the work-day split is what decides the exempt amount, and on most facts it binds before the cap does.

## Scope

A South African **tax resident** who renders services outside the Republic as an **employee** (holder of an office or employment), for or on behalf of any employer, South African or foreign. The exemption does not apply to non-residents, to independent contractors (their income is not remuneration), or to services rendered for an employer in the public sector or by a holder of a public office appointed under an Act of Parliament.

Not covered: s 10(1)(o)(i), the separate exemption for officers and crew of ships (SARS Interpretation Note 34); tax residency itself (see `za-tax-residency`); the full s 6quat foreign tax credit computation; double tax agreement relief, which is a separate and sometimes better route; ceasing residency (see `leaving-south-africa-tax-emigration`).

## Ask the client first

1. Is the person a South African tax resident for the whole year of assessment, and did residency end during it? (A non-resident does not need this exemption; a part-year resident needs the split year first.)
2. Employee or independent contractor, tested on the relationship, not the contract label?
3. The date-by-date travel record: every exit and entry, with passport stamps or boarding passes, across the assignment.
4. Which days services were actually rendered, inside and outside the Republic, including weekends worked?
5. What the IRP5 shows under the foreign service codes (3651, 3652 and the other foreign service codes), and whether the employer already reduced it by a time ratio.
6. Was foreign tax paid on the remuneration, and does a double tax agreement with the work country apply?

## The method, step by step

### Rates, bands and thresholds

| Item | Figure | Applies | Source |
| --- | --- | --- | --- |
| Days outside the Republic, aggregate | More than 183 full days in any 12-month period | Every year of assessment commencing on or after 1 March 2020 | https://www.sars.gov.za/individuals/tax-during-all-life-stages-and-events/foreign-employment-income-exemption/ |
| Continuous period outside the Republic | More than 60 full days, within the same 12-month period | same | same |
| Annual cap on the exemption | R1.25 million per year of assessment | Years of assessment commencing on or after 1 March 2020, including YoA 2027 (2026/27) | same |
| A "full day" | 24 hours, from 00h00 to 24h00 | All years | https://www.sars.gov.za/lapd-intr-in-2012-16-exemption-foreign-employment-income/ |

### Step 1: settle residency and the employment relationship

Confirm the person is resident (ordinarily resident or under the physical presence test, and not treaty-resident elsewhere) and an employee. If either fails, stop: the exemption is not the route.

### Step 2: pass the gate (the day tests)

In **any 12 consecutive months** (not necessarily the year of assessment), the person must be outside the Republic for **more than 183 full days in aggregate** and for a **continuous period of more than 60 full days** within that 12-month period, rendering services for an employer. The gate decides only whether the exemption is available. It never sizes it.

Counting full days:
- A full day is 24 hours from 00h00 to 24h00. The departure day and the return day are not full days outside the Republic.
- An overnight flight: where the South African exit stamp and the foreign entry stamp fall on different dates, the arrival day abroad can be a full day; a same-day regional hop loses only that day.
- A day spent travelling between two foreign countries is a full day outside the Republic; transiting a third country does not break the absence.
- Days in transit through the Republic: SARS Interpretation Note 16 treats a person in transit through the Republic between two places outside it, who does not formally enter through a port of entry, as outside the Republic for those days.
- Build the count date by date from passport stamps, boarding passes and the assignment schedule. A count from memory does not survive verification.

### Step 3: choose the 12-month window

The period is any 12 consecutive months. An assignment that straddles 28 February often gives a thin margin on one window and a comfortable one on another. Test more than one window, and record which was used and why. A margin of two days is one disputed stamp from failing.

### Step 4: size the exempt amount

Only remuneration for services rendered **outside** the Republic during the qualifying period is exempt. Remuneration for days worked in South Africa, even during the qualifying period, does not qualify.

Where the IRP5 carries the assignment remuneration as foreign service income without a split, apportion it by work days:

exempt before cap = (work days outside the Republic / total work days in the period) x foreign service remuneration

Work days are days on which services were **actually rendered**, not a Monday to Friday proxy. Touring professionals, shift workers and staff on duty for a whole deployment often work weekends; a weekday proxy can understate the foreign work days by a third or more.

### Step 5: apply the cap

Limit the result to **R1,250,000** for the year of assessment. The cap applies after the work-day split, not before. For the cap to bind, the work-day ratio must exceed R1,250,000 divided by the foreign service remuneration; work that number out before assuming the cap is the operative limit.

### Step 6: tax the balance and claim the credit

The non-exempt balance stays in gross income and is taxed at the normal rates for the year (`za-income-tax-tables`). Where the work country also taxed it, claim the s 6quat foreign tax credit on assessment through the ITR12, within its limits. An employer may apply under para 10 of the Fourth Schedule for a directive to take the expected s 6quat credit into account in monthly PAYE.

### Step 7: check the certificate before the return

**Correction from the 2027 codes guide:** code 3652 explicitly EXCLUDES foreign-service remuneration for residents who may qualify under s 10(1)(o)(ii); for that remuneration the guide directs **3651**. Do not send the exempt portion to 3652 merely because it is exempt. Reconcile the gross remuneration, work-day facts, actual employer coding/PAYE and the ITR12 calculation before requesting a correction. An apparent second apportionment does not by itself prove the certificate is wrong or justify bypassing the return computation. The exact current form calculation and taxpayer case remain held. [2027 codes guide, revision 14, pages 6–7, actually read 8 December 2026](https://www.sars.gov.za/wp-content/uploads/Ops/Guides/PAYE-AE-06-G06-Guide-for-Codes-Applicable-to-Employees-Tax-Certificates-2027-External-Guide.pdf#page=7).

## Boundary and exception table

| Situation | Treatment |
| --- | --- |
| Passes the day tests, but most work days were in South Africa | Exemption is available but small: only the foreign-service share qualifies |
| Remuneration above R1,250,000 and a high foreign work-day share | Exemption capped at R1,250,000; the excess is taxed in South Africa, with s 6quat relief for foreign tax |
| Independent contractor | Not covered: the income is not remuneration |
| Public sector employer, or holder of a public office appointed under an Act | Not covered |
| Non-resident for the whole year | Not needed: a non-resident is taxed in South Africa only on South African source income |
| Resident who ceased residency during the year | Settle the cessation date first; the exemption is tested only for the resident part |
| Officer or crew of a ship | Different exemption, s 10(1)(o)(i), not this one |
| A double tax agreement gives the work country sole taxing rights | May beat s 10(1)(o)(ii): compare before claiming |
| Remuneration paid after the qualifying period for services in it | Still qualifies if it relates to services rendered outside the Republic during the qualifying period (Interpretation Note 16) |

## Worked cases

### Case 1: the ratio binds, not the cap

An employee on a foreign assignment has assignment remuneration of R1,200,000 coded as foreign service income. The gate is met. Services were rendered on 120 work days outside the Republic out of 200 total work days in the period.

- Ratio 120 / 200 = 0.60.
- Exempt before cap 0.60 x R1,200,000 = R720,000.
- R720,000 is below R1,250,000, so the cap does not bite: exemption **R720,000**, and R480,000 stays taxable. The remuneration was close to the cap, but the exemption is nowhere near R1,250,000. On this base the cap would bind only with a ratio above 104%, which is impossible.

```oa-check
name: Ratio binds, remuneration R1,200,000, 120 of 200 work days abroad
inputs:
  remuneration: 1200000
  days_abroad: 120
  total_days: 200
  cap: 1250000
steps:
  - ratio: days_abroad / total_days
  - before_cap: ratio * remuneration
  - exempt: min(before_cap, cap)
  - taxable_balance: remuneration - exempt
expected:
  ratio: 0.60
  exempt: 720000.00
  taxable_balance: 480000.00
```

### Case 2: the cap binds

A resident engineer on a long offshore contract earns R2,000,000 of foreign service remuneration in YoA 2027. The gate is met, and 225 of 250 work days were outside the Republic.

- Ratio 225 / 250 = 0.90; exempt before cap 0.90 x R2,000,000 = R1,800,000.
- Cap R1,250,000 applies: exemption **R1,250,000**.
- Taxable balance R750,000, taxed at the 2027 rates with s 6quat relief for any foreign tax on it.

```oa-check
name: Cap binds, remuneration R2,000,000, 225 of 250 work days abroad
inputs:
  remuneration: 2000000
  days_abroad: 225
  total_days: 250
  cap: 1250000
steps:
  - ratio: days_abroad / total_days
  - before_cap: ratio * remuneration
  - exempt: min(before_cap, cap)
  - taxable_balance: remuneration - exempt
expected:
  before_cap: 1800000.00
  exempt: 1250000.00
  taxable_balance: 750000.00
```

## When to refuse or refer

- The person is an independent contractor: refer to the general rules on foreign income and s 6quat.
- Residency is in doubt, or ended during the year: settle it first with `za-tax-residency` or `leaving-south-africa-tax-emigration`.
- The day count rests on memory, not records: do not claim until the date-by-date schedule exists.
- A double tax agreement may give sole taxing rights elsewhere: refer for a treaty review before relying on s 10(1)(o)(ii).
- The IRP5 coding looks pre-apportioned: ask the employer for a corrected certificate before filing.

## Filing and payment

- The employee claims on the ITR12 for the year of assessment (filing season dates: `za-income-tax`). The exempt amount flows from the foreign service codes on the IRP5; for resident remuneration potentially qualifying under s 10(1)(o)(ii), apply the 2027 guide’s direction to 3651, not 3652; establish the correct subtype for any other income and reconcile the full certificate before filing.
- The s 6quat credit is claimed on the ITR12 with proof of the foreign tax paid.
- Keep the travel record, the work-day schedule and the window chosen, for five years.

## Completion checklist

- [ ] Residency and employee status confirmed.
- [ ] More than 183 full days and more than 60 continuous full days in one 12-month window, with the window recorded.
- [ ] A second window tested where the margin is thin.
- [ ] Work days inside plus outside equal total work days.
- [ ] Exempt amount = foreign-service share, then capped at R1,250,000.
- [ ] IRP5 foreign service coding checked for double apportionment.
- [ ] s 6quat credit computed on the taxed balance where foreign tax was paid.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| SARS 2027 certificate codes guide revision 14: actual income codes 3602/3652 exclusion and direction to 3651, pages 6–7; no full BRS/schema validation | https://www.sars.gov.za/wp-content/uploads/Ops/Guides/PAYE-AE-06-G06-Guide-for-Codes-Applicable-to-Employees-Tax-Certificates-2027-External-Guide.pdf | 2026-12-08 |
| SARS, Foreign Employment Income Exemption page: read for the 183 and 60 full day tests, the R1.25 million cap from years of assessment commencing on or after 1 March 2020, the public sector and contractor exclusions, s 6quat and the Fourth Schedule para 10 directive | https://www.sars.gov.za/individuals/tax-during-all-life-stages-and-events/foreign-employment-income-exemption/ | 2026-11-14 |
| SARS Interpretation Note 16 (Issue 4), 28 June 2021, Exemption from income tax: foreign employment income: read for paras 4.1 to 4.3 (qualifying remuneration, full day definition, 183 and 60 day periods, transit days) and the R1.25 million cap | https://www.sars.gov.za/lapd-intr-in-2012-16-exemption-foreign-employment-income/ | 2026-11-14 |
| SARS, PAYE-AE-06-G06 Guide for Codes Applicable to Employees Tax Certificates 2026: Historical 2026 guide read; previous interpretation of 3652 as including s 10(1)(o)(ii) was incorrect and is superseded by the 2027 correction above | https://www.sars.gov.za/wp-content/uploads/Ops/Guides/PAYE-AE-06-G06-Guide-for-Codes-Applicable-to-Employees-Tax-Certificates-2026-External-Guide.pdf | 2026-11-14 |

Not yet confirmed: the ITR12 field numbers the earlier version of this file named (4041 for the s 10(1)(o)(ii) claim, 4033 for the ships exemption, 4259 for foreign income not on a South African IRP5, and 4587 as an information code). They were not found on a SARS page opened today (the IRP5 codes guide lists 4587 only as a code applicable from the 2021 year of assessment); read the current ITR12 comprehensive guide before naming a field.

## Disclaimer

> **General reference only.** This file is general tax reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status or local procedures. Do not rely on it to file, pay, amend or take a tax position without review by a qualified professional in South Africa.

> Contributed by Brandon Iverach.
