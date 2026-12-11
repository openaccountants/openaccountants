---
name: ca-new-employment-credit
description: >
  Use this skill for the California New Employment Credit (NEC, form FTB 3554,
  R&TC 17053.73 and 23626) now that it is ending. The credit is not available
  for taxable years beginning on or after January 1, 2026. It covers who can
  still act before the FTB systems close (tentative credit reservations and the
  DGA map until January 19, 2027; annual certifications until February 15,
  2027), the qualified-wage band (more than 150% and up to 350% of the
  California minimum wage, or above 100% for the SEAL industries), the 35%
  tentative credit and the applicable percentage, the 5-year carryover and how
  it is used against tax after the credit ends, the 36-month recapture rule, and
  the $5,000,000 business credit limit and its unresolved later-year extension. Tax year 2026.
  Trigger on "New Employment Credit", "NEC", "FTB 3554", "tentative credit
  reservation", "TCR", "DGA", "designated geographic area", "annual
  certification of employment", "NEC carryover", or "credit code 234".
version: 1.1
jurisdiction: US-CA
tax_year: 2026
last_updated: 2026-12-11
category: state-tax
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
reviewed_by: "Raz Gasparyan"
reviewed_on: 2026-12-04
tier: 1
domain: income-tax
type: situation-rules
---

# California New Employment Credit (FTB 3554): wind-down, carryover and recapture

> **Source and review history.** Built from the FTB New Employment Credit
> pages (main, SEAL, reservation and annual certification), the 2025 form FTB
> 3554, FTB Tax News December 2026, the FTB "What's New with Tax Forms" page,
> the 2025 Schedule P (540) and Schedule P (100) instructions, the 2025 Form 100
> booklet and the
> California minimum wage FAQ, recorded as read on 2026-12-04. The earlier
> recorded review was by Raz Gasparyan on 2026-12-04; that history is not a new
> attestation of this update. All outputs must be reviewed by a qualified tax professional
> before anything is filed. Under
> [Circular 230 §10.37](https://www.ecfr.gov/current/title-31/subtitle-A/part-10/subpart-B/section-10.37),
> written advice must consider the taxpayer's actual facts.

**11 December 2026 applicability and holds.** Current FTB guidance supports the bounded employer/employee, wage, reservation, certification and carryover screens below. The source-specific limitations at the end override every dependent calculation and deadline, including the original examples. An administrative form is not a resolution of conflicting law/guidance. The original 4 December source/approval attribution above and contributor credit below are retained as history, without renewing or changing any human approval. No actual credit, reservation, certification, refund or filing is awarded here.

## Scope

The New Employment Credit (NEC) is a nonrefundable California income and
franchise tax credit for employers that hired qualified full-time employees
and paid them qualified wages. It ends: FTB says the NEC "is not available for
taxable years beginning on and after January 1, 2026." What is still live on
the date of this skill is narrower than the credit itself, and this skill is
built around it:

- **Fiscal-year employers** whose taxable year began in 2025 and runs into
  2026. Qualified wages paid in that taxable year still count. A hire in that
  year can be reserved only within 30 days of completing the EDD new-hire
  report and only while the reservation system is open, until January 19,
  2027; the system date does not extend the 30 days. On December 4, 2026 a
  reservation is still possible only where the EDD report was completed on or
  after November 4, 2026 (arithmetic from the 30-day rule).
- **Annual certifications.** FTB says that for new employees hired in taxable
  years beginning before January 1, 2026, the employer should continue to
  submit an annual certification. The online system is available until
  February 15, 2027, so a certification that falls due after that date (for
  example March 15, 2027 for a calendar-year employer) cannot be submitted
  there.
- **Carryovers.** A credit generated in 2025 or an earlier year can be carried
  over for 5 taxable years after the year it was generated, so carryovers keep
  being used on returns after the credit has ended.
- **Recapture.** FTB's page states the 36-month recapture rule with no end
  date, and a 2025 hire terminated in 2026 or 2027 is still inside 36 months.
  Whether recapture reaches a termination in a taxable year beginning on or
  after January 1, 2026 is not confirmed (see Sources), so refer that case.
- **Pass-through owners** who receive an NEC on a Schedule K-1.

A calendar-year employer cannot generate any NEC for 2026. For a 2025 hire, establish the actual EDD-report completion and reservation dates: an elapsed 30-day reservation window is not reopened by January 19, 2027. Do not assume timely EDD reporting, or decide the effect of a late EDD report, from the hire year alone; the EDD procedural rule remains held below.

Out of scope, refer: claiming or assigning the credit within a combined
reporting group (form FTB 3544); the refundable-credit election (form FTB
3870) and the $5,000,000 business credit limit beyond the one row in the Rates
table; related-taxpayer and relocated-business rules beyond their summary;
S corporation entity-level rules; and amended returns (the credit can only be
claimed on a timely filed original return). California payroll and EDD rules
are in ca-payroll.

## Ask the client first

- Is the employer a calendar-year or a fiscal-year taxpayer? If fiscal, on
  what date did the taxable year that includes January 1, 2026 begin?
- What is the business's NAICS code? Is it one of the excluded businesses
  (temporary help, retail trade, theater, food services, casinos, drinking
  places), and if so, were its gross receipts, less returns and allowances
  reportable to California, under $2,000,000 in the previous taxable year
  (tested each year, and for a pass-through entity at the entity level and for
  each partner or shareholder)? Is it a sexually oriented business, which is
  excluded whatever its size?
- Is it a SEAL business: semiconductor manufacturing or research and
  development (NAICS 3344) that has applied, or intends to apply, for federal
  CHIPS Act funding; electric airplane manufacturing (NAICS 3364) that has
  received a sales and use tax exclusion as an eVTOL manufacturer; lithium
  production as defined under the California Lithium Extraction Tax Law (NAICS
  212390 or 325180); or lithium battery manufacturing (NAICS 335910) as at
  least 50% of its primary business?
- For each employee claimed: hire date, work location (and whether it was in
  the DGA on the hire date), starting hourly wage, average weekly hours, the
  qualification category (for "unemployed": not receiving wages, not
  self-employed, not a full-time student, and any college or similar program
  completed at least 12 months before the hire), the date the EDD new-hire
  report was completed, and the date and confirmation of the tentative credit
  reservation.
- Which annual certifications have been filed, and when?
- Full-time equivalents for the base year (the taxable year before the first
  qualified hire) and for each credit year, from payroll hours and weeks.
- Credit generated, claimed and carried over in each year from the filed
  forms FTB 3554 and Schedule P, and any credit received on a Schedule K-1.
- Was each return that claims the credit an original return filed on time,
  including extensions?
- Has any qualified employee left within 36 months of starting, and why
  (voluntary, misconduct, disability, seasonal, reduction in operations,
  replaced)?

## The method, step by step

1. **Fix the taxable year.** The credit is generated only in a taxable year
   beginning before January 1, 2026. For a calendar-year employer, 2025 is the
   last credit year. For a fiscal-year employer, the last credit year is the
   one that began in 2025, even though it ends in 2026.
2. **Check what can still be filed.** A tentative credit reservation (TCR) is
   required for every employee claimed (form FTB 3554, question A: "If no,
   stop"). Request it online. The ordinary rule is within 30 days of
   completing the EDD new-hire report. For SEAL employees hired in the
   employer's 2023 taxable year, the published deadline is the last day of the
   month following the end of that 2023 taxable year; for SEAL hires in the
   2024 taxable year or later, the 30-day EDD-completion rule applies. The
   reservation system closes on January 19, 2027; that closing date does not
   reopen an elapsed employee-specific deadline.
   File any annual certification of employment that falls due while the
   certification system is open, until February 15, 2027.
3. **Test each employee using the applicable employer profile.** Under the
   ordinary NEC profile, the employee was hired on or after the work location
   became part of the DGA, performs at least 50% of services in the DGA, is
   full-time (an average of at least 35 hours a week, or salaried full-time),
   has a starting wage exceeding 150% of the California minimum wage, and met
   one qualification category at hire. Use the separate published SEAL
   employee profile for an independently qualifying SEAL employer: hired on or
   after the first day of its 2023 taxable year, wages subject to California
   withholding, full-time work and a qualification category at hire. Do not
   transplant the ordinary DGA or 150% starting-wage test into that SEAL
   profile. Its qualified-wage floor is a separate calculation, not an
   invented 100% starting-wage eligibility test.
4. **Compute qualified wages.** For each hour under the ordinary profile, use
   the part of the wage exceeding 150% of the minimum wage and not exceeding
   350% of it. For the SEAL profile, the qualified portion exceeds 100% and
   does not exceed 350%; this does not supply a starting-wage test. The
   qualified-wage period is up to
   60 months from the hire date, but only in a taxable year that began before
   January 1, 2026. For a salaried employee, FTB calls it a reasonable method
   to divide the annual salary by the hours on which it is based, normally
   2,000.
5. **Tentative credit.** 35% of qualified wages (form FTB 3554, line 20).
6. **Applicable percentage.** Net increase in annual full-time equivalents
   over the base year, divided by the number of qualified full-time employees,
   capped at 1.0000 (lines 17 to 19). If the net increase is zero or less, no
   credit is generated that year. The base year is the taxable year
   immediately before the first qualified employee was hired. If the employer
   begins doing business in California during the taxable year, the number
   of full-time employees for the base year is zero. This does not resolve
   the denominator conflict below. Hourly employees count as hours worked (up
   to 2,000) divided by 2,000; salaried employees as weeks worked divided by
   52. FTB's three examples use the same denominator as the form, but the
   prose on FTB's NEC page says all full-time California employees, qualified
   and not. This unresolved conflict and the headcount-versus-equivalent question make the actual applicable percentage and all dependent credit amounts NON-USABLE. Retain the form mechanics for a labelled conditional comparison only; do not elect whichever denominator gives more credit.
7. **Credit generated** is the tentative credit times the applicable
   percentage (line 21). Add pass-through credit and prior-year carryover
   (lines 22 and 23).
8. **Use the credit.** The NEC is credit code 234. On Schedule P (540) for
   individuals and Schedule P (100) for corporations the original Guide identifies Section
   A2. The individual Schedule P (540) claim is currently NON-USABLE because its exact source is stopped; do not transfer the corporation rule to an individual. The completed 2025 Schedule P (100) instructions place NEC in A2, reducing regular tax but not below the tentative minimum tax; a
   corporation's credits also cannot reduce its tax below the minimum
   franchise tax.
   What is not used carries over for 5 taxable years after the year the credit
   was generated (line 26). The completed 2025 corporation instructions describe a $5,000,000 limit for years beginning in 2024–2026, group-level application, an annual irrevocable FTB 3870 election attached to an original timely return, and extension for disallowed carryovers. The asserted SB 122 extension through years beginning before 2030, its interaction with carryover extensions and the actual refundable election remain NON-USABLE until their operative current authority is completed. Do not roll the 2025 instructions into later years.
9. **Recapture.** If a qualified employee is terminated within the first 36
   months, recapture the credit for that taxable year and all prior taxable
   years attributed to that employee's qualified wages, unless an exception
   applies (form FTB 3554, Part III; Form 100, Schedule J, line 5). Whether
   this applies to a termination in a taxable year beginning on or after
   January 1, 2026 is not confirmed.

## Rates, bands and thresholds

| Rule | Value | Source |
| --- | --- | --- |
| End of the credit | Not available for taxable years beginning on and after January 1, 2026 | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| Credit rate | Tentative credit is 35% of qualified wages | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| Qualified wage band (ordinary NEC) | Wages that exceed 150% of the California minimum wage and do not exceed 350% of it, including overtime and commissions | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| SEAL wage band | Wages that exceed the California minimum wage and do not exceed 350% of it; employee hired on or after the first day of the 2023 taxable year and paid wages subject to California withholding; credit for employees hired in taxable years beginning on or after January 1, 2023 and before January 1, 2026 | [FTB NEC SEAL page](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/nec-seal-credit.html) |
| California minimum wage | $16.50 an hour from January 1, 2025; $16.90 an hour from January 1, 2026 | [DIR minimum wage FAQ](https://www.dir.ca.gov/dlse/faq_minimumwage.htm) |
| Full-time employee | Paid hourly for an average of at least 35 hours a week, or salaried and paid for full-time work | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| Annual full-time equivalents | Hourly: hours worked (not more than 2,000) divided by 2,000; salaried: weeks worked divided by 52 | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) and [form FTB 3554 (2025)](https://www.ftb.ca.gov/forms/2025/2025-3554.pdf) |
| Applicable percentage | Net increase in full-time equivalents (line 17) divided by total qualified full-time employees (line 18), not to exceed 1.0000; zero or less means no credit. FTB's three examples use the same denominator, but the prose on FTB's NEC page says all full-time California employees, qualified and not; actual percentage and dependent credit held; form mechanics are only conditional (see Non-usable source and method holds) | [form FTB 3554 (2025)](https://www.ftb.ca.gov/forms/2025/2025-3554.pdf), lines 17 to 19 |
| Qualified wage period | 60 months beginning with the first day the employee works for the employer | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| Qualification categories | Unemployed 6 months or more; veteran separated within the previous 12 months; federal EIC in the previous taxable year; ex-offender convicted of a felony; current CalWORKS or county general assistance recipient | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| Small business exception for excluded industries | Gross receipts, less returns and allowances reportable to this state, of less than $2,000,000 during the previous taxable year; determined separately for each taxable year; for pass-through entities, at the entity level and for any partner or shareholder; sexually oriented businesses excluded regardless of size | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| DGA re-designation | Census tracts re-designated effective January 1, 2025; employees hired before keep the full 60 months | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| Tentative credit reservation | Ordinary rule: within 30 days of completing the EDD new-hire report. SEAL hires in the 2023 taxable year: last day of the month following the end of that taxable year; SEAL hires in the 2024 taxable year or later: the 30-day rule. System open until January 19, 2027 for qualifying pre-2026 taxable-year hires; no reopening of elapsed deadlines | [FTB NEC reservation](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/reservation.asp), [FTB NEC SEAL](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/nec-seal-credit.html) and [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| DGA map tool | Available until January 19, 2027 | [FTB Tax News, December 2026](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/index.html) |
| EDD new-hire report | Historical 20-calendar-day assertion is non-usable; the original EDD target failed technically on 11 December and was not retried. Establish actual completed reporting and its legal consequences before using a reservation result | [EDD New Employee Registry](https://edd.ca.gov/new_hire_reporting) |
| Annual certification of employment | Due on or before the 15th day of the 3rd month of the current taxable year (March 15 for a calendar year); system open until February 15, 2027 | [FTB NEC annual certification](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/annual-certification.asp) and [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| Carryover | Unused credit carries over for 5 taxable years after the year it was generated | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| Claim condition | Only on a timely filed (including extensions) original return | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| Recapture window | Qualified employee terminated within the first 36 months after beginning employment | [FTB New Employment Credit](https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html) |
| Schedule P | Completed 2025 corporate instructions: code 234, Section A2, TMT and applicable minimum-franchise-tax floors. Individual Schedule P treatment and actual 2026 field transfers remain non-usable | [2025 Schedule P (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html), [2025 Schedule P (100) instructions](https://www.ftb.ca.gov/forms/2025/2025-100-p-instructions.html) and [2025 Form 100 booklet](https://www.ftb.ca.gov/forms/2025/2025-100-booklet.html) |
| Business credit limit | Completed 2025 corporate guidance describes $5,000,000 for 2024–2026 and its stated election/carryover conditions. SB 122 extension through before 2030, later-year carryover interaction and actual election outcomes are non-usable source holds | [FTB What's New with Tax Forms](https://www.ftb.ca.gov/forms/whats-new.html) |

## Boundary and exception table

| Situation | What happens |
| --- | --- |
| Calendar-year employer, wages paid in 2026 to a 2024 hire | No credit: the 2026 taxable year began on or after January 1, 2026, even though the 60 months have not run out |
| Fiscal-year employer, year beginning July 1, 2025, hire on March 2, 2026 | The hire is in a taxable year beginning before January 1, 2026, but the reservation had to be made within 30 days of the EDD new-hire report (report due by March 22, 2026). If that was missed, January 19, 2027 does not reopen it and the employee cannot be claimed |
| Fiscal-year employer, year beginning December 1, 2025, hire on November 20, 2026, EDD report completed November 25, 2026 | Reserve within 30 days, by December 25, 2026, which is before the system closes on January 19, 2027; qualified wages paid through November 30, 2026 count |
| Starting wage at or below 150% of the minimum wage | Fails the ordinary NEC starting-wage test. For a qualifying SEAL employer, apply its separate employee requirements; neither this ordinary test nor an invented 100% starting test decides SEAL eligibility |
| Hourly wage above 350% of the minimum wage | Qualified wages stop at the 350% cap |
| Employee quits voluntarily within 36 months | No recapture |
| Employee terminated for misconduct; becomes disabled and unable to perform the services (unless the disability is removed before the close of the period and the employer fails to offer reemployment); seasonal employment rehired seasonally; a substantial reduction in operations, including reductions due to seasonal employment; or replaced by other qualified employees with a net increase in both employees and hours | No recapture |
| Other termination within 36 months | Recapture the credit for that year and all prior years attributed to that employee |
| Employee moves to a related taxpayer | No new hire date; the 60 months run from the first employer's hire date. Employees of employers related under IRC 267, 318 or 707, or of unincorporated businesses under common control, count as employed by a single taxpayer, and the credit is split pro rata by qualified wages |
| Business relocates into the DGA (qualified full-time employees in the DGA increase within 12 months and full-time employees in California outside the DGA decrease) | Credit for relocated employees only if each employee at the old location got a written offer at comparable pay; does not apply to a small business |

## Worked cases

**Retained conditional mechanics, not actual credits.** The original two complete cases, financial inputs, outputs and check blocks remain unchanged as historical form-based illustrations. The unresolved applicable-percentage denominator/headcount, underlying statutory scope, actual EDD compliance, current-year form mapping, individual limits and any relevant later-year credit-limit interaction prevent an actual dependent claim. Case 2's expressly stipulated excess-tax figures are inputs, not verified future tax liabilities. No old arithmetic execution or independent prior execution receipt is claimed by this backfill.

The facts below are fabricated to show the mechanics. Both cases use the 2025
California minimum wage of $16.50, so 150% is $24.75 and 350% is $57.75 an
hour.

### Case 1: a calendar-year 2025 credit, full against partial applicable percentage (2025)

A calendar-year corporation in the DGA, not in an excluded industry, hired
three employees on January 2, 2025, its first qualified hires (so 2024 is the
base year), each full-time and unemployed for more
than 6 months, and reported each to EDD and reserved each with FTB within 30
days. Employee A starts at $30.00 an hour, employee B at $65.00 an hour, and
employee C at $24.00 an hour. A and B each work 2,000 hours in 2025. C's
starting wage does not exceed $24.75, so C is not a qualified employee and is
left out of qualified wages (C still counts in the full-time equivalents).

Qualified wages are $30.00 - $24.75 = $5.25 an hour for A, and for B the band
stops at $57.75, so $57.75 - $24.75 = $33.00 an hour, not $40.25. Over 2,000
hours that is $10,500 and $66,000, $76,500 in total, and the tentative credit
is 35%, $26,775.

The figure that decides is the net increase in full-time equivalents. Worked
one way, the base year (2024) had 40.0 full-time equivalents and 2025 has
43.0, a net increase of 3.0 against 2 qualified employees: 150%, capped at
100%, so the credit generated is $26,775. Worked the other way, attrition
leaves 2025 at 41.5, a net increase of 1.5: 75%, so the credit generated is
$20,081.25, entered as $20,081 on form FTB 3554, line 21.

```oa-check
name: CA NEC 2025, Case 1 tentative credit and applicable percentage both ways
inputs:
  min_wage: 16.50
  wage_a: 30.00
  wage_b: 65.00
  hours: 2000
  credit_rate: 35
  base_fte: 40.0
  fte_full: 43.0
  fte_partial: 41.5
  qualified_employees: 2
steps:
  - floor_rate: min_wage * 1.5
  - cap_rate: min_wage * 3.5
  - qualified_a: (min(wage_a, cap_rate) - floor_rate) * hours
  - qualified_b: (min(wage_b, cap_rate) - floor_rate) * hours
  - tentative_credit: pct(qualified_a + qualified_b, credit_rate)
  - pct_full: min((fte_full - base_fte) / qualified_employees, 1)
  - credit_full: round(tentative_credit * pct_full)
  - pct_partial: min((fte_partial - base_fte) / qualified_employees, 1)
  - credit_partial: round(tentative_credit * pct_partial)
expected:
  floor_rate: 24.75
  cap_rate: 57.75
  qualified_a: 10500.00
  qualified_b: 66000.00
  tentative_credit: 26775.00
  pct_full: 1.00
  credit_full: 26775.00
  pct_partial: 0.75
  credit_partial: 20081.00
```

### Case 2: the carryover after the credit ends (2025 to 2030)

Take the partial result of Case 1: $20,081 generated in 2025. The
corporation's regular tax above its tentative minimum tax on Schedule P (100)
(the excess tax that Section A2 credits can offset, and above its minimum
franchise tax) is $6,000 in 2025, $5,000 in 2026, $3,000 in
2027, $2,000 in 2028, $1,500 in 2029 and $1,000 in 2030. Its business credits
are far below $5,000,000, so the limit does not apply.

In 2025 the corporation claims $6,000 and carries over $14,081. Nothing is
generated for 2026 (the taxable year began on January 1, 2026), so the only
NEC amount carried into 2026 in this stipulated illustration is $14,081. The original 4 December statement that 2026 forms were not published is historical, not a current publication-absence claim. Actual 2026 and later field mapping remains unverified. The completed 2025 Form 100 booklet routes expired-credit carryovers through FTB 3540 unless Schedule P (100) is required; that historical route does not itself establish the actual later-year filing destination. The
5 carryover years are 2026 to 2030, and the corporation uses $5,000, $3,000,
$2,000, $1,500 and $1,000 in them. The figure that decides is the $1,581
still unused after 2030, which expires: 2030 is the fifth taxable year after
2025. Unless the corporation has more excess tax in those years, part of the
credit is lost, and a client who expects to use it all needs to see this
before relying on it.

```oa-check
name: CA NEC 2025 to 2030, Case 2 carryover used after the credit ends
inputs:
  generated_2025: 20081
  excess_2025: 6000
  generated_2026: 0
  excess_2026: 5000
  excess_2027: 3000
  excess_2028: 2000
  excess_2029: 1500
  excess_2030: 1000
steps:
  - used_2025: min(generated_2025, excess_2025)
  - carry_into_2026: generated_2025 - used_2025
  - used_2026: min(carry_into_2026 + generated_2026, excess_2026)
  - carry_into_2027: carry_into_2026 + generated_2026 - used_2026
  - used_2027: min(carry_into_2027, excess_2027)
  - carry_into_2028: carry_into_2027 - used_2027
  - used_2028: min(carry_into_2028, excess_2028)
  - carry_into_2029: carry_into_2028 - used_2028
  - used_2029: min(carry_into_2029, excess_2029)
  - carry_into_2030: carry_into_2029 - used_2029
  - used_2030: min(carry_into_2030, excess_2030)
  - expires_after_2030: carry_into_2030 - used_2030
expected:
  used_2025: 6000.00
  carry_into_2026: 14081.00
  used_2026: 5000.00
  carry_into_2027: 9081.00
  used_2027: 3000.00
  carry_into_2028: 6081.00
  used_2028: 2000.00
  carry_into_2029: 4081.00
  used_2029: 1500.00
  carry_into_2030: 2581.00
  used_2030: 1000.00
  expires_after_2030: 1581.00
```

## When to refuse or refer

Refer to a qualified California tax professional when:

- the client asks to claim the credit on an amended return or on an original
  return filed after its extended due date (FTB says the credit can only be
  claimed on a timely filed original return);
- an employee was not reserved within 30 days of the EDD new-hire report, or
  the reservation was not made before January 19, 2027;
- a qualified employee left within 36 months and the reason is disputed or
  does not clearly fall under an exception;
- a qualified employee hired in a credit year leaves within 36 months during
  a taxable year beginning on or after January 1, 2026;
- the employer is in a combined reporting group and wants to assign the
  credit, is related to another employer, or relocated into the DGA;
- the business credits for a year approach $5,000,000, or the client asks
  about the form FTB 3870 refundable election;
- the employer's NAICS code is close to an excluded or a SEAL industry;
- the employee's wage changed during a year in which the minimum wage also
  changed, or a local or industry minimum wage applies;
- the employer is an S corporation claiming the credit at entity level.

Do not create a reservation or annual certification for the client; the
employer or its paid preparer submits them online.

## Non-usable source and method holds

- **Statutes and instructions.** R&TC 17053.73/23626 and the 2025 FTB 3554 instructions were already unproved in the 4 December Guide. No exact original request/cause or instruction URL was recovered, so that uncertainty is preserved, not reclassified as a 403, a successful read or permission to retry. Unknown statutory conditions remain held; official FTB guidance is used only for the stated bounded administrative screens.
- **Percentage.** Main NEC and SEAL prose uses all California full-time equivalents; the form and examples use qualified employees. The employee-count measurement and controlling denominator remain unresolved. Do not award the actual percentage or resulting credit.
- **Wind-down.** The main FTB page gives post-2025 termination/certification text but does not settle recapture after the credit's end, the consequences of not certifying a non-credit year, or submission after the system closes. Preserve these as legal/procedural holds, not an automatic waiver or liability.
- **Stopped exact sources.** FTB 2025 Schedule P (540) instructions and forms/whats-new have recorded actual 403s. They and their aliases/containing-body/format/consumer routes remain stopped. No attempt was made here. Individual credit ordering and current SB 122 extension/election mechanics dependent on them remain non-usable.
- **EDD and dates.** The cited original EDD new_hire_reporting URL returned a tool Internal Error, no HTTP status or body, on 11 December; no retry or alternative. Its 20-day assertion and dependent derived deadlines (including the historical March 22 reference) are not usable. FTB's separate 30-day reservation rule is read, but actual EDD completion/compliance and late-report consequences must be established. The December 4 November 4 cutoff is a historical calculation, not today's intake cutoff.
- **Other held outcomes.** Actual 2026/later form editions and fields, related/combined-group/assignment and relocation classifications, S-corporation entity limits, wage changes/local or industry minimum-wage selection, recapture amounts, refundable elections, expired-credit return routing and taxpayer facts remain held where their complete rules or evidence are missing. A summary, slip, bank payment or example does not settle them. Check this point with one of our partner accountants.

**Mistakes to avoid (11 December 2026):** do not resolve a conflicting denominator by choosing the form, treat the system closing date as a reopened reservation window, infer a live filing map from a 2025 form, or promote an unknown failure into a publisher denial. Retain each affected result as non-usable.

## Sources

The original table below preserves the 4 December reader's stated source history; it is not evidence that every body or condition was independently recovered. The current bounded reads and actual failures are separately recorded below and in the sole claims file. No download/capture was made in this backfill. The cases use fabricated facts, not filing positions.

| Official source | Provisions used | Read on |
| --- | --- | --- |
| https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html | Read for the end of the credit, the reservation and certification system dates, employer and employee tests, DGA re-designation, qualified wages, excluded businesses and the small business test, the computation and FTB's three examples, carryover, the timely original return rule, recapture and its exceptions, related taxpayers, relocated businesses (page last updated 12/01/2026) | 2026-12-04 |
| https://www.ftb.ca.gov/file/business/credits/new-employment-credit/nec-seal-credit.html | Read for the SEAL industries, the SEAL wage band starting at the minimum wage, the 2023 start, and SEAL reservation timing (page last updated 09/24/2025) | 2026-12-04 |
| https://www.ftb.ca.gov/file/business/credits/new-employment-credit/reservation.asp | Read for the reservation requirement within 30 days of EDD new-hire reporting | 2026-12-04 |
| https://www.ftb.ca.gov/file/business/credits/new-employment-credit/annual-certification.asp | Read for the annual certification due date, the 15th day of the 3rd month of the current taxable year | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2025/2025-3554.pdf | Read for questions A to C, Part I full-time equivalent lines, Part II lines 17 to 26 (applicable percentage cap, carryover, line 25c refundable amount) and Part III recapture | 2026-12-04 |
| https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/index.html | Read for the December 2026 edition's NEC article: expiry, reservations for hires in taxable years beginning before 2026, reservation system and DGA map until January 19, 2027, certification system until February 15, 2027. This index page rotates monthly; re-cite to the December 2026 archive page once FTB publishes it | 2026-12-04 |
| https://www.ftb.ca.gov/forms/whats-new.html | Read for the $5,000,000 business credit limit, the FTB 3870 refundable election, the carryover extension for disallowed credit, and the SB 122 extension to taxable years beginning before January 1, 2030 | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html | Read for credit code 234, Section A2, and the rule that a Section A credit is carried over when there is no excess tax over the tentative minimum tax | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2025/2025-100-p-instructions.html | Read for credit code 234 in Section A2 and that corporations may use Section A2 credits to reduce regular tax but not below TMT | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2025/2025-100-booklet.html | Read for credit code 234, NEC recapture on Schedule J, line 5, the minimum franchise tax floor for credits, and form FTB 3540 for carryovers of expired credits | 2026-12-04 |
| https://www.dir.ca.gov/dlse/faq_minimumwage.htm | Read for the California minimum wage of $16.50 from January 1, 2025 and $16.90 from January 1, 2026 | 2026-12-04 |
| https://edd.ca.gov/new_hire_reporting | Read for the 20-calendar-day new-hire report that starts the 30-day reservation window | 2026-12-04 |

Not yet confirmed: the text of R&TC 17053.73 and 23626 (the California
Legislature site was not reachable; the rules above rest on FTB's pages and
form); the 2025 instructions for form FTB 3554, which FTB has not posted at
the expected address, so line 25c, "taxpayer generating the credit" and the
recapture computation are given as pointers only; the denominator of the
applicable percentage, which the FTB page describes as all full-time
California employees while its three examples and form lines 18 and 19 use
total qualified full-time employees (the original 4 December Guide followed
the form; that approach is historical and superseded by the non-usable
denominator hold above); whether
form FTB 3554, line 18 is a headcount (the field has no decimal, and FTB's
Example 1 counts a July 1 hire as one of "2 qualified full-time employees");
whether recapture still applies to terminations in taxable years beginning on
or after January 1, 2026; what follows if an annual certification is not
filed for a taxable year that cannot generate credit (FTB's page says only
that the employer "should continue to submit" one for employees hired in
taxable years beginning before January 1, 2026); which form carries an NEC
carryover on 2026 and later returns (a 2026 form FTB 3554, line 23, or form
FTB 3540 and Schedule P as for other expired credits); that the carryover
extension for credit disallowed by the $5,000,000 limit continues through
2029 (the What's New SB 122 entry names only the limit and the refundable
election, and the 2025 Schedule P and Form 100 instructions still print the
pre-SB 122 end date of taxable years beginning before January 1, 2027); which minimum wage applies when the
wage or the minimum wage changes during the year, and whether a local or
industry minimum wage is used; the reason for the January 19 and February 15,
2027 closing dates; and S corporation limits on the credit.

### Actual 11 December 2026 source scope

| Official source | Actually completed scope | Read on |
|---|---|---|
| https://www.ftb.ca.gov/file/business/credits/new-employment-credit/index.html | End/windows, ordinary employer/employee/wages, unresolved prose/example denominator conflict, carryover, recapture/certification and related/relocation scope; unknown statutory/special outcomes held | 2026-12-11 |
| https://www.ftb.ca.gov/forms/2025/2025-3554.pdf | Complete one-page 2025 form, questions and lines1–27; line19 conflicts with page prose, no instruction body inferred | 2026-12-11 |
| https://www.ftb.ca.gov/file/business/credits/new-employment-credit/nec-seal-credit.html | Complete stated SEAL population, 2023-versus-later reservation dates, wages, unresolved denominator, recapture/certification context | 2026-12-11 |
| https://www.ftb.ca.gov/file/business/credits/new-employment-credit/reservation.asp ; https://www.ftb.ca.gov/file/business/credits/new-employment-credit/annual-certification.asp | Reservation and annual-certification prerequisites/relative dates only; no service interaction or actual completion | 2026-12-11 |
| https://www.dir.ca.gov/dlse/faq_minimumwage.htm | Table headers and 2025/2026 statewide wage rows; local/industry selection for NEC remains held | 2026-12-11 |
| https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/index.html | December2026 NEC article/window dates only; no unrelated article or October denied document adopted | 2026-12-11 |
| https://www.ftb.ca.gov/forms/2025/2025-100-p-instructions.html ; https://www.ftb.ca.gov/forms/2025/2025-100-booklet.html | Bounded 2025 corporate credit ordering/floors, 2024–2026 limit/election/carryover text, expired-credit routing and NEC recapture destination; no whole booklet or later-year certification | 2026-12-11 |

> Contributed by Raz Gasparyan.
