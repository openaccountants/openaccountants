---
name: sweden-payroll
description: "Use for running Swedish payroll in 2026: preliminary tax withheld from pay (preliminärskatt) under the 2026 tax tables (skattetabeller), the 30% rate, jämkning and SINK decisions; employer contributions (arbetsgivaravgifter) of 31.42%, 10.21% from age 67, the youth reduction for those born 2003-2007 from 1 April 2026 (20.81% up to SEK 25,000 a month) and the växa refund for a first or second employee; taxable benefits (förmåner) in the base; the monthly employer return (arbetsgivardeklaration, AGI) and payment by the 12th (17th in January and August; 26th filing for large VAT payers); late-filing fees, tax surcharges and cost interest. Trigger on: Swedish payroll, preliminärskatt, skattetabell, arbetsgivaravgifter, AGI, arbetsgivardeklaration, net salary Sweden, växa-stöd, semesterlön, sjuklön. Out of scope: se-employee-income-tax (the employee's annual return), se-social-contributions (egenavgifter), se-income-tax (sole traders), se-benefits-and-allowances (benefit valuation), se-cros"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/sweden-payroll"
  jurisdiction: "SE"
  tax_year: "2026"
  last_updated: "2026-12-02"
---

# Sweden payroll and PAYE

This Guide runs one month of Swedish payroll for 2026: the supported withholding and employer-contribution methods, reporting and payment. It does not implement annual-income estimation for one-off band selection, a contribution-base formula for employee-paid company-car fuel, or a blanket A1/certificate exemption. Those excluded outcomes are not supplied by the retained workpapers. The employee's own annual return, the job tax credit formula and the state tax computation are in [se-employee-income-tax](se-employee-income-tax.md). Self-employed contributions are in [se-social-contributions](se-social-contributions.md) and sole-trader income tax in [se-income-tax](se-income-tax.md). How to value a car, meal or housing benefit is in [se-benefits-and-allowances](se-benefits-and-allowances.md). Residence, SINK status and the expert relief are in [se-cross-border](se-cross-border.md).

## Who this applies to

- A payer of taxable cash remuneration for work normally withholds preliminary tax at each payment under SFL 10 kap. 2–3 §§, subject to the actual small-payment, payee, territorial and F-tax exceptions in 4–6 and 9–14 §§. Separately establish employer-contribution liability under SAL 1 kap. 3–9 §§ and 2 kap. 1–12 §§: work in Sweden or qualifying Swedish-insured work abroad, subject to EU/EEA/other social-security limits, the actual liable payer and F-tax/private/other exceptions. SAL defines work in Sweden by business activity here, with separate posting/ship/diplomatic rules. Tax residence alone does not determine the system. Withholding and contribution liability are not interchangeable. This covers the relevant Swedish companies, sole traders with staff and foreign-employer populations.
- Work remuneration includes the relevant salary, fees, holiday pay, employer sick pay and taxable benefits. Pension and the other enumerated SFL 10 kap. 3 § receipts count for withholding purposes, but that does not make every such receipt employer-contribution-liable; 5 § also excludes the specified foreign no-PE payments.
- Register under SFL 7 kap. 1–2 §§ before beginning/taking over a business that requires registration; notify changed registration facts within two weeks under 4 §. The employer guidance also requires registration before the first salary payment for its stated population. The ordinary registered employer files monthly and uses the zero-return facility when nothing is reportable. Keep the SFL 26 kap. 3 § written no-reportable-items exception, the simplified-return branch and the authority’s separate seasonal-registration rules distinct; do not assume every registered employer has an identical monthly obligation.
- No withholding and no employer contributions when the payer expects to pay the person less than SEK 1,000 in the calendar year (SFL 10 kap. 4 § 2; SAL 2 kap. 14 §). No withholding on a single payment under SEK 100 (SFL 10 kap. 4 § 1).
- The private-payment withholding exception below SEK 10,000 requires a natural-person/estate payer, no business expense, no agreement under SFB 25 kap. 13 § 4 treating the pay as employment income, and no specified guardian/trustee payment. Apply all SFL 10 kap. 4 § 3 conditions; the contribution side is separate. The qualifying non-profit sports association has its own half-PBB withholding branch under point 4.
- F-tax withholding relief requires approval when remuneration is determined or paid; conditional F-tax must be invoked in writing. An assignment document needs the necessary payer/payee identification and cannot be accepted if the payer knows the approval claim is wrong. The specified pension/other 10 kap. 3 § receipts and holiday-fund pay remain withholding-liable under 13 § even with F-tax. If an apparently employed worker invokes F-tax, make the written 14 § notification by the relevant AGI deadline. For contributions, SAL 2 kap. 5 § has its own approval-at-determination-or-payment, identification, known-error and written conditional-F-tax tests, with the holiday-fund exception. Other SAL exceptions include private payments, partnership partners and the stated special categories; do not extend F-tax relief beyond its terms. See [se-social-contributions](se-social-contributions.md).
- Out of scope here: collective-agreement pay rules, pension plan design, share options, and the employee's final tax.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Employer contributions, full rate (born 1959 or later) | 31.42% of pay and benefits: 18.80% social contributions (SAL 2 kap. 26 §) plus 12.62% general payroll fee (allmän löneavgift, Lag 1994:1920 3 §) | 2026 | https://www.skatteverket.se/arbetsgivaravgifter ; https://data.riksdagen.se/dokument/sfs-2000-980.text ; https://data.riksdagen.se/dokument/sfs-1994-1920.text |
| Parts of the 18.80% | Health 3.55%, parental 2.00%, old-age pension 10.21%, survivor's pension 0.30%, labour market 2.64%, work injury 0.10% | 2026 | SAL 2 kap. 26 § (Lag 2025:1362); https://data.riksdagen.se/dokument/sfs-2000-980.text |
| Age 67 or over at 1 January 2026 (born 1938-1958) | 10.21% (old-age pension contribution only; no general payroll fee) | 2026 | SAL 2 kap. 27 § (Lag 2022:889, in force 1 January 2026); Lag 1994:1920 1 §; https://data.riksdagen.se/dokument/sfs-2000-980.text |
| Born 1937 or earlier | 0% | 2026 | SAL transitional rules to Lag 2000:980, point 5; https://www.skatteverket.se/arbetsgivaravgifter |
| Youth reduction, aged 18 but not 23 at 1 January 2026 (born 2003-2007), pay from 1 April 2026 to 30 September 2027 | 20.81% on pay up to SEK 25,000 per calendar month (full old-age pension contribution plus half of the rest, each component’s percentage truncated to two decimals); 31.42% on the excess | 2026 | https://www.skatteverket.se/arbetsgivaravgifter ; Lag (2026:100) 2 § and transitional rules; https://data.riksdagen.se/dokument/sfs-2026-100.text |
| Employer with no permanent establishment in Sweden | Covered ordinary rates:18.80% (born 1959 or later),10.21% (born 1938–1958). For the eligible youth branch,14.50% only up toSEK 25,000 per calendar month during 1 April 2026–30 September 2027, with 18.80% on the excess; apply the actual age and payment-period tests. No general payroll fee. | 2026 | https://www.skatteverket.se/arbetsgivaravgifter ; https://data.riksdagen.se/dokument/sfs-2026-100.text ; https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/howtofillinthepayetaxreturnboxbybox.4.309a41aa1672ad0c8379f84.html |
| Växa refund (first and second employee of a sole trader in active business, an aktiebolag, or a handelsbolag with at most two partners) | Refund of qualifying reported contributions and general payroll fee, except the 10.21% old-age pension part, on pay up to SEK 35,000 a month, for the first 24 months of the employment; employment of at least three months and at least 20 hours a week; SEK 25,000 cap for someone hired before 1 May 2024 under the old växa rules; within EU de minimis limits; apply per month within one year | 2026 | Lag (2025:1334) 7-8, 13 §§ and transitional rule 3; https://data.riksdagen.se/dokument/sfs-2025-1334.text; https://data.riksdagen.se/dokument/sfs-2000-980.text |
| Annual threshold for contributions and withholding | Pay under SEK 1,000 to one person in the year; withholding uses the expected total, while contribution liability/catch-up follows the statutory annual total | 2026 | SAL 2 kap. 14 §; SFL 10 kap. 4 § 2; https://data.riksdagen.se/dokument/sfs-2000-980.text |
| Withholding on main income | Tax table number on the A-tax decision, column by age and income type | 2026 | SFL 11 kap. 16-17 §§; SKVFS 2025:20 tables; https://data.riksdagen.se/dokument/sfs-2011-1244.text; https://www.skatteverket.se/foretag/arbetsgivare/arbetsgivaravgifterochskatteavdrag/skattetabeller.4.96cca41179bad4b1aa8a46.html |
| 30% withholding | Pay that is not main income; work meant to last less than a week; pay from a foreign employer with no PE in Sweden | 2026 | SFL 11 kap. 20 §; https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Missing-decision withholding under SFL 11:21 | Only where this is main income, the payer has not obtained the withholding information from Skatteverket and the payee has not shown the requested preliminary A-tax decision: use the table nearest the applicable employer-office/payment-place municipal rate plus 10% of the table amount. | 2026 | https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| One-off payments, column 1 | Published annual-income band values only; the annual-income definition/selection routine is not implemented here: up to SEK 25,041: 0%; 25,042-82,800: 10%; 82,801-192,000: 21%; 192,001-477,600: 26%; 477,601-660,000: 34%; over 660,000: 54% | 2026 | SFL 12 kap. 6 §; https://www.skatteverket.se/foretag/arbetsgivare/arbetsgivaravgifterochskatteavdrag/skatteavdrag/engangsbelopp.4.361dc8c15312eff6fd3225e.html |
| State tax threshold (skiktgräns) | 20% on taxable earned income above SEK 643,000 | 2026 | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Breakpoint (brytpunkt), before basic deduction | SEK 660,400 a year if under 66 at 1 January; SEK 760,500 if 66 or over | 2026 | same page |
| Price base amount (prisbasbelopp) | SEK 59,200 (higher amount SEK 60,500) | 2026 | same page |
| Income base amount (inkomstbasbelopp) | SEK 83,400 | 2026 | same page |
| Student certificate (SKV 434) limit | Expected 2026 pay under SEK 25,042 and living in Sweden all year | 2026 | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/deductedtax.4.2fb39afe18dabf1e4d255d0.html |
| SINK withholding (non-resident under a SINK decision) | 22.5% (20% from 1 January 2027) | 2026 | Lag (1991:586) 7 §; https://data.riksdagen.se/dokument/sfs-1991-586.text |
| Special payroll tax on pension costs | 24.26% | 2026 | Lag (1991:687) 1 §; https://data.riksdagen.se/dokument/sfs-1991-687.text |
| Late-filing fee, employer return | SEK 625; SEK 1,250 if filed after an order | 2026 | SFL 48 kap. 6 §; https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html |
| Tax surcharge (skattetillägg) | 20% of tax that would have been lost; 5% of tax not withheld; 2% or 5% for a timing error | 2026 | SFL 49 kap. 11, 13, 18 §§; https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Cost interest (kostnadsränta) | Base rate 2.5% (since 1 December 2024); late payment: base rate plus 15 points = 17.5% | 2026 | SFL 65 kap. 3-4, 13 §§; https://www.skatteverket.se/rantapaskattekontot |

## The taxable base

**Contribution base.** Use SAL 2 kap. 10–24 §§: covered wages/benefits/work-contract remuneration (not ordinary pension), the enumerated equivalent receipts and exemptions, then the monthly sum with prior-year-to-date threshold catch-up. Check tax-free/sickness/state-pension/sports/children/close-company and other specified exclusions before assuming every taxable receipt is liable. Cost reimbursement under 21 § requires its own minimum 10%-cost test, standard/authority calculation and notice, and excludes SINK. Contribution housing uses the statutory valuation tables/adjustment decisions; do not automatically copy every withholding benefit value into the contribution base. Withholding benefits follow SFL 11 kap. 9 § and its 10–11 § exceptions; the separate valuation methods are in [se-benefits-and-allowances](se-benefits-and-allowances.md). Normally reduce the reported benefit by an employee’s net-pay contribution. For company-car fuel, report the full 1.2-marked-up value in box 018 and the employee’s payment in box 098. The contribution calculation uses the statutory market-value basis without the 1.2 markup. The unverified employee-payment subtraction/division formula has been removed. This Guide does not compute the contribution base where the employee pays towards company-car fuel; no payment-affected contribution outcome is supplied. The independently proved 018/098 reporting facts remain, but do not assume their arithmetic establishes that excluded contribution base. Do not copy the full marked-up withholding value into the contribution base. [Box-by-box guidance](https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/howtofillinthepayetaxreturnboxbybox.4.309a41aa1672ad0c8379f84.html)

**The SEK 1,000 gate.** Track each A-tax payee's pay for the whole year. If the year's total is expected to stay under SEK 1,000, report the pay in box 131 and enter 0 in box 001. If a later payment takes the year to SEK 1,000 or more, contributions are due on the whole year's pay. Report the full amount in box 011 in the month you find this and enter the amount earlier reported as not contribution-liable in box 010. The guidance also allows correction of each prior period as an alternative; it does not prohibit reopening them. Withhold tax on the later payment under the normal rules. Example: SEK 500 in May, SEK 1,000 in November, born 1990: the unrounded contribution allocation is 1,500 × 31.42% = SEK 471.30, attributed to November. It is not a reported/payable fractional charge; reconcile the employer’s actual whole-krona rate aggregate below.

**Withholding base.** Cash pay plus taxable benefits (SFL 11 kap. 4 §). If no cash is paid, no tax can be withheld from a benefit; flag it before closing the month.

**Choosing the withholding method.**

1. Main income: use the table number on the employee's A-tax decision (A-skattsedel). In January you may still use last year's table (SFL 11 kap. 16 §). The table number is the employee's total rate (municipal tax, regional tax and burial fee, plus the Church of Sweden fee for members; a member of another registered faith community adds that fee) rounded to a whole number: 32.50 gives table 32, 32.51 gives table 33.
2. Column 1 is for pay to someone under 66 at 1 January 2026 whose pay earns the job tax credit (jobbskatteavdrag). Column 3 is for job-credit-qualifying pay to someone 66 or over (born 1959 or earlier), irrespective of pension-contribution liability. Column 2 covers qualifying pension/other non-pension-base, non-job-credit receipts at 66+; column 4 the specified sickness/activity compensation below 66; column 5 other pension-base non-wage receipts without job credit; column 6 qualifying pension/other non-pension-base, non-job-credit receipts below 66. Apply the full income-type/population conditions, not age alone. The tables already build in municipal and regional tax, state tax, the burial fee and any registered faith community fee, the public service fee, the basic deduction, the pension contribution and its credit, the job tax credit and the earned income credit (SFL 12 kap. 3 §). The job tax credit formula (IL 67 kap. 7 §) is in [se-employee-income-tax](se-employee-income-tax.md).
3. SFL 11 kap. 20 § requires 30% for non-main income other than the specified 18 § sickness receipts, work intended to last less than a week, simplified AGI, the stated foreign no-PE branch, and specified 10 kap. 13 § receipts to an F-tax payee. Apply the actual category and any governing authority decision, rather than assuming every non-regular receipt uses an ordinary salary table.
4. Follow a received jämkning or applicable SINK decision. The two-week implementation rule in SFL 11 kap. 27 § applies to a special-calculation/revised preliminary A-tax decision; do not transpose it indiscriminately to SINK. Once notified of SINK, comply with that decision for salary payments and report its deducted tax in box 274. The authority’s guidance says not to correct earlier deducted-tax returns solely because a later A-tax/SINK decision arrives; its stated employee-refund route is separate.
5. Main income, no decision shown after you asked for one, and you have not got the information from Skatteverket (for example through its API): the table nearest the municipal rate where your office is located, or otherwise where the pay is paid, plus 10% of that table amount (SFL 11 kap. 21 §). When the decision arrives, use it from then on. Do not correct earlier months.
6. On the payee’s request, withhold the requested additional amount from main income by the first payment falling two weeks after the request. The 11 kap. 22 § exception for the specified bankruptcy/enforcement redecision remains; do not treat every request as overriding it.

**One-off payments.** A payment not relating to a defined period or not made regularly uses the applicable one-off table where SFL 11 kap. 17 § requires it. The published 2026 column-1 bands above, separate treatment of regular pay and the one-off amount, the no-regular-time-pay 30% branch, and the termination/next-month final-settlement treatment are confirmed. A specific Skatteverket percentage decision also governs one-off payments. **Excluded annual-estimate routine:** the earlier instruction to leave the one-off amount out of annual pay has been removed. This Guide does not derive annual income or choose a band from that estimate; the originally cited legal-guidance body rejected access on 2 December and no missing rule is reconstructed from the old review. The published bands are descriptive. A specific applicable percentage decision may be followed under the independently proved decision rules, but do not infer a rate from the unsupported annual-estimate routine. The original SEK 336,000 regular-pay fact and 26% input below survive only as a clearly non-usable conditional workpaper, not a supported withholding answer. [Published one-off table and payment conditions](https://www.skatteverket.se/foretag/arbetsgivare/arbetsgivaravgifterochskatteavdrag/skatteavdrag/engangsbelopp.4.361dc8c15312eff6fd3225e.html)

**Advances.** Withhold the same share of the tax as the advance is of the total pay. If the total is not known, treat the advance as the whole pay for the period. When the remaining pay is made, deduct the remaining portion of the total withholding (SFL 11 kap. 23 §).

**Students.** A school or university student who will earn under SEK 25,042 in 2026 and lives in Sweden all year can give you form SKV 434. You then withhold nothing and enter 0 in box 001. The student certificate does not itself waive employer contributions: apply the ordinary insurance, payee and amount conditions separately.

**Over- or under-withholding.** If you find before filing that you withheld too much, repay the employee. If you withheld too little, Skatteverket can assess payer liability under SFL 59 kap. 2–6 §§, with the final-tax ceiling, reasonable-estimate, recipient-recourse and decision-time conditions there; do not assume an unlimited liability irrespective of the employee’s final tax.

**Holiday pay (Semesterlag 1977:480).** Check a qualifying collective agreement: 2 a § identifies which statutory provisions it can replace. The ordinary entitlement is 25 days per holiday year, but a person starting after 31 August has only five days that year; paid days require accrued entitlement. The statutory holiday year is 1 April–31 March and the preceding equivalent year is the earning year. Under 16 § the same-pay method normally covers weekly/monthly salaries, unless the employer elects the percentage method or a compulsory switch applies: for example a regular variable component estimated at least 10%, varying/changed work fraction, or the specified non-qualifying absence. Same-pay 16 a § retains current salary plus fixed supplements and adds 0.43% of monthly pay or 1.82% of weekly pay per paid day; variable components use 12% of the due variable pay in the holiday year. Percentage-method 16 b § uses 12% of the statutory earning-year base, excludes holiday pay and listed absence/shutdown amounts, and substitutes normal earnings for the qualifying absence days. On termination, compensation follows the statutory holiday-pay basis, subject to the stated transfer/other exceptions; pay without unreasonable delay and normally within one month, or within a week after a calculation obstacle ends. [2–4/16–16b/26/28–30 §§](https://data.riksdagen.se/dokument/sfs-1977-480.text)

**Sick pay (Lag 1991:1047).** Establish illness-related inability to do the usual/comparable work and the statutory exclusions, notice and written declaration first; a qualifying collective agreement can modify the specified calculation/certificate rules. For a contract shorter than one month, the right normally starts after entering employment and 14 continuous calendar days; unjustified absence does not count, and prior same-employer employment separated by at most 14 days counts. The sick-pay period requires abstaining from work, covers the first impaired day plus 13 calendar days and ends if employment ends. Sick pay is 80% of lost benefits, less 20% of an average week’s sick pay. No further deduction after ten deductions in the preceding 12 months; recurrence within five days shares the aggregate 14-day period and has no new deduction. The specified high-risk decisions and sea-worker branch in 13/15 §§ have separate treatment. The ordinary certificate condition starts on the seventh calendar day after the report day; an earlier authority/employer certificate requirement is possible under 10/10 a §§. Do not assume one diagnosis, certificate date or relief decision for every employee. [1–10a/13/15 §§, selected scopes](https://data.riksdagen.se/dokument/sfs-1991-1047.text)

**Pension costs.** The 24.26% special payroll tax applies to the annual statutory pension-cost base under Act (1991:687) 1–2 §§, including its cost/addition and recovery/reduction adjustments on accounting principles; it is not simply 24.26% of every monthly pension cash payment. The pension-cost-tax base belongs in the annual income-tax return under SFL 31 kap. 2 § and is established in the final assessment under 56 kap. 3 §, rather than being an ordinary monthly AGI employer contribution. Pension-plan design remains outside this method.

**Växa eligibility before claiming.** Apply Act (2025:1334) 3–12 §§, not just “first/second employee”. The permitted sole trader, trading AB or active HB with at most two partners must meet the specified zero/one-worker history from 1 January 2024 (or business start) until hiring. Apply the SEK 5,000 disregard, foreign-operation employee test, narrow one-owner/relative disregard and common-management single-employer rule. The ordinary new-law hire must be after 30 April 2024; the contract must cover at least three consecutive months and 20 hours weekly, with qualifying fees reported in AGI. Check the calendar-year/three-prior-year related-business employee and owner/manager/relative exclusions. Section 10 also bars prior use of **this new refund law** in another business, as well as the listed older laws. Confirm the applicable agricultural/fishery/ordinary EU de-minimis conditions and mixed-sector priority under 11–12 §§; this Guide supplies no universal EU-aid ceiling or assumed eligibility. Only then apply the SEK 35,000 monthly cap and first 24 employment months. The grandfathered earlier-rule case needs actual entitlement on 31 December 2025 and a remaining period below 24 consecutive months; pre-May 2024 hires retain the SEK 25,000 cap under that transition.

**Reconcile.** Bank pay = cash gross + cash expense refunds − tax withheld − lawfully permitted/agreed net deductions; this arithmetic does not itself authorise a deduction. Benefits raise the bases but are not paid in cash. Tie each person's figures to the payroll ledger, the return and the tax account.

## Deadlines and filing

- **Return.** One employer return (arbetsgivardeklaration, AGI) per calendar month, with a statement for each payee (SFL 26 kap. 3 §). File in the e-service or as a checked file.
- **Due dates, most employers (VAT base up to SEK 40 million, or no VAT):** the 12th of the next month; apply the VAT-base test excluding intra-EU acquisitions and imports. The July return is due 17 August and the December return 17 January (SFL 26 kap. 26 and 32 §§).
- **Large VAT payers (VAT base over SEK 40 million):** return due the 26th of the next month; the November return 27 December, the December return 26 January (SFL 26 kap. 30 §). Payment of withheld tax and employer contributions is still due on the 12th of the next month, 17th in January (SFL 62 kap. 3 §). Use the VAT test excluding intra-EU acquisitions/imports, not payroll size. Skatteverket can impose the earlier 12th/17th filing deadline under 26 kap. 31 § if payments have not been maintained. Apply the ordinary weekend/holiday rule to filing and payment dates.
- **Payment.** Withheld tax and contributions must be on the tax account by the due date. A payment counts when it is booked to the account (SFL 62 kap. 2-3 §§).
- **Payee statement.** Use a unique, non-zero specification number of at most ten digits for each payee/reporting-period/employer statement and keep it; a correction must reuse it. Cash salary in box 011, benefits in their own boxes (012 other benefits, 013 car, 018 fuel), tax in exactly one tax box (001, or 274 for SINK). Tick box 302 if the employer has no permanent establishment in Sweden.
- **Absence details.** Since the January 2025 period, submit the 821–827 absence details at the same time as AGI **when the reported compensation is affected by absence that might qualify for parental or temporary parental benefit**. They are separate information passed to Försäkringskassan, not part of the AGI itself. Tell the employee. Submitted absence details cannot subsequently be added or corrected; check them before submission. The absence specification number is separate from the individual AGI statement number.
- **Tell the employee** what you reported, for example on the payslip, by the filing date.
- **Corrections.** File a new return for the affected month, reusing the specification number. You can correct up to six years back (2020 onward in 2026). Contributions can go up or down; withheld tax can be increased but normally not reduced.
- **Växa refund.** File the return with the contributions due, then apply for the refund month by month, electronically, within one year after the month ends (Lag 2025:1334 13-14 §§).
- **Växa and the youth reduction together.** They can apply to the same qualifying pay; neither relief establishes the other’s eligibility. The full växa eligibility tests above must be met, including the 10 § bar on prior use of this refund law or the listed older laws in another business. The refund covers the fees actually reported other than the old-age pension part (8 §). For qualifying 2026 pay within the youth-reduction period, up to SEK 25,000 to an eligible employee born 2003–2007, the 20.81% calculation and 10.60-point refund leave 10.21% before the actual reporting reconciliation, the same residual pension rate as växa alone.

## Penalties and interest

- **Late return:** ordinarily SEK 625 for a late tax declaration; the SEK 1,250 branch concerns a declaration required after an order, not a universal doubling of every ordinary late AGI. Only one fee applies where several tax declarations share the same deadline. Apply the actual filing obligation and full/partial special-fee relief (SFL 48 kap. 1/5/6 and 51 kap. 1 §).
- **Wrong information:** the ordinary 20% non-final-tax surcharge requires a qualifying incorrect statement under SFL 49 kap. 4–5 §§; sufficient disclosed/approved facts for a correct decision and obviously unusable statements are excluded. If the error only puts an amount in the wrong month: 2% when the period is at most three months and the amount sits within four months of the right period, otherwise 5% (49 kap. 13 §).
- **Tax not withheld:** surcharge of 5% of the tax that should have been withheld (49 kap. 18 §), and the employer can be made liable for the tax.
- **Surcharge exclusions:** apply the actual reconciliation-information, qualifying voluntary-correction and insignificant-amount conditions in 49 kap. 10 §; a correction is not automatically voluntary. A correction fails that voluntary test if all three conditions hold: Skatteverket announced a general check, the correction is linked to it, and it is made after the end of the second month following the announcement month (49 kap. 10 §).
- **Cost interest:** charged daily on a deficit on the tax account at the base rate (2.5% since 1 December 2024, floor 1.25%). On tax not paid by the due date the rate is base rate plus 15 points, currently 17.5%, through the day the enforcement/security-enforcement referral decision is registered at Kronofogden; afterwards the base rate applies (SFL 65 kap. 3-4, 13 §§). It is not deductible.
- **Special-fee relief:** full/partial relief under SFL 51 kap. 1 § requires consideration where charging a special fee in full would be unreasonable; no case here proves that a relief ground is actually met.

## Cross-border points

- **Foreign employer, work in Sweden.** Under SFL 10 kap. 6 §, the no-PE branch covers work performed in Sweden and deems work abroad within the payer’s Swedish business to be performed in Sweden; apply the specified receipt exceptions rather than a blanket physical-location test. Withhold at 30% unless the employee shows a jämkning or SINK decision (SFL 11 kap. 20 § 4). Without a Swedish PE, use the no-PE rates in the table and tick box 302; no general payroll fee is due.
- **A1 or certificate of coverage: exemption routine excluded.** The former blanket “valid certificate means zero Swedish contributions” instruction has been removed. SAL 1 kap. 3 § recognises EU/EEA-law and social-security-agreement limits; retain the actual competent-body coverage determination, person, applicable system, work and period as required inputs. This Guide does not determine a foreign-system exemption or supply a nil-contribution outcome from the document’s label. Box 131 is for compensation outside the contribution base once that classification is independently established. Withholding is separate.
- **Social security agreement (socialavgiftsavtal).** A foreign no-PE employer can agree that the employee declares/pays contributions on its behalf, but remains responsible if the employee fails. For the work-in-Sweden branch, the employer registers, deducts 30% unless another applicable decision governs, files monthly deducted-tax information and reports gross compensation in the annual statement. The employee registers within two weeks, uses the special 66-number tax account and files/pays its monthly contribution return. Apply SAL 2 kap. 25 a § to any contribution-compensation gross-up. Do not confuse this agreement with a foreign-coverage certificate or transfer the work-in-Sweden procedure to every foreign-work case.
- **Postings to and from treaty countries** (USA, Canada, India, Japan, South Korea, Québec, the Philippines) have their own codes and reduced rates on Skatteverket's rate table.
- **Third-country nationals.** For a person who is not an EU/EEA/Swiss citizen, notify Skatteverket by the end of the third month after the month the employment started.
- **Non-residents on SINK** pay 22.5% in 2026; residence tests and the expert relief are in [se-cross-border](se-cross-border.md).

## Worked examples

### Example 1: ordinary monthly salary

Lina is born 1990 and lives in a municipality whose A-tax decision gives table 32. She earns SEK 40,000 a month, paid in May 2026, with no benefits. The employer is a small company that files VAT quarterly.

- Withholding: table 32, column 1, row 39,801-40,000 = SEK 8,151.
- Net pay: 40,000 − 8,151 = SEK 31,849.
- Employer contributions: 40,000 × 31.42% = SEK 12,568.
- Due to Skatteverket by 12 June 2026: 8,151 + 12,568 = SEK 20,719. The May return is due the same day.

```oa-check
name: Monthly salary SEK 40,000, table 32 column 1, May 2026
inputs:
  salary: 40000
  table_tax: 8151
  contribution_rate: 0.3142
steps:
  - contributions: salary * contribution_rate
  - net_pay: salary - table_tax
  - employer_cost: salary + contributions
  - due_to_skatteverket: table_tax + contributions
expected:
  contributions: 12568.00
  net_pay: 31849.00
  employer_cost: 52568.00
  due_to_skatteverket: 20719.00
```

### Example 2: original conditional workpaper, young employee with a bonus, after 1 April 2026

Emil is born in 2005, so at 1 January 2026 he is over 18 and under 23 and inside the youth reduction. His A-tax decision gives table 32. In June 2026 he is paid his regular SEK 28,000 salary plus a one-off bonus of SEK 10,000. His stated annual regular pay from this employer, leaving out the bonus, is SEK 336,000. The original workpaper input is 26%. This subsection preserves that original conditional arithmetic only: it is non-usable for choosing a one-off band, deducting payroll tax or deciding the amount to report/pay. It does not establish that excluding the bonus is legally correct or that 26% is the applicable deduction. No such legal outcome is inferred from this retained record.

- Withholding on salary: table 32, column 1, row 27,801-28,000 = SEK 5,215.
- Retained conditional arithmetic only: input 26% × 10,000 = SEK 2,600; this is not an instruction to deduct that amount.
- Net pay: 38,000 − 5,215 − 2,600 = SEK 30,185.
- Contribution base for the month: SEK 38,000. The youth rate covers the first SEK 25,000: 25,000 × 20.81% = SEK 5,202.50. The rest at the full rate: 13,000 × 31.42% = SEK 4,084.60. Total SEK 9,287.10.
- Unrounded individual tax-and-contribution allocation: 5,215 + 2,600 + 9,287.10 = SEK 17,102.10. This is not a reported/payable AGI amount. The ordinary June due date rolls from Sunday 12 July 2026 to Monday 13 July 2026 under the statutory time rule; apply the reporting reconciliation below.

```oa-check
name: Source-held conditional unrounded workpaper, youth salary SEK 28,000 plus SEK 10,000 bonus, June 2026
inputs:
  salary: 28000
  bonus: 10000
  table_tax: 5215
  youth_cap: 25000
  youth_rate: 0.2081
  full_rate: 0.3142
  one_off_rate: 0.26
steps:
  - bonus_tax: bonus * one_off_rate
  - total_tax: table_tax + bonus_tax
  - gross: salary + bonus
  - net_pay: gross - total_tax
  - youth_part: min(gross, youth_cap) * youth_rate
  - full_part: max(gross - youth_cap, 0) * full_rate
  - contributions: youth_part + full_part
  - unrounded_tax_and_contributions: total_tax + contributions
expected:
  bonus_tax: 2600.00
  net_pay: 30185.00
  youth_part: 5202.50
  full_part: 4084.60
  contributions: 9287.10
  unrounded_tax_and_contributions: 17102.10
```

**Reporting reconciliation for the examples.** PAYE amounts are reported in whole kronor. The authority says to calculate employer contributions separately for each percentage rate, round each completed rate aggregate down to whole kronor, then sum those amounts in box 487. The SEK 9,287.10 above is an unrounded individual allocation, not necessarily the employer’s reported contributions. **Only if these are the employer’s entire relevant rate aggregates**, round 5,202.50 down to 5,202 and 4,084.60 down to 4,084: reported contributions would be 9,286; with 7,815 withheld, the corresponding payment would be 17,101. Other employees/pay in those rate aggregates can change the reconciliation. Do not assume their absence or report a whole-employer payment without those facts. The one-off-band selection routine and the corresponding actual withholding/payment outcome remain excluded; the conditional reconciliation does not establish the rate. Lina’s integer figures are unchanged; reconcile her allocation with the employer’s actual complete return. [PAYE whole-krona/rate-aggregate guidance](https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn.4.2cf1b5cd163796a5c8b107cd.html)

## Ask the client first

1. Each employee's year of birth, and the table number, column and any jämkning or SINK decision on their A-tax decision.
2. Is this pay their main income from you, or a second job?
3. Does the company have a permanent establishment in Sweden, and does anyone hold an A1 or certificate of coverage?
4. Is the company's VAT base expected to exceed SEK 40 million this year?
5. Is this the first or second person the business has employed since 1 January 2024 (växa refund)?
6. Any benefits, bonuses, back pay or termination payments this month, and does a collective agreement set holiday or sick pay?

## Sources

The table below preserves earlier recorded dates and citation/index scopes. The actual 24 October independent review checked 41 figures and the two cases; the 14 November pass was scoped source-link/selected-miss maintenance, not a new whole-instrument read. These records are distinct from the completed 2 December native/guidance scopes in the following table. No missing full quotation is supplied by a prior PASS label.


| Prior source/index record | URL | Recorded date |
|---|---|---|
| Socialavgiftslag (2000:980), as amended to SFS 2026:493: 2 kap. 1, 4, 14, 26-27 §§; transitional rules 2000:981 point 5, 2022:889 | https://data.riksdagen.se/dokument/sfs-2000-980.text | 2026-11-14 |
| Lag (1994:1920) om allmän löneavgift, 1 and 3 §§ (as amended by 2025:1360) | https://data.riksdagen.se/dokument/sfs-1994-1920.text | 2026-11-14 |
| Lag (2026:100) om särskild beräkning av arbetsgivaravgifter och allmän löneavgift för personer som vid årets ingång fyllt 18 men inte 23 år | https://data.riksdagen.se/dokument/sfs-2026-100.text | 2026-10-24 |
| Lag (2025:1334) om återbetalning av vissa avgifter till växa-företag, 1-14 §§ and transitional rules | https://data.riksdagen.se/dokument/sfs-2025-1334.text | 2026-11-14 |
| Skatteförfarandelag (2011:1244), as amended to SFS 2026:1305: 10 kap. 3-6 §§; 11 kap. 2-4, 9, 16-23, 27 §§; 12 kap. 3, 6 §§; 26 kap. 3, 26, 30-32 §§; 48 kap. 5-6 §§; 49 kap. 10-11, 13, 18 §§; 62 kap. 2-3 §§; 65 kap. 3-4, 13 §§ | https://data.riksdagen.se/dokument/sfs-2011-1244.text | 2026-11-14 |
| Lag (1991:586) om särskild inkomstskatt för utomlands bosatta, 7 § | https://data.riksdagen.se/dokument/sfs-1991-586.text | 2026-11-14 |
| Lag (1991:687) om särskild löneskatt på pensionskostnader, 1 § | https://data.riksdagen.se/dokument/sfs-1991-687.text | 2026-11-14 |
| Semesterlag (1977:480), 4, 16 a, 16 b §§ | https://data.riksdagen.se/dokument/sfs-1977-480.text | 2026-11-14 |
| Lag (1991:1047) om sjuklön, 3, 6-8 §§ | https://data.riksdagen.se/dokument/sfs-1991-1047.text | 2026-11-14 |
| Read for Born 1937 or earlier, Employer with no permanent establishment in Sweden: Skatteverket, arbetsgivaravgifter (rates and codes 2026) | https://www.skatteverket.se/arbetsgivaravgifter | 2026-11-14 |
| Read for the points the body cites to it: Skatteverket, employer contributions (English) | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/employercontributions.4.2fb39afe18dabf1e4d24a3d.html | 2026-11-14 |
| Read for Withholding on main income: Skatteverket, skattetabeller 2026 and monthly table 32 (SKVFS 2025:20) | https://www.skatteverket.se/foretag/arbetsgivare/arbetsgivaravgifterochskatteavdrag/skattetabeller.4.96cca41179bad4b1aa8a46.html | 2026-11-14 |
| Read for the points the body cites to it: Skatteverket, så läser du skattetabellen (columns 2026) | https://www.skatteverket.se/privat/skatter/arbeteochinkomst/askattsedelochskattetabeller/salaserdutabellen.4.319dc1451507f2f99e875f.html | 2026-11-14 |
| Read for One-off payments, column 1: Skatteverket, engångsbelopp (one-off tables 2026) | https://www.skatteverket.se/foretag/arbetsgivare/arbetsgivaravgifterochskatteavdrag/skatteavdrag/engangsbelopp.4.361dc8c15312eff6fd3225e.html | 2026-11-14 |
| Read for State tax threshold (skiktgräns), Late-filing fee, employer return: Skatteverket, belopp och procent inkomstår 2026 | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html | 2026-11-14 |
| Read for Student certificate (SKV 434) limit: Skatteverket, deducted tax | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/deductedtax.4.2fb39afe18dabf1e4d255d0.html | 2026-11-14 |
| Skatteverket, PAYE return box by box | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/howtofillinthepayetaxreturnboxbybox.4.309a41aa1672ad0c8379f84.html | 2026-11-14 |
| Read for the points the body cites to it: Skatteverket, filing a PAYE return (absence details) | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn.4.2cf1b5cd163796a5c8b107cd.html | 2026-11-14 |
| Read for the points the body cites to it: Skatteverket, correcting a PAYE return | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/correctingapayereturn.4.13948c0e18e810bfa0c2e34.html | 2026-11-14 |
| Read for the points the body cites to it: Skatteverket, hiring workers from abroad | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/hiringworkersfromabroad.4.6532ae7518aff8c118f984.html | 2026-11-14 |
| Read for the points the body cites to it: Skatteverket, social security agreement for employers | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/socialsecurityagreementforyouasanemployer.4.2fb39afe18dabf1e4d21c41.html | 2026-11-14 |
| Read for Cost interest (kostnadsränta): Skatteverket, ränta på skattekontot | https://www.skatteverket.se/rantapaskattekontot | 2026-11-14 |


### Completed selected readings

| Actual selected scope | Official URL | Read date |
|---|---|---|
| SFL complete selected 7:1/2/4,10:2–6/9–14,11:2–4/9/16–23/27,12:3/6,26:2–4/19 a–d/26/30–32,31:2–3,48:1/5/6,49:4/5/10/11/13/14/18,51:1,56:3,59:2–6,62:2–3,65:3–4/13 | https://data.riksdagen.se/dokument/sfs-2011-1244.text | 2026-12-02 |
| SAL complete selected 1:1–10/2:1–27 with current 2026 rate/age and original born 1937-earlier transitions; no unproved earlier entry timing for the 2026:493 guardian amendment | https://data.riksdagen.se/dokument/sfs-2000-980.text | 2026-12-02 |
| General payroll fee 1/3 and 2025:1360 commencement | https://data.riksdagen.se/dokument/sfs-1994-1920.text | 2026-12-02 |
| Youth Act 1–2 and full commencement/expiry | https://data.riksdagen.se/dokument/sfs-2026-100.text | 2026-12-02 |
| Växa Act 1–14 and full transition, including eligibility exclusions and sector priority | https://data.riksdagen.se/dokument/sfs-2025-1334.text | 2026-12-02 |
| Pension-cost tax 1–3, statutory annual adjusted base | https://data.riksdagen.se/dokument/sfs-1991-687.text | 2026-12-02 |
| Holiday Act selected 2/2 a/3/4/16–16 b/26/28–30 | https://data.riksdagen.se/dokument/sfs-1977-480.text | 2026-12-02 |
| Sick Pay Act selected 1–10 a/13/15, certificate/high-risk and recurrence conditions | https://data.riksdagen.se/dokument/sfs-1991-1047.text | 2026-12-02 |
| SINK 7 current/future and actual 2025:1355/1356 commencement; no eligibility inferred from rates | https://data.riksdagen.se/dokument/sfs-1991-586.text | 2026-12-02 |
| Time Act 2 ordinary weekend/holiday rule | https://data.riksdagen.se/dokument/sfs-1930-173.text | 2026-12-02 |
| Skatteverket 2026 amounts selectedPBB/IBB/state-tax/breakpoint scopes, reused | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html | 2026-12-02 |
| Tax-account current interest/rate variation/daily calculation, reused | https://www.skatteverket.se/rantapaskattekontot | 2026-12-02 |
| Table selection/rate rounding/API and 2026 locator | https://www.skatteverket.se/foretag/arbetsgivare/arbetsgivaravgifterochskatteavdrag/skattetabeller.4.96cca41179bad4b1aa8a46.html | 2026-12-02 |
| 2026 column populations only | https://www.skatteverket.se/privat/skatter/arbeteochinkomst/askattsedelochskattetabeller/salaserdutabellen.4.319dc1451507f2f99e875f.html | 2026-12-02 |
| One-off 2026 column 1 bands, regular/termination/decision branches; annual-estimate definition not supplied | https://www.skatteverket.se/foretag/arbetsgivare/arbetsgivaravgifterochskatteavdrag/skatteavdrag/engangsbelopp.4.361dc8c15312eff6fd3225e.html | 2026-12-02 |
| Current 2026 contribution/no-PE rate cells and convention-code scope | https://www.skatteverket.se/arbetsgivaravgifter | 2026-12-02 |
| PAYE statement IDs, contribution/withholding benefits and fuel,1000 catch-up/alternative corrections and no-PE levy | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/howtofillinthepayetaxreturnboxbybox.4.309a41aa1672ad0c8379f84.html | 2026-12-02 |
| PAYE absence/notice/zero-seasonal/whole-krona rate-aggregate paragraphs | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn.4.2cf1b5cd163796a5c8b107cd.html | 2026-12-02 |
| Correction period/sameID/notice/contribution and deducted-tax limits | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/correctingapayereturn.4.13948c0e18e810bfa0c2e34.html | 2026-12-02 |
| Student certificate, cash limitation, excess and prospective deducted-tax paragraphs | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/deductedtax.4.2fb39afe18dabf1e4d255d0.html | 2026-12-02 |
| Foreign-worker employer registration and EU/EEA/Swiss citizenship exception/third-month notification | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/hiringworkersfromabroad.4.6532ae7518aff8c118f984.html | 2026-12-02 |
| Social-security agreement work-in-Sweden employer/employee duties only | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/socialsecurityagreementforyouasanemployer.4.2fb39afe18dabf1e4d21c41.html | 2026-12-02 |
| English contribution rates only; it does not supply an A 1/certificate application rule | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/businessesandemployers/startingandrunningaswedishbusiness/declaringtaxesbusinesses/filingapayereturn/employercontributions.4.2fb39afe18dabf1e4d24a3d.html | 2026-12-02 |
| Official 2026 Table 32 PDF identity/headers and original case rows on physical pages 2–3 only | https://www.skatteverket.se/download/18.1522bf3f19aea8075ba61b/1765290451072/allmanna-tabeller-manad-tabell-32.pdf | 2026-12-02 |

Not yet confirmed: actual client coverage/decisions, complete employee rate aggregates and other case-specific facts needed by the supported methods. Three unsupported routines have been removed: annual-pay estimation/one-off band selection, employee-paid fuel contribution-base computation and blanket A1/certificate exemption. They are explicitly non-usable, not resolved legal rules or rare-case referrals. The originally cited one-off legal-guidance body returned Request Rejected on 2 December; it has not been retried or replaced. Current source editions do not independently prove every historical amendment’s earlier effective date.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-02. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `sweden-payroll` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/sweden-payroll. If neither is available, confirm every figure against the official source pages cited above before relying on it.
