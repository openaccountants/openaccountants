---
name: albania-payroll
description: "Albanian monthly payroll for tax year 2026: how an employer computes and pays employment income tax (TAP) at 13% and 23% with the art. 22 monthly deductions, employee and employer social and health contributions within the ALL 50,000 floor and ALL 186,416 social ceiling, net pay and total employer cost, and files the monthly listëpagesa (E-SIG 025/a) with payment by the 20th. Covers the personal status declaration, second employers, part-time staff, new-hire notice (E-SIG 027/a), the annual position on the employee's DVAP return, and Law 9920/2008 penalties and interest. Trigger on 'Albania payroll', 'listëpagesa', 'gross to net Albania', 'TAP Albania', 'employer cost Albania', 'E-SIG 025'. Out of scope: contribution rules for the self-employed and special categories (albania-social-contributions), the annual return and other income (albania-income-tax), companies (al-corporate-tax), treaties (al-cross-border)."
version: 0.7
type: computation
jurisdiction: AL
tax_year: 2026
last_updated: 2026-12-02
depends_on:
  - payroll-workflow-base
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: payroll
---

# Albania payroll, tax year 2026

> **Source-cited draft.** Built by Michael Cutajar and the OpenAccountants team from Law No. 29/2023, General Instruction No. 26/2023, Law No. 9920/2008, Council of Ministers Decisions No. 77/2015 and No. 776/2025, and General Directorate of Taxes notices, read on 2026-10-23. No accountant has reviewed it. Do not run a payroll from it without review by a qualified Albanian professional.

Tax year: the calendar year. Currency: Albanian lek (ALL). The General Directorate of Taxes (tatime.gov.al) collects employment income tax and both social and health contributions on one return, the listëpagesa, filed on e-Filing. The Social Insurance Institute (issh.gov.al) and the Compulsory Health Insurance Fund (fsdksh.gov.al) receive the contributions.

See also: `albania-social-contributions` (contribution rules in full, self-employed, special categories), `albania-income-tax` (scales, deductions, the annual DVAP return), `al-cross-border`.

## Who this applies to

**Employers.** Every employer that pays employment income is a payroll tax agent (agjent tatimor i listëpagesës). It must withhold the tax, file the listëpagesa and pay the tax over (Law 29/2023 art. 65(1)). It also calculates, declares and pays employee and employer social and health contributions for every employee, full or part time, from the first day of work (Law 7703/1993 art. 13; Law 10383/2011 art. 6(1); ISSH, compulsory insurance page). The employer is liable for the tax as if it were its own debt (art. 65(4)).

**Employees.** Anyone paid under an employment or similar relationship, including directors and partners paid for work in their company (Law 29/2023 art. 12). Foreign nationals working in Albania are covered on the same terms (Law 7703/1993 art. 7). Self-employed persons who meet the art. 12(1)(ç) disguised-employment test are taxed as employees on their annual return, not through a payroll: see `albania-income-tax`.

**Classify the payment before withholding.** Directors’ and board remuneration is employment income under Law 29/2023 art. 12(1)(b); a one-off payment or employment elsewhere does not automatically make it subject to 15% gross withholding. For actual employment with another employer, art. 65(1) requires the progressive art. 24 scale without the art. 22(1)(a) to (c) deduction at that other employer. The residual 15% rule in art. 65(1)(b) applies to its specified cases outside the signed-declaration branch that are not employment income. Establish the actual relationship before classifying an occasional consultant or trainer. Whether a genuinely self-employed NIPT holder is outside payroll withholding also requires the applicable Instruction 26 conditions; that unproved outcome is non-usable here. Check this point with one of our partner accountants.

## Rates, bands and thresholds

| Item | Rate or amount | Tax year | Source |
|---|---|---|---|
| National minimum wage, monthly | ALL 50,000 for 174 hours; ALL 287.3 an hour | 2026 (from 1 Jan) | [Council of Ministers Decision 776/2025](https://www.issh.gov.al/wp-content/uploads/2026/08/VKM-NR.-776-DATE-19.12.2025-PER-PERCAKTIMIN-E-PAGES-MINIMALE-NE-SHKALLE-VENDI.pdf) |
| Minimum monthly base, social and health contributions | ALL 50,000 | 2026 | [tatime.gov.al notice, 14.01.2026](https://tatime.gov.al/nga-1-janari-2026-rritet-paga-minimale-dhe-maksimale/) |
| Maximum monthly base, social contributions | ALL 186,416 (ALL 176,416 to 31.12.2025) | 2026 | [tatime.gov.al notice, 14.01.2026](https://tatime.gov.al/nga-1-janari-2026-rritet-paga-minimale-dhe-maksimale/); Law 7703/1993 art. 10 |
| Maximum base, health contribution | None: full gross pay | 2026 | [Instruction 26/2023, payroll form item 24](https://tatime.gov.al/wp-content/uploads/2026/09/Udhezimi-nr-26-date-8.9.2023-Per-tatimin-mbi-te-ardhuart.pdf); Law 10383/2011 art. 7(1) |
| Social insurance, employee working more than 87 hours a month | Employer 15.0%, employee 9.5% (total 24.5%) | 2026 | [Decision 77/2015 ch. III para. 3(a)](https://www.issh.gov.al/wp-content/uploads/2026/08/VENDIM-NR.-77-DATE-28.1.2015-PER-KONTRIBUTET-E-DETYRUESHME-DHE-PERFITIMET-NGA-SISTEMI-I-SIGURIMEVE-SHOQERORE-DHE-SIGURIMI-I-KUJDESIT-SHENDETESOR.pdf) |
| Social insurance, employee working less than 87 hours a month | Employer 13.9%, employee 9.4% (total 23.3%) | 2026 | [Decision 77/2015 ch. III para. 4(a)](https://www.issh.gov.al/wp-content/uploads/2026/08/VENDIM-NR.-77-DATE-28.1.2015-PER-KONTRIBUTET-E-DETYRUESHME-DHE-PERFITIMET-NGA-SISTEMI-I-SIGURIMEVE-SHOQERORE-DHE-SIGURIMI-I-KUJDESIT-SHENDETESOR.pdf) |
| Social insurance, contract shorter than one week | 0.3% of gross, employer only | 2026 | [Decision 77/2015 ch. III para. 5(a)](https://www.issh.gov.al/wp-content/uploads/2026/08/VENDIM-NR.-77-DATE-28.1.2015-PER-KONTRIBUTET-E-DETYRUESHME-DHE-PERFITIMET-NGA-SISTEMI-I-SIGURIMEVE-SHOQERORE-DHE-SIGURIMI-I-KUJDESIT-SHENDETESOR.pdf) |
| Health insurance, employee contracts covered by Decision 77 ch. III paras. 3 to 5 | Employer 1.7%, employee 1.7% (total 3.4%) | 2026 | [Decision 77/2015 ch. III paras. 3(b), 4(b), 5(b)](https://www.issh.gov.al/wp-content/uploads/2026/08/VENDIM-NR.-77-DATE-28.1.2015-PER-KONTRIBUTET-E-DETYRUESHME-DHE-PERFITIMET-NGA-SISTEMI-I-SIGURIMEVE-SHOQERORE-DHE-SIGURIMI-I-KUJDESIT-SHENDETESOR.pdf); [Law 10383/2011 art. 8](https://fsdksh.gov.al/project/ligji-i-fondit/) |
| Employment income tax (TAP), annual base | 13% up to ALL 2,040,000; 23% above | 2026 | [Law 29/2023 art. 24(1)](https://tatime.gov.al/wp-content/uploads/2026/09/Ligj-Nr.-29-2023-Per-Tatimin-mbi-te-Ardhurat-i-ndryshuar.pdf) |
| TAP, monthly base | 13% up to ALL 170,000; 23% above | 2026 | [Instruction 26/2023 para. 24.1](https://tatime.gov.al/wp-content/uploads/2026/09/Udhezimi-nr-26-date-8.9.2023-Per-tatimin-mbi-te-ardhuart.pdf) |
| Monthly deduction, gross up to ALL 50,000 | ALL 50,000 (1/12 of ALL 600,000) | 2026 | [Law 29/2023 arts. 22(1)(a), 65(1)](https://tatime.gov.al/wp-content/uploads/2026/09/Ligj-Nr.-29-2023-Per-Tatimin-mbi-te-Ardhurat-i-ndryshuar.pdf) |
| Monthly deduction, gross ALL 50,001 to 60,000 | ALL 35,000 (1/12 of ALL 420,000) | 2026 | [Law 29/2023 arts. 22(1)(b), 65(1)](https://tatime.gov.al/wp-content/uploads/2026/09/Ligj-Nr.-29-2023-Per-Tatimin-mbi-te-Ardhurat-i-ndryshuar.pdf) |
| Monthly deduction, gross above ALL 60,000 | ALL 30,000 (1/12 of ALL 360,000) | 2026 | [Law 29/2023 arts. 22(1)(c), 65(1)](https://tatime.gov.al/wp-content/uploads/2026/09/Ligj-Nr.-29-2023-Per-Tatimin-mbi-te-Ardhurat-i-ndryshuar.pdf) |
| Voluntary pension contribution withheld from pay | Deducted from the TAP base, up to the minimum wage a month | 2026 | [Law 29/2023 art. 20](https://tatime.gov.al/wp-content/uploads/2026/09/Ligj-Nr.-29-2023-Per-Tatimin-mbi-te-Ardhurat-i-ndryshuar.pdf); [Instruction 26 payroll form item 26](https://tatime.gov.al/wp-content/uploads/2026/09/Udhezimi-nr-26-date-8.9.2023-Per-tatimin-mbi-te-ardhuart.pdf) |
| Payment to a non-employee individual (no status declaration, not employment) | 15% of the gross | 2026 | [Law 29/2023 art. 65(1)(b)](https://tatime.gov.al/wp-content/uploads/2026/09/Ligj-Nr.-29-2023-Per-Tatimin-mbi-te-Ardhurat-i-ndryshuar.pdf) |
| Late-payment interest (art. 76) | 7.8% a year from 11.04.2026, confirmed from 08.10.2026 | 2026 | [tatime.gov.al: Normat e interesit](https://tatime.gov.al/institucioni/publikime/normat-e-interesit/) |

The ceiling rose by the same ALL 10,000 as the minimum wage, not by the same percentage (tatime.gov.al notice of 14.01.2026). Law 7703/1993 art. 10 sets the employer social rate for sickness, maternity and pensions at 13.8%; the 15.0% in Decision 77/2015 adds the employer-only work-accident (0.3%) and unemployment (0.9%) branches.

**Exactly 87 hours remains held.** The quoted Decision 77 ch. III para. 3 applies above 87 hours and para. 4 below 87 hours. These paragraphs do not expressly assign a branch at exactly 87 hours. Do not select a contribution branch for that boundary from this Guide. Check this point with one of our partner accountants.

## The taxable base

Each monthly listëpagesa line works from the employee's gross pay for the month, cash and in kind (form item 15). Three bases follow from it.

**Social contribution base** (form item 16). Gross pay, but not less than ALL 50,000 and not more than ALL 186,416 (Decision 77/2015 ch. II para. 3(a); tatime.gov.al notice). The floor applies to part-time staff under 87 hours too (Decision 77/2015 ch. III para. 4(a)). Only absences justified by documents, such as sick leave, reduce it in proportion to days worked (tatime.gov.al payroll Q&A, answer 6). Pay for the first 14 days of sick leave, which the employer pays under the Labour Code, is included (item 16). An employee of a company in a technology park under Law 58/2022 may, with written consent in the contract, pay social and health contributions on the minimum wage whatever the gross (Law 7703/1993 art. 10; Law 10383/2011 art. 7(5)).

**Health contribution base** (form item 24). Gross pay, not less than ALL 50,000, with no ceiling.

**Employment income tax base** (form item 28). Gross pay (item 15), less any voluntary pension contribution withheld (item 26), less the monthly art. 22 deduction (item 27): [(15) − (26) − (27)]. **Employee social and health contributions do not reduce the tax base.** Items 16 to 25 feed the contribution columns only.

**The deduction depends on the personal status declaration.** Only the one employer with whom the employee has signed the declaration (Deklarata mbi statusin personal) gives the monthly art. 22 deduction. An employee may sign with only one employer for a given month: the main employer, where the employee works most or earns most. Every other employer applies 13% and 23% to the full gross with no deduction (Law 29/2023 arts. 65(1), 66; Instruction 26 paras. 65, 66.4). The child (ALL 48,000) and education deductions are claimed only on the annual return, never in payroll (art. 65(2)).

**Monthly tax in practice** (Instruction 26 para. 24.1; `albania-income-tax`):
- Gross up to ALL 50,000: deduction ALL 50,000, so no tax.
- ALL 50,001 to 60,000: 13% of (gross − 35,000).
- ALL 60,001 to 200,000: 13% of (gross − 30,000).
- Above ALL 200,000: ALL 22,100 plus 23% of (gross − 200,000).

**Benefits that are not pay** (art. 12(4); Instruction 26 para. 12.12): meals and work equipment provided in kind to all staff on similar terms; documented travel and per diem reimbursements; hardship payments within the rules; employer-paid life, health and work-accident insurance. Cash paid instead of a benefit in kind is pay. Decision 77/2015 ch. II para. 2 lists items left out of the contribution base, among them court-ordered maintenance, non-permanent bonuses for family misfortune, long illness or natural disasters, and travel costs for work away from home.

**Net pay** = gross − employee social − employee health − TAP − any voluntary pension withheld. **Employer cost** = gross + employer social + employer health.

## Deadlines and filing

| Obligation | When | Source |
|---|---|---|
| Notice of a new or returning employee, form E-SIG 027/a | At least one calendar day before work starts; a newly registered company's administrator within two working days of registration | [ISSH, compulsory insurance](https://www.issh.gov.al/sigurimi-i-detyruar/); [Instruction 23/2014 paras. 4.1, 6.3](https://www.issh.gov.al/wp-content/uploads/2026/08/UDHEZIM-NR.-23-DATE-09.12.2014-PER-MBLEDHJEN-E-KONTRIBUTEVE-TE-DETYRUESHME-TE-SIGURIMEVE-SHOQERORE-DHE-SHENDETESORE-i-perditesuar.pdf); Law 9920/2008 art. 119(1) |
| Personal status declaration signed by the employee | Before the first payment of pay | Law 29/2023 art. 66(1) |
| Monthly listëpagesa (E-SIG 025/a.1) and payment of TAP and all contributions: entities, and self-employed or traders registered for VAT | By the 20th of the following month (20 October 2026 for September 2026) | Law 29/2023 art. 65(1); Instruction 26 para. 65; [tatime.gov.al tax calendar](https://tatime.gov.al/kalendari_tatimor/listepagesa/) |
| Quarterly listëpagesa (E-SIG 025/a.2), split by month: self-employed and traders not registered for VAT | By the 20th of the month after each quarter (20 October 2026 for July to September) | Law 29/2023 art. 65(1); [tatime.gov.al tax calendar](https://tatime.gov.al/kalendari_tatimor/listepagesa/); [tatime.gov.al form models](https://tatime.gov.al/institucioni/publikime/modele-dokumentash-tatimore/) |
| Certificate from the voluntary pension fund for amounts deducted | By 20 January of the following year | Instruction 26 payroll form item 26 |
| Employee's annual return (DVAP), where required | By 31 March 2027 for 2026 | Law 29/2023 arts. 61(2), 67(1); see `albania-income-tax` |

The listëpagesa is filed electronically on e-Filing (Instruction 23/2014 para. 4.2). One listëpagesa is filed for each calendar month, and a separate one for each district where the employer works (E-SIG 025/a.1 filing notes, items 3 and 4). A month with no activity still needs a return, with zeros for the administrator (Instruction 26 payroll form item 8). Contributions are paid at banks with an agreement with the General Directorate of Taxes, or at Albanian Post (ISSH, compulsory insurance page).

**Annual reconciliation.** There is no annual employer return for payroll. The year closes on the employee's side. An employee must file DVAP by 31 March if gross income from all sources is above ALL 1,200,000, or they had more than one employer at any income, or they had more than ALL 50,000 of other income not taxed by final withholding (Law 29/2023 art. 67(1)). On DVAP, payroll tax already paid is credited and any difference is paid or refunded. DVAP is pre-filled from the listëpagesa returns (tatime.gov.al payroll Q&A, answer 4). The employer gives the employee an annual summary of the listëpagesa as evidence of tax withheld (Instruction 26 para. 9.4). Two employers each applying the scale separately often leave tax to pay on DVAP: Instruction 26 para. 65, example 3, shows ALL 17,000 a month more due. See `albania-income-tax`.

## Penalties and interest

All under Law No. 9920/2008 "On tax procedures", consolidated to Law No. 79/2025 ([tatime.gov.al copy](https://tatime.gov.al/wp-content/uploads/2026/10/Ligj-Nr-9920-Dt-2008.05.19-perditesuar-1.pdf)).

| Failure | Penalty | Source |
|---|---|---|
| Listëpagesa filed late | ALL 10,000 per return for corporate income taxpayers; ALL 5,000 for other taxpayers except individuals; ALL 3,000 for individuals | Law 9920/2008 art. 113 |
| Tax or contributions paid late | 0.06% of the unpaid amount per day, for at most 365 days | Law 9920/2008 art. 114(1) |
| Incorrect return | 0.06% of the unpaid amount per day, for at most 365 days | Law 9920/2008 art. 115(1) |
| TAP withheld and declared but not paid over | 0.06% per day, for at most 365 days | Law 9920/2008 art. 117(a) |
| TAP not withheld | 50% of the tax | Law 9920/2008 art. 117(b) |
| TAP withheld but not declared and paid | 100% of the tax | Law 9920/2008 art. 117(c) |
| Employee not notified at least one day before starting work, found at an on-site check | ALL 200,000 per employee if registered for VAT and corporate income tax; ALL 50,000 per employee for other taxpayers; plus the tax and contributions | Law 9920/2008 art. 119(1) |
| Real pay concealed (under-declared salary) | 200% of the tax and contributions for legal entities; 100% for other taxpayers; plus the amounts due for the whole period | Law 9920/2008 art. 119(3) |
| Tax evasion (false returns or documents) | 100% of the understated amount | Law 9920/2008 art. 116(1) |
| Failure to keep books and records | ALL 10,000 per breach for natural persons in business; ALL 50,000 for legal persons | Law 9920/2008 art. 118 |

**There is no flat 10% late-payment penalty.** The art. 114 penalty is 0.06% a day, capped at 365 days, so at most 21.9%. Fines linked to a tax liability cannot exceed 100% of that liability (art. 111(5)).

**Late-payment interest** (kamatëvonesë) runs on top, from the due date to the payment date, at 120% of the Bank of Albania interbank rate, reset each quarter (art. 76(1), (3)). The rate published by the General Directorate is 7.8% a year from 11.04.2026, confirmed from 08.10.2026. It cannot be waived or appealed, except for a calculation error or a change in the underlying tax (art. 76(4)).

**Employee contributions come first.** An employer that cannot pay everything must still pay in full, on time, the contributions it withheld from employees' pay (ISSH, compulsory insurance page).

## Cross-border points

- **Foreign employees** working in Albania pay contributions on the same terms as Albanians (Law 7703/1993 art. 7; [ISSH, social insurance for foreigners](https://www.issh.gov.al/sigurimet-shoqerore-per-te-huajt-ne-shqiperi/)).
- **Bilateral social security agreements.** ISSH lists agreements applied with Turkey, Belgium, North Macedonia, Hungary, Luxembourg, the Czech Republic, Germany, Austria, Canada, Kosovo, Switzerland, Croatia, Bulgaria, Romania, Montenegro and Italy. Each agreement sets which country's law applies, evidenced by a certificate of coverage ([ISSH, bilateral agreements](https://www.issh.gov.al/shtetet-me-te-cilat-shqiperia-ka-marreveshje/)). Without an agreement and a certificate, Albanian contributions apply from day one.
- **Pay for work done in Albania is Albanian-source income** for a non-resident, and so is pay owed by a resident employer even for work done abroad (Law 29/2023 art. 4). An Albanian employer posting staff abroad keeps withholding TAP. If a treaty gives the right to tax only to the other state, the employer shows the pay on the listëpagesa but computes no TAP (Instruction 26 para. 4.9). See `al-cross-border` for treaty conditions and documents.
- **Foreign employer with no Albanian payroll agent.** A resident employee paid by a non-resident employer for work in Albania declares that income and computes and pays the tax himself, subject to any treaty (Instruction 26 para. 4.8).

## Worked examples

### Example 1: full-time employee, ALL 150,000 a month

Elira works full time for a Tirana company registered for VAT. Her gross pay is ALL 150,000 a month. She has signed the personal status declaration with this employer and has no voluntary pension.

Her pay is between the floor and the ceiling, so the social base is ALL 150,000. The health base is also ALL 150,000. Her gross is above ALL 60,000, so the monthly deduction is ALL 30,000 and the TAP base is ALL 120,000. Employee contributions are not deducted from it. TAP is 13% of ALL 120,000 = ALL 15,600.

Employee: social 9.5% = ALL 14,250; health 1.7% = ALL 2,550. Net pay ALL 117,600. Employer: social 15% = ALL 22,500; health 1.7% = ALL 2,550. Employer cost ALL 175,050. The company pays ALL 57,450 by 20 November 2026 for October.

```oa-check
name: Elira, ALL 150,000 gross a month, one employer with status declaration (2026)
inputs:
  gross: 150000
  social_floor: 50000
  social_ceiling: 186416
  monthly_deduction: 30000
steps:
  - social_base: clamp(gross, social_floor, social_ceiling)
  - health_base: max(gross, social_floor)
  - employee_social: social_base * 0.095
  - employee_health: health_base * 0.017
  - tap_base: gross - monthly_deduction
  - tap: min(tap_base, 170000) * 0.13 + max(tap_base - 170000, 0) * 0.23
  - net_pay: gross - employee_social - employee_health - tap
  - employer_social: social_base * 0.15
  - employer_health: health_base * 0.017
  - employer_cost: gross + employer_social + employer_health
  - total_to_pay: tap + employee_social + employee_health + employer_social + employer_health
expected:
  employee_social: 14250
  employee_health: 2550
  tap: 15600
  net_pay: 117600
  employer_cost: 175050
  total_to_pay: 57450
```

### Example 2: senior employee above the social ceiling

Dritan earns ALL 300,000 a month from one employer and has signed the status declaration there.

His social contributions stop at the ALL 186,416 ceiling. Health has no ceiling, so it runs on ALL 300,000. The TAP base is ALL 300,000 less ALL 30,000 = ALL 270,000: the first ALL 170,000 at 13% (ALL 22,100) and ALL 100,000 at 23% (ALL 23,000), so TAP is ALL 45,100.

Employee: social 9.5% × 186,416 = ALL 17,709.52; health ALL 5,100. Net pay ALL 232,090.48. Employer: social 15% × 186,416 = ALL 27,962.40; health ALL 5,100. Employer cost ALL 333,062.40. Using the full gross for social would overstate employee social by ALL 10,790.48 a month.

If Dritan had a second job, that employer would give no deduction and would apply the scale to its full gross. His total social contributions across both jobs are capped at the amount on the ceiling (Decision 77/2015 ch. III para. 15), and he must file DVAP.

```oa-check
name: Dritan, ALL 300,000 gross a month, above the social ceiling (2026)
inputs:
  gross: 300000
  social_floor: 50000
  social_ceiling: 186416
  monthly_deduction: 30000
steps:
  - social_base: clamp(gross, social_floor, social_ceiling)
  - health_base: max(gross, social_floor)
  - employee_social: social_base * 0.095
  - employee_health: health_base * 0.017
  - tap_base: gross - monthly_deduction
  - tap: min(tap_base, 170000) * 0.13 + max(tap_base - 170000, 0) * 0.23
  - net_pay: gross - employee_social - employee_health - tap
  - employer_social: social_base * 0.15
  - employer_health: health_base * 0.017
  - employer_cost: gross + employer_social + employer_health
  - overstatement_if_uncapped: gross * 0.095 - employee_social
expected:
  employee_social: 17709.52
  employee_health: 5100
  tap: 45100
  net_pay: 232090.48
  employer_social: 27962.40
  employer_cost: 333062.40
  overstatement_if_uncapped: 10790.48
```

## Ask the client first

1. **Has the employee signed the personal status declaration with you, or with another employer?** Only one employer gives the monthly deduction.
2. **Hours a month under the contract.** Under 87 hours changes the social rates to 13.9% and 9.4%; a contract under one week is 0.3% employer only.
3. **Gross pay for the month, including benefits in kind and bonuses.** This sets all three bases and the ceiling test.
4. **Is the employer registered for VAT, and is it an entity or an individual?** This decides monthly or quarterly filing and the size of the late-filing and undeclared-worker fines.
5. **Is the employee foreign, posted from abroad, or working outside Albania?** A coverage certificate under a bilateral agreement, or a treaty, can change who collects.
6. **Any voluntary pension deducted from pay, or a technology-park employer under Law 58/2022?** Both change the bases.

## Sources

The earlier recorded dates below are preserved historical source-index and maintenance records. They do not certify that every listed instrument or paragraph was fully read on that date. Completed, limited reading scopes used for this Guide are listed separately below; they do not extend to unread provisions or procedures.

### Historical source index

| Historical source / recorded scope | URL | Recorded date |
|---|---|---|
| Law No. 29/2023 "Për tatimin mbi të ardhurat", consolidated (General Directorate of Taxes copy), arts. 4, 12, 20, 22 to 24, 61, 65 to 67 | https://tatime.gov.al/wp-content/uploads/2026/09/Ligj-Nr.-29-2023-Per-Tatimin-mbi-te-Ardhurat-i-ndryshuar.pdf | 2026-11-14 |
| General Instruction No. 26 of 8.9.2023: read for consolidated to Instruction No. 9 of 12.3.2026, paras. 4.8, 4.9, 9.4, 24.1, 65, 66 and Annex 2 (listëpagesa filing notes, items 8 to 33) | https://tatime.gov.al/wp-content/uploads/2026/09/Udhezimi-nr-26-date-8.9.2023-Per-tatimin-mbi-te-ardhuart.pdf | 2026-11-14 |
| Law No. 9920/2008 "Për procedurat tatimore", consolidated to Law No. 79/2025, arts. 76, 111, 113 to 119 | https://tatime.gov.al/wp-content/uploads/2026/10/Ligj-Nr-9920-Dt-2008.05.19-perditesuar-1.pdf | 2026-11-14 |
| General Directorate of Taxes, notice "Nga 1 janari 2026, rritet paga minimale dhe maksimale" (14.01.2026): read for the 2026 minimum and maximum contribution bases | https://tatime.gov.al/nga-1-janari-2026-rritet-paga-minimale-dhe-maksimale/ | 2026-11-14 |
| General Directorate of Taxes: read for tax calendar: listëpagesa | https://tatime.gov.al/kalendari_tatimor/listepagesa/ | 2026-11-14 |
| General Directorate of Taxes: read for form models (E-SIG 025/a.1, 025/a.2, 027/a and filing notes) | https://tatime.gov.al/institucioni/publikime/modele-dokumentash-tatimore/ | 2026-11-14 |
| General Directorate of Taxes: read for payroll Q&A | https://tatime.gov.al/pyetje-pergjigje-per-listepagesat/ | 2026-11-14 |
| General Directorate of Taxes: read for interest rates for late-payment interest | https://tatime.gov.al/institucioni/publikime/normat-e-interesit/ | 2026-11-14 |
| Council of Ministers Decision No. 776 of 19.12.2025 on the national minimum wage (ISSH copy): read for the 2026 minimum wage of ALL 50,000 | https://www.issh.gov.al/wp-content/uploads/2026/08/VKM-NR.-776-DATE-19.12.2025-PER-PERCAKTIMIN-E-PAGES-MINIMALE-NE-SHKALLE-VENDI.pdf | 2026-11-14 |
| Council of Ministers Decision No. 77 of 28.1.2015 on compulsory contributions: read for consolidated to Decision No. 702 of 13.11.2024 (ISSH copy), chs. II and III | https://www.issh.gov.al/wp-content/uploads/2026/08/VENDIM-NR.-77-DATE-28.1.2015-PER-KONTRIBUTET-E-DETYRUESHME-DHE-PERFITIMET-NGA-SISTEMI-I-SIGURIMEVE-SHOQERORE-DHE-SIGURIMI-I-KUJDESIT-SHENDETESOR.pdf | 2026-11-14 |
| Law No. 7703/1993 "Për sigurimet shoqërore", consolidated (ISSH copy), arts. 7, 9, 10, 13 | https://www.issh.gov.al/wp-content/uploads/2026/08/LIGJ-NR.-7703-DATE-11.5.1993-PER-SIGURIMET-SHOQERORE-NE-REPUBLIKEN-E-SHQIPERISE-I-NDRYSHUAR-1-1.pdf | 2026-11-14 |
| Instruction No. 23 of 9.12.2014 on collection of compulsory contributions: read for consolidated to Instruction No. 16 of 8.7.2026 (ISSH copy), paras. 4 and 6 | https://www.issh.gov.al/wp-content/uploads/2026/08/UDHEZIM-NR.-23-DATE-09.12.2014-PER-MBLEDHJEN-E-KONTRIBUTEVE-TE-DETYRUESHME-TE-SIGURIMEVE-SHOQERORE-DHE-SHENDETESORE-i-perditesuar.pdf | 2026-11-14 |
| Law No. 10383/2011 on compulsory health insurance, consolidated (FSDKSH), arts. 6 to 8 | https://fsdksh.gov.al/project/ligji-i-fondit/ | 2026-11-14 |
| Social Insurance Institute: read for compulsory insurance | https://www.issh.gov.al/sigurimi-i-detyruar/ | 2026-11-14 |
| Social Insurance Institute: read for social insurance for foreigners | https://www.issh.gov.al/sigurimet-shoqerore-per-te-huajt-ne-shqiperi/ | 2026-11-14 |
| Social Insurance Institute: read for bilateral agreements in force | https://www.issh.gov.al/shtetet-me-te-cilat-shqiperia-ka-marreveshje/ | 2026-11-14 |


### Completed scoped readings used here

| Source | Scope actually read | Official URL | Date read |
|---|---|---|---|
| Law 29/2023, selected employment-tax provisions | Full selected arts. 4, 12, 22, 23, 24, 61, 65, 66 and 67, plus the operative commencement paragraph of art. 72. These establish only their stated tax rules, not every contribution or e-Filing procedure. | https://tatime.gov.al/wp-content/uploads/2026/09/Ligj-Nr.-29-2023-Per-Tatimin-mbi-te-Ardhurat-i-ndryshuar.pdf | 2026-12-02 |
| General Instruction 26/2023, annual self-employed classification pointer | Full paras. 12.7 to 12.8 and the complete 2025 example, used for the annual self-employed reclassification pointer. The new reading does not cover Annex 2, payroll-form fields, para. 24.1, para. 65 or para. 66.4. | https://tatime.gov.al/wp-content/uploads/2026/09/Udhezimi-nr-26-date-8.9.2023-Per-tatimin-mbi-te-ardhuart.pdf | 2026-12-02 |
| Decision 77/2015, selected contribution chapters | Full chapter II points 1 to 8 and chapter III introduction and points 1 to 9, including all table cells. Employee bases, exclusions and the stated contract branches are used here. Exactly 87 hours and two-employer cap allocation are not established by these provisions; old printed fixed amounts are not 2026 parameters. | https://www.issh.gov.al/wp-content/uploads/2026/08/VENDIM-NR.-77-DATE-28.1.2015-PER-KONTRIBUTET-E-DETYRUESHME-DHE-PERFITIMET-NGA-SISTEMI-I-SIGURIMEVE-SHOQERORE-DHE-SIGURIMI-I-KUJDESIT-SHENDETESOR.pdf | 2026-12-02 |
| General Directorate of Taxes, 2026 contribution-base notice | Full notice main body, published 14 January 2026 and effective 1 January 2026: ALL 50,000 minimum, ALL 186,416 social ceiling, employee health gross-pay base and ALL 100,000 self-employed/family health base. The notice does not itself supply contribution percentages. | https://tatime.gov.al/nga-1-janari-2026-rritet-paga-minimale-dhe-maksimale/ | 2026-12-02 |
| Law 9920/2008, reused administrative quotations | Specified quoted provisions in arts. 113 to 116 and 76(1), (3) to (5), used for ordinary filing/payment, incorrect-return, evasion and interest conditions. The 27 November reading is not a complete payroll-penalty review or proof of quarterly interest percentages. | https://tatime.gov.al/wp-content/uploads/2026/10/Ligj-Nr-9920-Dt-2008.05.19-perditesuar-1.pdf | 2026-11-27 |

Not yet confirmed: when and on which form a resident employee of a foreign employer with no Albanian payroll agent pays the tax during the year (Instruction 26 para. 4.8 gives the duty, not the timing); how the listëpagesa rounds contribution and tax amounts (the examples here are unrounded); how the ALL 186,416 social cap is split between two employers in practice (Instruction 23 and listëpagesa categories 8 to 10 set the rules, not worked through today); whether art. 117 (withholding agents) or only art. 114 applies to employee contributions withheld but not paid; the ISSH page still says ALL 10,000 for every late listëpagesa and Instruction 23 para. 6.2 still says ALL 500,000 or 250,000 for an undeclared worker, while the consolidated Law 9920/2008 arts. 113 and 119 give the amounts in the table (this skill follows the law); whether the E-SIG 025/a form codes on tatime.gov.al match the current e-Filing screens; the E-SIG 027/a filing notes on tatime.gov.al still say the form goes in at least 48 hours before work starts, while Instruction 23/2014 para. 4.1 (consolidated to 2026) and Law 9920/2008 art. 119(1) say at least one calendar day (this skill follows the law).

> Contributed by OpenAccountants.

## Historical sections preserved from the previous Guide

This appendix preserves the original historical text, including its years, dates, transaction identities, financial inputs, calculations and research gaps. It is not a current filing method. Every legal or tax-classification outcome in these historical sections is non-usable and remains Open pending evidence for its own period. The current 2026 worked examples above remain separate. Check this point with one of our partner accountants.

### Historical section 1

````markdown
## Section 6 -- Conservative Defaults

When inputs are ambiguous, apply these defaults and flag the assumption to the user:

- **1. Monthly withholding table** — Use the PwC 2025 monthly table (50,000 / 60,000 / 200,000 ALL break-points), NOT the outdated table on the tatime.gov.al English page (30,000 / 150,000 / 15,600 ALL), which reflects the pre-2024 Law 8438/1998 regime.  _(PwC; caveat Section 11)_
- **2. Contribution base (2025)** — Apply social-insurance floor 40,000 ALL and ceiling 176,416 ALL. For periods from 1 January 2026, the floor becomes 50,000 ALL and the ceiling rises (exact 2026 ceiling unresolved — see Section 5.1).
- **3. Health insurance base** — The 1.7% employer + 1.7% employee health components are computed on full gross with no cap or floor; apply the cap/floor only to the 15%/9.5% social-insurance components.
- **4. PIT band determination** — Determine the PIT band from monthly gross salary per the PwC table. (The alternative — deducting 11.2% contributions before PIT — is flagged as a research gap in Section 2.3; do not silently switch methods.)
- **5. Currency** — All amounts in ALL. Never assume EUR.
- **6. Residence** — Assume the employee is an Albanian tax resident unless told otherwise (worldwide-income basis). For non-residents, only Albania-sourced employment income is taxed.  _(PwC)_

````

### Historical section 2

````markdown
## Section 7 -- Required Inputs and Refusal Catalogue

### 7.1 Required inputs (must have before computing)

**Required inputs table**

| Input | Why needed |
| --- | --- |
| Monthly **gross** salary in ALL | Drives PIT band, social base (subject to floor/ceiling), and health base |
| Pay period (month/year) | Determines which floor/ceiling and minimum wage apply (2025 vs 2026 differ) |
| Employee tax residence (resident / non-resident) | Resident = worldwide; non-resident = Albania-source only |
| Whether the employee has more than one employer | Triggers mandatory DIVA annual filing (Section 9) |
| Full-time / part-time and hours | Affects whether the 40,000 ALL social floor binds (part-time / partial month) |
| Employer registration status with GDT | Must be registered before running payroll; foreign employers too |

### 7.2 Refusal catalogue — STOP and ask rather than guess

**Refusal catalogue table**

| Situation | Action |
| --- | --- |
| Salary stated in EUR or another currency | **Refuse to compute.** Ask for the ALL gross amount (or the FX basis the employer uses). |
| Pay period in 2026 or later | Compute using 2025 figures **only if** the user confirms; otherwise flag that the floor (50,000 ALL) and ceiling changed and the 2026 ceiling is unresolved (Section 5.1). |
| Employee may be a non-resident | Confirm residence; do not apply worldwide basis to a non-resident. |
| User asks for the "official" monthly table and quotes the tatime.gov.al 30,000/150,000 figures | Do not use them — explain they are the pre-2024 regime; use the PwC 2025 table (Section 11). |
| Self-employed / sole trader, not an employee | Out of scope — direct to the self-employed/income-tax skill (Section 4.2). |
| Request to compute exact penalty amounts for late filing / unregistered workers | State the 10% late-payment penalty + interest (sourced) and flag that exact administrative-fine figures are unconfirmed (Section 10). |
| Net-to-gross "gross-up" with a target net | Possible but iterative; state that the result is an estimate and that the contributions-vs-PIT ordering gap (Section 2.3) affects the answer. |

````

### Historical section 3

````markdown
## Section 8 -- Transaction / Payment Pattern Library

Deterministic classification of typical Albanian bank-statement lines (descriptions appear in Albanian and English). Match on the **uppercased** description.

### 8.1 Salary credits (to employees)

**Salary credits table**

| Pattern (ALL bank statement) | Classification |
| --- | --- |
| `PAGE`, `PAGESA`, `PAGA NETO`, `RROGA` | Net salary payment |
| `SALARY`, `NET SALARY`, `WAGES` | Net salary payment |
| `PAGESE PAGE [emri]` | Net salary to named employee |
| `PARADHENIE PAGE`, `ADVANCE SALARY` | Salary advance — reconcile against month-end net |
| `BONUS`, `SHPERBLIM` | Bonus — taxable employment income |

### 8.2 Employer debits to the State (GDT / ISSH)

**Employer debits table**

| Pattern | Classification |
| --- | --- |
| `DPT`, `TATIME`, `GDT`, `TAP` (tatimi mbi te ardhurat personale) | PIT withheld remitted to GDT |
| `SIGURIME SHOQERORE`, `KONTRIBUTE SHOQERORE`, `SOCIAL INSURANCE` | Social-insurance contribution (employer + employee share remitted together) |
| `SIGURIME SHENDETESORE`, `HEALTH INSURANCE` | Health-insurance contribution (employer + employee share) |
| `ISSH`, `INSTITUTI I SIGURIMEVE SHOQERORE` | Social-insurance institute remittance |
| `LISTA E PAGAVE`, `PAYROLL LIST` | Combined monthly payroll-list payment (PIT + social + health) |

### 8.3 Non-payroll / not income

**Non-payroll table**

| Pattern | Classification |
| --- | --- |
| `RIMBURSIM`, `REFUND` | Reimbursement / refund — not salary |
| `SHPENZIM UDHETIMI`, `TRAVEL EXPENSE` | Expense reimbursement — review for taxability |
| `KESTI KREDISE`, `LOAN REPAYMENT` | Loan deduction — not an employer cost |

````

### Historical section 4

````markdown
## Section 9 -- Worked Examples

All figures in ALL, tax year 2025. Social base = gross clamped to [40,000 ; 176,416]; health base = full gross; PIT per the PwC monthly table (Section 2.2). Each line is recomputed end-to-end below.

### Example A — Gross 45,000 ALL/month (within social band, below PIT threshold)

**Example A table**

| Line | Computation | Amount |
| --- | --- | --- |
| Gross | — | 45,000.00 |
| Social base | 45,000 within [40,000;176,416] | 45,000.00 |
| Employee social | 9.5% × 45,000 | 4,275.00 |
| Employee health | 1.7% × 45,000 | 765.00 |
| **Employee contributions** | 4,275 + 765 | **5,040.00** |
| PIT | gross ≤ 50,000 → 0% | 0.00 |
| **Net pay** | 45,000 − 5,040 − 0 | **39,960.00** |
| Employer social | 15% × 45,000 | 6,750.00 |
| Employer health | 1.7% × 45,000 | 765.00 |
| **Employer contributions** | 6,750 + 765 | **7,515.00** |
| **Total employer cost** | 45,000 + 7,515 | **52,515.00** |

### Example B — Gross 55,000 ALL/month (50,001–60,000 PIT band)

**Example B table**

| Line | Computation | Amount |
| --- | --- | --- |
| Gross | — | 55,000.00 |
| Social base | 55,000 within band | 55,000.00 |
| Employee social | 9.5% × 55,000 | 5,225.00 |
| Employee health | 1.7% × 55,000 | 935.00 |
| **Employee contributions** | 5,225 + 935 | **6,160.00** |
| PIT | 0% on first 35,000; 13% × (55,000 − 35,000) = 13% × 20,000 | 2,600.00 |
| **Net pay** | 55,000 − 6,160 − 2,600 | **46,240.00** |
| Employer social | 15% × 55,000 | 8,250.00 |
| Employer health | 1.7% × 55,000 | 935.00 |
| **Employer contributions** | 8,250 + 935 | **9,185.00** |
| **Total employer cost** | 55,000 + 9,185 | **64,185.00** |

### Example C — Gross 120,000 ALL/month (above 60,000 band, below ceiling and below 200,000)

**Example C table**

| Line | Computation | Amount |
| --- | --- | --- |
| Gross | — | 120,000.00 |
| Social base | 120,000 < 176,416 | 120,000.00 |
| Employee social | 9.5% × 120,000 | 11,400.00 |
| Employee health | 1.7% × 120,000 | 2,040.00 |
| **Employee contributions** | 11,400 + 2,040 | **13,440.00** |
| PIT | 0% on first 30,000; 13% × (120,000 − 30,000) = 13% × 90,000 | 11,700.00 |
| **Net pay** | 120,000 − 13,440 − 11,700 | **94,860.00** |
| Employer social | 15% × 120,000 | 18,000.00 |
| Employer health | 1.7% × 120,000 | 2,040.00 |
| **Employer contributions** | 18,000 + 2,040 | **20,040.00** |
| **Total employer cost** | 120,000 + 20,040 | **140,040.00** |

### Example D — Gross 250,000 ALL/month (above social ceiling AND above 200,000 PIT cutover)

**Example D table**

| Line | Computation | Amount |
| --- | --- | --- |
| Gross | — | 250,000.00 |
| Social base | capped at ceiling | 176,416.00 |
| Employee social | 9.5% × 176,416 | 16,759.52 |
| Employee health | 1.7% × 250,000 (uncapped) | 4,250.00 |
| **Employee contributions** | 16,759.52 + 4,250 | **21,009.52** |
| PIT | 22,100 + 23% × (250,000 − 200,000) = 22,100 + 23% × 50,000 = 22,100 + 11,500 | 33,600.00 |
| **Net pay** | 250,000 − 21,009.52 − 33,600 | **195,390.48** |
| Employer social | 15% × 176,416 | 26,462.40 |
| Employer health | 1.7% × 250,000 | 4,250.00 |
| **Employer contributions** | 26,462.40 + 4,250 | **30,712.40** |
| **Total employer cost** | 250,000 + 30,712.40 | **280,712.40** |

### Example E — Minimum wage, gross 40,000 ALL/month (floor edge)

**Example E table**

| Line | Computation | Amount |
| --- | --- | --- |
| Gross | — | 40,000.00 |
| Social base | = floor 40,000 | 40,000.00 |
| Employee social | 9.5% × 40,000 | 3,800.00 |
| Employee health | 1.7% × 40,000 | 680.00 |
| **Employee contributions** | 3,800 + 680 | **4,480.00** |
| PIT | gross ≤ 50,000 → 0% | 0.00 |
| **Net pay** | 40,000 − 4,480 − 0 | **35,520.00** |
| Employer social | 15% × 40,000 | 6,000.00 |
| Employer health | 1.7% × 40,000 | 680.00 |
| **Employer contributions** | 6,000 + 680 | **6,680.00** |
| **Total employer cost** | 40,000 + 6,680 | **46,680.00** |

### Example F — Part-time, gross 30,000 ALL/month (below social floor)

A part-time / partial-month wage can be below the 40,000 ALL social floor. The **social** components are computed on the **40,000 floor**, while the **health** components use the **actual gross** (no floor).

**Example F table**

| Line | Computation | Amount |
| --- | --- | --- |
| Gross | — | 30,000.00 |
| Social base | floored at 40,000 | 40,000.00 |
| Employee social | 9.5% × 40,000 | 3,800.00 |
| Employee health | 1.7% × 30,000 (no floor) | 510.00 |
| **Employee contributions** | 3,800 + 510 | **4,310.00** |
| PIT | gross ≤ 50,000 → 0% | 0.00 |
| **Net pay** | 30,000 − 4,310 − 0 | **25,690.00** |
| Employer social | 15% × 40,000 | 6,000.00 |
| Employer health | 1.7% × 30,000 | 510.00 |
| **Employer contributions** | 6,000 + 510 | **6,510.00** |
| **Total employer cost** | 30,000 + 6,510 | **36,510.00** |

> **[RESEARCH GAP — reviewer to confirm]** The exact treatment of a sub-floor part-time / partial-month wage (whether the 40,000 ALL floor is pro-rated for part-time, or applied in full) was not confirmed from a primary source. Example F applies the full floor conservatively; a licensed Albanian accountant should confirm the pro-ration rule.

````

### Historical section 5

````markdown
## Section 11 -- Tier 2 Catalogue (reviewer judgement required)

These items require a licensed Albanian accountant's judgement and/or confirmation against primary sources before reliance.
1. **Monthly bracket discrepancy.** The tatime.gov.al English page still displays an **outdated** monthly table (0% to 30,000; 13% on 30,001–150,000; 15,600 ALL + 23% over 150,000) reflecting the pre-2024 **Law 8438/1998** regime. The current 2025 structure (Law 29/2023) is the **PwC** table used in this skill (50,000 / 60,000 / 200,000 break-points). A reviewer should confirm the exact monthly withholding formula against current GDT Albanian-language guidance and the payroll software, including the phased-deduction mechanics of the 50,000–60,000 band (reportedly linked to standard annual deduction tiers of 600,000 / 420,000 / 360,000 ALL).
2. **Contributions-vs-PIT ordering** (Section 2.3) — confirm whether the 11.2% employee contributions are deducted before PIT.
3. **2026 social ceiling** (Section 5.1) — HLB (186,416 ALL) vs Karanovic/secondary (220,520 ALL); confirm from ISSH/GDT before applying any 2026 period.
4. **Penalty amounts** (Section 10, rule 15 and below) — the 10% late-payment penalty + interest is from secondary summaries; exact administrative fines for late payroll declaration and for unregistered workers must be confirmed against the primary text of Law No. 9920/2008.
5. **Part-time social floor** pro-ration (Section 9, Example F).
6. **DIVA scope** for a given employee (single vs multiple employers, other non-final-withholding income) — confirm filing obligation (Section 12.2).

### 12.1 Monthly — Payroll list ("Lista e pagave")

**Monthly payroll list filing table**  _(PwC; tatime.gov.al; Rivermate)_

| Form | Purpose | Deadline | Source |
| --- | --- | --- | --- |
| Monthly payroll / withholding & contributions declaration ("Lista e pagave") | Declare and pay employees' PIT withheld plus employer + employee social and health contributions, filed electronically via the GDT portal | By the **20th** of the month following the payroll period | PwC; tatime.gov.al; Rivermate |

### 12.2 Annual — DIVA

**Annual DIVA filing table**  _(PwC — Tax administration; tatime.gov.al)_

| Form | Purpose | Deadline | Source |
| --- | --- | --- | --- |
| Annual Individual Income Declaration — DIVA (Deklarata Individuale Vjetore e te Ardhurave) | Year-end reconciliation of total income; balance of tax due | **31 March** of the year following the tax year | PwC — Tax administration; tatime.gov.al |

- **DIVA filing triggers** — Resident with annual taxable income over 1,200,000 ALL; or individuals with more than one employer (any amount); or other non-final-withholding income over 50,000 ALL. Self-employed / traders always file.  _(PwC — Tax administration)_

````

### Historical section 6

````markdown
## Section 15 -- Excel Working Paper Template

**Excel working paper template**  _(input)_

| Row | Label | Formula / source |
| --- | --- | --- |
| 1 | Employee name | input |
| 2 | Pay period (month/year) | input |
| 3 | Tax residence (R/NR) | input |
| 4 | **Gross salary** | input |
| 5 | Social base | `=MIN(MAX(B4,40000),176416)` (2025 floor/ceiling) |
| 6 | Health base | `=B4` (full gross, no cap) |
| 7 | Employee social (9.5%) | `=B5*0.095` |
| 8 | Employee health (1.7%) | `=B6*0.017` |
| 9 | **Employee contributions** | `=B7+B8` |
| 10 | PIT band | `=IF(B4<=50000,"0%",IF(B4<=60000,"50-60k",">60k"))` |
| 11 | **PIT withheld** | `=IF(B4<=50000,0,IF(B4<=60000,(B4-35000)*0.13,IF(B4<=200000,(B4-30000)*0.13,22100+(B4-200000)*0.23)))` |
| 12 | **Net pay** | `=B4-B9-B11` |
| 13 | Employer social (15%) | `=B5*0.15` |
| 14 | Employer health (1.7%) | `=B6*0.017` |
| 15 | **Employer contributions** | `=B13+B14` |
| 16 | **Total employer cost** | `=B4+B15` |
| 17 | Monthly remittance to GDT | `=B11+B9+B15` (PIT + employee + employer contributions) |

Reproduce this layout in a single worksheet (one column per employee, or one row per employee for a register). All cells in ALL.

**Cross-check against Example C (gross 120,000):** row 5 = 120,000; row 7 = 11,400; row 8 = 2,040; row 9 = 13,440; row 11 = (120,000−30,000)×0.13 = 11,700; row 12 = 94,860; row 15 = 20,040; row 16 = 140,040. ✓ Matches Example C exactly.

````

### Historical section 7

````markdown
## Section 16 -- Bank Statement / Terminology Reading Guide

**Albanian to English payroll terminology**

| Albanian | English |
| --- | --- |
| Paga / Rroga | Salary / wage |
| Paga bruto | Gross salary |
| Paga neto | Net salary |
| Lista e pagave | Payroll list (monthly declaration) |
| Tatimi mbi te ardhurat personale (TAP) | Personal income tax (PIT) |
| Sigurime shoqerore | Social insurance |
| Sigurime shendetesore | Health insurance |
| Kontribute | Contributions |
| Paga minimale | Minimum wage |
| Drejtoria e Pergjithshme e Tatimeve (DPT) | General Directorate of Taxation (GDT) |
| Instituti i Sigurimeve Shoqerore (ISSH) | Social Insurance Institute |
| Deklarata Individuale Vjetore e te Ardhurave (DIVA) | Annual Individual Income Declaration |
| Shperblim / Bonus | Bonus |
| Paradhenie page | Salary advance |
| Gjobe | Penalty / fine |
| Interes | Interest |

````

### Historical section 8

````markdown
## Section 17 -- Onboarding Fallback

If the user has not provided enough to run payroll, collect in this order:
1. Monthly **gross** salary in ALL (refuse if given in EUR — Section 7.2).
2. Pay period (month + year) — confirm 2025 vs 2026 figures.
3. Tax residence (resident / non-resident).
4. Whether the employee has more than one employer (DIVA trigger).
5. Full-time / part-time and contracted hours (floor edge — Section 9 Example F).
6. Confirm the employer is registered with the GDT and the employee was registered ≥ 1 day before starting (Section 10, rule 14).

If any required input is missing, state what is missing and **do not** fabricate a figure.

````

### Historical section 9

````markdown
## Section 18 -- Interaction with Other Skills

**Interaction with other skills table**

| Scenario | Skill to Use |
| --- | --- |
| Employee payroll (PIT + social + health) | **This skill (albania-payroll.md)** |
| Self-employed / sole-trader income & contributions | albania-income-tax.md / albania-self-employed.md |
| Albania VAT (TVSH) returns | albania-vat-return.md |
| Albania corporate income tax | albania-corporate-tax.md |
| Albania bookkeeping | albania-bookkeeping.md |

### Key handoff points

- **Payroll → Bookkeeping:** gross wages and the 16.7% employer contributions are expenses; PIT withheld and the 11.2% employee contributions are liabilities until remitted on the 20th.
- **Payroll → Income Tax:** the year's withholding feeds the employee's DIVA reconciliation where a DIVA filing is required (Section 12.2).

### 19.1 Sources

**Sources table**

| # | Title | Publisher | URL |
| --- | --- | --- | --- |
| 1 | Albania — Individual — Taxes on personal income | PwC Worldwide Tax Summaries | https://taxsummaries.pwc.com/albania/individual/taxes-on-personal-income |
| 2 | Albania — Individual — Other taxes (social and health insurance) | PwC Worldwide Tax Summaries | https://taxsummaries.pwc.com/albania/individual/other-taxes |
| 3 | Albania — Individual — Tax administration | PwC Worldwide Tax Summaries | https://taxsummaries.pwc.com/albania/individual/tax-administration |
| 4 | Albania — Individual — Significant developments | PwC Worldwide Tax Summaries | https://taxsummaries.pwc.com/albania/individual/significant-developments |
| 5 | Taxation of Employment Income in 2024 | KPMG Albania | https://kpmg.com/al/en/insights/2023/09/taxation-of-employment-income-in-2024.html |
| 6 | Increase of the Minimum Wage in Albania from 1 January 2026 | HLB Albania | https://www.hlb.al/increase-of-the-minimum-wage-in-albania-from-1-january-2026-what-changes-for-employers-and-employees/ |
| 7 | Albania Adopts New Decision on National Minimum Wage (No. 776/2025) | Karanovic & Partners | https://www.karanovicpartners.com/news/albania-adopts-new-decision-on-national-minimum-wage/ |
| 8 | Tax on personal income | General Directorate of Taxation (tatime.gov.al) | https://www.tatime.gov.al/eng/c/4/96/108/tax-on-personal-income |
| 9 | Employment Taxes in Albania | Rivermate | https://www.rivermate.com/guides/albania/taxes |
| 10 | How to Run Payroll in Albania | Playroll | https://www.playroll.com/payroll/albania |

### 19.2 Test Suite (numbered — recompute to confirm any change)

**Test suite table**

| # | Input | Expected output | Recomputation |
| --- | --- | --- | --- |
| 1 | Gross 45,000 | Net 39,960; employer cost 52,515 | Ex. A — emp. contrib 5,040; PIT 0 |
| 2 | Gross 55,000 | Net 46,240; PIT 2,600; employer cost 64,185 | Ex. B — 13% × 20,000 = 2,600 |
| 3 | Gross 120,000 | Net 94,860; PIT 11,700; employer cost 140,040 | Ex. C — 13% × 90,000 = 11,700 |
| 4 | Gross 250,000 | Net 195,390.48; PIT 33,600; employer cost 280,712.40 | Ex. D — social capped at 176,416; PIT 22,100 + 23% × 50,000 |
| 5 | Gross 40,000 (min wage) | Net 35,520; PIT 0; employer cost 46,680 | Ex. E — floor binds at 40,000 |
| 6 | Gross 30,000 part-time | Net 25,690; PIT 0; employer cost 36,510 | Ex. F — social on 40,000 floor; health on 30,000 |
| 7 | Annual income 2,040,000 | Marginal rate steps 13% → 23% above this | Section 2.1 statutory threshold |
| 8 | Contribution totals | Employee 11.2%; employer 16.7%; combined 27.9% | Section 4.1 — all three additions reconcile |
| 9 | Monthly remittance, gross 120,000 | 11,700 + 13,440 + 20,040 = 45,180 to GDT | Template row 17 |
| 10 | Deadlines | Monthly list by 20th; DIVA by 31 March | Section 12 |

````

### Historical section 10

````markdown
## PROHIBITIONS

- **Non-ALL currency refusal** — NEVER compute Albanian payroll in EUR or any non-ALL currency — refuse and ask for the ALL gross.
- **Outdated monthly table prohibition** — NEVER use the outdated tatime.gov.al English monthly table (30,000 / 150,000 / 15,600) — it reflects the pre-2024 Law 8438/1998 regime; use the PwC 2025 table.
- **Floor/ceiling not applicable to health** — NEVER apply the social-insurance floor/ceiling to the health-insurance components — health (1.7% each) is on full gross with no cap or floor.
- **No health cap** — NEVER apply the 1.7% health cap — there is none.
- **2025 figures not for 2026 without flag** — NEVER apply 2025 figures (floor 40,000 / ceiling 176,416 / min wage 40,000) to a 2026 or later period without flagging the 1 Jan 2026 changes and the unresolved 2026 ceiling.
- **Employer on-cost must be included** — NEVER omit the employer 16.7% on-cost when quoting total employment cost.
- **Penalty amounts uncertain** — NEVER state exact penalty/fine amounts for late declaration or unregistered workers as confirmed — they are research gaps pending primary-source confirmation.
- **Monthly deadline must not be missed** — NEVER miss the monthly payroll-list deadline (20th of the following month) — 10% penalty + interest applies.
- **Computations not definitive** — NEVER present payroll computations as definitive — label them estimated and direct the user to a licensed Albanian accountant.
- **Disclose assumption on method switching** — NEVER silently switch between the gross-basis PIT table and the contributions-first method (Section 2.3) — disclose the assumption.

````
