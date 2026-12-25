---
name: ny-mctmt
description: "New York Metropolitan Commuter Transportation Mobility Tax (MCTMT, Tax Law Article 23) for 2026, for employers and for the self-employed in the 12-county Metropolitan Commuter Transportation District. Non-exempt employers required to withhold New York State income tax are subject in a quarter only when payroll expense across both zones is more than $312,500, then pay the zone rate on all of that zone's payroll on Form MTA-305 (Zone 1 0.055%, 0.115%, 0.60% or 0.895%; Zone 2 0.055%, 0.115%, 0.34% or 0.635% for quarters from 1 July 2025). Self-employed individuals and partners pay 0.60% (Zone 1) or 0.34% (Zone 2) on net earnings allocated to a zone once that zone's earnings exceed $150,000 for tax year 2026 ($50,000 for 2023–2025), on Form IT-201 or IT-203 with estimates on IT-2105. Trigger on \"MCTMT\", \"MTA payroll tax\", \"MTA-305\", \"metropolitan commuter tax\", \"Zone 1 Zone 2\", \"MCTD\". New York only."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ny-mctmt"
  jurisdiction: "US-NY"
  tax_year: "2026"
  last_updated: "2026-12-22"
---

# New York MCTMT for employers and the self-employed, tax year 2026

**Quick answer.** For an ordinary employer required to withhold New York income tax, first combine covered payroll in both zones. The quarterly test is **more than USD 312,500**. For a self-employed individual, test each zone separately. From tax year 2026 the annual test is **more than USD 150,000 per person per zone**. Once a test is met, apply the relevant rate to the whole applicable zone base. An owner with employees may need both calculations. See the [employer rules](https://www.tax.ny.gov/bus/mctmt/emp.htm) and [individual threshold](https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm).

## Scope and who this is for

The New York Tax Department administers this [Article 23 tax](https://www.tax.ny.gov/legal/2023/pit-corp-changes.htm) for the Metropolitan Transportation Authority. The [Metropolitan Commuter Transportation District](https://www.tax.ny.gov/bus/mctmt/) has two zones.

- **Zone 1** covers New York (Manhattan), Bronx, Kings (Brooklyn), Queens and Richmond (Staten Island).
- **Zone 2** covers Rockland, Nassau, Suffolk, Orange, Putnam, Dutchess and Westchester.

This source-cited draft covers ordinary covered employers, sole proprietors and individual partners. It assumes verified payroll and self-employment inputs. Get professional review before filing or paying.

| Other question | Where to take it |
| --- | --- |
| Withholding, NYS-45, unemployment, disability and paid family leave (PFL) | `ny-payroll` |
| [Article 9-A MTA surcharge of 30% from tax years starting in 2024](https://www.tax.ny.gov/legal/2023/pit-corp-changes.htm) | `ny-corporate-franchise-article-9a` |
| [Separate 0.375% MCTD sales tax](https://www.tax.ny.gov/bus/st/rates.htm) | `ny-sales-tax` |
| Resident return or income tax part of IT-2105 | `ny-it-201-resident-return` or `ny-estimated-tax` |
| Federal net earnings or income tax sourcing for remote work | `us-schedule-c-and-se-computation` or `us-multi-state-residency-and-allocation` |
| Pass-through entity tax (PTET) base or NYC unincorporated business tax | `ny-pte-tax-ptet` or `nyc-ubt`. Do not infer the base of either tax here. |

## Ask the client first

1. Does this involve staff payroll, the owner's own earnings or both? Obtain the quarter and income year.
2. Is the employer required to withhold New York State income tax? Identify any government, education, household or other excluded employer. Check PrompTax participation.
3. For each employee, identify the county of work, outside services, operating base, place of supervision, residence and gross compensation before deductions.
4. For each owner, obtain net earnings by source, business locations, allocation records, Form IT-204-IP percentages and evidence of any partnership estimates paid.
5. On a joint return, separate the spouses’ earnings by zone. Identify START-UP NY income and any group return or exemption certificate.

## The method, step by step

### Rates, bands and thresholds

Use the employer rates below for quarters beginning on or after 1 July 2025, subject to the exclusions and local government rules. The two annual threshold rows cover different income years.

| Item | Amount, 2026 | Source |
| --- | --- | --- |
| Employer threshold, payroll expense across both zones in the calendar quarter must be greater than | USD 312,500 | [Tax Department, MCTMT for employers](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Employer, Zone 1, quarters beginning on or after 1 July 2025: Zone 1 payroll expense over USD 0, not over USD 375,000 | 0.055% | [Tax Department, MCTMT for employers](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Employer, Zone 1: over USD 375,000, not over USD 437,500 | 0.115% | [Tax Department, MCTMT for employers](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Employer, Zone 1: over USD 437,500, not over USD 2,500,000 | 0.60% | [Tax Department, MCTMT for employers](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Employer, Zone 1: over USD 2,500,000 (local government employers pay 0.60% instead) | 0.895% | [Tax Department, MCTMT for employers](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Employer, Zone 2, quarters beginning on or after 1 July 2025: Zone 2 payroll expense over USD 0, not over USD 375,000 | 0.055% | [Tax Department, MCTMT for employers](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Employer, Zone 2: over USD 375,000, not over USD 437,500 | 0.115% | [Tax Department, MCTMT for employers](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Employer, Zone 2: over USD 437,500, not over USD 2,500,000 | 0.34% | [Tax Department, MCTMT for employers](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Employer, Zone 2: over USD 2,500,000 | 0.635% | [Tax Department, MCTMT for employers](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Self-employed threshold, net earnings allocated to one zone, tax year 2026 and after (each zone, each individual) | USD 150,000 | [Tax Department, New York City, Yonkers, and MCTMT](https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm) |
| Self-employed threshold, tax years 2023 through 2025 | USD 50,000 | [Tax Department, New York City, Yonkers, and MCTMT](https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm) |
| Self-employed rate, Zone 1, on all Zone 1 net earnings once over the threshold | .60% (.0060) | [2026 personal tax changes](https://www.tax.ny.gov/guidance/new/2026/income.htm) |
| Self-employed rate, Zone 2, on all Zone 2 net earnings once over the threshold | .34% (.0034) | [2026 personal tax changes](https://www.tax.ny.gov/guidance/new/2026/income.htm) |

### Employers

1. **Check the withholding requirement and exclusions.** Private contracting for the federal government alone does not establish federal agency status. The [Tax Department](https://www.tax.ny.gov/bus/mctmt/emp.htm) requires specific designation by federal law or a federal court decision. Also exclude the United Nations, an interstate agency or public corporation created by agreement or compact with another state or Canada, a federally chartered credit union and a household employer on household wages. For a placement agency, check who employs the worker before applying that exclusion.
2. **Check education and government status.** [MTA-305-I](https://www.tax.ny.gov/forms/current-forms/mta/mta305i.htm) lists public school districts, BOCES, public elementary and secondary schools, approved schools for school-age students with disabilities under Education Law Article 85 or 89 and nonpublic elementary or secondary schools teaching grade one or higher. From the first quarter of 2016, eligible institutions also include public library systems under §272(1) and public and free association libraries under §253(2).
3. **Identify local governments.** The [employer page](https://www.tax.ny.gov/bus/mctmt/emp.htm) includes counties, cities, towns, villages, other political or civil divisions, public improvement and special districts, public authorities, commissions, community colleges and public benefit corporations. Check other public bodies for governmental powers under state law. For an elected sheriff's office, include both county and sheriff. From quarters starting 1 July 2025, local government employers are exempt in Zone 2. In Zone 1 they pay 0.60% above USD 2,500,000 instead of 0.895%. Refer mixed-zone public payroll before applying the threshold.
4. **Identify covered employees.** Include statutory employees. First use the [four tests](https://www.tax.ny.gov/bus/mctmt/def_ce.htm) for the entire district, then apply them with each zone in place of the district to determine zone payroll. Apply them in order and stop at the first positive allocation. If the evidence does not establish a single zone, refer it. Do not divide a covered employee's pay by days.
5. **Measure covered payroll.** Under [MTA-305-I](https://www.tax.ny.gov/forms/current-forms/mta/mta305i.htm), use wages and compensation as defined by IRC §3121 without its §3121(a)(1) annual cap or, for railroad retirement, §3231 without §3231(e)(2)(A)(i). Reconcile Medicare wages as a starting check for ordinary payroll. Verify adjustments against the [payroll definitions](https://www.tax.ny.gov/pdf/publications/mctmt/pub420.pdf). Do not use take-home pay, subtract employee PFL deductions as a second adjustment, or deduct MCTMT from employees.
6. **Test and calculate.** If the combined expense is at most USD 312,500, no tax applies that quarter. Otherwise multiply each zone's full payroll by its single applicable rate and add the two results. Retest each quarter without annualizing. Do not apply a higher rate just to the excess.

| Test in order | Evidence for allocating all services to the area being tested |
| --- | --- |
| Localization | All services are there, or services elsewhere are incidental, such as temporary or isolated work. |
| Base of operations | One operating base in the area. Look for the usual starting and return point for instructions, supplies or repairs. Skip this test if there is no base or more than one. |
| Direction and control | Supervision originates only in that area and some work is done there. Find who actually assigns the work. Headquarters alone is inconclusive. |
| Residence | Only if still unresolved, require both residence and some work there. If either is missing, this test fails. |

Source: [Covered employee, tests 1–4](https://www.tax.ny.gov/bus/mctmt/def_ce.htm) and [MTA-305-I, definitions](https://www.tax.ny.gov/forms/current-forms/mta/mta305i.htm). [Publication 420](https://www.tax.ny.gov/pdf/publications/mctmt/pub420.pdf) warns against using its computations from July 2023 for employers and from 2023 for individuals.

### Self-employed individuals and partners

7. **Identify the individual.** [IT-201-I, lines 54a–54e](https://www.tax.ny.gov/forms/html-instructions/2026/it/it201i-2026.htm) covers sole proprietors, partners and members of LLCs or partners in LLPs treated as partnerships. For a disregarded single-member LLC verify the owner's return and earnings first. Direct or indirect participation in control, management or operations that makes a partner more than a passive investor prevents reliance on the limited partner exclusion under IRC §1402(a)(13) for this purpose. Include that distributive share under Tax Law §800(e), regardless of the partnership agreement's label.
8. **Find net earnings per source.** [IT-201-I](https://www.tax.ny.gov/forms/html-instructions/2026/it/it201i-2026.htm) generally starts with federal Schedule SE, Part 1, line 6. If the supplied worksheet already applied a 92.35% adjustment, do not repeat it. No federal factor is set here. If federal self-employment tax does not apply, for example to a nonresident noncitizen, compute the input as if it did. Include qualifying employment treated as a trade or business under IRC §1402. Check US citizens working for foreign governments, the UN or other international organizations, church employees under an applicable employer exemption certificate, and qualifying ministers, members of religious orders who have not taken a vow of poverty and Christian Science practitioners or readers. Refer the underlying federal determination.
9. **Allocate each source.** For each partnership multiply net partnership income by the Zone 1 and Zone 2 percentages on IT-204-IP lines 29b and 29c respectively. For other ordinary businesses, assign all earnings if business activity is entirely within one zone. For business both inside and outside a zone, complete Form IT-203-A for that zone. Add each individual's allocated amounts by zone. See [resident](https://www.tax.ny.gov/forms/html-instructions/2026/it/it201i-2026.htm) and [nonresident and part-year](https://www.tax.ny.gov/forms/current-forms/it/it203i.htm) instructions.
10. **Apply the threshold separately.** For 2026 and later, each person must exceed USD 150,000 in the particular zone. On a joint return, leave out a spouse's base at or below that threshold in that zone. Add the qualifying amounts if both spouses pass. [New York threshold rule](https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm).
11. **Calculate each zone.** For ordinary qualifying earnings, apply [0.60% in Zone 1 and 0.34% in Zone 2](https://www.tax.ny.gov/guidance/new/2026/income.htm) to the whole zone amount. No tax credit offsets the MCTMT. [IT-2105-I](https://www.tax.ny.gov/pdf/current_forms/it/it2105i.pdf) identifies START-UP NY as the exception to the restriction on other New York exemptions. Confirm the approved activity and use the special instructions below.
12. **Reconcile payments separately.** An individual's annual liability and a partnership's payments on behalf of nonresident individuals are different calculations. Obtain the payment statement and offset estimated MCTMT already paid for the individual when sizing the remaining estimates.

## Boundary and exception table

| Situation | Treatment | Source |
| --- | --- | --- |
| Employer at USD 312,500 across the district | No tax. With one busy quarter and three quiet ones, test each quarter on its own. | [Employer test](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Ordinary covered employer over USD 312,500 across both zones, each positive zone payroll at most USD 375,000 | Apply 0.055% to each zone. See the combined payroll example below. | [Tables 1b and 2b](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Zone 1 payroll exactly USD 2,500,000 | Apply 0.60%. Only above this does the ordinary employer move to 0.895%. Local government stays at 0.60% and is exempt in Zone 2. | [Tables 1b and 2b](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Employer quarters starting 1 July 2023 through 30 June 2025 | Above the combined threshold, each zone applied 0.11% up to USD 375,000 and 0.23% above that through USD 437,500. Above this, Zone 1 used 0.60% and Zone 2 used 0.34%. | [2023 changes](https://www.tax.ny.gov/legal/2023/pit-corp-changes.htm) and [tables 1a and 2a](https://www.tax.ny.gov/bus/mctmt/emp.htm) |
| Self-employed, 2023 through 2025 | Exceed USD 50,000 per person per zone. In 2023 the Zone 1 rate was .47 % (.0047). In 2024 and 2025 it was .60 % (.0060). Zone 2 used .34% (.0034) throughout. | [Earlier rates](https://www.tax.ny.gov/legal/2023/pit-corp-changes.htm) and [threshold change](https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm) |
| Some duties in Albany or New Jersey | Treat those locations as outside the district. Apply all four tests in order as needed. | [District](https://www.tax.ny.gov/bus/mctmt/) and [coverage](https://www.tax.ny.gov/bus/mctmt/def_ce.htm) |
| Yonkers or White Plains | Both are in Westchester, Zone 2. | [County listing](https://www.tax.ny.gov/pit/property/learn/mostrecentmunicipalreassessments.htm) and [zones](https://www.tax.ny.gov/bus/mctmt/) |
| Ordinary self-employment at or below USD 150,000 in each zone for 2026 | Neither zone qualifies, even if the total across zones exceeds USD 150,000. | [Individual test](https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm) |
| Joint resident return, only one spouse over USD 150,000 in Zone 1 | Include only the qualifying base on line 54a. Calculate Zone 1 tax on line 54c. | [IT-201-I](https://www.tax.ny.gov/forms/html-instructions/2026/it/it201i-2026.htm) |
| Nonresident working in Manhattan | Test the person's allocated Zone 1 net earnings. Working there alone does not establish that the threshold was met. | [IT-203-I](https://www.tax.ny.gov/forms/current-forms/it/it203i.htm) |
| Limited partner who runs the business | Check actual involvement under step 7 before excluding any distributive share. | [IT-201-I](https://www.tax.ny.gov/forms/html-instructions/2026/it/it201i-2026.htm) |
| Approved START-UP NY owner or partner with zone earnings | Test all allocated earnings before removing qualifying tax-free area earnings. Use IT-6-SNY lines 1 and 6 for zone totals and transfer lines 5 and 10 as applicable, even if the remaining amount is at or below the threshold. Verify the form and eligibility separately. | [IT-201-I](https://www.tax.ny.gov/forms/html-instructions/2026/it/it201i-2026.htm) and [IT-203-I](https://www.tax.ny.gov/forms/current-forms/it/it203i.htm) |

### Defaults when a fact is missing

Stop on an unknown work county, disputed coverage, missing IT-204-IP percentage, unclear business location or missing year. An office address alone does not settle employee coverage. Obtain the allocation evidence before computing. Never assume a partnership share is wholly in one zone.

### Red flags

Recheck payroll near USD 312,500, USD 375,000, USD 437,500 or USD 2,500,000. The first test determines exposure and the others select a rate on the entire zone payroll. At USD 150,001 in ordinary 2026 Zone 1 net earnings, the individual tax is USD 900.006 before rounding. Check the income year and a partner's outstanding estimates before relying on last year's amount.

## Worked cases

**Case 1, an employer in 2026.** A private employer required to withhold New York income tax has no exclusion or special arrangement. In the first quarter of 2026, covered payroll is USD 450,000 in Zone 1 and USD 200,000 in Zone 2. The USD 650,000 total exceeds USD 312,500. Applying the [Tax Department example](https://www.tax.ny.gov/bus/mctmt/emp.htm), Zone 1 gives USD 2,700 at 0.60% and Zone 2 gives USD 110 at 0.055%. Report USD 2,810 on MTA-305 by 30 April 2026. In a separate 2026 quarter, USD 3,000,000 of Zone 1 payroll alone gives USD 26,850 for the private employer at 0.895% or USD 18,000 for a local government employer at 0.60%.

```oa-check
name: Employer MCTMT, Zone 1 and Zone 2, quarter in 2026
inputs:
  zone1_payroll: 450000
  zone2_payroll: 200000
  zone1_rate: 0.006
  zone2_rate: 0.00055
steps:
  - mctd_total: zone1_payroll + zone2_payroll
  - zone1_tax: zone1_payroll * zone1_rate
  - zone2_tax: zone2_payroll * zone2_rate
  - total: zone1_tax + zone2_tax
expected:
  mctd_total: 650000
  zone1_tax: 2700.00
  zone2_tax: 110.00
  total: 2810.00
```

**Case 2, a consultant in 2026.** A single consultant has USD 240,000 of net self-employment earnings. The verified allocations are USD 180,000 for a Manhattan office in Zone 1 and USD 60,000 for a Nassau County office in Zone 2. Assume no special exemption or partnership payment. For [2026](https://www.tax.ny.gov/guidance/new/2026/income.htm), report only Zone 1. Its tax is 0.60% of USD 180,000, or USD 1,080. Zone 2 is below USD 150,000. Use USD 1,080 in the current-year IT-2105 calculation. Under the [2025 test](https://www.tax.ny.gov/legal/2023/pit-corp-changes.htm), the same Zone 2 earnings also exceeded USD 50,000. The extra 0.34% of USD 60,000 was USD 204, for a combined USD 1,284.

```oa-check
name: Self-employed MCTMT by zone, 2026 threshold against the 2025 threshold
inputs:
  zone1_earnings: 180000
  zone2_earnings: 60000
  threshold_2026: 150000
  threshold_2025: 50000
steps:
  - zone1_over_2026: min(1, ceil(max(zone1_earnings - threshold_2026, 0) / 1000000))
  - zone2_over_2026: min(1, ceil(max(zone2_earnings - threshold_2026, 0) / 1000000))
  - tax_2026: zone1_over_2026 * zone1_earnings * 0.006 + zone2_over_2026 * zone2_earnings * 0.0034
  - zone1_over_2025: min(1, ceil(max(zone1_earnings - threshold_2025, 0) / 1000000))
  - zone2_over_2025: min(1, ceil(max(zone2_earnings - threshold_2025, 0) / 1000000))
  - tax_2025_rules: zone1_over_2025 * zone1_earnings * 0.006 + zone2_over_2025 * zone2_earnings * 0.0034
expected:
  zone1_over_2026: 1
  zone2_over_2026: 0
  tax_2026: 1080.00
  tax_2025_rules: 1284.00
```

### Three boundary examples for 2026

These are illustrative inputs. The cited rules determine the test and rate.

- **Combined payroll.** Assume an ordinary covered employer with USD 300,000 of quarterly Zone 1 payroll and USD 100,000 in Zone 2. The USD 400,000 combined amount exceeds USD 312,500. Each zone stays within the [first band of tables 1b and 2b](https://www.tax.ny.gov/bus/mctmt/emp.htm). At 0.055%, the two amounts of USD 165 and USD 55 give USD 220.
- **Two businesses.** Assume a sole proprietor earns USD 140,000 in each zone. USD 280,000 in total produces no MCTMT because neither individual zone exceeds the [USD 150,000 threshold](https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm).
- **Spouses.** Assume a couple filing jointly has ordinary net earnings in Zone 1 of USD 200,000 and USD 90,000 respectively. Only the first spouse qualifies. Enter USD 200,000 on [IT-201 line 54a](https://www.tax.ny.gov/forms/html-instructions/2026/it/it201i-2026.htm). Multiplying by 0.60% gives USD 1,200 on line 54c.

```oa-check
name: Combined employer test and separate individual tests for 2026
inputs:
  payroll_one: 300000
  payroll_two: 100000
  employer_threshold: 312500
  first_rate: 0.00055
  business_one: 140000
  business_two: 140000
  spouse_one: 200000
  spouse_two: 90000
  individual_threshold: 150000
  zone_one_rate: 0.006
steps:
  - payroll: payroll_one + payroll_two
  - payroll_excess: payroll - employer_threshold
  - payroll_tax_one: payroll_one * first_rate
  - payroll_tax_two: payroll_two * first_rate
  - payroll_tax: payroll_tax_one + payroll_tax_two
  - total_earnings: business_one + business_two
  - highest_zone_margin: max(business_one, business_two) - individual_threshold
  - joint_base: spouse_one * min(1, ceil(max(spouse_one - individual_threshold, 0) / individual_threshold)) + spouse_two * min(1, ceil(max(spouse_two - individual_threshold, 0) / individual_threshold))
  - joint_zone_tax: joint_base * zone_one_rate
expected:
  payroll: 400000
  payroll_excess: 87500
  payroll_tax_one: 165
  payroll_tax_two: 55
  payroll_tax: 220
  total_earnings: 280000
  highest_zone_margin: -10000
  joint_base: 200000
  joint_zone_tax: 1200
```

## When to refuse or refer

| Code | Situation | Action |
| --- | --- | --- |
| R-MCT-ALLOC | Disputed remote or multi-location services | Verify the district and zone tests separately from income tax residency or day counts. |
| R-MCT-OLD | Employer quarters before July 2023 or personal years before 2023 | Verify the period-specific schedule and forms, including whether a single-district computation or MTA-6 was applicable before 2015. Do not project later thresholds backwards. |
| R-MCT-GOV | Federal instrumentality, interstate agency or public authority | Confirm the federal designation, compact or local government status applicable to the body. |
| R-MCT-PEO | Professional employer organization or authorized common pay agent | [MTA-305-I](https://www.tax.ny.gov/forms/current-forms/mta/mta305i.htm) requires separate computations for each client and the organization's own payroll. Confirm filing authority and method. |
| R-MCT-CARRIER | Interstate rail or motor carrier employees | Refer preemption and coverage before using the payroll definitions. |
| R-MCT-AUDIT | Audits, assessments or Tax Appeals Tribunal | Refer to a New York tax professional. |
| R-MCT-CLERGY | Ministers, members of religious orders or church employees | Verify the special federal earnings input before proceeding. |
| R-MCT-TREATY | Nonresident individual claiming treaty relief | Obtain a separate treaty determination. |
| R-MCT-SNY | START-UP NY | Verify approval, qualifying location and current IT-6-SNY or special employer instructions. |
| R-MCT-BASE | Rents, dividends, capital gains or S corporation distributions | Refer the earnings characterization. Do not automatically include or exclude these receipts. Test covered shareholder wages separately as employer payroll. |

## Filing and payment

**Employers.** File [MTA-305](https://www.tax.ny.gov/forms/current-forms/mta/mta305i.htm) separately from the withholding return. The [quarterly schedule](https://www.tax.ny.gov/bus/mctmt/emp.htm) gives 30 April, 31 July, 31 October and 31 January following the March, June, September and December quarters respectively. For 2026, 31 October falls on Saturday and 31 January 2027 on Sunday. The filing rule allows the next business day when the due date is a Saturday, Sunday or legal holiday. Confirm the calendar and arrange payment ahead of a closure. No extensions of time to file or pay are allowed.

- No return is normally required for a quarter outside the tax. If payments were made or a prior overpayment carried in, file to request a refund or, if liability is expected next quarter, a credit. On such a return enter total payroll on line 1c even when below the threshold and zero on line 2c if the combined threshold fails.
- Report payroll on 1a and 1b and the zone taxes on 2a and 2b. Compare total tax on 2c with line 3 payments and applied overpayments. Use any adjusted figure from the department. Show a balance due on 4 or an overpayment on 5. Use box 6a for refund or 6b for credit. Outstanding liabilities can reduce a refund.
- Use Web File through a business Online Services account and pay from a bank account. MCTMT Upload is another filing option. Where permitted, use paper MTA-305 with check or money order. Mandatory withholding PrompTax participants must remit MCTMT through PrompTax on their withholding payment dates in addition to filing quarterly. Voluntary participants can opt in. If the quarter's payroll is unknown, check [PrompTax guidance](https://www.tax.ny.gov/bus/mctmt/emp.htm) before paying.
- To amend, complete the entire corrected return for the same period and mark the amended box. For line 3 add tax actually paid with or since the original return and subtract the original overpayment as adjusted. Leave out interest and penalties. Report an IRS change to included payroll by amended MTA-305 within 90 days after final determination. Late or missing returns and late payment can attract penalties. Interest applies to amounts unpaid by the payment due date. Check the department's applicable penalty and interest calculation before booking any amount.

**Individual returns.** Use the [2026 resident instructions](https://www.tax.ny.gov/forms/html-instructions/2026/it/it201i-2026.htm) or the [2026 nonresident and part-year instructions](https://www.tax.ny.gov/forms/current-forms/it/it203i.htm). If neither person passes either zone test, skip the MCTMT lines. Otherwise use this map.

| Form | Zone 1 and 2 bases | Zone 1 and 2 taxes | Total |
| --- | --- | --- | --- |
| IT-201 | 54a and 54b | 54c and 54d | 54e |
| IT-203 | 52b and 52c | 52d and 52e | 52f |

Ordinary calendar-year filing and payment for 2026 are due **15 April 2027**. To extend filing to 15 October 2027, file IT-370 and pay the tax by the ordinary deadline. Check overseas, military and other special dates separately.

**Individual estimates for 2026.** Under [IT-2105-I](https://www.tax.ny.gov/pdf/current_forms/it/it2105i.pdf), any expected MCTMT left after partnership payments generally triggers individual estimates. Do not import the USD 300 income tax test. Include applicable state, New York City and Yonkers estimates. Use IT-2105 or pay by web ACH debit without sending a voucher.

- Ordinary calendar-year dates are 15 April, 15 June and 15 September 2026 and 15 January 2027. Pay in full with the first voucher or in four equal instalments. If first required after 31 March but before 1 June, start on 15 June. If first required from June through August, start on 15 September. After August, start on 15 January. Check annualization if income changes.
- The instructions waive the January instalment if the 2026 return is filed by 31 January 2027 and the full balance paid. Confirm that early filing is possible before depending on this. Refer fiscal years, farming, fishing and the special first-instalment rule on a spouse's death separately.
- For ordinary underpayment protection, pay on time. Compare aggregate state, city, Yonkers and MCTMT payments with 90% of 2026 tax, 100% of the tax on a filed full 12-month 2025 return, or 90% of annualized tax based on income through the months before the instalment date. For the first comparison use tax due if no return was filed. File IT-2105.9 with the return when using annualized instalments even if no penalty is due.
- Replace 100% with 110% for nonfarmers and nonfishers if 2025 New York adjusted gross income or net self-employment earnings allocated to the district exceeded USD 150,000, or USD 75,000 if married filing separately for 2026. Check the separate penalty exception for a resident, or a nonresident or part-year resident with New York source income, with no tax liability in the full preceding 12-month year.

**Partnerships for 2026.** Use [IT-2658-I](https://www.tax.ny.gov/pdf/current_forms/it/it2658i.pdf) for a partnership doing business in the district with a nonresident individual partner subject to MCTMT. Include IT-2658-MTA with IT-2658. Do not use the partnership's payment as the partner's final tax. A [PTET election](https://www.tax.ny.gov/bus/ptet/faq.htm) does not eliminate required MCTMT payments. Anticipated credits do not reduce that tax.

- Check the USD 300-or-less annual exception per partner per tax type, election into an authorized group return or a valid IT-2658-E certifying individual compliance. Keep the certificate with the entity, do not send it to the department. Resolve the partner's own estimate even if the entity owes no payment.
- For current estimates check where the partnership regularly conducts business, including offices and other premises. If all business is in the district, start with the estimated 2026 IT-204 section 7 line 101 total. Allocate earnings to each zone on IT-2658 line 5. Use fair and equitable books or, if unavailable, the IT-204 section 10 allocation with the zone substituted for the state, applied to section 7 line 101. If that fails to reflect earnings fairly, use only an authorized alternative. Multiply each zone amount by the partner's column C ownership percentage. Round that percentage to four decimal places, entering 00.0001 if it is less than .0001. If the current percentage is unavailable, use the prior year's. For a continuing partner, the worksheets also permit 2025 actuals using 2025 IT-204 line 101 and line 116b or 116c with the ownership percentage. A new partner must use the 2026 estimate.
- Calculate each zone separately at 0.60% and 0.34%, respectively. Round the zone worksheets to the nearest whole dollar and combine the payments in column D. Use the same four dates listed above, even for fiscal years. For a fiscal partnership use the fiscal year ending in 2026. Pay in full on the first date or in four equal instalments. Send a statement of estimated payments within 30 days after payment. Never report these payments as withholding. The partner takes account of them when paid.

**Planning for 2027.** The [USD 150,000 threshold](https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm) continues for each person and zone. The [resident](https://www.tax.ny.gov/forms/html-instructions/2026/it/it201i-2026.htm) and [nonresident](https://www.tax.ny.gov/forms/current-forms/it/it203i.htm) instructions list ordinary individual estimates for 2027 on 15 April, 15 June and 15 September 2027 and 18 January 2028. The 15 January 2027 instalment above belongs to 2026. Check the year-specific forms before reusing prior-year worksheets or line references.

## Completion checklist

- Confirm employer status, exemptions and all four coverage tests in order as needed.
- Reconcile district payroll and zone amounts by quarter. Apply one rate to the full relevant base and reconcile MTA-305 payments and credits.
- Document each person's earnings and allocations per business, partner and zone. Confirm the correct year's threshold and the right annual return lines.
- Match partnership estimates to statements and individual payments. Keep the payment years distinct.
- For any unresolved issue above, stop. Check this point with one of our partner accountants.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Employers, read for the exclusions, both zone tables, example and filing dates | https://www.tax.ny.gov/bus/mctmt/emp.htm | 2026-12-22 |
| MTA-305-I, read for payroll expense, filing methods, PrompTax, adjustments and penalties | https://www.tax.ny.gov/forms/current-forms/mta/mta305i.htm | 2026-12-22 |
| Covered employee, read for the four tests and zone-by-zone application | https://www.tax.ny.gov/bus/mctmt/def_ce.htm | 2026-12-22 |
| MCTMT overview, read for administration, district counties and specialist routes | https://www.tax.ny.gov/bus/mctmt/ | 2026-12-22 |
| New York City, Yonkers and MCTMT, read for the 2026 and later threshold | https://www.tax.ny.gov/pit/file/nyc_yonkers_residents.htm | 2026-12-22 |
| 2026 personal tax changes, read for each zone’s rate and individual threshold | https://www.tax.ny.gov/guidance/new/2026/income.htm | 2026-12-22 |
| 2023 changes, read for prior employer and individual schedules and the separate Article 9-A surcharge | https://www.tax.ny.gov/legal/2023/pit-corp-changes.htm | 2026-12-22 |
| Municipality list, read for White Plains and Yonkers in Westchester | https://www.tax.ny.gov/pit/property/learn/mostrecentmunicipalreassessments.htm | 2026-12-22 |
| Publication 420, read for the obsolescence notice and historical payroll definitions only | https://www.tax.ny.gov/pdf/publications/mctmt/pub420.pdf | 2026-12-22 |
| IT-201-I for 2026, read for lines 54a–54e, allocation, START-UP NY, due dates and 2027 estimates | https://www.tax.ny.gov/forms/html-instructions/2026/it/it201i-2026.htm | 2026-12-22 |
| IT-203-I for 2026, read for lines 52b–52f, allocation, START-UP NY, due dates and 2027 estimates | https://www.tax.ny.gov/forms/current-forms/it/it203i.htm | 2026-12-22 |
| IT-2658-I for 2026, read for exceptions, zone worksheets, partner statements and due dates | https://www.tax.ny.gov/pdf/current_forms/it/it2658i.pdf | 2026-12-22 |
| IT-2105-I for 2026, read for self-employment estimates, payment and underpayment tests | https://www.tax.ny.gov/pdf/current_forms/it/it2105i.pdf | 2026-11-27 |
| PTET FAQ, read for the continuing partner estimate requirement | https://www.tax.ny.gov/bus/ptet/faq.htm | 2026-12-19 |
| Sales tax rates, read for the separate district sales tax | https://www.tax.ny.gov/bus/st/rates.htm | 2026-12-19 |

Not yet confirmed here are the current START-UP NY form itself, historical cases outside the stated periods, actual penalty rates, individual federal earnings classifications and any 2027 form-specific line changes. Do not calculate those items from this Guide.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-22. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ny-mctmt` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ny-mctmt. If neither is available, confirm every figure against the official source pages cited above before relying on it.
