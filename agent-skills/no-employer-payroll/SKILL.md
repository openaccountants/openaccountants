---
name: no-employer-payroll
description: "Norway employer payroll for income year 2026: an employer paying wages in Norway. Covers the tax card (skattekort) and the duty to keep it current before each pay run, table versus percentage deduction, the 50% and 30% rates when no card is available, the NOK 100,000 exemption card (frikort), the holiday-pay and pre-Christmas withholding breaks, the 25% PAYE source tax for foreign workers, payment of withheld tax by the first working day after payday (new from 2026, the tax deduction account is gone), the a-melding by the 5th, employer national insurance contributions (arbeidsgiveravgift) by zone, 14.1% to 0%, paid every two months, the zone Ia NOK 850,000 allowance, coercive fines and liability for unpaid withholding. Trigger on: Norway payroll, forskuddstrekk, skattekort, a-melding, arbeidsgiveravgift, frikort, kildeskatt på lønn, employer contributions Norway. Out of scope: income tax bands (no-income-tax) and self-employed contributions (no-social-contributions)."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/no-employer-payroll"
  jurisdiction: "NO"
  tax_year: "2026"
  last_updated: "2026-12-06"
---

# Norway employer payroll (2026) v0.6

Income year 2026. Currency: Norwegian kroner (NOK). Authority: Skatteetaten (the Norwegian Tax Administration). Statutes: Skattebetalingsloven (Tax Payment Act, lov 17 June 2005 nr. 67, "sktbl."), its regulation (forskrift 21 December 2007 nr. 1766, "sktbf."), A-opplysningsloven (lov 22 June 2012 nr. 43) and its regulation (forskrift 24 June 2014 nr. 857), Folketrygdloven (National Insurance Act) § 23-2, and the Storting's 2026 contribution decision (Stortingsvedtak 18 December 2025 nr. 2748, "avgiftsvedtaket"). See Sources.

**What changed for 2026.** The tax deduction account (skattetrekkskonto) scheme is gone. From January 2026 the employer pays withheld tax direct to Skatteetaten no later than the first working day after each payday (sktbl. § 10-10 first paragraph, as amended by lov 20 June 2025 nr. 63, in force 1 January 2026). The a-melding deadline and the two-month cycle for employer contributions do not change. Contribution zones and rates are unchanged from 2025 (Skattedirektoratet, Arbeidsgiveravgift til folketrygden for 2026).

See also: [no-income-tax](no-income-tax.md) (bands and deductions behind the tax card), [no-social-contributions](no-social-contributions.md) (self-employed contributions), [no-individual-residence](no-individual-residence.md) (who is resident).

## Who this applies to

- **Employers.** Employers must withhold under the current card and chapter 5 on covered pay, including relevant benefits paid through third parties (sktbl. §§ 5-4, 5-6). Cost allowances are within the parent rule even when not taxable, but the regulation provides exceptions: ordinary reimbursements limited to actual work expenses can be free of withholding when supported by compliant receipts/vouchers kept with the employer’s accounts and identifying the employee and purpose. Apply the specific travel, commuter/PAYE and other documentation limits before exempting those categories (sktbf. §§ 5-6-11–14); the blanket rule that every reimbursement is subject to withholding is incorrect.
- **Employer contributions.** The employer pays arbeidsgiveravgift on reportable pay for work and assignments; the charge can still apply where only the small-amount reporting exemption removes the reporting duty. Actual independent-business work is excluded, while board/council fees remain contribution-bearing. Benefits and expense allowances follow the statutory withholding-base link, subject to the special exceptions; qualifying NAV-refunded wages/holiday pay are excluded (folketrygdloven § 23-2). Establish National Insurance coverage before calculating.
- **Foreign workers.** A worker on a short stay who is taxed under skatteloven chapter 20 (the PAYE source-tax scheme, kildeskatt på lønn) is withheld at the card's fixed rate (sktbl. § 5-4 first paragraph, third sentence).
- **Out of scope.** Seafarers, fishing shares, Svalbard, pensions and benefits paid by NAV, financial activity tax (finansskatt) on wages, and the sector exclusions from the reduced zone rates. Worker versus contractor status is not decided here.

## Rates, bands and thresholds

| Item | Amount | Year | Source |
|---|---|---|---|
| Withholding with no access to the latest tax card | 50% of salary, and of benefits under folketrygdloven chapters 4, 8 to 11 and 14 and disability benefits taxed as salary | 2026 | sktbl. § 5-5 first paragraph, second sentence; https://lovdata.no/lov/2005-06-17-67/§5-5 |
| Withholding with no card: other national insurance benefits, pensions, annuities | 30% | 2026 | sktbl. § 5-5 first paragraph, fourth sentence; https://lovdata.no/lov/2005-06-17-67/§5-5 |
| Exemption card (frikort) amount limit | NOK 100,000 for the 2026 card; use the amount allocated to this employer, including holiday pay. This is a withholding-card limit, not a blanket exemption for every kind of income | 2026 | Forskuddsutskrivingen 2026, “Frikort med beløpsgrense”; https://www.skatteetaten.no/rettskilder/type/uttalelser/uttalelser/forskuddsutskrivingen-2026/ |
| Salary above the frikort amount allocated to this employer | 50% of the excess; 50% of all salary if the allocation is NOK 0 | 2026 | Skatteetaten, tax deduction cards for employers; https://www.skatteetaten.no/en/business-and-organisation/employer/tax-deduction-cards-and-tax-deductions/tax-deduction-cards/about-tax-deduction-cards-for-you-as-an-employer/ |
| PAYE source tax on wages (kildeskatt på lønn) | 25% for ages 17 to 69; 22.5% under 17 or over 69; 17.4% where the worker is not a member of the National Insurance Scheme | 2026 | Forskuddsutskrivingen 2026, kildeskatt på lønn and central rates table; https://www.skatteetaten.no/rettskilder/type/uttalelser/uttalelser/forskuddsutskrivingen-2026/ |
| PAYE scheme income cap | NOK 725,050 (the bracket tax step 3 threshold) | 2026 | Forskuddsutskrivingen 2026; skatteloven § 20-3; https://www.skatteetaten.no/rettskilder/type/uttalelser/uttalelser/forskuddsutskrivingen-2026/ |
| Employee national insurance contribution on covered salary (age 17 to 69) | 7.6%, subject to membership and the lower-limit/cap rules; apply the tax card for withholding | 2026 | 2026 contribution decision § 7; folketrygdloven § 23-3; https://lovdata.no/dokument/STV/forskrift/2025-12-18-2748 |
| Employee contribution lower limit | NOK 99,650; the contribution is never more than 25% of income over that limit | 2026 | Forskuddsutskrivingen 2026; folketrygdloven § 23-3 fourth paragraph; https://www.skatteetaten.no/rettskilder/type/uttalelser/uttalelser/forskuddsutskrivingen-2026/ |
| Employer contribution, zone I | 14.1% | 2026 | Arbeidsgiveravgift til folketrygden for 2026, point 4.2; https://www.skatteetaten.no/rettskilder/type/skattedirektoratets-meldinger/arbeidsgiveravgift-til-folketrygden-for-2026/ |
| Employer contribution, zone Ia | 10.6% while the saving against 14.1% fits within the available NOK 850,000 annual allowance, then 14.1%. One allowance covers the legal entity’s sub-units and the whole linked group; other aid and the three-year EUR ceiling also constrain it. State administration and health enterprises have no zone Ia allowance | 2026 | Contribution decision §§ 3–4; guidance 6.1–6.7; https://lovdata.no/dokument/STV/forskrift/2025-12-18-2748 |
| Employer contribution, zones II / III / IV / IVa / V | 10.6% / 6.4% / 5.1% / 7.9% / 0%, conditional on the applicable zone, activity and aid rules below | 2026 | Contribution decision §§ 1–5; https://lovdata.no/dokument/STV/forskrift/2025-12-18-2748 |
| De minimis cap on reduced-rate aid | Reduced contributions under the allowance plus other de minimis aid: at most EUR 300,000 per legal entity or group over 3 years, even if the NOK 850,000 is not used up | 2026 | Arbeidsgiveravgift til folketrygden for 2026, point 6.5 (Regulation (EU) 2023/2831); https://www.skatteetaten.no/rettskilder/type/skattedirektoratets-meldinger/arbeidsgiveravgift-til-folketrygden-for-2026/ |
| Household employers: no employer contribution | Qualifying private home/holiday-home work, with no employer deduction and outside the worker’s business: the household’s combined relevant pay, holiday pay and free board/lodging must not exceed NOK 60,000 for the year. Above the limit, the whole relevant amount is contribution-bearing. Ordinary private childminding of children not aged 12 by year-end, or older children needing special care, has its separate exemption; medical/physiotherapy/training and BPA services are not automatically childminding | 2026 | folketrygdloven § 23-2(6)–(7); guidance 16.1–16.4; https://www.skatteetaten.no/rettskilder/type/skattedirektoratets-meldinger/arbeidsgiveravgift-til-folketrygden-for-2026/ |
| Minimum employer contribution to pay per period | NOK 100 for 2026: an amount under NOK 100 is not paid; the a-melding remains due. The regulation is amended from 1 January 2027, so this Guide does not establish that threshold for a payment falling under the amended rule | 2026 | sktbf. § 10-4-1; https://lovdata.no/dokument/SF/forskrift/2007-12-21-1766 |
| Holiday pay: no withholding | Statutory holiday pay paid in the holiday year; agreed holiday pay up to 21% above the statutory amount | 2026 | sktbl. § 5-7 first paragraph letter a; sktbf. § 5-7-1 first paragraph letters a and b; https://lovdata.no/forskrift/2007-12-21-1766/§5-7-1 |
| Pre-Christmas break | Monthly paid: no withholding for the second half of November or the first half of December, subject to the pay/additional-benefit conditions in The base | 2026 | sktbf. § 5-7-2; https://lovdata.no/dokument/SF/forskrift/2007-12-21-1766 |
| Court fee (rettsgebyr), the base for fines | NOK 1,345 for 2026; use the fee actually applicable to the fine period, not an assumed 2027 fee | 2026 | Brønnøysund Register Centre, current court-fee basis; https://www.brreg.no/en/submission-of-annual-accounts/late-filing-penalty/how-much-is-the-late-filing-penalty/ |

## The base

1. **Fetch the tax card.** Obtain the card before the income year starts for employees subject to withholding, and keep the data current before every payroll run (sktbl. § 5-1(2)). Obtain it for new hires before paying them. On notification of a changed card, retrieve the replacement before the next run; card information may only be used for the statutory purpose.
2. **Main or secondary employer.** The main employer (where income is usually highest) withholds by table; a secondary employer withholds by the card's percentage. If it is unclear, ask the employee; if it stays unclear, use the percentage (sktbf. § 5-1-4). A PAYE-scheme card uses its fixed rate for every payment, including holiday pay and December, because it is based on 12 months of withholding (Forskuddsutskrivingen 2026, kildeskatt på lønn).
3. **No card.** Where card information has not been received without employer neglect or lack of due care, use the latest calculated card. If the employer has no access to the latest calculated card, withhold 50% on salary and the specified folketrygdloven chapters 4, 8–11 and 14 benefits and salary-taxed disability benefits; other covered benefits, pensions and annuities use 30% (sktbl. § 5-5(1)). The statute’s specific benefit classification governs over a simplified web summary. Before the first January run, the previous year’s card may be used if the new card has not arrived. Correct January deductions by the end of February to the new card, or to the applicable no-card rates if no card has arrived then (Skatteetaten, how to deduct the correct amount of tax).
4. **Exemption card.** The employee allocates the frikort amount between employers. Use only this employer’s allocation; holiday pay counts even when ordinarily free of withholding. Withhold 50% on the excess, or all salary while the allocation is NOK 0. Retrieve the updated card after allocation. Do not treat the NOK 100,000 card limit as a general final-tax exemption (Forskuddsutskrivingen 2026; employer card guidance).
5. **Gross cash and benefits.** Start with gross cash pay (sktbl. § 5-8). Deduct pension contributions and union dues withheld from pay only where the employee has the relevant statutory deduction (§ 5-9(1)(a)–(b)). Classify reimbursements under the exceptions above, including their evidence requirements; a qualifying exempt allowance part can be split from an excess treated fully as salary (sktbf. § 5-6-14). Withhold on benefits in kind only as far as cash pay covers the calculated deduction; notify the tax office immediately if cash is insufficient (§ 5-10(3)). The duty arises when the employee can demand payment, even if settlement follows later (§ 5-10(1)). Specific benefit valuations and withholding tables remain held below; the ordinary known-cash/card method remains usable.
6. **Withholding breaks.** Statutory holiday pay is ordinarily free of withholding when paid in the holiday year, which follows the earning year; agreed holiday pay for leave earned in that year is covered up to the statutory amount plus 21%, with withholding on the excess. The regulation also has specific regular-per-payroll and death-payment branches (§ 5-7-1(1)). For a monthly-paid employee who received pay from this employer throughout the earning year, the withholding exemption may instead cover one normal month’s salary in place of § 5-7-1(1)(a)–(b). For holiday pay paid regularly under paragraph (1)(c), the parties may agree to use one month’s salary instead of exempting each payment. The statutory addition to that monthly salary under ferieloven § 10(2), read with § 11 no. 1, second paragraph, second sentence, is also free of withholding. An addition for monthly-paid employees with an agreed holiday-pay rate above the statutory rate is likewise free of withholding, limited to a holiday-pay rate of 12.3% (§ 5-7-1(2)). This is not a second exemption on top of holiday pay. The pre-Christmas exemption covers the last half of November or first half of December for monthly pay; time/day/week pay uses the stated two-week windows, and fortnightly pay the last November or first December payment (§ 5-7-2). Additional pay included with that period qualifies only within the employee’s average earnings for that part of the year. No-card employees do not get the customary breaks, and PAYE cards withhold across all 12 months. These are withholding breaks, not final income-tax exemptions.
7. **Higher deduction on request.** The employer must withhold more than the card says if the employee asks in good time (sktbl. § 5-5 second paragraph).
8. **Employer contribution.** Use the zone where the enterprise or required sub-unit should be registered, with each registered sub-unit a calculation unit. Verify the zone and activity; a lower rate is not established solely by an address. For qualifying ambulatory work with no required local sub-unit, more than half the employee’s working days in another zone during the calendar month moves the pay for that work to that zone. Remote work that need not be performed at a particular place does not qualify for a lower-zone rate. A registered move takes effect from the following calendar month (contribution decision § 1). Apply the activity, financial-difficulty, unlawful-aid-repayment and aid-cumulation controls in §§ 3–5 before a reduced-rate award; the detailed sector/financial-difficulty classifications remain held below. Reduced-rate employers must declare difficulty/repayment status and report relevant other wage-cost aid. In zone Ia, track one available annual NOK 850,000 allowance across all sub-units and the entire linked group, not one allowance per company. The group test includes majority voting rights, board appointment/removal rights, dominant contractual/constitutional influence or sole control by a voting agreement, including indirect links. Take account of other de minimis aid, the EUR 300,000 three-year group ceiling and other aid for the same wage costs; report the required monthly other-aid data. Do not anticipate future aid or retrospectively correct this contribution because later aid is granted; the later grant must give way where necessary. Mergers/transfers carry used allowance, and splits allocate it to the continuing activity, or by book equity where that cannot be identified (guidance 6.1–6.7). Use a remaining allowance only after the actual group and aid record are established. Contribution-bearing pension premiums include the relevant administration/management costs and fund contributions, but do not charge again when previously funded premium/deposit-fund money pays the premium; exclude qualifying individualised owner shares and pension-placement brokerage costs. Include qualifying premiums in the payment month and allocate them across zones in the same ratio as other contribution-bearing pay then. Holiday pay follows ordinary pay’s zone allocation in its payment month (guidance 3.8, 10.1). From 2026, Skatteetaten calculates and registers the state-aid award from a-melding data; the employer does not submit RF-1354 for that 2026 aid (guidance 9.3).

## Deadlines and filing

| What | Deadline | Channel | Source |
|---|---|---|---|
| Fetch tax cards | Before the income year starts; obtain new hires’ cards before payment and keep all card data current before each run | Tax Administration service or payroll system | sktbl. § 5-1(2) |
| Pay net salary | By the agreed payday | Employer | Skatteetaten, how to deduct the correct amount of tax |
| Pay withheld tax and relevant wage attachments | Withholding, coordinated attachments and legacy tax attachments: first working day after salary payment; other legacy attachments continue under their applicable order/rules. Apply the statutory weekend/public-holiday adjustment | Withholding payment details; for coordinated attachments use the employee-specific KID/account in the order, while legacy tax attachments retain their collective payment details | sktbl. §§ 10-10, 10-2; Skatteetaten, 2026 employer transition guidance |
| Ordinary a-melding (pay, withholding, contribution basis, employment data) | By the 5th after the month covered, moving to the next working day for a weekend/holiday; the specific exceptions below remain separate | a-ordningen through the required electronic channel | a-opplysningsloven §§ 4–5; a-opplysningsforskriften § 2-1 |
| Employer contributions for the two previous months | 15 January, 15 March, 15 May, 15 July, 15 September, 15 November | Bank transfer with the contribution KID | sktbl. § 10-10 second paragraph |
| Annual statement to each employee | January of the following year | Employer | Skatteetaten, how to deduct the correct amount of tax |

Salary is reported for the payment month, withholding for the deduction month, and employment monthly up to and including the leaving month; include the required salary payment date. For foreign-assignment reporters under sktfvl. § 7-6, the first a-melding deadline is the 15th of the next month where work starts after the 20th and pay is made in that same month. Where the stated § 5-3 withholding exemption has been granted for those employees, annual delivery by 15 January can apply, still specifying each calendar month. These are specific statutory routes, not discretionary extensions of an ordinary a-melding deadline; Skatteetaten cannot generally defer that filing deadline (forskrift 2014-06-24-857 § 2-1; deadlines page). Provide a receipt/payslip for withholding and attachments on every salary payment, and the annual income/allowance/deduction summary in January (employer withholding guide).

A limited group of employers can apply for withholding payment on the 5th of the following month where, at payday, they cannot establish the Norway-taxable share because employees normally work in several countries in a month. The current administrative route grants relief from the decision date through the end of 2027. The guidance excludes the ordinary need to apply where pay is in arrears, schedules/rotas establish the duty, or uncertainty affects fewer than 10% of employees with reported Norwegian withholding. For the under-10% route, correct the deductions rather than expect a general exemption. Payment history and unpaid claims are assessed. Submit a separate explained, supported application per organisation number, through an authorised applicant, identifying the affected workforce, pay timing and responsible contact; a non-lawyer/auditor/accountant representative needs written authority. A decision is required (sktbf. § 10-10-8(3); employer obligations guidance). The regulation separately fixes the 5th for the specified state-administration, Royal Court and Crown Prince/Crown Princess Fund employers (§ 10-10-8(1)–(2)); those are not the general private-employer rule.

## Penalties and interest

- **Liability for withholding (sktbl. § 16-20).** Failure to make required withholding or pay the amount under § 10-10 creates employer liability. The failure-to-withhold exception requires proof that neither the employer nor anyone in its service was negligent or lacked due care; it does not excuse a failure to remit tax already withheld. The statute separately incorporates Limitation Act §§ 9 and 11.
- **Coercive fine for a missing a-melding (a-opplysningsloven § 10; forskrift §§ 4-1–2).** The authority may impose a daily fine, normally 1/10 of a court fee per unreported income recipient, from the date fixed in its decision until compliance; special cases permit a lower/higher daily rate. At the 2026 fee this is normally NOK 134.50 per day, with the statutory 1,000-court-fee maximum NOK 1,345,000. Qualifying factors outside the reporter’s control or special fairness reasons can justify full/partial waiver; appeal and applicable procedure rights remain. Use the fee for the actual fine period.
- **Infringement fee for a late a-melding (a-opplysningsloven § 11; forskrift §§ 4-3–4).** The authority may impose up to 15 court fees (NOK 20,175 at the 2026 fee), normally ¼ court fee per late day from the day after the deadline through delivery; special cases permit a higher/lower daily rate within the statutory maximum. Do not impose this fee for the same delay where a coercive fine has accrued. The statutory waiver, appeal and procedure controls apply correspondingly.
- **Additional tax (skatteforvaltningsloven §§ 14-3–6).** Establish the population first: an employer’s own employer-contribution assessment under § 8-6, and PAYE reporting within § 8-8(1), can fall within § 14-3. An ordinary wage-advance-withholding failure does not attract this penalty merely because the employer withholds tax; apply the separate collection liability above. An incorrect/incomplete/omitted report capable of a tax advantage ordinarily attracts 20%; the specified information also supplied by employer/third party or partnership uses 10%. Excusable circumstances and § 14-4 exclusions prevent the charge, including correct/complete prefilled information, obvious errors, qualifying unprompted voluntary correction, less than NOK 1,000 per matter, and death. Apply the statutory timing-error net advantage and relevant coercive-fine offset. Aggravated additional tax is an extra 20% or 40%, requiring intent/gross negligence and understanding, or reason to understand, the advantage risk; the exclusions still apply.
- **Late-payment interest (sktbl. §§ 11-1, 11-6(1), (3)).** Runs from the due date until payment on the unpaid claim plus any included statutory interest, using the rate under Late Payment Interest Act § 3(1); rate changes apply from their effective dates to running claims. No late interest is payable for a delay caused by the creditor’s circumstances, incorporated through § 11-1(2) and that Act § 2(2). The numerical 2026 late-interest rate remains non-usable below.

## Cross-border points

- **PAYE scheme.** Apply the employee’s actual PAYE card and eligibility, rather than treating every short-stay worker as automatically enrolled. It is voluntary, on gross covered wages without deductions; exceeding the wage cap or other disqualifying income means ordinary taxation for the whole year. It can continue in the first year of domestic residence subject to the resident gross-capital-income cap NOK 10,000, with ordinary taxation from the following year. The statutory separate pension/dividend withholding and artist-tax exceptions remain; Svalbard residents are excluded. The taxpayer may elect ordinary taxation within three years after the income year, without same-year re-entry. Withheld PAYE is reported as ordinary withholding in the a-melding (sktl. chapter 20; FSFIN chapter 20; Forskuddsutskrivingen 2026).
- **Foreign employer.** Report pay for its payment month by the ordinary 5th-of-next-month deadline, with the specific § 7-6 first-delivery/withholding-exemption routes described above. Do not infer a filing exemption from foreign status alone (a-melding deadlines page; forskrift § 2-1).
- **Tax paid abroad.** An employer that shows that withholding or its equivalent is paid abroad on the employee's income may be exempted from Norwegian withholding if it gives security for the amount (sktbl. § 5-5 seventh paragraph).
- **Social security coverage.** Establish the actual National Insurance and EEA/bilateral-agreement position, obtaining the relevant NAV determination and certificates as evidence before awarding a contribution or exemption. This Guide routes that client-status decision to NAV and does not determine membership. Do not treat a foreign address alone as an exemption.

The complete cases below retain their original facts and arithmetic. Before applying the zone Ia result to a real employer, establish the actual linked-group population, remaining annual allowance, three-year aid headroom, other wage-cost support and absence of a disqualifying recovery order. The stated case inputs do not prove those additional client facts; the calculation illustrates the stated NOK 850,000 allowance, and does not award an extra allowance per group member. Detailed excluded-sector/financial-difficulty conclusions remain non-usable under the holds below.

## Worked examples

### Example 1: zone I monthly pay run, percentage card

An Oslo company (zone I) pays a secondary-job employee NOK 60,000 on Friday 20 March 2026. The employee's card says 32% (a percentage card; the rate comes from the card, not from the law). There are no benefits, pension or union deductions.

1. Withholding: 60,000 x 32% = NOK 19,200. Net pay NOK 40,800.
2. The NOK 19,200 is due on Monday 23 March 2026, the first working day after the Friday payday (sktbl. §§ 10-10, 10-2).
3. Employer contribution: 60,000 x 14.1% = NOK 8,460. The March and April contributions are due together on 15 May 2026.
4. The March a-melding is due on 5 April 2026. That is Easter Sunday and 6 April is Easter Monday, so the deadline moves to Tuesday 7 April 2026.

```oa-check
name: Norway zone I pay run, NOK 60,000, 32% card, 2026
inputs:
  gross_pay: 60000
  card_rate: 0.32
  zone_i_rate: 0.141
steps:
  - withholding: gross_pay * card_rate
  - net_pay: gross_pay - withholding
  - employer_contribution: gross_pay * zone_i_rate
  - total_cost: gross_pay + employer_contribution
expected:
  withholding: 19200
  net_pay: 40800
  employer_contribution: 8460
  total_cost: 68460
```

### Example 2: zone Ia employer that uses up the NOK 850,000 allowance

A company registered only in zone Ia, in a general industry, not in financial difficulty and with no other de minimis aid, has reportable pay of NOK 30,000,000 in 2026. It pays 10.6% until the saving against 14.1% equals NOK 850,000, then 14.1%.

1. Saving per krone at the reduced rate: 14.1% - 10.6% = 3.5%.
2. Pay that uses up the allowance: 850,000 / 3.5% = NOK 24,285,714.29.
3. Contribution at 10.6% on that pay: NOK 2,574,285.71.
4. The remaining NOK 5,714,285.71 at 14.1%: NOK 805,714.29.
5. Total contribution NOK 3,380,000.00. Check: the full 14.1% (NOK 4,230,000) less the NOK 850,000 allowance.

```oa-check
name: Norway zone Ia employer contribution with NOK 850,000 allowance, 2026
inputs:
  annual_pay: 30000000
  high_rate: 0.141
  low_rate: 0.106
  allowance: 850000
steps:
  - pay_at_low_rate: min(annual_pay, allowance / (high_rate - low_rate))
  - contribution_low: pay_at_low_rate * low_rate
  - contribution_high: (annual_pay - pay_at_low_rate) * high_rate
  - total_contribution: contribution_low + contribution_high
  - check_against_full_rate: annual_pay * high_rate - allowance
expected:
  pay_at_low_rate: 24285714.29
  contribution_low: 2574285.71
  contribution_high: 805714.29
  total_contribution: 3380000.00
  check_against_full_rate: 3380000.00
```

## Ask the client first

1. Where is the work done, and in which zone is the enterprise or sub-unit registered?
2. Is the client the main or secondary employer, and what card (table, percentage, frikort, PAYE) does each employee have?
3. Are any employees non-resident or on short stays (PAYE scheme, A1 or agreement certificates)?
4. What is paid besides cash salary: benefits in kind, reimbursements, pension premiums, holiday pay?
5. What are the paydays, and has Skatteetaten granted a deferral?
6. Is the employer in an excluded sector or in financial difficulty? Both change the zone Ia and reduced rates.

## Sources

| Source | URL | Read on |
|---|---|---|
| Skattebetalingsloven (lov 2005-06-17-67) §§ 5-1 to 5-11, 10-2, 10-10, 11-1, 11-6, 16-20 | https://lovdata.no/dokument/NL/lov/2005-06-17-67 | 2026-12-05 |
| Payment regulation §§ 5-1-4, 5-6-11–14, 5-7-1–2, 10-4-1, 10-10-8 | https://lovdata.no/dokument/SF/forskrift/2007-12-21-1766 | 2026-12-05 |
| Folketrygdloven §§ 23-2–3, contribution base/exceptions/employee cap | https://lovdata.no/dokument/NL/lov/1997-02-28-19/KAPITTEL_8-1 | 2026-12-05 |
| A-opplysningsloven (lov 2012-06-22-43) §§ 4, 10, 11 | https://lovdata.no/dokument/NL/lov/2012-06-22-43 | 2026-12-05 |
| A-opplysningsforskriften §§ 2-1, 4-1–4 | https://lovdata.no/dokument/SF/forskrift/2014-06-24-857 | 2026-12-05 |
| Skatteforvaltningsloven (lov 2016-05-27-14) §§ 14-3, 14-5, 14-6 | https://lovdata.no/dokument/NL/lov/2016-05-27-14 | 2026-12-05 completed corporate-tax penalty read reused; §§ 8-6/8-8 read for payroll scope |
| Skatteloven (lov 1999-03-26-14) chapter 20 | https://lovdata.no/lov/1999-03-26-14/§20-3 | 2026-12-05 completed residence PAYE read reused |
| Rettsgebyrloven (lov 1982-12-17-86) § 1 and note 1 (court fee NOK 1,345 from 1 January 2026) | https://lovdata.no/lov/1982-12-17-86/§1 | 2026-11-14 retained prior read; current operative source cited in relevant row, not newly fetched |
| Read for Employer contribution, zone I, De minimis cap on reduced-rate aid: Skattedirektoratet, Arbeidsgiveravgift til folketrygden for 2026 (6 January 2026) | https://www.skatteetaten.no/rettskilder/type/skattedirektoratets-meldinger/arbeidsgiveravgift-til-folketrygden-for-2026/ | 2026-12-05 |
| Read for Exemption card (frikort) amount limit, PAYE source tax on wages (kildeskatt på lønn), PAYE scheme income cap, Employee contribution lower limit: Skatteetaten, Forskuddsutskrivingen 2026 (15 December 2025) | https://www.skatteetaten.no/rettskilder/type/uttalelser/uttalelser/forskuddsutskrivingen-2026/ | 2026-12-05 |
| Read for Employer contribution, zone Ia: Skatteetaten, employer's national insurance contributions, rates 2026 | https://www.skatteetaten.no/en/rates/employers-national-insurance-contributions/ | 2026-11-14 retained prior read; current operative source cited in relevant row, not newly fetched |
| Read for Employee national insurance contribution on salary (age 17 to 69): Skatteetaten, National Insurance contributions, rates 2026 | https://www.skatteetaten.no/en/rates/national-insurance-contributions/ | 2026-11-14 retained prior read; current operative source cited in relevant row, not newly fetched |
| Read for the points the body cites to it: Skatteetaten, a-melding deadlines and payment | https://www.skatteetaten.no/en/business-and-organisation/employer/the-a-melding/deadlines-and-payment/ | 2026-12-05 |
| Read for Minimum employer contribution to pay per period: Skatteetaten, payment of withholding tax and employer's contributions | https://www.skatteetaten.no/en/business-and-organisation/employer/employers-national-insurance-contributions/payment-of-withholding-tax-and-employers-national-insurance-contributions/ | 2026-11-14 retained prior read; current operative source cited in relevant row, not newly fetched |
| Read for the points the body cites to it: Skatteetaten, employer withholding obligations (deferral scheme) | https://www.skatteetaten.no/en/business-and-organisation/employer/tax-deduction-cards-and-tax-deductions/as-an-employer-you-are-obliged-to-make-withholding-tax-deductions/ | 2026-12-05 |
| Read for the points the body cites to it: Skatteetaten, how to deduct the correct amount of tax | https://www.skatteetaten.no/en/business-and-organisation/employer/tax-deduction-cards-and-tax-deductions/how-to-deduct-the-correct-amount-of-tax/ | 2026-12-05 |
| Read for Salary above the frikort amount allocated to this employer (Christmas controls now use the payment regulation): Skatteetaten, tax deduction cards for employers | https://www.skatteetaten.no/en/business-and-organisation/employer/tax-deduction-cards-and-tax-deductions/tax-deduction-cards/about-tax-deduction-cards-for-you-as-an-employer/ | 2026-12-05 |
| 2026 contribution decision §§ 1, 2(1)–(2), 3–9: current zone/rate/aid controls | https://lovdata.no/dokument/STV/forskrift/2025-12-18-2748 | 2026-12-05, cited operative scopes read |
| FSFIN chapter 20: PAYE residence/caps/election | https://lovdata.no/dokument/SF/forskrift/1999-11-19-1158/KAPITTEL_20 | 2026-12-05 completed residence read reused |
| Brønnøysund court-fee basis for 2026 fine illustrations | https://www.brreg.no/en/submission-of-annual-accounts/late-filing-penalty/how-much-is-the-late-filing-penalty/ | 2026-12-05 completed corporate-tax read reused |
| Employer 2026 attachment transition/payment details | https://www.skatteetaten.no/en/about-the-tax-administration/fremtidens-innkreving/employer/ | 2026-12-05 |
| Late Payment Interest Act § 2(2), incorporated creditor-delay exception | https://lovdata.no/dokument/NL/lov/1976-12-17-100 | 2026-12-05 completed corporate-tax read reused |

Not yet confirmed: the simplified settlement scheme (forenklet oppgjørsordning) for household employers; the late-payment interest rate in force in 2026 (set by regulation under forsinkelsesrenteloven § 3); the detailed sector exclusions and financial-difficulty rules for the reduced contribution rates; financial activity tax on wages; valuation of benefits in kind; the withholding tables; seafarer, fishing and Svalbard rules; the minimum-payment threshold under the amendment effective 1 January 2027, which is not established by the 2026 threshold above.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-06. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `no-employer-payroll` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/no-employer-payroll. If neither is available, confirm every figure against the official source pages cited above before relying on it.
