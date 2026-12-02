---
name: ie-cross-border
description: "Use this skill when a person or company crosses the Irish border for tax. It covers the individual residence tests (183 days, or 280 days over two years, counting only years with more than 30 days), ordinary residence after three years, domicile and where the remittance basis fits, split-year treatment for employment income, the Special Assignee Relief Programme (SARP) for arrivals up to 2030 with its EUR 125,000 floor for 2026 arrivals, company residence, the 12.5% company exit tax, the CGT rule for temporary non-residents, how non-residents are taxed and the PAYE Exclusion Order, and withholding on dividends (25%), interest, patent royalties and rent paid to non-resident landlords (20%). Tax year 2026, the calendar year. Trigger on: moving to Ireland, leaving Ireland, non-resident Ireland, expat, SARP, exit tax Ireland, split year, digital nomad Ireland, DWT, A1 posting. Out of scope: ie-non-dom (remittance basis detail), ie-corporation-tax, ie-income-tax-form11, ie-cgt, ie-payroll, ie-prsi-class-s."
jurisdiction: IE
category: cross-border
tax_year: 2026
last_updated: 2026-12-02
version: 0.5
tier: 2
type: situation-rules
domain: cross-border
---

# Ireland: cross-border tax for people and companies (2026)

This skill is the hub for what changes when a person or a company comes into or leaves Ireland. It summarises the rules and points to the detailed skills in this pack. The Irish tax year is the calendar year. The authority is the Revenue Commissioners. The law is the Taxes Consolidation Act 1997 (TCA 1997).

Detail lives elsewhere. Read [ie-non-dom](ie-non-dom.md) for domicile, ordinary residence and the remittance basis. Read [ie-corporation-tax](ie-corporation-tax.md) for the company side, [ie-cgt](ie-cgt.md) for gains, [ie-income-tax-form11](ie-income-tax-form11.md) for the return, [ie-payroll](ie-payroll.md) for PAYE, and [ie-prsi-class-s](ie-prsi-class-s.md) for PRSI.

## Who this applies to

### Individuals: residence

An individual is resident in Ireland for a tax year if they are present here for:

- 183 days or more in the tax year, or
- 280 days or more across the tax year and the year before, taken together.

A person here for 30 days or less in a tax year is not resident for that year, and those days are ignored for the 280-day test. A day counts if the person is here for any part of it. ([Revenue: resident for tax purposes](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx); [TDM Part 34-00-01](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-01.pdf))

These are the domestic statutory residence tests. A treaty home or centre-of-vital-interests test does not replace them. Airside transit and exceptional unavoidable departure delays have specific conditions; do not deduct every travel-delay day automatically (see [ie-non-dom](ie-non-dom.md)).

**Election in the year of arrival.** A person who is not resident on days can elect, in writing, to be resident for the year they arrive, if they satisfy Revenue that they are here with the intention, and in circumstances, that they will be resident the next year (section 819(3)). There is no way to withdraw the election (TDM Part 34-00-01).

**Ordinary residence.** After three consecutive tax years of residence, a person becomes ordinarily resident from the start of the fourth. Cessation requires three preceding non-resident tax years, not three anniversary years after physical departure. ([Revenue: ordinarily resident](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx))

**Domicile.** Domicile is a general-law concept, not a days test. A resident who is not Irish domiciled can use the remittance basis on foreign income and on gains on foreign assets (section 71 and section 29(4) TCA 1997). The full rules, and what the remittance basis does not cover, are in [ie-non-dom](ie-non-dom.md).

### Split-year treatment (section 822 TCA 1997)

Split-year treatment applies to employment income only. It does not split the year for investment income, gains or income from an office (including an Irish private-company directorship), and does not change actual residence for those purposes.

- **Arrival:** the person is resident in the year of arrival, was not resident the year before, and will be resident the year after. Employment income earned abroad before arrival is ignored. ([Revenue: year of arrival](https://www.revenue.ie/en/life-events-and-personal-circumstances/moving-to-or-from-ireland/moving-or-returning-to-ireland/split-year-treatment-in-your-year-of-arrival.aspx))
- **Departure:** the person is resident in the departure year, leaves otherwise than for a temporary purpose, and is not resident the following year. Qualifying post-departure employment income for duties abroad is excluded. Duties performed in Ireland during either deemed non-resident period can still be taxable here. ([Revenue: year of departure](https://www.revenue.ie/en/life-events-and-personal-circumstances/moving-to-or-from-ireland/leaving-ireland/split-year-treatment-in-your-year-of-departure.aspx))

Finance Act 2024 changed how it is claimed. The out-of-year system operates from 1 January 2026 for arrivals/departures from 1 January 2025: claim in the relevant year’s return after checking the actual following-year residence result. The in-year route still requires Revenue to be satisfied about the intended following-year position and circumstances, for example for a PAYE Exclusion Order. Unforeseen later changes have separate in-year rules; an assignment letter alone is not proof of actual next-year residence. ([TDM Part 34-00-11](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-11.pdf), sections 4–6)

### Companies: residence (section 23A TCA 1997)

- A company incorporated in Ireland is resident here, unless a tax treaty treats it as resident in the other country. This applies to companies incorporated on or after 1 January 2015, and to older Irish companies after the transition period ended on 31 December 2020.
- A company incorporated abroad is resident here if its central management and control is in Ireland.

([TDM Part 02-02-03](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-02-03.pdf); [Revenue: company residency rules](https://www.revenue.ie/en/companies-and-charities/corporation-tax-for-companies/corporation-tax/company-residency-rules.aspx))

## Rates, bands and thresholds

| Item | Figure | Tax year | Source |
|---|---|---|---|
| Income tax, single person | 20% on the first EUR 44,000, 40% on the balance | 2026 | [Revenue: tax rates, bands and reliefs](https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/tax-relief-charts/index.aspx) |
| Single person tax credit / Employee (PAYE) tax credit | EUR 2,000 each | 2026 | [Revenue: tax rates, bands and reliefs](https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/tax-relief-charts/index.aspx) |
| Non-resident tax credits | Section 1032 distinguishes eligible citizenship/other categories for proportionate relief from residence in another EU Member State or the UK for the 75%-of-worldwide-income full-relief test. The eligible proportion is Irish-source income / total income. Revenue’s treaty-citizen guidance allows full credits for Irish-only income and a portion where foreign income also exists. Establish the statutory/treaty category; do not deny a specific Irish-citizen or health-related exception from an “other non-residents” label | 2026 | [Revenue: non-residents](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/non-residents.aspx); [TDM 45-01-01](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-45/45-01-01.pdf) |
| Ordinarily resident, not resident: other foreign income limit | EUR 3,810 (a cliff: above it, all of it is taxable) | 2026 | [Revenue: ordinarily resident](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx) |
| SARP relief | 30% of employment income between the lower threshold and EUR 1,000,000 is disregarded for income tax | Arrivals 2021 to 2030 (this skill does not cover earlier arrivals) | [Finance Act 2025, section 23](https://www.irishstatutebook.ie/2025/en/act/pub/0018/sec0023.html); [TDM Part 34-00-10](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-10.pdf) |
| SARP lower threshold ("B") and minimum annualised relevant income for each year of claim | EUR 125,000 for 2026 to 2030 arrivals; EUR 100,000 for 2023 to 2025 arrivals; EUR 75,000 for 2021 and 2022 arrivals. In the year of arrival or departure, B is reduced in proportion to the months employed | By year of arrival | [Finance Act 2025, section 23](https://www.irishstatutebook.ie/2025/en/act/pub/0018/sec0023.html); [TDM Part 34-00-10](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-10.pdf), paragraphs 7 and 11 |
| SARP minimum base salary in the year of arrival | Annualised EUR 125,000, excluding bonuses, commissions, benefits and share-based pay | Arrivals 2026 to 2030 only | [Finance Act 2025, section 23](https://www.irishstatutebook.ie/2025/en/act/pub/0018/sec0023.html) (new section 825C(2AB)(d)) |
| SARP school fees paid tax-free | Up to EUR 5,000 per child per year, paid to a qualifying approved Irish primary/post-primary school in a year of SARP entitlement | 2026 | [TDM Part 34-00-10](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-10.pdf) |
| CGT rate, most gains | 33% for disposals to 6 October 2026; 31% for disposals from 7 October 2026 (development land stays at 33%). The 31% has statutory effect under Financial Resolution No. 3, subject to the Provisional Collection of Taxes Act’s cessation rules. Last completed Act-status evidence retained here is dated 27 November 2026; no fresh Bill 98 enactment conclusion or automatic 33% fallback is supplied. Resolve any later unsettled operative status before use | 2026 | [Revenue: how to calculate CGT](https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/how-to-calculate-cgt.aspx); [Dáil debate, 6 October 2026, Financial Resolution No. 3](https://data.oireachtas.ie/akn/ie/debateRecord/dail/2026-10-06/debate/mul@/main.xml); [Oireachtas: Finance (No. 2) Bill 2026](https://www.oireachtas.ie/en/bills/bill/2026/98/) |
| CGT annual personal exemption | EUR 1,270 | 2026 | [Revenue: how to calculate CGT](https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/how-to-calculate-cgt.aspx) |
| Company exit tax (section 627) | 12.5%; the general CGT rate (see the row above) if the exit is part of a transaction to dispose of the asset and its purpose is to get the lower rate | Events from 10 October 2018 | [TDM Part 20-02-01](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-20/20-02-01.pdf); [Revenue: exit tax](https://www.revenue.ie/en/companies-and-charities/anti-beps-measures/exit-tax-provisions.aspx) |
| Temporary non-resident CGT (section 29A) | Shareholdings of 5% or more of a company's issued share capital, or worth more than EUR 500,000; non-residence of 5 years of assessment or less | 2026 | [TDM Part 02-03-02](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-03-02.pdf) |
| Dividend withholding tax (DWT) | 25% | 2026 | [Revenue: DWT](https://www.revenue.ie/en/companies-and-charities/dividend-withholding-tax/index.aspx) |
| Yearly interest (section 246) | Standard rate of income tax (20% for 2026) | 2026 | [TDM Part 08-03-06](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-08/08-03-06.pdf) |
| Patent royalties (section 238) | Standard rate of income tax (20% for 2026) | 2026 | [TDM Part 08-03-06](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-08/08-03-06.pdf) |
| Rent paid to a non-resident landlord (section 1041) | 20% | 2026 | [TDM Part 45-01-04a](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-45/45-01-04a.pdf) |

**Ordinary non-resident income-tax band:** an ordinary individual with Irish income within the income-tax charge uses section 15's graduated bands for the applicable assessment category. Part 1 covers single persons, widowed persons without children and married persons or civil partners assessed as single: EUR 44,000 at 20%, then 40%. Section 1032 apportions qualifying personal credits, reliefs and deductions, rather than the rate band. Fiduciary or representative capacity, joint-assessment entitlement and a specific treaty outcome require their own applicable conditions. This rule is supported by [Revenue's Notes for Guidance Part 2, section 15, Finance Act 2025 edition](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part02.pdf#page=5), read 2 December 2026.

The company exit-tax charge below is not an automatic tax on an individual merely leaving Ireland. Section 29A can nevertheless charge a qualifying individual who becomes temporarily outside the Irish CGT charge and becomes taxable here again within its statutory five-year period. This is not a guarantee that every other individual asset or transaction is exempt on departure.

## The taxable base

**Resident and domiciled.** Taxed on worldwide income and gains.

**Resident, not domiciled.** Irish income and Irish employment income in full. Foreign investment income and gains on foreign assets only when remitted to Ireland. Employment income for duties done in Ireland is never on the remittance basis. See [ie-non-dom](ie-non-dom.md).

**Not resident.** What is taxed depends on ordinary residence and domicile ([Revenue: non-residents](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/non-residents.aspx)):

- Ordinarily resident and domiciled: worldwide income, except a trade/profession no part of which is carried on in Ireland, a non-public office or employment whose duties are all abroad apart from merely incidental duties, and other foreign income of EUR 3,810 or less in total. Above EUR 3,810 the full amount is taxable.
- Neither resident nor ordinarily resident, but domiciled: Irish-source income and duties here, with CGT on the specified Irish assets in section 29 rather than every asset described as “Irish”.
- Neither resident nor ordinarily resident and not domiciled: Irish-source income, duties here and gains on specified Irish assets (land/minerals/rights, relevant unquoted asset-rich shares, branch assets and designated-area rights). Ordinary residence without residence does not itself remove a qualifying non-dom’s remittance treatment; read [ie-non-dom](ie-non-dom.md).

**SARP conditions (section 825C TCA 1997)** ([TDM Part 34-00-10](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-10.pdf); [Revenue: conditions](https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/income-and-employment/special-assignee-relief-programme/what-are-the-conditions-to-qualify.aspx)):

- The scheme began in 2012; this Guide covers 2021–2030 arrivals. Arrival must be at the request of a relevant employer to work for it or a qualifying associated company in Ireland. The employer must be incorporated and tax resident in a country with an Irish DTA or Tax Information Exchange Agreement; the statutory control test determines association. No extension beyond 2030 is assumed.
- Was a full-time employee of that relevant employer and actually exercised duties abroad throughout the six months immediately before arrival. Prior Irish visits/work and a pre-arrival Irish-company contract have distinct conditions. Do not infer compliance from “worked for the group”. An exceptional pre-arrival arrangement whose conditions are unestablished is not usable for a claim. Check this point with one of our partner accountants.
- Performs duties in Ireland for at least 12 consecutive months from first exercising those duties. A month spent working wholly abroad in that period can defeat the condition; advance certification does not preserve relief if the actual condition fails.
- Not resident in Ireland in the five tax years before the year of arrival, and resident for each year the relief is claimed.
- For 2026–2030 arrivals, annualised base-salary entitlement of at least EUR 125,000 in the arrival year. “Relevant income” for the minimum-income tests excludes benefits/perquisites, bonus/commission, termination payments, shares/share remuneration and restrictive-covenant payments. The annual relevant-income threshold remains cohort-specific (EUR 75,000 / 100,000 / 125,000 as above), distinct from the 2026 arrival-year eligibility floor.
- For arrivals from 2023, obtain a PPSN before the applicable certification deadline and comply with the employer’s Regulation 17(2) PAYE commencement/registration obligations. A late SARP certificate does not excuse a separate registration failure.
- For the relief calculation, A is employment income taxable in Ireland, net of qualifying superannuation contributions and excluding expenses, treaty-exempt income and the employment income on which foreign-tax relief is due. Bonuses, benefits and share pay can be included in A although excluded from the minimum-income test. Cap A at EUR 1,000,000 before subtracting B; do not use gross package value without these adjustments.
- In the year of arrival or departure, the lower threshold is reduced in proportion to the months employed in that year (TDM Part 34-00-10, paragraph 11).
- Relief runs for up to five consecutive years from the first year of entitlement.
- The relief is from income tax only. USC and PRSI are charged on the full salary, unless PRSI is relieved under an EU Regulation or a bilateral agreement.
- SARP cannot be combined with the remittance basis for that employment income, the Foreign Earnings Deduction or Transborder Workers' Relief.
- In a year of SARP entitlement, reasonable costs of one family return trip qualify only to the specified prior-residence, initial-employment-residence or nationality destinations. School fees up to EUR 5,000 per child qualify only when paid to an approved Irish primary/post-primary school. These qualifying payments/reimbursements are free of IT, USC and PRSI, not every family journey or school payment. Research and Development Relief under section 472D is also incompatible.

**Company exit tax (sections 627 to 629 TCA 1997).** A deemed disposal at market value arises when a company moves assets from an Irish branch abroad, moves the branch's business abroad, or an Irish-resident company moves its residence abroad. Distinguish assets on which Ireland retains taxing rights (including specified land/mineral assets and relevant unquoted asset-rich shares) from the separate exclusion for assets continuing in an Irish permanent establishment’s trade. Qualifying temporary financing/collateral/prudential/liquidity transfers require return within 12 months. **Exemption source hold:** Revenue’s company-residency page separately states an EU/treaty-country-control exception, while the modern exit-tax page/manual give a different exclusion scheme. That conflict has not been resolved against the operative statute here. Do not decide the exit charge from shareholder residence or assume that exception away. Check this point with one of our partner accountants. Normal CGT valuation and loss rules apply, including capital-allowance restrictions on losses and section 620A priority where both charges arise. ([TDM Part 20-02-01](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-20/20-02-01.pdf))

**Temporary non-residents (section 29A TCA 1997).** An Irish-domiciled individual who leaves, is not taxable in Ireland for five years of assessment or less, and disposes of a qualifying shareholding while away, is treated as having disposed of it on the last day of the last year of residence. Since Finance Act 2014, the market value used is the value on the day of the actual disposal. ([TDM Part 02-03-02](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-03-02.pdf))

## Deadlines and filing

- **Income tax return (Form 11):** 31 October after the tax year. For the 2025 return, the date is extended to 18 November 2026 where the person both pays and files through ROS. ([Revenue: pay and file](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx))
- **SARP:** the employer certifies the employee on Form SARP 1A within 90 days of arrival. For arrivals from 1 January 2026, a late certification within 180 days is accepted, but then the first year is lost and relief runs for the next four years. A SARP claimant is a chargeable person and must file annual Form 11. The employer’s separate SARP Annual Return is due by 30 June after the tax year from 2026 onwards, rather than the former 23 February deadline. ([TDM Part 34-00-10](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-10.pdf))
- **Split-year treatment:** claimed in the income tax return for the year of arrival or departure, or through the in-year myAccount application with dates, intended duration and supporting documents where the benefit is wanted during the year.
- **Election to be resident in the year of arrival:** in writing to Revenue.
- **PAYE Exclusion Order (section 984 TCA 1997):** the employer applies through the online portal on ROS or myAccount. ([TDM Part 42-04-01](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-42/42-04-01.pdf))
- **Company exit tax:** use the section 629 specified date measured from the exit event: for CT, the end of nine months beginning immediately after the event, no later than day 23 of that ending month; subsequent instalments are due on its anniversaries. Do not substitute nine months after the accounting-period end. Elect electronically for five equal instalments for a qualifying EU transfer or EEA transfer with the required equivalent recovery-assistance agreement. Annual statements are due within 21 days after each of the five calendar years following the exit. A recovery guarantee may be required where the statutory non-recovery conditions apply. ([TDM Part 20-02-01](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-20/20-02-01.pdf))
- **DWT:** return and payment by day 14 of the month after the month the dividend is paid. ([Revenue: DWT payment and filing](https://www.revenue.ie/en/companies-and-charities/dividend-withholding-tax/payment-and-filing-a-return.aspx))
- **Non-resident landlord withholding:** the direct-paying tenant deducts and remits 20% of gross rent (excluding VAT) and makes the required Rental Notification. A collection agent operating that withholding/remittance/information system relieves the tenant from duplicating it. An agent can instead elect to remain chargeable, formally register and file/self-assess/pay under the alternative agent procedure; not every collection agent invariably operates NLWT. Establish the landlord’s own annual Form 11/CT1 obligations. ([TDM Part 45-01-04a](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-45/45-01-04a.pdf))

## Penalties and interest

- **Late income tax return:** a surcharge on the statutory return-liability base (not simply the balance after preliminary tax), subject to allowed source-tax credits and director-specific restrictions: 5% of the tax due, up to EUR 12,695, if filed within two months of the deadline; 10%, up to EUR 63,485, after that. ([Revenue: pay and file](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx))
- **Late income tax, corporation tax and CGT:** interest at 0.0219% a day (section 1080 TCA 1997), for each day or part of a day the tax is unpaid. ([Revenue: guidelines for charging interest on late payment](https://www.revenue.ie/en/tax-professionals/tdm/collection/debt-management/Guidelines-for-charging-interest-on-late-payment-20240715074235.pdf), paragraph 4.2; [Revenue: CT payment and filing](https://www.revenue.ie/en/companies-and-charities/corporation-tax-for-companies/corporation-tax-payment-and-filing/payment-and-filing.aspx))
- **Deferred exit tax:** simple interest on tax outstanding, payable at the same time as the tax. The applicable deferral-interest rate has not been established here; do not calculate it using the ordinary late-payment rate by default. Check this point with one of our partner accountants. The rest of the tax and interest falls due at once if the assets are sold, the assets or the company move to a country outside the EU and qualifying EEA states, the company becomes insolvent or goes into liquidation, or an instalment is missed and not paid within 12 months. ([TDM Part 20-02-01](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-20/20-02-01.pdf))
- **SARP:** an employer who misses the 90-day certification deadline costs the employee the relief (arrivals to 2025). For arrivals from 2026, certification between 90 and 180 days costs the first year; after 180 days the relief is lost.

## Cross-border points

**Treaty tie-breaker.** Where a person is resident in Ireland and in a treaty country, the treaty decides. The familiar permanent-home / centre-of-vital-interests / habitual-abode / nationality sequence is only a model illustration here, not a conclusion under every treaty; unresolved cases may also require competent-authority agreement. Do not decide a client’s residence without the actual treaty article. Check this point with one of our partner accountants. For companies, section 23A follows the actual treaty result; moving board meetings or central management alone does not establish that result.

**Double tax relief.** Apply treaty and Schedule 24 conditions and the same-income Irish-tax cap; there is no universal individual non-treaty credit. Read the supported method and specific holds in [ie-foreign-tax-and-withholding](ie-foreign-tax-and-withholding.md). Under SARP, employment income that gets a foreign tax credit is taken out of the income the 30% applies to (TDM Part 34-00-10, paragraph 8).

**Non-resident employees and the PAYE Exclusion Order.** An Irish employer ordinarily operates PAYE unless an applicable release or Revenue Exclusion Order applies. Revenue’s separate practice for qualifying non-residents recruited abroad, performing all duties abroad, outside the Irish charge and not directors can release the employer without an Order; records must be kept. One can issue where the employee is not resident for the year and works wholly outside Ireland. Duties here on fewer than 30 days in a tax year count as incidental and are ignored. In a departure year, the order can run from the departure date with split-year treatment. The order relieves income tax and USC only. PRSI may still be due. For an Irish-company directorship, location of duties or non-residence does not itself remove the Irish public-office charge; establish treaty relief before treating an Order as available. Public-sector and mixed-duty employments also need their own conditions. ([TDM Part 42-04-01](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-42/42-04-01.pdf))

**Dividends paid abroad.** DWT at 25% does not apply to a non-resident who files a declaration: individuals neither resident nor ordinarily resident in Ireland who are resident in an EU state or in a country with which Ireland has a tax treaty in force or signed (the section 172A/172D relevant-territory and declaration conditions must be established) (Form V2A, certified by their tax authority), companies resident there and not controlled from Ireland (Form V2B), and some 75% subsidiaries of listed companies. These are qualifying routes, not automatic relief for every non-resident. Listed-company classes can include qualifying Irish/recognised/approved exchanges and aggregated ownership; control and current declaration conditions still matter. The exemption runs to 31 December of the fifth year following its issue year, with renewal and continuing eligibility required. ([Revenue: DWT exemptions for non-residents](https://www.revenue.ie/en/companies-and-charities/dividend-withholding-tax/exemptions-for-non-residents.aspx); [Notes for Guidance, Part 6, section 172A](https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part06.pdf))

**Interest and royalties paid abroad.** Start with yearly-interest/patent-royalty withholding at 20%. Section 246(3) exemptions have distinct conditions; the section 246(3)(d) prior-approval exception means “no approval ever” is wrong. For the main company-business interest route, establish qualifying recipient foreign-company residence/general foreign-interest taxation or treaty exemption and the Irish-branch exclusion. Section 242A royalty relief requires company trade/business, qualifying nonresident corporate residence/general foreign-royalty taxation, bona fide commercial reasons, no avoidance scheme and no Irish-branch connection. The associated-EU Directive route has company/beneficial-owner, tax, two-year/25%-voting association and other statutory conditions. Treaty relief requires actual entitlement and the appropriate at-source procedure. Defensive measures disapply particular exemptions only to the extent their associated-entity, specified-territory and payment provisions apply; not every zero-tax recipient automatically suffers 20%. Read [ie-foreign-tax-and-withholding](ie-foreign-tax-and-withholding.md) for the proved conditions and separate China hold. ([TDM Part 08-03-06](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-08/08-03-06.pdf))

**EU social security.** According to current Commission guidance, ordinary EU cross-border commuters are covered by the work country’s single social-security system. For an ordinary posting to another EU country, a PD A1 proves continued home-country coverage for a maximum 24 months. An extension requires agreement of the competent home/host authorities; it is not automatic. For multi-state work, a substantial activity in the residence country means at least 25% of working time and/or income; self-employed turnover/services can also matter. Establish the activity and residence facts before using this indicator. ([European Commission: country coverage](https://europa.eu/youreurope/citizens/work/social-security-and-benefits/country-coverage/index_en.htm))

**Social-security source hold: not usable for a coverage decision or filing:** the original EEA/Switzerland/UK extension of that EU summary, Ireland’s current EUW1 application route, and the original bilateral posting periods have not been established by complete operative quotations here. The original periods are retained as unverified destinations: Australia 4 years; Canada 2; Japan 5; New Zealand 2; Korea 5; Quebec 2; UK 3; USA 5. Do not select continued Irish PRSI or cease foreign contributions from those figures. Check this point with one of our partner accountants. The cited [DSP working-abroad unit](https://www.gov.ie/en/department-of-social-protection/publications/operational-guidelines-prsi-for-those-working-abroad-and-the-special-prsi-collection-system/) returned an actual access denial during the coordinated investigation; it is not retried. Class S PRSI remains in [ie-prsi-class-s](ie-prsi-class-s.md), and the detailed cross-border destination is [ie-prsi-cross-border](ie-prsi-cross-border.md).

**Other skills.** The company side of migration, Pillar Two and the participation exemption are in [ie-corporation-tax](ie-corporation-tax.md). CGT on Irish assets of non-residents is in [ie-cgt](ie-cgt.md). Gifts and inheritances with a foreign element are in [ie-cat](ie-cat.md).

## Worked examples

### Example 1: an assignee moves to Dublin in 2026 under SARP

Anna has worked for a US group for three years. It sends her to its Irish subsidiary on 1 February 2026 for three years. She has never been resident in Ireland. Her annual base salary is EUR 240,000, so she earns EUR 220,000 from the Irish employment in the 11 months from February to December 2026, with no bonus or pension contribution. She is single. The employer certifies Form SARP 1A within 90 days. The worksheet additionally assumes a qualifying employer/associated-company relationship, full-time foreign duties in the preceding six months, PPSN/PAYE compliance, duties here in each required consecutive month, full personal/Employee credit entitlement, and no foreign-credit or treaty-exempt amount reducing A. These are explicit entitlement assumptions, not facts inferred solely from group employment or salary.

- Assuming the assignment is actually spent in Ireland for more than 183 counted days in 2026 and the other conditions hold, she is resident and qualifies for SARP. Her annual base salary is above EUR 125,000.
- She is employed for 11 months of 2026, so the lower threshold is reduced: 125,000 times 11/12 = EUR 114,583.33 (TDM Part 34-00-10, paragraph 11).
- Specified amount: (220,000 minus 114,583.33) times 30% = EUR 31,625. This is disregarded for income tax.
- Taxable for income tax: 220,000 minus 31,625 = EUR 188,375.
- Tax: 20% of 44,000 = 8,800. 40% of 144,375 = 57,750. Total 66,550.
- Less the single person and employee credits of EUR 2,000 each: income tax EUR 62,550.
- Without SARP the income tax would be EUR 75,200, so SARP saves EUR 12,650 (40% of the 31,625).
- SARP does not reduce the EUR 220,000 base for USC or any applicable Irish PRSI. Establish PRSI coverage separately before charging it (see [ie-usc](ie-usc.md) and [ie-payroll](ie-payroll.md)); neither charge is computed here.
- Her January salary for duties abroad is excluded only if arrival split-year conditions are met, including actual 2027 residence for an out-of-year claim (or the applicable satisfied in-year route). A planned three-year assignment alone does not establish that condition. Qualifying split-year treatment is claimed in her 2026 return and does not exempt other foreign investment income.

```oa-check
name: SARP 2026 arrival on 1 February, annual salary EUR 240,000, single
inputs:
  irish_income: 220000
  lower_threshold: 125000
  months: 11
  upper_threshold: 1000000
  band: 44000
  credits: 4000
steps:
  - threshold_apportioned: lower_threshold * months / 12
  - specified_amount: (min(irish_income, upper_threshold) - threshold_apportioned) * 0.30
  - taxable: irish_income - specified_amount
  - tax_with_sarp: band * 0.20 + (taxable - band) * 0.40 - credits
  - tax_without_sarp: band * 0.20 + (irish_income - band) * 0.40 - credits
  - saving: tax_without_sarp - tax_with_sarp
expected:
  threshold_apportioned: 114583.33
  specified_amount: 31625.00
  taxable: 188375.00
  tax_with_sarp: 62550.00
  tax_without_sarp: 75200.00
  saving: 12650.00
```

### Example 2: an Irish company moves its residence to the Netherlands

An Irish-resident trading company moves its central management to the Netherlands and becomes Dutch resident under the treaty. On the day before it ceases to be resident it holds software and a brand. The deemed disposal at market value gives a gain of EUR 1,900,000 on one asset and a loss of EUR 400,000 on another, a net gain of EUR 1,500,000 (figures adapted from Example 1 in TDM Part 20-02-01, where the same net gain arises on a branch transfer). No anti-avoidance purpose applies, so the rate is 12.5%. The worksheet assumes that Dutch treaty residence/cessation of Irish residence are established, Ireland loses the relevant taxing rights, the assets do not remain in an Irish permanent establishment, the EUR 400,000 is an allowable tax loss after any capital-allowance restriction, no competing prior exit charge applies, and the deferral election is valid. The source conflict over the shareholder-control exemption must also be resolved before treating this conditional worksheet as the company’s actual tax liability.

- Exit tax: 1,500,000 times 12.5% = EUR 187,500.
- The assets go to an EU state, so the company can elect in its return to pay in five equal instalments: EUR 37,500 a year, the first due on the section 629 specified date measured from the exit event (not the ordinary accounting-period-end CT deadline), plus simple interest on the deferred tax.
- It files an annual statement within 21 days of the end of each of the next five calendar years. If it sells the assets, moves them or itself outside the EU and qualifying EEA states, becomes insolvent, or misses an instalment for more than 12 months, the rest falls due at once.

```oa-check
name: Company migration, net gain EUR 1,500,000, 12.5% exit tax over five instalments
inputs:
  gain_software: 1900000
  loss_brand: 400000
  rate: 0.125
  instalments: 5
steps:
  - net_gain: gain_software - loss_brand
  - exit_tax: net_gain * rate
  - instalment: exit_tax / instalments
expected:
  net_gain: 1500000.00
  exit_tax: 187500.00
  instalment: 37500.00
```

## Ask the client first

1. Dates in and out of Ireland in this tax year and the last one, counting any part of a day.
2. Domicile of origin, citizenship, and whether they have ever been resident or ordinarily resident in Ireland (the last five years matter for SARP; the last three for ordinary residence).
3. For an employee: who employs them, how long they worked for that group abroad, the base salary, and whether the employer will certify SARP within 90 days of arrival.
4. Where the duties are done, and how many days are worked in Ireland after leaving (fewer than 30 counts as incidental).
5. For a company: where it is incorporated, where the board meets and decides, and whether it plans to move assets, a branch or its residence abroad.
6. For someone leaving: whether they hold 5% or more of a company, or shares worth more than EUR 500,000, and whether they may come back within five years.

## Sources

The source rows retain the original investigation’s 14 November 2026 dates. Targeted missing-clause reads were completed on 1 December, with applicable completed Irish proof reused once. The full ordinary individual population, tables and qualifications in Revenue's section 15 guidance were read on 2 December to settle the ordinary non-resident band rule; this does not certify the whole statutory amendment chain. This does not claim a new full read of every Act or fresh Bill 98 status. Denied Finance Act 2025 section 23 and Finance Act 2018 section 32 routes were not read or retried; healthy independent Revenue guidance supports its own stated rules.

| Source | What was read | URL | Read on |
|---|---|---|---|
| Taxes Consolidation Act 1997 | Read for sections 23A, 29, 29A, 71, 238, 242A, 246, 627 to 629, 819, 820, 822, 825C, 984, 1041 | https://www.irishstatutebook.ie/eli/1997/act/39/enacted/en/html | 2026-11-14 |
| Revenue, resident for tax purposes | Read for the 183 and 280 day tests | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx | 2026-11-14 |
| Revenue, ordinarily resident | Read for ordinary residence and EUR 3,810 | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx | 2026-11-14 |
| Revenue, non-residents and tax credits | Read for the tax credits of non-residents (75% rule) | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/non-residents.aspx | 2026-11-14 |
| Revenue, split-year treatment, arrival | Read for split-year relief on arrival | https://www.revenue.ie/en/life-events-and-personal-circumstances/moving-to-or-from-ireland/moving-or-returning-to-ireland/split-year-treatment-in-your-year-of-arrival.aspx | 2026-11-14 |
| Revenue, split-year treatment, departure | Read for split-year relief on departure | https://www.revenue.ie/en/life-events-and-personal-circumstances/moving-to-or-from-ireland/leaving-ireland/split-year-treatment-in-your-year-of-departure.aspx | 2026-11-14 |
| TDM Part 34-00-01, residence | Read for last updated February 2025 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-01.pdf | 2026-11-14 |
| TDM Part 34-00-11, split year residence | Read for reviewed September 2025 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-11.pdf | 2026-11-14 |
| Finance Act 2025, section 23 | Read for amends section 825C for 2026 to 2030 arrivals | https://www.irishstatutebook.ie/2025/en/act/pub/0018/sec0023.html | 2026-11-14 |
| TDM Part 34-00-10, SARP | Read for last updated March 2026 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-10.pdf | 2026-11-14 |
| Revenue, SARP conditions | Read for the SARP conditions | https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/income-and-employment/special-assignee-relief-programme/what-are-the-conditions-to-qualify.aspx | 2026-11-14 |
| Revenue, tax rates, bands and reliefs | Read for the 2026 band of EUR 44,000 and the EUR 2,000 credits | https://www.revenue.ie/en/personal-tax-credits-reliefs-and-exemptions/tax-relief-charts/index.aspx | 2026-11-14 |
| Revenue, how to calculate CGT | Read for the 31% and 33% CGT rates and the EUR 1,270 exemption | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/how-to-calculate-cgt.aspx | 2026-11-14 |
| Dáil Éireann debate, 6 October 2026, Financial Resolution No. 3 (Capital Gains Tax), carried 95 to 64 | Read for the resolution setting CGT at 31% from 7 October 2026, carried 95 to 64 | https://data.oireachtas.ie/akn/ie/debateRecord/dail/2026-10-06/debate/mul@/main.xml | 2026-11-14 |
| Finance (No. 2) Bill 2026, Bill 98 of 2026, section 36, Dáil First Stage 19 October 2026 | Read for section 36 and the Bill stage (Committee Stage, not enacted on 14 Nov 2026) | https://www.oireachtas.ie/en/bills/bill/2026/98/ | 2026-11-14 |
| Provisional Collection of Taxes Act 1927, section 4 | Read for section 4 (provisional statutory effect of a financial resolution) | https://www.irishstatutebook.ie/eli/1927/act/7/enacted/en/print.html | 2026-11-14 |
| Revenue, Notes for Guidance TCA 1997, Finance Act 2025 edition, Part 6, section 172A | Read for section 172A (DWT) in Part 6 | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part06.pdf | 2026-11-14 |
| TDM Part 02-02-03, company residence | Read for last reviewed May 2026 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-02-03.pdf | 2026-11-14 |
| Revenue, company residency rules | Read for company residence | https://www.revenue.ie/en/companies-and-charities/corporation-tax-for-companies/corporation-tax/company-residency-rules.aspx | 2026-11-14 |
| TDM Part 02-03-02, temporary non-residents | Read for last reviewed December 2024 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-03-02.pdf | 2026-11-14 |
| TDM Part 20-02-01, exit tax | Read for last reviewed October 2025 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-20/20-02-01.pdf | 2026-11-14 |
| Revenue, exit tax provisions | Read for company exit tax | https://www.revenue.ie/en/companies-and-charities/anti-beps-measures/exit-tax-provisions.aspx | 2026-11-14 |
| Revenue, DWT | Read for DWT at 25% | https://www.revenue.ie/en/companies-and-charities/dividend-withholding-tax/index.aspx | 2026-11-14 |
| Revenue, DWT exemptions for non-residents | Read for the tax credits of non-residents (75% rule) | https://www.revenue.ie/en/companies-and-charities/dividend-withholding-tax/exemptions-for-non-residents.aspx | 2026-11-14 |
| Revenue, DWT payment and filing | Read for DWT payment and returns | https://www.revenue.ie/en/companies-and-charities/dividend-withholding-tax/payment-and-filing-a-return.aspx | 2026-11-14 |
| TDM Part 08-03-06, interest and royalties withholding | Read for last reviewed May 2026 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-08/08-03-06.pdf | 2026-11-14 |
| TDM Part 45-01-04a, non-resident landlord withholding tax | Read for updated October 2025 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-45/45-01-04a.pdf | 2026-11-14 |
| TDM Part 42-04-01, PAYE Exclusion Order | Read for last updated July 2026 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-42/42-04-01.pdf | 2026-11-14 |
| Revenue, pay and file | Read for pay and file dates | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx | 2026-11-14 |
| Revenue, guidelines for charging interest on late payment | Read for updated July 2024 | https://www.revenue.ie/en/tax-professionals/tdm/collection/debt-management/Guidelines-for-charging-interest-on-late-payment-20240715074235.pdf | 2026-11-14 |
| Revenue, CT payment and filing | Read for CT payment and filing | https://www.revenue.ie/en/companies-and-charities/corporation-tax-for-companies/corporation-tax-payment-and-filing/payment-and-filing.aspx | 2026-11-14 |
| Department of Social Protection, PRSI for those working abroad | Read for updated 7 January 2026 | https://www.gov.ie/en/department-of-social-protection/publications/operational-guidelines-prsi-for-those-working-abroad-and-the-special-prsi-collection-system/ | 2026-11-14 |

| Revenue, Notes for Guidance TCA 1997 Part 2, Finance Act 2025 edition (December 2025), section 15 | Full ordinary individual population, tables and qualifications; no fiduciary/representative, joint-assessment or treaty adjudication | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part02.pdf#page=5 | 2026-12-02 |
| Revenue, nonresident credits, current section 1032 guidance (completed applicable sibling quotation reused) | EU/UK residence 75% test versus proportionate citizenship/other categories | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-45/45-01-01.pdf | 2026-12-01 |
| European Commission, current EU country-coverage guidance (completed applicable sibling quotation reused) | Ordinary EU PD A1 maximum 24 months, agreed extension and substantial multi-state activity | https://europa.eu/youreurope/citizens/work/social-security-and-benefits/country-coverage/index_en.htm | 2026-12-01 |


Not yet confirmed: the shareholder-control exit-exemption conflict, non-EU coverage/application and eight bilateral posting-period source holds above remain Open; do not use them to determine contributions or file. The numerical deferred-exit interest rate and a client-specific treaty tie-breaker result are not usable from this hub. Check this point with one of our partner accountants. Current Bill 98 enactment status is not freshly established; the retained 27 November evidence must not be relabelled as a 1 December Act-status check. Any later unresolved operative-rate outcome needs that status resolved before use. The original 2026 bands and credits are not substituted with announced 2027 amounts.
