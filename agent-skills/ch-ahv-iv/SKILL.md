---
name: ch-ahv-iv
description: "Swiss AHV/IV/EO social contributions of the self-employed and of non-employed persons for 2026. Covers who counts as self-employed, the full rate of 10.0% (AHV 8.1%, IV 1.4%, EO 0.5%) from CHF 60,500, the full sliding scale from CHF 10,100 (5.371%) and the minimum contribution of CHF 530, how the contribution income is found (tax assessment, capital-interest adjustment, statutory contribution gross-up and table rounding), provisional (Akonto) and final contributions, the allowance past reference age, 5% late interest, non-employed contributions by wealth (CHF 530 to 26,500), voluntary BVG and the pillar 3a limits for 2026 (CHF 7,258 / 20% up to CHF 36,288). Trigger on: AHV Selbständige, AHV/IV/EO self-employed, sinkende Beitragsskala, Akontobeiträge, Beitragsverfügung, Nichterwerbstätige AHV, Säule 3a Selbständige. Out of scope: ch-payroll (employees), ch-federal-income-tax and ch-cantonal-tax (the tax return), ch-cross-border (which country insures)."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ch-ahv-iv"
  jurisdiction: "CH"
  tax_year: "2026"
  last_updated: "2026-12-03"
---

# Switzerland: AHV/IV/EO contributions of the self-employed (2026)

This Guide covers the old-age and survivors' insurance (AHV), disability insurance (IV) and income compensation (EO) contributions that self-employed people pay on their own earnings, and the contributions of people with no earned income. It links to the pack's other Guides rather than repeating them:

- `ch-payroll`: contributions on wages (10.6%, split 5.3% each between employee and employer), ALV, BVG for employees, tax at source.
- `ch-federal-income-tax` and `ch-cantonal-tax`: the tax return, where own AHV/IV/EO and pillar 3a contributions are deducted.
- `ch-cross-border`: which country insures a person who works in Switzerland and abroad (EU coordination, A1 certificates).

Before applying the method, obtain the fund's activity classification, the actual contribution-year own-capital interest input and the fund's administration-cost rate. The worked cases preserve their original inputs as conditional worksheets; neither determines a client's fund status or final assessment.

## Who this applies to

**Self-employed.** A person is self-employed for AHV if they work in their own name and for their own account, independently, and carry their own economic risk. Signs are: trading under a business name, invoicing in their own name, financing their own equipment and premises, bearing bad-debt risk, organising their own work, and working for several clients ([AHV/IV sheet 2.02](https://www.ahv-iv.ch/p/2.02.d), no. 1). The compensation fund (Ausgleichskasse) decides, activity by activity, on the economic facts, not the contract. The same person can be self-employed for one activity and employed for another. Partners of a general or limited partnership pay on their share of the partnership's income (AHVV art. 20 para. 3).

A self-employed person is not insured against unemployment, is not compulsorily insured against accidents, and is not in compulsory BVG ([sheet 2.02](https://www.ahv-iv.ch/p/2.02.d), no. 2).

**When contributions start and end.** From 1 January after the 17th birthday, and until the activity ends. Contributions continue past reference age on income above an allowance (see below). Reference age is 65 for men and women born from 1964; for women born in 1960 or earlier it is 64, for 1961 it is 64 years 3 months, for 1962 64 years 6 months, and for 1963 64 years 9 months (AHVG, AHV 21 transition; sheet 2.02, no. 4). Someone who stops work before reference age pays as a non-employed person ([sheet 2.02](https://www.ahv-iv.ch/p/2.02.d), no. 3 and 4; AHVG art. 3).

**Non-employed.** People resident in Switzerland with no earned income pay from 1 January after their 20th birthday to the end of the month in which they reach reference age: early retirees, people living on wealth, students, the long-term unemployed and others (AHVG art. 3 para. 1bis; [sheet 2.03](https://www.ahv-iv.ch/p/2.03.d)). A non-employed spouse or registered partner has contributions deemed paid when the other partner is AHV-insured, counts as employed and pays at least CHF 1,060 on earned income in the year, including the employer share. The full double minimum is required even if the non-employed partner is liable for only part of the year. The rule also covers unpaid work in the partner’s business and the calendar years of marriage, dissolution or death; it can apply while the working partner draws or defers a pension, but not when that partner is outside Swiss social-security coverage (AHVG art. 3 paras. 3–4; [WSN 2026, nos. 2071–2074](https://sozialversicherungen.admin.ch/de/d/6954/download?version=21)). People who are not fully employed all year (under nine months or under 50% of normal hours) pay as non-employed if their contributions on earnings, with the employer's share, are less than half of what they would owe as non-employed; earnings contributions must in any event reach the minimum. They may request credit for contributions already paid on earnings (AHVV art. 28bis; sheet 2.03, no. 9). Students through the year they turn 25, recipients of minimum income/public social assistance and persons financially supported by third parties fall within AHVG art. 10(2)'s minimum-contribution categories; do not apply the wealth table universally.

**Not covered here:** employees (`ch-payroll`), owner-managers of an AG or GmbH (route wages and the actual fund classification to `ch-payroll`; this Guide does not determine employee status from ownership alone), and the contribution rules of agriculture.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Full rate, self-employed | 10.0%: AHV 8.1%, IV 1.4%, EO 0.5%; no ceiling | 2026 | [sheet 2.02, no. 5](https://www.ahv-iv.ch/p/2.02.d); [AHVG art. 8](https://www.fedlex.admin.ch/eli/cc/63/837_843_843/de); [IVG art. 3](https://www.fedlex.admin.ch/eli/cc/1959/827_857_845/de); [EOG art. 27](https://www.fedlex.admin.ch/eli/cc/1952/1021_1046_1050/de) |
| Full rate applies from | Income of CHF 60,500 | 2026 | [sheet 2.02, no. 6](https://www.ahv-iv.ch/p/2.02.d); [AHVV art. 21](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| Sliding scale (sinkende Beitragsskala) | CHF 10,100 to under 60,500, total rate 5.371% to 9.321% (full table below) | 2026 | [sheet 2.02, no. 6](https://www.ahv-iv.ch/p/2.02.d); [AHVV art. 21](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| Minimum contribution | CHF 530 a year in total (AHV part CHF 435) on income under CHF 10,100 | 2026 | [sheet 2.02, no. 6](https://www.ahv-iv.ch/p/2.02.d); [AHVG art. 8 para. 2](https://www.fedlex.admin.ch/eli/cc/63/837_843_843/de) |
| Minimum already paid on wages | On proof that the minimum was paid on wages from the same year, request the lowest scale rate, 5.371%, on self-employed income under CHF 10,100 | 2026 | [sheet 2.02, no. 6](https://www.ahv-iv.ch/p/2.02.d) |
| Small side income | Up to CHF 2,500 a year from a side activity: contributions only on request | 2026 | [AHVV art. 19](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| Rounding | Income rounded down to the next CHF 100; own capital rounded up to the next CHF 1,000 | 2026 | [AHVG art. 8 para. 1](https://www.fedlex.admin.ch/eli/cc/63/837_843_843/de); [AHVV art. 18 para. 2](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| Interest on own capital in the business, deducted from income | 1.0% for 2025; 1.5% for 2024; 2.0% for 2023; the completed notice does not establish a 2026 rate | 2025 | [BSV Mitteilung Nr. 504, 19.1.2026](https://sozialversicherungen.admin.ch/de/d/21883/download); [sheet 2.02, no. 7](https://www.ahv-iv.ch/p/2.02.d) |
| Administration cost contribution | Up to 5% of the contributions, set by each fund | 2026 | [sheet 2.02, no. 6](https://www.ahv-iv.ch/p/2.02.d) |
| Allowance past reference age | CHF 16,800 a year (pro rata in the year reference age is reached); can be waived | 2026 | [AHVV art. 6quater para. 4 and 5](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| Contributions on EO and IV daily allowances | 5.3%, deducted by the fund | 2026 | [sheet 2.02, no. 18](https://www.ahv-iv.ch/p/2.02.d) |
| Non-employed, wealth plus 20 x annual pension income under CHF 350,000 | CHF 530 a year | 2026 | [sheet 2.03, no. 8](https://www.ahv-iv.ch/p/2.03.d); [AHVV art. 28](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| Non-employed, CHF 350,000 to 1,750,000 | CHF 636, plus CHF 106 for each further CHF 50,000 (CHF 3,604 at 1,750,000) | 2026 | [sheet 2.03, no. 8](https://www.ahv-iv.ch/p/2.03.d) |
| Non-employed, above CHF 1,750,000 | Plus CHF 159 for each further CHF 50,000; maximum CHF 26,500 from CHF 8,950,000 | 2026 | [sheet 2.03, no. 8](https://www.ahv-iv.ch/p/2.03.d) |
| Late payment interest | 5% a year, day by day (30-day month, 360-day year) | 2026 | [AHVV art. 41bis and 42](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| Reminder fee | CHF 20 to 200 per reminder | 2026 | [AHVV art. 34a](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| Pillar 3a limit, insured in a BVG pension fund | CHF 7,258 | 2026 | [BVV 3 art. 7 para. 1 let. a](https://www.fedlex.admin.ch/eli/cc/1985/1778_1778_1778/de); [BSV Masszahlen 2025/2026](https://www.bsv.admin.ch/dam/de/sd-web/GZplHByBJoFc/Internet_Masszahlenarticles_25_26_d.pdf), no. 9 |
| Pillar 3a limit, not in a BVG pension fund | 20% of earned income, at most CHF 36,288 | 2026 | [BVV 3 art. 7 para. 1 let. b](https://www.fedlex.admin.ch/eli/cc/1985/1778_1778_1778/de); [BSV Masszahlen](https://www.bsv.admin.ch/dam/de/sd-web/GZplHByBJoFc/Internet_Masszahlenarticles_25_26_d.pdf), no. 9 |
| BVG voluntary insurance, income limits | For ordinary voluntary BVG: coordination deduction CHF 26,460, maximum insured CHF 90,720; the exclusively extra-mandatory route has a separate art. 4(3) exception | 2026 | [BVG art. 4 para. 2 and art. 8](https://www.fedlex.admin.ch/eli/cc/1983/797_797_797/de); [BSV Masszahlen](https://www.bsv.admin.ch/dam/de/sd-web/GZplHByBJoFc/Internet_Masszahlenarticles_25_26_d.pdf) |

**The 2026 sliding scale.** Total AHV/IV/EO rate on the year's income ([sheet 2.02, no. 6](https://www.ahv-iv.ch/p/2.02.d)). The AHV part alone is in AHVV art. 21 para. 1 (4.35% to 7.55%); IV and EO are scaled in the same proportion (IVG art. 3 para. 1, EOG art. 27 para. 2).

| Income from (CHF) | Under (CHF) | Total rate | AHV part (AHVV art. 21) | Source |
|---|---|---|---|---|
| 0 | 10,100 | Minimum CHF 530 | | [Merkblatt 2.02, no. 5 and 6](https://www.ahv-iv.ch/p/2.02.d); AHV part: [AHVV art. 21](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| 10,100 | 17,600 | 5.371% | 4.35% | same |
| 17,600 | 23,000 | 5.494% | 4.45% | same |
| 23,000 | 25,500 | 5.617% | 4.55% | same |
| 25,500 | 28,000 | 5.741% | 4.65% | same |
| 28,000 | 30,500 | 5.864% | 4.75% | same |
| 30,500 | 33,000 | 5.987% | 4.85% | same |
| 33,000 | 35,500 | 6.235% | 5.05% | same |
| 35,500 | 38,000 | 6.481% | 5.25% | same |
| 38,000 | 40,500 | 6.728% | 5.45% | same |
| 40,500 | 43,000 | 6.976% | 5.65% | same |
| 43,000 | 45,500 | 7.222% | 5.85% | same |
| 45,500 | 48,000 | 7.469% | 6.05% | same |
| 48,000 | 50,500 | 7.840% | 6.35% | same |
| 50,500 | 53,000 | 8.209% | 6.65% | same |
| 53,000 | 55,500 | 8.580% | 6.95% | same |
| 55,500 | 58,000 | 8.951% | 7.25% | same |
| 58,000 | 60,500 | 9.321% | 7.55% | same |
| 60,500 | no limit | 10.000% | 8.1% | same |

The rate in a band applies to the whole income, not just the slice inside the band.

**13th AHV old-age pension.** From 2026 everyone receiving an AHV old-age pension in December gets a 13th pension, one twelfth of the year's pension, paid for the first time in December 2026 (AHVG art. 34ter). It does not change 2026 contributions: the 1 January 2026 editions of sheets 2.02 and 2.03 keep 10.0% and CHF 530, and the AHVG in force from 1 January 2027 still sets the AHV rate at 8.1%.

**From 2027.** The Federal Council moved the scale to CHF 10,300 to under 61,500 from 1 January 2027 (AHVV art. 21 as amended on 2 October 2026, AS 2026 541). Use the 2026 table above for contribution year 2026.

## The taxable base

**What is income.** All income earned independently from trade, industry, a craft, farming or a profession, including capital gains and transfer gains on business assets under DBG art. 18 para. 2. Income from shareholdings declared as business assets is excluded (AHVV art. 17).

**Who sets it.** The cantonal tax office reports the net income from self-employment, taken from the final federal tax assessment, and the own capital invested in the business, from the cantonal assessment. The fund is bound by these figures (AHVG art. 9 para. 3; AHVV art. 23). Deductions (costs, depreciation, provisions, business losses of the year and the year before, the owner's own BVG contributions up to the usual employer share) follow the federal tax rules (AHVG art. 9 para. 2; AHVV art. 18).

**Step by step, for a full contribution year with no reference-age transition:**

1. Start from the tax-reported net income for the business year that closed in the contribution year. A different business year is not split between contribution years, except where no accounts close in a contribution year, when allocation follows the business-year duration. Do not annualise income (AHVV art. 22 paras. 2–5).
2. **Before gross-up**, deduct interest on business own capital, rounded up to the next CHF 1,000, using the rate for that year. The capital value is at the business-year end; for a shorter business year, use interest for the earning duration. The annual rate is the SNB average yield of CHF bonds of private Swiss borrowers, rounded to the nearest half percent (AHVG art. 9 para. 2 let. f; AHVV art. 18; [WSN 2026, nos. 1172–1176](https://sozialversicherungen.admin.ch/de/d/6954/download?version=21)). BSV notice 504 establishes 1% for 2025 only. Example 2's assumed 1% is not an established 2026 rate.
3. Deduct any applicable post-reference-age allowance, unless waived, to obtain **adjusted net income**. Gross this up as `adjusted net × 100 / (100 − contribution rate applicable to the adjusted net)`. Use the rate on that net amount, not the band reached after gross-up; do not simply add back the cash contribution deducted for tax (AHVG art. 9 para. 4; WSN nos. 1169–1170.5). Before reference age, adjusted net income below the scale's lower limit instead has the CHF 530 minimum added. No percentage gross-up applies where the tax authority clearly, expressly and unconditionally confirms that no deduction was or will be taken; no contributions are added back for secondary self-employment income not exceeding CHF 2,500 (WSN nos. 1170.1, 1170.5 and 1171.2).
4. Round the resulting contribution income **down** to the next CHF 100. Read the annual or monthly contribution from the [official contribution tables](https://sozialversicherungen.admin.ch/de/d/6139/download?version=13): annual amounts are rounded to remain divisible by 12. The table covers contribution income up to CHF 174,400; above it calculate the annual 10% directly (AHVG art. 8; WSN nos. 1177–1179; table usage notes).
5. Below CHF 10,100 contribution income, the ordinary full-year minimum is CHF 530. If that minimum was already paid on wages from the same year, prove it and request the lowest scale rate, 5.371%, instead. The small secondary-income exception remains applicable. A shorter Swiss-insurance period requires a proportionate minimum; merely stopping self-employment during an otherwise fully insured year does not (AHVG art. 8 para. 2; AHVV art. 19; WSN nos. 1180–1182). Past reference age, income below CHF 10,100 after the allowance instead uses 5.371%, capped at CHF 530 (AHVV art. 21 para. 2). In the year reference age is reached, the fund must split the gross-up calculations; the single calculation above is insufficient (WSN no. 1170.2).

**Not part of the business-income base:** EO maternity, paternity and service allowances and IV, ALV and military daily allowances. The fund normally deducts 5.3% from these directly, so they must be shown separately from business income in the tax return ([sheet 2.02](https://www.ahv-iv.ch/p/2.02.d), no. 18).

For EO compensation, the care-cost allowance is excluded from contribution deductions; the post-reference-age allowance and the small-side-income exception do not apply to that compensation (EOV art. 38).

**Own contributions in the tax return.** Route the income-tax deduction to `ch-federal-income-tax`; this Guide does not determine the taxpayer's final income-tax deduction. Pillar 3a contributions are private costs and may not be booked in the profit and loss account ([ESTV circular 18a](https://www.estv.admin.ch/dam/de/sd-web/yQgKmvu80LEr/dbst-ks-2025-1-018a-dv-de.pdf), no. 5.1).

**Non-employed.** For a full contribution year, net wealth at 31 December plus 20 times that year's pension income, rounded down to the CHF 50,000 step (AHVV art. 28 para. 1 to 3 and art. 29). A shorter contribution period is charged proportionally using annualised pension income; on request, materially different wealth at the end of liability may replace the tax-assessed wealth. Expenditure assessed for lump-sum tax is equated to pension income under art. 29(5). Married people use half of the couple's wealth and pension income each, including the whole marriage year; the divorce year is assessed individually, and widowhood changes treatment from the end of the death month (sheet 2.03, no. 4). Pension income includes foreign pensions, the 13th AHV pension, alimony for the spouse, sickness and accident daily allowances and regular support from third parties. It excludes IV benefits, supplementary benefits and investment income. Second-pillar savings are not wealth ([sheet 2.03](https://www.ahv-iv.ch/p/2.03.d), no. 4 to 7).

**BVG and pillar 3a.** BVG is voluntary for the self-employed. They can join the pension fund of their profession or of their employees, or the substitute institution (Auffangeinrichtung), or insure only in the extra-mandatory part (BVG art. 4 and 44). A self-employed person without a pension fund may pay into pillar 3a up to 20% of earned income, capped at CHF 36,288 for 2026. Earned income here means the profit and loss balance after tax adjustments, after deducting own AHV/IV/EO contributions and before any pillar 3a contributions ([ESTV circular 18a](https://www.estv.admin.ch/dam/de/sd-web/yQgKmvu80LEr/dbst-ks-2025-1-018a-dv-de.pdf), no. 5.5). A loss means no 3a deduction. With a pension fund the limit is CHF 7,258. Entitlement requires AHV-liable earned income (subject to the stated temporary-interruption rules), and contributions stop no later than five years after reference age. Payment must be credited to the individual 3a account or contract by 31 December, or the end of an earlier-ending tax liability, while the person remains entitled to contribute. Buy-ins can cover eligible gaps from 2025 within the preceding ten years, provided the person was entitled to contribute in each gap year and pays the full permitted current-year contribution. The annual buy-in cannot exceed either the aggregate gap or the small annual limit (CHF 7,258 for 2026); each gap year may be filled through only one buy-in, although one buy-in may cover several years. No buy-in is allowed after a pillar 3a old-age benefit has been drawn. The contributor must apply in writing with the years, amounts and required confirmations; the institution approves acceptance if the conditions are met. The contribution/age conditions continue to apply (BVV 3 art. 7, 7a and 7b; circular 18a, no. 5.6).

## Deadlines and filing

| What | When | Source |
|---|---|---|
| Register with the compensation fund | The fund decides on status. Anyone not recorded by a fund must report to the cantonal fund. Association membership governs the competent association fund; early retirees may remain with their previous fund under AHVG art. 64(2bis), including the leaflet's age-58 rule | [sheet 2.02](https://www.ahv-iv.ch/p/2.02.d), "Auf einen Blick"; [sheet 2.03](https://www.ahv-iv.ch/p/2.03.d), no. 2 |
| Provisional contributions (Akontobeiträge) | Set by the fund on the expected income of the year, usually the income of the last contribution decision | [AHVV art. 24](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| Payment of Akontobeiträge | Quarterly, within 10 days after each quarter: 10 April, 10 July, 10 October, 10 January. Longer periods (up to a year) possible if annual contributions are CHF 3,000 or less | [AHVV art. 34](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de); [sheet 2.02, no. 10](https://www.ahv-iv.ch/p/2.02.d) |
| Report a material change in income | Without delay, including when the closing shows the Akonto was too low | [AHVV art. 24 para. 4](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de); [sheet 2.02, no. 8](https://www.ahv-iv.ch/p/2.02.d) |
| Final contributions (Beitragsverfügung) | After the final tax assessment; the fund nets them against the Akonto paid | [AHVV art. 25](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| Balance due | Within exactly 30 days of the invoice date; the period cannot be extended on request, but a Saturday, Sunday or holiday end date moves to the next working day | [AHVV art. 25 para. 2](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de); [sheet 2.02, no. 10](https://www.ahv-iv.ch/p/2.02.d) |
| Waive the allowance past reference age | By 31 December of the contribution year; the election continues in later years unless changed by the same deadline | [AHVV art. 6quater para. 5](https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de) |
| Report a liquidation gain after giving up the activity | By the end of the year after the gain | [sheet 2.02, no. 12](https://www.ahv-iv.ch/p/2.02.d) |
| Pillar 3a contribution for 2026 | Credited by 31 December 2026 | [ESTV circular 18a](https://www.estv.admin.ch/dam/de/sd-web/yQgKmvu80LEr/dbst-ks-2025-1-018a-dv-de.pdf), no. 5.1 |

Contributions count as paid when they reach the fund's account, not when the payment is ordered (AHVV art. 42 para. 1).

## Penalties and interest

- **Late interest of 5% a year**, regardless of fault or reminder, counted day by day with 30-day months and a 360-day year (AHVV art. 42 para. 2 and 3):
  - Akontobeiträge not received within 30 days after the quarter: interest from the day after the quarter ends (AHVV art. 41bis para. 1 let. a).
  - Balance after the final decision not paid within 30 days of the invoice: from the invoice date (let. e).
  - Akontobeiträge at least 25% below the final contributions, with the balancing contributions still unpaid by 1 January after the year following the contribution year: interest on the shortfall from that 1 January (let. f). For 2026, from 1 January 2028.
  - Contributions claimed for past years: from 1 January after the year they are owed for (let. b).
- **Credit interest of 5%** on contributions overpaid, from 1 January of the following year ([sheet 2.02](https://www.ahv-iv.ch/p/2.02.d), no. 13; AHVV art. 42).
- **Reminder fee** of CHF 20 to 200 (AHVV art. 34a). A payment deferral requires credible financial difficulty, a commitment to regular instalments, an immediate first payment and a reasonable prospect that later instalments and current contributions will be paid on time. The fund sets written terms; failure ends the deferral. Interest still runs (AHVV art. 34b; sheet 2.02, no. 10).
- **Liquidation gain** reported late: interest runs back to the date the gain was made ([sheet 2.02](https://www.ahv-iv.ch/p/2.02.d), no. 12).
- **Unpaid contributions** are enforced by debt collection after a reminder (AHVG art. 15). The fund must claim them by decision within five years after the end of the year they are owed for; for the self-employed and non-employed this runs to at least one year after the year the tax assessment became final. A longer criminal limitation period applies where specified. A final claim ordinarily expires five years after the end of the final-decision year, but public-inventory/debt-moratorium suspension, pending enforcement or bankruptcy and the statutory pension-offset rule qualify that limit (AHVG art. 16 para. 1 and 2).

## Cross-border points

- **Which country insures.** Route the actual applicable-country decision to `ch-cross-border`. AHVG art. 153a incorporates the specified EU coordination acts for its stated Swiss/EU and EFTA populations in the versions binding under the relevant agreements; nationality alone does not determine individual coverage. This Guide supplies no posting-duration or prior-coverage eligibility test and no individual foreign-coverage outcome.
- **A1 application.** Apply through the Swiss compensation fund's application. It issues A1 if the posting conditions are met; applying alone does not establish continued Swiss coverage ([BSV posting memo](https://www.bsv.admin.ch/dam/de/sd-web/nj5pRW599A3W/entsendungsmerkblatt-ch-eu.pdf)).
- **Non-treaty countries.** Income of a Swiss resident as owner or partner of a business or permanent establishment in a state without a social security agreement is exempt from Swiss contributions (AHVV art. 6ter let. a). Article 6ter separately excludes foreign earned income received by Swiss-resident persons taxed on expenditure (let. c); its wording does not restrict that separate branch to non-treaty states.
- **Double burden.** A person covered by a foreign state pension scheme can ask to be exempted where Swiss cover would be an unreasonable double burden (AHVV art. 3).

## Worked examples

### Example 1: designer with CHF 41,800 tax-reported net income

A self-employed graphic designer, aged 38, closes her 2026 accounts on 31 December. Her 2026 tax assessment shows net income from self-employment of CHF 41,800, after she deducted CHF 3,200 of own AHV/IV/EO contributions. She has no own capital in the business.

The accounting reconciliation is still 41,800 + 3,200 = CHF 45,000; that is **not** the statutory contribution base. With no capital interest or age allowance, adjusted net income is CHF 41,800. Its band rate is 6.976%, so the WSN method gives 41,800 × 100 / (100 − 6.976) = CHF 44,934.6405…, rounded down to **CHF 44,900**. This final base lies in the 7.222% band. The official contribution table gives **CHF 270.20 monthly, CHF 3,242.40 annually**, plus the fund's administration cost of up to 5% of the contributions. Use the table's annual rounding, rather than treating the raw percentage product as the final bill ([WSN nos. 1170 and 1177–1179](https://sozialversicherungen.admin.ch/de/d/6954/download?version=21); [official table, CHF 44,900 row](https://sozialversicherungen.admin.ch/de/d/6139/download?version=13)).

Her Akontobeiträge were set on CHF 40,000 from the last decision, whose band rate is 6.728%. The official table gives CHF 224.20 monthly, **CHF 2,690.40 annually or CHF 672.60 quarterly**, each paid by the 10th day after the quarter. On this table-based illustration the balance is **CHF 552**, payable within 30 days of the invoice. The Akonto is 83.0% of the final amount, above the 75% shortfall boundary, so that interest trigger does not apply; timely receipt of all payments remains required. These amounts exclude fund administration costs. The added rate and monthly amounts below are published lookup constants for the calculated base and original Akonto income; all original case inputs remain.

```oa-check
name: Self-employed CHF 41,800 net, 2026 gross-up and official table amounts
inputs:
  assessed_net_income: 41800
  own_contributions_deducted: 3200
  own_capital: 0
  rate_43000_to_45500_pct: 7.222
  akonto_income: 40000
  rate_38000_to_40500_pct: 6.728
  shortfall_limit_pct: 75
  grossup_rate_on_adjusted_net_pct: 6.976
  official_monthly_at_44900: 270.20
  official_monthly_at_40000: 224.20
steps:
  - income_before_contributions: assessed_net_income + own_contributions_deducted
  - grossed_up_at_band_rate: floor(assessed_net_income * 100 / (100 - grossup_rate_on_adjusted_net_pct) / 100) * 100
  - contribution_income: grossed_up_at_band_rate
  - unrounded_final_rate_product: contribution_income * rate_43000_to_45500_pct / 100
  - final_contributions: official_monthly_at_44900 * 12
  - unrounded_akonto_rate_product: akonto_income * rate_38000_to_40500_pct / 100
  - akonto_year: official_monthly_at_40000 * 12
  - akonto_quarter: akonto_year / 4
  - balance_due: final_contributions - akonto_year
  - akonto_share_pct: round(akonto_year / final_contributions * 100, 1)
  - above_shortfall_limit_by: akonto_share_pct - shortfall_limit_pct
expected:
  income_before_contributions: 45000.00
  contribution_income: 44900.00
  grossed_up_at_band_rate: 44900.00
  unrounded_final_rate_product: 3242.678
  final_contributions: 3242.40
  unrounded_akonto_rate_product: 2691.20
  akonto_year: 2690.40
  akonto_quarter: 672.60
  balance_due: 552.00
  akonto_share_pct: 83.0
  above_shortfall_limit_by: 8.0
```

### Example 2: consultant with CHF 120,000, full rate, own capital and pillar 3a

A self-employed consultant, aged 50, has no BVG pension fund. His 2026 profit before his own AHV/IV/EO contributions is CHF 120,000. He has CHF 150,000 of own capital in the business at 31 December 2026.

This is a conditional worksheet, not an established 2026 contribution assessment. The edge case is the interest deduction. No completed source here establishes that rate, so this example preserves the explicit assumption that it equals the 2025 rate of 1%; replace it with the actual BSV figure before use. The starting CHF 120,000 is expressly before own contributions, not a tax-reported net amount to gross up again. Interest: 150,000 x 1% = CHF 1,500. Contribution income: 120,000 - 1,500 = CHF 118,500, above CHF 60,500, so the full 10% applies: CHF 11,850 (AHV 8.1% = 9,598.50, IV 1.4% = 1,659, EO 0.5% = 592.50). The administration cost is up to 5% more, at most CHF 592.50.

Pillar 3a: we assume his Akonto deducted for tax in 2026 equals the final CHF 11,850. His earned income for 3a is the profit after own AHV contributions: 120,000 - 11,850 = CHF 108,150. Without a pension fund the limit is 20%: CHF 21,630, which is under the CHF 36,288 cap. He would need earned income of CHF 181,440 to reach the cap. The interest on own capital is an AHV-only deduction and does not change the 3a figure.

```oa-check
name: Self-employed CHF 120,000, full rate 2026, interest on own capital, pillar 3a without BVG
inputs:
  profit_before_own_contributions: 120000
  own_capital: 150000
  assumed_capital_interest_pct: 1
  full_rate_pct: 10
  ahv_pct: 8.1
  iv_pct: 1.4
  eo_pct: 0.5
  admin_cost_max_pct: 5
  pillar3a_share_pct: 20
  pillar3a_cap: 36288
steps:
  - capital_rounded: ceil(own_capital / 1000) * 1000
  - capital_interest: capital_rounded * assumed_capital_interest_pct / 100
  - contribution_income: floor((profit_before_own_contributions - capital_interest) / 100) * 100
  - contributions: contribution_income * full_rate_pct / 100
  - ahv: contribution_income * ahv_pct / 100
  - iv: contribution_income * iv_pct / 100
  - eo: contribution_income * eo_pct / 100
  - admin_cost_max: contributions * admin_cost_max_pct / 100
  - earned_income_for_3a: profit_before_own_contributions - contributions
  - pillar3a_limit: min(earned_income_for_3a * pillar3a_share_pct / 100, pillar3a_cap)
  - income_needed_for_cap: pillar3a_cap * 100 / pillar3a_share_pct
expected:
  capital_interest: 1500.00
  contribution_income: 118500.00
  contributions: 11850.00
  ahv: 9598.50
  iv: 1659.00
  eo: 592.50
  admin_cost_max: 592.50
  earned_income_for_3a: 108150.00
  pillar3a_limit: 21630.00
  income_needed_for_cap: 181440.00
```

## Ask the client first

1. Has the compensation fund accepted you as self-employed for this activity, and which fund (cantonal or professional)?
2. Your net income from self-employment for the year, the own AHV/IV/EO contributions you deducted, and the own capital at the required business-year end.
3. Your Akonto for the year and whether the income has changed a lot since the last decision.
4. Your age, and whether you also have a salary from an employer.
5. Are you in a BVG pension fund (yours, your profession's or the substitute institution)? This sets the 3a limit.
6. Do you work in another country, or live abroad? This can move all contributions out of Switzerland.

## Sources

Historical dates below record earlier selected reads, not whole-instrument certification. On 3 December 2026 the current WSN 2026 version 21, nos. 1169–1182 and 2071–2075, and the official contribution table version 13 (valid from 2025, with the same relevant 2026 bands) were read for gross-up order, exceptions, spouse conditions and official annual rounding. This is not a reading of the judgments cited in WSN footnotes. On 2 December 2026 the linked 2026 leaflets 2.02/2.03 and section 3 of 2.01, BSV notice 504, the relevant 2026 column of the BSV pension figures, ESTV circular 18a sections 5.1 and 5.3–5.6, and the Swiss–EU posting memo's applicable scope were read. The cited Fedlex pages were read in their rendered official form: AHVG/AHVV selected contribution provisions, including fund affiliation and the full/part-year non-employed method, in the 1 January 2026 edition, IVG art. 3, IVV art. 1bis in the current 1 June 2025 edition, EOG art. 27, BVG arts. 4/8/44 and BVV 3 arts. 7/7a/7b. The distinct EOV art. 36/38/42/47 was subsequently read in its 1 June 2026 edition for the actual EO rate/scale and collection exceptions; the EDI administration-ceiling ordinance arts. 1–3 was read in its current in-force 1 January 2012 edition for the 5% ceiling. AHVG art. 153a was read for its precise incorporation/population statement, not as a full reading of the agreements or incorporated EU acts. Separately selected 1 January 2027 AHVG art. 8 and AHVV arts. 21/28 do not change the 2026 calculation. Other historical source rows are not newly dated. The BSV figures URL now displays 2026/2027 and ©2027; only its explicit 2026 column is used.

| Source | URL | Recorded read date |
|---|---|---|
| BSV WSN, Stand 1 January 2026, version 21, nos. 1169–1182 and 2071–2075 | https://sozialversicherungen.admin.ch/de/d/6954/download?version=21 | 2026-12-03 |
| BSV contribution tables, version 13, valid from 1 January 2025; usage notes, bands and CHF 40,000 / 44,900 rows | https://sozialversicherungen.admin.ch/de/d/6139/download?version=13 | 2026-12-03 |
| Informationsstelle AHV/IV, Merkblatt 2.02 Beiträge der Selbstständigerwerbenden an die AHV, die IV und die EO, Stand 1. Januar 2026: read for the 10.0% total rate, the 2026 sliding scale (no. 6) and the CHF 530 minimum | https://www.ahv-iv.ch/p/2.02.d | 2026-11-14 |
| Informationsstelle AHV/IV, Merkblatt 2.03 Beiträge der Nichterwerbstätigen an die AHV, die IV und die EO, Stand 1. Januar 2026: read for the rules and figures this Guide cites from it | https://www.ahv-iv.ch/p/2.03.d | 2026-10-23 |
| Informationsstelle AHV/IV, Merkblatt 2.01 Lohnbeiträge an die AHV, IV und EO, Stand 1. Januar 2026: read for the rules and figures this Guide cites from it | https://www.ahv-iv.ch/p/2.01.d | 2026-10-23 |
| Informationsstelle AHV/IV, Update Sozialversicherungen in der Schweiz, Änderungen 2026: read for the rules and figures this Guide cites from it | https://www.shop.ahv-iv.ch/data/docs/de/82816/Update-%C2%ABSozialversicherungen-in-der-Schweiz%C2%BB-Stand-1.-Januar-2026.pdf | 2026-10-23 |
| AHVG, SR 831.10, version of 1 January 2026, art. 3, 8, 9, 9bis, 10, 14, 15, 16, 34ter (and the version of 1 January 2027, art. 8) | https://www.fedlex.admin.ch/eli/cc/63/837_843_843/de | 2026-10-23 |
| AHVV, SR 831.101, version of 1 January 2026, art. 3, 6ter, 6quater, 17 to 25, 27, 28, 28bis, 34 to 34b, 41bis, 42 (and the version of 1 January 2027, art. 21) | https://www.fedlex.admin.ch/eli/cc/63/1185_1183_1185/de | 2026-10-23 |
| IVG, SR 831.20, version of 1 January 2026, art. 3 | https://www.fedlex.admin.ch/eli/cc/1959/827_857_845/de | 2026-10-23 |
| IVV, SR 831.201, historical recorded edition 1 January 2025; art. 1bis was read on 2 December in the current 1 June 2025 edition (IV part of the sliding scale) | https://www.fedlex.admin.ch/eli/cc/1961/29_29_29/de | 2026-10-23 |
| EOG, SR 834.1, version of 1 June 2026, art. 27 | https://www.fedlex.admin.ch/eli/cc/1952/1021_1046_1050/de | 2026-10-23 |
| BVG, SR 831.40, version of 1 January 2025 (current), art. 4, 8, 44 | https://www.fedlex.admin.ch/eli/cc/1983/797_797_797/de | 2026-10-23 |
| BVV 3, SR 831.461.3, version of 1 January 2025 (current), art. 7, 7a | https://www.fedlex.admin.ch/eli/cc/1985/1778_1778_1778/de | 2026-10-23 |
| EDI ordinance, SR 831.143.41, current in-force 1 January 2012 edition, arts. 1–3: 5% administration-cost ceiling and commencement | https://www.fedlex.admin.ch/eli/cc/2011/675/de | 2026-12-02 |
| EOV, SR 834.11, 1 June 2026 edition, selected art. 36/38/42/47: actual EO rate/scale and collection exceptions | https://www.fedlex.admin.ch/eli/cc/2005/187/de | 2026-12-02 |
| BSV, Mitteilungen an die AHV-Ausgleichskassen Nr. 504 (interest on own capital, 2025), 19 January 2026: read for the rules and figures this Guide cites from it | https://sozialversicherungen.admin.ch/de/d/21883/download | 2026-10-23 |
| BSV, Wichtige Masszahlen im Bereich der beruflichen Vorsorge 2025 und 2026: read for the rules and figures this Guide cites from it | https://www.bsv.admin.ch/dam/de/sd-web/GZplHByBJoFc/Internet_Masszahlenarticles_25_26_d.pdf | 2026-10-23 |
| BSV, Merkblatt Entsendung Schweiz-EU: read for the rules and figures this Guide cites from it | https://www.bsv.admin.ch/dam/de/sd-web/nj5pRW599A3W/entsendungsmerkblatt-ch-eu.pdf | 2026-10-23 |
| ESTV, Kreisschreiben Nr. 18a, Steuerliche Behandlung von Vorsorgebeiträgen und -leistungen der Säule 3a, 22 December 2025: read for the rules and figures this Guide cites from it | https://www.estv.admin.ch/dam/de/sd-web/yQgKmvu80LEr/dbst-ks-2025-1-018a-dv-de.pdf | 2026-10-23 |

Not yet confirmed / inputs to obtain: the actual own-capital interest rate is an input to obtain for the contribution year under AHVV art. 18(2), not a 2026 nominal rate supplied by this Guide. Example 2 preserves the historical 1% assumption only and is not an actual 2026 assessment. No combined 2027 minimum or non-employed schedule is supplied or calculated in this 2026 Guide. The selected 2027 AHVG/AHVV provisions state AHV components only; use the relevant 2027 schedule for that later year, rather than the 2026 combined totals. Obtain the actual fund's administration-cost rate before calculating its charge; 5% is the published ceiling, not a default rate. Future financing of the 13th pension and an IV/EO allocation of the self-employed minimum are not calculated or asserted here.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ch-ahv-iv` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ch-ahv-iv. If neither is available, confirm every figure against the official source pages cited above before relying on it.
