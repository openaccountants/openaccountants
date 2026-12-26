---
name: cameroon-corporate-income-tax
description: "Cameroon company income tax (impot sur les societes) for 2026: 30% and 25% rates, CAC, 2.2% instalments and minimum tax, loss carry-forward, return dates and penalties, under the CGI Edition 2026."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/cameroon-corporate-income-tax"
  jurisdiction: "CM"
  tax_year: "2026"
  last_updated: "2026-12-19"
---

# Cameroon company income tax v0.3

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

## Who this applies to

Use this computation for ordinary companies within CGI articles 2–3 after checking article 4 exemptions and special regimes. Under articles 5 and 5 bis, check treaties and identify the businesses operated or transactions carried out in Cameroon. Test the registered office or effective management, permanent establishment, dependent representative and significant economic presence. Even without those connections, an autonomous cycle of purchase or production followed by resale in Cameroon can bring profit into scope. Check inseparable foreign operations of a Cameroon head office or effective management separately. Route nonresident digital businesses to `cameroon-cross-border` for the special gross-revenue regime and election in article 17 quater.

## Rates, bands and thresholds

| Item | Rate or amount | Source |
|---|---|---|
| Standard rate | 30% (33% with CAC) | CGI art. 17(1): https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| Annual turnover up to and including XAF 3 billion | 25% before CAC | CGI art. 17 bis: https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| CAC on company tax, instalments and minimum | 10% of principal and of surcharges | CGI art. C 83(1), (3), 21, 22(2): https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| Combined rate at the lower company rate | 27.5% computed as 25% + (10% × 25%) | CGI arts. 17 bis and C 83(1) https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| Monthly instalment, real regime | 2% of turnover (2.2% with CAC) | CGI art. 21(1)a: https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| Distributors of listed regulated-margin products | 14% of gross margin plus CAC | CGI art. 21: https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| Enterprise outside the tax centre register | 10% instalment, rising to 20% for forestry only if also missing a valid operating permit | CGI art. 21(1)e: https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| Minimum tax | Ordinary 2%, regulated margins 14% on the separate base below, plus CAC. Do not equate the residual 5% simplified wording with IGS | CGI art. 22(2): https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| Cash payment not deductible | XAF 100,000 or more per operation | CGI art. 8 bis: https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| Loss carry-forward | Up to the 4th following year; 6th for qualifying credit institutions and State portfolio enterprises in restructuring | CGI art. 12: https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |

## The base

1. Reconcile all taxable operations including asset disposals to net profit. Deduct directly necessary business expenses subject to article 7 restrictions. Check the FOB floor for exports and similar activities under article 20.
2. Add back article 7 expenses of XAF 100,000 or more per operation paid in cash, including exactly XAF 100,000. Reject invoices lacking article 150(3) details except foreign supplier invoices for that particular test. Reject invoices issued outside the electronic invoicing tracking system. Reject remuneration paid to professionals practising unlawfully or taxpayers absent from the active file on the transaction date (article 8 bis).
3. For a Cameroon resident or established payer, article 8 ter bars charges and remuneration including disbursements linked to counterparties established or domiciled in a tax haven. Test an income tax rate below one third of the Cameroon rate or internationally designated non-cooperation on tax transparency and information exchange. The exception covers necessary goods purchased in their country of production and subjected to customs duties, plus remuneration for related services.
4. Deduct available losses against the next year's profit, carrying the unused amount forward successively through the fourth following year. [CGI article 12](https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf) extends the limit to the end of the sixth following year for qualifying credit institutions and State portfolio enterprises in restructuring. The [DGI’s 2021 fiscal measures, article 12](https://impots.cm/sites/default/files/documents/mesure%20fiscales%20F-A%202021.pdf) describe the two additional years. For a qualifying 2021 loss, the last possible year is 2021 + 6 = 2027.
   - Before using the extended period, obtain the authorised body's formal restructuring decision, evidence that the plan is under way and records of active supervision. Check [COBAC](https://www.beac.int/supervision-bancaire/la-commission-bancaire/) monitoring for a credit institution. For a State portfolio enterprise, obtain evidence of monitoring by the [Commission Technique de Réhabilitation (CTR)](https://spm.gov.cm/site/?q=fr/content/motaze-louis-paul). The [Budget Directorate’s annex, page 29](https://www.dgb.cm/wp-content/uploads/2023/12/ANNEXE-PLF-2024-concours-financiers-EEP-2022.pdf) lists the CTR on the public enterprise performance monitoring platform. The platform’s task is to set up a shared database for financial analysis. These records alone do not establish tax eligibility. Hold the extra years pending individual confirmation. Check this point with one of our partner accountants.
5. Round taxable profit down to the nearest XAF 1,000. Apply the rate for the company's current turnover and add municipal surtax (CAC) at 10% of the principal. CAC also applies to corresponding tax surcharges. Refer special and incentive rates under article 17(2).
6. Compare that result with the annual minimum before deducting supported instalments. For the ordinary regime, round the previous year's gross turnover excluding taxes on direct business operations down to XAF 1,000. Apply 2% and add CAC. For regulated margins, article 23 instead specifies gross margin plus bonuses and commissions of all kinds. Check the applicable article 21 category and any election before using the 14% branch. Do not infer the annual base from monthly sales.
7. Confirm the régime du réel before using these examples. Articles 93 ter–quinquies list the synthetic regime (IGS) separately. Article 22(2) still mentions 5% for a simplified regime. Do not apply that label to an IGS case without a specific basis. Refer changes of regime, missing prior years and special sectors.

## Deadlines and filing

| Taxpayer | Statutory return date for the 2026 calendar year, before any relief or calendar adjustment |
|---|---|
| Large enterprises unit | 15 March 2027 (art. 18) |
| Medium and specialised tax centres | 15 April 2027 |
| Centres for local taxation and individuals | 15 May 2027 |

File the OHADA results return with the prescribed personnel document (DIPE). Include the applicable accounts, using CIMA for insurers and COBAC for credit and microfinance institutions where applicable. By the same deadline, an enterprise approved under a special regime must file a summary of the relevant transactions showing the theoretical taxes. For an existing business operating under the approval, check the separate accounting and specific statistical and tax return requirements.

Send the annual summary of stock movements and the stock management software by the same deadline. If the accounts are computerised, submit the stock movement summary electronically. Article 18 also covers legal entities that have not opted for company income tax or are exempt from it. Confirm filing channels and any weekend adjustments before scheduling.

Pay monthly instalments by the 15th of the following month. Under article 21(1)(b)–(c), listed flour milling, pharmaceutical and fertiliser producers apply 2% after a 50% reduction in turnover. Listed distributors of petroleum products and domestic gas, flour products, pharmaceuticals, press products or fertilisers use 14% of gross margin. Add CAC in both cases. If ordinary treatment is more favourable, notify the tax centre by letter by 31 January. That choice uses 2.2% of turnover including CAC and binds through year end. Check actual monthly collections for telephony and connected activities under article 21 bis. Reconcile purchase prepayments and source deductions to tax-system certificates before taking credit (articles 21–22). To deduct purchase prepayments, attach a list naming each supplier and showing the amounts purchased and tax withheld to the return (article 22(1)).

## Penalties and interest

| Item | Amount | Source |
|---|---|---|
| Late spontaneous declaration or payment | 10% monthly, capped at 30% of principal. Late payment also carries 1.5% monthly interest. Check the applicable start event and count through the last day of the payment month | LPF art. L 106: https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| Understatement after adjustment | Good faith 30%, bad faith 100%, fraud 150%. Interest 1.5% monthly capped at 50%. Reconcile L 95 and L 98 on timing before computing. Check L 96(2) for the 15% penalty on accepted amounts spontaneously paid after audit, without later remission or settlement | LPF art. L 95, L 96: https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| No return after notice | Official assessment plus 100%, rising to 150% on repeat. Additional non-remittable fine per missing declaration on notice expiry, XAF 200,000 large, 100,000 medium or specialised, 50,000 local | LPF art. L 97: https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |
| DSF missing or transmitted late | Non-remittable XAF 5,000,000 large, 1,000,000 medium or specialised, 250,000 divisional, without prejudice to L 97 | LPF art. L 99(3): https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf |

## Cross-border points

Add back indirectly transferred profits by comparison with independent dealings. Test dependence or control under article 19 bis. Article 19(2) dispenses with the link requirement for a tax haven or privileged regime, including no liability or income tax more than half below the comparable Cameroon amount. For the detailed analysis, see `cameroon-transfer-pricing`. Payments abroad: see `cameroon-cross-border`.

## Two worked examples that recompute

```oa-check
name: Turnover 2 billion, profit 200 million, 2026
inputs:
  turnover: 2000000000
  profit: 200000000
steps:
  - tax: profit * 0.25
  - cac: tax * 0.10
  - total: tax + cac
  - instalments: turnover * 0.022
  - minimum: turnover * 0.022
  - balance: max(total, minimum) - instalments
expected:
  tax: 50000000
  cac: 5000000
  total: 55000000
  instalments: 44000000
  minimum: 44000000
  balance: 11000000
```

```oa-check
name: Turnover 5 billion, profit 40 million, minimum applies, 2026
inputs:
  turnover: 5000000000
  profit: 40000000
steps:
  - tax: profit * 0.33
  - minimum: turnover * 0.022
  - due: max(tax, minimum)
expected:
  tax: 13200000
  minimum: 110000000
  due: 110000000
```

Both examples assume the ordinary real regime, identical tax-exclusive turnover in the current and previous years, no special relief and amounts already rounded. The same input therefore serves two different tests. In the first example, all monthly instalments were paid. In the second, XAF 110,000,000 is the liability including CAC before instalment credits.

## Ask the client first

1. Turnover excluding tax for this year and the previous year, and evidence of instalments paid?
2. Which tax office manages the company?
3. Any special or incentive regime?
4. Any price-margin activity?
5. Losses brought forward and from which years?

## Sources

| Source | URL | Read on |
|---|---|---|
| Code General des Impots, Edition 2026 (DGI): arts. 2–7, 8 bis and ter, 12, 17–23, 93 ter–quinquies, C 82–83, L 95–99 and L 106 | https://www.impots.cm/sites/default/files/documents/CODE%20GENERAL%20DES%20IMPOTS%202026%20SITE%20DGI%20VERSION%20FRANCAISE.pdf | 2026-12-19 |
| DGI, Nouvelles mesures fiscales, article 12, extension for restructuring | https://impots.cm/sites/default/files/documents/mesure%20fiscales%20F-A%202021.pdf | 2026-12-20 |
| BEAC, COBAC supervisory powers | https://www.beac.int/supervision-bancaire/la-commission-bancaire/ | 2026-12-20 |
| Budget Directorate, 2024 budget annex on financial support to public entities, performance monitoring platform | https://www.dgb.cm/wp-content/uploads/2023/12/ANNEXE-PLF-2024-concours-financiers-EEP-2022.pdf | 2026-12-20 |
| Prime Minister’s Office, Finance Minister’s portfolio and attached CTR | https://spm.gov.cm/site/?q=fr/content/motaze-louis-paul | 2026-12-20 |

Not yet confirmed: depreciation rates; the Finance Law 2026 circular, a scan not read; portal steps.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-19. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `cameroon-corporate-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/cameroon-corporate-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
