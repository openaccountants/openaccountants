---
name: cz-corporate-income-tax
description: "Use this skill for Czech corporate income tax (daň z příjmů právnických osob, DPPO) in tax year 2026. It covers who is a taxpayer and who is resident (Income Taxes Act § 17), the 21% rate and the 5%, 0% and 15% special rates (§ 21), the tax base and the main non-deductible costs (§§ 23 to 25), tax depreciation (§§ 26 to 33), losses (back 2 years, forward 5, § 34), the participation exemption (§ 19), the limit on exceeding borrowing costs (30% of tax EBITDA or CZK 80 million, § 23e), advances (§ 38a), return and payment deadlines for 2026, penalties and late payment interest. Trigger on: Czech corporate tax, DPPO, s.r.o. tax, daňové přiznání právnických osob, zálohy na daň, daňové odpisy, daňová ztráta, úroky 23e. Out of scope: transfer pricing and thin capitalisation (cz-transfer-pricing), withholding on payments abroad and exit tax (cz-cross-border), VAT (cz-vat-return), top-up tax for large groups."
version: 0.5
jurisdiction: CZ
tax_year: 2026
last_updated: 2026-12-05
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: corporate-tax
type: computation
---

# Czech Republic: corporate income tax (2026) v0.5

> **Working draft.** Built by Michael Cutajar and the OpenAccountants team. The ordinary method below is bound to the scoped primary-law readings listed in Sources. The e-Sbírka texts are the publisher’s informative consolidations; their displayed version is not an all-amendment certificate. This Guide prepares conditional working papers, not an actual assessment, exemption decision or authority to file or pay.

This is the corporate income tax (IT-CORP) skill for the Czech pack. It links rather than repeats:

- Transfer pricing, related persons, the related-party annex and thin capitalisation (§ 25(1)(w)): [cz-transfer-pricing](cz-transfer-pricing.md).
- Withholding on payments to non-residents, the tax security, exit tax (§ 23g) and treaties: [cz-cross-border](cz-cross-border.md).
- Payroll withholding by the company as employer: [cz-payroll](cz-payroll.md).
- Setting up a company: [cz-company-formation](cz-company-formation.md). Overview: [cz-tax-overview](cz-tax-overview.md).

Law: Act No. 586/1992 Coll., Income Taxes Act ("ITA"), displayed version from 1 August 2026, and Act No. 280/2009 Coll., Tax Code ("TC"), displayed version from 1 January 2026. The actual temporary gift extension and audit/legacy-intangible transitions below qualify those consolidations. Currency: Czech koruna (CZK). Authority: the Financial Administration (Finanční správa).

## Who this applies to

- **Taxpayers.** Legal persons (s.r.o., a.s., cooperatives, foundations and others), units of the state, unit trusts and sub-funds, pension company funds, trust funds, and foreign entities treated as taxpayers under their own law (ITA § 17(1)).
- **Residents.** A taxpayer with its seat or its place of management in the Czech Republic is resident and is taxed on worldwide income (ITA § 17(3)).
- **Non-residents.** A taxpayer outside § 17(3), or treated as non-resident under an applicable treaty, is taxed only on Czech-source income (§ 17(4)). Absence of a Czech seat alone is insufficient if its place of management is Czech. A Czech permanent establishment is a separate source/attribution question; apply the return exceptions below. This Guide does not determine any particular treaty residence or treaty entitlement.
- **Tax period.** The calendar year; a financial year (hospodářský rok); the period from the effective date of a merger or division until the end of the calendar or financial year in which it was entered in the register; or an accounting period longer than 12 consecutive months (§ 21a).
- **Partnerships.** A corporate partner in a v.o.s. includes its share of the partnership's base. A k.s. is taxed on the part not attributable to general partners, and a corporate general partner includes its share (ITA § 20(4) to (6)).
- **Out of scope.** Windfall profits tax applies to periods falling at least partly in calendar years 2023–2025 (§ 20ba(1), (3)): calendar year 2026 is outside, while a financial year beginning in 2025 and ending in 2026 overlaps and is not computed here. Top-up tax is also not computed. Its large-group screen is consolidated revenue, including excluded entities, of at least EUR 750 million in at least 2 of the 4 immediately preceding reporting periods, proportionately adjusting the threshold for a period other than 12 months (Act 416/2023 § 8(1)); ownership/consolidation and foreign-PE group definitions must also be tested. A company label alone establishes neither inclusion nor exclusion.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Standard corporate income tax rate | 21% | 2026 | [ITA § 21(1)](https://e-sbirka.gov.cz/sb/1992/586/2026-08-01) |
| Statutory basic investment fund, not any fund by name | 5%; actual § 17b conditions and part-period rule below | 2026 | ITA §§ 17b, 21(2), (6); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Pension-company fund or qualifying pension institution | 0%; excludes the pension company or analogous fund-management company | 2026 | ITA §§ 15a(2), 21(3); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Separate foreign-profit base under § 20b | 15%; exclude exempt income, use statutory gross/settlement basis below | 2026 | ITA §§ 20b, 21(4); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Rounding | Base (after deductions) rounded down to whole CZK thousands; tax rounded up to whole CZK | 2026 | ITA § 20(11), § 21(1); [TC § 146(1)](https://e-sbirka.gov.cz/sb/2009/280/2026-01-01) |
| Tangible asset threshold for tax depreciation (movable items) | input price over CZK 80,000 and useful life over 1 year | 2026 | ITA § 26(2)(a); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Depreciation groups and minimum periods | Group 1: 3 years; 2: 5; 3: 10; 4: 20; 5: 30; 6: 50 | 2026 | ITA § 30(1); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Ordinary initial full-ownership M1 depreciation cap | Claim at most the charge multiplied by min(1, CZK 2,000,000 / tax input price), before business-use restriction; statutory exceptions and changed bases below | 2026 | ITA §§ 28(6), 30e, 30g(5), (6); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Qualifying zero-emission vehicle acquired 2024–2028 by its first tax depreciator | 24 months without interruption: 60% in first 12 months, 40% in next 12; commencement/definition below | 2026 | ITA §§ 21b(7), 30a, 31(6); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Tax loss carry-forward | 5 periods after the loss period | 2026 | ITA § 34(1); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Tax loss carry-back | 2 periods before the loss period, CZK 30,000,000 in total | 2026 | ITA § 34(1); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Substantial ownership/control change and loss use | More than 25% aggregate capital/vote change or decisive influence; actual 80% same-activity test in change and claim periods, with exceptions below | 2026 | ITA § 38na; https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Participation holding screen, insufficient by itself for exemption | At least 10% capital for 12 uninterrupted months; form, residence, beneficial ownership and tax-status conditions below remain essential | 2026 | ITA § 19(1), (3), (4), (6), (9), (11); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Non-EU participation screen; no particular exemption execution supplied | Performed comprehensive treaty, comparable form, relationship and at least 12% tax in booking year and preceding year; all further conditions below | 2026 | ITA § 19(9); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Exceeding-borrowing-cost limit, only outside § 23f exceptions | Higher of 30% tax EBITDA or CZK 80,000,000; deductible net borrowing costs only | 2026 | ITA §§ 23e, 23f; https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Thin capitalisation (related-party debt) | interest on debt above 4 times equity (6 times for banks and insurers) not deductible; see cz-transfer-pricing | 2026 | ITA § 25(1)(w); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Qualifying gifts, base after § 34 deductions | At least CZK 2,000; temporary aggregate cap 30% for periods ending 1 March 2022–28 February 2027, including calendar 2026 | 2026 | [ITA § 20(8), (12)](https://e-sbirka.gov.cz/sb/1992/586/2026-08-01); [Act 128/2022 § 1(2), historical text](https://e-sbirka.gov.cz/sb/2022/128/2024-01-01); [Act 24/2025 Art. X(2)](https://e-sbirka.gov.cz/eli/cz/sb/2025/24) |
| Advances: none due | last known tax up to CZK 30,000 | 2026 | ITA § 38a(2)(a); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Advances: two a year | last known tax over CZK 30,000 up to CZK 150,000: 40% each, by the 15th day of the 6th and 12th month of the period | 2026 | ITA § 38a(3); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Advances: four a year | last known tax over CZK 150,000: 1/4 each, by the 15th day of the 3rd, 6th, 9th and 12th month | 2026 | ITA § 38a(4); https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Advance rounding | up to whole CZK hundreds | 2026 | TC § 146(2); https://e-sbirka.gov.cz/sb/2009/280/2026-01-01 |
| Nonresident dividends, interest, royalties and service income | Statutory 15%/35% only for the actual § 22/§ 36 population; PE, exemption, financial-lease and source qualifications below | 2026 | ITA §§ 22, 36(1), (5), 38d; https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 |
| Penalty on extra tax assessed (penále) | 20% extra tax; 1% reduced loss, with offset and valid supplementary-return exception below | 2026 | TC § 251; https://e-sbirka.gov.cz/sb/2009/280/2026-01-01 |
| Late return penalty | 0.05% tax per further day after more than 5 working days late; 0.01% loss; statutory caps/exceptions below | 2026 | TC § 250; https://e-sbirka.gov.cz/sb/2009/280/2026-01-01 |
| CNB repo on the relevant half-year reference dates | 3.50% on 1 January 2026; 3.75% on 1 July 2026 | 2026 | [CNB repo history](https://www.cnb.cz/cs/faq/vyvoj_repo_historie.txt) |
| Statutory late-interest increment | 8 percentage points above reference repo, for each accrual day’s half-year | 2026 | [TC §§ 251a(5), 252(4)](https://e-sbirka.gov.cz/sb/2009/280/2026-01-01); [Regulation 351/2013 § 2(1)](https://e-sbirka.gov.cz/sb/2013/351) |
| Computed late-payment annual rates | 3.50% + 8 points = 11.50% for January–June; 3.75% + 8 points = 11.75% for July–December; actual charge still requires the conditions below | 2026 | [TC §§ 251a, 252](https://e-sbirka.gov.cz/sb/2009/280/2026-01-01); [Regulation 351/2013](https://e-sbirka.gov.cz/sb/2013/351); [CNB](https://www.cnb.cz/cs/faq/vyvoj_repo_historie.txt) |

The CNB history prints repo 3.50% from 9 May 2025, 3.75% from 19 June 2026 and 4.00% from 6 November 2026. The November change does not change the July–December tax-interest reference: TC § 251a(5) selects the first day of the half-year in which each interest day falls. The two annual rates above are computations, not separately printed CNB rates or actual assessments.

For corporate tax itself, use the rate effective on the first day of the tax/return period (§ 21(7)). Special rates require their actual statutory population. A basic investment fund qualifies under one of § 17b’s alternatives: regulated-market fund/subfund meeting the corporate-holder restriction (aggregate related holders, below 10%, subject to the named public/international-holder and temporary-excess exceptions) and no licensed trade; a statutory unit fund; a fund/subfund whose statute places more than 90% of assets in the listed securities, fund units, capital-company interests, money-market instruments, derivatives, corresponding recorded rights, account claims or loans; or an EU/EEA foreign comparable fund meeting authorisation/supervision/statute/non-transparency proof. If basic-fund status exists for only part of a period, § 21(6) applies 5% only to the § 20a-allocated part; this Guide supplies no unsupported part-period allocation result. A pension institution under § 15a(2) must be an authorised funded provider of occupational pension benefits outside the compulsory system, operating and supervised in the EU/EEA; the fund manager itself is excluded from the 0% rate. No client fund or pension qualification is established here.

## The taxable base

**Starting point.** For an accounting taxpayer start with its accounting profit or loss **always without IFRS influence** (§ 23(2)(a)), with expenses/revenues construed under § 21h, excluding exempt/non-subject income and making the ITA adjustments. Non-accounting taxpayers start from income less expenses (§ 23(1), (2)). Under § 24(1), deduct only expenditure incurred to obtain, secure and maintain taxable income, in the amount the taxpayer proves and the law allows; costs already claimed in earlier periods cannot be deducted again. Resident/PE income already taxed by special-rate withholding and § 20b separate-base income are excluded from the ordinary base (§ 23(4)(a), (b)). Accounting profit is not already a tax-adjusted base.

**Order of the computation.**

1. Accounting result always without IFRS influence (§ 23(2)(a)).
2. Add back non-deductible costs and items that increase the base; deduct income that is exempt or not taxable. Cost deductions must meet the purpose and proof rules above; do not repeat costs claimed earlier (§ 24(1); ITA §§ 23 to 25).
3. Replace accounting depreciation of tangible assets with tax depreciation (ITA § 25(1)(zg), § 24(2)(a), §§ 26 to 33).
4. Test the complete § 23f exceptions first; only if none applies make the § 23e borrowing-cost adjustment below.
5. Deduct only a finally determined eligible tax loss under § 34 and § 38na. **R&D and vocational training remain topics here, but this Guide supplies no deduction amount, project eligibility or legacy carry-forward execution for them.** The current § 34a onwards and the 360/2025 transition cannot be reduced to a generic instruction to deduct a labelled expense.
6. Deduct qualifying gifts (ITA § 20(8)).
7. Round down to whole CZK thousands and apply 21% (ITA § 20(11), § 21(1)).
8. Reconcile any separately established tax credits and paid advances to the ordinary gross tax. **No investment-incentive credit under §§ 35a/35b is calculated or awarded here; its eligibility and amount are not supplied.** Do not insert a credit from an investment label. The examples calculate conditional ordinary gross tax, not a final balance payable.

**Common non-deductible costs (ITA § 25(1)).**

- Tangible-asset acquisition costs and specified intangible acquisition costs are not immediate deductions (§ 25(1)(a)); the actual ordinary depreciation/qualified current intangible rules below determine relief, not a universal exception for every intangible.
- Profit distributions (e).
- Penalties, late payment interest and fines, and surcharges on social and health insurance (f). Contractual penalties, late payment interest and other sanctions under contracts are deductible once paid. The paid-only condition also covers loan/credit interest where the creditor is an individual taxpayer under § 2 who does not keep accounts (§ 24(2)(zi)).
- Representation: hospitality, refreshments and gifts (§ 25(1)(t)). A promotional item is outside “gift” only if it bears the provider’s name/trademark or the promoted goods/service name, is worth no more than CZK 500 excluding VAT, and is not subject to excise duty.
- Income/deferred tax (§ 25(1)(s)), subject to the actual foreign-tax exception in § 24(2)(ch): resident foreign income included in an ordinary/separate base, foreign tax actually paid and not creditable under § 38f, no amount above treaty/foreign-law ceiling, claimed in the following period. The exception does not cover foreign tax for a period against which a later-period loss is carried back; no particular foreign-tax deduction is awarded here.
- Reserve funds and valuation allowances, except those § 24 allows (l, v).
- Related-party finance costs attributable to debt above 4 times equity (6 for banks/insurers), including the statutory linked back-to-back financing, are disallowed under § 25(1)(w); profit-dependent finance costs are disallowed under (zl). Apply the actual related-person definition, not merely a lender name. Amounts already disallowed do not enter deductible net borrowing costs again.
- Accounting depreciation of long-term assets where tax depreciation applies instead (zg).
- Parent costs related to holding a subsidiary and costs related to exempt/non-subject income (§ 25(1)(zk), (i)). Interest on borrowing in the 6 months before acquisition is presumed related unless proved otherwise. Indirect holding costs are limited to 5% of received dividends unless lower actual indirect costs are proved; this is not an automatic deduction of holding costs.
- Inventory/asset shortages and damages above compensation, not every financial loss (§ 25(1)(n)); and the tax residual of a donated asset (§ 25(1)(o)), subject to the actual statutory exceptions. No separate special loss/insurance exception amount is awarded here.

**Tax depreciation.** Movable assets/sets require an input price above CZK 80,000 and a useful function over one year; co-ownership tests the whole asset’s combined input price (§ 26(2)(a), (4)). Buildings, houses and units are covered separately from the movable threshold. Structures exclude operational mine workings, small structures on land designated for forest functions, serving forest-nursery operations or hunting, with footprint no more than 30 m² and height no more than 5 m, and qualifying small forestry/hunting fencing (§ 26(2)(b), (c)). Inventory is not tax-depreciable property. Depreciation requires lawful claimant status, use for taxable income and readiness for ordinary use (§§ 26, 28). Only one taxpayer depreciates an asset; the ordinary owner route is distinct from permitted tenant/security/successor routes, whose transaction-specific result is not supplied here. Excluded property under § 27 includes immature qualifying plantations, early hydromelioration, specified art/cultural collections, mandatory free transfers, uncredited inventory surpluses, certain security-transferred or foreign-depreciated leased assets, exempt/non-subject gifts, and the low-cost free lease transfer. An asset label does not override those exclusions.

For ordinary purchased/self-produced assets, start from acquisition price/own cost under § 29(1), include qualifying early improvements, exclude the unit’s land component, and reduce basis by acquisition/improvement public funding not booked as income and by earmarked acquisition gifts. Special lease-purchase, transfers, valuation, foreign basis and rollover cases require their own § 29/§ 30 rules; their outcome is not supplied by the ordinary formula. The residual is input price less the statutory depreciation calculated, including depreciation partly excluded for business use/M1 limits (§ 29(2)). Classify the actual asset in Annex 1 before choosing a group. The table does not classify an unspecified asset. Choose straight-line or accelerated for each new asset and retain that method (§ 30(2)).

- Straight-line ordinary maximum annual rates, first/later years: group 1, 20%/40%; 2, 11%/22.25%; 3, 5.5%/10.5%; 4, 2.15%/5.15%; 5, 1.4%/3.4%; 6, 1.02%/2.02%. Use input price × selected rate / 100; lower ordinary rates are permitted (§ 31(1)(a), (7), (8)). No special first-year bonus is awarded from those ordinary rates.
- Accelerated coefficients, first/later years: group 1, 3/4; 2, 5/6; 3, 10/11; 4, 20/21; 5, 30/31; 6, 50/51. First-year ordinary charge is input price divided by the first coefficient; later charge is twice the residual divided by the later coefficient less the number of years already depreciated. Technical improvements have their separate increased-residual rules (§ 32); do not reuse the unadjusted formula after a basis change.
- Charges are rounded up to whole CZK (§ 31(9), § 32(5)).
- A company need not claim tax depreciation and may interrupt it, but must later continue as if it had not been interrupted (§ 26(8)).
- **Annual and special timing.** The ordinary § 31/§ 32 charge is available for property held at period end, subject to § 26(7)(b)–(d). Half an annual charge applies to the statutory beginning-held disposal/transfer/cessation, lease-improvement termination, insolvency/liquidation/control-transfer events; qualifying inherited-depreciation or secured-title acquisitions held at year end; and the specified short merger period, with its acquisition exception. Residence/legal-form changes have the analogous statutory treatment (§ 26(6), (7)); no actual event is assumed in the examples.
- **M1 and zero-emission vehicles.** The table’s initial M1 ratio never increases a charge above its unrestricted amount. Ambulances, funeral cars, concession-based road transport and the financial lessor population have § 30g(6) exceptions; if the vehicle leaves that population, recompute the ratio as though the exception never applied. Improvements or other price changes require the remaining cap and adjusted residual basis, and co-ownership apportions the cap (§ 30e); partial taxable-business use is then applied under § 28(6). A zero-emission vehicle uses exclusively electricity/hydrogen or otherwise has no CO2 emissions (§ 21b(7)). Its first tax depreciator must be the first acquirer of new movable property not yet used for its intended purpose and held as goods by the predecessor, or its own producer (§ 31(6)), not just the first driver. The § 30a method starts in the month after readiness, runs 24 months without interruption, rounds up to CZK, and treats technical improvement separately.
- **Intangibles.** For the current regime, accounting depreciation under § 24(2)(v) is limited to paid acquisition, own production for trading, contribution, reorganisation or free acquisition with the actual contributor/predecessor/proved-price basis caps; goodwill is excluded from that provision. Pre-2021 assets and later improvements remain under the old rules unless the specific 2020 acquisition election was made; if made, it continues consistently (609/2020 Art. XII(10)–(12)). This Guide supplies no legacy § 32a schedule or actual election result. Do not deduct all accounting amortisation by default.

**Losses.** Only a finally determined unused loss qualifies under § 34: 5 following tax periods, or 2 preceding periods with an aggregate CZK 30,000,000 backward cap. A timely irrevocable notice can waive all future use; no later withdrawal of the waiver. Check the statutory public-benefit population restrictions as well. Under § 38na, aggregate capital/vote acquisition or increase above 25%, or decisive influence, is measured from the loss-period end to claim-period end. The ordinary bar may be displaced only by proof that at least 80% of own-output/goods revenue booked into income in the change period **and** claim periods arose from the same loss-year activity. Bearer-share companies have a change presumption unless the statutory activity/no-change proof is met. The statutory startup timing rule covers expenditure and matching revenue arising in different loss/claim periods. Merger/transfer losses have their own allocated-base limits and are not calculated here.

The § 38r(2) assessment clock for the loss year and eligible forward years ends with the last eligible forward year; an actual carryback year is linked likewise. If future use is waived, the actual carryback-year clock ends with the loss-year clock. This is not a universal fixed assessment date and does not displace applicable Tax Code procedural rules.

**Participation exemption.** The § 19 screen is more than a holding test. Domestic subsidiary distributions and parent share-sale gains are within § 19(1)(ze); EU-subsidiary dividends under (zi) exclude liquidation/settlement, subsidiaries in liquidation and payments deductible to the subsidiary. Parent/subsidiary definitions require eligible legal form, residence/tax status and at least 10% capital for 12 uninterrupted months. An early claim must subsequently complete the holding period or is treated as a tax/payer failure (§ 19(4)). The recipient must be beneficial owner, receiving for its own benefit rather than as intermediary/agent. Exempt, optionally exempt or zero-tax parents/subsidiaries fail the stated § 19(11) gate. Associated holding costs remain subject to § 25(1)(zk).

The Czech statute expressly includes the domestic cooperative form in its parent/subsidiary alternatives; other listed-form/EU-tax-list qualifications depend on external law. **This Guide does not determine the unverified listed-form/Directive recipient qualification, a particular treaty entitlement, or an actual exemption for those branches.** No dividend/share gain is removed from a working base merely because the 10%/12-month screen is met. For the non-EU branch § 19(9) additionally requires a performed comprehensive treaty, comparable s.r.o./a.s./cooperative form, the full relationship condition and a tax of at least 12% in the booking year and preceding year (with the predecessor rule). Optional exemption/relief fails that test; beneficial ownership, acquisition-cost/holding-cost rules and the exclusion for shares acquired as part of a business acquisition also remain. Norway/Iceland/Liechtenstein analogues remain a distinct statutory topic, with no actual recipient award here.

Where the correct legal classification is nonexempt, § 20b puts foreign profit shares, settlement/liquidation or analogous payments, **including foreign tax withheld**, into the separate base. Settlement/liquidation or analogous receipts reduce by the statutory acquisition cost; exempt receipts are excluded, foreign receipts attributed to a Czech PE follow the same rule, and pension-company funds are excluded. Corporate partnership allocation is under § 20b(2). That base is rounded down to whole thousands and taxed at 15%; other foreign income is not automatically in it.

**Limit on exceeding borrowing costs (ITA §§ 23e, 23f).**

**First test § 23f.** The adjustment does not apply to banks, savings/credit cooperatives, securities dealers, insurers/reinsurers, pension institutions/funds, investment funds/subfunds, investment-fund managers, qualifying central counterparties/depositories; nor to a taxpayer with **no** associated person for CFC purposes, **no** PE, **no** obligation to be included in consolidated accounts and which is not itself a consolidating unit. All standalone conditions are conjunctive. Associated persons include statutory direct/indirect/common capital/vote connections of at least 25% under § 23(7), or a right to at least 25% of the other person’s profit (§ 38fa(5)); apply the actual monthly-average capital/vote rule. An ordinary a.s./s.r.o. label, or the words “financing company”, proves none of these factual/legal classifications. Only outside those exceptions use the following quantitative method.

- Exceeding borrowing costs are deductible borrowing costs less taxable borrowing income. Costs include financial/credit-like charges, derivative imputed interest and hedging costs, related FX, lease interest, capitalised interest and analogous amounts; corresponding taxable interest/analogous income is subtracted. Apply the specific FX adjustment where § 23i(4)/(5) changes the result (§ 23e(2)–(5)); no such election or FX result is invented here.
- Where they exceed the limit, the excess is added to the base. The limit is the higher of 30% of tax EBITDA or CZK 80,000,000 (§ 23e(1)).
- Tax EBITDA is the result adjusted under the Act before the § 23e adjustment, plus withholding-tax bases, the § 21(4) separate base, actually deductible depreciation **excluding portions already counted as borrowing costs**, the actually deductible positive business-acquisition valuation difference/goodwill specified in § 23e(6)(e), and net borrowing costs. A v.o.s. partner/k.s. general partner excludes the partnership-base share under § 23e(8)/(9). Accounting PBT is not automatically the first adjusted component.
- An amount added back can be deducted in later periods, up to the unused headroom in each period. It does not pass to a legal successor (§ 23e(7)).
- Only deductible costs count (§ 23e(2)), so interest already disallowed under thin capitalisation (§ 25(1)(w)) is not counted again.

**Gifts.** After § 34 deductions, qualifying gifts of at least CZK 2,000 can reduce the base. For periods ending 1 March 2022–28 February 2027, the temporary cap is **30%**, including calendar 2026 (Act 128/2022 § 1(2), date extended by Act 24/2025 Art. X(2)). The 10% in ITA § 20(8) is not the operative cap for that period. Eligible Czech recipients are municipalities, regions, state bodies, Czech-seated legal persons and statutory public-collection organisers. Permitted purposes are science/education/research/development, culture/schooling, police/fire protection, youth/animal protection, social/health/environmental/humanitarian/charitable purposes, religion for registered churches/religious societies, physical education/sport, and the activity of political parties/movements/European political parties or foundations. Czech-resident individual health providers, schools/educational facilities and abandoned/endangered-animal facilities qualify for financing those facilities.

The separate individual-aid route is for Czech-resident invalidity-pension recipients (including those who were such recipients when an old-age pension was granted), or minors dependent on another person’s care: medical devices only up to uninsured cost, special aids only beyond the state contribution, and property facilitating education/employment. EU/EEA recipients require the same recipient/purpose conditions (§ 20(12)); EU/EEA disaster relief is included. Tangible-property valuation is at most tax residual, other property its accounting value. Public-benefit taxpayers cannot use this deduction. No particular recipient, purpose or value is established by the amount alone.

**Other rules.** Exit tax on moving assets abroad (§ 23g) and controlled foreign companies (§ 38fa) are in [cz-cross-border](cz-cross-border.md). Arm's length prices between related persons (§ 23(7)) are in [cz-transfer-pricing](cz-transfer-pricing.md).

## Deadlines and filing

**Return (ITA § 38m, TC § 136).** A corporate taxpayer files, subject to § 38mb: qualifying public-benefit taxpayers with only non-subject/exempt/withheld income and no § 23(3)(a)(8) recapture; similarly restricted unit-owner associations; v.o.s.; and specified disappearing/splitting corporations for the decisive-date-to-registration period unless otherwise required. The ordinary deadline is 3 months from period end. It extends to 4 months if the return was not filed within the 3 months and is subsequently filed electronically; or 6 months if an audit is compulsory, or the return was not filed within 3 months and is subsequently filed by an adviser. A statutory audit case has the 6-month branch independently of adviser timing. These ordinary tax-period rules do not supply a deadline for a distinct event-specific partial return period; do not reuse them for an unclassified merger, liquidation or insolvency filing. No such event-return outcome is supplied here. Financial-authority individual extension is separate. Saturday/Sunday/public-holiday deadlines move to the next working day (TC § 33(4)).

For an ordinary calendar year 2026 company, the following are **computed statutory dates**, conditional on the actual branch:

- paper where legally permitted, or electronic within the ordinary period: **1 April 2027** (Thursday);
- electronic, after 1 April: **3 May 2027**, because 1 May is Saturday and 2 May is Sunday;
- company that must be audited (from 2026 periods, a medium or large company, or one a special law requires to be audited), or tax adviser files after 1 April: **1 July 2027**.

For mandatory-audit companies the 6-month branch applies. Historical calendar-2025 comparison dates, **1 April, 4 May and 1 July 2026**, are retained only as the original input record, not an asserted fresh reading of the unrequested personal-tax guidance. A financial year counts the corresponding months from its actual end. No claim is made that the authority has or has not published a future calendar.

**Statutory audit from 2026 periods.** Act 316/2025 Art. I(12) deletes Accounting Act § 20(1)(c), (d) from 1 January 2026. Periods starting before that date follow the prior law (Art. II(1)). Under the old small-entity limbs, audit required both audited and preceding balance dates to meet at least one threshold for an a.s./trust fund, or two for other small entities: CZK 40,000,000 assets, CZK 80,000,000 net turnover, 50 average employees. These are **historical**, not new small-company triggers.

Current § 20(1) requires audit where special law does, for medium entities and for large entities except selected non-public-interest entities. Under §§ 1b/1e, micro limits are CZK 11,000,000 assets/CZK 22,000,000 turnover/10 employees; small (not micro) CZK 120,000,000/CZK 240,000,000/50; medium (not micro/small) CZK 600,000,000/CZK 1,200,000,000/250. Micro/small/medium must not exceed at least 2 of their limits and must fall outside any lower category; large exceeds at least 2 medium limits, with public-interest/selected entities always large. The ordinary category changes where 2 limits are exceeded or cease to be exceeded at two consecutive regular balance dates, from the next period; first-period reasonable expectation and Art. II(2)’s new-limit transition must be applied, not merely current-year turnover. Turnover annualisation divides net turnover by commenced accounting months and multiplies by 12 and employee numbers are the prescribed average full-time equivalents. Under § 20(2), no audit is required for accounts during bankruptcy for 36 consecutive months beginning on the first day of the month after bankruptcy takes effect, or accounts drawn up the day before an approved reorganisation plan takes effect, unless the creditors’ committee orders audit. The separate exception for bankruptcy cancelled because assets are wholly insufficient also applies; do not infer audit solely from a category label.

The consequence for the return: a small or micro company with no audit duty under a special law no longer gets the audit-based 6-month deadline (TC § 136(2)(b)(1)). For its 2026 return the deadline is 1 April 2027, or 3 May 2027 if it files electronically after 1 April. It gets 1 July 2027 only if a tax adviser files the return after 1 April (TC § 136(2)(b)(2)). Without an adviser, a paper return filed after 1 April 2027 is late, and an electronic one is late after 3 May 2027. The audit limb of the e-filing duty below also stops applying to it; the data box limb still does.

**Electronic filing.** TC § 72(6) requires the prescribed electronic format/structure where the taxpayer or its representative has an accessible data box set up by law, or has a statutory audit duty. Ignore the physical-person data box which the cited law allows to be deactivated on request. Use a data message with the legally effective signature, verified data-box identity, guaranteed identity or tax-information-box route under § 71(1); another electronic message must be confirmed by a permitted method within 5 days, a period that cannot be extended or restored (§ 71(3)). The authority publishes the identity-route availability. This is a method duty, not evidence that a particular return was filed successfully.

**Payment.** The tax is due on the last day for filing the return (TC § 135(3)).

**Advances (ITA § 38a).** Advances depend on the last known tax liability. The advance period runs from the day after the filing deadline for the previous period to the filing deadline for the current one (§ 38a(1)).

- Last known tax up to CZK 30,000: no advances (§ 38a(2)(a)).
- Over CZK 30,000 up to CZK 150,000: two advances of 40%, due by the 15th day of the 6th and 12th months of the tax period (§ 38a(3)).
- Over CZK 150,000: four advances of 25%, due by the 15th day of the 3rd, 6th, 9th and 12th months (§ 38a(4)).
- For a prior liability covering part of a period or a period other than 12 months, annualise by months in which taxable income was received, then × 12 (§ 38a(6)). Exclude the 15% separate-base tax and windfall tax from last-known liability. Previously due instalments do not change when last-known liability later changes. Municipalities/regions do not pay these advances; cessation/source loss removes the next instalment after the change, with notification (§ 38a(2), (7), (8)).
- Round advances up to whole CZK hundreds (TC § 146(2)), then apply the deadline’s weekend/holiday rule. Under TC § 174 the authority may determine different advances or an exception in justified cases; a request is not an award. Last-known liability includes the statutory effect of an actual return/amendment: normally from the day after its due date, or after actual late filing (§ 38a(1)). Reconcile paid advances to actual tax; do not count a late instalment paid after the return deadline as though paid by that deadline.

**Supplementary return.** Within the assessment period, a discovered increase must be declared and paid by the end of the following month (TC § 141). A lower-tax amendment uses the same discovery-based following-month deadline, requires a final tax set at the wrong amount, cannot allege mere procedural defects, and is barred if the relevant final decision used estimation aids or tax agreement. Give the difference, discovery date and required reasons. The discovery-based clock does not run while amendment is inadmissible. Already-open assessment/reassessment and specified extraordinary/supervisory or administrative-court proceedings restrict admissibility; § 145a’s treatment of otherwise inadmissible submissions does not turn them into valid voluntary amendments. No § 251(4) penalty arises only where a permissible supplementary submission actually leads to reassessment. Preserve § 251(2)’s loss-penalty offset against the later increase; self-disclosure alone is insufficient.

**Related-party annex.** The related-party information/return-attachment topic is retained, but this Guide supplies no verified size threshold, live schema or determination that a particular company must file that annex. Do not use the old generic “over the size tests” sentence as a filing rule. Related-party pricing remains in [cz-transfer-pricing](cz-transfer-pricing.md).

## Penalties and interest

- **Late return (TC § 250).** If the return is more than 5 working days late, the penalty is 0.05% of the assessed tax for each further day, capped at 5% of the tax. For a tax loss it is 0.01% a day, capped at 5% of the loss (§ 250(1)). The penalty is never more than CZK 300,000 (§ 250(5)). A penalty under CZK 1,000 is not charged (§ 250(3)). It is halved if the return is filed within 30 days after the missed deadline and, when the authority issues the assessment, it has found no other late filing by that taxpayer in the relevant calendar year (§ 250(7)). If no return is filed even while the filing opportunity remains, the statutory upper limit and minimum CZK 500 apply (§ 250(4)). The authority assesses the penalty, payable within 30 days of notification. The base is the tax/loss actually set in the related assessment/reassessment (§ 250(6), (8)).
- **Penalty on extra tax (TC § 251).** Reassessment above last-known tax gives 20% extra tax (also 20% reduced tax deduction), or 1% reduced loss. Apply the offset for a previously penalised loss reduction used in the extra tax. The permissible supplementary-submission exception requires actual reassessment on that submission. The authority issues an assessment; payment is within 30 days of notification, no earlier than the underlying assessed tax due date.
- **Late payment interest (TC §§ 251a, 252).** Ordinary unpaid due tax accrues daily from the fourth day after its original due date until payment, subject to § 252(3): no late-payment interest during authorised postponement, on tax accessories, on monetary payments under procedural divided administration, or on the specified deceased-taxpayer arrears from death until estate proceedings end. A later replacement due date does not reset the original tax-interest start. Compute each day using the repo on the first day of that day’s half-year + 8 percentage points, divided by 365 (TC § 146(4)); split a charge crossing a half-year. The annual results are the computed 11.50% for January–June 2026 and 11.75% for July–December 2026. Interest totalling no more than CZK 1,000 for one type of tax with one administrator and one tax period (or calendar year for one-off taxes) is not prescribed and no payment duty arises (§ 251a(2)). No actual charge or 2027 rate is supplied.
- **Not deductible.** Penalties and late payment interest owed on tax are not deductible for corporate tax (ITA § 25(1)(f)).
- **Missed reporting duties.** Fines for missed reporting duties and the transfer pricing points are in [cz-transfer-pricing](cz-transfer-pricing.md).

## Cross-border points

- **Withholding on payments abroad.** First determine actual Czech source under § 22: ordinary listed services must be provided in Czech territory, excluding construction/installation projects from that service clause; royalty and interest/profit-share source classes use the resident-payer/Czech-PE conditions. Payments attributable to the recipient’s statutory/treaty PE are not automatically in the § 36(1) withholding population. For the covered non-PE income, ordinary § 36(1)(a)/(b) is 15%; 35% applies only where the recipient is outside the EU/EEA and outside the actually performed comprehensive-treaty/income-tax-information-exchange/multilateral-exchange alternatives. There is a distinct 5% finance-lease rate; § 36(5) has a separate 21% bank-account-interest population for the specified public-benefit taxpayers/owner associations. This is no universal 15% rule for every invoice abroad. No particular treaty cap, Directive exemption, recipient form or tax-security amount is awarded here.

  Under § 38d(1), withhold on payment/remittance/credit, but specified nonresident services/royalties and loan interest are due no later than debt accounting. Ordinary non-book-entry profit shares have a latest withholding date at the end of the third month after the month in which the accounts are approved **and** a decision is made on profit distribution or loss settlement; book-entry shares instead use the next month, with both conditions also required. Conditional subordinated shares whose condition is unmet, refused payouts and a company’s own shares have the actual statutory payment/acquisition exceptions. Fund-unit distributions have their own decision-based timing. If unpaid at the statutory deadline, the withholding is deemed made; recharacterised interest/price differences use period end. Remit by the following calendar month end after the **required** withholding month, or by the applicable in-period return deadline (§ 38d(2), (3)). No actual payer compliance or liability is certified.
- **Dividends paid to a Czech company.** Dividends from a Czech s.r.o. or a.s. to a Czech company that does not meet the participation exemption bear 15% withholding (ITA § 36(2)(a), (b)).
- **Foreign dividends received.** Do not infer exemption from a holding percentage. Apply the participation limitations above; correctly nonexempt § 20b receipts use the separate gross/settlement base and its 15% rate, not the ordinary base by default.
- **Foreign tax relief.** For a resident, § 38f follows the actually applicable treaty. Full credit permits foreign income tax actually paid; for ordinary credit, compute Czech worldwide tax × matching net foreign-source income / the base before deductible items and non-taxable allowances, then cap relief at the actual foreign tax paid and the Czech tax liability (§ 38f(2)). Determine net foreign income using Czech allowed expenses, allocating genuinely untraceable expenses proportionately to gross foreign/worldwide income; foreign-law deductions do not set the Czech base. Test each treaty country separately; where exemption and credit coexist, exempt first, then credit. Keep tax-authority certificates, or payer/depositary certificates only in justified cases, and submit the statutory country/source/tax/currency evidence list. Different foreign-period timing has § 38f(9)’s estimated-amount/later-adjustment rule; later foreign reassessment requires a Tax Code correction. This Guide supplies the framework, not a particular treaty, tax-credit amount or document-compliance award.
- **Interest and prices between related persons, and thin capitalisation.** See [cz-transfer-pricing](cz-transfer-pricing.md).

## Worked examples

These retain the original scenario inputs and arithmetic. They do not establish missing legal eligibility, audit/adviser facts, final assessment, credits or a paid balance. Apply the ordinary-method gateways above before using a result.

### Example 1: s.r.o., calendar year 2026, with a loss brought forward

Novák Trade s.r.o. has an accounting profit for 2026 of CZK 5,013,450. Its accounts include CZK 120,000 of client hospitality, a CZK 30,000 fine from a regulator and CZK 400,000 of accounting depreciation. Its tax depreciation for 2026 is CZK 350,000. It has an unused tax loss of CZK 600,000 from 2023, still within the 5-year window, and no change of ownership.

**Case 1 applicability.** The supplied tax-depreciation figure is an input, not a newly verified asset-register charge. The loss calculation requires a finally determined still-unused 2023 loss and the full ownership/control/activity rules; the given absence of ownership change is retained and does not invent other facts. The quarterly result below is conditional on this ordinary tax becoming last-known liability under § 38a, not an actual demand. Return dates are alternatives determined by the actual audit/electronic/adviser facts.

1. Add back hospitality (ITA § 25(1)(t)) and the fine (§ 25(1)(f)): CZK 150,000.
2. Swap depreciation: add back CZK 400,000 of accounting depreciation (§ 25(1)(zg)) and deduct CZK 350,000 of tax depreciation (§ 24(2)(a)).
3. Base before losses: 5,013,450 + 150,000 + 400,000 - 350,000 = CZK 5,213,450.
4. Deduct the 2023 loss (§ 34(1)): CZK 4,613,450.
5. Round down to whole thousands (§ 20(11)): CZK 4,613,000.
6. Tax at 21% (§ 21(1)): CZK 968,730.
7. Only if this ordinary tax becomes the applicable last-known liability and no advance exception applies, its being over CZK 150,000 gives four quarterly advances in the statutory advance period. Each conditional instalment is 968,730 / 4 = 242,182.50, rounded up to whole hundreds: CZK 242,200 (§ 38a(4); TC § 146(2)).
8. Select the established branch: return/payment by 1 April 2027 ordinarily; 3 May 2027 if not filed within the first 3 months and subsequently filed electronically; or 1 July 2027 for compulsory audit or a statutory adviser filing after the first 3 months. No case audit/adviser status is supplied.

The following entire original block is retained as conditional arithmetic. Without the stated statutory premises it is not usable as an actual assessment, credit, filing decision or advance demand.

```oa-check
name: Czech s.r.o. 2026, loss brought forward, 21% rate and advances
inputs:
  accounting_profit: 5013450
  hospitality: 120000
  fine: 30000
  accounting_depreciation: 400000
  tax_depreciation: 350000
  loss_brought_forward: 600000
steps:
  - base_before_loss: accounting_profit + hospitality + fine + accounting_depreciation - tax_depreciation
  - base_after_loss: base_before_loss - loss_brought_forward
  - base_rounded: floor(base_after_loss / 1000) * 1000
  - tax: base_rounded * 21 / 100
  - advance: ceil(tax / 4 / 100) * 100
expected:
  base_before_loss: 5213450
  base_after_loss: 4613450
  base_rounded: 4613000
  tax: 968730
  advance: 242200
```

### Example 2: financing company caught by the borrowing cost limit

Brno Logistics a.s. (calendar year 2026) has an adjusted result, before any § 23e adjustment, of CZK 120,000,000. Its tax depreciation is CZK 35,000,000. Its deductible interest costs are CZK 97,000,000 and its taxable interest income is CZK 2,000,000. No related-party debt is above the thin capitalisation limit, and it has no withholding-taxed or separate-base income.

**Case 2 applicability.** The original facts do not establish whether Brno is a § 23f excluded entity, or a standalone taxpayer with no associated person, no PE and no consolidation obligation/status. No such facts are added. **Only if it is outside every § 23f exception**, and the stated adjusted result/depreciation/net interest are the full relevant § 23e(6) components with no omitted goodwill or other adjustment, does the following arithmetic produce the conditional CZK 15,000,000 addback and CZK 28,350,000 gross tax. If an exception applies, those legal outcomes are not supplied by this example; the unchanged block is arithmetic, not an actual assessed addback.

1. Exceeding borrowing costs: 97,000,000 - 2,000,000 = CZK 95,000,000 (ITA § 23e(2)).
2. Tax EBITDA: 120,000,000 + 35,000,000 + 95,000,000 = CZK 250,000,000 (§ 23e(6)(a), (d), (f)).
3. 30% of tax EBITDA is CZK 75,000,000. That is below CZK 80,000,000, so the limit is CZK 80,000,000, the higher figure (§ 23e(1)).
4. Conditional excess, only in the nonexcepted population and on the complete qualified components: 95,000,000 - 80,000,000 = CZK 15,000,000.
5. Base: 120,000,000 + 15,000,000 = CZK 135,000,000, already in whole thousands.
6. Tax at 21%: CZK 28,350,000.
7. If the CZK 15,000,000 was actually added back, the same taxpayer may deduct it in later periods up to positive headroom between the limit and that period's exceeding borrowing costs (§ 23e(7)); it does not pass to a successor. Without the CZK 80,000,000 floor, the limit would be CZK 75,000,000 and the add-back CZK 20,000,000.

The following entire original block is retained as conditional arithmetic. Without the stated statutory premises it is not usable as an actual assessment, credit, filing decision or advance demand.

```oa-check
name: Czech a.s. 2026, exceeding borrowing costs above the CZK 80m floor
inputs:
  adjusted_result: 120000000
  tax_depreciation: 35000000
  interest_costs: 97000000
  interest_income: 2000000
  floor_amount: 80000000
steps:
  - ebc: interest_costs - interest_income
  - tax_ebitda: adjusted_result + tax_depreciation + ebc
  - thirty_pct: tax_ebitda * 30 / 100
  - limit: max(thirty_pct, floor_amount)
  - add_back: max(ebc - limit, 0)
  - base: floor((adjusted_result + add_back) / 1000) * 1000
  - tax: base * 21 / 100
expected:
  ebc: 95000000
  tax_ebitda: 250000000
  thirty_pct: 75000000
  limit: 80000000
  add_back: 15000000
  base: 135000000
  tax: 28350000
```

## Ask the client first

1. The tax period: calendar year or financial year, and any merger, division or change of period. This sets the deadlines and the advance periods.
2. Whether the accounts must be audited (for periods from 1 January 2026, only a medium or large company, or one a special law names, must be), and whether a tax adviser files the return. This decides the 1 April, 3 May or 1 July deadline.
3. The last known tax liability. This sets whether advances are due and how often.
4. Tax losses from earlier years, by year, and any change in ownership or control since. This decides how much loss can be used.
5. Borrowings: deductible finance costs and taxable finance income, related-party/back-to-back lenders, equity and profit-linked terms; actual regulated/excluded status, associated persons/profit rights, PEs and consolidation obligations/status before § 23e. Record all tax-EBITDA components; do not infer them from accounting profit or a company name.
6. Shareholdings: percentage/continuous holding, country, legal form, beneficial ownership, actual tax status and acquisition route; dividend/share-sale type and costs. Holding data alone does not determine a listed-form/Directive or treaty exemption. This Guide supplies no particular exemption for its unverified legal-form/treaty branches.

## Sources

The original source-index dates below are retained as history. Actual completed primary readings for this revision were on **5 December 2026**, scoped to the clauses used above; neither an old index date nor a successful page load alone proves a read. The unrequested personal-tax guidance is retained only as an original index entry. The corporate general page was actually read but contains stale gift/R&D summaries; the primary temporary-extension/transition rules govern.

| Source | URL | Read on |
|---|---|---|
| Act No. 586/1992 Coll., Income Taxes Act, version in force from 1 August 2026: §§ 17, 19, 20, 20b, 20ba, 21, 21a, 23, 23e, 24, 25, 26, 30, 30a, 30e, 31, 32, 34, 36, 38a, 38d, 38f, 38m, 38mb, 38na, 38r | https://e-sbirka.gov.cz/sb/1992/586/2026-08-01 | 2026-10-23 |
| Act No. 280/2009 Coll., Tax Code, version in force from 1 January 2026: §§ 33, 72, 135, 136, 141, 146, 250, 251, 251a, 252 | https://e-sbirka.gov.cz/sb/2009/280/2026-01-01 | 2026-10-23 (§§ 72(6) and 136 re-read 2026-10-30) |
| Government Regulation No. 351/2013 Coll., § 2(1) (late payment interest: repo plus 8 points) | https://e-sbirka.gov.cz/sb/2013/351 | 2026-10-23 |
| Act No. 563/1991 Coll., Accounting Act, version in force from 1 January 2026: § 1b(2), § 20(1) | https://e-sbirka.gov.cz/sb/1991/563/2026-01-01 | 2026-10-30 |
| Act No. 563/1991 Coll., Accounting Act, version in force from 3 September 2025 to 31 December 2025: § 20(1)(c), (d) (the repealed small-company audit limbs) | https://e-sbirka.gov.cz/sb/1991/563/2025-09-03 | 2026-10-30 |
| Act No. 316/2025 Coll., amending the Accounting Act: Art. I point 12, Art. II point 1, Art. VII | https://e-sbirka.gov.cz/sb/2025/316 | 2026-10-30 |
| Act No. 416/2023 Coll., top-up taxes, § 8(1)(b) (EUR 750 million group test) | https://e-sbirka.gov.cz/sb/2023/416 | 2026-10-23 |
| Finanční správa, Daň z příjmů fyzických osob, obecné informace (2025 filing dates; the 3-month deadline does not apply to audited taxpayers) | https://financnisprava.gov.cz/cs/dane/dane/dan-z-prijmu/fyzicke-osoby/obecne-informace | 2026-10-23 |
| Finanční správa, Daň z příjmů právnických osob, obecné informace (rate, advances, link to accounts) | https://financnisprava.gov.cz/cs/dane/dane/dan-z-prijmu/pravnicke-osoby/obecne-informace | 2026-10-23 |
| Czech National Bank, two-week repo rate history | https://www.cnb.cz/cs/faq/vyvoj_repo_historie.txt | 2026-10-23 |

**Scope limits: not yet confirmed for application here.** The 2027 calendar dates are statutory calculations, not a claim about future publication availability. The original R&D/training and investment-incentive topics remain, but no amount, project eligibility, transition/election result or credit execution is supplied. Particular external recipient-form/Directive/treaty exemption, special fund part-period allocation, legacy intangible schedule and related-party-annex threshold/live schema outputs are not supplied. These limits do not remove the ordinary domestic corporate calculation, loss, gift, depreciation, advances or filing method above.

Additional completed primary applicability readings (5 December 2026):

- Read 2026-12-05: [Act 128/2022 § 1(2), historical text](https://e-sbirka.gov.cz/sb/2022/128/2024-01-01) together with [Act 24/2025 Art. X(2), XIV](https://e-sbirka.gov.cz/eli/cz/sb/2025/24): the temporary gift cap and enacted extension. The historical text is not relabelled current.
- Read 2026-12-05: [Act 128/2026 Art. III–V](https://e-sbirka.gov.cz/sb/2026/128): actual August-version amendment scope/application; not a comprehensive amendment-absence certificate.
- The current ITA’s actual 609/2020 and 360/2025 transition provisions were read for the stated legacy-intangible and uncomputed R&D boundaries, not as a full incentive method.
