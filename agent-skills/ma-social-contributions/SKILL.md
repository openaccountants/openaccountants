---
name: ma-social-contributions
description: "Morocco social contributions for tax year 2026, CNSS, AMO and pension cover for self-employed workers (TNS), auto-entrepreneurs, CPU payers and those who hire. Covers the flat income base set by category decree, the multiples for traders, artisans and accounts-keeping individuals, registration, payment and refunds of over-paid contributions. Check the applicable contribution notice and current decree before calculating a liability. The 2027 income tax change gives no basis here for reducing CNSS payments. Use for CNSS auto-entrepreneur, AMO Maroc, cotisation CNSS independant, TNS, retraite TNS, couverture sociale. Payslips and IR on salaries are in morocco-payroll, auto-entrepreneur tax in ma-auto-entrepreneur, CPU in ma-cpu."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ma-social-contributions"
  jurisdiction: "MA"
  tax_year: "2026"
  last_updated: "2026-12-24"
---

# Morocco social contributions, tax year 2026

Keep Moroccan terms (CNSS, AMO, TNS, retraite, SMIG, DGI) and reply in the user's language: English, French or Darija.

## Who this applies to

Identify the category on the CNSS record before selecting a formula. This Guide compares published decrees. Confirm that the applicable text, rate and category still cover the period before quoting a liability. Stop if evidence is missing.

- **Self-employed workers (TNS).** Law 98-15 sets the basic medical insurance scheme (AMO) and Law 99-15 the pension scheme. Treat both as compulsory once a category decree applies: [Law 98-15, art. 7](https://adala.justice.gov.ma/api/uploads/2026/05/15/%D8%B8%D9%87%D9%8A%D8%B1%20%D8%B4%D8%B1%D9%8A%D9%81%20%D8%B1%D9%82%D9%85%201.17.15%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2098.15-1778853513614.pdf) has CNSS register a person who does not apply, and [Law 99-15, art. 2](https://adala.justice.gov.ma/api/uploads/2026/05/25/%D8%B8%D9%80%D9%87%D9%80%D9%8A%D9%80%D8%B1%20%D8%B4%D9%80%D8%B1%D9%8A%D9%80%D9%81%20%D8%B1%D9%82%D9%80%D9%85%201.17.109%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2099.15-1779722150741.pdf) puts everyone under Law 98-15 in the pension scheme too. Decree 2-21-751 covers traders and artisans keeping accounts. Decree 2-22-858 covers individuals keeping accounts. Where both descriptions fit, resolve the category first. Decree 2-22-337 covers artisanal fishing-boat owners outside the social security scheme specified in article 1. Four more decrees in the same Bulletin cover non-employed footballers and football staff (2-22-860), non-employed professional journalists (2-22-861), other non-employed sportspeople and sports staff (2-22-911) and appointed religious officials, préposés religieux chargés (2-23-562, subject to the exception in article 18 of dahir 1-14-104, which was not read).
- **Auto-entrepreneurs and CPU payers.** Check the separate regime and turnover records in `ma-auto-entrepreneur` or `ma-cpu`. Never borrow a multiple from another category. Their cover is worked out from the supplementary dues, not from flat income: see "The base".
- **Owners with staff.** An owner who hires has two CNSS relationships: personal cover and employer. Keep the two calculations separate. Use `morocco-payroll` for salary records and withholding. Route business income tax to `morocco-professional-income-tax` and VAT to `morocco-vat`. Refer company forms separately.
- **Regulated professions and other workers.** Find the specific decree, effective date and compulsory coverage conditions before calculating anything. Check this point with one of our partner accountants.

## Rates, bands and thresholds

The comparison uses annual net profit in MAD. V is the statutory non-agricultural minimum hourly wage multiplied by normal annual non-agricultural hours under Labour Code articles 356 and 184. Keep the annual and monthly units separate. **V for 2026 is MAD 41,000.96 a year:** MAD 17.92 an hour from 1 January 2026 ([decree 2.25.983, art. 1](https://adala.justice.gov.ma/api/uploads/2026/01/02/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.25.983%20%D8%A8%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF%20%D9%85%D8%A8%D9%84%D8%BA%20%D8%A7%D9%84%D8%AD%D8%AF%20%D8%A7%D9%84%D8%A3%D8%AF%D9%86%D9%89%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%D9%8A%20%D9%84%D9%84%D8%A3%D8%AC%D8%B1-1767367317805.pdf)) × 2,288 hours a year ([Labour Code, art. 184](https://adala.justice.gov.ma/api/uploads/2024/04/30/code%20du%20travail-1714463246806.pdf)). No 2027 minimum wage decree was found on 24 December 2026, so check for one before using this value for 2027.

| Contribution | Rate | Base | Source |
|---|---|---|---|
| AMO, self-employed | 6.37% | Flat income of the category | [Decree 2.18.623, art. 1](https://adala.justice.gov.ma/api/uploads/2024/10/17/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.18.623%20%D8%A8%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF%20%D9%86%D8%B6.._-1729154898493.pdf) |
| AMO, pensioner of the schemes | 4.52% | Total of the pensions | [Decree 2.18.623, art. 2](https://adala.justice.gov.ma/api/uploads/2024/10/17/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.18.623%20%D8%A8%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF%20%D9%86%D8%B6.._-1729154898493.pdf) |
| Pension, self-employed | 10% | Flat income, or a higher base the person chose | [Decree 2.18.625, art. 2](https://adala.justice.gov.ma/api/uploads/2024/10/16/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%82%D9%84%D9%8A%D9%86%20%D9%88%D8%A7%D9%84%D8%A3%D8%B4%D8%AE%D8%A7%D8%B5%20%D8%BA%D9%8A%D8%B1%20%D8%A7%D9%84%D8%A3%D8%AC%D8%B1%D8%A7%D8%A1%20%D8%A7%D9%84%D8%B0%D9%8A%D9%86%20%D9%8A%D8%B2%D8%A7%D9%88%D9%84%D9%88%D9%86%20%D9%86%D8%B4%D8%A7%D8%B7%D8%A7%20%D8%AE%D8%A7%D8%B5%D8%A7-1729072788689.pdf) |

These rates come from the 2019 decrees on the Justice Ministry site. No later change was found there, but compare them with the client's CNSS notice before quoting an amount due.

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
| Footballers and football staff, non-employed | 1 × V | 2-22-860 art. 4 | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf |
| Professional journalists, non-employed, holding the press card, and those assimilated or accredited | 2 × V | 2-22-861 art. 4 | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf |
| Other sportspeople and sports staff, non-employed, outside football | 1 × V | 2-22-911 art. 4 | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf |
| Appointed religious officials (préposés religieux chargés) | 1 × V | 2-23-562 art. 4 | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf |

The French translation of decree 2-22-859 in [BO 7376, p. 222](https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf) gives overlapping conditions at 50,000. The [Justice Ministry’s Arabic consolidation of 2-21-751, art. 4](https://adala.justice.gov.ma/api/uploads/2024/10/15/%D9%85%D8%B1%D8%B3%2099.15%20%D8%A8%D8%A5%D8%AD%D8%AF%D8%A7%D8%AB%20%D9%86%D8%B8%D8%A7%D9%85%20%D9%84%D9%84%D9%85%D8%B9%D8%A7%D8%B4%D8%A7%D8%AA%D8%8C%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D9%8A%D9%86%20%D8%A8%D9%81%D8%A6%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%8A%D9%86-1728986059258.pdf) expressly places profit **above** 50,000 through 100,000 in the third band. With the ordinary real-result test, 50,000 gives twice V and 50,000.01 gives three times V. These are hypothetical reported amounts. Confirm the applicable return rounding rules separately. For traders and artisans, article 2 of decree 2-22-859 applies the amended real-result bands to returns filed from 1 January 2023. Retrieve the earlier version for older filings.

## The base

For both accounts-keeping categories under the real net result regime, article 4 of each decree overrides the profit table at the start. Use twice V from the first of the month after bookkeeping starts through the end of the month the first tax return is due. If that first return is missing, subsequent periods use six times V provisionally. Update the year using the return when filed. A loss or nil income alone does not establish a nil contribution, because the base is flat income, not actual profit.

Check what was actually paid. When the return puts the year at two, three, four or five times V and contributions were paid at six, CNSS refunds the difference automatically and notifies the contributor. Count at most three months from **CNSS receipt of the return from the DGI**. Verify that date before treating a refund as late. See [2-21-751 art. 4](https://adala.justice.gov.ma/api/uploads/2024/10/15/%D9%85%D8%B1%D8%B3%2099.15%20%D8%A8%D8%A5%D8%AD%D8%AF%D8%A7%D8%AB%20%D9%86%D8%B8%D8%A7%D9%85%20%D9%84%D9%84%D9%85%D8%B9%D8%A7%D8%B4%D8%A7%D8%AA%D8%8C%20%D8%A7%D9%84%D8%AE%D8%A7%D8%B5%D9%8A%D9%86%20%D8%A8%D9%81%D8%A6%D8%A7%D8%AA%20%D8%A7%D9%84%D9%85%D9%87%D9%86%D9%8A%D9%8A%D9%86-1728986059258.pdf) and [2-22-858 art. 4](https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf).

For each confirmed scheme, multiply the verified contribution base for the period by its applicable rate. Add the amounts for covered schemes only. Check a current CNSS notice against the category decree. Never treat V as a monthly base or assume a pension election leaves the base unchanged.

**What this gives for 2026, in MAD a year.** Compulsory base only, both schemes. These amounts are calculated, not printed on an official page: V is MAD 17.92 an hour ([decree 2.25.983, art. 1](https://adala.justice.gov.ma/api/uploads/2026/01/02/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.25.983%20%D8%A8%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF%20%D9%85%D8%A8%D9%84%D8%BA%20%D8%A7%D9%84%D8%AD%D8%AF%20%D8%A7%D9%84%D8%A3%D8%AF%D9%86%D9%89%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%D9%8A%20%D9%84%D9%84%D8%A3%D8%AC%D8%B1-1767367317805.pdf)) × 2,288 hours ([Labour Code, art. 184](https://adala.justice.gov.ma/api/uploads/2024/04/30/code%20du%20travail-1714463246806.pdf)), then × the multiple, and the rates are 6.37% for AMO ([decree 2.18.623, art. 1](https://adala.justice.gov.ma/api/uploads/2024/10/17/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.18.623%20%D8%A8%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF%20%D9%86%D8%B6.._-1729154898493.pdf)) and 10% for the pension ([decree 2.18.625, art. 2](https://adala.justice.gov.ma/api/uploads/2024/10/16/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%82%D9%84%D9%8A%D9%86%20%D9%88%D8%A7%D9%84%D8%A3%D8%B4%D8%AE%D8%A7%D8%B5%20%D8%BA%D9%8A%D8%B1%20%D8%A7%D9%84%D8%A3%D8%AC%D8%B1%D8%A7%D8%A1%20%D8%A7%D9%84%D8%B0%D9%8A%D9%86%20%D9%8A%D8%B2%D8%A7%D9%88%D9%84%D9%88%D9%86%20%D9%86%D8%B4%D8%A7%D8%B7%D8%A7%20%D8%AE%D8%A7%D8%B5%D8%A7-1729072788689.pdf)). Each amount is rounded separately, so a total can differ from its parts by 0.01.

| Multiple | Flat income | AMO 6.37% | Pension 10% | Total |
|---|---|---|---|---|
| 0.75 × V | 30,750.72 | 1,958.82 | 3,075.07 | 5,033.89 |
| 1 × V | 41,000.96 | 2,611.76 | 4,100.10 | 6,711.86 |
| 2 × V | 82,001.92 | 5,223.52 | 8,200.19 | 13,423.71 |
| 3 × V | 123,002.88 | 7,835.28 | 12,300.29 | 20,135.57 |
| 4 × V | 164,003.84 | 10,447.04 | 16,400.38 | 26,847.43 |
| 5 × V | 205,004.80 | 13,058.81 | 20,500.48 | 33,559.29 |
| 6 × V | 246,005.76 | 15,670.57 | 24,600.58 | 40,271.14 |

The decrees set a yearly value and monthly payment, but the texts read do not state how CNSS splits the year. Dividing by 12 gives a monthly base of MAD 3,416.75 at 1 × V, for planning only. Confirm the monthly amount on the CNSS notice.

**More than one category.** AMO is worked out on the highest flat income or the highest supplementary due ([Law 98-15, art. 22](https://adala.justice.gov.ma/api/uploads/2026/05/15/%D8%B8%D9%87%D9%8A%D8%B1%20%D8%B4%D8%B1%D9%8A%D9%81%20%D8%B1%D9%82%D9%85%201.17.15%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2098.15-1778853513614.pdf)). The pension contribution is worked out on the highest flat income or the highest contribution amount ([Law 99-15, art. 14](https://adala.justice.gov.ma/api/uploads/2026/05/25/%D8%B8%D9%80%D9%87%D9%80%D9%8A%D9%80%D8%B1%20%D8%B4%D9%80%D8%B1%D9%8A%D9%80%D9%81%20%D8%B1%D9%82%D9%80%D9%85%201.17.109%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2099.15-1779722150741.pdf)).

**A higher pension base.** At registration the person can choose a pension base above the category's flat income ([Law 99-15, art. 15](https://adala.justice.gov.ma/api/uploads/2026/05/25/%D8%B8%D9%80%D9%87%D9%80%D9%8A%D9%80%D8%B1%20%D8%B4%D9%80%D8%B1%D9%8A%D9%80%D9%81%20%D8%B1%D9%82%D9%80%D9%85%201.17.109%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2099.15-1779722150741.pdf)). After that the base can be changed once a year, by a request made to CNSS more than 60 days before the change takes effect ([decree 2.18.622, art. 6](https://adala.justice.gov.ma/api/uploads/2026/02/02/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.18.622%20%D8%A8%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2098.15-1770031628731.pdf)). The AMO base does not change.

**CPU payers.** Under [decree 2-21-749, art. 3](https://adala.justice.gov.ma/api/uploads/2025/09/29/D%C3%A9cret%20n%C2%B0%202-21-749%20%20pris%20pour%20l%27application%20de%20la%20loi%20n%C2%B0%2098-15%20relative%20au%20r%C3%A9gime%20de%20l%27assurance%20maladie%20obligatoire%20de%20base%20et%20la%20loi%20n%C2%B0%2099-15%20-1759152436586.pdf), the AMO contribution is based on the supplementary dues in the tax code, and the pension contribution is 1.57 times the AMO contribution. The tax administration collects the AMO contribution and its late charges (art. 7). That article does not mention the pension contribution: check on the CNSS notice how it is paid. **Auto-entrepreneurs** follow the same formula under [decree 2.21.928, arts. 3–4](https://adala.justice.gov.ma/api/uploads/2026/05/06/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.21.928%20%D8%B5%D8%A7%D8%AF%D8%B1%20%D9%81%D9%8A%2023%20%D9%85%D9%86%20%D8%B1%D8%A8%D9%8A%D8%B9%20%D8%A7%D9%84%D8%A2%D8%AE%D8%B1%201443-1778063552528.pdf), with the dues taken from the bracket table in article 73-II-B-6° of the tax code. The 2026 tax code could not be read, so the bracket amounts are not given here. Take the due from the client's CPU or auto-entrepreneur statement. Check this point with one of our partner accountants.

**2027 income tax boundary.** Under [Finance Law 60-26, art. 7, CGI 247-XXXXIX](https://www.sgg.gov.ma/BO/FR/2873/2026/BO_7568-bis_Fr.pdf), the 50% reduction concerns the fraction of the income tax base corresponding to turnover paid electronically for eligible individuals under the simplified net result, CPU and auto-entrepreneur regimes from 1 January 2027 through 31 December 2031. Keep 2026 separate. This provision alone cannot justify halving a CNSS base, rate or payment. Confirm any effect on the supplementary amount independently.

## Deadlines and filing

1. **Find the registration start.** For traders and artisans keeping accounts, article 3 of 2-21-751 gives the first of the month after bookkeeping starts. For those already keeping accounts when the decree entered into force it gives 1 January 2022. Under article 3 of 2-22-858, use the first day of the month after bookkeeping starts, except that those keeping accounts before 1 November 2022 start on 1 December 2022. For covered fishing-boat owners, article 3 of 2-22-337 uses the first of the month after the conditions are met. Article 3 of 2-22-860, 2-22-861, 2-22-911 and 2-23-562 gives the same rule, except that religious officials already in post when 2-23-562 was published start on 1 January 2024.
2. **Apply by the last day of the effective month.** Article 2 of each of these decrees sets this date. For traders and artisans, other individuals keeping accounts and fishing-boat owners, it provides for the CNSS platform, an agency near home or work, or an approved partner. Use the prescribed form and documents and keep the acknowledgement. Check the current channel before filing.
3. **Check the payment period.** Articles 5 and 6 of 2-21-751, 2-22-858 and 2-22-337 use the flat income and monthly payments from the first day of each month due. Article 6 of 2-22-860, 2-22-861, 2-22-911 and 2-23-562 also says monthly. So pay monthly, not quarterly. A payment is late from the first day of the month after the month due. Confirm the channel and any earlier date on the CNSS notice.
4. **Auto-entrepreneurs.** Under [2-21-928 art. 2 as amended by 2-22-208](https://adala.justice.gov.ma/api/uploads/2026/01/28/D%C3%A9cret%20n%C2%B0%202-22-208%20modifiant%20et%20compl%C3%A9tant%20le%20d%C3%A9cret%20n%C2%B0%202-21-928%20pris%20pour%20l%E2%80%99application%20de%20la%20loi%20n%C2%B0%20%2098-15%20relative%20au%20r%C3%A9gime%20de%20l%E2%80%99assurance%20maladie-1769609323261.pdf), registration takes effect on the first day of the month after the month in which the first turnover declaration is due. For those registered by 31 December 2021 the date is 1 February 2022. For example, a first declaration due in December 2026 gives a 1 January 2027 start under that rule. Check for later changes first. [Law 114-13 arts. 5–6](https://www.sgg.gov.ma/Portals/0/BO/2015/BO_6344_Fr.pdf) connects the periodic turnover declaration and concurrent payments. Contributions are paid with the turnover declaration ([2.21.928, art. 5](https://adala.justice.gov.ma/api/uploads/2026/05/06/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.21.928%20%D8%B5%D8%A7%D8%AF%D8%B1%20%D9%81%D9%8A%2023%20%D9%85%D9%86%20%D8%B1%D8%A8%D9%8A%D8%B9%20%D8%A7%D9%84%D8%A2%D8%AE%D8%B1%201443-1778063552528.pdf)): on the monthly option, before the end of the month after the month the turnover was collected; on the quarterly option, before the end of the month after the quarter. The last declaration of the year settles the dues for the year (art. 6). The rule for a period with no turnover depends on the tax code and is not confirmed. Check this point with one of our partner accountants.
5. **CPU payers.** Registration takes effect on the first of the month after the first turnover declaration, or on 1 December 2021 for those already in the CPU. Pay from the first day of each quarter on the quarterly option, or from 1 April on the annual option ([2-21-749, arts. 2 and 4](https://adala.justice.gov.ma/api/uploads/2025/09/29/D%C3%A9cret%20n%C2%B0%202-21-749%20%20pris%20pour%20l%27application%20de%20la%20loi%20n%C2%B0%2098-15%20relative%20au%20r%C3%A9gime%20de%20l%27assurance%20maladie%20obligatoire%20de%20base%20et%20la%20loi%20n%C2%B0%2099-15%20-1759152436586.pdf)).
6. **Employers.** If the person has any staff, assume employer duties to CNSS arise separately from the owner's own cover: registering the business, declaring staff on Damancom and paying. The steps, dates, rates and ceilings belong to `morocco-payroll` and are not confirmed here. Check this point with one of our partner accountants.
7. **Waiting period for AMO.** Contributions are due from the start of registration, but care is not covered during a waiting period of three months. A transitional rule cut this to 30 days for the period of extending AMO to everyone (note to art. 13), which [framework law 09-21, art. 17](https://adala.justice.gov.ma/api/uploads/2026/02/24/Dahir%20n%C2%BA%201-21-30%20%20portant%20promulgation%20de%20la%20loi-cadre%20n%C2%BA%2009-21%20relative%20%C3%A0%20la%20protection%20sociale_-1771931229716.pdf) sets as 2021 and 2022. Do not assume the 30 days still applies: confirm the waiting period with CNSS. Someone already covered is exempt. A new three-month period applies after more than six months in a row without paying ([Law 98-15, arts. 13 and 24](https://adala.justice.gov.ma/api/uploads/2026/05/15/%D8%B8%D9%87%D9%8A%D8%B1%20%D8%B4%D8%B1%D9%8A%D9%81%20%D8%B1%D9%82%D9%85%201.17.15%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2098.15-1778853513614.pdf)). Stopping work for more than three months in a row suspends benefits, except for illness, pregnancy, accident, a temporary administrative decision or court proceedings. Even then, benefits must continue where the insured or a dependant has a long-term illness, an illness causing disability, or one needing special costly treatment (art. 14).

## Penalties and interest

| Failure | Charge | Source |
|---|---|---|
| AMO paid late | 1% for each month late, capped at one month's contribution for each year | [Law 98-15, art. 27](https://adala.justice.gov.ma/api/uploads/2026/05/15/%D8%B8%D9%87%D9%8A%D8%B1%20%D8%B4%D8%B1%D9%8A%D9%81%20%D8%B1%D9%82%D9%85%201.17.15%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2098.15-1778853513614.pdf) |
| Pension contribution paid late | 5% for the first month, then 0.5% for each further month | [Law 99-15, art. 17](https://adala.justice.gov.ma/api/uploads/2026/05/25/%D8%B8%D9%80%D9%87%D9%80%D9%8A%D9%80%D8%B1%20%D8%B4%D9%80%D8%B1%D9%8A%D9%80%D9%81%20%D8%B1%D9%82%D9%80%D9%85%201.17.109%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2099.15-1779722150741.pdf) |
| Not asking for registration in time | Fine of MAD 1,000 to 5,000 | [Law 98-15, art. 31](https://adala.justice.gov.ma/api/uploads/2026/05/15/%D8%B8%D9%87%D9%8A%D8%B1%20%D8%B4%D8%B1%D9%8A%D9%81%20%D8%B1%D9%82%D9%85%201.17.15%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2098.15-1778853513614.pdf) |
| AMO contribution not paid in time | Fine of MAD 200 to 2,000 for each unpaid contribution | [Law 98-15, art. 31](https://adala.justice.gov.ma/api/uploads/2026/05/15/%D8%B8%D9%87%D9%8A%D8%B1%20%D8%B4%D8%B1%D9%8A%D9%81%20%D8%B1%D9%82%D9%85%201.17.15%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2098.15-1778853513614.pdf) |
| Pension contribution not paid in time | Fine of MAD 200 to 2,000 for each unpaid contribution | [Law 99-15, art. 52](https://adala.justice.gov.ma/api/uploads/2026/05/25/%D8%B8%D9%80%D9%87%D9%80%D9%8A%D9%80%D8%B1%20%D8%B4%D9%80%D8%B1%D9%8A%D9%80%D9%81%20%D8%B1%D9%82%D9%80%D9%85%201.17.109%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2099.15-1779722150741.pdf) |

Both surcharges run from the first day of the month after the month due. Fines double for a repeat offence (Law 98-15, art. 35; Law 99-15, art. 52). For CPU payers and auto-entrepreneurs a separate order sets how the AMO surcharge applies, and it was not read. Refer arrears, possible loss of benefits and disputes to a Moroccan expert-comptable.

## Cross-border points

For work abroad, foreign self-employed people in Morocco, detachment or social security agreements, record the country of existing cover and obtain specialist advice.

## Two worked examples that recompute

Examples 1 and 2 test arithmetic only. Their monthly bases are assumed inputs. The rates, 6.37% and 10%, are the decree rates above. Neither example establishes a monthly conversion or entitlement to a refund. The further example uses the 2026 value of V.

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

**Example 2.** An individual under 2-22-858 on real net result paid at six times the base. After the initial period, the return shows MAD 120,000 annual net profit, in the fourfold band. Assume the same monthly unit of MAD 3,000 and combined rate of 16.37% throughout. Compare MAD 2,946.60 paid against MAD 1,964.40 due. The difference is MAD 982.20 per affected month. File the return first: CNSS then refunds without a request. Trace its receipt by CNSS from the DGI and follow up if the three-month period expires without the refund.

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

**A further example with the 2026 figures.** A journalist with a press card, not employed, category decree 2-22-861, full year 2026. Flat income is 2 × V = MAD 82,001.92. AMO is 5,223.52 and pension 8,200.19, total 13,423.71 for the year.

```oa-check
name: Journalist at twice V, 2026
inputs:
  hourly_wage: 17.92
  hours: 2288
  multiple: 2
  amo_rate: 0.0637
  pension_rate: 0.10
steps:
  - flat: hourly_wage * hours * multiple
  - amo: flat * amo_rate
  - pension: flat * pension_rate
  - total: amo + pension
expected:
  flat: 82001.92
  amo: 5223.52
  pension: 8200.19
  total: 13423.71
```

**Case 3.** An owner hires an assistant at MAD 8,000. Keep the owner’s category record separate. Obtain the employee and employer schedules before computing either payroll share.

**Case 4.** For MAD 10,000 salary, check each branch’s base and ceiling in `morocco-payroll`. The [employee AMO decree 2.05.734, art. 1](https://adala.justice.gov.ma/api/uploads/2025/01/13/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.05.734%20%D8%A8%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF%20%D9%86%D8%B3%D8%A8%D8%A9%20%D8%A7%D9%84%D8%A7%D8%B4%D8%AA%D8%B1%D8%A7%D9%83%20%D8%A7%D9%84%D9%88%D8%A7%D8%AC%D8%A8%20%D8%A3%D8%AF%D8%A7%D8%A4%D9%87%20%D9%84%D9%84%D8%B5%D9%86%D8%AF%D9%88%D9%82%20%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%20%D9%84%D9%84%D8%B6%D9%85...-1736760739205.pdf) puts AMO on total pay and states no ceiling of its own. For a CPU payer who hires, open separate owner and payroll calculations: own CPU cover plus employer CNSS. For nil auto-entrepreneur turnover, verify whether a return and payment are required. Leave the amount open.

Rules for every answer in this skill:

- Keep the owner's own cover apart from employer and employee contributions. A person who hires has both.
- Do not assume that no income means no contribution.
- If the category or flat income is unknown, give the formula and ask for the decree. Do not guess the band.
- If the activity mix of an auto-entrepreneur is unknown, ask. Do not choose a base.
- Do not confirm a profession's start date without its decree.
- Check on the CNSS notice that both AMO and pension are charged before quoting a total.
- State the assumptions and open points with every computation.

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
| Decree 2.25.983 of 29 December 2025, art. 1, minimum wage from 1 January 2026 | https://adala.justice.gov.ma/api/uploads/2026/01/02/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.25.983%20%D8%A8%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF%20%D9%85%D8%A8%D9%84%D8%BA%20%D8%A7%D9%84%D8%AD%D8%AF%20%D8%A7%D9%84%D8%A3%D8%AF%D9%86%D9%89%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%D9%8A%20%D9%84%D9%84%D8%A3%D8%AC%D8%B1-1767367317805.pdf | 2026-12-24 |
| Labour Code, art. 184, annual hours | https://adala.justice.gov.ma/api/uploads/2024/04/30/code%20du%20travail-1714463246806.pdf | 2026-12-24 |
| Decree 2.18.623, arts. 1–2, AMO rates | https://adala.justice.gov.ma/api/uploads/2024/10/17/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.18.623%20%D8%A8%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF%20%D9%86%D8%B6.._-1729154898493.pdf | 2026-12-24 |
| Decree 2.18.625, art. 2, pension rate | https://adala.justice.gov.ma/api/uploads/2024/10/16/%D8%A7%D9%84%D9%85%D8%B3%D8%AA%D9%82%D9%84%D9%8A%D9%86%20%D9%88%D8%A7%D9%84%D8%A3%D8%B4%D8%AE%D8%A7%D8%B5%20%D8%BA%D9%8A%D8%B1%20%D8%A7%D9%84%D8%A3%D8%AC%D8%B1%D8%A7%D8%A1%20%D8%A7%D9%84%D8%B0%D9%8A%D9%86%20%D9%8A%D8%B2%D8%A7%D9%88%D9%84%D9%88%D9%86%20%D9%86%D8%B4%D8%A7%D8%B7%D8%A7%20%D8%AE%D8%A7%D8%B5%D8%A7-1729072788689.pdf | 2026-12-24 |
| Decree 2.18.622, consolidated 18 April 2024, art. 6, change of pension base | https://adala.justice.gov.ma/api/uploads/2026/02/02/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.18.622%20%D8%A8%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2098.15-1770031628731.pdf | 2026-12-24 |
| Law 98-15, consolidated 29 February 2024, arts. 7, 13, 14, 22, 24, 27, 31 and 35 | https://adala.justice.gov.ma/api/uploads/2026/05/15/%D8%B8%D9%87%D9%8A%D8%B1%20%D8%B4%D8%B1%D9%8A%D9%81%20%D8%B1%D9%82%D9%85%201.17.15%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2098.15-1778853513614.pdf | 2026-12-24 |
| Framework law 09-21, art. 17, years for extending AMO, p. 11 | https://adala.justice.gov.ma/api/uploads/2026/02/24/Dahir%20n%C2%BA%201-21-30%20%20portant%20promulgation%20de%20la%20loi-cadre%20n%C2%BA%2009-21%20relative%20%C3%A0%20la%20protection%20sociale_-1771931229716.pdf | 2026-12-24 |
| Law 99-15, consolidated 29 February 2024, arts. 2, 14, 15, 17 and 52 | https://adala.justice.gov.ma/api/uploads/2026/05/25/%D8%B8%D9%80%D9%87%D9%80%D9%8A%D9%80%D8%B1%20%D8%B4%D9%80%D8%B1%D9%8A%D9%80%D9%81%20%D8%B1%D9%82%D9%80%D9%85%201.17.109%20%D8%A8%D8%AA%D9%86%D9%81%D9%8A%D8%B0%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2099.15-1779722150741.pdf | 2026-12-24 |
| Decree 2.21.928, consolidated 14 April 2022, arts. 3–6, auto-entrepreneurs | https://adala.justice.gov.ma/api/uploads/2026/05/06/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.21.928%20%D8%B5%D8%A7%D8%AF%D8%B1%20%D9%81%D9%8A%2023%20%D9%85%D9%86%20%D8%B1%D8%A8%D9%8A%D8%B9%20%D8%A7%D9%84%D8%A2%D8%AE%D8%B1%201443-1778063552528.pdf | 2026-12-24 |
| Decree 2-21-749, French translation, arts. 2–4 and 7, CPU payers | https://adala.justice.gov.ma/api/uploads/2025/09/29/D%C3%A9cret%20n%C2%B0%202-21-749%20%20pris%20pour%20l%27application%20de%20la%20loi%20n%C2%B0%2098-15%20relative%20au%20r%C3%A9gime%20de%20l%27assurance%20maladie%20obligatoire%20de%20base%20et%20la%20loi%20n%C2%B0%2099-15%20-1759152436586.pdf | 2026-12-24 |
| Decree 2.05.734, consolidated 20 November 2014, art. 1, employee AMO base | https://adala.justice.gov.ma/api/uploads/2025/01/13/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.05.734%20%D8%A8%D8%AA%D8%AD%D8%AF%D9%8A%D8%AF%20%D9%86%D8%B3%D8%A8%D8%A9%20%D8%A7%D9%84%D8%A7%D8%B4%D8%AA%D8%B1%D8%A7%D9%83%20%D8%A7%D9%84%D9%88%D8%A7%D8%AC%D8%A8%20%D8%A3%D8%AF%D8%A7%D8%A4%D9%87%20%D9%84%D9%84%D8%B5%D9%86%D8%AF%D9%88%D9%82%20%D8%A7%D9%84%D9%88%D8%B7%D9%86%D9%8A%20%D9%84%D9%84%D8%B6%D9%85...-1736760739205.pdf | 2026-12-24 |
| 2-21-751, second Ministry copy, art. 6, monthly payment | https://adala.justice.gov.ma/api/uploads/2026/04/22/%D9%85%D8%B1%D8%B3%D9%88%D9%85%20%D8%B1%D9%82%D9%85%202.21.751%20%D9%8A%D8%AA%D8%B9%D9%84%D9%82%20%D8%A8%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%20%D8%B1%D9%82%D9%85%2098.15-1776854214294.pdf | 2026-12-24 |
| Bulletin officiel 7376, 2-22-860, 2-22-861, 2-22-911 and 2-23-562, arts. 1–7 | https://www.sgg.gov.ma/BO/FR/2873/2025/BO_7376_fr.pdf | 2026-12-24 |
| BO 7036, 2-21-477 concerns filming permissions, excluded here | https://www.sgg.gov.ma/BO/bo_fr/2021/BO_7036_fr.pdf | 2026-12-22 |
| Finance Law 60-26, BO 7568 bis art. 7, electronic payment fraction, p. 2022 | https://www.sgg.gov.ma/BO/FR/2873/2026/BO_7568-bis_Fr.pdf | 2026-12-22 |

**Not yet confirmed:** Check this point with one of our partner accountants. The CNSS site did not answer on 14 November 2026. Do not use the following as rules or inputs.

- The minimum wage for 2027, and any change to the 2019 rate decrees not shown on the Justice Ministry site. How CNSS splits the yearly flat income into months.
- A general flat-income range of 1.75–2.75 and pension vesting at 3,240 days. Neither was found in the texts read. The earlier 3.2 and 6 scale needs the applicable historical version.
- Employee rates, ceilings for short-term and pension benefits, family benefits and TFP, employer procedures, Damancom calendar and penalties. See `morocco-payroll`.
- The 2026 tax code, which refused reading: the supplementary dues for CPU payers and auto-entrepreneurs, nil periods, service and commercial bases of 50% and 20%, MAD 300 quarterly minimum, 1,200 to 14,400 range, T1 to T8 and portal steps. Decree 2-21-477 concerns filming permissions.
- Separate decrees for doctors, pharmacists, dentists, midwives, physiotherapists, nurses, opticians, notaries, adouls, lawyers, bailiffs, accountants, architects and engineers.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-24. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ma-social-contributions` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ma-social-contributions. If neither is available, confirm every figure against the official source pages cited above before relying on it.
