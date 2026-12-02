---
name: gr-efka
description: "Greek e-EFKA social insurance contributions of the self-employed for 2026: freelancers (ελεύθεροι επαγγελματίες), the self-employed (αυτοαπασχολούμενοι) and farmers insured under the former OGA. Covers the six insurance categories and their 2026 monthly amounts under ministerial decision Δ.15/Δ΄/1865/2026 (main pension, health in cash and in kind), the special category for the first five years of insurance, the EUR 10 unemployment (DYPA, former OAED) charge, the three supplementary and three lump-sum categories, farmers' six categories, the annual category choice, parallel employment, the payment deadline (last working day of the following month), late payment and KEAO, and the separate income-tax deductibility analysis. Trigger on: EFKA contributions, εισφορές μη μισθωτών 2026, ασφαλιστική κατηγορία, ειδική κατηγορία νέων, ελεύθερος επαγγελματίας ΕΦΚΑ, Greek freelancer social security. Out of scope: gr-employee-contributions (employees and employers), gr-income-tax (the tax computation), gr-cross-border (A1 and residence)."
version: 2.4
type: computation
jurisdiction: GR
tax_year: 2026
last_updated: 2026-12-02
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: payroll
---

# Greece: social insurance contributions of the self-employed (e-EFKA), 2026

Since 1 January 2020 the self-employed in Greece do not pay contributions on their income. Each person is placed in an insurance category and pays a fixed monthly amount for it, whatever they earn ([e-EFKA circular 3/2020](https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf)). The 2026 amounts are established by [ministerial decision Δ.15/Δ΄/1865, Gazette B318/29.01.2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1), articles 2–7. The separate circular 6/2026 link returned HTTP 403 and was not read in this assessment. This skill links to the pack's other skills rather than repeating them:

- `gr-employee-contributions`: contributions on employees' pay (employer and employee shares, the APD return).
- `gr-income-tax`: separate income-tax analysis of business profit and contribution deductibility.
- `gr-cross-border`: tax residence, the inbound regimes and EU social security (Regulation 883/2004, A1).

## Who this applies to

- **Freelancers and the self-employed** with a compulsory insurance obligation to e-EFKA and on its non-salaried register, including traders (former OAEE) and liberal professions such as engineers, lawyers and doctors ([circular 3/2020](https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf), section 3).
- **Farmers** insured under the former OGA rules. They have their own six categories ([circular 6/2026](https://www.efka.gov.gr/el/egkyklioi-kai-genika-eggrapha/egkyklios-62026), section A.2).
- **Choice of category.** Being placed in a category is compulsory. Which category is a free choice. It does not depend on years of activity or income ([e-EFKA FAQ, contributions of freelancers, the self-employed and farmers](https://www.e-efka.gov.gr/el/nees-eisphores-eleytheron-epaggelmation-aytotelos-apascholoymenon-kai-agroton)). Older material that ties a minimum category to years in business does not describe the system in force since 2020.
- **New entrants.** In the first five years of insurance a freelancer or self-employed person may choose the special category instead (see the table). Pensioners who take up self-employment cannot (circular 3/2020, section 4.B).

Out of this skill:

The following remuneration uses employee-contribution/APD rules, but that does not remove all non-salaried category procedures where the person also has such an activity:

- Freelancers paid on service invoices (ΔΠΥ) whose income comes exclusively from one or two natural or legal persons. Under art. 39(9) ν. 4387/2016 they are insured under employee rules and their contributions go on the client's APD. The e-EFKA FAQ still requires category selection and the parallel-employment flag so APD data can be reconciled. See `gr-employee-contributions` (same FAQ; circular 3/2020, section Z).
- Paid board members of an AE. Their board fees follow employee-contribution/APD rules even without an employment contract. A self-employed recipient must still select a category and flag parallel employment for reconciliation (same FAQ).
- Professional chamber fees (bar association, TEE, medical associations): this Guide does not determine these fees or their relationship to e-EFKA; obtain the applicable chamber record separately.

## Rates, bands and thresholds

All amounts are monthly, in euro, from 1 January 2026. They are the 2025 amounts raised by 2.5%, the 2025 rise in the consumer price index, under ministerial decision Δ.15/Δ΄/1865/2026 (ΦΕΚ Β΄ 318/29.01.2026) ([decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1)).

**Freelancers and the self-employed: main pension and health**

| Category | Main pension | Health, cash | Health, in kind | Total a month | Year | Source |
|---|---|---|---|---|---|---|
| 1st | 185.09 | 5.97 | 59.71 | 250.77 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |
| 2nd | 222.12 | 7.16 | 71.65 | 300.93 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |
| 3rd | 281.82 | 7.16 | 71.65 | 360.63 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |
| 4th | 354.66 | 7.16 | 71.65 | 433.47 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |
| 5th | 440.64 | 7.16 | 71.65 | 519.45 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |
| 6th | 597.06 | 7.16 | 71.65 | 675.87 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |
| Special category (first five years of insurance) | 111.06 | 3.58 | 35.82 | 150.46 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |

**Collected with the main contribution**

| Item | Amount a month | Year | Source |
|---|---|---|---|
| Unemployment branch (DYPA, still named OAED in the circular), freelancers and the self-employed, every category including the special one | EUR 10 | 2026 | [circular 3/2020](https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf), section 4.B |
| Health professionals' housing fund (Στέγη Υγειονομικών), health professionals only | EUR 2 | 2026 | [circular 3/2020](https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf), section 4.A |

For parallel employment, the unemployment and health-professional housing charges are collected once through employment where required; if they are not collected there, they accompany the non-salaried contributions. For former OGA insured people with parallel employment, unemployment is collected through employment where required; where that payment is not provided, LAE is collected with the non-salaried contributions (circular 3/2020, section Δ.4).

**Supplementary pension and lump-sum branches** (only for activities compulsorily insured in those branches; supplementary goes to e-EFKA or TEKA)

| Category | Supplementary | Lump sum (εφάπαξ) | Year | Source |
|---|---|---|---|---|
| 1st | 46.57 | 31.05 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1), articles 5 and 6 |
| 2nd | 56.13 | 37.02 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1), articles 5 and 6 |
| 3rd | 66.88 | 44.18 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1), articles 5 and 6 |

**Farmers (former OGA)**

| Category | Main pension | Health, cash | Health, in kind | Farmers' housing (ΛΑΕ) | Total a month | Year | Source |
|---|---|---|---|---|---|---|---|
| 1st | 108.67 | 3.58 | 34.63 | 2.39 | 149.27 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |
| 2nd | 131.35 | 3.58 | 41.79 | 2.39 | 179.11 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |
| 3rd | 165.99 | 3.58 | 41.79 | 3.58 | 214.94 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |
| 4th | 208.98 | 3.58 | 41.79 | 3.58 | 257.93 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |
| 5th | 260.33 | 3.58 | 41.79 | 4.78 | 310.48 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |
| 6th | 352.28 | 3.58 | 41.79 | 7.16 | 404.81 | 2026 | [decision Δ.15/Δ΄/1865/2026](https://api.et.gr/apiFEK/2/2026/318/pdf#page=1) |

**Reductions and floors**

| Item | Rule | Year | Source |
|---|---|---|---|
| Mothers | Main pension contribution cut by 50% for the first 12 months after the birth. This covers freelancers, the self-employed and farmers. Apply to the local e-EFKA office with the birth record or another document proving the birth; there is no deadline, and the 12 months are recalculated once the application is recorded. A mother already in the special category gets the cut on the 1st category pension amount instead, as only the larger reduction applies | 2026 | [e-EFKA FAQ, reduced contributions for mothers](https://www.e-efka.gov.gr/el/sychnes-eroteseis/asphalisi-eisphores/asphalismenoi/me-misthotoi-0/meiomenes-eisphores-gia-meteres-me-misthotes); [circular 3/2020](https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf), section ΣΤ |
| Parallel employment | Contributions on all activities together must reach at least the 2nd category. Contributions from employment are compared branch by branch, and only the shortfall is paid; a higher selected category can require an additional main-pension difference. In the special category the floor is the 1st category. In the supplementary and lump-sum branches the floor is the category chosen in that branch, and only the difference is paid | 2026 | [circular 3/2020](https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf), section Δ; [e-EFKA FAQ, supplementary contributions](https://www.e-efka.gov.gr/el/eisphores-0); [e-EFKA FAQ, lump-sum contributions](https://www.e-efka.gov.gr/el/sychnes-eroteseis/asphalisi-eisphores/asphalismenoi/me-misthotoi-0/epikoyrike-asphalise-kai-ephapax-paroche-pronoia-sychnes-erotapan/ephapax-paroche-pronoia/ephapax-paroche-pronoia-eisphores) |

## The taxable base

There is no income base. The contribution is the fixed monthly amount for the chosen category in each branch, plus the amounts collected with it.

- **How the category is set.** Main pension and health go together: the health amount follows the pension category. The supplementary category need not match the main category. For lump sum, use the category actually recorded for that branch; this Guide does not establish a current election or mismatch permission ([circular 3/2020](https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf); [e-EFKA FAQ, supplementary contributions](https://www.e-efka.gov.gr/el/eisphores-0)).
- **Changing category.** The framework allows an annual move to a higher or lower category effective from 1 January of the following year. Without a new application, the previous category remains. This Guide does not establish a current application window or deadline: obtain the actual official notice before applying (circular 3/2020, section 1).
- **The special category.** It can be chosen at the start of insurance or later, for whatever remains of the first five years, and only once. During those five years the person may move to one of the six categories for a year and come back. When the five years are complete the person moves to the 1st category until the end of that year, unless they had chosen a higher one. Someone with more than one self-employed activity cannot use it ([circular 3/2020](https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf), section 4.B; [e-EFKA FAQ](https://www.e-efka.gov.gr/el/nees-eisphores-eleytheron-epaggelmation-aytotelos-apascholoymenon-kai-agroton)).
- **More than one self-employed activity.** One contribution is paid, in one of the six categories, chosen freely. Farmers who must stay under the former OGA rules choose from the farmers' table ([circular 3/2020](https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf), section Δ.3).
- **Income-tax boundary.** A contribution amount calculated here is not a determination of its income-tax deductibility. This Guide does not decide the allowable expense, payment year, unpaid-contribution treatment or surcharge deduction; use a separately verified analysis in `gr-income-tax`.


## Deadlines and filing

- **Payment notice.** After registration, e-EFKA posts the contribution notice and payment/obligation details in the person's account in the "Εισφορές Μη Μισθωτών" online service. Notices are suspended if parallel employment was declared at registration, pending reconciliation using payroll data. This payment-notice procedure does not establish monthly-filing obligations; do not infer that a return is unnecessary ([e-EFKA FAQ](https://www.e-efka.gov.gr/el/nees-eisphores-eleytheron-epaggelmation-aytotelos-apascholoymenon-kai-agroton)).
- **Payment deadline.** Each month's contributions are due by the last working day of the following month ([circular 3/2020](https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf), section 1). January 2026 contributions were due by Friday 27 February 2026. December 2026 contributions are due by Friday 29 January 2027.
- **One notice for everything.** Supplementary and lump-sum contributions are on the same notice as main pension and health, and are paid with the same RF payment code ([e-EFKA FAQ, supplementary contributions](https://www.e-efka.gov.gr/el/eisphores-0)). TEKA members see their supplementary contributions in TEKA's own online services (same page).
- **How to pay.** Through any bank or ELTA via DIAS, by payment order or standing order. From a SEPA bank, by euro transfer to IBAN GR16 0110 0400 0000 0400 1384 017 (BIC ETHNGRAA), quoting the RF code on the notice ([e-EFKA FAQ](https://www.e-efka.gov.gr/el/nees-eisphores-eleytheron-epaggelmation-aytotelos-apascholoymenon-kai-agroton)).
- **Category choice.** Use the actual current application notice; this Guide supplies no application-window or deadline determination.

## Penalties and interest

- **Late payment.** The e-EFKA FAQ states that statutory surcharges appear on the monthly notice, are paid with the current RF code and are cleared first. This Guide supplies no current interest-rate formula or interest calculation; obtain the actual applicable assessment and rate before calculating a charge ([e-EFKA FAQ](https://www.e-efka.gov.gr/el/nees-eisphores-eleytheron-epaggelmation-aytotelos-apascholoymenon-kai-agroton)).
- **Transfer to KEAO.** Unpaid contributions become overdue debt once e-EFKA issues a debt assessment act (ΠΒΟ). It is drawn up in the month after the deadline and in any case within six months. The act goes to KEAO, the social security debt collection centre, within a month (same FAQ).
- **Missed instalments on a settlement.** Under the ν. 4152/2013 settlement as amended by ν. 4997/2022, one late instalment in each twelve months of the plan costs a 15% surcharge on that instalment. Under the art. 54 ν. 4305/2014 settlement, a late instalment costs 2% a month. Depending on the applicable scheme conditions, late payment may also cause loss of the settlement; paying a surcharge alone does not establish that the settlement continues ([e-EFKA FAQ for debtors, KEAO](https://www.e-efka.gov.gr/el/sychnes-eroteseis/opheiletes-keao/themata-diakanonismoy-opheilon-sychn-erotapan-keao/genika)).
- **72-instalment / other debt-settlement boundary.** This Guide does not establish an available settlement, its eligibility, application deadline, instalment count, minimum payment or treatment of later debt. Obtain the actual KEAO decision or notice before computing a settlement payment.
- **Tax analysis.** This Guide makes no income-tax deduction determination for late-payment charges; that requires separate verified tax analysis.


## Cross-border points

- **Applicable insurance system.** Establish the actual coverage determination, covered activity and period before computing Greek contributions. This Guide supplies no automatic exemption outcome from possession of an A1. See `gr-cross-border` for that separate method.
- **Paying from abroad.** Contributions can be paid by SEPA transfer quoting the RF code (see Deadlines).

## Worked examples

Both original narratives and complete calculations are preserved below. The arithmetic uses the confirmed category amounts. Branch membership is a stated scenario input, not a finding about any real client; the engineer’s actual compulsory-branch gateway remains unverified. Tax deduction outcomes remain non-usable pending the evidence hold above.

### Example 1: established consultant in the 1st category, no supplementary branch

Eleni is a management consultant, a former OAEE trader with eight years of insurance and no supplementary or lump-sum obligation. She stayed in the 1st category for 2026. Each month she pays 250.77 for main pension and health plus EUR 10 for unemployment, EUR 260.77 in all. Over 2026 she pays EUR 3,129.24. Her January contributions were due by 27 February 2026. Her December contributions fall due in January 2027. EUR 3,129.24 is contribution arithmetic, not an income-tax deduction or filing result; deductibility and the relevant tax year require separate verified analysis in `gr-income-tax`.

```oa-check
name: Freelancer, 1st category, 12 months of 2026, no supplementary
inputs:
  main_and_health_monthly: 250.77
  unemployment_monthly: 10
  months: 12
steps:
  - monthly_total: main_and_health_monthly + unemployment_monthly
  - annual_total: monthly_total * months
expected:
  monthly_total: 260.77
  annual_total: 3129.24
```

### Example 2: new engineer whose five years end mid-year, with supplementary and lump sum

Giorgos is a civil engineer. He was first insured on 1 July 2021 and chose the special category. His activity is compulsorily insured in the supplementary and lump-sum branches, where he is in the 1st category of each. His five years of insurance end on 30 June 2026. The edge case is the switch: from July to December 2026 he moves to the 1st category, as he did not choose a higher one.

From January to June he pays 150.46 plus EUR 10, EUR 160.46 a month. From July to December he pays 250.77 plus EUR 10, EUR 260.77 a month. Every month he also pays 46.57 supplementary and 31.05 lump sum, EUR 77.62. His total for 2026 is 6 x 160.46 + 6 x 260.77 + 12 x 77.62 = EUR 3,458.82.

```oa-check
name: Special category to 1st category on 1 July 2026, plus supplementary and lump sum
inputs:
  special_monthly: 150.46
  first_cat_monthly: 250.77
  unemployment_monthly: 10
  supplementary_monthly: 46.57
  lump_sum_monthly: 31.05
  months_special: 6
  months_first: 6
steps:
  - special_period: (special_monthly + unemployment_monthly) * months_special
  - first_period: (first_cat_monthly + unemployment_monthly) * months_first
  - other_branches: (supplementary_monthly + lump_sum_monthly) * (months_special + months_first)
  - annual_total: special_period + first_period + other_branches
expected:
  special_period: 962.76
  first_period: 1564.62
  other_branches: 931.44
  annual_total: 3458.82
```

## Ask the client first

1. When were you first insured anywhere in Greece, and are you a pensioner? (This decides whether the special category is open.)
2. Which category did you choose for 2026 for main pension and, if your activity has them, for supplementary and lump sum?
3. Are you also employed, or do you bill only one or two clients on service invoices? (Parallel insurance floor, or employee rules under art. 39(9).)
4. Do you carry on more than one self-employed activity, or farm under the former OGA rules?
5. Have you had a child in the last 12 months? (50% cut in the main pension contribution.)
6. Do you have unpaid contributions, a KEAO settlement, or an A1 from another country?

## Sources

Earlier dates below are retained citation/maintenance records, not proof that all listed scopes were fully read on 14 November. The substantive independent review was recorded on 23 October 2026. Newly completed limited readings and the failed source attempt are listed separately.

| Source / earlier recorded scope | URL | Recorded date |
|---|---|---|
| e-EFKA circular 6/2026: read for 2026 contributions of freelancers, the self-employed and farmers (all category tables, EUR 10 unemployment, EUR 2 health professionals, in force 1.1.2026) | https://www.efka.gov.gr/el/egkyklioi-kai-genika-eggrapha/egkyklios-62026 | 2026-11-14 |
| e-EFKA circular 3/2020: read for new contributions of freelancers, the self-employed and farmers (free choice, special category rules, parallel insurance, payment deadline, mothers, late-payment interest) | https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf | 2026-11-14 |
| e-EFKA FAQ: read for contributions of freelancers, the self-employed and farmers (category choice, special category, payment, late payment, KEAO transfer) | https://www.e-efka.gov.gr/el/nees-eisphores-eleytheron-epaggelmation-aytotelos-apascholoymenon-kai-agroton | 2026-11-14 |
| e-EFKA FAQ: read for supplementary contributions of the non-salaried | https://www.e-efka.gov.gr/el/eisphores-0 | 2026-11-14 |
| e-EFKA FAQ: read for lump-sum contributions of the non-salaried | https://www.e-efka.gov.gr/el/sychnes-eroteseis/asphalisi-eisphores/asphalismenoi/me-misthotoi-0/epikoyrike-asphalise-kai-ephapax-paroche-pronoia-sychnes-erotapan/ephapax-paroche-pronoia/ephapax-paroche-pronoia-eisphores | 2026-11-14 |
| e-EFKA FAQ: read for reduced contributions for mothers | https://www.e-efka.gov.gr/el/sychnes-eroteseis/asphalisi-eisphores/asphalismenoi/me-misthotoi-0/meiomenes-eisphores-gia-meteres-me-misthotes | 2026-11-14 |
| e-EFKA general document 1811441/13.07.2026: read for new non-salaried online services (category choice window December to January) | https://www.efka.gov.gr/el/egkyklioi-kai-genika-eggrapha/geniko-eggrafo-181144113-07-2026 | 2026-11-14 |
| e-EFKA circular 15/2026, 72-instalment settlement under art. 22 ν. 5313/2026 | https://www.efka.gov.gr/el/egkyklioi-kai-genika-eggrapha/egkyklios-152026 | 2026-11-14 |
| e-EFKA FAQ for debtors: read for KEAO (settlement surcharges) | https://www.e-efka.gov.gr/el/sychnes-eroteseis/opheiletes-keao/themata-diakanonismoy-opheilon-sychn-erotapan-keao/genika | 2026-11-14 |
| Income Tax Code (ν. 4172/2013), Ministry of Finance codification to ν. 5264/2025, arts. 22 and 23 | https://minfin.gov.gr/koinopoiisi-kodikopoiisis-tou-kodika-forologias-eisodimatos-symfona-me-to-arthro-83-par-55-tou-n-5104-2024/ | 2026-11-14 |

| Newly completed source / actual scope | URL | Actual read / attempt date |
|---|---|---|
| Ministerial decision Δ.15/Δ΄/1865, Gazette B318: full operative articles 2–7, tables/populations/indexation/1 January 2026 effect; relevant recitals read. Circular 6 was not recovered. | https://api.et.gr/apiFEK/2/2026/318/pdf#page=1 | 2026-12-02 |
| Circular 3/2020: full operative sections 1–7, 2020 framework/special/parallel/maternity/notices/deadline/own interest statement. Historical 2020–2022 amounts are not 2026 parameters. | https://www.e-efka.gov.gr/sites/default/files/2021-08/%CE%95%CE%93%CE%9A%CE%A5%CE%9A%CE%9B%CE%99%CE%9F%CE%A3%203-2020.pdf | 2026-12-02 |
| Original contribution FAQ: full selected notice, parallel-notice suspension, bank/SEPA, surcharge-priority and PBO/KEAO and DPY/paid-board/APD paragraphs; printed updates 2025–2026. | https://www.e-efka.gov.gr/el/nees-eisphores-eleytheron-epaggelmation-aytotelos-apascholoymenon-kai-agroton | 2026-12-02 |
| Mothers FAQ: full four questions/answers, including procedure and special-category interaction; printed update 26 June 2025. | https://www.e-efka.gov.gr/el/sychnes-eroteseis/asphalisi-eisphores/asphalismenoi/me-misthotoi-0/meiomenes-eisphores-gia-meteres-me-misthotes | 2026-12-02 |
| Supplementary FAQ: full selected category-choice, parallel floor, combined-notice/RF and TEKA paragraphs; the supplementary conditions are limited to that branch. | https://www.e-efka.gov.gr/el/eisphores-0 | 2026-12-02 |
| Lump-sum FAQ: full selected parallel chosen-category floor, combined-notice and RF-payment paragraphs; 2020 initial-selection provisions are historical, not current election proof. | https://www.e-efka.gov.gr/el/sychnes-eroteseis/asphalisi-eisphores/asphalismenoi/me-misthotoi-0/epikoyrike-asphalise-kai-ephapax-paroche-pronoia-sychnes-erotapan/ephapax-paroche-pronoia/ephapax-paroche-pronoia-eisphores | 2026-12-02 |
| KEAO FAQ: full late-instalment surcharge paragraph including possible settlement loss; printed update 13 December 2022. | https://www.e-efka.gov.gr/el/sychnes-eroteseis/opheiletes-keao/themata-diakanonismoy-opheilon-sychn-erotapan-keao/genika | 2026-12-02 |
| Category-window document: HTTP 403, no body read; exact unit stopped. | https://www.efka.gov.gr/el/egkyklioi-kai-genika-eggrapha/geniko-eggrafo-181144113-07-2026 | 2026-12-02 attempt only |
| Circular 15/2026: HTTP 403, no body read; exact unit stopped. | https://www.efka.gov.gr/el/egkyklioi-kai-genika-eggrapha/egkyklios-152026 | 2026-12-02 attempt only |
| Minfin tax-code codification: HTTP 403, no body read; exact unit stopped. | https://minfin.gov.gr/koinopoiisi-kodikopoiisis-tou-kodika-forologias-eisodimatos-symfona-me-to-arthro-83-par-55-tou-n-5104-2024/ | 2026-12-02 attempt only |
| Circular 6/2026: original URL returned HTTP 403; no body read, exact unit stopped. | https://www.efka.gov.gr/el/egkyklioi-kai-genika-eggrapha/egkyklios-62026 | 2026-12-02 attempt only |

Not yet confirmed: the applicable current interest assessment/rate; the current category-selection notice; any available KEAO settlement; income-tax deductibility and payment-year treatment; and the person’s actual compulsory supplementary/lump-sum coverage are not determined here. Do not infer a current deadline, settlement, tax deduction or branch membership from the illustrative cases or earlier source records.
