---
name: ma-social-contributions
description: "Morocco social contributions for tax year 2026, CNSS, AMO and pension cover for self-employed workers (TNS), auto-entrepreneurs, CPU payers and those who hire. Covers the flat income base set by category decree, the multiples for traders, artisans and accounts-keeping individuals, registration, payment and refunds of over-paid contributions. Check the applicable contribution notice and current decree before calculating a liability. The 2027 income tax change gives no basis here for reducing CNSS payments. Use for CNSS auto-entrepreneur, AMO Maroc, cotisation CNSS independant, TNS, retraite TNS, couverture sociale. Payslips and IR on salaries are in morocco-payroll, auto-entrepreneur tax in ma-auto-entrepreneur, CPU in ma-cpu."
version: 2.1
jurisdiction: MA
tax_year: 2026
last_updated: 2026-12-22
type: computation
depends_on:
  - social-contributions-workflow-base
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: payroll
---

# Morocco social contributions, tax year 2026

Keep Moroccan terms (CNSS, AMO, TNS, retraite, SMIG, DGI) and reply in the user's language: English, French or Darija.

## Who this applies to

Identify the category on the CNSS record before selecting a formula. This Guide compares published decrees. Confirm that the applicable text, rate and category still cover the period before quoting a liability. Stop if evidence is missing.

- **Self-employed workers (TNS).** Laws 98-15 and 99-15 concern basic medical insurance (AMO) and pensions. Check each scheme separately. Decree 2-21-751 covers traders and artisans keeping accounts. Decree 2-22-858 covers individuals keeping accounts. Where both descriptions fit, resolve the category first. Decree 2-22-337 covers artisanal fishing-boat owners outside the social security scheme specified in article 1.
- **Auto-entrepreneurs and CPU payers.** Check the separate regime and turnover records in `ma-auto-entrepreneur` or `ma-cpu`. Never borrow a multiple from another category.
- **Owners with staff.** Examine personal cover separately from employee payroll. Use `morocco-payroll` for salary records and withholding. Route business income tax to `morocco-professional-income-tax` and VAT to `morocco-vat`. Refer company forms separately.
- **Regulated professions and other workers.** Find the specific decree, effective date and compulsory coverage conditions before calculating anything.

## Rates, bands and thresholds

The comparison uses annual net profit in MAD. V is the statutory non-agricultural minimum hourly wage multiplied by normal annual non-agricultural hours under Labour Code articles 356 and 184. Keep the annual and monthly units separate. These are decree formulas. Current wage, hours and contribution rates remain unconfirmed.

| Category and annual net profit | Flat income | Decree and conditions | Source URL |
|---|---|---|---|
| Traders and artisans keeping accounts, simplified net result | 1 × V | 2-21-751 art. 4 only | https://adala.justice.gov.ma/api/uploads/2024/10/15/%D9%85%D8%B1%D8%B3%2099.15%20%D8%A8%D8%A5%D8%AD%D8%AF%D8%A7%D8%AB%20%D9%86%D8%B8%D8%A7%D9%85%20%D9%84%D9%84%D9%85%D8%B9%D8%A7%D8%B4%D8%A7%D8%AA%D8%8C%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D9%8A%D9%86%20%D8%A8%D9%81%D8%A6%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%8A%D9%86-1728986059258.pdf |
| Traders and artisans keeping accounts, real net result, up to 50,000 | 2 × V | 2-21-751 art. 4, returns filed from 1 Jan 2023 after initial period, subject to return | https://adala.justice.gov.ma/api/uploads/2024/10/15/%D9%85%D8%B1%D8%B3%2099.15%20%D8%A8%D8%A5%D8%AD%D8%AF%D8%A7%D8%AB%20%D9%86%D8%B8%D8%A7%D9%85%20%D9%84%D9%84%D9%85%D8%B9%D8%A7%D8%B4%D8%A7%D8%AA%D8%8C%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D9%8A%D9%86%20%D8%A8%D9%81%D8%A6%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%8A%D9%86-1728986059258.pdf |
| Traders and artisans keeping accounts, real net result, over 50,000 through 100,000 | 3 × V | 2-21-751 art. 4, returns filed from 1 Jan 2023 after initial period, subject to return | https://adala.justice.gov.ma/api/uploads/2024/10/15/%D9%85%D8%B1%D8%B3%2099.15%20%D8%A8%D8%A5%D8%AD%D8%AF%D8%A7%D8%AB%20%D9%86%D8%B8%D8%A7%D9%85%20%D9%84%D9%84%D9%85%D8%B9%D8%A7%D8%B4%D8%A7%D8%AA%D8%8C%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D9%8A%D9%86%20%D8%A8%D9%81%D8%A6%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%8A%D9%86-1728986059258.pdf |
| Traders and artisans keeping accounts, real net result, over 100,000 through 150,000 | 4 × V | 2-21-751 art. 4, returns filed from 1 Jan 2023 after initial period, subject to return | https://adala.justice.gov.ma/api/uploads/2024/10/15/%D9%85%D8%B1%D8%B3%2099.15%20%D8%A8%D8%A5%D8%AD%D8%AF%D8%A7%D8%AB%20%D9%86%D8%B8%D8%A7%D9%85%20%D9%84%D9%84%D9%85%D8%B9%D8%A7%D8%B4%D8%A7%D8%AA%D8%8C%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D9%8A%D9%86%20%D8%A8%D9%81%D8%A6%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%8A%D9%86-1728986059258.pdf |
| Traders and artisans keeping accounts, real net result, over 150,000 through 200,000 | 5 × V | 2-21-751 art. 4, returns filed from 1 Jan 2023 after initial period, subject to return | https://adala.justice.gov.ma/api/uploads/2024/10/15/%D9%85%D8%B1%D8%B3%2099.15%20%D8%A8%D8%A5%D8%AD%D8%AF%D8%A7%D8%AB%20%D9%86%D8%B8%D8%A7%D9%85%20%D9%84%D9%84%D9%85%D8%B9%D8%A7%D8%B4%D8%A7%D8%AA%D8%8C%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D9%8A%D9%86%20%D8%A8%D9%81%D8%A6%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%8A%D9%86-1728986059258.pdf |
| Traders and artisans keeping accounts, real net result, above 200,000 | 6 × V | 2-21-751 art. 4, returns filed from 1 Jan 2023 after initial period, subject to return | https://adala.justice.gov.ma/api/uploads/2024/10/15/%D9%85%D8%B1%D8%B3%2099.15%20%D8%A8%D8%A5%D8%AD%D8%AF%D8%A7%D8%AB%20%D9%86%D8%B8%D8%A7%D9%85%20%D9%84%D9%84%D9%85%D8%B9%D8%A7%D8%B4%D8%A7%D8%AA%D8%8C%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D9%8A%D9%86%20%D8%A8%D9%81%D8%A6%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%8A%D9%86-1728986059258.pdf |
| Other individuals keeping accounts, simplified net result | 1 × V | 2-22-858 art. 4 only | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf |
| Other individuals keeping accounts, real net result, up to 50,000 | 2 × V | 2-22-858 art. 4 after initial period, subject to return | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf |
| Other individuals keeping accounts, real net result, over 50,000 through 100,000 | 3 × V | 2-22-858 art. 4 after initial period, subject to return | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf |
| Other individuals keeping accounts, real net result, over 100,000 through 150,000 | 4 × V | 2-22-858 art. 4 after initial period, subject to return | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf |
| Other individuals keeping accounts, real net result, over 150,000 through 200,000 | 5 × V | 2-22-858 art. 4 after initial period, subject to return | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf |
| Other individuals keeping accounts, real net result, above 200,000 | 6 × V | 2-22-858 art. 4 after initial period, subject to return | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf |
| Artisanal fishing-boat owner | 0.75 × V | 2-22-337 arts. 1 and 4, excludes those already subject to the specified social security scheme | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf |

The French translation of decree 2-22-859 in [BO 7376, p. 222](https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf) gives overlapping conditions at 50,000. The [Justice Ministry’s Arabic consolidation of 2-21-751, art. 4](https://adala.justice.gov.ma/api/uploads/2024/10/15/%D9%85%D8%B1%D8%B3%2099.15%20%D8%A8%D8%A5%D8%AD%D8%AF%D8%A7%D8%AB%20%D9%86%D8%B8%D8%A7%D9%85%20%D9%84%D9%84%D9%85%D8%B9%D8%A7%D8%B4%D8%A7%D8%AA%D8%8C%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D9%8A%D9%86%20%D8%A8%D9%81%D8%A6%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%8A%D9%86-1728986059258.pdf) expressly places profit **above** 50,000 through 100,000 in the third band. With the ordinary real-result test, 50,000 gives twice V and 50,000.01 gives three times V. These are hypothetical reported amounts. Confirm the applicable return rounding rules separately. For traders and artisans, article 2 of decree 2-22-859 applies the amended real-result bands to returns filed from 1 January 2023. Retrieve the earlier version for older filings.

## The base

For both accounts-keeping categories under the real net result regime, article 4 of each decree overrides the profit table at the start. Use twice V from the first of the month after bookkeeping starts through the end of the month the first tax return is due. If that first return is missing, subsequent periods use six times V provisionally. Update the year using the return when filed. A loss or nil income alone does not establish a nil contribution.

Check what was actually paid. When the return puts the year at two, three, four or five times V and contributions were paid at six, CNSS refunds the difference automatically and notifies the contributor. Count at most three months from **CNSS receipt of the return from the DGI**. Verify that date before treating a refund as late. See [2-21-751 art. 4](https://adala.justice.gov.ma/api/uploads/2024/10/15/%D9%85%D8%B1%D8%B3%2099.15%20%D8%A8%D8%A5%D8%AD%D8%AF%D8%A7%D8%AB%20%D9%86%D8%B8%D8%A7%D9%85%20%D9%84%D9%84%D9%85%D8%B9%D8%A7%D8%B4%D8%A7%D8%AA%D8%8C%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D9%8A%D9%86%20%D8%A8%D9%81%D8%A6%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%8A%D9%86-1728986059258.pdf) and [2-22-858 art. 4](https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf).

For each confirmed scheme, multiply the verified contribution base for the period by its applicable rate. Add the amounts for covered schemes only. Check a current CNSS notice against the category decree. Never treat V as a monthly base or assume a pension election leaves the base unchanged.

**2027 income tax boundary.** Under [Finance Law 60-26, art. 7, CGI 247-XXXXIX](https://www.sgg.gov.ma/BO/FR/2873/2026/BO_7568-bis_Fr.pdf), the 50% reduction concerns the fraction of the income tax base corresponding to turnover paid electronically for eligible individuals under the simplified net result, CPU and auto-entrepreneur regimes from 1 January 2027 through 31 December 2031. Keep 2026 separate. This provision alone cannot justify halving a CNSS base, rate or payment. Confirm any effect on the supplementary amount independently.

## Deadlines and filing

1. **Find the registration start.** For traders and artisans keeping accounts, article 3 of 2-21-751 gives the first of the month after bookkeeping starts. For those already keeping accounts when the decree entered into force it gives 1 January 2022. Under article 3 of 2-22-858, use the first day of the month after bookkeeping starts, except that those keeping accounts before 1 November 2022 start on 1 December 2022. For covered fishing-boat owners, article 3 of 2-22-337 uses the first of the month after the conditions are met.
2. **Apply by the last day of the effective month.** Article 2 of each of these three decrees provides for the CNSS platform, an agency near home or work, or an approved partner. Use the prescribed form and documents and keep the acknowledgement. Check the current channel before filing.
3. **Check the payment period.** Articles 5 and 6 of 2-22-858 and 2-22-337 use the flat income and monthly payments from the first day of each month due. For 2-21-751, check article 6 and the notice for the applicable frequency. When monthly, the period runs from the first day of the month due. Obtain the actual last payment date separately.
4. **Auto-entrepreneurs.** Under [2-21-928 art. 2 as amended by 2-22-208](https://adala.justice.gov.ma/api/uploads/2026/01/28/D%C3%A9cret%20n%C2%B0%202-22-208%20modifiant%20et%20compl%C3%A9tant%20le%20d%C3%A9cret%20n%C2%B0%202-21-928%20pris%20pour%20l%E2%80%99application%20de%20la%20loi%20n%C2%B0%20%2098-15%20relative%20au%20r%C3%A9gime%20de%20l%E2%80%99assurance%20maladie-1769609323261.pdf), registration takes effect on the first day of the month after the month in which the first turnover declaration is due. For those registered by 31 December 2021 the date is 1 February 2022. For example, a first declaration due in December 2026 gives a 1 January 2027 start under that rule. Check for later changes first. [Law 114-13 arts. 5–6](https://www.sgg.gov.ma/Portals/0/BO/2015/BO_6344_Fr.pdf) connects the periodic turnover declaration and concurrent payments. Check implementing conditions, the channel, frequency and nil returns before advising.
5. **Employers.** Verify business registration, employee reporting, Damancom, deductions and dates separately. Withhold filing and payment advice until the employer rules are confirmed.

## Penalties and interest

No confirmed surcharge calculation here. Refer arrears, possible loss of benefits and disputes to a Moroccan expert-comptable.

## Cross-border points

For work abroad, foreign self-employed people in Morocco, detachment or social security agreements, record the country of existing cover and obtain specialist advice.

## Two worked examples that recompute

These examples test arithmetic only. All monthly values and rates below are assumed inputs. Neither example establishes an actual rate, a monthly conversion, a payment schedule or entitlement to a refund.

**Example 1.** With a monthly flat base of MAD 6,000 for both schemes, AMO at 6.37% gives 382.20 and pension at 10% gives 600. Total monthly cost is 982.20. Three identical months total 2,946.60 for budgeting.

```oa-check
name: TNS on flat income 6000
inputs:
  base: 6000
  amo_rate: 0.0637
  pension_rate: 0.10
steps:
  - amo: base * amo_rate
  - pension: base * pension_rate
  - monthly: amo + pension
  - quarter: monthly * 3
expected:
  monthly: 982.20
  quarter: 2946.60
```

**Example 2.** An individual under 2-22-858 on real net result paid at six times the base. After the initial period, the return shows MAD 120,000 annual net profit, in the fourfold band. Assume the same monthly unit of MAD 3,000 and combined rate of 16.37% throughout. Compare MAD 2,946.60 paid against MAD 1,964.40 due. The difference is MAD 982.20 per affected month. Submit the return, trace its receipt by CNSS from the DGI and follow up if the three-month period expires without the refund.

```oa-check
name: Six times against four times
inputs:
  value: 3000
  rate: 0.1637
steps:
  - charged: value * 6 * rate
  - due: value * 4 * rate
  - refund_month: charged - due
expected:
  charged: 2946.60
  due: 1964.40
  refund_month: 982.20
```

**Case 3.** An owner hires an assistant at MAD 8,000. Keep the owner’s category record separate. Obtain the employee and employer schedules before computing either payroll share.

**Case 4.** For MAD 10,000 salary, check each branch’s base and ceiling. For a CPU payer who hires, open separate owner and payroll calculations. For nil auto-entrepreneur turnover, verify whether a return and payment are required. Leave the amount open.

## Ask the client first

1. Which group: TNS (which profession), auto-entrepreneur, CPU, employee?
2. Tax regime: simplified or real net result, and last year's net profit.
3. When did accounts or activity start?
4. Services or commercial activity, and turnover, if auto-entrepreneur.
5. Any staff?
6. For pension planning: does the person want a base above the category flat income?

Escalate to a Moroccan expert-comptable: unclear roll-out or start date, opting up, leaving the auto-entrepreneur regime, arrears, pension vesting, cross-border cases.

## Sources

| Source | URL | Read on |
|---|---|---|
| Justice Ministry, 2-21-751 consolidated 30 November 2022, arts. 1–7 and amendment notes 2-22-338 and 2-22-859, pp. 4–6 | https://adala.justice.gov.ma/api/uploads/2024/10/15/%D9%85%D8%B1%D8%B3%2099.15%20%D8%A8%D8%A5%D8%AD%D8%AF%D8%A7%D8%AB%20%D9%86%D8%B8%D8%A7%D9%85%20%D9%84%D9%84%D9%85%D8%B9%D8%A7%D8%B4%D8%A7%D8%AA%D8%8C%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D9%8A%D9%86%20%D8%A8%D9%81%D8%A6%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%8A%D9%86-1728986059258.pdf | 2026-12-22 |
| Bulletin officiel 7376, French translation, 2-22-337 arts. 1–7, 2-22-338 refund history, 2-22-858 arts. 1–6, 2-22-859 arts. 1–2. Earlier read 14 November 2026 | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf | 2026-12-22 |
| Law 114-13, arts. 5–6 and 11, declaration and payment subject to implementation | https://www.sgg.gov.ma/Portals/0/BO/2015/BO_6344_Fr.pdf | 2026-12-22 |
| 2-22-208 art. 1, auto-entrepreneur registration dates | https://adala.justice.gov.ma/api/uploads/2026/01/28/D%C3%A9cret%20n%C2%B0%202-22-208%20modifiant%20et%20compl%C3%A9tant%20le%20d%C3%A9cret%20n%C2%B0%202-21-928%20pris%20pour%20l%E2%80%99application%20de%20la%20loi%20n%C2%B0%20%2098-15%20relative%20au%20r%C3%A9gime%20de%20l%E2%80%99assurance%20maladie-1769609323261.pdf | 2026-12-22 |
| BO 7036, 2-21-477 concerns filming permissions, excluded here | https://www.sgg.gov.ma/BO/bo_fr/2021/BO_7036_fr.pdf | 2026-12-22 |
| Finance Law 60-26, BO 7568 bis art. 7, electronic payment fraction, p. 2022 | https://www.sgg.gov.ma/BO/FR/2873/2026/BO_7568-bis_Fr.pdf | 2026-12-22 |

**Not yet confirmed:** Current amendments, category coverage under framework Law 09-21 and profession-specific start dates. The CNSS nonresponse of 14 November remains unresolved. The following historical leads cannot be used as rules or inputs.

- TNS AMO, pension and pensioner AMO rates (6.37%, 10%, 4.52%), SMIG (MAD 17.92), annual hours, general range 1.75–2.75, higher pension election at registration or annual change with 60 days’ notice, vesting at 3,240 days and rate references 2-18-622 and 2-18-623. The earlier 3.2 and 6 scale needs the applicable historical version. Do not apply a generic quarterly schedule.
- Employee rates, ceilings for short-term and pension benefits, full-salary treatment of AMO, family benefits and TFP, employer procedures, Damancom calendar and penalties.
- CPU collection and auto-entrepreneur nil periods, service and commercial bases of 50% and 20%, MAD 300 quarterly minimum, 1,200 to 14,400 range, T1 to T8, three-month waiting period and portal steps. Decree 2-21-477 concerns filming permissions.
- Separate decrees for doctors, pharmacists, dentists, midwives, physiotherapists, nurses, opticians, notaries, adouls, lawyers, bailiffs, accountants, architects and engineers.
