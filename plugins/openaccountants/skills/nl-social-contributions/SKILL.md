---
name: nl-social-contributions
description: "Dutch social contributions for tax year 2026, for employees, employers and the self-employed. Covers who is insured for the national insurances (AOW, Anw, Wlz) and the employee insurances (WW, WIA, ZW); the 2026 national insurance premiums of 27.65% in the first box 1 band (EUR 38,883) and the AOW-age variant; employer premiums AWf (2.74% / 7.74%), Aof (6.27% / 7.63%), Wko, Whk and the Zvw employer levy (6.10%) up to the maximum premium wage of EUR 79,409; the 4.85% Zvw contribution for the self-employed; the premium base, deadlines, fines and interest; and cross-border rules (Regulation 883/2004, A1, the 25% test, telework). Trigger on: premies volksverzekeringen, premies werknemersverzekeringen, bijdrage Zvw, werkgeversheffing Zvw, maximumpremieloon, AWf, Aof, Whk, social security Netherlands, zzp Zvw, A1 Netherlands. Out of scope: the payroll run itself (nl-payroll-tax) and the income tax computation (nl-income-tax)."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/nl-social-contributions"
  jurisdiction: "NL"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# Netherlands social contributions (2026)

This skill says which Dutch social contributions apply to a person or a business in 2026, at what rate, on what base, and when they are paid. It does not run a payroll. For the monthly payroll calculation (tables, cumulative calculation, WKR, corrections) use `nl-payroll-tax`. For the income tax computation of a sole trader use `nl-income-tax`, with `nl-zzp-deductions` for taxable profit. For residence and the expat scheme use `nl-cross-border` and `nl-30-percent-ruling`.

The Netherlands has three layers of contributions:

- **National insurances (volksverzekeringen):** AOW (state pension), Anw (survivors) and Wlz (long-term care). Paid by the insured person, collected together with wage tax or income tax in the first box 1 band.
- **Employee insurances (werknemersverzekeringen):** WW (unemployment, financed by the AWf), WIA/WAO (disability, financed by the Aof and the Whk) and ZW (sickness, financed partly by the Whk). Paid by the employer only.
- **Health insurance contribution (inkomensafhankelijke bijdrage Zvw):** an employer levy on wages, or a contribution the self-employed pay themselves on profit. This is separate from any nominal premium charged by the person’s own health insurer.

## Who this applies to

**National insurances.** Establish coverage separately for each insurance and period; the domestic tests below are subject to statutory exclusions/extensions and overriding treaty/EU rules. Do not infer insurance from tax residence alone. A person is insured for the AOW if they are under AOW age and either live in the Netherlands, or do not live here but are subject to Dutch wage tax for work done here as an employee (AOW art. 6(1)). The Wlz uses the same two tests, without the age limit (Wlz art. 2.1.1(1)). Every insured person is liable for the premium (Wfsv art. 6(1)). The AOW age in 2026 is 67 (Belastingdienst, box 1 page).

**Employee insurances.** Establish actual employment/coverage and statutory or international exceptions before charging. An employee for the WW is a natural person under AOW age in a private or public employment relationship (WW art. 3(1)). The ordinary WW art. 3(2) outside-Netherlands/continental-shelf work rule requires Dutch residence and a Dutch employer, including its specified establishment/representative/designated-employer equivalents; further statutory and international exceptions must be tested. The premiums are owed by the employer and may not be recovered from the employee (Wfsv art. 20), with one exception: the employer may recover up to 50% of the WGA part of the Whk premium from net pay, but not the ZW part (Handboek Loonheffingen 2026, §7.6.9). No employee insurance premiums are due from the first day of the month in which the employee reaches AOW age (Wfsv art. 21).

**Self-employed (ondernemers, zzp'ers).** The self-employed pay national insurance premiums through their income tax assessment and the Zvw contribution through a separate assessment. Their self-employed activity alone does not establish compulsory WW/WIA/ZW employee coverage or an employer premium. Separate employment, voluntary insurance and special status must be checked rather than inferred from the zzp label.

**Mandatory disability insurance for the self-employed (Wet baz): not in force.** The bill (Kamerstuk 36912, Wet basisverzekering arbeidsongeschiktheid zelfstandigen) was submitted to the Tweede Kamer on 24 March 2026. The bill tracker read on 30 November 2026 still marks debate and voting incomplete. The government page says the premium would be 5.4% of income, capped at EUR 171 a month, that these figures may change, and that the insurance is at least several years away. These are proposed figures, not a 2026 contribution rate or debt. As at the source read, do not include a Wet baz premium in either 2026 worked case; a future proposal requires enacted commencement before use.

**Non-residents and cross-border workers.** Within the EU, EEA and Switzerland, Regulation (EC) 883/2004 decides which one country's social security applies. Elsewhere a bilateral social security treaty or Dutch national law decides. See "Cross-border points".

**Directors who are major shareholders (DGA).** Whether a DGA is insured for the employee insurances depends on the facts of the relationship, not on the title. Get a decision before computing. Establish national-insurance coverage separately. For Zvw, an insured employee-DGA can fall under the employer levy; an employee-insurance-excluded DGA can instead have the contribution withheld from net pay. **NON-USABLE HOLD:** the actual DGA employee-insurance classification and any exceptional Zvw branch are not determined here. Check this point with one of our partner accountants. See `nl-payroll-tax`, Directors and expatriates.

## Rates, bands and thresholds

| Item | Rate or amount | Tax year | Source |
|---|---|---|---|
| AOW premium (under AOW age) | 17.90% | 2026 | [Rates appendix, table 1](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Anw premium | 0.10% | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Wlz premium | 9.65% | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| National insurance total, under AOW age | 27.65% | 2026 | [Belastingdienst box 1](https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_1/) |
| National insurance total, AOW age all year (no AOW premium) | 9.75% (Anw + Wlz); combined first-band rate with tax 17.85% | 2026 | [Rates appendix, table 1](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Premium income ceiling (first band) | EUR 38,883 | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Premium income ceiling, born in 1945 or earlier | EUR 41,123 | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Tax part of the first band (not a contribution) | 8.10% | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| AWf low (written indefinite non-on-call contract in records, or a qualifying exception; check revision) | 2.74% | 2026 | [Rates appendix, table 9](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| AWf high (ordinary AWf employment not qualifying for low) | 7.74% | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Aof low (ordinary wage, qualifying small employer) | 6.27% | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Aof high (medium/large employer and specified benefits) | 7.63% | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Wko surcharge (childcare) | 0.50% | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Ufo premium (government employers only) | 0.68% | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Whk | Small employers: sector rate from table 10 (WGA + ZW-flex; for example sector 44, Zakelijke Dienstverlening II, 0.94% = 0.50% WGA + 0.44% ZW-flex). Medium and large: individual rate in the employer's Whk decision | 2026 | [Rates appendix, tables 9 and 10](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Small employer: 2024 premium wage sum up to and including | EUR 1,082,500 (25 x average premium wage of EUR 43,300) | 2026 | [Rates appendix, table 9](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Medium employer: above EUR 1,082,500 up to and including | EUR 4,330,000; large above EUR 4,330,000 | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Employee-insurance premium / Zvw contribution ceilings (same figures, distinct statutory bases) | EUR 79,409 a year; EUR 6,617.41 a month; EUR 6,108.38 per four weeks | 2026 | [Rates appendix, table 11](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Zvw employer levy (werkgeversheffing Zvw) | 6.10% | 2026 | [Rates appendix, table 12](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Zvw contribution withheld (pensions, benefits, some DGAs) | 4.85% | 2026 | [Rates appendix](https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf) |
| Zvw contribution for the self-employed and other income | 4.85%, maximum contribution income EUR 79,409 | 2026 | [Belastingdienst, Zvw 2026](https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/inkomensafhankelijke_bijdrage_zorgverzekeringswet) |
| Premium part of the credits, whole-year fully insured below AOW age | 27.65 / 35.75 of the applicable standard credits; actual insurance and credit eligibility required | 2026 | [Belastingdienst, heffingskortingen 2026, §21.9.1](https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/heffingskortingen) |
| Mandatory self-employed disability insurance (Wet baz) | Not in force; bill 36912 pending | 2026 | [Tweede Kamer, 36912](https://www.tweedekamer.nl/kamerstukken/wetsvoorstellen/detail?qry=wetsvoorstel%3A36912&cfg=wetsvoorsteldetails) |

**Apply the rate only after establishing its branch.** Ordinary low AWf requires a written indefinite non-on-call agreement kept in the payroll records. The exceptions include qualifying below-21 workers with at most 48 paid hours per four weeks or 52 per month, BBL agreements with a recognised training employer and signed/dated practice agreement in the records without an agency clause, and specified benefits; age is tested at the start of the return period. Low AWf can require retrospective revision when employment ends within two months or annual paid hours exceed agreed hours by more than 30%; the overtime exception requires average contracted hours above 30 weekly. Apply the handbook exceptions rather than assuming permanent-contract wording is sufficient. Complex multiple-contract/revision cases are non-usable pending the actual payroll method. Check this point with one of our partner accountants.

Aof classification uses the 2024 wage sum and actual notice, including startup/transfer rules. Specified employee-insurance/WAZO/Toeslagenwet/old wachtgeld benefits and WSW codes 21/22 require high Aof even for a small employer; code 23 follows the employer category. Wko is on the combined Aof base. Whk uses the actual WGA/ZW components and any own-risk position; sector 44 is a conditional small-employer example. Ufo/public-sector combinations require their actual branch, not automatic addition to AWf. Check this point with one of our partner accountants. [Handboek §§7.2, 7.5–7.8](https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf).

The AOW age variant: from the first day of the month in which a person reaches AOW age, the AOW premium is no longer part of the national insurance premium (Wfsv art. 10(2)) and no employee insurance premiums are due (Wfsv art. 21). For an otherwise insured person, Anw/Wlz and the relevant Zvw branch are not removed merely because AOW starts.

## The taxable base

**National insurances, employee (by withholding).** The premium income is the taxable wage under the Wage Tax Act, without the final-levy items in Wet LB art. 31(1)(d) to (g) (Wfsv art. 8(2)). It is capped at the first band ceiling of EUR 38,883 (Wfsv art. 8(3)). The employer withholds wage tax and national insurance premiums as one amount (loonbelasting/premie volksverzekeringen) using the official tables. For a whole-year fully insured below-AOW person, 27.65/35.75 of the applicable standard credits is the premium part. Establish actual entitlement, income bases, insurance periods and any cap or cross-allocation under Wfsv arts. 9 and 12/Wet IB chapter 8; do not apply that ratio to every age/status. Partial-year/uninsured/AOW-transition credit calculations are non-usable here pending the actual method. Check this point with one of our partner accountants.

**National insurances, self-employed (by assessment).** The premium income is the taxable income from work and home (box 1) under chapter 3 of the Income Tax Act, after personal deductions, capped at EUR 38,883 (Wfsv art. 8(1) and (3)). The premium is assessed together with income tax. Income from box 2 and box 3 is not premium income.

**Employee insurances.** Wfsv art. 16 starts from wage/gage under the Wage Tax Act, excluding former-employment wage subject to the listed employee-benefit/wachtgeld/supplement/Toeslagenwet exceptions, final-levy items in Wet LB art. 31(1)(b)–(h), and the specified statutory disability supplements. Establish actual payroll components; a benefit label alone does not determine the base.

**Zvw employer levy.** Use Zvw art. 42, not an assumption that every component equals SV-loon. Its own current/former-employment rules and exclusions include final-levy items in Wet LB art. 31(1)(b)–(h), the specified assessed car benefit and excluded director/special-status wage. Pension/benefit/DGA cases require the actual levy-versus-withheld-contribution branch.

**Ceiling and cumulative method.** The ordinary employee-insurance ceiling is per employer under Wfsv art. 17; Zvw art. 42 has its own per-withholding-agent ceiling. Use the cumulative base increase and relevant wage periods, subject to the annual maximum. A period with no period wage adds no maximum. Anonymous-rate, overlapping payers, negative wages, benefits and status changes need their specific method in `nl-payroll-tax`; the yearly ceiling is not an automatic monthly fresh allowance.

**What is outside the base.**
- Genuine designated WKR/final-levy components under Wet LB art. 31(1)(b)–(h) are excluded from the employee-insurance and Zvw bases; do not extend this to every employer final assessment or call ordinary wage exempt.
- A genuinely qualifying, properly designated expat-scheme allowance under Wet LB art. 31(1)(f) falls within the relevant exclusions: Wfsv art. 8(2) for withholding national premiums, Wfsv art. 16(2)(b) for employee insurance and Zvw arts. 42/43 for Zvw. This is the statutory inference for the base; it does not establish entitlement to a tax-free 30% allowance. Actual ruling/eligibility, assignment and any assessment correction remain non-usable until established. Check this point with one of our partner accountants.
- Employer Zvw levy: an employer cost, not taxable wage for the employee (Handboek Loonheffingen 2026, chapter 8).

**Zvw contribution, self-employed.** The contribution income includes taxable profit from a business under section 3.2 of the Income Tax Act and taxable results from other work (Zvw art. 43(2)(b) and (c)). Taxable profit is profit after the entrepreneur deductions and the MKB profit exemption (Wet IB art. 3.2). Own-home mortgage-interest deductions and personal deductions do not reduce this separate taxable-profit base. Check the exclusions in Zvw art. 43(2)(b)–(c), including specified old-FOR releases and connected-person asset-provision results; these special cases are non-usable without the actual statutory treatment. Check this point with one of our partner accountants. For ordinary positive income, account for wages/pension/benefits already subject to the employer levy or withheld contribution: 4.85% applies to other qualifying income only up to the remaining EUR 79,409 maximum, floored at nil. No contribution is charged twice above the aggregate ceiling (Zvw art. 43(3)/(5); Belastingdienst §28.2.4).

## Deadlines and filing

**Employers.** Follow the actual return period in the authority’s letter; monthly/four-weekly are the ordinary cases, not every special employer category. Wage tax, national insurance premiums, employee insurance premiums and the Zvw levy are reported and paid together in the payroll return (aangifte loonheffingen), per month or per four weeks. The return and the payment are due on the same date, about one month after the period ends. The 2026 calendar gives, for example: September 2026 due 31 October 2026; four-week period 10 (ending 4 October 2026) due 4 November 2026; December and period 13 due 31 January 2027 (Belastingdienst, tijdvakcodes aangifte- en betaaldatums 2026). The payment must be on the Belastingdienst account by that date; if the date falls on a weekend or public holiday, it must arrive before it (Handboek Loonheffingen 2026, §13.4.2). A return-period change starts on 1 January 2027 only if the form ‘Wijziging aangiftetijdvak loonheffingen’ reaches the authority by 14 December 2026; a later form can take effect only on 1 January 2028. Use the actual assigned period until changed (October 2026 Handboek §13.1).

**Self-employed.** National insurance premiums are assessed with income tax in the income tax return; the Zvw contribution has its own assessment alongside the income-tax/national-premium assessment; do not assume the issue date or payment deadline is identical. Historical 2025 return: for the ordinary invitation with a 1 May 2026 deadline, the authority’s 2025 page allowed an online extension to 1 September 2026 if requested before 1 May 2026; an invitation was required and partners needed their own request. The 2026 return follows the date in the invitation letter. A provisional assessment (voorlopige aanslag) can be asked for during the year for both income tax and the Zvw contribution, so the premiums are paid during the year rather than after the final assessment.

## Penalties and interest

**Payroll returns (Handboek Loonheffingen 2026, §13.5).**
- Late or no return: a fine of EUR 83, after a grace period of 7 calendar days.
- Late, short or no payment: 3% of the amount paid late, minimum EUR 50, maximum EUR 6,709. A payment within the 7-day grace period is not fined if the previous return was paid on time and in full.
- Late filing and late payment are separate defaults; one period can carry two fines.
- In exceptional cases (repeated defaults): up to EUR 1,675 per filing default, and up to 10% of the unpaid amount (maximum EUR 6,709) per payment default.
- Gross negligence or (conditional) intent can lead to a vergrijpboete for the relevant non-declaration/non-payment; a prior default fine and later new evidence have their own conditions. **NON-USABLE HOLD:** exact serious-penalty/criminal-offence elements, late-employer-registration sanctions and their application are not established by this ordinary-default summary. Check this point with one of our partner accountants.

**Interest.**
- Collection interest (invorderingsrente): the authority publishes 4.3% from 1 January 2026. For an assessment unpaid within its statutory payment term, interest normally runs from the day after the due date; use the actual debt/period and applicable exceptions, not a blanket payroll-transaction interest charge.
- Tax interest (belastingrente): the published non-corporate-tax/non-toeslagen rate is 5% from 1 January 2026. This is an interest-period rate, not a guaranteed 2027 rate on a 2026 return. The actual assessment type, accrual window, exceptions and refunds need their own method; these unresolved calculations are non-usable here. Check this point with one of our partner accountants.

## Cross-border points

**Which country.** First establish the personal/material scope of Regulations 883/2004 and 987/2009 and any special status. They coordinate the applicable national legislation across the EU, EEA and Switzerland; national law still determines actual insurance/premium liability. Citizenship, residence and all work countries matter; do not infer coverage merely from income-tax residence. Ordinary employee branches, subject to the actual conditions:
- Working only in the Netherlands: the ordinary work-state rule points to Dutch legislation, including a person resident in Belgium or Germany; posting or special-status exceptions can override it.
- Working in several regulation countries for one employer established in a regulation country: a substantial residence-state share is required for that state; the handbook uses at least 25% of contractual working time or remuneration. Below 25%, the ordinary one-employer branch points to the employer’s state. Notify the residence-state institution and establish the actual reference period/activities. Multiple employers, mixed employed/self-employed work, third-country work and special statuses are non-usable without the actual determination. Check this point with one of our partner accountants.
- Secondment: the ordinary Netherlands-outbound route can retain Dutch coverage for expected duration no more than 24 months. The handbook conditions are cumulative: at least one month’s Dutch insurance immediately before posting; no replacement of another posted worker; a continuing direct employer/employee relationship; normal work in the Netherlands; and no onward supply by the host enterprise. This is a screening checklist, not a complete entitlement decision for every employer/activity. Actual posting coverage remains non-usable until the competent institution establishes all conditions. Check this point with one of our partner accountants. Obtain the SVB determination/A1 as evidence, not a certificate-based exemption from unmet conditions. Longer or exceptional postings need the separate applicable agreement; no automatic extension is computed here.
- Telework: the Netherlands framework began on 1 July 2023. For the ordinary framework exception, the employee habitually teleworks at least 25% but **less than 50%** of total working time in the residence state, with the employer(s) all in one other signatory state. Both states must be participating for the relevant period. The work must meet the IT-based telework definition; habitual other residence-state work, work in another state and self-employment fall outside this framework. Request the exception and obtain A1 evidence; it is not automatic. Article 4 limits retroactive requests (normally three months with prior contributions/coverage in the employer state) and permits agreements for at most three years, with a new request for extension. Exactly 50% does not qualify under this framework. [Published agreement, arts. 1–4 and 6](https://zoek.officielebekendmakingen.nl/stcrt-2023-20886.html); its strict boundary governs over the handbook’s shorthand “tot 50%”.

**Self-employed in more than one EU country.** Insured in the country of residence if they do at least 25% of their working time or services there, or earn 25% of their income there. Otherwise insured where the centre of interest of the business is (SVB, zelfstandige in meerdere EU-landen).

**Treaty countries.** The Netherlands has social security treaties with, among others, the United States, Canada, Australia, Japan, India, China, South Korea, Turkey and the United Kingdom (Trade and Cooperation Agreement). These agreements differ in persons, branches, commencement and posting/coverage conditions. **NON-USABLE HOLD:** do not infer a contribution liability or exemption for any listed treaty pair from the country name alone; obtain the actual treaty/TCA and coverage determination. Check this point with one of our partner accountants.

**Insured abroad.** Follow the competent country’s employer obligations, including registration where required; the SVB instructs registration in its applicable foreign-residence work case. Do not charge Dutch premiums merely because Dutch wage tax is due. Someone with no Dutch national-premium liability can receive only the tax components of otherwise eligible credits, not an automatic award of every credit (Belastingdienst §21.9).

**Expat scheme.** The 30% allowance is outside the national insurance, employee insurance and Zvw bases (see "The taxable base"). It does not change the country of insurance.

## Worked examples

### Example 1: employee on EUR 60,000, small employer

A small employer in business services (Whk sector 44, small employer rate 0.94%) employs one person on a written permanent contract, not on-call, at EUR 60,000 a year. The employee is under AOW age, lives and works only in the Netherlands, and has no other income. All pay is ordinary wage. Assume whole-year Dutch coverage for all three national insurances, no AWf revision trigger, ordinary low-Aof eligibility confirmed by the employer notice, no own-risk adjustment, no other credits or cross-allocation, and that the two credit income bases equal the stated wage.

Employer side. The wage is under the EUR 79,409 maximum, so the full wage is the base. AWf low 2.74% gives EUR 1,644.00. Aof low 6.27% gives EUR 3,762.00. Wko 0.50% gives EUR 300.00. Whk 0.94% gives EUR 564.00. The Zvw levy of 6.10% gives EUR 3,660.00. Total employer contributions: EUR 9,930.00 a year, on top of the wage, before any permitted WGA recovery.

Employee side. National insurance premiums apply only to the first EUR 38,883: AOW EUR 6,960.06, Anw EUR 38.88, Wlz EUR 3,752.21, total EUR 10,751.15 before credits. The general credit at EUR 60,000 is EUR 1,178.71 and the labour credit is EUR 4,747.04. Their premium part (27.65/35.75) is EUR 4,583.13, so the net annual national insurance premium is about EUR 6,168.02. In practice the employer withholds this through the payroll tables, not by this annual sum; the figure is an annual check. The employer levy is not employee Zvw or an employee deduction. The employee does not owe the employer premiums; an optional permitted WGA recovery from net pay is a separate employer-cost recovery, not Zvw.

```oa-check
name: Employee EUR 60,000, small employer, sector 44 (2026)
inputs:
  wage: 60000
  max_premium_wage: 79409
  band1: 38883
steps:
  - base: min(wage, max_premium_wage)
  - awf: base * 0.0274
  - aof: base * 0.0627
  - wko: base * 0.005
  - whk: base * 0.0094
  - zvw: base * 0.061
  - employer_total: awf + aof + wko + whk + zvw
  - ni_base: min(wage, band1)
  - aow: round(ni_base * 0.179, 2)
  - anw: round(ni_base * 0.001, 2)
  - wlz: round(ni_base * 0.0965, 2)
  - ni_gross: round(ni_base * 0.2765, 2)
  - general_credit: 3115 - 0.06398 * (wage - 29736)
  - labour_credit: 5685 - 0.0651 * (wage - 45592)
  - credit_share: 27.65 / 35.75
  - premium_part: round((general_credit + labour_credit) * credit_share, 2)
  - ni_net: ni_gross - premium_part
expected:
  awf: 1644.00
  aof: 3762.00
  wko: 300.00
  whk: 564.00
  zvw: 3660.00
  employer_total: 9930.00
  aow: 6960.06
  anw: 38.88
  wlz: 3752.21
  ni_gross: 10751.15
  premium_part: 4583.13
  ni_net: 6168.02
```

If the same employee were on a fixed-term or on-call contract and no exception applied, AWf high (7.74%) would apply: EUR 4,644.00 instead of EUR 1,644.00.

### Example 2: self-employed sole trader, premiums inside income tax

A sole trader under AOW age, resident and insured only in the Netherlands, has 2026 profit of EUR 50,000 before entrepreneur relief. After the self-employed deduction and the MKB exemption (worked out in `nl-zzp-deductions` and `nl-income-tax`), taxable profit is EUR 42,602.40. There are no wages, no other income and no personal deductions, so box 1 taxable income is also EUR 42,602.40. Assume whole-year full Dutch national-insurance/Zvw coverage, that the ordinary EUR 1,200 deduction eligibility is established and no starter/other relief applies, and no other credits or unused-tax-part cross-allocation. The original profit inputs remain unchanged; actual relief entitlement must come from the deduction method.

National insurance. Premium income is box 1 income, capped at EUR 38,883. The gross premium is 27.65% of EUR 38,883 = EUR 10,751.15. The general credit (on EUR 42,602.40) is EUR 2,291.81 and the labour credit (on work income of EUR 50,000, before entrepreneur relief) is EUR 5,398.04. Their premium part is EUR 5,947.53, so about EUR 4,803.62 of national insurance premium is due, inside the income tax assessment.

Zvw. The contribution income is taxable profit, EUR 42,602.40, which is under the EUR 79,409 maximum. The contribution is 4.85% = EUR 2,066.22, assessed separately. There are no WW, WIA or ZW premiums, and no Wet baz premium in 2026.

The edge cases: the national insurance base is capped at the band 1 ceiling while the Zvw base is not (it uses the higher EUR 79,409 maximum), and the two credits use different incomes.

```oa-check
name: Sole trader, taxable profit EUR 42,602.40 (2026)
inputs:
  profit_before_relief: 50000
  taxable_profit: 42602.40
  band1: 38883
  zvw_max: 79409
steps:
  - ni_base: min(taxable_profit, band1)
  - ni_gross: round(ni_base * 0.2765, 2)
  - general_credit: 3115 - 0.06398 * (taxable_profit - 29736)
  - labour_credit: 5685 - 0.0651 * (profit_before_relief - 45592)
  - credit_share: 27.65 / 35.75
  - premium_part: round((general_credit + labour_credit) * credit_share, 2)
  - ni_net: ni_gross - premium_part
  - zvw_base: min(taxable_profit, zvw_max)
  - zvw: round(zvw_base * 0.0485, 2)
expected:
  ni_gross: 10751.15
  premium_part: 5947.53
  ni_net: 4803.62
  zvw: 2066.22
```

These are annual checks before the Belastingdienst's own rounding on the assessment.

## Ask the client first

Read the existing client record, payroll decisions, insurance evidence and prior work before asking again; ask only for facts still missing.

1. Where does the person live, and in which countries do they work (days or hours in each)? Is there an A1 or other certificate of coverage?
2. Employee or self-employed? For an employee: written permanent contract or fixed-term or on-call, and is the person a director-major shareholder?
3. For an employer: the 2024 premium wage sum (small, medium or large), the sector code, and the current Whk notice or decision.
4. Date of birth: does the person reach AOW age (67) in 2026 or before?
5. For the self-employed: profit before and after entrepreneur relief, any wages that already carry the Zvw employer levy, and personal deductions.
6. Is the expat scheme (30% ruling) applied, and from when?

## Sources

The original 22 October source-read record below is retained as history. The current proof reuses the same applicable exact primary quotes from completed 22/26 November Dutch income-tax/payroll work; new or missing operative passages were read on 30 November. This is scoped evidence, not an assertion that every provision in each linked book was reviewed again.

| Source | URL | Read on |
|---|---|---|
| Wet financiering sociale verzekeringen, arts. 6, 8, 9, 10, 11, 16, 17, 20, 21 | https://wetten.overheid.nl/BWBR0017745/2026-01-01 | 2026-10-22 |
| Zorgverzekeringswet, arts. 43, 45 | https://wetten.overheid.nl/BWBR0018450/2026-01-01 | 2026-10-22 |
| Algemene Ouderdomswet, art. 6 | https://wetten.overheid.nl/BWBR0002221/ | 2026-10-22 |
| Wet langdurige zorg, art. 2.1.1 | https://wetten.overheid.nl/BWBR0035917/2026-01-01 | 2026-10-22 |
| Werkloosheidswet, art. 3 | https://wetten.overheid.nl/BWBR0004045/2026-01-01 | 2026-10-22 |
| Wet op de loonbelasting 1964, arts. 31(1)(f), 31a(2)(e) | https://wetten.overheid.nl/BWBR0002471/2026-01-01 | 2026-10-22 |
| Wet inkomstenbelasting 2001, art. 3.2 | https://wetten.overheid.nl/BWBR0011353/2026-01-01 | 2026-10-22 |
| Belastingdienst, Tarieven, bedragen en percentages loonheffingen 2026 (4th edition, 25 June 2026), tables 1, 9, 10, 11, 12 | https://download.belastingdienst.nl/belastingdienst/docs/bijlage-nieuwsbrief-loonheffingen-2026-lh2091b64fd.pdf | 2026-10-22 |
| Belastingdienst, Handboek Loonheffingen 2026 (March 2026), §§4.1, 7.5, 7.6.9, 13.1, 13.4, 13.5, 19.4.3, 19.4.8, 20.1, 20.2, 20.4, 22.1 | https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t61fd.pdf | 2026-10-22 |
| Belastingdienst, Aangifte loonheffingen 2026: tijdvakcodes, aangifte- en betaaldatums | https://download.belastingdienst.nl/belastingdienst/docs/tijdvakcodes-aangiftedatums-betaaldatums-lh2101t62fd.pdf | 2026-10-22 |
| Belastingdienst, Inkomensafhankelijke bijdrage Zorgverzekeringswet 2026, §§28.2.3, 28.2.4 | https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/inkomensafhankelijke_bijdrage_zorgverzekeringswet | 2026-10-22 |
| Belastingdienst, Heffingskortingen 2026, §§21.2, 21.3, 21.9 | https://www.belastingdienst.nl/wps/wcm/connect/fisin/fisin2026/heffingskortingen | 2026-10-22 |
| Belastingdienst, Box 1: uitleg en tarieven | https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/belastingdienst/prive/inkomstenbelasting/heffingskortingen_boxen_tarieven/boxen_en_tarieven/box_1/ | 2026-10-22 |
| Belastingdienst, Uitstel aanvragen voor de belastingaangifte 2025 | https://www.belastingdienst.nl/wps/wcm/connect/nl/belastingaangifte/content/ik-moet-aangifte-doen-maar-ik-wil-graag-uitstel-kan-dat | 2026-10-22 |
| Belastingdienst, Voorlopige aanslag aanvragen | https://www.belastingdienst.nl/wps/wcm/connect/nl/voorlopige-aanslag/content/waarom-zou-ik-een-voorlopige-aanslag-aanvragen | 2026-10-22 |
| Belastingdienst, Invorderingsrente | https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/invorderingsrente | 2026-10-22 |
| Belastingdienst, Overzicht percentages belastingrente | https://www.belastingdienst.nl/wps/wcm/connect/bldcontentnl/standaard_functies/prive/contact/rechten_en_plichten_bij_de_belastingdienst/belastingrente/overzicht_percentages_belastingrente | 2026-10-22 |
| SVB, U werkt als zelfstandige in meerdere EU-landen | https://www.svb.nl/nl/id/u-werkt-in-meerdere-landen/u-werkt-als-zelfstandige-in-meerdere-eu-landen | 2026-10-22 |
| Tweede Kamer, wetsvoorstel 36912 (Wet basisverzekering arbeidsongeschiktheid zelfstandigen) | https://www.tweedekamer.nl/kamerstukken/wetsvoorstellen/detail?qry=wetsvoorstel%3A36912&cfg=wetsvoorsteldetails | 2026-10-22 |
| Rijksoverheid, Plannen voor verplichte basisverzekering arbeidsongeschiktheid voor zelfstandigen | https://www.rijksoverheid.nl/themas/werk/hervormingen-arbeidsmarkt/meer-zekerheid-voor-werkenden/verplichte-arbeidsongeschiktheidsverzekering-voor-zelfstandigen | 2026-10-22 |

Not yet confirmed for use: the person-specific 2026 income-tax invitation/deadline, late income-tax-return fine, partial-year/AOW-transition premium and credit split, actual DGA classification, special registration/criminal penalties, complex payroll/voluntary-insurance cases and treaty-specific liabilities. These are explicit NON-USABLE HOLDS, not missing amounts to assume zero. Check this point with one of our partner accountants. The ordinary fully insured cases, contribution schedules and established deadlines above remain usable within their stated assumptions.

### Sources for the scoped corrections

| Source | What was read or reused | Read on |
|---|---|---|
| https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0017745/2026-01-01_0/xml/BWBR0017745_2026-01-01_0.xml | Wfsv arts.6,8–10,12,16–17,20–21: insurance/premium/base/exclusion/cumulative and credit conditions | 2026-11-30; unchanged art.8 assessment/cap quotes reused from 2026-11-22 |
| https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0018450/2026-01-01_0/xml/BWBR0018450_2026-01-01_0.xml | Zvw arts.42–43/45: distinct levy/contribution bases, final-levy and special exclusions, ceilings and recovery prohibition | 2026-11-30 |
| https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002221/2025-01-01_0/xml/BWBR0002221_2025-01-01_0.xml and https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002221/2026-07-01_0/xml/BWBR0002221_2026-07-01_0.xml | AOW arts.6/6a; official version metadata identifies January–June and July–December 2026 applications; same coverage clauses | 2026-11-30 |
| https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0035917/2026-01-01_0/xml/BWBR0035917_2026-01-01_0.xml and https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0004045/2026-01-01_0/xml/BWBR0004045_2026-01-01_0.xml | Wlz2.1.1 and WW3, including exclusions/extensions rather than headline-only tests | 2026-11-30 |
| https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0011353/2026-02-21_0/xml/BWBR0011353_2026-02-21_0.xml | IB3.2 and8.3–8.6 read for profit/credit allocation; unchanged 2026 credit/relief formulas reused from completed proof | 2026-11-22 / 2026-11-26 / 2026-11-30 |
| https://repository.officiele-overheidspublicaties.nl/bwb/BWBR0002471/2026-10-08_0/xml/BWBR0002471_2026-10-08_0.xml | LB31(1)(f)/31a(2)(e), only the genuine final-levy exclusion path; no expat entitlement certified | 2026-11-30 |
| https://download.belastingdienst.nl/belastingdienst/docs/handboek-loonheffingen-lh0221t63fd.pdf | October §7.4 Ufo and §13.1 actual return-period change procedure | 2026-11-30 |
| https://zoek.officielebekendmakingen.nl/stcrt-2023-20886.html | Published telework agreement arts.1–4/6 and explanatory text; strict less-than-50% boundary controls over summary wording | 2026-11-30 |
| https://www.svb.nl/nl/id/u-werkt-in-meerdere-landen/u-werkt-in-meerdere-eu-landen-voor-1-werkgever | Ordinary one-employer branch and notification | 2026-11-30 |
| https://www.svb.nl/nl/aow/aow-leeftijd/uw-aow-leeftijd | Actual established birth-date cohort and age | 2026-11-30 |
| https://www.uwv.nl/nl/verzekeren/vrijwillige-verzekering/verzekering-zw-wia-wao-ww | Voluntary ZW/WIA distinction for self-employed people; no eligibility award or premium calculation | 2026-11-30 |

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `nl-social-contributions` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/nl-social-contributions. If neither is available, confirm every figure against the official source pages cited above before relying on it.
