---
name: dk-payroll
description: "Danish payroll for 2026: ordinary A-income withholding, current tax cards, age-qualified AM-bidrag, ATP by hours, eIndkomst and conditional SMV/large deadlines, holiday pay, car and phone benefits, payslips and penalties. Uses independently established coverage, qualified pension arrangements and actual card facts. Household-help classification, owner-child tax/deduction and actual researcher election are not determined. Trigger phrases: lønkørsel, A-skat, am-bidrag, trækprocent, skattekort, eIndkomst, feriepenge, fri bil, Danish payroll."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/dk-payroll"
  jurisdiction: "DK"
  tax_year: "2026"
  last_updated: "2026-12-05"
---

# Denmark payroll: withholding, eIndkomst and holiday pay (2026)

This Guide covers what an employer in Denmark withholds from wages each month, what it reports to eIndkomst, and when it pays. It links to the other Denmark Guides and does not repeat them: `dk-income-tax` (the rates behind the trækprocent, the personal allowance, the employee's annual return and the self-employed), `dk-social-contributions` (employer contributions collected through Samlet Betaling, and social security for posted workers), `dk-corporate-tax` and `denmark-vat-return`.

Actual selected readings for this revision were completed on 4–5 December 2026. The source table identifies their editions. Apply the actual commencement and population conditions; a dated consolidation or rate table alone does not establish every later amendment or the taxpayer's facts.

## Who this applies to

- **Employers paying A-income.** KSL 43 covers monetary employment remuneration and the specifically designated payments. Under 46 the payer withholds at payment, including advances; the statutory six-month rule also applies where payment has not occurred within six months after final entitlement. Apply the actual category and statutory exemptions. Household-help classification and household reporting/withholding are not determined here: the former categorical B-income/no-report conclusion is withdrawn. Establish that specialised outcome independently.
- **Registration first.** Arrange employer registration and reporting access before the first run as practical workflow, not an independently established statutory registration deadline. Use the actual valid certificate and category. A bureau can report, but the employer remains responsible.
- **Foreign employers and work abroad.** KSL 44(b) excludes payment by a person without Danish hjemting subject to its actual PE, pension and approved maritime exceptions. Under 46(4), an A-income payer liable under KSL 2(1)(4) or SEL 2(1)(a) (the Danish-PE population), with home outside the EU in a country without EU-equivalent mutual assistance for collection and recovery, must pay through an authorised representative with Danish hjemting; the representative withholds. The tax authority may exempt a foreign employer from that representative duty where special circumstances justify it. Separately, 46(5) makes income A-income notwithstanding 44(b) when the person for whose account the income is paid has no Danish hjemting and payment is made through an authorised representative with Danish hjemting, who must withhold. A Danish VAT number alone does not settle wage withholding. The guidance distinguishes fully liable employees working abroad from employees not fully liable doing work abroad and preserves the Øresund/treaty rules. Establish those facts independently.
- **Young employees.** From 1 January 2026 the AM rate is 0% through 31 December of the income year the person turns 17. The 8% branch starts in the calendar year they turn 18, including before the birthday. For the exempt population continue field 13 reporting without an AM amount in field 16. The separate owner-child income-tax exemption and parent-deduction outcomes are not supplied; retain those facts for independent determination, separately from this AM age rule.
- **Not covered here.** DIS/seafarer treatment, actual researcher election, share-based pay, special termination-payment treatment, pension payouts, public-sector pre-paid payroll and working-spouse arrangements need their separate applicable method. These specialised topics do not replace ordinary withholding conditions.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| AM-bidrag (labour market contribution), employee, on the AM base | 8% | 2026 | https://www.retsinformation.dk/eli/lta/2020/121 |
| AM-bidrag age rule: 0% up to and including the year the employee turns 17 (first paid in the year they turn 18) | from income year 2026 | 2026 | https://www.retsinformation.dk/api/pdf/247917#page=2 (AMBL § 1, 2nd sentence) |
| Withholding with no tax card retrieved (no fradrag) | 55% of the A-income | 2026 | https://www.retsinformation.dk/eli/lta/2024/460 (KSL § 48(9), as renumbered for 2026 by Law 1648) |
| General personal allowance (personfradrag), full-year, fully liable population | DKK 54,100 (DKK 51,600 in 2025); actual card deduction controls payroll | 2026 | https://svmn.dk/tal-og-metode/satser/regulering-af-beloebsgraenser/beloebsgraenser-i-skattelovgivningen-der-reguleres-efter-personskattelovens-20-2025-2026 |
| ATP, monthly paid, private employer, at least 117 hours a month: employee / employer / total | DKK 99.00 / 198.00 / 297.00 | 2026 | https://www.borger.dk/pension-og-efterloen/ATP-Livslang-pension-oversigt/atp-bidraget/atp-satser-for-privat-virksomhed |
| ATP, monthly paid, 78 to under 117 hours | DKK 66.00 / 132.00 / 198.00 | 2026 | same |
| ATP, monthly paid, 39 to under 78 hours | DKK 33.00 / 66.00 / 99.00 | 2026 | same |
| ATP, monthly paid, under 39 hours | DKK 0 | 2026 | same |
| ATP, 14-day paid, at least 54 hours | DKK 52.20 / 104.40 / 156.60 | 2026 | https://www.retsinformation.dk/eli/lta/2023/1621 |
| ATP, 14-day paid, 36 to under 54 hours | DKK 34.80 / 69.60 / 104.40 | 2026 | same |
| ATP, 14-day paid, 18 to under 36 hours | DKK 17.40 / 34.80 / 52.20 | 2026 | same |
| ATP, 14-day paid, under 18 hours | DKK 0 | 2026 | same |
| ATP, weekly paid, at least 27 hours | DKK 26.10 / 52.20 / 78.30 | 2026 | same |
| ATP, weekly paid, 18 to under 27 hours | DKK 17.40 / 34.80 / 52.20 | 2026 | same |
| ATP, weekly paid, 9 to under 18 hours | DKK 8.70 / 17.40 / 26.10 | 2026 | same |
| ATP, weekly paid, under 9 hours | DKK 0 | 2026 | same |
| Casual workers, per hour | DKK 0.71 / 1.42 / 2.13 | 2026 | same |
| Unknown-hours conversion wage, men / women | DKK 258.69 / 233.62 per hour | 2026 | https://virk.dk/vejledning/atp/atp-arbejdsgiver/atp-satser/ |
| Large employer for deadlines: AM-bidrag over DKK 250,000 or A-tax over DKK 1 million in October 2024 to September 2025; otherwise small and medium (SMV) | as stated | 2026 | https://www.retsinformation.dk/eli/lta/2024/1040 (Opkrævningsloven § 2(6)) |
| Holiday entitlement | 5 weeks a year, earned at 2.08 days per month of employment | holiday year 1 Sep to 31 Aug | https://www.retsinformation.dk/eli/lta/2024/152 (Ferieloven §§ 4, 5) |
| Ferietillæg for employees with paid holiday | 1% of pay | 2026 | same (§ 16(1)) |
| Feriegodtgørelse for other employees | 12.5% of pay | 2026 | same (§ 16(2)) |
| Feriegodtgørelse a salaried employee may elect instead, before the holiday year | 12% | 2026 | same (§ 16(3)) |
| FerieKonto administration fee | DKK 4 once per employee/CPR in an actual reporting/correction month | 2026 | https://virk.dk/vejledning/feriepenge/fp-arbejdsgiver/ |
| Free car: share of the car's value (no split at DKK 300,000 from 2025) | 22.5% a year | 2026 | https://www.retsinformation.dk/eli/lta/2025/1500 (Ligningsloven § 16(4)) |
| Free car: minimum value of the car | DKK 160,000 | 2026 | same, and https://skat.dk/erhverv/ansatte-og-loen/personalegoder-naar-du-er-arbejdsgiver/fri-bil-til-dine-medarbejdere-firmabil |
| Free car: environmental supplement (miljøtillæg) | 7 x the annual periodic tax (700%) | 2026 | same |
| Free car: value after 36 months from first registration | 75% of the new-car price, not below DKK 160,000 | 2026 | same |
| Free phone (and data connection without access to the work network) | DKK 3,500 a year (DKK 3,300 in 2025); DKK 291.67 a month | 2026 | https://skat.dk/erhverv/ansatte-og-loen/personalegoder-naar-du-er-arbejdsgiver/fri-telefon-computer-og-internet-til-dine-ansatte ; https://info.skat.dk/data.aspx?oid=2395003 |
| Researcher and key-employee scheme (KSL § 48 F) | A-tax 27% of cash pay, plus AM-bidrag, for at most 84 months | 2026 | https://www.retsinformation.dk/eli/lta/2024/460 |
| Researcher and key-employee scheme: minimum monthly pay for key employees (KSL § 48 E(3) no. 3), plus ATP | DKK 65,400 (DKK 78,000 in 2025) | 2026 | https://info.skat.dk/data.aspx?oid=1977289 |
| Fee for each provisional estimate (foreløbig fastsættelse) when a month is not reported | DKK 1,400 | 2026 | https://skat.dk/erhverv/ansatte-og-loen/indberet-loen-eindkomst/saadan-indberetter-du-loen-eindkomst |
| Interest on late A-tax and AM-bidrag (Skattekonto) | 0.95% a month (basis rate 0.1% plus 0.85 points) | 2026 | https://skat.dk/en-us/businesses/payment-and-the-tax-account-skattekontoen/payments-to-your-tax-account and https://info.skat.dk/data.aspx?oid=2459995 |
| Published ATP-specific January–June interest rate; endpoint qualification below | 9.75% a year | 2026 | https://virk.dk/vejledning/atp/atp-arbejdsgiver/ |
| Interest on late ATP (Samlet Betaling), 1 July–31 December only | 10.00% a year | 2026 | https://virk.dk/vejledning/samlet-betaling/sb-arbejdsgiver/ |
| Interest on late holiday pay to FerieKonto | 1.5% per started month | 2026 | https://www.retsinformation.dk/eli/lta/2024/152 (§ 31(3)) |

The rates behind each employee's trækprocent (bottom-bracket, middle-bracket, municipal and church tax) are in `dk-income-tax`. The employer does not compute them: it applies the rate and monthly deduction on the employee's eSkattekort.

## The taxable base

**The current tax card.** Retrieve the current valid eSkattekort electronically. Hovedkort is used by one payer and has the period deduction; bikort has a rate without a deduction. Frikort permits the remaining exemption amount without A-tax, while the separate AM age/base rule still controls. Following Law 1648's 2026 insertion, period deductions are in KSL 48(4), frikort in 48(8), no-card 55% in 48(9), and the employee-requested higher rate in 48(10). The tax administration can revoke a card under new 48(3); use its current decision without adjudicating immigration entitlement.

**ATP coverage and hours.** The ordinary population is employees aged 16 or over working in Denmark and the specified Danish-employer postings, subject to ATP 2–3 and BEK 1621 §§ 6–7 foreign/social-system exceptions. Danish employer status alone does not establish overseas coverage. Count actual work and specified equivalent paid-absence periods; sickness and preventive pregnancy-examination absence count whether paid as wages or benefits. Monthly employees count holiday with current-employer pay/compensation, excluding compensation from a previous employer; weekly/fortnightly employees do not count holiday hours or public holidays. Count hours in the periods earned. Average a fixed rotation across its rotation; variable four-week/exceptional thirteen-week averaging applies only to equivalent hours within 4(2)–(4), not actual worked hours. Unknown-hour conversion applies only when hours cannot genuinely be determined. Casual workers have short completed employments within one week, typically day-to-day pay. Do not exceed a full period contribution or annual A-rate maximum for the same employee/employer. The employee pays one third, the employer two thirds.

**The withholding order each pay run.**

1. Establish the actual taxable payment/benefit category and independently qualified pension arrangement/provider. Start with contractual cash before employee deductions, plus applicable taxable noncash benefits.
2. Reconcile any gross package to cash and pensions. Subtract qualifying contributions only if included in that starting figure, once. Deduct an employee pension withheld from cash once; do not subtract an employer pension paid on top from cash already excluding it. Deduct employee ATP. Field 13 reflects those qualifying included deductions; report pension shares in 147/148 under their actual categories. A payment, field entry or written plan alone does not prove PBL 19 qualification.
3. Apply salary AM at 8%, or 0% for the actual age-exempt population. Apply AMBL 2–3 remuneration/benefit/exclusion conditions. Do not charge the separate pension-provider AM base again as salary. For 49A(3)(1) payments the domestic pension fund/insurer/bank normally calculates under 49D; for 49D(4)'s Danish-approved foreign EU/EEA arrangement the employer/former employer/public authority calculates. Treaty-excluded foreign 49A(3)(5) payments follow 49B's employer rule.
4. Apply A-tax to A-income after AM, less the actual available period deduction where applicable. Do not create negative withholding from a deduction. Use the actual frikort/no-card branches.
5. Cash net is cash remuneration less employee ATP, employee pension actually deducted from cash, salary AM and A-tax. Noncash benefits enter tax bases but do not add cash. If remuneration consists solely of benefits and no cash is available, the reporting guidance does not permit withholding from nonexistent cash; follow its benefits-only/nil-return instructions rather than inventing wages.

A permitted rounding method: round the AM base and the A-tax base down to a multiple of DKK 10, and round the AM-bidrag and A-tax up to whole kroner. If used, show all four figures without øre on the payslip ([JV A.B.4.1.1.2.6](https://info.skat.dk/data.aspx?oid=2292833)). The worked examples below do not round.

**What is in the AM base.** Apply the actual AMBL 2 remuneration/specified-benefit populations subject to 3 exclusions; not every benefit or pension payout is an AM-liable wage. Holiday pay and supplements enter their actual base and age branch. Qualifying PBL 19 employer contributions and the relevant 49A population have the separate payer allocation above. These rules do not themselves establish plan qualification or treaty entitlement.

**Free car (Ligningsloven § 16(4)).** Annual value is 22.5% of qualifying value, minimum DKK 160,000, plus seven times qualifying annual periodic tax. Exclude diesel equalisation tax and the private-use supplement. For acquisition within three years of first registration, use the applicable new price for 36 months including the first-registration month, with legally required recalculation where applicable; afterward use 75%, subject to the minimum. Acquisition after three years uses purchase price plus repair costs. Leasing requires its actual valuation/recalculation, not any invoice value. Whole months without private availability reduce value. Reduce for qualifying employee payment to the employer for use, not private fuel purchases. Special business-only/day-pass treatment or a charger transfer needs its separate actual conditions, including the charger's six-month condition. Ordinary employee field 19 is included in 13; director/shareholder distributions use their actual category. The original DKK 300,000/660 example below keeps its conditional valuation premises ([car guidance](https://skat.dk/erhverv/ansatte-og-loen/personalegoder-naar-du-er-arbejdsgiver/fri-bil-til-dine-medarbejdere-firmabil); [reporting](https://info.skat.dk/data.aspx?oid=2395003)).

**Free phone and internet (Ligningsloven § 16(12)).** The 2026 annual value is DKK 3,500, once for phone/private internet, with monthly field 20 value DKK 291.67 in field 13. Whole months without availability reduce it. On joining/leaving, the reporting minimum is 1/12 annually for monthly employees or 4/52 for weekly/fortnightly employees; a normal fortnight uses 2/52. Each employer reports its provided benefit; the annual assessment makes any multi-payer adjustment. A work-only phone needs the declaration and employer control; work-network internet has the separate exception, as does ordinary private use of a work computer. Both spouses must be taxed on the benefit and live together at year end, with combined pre-reduction value at least DKK 4,600, for 25% each. Employers report full amounts; the annual assessment alone applies the reduction ([reporting](https://info.skat.dk/data.aspx?oid=2395003); [phone guidance](https://skat.dk/erhverv/ansatte-og-loen/personalegoder-naar-du-er-arbejdsgiver/fri-telefon-computer-og-internet-til-dine-ansatte)).

**Holiday pay (Ferieloven, LBK nr. 152 of 20 February 2024).**

- The holiday year runs 1 September to 31 August. A complete qualifying month earns 2.08 days; a partial month earns 0.07 day per employment day capped at 2.08. Where no full or partial pay is due, the ordinary earning rule excludes sickness, maternity/other leave and collectively agreed sent-home periods; strike/lockout periods do not earn paid holiday. Sickness compensation has the separate 5(3)–(4)/20 conditions and is not calculated here. Annual entitlement is 25 days, taken from 1 September of the same holiday year to 31 December after it ends (§§ 4 to 6).
- **Salaried employees with paid holiday** (taken on monthly or longer, with full pay on public holidays and sick days) get normal pay during holiday plus a ferietillæg of 1% of pay (§ 16(1)). If the normal daily or weekly hours or work scope changes, within the employment-terms notification duty, holiday salary is proportional to the normal hours or work scope when the holiday was earned (§ 17(2)). The ferietillæg is paid either when the holiday starts, or with May pay for September to May and with August pay for the rest (§ 18). The employer does not report holiday pay for continuing salaried staff to eIndkomst; only on leaving ([skat.dk, Indberet feriepenge](https://skat.dk/erhverv/ansatte-og-loen/indberet-loen-eindkomst/indberet-feriepenge)).
- **Other employees, mainly hourly paid,** get feriegodtgørelse of 12.5% of pay (§ 16(2)). It is calculated on all taxable pay and benefits the employee does not keep during holiday, plus the employee's contributions to pension arrangements within Part I of the Pensions Taxation Act, AM-bidrag, and employee investment companies under LL § 7 N (§ 19(1) and (2)). It is not calculated on holiday compensation, salary during holiday or the supplement itself (§ 19(4)); commission loss has its special condition. A qualifying paid-holiday employee may elect 12% compensation instead before the holiday year (§ 16(3)).
- **FerieKonto.** Feriegodtgørelse is reported to eIndkomst and paid to FerieKonto (§ 31(1) and (2)), unless the actual collective-agreement/fund/guarantee arrangement meets § 3(4)–(5), including a guarantee per covered employee for at least one year of holiday pay net of tax and AM. Extension to employees outside that collective agreement requires the guarantor decision, written individual notice of coverage/terms and notice to the relevant unions; where several arrangements exist, the largest covered arrangement controls that extension. Employer self-payment is not an unrestricted election. Holiday pay that FerieKonto or a holiday fund will pay out is taxed when earned: the employer withholds AM-bidrag and A-tax and pays over the net amount. Holiday pay the employer pays out itself is taxed only when paid, so nothing is withheld when it is earned ([eIndkomst reporting guide 8.3.1](https://info.skat.dk/data.aspx?oid=2287085)).
- **A salaried employee who leaves.** Report the untaken days and holiday pay in the leaving month. If FerieKonto pays it out, report the net amount after AM-bidrag and A-tax and tax it in the leaving month. If the employer pays it out, report gross and tax it on payment ([skat.dk, Indberet feriepenge](https://skat.dk/erhverv/ansatte-og-loen/indberet-loen-eindkomst/indberet-feriepenge)).

For earned hourly compensation use the actual net FerieKonto/feriekasse route: fields 13/15/16, zero hours in 200, net compensation 202, days 203 and payer 209 as applicable. The gross employer/administrator route uses 198/203/209 and is not taxed at earning. The AM age exception still controls.

FerieKonto charges once per employee/CPR per month with a report or correction, including a correction of an earlier month and multiple reports in the same month. It bills quarterly, with no ordinary reassessment but special manual correction on request. The 4kr rate applies to 2026 under 1448; 1107 starts 30 December 2026 and separately prints 4kr for 2027.

**Employer contributions.** On top of cash pay, the employer pays its actual ATP share (DKK 198 only for a covered full monthly A-rate employee) and the other statutory contributions collected through Samlet Betaling. Those are in `dk-social-contributions`.

**Payslip.** The Danish company-owner start-up page requires a payslip each time the company pays its owner salary, listing employer name/address/CVR-or-SE, employee name/address/CPR, pay period, pay and card-based A-tax/AM withheld. The ordinary English employer page recommends monthly payslips and hours, pension/ATP, benefits, holiday, card, net-pay, date and year-to-date information. Use that practical record checklist. These differently scoped pages do not establish a universal statutory monthly payslip duty for every employer.

## Deadlines and filing

| What | When | To whom | Source |
|---|---|---|---|
| Employer setup workflow | Arrange registration/access before the first run; use actual valid registration, not an inferred statutory deadline | virk.dk | skat.dk, Hiring your first employee |
| Retrieve each employee's eSkattekort | Before the first payment to them | Skattestyrelsen (electronic) | KSL § 48(1) |
| Withhold ATP, AM-bidrag and A-tax | At each payment, including advances and on-account pay | Kept by the employer | KSL § 46(2); skat.dk, Sådan indberetter du løn |
| eIndkomst report and payment, SMV, 2026 periods | The 10th of the following month: 10 Feb, 10 Mar, 10 Apr, 11 May, 10 Jun, 10 Jul, 10 Aug, 10 Sep, 12 Oct, 10 Nov, 10 Dec; December 2026 is due 18 January 2027 | Skattestyrelsen (Skattekonto) | skat.dk, Frister: A-skat og am-bidrag |
| eIndkomst report and payment, large employer ("fremrykket betaling"), 2026 periods | The last banking day of the same month: 30 Jan, 27 Feb, 31 Mar, 30 Apr, 29 May, 30 Jun, 31 Jul, 31 Aug, 30 Sep, 30 Oct, 30 Nov, 30 Dec | Skattestyrelsen | same |
| Size check | Each November, on A-tax and AM-bidrag for October of the previous year to September of the current year; the new status applies from 1 January and is notified through Virk | Skattestyrelsen | Opkrævningsloven § 2(6); skat.dk, Frister |
| Nil return (nulangivelse) | Every month with no pay, including a month the employer registered mid-month | eIndkomst | skat.dk, Sådan indberetter du løn |
| What eIndkomst holds per employee | Pay period and payment date; hours (field 200), AM-liable A-income (13), A-tax (15), AM-bidrag (16), total ATP (46), employer-administered pension (147, 148), holiday pay, benefits; for an employee living abroad, name, address, country, birth date and TIN | eIndkomst | same |
| ATP report | Income-register employers report monthly total ATP in eIndkomst; distinct non-register employers report quarterly by 10 Apr/10 Jul/10 Oct/17 Jan unless ATP extends it | eIndkomst/ATP | BEK 1621 §§ 8–9 |
| ATP payment (billed quarterly by Samlet Betaling) | Q1 due 1 July, Q2 1 October, Q3 1 January, Q4 1 April; next banking day if closed. Invoice cutoffs 31 May/31 Aug/30 Nov/28 Feb do not replace monthly reporting. Separately paid ATP is excluded from the common invoice | Samlet Betaling | same |
| Holiday pay for hourly paid staff to FerieKonto | Pay period ending by the 15th: last day of that month; ending on the 16th or later: the 15th of the next month (earlier banking day if on a weekend or holiday) | eIndkomst and FerieKonto | virk.dk, Feriepenge arbejdsgiver |
| Holiday pay for a leaving salaried employee | Last banking day of the leaving month | eIndkomst and FerieKonto | same |
| Holiday pay not drawn by the end of the holiday-taking period, to Arbejdsmarkedets Feriefond (or a private holiday fund) | By 15 November after that period ends, only unclaimed/unpaid holiday amounts not paid under 23–25/26(1) or transferred under 21–22, subject to 34/35(7); a private fund requires its collective-guarantee gateway | Feriefond | Ferieloven § 34(3) |

OPK 2 distinguishes the first-of-next-month due date from the SMV tenth/January seventeenth final-payment rule and bank-day roll; the actual table supplies the rolled dates. The large test uses combined reported/provisionally assessed reference-period amounts, statutory multiple-SE aggregation and the regions/municipalities exclusion. Use actual authority classification. Public authorities have their own dates ([skat.dk, Frister](https://skat.dk/erhverv/ansatte-og-loen/frister-ansatte-og-loen)). A payroll bureau or accountant may report for the employer, but the employer stays responsible ([skat.dk, Hiring your first employee](https://skat.dk/en-us/businesses/employees-and-pay/hiring-your-first-employee)). Pay is reported for the right pay period, which is not always a calendar month: many hourly staff run from the 20th to the 19th ([skat.dk, Sådan indberetter du løn](https://skat.dk/erhverv/ansatte-og-loen/indberet-loen-eindkomst/saadan-indberetter-du-loen-eindkomst)).

For foreign-resident identification use the actual name, address, country, sex, birth date and residence-country TIN, even with a CPR. A genuinely unknown TIN may be empty initially and corrected later; do not invent it or assume universal rejection. Correct amounts in the original period, with the applicable prior-year 15 February withholding-field distinction and actual employee repayment.

Tax-account payments cannot be earmarked: the oldest open entries not under collection are paid first, then collection debt. For bank payment use the actual deadline or no sooner than five working days before, subject to positive-balance/other-debt and payment-method conditions; an early excess can be returned. Payment is timely when withdrawn by the deadline under bank terms. Supplier Service approval has a 4pm preceding-banking-day condition. No live filing/payment availability is asserted.

## Penalties and interest

| What | Amount | Source |
|---|---|---|
| Month not reported (no report and no nil return) | Skattestyrelsen sets a provisional estimate: the previous three-period average (the guidance permits zero when the mean is below DKK 1,000), or DKK 7,000 A-tax and DKK 1,000 AM-bidrag for a new employer. One DKK 1,400 fee per actual decision/period for decisions from 1 February 2025, including both taxes fixed together; actual tax/interest conditions remain separate | skat.dk, Sådan indberetter du løn |
| Four consecutive provisional assessments for the same registration | Cancellation requires statutory notice, 14-day cure/missing-report and Digital Post/registered-letter/personal-owner addressee conditions; not automatic after four missed months | OPK 4; Law 1694 |
| Not reporting at all | Under 12(4), amounts can be retained for missing ended-period declarations/withheld-amount reports or late SKL2 information; the relevant tax/interest offsets and actual net-credit condition also apply. A criminal case needs the separate statutory offence conditions | same |
| A-tax and AM-bidrag paid late, or a correction that adds tax | Interest at 0.95% a month in 2026, calculated daily, from the original deadline. Actual corrections retain the original due date; no separate historical-grace result supplied | skat.dk, Payments to your tax account; skat.dk, Sådan betaler du A-skat og am-bidrag; JV A.B.4.7.2 |
| Tax not withheld, or withheld too low | The employer is liable for the shortfall unless it shows it was not negligent | KSL § 69(1) |
| Tax withheld but not paid over | The employer is liable for the amount withheld | KSL § 69(2) |
| Failing to withhold A-tax or AM-bidrag, intentionally or through gross negligence | Fine; the statute sets no fixed amount. With intent to evade tax or other aggravating circumstances, up to 1 year 6 months in prison | KSL § 74(1) no. 1 and § 74(2) |
| Reminder fee on an unpaid tax account balance | DKK 65; DKK 160 from 14 September 2026 | skat.dk, Payments to your tax account |
| ATP paid late | The ATP employer page publishes 9.75% a year for its January–June 2026 interval. The separate Samlet Betaling page publishes 10.00% for 1 July–31 December 2026. Interest runs from the payment deadline until payment is received; the endpoint qualification below controls any boundary-dependent charge | https://virk.dk/vejledning/atp/atp-arbejdsgiver/ ; https://virk.dk/vejledning/samlet-betaling/sb-arbejdsgiver/ |
| Holiday pay paid late to FerieKonto | Interest of 1.5% per started month from the due date | Ferieloven § 31(3) |

The 9.75% entry is an ATP-specific published rate reference. Its source’s exact period-end date requires clarification before a calculation that depends on that boundary; this Guide supplies no replacement endpoint, day-count convention or assessed interest amount. Keep the separate H2 Samlet rate within its stated interval.

Tax-account interest is daily calculated and monthly booked on principal plus fees, without interest on interest, and is not deductible. Only after registered business cessation is that portion of a debit at most DKK 200 outside interest. This is not an annual residual-tax surcharge. OPK 8 permits discretionary special-circumstances remission within its actual population and delegates further rules in 8(5); holiday-law 31(3) has its own discretion. No actual waiver is awarded.

A reminder concerns the whole debit above DKK 5,000. Before 14 September 2026 the specified ceased-business/estate exception used strictly more than DKK 200 and less than DKK 5,000. From that date the exceptions include ceased businesses, part-under-collection balances and specified property-tax estates above DKK 200. The corporate residual-tax/SKL 73 same-year bundle has its own amendment application limits. Apply actual cure/collection conditions; 65/160 kroner is not an automatic next-day charge or client enforcement result.

## Cross-border points

- **Employees living abroad.** Apply the actual identification/correction rules above. CPR/address alone does not establish tax liability.
- **Foreign employer.** Apply the actual 44/46 and representative gateways above; residence/source/treaty treatment remains independently established. Labour supplied from a foreign business has the separate hiring-out category, not a universal PE-or-representative shortcut.
- **Hiring out of labour (arbejdsudleje).** For the independently established KSL 2(1)(3) population, 48B supplies the 30% gross-income rule. Apply the actual AM base separately; this reference does not decide employment, hiring-out or treaty eligibility from a contract label.
- **Researcher and key-employee scheme.** The 27%/84-month reference applies only to an independently established valid 48E/F election and covered remuneration. Establish the employer/tax gateway, prior ten-year tax history, prior five-year management/control/influence restriction and actual exceptions. For a fully liable treaty-Danish-resident person, the overseas transfer of taxing rights for more than 30 workdays in the same year has the stated ERIC exception. Approved researchers may be outside the wage test; approval is not assumed. For other qualifying key employees the 2026 guaranteed average contractual monthly wage is DKK 65,400 before AM/compulsory foreign social contributions, plus ATP. Apply qualifying cash/A-income benefits, calendar-year averaging, contractual guarantee/bonus vesting and maternity exceptions; excluded employer pension, board/lodging, holiday supplement, store-bededag supplement and special holiday days do not satisfy the minimum. A discretionary year-end top-up does not cure a missing guarantee. The no-deduction rule has 48F(3)'s proportionate documented compulsory-foreign-social-contribution exception. Periods aggregate to 84 months; new employment within one month has a separate continuation condition. Actual election, researcher approval, historic exceptions and personal other-income/loss returns are not executed here.
- **Social security.** Obtain the competent posted/multi-country determination and any A1; Danish employment alone does not prove cover. ATP 6–7 preserves its actual social-system, treaty and short-stay exceptions. The separate topic remains in dk-social-contributions.
- **Treaty and residence questions** for the employee: `dk-income-tax`.

## Worked examples

### Example 1: salaried employee, DKK 40,000 a month, hovedkort

A full-time salaried employee of a private company works more than 117 hours a month and earns DKK 40,000 gross a month. There is no pension scheme and no benefit. The employer has retrieved the hovedkort. The card shows a trækprocent of 37% and a monthly deduction of DKK 4,508. These are the card's own numbers for this employee; the employer does not derive them.

The unchanged arithmetic below requires independently established AM taxable age and ordinary ATP coverage for the full qualifying month; no date of birth or coverage determination is supplied. The 1% holiday result additionally needs full public-holiday and sick pay under 16(1); full-month earning needs the statutory paid-period conditions. Step 6's date applies only if this is the January 2026 period and the actual category is SMV. Original decimal values are unrounded workpapers, not certified submitted fields, cash withheld or an actual payment. Apply the chosen lawful reporting/rounding method separately. DKK 40,198 excludes other applicable employer contributions.

1. ATP: DKK 99 from the employee, DKK 198 from the employer.
2. AM base: DKK 40,000 less DKK 99 = DKK 39,901. AM-bidrag at 8% = DKK 3,192.08.
3. A-income after AM-bidrag: DKK 39,901 less DKK 3,192.08 = DKK 36,708.92. Less the monthly deduction of DKK 4,508 = DKK 32,200.92.
4. A-tax at 37% = DKK 11,914.34.
5. Net pay: DKK 40,000 less DKK 99, DKK 3,192.08 and DKK 11,914.34 = DKK 24,794.58.
6. The employer reports field 13 (DKK 39,901), 15 (DKK 11,914.34), 16 (DKK 3,192.08) and 46 (total ATP DKK 297) by 10 February 2026 if it is an SMV, and pays A-tax and AM-bidrag by the same date. ATP goes in the quarterly Samlet Betaling bill.
7. Holiday: the employee earns 2.08 days for the month. The 1% ferietillæg on the year's pay is paid in May and August, or as each holiday starts.

```oa-check
name: Salaried employee, DKK 40,000 a month, hovedkort (2026)
inputs:
  gross: 40000
  atp_employee: 99
  atp_employer: 198
  monthly_deduction: 4508
  rate_pct: 37
steps:
  - am_base: gross - atp_employee
  - am_bidrag: am_base * 0.08
  - after_am: am_base - am_bidrag
  - tax_base: after_am - monthly_deduction
  - a_tax: round(tax_base * rate_pct / 100, 2)
  - net_pay: gross - atp_employee - am_bidrag - a_tax
  - atp_total: atp_employee + atp_employer
  - employer_cost_before_other_contributions: gross + atp_employer
expected:
  am_base: 39901.00
  am_bidrag: 3192.08
  after_am: 36708.92
  tax_base: 32200.92
  a_tax: 11914.34
  net_pay: 24794.58
  atp_total: 297.00
  employer_cost_before_other_contributions: 40198.00
```

### Example 2: free car and free phone on top of DKK 50,000

A full-time salaried employee earns DKK 50,000 a month in cash. The employee has a company car that may be used privately and a free phone. The car cost DKK 300,000 new, is under 36 months old, and has a green owner tax of DKK 660 a year. The hovedkort shows 38% and a monthly deduction of DKK 4,508.

The unchanged arithmetic requires independently established AM age, ATP coverage, valid card, whole-period benefit availability and valuation. DKK 300,000 must be the applicable new/recalculated tax price and DKK 660 the qualifying periodic tax excluding excluded charges; purchase cost/age alone do not prove that. The phone amount assumes a complete monthly availability period without entry/exit or whole-month reduction; annual multi-payer/spouse adjustments are not employer discounts. Original facts do not establish those extra predicates or an employee-payment deduction. Results and comparison are conditional unrounded workpapers, not a certified actual net payment or filing.

1. Free car: 22.5% of DKK 300,000 = DKK 67,500, plus 7 x DKK 660 = DKK 4,620, so DKK 72,120 a year, DKK 6,010 a month.
2. Free phone: DKK 3,500 / 12 = DKK 291.67 a month.
3. AM base: DKK 50,000 less ATP of DKK 99, plus DKK 6,010 and DKK 291.67 = DKK 56,202.67. AM-bidrag at 8% = DKK 4,496.21.
4. A-income after AM-bidrag: DKK 51,706.46. Less DKK 4,508 = DKK 47,198.46. A-tax at 38% = DKK 17,935.41.
5. The benefits are not paid in cash, so the tax on them comes out of the DKK 50,000. Net cash pay: DKK 50,000 less DKK 99, DKK 4,496.21 and DKK 17,935.41 = DKK 27,469.38.
6. Without the benefits, AM-bidrag would be DKK 3,992.08 and A-tax DKK 15,732.35. So the car and phone cost the employee DKK 2,707.19 a month in withholding.

```oa-check
name: Free car (DKK 300,000) and free phone on DKK 50,000 a month (2026)
inputs:
  cash_pay: 50000
  atp_employee: 99
  car_value: 300000
  periodic_tax: 660
  phone_year: 3500
  monthly_deduction: 4508
  rate_pct: 38
steps:
  - car_year: car_value * 0.225 + periodic_tax * 7
  - car_month: car_year / 12
  - phone_month: phone_year / 12
  - am_base: cash_pay - atp_employee + car_month + phone_month
  - am_bidrag: round(am_base * 0.08, 2)
  - after_am: am_base - am_bidrag
  - a_tax: round((after_am - monthly_deduction) * rate_pct / 100, 2)
  - net_cash: cash_pay - atp_employee - am_bidrag - a_tax
  - am_no_benefits: (cash_pay - atp_employee) * 0.08
  - tax_no_benefits: round((cash_pay - atp_employee - am_no_benefits - monthly_deduction) * rate_pct / 100, 2)
  - benefit_cost: am_bidrag + a_tax - am_no_benefits - tax_no_benefits
expected:
  car_year: 72120.00
  car_month: 6010.00
  phone_month: 291.67
  am_base: 56202.67
  am_bidrag: 4496.21
  a_tax: 17935.41
  net_cash: 27469.38
  tax_no_benefits: 15732.35
  benefit_cost: 2707.19
```

## Ask the client first

1. Is the business registered as an employer, and is it an SMV or a large employer on its registration certificate? (Deadlines: the 10th of the next month or the last banking day of the month.)
2. For each employee: salaried with paid holiday, or hourly paid? Hours a month? (Ferietillæg or 12.5% feriegodtgørelse through FerieKonto; the ATP band.)
3. Has each employee's eSkattekort been retrieved, and is it a hovedkort, bikort or frikort? (Without one, withhold 55%.)
4. Reconcile cash, employee deductions and employer pension paid on top; independently establish qualified plan/provider and statutory payer. Identify actual benefit category, availability, valuation/recalculation, join/exit dates and employee payments.
5. Obtain date of birth for the proved AM year-17/year-18 rule. Separately record household-help or related-child facts: classification, income-tax and deduction outcomes need independent determination here.
6. Anyone living abroad, posted in or out, or hired from abroad, or anyone who may qualify for the 27% researcher scheme?

## Sources

Actual selected reading dates and editions follow; these are not whole-law or live-system certifications. Apply the stated population and commencement limits.

| Source | URL | Read on |
|---|---|---|
| Kildeskatteloven, LBK nr. 460 of 3 May 2024 (§§ 43 to 49 D, 48 B, 48 E, 48 F, 69, 74) | https://www.retsinformation.dk/eli/lta/2024/460 | 2026-12-04 |
| Arbejdsmarkedsbidragsloven, LBK nr. 121 of 7 February 2020 (§§ 1 to 3) | https://www.retsinformation.dk/eli/lta/2020/121 | 2026-12-04 |
| Lov nr. 96 of 4 February 2025 (young people exempt from AM-bidrag from 2026; AMBL § 1, 2nd sentence) | https://www.retsinformation.dk/api/pdf/247917#page=2 | 2026-12-04 |
| Opkrævningsloven, LBK nr. 1040 of 13 September 2024 (§ 2(5) and (6): due dates and the large-employer test) | https://www.retsinformation.dk/eli/lta/2024/1040 | 2026-12-04 |
| Ferieloven, LBK nr. 152 of 20 February 2024 (§§ 3, 4 to 6, 16 to 19, 31, 34) | https://www.retsinformation.dk/eli/lta/2024/152 | 2026-12-04 |
| Ligningsloven, LBK nr. 1500 of 24 November 2025 (§ 16(4) free car, § 16(12) free phone) | https://www.retsinformation.dk/eli/lta/2025/1500 | 2026-12-04 |
| Read for the points the body cites to it: Skattestyrelsen, Frister: A-skat og am-bidrag (2026 deadline tables) | https://skat.dk/erhverv/ansatte-og-loen/frister-ansatte-og-loen | 2026-12-04 |
| Read for Fee for each provisional estimate (foreløbig fastsættelse) when a month is not reported: Skattestyrelsen, Sådan indberetter du løn (eIndkomst fields, nil return, DKK 1,400 fee, SMV test) | https://skat.dk/erhverv/ansatte-og-loen/indberet-loen-eindkomst/saadan-indberetter-du-loen-eindkomst | 2026-12-04 |
| Read for the points the body cites to it: Skattestyrelsen, Skat af ansattes løn (2026 youth AM-bidrag rule, foreign employers) | https://skat.dk/erhverv/ansatte-og-loen/indberet-loen-eindkomst/skat-af-ansattes-loen | 2026-12-04 |
| Read for the points the body cites to it: Skattestyrelsen, Sådan betaler du A-skat og am-bidrag (interest from the original deadline) | https://skat.dk/erhverv/ansatte-og-loen/indberet-loen-eindkomst/saadan-betaler-du-a-skat-og-am-bidrag | 2026-12-04 |
| Read for the points the body cites to it: Skattestyrelsen, Indberet feriepenge | https://skat.dk/erhverv/ansatte-og-loen/indberet-loen-eindkomst/indberet-feriepenge | 2026-12-04 |
| Read for Free car: minimum value of the car: Skattestyrelsen, Fri bil til dine medarbejdere (2026 rates and example) | https://skat.dk/erhverv/ansatte-og-loen/personalegoder-naar-du-er-arbejdsgiver/fri-bil-til-dine-medarbejdere-firmabil | 2026-12-04 |
| Read for Free phone (and data connection without access to the work network): Skattestyrelsen, Fri telefon, computer og internet (DKK 3,500 for 2026) | https://skat.dk/erhverv/ansatte-og-loen/personalegoder-naar-du-er-arbejdsgiver/fri-telefon-computer-og-internet-til-dine-ansatte | 2026-12-04 |
| Read for General personal allowance (personfradrag), full-year, fully liable population: Skattestyrelsen, The Danish tax card (personal allowance DKK 54,100) | https://skat.dk/en-us/individuals/tax-card | 2026-12-04 |
| Read for the points the body cites to it: Skattestyrelsen, Hiring your first employee (registration, payslip items) | https://skat.dk/en-us/businesses/employees-and-pay/hiring-your-first-employee | 2026-12-04 |
| Read for the points the body cites to it: Skattestyrelsen, Start-up guide: Lav en lønseddel | https://skat.dk/erhverv/guides-og-webinarer-til-start-ups/start-up-med-skat/for-selskaber/ansatte/del-2-lav-en-loenseddel-og-bogfoer-loennen | 2026-12-04 |
| Read for Interest on late A-tax and AM-bidrag (Skattekonto): Skattestyrelsen, Payments to your tax account (0.95% a month in 2026; reminder fee DKK 160 from 14 September 2026) | https://skat.dk/en-us/businesses/payment-and-the-tax-account-skattekontoen/payments-to-your-tax-account | 2026-12-04 |
| SKM notice: rate under opkrævningsloven § 7(2) for 2026 (0.1%) | https://info.skat.dk/data.aspx?oid=2459995 | 2026-12-04 |
| Read for the points the body cites to it: Den juridiske vejledning A.B.4.1.1.2.6 (rounding) | https://info.skat.dk/data.aspx?oid=2292833 | 2026-12-04 |
| Read for the points the body cites to it: eIndkomst reporting guide 8.3.1 (holiday pay for hourly staff, taxed when earned) | https://info.skat.dk/data.aspx?oid=2287085 | 2026-12-04 |
| Read for the points the body cites to it: eIndkomst reporting guide 8.2 (field 13 after ATP and employer-administered pension; fields 147 and 148) | https://info.skat.dk/data.aspx?oid=2233519 | 2026-12-04 |
| Read for the points the body cites to it: eIndkomst reporting guide 8.4.1 (field 19 free car, field 20 free phone, couple's threshold DKK 4,600) | https://info.skat.dk/data.aspx?oid=2395003 | 2026-12-04 |
| Read for Researcher and key-employee scheme: minimum monthly pay for key employees (KSL § 48 E(3) no. 3), plus ATP: Den juridiske vejledning C.F.6.1.4 (researcher scheme minimum pay DKK 65,400 for 2026) | https://info.skat.dk/data.aspx?oid=1977289 | 2026-12-04 |
| Read for ATP, monthly paid, private employer, at least 117 hours a month: employee / employer / total: borger.dk, ATP-satser for 2026 i privat virksomhed | https://www.borger.dk/pension-og-efterloen/ATP-Livslang-pension-oversigt/atp-bidraget/atp-satser-for-privat-virksomhed | 2026-12-04 |
| Read for ATP-specific published interest and its endpoint qualification: virk.dk, ATP Livslang Pension: arbejdsgiver (conditions, quarterly deadlines, interest) | https://virk.dk/vejledning/atp/atp-arbejdsgiver/ | 2026-12-04; 2026-12-05 interest only |
| Read for FerieKonto administration fee: virk.dk, Feriepenge: arbejdsgiver (FerieKonto deadlines, DKK 4 fee) | https://virk.dk/vejledning/feriepenge/fp-arbejdsgiver/ | 2026-12-04 |
| 2026 KSL taxcard/registration amendment and effect | https://www.retsinformation.dk/eli/lta/2025/1648 | 2026-12-04 |
| Researcher threshold and effect | https://www.retsinformation.dk/eli/lta/2024/1691#P6 | 2026-12-04 |
| OPK notice/reminder/interest amendments and actual commencement | https://www.retsinformation.dk/eli/lta/2024/1694#P1; https://www.retsinformation.dk/eli/lta/2025/1783; https://www.retsinformation.dk/eli/lta/2025/1793 | 2026-12-04 |
| Provisional assessment1400/effect and reminder160/effect | https://www.retsinformation.dk/eli/lta/2025/16#P1; https://www.retsinformation.dk/eli/lta/2026/763#P1 | 2026-12-04 |
| Holiday reporting/payment and fee populations/effects | https://www.retsinformation.dk/eli/lta/2024/1054; https://www.retsinformation.dk/eli/lta/2025/1448; https://www.retsinformation.dk/eli/lta/2026/1107 | 2026-12-04 |
| Unified allowance and actual2025/2026 indexed parameters | https://www.retsinformation.dk/eli/lta/2023/1564#P1; https://svmn.dk/tal-og-metode/satser/regulering-af-beloebsgraenser/beloebsgraenser-i-skattelovgivningen-der-reguleres-efter-personskattelovens-20-2025-2026 | 2026-12-04 |
| Actual AM salary deduction order,not plan qualification | https://skat.dk/borger/am-bidrag | 2026-12-04 |
| Actual ATP population,period/hour/reporting/fullAnnex1 and commoncollection conditions | https://www.retsinformation.dk/eli/lta/2026/976; https://www.retsinformation.dk/eli/lta/2023/1621; https://www.retsinformation.dk/eli/lta/2023/1622 | 2026-12-05 |
| Actual2026ATPperiod/conversionrates and SamletH2interest | https://virk.dk/vejledning/atp/atp-arbejdsgiver/atp-satser/; https://virk.dk/vejledning/samlet-betaling/sb-arbejdsgiver/ | 2026-12-04 |

Not yet confirmed: household-help B/no-report classification, owner-child tax exemption/parent deduction, PBL19 plan qualification, a universal statutory monthly payslip duty, a boundary-dependent calculation using the published January–June 2026 ATP interest endpoint, individual treaty/social coverage and a valid researcher election are not supplied. Preserve those facts for independent determination before executing those specific outcomes; the ordinary qualified payroll method remains usable on its stated inputs.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-05. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `dk-payroll` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/dk-payroll. If neither is available, confirm every figure against the official source pages cited above before relying on it.
