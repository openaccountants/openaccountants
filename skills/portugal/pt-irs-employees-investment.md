---
name: pt-irs-employees-investment
description: "Portuguese personal income tax (IRS) for tax year 2026 for residents who earn a salary (Category A), a pension (Category H), investment income (Category E dividends and interest), rent (Category F) or capital gains on shares and property (Category G). Covers the 2026 IRS bands of CIRS art. 68 as set by the 2026 State Budget (Lei 73-A/2025), the solidarity surcharge, the specific deduction for employees and pensioners, deductions from the tax (dependants, general family expenses, health, education, rent, invoice VAT), IRS Jovem, the 28% and 25% special rates and the option to aggregate, the reduced rates for long residential leases, the 50% inclusion of property gains and main-home reinvestment, joint or separate filing, the Modelo 3 return and IRS automatico, late filing fines and interest. Trigger on: 'IRS Portugal employee', 'Modelo 3 2026', 'Anexo A', 'Anexo E', 'Anexo F', 'Anexo G', 'englobamento', 'rendas IRS 25%', 'mais-valias imoveis 50%', 'deducoes a coleta', 'IRS Jovem 2026', 'tributacao conjunta'. Out of scope: self-employed income (pt-income-tax), payroll withholding (portugal-payroll), foreign income and treaties (pt-foreign-source-treaties), NHR and IFICI (pt-nhr-ifici), crypto (portugal-crypto-tax)."
version: 0.4
jurisdiction: PT
tax_year: 2026
last_updated: 2026-12-19
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
type: computation
---

# Portugal: IRS for employees, pensioners and investment income (tax year 2026)

This Guide computes the annual IRS of a Portuguese resident individual whose income is salary, pension, dividends and interest, rent or capital gains. It is the annual return (Modelo 3), filed between 1 April and 30 June 2027 for income earned in 2026.

Sibling skills, which this one links to and does not repeat:

- `pt-income-tax`: self-employed income (Category B, Anexo B), the simplified regime coefficients. Tax year 2026.
- `portugal-payroll`: monthly withholding on salaries and social security (TSU).
- `pt-foreign-source-treaties`: foreign income of residents, the foreign tax credit and Anexo J.
- `pt-nhr-ifici`: the old non-habitual resident regime and IFICI (20% flat rate). Check this first: a person under either regime is taxed differently and cannot use IRS Jovem.
- `portugal-crypto-tax`: crypto gains and income.

The law is the Código do IRS (CIRS). The Tax Authority (Autoridade Tributária e Aduaneira, AT) publishes the consolidated text, article by article, on the Portal das Finanças. This update reuses applicable completed Portugal quotations dated 27–28 November and the earlier independent review, with missing operative clauses read on 1 December 2026. A source link alone is not proof of a completed read. The general table below is the ordinary mainland computation; regional relief, special pensions, treaty and special-regime outcomes require their own applicable rules.

## Who this applies to

**Residents.** A person is resident for a year if, in that year, they spent more than 183 days in Portugal in any 12-month period starting or ending in the year, or had a home there on any day of that period in conditions that suggest they intend to keep it as their habitual residence (CIRS art. 16(1)). A day of presence is any day that includes an overnight stay (art. 16(2)). Residents are taxed on worldwide income.

**Part-year residents.** For the day/home tests, residence normally starts on the first day of presence; if resident on any day of the previous year, it starts on 1 January of the qualifying year (art. 16(3)). It normally ends on the last day of presence (art. 16(4)). The whole-year departure rules in art. 16(14) and (16), the foreign-tax defence in (15), and the Portuguese-national low-tax relocation rule in (6)–(7) must be checked before using a split year. Arrival and departure cases belong to cross-border work; this skill assumes a full-year resident.

**Non-residents** with Portuguese salary, pension or rent are taxed at flat rates by withholding or by autonomous rates (art. 71(4), art. 72(6)) and the ordinary resident credits in art. 78(1) are restricted by art. 78(5). EU/EEA relief has separate gateways; this is not a blanket denial of every non-resident relief. They are out of scope here.

**Income categories in scope:** A (employment), H (pensions), E (capital: dividends, interest), F (property: rent), G (capital gains, other than crypto). Category B (self-employed) is in `pt-income-tax`.

**The household.** Married couples and civil partners are taxed separately by default. They may opt for joint taxation each year, and both must make the option in the return (art. 59(2)). Under separate taxation each spouse declares their own income plus 50% of the dependants' income (art. 59(1)). Use the family position on 31 December and the actual art. 13 dependant tests, not age alone. These include non-emancipated minors; qualifying adult children/stepchildren or former wards up to 25 whose annual income does not exceed the statutory RMMG amount; and adult children unable to work and support themselves. Shared-custody income and expenses follow the actual agreement and notification rules.

## Rates, bands and thresholds

| Item | Rate or amount | Tax year | Source |
|---|---|---|---|
| IRS band 1: taxable income up to EUR 8,342 | 12.20% (average 12.200%) | 2026 | CIRS art. 68(1), wording of Decreto-Lei 212/2026 (effect from 1 January 2026): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs68.aspx |
| Band 2: over 8,342 to 12,587 | 15.20% (average 13.212%) | 2026 | same |
| Band 3: over 12,587 to 17,838 | 20.70% (average 15.416%) | 2026 | same |
| Band 4: over 17,838 to 23,089 | 23.60% (average 17.277%) | 2026 | same |
| Band 5: over 23,089 to 29,397 | 30.60% (average 20.136%) | 2026 | CIRS art. 68(1), band 5 in Decreto-Lei 212/2026 https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Decreto-Lei-212-2026.pdf and https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs68.aspx |
| Band 6: over 29,397 to 43,090 | 34.60% (average 24.732%) | 2026 | same |
| Band 7: over 43,090 to 46,566 | 43.10% (average 26.103%) | 2026 | same |
| Band 8: over 46,566 to 86,634 | 44.60% (average 34.658%) | 2026 | same |
| Band 9: over 86,634 | 48.00% | 2026 | same |
| Solidarity surcharge | 2.5% on taxable income over EUR 80,000 up to 250,000; 5% over 250,000 | 2026 | CIRS art. 68-A: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs68a.aspx |
| IAS (social support index) | EUR 537.13 | 2026 | Social Security, 2026 IAS, p. 17 https://www.seg-social.pt/ptss/pssd/documento/cmc1xnoen00dakl2y9vd3tedj |
| Specific deduction, Category A | 8.54 × EUR 537.13 gives a derived EUR 4,587.09 per employee, capped at gross income. Use compulsory social protection and statutory health contributions instead if higher | 2026 | CIRS art. 25(1)(a) and (2): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs25.aspx and IAS https://www.seg-social.pt/ptss/pssd/documento/cmc1xnoen00dakl2y9vd3tedj |
| Specific deduction, Category H | 8.54 × EUR 537.13 gives a derived EUR 4,587.09 per pensioner, capped at pension income. Add compulsory contributions only to the extent they exceed that deduction | 2026 | CIRS art. 53(1), (2), (4): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs53.aspx and IAS https://www.seg-social.pt/ptss/pssd/documento/cmc1xnoen00dakl2y9vd3tedj |
| Minimum existence reference value | Higher of EUR 12,880 and 1.5 × 14 × IAS. The EUR 12,880 floor applies in 2026 | 2026 | CIRS art. 70(1) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs70.aspx |
| Minimum existence, indexed amount | 1.5 × 14 × EUR 537.13 gives a derived EUR 11,279.73 | 2026 | CIRS art. 70(1) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs70.aspx and IAS https://www.seg-social.pt/ptss/pssd/documento/cmc1xnoen00dakl2y9vd3tedj |
| Dividends and interest from Portuguese payers | 28% final withholding; residents may opt to aggregate | 2026 | CIRS art. 71(1) and (9): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs71.aspx |
| Capital income not withheld (for example foreign interest) | 28% autonomous rate | 2026 | CIRS art. 72(1)(d): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Dividends of PT or qualifying EU/EEA companies, if aggregated | Only 50% included where art. 40-A conditions and required foreign certification are established; actual unproven foreign-entity eligibility is non-usable | 2026 | CIRS art. 40-A(1), (2), (4): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs40a.aspx |
| Rent from residential leases | Ordinary 25%; first test the 2026–2029 EBF art. 45-C 10% rule below and any more favourable rate | 2026 | CIRS art. 72(2) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Permanent housing lease 5 to under 10 years | 25% less 10 points = 15% (a further 2 points off per equal-duration renewal, capped at 10 renewal points) | 2026 | CIRS art. 72(3) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Permanent housing lease 10 to under 20 years | 25% less 15 points = 10% | 2026 | CIRS art. 72(4) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Permanent housing lease 20 years or more | 25% less 20 points = 5% | 2026 | CIRS art. 72(5) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Long-lease reductions, leases signed from 1 January 2024 | No reduction if rent exceeds the applicable local limit for that property type by more than 50%. From 1 September 2026, references to Portaria 176/2019 point to the RSAA limits in Annex III, article 4. A new lease qualifying under article 72(3)–(5) gets another 5 points off if rent is at least 5% below the previous lease on that property | 2026 | [DL 97/2026 arts. 14 and 18](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/decreto-lei-97-2026.pdf) and CIRS art. 72(23) and (24) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Other rent (shops, offices) | 28% autonomous rate | 2026 | CIRS art. 72(1)(e) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Net gains on shares and securities | 28% autonomous rate | 2026 | CIRS art. 72(1)(c) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Listed securities and open funds held over 2 years | 10% (strictly over 2 to under 5 years), 20% (5 to under 8 years), 30% (8 years or more) of the positive or negative balance excluded. Omit income under arts. 43(3) and 72(18)(b) and (c) from this relief. Combine the adjusted balance with the other art. 10(1)(b) balances under art. 43(6). Residents must disregard losses where the counterparty is subject to a regime under LGT art. 63-D(1) or (5). For securities of the same kind carrying identical rights, use the oldest first per custodian. On transfer the sending institution must provide the acquisition date and historical cost where possible | 2026 | CIRS art. 43(5), wording of Lei 31/2024: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_31_2024.pdf |
| Short-term securities gains, compulsory aggregation | Held under 365 days and taxable income (including the gain) at or above EUR 86,634 | 2026 | CIRS art. 72(14) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx, https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs68.aspx |
| Property gains | Ordinarily 50% of the net balance, then aggregated; art. 43(2)(a) includes 100% if non-repayable public support for purchase or works exceeded 30% of the IMI taxable value, the sale took place less than 10 years after the applicable event (purchase, signing the works acceptance declaration or paying the last supported expense), and no legal or regulatory burden or special regime restricts or conditions disposal | 2026 | CIRS art. 43(2)(b) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_71_2018.pdf |
| Gains on shares of unlisted micro and small companies | 50% of the positive balance only after full DL 372/2007 classification; then ordinary 28% unless aggregation applies. Do not assume eligibility from the company label. For an EU company abroad, test the same size, ownership and listing conditions. Arbitration 751/2024-T decided the Belgian company’s eligibility on its own facts. An unestablished classification is non-usable | 2026 | CAAD 751/2024-T https://caad.org.pt/tributario/decisoes/view.php?l=MjAyNTA0MDExMjUzNTUwLlA3NTFfMjAyNC1UIC0gMjAyNS0wMi0yMCAtIEpVUklTUFJVREVOQ0lBLnBkZg%3D%3D and statutory tests under CIRS art. 43(3), art. 72(1)(c) and (13) https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/informacoes_vinculativas/rendimento/cirs/Documents/PIV_14807.pdf, https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx |
| Return filing exemption for low salary or pension | Total EUR 8,500 or less with no withholding | 2026 | CIRS art. 58(1)(b): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs58.aspx |

The 2026 rates of the first six bands are lower than the final 2025 rates. The initial 2026 table under Lei 73-A/2025 changed the art. 68 rates and thresholds. Bands 2 to 5 were cut (for example band 2 went from 16.00% to 15.70%) and every band limit was raised. Decreto-Lei 212/2026 of 4 November 2026 then cut the rates of bands 1 to 6 to 12.20%, 15.20%, 20.70%, 23.60%, 30.60% and 34.60% for income obtained in 2026, with effect from 1 January 2026; the table above shows those rates.

**Moderate residential rent, 2026–2029.** EBF art. 45-C(1), inserted by Decreto-Lei 97/2026 art. 9 with effect from 1 January 2026 (art. 18(2)), gives a 10% autonomous rate on income earned through 31 December 2029 from leases exclusively for housing whose monthly consideration does not exceed the art. 2(2)–(3) moderate-rent limit, unless a more favourable rate applies. The initial statutory limit is 2.5 × the 2026 RMMG; with mainland RMMG EUR 920, that is a **derived EUR 2,300**. Check any applicable updating ordinance. Art. 3 counts the whole property/contract consideration, including permanently attached items and value-enhancing services despite separate contracts; for multiple tenants/owners use the whole amount, and for rent use the annual amount divided by the months elapsed in that year. A lease under five years is not automatically taxed at 25%. Source: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/decreto-lei-97-2026.pdf (arts. 2–3, 9 and 18). The Category B/IRC 50% inclusion in EBF art. 45-C(2) is a different regime, not another 50% reduction of Category F income.

## The taxable base

**Step 1: gross income by category.** Category A is all pay for work, including the holiday and Christmas subsidies and taxable benefits in kind. Category H is pensions.

**Step 2: specific deductions.**

- Category A: EUR 4,587.09 per earner (8.54 x IAS, art. 25(1)(a)), capped at the gross. If the employee's compulsory social security and statutory health subsystem contributions are higher, deduct them instead (art. 25(2)). Qualifying union dues, excluding consideration for the listed health/education/elder-care/housing/insurance/social-security benefits and limited to 1% of gross, are deducted at twice their amount (art. 25(1)(c)). The art. 25(1)(a) deduction can rise to 75% of 12 × IAS only to the extent the difference consists of indispensable professional-order dues personally paid for activity carried on exclusively as an employee (art. 25(4)).
- Category H: the whole pension if it is EUR 4,587.09 or less; otherwise EUR 4,587.09, plus compulsory social-protection/statutory-health contributions only to the extent they exceed that deduction (art. 53). Qualifying union dues receive the same doubled 1%-of-gross treatment. Temporary/life annuities not paying pensions within art. 11(1)(a)–(c) do not receive the art. 53(1) allowance; alimony and other special pension cases are not ordinary band-taxed retirement pensions. Check this point with one of our partner accountants.
- Category F: actual documented costs borne and paid to obtain or preserve the income, including rental insurance and mandatory condominium charges, allocated to the actual property/share. Finance costs, depreciation, furniture, appliances, comfort/decoration items and AIMI are excluded (art. 41(1)). IMI/stamp duty paid in the year count only for property whose income is taxed that year. The 24-month pre-letting conservation/maintenance rule requires payment and no intervening use other than letting. Subletting has its own gross-difference rule; do not deduct these costs again. Art. 41(8)'s additional own-home rent deduction requires the previous home to have been the tax domicile for at least 12 months, relocation over 100 km, and both leases registered; without those facts no such deduction is assumed.
- Category G: determine the statutory realisation and acquisition values, then the permitted costs, before balancing gains and losses (arts. 10(4), 43, 44, 46, 50 and 51). For purchased property use the IMT acquisition value (or its hypothetical base if no IMT); a higher IMT realisation value normally prevails unless the actual lower amount is proved by the prescribed process. Add evidenced improvements within the last 12 years and necessary acquisition/disposal expenses; improvement costs during business use are excluded, and substantial public support can restrict costs. Art. 50 requires the applicable official indexation coefficient where more than 24 months elapsed; no coefficient is invented here. Gifts, self-builds, business transfers, disputed values and an actual year's coefficient require their own evidence. Check this point with one of our partner accountants.

**Step 3: autonomous rate or aggregation.** Ordinary employment, ordinary retirement pensions and taxable property gains are aggregated (englobamento); the special art. 72 categories, including qualifying alimony and third-party tips, are not automatically ordinary band income. Rent, capital income and securities gains are taxed at their autonomous or final rates (art. 71 and 72) unless the resident opts to aggregate them (art. 71(9), art. 72(13)). If the person aggregates one item of a category, every item of that category must be aggregated (art. 22(5)). Compare the complete tax under both choices, including partial inclusion, mandatory aggregation, minimum existence, losses and credit caps; a marginal-rate comparison alone is not sufficient. Worked example 2 preserves the old 25% comparison and tests the omitted 10% rental rule.

**Step 4: IRS Jovem.** A taxpayer aged 35 or under who is not a dependant can exempt part of their Category A and B income for the first 10 years of earning income, by opting in the return (CIRS art. 12-B(1); the 2020 to 2021 regime was the old art. 2-B, now replaced). Dependent years do not count for the transition into the current regime; no study-completion condition is imposed by the current rule. The exemption is 100% in year 1, 75% in years 2 to 4, 50% in years 5 to 7 and 25% in years 8 to 10, capped each year at 55 x IAS = EUR 29,542.15 of exempt income (art. 12-B(5)). Years with no Category A or B income do not count (art. 12-B(3)(b)). The exempt part is still counted to find the rate on the rest (art. 12-B(4), art. 22(4)). People who have had NHR or IFICI, opted for the returning-resident regime of art. 12-A, or whose tax affairs are not in regular standing cannot use it (art. 12-B(9)). Source: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs12b.aspx

**Step 5: minimum existence.** A taxpayer whose gross income comes mainly from employment, pensions or the professional activities in the table of Portaria 1011/2001 (except code 15) gets an amount (abatimento) taken off taxable income (art. 70(2)). The reference value is EUR 12,880 (art. 70(1)). If gross income is at or below the reference value, the amount is the reference value less the specific deductions and less the general expenses cap divided by the first band rate (for the ordinary EUR 250 cap and current 12.20% rate: 250 / 0.122 = **derived EUR 2,049.18**, not EUR 2,000; retain full precision in the formula). Above it, the amount tapers by the formulas in art. 70(2)(b) and (c) and (3). The amount is never negative and never more than gross income less specific deductions (art. 70(2)(d)). It does not apply to anyone in the household when total gross income exceeds 2.2 x 14 x IAS (EUR 16,543.60) times the number of taxpayers, or when income taxed at the final rates and not aggregated exceeds 14 x IAS (EUR 7,519.82) times the number of taxpayers (art. 70(4)). Gross income here includes every category even if exempt or excluded, such as the IRS Jovem part, but capital gains enter as the positive balance and rent as its positive result (art. 70(5)(a)). Thus positive rent is not omitted from the gross-income screen simply because it is taxed autonomously. Use the actual general-expense cap (zero for a dependent), actual specific deductions and the statutory L formula: reference − [general-expense cap / (first-band rate × 3.60)] + [first-band limit / 3.60]. The AT 2025 explanatory page is used only to clarify that denominator grouping in the unchanged paragraph 3, not to import 2025 rates or amounts. AT publishes the simplified formulas for each year in the first quarter of the next year (art. 70(6)).

**Step 6: tax by band.** Apply the art. 68 table to taxable income. AT computes the tax by taking the upper limit of the highest band fully used at that band's average rate (column B), plus the excess at the next band's normal rate (column A) (art. 68(2)). The result can differ by a cent from adding the bands one by one. Under joint taxation, divide taxable income by two, apply the table and multiply by two (art. 69). Then add solidarity tax; under joint taxation its EUR 80,000/EUR 250,000 tests apply to half the joint taxable income, and the resulting surcharge is doubled (art. 68-A(3)). Art. 68(2)'s printed EUR 8,059 reference is not substituted for the current table's EUR 8,342 limit.

**Step 7: deductions from the tax (deduções à coleta).** These reduce the tax, not the income, and only residents get them (art. 78(5)). Expense-based deductions need the prescribed identified evidence and reporting; art. 78(6) also permits another document where the supplier is exempt from invoicing, and the specific articles permit the relevant foreign-expense reporting. Art. 78-B(3) permits reporting an invoice without NIF through its QR/unique-document code. Business costs cannot be claimed again as private expenses. In the order of art. 78(1):

| Deduction | Amount | Source |
|---|---|---|
| Each dependant | EUR 600; EUR 300 each for shared custody with alternating residence | art. 78-A(1) |
| Dependant aged 3 or under at 31 December | plus EUR 126; shared alternating residence: EUR 63 per parent | art. 78-A(2)(a) |
| Second and later dependant aged 6 or under | plus EUR 300; shared alternating residence: EUR 150 per parent; not cumulative with the younger-child supplement | art. 78-A(3) and (4) |
| Ascendant living with the taxpayer, income not above the minimum pension | EUR 525 (EUR 635 if there is only one) | art. 78-A(1)(c), (2)(b) |
| General family expenses | 35% of invoices, up to EUR 250 per taxpayer; single parent 45%, up to EUR 335 | art. 78-B(1) and (9) |
| Health | 15% of qualifying unreimbursed costs, up to EUR 1,000; prescribed sectors/documents and reduced/exempt VAT or justified medical prescription for standard-rate purchases; qualifying health-only insurance | art. 78-C(1) |
| Education and training | 30% of qualifying costs, up to EUR 800; recognised providers, no double claim for Category B or reimbursed/excluded amounts. Displaced-student rent: age at most 25, school over 50 km from permanent home, identified/reporting evidence; rent deduction max EUR 400, overall cap up to EUR 1,100 where excess is rent, no same-property art. 78-E double claim | art. 78-D(1) and (11) |
| Rent of the taxpayer's permanent home | 15% of qualifying rent net of official support; 2026 ordinary cap EUR 900, preserving any higher phased low-income art. 78-E(4) cap; see below | art. 78-E(1)(a) and (10); Decreto-Lei 97/2026, art. 15(1), as reproduced by AT |
| Mortgage interest on the home, contracts up to 31 December 2011 only | 15%, up to EUR 296 (up to EUR 450 for low incomes) | art. 78-E(1)(b) and (5) |
| VAT on invoices from car and motorbike repair, restaurants and hotels, hairdressers and vets, and from 2026 bookshops, performing arts, theatres and venues, libraries, museums and monuments; public transport tickets and passes; newspaper and magazine subscriptions; gyms and sports clubs | 15% of the VAT (100% for public transport and periodical subscriptions, 35% for veterinary medicines, 30% for gyms and sports clubs), up to EUR 250 for the household | art. 78-F(1), (3), (6), (7), (8); points g) to l) added by Lei 73-A/2025 |

**Housing-credit limits.** Art. 78-E(10), read with DL 97/2026 art. 15(1), sets EUR 900 for 2026 and preserves a higher paragraph-4 limit. Lei 36/2024 art. 3 phases in 75% of the increase in 2026. Against the previous EUR 600/EUR 900 limits, the paragraph-4 endpoints are therefore **derived EUR 750/EUR 1,050**: EUR 1,050 at taxable income up to EUR 8,342; between EUR 8,342 and EUR 30,000, EUR 750 + EUR 300 × (30,000 − taxable income)/(30,000 − 8,342). Use the higher of that result and EUR 900; use the joint quotient where applicable, then the separate-filing and overall caps. For mortgage interest the higher cap is EUR 450 up to the first band and tapers as EUR 296 + EUR 154 × (30,000 − taxable income)/(30,000 − 8,342) up to EUR 30,000. These housing deductions are not cumulative for the same taxpayer under art. 78-E(6). Foreign EU/qualifying-EEA costs need the prescribed portal evidence.

**Rent paid from 2027.** For qualifying rent, the annual credit remains 15% after deducting official support. The ordinary ceiling rises to EUR 1,000 for the 2027 tax year. The higher limit in article 78-E(4) now applies in full. Let B be the top of the first IRS band for the year of the expense. At taxable income up to B the ceiling is EUR 1,100. Above B through EUR 30,000, use the greater of EUR 1,000 and EUR 800 + EUR 300 × (30,000 − taxable income) / (30,000 − B). Above EUR 30,000 use EUR 1,000. Apply the joint quotient and filing limits where relevant. A return filed in 2027 for 2026 expenses still uses the 2026 limits. [CIRS art. 78-E(1), (4), (10) and transitional notes](https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78e.aspx)

**Overall cap.** The deductions for health, education, housing, alimony, invoice VAT, care homes, tax benefits and domestic work (art. 78(1)(c) to (h), (k) and (m)) together cannot exceed a cap per household (art. 78(7)). The dependants and general family expenses deductions sit outside it. The cap is:

- no cap if taxable income is EUR 8,342 or less;
- EUR 1,000 + EUR 1,500 x (80,000 - taxable income) / (80,000 - 8,342) for taxable income between EUR 8,342 and EUR 80,000;
- EUR 1,000 above EUR 80,000.

Health costs reimbursed by insurers or equivalent bodies are excluded to that extent; ordinary education needs recognised providers, and school-meal/student-rent classifications must be reported. Invoice-VAT relief is limited to the specified CAE activities, qualifying transport operators and reduced-rate periodical subscriptions, with no second education claim for the same restaurant invoice.

For three or more dependants the cap rises by 5% per dependant (art. 78(8)). Under joint taxation the cap uses taxable income after the divisor of two (art. 78(7)).

Separate taxation halves the household-based limits for each spouse (art. 78(14)).

**Step 8: credits.** Deduct withholding and payments on account (art. 78(2)). Only these give a refund if they exceed the tax (art. 78(3)).

**Losses.** A negative category result is used only against that taxpayer's positive results in the same category. Art. 55(1)(b) permits rental losses for the following six years, but the right lapses if the relevant property fails to produce Category F income in at least 36 months of the following five years (55(8)). The included property-gain negative balance carries for five years; securities losses carry for five years where the taxpayer elects or is required to aggregate. Indirect-assessment years do not permit the current deduction (55(7)). Establish the original loss, remaining life and actual aggregation/property use; do not offset a rental or securities loss against salary.

**Property gains and the main home.** A gain on the sale of the taxpayer's own permanent home is excluded if the sale proceeds less the amount repaid on a loan to acquire that property are reinvested in another permanent home in Portugal, elsewhere in the EU or in an EEA state with tax information exchange between 24 months before and 36 months after the sale, the intention and amount are declared in the return for the year of sale, and the home sold was the tax domicile for the 12 months before (art. 10(5)). A partial reinvestment excludes a proportional part of the gain (art. 10(12)). The prior-home 12-month test is measured before the sale or, if earlier, reinvestment; exceptional family changes need their actual statutory conditions. For a purchased replacement, use it as the household home within 12 months; for construction/improvement, the cadastral request is within 48 months from sale and occupation by the end of the fifth following year. Fix the tax domicile, and check the substantial-public-support exclusion (art. 10(6)). Annual declarations report intended and actual reinvestments under art. 57(4). Delayed judicial completion, exceptional circumstances, pension-product reinvestment and grants are special-case computations: Check this point with one of our partner accountants.

**Reinvestment in housing for rent.** For sales of residential property from 1 January 2026 to 31 December 2029, Decreto-Lei 97/2026 added a second exclusion. Reinvest the proceeds, less repayment of any loan used to acquire the property sold, by acquiring ownership of Portuguese housing for rent within the same 24-month and 36-month window. Declare the intention and amount in the sale-year return. Partial reinvestment excludes only the corresponding proportion of the gain. Count from the later of reinvestment and realisation of the gain. Sign a qualifying lease within six months, allowing only the time strictly necessary for a documented justified impediment such as urgent works. The property must be let for at least 36 months in total during the first five years. The months can be consecutive or separate. Keep rents within the DL 97/2026 art. 2(2)–(3) limit throughout the first five years, and do not transfer the new property for consideration or gratuitously within that period. Under article 10(9), failure to sign a timely qualifying lease brings the gain into the year the reinvestment period expires. For excessive rent use the year the limit is exceeded, for insufficient letting use the year the duration requirement is breached, and for a transfer use the disposal year. Article 10(31) adds the equivalent of compensatory interest from the year of the original gain. The rent limit initially uses 2.5 × 2026 RMMG, with the whole-consideration rules and any valid updating ordinance. Source: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs10.aspx

## Deadlines and filing

| What | When | Source |
|---|---|---|
| Household composition and shared-expense percentages for the IRS automatico | By end of February 2027 | CIRS art. 58-A(6), art. 78(11) |
| AT shows the e-fatura deduction totals | By 15 March 2027; complaints by 31 March 2027 | CIRS art. 78-B(6) and (7) |
| Modelo 3 return for 2026 income | 1 April to 30 June 2027, online only, whether or not 30 June is a working day | CIRS art. 60(1): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs60.aspx |
| Foreign tax credit not yet known | If entitled to an international double tax credit whose amount remains undetermined in the source state on 30 June 2027, notify AT of eligibility, the income type and source state during 1 April to 30 June 2027. Filing then extends to 31 December 2027 | CIRS art. 60(3) and (4) |
| Payment of the balance due | By 31 August 2027 when AT issues the assessment in the normal period (art. 77(a)); by 31 December 2027 when it is issued in the art. 77(c) period | CIRS art. 97(1)(a) and (c): https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs97.aspx |
| Correction of a filed return | Within 30 days of a fact changing already declared income or creating a prior-year declaration duty, unless the Code provides another period | CIRS art. 60(2) |

**The return.** The current model authority read is Portaria 104/2026/1; its models apply to 2015 and following income years, but this is not a claim that the final 2027 filing software/instructions have already been published. Use the applicable filing version. Modelo 3 with the annexes the income needs: Anexo A (employment and pensions), E (capital income, only if aggregating or not withheld), F (rent), G (capital gains), H (tax benefits and deductions), J (foreign income, see `pt-foreign-source-treaties`), L (NHR or IFICI, see `pt-nhr-ifici`).

**IRS automatico.** For taxpayers in the group set by regulation, AT prepares a provisional return and assessment from the data it holds (art. 58-A(1)). The taxpayer can confirm it, and it then counts as filed (art. 58-A(2)). If they neither confirm nor file by 30 June, it becomes final on that date; married couples are then taxed separately (art. 58-A(3) and (4)(b)). Anyone whose real situation differs from the draft must file a normal return (art. 58-A(9)). Automatic conversion applies to a taxpayer who is not exempt from filing; after the automatic assessment, art. 58-A(3) permits a substitute within 30 days without penalty. The draft does not cover anyone who must report assets held in a listed low-tax jurisdiction under art. 57(7) (property, vehicles, bank or securities accounts, shares, fund units, bonds, loans, insurance contracts, or assets held through partnerships or trusts there) (art. 58-A(12)).

**Who need not file.** A person whose only income is taxed at the art. 71 final rates and who does not aggregate it, or whose salary and pensions total EUR 8,500 or less with no withholding (art. 58(1)). The exemption does not apply to anyone who opts for joint taxation, has income in kind, holds the reportable art. 57(7) assets, receives the excluded non-pension temporary/life annuities, or has qualifying alimony above EUR 4,104 (art. 58(3)). Art. 57(7) does not mention crypto assets.

## Penalties and interest

- **Late or missing return:** fine of EUR 150 to EUR 3,750 (RGIT art. 116(1)). Not applicable when the person was exempt from filing under CIRS art. 58 (RGIT art. 116(3)). Source: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/rgit/Pages/rgit116.aspx
- **Waiver of the fine:** no fine if the person has had no tax conviction and no waiver or reduced fine in the previous five years (RGIT art. 29(1)), or if there was no loss of revenue and the failure is put right (RGIT art. 29(2)). Art. 29(3)'s deemed revenue loss is non-delivery of the tax payment, not every late information return. Paragraph-2 waiver must be requested during the defence period and the failure remedied by its end (29(4)). No automatic waiver is assumed from a late filing alone. Source: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/rgit/Pages/rgit29.aspx
- **Compensatory interest (juros compensatórios):** due when the taxpayer's fault delays the assessment, counted daily from the filing deadline until the failure is remedied, corrected or detected. In an inspection the official report (auto de notícia) counts as correction. A late return always counts as a delay. Rate: the legal interest rate under art. 559(1) of the Civil Code (LGT art. 35(1), (3), (4), (6), (10)), set at 4% a year by Portaria 291/2003 of 8 April. Use the legal rate for assessment delay separately from the public-debt rate for overdue payment. For a taxpayer error evident in the return, the limit is 180 days. For a failure found on inspection, interest runs no later than 90 days after the inspection ends (LGT art. 35(7)). Source: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/lgt/Pages/lgt35.aspx
- **Late payment interest (juros de mora):** due when tax remains unpaid after its statutory deadline, at the applicable State rate (LGT art. 44(1) and (3)). The ordinary 2026 rate is 7.221% from 1 January 2026 (Aviso 18/2026, 2nd series). For tax payable under a final court decision, twice the ordinary rate applies from the end of the voluntary execution period until payment (art. 44(3)). A 2026-income balance falling due in 2027 needs the rate legally in force for the actual late-payment period; this Guide gives no certified 2027 rate or final interest bill. Check this point with one of our partner accountants. Source: https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/lgt/Pages/lgt44.aspx
- **Long-lease rent rates lost:** if a lease that got the reduced rate ends early through the landlord's fault, regularise in the cessation year against the rate for the **duration actually elapsed**, from the start of the contract or renewal, with compensatory interest (CIRS art. 72(20)). The same rule covers the specified mutually ended durable-habitation right.

## Cross-border points

- **Foreign income of a resident** belongs in the worldwide computation. The actual foreign-credit entitlement, source limitation, treaty and carry-forward must be established under art. 81 rather than assuming every foreign levy is creditable. Use `pt-foreign-source-treaties`. Check this point with one of our partner accountants.
- **Foreign dividends and interest** legally outside Portuguese withholding pay the 28% autonomous rate (art. 72(1)(d)), or 35% when the payer is a nonresident domiciled in a listed low-tax jurisdiction without a Portuguese permanent establishment (art. 72(18)(a)). Article 72(18)(a) still refers to article 71(12)(b), but current article 71(12) concerns expenses for refunds. Confirm that withholding is legally inapplicable. A missed deduction at source is insufficient. Article 71(17)(c) separately requires 35% final withholding on the specified capital income payable to Portuguese residents by listed nonresident entities without a Portuguese PE through intermediaries mandated by or acting for the debtor or recipient. If the collection route is uncertain, check it before calculating tax.
- **Non-residents** with Portuguese salary or pensions suffer 25% final withholding (art. 71(4)(a) and (c)); the single-payer wage allowance/declaration gateway in art. 71(5)–(7) and pension deduction in (8) must be applied before treating that as 25% of every gross payment. Rent needs the actual 28%/25% or applicable EBF reduction. The EU/EEA art. 72(15) election covers its specified autonomous income and uses worldwide income to determine the rate; it is not taxation of all worldwide income itself. Art. 71(11)–(13) provides a distinct withholding-refund route with deductible-cost and time-limit conditions. These cases are outside this full-year resident computation: Check this point with one of our partner accountants.
- **Exit:** Losing Portuguese residence counts as a disposal for crypto assets under art. 10(1)(k). The gain is the positive difference between market value on that date and acquisition cost including necessary acquisition expenses actually paid. Lei 24-D/2022 introduced arts. 10(22) and 43(10). Lei 31/2024 moved the calculation to art. 43(12). Decreto-Lei 97/2026 renumbered the disposal rule as art. 10(25) and updated the reference in art. 43(12). This does not prove that every shareholding or reorganisation is free of an exit consequence; do not use that negative shortcut. See `portugal-crypto-tax` for the distinct Portuguese crypto rule; a share/reorganisation departure outcome is non-usable here: Check this point with one of our partner accountants.
- **NHR and IFICI:** check status first; see `pt-nhr-ifici`. Such taxpayers cannot use IRS Jovem (art. 12-B(9)).
- **Deductions from the tax:** residents only (art. 78(5)).

## Worked examples

### Example 1: single employee, EUR 30,000 gross salary, no dependants

Ana is single, resident all year, aged 40, with no dependants. Her 2026 gross salary is EUR 30,000 (14 payments). The illustration uses ordinary mainland employee cover and qualifying, unreimbursed private health invoices; no special regime, additional deduction or exceptional income item is assumed. Her employee social security at 11% is EUR 3,300. She has e-fatura invoices for general expenses well above EUR 714.29, and EUR 600 of health costs. She has no other income.

1. Specific deduction: social security (EUR 3,300) is below 8.54 x IAS (EUR 4,587.09), so she deducts EUR 4,587.09.
2. Taxable income: 30,000 - 4,587.09 = EUR 25,412.91. The minimum existence rule does not apply: her gross is over EUR 16,543.60.
3. Tax by band (art. 68(2) method): EUR 25,412.91 is in band 5. Tax = 23,089 x 17.277% + (25,412.91 - 23,089) x 30.60% = EUR 4,700.20.
4. Deductions from the tax: general family expenses EUR 250 (the maximum). Health 15% x 600 = EUR 90. The overall cap for health and the other capped items is 1,000 + 1,500 x (80,000 - 25,412.91) / (80,000 - 8,342) = EUR 2,142.66, so the EUR 90 is allowed in full.
5. Tax after deductions: 4,700.20 - 250 - 90 = EUR 4,360.20. Her monthly withholding is then credited against this.

```oa-check
name: PT single employee, gross EUR 30,000, 2026 bands
inputs:
  gross: 30000
  ias: 537.13
  ss_rate: 0.11
  band4_top: 23089
  band4_avg: 0.17277
  band5_rate: 0.306
  general_expenses_cap: 250
  health_spend: 600
  health_rate: 0.15
steps:
  - ss: gross * ss_rate
  - specific_deduction: round(max(8.54 * ias, ss), 2)
  - taxable: gross - specific_deduction
  - tax: round(band4_top * band4_avg + (taxable - band4_top) * band5_rate, 2)
  - health: health_spend * health_rate
  - cap: round(1000 + 1500 * (80000 - taxable) / (80000 - 8342), 2)
  - capped_items: min(health, cap)
  - net_tax: tax - general_expenses_cap - capped_items
expected:
  specific_deduction: 4587.09
  taxable: 25412.91
  tax: 4700.20
  cap: 2142.66
  net_tax: 4360.20
```

### Example 2: employee with residential rent, preserved 25% benchmark and current 10% test

Rui is single and resident. His 2026 gross salary is EUR 18,000 (social security EUR 1,980). He lets a flat under a residential lease of 2 years for EUR 9,000 in the year and paid EUR 1,000 of IMI and condominium charges. His net Category F income is 9,000 - 1,000 = EUR 8,000, conditional on the supplied costs meeting the paid/documented/property-income tests. His age and previous regimes are not supplied: these are ordinary-rate comparisons, not a finding that IRS Jovem or another personal regime is unavailable. The two-year term alone does **not** establish a 25% final rate: test EBF art. 45-C first. The original 25% input and arithmetic are retained below as a comparison benchmark, not a finding that the 10% rule fails.

1. Salary: specific deduction EUR 4,587.09 (above his EUR 1,980 social security). Category A taxable income = 18,000 - 4,587.09 = EUR 13,412.91.
2. Option A, autonomous rate: tax on salary = 12,587 x 13.212% + (13,412.91 - 12,587) x 20.70% = EUR 1,833.96. Rent at 25% x 8,000 = EUR 2,000. Total EUR 3,833.96.
3. Option B, aggregation (art. 72(13)): taxable income = 13,412.91 + 8,000 = EUR 21,412.91, in band 4. Tax = 17,838 x 15.416% + (21,412.91 - 17,838) x 23.60% = EUR 3,593.58.
4. Against the preserved 25% benchmark, aggregation saves EUR 240.38. But if the actual exclusive-housing contract and total monthly consideration satisfy EBF art. 45-C, the applicable autonomous rent tax is 10% × 8,000 = EUR 800; total before credits **EUR 2,633.96**, which is **EUR 959.62 below** aggregation. For twelve months, the stated EUR 9,000 annual rent derives EUR 750 per month, below the initial EUR 2,300 mainland cap; the number of months, total contract consideration, applicable cap/update and actual entitlement must be confirmed from the records. No unstated contract fact is invented. A qualifying 10-year permanent-home lease can separately give the 10% art. 72(4) rate; duration alone is insufficient.
5. Check two side effects before choosing. Aggregation raises taxable income, which lowers the overall cap on deductions from the tax (step 7 above). And all of his Category F income must be aggregated, not only this flat (art. 22(5)). The minimum-existence gross screen includes the EUR 8,000 positive rental result even under autonomous taxation: EUR 26,000 exceeds EUR 16,543.60, so no abatement is assumed in either branch. Deductions from the tax are omitted only to compare tax **before credits**, not to assert an unknown household's final bill.

```oa-check
name: PT employee with EUR 8,000 net residential rent, preserved 25% benchmark and qualifying 10% branch, 2026 bands
inputs:
  gross_salary: 18000
  specific_deduction: 4587.09
  rent_gross: 9000
  rent_costs: 1000
  rent_rate: 0.25
steps:
  - cat_a: gross_salary - specific_deduction
  - cat_f: rent_gross - rent_costs
  - tax_salary_only: round(12587 * 0.13212 + (cat_a - 12587) * 0.207, 2)
  - tax_rent_autonomous: cat_f * rent_rate
  - option_a: tax_salary_only + tax_rent_autonomous
  - aggregated: cat_a + cat_f
  - option_b: round(17838 * 0.15416 + (aggregated - 17838) * 0.236, 2)
  - saving: option_a - option_b
  - qualifying_rent_tax: cat_f * 0.10
  - qualifying_option_a: tax_salary_only + qualifying_rent_tax
  - qualifying_autonomous_advantage: option_b - qualifying_option_a
expected:
  cat_a: 13412.91
  tax_salary_only: 1833.96
  option_a: 3833.96
  aggregated: 21412.91
  option_b: 3593.58
  saving: 240.38
  qualifying_rent_tax: 800
  qualifying_option_a: 2633.96
  qualifying_autonomous_advantage: 959.62
```

## Ask the client first

1. Were you resident in Portugal for all of 2026, and have you ever been registered under NHR or IFICI? (Changes the rates, the deductions and IRS Jovem.)
2. Are you married or in a civil partnership, and how many dependants do you have, with their ages? (Joint or separate, the dependant deductions and the cap.)
3. Your age, and which were your non-dependent Category A/B income years, including gaps and earlier regime benefits? (IRS Jovem year and percentage.)
4. For each let property: is the lease residential, when was it signed, how long is it, and is it registered on the Portal das Finanças? (Actual rent/months/whole consideration and EBF 10% eligibility first, then 25%/28% or qualifying long-lease alternatives; check actual municipal/time-specific caps.)
5. Did you sell shares, funds or property in 2026: dates bought and sold, prices, and for a home sale, do you intend to reinvest? (Category G: 28%, holding-period exclusions, 50% inclusion, reinvestment.)
6. Do you have any foreign income or foreign accounts? (Anexo J and `pt-foreign-source-treaties`.)

## Sources

| Source | URL | Read on |
|---|---|---|
| CIRS art. 68. Read for the 2026 bands in the wording of Decreto-Lei 212/2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs68.aspx | 2026-11-28 (reused completed proof) |
| Decreto-Lei 212/2026 of 4 November 2026 (AT copy). Read for the new rates of bands 1 to 6 and their effect from 1 January 2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Decreto-Lei-212-2026.pdf | 2026-11-28 (reused completed proof) |
| CIRS art. 68-A, solidarity surcharge | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs68a.aspx | 2026-11-28 (reused completed proof) |
| CIRS art. 69, joint taxation divisor | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs69.aspx | 2026-11-28 (reused completed proof) |
| CIRS art. 70, minimum existence | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs70.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 10, capital gains and reinvestment (wording of Decreto-Lei 97/2026) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs10.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 12-B, IRS Jovem | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs12b.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 16, residence | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs16.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 22, aggregation | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs22.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 25, Category A specific deduction | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs25.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 40-A, 50% of dividends on aggregation | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs40a.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 41, Category F deductions | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs41.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| Lei 71/2018, p. 89, CIRS art. 43(2)(a) and (b), public support and inclusion | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_71_2018.pdf | 2026-12-20 |
| Lei 24-D/2022, pp. 92 and 96–97, CIRS art. 43, property balance and crypto exit | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_24_D_2022.pdf | 2026-12-20 |
| Lei 31/2024, art. 2, CIRS art. 43, securities and renumbering | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_31_2024.pdf | 2026-12-20 |
| Decreto-Lei 97/2026, p. 8, CIRS art. 43(12), crypto exit calculation | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/decreto-lei-97-2026.pdf | 2026-12-20 |
| Lei 12/2022, p. 106, securities acquisition order and transfer records | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/Lei_12_2022.pdf | 2026-12-20 |
| AT ruling PIV 14807, paras. 3–4, annual balance and small company definitions | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/informacoes_vinculativas/rendimento/cirs/Documents/PIV_14807.pdf | 2026-12-20 |
| Tax arbitration 751/2024-T, Belgian micro-company finding | https://caad.org.pt/tributario/decisoes/view.php?l=MjAyNTA0MDExMjUzNTUwLlA3NTFfMjAyNC1UIC0gMjAyNS0wMi0yMCAtIEpVUklTUFJVREVOQ0lBLnBkZg%3D%3D | 2026-12-20 |
| Social Security, ordinary employee rate, p. 15 | https://www.seg-social.pt/ptss/pssd/documento/cmc1xlxpq00d9kl2y0p3inyft?dswid=-6701 | 2026-12-20 |
| DGERT, 2026 mainland minimum monthly wage | https://www.dgert.gov.pt/retribuicao-minima-mensal-garantida-para-2026 | 2026-12-20 |
| Social Security, 2026 IAS, p. 17 | https://www.seg-social.pt/ptss/pssd/documento/cmc1xnoen00dakl2y9vd3tedj | 2026-12-20 |
| LGT art. 35, compensatory interest | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/lgt/Pages/lgt35.aspx | 2026-11-27 |
| LGT art. 44, late payment | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/lgt/Pages/lgt44.aspx | 2026-11-27–28 |
| Portugal, European Judicial Network, civil legal rate under Civil Code art. 559(1) and Portaria 291/2003 | https://e-justice.europa.eu/topics/taking-legal-action/where-and-how/interest-rates/pt_pt | 2026-12-20 |
| Cascais tax enforcement, 2026 interest on public debts | https://www.cascais.pt/node/17095 | 2026-12-20 |
| CIRS art. 53, Category H specific deduction | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs53.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 58 and 58-A, filing exemption and IRS automatico | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs58a.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 57(7), assets in listed low-tax jurisdictions to report in the return | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs57.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 59, married couples | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs59.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 60, filing period | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs60.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 71, final withholding rates | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs71.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 72, special rates (rent, gains, capital) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs72.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 78 and 78-A to 78-F, deductions from the tax | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 78, cap formula (image on the AT page) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/PublishingImages/irs78_Lei_12_2022.PNG | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 97, payment | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs97.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |
| CIRS art. 68, final 2025 rates | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/ra/Pages/irs68ra_202512.aspx | 2026-12-20 |
| CIRS art. 68, original 2026 rates under Lei 73-A/2025, superseded by DL 212/2026 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/ra/Pages/irs68ra-202611.aspx | 2026-12-20 |
| RGIT art. 116 and 29, fines | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/rgit/Pages/rgit116.aspx | 2026-11-27–28 (reused completed proof) |
| CIRS art. 78-A to 78-F, deductions from the tax (one page per article) | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs78e.aspx | 2026-12-01 (operative clauses; reused parts retain their original dates in private claims) |

| CIRS arts. 2, 5, 8, 11 and 13, income/household definitions | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs13.aspx | 2026-12-01 |
| CIRS arts. 44, 46, 50, 51 and 55, statutory gain values/costs/indexation and loss conditions | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/Pages/irs51.aspx | 2026-12-01 |
| Decreto-Lei 97/2026, actual scoped arts. 2–3, 5, 9 (EBF45-C), 14–15 and 18 | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/decreto-lei-97-2026.pdf | 2026-12-01 |
| CIRS78-E prior wording, read only to derive Lei36/2024's phased increases against the actual prior limits | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/codigos_tributarios/cirs_rep/ra/Pages/irs78era_202408.aspx | 2026-12-01 |
| AT minimum-existence explanation: only the unchanged L denominator grouping, not its 2025 figures | https://info.portaldasfinancas.gov.pt/pt/apoio_ao_contribuinte/Cidadaos/Rendimentos/Declaracao/Deducoes_beneficios_taxas/Paginas/default.aspx | 2026-12-01 |
| Portaria104/2026/1, current model authority and electronic filing; no claim of final2027 software | https://info.portaldasfinancas.gov.pt/pt/informacao_fiscal/legislacao/diplomas_legislativos/Documents/portaria-104-2026-1.pdf | 2026-12-01 |

Not yet confirmed: case-specific outcomes not supplied as usable computations:

- No 2027 late-payment rate or indemnity-interest amount is certified here; LGT art. 43 was previously unread and is not retried. Check this point with one of our partner accountants.
- The current statutory minimum-existence formula uses the current 12.20% first-band rate, not the former 12.5%. The final AT 2026 simplified formula/software published in 2027 is not assumed to exist already.
- For a real long lease, establish the applicable temporal rules, registered contract, municipality/property type and lawful cap. DL 97/2026 arts. 14 and 18 replace references to the Portaria 176/2019 limits with the RSAA limits from 1 September 2026; this is not permission to reuse one old table for the whole year. A specific contract without the operative table/version is non-usable. Check this point with one of our partner accountants.
- The unlisted micro/small share 50% rule requires the full DL 372/2007 classification, including linked/partner enterprises; foreign-dividend 50% inclusion requires the complete Directive test and authenticated tax-authority evidence under art. 40-A(5). Neither entitlement is inferred from a company label. Check this point with one of our partner accountants.
- Regional, nonresident, exceptional pension/annuity, disputed property-basis/indexation, grant, judicial reinvestment and reorganisation/exit computations require their own operative evidence. Check this point with one of our partner accountants.
