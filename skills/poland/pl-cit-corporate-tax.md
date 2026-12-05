---
name: pl-cit-corporate-tax
description: "Polish corporate income tax (CIT, podatek dochodowy od osób prawnych) for tax year 2026: resident companies (sp. z o.o., S.A., P.S.A., limited partnerships taxed as companies) and Polish permanent establishments of foreign companies. Covers the 19% rate, the 9% rate for small taxpayers and start-ups (revenue limit PLN 8,431,000 for a 2026 calendar year), the 2026 bank rates, Estonian CIT (ryczałt od dochodów spółek, 10% or 20%), the 10% minimum tax, tax on shifted income, losses (five years, 50% a year or PLN 5m once), tax capital groups (PGK), the PLN 3m or 30% interest limit, CIT-8 filing, monthly, quarterly and simplified advances, late payment interest, outbound withholding (19%, 20%, pay-and-refund above PLN 2m), CFC and exit tax. Trigger on: CIT Poland, Polish corporate tax, CIT-8, mały podatnik, 9% CIT, estoński CIT, CIT-8E, podatek minimalny, PGK. Out of scope: individuals (pl-income-tax, pl-capital-gains), VAT (pl-vat-return), ZUS (pl-zus-contributions), e-invoicing (poland-einvoice)."
version: 0.5
review_status: needs_sources
jurisdiction: PL
tax_year: 2026
last_updated: 2026-12-01
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: corporate-tax
type: computation
---

# Polish corporate income tax (CIT): tax year 2026

> **General reference only.** This skill is general tax reference material for AI-assisted work. It has not been reviewed for any specific company's facts. Do not rely on it to file, pay or take a position without review by a qualified professional in Poland.

**Ongoing source qualification (5 December 2026).** The original 22 October independent review covered 34 figures and both examples; it remains historical evidence for that scope. No exact quotation ledger was recovered, and the later six extra-relief rows have an unresolved source review. The initial tax-portal responses were explicitly labelled rewritten summaries and were not counted as primary evidence. Separate authorised first literal reads now establish the rates/limits and Estonian rate guidance; the forms read exposed only the CIT/M label, not a complete filing procedure. Two dated NBP JSON mid-rates were also read directly. These bounded facts do not prove the full tax-base, relief, regime-entry or filing conditions. Actual quoted current554 clauses now also support the population, ordinary-rate gateways, baskets, losses, interest limitation and KKS passages identified below. Other original CIT methods and figures remain nonusable research context where unproven; do not use those components or either example to file, pay, elect a regime or claim relief. Check this point with one of our partner accountants.

**Tax year (art. 8).** The default is the calendar year; the articles/agreement or equivalent governing document may choose twelve consecutive calendar months. A first year runs from commencement to the chosen year-end, normally at most twelve months; a first-ever start in the second half of a calendar year may use that year plus the following calendar year. A general partnership newly becoming a CIT taxpayer runs to its adopted financial year-end. A changed-year transition lasts twelve to twenty-three consecutive calendar months. Notify a changed election in the preceding year's return; a new taxpayer not previously subject to CIT notifies in its first return. A required early book closure ends that tax year; opening starts the next. Current mid-year Estonian entry ends the prior tax year in the preceding month. For PGKs, apply art. 8(7) member-year boundaries. "2026" in the examples means calendar 2026, with the return in 2027.

**Operative source record.** Selected operative clauses of the unified CIT Act, Dz.U. 2026 poz. 554 (text state 2 November 2026), were read on 5 December 2026. Later amendments are applied only within the quoted scope and their actual commencement/application rules. Act 1371 has distinct current transfer-pricing and future payment-cost provisions; Act 1585 has current car/minimum-tax exceptions and other rules for tax years starting after 2026. Future provisions, including Act 1123's January 2028 entry, are not treated as current merely because shown in a consolidated margin. Remaining component holds below identify uncompleted scope, not a blanket denial of the Act.

**Sibling skills.** Individuals and sole traders: [pl-income-tax](pl-income-tax.md). Investment income of individuals: [pl-capital-gains](pl-capital-gains.md). VAT: [pl-vat-return](pl-vat-return.md). Social contributions: [pl-zus-contributions](pl-zus-contributions.md). KSeF e-invoicing: [poland-einvoice](poland-einvoice.md).

## Who this applies to

**Population and facts.** The domestic taxpayer, residence, source and establishment gateways below now have quoted operative support. Establish actual company/partner information, management, source and treaty facts before applying them; other still-unquoted methods remain held.

**Taxpayers (art. 1).** CIT is charged on legal persons and capital companies in organisation. It also applies to:
- limited partnerships (spółka komandytowa) and limited joint-stock partnerships (S.K.A.) with their seat or management in Poland (art. 1(3)(1));
- general partnerships (spółka jawna) with a seat or management in Poland where not all partners are individuals and the partnership fails the art. 1(3)(1a) partner-information gateway: information before the financial year, changes within 14 days, or initial information within 14 days of registration for a new/converted general partnership. An earlier information filing that remains current is carried forward under ust. 3a; ust. 4a separately requires updates by previously non-filing partnerships when taxpayer composition changes. The statutory taxpayer status continues until liquidation or deregistration (ust. 5). A family-foundation partner independently brings the partnership within CIT under ust. 7;
- foreign entities without legal personality that their home state taxes as companies on worldwide income (art. 1(3)(2)).

**Residence (art. 3(1) and (1a)).** A company with its seat (siedziba) or its management (zarząd) in Poland is taxed on its worldwide income. Management is in Poland where the company's current affairs are run there in an organised and continuous way, in particular under a contract, a court decision or other founding document, powers of attorney, or links with related parties.

**Non-residents and permanent establishments (art. 3(2)-(3)).** A company with neither seat nor management in Poland is taxed only on income earned in Poland. That includes business carried on through a Polish permanent establishment (zagraniczny zakład, art. 4a pkt 11), Polish real estate, the specified property-rich interests and other art. 3(3) categories. The Polish-payer branch is limited by art. 3(5) to art. 21(1)/22(1) receipts not already within art. 3(3)(1)–(4); it does not turn every Polish payment into taxable income. The PE definition covers fixed places, construction/installation and the specified contracting agent, subject to the applicable treaty; no individual treaty result is established here.

**Out of scope here.**
- Individuals and sole traders (PIT): see [pl-income-tax](pl-income-tax.md).
- Family foundations, the IP Box (5%), the holding company regime (art. 24m and following), special economic zones and investment-support decisions, insurers and investment funds. Refer these.
- The extra deductions (R&D, prototype, sales growth, venture investment, CSR, robotisation) are listed with their percentages and caps in the rates table, but each needs its own eligibility test, cost records and return annex (CIT/BR and the others); they are not computed here.
- Banks and credit unions: their rates are listed below, but their bases are not covered.

## Rates, bands and thresholds

**Rate and eligibility hold.** Current competent guidance supports the ordinary 19% rate, the conditional 9%/capital-gains distinction, the quoted 2026 limits and proration, normal bank transitions, car caps and Estonian 10%/20% rates. Complete statutory exclusions, actual tax bases, reliefs and client eligibility remain held. A correct amount or multiplication does not establish those missing conditions. Special bank recovery-plan rules require their own assessment.

| Item | Rate or amount | Tax year | Source |
|---|---|---|---|
| Standard CIT rate | 19% of the tax base | 2026 | [CIT Act art. 19(1)(1)](https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf) |
| Reduced rate, small taxpayers and start-ups | 9% of the base, on income other than capital gains (capital gains stay at 19%) | 2026 | art. 19(1)(2), (1a)-(1e); https://www.podatki.gov.pl/podatki-firmowe/cit/cit-klasyczny/stawki-i-limity |
| Revenue limit for the 9% rate, in the tax year | EUR 2,000,000 at the NBP rate on the first working day of the tax year: PLN 8,431,000 for a calendar year 2026 (EUR 1 = PLN 4.2156 on 2 January 2026). For a longer or shorter year from 2026, EUR 2m is multiplied by full months/12; the guidance treats 30 days as a full month | 2026 | art. 19(1)(2)(a)-(b); [podatki.gov.pl, CIT rates and limits](https://www.podatki.gov.pl/podatki-firmowe/cit/cit-klasyczny/stawki-i-limity); [NBP table 001/A/NBP/2026](https://api.nbp.pl/api/exchangerates/rates/a/eur/2026-01-02/?format=json) |
| Small taxpayer (mały podatnik) limit | Prior-year sales revenue including VAT not above EUR 2,000,000 at the NBP rate on the first working day of October of the prior year: PLN 8,517,000 for 2026 (EUR 1 = PLN 4.2586 on 1 October 2025) | 2026 | art. 4a pkt 10; [podatki.gov.pl, CIT rates and limits](https://www.podatki.gov.pl/podatki-firmowe/cit/cit-klasyczny/stawki-i-limity) |
| Banks (excluding cooperative banks), and a PGK on the share of its income from a member bank | Normal base 23%; 30% for a year starting in 2026, with conditional extensions to starts in 2027/2028 for pre-2026 entities; 26% then applies under the creation-date and 12-month transition rules below | 2026 | art. 19(1)(3) and art. 38aa, added by [Dz.U. 2025 poz. 1658](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250001658 (text: https://api.sejm.gov.pl/eli/acts/DU/2025/1658/text.pdf)) |
| Cooperative banks and SKOKs | Normal base 21%; 27% for a year starting in 2026, with conditional extensions to starts in 2027/2028; the 23% stage follows its creation-date and 12-month transition rules | 2026 | art. 19(1)(4) and art. 38ab (as corrected by Dz.U. 2026 poz. 779); https://www.podatki.gov.pl/podatki-firmowe/cit/cit-klasyczny/stawki-i-limity |
| Banks and SKOKs that meet the 9% rate conditions | If the full 9% eligibility conditions are satisfied: normal base 11%; transitional 17% for a year starting in 2026, with conditional 2027/2028 extensions; the 13% stage follows the creation-date and 12-month rules | 2026 | art. 19(1)(5) and art. 38ac; https://www.podatki.gov.pl/podatki-firmowe/cit/cit-klasyczny/stawki-i-limity |
| Estonian CIT (ryczałt od dochodów spółek) | 10% for a small taxpayer or a start-up; 20% otherwise | 2026 | art. 28o(1); [podatki.gov.pl, Estonian CIT rates](https://www.podatki.gov.pl/podatki-firmowe/cit/cit-estonski/stawki-i-limity-w-estonskim-cit) |
| Minimum income tax (podatek minimalny) | 10% of a special base, for companies with a loss or a profitability ratio of 2% or less | applies to 2026 (it was suspended only for 2022 and 2023, art. 38ec) | art. 24ca; https://www.podatki.gov.pl/podatki-firmowe/cit/cit-klasyczny/stawki-i-limity |
| Tax on shifted income (podatek od przerzuconych dochodów) | 19% | 2026 | art. 24aa(1); https://www.podatki.gov.pl/podatki-firmowe/cit/cit-klasyczny/stawki-i-limity |
| Interest deductibility limit | PLN 3,000,000 a year, or 30% of tax EBITDA if higher; the PLN 3m branch does not apply to direct/indirect family-foundation financing | 2026 | art. 15c(1); https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf |
| Losses | Five tax years; at most 50% of the loss in any one year, or once up to PLN 5,000,000 | 2026 | art. 7(5); https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf |
| One-off depreciation: statutory annual EUR operand for eligible small taxpayers/start-ups | EUR 50,000 | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf (art. 16k(7), (12)) |
| NBP EUR/PLN mid rate for October first-working-day conversion | 4.2586 | 2025-10-01 | https://api.nbp.pl/api/exchangerates/rates/a/eur/2025-10-01/?format=json |
| One-off depreciation: computed PLN annual cap | Computed: EUR 50,000 × 4.2586 = PLN 212,930 → PLN 213,000, rounded to nearest PLN 1,000 | 2026 | Computed from the statutory and NBP operands above; art. 16k(12) |
| Low-value assets | Initial value up to PLN 10,000 may be expensed at once | 2026 | art. 16f(3); https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf |
| Passenger car value cap for depreciation | PLN 225,000 for the defined electric/hydrogen vehicles; PLN 150,000 for combustion-engine cars with CO2 below 50 g/km proved by one of the statutory records/documents; PLN 100,000 for other cars. Act 1585 changes the proof/other-car wording from 30 November 2026. It applies that wording to income/revenue earned from 1 January 2026 (art. 4(2)(2)). Cars entered in the asset register before 1 January 2026 keep the 2025 caps | 2026 | art. 16(1)(4); [podatki.gov.pl, CIT rates and limits](https://www.podatki.gov.pl/podatki-firmowe/cit/cit-klasyczny/stawki-i-limity) |
| Tax capital group (PGK) | At least PLN 250,000 average share capital per company; parent holds at least 75% directly | 2026 | art. 1a(2); https://www.podatki.gov.pl/podatki-firmowe/cit/cit-klasyczny/stawki-i-limity |
| Late payment interest (odsetki za zwłokę) | Twice the actual-period NBP lombard rate + 2 percentage points, minimum 8%; conditional 50% reduction. The historical M.P. 269 notice printed 10.50% / 5.25% / 15.75%, not an indefinite current rate | Actual accrual period | https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf (arts. 56–56d); https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf |
| Pillar Two | 15% global and domestic minimum tax for groups with consolidated revenue of at least EUR 750,000,000; in force from 1 January 2025 | 2026 | [Dz.U. 2024 poz. 1685](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20240001685 (text: https://api.sejm.gov.pl/eli/acts/DU/2024/1685/text.pdf)) |
| R&D relief (ulga badawczo-rozwojowa) | Extra deduction from the base of qualifying R&D costs: 200 % of R&D staff costs (by share of working time) and 100 % of other listed costs for an ordinary taxpayer; capped at income other than capital gains; unused amount carried into the next 6 years | 2026 | CIT Act art. 18d(1), (2), (7), (8), https://api.sejm.gov.pl/eli/acts/DU/2025/278/text.pdf |
| Prototype relief | 30 % of trial-production and market-launch costs of a new product, at most 10 % of income other than capital gains | 2026 | CIT Act art. 18ea(1), https://api.sejm.gov.pl/eli/acts/DU/2025/278/text.pdf |
| Sales-growth relief | Costs incurred to increase sales of own products to unrelated buyers, up to income other than capital gains and at most 1 000 000 zł a year | 2026 | CIT Act art. 18eb(1), https://api.sejm.gov.pl/eli/acts/DU/2025/278/text.pdf |
| Venture investment relief | Share purchases in a qualifying company, up to income other than capital gains and at most 250 000 zł a year | 2026 | CIT Act art. 18ec(1), https://api.sejm.gov.pl/eli/acts/DU/2025/278/text.pdf |
| Sport, culture and higher-education relief (CSR) | 50 % of the qualifying costs, up to income other than capital gains | 2026 | CIT Act art. 18ee(1), https://api.sejm.gov.pl/eli/acts/DU/2025/278/text.pdf |
| Robotisation relief | 50 % of qualifying robotisation costs, up to income other than capital gains | 2026 | CIT Act art. 38eb(1), https://api.sejm.gov.pl/eli/acts/DU/2025/278/text.pdf |

For the PLN 150,000 combustion-car cap, Act 1585 accepts at least one of: central vehicle-register data, the specified certificate of conformity, EU/national individual vehicle approval, or a document issued/recognised by the Transport Technical Supervision director under the homologation law. An unsupported low-emission assertion does not establish that cap. [Act 1585 art. 2(5)(a), art. 6](https://api.sejm.gov.pl/eli/acts/DU/2026/1585/text.pdf).

**Bank transition conditions.** For the normal bank population (and corresponding cooperative/SKOK and qualifying reduced-rate populations), the first 30% (27% / 17%) stage can extend to a tax year starting in 2027 for a pre-2026 entity if no year began in 2026, or the accumulated period at that rate was under 12 consecutive calendar months. A 2028 start is covered by the stated pre-2026/no-2026-start/2027-start/under-12-month conditions. The 26% (23% / 13%) stage applies to a 2027 start for entities formed after 2026, or immediately after the first stage for pre-2026 entities, and can continue into the following year if its accumulated duration was under 12 months. A recovery plan or recovery programme excludes these normal transitional rules; this Guide does not determine that special outcome. Do not assign rates simply by counting successive calendar years.

**Who can use 9%.** All of these must hold (art. 19(1)(2), (1a)-(1e)):
1. The company is a small taxpayer (prior-year gross sales up to PLN 8,517,000 for 2026), or it is in its first year of business.
2. Its revenue in 2026 does not exceed PLN 8,431,000 (calendar year).
3. It was not created by a restructuring: transformation, merger or division (except one company changing into another company form), conversion of a sole trader or partnership, or a contribution of a business or assets worth more than EUR 10,000 (art. 19(1a)). This bar lasts for the year business starts and the following year.
4. It is not a PGK or a family foundation (art. 19(1b)), and it has not itself been divided or contributed its business elsewhere in that year or the year before (art. 19(1c)).

The 9% rate applies only to income from the "other sources" basket. Income in the capital gains basket (zyski kapitałowe, art. 7b) is taxed at 19%.

**Estonian CIT (art. 28c–28t), current 2026 rules.** The rates are 10% for a small taxpayer or a start-up and 20% otherwise. Retaining cash or profit is not a blanket exemption: taxable events also include hidden profits, unrelated expenses, changes in asset values on specified reorganisations/contributions, and undisclosed accounting operations. Test all entry conditions:
- The company is Polish-resident and operates as a sp. z o.o., S.A., P.S.A., spółka komandytowa or S.K.A. Its owners are natural persons only. Those persons must not hold the specified foundation/trust benefit rights, except as founders or beneficiaries of a family foundation; that exception does not permit a legal-person foundation to own the electing company.
- Less than 50% of prior-year revenue including VAT comes from receivables, interest/benefits from loans, the interest part of lease payments, sureties/guarantees, copyright/industrial-property rights including disposals, financial instruments, or related-party transactions that create no added economic value or negligible value. The related-party gateway for that last category uses the ordinary 25% threshold, whereas this chapter otherwise substitutes 5% (art. 28c).
- Either at least three non-owner employees work full-time-equivalent for at least 300 days of the tax year (82% of its days if not a twelve-month year), or monthly remuneration under non-employment contracts to at least three non-owner individuals totals at least three times the statutory enterprise-sector average wage and the company is their PIT or social/health-contribution payer. The wage operand is the GUS enterprise-sector average including profit payments for the third quarter of the calendar year preceding the tax year's first day; no wage amount is assumed here.
- A start-up is deemed to meet the passive-income test in its first year. The employment condition is relaxed for that year and the next two, but from its second year employment must grow by at least one full-time post annually until three are reached. A small taxpayer in its first Estonian year may instead have one qualifying full-time employee for the same day period, or one qualifying non-employment contractor with monthly pay of at least one statutory average wage and the payer duties above.
- The company itself has no shares in another company, fund units, partnership rights, or the specified foundation/trust benefit rights. It does not use IFRS under Accounting Act art. 45(1a)/(1b). Financial undertakings, consumer-credit loan institutions, entities earning the specified zone/investment-support exempt income, and entities in liquidation or bankruptcy are excluded.
- The restructuring and qualifying business/asset-contribution exclusions in art. 28k cover the creation/contribution year and the following year for at least 24 months; the asset threshold is EUR 10,000 converted at the first working day of the month before contribution and rounded to PLN 1,000. They also cover the specified splitting/contributing entities and apply correspondingly to recipients.

File ZAW-RD by the end of the first month of the first Estonian year. Under current art. 28j(5), mid-year entry requires closing the books and preparing financial statements at the previous month-end, then opening books on the first day of the new regime. Article 7aa requires reconciliation of tax/accounting timing differences and separation of pre-entry profits and losses in equity and subsequent financial statements. The reconciliation tax is 19%: it expires after at least four uninterrupted Estonian tax years; if the period is shorter, payment falls at the end of the first month after the final Estonian year. A qualifying transformation produces a separate 19% transformation-income charge, payable with the ordinary return or in parts within two years of the first Estonian year-end; art. 7aa(8)–(9) supplies the special return/payment route for a sole trader or non-corporate partnership transformed into a company.

The election runs for four consecutive tax years and renews for four unless renounced in the last year's return. Passive-income or employment failure ends eligibility at the end of that year; ownership/holding/IFRS failures, missing or unreliable books and specified unprotected acquisition/reorganisation events can end it at the previous year-end (art. 28l). Re-entry requires three tax years, and at least 36 months, following the calendar year of the loss. Pre-entry losses cannot be used from entry onward; unused eligible losses may be accelerated against the two immediately preceding years only if the regime lasts at least four tax years, otherwise the relief is reversed with interest (art. 7(7)–(8)).

Tax covers distributed profit and profit used for pre-entry losses (including dividend advances); shareholder/related-party benefits connected with profit rights; unrelated expenses; the specified asset-value uplift on reorganisation/contribution; undisclosed accounting income/costs; and undistributed net profits on exit. Hidden-profit examples include shareholder loans from the company, interest/fees on shareholder financing to it, foundation/trust benefits, above-market benefits, excess capital refunds, share redemption/withdrawal payments, profit-funded capital increases, gifts, representation and the other art. 28m(3) benefits. Qualifying remuneration is excluded only up to the lower of five times the company's prior-month average and five times the statutory enterprise-sector average. For relevant asset use, exclusive business use excludes all listed use/depreciation/impairment costs, with the taxpayer bearing the proof; mixed use excludes only 50%. Repayment of shareholder-loan principal is excluded, not its interest/fees. The same exclusive/mixed-use rule applies to unrelated-expense treatment (art. 28m(4)–(5)). Determine the base from the accounting result and event period under art. 28n, including adjustments for treaty-exempt/other foreign income and foreign tax.

The annual electronic return is due by the end of the third month of the next tax year. Distributed profit/pre-entry-loss coverage and undisclosed operations are payable by that deadline; hidden profits/unrelated expenses and reorganisation asset-value income are payable by the twentieth day of the following month. Exit net-profit tax may follow actual later distributions, with return/payment by the end of the third month of the following year, or be paid once by that deadline after the final Estonian year. Liquidation, bankruptcy, takeover, cessation or substantial business-reduction events in art. 28t(3) accelerate deferred payment to the previous day. Shareholder PIT and its credit are separate and not calculated here.

Act 1585's revised employment/hidden-profit wording and repeal of art. 28j(5) apply to tax years starting after 31 December 2026, not these current 2026 tests. Its art. 5 remedial route for certain earlier mid-year entries starts on 1 January 2027 and is not an available remedy on this Guide's read date. [Current CIT Act, arts. 7, 7aa, 28c–28t](https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf); [Act 1585, arts. 2(15)–(16), 4(2), 5–6](https://api.sejm.gov.pl/eli/acts/DU/2026/1585/text.pdf).

**Minimum income tax (art. 24ca), 2026.** Resident companies and PGKs, and correspondingly Polish permanent establishments, test other-source loss or income/revenue of no more than 2%. Use art. 7(1) income before carried-loss deductions. For that test exclude the matching revenue/cost amounts specified in art. 24ca(2): fixed-asset acquisition/improvement/use including depreciation and qualifying financial/operating leasing; regulated-price transactions with loss or profitability no higher than 2%; receivables disposed to a financial factoring institution; the increase in purchased energy costs over the prior year; listed excise, retail-sales, gaming, fuel/emission and specified public charges, including the embedded-excise revenue/cost adjustment; and 20% of the specified employee-remuneration/social-contribution costs. A raw accounts ratio is not the statutory adjusted ratio. Alfa has no supplied 2026 revenue denominator.

The ordinary base comprises 1.5% of other-source revenue, related-party debt-financing costs above 30% of the statutory tax EBITDA, and the listed advisory/accounting/market-research/legal/advertising/management/data/insurance/guarantee and similar services, rights and transferred default-risk costs to related or tax-haven entities above PLN 3,000,000 plus 5% of their statutory EBITDA. Apply the distinct debt and service formulas in art. 24ca(3): the debt formula removes debt-financing costs from tax costs, while the service formula removes interest costs; both remove depreciation and interest income. Capitalised depreciation and indirect beneficial-owner payments count. For the debt component apply the qualifying EU long-term public-infrastructure financing/income and PGK-internal rules imported from art. 15c(8)–(11). For the service component the exclusions are the VAT art. 8(2a) service recharges and the specified regulated insurance/guarantee services (ust. 9). Both components follow art. 7(3) exclusions and include amounts attributed through a transparent entity under art. 5 (ust. 4–5). For a non-twelve-month tax year replace PLN 3m by PLN 250,000 times months started. Alternatively elect the 3%-of-other-source-revenue base in the return. Deduct only the permitted art. 18 amounts (not art. 18f), zone/support-exempt revenue and revenue excluded under ust. 2, as specified by ust. 10.

Exclusions under ust. 14 cover: the start year and next two years (except the art. 19(1a) restructuring creations); financial undertakings; revenue at least 30% below the prior year; only-natural-person-owned companies with no direct/indirect holdings above 5% in companies/partnerships and no specified foundation/trust benefit rights; majority-revenue qualifying international ship/aircraft operations, extraction of listed minerals, regulated-price transactions or healthcare, and the newly covered coking-coal processing/metallurgy; small taxpayers; municipal-service companies; a qualifying prior-three-year adjusted income ratio of at least 2%; insolvency/liquidation/restructuring; a cooperative-compliance agreement; factoring financial institutions; subsidised coal-mining enterprises; and qualifying groups. The group exception requires at least 75% common ownership throughout the year, common tax years and combined other-source profitability above 2%, using income net of members' losses; report participating companies in the return. The energy/electricity/heat/pipeline-gas majority-revenue addition in Act 1585 starts for tax years beginning after 2026; the coking-coal/metallurgy addition is already effective from publication and applies to tax years beginning after 2025. Beta's supplied small-taxpayer status gives its exclusion; do not replace it with an unadjusted ratio test.

The rate is 10%. Show the base, reductions and minimum tax in the annual return and pay by the ordinary end-of-third-month deadline. Reduce the minimum amount by ordinary CIT due for that same year. Minimum tax actually paid may reduce ordinary CIT in the next three consecutive tax years. The suspension covered 2022–2023 and a straddling year begun before 2024, not 2026. [CIT Act, arts. 24ca, 27(1), 38ec](https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf); [Act 1585, arts. 2(11), 4(2)(4), 6](https://api.sejm.gov.pl/eli/acts/DU/2026/1585/text.pdf).

**Tax on shifted income (art. 24aa), current 2026 rules.** Resident companies, PGKs and corresponding Polish permanent establishments pay 19% on qualifying deductible costs to a related nonresident recipient. The ordinary gateway requires all of these: the recipient's tax on the relevant receipts is below 14.25% or exempt; at least 50% of its relevant revenue comes from the payer and related Polish companies for the listed payments; it passes at least 10% of those receipts to another entity by a deductible charge or a profit distribution; and the payer's listed related-party costs are at least 3% of its total tax-deductible costs. For the rate comparison reduce the nominal rate by applicable deductions, credits and refunds other than costs associated with the receipt; proportion partial exemptions. This is not simply a headline foreign-rate test.

The five cost groups are specified advisory/accounting/research/legal/advertising/management/data/insurance/guarantee and similar services; use of copyright/industrial-property rights; transfer of debtor-default risk to the specified nonbank/financial or derivative recipient; financing costs; and payments for transferring functions, assets or risks. Include capitalised costs recognised through depreciation and attributed transparent-entity costs. For a PGK aggregate qualifying shifted income of its member companies; this is separate from other income. The payer bears the burden of proving that at least one of the gateway conditions is absent. Apply the art. 24aa(5) look-through rules to transparent recipients and their qualifying partners, and ust. 14 to payments passed through domestic transparent or foreign intermediaries. Under ust. 15 the recipient conditions are deemed satisfied for listed tax-haven/noncooperative or no-information-exchange destinations, with the stated exclusions where the recipient is a taxed CFC or the relevant receipt is taxed in Poland.

The substantial genuine-business exception requires an EU/EEA recipient taxed there on worldwide income and actual activity: premises/staff/equipment, independent decisions/economic functions and risk, plus proportionality of receipts to that activity (ust. 10–12). A registration address alone is insufficient. Credit actually withheld tax only up to the shifted-income tax on the same payments; reverse the credit if the withholding is later reduced. Report and pay by the annual return deadline. Act 1585's removal of the 50% condition and other changes apply to tax years starting after 31 December 2026, not the current-year method. [CIT Act art. 24aa](https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf); [Act 1585 arts. 2(10), 4(2), 6](https://api.sejm.gov.pl/eli/acts/DU/2026/1585/text.pdf).

## The taxable base

**Base and deduction hold.** The full original accounting bridge, baskets, add-backs, depreciation, interest, dividends, losses and PGK method remain below. Exact current conditions are still missing. Client hospitality alone does not establish representation, a nominal limit alone does not prove deductible expenditure, and the retained virtual-currency loss statement does not decide the separate treatment of unused acquisition costs. No actual deduction or loss-use result is certified.

**Two baskets (art. 7).** Taxable income is revenue less tax-deductible costs, computed separately for capital gains (zyski kapitałowe: dividends received, share disposals, contributions in kind and similar items listed in art. 7b) and for all other sources. A loss in one basket cannot be set against income in the other (art. 7(3)(2a)). The tax base is the total income, less deductions under art. 18, rounded to whole złoty (Tax Ordinance art. 63).

**From the accounts.** Start from profit before tax in the statutory accounts (ustawa o rachunkowości), then reverse items the CIT Act treats differently. Main items not deductible (art. 16(1)) include:
- CIT itself (art. 16(1)(15));
- representation costs, in particular restaurant services, food and drink (art. 16(1)(28));
- fines and penalties from criminal, fiscal, administrative or petty-offence proceedings, and interest on them (art. 16(1)(18));
- interest accrued but not paid (art. 16(1)(11));
- depreciation of a passenger car on the part of its value above the cap: PLN 225,000, 150,000 or 100,000 (art. 16(1)(4));
- 25% of running costs of a passenger car also used privately (art. 16(1)(51));
- debt financing costs above the art. 15c limit (below).

Restaurant/client-hospitality spending is not automatically representation merely from that label; the add-back requires actual representation classification. The car-running-cost restriction includes specified nonrecoverable VAT, is subject to the employee-use reimbursement branch in art. 16(1)(30), and treats missing VAT mileage records as mixed use unless the statutory record-duty exception applies (ust. 5a, 5f–5h). A false exclusive-business treatment is corrected from the start of use. [CIT Act art. 16](https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf).

**Depreciation (art. 16a–16m).** Ordinary tangible assets must be owned/co-owned, complete and usable, expected to be used for more than a year and used in business or the qualifying letting/leasing; art. 16a(2) separately covers listed investments in another's assets and qualifying financed assets. Article 16c excludes land/perpetual usufruct, listed cooperative/residential property and rights, art/museum exhibits, nonqualifying goodwill and assets unused after business suspension/cessation. Establish initial value under art. 16g. Above PLN 10,000 use the applicable statutory method/rate; ordinary registered assets start depreciation in the month after entry. Choose the method before depreciation and retain it; total depreciation includes tax-disallowed amounts and cannot exceed initial value. Instalments may be monthly, quarterly or at year-end within the first-year limit. The rate list includes the standard 20% passenger-car class, subject to applicable method/exceptions; this does not replace the case's given accounting depreciation.

At PLN 10,000 or below, art. 16d(1) permits acquisition cost in the month put to use; alternatively art. 16f(3) permits ordinary depreciation or a one-off write-off that month or the next. The separate small-taxpayer/start-up art. 16k(7) one-off route covers group 3–8 assets excluding passenger cars, in their register-entry year, no earlier than the entry month. It is de minimis aid and requires available entitlement under applicable aid rules; no entity's entitlement is assumed here. Its EUR 50,000 annual aggregate excludes the separate low-value write-offs. Apply the art. 16k(11) restructuring/individual-business-contribution exclusions, the October first-working-day FX and nearest-PLN-1,000 rule; a transparent partnership's cap is shared across its partners. After the first year use the stated continuing method within remaining initial value. For 2026 the computed cap is EUR 50,000 × 4.2586 = PLN 212,930, rounded to PLN 213,000. Act 1585's later rate-change election rule is not applied to a 2026 tax year. [CIT Act arts. 16a, 16c–16f, 16h–16i, 16k and Annex 1](https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf).

**Interest limitation (art. 15c).** Net debt financing costs (all costs of obtaining and using outside funding, net of taxable interest income) are deductible up to the higher of PLN 3,000,000 or 30% of tax EBITDA. Tax EBITDA is total taxable revenue less interest revenue, minus tax costs excluding depreciation and debt financing costs. For a tax year that is not 12 months, the PLN 3,000,000 becomes PLN 250,000 times the months started (art. 15c(1a)). The PLN 3,000,000 branch is unavailable for financing obtained directly or indirectly from a family foundation (art. 15c(1b)). The public-infrastructure exclusion requires an EU-taxed operator, EU-located assets, financing costs recognised wholly in the EU and income earned wholly in the EU; leave the project income out of the limit calculation too (ust. 8–10). A PGK excludes interest income and financing costs on contracts solely between its member companies (ust. 11). The disallowed amount carries forward for five tax years within each year’s limits; ust. 19 excludes the specified restructuring successors and former PGK members for PGK-period disallowances (art. 15c(18)–(19)). The defined financial undertakings are outside the rule (art. 15c(14), (16)); a consumer-credit loan institution does not qualify for that label merely from lending (ust. 17). In a PGK the PLN 3,000,000 applies to the group as a whole (art. 15c(15)).

**Dividends received.** Dividends from Polish companies are exempt if the recipient is a company taxed on worldwide income in Poland or the EU/EEA, holds directly at least 10% and does so for an uninterrupted two years; the two years can be completed after the payment (art. 22(4)-(4b)). Dividends from EU/EEA companies are exempt on the same 10% and two-year conditions (art. 20(3)). Gains on selling shares fall in the capital gains basket and are taxed at 19% unless the holding company regime applies (not covered).

**Losses (art. 7(5)).** A loss from a basket can be set against income from the same basket in the next five tax years, by one of two methods:
1. up to 50% of the loss in any one year; or
2. once, up to PLN 5,000,000 in a single year of the five. Anything left is used in the remaining years, again at most 50% of the loss in any one year.

There is no carry-back. Losses are lost on a transformation, merger or division (other than one company becoming another company form), and where the company takes over a business or receives a contribution and, as a result, its main activity changes or at least 25% of its shares pass to new holders (art. 7(3)(4) and (7)). Article 7(6) excludes virtual-currency disposal losses from that loss-relief rule. Separately, art. 15(11)–(13) recognises the specified documented acquisition/disposal costs, normally in the incurred year, and carries an excess over receipts into the following year's costs. Do not treat that cost excess as permanently lost or as an ordinary art. 7(5) loss.

**Tax capital group, PGK (art. 1a, 7a).** Two or more Polish sp. z o.o., P.S.A. or S.A. companies can form a PGK. Conditions: average share capital of at least PLN 250,000 per company; the parent holds directly at least 75% of each subsidiary; no arrears in state-budget taxes; a written agreement for at least three tax years, registered by the head of the tax office. Filing deadline for the agreement: at least 45 days before the group's first tax year. The group's income, per basket, is the excess of the members' income over their losses (art. 7a(1)). A member's loss from before the group was formed can reduce group income only against that member's own income in the same basket, within the five-year window and at most 50% of the loss a year (art. 7a(3)-(5)). The parent computes and pays the tax and the advances (art. 1a(7)). If a condition is broken, the group loses taxpayer status and the members must recompute their own tax for the earlier years (art. 1a(10)-(10c)). The 9% rate is not available to a PGK.

## Deadlines and filing

**Filing scope.** The ordinary advance methods and annual return/payment deadline now have quoted operative support. The JPK commencement/phase-in and exact future return-form versions remain held. A nominal end-of-month date is not a verified working-day deadline: 31 July 2027 is a Saturday. The old forms-page summary does not certify a future 2026 form version; do not use the held JPK/form components to file.

| Step | Deadline, calendar-year company | Rule |
|---|---|---|
| Monthly advances (zaliczki) for 2026 | 20th of each following month; December advance by 20 January 2027, not due if the return is filed and the tax paid before then | art. 25(1)-(1a) |
| Quarterly advances (small taxpayers, and start-ups in their first year) | 20th of the month after each quarter; Q4 advance by 20 January 2027, with the same exception | art. 25(1b)-(1c) |
| Simplified advances (option) | Monthly, each 1/12 of the tax shown in the return filed in the previous year (the 2024 return, filed in 2025, for 2026 advances); if it showed no tax, the return from two years earlier | art. 25(6)-(7a) |
| CIT-8 return and final payment for 2026 | 31 March 2027 (end of the third month after year end) | art. 27(1) |
| Estonian CIT declaration CIT-8E | End of the third month of the following year | art. 28r(1) |
| Accounting books in JPK_CIT format | End of the seventh month after year end: 31 July 2027 for calendar 2026. The Act said the third month until Dz.U. 2026 poz. 779 changed it from 1 July 2026; for tax years that began after 31 December 2024 and ended before 1 April 2026 (calendar 2025: 31 July 2026) the same deadline was set by MF regulation Dz.U. 2026 poz. 188 | art. 9(1c) |

- **Form and channel.** CIT-8 is the return of a single company; a PGK files CIT-8AB; an Estonian CIT company files CIT-8E with attachment CIT/EZ. Minimum tax is shown on attachment CIT/M. Returns are filed only electronically (art. 27(1c)), for example through e-Urząd Skarbowy ([podatki.gov.pl, CIT forms](https://www.podatki.gov.pl/podatki-firmowe/cit/formularze-cit)).
- **Who sends JPK_CIT, and from which year.** Books are sent first for the tax year that begins after 31 December 2024 for PGKs and companies whose prior-year revenue exceeded EUR 50 million; after 31 December 2025 for companies that file JPK_VAT; after 31 December 2026 for all others (art. 66(2) of Dz.U. 2021 poz. 2105, as amended by Dz.U. 2023 poz. 1059). So a VAT-registered calendar-year company sends its 2026 books by 31 July 2027, and a company that files no JPK_VAT sends books first for 2027. Companies exempt under art. 6(1), those in art. 27a and those keeping simplified records do not send books (art. 9(1d)).
- **Simplified advances of banks.** Normal bank-population adjustments are +57.9% at 30% and +36.8% at 26%; the first/second/third 23% years use the -23.3%/-11.5% branches, with the statutory alternative-return adjustments. Cooperative-bank/SKOK adjustments are +42.1% at 27%, +21.1% at 23%, then the -22.2%/-8.7% branches at 21%, likewise depending on the actual source return. Use the full art. 38aa(2)/(3) or 38ab(2) year/source-return branch, not one uplift for every bank. Article 38ac(2) instead imports the reduced-rate advance gateway in art. 25(1f)/(1g). [CIT Act](https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf).
- **The 9% rate in advances.** Advances are normally computed at 19% even by a company that expects 9% (art. 25(1f)). Small taxpayers and start-ups in their first year may compute them at 9% for the months or quarters in which their cumulative revenue from the start of the year has not passed PLN 8,431,000; from the next period they use 19% (art. 25(1g)). The art. 19(1a)/(1c) creation/contribution exclusions still apply; passing a current-year revenue limit is not the only test. For bank populations use the corresponding art. 19(1)(3)/(4)/(5) rate and applicable transition, rather than the ordinary company percentages.
- **Choice of method.** The company states in the CIT-8 that it paid quarterly or simplified advances (art. 25(1e), (7a)). Simplified advances apply for the whole year (art. 25(7)) and are not available to a company that first started business in the tax year or the year before (art. 25(8)). The simplified method is unavailable if neither eligible source return shows tax. For a non-twelve-month source year use tax proportionate to its months rather than an automatic one-twelfth. A qualifying tax agreement may use forecast annual liability proportionate to months (ust. 6b). A source-return correction before the advance year changes the base; one during that year changes advances from the following month; a later correction does not change those advances (ust. 9).
- **Quarterly population and computation.** Each advance is cumulative tax from year-start less earlier advances due. Quarters are calendar quarters. A start-up cannot use the quarterly route if created by the transformations/mergers/splits, non-corporate-partnership conversion or qualifying individual business/assets contribution in art. 16k(11), imported by art. 25(1d). The last-period early-return exception requires both filing and full payment before its due date. The special at-least-50%-agricultural-revenue population may start paying from 20 October (art. 25(2a)). [CIT Act arts. 25, 16k(11)](https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf).
- **Minimum tax.** It is paid by the CIT-8 deadline (art. 24ca(12)).

## Penalties and interest

**Interest period and sanctions.** Apply the quoted statutory framework to the actual accrual period, split at each rate change. The historical notice is not proof of the rate on every later day. The exact NBP current-rate source remains stopped and was not retried. Fiscal sanctions require the specified conduct; no actual offence finding follows from a payment delay alone.

**Late payment interest (Tax Ordinance art. 56 and 56a).** Arrears of tax and of advances carry interest at 200% of the NBP lombard rate plus 2 percentage points, with a floor of 8%. The historical [MF notice, M.P. 2026 poz. 269](https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf) prints 10.50%, with a 5.25% reduced rate and 15.75% enhanced rate; it does not establish an exact 5 March start or continued applicability in December. The rate is half (5.25%) if the company files a legally effective correction within six months of the filing deadline and pays within seven days. The alternative overpayment/refund credit, offset or asset-transfer route needs its request within seven days. The reduction is unavailable for corrections after the specified control notification/authorisation, after an unannounced control has ended, or resulting from checking activities (art. 56a §§ 1–3). Article 56b's conditional 150% enhanced rate applies to VAT and excise arrears, not CIT; the notice listing 15.75% does not extend its tax population. The general art. 63 rule rounds tax bases, tax and late interest to whole złoty: below 50 groszy is discarded, 50 groszy or more rounds up, subject to statutory exceptions. The original cases have integral results and do not test a half-unit boundary. Under art. 56c rate changes apply from the day the lombard rate changes; an old notice is not evidence that no later change occurred.

**Fiscal Penal Code.** Articles 54 and 56 require the specified conduct exposing tax to understatement: ordinary offences can carry up to 720 daily rates, imprisonment or both; the small-value branch has a fine and the statutory-threshold branch a petty-offence fine. Article 56 §4 separately covers the listed filing/form/channel failures. Persistent late payment under art. 57 is a petty fiscal offence, not automatically a daily-rate fine; the court may waive punishment where the full tax is paid before proceedings begin ([KKS, Dz.U. 2025 poz. 633](https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20250000633)). Refer these cases to a Polish tax adviser.

## Cross-border points

**Cross-border hold.** The original withholding, exemption, pay-and-refund, CFC and exit topics remain below, but their complete operative populations, beneficial-ownership/due-care conditions, procedures, dates and exceptions are unquoted. Do not apply a treaty, exemption, rate, refund or exit election from these retained summaries. Check this point with one of our partner accountants.

**Withholding on payments to non-residents (art. 21, 22, 26).** The Polish payer withholds on the day of payment and pays the tax to the tax office by the 7th of the following month (art. 26(1), (3)). A treaty rate can be used only with the recipient's certificate of residence, and the payer must take due care to check the conditions (art. 26(1)).

| Payment to a non-resident | Domestic rate | Source |
|---|---|---|
| Dividends and other profit shares | 19% | art. 22(1) |
| Interest, royalties (copyright, patents, trademarks, know-how, use of equipment) | 20% | art. 21(1)(1) |
| Advisory, accounting, market research, legal, advertising, management, data processing, recruitment, guarantees and similar services | 20% (unless a treaty gives Poland no taxing right) | art. 21(1)(2a), (2) |
| Dividends to an EU/EEA parent | Exempt if the parent is taxed on worldwide income in the EU/EEA, holds directly at least 10% for two uninterrupted years and is not itself exempt; 25% holding for Swiss parents | art. 22(4)-(4c) |
| Interest and royalties to an associated EU/EEA company | Exempt if there is a direct 25% holding either way (or a common 25% parent) held for two uninterrupted years, and the recipient is the beneficial owner | art. 21(3)-(5) |

**Pay-and-refund above PLN 2,000,000 (art. 26(2e)).** Where dividends, interest or royalties paid to the same related party exceed PLN 2,000,000 in the payer's tax year, the payer must withhold at the domestic rate (19% or 20%) on the excess, ignoring treaty rates and exemptions. The recipient then claims a refund (art. 28b). This does not apply to payments to Polish resident companies (art. 26(2eb)). It also does not apply if:
- the payer's head of entity files a statement that it holds the required documents and, after checking, knows of nothing that rules out the relief; the statement is filed by the end of the second month after the month the threshold was passed (art. 26(7a)-(7c)); or
- the payer holds an opinion on applying the preference issued by the tax authority (art. 26b).

**CFC rules (art. 24a), in one paragraph.** A Polish company pays 19% on its share of a controlled foreign company's income. A foreign entity is a CFC if it is in a listed tax haven or a state with no information-exchange agreement. It is also a CFC if all three of these hold: the Polish company, alone or with related parties, holds over 50% of capital, votes or profit rights, or controls it in fact; at least 33% of its revenue is passive (dividends, share disposals, debts, interest, royalties, financial income, rents, certain services and low-value-added related-party deals); and the tax it actually pays is at least 25% lower than Polish CIT at 19% would be. Rules for passive holding entities are in art. 24a(3)(4). The rules do not apply to a CFC taxed in the EU/EEA that carries on a substantial genuine business there (art. 24a(16)).

**Exit tax (art. 24f).** 19% on unrealised gains when a company moves assets abroad and Poland loses the right to tax their disposal, or moves its seat or management abroad, including by cross-border conversion.

**Transfer pricing.** Related-party transactions must be at arm's length (art. 11c). Documentation duties are in art. 11k to 11t. See [pl-transfer-pricing](pl-transfer-pricing.md).

## Worked examples

**Outcome hold.** All original years, financial facts and oa-check blocks are preserved. These are conditional worksheets: the actual cost classification, car transition, reduced-rate eligibility, loss availability and minimum-tax conditions remain unverified. Correct arithmetic does not establish either final payable amount or filing date. Check this point with one of our partner accountants.

These invented worksheets retain every original financial input. The full PLN 20,000 add-back in Example 1 is conditional on the expenditure actually being representation; client hospitality alone does not prove that classification. Its reported PLN 45,000 accounting depreciation is a given input, not a statutory annual depreciation calculation.

### Example 1: a trading sp. z o.o. at 19%

Facts (invented): Alfa sp. z o.o. trades electronics. Its tax year is calendar 2026. Its 2025 sales were PLN 20 million, so it is not a small taxpayer and pays 19%. It has no losses brought forward, no capital-gains income and no interest above PLN 3,000,000. Profit before tax in the 2026 accounts is PLN 1,000,000. That figure already includes:
- PLN 20,000 of restaurant and hospitality spend for clients;
- a PLN 5,000 administrative fine;
- PLN 45,000 of depreciation on a petrol company car worth PLN 250,000 (CO2 above 50 g/km), first entered in the asset register in January 2026.

Monthly advances paid for 2026 total PLN 185,000.

Walk-through:
1. Add back representation: 20,000 (art. 16(1)(28)).
2. Add back the fine: 5,000 (art. 16(1)(18)).
3. Car cap for a car entered in 2026 with CO2 of 50 g/km or more is PLN 100,000. The non-deductible share of depreciation is (250,000 - 100,000) / 250,000 = 60%. Add back 45,000 x 60% = 27,000 (art. 16(1)(4)).
4. Tax base: 1,000,000 + 20,000 + 5,000 + 27,000 = 1,052,000.
5. CIT at 19%: 199,880.
6. Less advances of 185,000: balance of 14,880, payable with the CIT-8 by 31 March 2027.
7. Minimum tax remains undetermined. The case does not give 2026 revenue or the full statutory ratio/exclusion inputs; PLN 20 million is the 2025 sales figure. Do not infer a 2026 ratio above 2% or a minimum-tax exemption from the accounting profit alone.

```oa-check
name: Alfa sp. z o.o., 2026, CIT at 19% with add-backs
inputs:
  profit_before_tax: 1000000
  representation: 20000
  fine: 5000
  car_value: 250000
  car_cap: 100000
  car_depreciation: 45000
  advances_paid: 185000
steps:
  - car_nondeductible_share: (car_value - car_cap) / car_value
  - car_addback: car_depreciation * car_nondeductible_share
  - tax_base: profit_before_tax + representation + fine + car_addback
  - cit: round(tax_base * 0.19)
  - balance_due: cit - advances_paid
expected:
  car_addback: 27000
  tax_base: 1052000
  cit: 199880
  balance_due: 14880
```

### Example 2: a small taxpayer at 9% with losses brought forward

Facts (invented): Beta sp. z o.o. was set up in cash in 2021, not by any restructuring. Its 2025 sales including VAT were PLN 6,150,000, below the PLN 8,517,000 limit, so it is a small taxpayer in 2026. Its 2026 revenue is PLN 5,000,000, below the PLN 8,431,000 limit, so it can use 9%. All its income is in the "other sources" basket. Income for 2026 before loss relief is PLN 900,000. It has an unused loss of PLN 1,200,000 from 2024 in the same basket.

Walk-through:
1. Minimum tax: Beta is a small taxpayer, so it is outside the minimum tax anyway (art. 24ca(14)(7)). The ratio would also pass: income of 900,000 over revenue of 5,000,000 is 18%, well above 2%, measured before loss relief.
2. Method 1 (art. 7(5)(1)): the most Beta can deduct is 50% of the loss, 600,000. Base: 900,000 - 600,000 = 300,000. CIT at 9%: 27,000. Loss left: 600,000.
3. Method 2 (art. 7(5)(2)): a one-off deduction up to PLN 5,000,000, limited here by income. Beta deducts 900,000. Base: 0. CIT: 0. Loss left: 300,000, usable in 2027 to 2029 at no more than 600,000 (50% of the loss) in any one year.
4. Method 2 saves 27,000 in 2026. Beta can use the one-off option only once for this loss, so it should check that 2026 is the best year for it.

```oa-check
name: Beta sp. z o.o., 2026, 9% rate, loss relief by both methods
inputs:
  income_before_losses: 900000
  revenue: 5000000
  loss_bf: 1200000
  one_off_cap: 5000000
steps:
  - profitability: income_before_losses / revenue
  - used_m1: min(loss_bf * 0.5, income_before_losses)
  - base_m1: income_before_losses - used_m1
  - cit_m1: round(base_m1 * 0.09)
  - left_m1: loss_bf - used_m1
  - used_m2: min(loss_bf, one_off_cap, income_before_losses)
  - base_m2: income_before_losses - used_m2
  - cit_m2: round(base_m2 * 0.09)
  - left_m2: loss_bf - used_m2
  - saving: cit_m1 - cit_m2
expected:
  profitability: 0.18
  used_m1: 600000
  cit_m1: 27000
  left_m1: 600000
  used_m2: 900000
  cit_m2: 0
  left_m2: 300000
  saving: 27000
```

## Ask the client first

1. **Status for the 9% rate.** Prior-year gross sales (with VAT), current-year revenue, the tax year dates, and how the company was formed (any conversion, merger, division or contribution of a business in this year or the last).
2. **Regime.** Classic CIT, Estonian CIT (when ZAW-RD was filed, who the shareholders are, headcount, passive income share) or a PGK.
3. **Losses.** The loss schedule by year and basket, how much has been used, whether the one-off PLN 5m option has been used for each loss, and any change of ownership or activity.
4. **Financing and related parties.** Net debt financing costs and tax EBITDA; related-party costs for services, royalties and financing, for the minimum tax and shifted-income tests.
5. **Payments abroad.** Dividends, interest, royalties and services paid to non-residents in 2026, the totals per related party against PLN 2,000,000, and the residence certificates and beneficial-ownership documents held.
6. **Advances.** The method used in 2026 (monthly, quarterly, simplified) and the amounts paid.

## Sources

The table preserves original research dates and asserted scopes, not new source reads. The 14 November extra-relief review remained unresolved; no alternate consolidation was used to recover the failed source. The three current tax-portal responses were labelled rewritten summaries, so their wording is not treated as exact primary evidence. Authorised first literal reads on 1 December subsequently covered the rates/limits and Estonian rate paragraphs; the forms output exposed only the CIT/M label. The dated NBP JSON data below were read literally too. No unread statutory condition is supplied by these narrow guidance scopes. Completed sibling Tax Ordinance arts. 56, 56a, 56c–56d and 63 and the March interest notice were then reused once with their actual 1 December read date; current-rate timing and art. 56b population remain held.

| Source | URL | Read on |
|---|---|---|
| Current literal competent guidance: ordinary rates, 2026 limits/proration, normal bank transitions and car caps; full statutory conditions remain held | https://www.podatki.gov.pl/podatki-firmowe/cit/cit-klasyczny/stawki-i-limity | 2026-12-01 |
| Current literal Estonian 10%/20% rate and small-taxpayer guidance only; entry/exit conditions remain held | https://www.podatki.gov.pl/podatki-firmowe/cit/cit-estonski/stawki-i-limity-w-estonskim-cit | 2026-12-01 |
| NBP literal JSON, EUR mid-rate only: 4.2156 on 2 January 2026 | https://api.nbp.pl/api/exchangerates/rates/a/eur/2026-01-02/?format=json | 2026-12-01 |
| NBP literal JSON, EUR mid-rate only: 4.2586 on 1 October 2025 | https://api.nbp.pl/api/exchangerates/rates/a/eur/2025-10-01/?format=json | 2026-12-01 |
| CIT Act, consolidated text Dz.U. 2026 poz. 554 (ISAP record) | https://isap.sejm.gov.pl/isap.nsf/DocDetails.xsp?id=WDU20260000554 (text: https://api.sejm.gov.pl/eli/acts/DU/2026/554/text.pdf) | 2026-10-22 |
| CIT Act, Sejm unified text including Dz.U. 2026 poz. 554, 779, 846, 912, 1123 (arts. 1, 1a, 3, 4a, 7, 7a, 8, 9, 15c, 16, 16f, 16k, 19, 20, 21, 22, 24a, 24aa, 24ca, 24f, 25, 26, 27, 28c-28t, 38aa-38ad, 38ec) | https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf | 2026-11-14 |
| Read for the points the body cites to it: Amending act Dz.U. 2025 poz. 1658 (bank rates, 9% revenue test, from 1 January 2026) | https://api.sejm.gov.pl/eli/acts/DU/2025/1658/text.pdf | 2026-11-14 |
| Amending act Dz.U. 2026 poz. 779 (JPK_CIT deadline, from 1 July 2026; corrects art. 38ab(1)(2)(b)) | https://api.sejm.gov.pl/eli/acts/DU/2026/779/text.pdf | 2026-11-14 |
| Read for the points the body cites to it: MF regulation Dz.U. 2026 poz. 188 (seventh-month JPK_CIT deadline for tax years ending before 1 April 2026) | https://api.sejm.gov.pl/eli/acts/DU/2026/188/text.pdf | 2026-11-14 |
| Act Dz.U. 2021 poz. 2105, art. 66 (JPK_CIT phase-in), as amended by Dz.U. 2023 poz. 1059 | https://api.sejm.gov.pl/eli/acts/DU/2023/1059/text.pdf | 2026-11-14 |
| Read for the points the body cites to it: Amending act Dz.U. 2026 poz. 1371 (transfer pricing information, cash payments) | https://api.sejm.gov.pl/eli/acts/DU/2026/1371/text.pdf | 2026-11-14 |
| Read for R&D relief, Prototype, Sales-growth, Venture investment, CSR and Robotisation reliefs: CIT Act consolidated text Dz.U. 2025 poz. 278, arts. 18d, 18ea, 18eb, 18ec, 18ee, 38eb | https://api.sejm.gov.pl/eli/acts/DU/2025/278/text.pdf | 2026-11-14 |
| Read for the points the body cites to it: Act on top-up taxation (Pillar Two), Dz.U. 2024 poz. 1685 | https://api.sejm.gov.pl/eli/acts/DU/2024/1685/text.pdf | 2026-11-14 |
| Tax Ordinance, Sejm unified text of Dz.U. 2026 poz. 622 (arts. 56, 56a, 56b, 63) | https://api.sejm.gov.pl/eli/acts/DU/2026/622/text/U/D20260622Lj.pdf | 2026-11-14 |
| Fiscal Penal Code, Sejm unified text of Dz.U. 2025 poz. 633 (arts. 54, 56, 57) | https://api.sejm.gov.pl/eli/acts/DU/2025/633/text/U/D20250633Lj.pdf | 2026-11-14 |
| Read for the points the body cites to it: MF notice on late payment interest rates, M.P. 2026 poz. 269 | https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf | 2026-11-14 |
| Read for Revenue limit for the 9% rate, in the tax year, Small taxpayer (mały podatnik) limit, One-off depreciation, small taxpayers and start-ups, Passenger car value cap for depreciation: podatki.gov.pl, classic CIT rates and limits (2026 limits: PLN 8,517,000, 8,431,000, 213,000; car caps; bank rates) | https://www.podatki.gov.pl/podatki-firmowe/cit/cit-klasyczny/stawki-i-limity | 2026-11-14 |
| Read for Estonian CIT (ryczałt od dochodów spółek): podatki.gov.pl, Estonian CIT rates and limits | https://www.podatki.gov.pl/podatki-firmowe/cit/cit-estonski/stawki-i-limity-w-estonskim-cit | 2026-11-14 |
| Read for the points the body cites to it: podatki.gov.pl, Estonian CIT basic information (conditions, ZAW-RD, CIT-8E) | https://www.podatki.gov.pl/podatki-firmowe/cit/cit-estonski/informacje-podstawowe-cit-estonski | 2026-11-14 |
| Read for the points the body cites to it: podatki.gov.pl, CIT forms (CIT-8 (34), CIT-8AB (9), CIT-8E (4), CIT/M) | https://www.podatki.gov.pl/podatki-firmowe/cit/formularze-cit | 2026-11-14 |
| NBP, EUR mid rate 2 January 2026 (4.2156) and 1 October 2025 (4.2586) | https://api.nbp.pl/api/exchangerates/rates/a/eur/2026-01-02/?format=json and https://api.nbp.pl/api/exchangerates/rates/a/eur/2025-10-01/?format=json | 2026-10-22 |
| NBP base interest rates (lombard 4.25% from 5 March 2026) | https://static.nbp.pl/dane/stopy/stopy_procentowe.xml | 2026-10-22 |

The ISAP pages (isap.sejm.gov.pl) served a browser check to scripted requests on 2026-10-22, so the law texts were read from the Sejm's own ELI service (api.sejm.gov.pl), which serves the same documents.

Not yet confirmed: Ministry of Finance explanations on whether the minimum tax ratio is measured before loss relief (none found; the skill follows the wording of art. 24ca(1) and art. 7(1)); how much of the Estonian CIT ryczałt a shareholder can credit against personal income tax on a dividend (PIT Act); treaty withholding rates; whether exit tax can be paid in instalments. The late payment interest rate of 10.50% was still current on 2026-10-22 (NBP lombard rate unchanged since 5 March 2026); it moves with any later NBP change.

All remaining ordinary source gaps are nonusable and remain Open in the private ledger. Check this point with one of our partner accountants. No whole-Guide source PASS or fresh name/approval gate is claimed.

Selected operative reading on 5 December 2026: [current CIT text](https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf), Articles 1, 3, 4a(10)–(11), 7–8, 15(11)–(13), 15c and 19(1)–(1f), plus Article 18 introduction only. Earlier admitted KKS 54/56/57 and Tax Ordinance rounding quotations were reused; no new read of those sources is claimed. This does not close the remaining methods or the separate stopped JPK phase-in source, and the Guide is not ready for publication.
