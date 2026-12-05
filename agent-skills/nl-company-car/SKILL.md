---
name: nl-company-car
description: "Dutch company car benefit (bijtelling privegebruik auto) in payroll for tax year 2026. Covers when an employer adds private use of a car or van to wage (Wet LB 1964 art. 13bis): the 22% addition on the catalogue value including VAT and BPM, 25% for cars first admitted before 2017, the 2026 zero-emission discount (18% up to EUR 30,000, 22% above), the 60-month zero-emission discount rule, 35% of market value for cars older than 16 years, vans, the 500 km private-use proof (rittenregistratie, Verklaring geen privegebruik), the employee's own contribution (eigen bijdrage), Zvw and employee-insurance effects, and why the werkkostenregeling cannot absorb it. Specific holds cover the disputed 15-to-16-year valuation boundary and future 2027 law. Trigger on: bijtelling, auto van de zaak, company car Netherlands, lease car tax, eigen bijdrage auto, rittenregistratie, bestelauto. Out of scope: general payroll (nl-payroll-tax), entrepreneurs' own cars in box 1 profit (nl-zzp-deductions), VAT on "
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/nl-company-car"
  jurisdiction: "NL"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# Netherlands: company car benefit (bijtelling) in payroll, 2026

This Guide calculates the private-use benefit an employer adds to wages. Use `nl-payroll-tax` for payroll tables, credits, insurance status, cumulative premium calculations and the return itself. Use `nl-zzp-deductions` for an entrepreneur's own business car and `nl-vat-return` for VAT.

## Scope

- **Employers (inhoudingsplichtigen) that make a car available to an employee** who may or can use it privately. This includes owned, leased or rented cars, and an employee's own lease car when the employer pays all of its costs. It does not include an employee's own car with only a EUR 0.23 per km business allowance. (Handboek Loonheffingen 2026, par. 23.3)
- **Directors who are employees for wage tax**, including a director-shareholder (DGA) on the BV's payroll. The benefit also feeds the customary-wage test (par. 23.3.22).
- **Cars and vans.** "Auto" means a passenger car or van as defined in the BPM Act art. 3. A van is out of the rule if it is (almost) only fit to carry goods, cannot be used outside working hours, or has a written, supervised and sanctioned ban on private use (Wet LB art. 13bis(5)(a)).
- **Private use is presumed.** The car counts as made available for private use unless it is shown that private use is not more than 500 km in the calendar year (art. 13bis(1)). Commuting (woon-werkverkeer) counts as business use (art. 13bis(3)).
- **Out:** self-employed people and partners calculating their own business profit. Their car calculation is outside this payroll Guide.

## Rates, bands and thresholds

Apply the youngtimer branch and the specific valuation hold before using an ordinary catalogue-value row. Historical discounts apply only for their remaining protected period; the 60-month rule does not freeze every rule.

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| General addition, first admission on or after 1 Jan 2017 | 22% of catalogue value | 2026 | https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002471/2026-10-08_0/xml/BWBR0002471_2026-10-08_0.xml (art. 13bis(1)(a)) |
| General addition, first admission before 1 Jan 2017 | 25% of catalogue value | 2026 | https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002471/2026-10-08_0/xml/BWBR0002471_2026-10-08_0.xml (art. 36c) |
| Car more than 16 years since first use (youngtimer) | 35% of market value | 2026 | https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002471/2026-10-08_0/xml/BWBR0002471_2026-10-08_0.xml (art. 13bis(1)(b)); https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf (par. 23.3.20) |
| Zero-emission discount, first admission 2026 | minus 4% of value, at most EUR 1,200 (so 18% on the first EUR 30,000, 22% above) | 2026 | https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002471/2026-10-08_0/xml/BWBR0002471_2026-10-08_0.xml (art. 13bis(2)) ; https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf |
| Zero-emission discount, first admission 2025 | 17% up to EUR 30,000, 22% above | 2026 (60-month lock) | https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf |
| Zero-emission discount, first admission 2023 and 2024 | 16% up to EUR 30,000, 22% above | 2026 (60-month lock) | https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf |
| Zero-emission discount, first admission 2022 | 16% up to EUR 35,000, 22% above | 2026 (60-month lock) | https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf |
| Zero-emission, first admission 2021, inside 60 months | 12% up to EUR 40,000, 22% above; after the 60 months 18% up to EUR 30,000 | 2026 | https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf (par. 23.3.4) |
| Zero-emission, first admission 2017 to 2020 (60 months expired) | 18% up to EUR 30,000, 22% above | 2026 | https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf (par. 23.3.4) |
| Zero-emission, first admission 2010 to 2016 (rate set by date of first Dutch registration, general rate 25%) | first registration 2026: 21% up to EUR 30,000; 2025: 20% up to EUR 30,000; 2023 and 2024: 19% up to EUR 30,000; 2022: 19% up to EUR 35,000; 2021 inside 60 months: 15% up to EUR 40,000, after: 21% up to EUR 30,000; 2010 to 2020: 21% up to EUR 30,000; 25% above the cap | 2026 | https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf; https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf (par. 23.3.4) |
| Zero-emission youngtimer (more than 16 years old) | 35% of market value less the discount for its date of first Dutch registration, for example 31% up to EUR 30,000 for registration in 2026 or before 2020 | 2026 | https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf (par. 23.3.4) |
| Hydrogen and qualifying solar-cell cars | discount on the whole value, no EUR 30,000 cap (18% for 2026 admissions) | 2026 | https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002471/2026-10-08_0/xml/BWBR0002471_2026-10-08_0.xml (art. 13bis(2)) ; https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf |
| Private-use threshold | 500 km a calendar year | 2026 | https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002471/2026-10-08_0/xml/BWBR0002471_2026-10-08_0.xml (art. 13bis(1), (3)) |
| Final levy for continuous alternating use of a van | EUR 451 a van a year (EUR 37.58 a month) | 2026 | https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf |
| Employer Zvw levy on the benefit | 6.10% | 2026 | https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf |
| Withheld Zvw contribution (where it applies instead) | 4.85% | 2026 | https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf |
| Maximum premium and Zvw wage | EUR 79,409 a year (EUR 6,617.41 a month) | 2026 | https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf |

## Ask the client first

1. The licence plate. From it: catalogue value incl. VAT and BPM, date of first admission, date of first Dutch registration (for pre-2017 cars) and CO2 emission.
2. Is the car a passenger car or a van, and if a van: goods-only, parked at the business after hours, a written private-use ban, or shared in rotation?
3. Does the employee have a Verklaring geen privégebruik auto, a closing trip log, or other evidence of 500 private km or less? From which date?
4. Is there a written agreement on an own contribution, how much, and is it withheld from net pay or paid to a third party?
5. Dates the car was made available, and any change of car during the year.
6. Is the employee a DGA, on the 30% ruling, or working partly abroad?

7. Actual wage-tax, employee-insurance and Zvw status, period wages and cumulative ceilings; any security or charging arrangement.

## The method, step by step

**Step 1. Select the branch.** No percentage-based addition if any of these holds; the goods-only van branch below can still produce taxable wage:
- The employee has a closing trip log (rittenregistratie) showing not more than 500 private km in the year (art. 13bis(3); Handboek par. 23.3.18). A trip log records the car (make, type, plate, period available) and each trip (date, number, odometer start and end, departure address, any different route, the business address visited, and whether the trip was private). For multiple users, identify who made each trip.
- Other evidence under the free-proof rule shows not more than 500 private km (par. 23.3.19).
- The employee gives the employer a copy of a **Verklaring geen privégebruik auto** (art. 13bis(7)). The employer stops the addition from the next period for which it must calculate pay. The statement alone does not permit correction of periods already paid (par. 23.3.16). Ignore a statement known to be wrong.
- A van falls outside the rule (goods-only, no use possible outside working hours, or a valid written private-use ban), or a valid **Verklaring uitsluitend zakelijk gebruik bestelauto** takes effect. The latter requires exclusively business use: **zero private kilometres**, not a 500 km allowance. The employer files on the employee's behalf; it has no retroactive effect and does not excuse a statement known to be wrong (art. 13bis(13); par. 23.4.7).

The exclusive-business van statement is unavailable after the employee has already exceeded 500 private company-car kilometres in the calendar year. Neither statement substitutes for an existing collective arrangement, an excluded van regime or the rotating-van final levy; check the applicable statement's eligibility first (par. 23.3.16, 23.4.6–7).

A car made available for part of the year: scale private km to a full year before testing the 500 km limit (par. 23.3.10). 200 km in three months is 800 km a year, so the addition applies.

**Goods-only van.** For a van almost exclusively suitable for carrying goods, private use is wage at the market value of the private kilometres: private kilometres multiplied by the van's cost per kilometre, including fuel, maintenance, repairs, depreciation, vehicle tax and insurance. Deduct the employee's private-use contribution, with a floor of zero. This branch does not require the prescribed trip log, but do not treat it as a blanket private-use exemption (par. 23.4.3).

**Step 2. The value (grondslag).** Use the Dutch catalogue price at first admission, including VAT and BPM and factory/dealer accessories fitted before registration (art. 13bis(5)(b); par. 23.3.2). The RDW licence-plate check contains catalogue prices for cars registered from 2005. For an import, use the equivalent Dutch catalogue price at first admission anywhere; if there is no Dutch price, use a comparable Dutch car. A car more than 16 years since first use uses market value. **Do not calculate the disputed 15-to-16-year valuation boundary from this Guide**, except where the transition below expressly applies: the operative art. 13bis(5)(b) still says market value after 15 years, whereas guidance uses 16. An announced retroactive repair is not an enacted correction. Check this point with one of our partner accountants.

**Step 3. The percentage.** 22% for first admission on or after 1 January 2017, 25% before that (art. 36c). For a zero-emission car first admitted before 2017, the discount follows the date of first Dutch registration (tenaamstelling), not first admission (par. 23.3.3, 23.3.4). For a zero-emission car, apply the discount for its year of first admission (table above). The 2026 discount is 4% of the value, capped at EUR 1,200. That equals 18% on the first EUR 30,000 and 22% on the rest.

**Step 4. The 60-month rule.** Art. 13bis(18) protects the zero-emission **discount** against the specified subsequent change for 60 months, starting on the first day of the month after first admission. It does not freeze every valuation rule or override a change into the youngtimer branch. For a qualifying ordinary electric car first admitted on 7 March 2026, the protected period is 1 April 2026 through 31 March 2031: its discount is 4%, capped at EUR 1,200 (equivalent to 18% up to EUR 30,000 against the 22% base). The initial admission month also uses the 2026 discount. For the pre-2017 branch, use first Dutch registration as the handbook directs. On expiry, use the rules then in force; split the year's calculation if expiry is during it.

**Step 5. Annual amount, then per pay period.** Work out the annual value first. Add a time-proportional share to each pay period (1/12 for a monthly period, 1/13 for a four-week period). A car made available mid-month is pro-rated by calendar days. Round arithmetically when calculating the time-proportional part (par. 23.3.3, 23.3.10).

**Step 6. Deduct the own contribution (eigen bijdrage).** The benefit counts only to the extent it exceeds what the employee owes for private use (art. 13bis(4)). The contribution must be agreed in advance, be for private use, and be withheld from net pay or paid to the employer (par. 23.3.7). A third-party payment (such as a car wash) counts only if agreed as made for/on behalf of the employer, settled as the private-use contribution and not reimbursed. A fine for breaking a private-use ban is not a contribution. The yearly net addition may not be negative; a single period may be, subject to the annual reconciliation and any required corrections. A structurally excessive contribution is reported only up to the taxable private-use value. Do not deduct a contribution for an untaxed car against another car's benefit. There is no income-tax deduction for the contribution (par. 23.3.23).

**Step 7. Which levies apply.** The net addition is wage in kind. Apply wage tax/national insurance, employee-insurance premiums and the employer or withheld Zvw branch according to the employee's actual coverage and status; a DGA does not automatically have ordinary employee-insurance coverage. The 6.10% employer Zvw levy is an employer cost, not an employee net-pay deduction. Apply the cumulative premium/contribution-base increase method (VCR) and applicable wage-period ceilings, capped by the annual maximum. Staying below the annual maximum alone does not prove that every period has room for the entire benefit. Use `nl-payroll-tax`. No pension may be built up on the benefit (par. 23.3.1, 23.3.22; chapters 6 and 8).

**Step 8. The werkkostenregeling does not apply.** The private-use benefit is the employee's wage and cannot be designated as final-levy wage in the free space (vrije ruimte). The extraordinary-security part is an exception only subject to the usual-use test (gebruikelijkheidseis) (Wet LB art. 31(5)(a); Handboek par. 23.3.1). For a company electric car, installing a home charging point or reimbursing its installation at no more than cost, and charging at work, are not extra wage. Home electricity reimbursement requires actual integral cost or a genuinely market-conform supply agreement; a generic average price is insufficient. A charging point left with the employee when the car/employment ends may create a separate taxable benefit: do not assume the initial treatment continues (par. 23.3.9).

**Excessive private use.** If the real value of private use is clearly higher than the percentage result, the higher real value applies, less any zero-emission discount (par. 23.3.3).

**Vans used in rotation.** The EUR 451 annual final levy applies when the nature of the work makes two or more employees use a van continuously in alternation and individual attribution is impracticable. Merely sharing, swapping assigned vans daily, or alternating by week does not qualify. The handbook's monthly amount is EUR 37.58; aggregate the levy for all such vans and round the return total down to whole euros (par. 23.4.5).

**Youngtimer transition.** The actual approval is the decision of 12 February 2026, nr. 2026-2493, Staatscourant 2026, 6596, art. 2.1. It permits the 31 December 2025 version of art. 13bis(1)(b) throughout 2026 where the car passed the more-than-15-but-less-than-16-year boundary in 2025 and was made available to **that employee** by 31 December 2025. Thus the covered car turning 16 in 2026 may retain 35% of market value throughout 2026; apply any applicable zero-emission discount. The approval is optional and retrospective to 1 January 2026. It expires on 1 January 2027 or earlier codification. Do not extend it to a new employee or a car reaching 15 only in 2026. For a non-covered car in the disputed 15-to-16-year interval, use the specific hold in Step 2 rather than assuming catalogue value.

**2027 is a separate law check.** Belastingplan 2026 scheduled a 25-year youngtimer boundary and a 2% zero-emission discount capped at EUR 600 from 2027. Subsequent official 2027 proposals describe different youngtimer ages. Those scheduled/proposed figures are historical context, **not usable 2027 payroll instructions in this 2026 Guide**. Do not extrapolate the March handbook or treat a proposal as final law. Check this point with one of our partner accountants.

## Deadlines and filing

- The addition runs through the ordinary payroll tax return (aangifte loonheffingen) for each period. File and pay by the date in the employer's Aangiftebrief loonheffingen (Handboek par. 13.2.2, 13.4.2). The period calendar is in `nl-payroll-tax`.
- In the return, report per employee the **value of private use before the contribution** and the **employee contribution** separately. On the payroll record (loonstaat) both go in column 4, the contribution as a negative amount (par. 23.3.23).
- Where a car is made available but nothing is added, enter the reason code: 1 (agreement with the Belastingdienst, also a van private-use ban), 2 (Verklaring geen privégebruik auto), 3 (other evidence, goods-only van, van not usable after hours), 5 (van final levy), 7 (Verklaring uitsluitend zakelijk gebruik bestelauto) (par. 23.3.23).
- For a goods-only van, code 3 concerns absence of the percentage addition; report any separate private-kilometre wage from Step 1.
- Keep a copy of the Verklaring geen privégebruik auto, the van statement signed by the employee, and the written private-use ban with records of supervision, in the payroll records. Keep supporting trip-log evidence too.
- The employee applies for the Verklaring geen privégebruik auto online with DigiD (par. 23.3.16). The employer submits the van statement digitally on the Belastingdienst site, prints it for the employee to sign and keeps it in payroll records. Each employee/van combination needs its own statement. Notify changes and withdraw before private use; it is not retrospective (par. 23.4.7).

## Penalties and interest

- **Missed addition.** Correct payroll and establish who owes the wage tax, premiums and Zvw; the statement exceptions below can shift liability. Do not automatically charge the ordinary late-payment penalty on every correction. For a correction-specific, gross-negligence or deliberate-failure penalty calculation: Check this point with one of our partner accountants.
- **Ordinary late payment.** A seven-calendar-day grace period avoids a payment-default fine only when its conditions, including timely and full payment of the previous return, are met. Otherwise the ordinary fine is 3%, minimum EUR 50, maximum EUR 6,709. Payment partly within and partly after grace is assessed on the total late-paid amount. Exceptional payment defaults can reach 10%, capped at EUR 6,709. Filing and payment defaults are separate (par. 13.5).
- **Late or wrong return.** The filing grace period is seven calendar days; late/missing filing after it incurs EUR 83. An incorrect/incomplete return can also incur EUR 83. Exceptional filing defaults can reach EUR 1,675 (par. 13.5.2, 13.5.4, 13.5.5).
- **Employee statement that turns out wrong.** If an employee with a Verklaring geen privégebruik auto drives more than 500 private km, the assessment for past periods goes to the **employee**, for wage tax, employee-insurance premiums and the Zvw contribution, with possible interest and a fine. The employer pays no employer Zvw or premiums for those periods. The assessment can be raised up to five years after the calendar year. If the employer knew the statement was wrong, the assessment goes to the employer (art. 13bis(11); par. 23.3.16).
- **Van statement and a private trip.** If the inspector suspects a private trip and the employer and employee fail to prove its business character, the van is deemed used for more than 500 private km. The tax is assessed on the employee, except that it goes to the employer if it knew the statement was wrong **or failed immediately to report that the employee wrongly had not withdrawn it** (art. 13bis(15)).
- A supplementary assessment imposed in a later calendar year can carry belastingrente. Use the applicable assessment rules and rate in `nl-payroll-tax`; this Guide supplies no interest amount.

## Cross-border points

- **Imported cars.** The base is the Dutch catalogue price at first admission anywhere, or that of a comparable Dutch model (par. 23.3.2). A foreign-plated car does not escape the rule.
- **30% ruling.** The car benefit is wage and counts in the salary test for the expat scheme (par. 23.3.22). The ruling method is in `nl-30-percent-ruling`.
- **Employees working partly abroad.** Establish wage-tax jurisdiction, any treaty allocation and social-insurance coverage separately using `nl-cross-border`. This Guide cannot determine a taxable share merely from foreign workdays. Before computing an unresolved cross-border allocation or coverage result: Check this point with one of our partner accountants.
- **VAT on private use** by the employer is a separate charge. See `nl-vat-return`.

## Worked cases

### Example 1: petrol car, list price EUR 45,000

A petrol car first admitted in 2025 is made available all of 2026 to an employee on a monthly payroll. The catalogue value including VAT and BPM is EUR 45,000. There is no trip log and no own contribution. The employee's total wage stays below the EUR 79,409 Zvw maximum. For the calculation, assume no other valid proof of at most 500 private km or exemption statement, ordinary employee-insurance coverage, the employer Zvw branch, and sufficient cumulative contribution-base room in every relevant wage period, including the car benefit. The annual wage fact alone would not establish the last condition.

The rate is 22% because the car has CO2 emissions and was first admitted after 2016. The annual addition is 22% of EUR 45,000, which is EUR 9,900. Each month EUR 825 is added to wage. Wage tax is withheld on it through the normal table. The employer pays employer Zvw of 6.10% on the addition, EUR 603.90 for the year, plus employee-insurance premiums. None of it can go into the WKR free space.

```oa-check
name: Petrol car, catalogue value EUR 45,000, full year 2026
inputs:
  catalogue_value: 45000
  rate_pct: 22
  zvw_pct: 6.10
  months: 12
steps:
  - annual_addition: catalogue_value * rate_pct / 100
  - monthly_addition: annual_addition / months
  - employer_zvw_year: annual_addition * zvw_pct / 100
expected:
  annual_addition: 9900.00
  monthly_addition: 825.00
  employer_zvw_year: 603.90
```

### Example 2: electric car, list price EUR 50,000, first admitted 2026, EUR 100 a month own contribution

A fully electric car (no hydrogen, no solar cells) is first admitted on 1 January 2026 and made available from that date. The catalogue value is EUR 50,000. The employee pays EUR 100 a month for private use, agreed in advance and withheld from net pay. Monthly payroll.

The 2026 discount is 4% of the value, capped at EUR 1,200. 4% of EUR 50,000 is EUR 2,000, so the cap applies. The value of private use is 22% of EUR 50,000 (EUR 11,000) less EUR 1,200, which is EUR 9,800. The same result follows from 18% of EUR 30,000 (EUR 5,400) plus 22% of EUR 20,000 (EUR 4,400). The own contribution of EUR 1,200 a year brings the addition to EUR 8,600, or EUR 716.67 a month. In the return the employer reports EUR 816.67 value of private use and EUR 100 contribution each month. The 60-month period runs from 1 February 2026 to 31 January 2031, so this rate holds for the whole of 2026. The monthly figures are rounded period illustrations, not a claim that twelve rounded amounts exactly equal the annual unrounded figure. Assuming the employer Zvw branch and sufficient cumulative contribution-base room in each relevant wage period, employer Zvw on the addition is EUR 524.60 for the year. An annual wage below the maximum alone is insufficient.

```oa-check
name: Electric car, catalogue value EUR 50,000, first admission 2026, EUR 100 a month contribution
inputs:
  catalogue_value: 50000
  general_pct: 22
  discount_pct: 4
  discount_cap: 1200
  low_band_cap: 30000
  low_pct: 18
  monthly_contribution: 100
  months: 12
  zvw_pct: 6.10
steps:
  - gross_value: catalogue_value * general_pct / 100
  - discount: min(catalogue_value * discount_pct / 100, discount_cap)
  - private_use_value: gross_value - discount
  - check_by_bands: low_band_cap * low_pct / 100 + (catalogue_value - low_band_cap) * general_pct / 100
  - annual_contribution: monthly_contribution * months
  - annual_addition: max(private_use_value - annual_contribution, 0)
  - monthly_value: private_use_value / months
  - monthly_addition: annual_addition / months
  - employer_zvw_year: annual_addition * zvw_pct / 100
expected:
  discount: 1200.00
  private_use_value: 9800.00
  check_by_bands: 9800.00
  annual_addition: 8600.00
  monthly_value: 816.67
  monthly_addition: 716.67
  employer_zvw_year: 524.60
```

## When to refuse or refer

Do not calculate a 15-to-16-year valuation outside the expressly covered transition, an unresolved international tax/insurance allocation, a correction-specific penalty, or a 2027 outcome from this Guide. Check this point with one of our partner accountants.

A solar car needs the actual statutory specifications: integrated panels, a non-lead battery and panel wattpeak divided by consumption in Wh/km of at least 7. Do not infer qualification from its marketing name. If those facts are unavailable, do not use the uncapped discount. Check this point with one of our partner accountants.

## Sources

| Source and operative use | URL | Read on |
|---|---|---|
| Wet op de loonbelasting 1964, operative 8 October 2026 text, art. 13bis and 36c: rate, valuation, evidence, statements, discount and transition. The 15/16 valuation conflict is expressly held above. | https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002471/2026-10-08_0/xml/BWBR0002471_2026-10-08_0.xml | 2026-11-30 |
| Actual youngtimer approval, decision nr. 2026-2493, art. 2.1 and 3.1; retrospective to 1 January 2026. | https://zoek.officielebekendmakingen.nl/stcrt-2026-6596.html | 2026-11-30 |
| Handboek Loonheffingen 2026, March edition, chapters 6, 8, 13 and 23: car availability, valuation, historical discount tables, contributions, reporting and vans. Conflicting age-boundary guidance does not override law. | https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf | 2026-11-30; unchanged payroll proof reused from 2026-11-26 |
| Tarieven, bedragen en percentages loonheffingen 2026: rates, caps, rotating-van levy, Zvw. | https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf | 2026-11-30; applicable payroll proof reused from 2026-11-26 |
| Belastingplan 2026, art. IV: scheduled 2027 changes, cited only as context for the future-law hold. | https://zoek.officielebekendmakingen.nl/stb-2025-444.html | 2026-11-30 |
| Official 2027 proposal discussion: demonstrates why the scheduled youngtimer age is not a safe 2027 instruction without a fresh law check. | https://zoek.officielebekendmakingen.nl/kst-36812-AB.html | 2026-11-30 |

Not yet confirmed: an enacted operative repair of the 15/16-year valuation conflict; final 2027 law. Those outcomes are not supplied here. The identified handbook is the March 2026 edition; an unobserved later edition is not represented as read.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `nl-company-car` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/nl-company-car. If neither is available, confirm every figure against the official source pages cited above before relying on it.
