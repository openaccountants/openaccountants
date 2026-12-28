---
name: ar-tax-overview
description: "Route an Argentina tax question for fiscal year 2026 to the correct Guide. Use for Ganancias, IVA, Monotributo, payroll, autonomos, corporate tax, residence, foreign payments, transfer pricing, company formation and Bienes Personales screening. Establish taxpayer, residence, activity, period and province before selecting a computation. This overview carries no independent rate table or filing calendar. Load the owning Guide and its dated official sources. Provincial/municipal taxes and personal-assets computations require additional current official sources. The output is a routing and missing-evidence checklist for professional review."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ar-tax-overview"
  jurisdiction: "AR"
  tax_year: "2026"
  last_updated: "2026-12-22"
---

# Argentina: tax overview 2026 v0.2

> **General reference only.** This skill is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status, or local procedures. Do not rely on it to file, pay, amend, or take a tax position without review by a qualified professional in the relevant jurisdiction.

## The method, step by step

Start with the taxpayer, the tax and the period. Collect the CUIT, legal form, residence and movement history, activities, fiscal opening and closing dates, transaction and payment dates, and every province and municipality involved. Prepare the working paper in Argentine pesos (ARS) and retain original amounts, currency and conversion evidence.

1. **Identify the tax year and source.** Under [Income Tax Law (LIG) arts. 1 and 24](https://biblioteca.arca.gob.ar/dcp/LEY_C_020628_2019_12_05), residents generally report worldwide income and non-residents report Argentine-source gains. Start with the individual’s calendar year. For article 53 income, identify the annual business period in which it accrued and the tax year in which that period ends. If there are no accounting records, check the calendar-year rule and any special closing date. Do not infer the source just from the payer’s address.
2. **Check the small-business regime.** For a small individual business, use [Monotributo](ar-monotributo.md) to test [activity and taxpayer eligibility](https://www.argentina.gob.ar/normativa/nacional/51609/actualizacion) and the table for the relevant period. Legal form alone does not establish eligibility. Check whether a unified payment already covers any local components before scheduling another payment.
3. **Choose the individual return or payroll calculation.** Use [individual income tax](argentina-income-tax.md) for general-regime rates, bands, allowances, income categories, credits and filing. For a 2026 individual return within the ordinary [RG 5692 art. 5 timetable](https://biblioteca.arca.gob.ar/search/query/norma.aspx?p=t:RAG%7Cn:5692%7Co:9%7Ca:2025%7Cf:07/05/2025), check the June 2027 CUIT calendar and any special schedule. For employee withholding, use [payroll](argentina-payroll.md) and distinguish monthly, annual and final calculations. Keep those tables separate from the annual self-employed calculation.
4. **Identify the company’s fiscal opening and close.** Use [corporate income tax](ar-corporate-income-tax.md) for the base, losses, inflation adjustments, advances and annual return. Select the [indexed scale under LIG art. 73](https://biblioteca.arca.gob.ar/dcp/LEY_C_020628_2019_12_05) by fiscal opening. The closing date matters separately for the filing method below.
5. **Separate IVA calculation from filing.** Use [IVA computation](argentina-iva.md) to check ordinary, reduced and increased rates, exempt transactions, exports, imported services, output tax and input credits. Use [IVA filing](ar-vat-return.md) for the monthly [Portal IVA return for registered taxpayers](https://biblioteca.arca.gob.ar/search/query/norma.aspx?p=t:RAG%7Cn:5705%7Co:9%7Ca:2025%7Cf:30/05/2025). Do not use a Monotributo limit as a general IVA registration threshold.
6. **Separate personal and employer obligations.** Use [social contributions](ar-social-contributions.md) for autónomos and employee and employer contributions. For concurrent covered activities, [Law 24.241 arts. 5, 12 and 13](https://biblioteca.arca.gob.ar/dcp/LEY_C_024241_1993_09_23) requires separate contributions. An autónomo payment does not discharge employer duties. Calculate payroll income-tax withholding separately. For employer health contributions accruing from 1 January 2027, use the [replacement provision in Law 27.802 arts. 165–166](https://biblioteca.arca.gob.ar/dcp/LEY_C_027802_2026_02_27). Check collective and special regimes before calculating. The ordinary employer rate under the replacement provision is 6% of covered remuneration. Disregard any older instruction to reduce it in 2027.
7. **Identify international dealings.** Use [cross-border](argentina-cross-border.md) for residence, source, permanent establishments, payments to foreign beneficiaries, treaty documents and foreign tax credits. Use [transfer pricing](argentina-transfer-pricing.md) to screen foreign related parties, non-cooperative and low or zero tax jurisdictions, and any separate reporting on goods traded with independent parties. See the fiscal opening test below.
8. **Separate registrations and local taxes.** Use [company formation](ar-company-formation.md) for SA, SRL, SAS and foreign entities. List registry, national tax, provincial and employer registrations separately. For Ingresos Brutos and municipal charges, check each jurisdiction’s current code, activity classification and interjurisdictional rules. Where the [unified Monotributo scheme](https://arca.gob.ar/monotributo/ayuda/monotributo-unificado.asp) applies, a single payment can include simplified provincial Ingresos Brutos in a participating jurisdiction and a municipal contribution if the municipality or commune has a collection agreement with the province.
9. **Screen personal assets separately.** [ARCA’s Bienes Personales overview](https://www.arca.gob.ar/gananciasYBienes/bienes-personales/default.asp) uses a 31 December snapshot each year. Inventory domestic and foreign holdings before testing scope. Obtain the current rules for liability, exemptions, minimum, rates, valuation, REIBP and substitute taxpayers. Do not assume every holding is taxable or copy an income-tax residence result into this calculation.
10. **Check the authority and edition.** [Decree 953/2024 arts. 1, 2 and 6](https://www.argentina.gob.ar/normativa/nacional/decreto-953-2024-405666/texto) dissolved AFIP and created ARCA as its legal successor. Match older AFIP references to the applicable rule and period. Hand off the chosen Guides, evidence, relevant dates and unresolved questions for professional review.

## Which date controls the filing route?

- **Company return.** For taxpayers within the scope of [RG 5908 arts. 1–4](https://biblioteca.arca.gob.ar/search/query/norma.aspx?p=t%3ARAG%7Cn%3A5908%7Co%3A9%7Ca%3A2026%7Cf%3A01%2F10%2F2026) with commercial year ends from June 2026 inclusive, the Ganancias Personas Jurídicas web service requires Clave Fiscal level 2 or higher. For original returns from 19 October 2026 through 28 February 2027, choose the web service or SIAP. From 1 March 2027 the web service is mandatory for those originals. [ARCA’s F. 713 instructions](https://www.arca.gob.ar/gananciasYBienes/ganancias/personas-juridicas/declaracion-jurada/presentacion.asp) keep earlier closes on SIAP and require amendments to follow the original filing channel.
- **Financial statements.** Check [RG 5611 art. 1, item 2](https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-5611-2024-407181/texto) separately for the financial statements and supporting documents submitted through Presentación Única de Balances (PUB). Confirm the applicable documentation, any additional financial reporting requirements and each deadline separately. A channel change does not establish an extension.
- **International reporting.** For taxpayers within LIG article 53(a)–(d), first paragraph, [RG 5903 arts. 2, 74 and 75](https://biblioteca.arca.gob.ar/search/query/norma.aspx?p=t%3ARAG%7Cn%3A5903%7Co%3A9%7Ca%3A2026%7Cf%3A28%2F09%2F2026) applies to fiscal years beginning on or after 1 October 2026. A calendar year starting in January 2026 stays under the earlier rules even when reported in 2027. Distinguish the covered related-party and jurisdiction cases from independent goods trade. For imports or exports on another’s account, identify the owner of the goods for reporting. Check the reporting thresholds before deciding which documents are due.

## When to refuse or refer

Stop before calculating or filing if the taxpayer, period, activity, jurisdiction or source of income remains unresolved. Refer disputed residence, special industries, promotion or gaming regimes, reorganisations, complex financial instruments, provincial pension funds, assets-tax elections and unsupported historical periods for specialist review. These limits establish no exemption.

Do not use the former approximate nationwide turnover-tax range or assume a general June extension for companies. Check each tax’s adjustment mechanism, applicable period, filing calendar and evidence separately. A Guide’s tax year does not establish professional approval.

## Sources

| Source and scope | Official URL | Read on |
|---|---|---|
| LIG arts. 1, 24 and 73. Income scope, attribution and annual scale indexing. | https://biblioteca.arca.gob.ar/dcp/LEY_C_020628_2019_12_05 | 2026-12-02 |
| Monotributo annex art. 2. Small taxpayer screen. | https://www.argentina.gob.ar/normativa/nacional/51609/actualizacion | 2026-11-28 |
| RG 5692 arts. 1–5. Individual filing season. | https://biblioteca.arca.gob.ar/search/query/norma.aspx?p=t:RAG%7Cn:5692%7Co:9%7Ca:2025%7Cf:07/05/2025 | 2026-12-19 |
| RG 5705 arts. 1–2 and commencement. Registered IVA route. | https://biblioteca.arca.gob.ar/search/query/norma.aspx?p=t:RAG%7Cn:5705%7Co:9%7Ca:2025%7Cf:30/05/2025 | 2026-11-27 |
| Law 24.241 arts. 5, 12 and 13. Concurrent activities and deposits. | https://biblioteca.arca.gob.ar/dcp/LEY_C_024241_1993_09_23 | 2026-12-22 |
| Law 27.802 arts. 165–166. Employer health contribution transition. | https://biblioteca.arca.gob.ar/dcp/LEY_C_027802_2026_02_27 | 2026-12-22 |
| ARCA unified Monotributo. Provincial and municipal components. | https://arca.gob.ar/monotributo/ayuda/monotributo-unificado.asp | 2026-12-22 |
| ARCA Bienes Personales. Annual asset inventory. | https://www.arca.gob.ar/gananciasYBienes/bienes-personales/default.asp | 2026-12-22 |
| Decree 953/2024 arts. 1–2 and 6. Agency succession. | https://www.argentina.gob.ar/normativa/nacional/decreto-953-2024-405666/texto | 2026-12-22 |
| RG 5908 arts. 1–4. Company return transition. | https://biblioteca.arca.gob.ar/search/query/norma.aspx?p=t%3ARAG%7Cn%3A5908%7Co%3A9%7Ca%3A2026%7Cf%3A01%2F10%2F2026 | 2026-12-22 |
| ARCA Presentación. F. 713 and amendments. | https://www.arca.gob.ar/gananciasYBienes/ganancias/personas-juridicas/declaracion-jurada/presentacion.asp | 2026-12-22 |
| RG 5611 art. 1. Separate PUB submission. | https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-5611-2024-407181/texto | 2026-12-22 |
| RG 5903. Publication and art. 2 scope read on 22 December. Arts. 74 and 75 read on 2 December. | https://biblioteca.arca.gob.ar/search/query/norma.aspx?p=t%3ARAG%7Cn%3A5903%7Co%3A9%7Ca%3A2026%7Cf%3A28%2F09%2F2026 | 2026-12-02 and 2026-12-22 |

Not yet confirmed: current provincial/municipal rates and procedures; complete Bienes Personales/REIBP and substitute-taxpayer rules; the old unsupported nationwide provincial rate range and blanket June extension. Use the owning Guide's current official source for every rate, deadline and computation. Verify later changes before relying on any dated rule.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-22. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ar-tax-overview` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ar-tax-overview. If neither is available, confirm every figure against the official source pages cited above before relying on it.
