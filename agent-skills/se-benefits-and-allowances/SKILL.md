---
name: se-benefits-and-allowances
description: "Swedish taxable employee benefits (förmåner) and tax-free travel allowances, income year 2026. Covers valuation under Inkomstskattelagen 61 kap.: car benefit (0.29 price base amount + interest part + 13% of new-car price + vehicle tax, environmental-car reductions, 3,000-mil and part-year rules), fuel benefit (market value x 1.2; unadjusted contribution valuation, with the employee-payment calculation held below), meal benefit (SEK 62 / 124 / 310), housing; tax-free items (friskvårdsbidrag up to SEK 5,000, gifts SEK 600 / 1,800 / 15,000, bicycle, workplace charging); per diem (traktamente SEK 300 a day, meal reductions) and mileage (SEK 25 / 12 / 9.50 a mil); reporting in the arbetsgivardeklaration and employer contributions. Trigger on: förmånsvärde, bilförmån, kostförmån, traktamente, milersättning, friskvårdsbidrag, julgåva, company car Sweden. Out of scope: the payroll run and withholding tables (sweden-payroll), the employee's annual return (se-employee-income-tax), self-employed "
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/se-benefits-and-allowances"
  jurisdiction: "SE"
  tax_year: "2026"
  last_updated: "2026-12-02"
---

# Sweden: taxable benefits and tax-free travel allowances, income year 2026

This Guide values non-cash benefits and travel allowances that an employer gives an employee in Sweden. It picks up where `sweden-payroll` stops: that Guide runs the monthly payroll and the arbetsgivardeklaration (AGI) but does not put a value on a benefit. The law is Inkomstskattelagen (1999:1229), "IL" below (11 kap. what is taxed, 12 kap. travel deductions, 61 kap. valuation), Socialavgiftslagen (2000:980), "SAL" below, and Skatteförfarandelagen (2011:1244), "SFL" below. The original 23 October review and the selected current clauses used for this revision have separate source records below; neither record claims a full reading of all three instruments. The 2026 figures come from Skatteverket's "Belopp och procent inkomstår 2026". Amounts are in Swedish kronor (SEK). One Swedish mil is 10 km.

See also, in this pack: `sweden-payroll` (registration, withholding tables, the 31.42% rate and its reduced rates, AGI deadlines, late-filing fees, corrections), `se-employee-income-tax` (how the employee's earned income, including benefits, is taxed in the annual return), `se-income-tax` (sole traders), `se-cross-border` (non-residents, SINK, treaties). This Guide does not repeat them.

## Who this applies to

- Employers providing benefits or expense allowances within the applicable Swedish tax rules. Establish income-tax liability, withholding duties and Swedish social-security coverage separately. Directors and close-company owners fall within the employment-benefit rules where the benefit is received because of their job or office; ownership alone does not establish that classification.
- A benefit received "på grund av tjänst" is employment income, valued at market value unless 61 kap. sets a standard value (IL 11 kap. 1 §, 61 kap. 2 §).
- Apply the actual valuation, withholding and reporting rules to the relevant recipient and payment. Taxable benefits enter the withholding base, but withholding is taken from cash remuneration; a benefit alone supplies no cash to withhold. Employer contributions require the SAL population and base conditions. The employee’s final tax is a separate annual assessment.
- Out: benefits to a self-employed person from their own business (see `se-income-tax`), and the person's own deduction claims for travel the employer did not pay (see `se-employee-income-tax`).

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Price base amount (prisbasbelopp, PBB) | SEK 59,200 | 2026 | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Raised price base amount | SEK 60,500 | 2026 | same |
| Car benefit, fixed part | 0.29 x PBB = SEK 17,168 a year | 2026 | IL 61 kap. 5 §; Skatteverket 2026 page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Car benefit, interest part | new-car price x (70% of statslåneränta + 0.01); the borrowing rate itself has a 0.5% floor before that formula | 2026 | IL 61 kap. 5 §; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Statslåneränta at 30 November 2025 | 2.55%, so the interest factor is 2.785% | 2026 | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html ; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Car benefit, price part | 13% of the new-car price | 2026 | IL 61 kap. 5 §; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Car benefit, vehicle tax | the car's annual fordonsskatt is added | 2026 | IL 61 kap. 5 §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Environmental-car price reduction | electric or hydrogen SEK 350,000; plug-in hybrid SEK 140,000; gas (not LPG) SEK 100,000; never more than 50% of the new-car price | 2026 | IL 61 kap. 8 a §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Car model six years old or more | new-car price is at least 4 x PBB | 2026 | IL 61 kap. 7 §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| High business mileage | 75% of the value if at least 3,000 mil driven in service in the year | 2026 | IL 61 kap. 9 §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Fuel benefit | market value x 1.2 for tax; unadjusted contribution value is market value; the post-payment contribution computation is excluded below | 2026 | IL 61 kap. 10 §; SAL 2 kap. 10 a §; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Meal benefit (kostförmån) | breakfast SEK 62; lunch or dinner SEK 124; full day (at least three meals) SEK 310 | 2026 | IL 61 kap. 3 §; Skatteverket 2026 page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Housing benefit | ordinary market value for annual tax, subject to the special statutory rules below; for contributions, Skatteverket's per-m² table (Storstockholm SEK 1,744 a year; outside the listed metro areas and other urban localities/their surrounding areas SEK 1,189 a year) | 2026 | IL 61 kap. 2 §; SAL 2 kap. 10 a §; Skatteverket 2026 page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Wellness allowance (friskvårdsbidrag) | tax-free up to SEK 5,000 a year, same terms for all staff; above that, all of it is taxable | 2026 | IL 11 kap. 11-12 §§; https://www.skatteverket.se/foretag/arbetsgivare/lonochersattning/formaner/personalvardsformanmotionochfriskvard.4.3016b5d91791bf546791431.html |
| Christmas gift / jubilee gift / memorial gift | SEK 600 / SEK 1,800 / SEK 15,000, including VAT; above the limit, all of it is taxable; never cash | 2026 | IL 11 kap. 14 §; Skatteverket 2026 page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Bicycle for private use | taxable only above SEK 3,000 a year, offer must go to all permanent staff | 2026 | IL 11 kap. 12 a §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Charging at the workplace | tax-free (not if the workplace is the employee's home) | 2026 | IL 11 kap. 12 b §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Per diem, domestic (maximibelopp) | SEK 300 full day; SEK 150 half day; SEK 150 night allowance | 2026 | IL 12 kap. 10-11 §§; Skatteverket 2026 page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Per diem after three months at the same place | SEK 210 a full day (70%); after two years SEK 150 (50%) | 2026 | IL 12 kap. 6 § second paragraph and 21 §; https://www.skatteverket.se/foretag/arbetsgivare/lonochersattning/traktamenteochbilersattning.4.361dc8c15312eff6fd1703e.html |
| Meal reduction of a SEK 300 full day | all three meals SEK 270; lunch and dinner SEK 210; lunch or dinner SEK 105; breakfast SEK 60 | 2026 | IL 12 kap. 17 §; Skatteverket traktamente page; https://www.skatteverket.se/foretag/arbetsgivare/lonochersattning/traktamenteochbilersattning.4.361dc8c15312eff6fd1703e.html |
| Mileage, own car | SEK 25 a mil (SEK 2.50 a km) | 2026 | IL 12 kap. 5 §; https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Mileage, benefit car, employee pays all fuel | SEK 12 a mil; fully electric SEK 9.50 a mil | 2026 | IL 12 kap. 5 §; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Employer contributions on benefits | 31.42% ordinary full rate: 18.80% arbetsgivaravgifter plus 12.62% allmän löneavgift (reduced rates in `sweden-payroll`) | 2026 | SAL 2 kap. 10 and 26 §§; Lag (1994:1920) om allmän löneavgift 3 §; Skatteverket 2026 page; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html ; https://data.riksdagen.se/dokument/sfs-2000-980.text ; https://data.riksdagen.se/dokument/sfs-1994-1920.text |

## The taxable base

**General rule.** Receipts because of the job are taxable under IL 11 kap. 1 §, subject to statutory exemptions. A benefit is valued at market value: what the employee would have paid locally in cash for the same thing (IL 61 kap. 2 §). Apply the actual benefit-specific employee-payment rule: 61 kap. 4 § for its meal/household-housing values and 11 § for car/fuel values. Record the employee’s actual payment, rather than assuming every salary adjustment reduces a benefit. For employer contributions the same values apply, except housing (table value) and fuel (market value without the 1.2 uplift) (SAL 2 kap. 10 a §).

**Car benefit (bilförmån).** The yearly value of a car the employee may use privately is the sum of four parts (IL 61 kap. 5 §):

1. 0.29 x PBB, SEK 17,168 for 2026;
2. the interest part: new-car price x (0.70 x statslåneränta at the end of November 2025 + 0.01). With 2.55%, the factor is 0.02785;
3. the price part: 13% of the new-car price;
4. the car's annual vehicle tax.

Use the statutory model price when introduced in Sweden, or the adjusted introduction price if it changed after a short time; keep accessory costs separately identified and exclude alcolocks (6 and 8 §§). For an electric, hydrogen, plug-in hybrid or gas car, 8 a § sets the listed reductions and a 50% cap on the statutory new-car price. Establish the model-price/accessory split and the proper reduction-base treatment before calculating an environmental-car value; this Guide does not treat an undivided invoice total as automatically eligible for the reduction. For a model six or more years old, use the greater of the real new-car price plus accessories and 4 x PBB; do not add the accessories a second time (7–8 §§). Take 75% of the value if the employee drove at least 3,000 mil in service in the year (9 §). Reduce by one twelfth for each whole calendar month without the car (9 §). Private use only to the statutory "ringa omfattning" extent gives a nil car benefit under 11 §; the actual qualifying facts must be established, without an unverified numeric shortcut. Road, bridge and ferry charges and congestion tax are outside the car benefit (5 a §), so an employer that pays them for private trips gives a separate benefit. IL 61 kap. 18–19 §§ requires upward/downward adjustment on exceptional grounds. Section 19 lists work-tool use, a taxi driven at least 6,000 mil in the business with private availability restricted more than insignificantly, and similar circumstances as exceptional grounds. Section 19 b separately requires downward adjustment for a car in a larger environmental/safety-technology test fleet where that version is not available on the general EEA market. For employer contributions, the employer needs Skatteverket’s adjustment decision under SAL 2 kap. 10 b §. No adjustment entitlement or decision is assumed here. **Which cars this formula covers.** The four-part formula applies to a car that first became liable to Swedish vehicle tax on or after 1 July 2021, and to a foreign-registered car that is not liable to Swedish vehicle tax (SFS 2021:479, transitional point 2). It has no extra charge on the price above 7.5 PBB. A car first liable to vehicle tax before 1 July 2021 keeps the older rules (SFS 2021:479, transitional point 3), which this Guide does not reproduce. The 8 a § reductions in the amounts above apply to cars first liable to Swedish vehicle tax after 30 June 2022 and the specified foreign-registered/non-Swedish-taxable branch (SFS 2022:479, transitional points 2 and 3); a car first taxed between 1 July 2021 and 30 June 2022 keeps the 8 a § wording in force before then, which is not reproduced here. Skatteverket's 2026 car benefit example states the same scope.

**Fuel benefit (drivmedelsförmån).** Employer-paid private fuel for a benefit car has a tax value of market value × 1.2. IL 61 kap. 10 § starts with the car’s total fuel use and reduces it when the employee shows lower private use; keep the driving log. The unadjusted employer-contribution valuation is market value under SAL 2 kap. 10 a §. For income tax, apply the actual employee-payment reduction in IL 61 kap. 11 §.

Report the total uplifted value before the employee’s net payment in AGI box 018 and record that payment separately in 098. Those reporting facts do not resolve the contribution base after employee payments: the previously used net-payment/division formula remains unreconciled with the statutory valuation rules and is not supplied as an operative computation here. That affected contribution calculation is non-usable until its actual method is established. Fuel benefit is reported for the month after filling or charging under Skatteverket’s guidance. Employer-paid private fuel for an employee’s own car uses market value without the uplift and is reported in 012; workplace charging has its separate exemption conditions below.

**Meals (kostförmån).** A free meal is a benefit at the standard values above: a full day is 0.52% of PBB rounded to the nearest five kronor (SEK 310), lunch or dinner 40% of that (SEK 124), breakfast 20% (SEK 62) (IL 61 kap. 3 §). If the employee pays part, the benefit is the difference. Not taxed: meals included by obligation in a travel ticket, hotel breakfast obligatorily included in the room price during a business trip, external representation, and internal gatherings that are both temporary and short-lived (11 kap. 2 §).

**Housing (bostadsförmån).** The ordinary annual income-tax value is the local market rent, considering the actual home and its use. Under IL 61 kap. 20 §, a service home larger than the employee/family needs because of representation duties or the job is instead valued as a normal home for them; a large home alone is insufficient. The annual return may therefore need an adjustment to the prefilled payroll value. For ordinary non-holiday housing in Sweden, the area table applies to preliminary withholding and employer contributions; the special IL 61 kap. 3 a § dwelling class is separate. The published table is for unfurnished housing including heat but excluding household electricity; a free garage is valued separately. Choose the actual region and floor area, not automatically Storstockholm. In the covered contribution-base branch, report the value in box 012 and mark 041 for a one- or two-family property or 043 otherwise. An actual SAL 2 kap. 10 c § housing-value decision also governs preliminary withholding under SFL 11 kap. 10 §; use the actual decision and notify the recipient as required by SAL 10 d §. The individual-household benefits in IL 61 kap. 3 a § and the foreign/no-contribution reporting branches are not this ordinary table computation; do not reuse its values or flags indiscriminately.

**Tax-free items.** Apply the conditions for the actual benefit, not a blanket exemption for a label:

- Personnel welfare must be minor in value, not direct remuneration, offered to the whole staff and not exchangeable for cash (IL 11 kap. 11–12 §§). For a cash wellness reimbursement, Skatteverket requires eligible activity and supporting receipts; the activity must be paid in the income year, subject to its November/December payroll exception. The SEK 5,000 annual ceiling is for the allowance: exceeding it makes the whole allowance taxable. Non-exercise treatments such as massage also have a SEK 1,000 per-occasion ceiling. Equipment bought or hired separately, membership fees and healthcare/beauty treatment are excluded. Consistent proportioning for part-time/fixed-term staff is permitted. An employer-selected in-kind activity has its own minor-value test; do not apply the cash allowance ceiling to every in-kind benefit.
- A qualifying statutory bicycle offered to all permanent staff is taxable only to the extent its annual benefit value exceeds SEK 3,000; this is not a SEK 3,000 purchase-price limit (11 kap. 12 a §).
- Workplace charging requires an employer-provided charging point/outlet connected to the workplace and one of the vehicle classes listed in 12 b §. A workplace at the employee’s home is excluded. Skatteverket confirms permanent exemption from 1 July 2026; this does not exempt other home/public charging paid by the employer.
- Christmas gifts must be minor in value; jubilee gifts customary; memorial gifts require lasting employment and an age, service or termination occasion, and are exempt on at most one occasion besides termination. Apply the published VAT-inclusive limits of SEK 600/1,800/15,000 and IL 11 kap. 14 §; the exemption does not cover money. Do not assume every staff gift qualifies merely because its amount is below a limit.
- Occupational healthcare and work-related vaccinations follow 11 kap. 18 §. Group life cover follows 19 §, including taxation of the materially more favourable private-employment terms exceeding the state-employee benchmark. Staff discounts require the employer/group seller’s ordinary range, commercial/industry limits and the exclusions for remuneration, cash exchange, staff restriction and coupon systems in 11–13 §§.

**Per diem (traktamente).** A per diem is tax-free, and free of employer contributions, up to the standard amounts only if the trip involves an overnight stay outside the usual area: more than 50 km from both the statutory tjänsteställe and home. Determine the tjänsteställe under 12 kap. 8 §, including its mobile/changing-workplace branches, before testing distance (IL 12 kap. 6-7 §§). The departure day is a full day if the trip starts before 12:00 and a half day if it starts at 12:00 or later; the return day is a full day if the trip ends after 19:00 and a half day if it ends at 19:00 or earlier; days in between are full days (10 §). Free meals during the trip reduce the tax-free amount by the reduction amounts in the table (17 §). Hotel breakfast and representation reduce the per diem but are not a taxable benefit; meals in a transport ticket do neither; other free meals both reduce the per diem and are taxed as kostförmån. Once work at the same place exceeds three continuous months, re-test the temporary-work conditions in 12 kap. 18–22 §§; the amount does not become tax-free merely because it is SEK 210. The work must meet an 18 § ground (short duration, its temporary nature/fixed link to the home locality, multiple work locations or an unreasonable expectation to move), with overnight stay and more than 50 km between home and work localities. A continuous trip is broken for this purpose by work at another locality for at least four weeks. For the 21 § branch with deductions during the first three months and continuing employer allowance, the cap is 70% until two years’ absence and 50% thereafter, including the first three months in that period. Other temporary-work/double-residence branches have different conditions and are not this allowance computation. Meal reductions still apply. Lodging uses the actual expense; where the expense cannot be shown, 13 § provides half the domestic maximum per night (SEK 150), or half the foreign normal amount. This is not an extra allowance for a room already paid by the employer.

**Mileage (bilersättning).** Reimbursement for business driving is tax-free up to SEK 25 a mil in the employee's own car. In a benefit car it is tax-free up to SEK 12 a mil (SEK 9.50 for a fully electric car) only if the employee paid all the fuel (IL 12 kap. 5 §). From 1 July 2026 a plug-in hybrid still qualifies when it was charged at the workplace (SFS 2026:464).

**The excess.** The part of a per diem or mileage payment above the standard amount is pay: withhold tax on it and charge employer contributions (SFL 10 kap. 3 § second paragraph points 8-9; SAL 2 kap. 11 § 1). The qualifying exempt part follows the SFL/SAL cost-reimbursement exclusions; amounts that fail the trip or reimbursement conditions are not made tax-free by staying below a table limit (SAL 2 kap. 11–12 §§).

## Deadlines and filing

- **When to report.** A benefit is reported in the AGI for the month the employee could use it. A January benefit goes in the January return. If the employer does not know the value when pay is run (for example, it learns of the benefit only from a travel expense claim), reporting may be put back one, at most two, months; Skatteverket says this is for particular cases and not a general practice.
- **Where.** Individual statement (individuppgift): box 012 other taxable benefits (meals, housing, phone and so on); box 013 car benefit excluding fuel, one twelfth a month (a part month counts as a whole month); box 018 fuel benefit at x 1.2; box 098 what the employee paid for fuel by net deduction; box 048 if Skatteverket has adjusted a value. Tax-free per diem and mileage are reported only by a tick in box 051 (per diem) and box 050 (mileage). Any excess goes in box 011 as cash pay.
- **Withholding.** Include taxable benefits in the withholding base and apply the actual preliminary A-tax decision and relevant main-income, secondary-income or other statutory branch; a table is not universal. Withholding is taken from cash pay. Report the actual deduction in 001; where only benefits and no cash are provided, no deduction can be taken from the benefit itself. The employee’s final tax is separate.
- **Filing and payment dates, corrections.** For the ordinary monthly branch with expected VAT base at most SEK 40 million (excluding intra-EU acquisitions/imports), or no VAT return, file and pay by the 12th of the following month, except 17 August/17 January for July/December. The above-SEK-40-million branch ordinarily files by the 26th, except 27 December for November, but withholding and contributions are still payable by the 12th, or 17 January. An actual earlier-filing decision under SFL 26 kap. 31 § controls. Payment counts when booked to the tax account, not when sent. Apply the Time Act 2 § weekend/holiday move to the nominal date. Follow the actual filing/correction route in `sweden-payroll`; these ordinary dates are not a substitute for a different applicable statutory decision (SFL 26 kap. 26/30–32 and 62 kap. 2–3 §§).
- **Records.** Keep the travel expense report (dates, times, destination, purpose, meals received) for every tax-free per diem and the driving log for every tax-free mileage payment. These records are the evidence that the conditions in IL 12 kap. were met.

## Penalties and interest

- **Late AGI.** Late-filing fee SEK 625, or SEK 1,250 after an order: see `sweden-payroll`.
- **Wrong or missing benefit value.** For a qualifying incorrect statement, the ordinary surcharge on employer contributions is 20% of the tax that would not have been assessed or would wrongly have been credited (SFL 49 kap. 4–5/11 §§). Apply the 10 § exceptions, including qualifying reconciliation information, own-initiative correction and insignificant tax. A correction connected to an announced general check must meet the statutory two-month timing test. A wrong-period error has the separate 13 § rates: 2% where the period is at most three months and the amount is assigned/intended for a period ending within four months before or after the correct one; 5% otherwise. Consider full or partial relief under 51 kap. 1 §; neither every error nor every amendment automatically attracts or removes the surcharge.
- **Tax not withheld.** Where a withholding duty actually existed, SFL 59 kap. 2–6 §§ governs payer/payee liability and collection; it is not an automatic double collection of the employee’s tax. Failure to make required withholding has the separate 5% surcharge in 49 kap. 18 §, subject to the applicable exceptions and relief. A benefit-only payment does not itself supply cash for withholding.
- **Interest.** Unpaid amounts on the tax account carry kostnadsränta; the rate is set from the base rate (see `se-corporate-tax` and `sweden-payroll`).
- **Over-the-limit gifts and wellness money.** These are benefit-eligibility consequences, not penalties. For the fully employer-funded ordinary gift/allowance branch above, exceeding the applicable exemption ceiling makes the whole benefit taxable; apply the contribution population separately. The original SEK 601 Christmas gift and SEK 5,001 wellness allowance illustrate that branch, not every possible staff payment.

## Cross-border points

- **Trips abroad.** The tax-free per diem is the normalbelopp for each country, published by Skatteverket each year; free meals reduce it by percentages (85% for all meals, 70% lunch and dinner, 35% lunch or dinner, 15% breakfast). Where the employee is in more than one country in a day, the country where most of 06:00-24:00 was spent decides (IL 12 kap. 12 §). The country amounts are not reproduced here.
- **Non-resident employees.** SINK 5 § can include employment benefits as well as cash pay. Apply the actual SINK decision and statutory exemptions, including the relevant travel/lodging branches in 6 §; this paragraph does not determine eligibility or a tax rate. See `se-cross-border`.
- **Foreign employer without a Swedish establishment.** Where Swedish employer contributions apply, taxable benefits enter the applicable base. Establish coverage and the actual employer-rate population first; the no-establishment route is in `sweden-payroll`. No universal foreign-employer contribution result is assumed here.
- **Social security coverage.** Determine the applicable system under SAL 1 kap. 3 § and the actual international coverage determination. A certificate is a required factual/documentary input where relevant; this Guide supplies no automatic zero-contribution outcome from possession of an A1 or convention certificate alone. Without established coverage, the contribution computation is non-usable. Income-tax liability is a separate test.
- **Foreign registered car.** The car benefit uses the Swedish new-car price of the model; if the model was never sold in Sweden, use the price it would have had (IL 61 kap. 6 §).

## Worked examples

Both original machine blocks below are preserved as arithmetic workpapers. Their `contributions` fields are unrounded allocations, not AGI amounts payable. Actual Swedish coverage, unreduced-rate eligibility, payroll aggregates and whole-krona reporting must be established separately; those facts are not invented. Example 1 also requires the stated current-car formula’s actual first-tax/registration scope.

**Example 1: car benefit on a SEK 450,000 petrol car, 2026.** Ekdal AB gives its sales manager, born 1985, a new petrol car for the whole of 2026 with free private use. The model's new-car price including extra equipment is SEK 450,000. The registration certificate shows vehicle tax of SEK 5,000 a year (an assumed figure for this example; take the real one from Transportstyrelsen's register). She drives fewer than 3,000 mil in service and pays her own fuel. The yearly benefit is 17,168 (0.29 x 59,200) + 12,532.50 (450,000 x 2.785%) + 58,500 (13% of 450,000) + 5,000 = SEK 93,200.50. One twelfth is SEK 7,766.71 as an allocation workpaper before whole-krona AGI reporting. With the original assumed ordinary 31.42% rate, the unrounded contribution allocations are SEK 29,283.60 for the year and SEK 2,440.30 a month. They are not reported or charged amounts: the actual payroll uses the applicable cash/benefit withholding base and each employer rate aggregate, rounded down as required. Other remuneration/employees and rate eligibility are not supplied, so no complete AGI payment is computed. The original electric-car arithmetic halves the SEK 450,000 input to SEK 225,000, producing interest SEK 6,266.25, price part SEK 29,250 and SEK 52,684.25 before vehicle tax. Those EV numbers and the original payload below are preserved only as non-usable arithmetic: the SEK 450,000 input includes accessories without a split, and the actual model-price/accessory allocation and statutory reduction-base treatment have not been established. Do not invent accessories of zero or use that result as a tax valuation.

```oa-check
name: SE car benefit, SEK 450,000 petrol car, full year 2026
inputs:
  pbb: 59200
  new_car_price: 450000
  statslaneranta_pct: 2.55
  vehicle_tax: 5000
  contribution_rate_pct: 31.42
  ev_reduction_cap: 350000
steps:
  - fixed_part: 0.29 * pbb
  - interest_factor_pct: 0.70 * statslaneranta_pct + 1
  - interest_part: pct(new_car_price, interest_factor_pct)
  - price_part: pct(new_car_price, 13)
  - benefit_year: fixed_part + interest_part + price_part + vehicle_tax
  - benefit_month: round(benefit_year / 12, 2)
  - contributions_year: round(pct(benefit_year, contribution_rate_pct), 2)
  - contributions_month: round(pct(benefit_month, contribution_rate_pct), 2)
  - ev_price: new_car_price - min(ev_reduction_cap, new_car_price / 2)
  - ev_interest_part: pct(ev_price, interest_factor_pct)
  - ev_price_part: pct(ev_price, 13)
  - ev_benefit_before_vehicle_tax: fixed_part + ev_interest_part + ev_price_part
expected:
  fixed_part: 17168
  interest_factor_pct: 2.785
  interest_part: 12532.50
  price_part: 58500
  benefit_year: 93200.50
  benefit_month: 7766.71
  contributions_year: 29283.60
  contributions_month: 2440.30
  ev_price: 225000
  ev_benefit_before_vehicle_tax: 52684.25
```

**Example 2: three-day domestic trip with some meals provided.** An engineer based in Malmö travels to a client in Stockholm (more than 50 km from her workplace and her home). She leaves on Monday at 07:00 and comes home on Wednesday at 20:30, with two nights in a hotel that the employer books and pays. All three days are full days: the trip starts before 12:00 and ends after 19:00. Breakfast is included in the room price on Tuesday and Wednesday. On Tuesday the client's project lunch is paid by her employer; it is not representation. The employer pays a flat SEK 300 a day without making any reduction, SEK 900 in all.

The tax-free maximum is 3 x 300 = 900, less 60 for each hotel breakfast and 105 for the lunch: SEK 675. The other SEK 225 is pay: it goes in box 011, tax is withheld on it, and it carries employer contributions. The hotel breakfasts are not a benefit. The lunch is also a taxable kostförmån of SEK 124 in box 012. Taxable total SEK 349; the original assumed 31.42% rate gives an unrounded contribution allocation of SEK 109.66, not the reported or charged employer aggregate. Box 051 is ticked for the tax-free part. Had the employer paid only SEK 675, nothing would be taxable except the SEK 124 lunch benefit.

```oa-check
name: SE domestic per diem, three full days, hotel breakfasts and one paid lunch, 2026
inputs:
  full_days: 3
  per_diem_full_day: 300
  per_diem_paid: 900
  hotel_breakfasts: 2
  reduction_breakfast: 60
  paid_lunches: 1
  reduction_lunch: 105
  meal_benefit_lunch: 124
  contribution_rate_pct: 31.42
steps:
  - max_before_meals: full_days * per_diem_full_day
  - meal_reductions: hotel_breakfasts * reduction_breakfast + paid_lunches * reduction_lunch
  - tax_free: max_before_meals - meal_reductions
  - taxable_excess: max(per_diem_paid - tax_free, 0)
  - kostforman: paid_lunches * meal_benefit_lunch
  - taxable_total: taxable_excess + kostforman
  - contributions: round(pct(taxable_total, contribution_rate_pct), 2)
expected:
  max_before_meals: 900
  meal_reductions: 225
  tax_free: 675
  taxable_excess: 225
  kostforman: 124
  taxable_total: 349
  contributions: 109.66
```

## Ask the client first

1. For a car: the model, year, Swedish new-car price, extra equipment, fuel type, vehicle tax, the months it was available, and the expected service mileage (3,000 mil test).
2. Who pays fuel or charging for private driving, and where the car is charged (workplace, home on the employer's card, public).
3. For each trip: departure and return times, distance from workplace and home, overnight stay, which meals were provided and by whom, and how long the employee has worked at that place.
4. Whether the wellness allowance, gifts and other perks go to all staff on the same terms, and their amounts including VAT.
5. Anything the employee pays towards a benefit, and whether it comes from net pay.
6. Whether the employee is covered by Swedish social security (A1 or convention certificate) and is resident in Sweden.

## Sources

| Historical source/review record | URL | Recorded date |
|---|---|---|
| Inkomstskattelag (1999:1229), consolidated to SFS 2026:1393 (11 kap. 1-2, 8, 11-14, 18-19 §§; 12 kap. 5-17 and 21 §§; 61 kap. 2-11, 18-19 §§; transitional provisions SFS 2021:479, 2022:479, 2026:464) | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-10-23 |
| Socialavgiftslag (2000:980), consolidated to SFS 2026:493 (2 kap. 10-12 and 26 §§) | https://data.riksdagen.se/dokument/sfs-2000-980.text | 2026-10-23 |
| Lag (1994:1920) om allmän löneavgift, consolidated to SFS 2025:1360 (3 §, 12.62%) | https://data.riksdagen.se/dokument/sfs-1994-1920.text | 2026-10-23 |
| Skatteförfarandelag (2011:1244), consolidated to SFS 2026:1305 (10 kap. 3 §; 26 kap. 26 and 30 §§; 49 kap. 10-11 §§; 59 kap. 2 §; 62 kap. 3 §) | https://data.riksdagen.se/dokument/sfs-2011-1244.text | 2026-10-23 |
| Lag (1991:586) om särskild inkomstskatt för utomlands bosatta (5 §) | https://data.riksdagen.se/dokument/sfs-1991-586.text | 2026-10-23 |
| Skatteverket: Belopp och procent inkomstår 2026 (PBB, car benefit example, meal values, per diem, reductions, mileage, gifts, housing table, employer contributions) | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html | 2026-10-23 |
| Riksgälden: Statslåneräntan per den 30 november 2025 (2.55%) | https://www.riksgalden.se/press-och-publicerat/pressmeddelanden-och-nyheter/nyheter/20252/statslanerantan-per-den-30-november-2025/ | 2026-10-23 |
| Skatteverket: Traktamente och bilersättning (for employers) | https://www.skatteverket.se/foretag/arbetsgivare/lonochersattning/traktamenteochbilersattning.4.361dc8c15312eff6fd1703e.html | 2026-10-23 |
| Skatteverket: Personalvårdsförmån, motion och friskvård | https://www.skatteverket.se/foretag/arbetsgivare/lonochersattning/formaner/personalvardsformanmotionochfriskvard.4.3016b5d91791bf546791431.html | 2026-10-23 |
| Skatteverket: Drivmedel vid bilförmån | https://www.skatteverket.se/foretag/arbetsgivare/lonochersattning/formaner/bilforman/drivmedelsforman.4.3016b5d91791bf546791a89.html | 2026-10-23 |
| Skatteverket: Så här fyller du i arbetsgivardeklarationen (reporting period for benefits, deferral of one or two months) | https://www.skatteverket.se/foretag/arbetsgivare/lamnaarbetsgivardeklaration/safyllerduiarbetsgivardeklarationen.4.2cf1b5cd163796a5c8b66a8.html | 2026-10-23 |
| Skatteverket: How to fill in the PAYE tax return, box by box | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/howtofillinthepayetaxreturnboxbybox.4.309a41aa1672ad0c8379f84.html | 2026-10-23 |


The historical table preserves the original 23 October review records, not a claim that every paragraph of each instrument was read then. The following selected provisions and authority passages were actually read for this revision; future versions are not applied to 2026.

| Selected completed scope used | Official source | Actual read date |
|---|---|---|
| IL 11 kap. selected taxable/exempt benefit clauses; 12 kap. 5–22 ordinary travel clauses; 61 kap. 2–11/18/19/19 b/20 valuation clauses, with relevant printed versions and 2021:479/2022:479/2026:464/877 transitions | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-12-02 |
| SAL 1 kap. 3 and selected 2 kap. population, valuation, decision, expense and rate clauses; levy and current rate transitions | https://data.riksdagen.se/dokument/sfs-2000-980.text ; https://data.riksdagen.se/dokument/sfs-1994-1920.text | 2026-12-02 |
| SFL selected withholding/valuation, AGI reporting/time, payment, fee/surcharge/relief and liability clauses; ordinary weekend/holiday rule | https://data.riksdagen.se/dokument/sfs-2011-1244.text ; https://data.riksdagen.se/dokument/sfs-1930-173.text | 2026-12-02 |
| 2026 PBB/borrowing rate, current-car example, meals, gift amounts and housing table/annual-market distinction | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html | 2026-12-02 |
| Wellness allowance: eligible activity, staff/cash conditions, limits, receipts, payment year and exclusions | https://www.skatteverket.se/foretag/arbetsgivare/lonochersattning/formaner/personalvardsformanmotionochfriskvard.4.3016b5d91791bf546791431.html | 2026-12-02 |
| Employer travel: trip/record conditions, 2026 amounts/reductions, mileage and reporting | https://www.skatteverket.se/foretag/arbetsgivare/lonochersattning/traktamenteochbilersattning.4.361dc8c15312eff6fd1703e.html | 2026-12-02 |
| Fuel: private-use evidence, valuation, payment tax value, workplace charging and reporting; no admitted post-payment contribution formula | https://www.skatteverket.se/foretag/arbetsgivare/lonochersattning/formaner/bilforman/drivmedelsforman.4.3016b5d91791bf546791a89.html | 2026-12-02 |
| SINK 5–6 income-type and exemption scope only; no nonresident eligibility or rate calculation | https://data.riksdagen.se/dokument/sfs-1991-586.text | 2026-12-02 |
| Actual AGI fields, reporting-period exceptions and whole-krona/rate-aggregate reporting; not the disputed fuel formula | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/howtofillinthepayetaxreturnboxbybox.4.309a41aa1672ad0c8379f84.html ; https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn.4.2cf1b5cd163796a5c8b107cd.html | 2026-12-02 |

Not yet confirmed: the 2026 normalbelopp per country for trips abroad (not reproduced); Skatteverket's practical test for "ringa omfattning" private use of a car; the car benefit rules for a car first liable to vehicle tax before 1 July 2021, and the 8 a § wording for a car first taxed between 1 July 2021 and 30 June 2022 (only the current consolidated text was read); the vehicle tax in example 1 is an assumed input. No older-car formula, unsupported numeric occasional-use test, automatic A1-based exemption, post-payment fuel-contribution formula or usable EV result from the undivided original price is supplied. Establish the actual statutory method and required facts before using those affected computations.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-02. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `se-benefits-and-allowances` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/se-benefits-and-allowances. If neither is available, confirm every figure against the official source pages cited above before relying on it.
