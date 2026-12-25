---
name: ae-tax-overview
description: "Source-cited draft: tax overview for United Arab Emirates (tax year 2026): rates, thresholds and rules with primary-source citations. Unverified; pending local-accountant review."
version: 2.2
jurisdiction: AE
tax_year: 2026
last_updated: 2026-12-24
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
type: situation-rules
---

# UAE tax system overview for 2026: Corporate Tax, VAT, excise tax, top-up tax, no personal income tax, tax residency and registration

Tax year 2026. This skill gives the whole picture of federal tax in the United Arab Emirates for 2026 and sends each detailed question to the skill that answers it. For Corporate Tax, "2026" means tax periods (financial years) running in 2026, for most businesses 1 January to 31 December 2026. For VAT and excise tax, it means the monthly or quarterly tax periods that fall in 2026. The rules were first compiled from the law as published on tax.gov.ae and mof.gov.ae on 25 September 2026. The December 2026 changes to e-invoicing, cash payments and the top-up tax, and the research credit rates, were read on 24 December 2026. Check both sites for later amendments. A short dated section covers returns for 2025 that are being filed now.

## Scope and who this is for

Sources for this section: [Ministry of Finance: Tax](https://mof.gov.ae/en/public-finance/tax/); [Ministry of Finance: Corporate Tax](https://mof.gov.ae/en/public-finance/tax/corporate-tax/).

This skill is for anyone who needs to know which UAE taxes apply to a person or a business, and roughly how: a founder, a freelancer, an employee moving to the UAE, a foreign group with a UAE subsidiary, or an accountant triaging a new client. It gives the key rule, the key figure and the official source for each tax, then routes the detailed work.

The currency is the UAE dirham (AED). Federal taxes are administered by the Federal Tax Authority (FTA) through its online portal, EmaraTax. The Ministry of Finance writes the tax policy and legislation. This overview uses Ministry of Finance, FTA and official government materials, with the actual statutory population and operative conditions; a summary or link alone does not establish an individual result.

| Tax | Who it hits | Headline rule for 2026 | Detailed Guide |
| --- | --- | --- | --- |
| Corporate Tax | Companies and other juridical persons (including free zone companies); individuals whose business turnover is more than AED 1,000,000 in a calendar year; non-residents with a UAE permanent establishment or nexus | 0% on taxable income up to AED 375,000, 9% above; Small Business Relief; 0% on qualifying income of a Qualifying Free Zone Person | ae-corporate-tax |
| Domestic Minimum Top-up Tax | UAE constituent entities passing the group and exclusion tests below | 15% effective minimum, subject to the detailed computation | ae-corporate-tax (summary; refer out) |
| VAT | Businesses whose taxable supplies and imports pass the registration threshold; consumers bear it in the price | Standard rate 5%; mandatory registration above AED 375,000 | uae-vat |
| Excise tax | Importers, producers and stockpilers of excise goods, and anyone releasing them from a Designated Zone | 100% on covered tobacco products, energy drinks and e-smoking products; sweetened drinks taxed per litre by sugar content | This skill (summary; refer out) |
| Personal income tax | Nobody | None. Wages and personal investment income are not taxed | ae-income-tax |
| Payroll taxes | Nobody for tax | No income tax to withhold from wages; pension and social contributions sit outside the FTA's taxes | ae-payroll-social |

Setting up a business, choosing a free zone or the mainland, and the order of registrations are covered in **ae-company-formation**.

This skill does not cover Emirate-level fees and charges, customs duty, the detailed top-up tax computation, the detailed excise computation, or any other country's tax on a UAE resident.

**Use the applicable branch, not the headline alone.** Statutory exemptions, residence, period, transaction classification and actual registration evidence control each result. A missing input produces an unresolved draft, not an assumed exemption or registration duty.

**Not settled here:** the product definitions in the 2026 excise minimum-price decision, the deadline to register for the top-up tax, the detailed status of a Qualifying Free Zone Person, exceptional VAT supplies and input tax, and treaty outcomes. Check this point with one of our partner accountants.

## Ask the client first

- **Is the client an individual or a business, and what kind?** A company (mainland LLC, free zone company, branch of a foreign company) is inside Corporate Tax from the first dirham, unless a statutory exemption applies or a foreign company has no UAE residence, permanent establishment or nexus. The AED 1,000,000 turnover test is for individuals only. An individual is taxed only on business income, and only once business turnover is more than AED 1,000,000 in a calendar year. ([Cabinet Decision No. 49 of 2023](https://tax.gov.ae/DataFolder/Files/Legislation/05-06-2023/3/Cabinet%20Decision%20No.%2049%20of%202023%20-%20for%20publishing.pdf))
- **What income does the individual have?** Salary, freelance or consultancy fees, a sole establishment's sales, rent, dividends, interest, investment gains. Only business income counts. Wages do not. Personal investment and real estate income do not either, if no licence is used or needed and, for investments, it is not a commercial business.
- **What does the business sell, to whom, and how much?** Taxable supplies and imports in the last 12 months, and expected in the next 30 days, decide VAT registration. ([VAT Executive Regulation](https://tax.gov.ae/Datafolder/Files/Legislation/2026/Law-No-8-of-2017-and-its-amendments--09-2026.pdf))
- **Revenue in this and every earlier tax period.** Under the current relief, a previous-period revenue breach above AED 3,000,000 prevents election; a later fall does not cure it. ([Ministerial Decision No. 73 of 2023](https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/Ministerial%20Decision%20No.%2073%20of%202023%20-%20for%20publishing.pdf))
- **Free zone?** Which zone, what activities, who the customers are, and whether audited accounts exist.
- **Does the business import, make or store tobacco, energy drinks, sweetened drinks or e-smoking products?** Excise tax has no registration threshold.
- **Is the business part of a multinational group?** Ask for the group's consolidated revenue for the last four years (the top-up tax test).
- **Financial year end.** It sets the Corporate Tax deadline, 9 months after the period ends.
- **Registrations already held.** Corporate Tax, VAT and excise tax are separate registrations on EmaraTax. Ask for each Tax Registration Number (TRN) and its effective date.
- **Does the person need to prove UAE tax residence?** Ask which country, which treaty, and which 12-month period, and count days in the UAE.
- **Returns already filed or overdue**, especially 2025 Corporate Tax returns for years ending 31 December 2025 (due 30 September 2026).

## The method, step by step

1. **Sort the person.** Is this an individual with no business, an individual with a business, a UAE company (mainland or free zone), or a foreign company? Everything below depends on this answer.
2. **Individuals: separate business income from everything else.** Wages, personal investment income (dividends, interest, gains on investments held for the person's own account) and real estate investment income that is not conducted through a licence and does not need one are not business income, whatever the amount. Add up business turnover across all of the person's businesses for the calendar year. If it is more than AED 1,000,000, the person is in Corporate Tax; if not, there is no UAE Corporate Tax and no duty to register for it for that year. Another country may still tax the person. ([Cabinet Decision No. 49 of 2023](https://tax.gov.ae/DataFolder/Files/Legislation/05-06-2023/3/Cabinet%20Decision%20No.%2049%20of%202023%20-%20for%20publishing.pdf)) Detail: ae-income-tax.
3. **Companies: Corporate Tax applies from the first dirham,** including to free zone companies, unless the company is an exempt person. The individual turnover threshold does not apply. Test Small Business Relief (revenue of AED 3,000,000 or less in this and every earlier period) and, for a free zone company, Qualifying Free Zone Person status. Otherwise apply 0% up to AED 375,000 and 9% above ([Ministerial Decision No. 73 of 2023](https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/Ministerial%20Decision%20No.%2073%20of%202023%20-%20for%20publishing.pdf); [Cabinet Decision No. 116 of 2022](https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/Cabinet%20Decision%20No.%20116%20of%202022%20-%20for%20publishing.pdf)). Detail: ae-corporate-tax.
4. **Check the group.** Check whether the ultimate parent’s consolidated revenue was EUR 750 million or more in at least two of the four immediately preceding fiscal years. Adjust the threshold proportionately for a fiscal year of a different length from twelve months. Meeting this test triggers a review of the multinational group, UAE location, entity status and exclusions before determining any top-up tax ([Cabinet Decision No. 142 of 2024](https://tax.gov.ae/Datafolder/Files/Legislation/Cabinet-Decision-No-142-of-2024-on-Top-up-Tax-on-MNEs.pdf)). Refer the computation out.
5. **Test VAT separately.** VAT registration depends on taxable supplies and imports, not on profit and not on the Corporate Tax threshold. Register when supplies in the last 12 months exceeded AED 375,000, or are expected to within the next 30 days. Voluntary registration is possible above AED 187,500 ([VAT Executive Regulation, Articles 7 and 8](https://tax.gov.ae/Datafolder/Files/Legislation/2026/Law-No-8-of-2017-and-its-amendments--09-2026.pdf)). Detail: uae-vat.
6. **Test excise tax.** Anyone who imports, produces or stockpiles excise goods for business, or releases them from a Designated Zone, registers with no threshold, notifying the FTA within 30 days of the end of the month the activity starts. Occasional or non-business importers may be excepted and pay at import.
7. **Register on EmaraTax** for each tax that applies, by its own deadline. One registration does not cover another tax.
8. **If residence must be proved abroad,** apply the three residence tests and, if one is met, apply for a tax residency certificate on EmaraTax. Detail: ae-income-tax.
9. **Diarise the returns:** Corporate Tax within 9 months of the year end; VAT by the 28th day after each period; excise by the 15th day of the month after each period; top-up tax within 15 months of the end of the fiscal year, or 18 months for the first transition year.
10. **Refer** anything listed under "When to refuse or refer".

## The UAE's taxes in 2026: key rules and figures

### Corporate Tax ([Corporate Tax Law, consolidated](https://mof.gov.ae/wp-content/uploads/2026/01/Federal-Decree-Law-No.-47-of-2022-and-its-amendments-en-v13.1.26.pdf); [Cabinet Decision No. 116 of 2022](https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/Cabinet%20Decision%20No.%20116%20of%202022%20-%20for%20publishing.pdf))

Corporate Tax (Federal Decree-Law No. 47 of 2022) applies to financial years beginning on or after 1 June 2023. The tax period is the financial year: the Gregorian calendar year, or the 12-month period for which the business prepares financial statements (Article 57).

| Rule | 2026 position |
| --- | --- |
| Standard rates | 0% on the portion of taxable income not exceeding AED 375,000; 9% on taxable income above AED 375,000 (Article 3; Cabinet Decision No. 116 of 2022) |
| The AED 375,000 band | Once per Taxable Person per tax period, however many businesses it runs. Splitting a business to get more bands is treated as tax avoidance |
| Resident juridical person | Taxed on taxable income from the UAE and from outside the UAE (Article 12(1)) |
| Resident natural person | Taxed on income from the UAE or abroad only so far as it relates to their UAE business (Article 12(2)), and only when business turnover is more than AED 1,000,000 in the calendar year |
| Non-resident | Taxed on income attributable to a UAE permanent establishment or nexus. Other UAE-sourced income is subject to withholding tax at 0% (Article 45) |
| Exempt persons | Government entities, and on conditions: government-controlled entities, extractive businesses, qualifying public benefit entities, qualifying investment funds, pension and social security funds (refer) |
| Taxable income | Starts from accounting net profit, then adjusted for exempt income and non-deductible expenses |
| Research and development credit | For periods starting on or after 1 January 2026, a credit for qualifying research and development spending. See below |
| Top-up for large groups | The Cabinet can impose extra tax so a multinational group's effective rate reaches 15% (Article 3(3)); see the top-up tax section |

**Research and development tax credit** ([Cabinet Decision No. 215 of 2025](https://mof.gov.ae/wp-content/uploads/2026/03/Cabinet-Decision-No.-215-of-2025-on-Research-Development-Tax-Credit-en.pdf)):
- It applies to tax periods or fiscal years commencing on or after 1 January 2026.
- It is open to a company, including a free zone company, that is subject to Corporate Tax or top-up tax and carries on qualifying research and development in the UAE, and to a foreign company doing so through a UAE permanent establishment.
- A company that elects Small Business Relief cannot claim it. A Qualifying Free Zone Person must also either pay 9% Corporate Tax on taxable income derived from the research and development, or be subject to top-up tax, for the period of the spending (Article 3(2)).
- Pre-approval from the Emirates Research and Development Council is required, spending must be at least AED 500,000 for each project in the period, and the claim goes in with the tax return, with audited financial statements (Article 9).
- Rates for each period, each applied only to its own slice of qualifying spending ([Ministerial Decision No. 24 of 2026](https://mof.gov.ae/wp-content/uploads/2026/03/Ministerial-Decision-No.-24-of-2026-on-the-Implementation-of-Certain-Provisions-of-Cabinet-Decision-No.-215-of-2025-on-Research-Development-Tax-Credit-en.pdf), Article 2):

| Qualifying spending in the period | Average research and development staff needed | Credit rate | Source |
|---|---|---|---|
| First AED 1,000,000 | At least 2 | 15% | [Decision 24](https://mof.gov.ae/wp-content/uploads/2026/03/Ministerial-Decision-No.-24-of-2026-on-the-Implementation-of-Certain-Provisions-of-Cabinet-Decision-No.-215-of-2025-on-Research-Development-Tax-Credit-en.pdf) |
| Above AED 1,000,000, up to AED 2,000,000 | At least 6 | 35% | [Decision 24](https://mof.gov.ae/wp-content/uploads/2026/03/Ministerial-Decision-No.-24-of-2026-on-the-Implementation-of-Certain-Provisions-of-Cabinet-Decision-No.-215-of-2025-on-Research-Development-Tax-Credit-en.pdf) |
| Above AED 2,000,000, up to AED 5,000,000 | At least 14 | 50% | [Decision 24](https://mof.gov.ae/wp-content/uploads/2026/03/Ministerial-Decision-No.-24-of-2026-on-the-Implementation-of-Certain-Provisions-of-Cabinet-Decision-No.-215-of-2025-on-Research-Development-Tax-Credit-en.pdf) |

- Both the spending test and the staff test must be met. If one is not, the rate drops to the highest one for which both are met.
- The credit is non-refundable. Unused credit can be carried forward or transferred only on conditions (Articles 5 and 6).
- **Not against top-up tax once Decision 194 is in force.** Article 17 Bis (2) of [Cabinet Decision No. 194 of 2026](https://mof.gov.ae/wp-content/uploads/2026/12/Cabinet-Decision-No.-194-of-2026-on-the-Amendment-of-Certain-Provisions-of-Cabinet-Decision-No.-142-of-2024-EN.pdf) says a non-refundable Corporate Tax credit cannot be used against top-up tax and repeals any provision to the contrary. That overrides the use against top-up tax in Decision 24. For the start of Decision 194, see the top-up tax section.
- Refer pre-approval, staff counting and any claim to a specialist.

### Small Business Relief ([Ministerial Decision No. 73 of 2023](https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/Ministerial%20Decision%20No.%2073%20of%202023%20-%20for%20publishing.pdf); [Ministerial Decision No. 131 of 2026](https://mof.gov.ae/wp-content/uploads/2026/08/Ministerial-Decision-No.-131-of-2026-Amending-Certain-Provisions-of-Ministerial-Decision-No.-73-of-2023-on-Small-Business-Relief-for-the-Purposes-of-Federal-Decree-Law-No.-47-of-2022-EN.pdf))

- A resident Taxable Person may elect only if all relief conditions apply and arm’s-length revenue is no more than AED 3,000,000 in the relevant and every previous period. Test the excluded group/QFZP populations and artificial separation; the ceiling alone is not approval.
- It applies to tax periods starting on or after 1 June 2023 and ending on or before 31 December 2029. Ministerial Decision No. 131 of 2026 extended the end date from 31 December 2026.
- It is not automatic. The business must be registered and must elect in the return for each period.
- Not available to a Qualifying Free Zone Person, or to a constituent company of a multinational group with consolidated revenue of at least AED 3.15 billion.
- Relief-year losses and Net Interest Expenditure do not create carry-forwards; eligible earlier non-relief amounts are separate and only usable in a qualifying later non-relief period. Full conditions: ae-corporate-tax.

### Individuals in business ([Cabinet Decision No. 49 of 2023](https://tax.gov.ae/DataFolder/Files/Legislation/05-06-2023/3/Cabinet%20Decision%20No.%2049%20of%202023%20-%20for%20publishing.pdf))

- A natural person is subject to Corporate Tax only if total turnover from business in the UAE **exceeds** AED 1,000,000 in a Gregorian calendar year. Turnover of exactly AED 1,000,000 is not over the threshold.
- The AED 1,000,000 test is separate from the AED 3,000,000 Small Business Relief test. An individual above the first can still elect the relief if within the second.
- Wages, and personal investment income and real estate investment income that are not conducted through a licence and do not need one, are excluded from the test and are not taxed.

### Free zone companies ([Free Zone Persons bulletin](https://tax.gov.ae/Datafolder/Files/Pdf/2024/CT%20Bulletin/Basic%20Tax%20Information%20bulletin-%20Free%20Zone%20Person-English.pdf); [Ministerial Decision No. 229 of 2025](https://tax.gov.ae/Datafolder/Files/Pdf/2025/MD-No-229.pdf))

- A free zone company is a Taxable Person and must register and file like any other company.
- It is a Qualifying Free Zone Person (QFZP) only while it meets **all** the conditions: adequate substance in the free zone, qualifying income, audited financial statements, arm's length pricing and required documentation, no ordinary-rate election, and the actual de-minimis test. Non-qualifying revenue may not exceed 5% of total revenue or AED 5,000,000, whichever is lower. Some receipts are left out of both figures.
- A QFZP pays 0% on qualifying income and 9% on other taxable income, with **no** AED 375,000 band.
- Failure removes QFZP status from the start of the affected period and the next four; the ordinary rates then apply, including the AED 375,000 band. The extra procedures in Decision No. 6 of 2026 are not covered here. Check this point with one of our partner accountants.
- A free zone address alone does not give 0%. Income from mainland customers qualifies only if it comes from a listed Qualifying Activity (such as manufacturing, fund management or logistics), is income from Qualifying Intellectual Property, or falls within the de-minimis limit. Ordinary services sold to mainland businesses, such as consultancy, are therefore usually non-qualifying. Transactions with individuals are an Excluded Activity, with limited exceptions such as ships, aircraft leasing and regulated fund or wealth management. Detail: ae-corporate-tax; set-up: ae-company-formation.

### Domestic Minimum Top-up Tax ([Cabinet Decision No. 142 of 2024](https://tax.gov.ae/Datafolder/Files/Legislation/Cabinet-Decision-No-142-of-2024-on-Top-up-Tax-on-MNEs.pdf); [FTA Decision No. 12 of 2026](https://tax.gov.ae/Datafolder/Files/Pdf/2026/legislation/FTA%20Decision%20No.%2012%20of%202026%20on%20Registration%20and%20Deregistration%20Timelines%20-%2008%202026.pdf))

- **Who:** UAE constituent entities of a multinational group whose ultimate parent's consolidated financial statements show annual revenue of EUR 750 million or more in at least two of the four fiscal years immediately before the tested year. A fiscal year of other than 12 months adjusts the threshold proportionally.
- **From when:** fiscal years beginning on or after 1 January 2025.
- **What:** a top-up tax so that the group's effective tax rate in the UAE reaches 15%, following the OECD global minimum tax (Pillar Two) rules.
- **Registration:** each entity subject to the tax registers with the FTA within the timeline the FTA prescribes. One Domestic Designated Filing Entity can make a single registration for the entities that appoint it ([Cabinet Decision No. 194 of 2026](https://mof.gov.ae/wp-content/uploads/2026/12/Cabinet-Decision-No.-194-of-2026-on-the-Amendment-of-Certain-Provisions-of-Cabinet-Decision-No.-142-of-2024-EN.pdf), Article 13). The FTA deadline itself is in FTA Decision No. 12 of 2026, which could not be read. An earlier version of this skill gave 30 November 2026 for an entity whose first fiscal year in scope ended before 30 April 2026. That could not be re-read. Treat registration as possibly overdue and check with the FTA now. Check this point with one of our partner accountants.
- **Pillar Two Information Return.** For fiscal years starting on or after 1 January 2025, the [Ministry’s filing guidance on Decision 133 of 2026](https://mof.gov.ae/en/news/ministry-of-finance-issues-ministerial-decision-on-requirements-for-filing-pillar-two-information-return/) lists UAE-located Constituent Entities other than Investment Entities, UAE-located Joint Ventures and JV Subsidiaries, and Stateless Constituent Entities that are Reverse Hybrid Entities created under UAE law. For an in-scope group, check whether each listed entity files directly with the FTA or through the Designated Local Entity on its behalf. It is due within the same 15 or 18 months as the top-up tax return ([Cabinet Decision No. 194 of 2026](https://mof.gov.ae/wp-content/uploads/2026/12/Cabinet-Decision-No.-194-of-2026-on-the-Amendment-of-Certain-Provisions-of-Cabinet-Decision-No.-142-of-2024-EN.pdf), Article 15.4). Refer exceptions.
- **Returns:** the top-up tax return is due no later than 15 months after the last day of the fiscal year, or 18 months after it for the first transition year ([Cabinet Decision No. 194 of 2026](https://mof.gov.ae/wp-content/uploads/2026/12/Cabinet-Decision-No.-194-of-2026-on-the-Amendment-of-Certain-Provisions-of-Cabinet-Decision-No.-142-of-2024-EN.pdf), Article 8.1.2). Example: for a group whose first transition year is calendar 2025, the return is due by 30 June 2027. The payment date is not settled here. Check this point with one of our partner accountants.
- **Changed in December 2026** ([Cabinet Decision No. 194 of 2026](https://mof.gov.ae/wp-content/uploads/2026/12/Cabinet-Decision-No.-194-of-2026-on-the-Amendment-of-Certain-Provisions-of-Cabinet-Decision-No.-142-of-2024-EN.pdf), issued 11 December 2026, for fiscal years beginning on or after 1 January 2025). It takes effect on the day after it is published in the Official Gazette. That date was not seen, so confirm it before relying on these changes. Under the Decision, the transitional country-by-country safe harbour covers fiscal years that begin before 1 January 2028 and end before 1 July 2029, with a transition rate of 16% for years beginning in 2025 and 17% for years beginning in 2026 and 2027. A Simplified Effective Tax Rate Safe Harbour can be elected for years commencing on or after 31 December 2025, and a Substance-based Tax Incentive Safe Harbour for years commencing on or after 1 January 2026. Each has conditions: refer them to a specialist. A non-refundable Corporate Tax credit, such as the research and development credit, cannot be used against top-up tax (Article 17 Bis (2)).
- Screen exclusions, actual UAE location, joint ventures and special entities; meeting the EUR 750 million test does not by itself mean tax is due. Investment/excluded-entity rules and a genuinely multinational group matter. The 15% minimum is not a flat rate on accounting profit. Refer the full computation out.

### VAT ([VAT Law, consolidated](https://tax.gov.ae/Datafolder/Files/Legislation/2025/Federal%20Decree-Law%20No.%208%20of%202017%20and%20amendments%20-%20publishing%2028%2011%202025.pdf); [VAT Executive Regulation, consolidated 09-2026](https://tax.gov.ae/Datafolder/Files/Legislation/2026/Law-No-8-of-2017-and-its-amendments--09-2026.pdf); [Ministry of Finance: VAT](https://mof.gov.ae/en/public-finance/tax/vat/))

VAT (Federal Decree-Law No. 8 of 2017) has applied since 1 January 2018 at a standard rate of 5%.

| Rule | 2026 position |
| --- | --- |
| Standard rate | 5% on taxable supplies and imports that are not zero-rated or exempt |
| Zero rate (0%; input recovery subject to actual conditions) | Includes exports outside the GCC implementing states on conditions, international transport, first supply of a new residential building within 3 years of completion, investment precious metals, qualifying education and healthcare |
| Exempt (ordinary input recovery restricted; test statutory exceptions) | Specified financial services, residential property after its first supply, bare land, local passenger transport |
| Mandatory registration | Taxable supplies in the previous 12 months **exceeded** AED 375,000, or are expected to exceed it in the next 30 days. Apply within 30 days |
| Voluntary registration | Supplies or taxable expenses above AED 187,500 |
| Non-resident making supplies in the UAE where no one else accounts for the VAT | Must register, with no threshold |
| Tax period | Normally a quarter, set by the FTA; some businesses are monthly |
| Return and payment | Received by the FTA no later than the 28th day after the period ends, or another date the FTA directs (Executive Regulation, Article 64) |

**Changes this year** (detail in uae-vat):
- From 1 January 2026: no self-invoice for the reverse charge, and excess input VAT lapses if not used or reclaimed within five years.
- From 14 April 2026: a new administrative penalties table applies.
- From 1 October 2026 ([Cabinet Decision No. 149 of 2026, as consolidated in the VAT Executive Regulation](https://tax.gov.ae/Datafolder/Files/Legislation/2026/Law-No-8-of-2017-and-its-amendments--09-2026.pdf)): changes to composite supplies, employee benefits, the profit margin scheme and credit note wording.
- From 1 January 2027 ([Ministerial Decision No. 256 of 2026](https://mof.gov.ae/wp-content/uploads/2026/12/Ministerial-Decision-No.-256-of-2026-On-the-Financial-Threshold-and-Controls-Relating-to-Disallowance-of-Input-Tax-Recovery-Where-the-Consideration-is-Paid-or-Intended-to-be-Paid-in-Cash-en.pdf)): **limits on input VAT for cash purchases.** The limit is AED 100,000 for each supply paid, or intended to be paid, in cash, and AED 1,000,000 for all such supplies in 12 consecutive months. Above a limit, input VAT recovery is disallowed. It applies to supplies with a date of supply on or after 1 January 2027. Cash includes any payment that cannot be verified through a licensed financial institution. Splitting a supply, invoice or payment to stay under a limit is not allowed. The decision does not ban cash payments; limits set by other authorities may still apply. The FTA can ask for evidence of how a supply was paid.

**E-invoicing** ([Ministerial Decision No. 244 of 2025](https://mof.gov.ae/wp-content/uploads/2025/09/Ministerial-Decision-No.-244-of-2025-on-the-Implementation-of-the-Electronic-Invoicing-System.pdf); [Ministerial Decision No. 66 of 2026](https://mof.gov.ae/wp-content/uploads/2026/05/Ministerial-Resolution-No.-66-of-2026-Amending-Certain-Provisions-of-Ministerial-Resolution-No.-244-of-2025-Regarding-the-Implementation-of-the-Electronic-Invoicing-System-En-20260514.pdf)):
- First check the exclusions below. The dates apply only to a person and transactions inside the system.
- A business with revenue of AED 50,000,000 or more appoints an accredited service provider by 30 October 2026 and goes live on 1 January 2027.
- A business below that appoints one by 31 March 2027 and goes live on 1 July 2027.
- Revenue means gross income in the most recent accounting period, taken from the financial statements or, if there are none, other evidence the FTA accepts. It is not the VAT turnover test. Government entities have a separate phase. Pilot/voluntary participation and mandatory onboarding have their own conditions.
- Check the transaction as well as the business. From 1 January 2027 through 31 December 2028, exclude transactions between members of the same VAT Tax Group. Confirm that the parties are registered as a single taxable person for VAT. Common ownership alone does not qualify. Keep the onboarding dates for other transactions in scope.
- These transactions are also excluded, under Article 4(1) of [Ministerial Decision No. 243 of 2025, consolidated](https://mof.gov.ae/wp-content/uploads/2026/12/Ministerial-Decision-No.-243-of-2025-and-its-amendments-%E2%80%93-Consolidated-version-En.pdf), as amended by [Ministerial Decision No. 269 of 2026](https://mof.gov.ae/wp-content/uploads/2026/12/Ministerial-Decision-No.-269-of-2026-amending-MD-No.-243-of-2025-En.pdf) (issued 10 December 2026, in force from its publication in the Official Gazette; confirm that date):
  - Business transactions of a **natural person who is neither registered for VAT nor required to be**. This does not cover a company, or a person who should have registered.
  - Duties a **board member** (a natural person on the board of a government entity or private establishment) performs for that board or its sub-committees.
  - **Small imports through an import agent** under Article 50 of the VAT Executive Regulation, including the agent's fees for them, only if the customs value is AED 1,000 or less, the clearing agent is registered for VAT, and the goods clear customs by 30 June 2027.
  - International passenger transport by an airline with an electronic ticket, and ancillary services the airline gives passengers with an electronic miscellaneous document. International air cargo with an airway bill is excluded only for the first 24 months of the system.
  - Financial services that are exempt from VAT, or zero-rated under Article 42 of the VAT Executive Regulation.
  - Government entities acting in a sovereign capacity and not competing with the private sector.
- If the parties use electronic invoicing voluntarily for excluded transactions, the system rules and related decisions apply, except decisions on violations and administrative penalties. See [Ministerial Decision 197 of 2026, Articles One and Two, replacing Article 4(1)(f) and (3)](https://mof.gov.ae/wp-content/uploads/2026/10/Ministerial-Decision-No.-197-of-2026-%E2%80%93-Amending-Certain-Provisions-of-Ministerial-Decision-No.-243-of-2025-on-the-Electronic-Invoicing-System_En.pdf).
- Business-to-consumer sales, meaning sales to a natural person who is not carrying on business, are outside the system for now, and so is a business that makes only such sales. A later Ministerial decision can change this.

### Excise tax ([Excise Tax Taxable Persons Guide ETGTP1, January 2026](https://tax.gov.ae/Datafolder/Files/Pdf/2026/Guide/Taxable%20Person%20Guide%20for%20Excise%20Tax%20-%20EN%20-%20Jan%202026.pdf); [Excise Goods Guide ETGTP2, February 2026](https://tax.gov.ae/Datafolder/Files/Guides/Excisetax/Excisetax/Taxable%20Person%20Guide%20for%20Excise%20-%20ETGTP2%20-%20EN%20-%2006%2002%202026.pdf))

Excise tax (Federal Decree-Law No. 7 of 2017) is levied on goods considered harmful to the health of the general public, to discourage their consumption. The rates are set by Cabinet Decision No. 197 of 2025.

| Excise good | Rate in 2026 (in force since) | Basis | Source |
| --- | --- | --- | --- |
| Tobacco and tobacco products, [excluding products intended exclusively to help users stop smoking](https://tax.gov.ae/en/content/mechanism.for.registering.excise.aspx) | 100% (since 1 October 2017) | Of the excise price | https://tax.gov.ae/Datafolder/Files/Pdf/2026/Guide/Taxable%20Person%20Guide%20for%20Excise%20Tax%20-%20EN%20-%20Jan%202026.pdf |
| Energy drinks | 100% (since 1 October 2017) | Of the excise price | same |
| Electronic smoking devices and tools | 100% (since 1 December 2019) | Of the excise price | same |
| Liquids used in electronic smoking devices and tools | 100% (since 1 December 2019) | Of the excise price | same |
| Sweetened drinks, high sugar (8 grams or more of total sugar and other sweeteners per 100ml) | AED 1.09 per litre | Tiered volumetric | https://tax.gov.ae/Datafolder/Files/Guides/Excisetax/Excisetax/Taxable%20Person%20Guide%20for%20Excise%20-%20ETGTP2%20-%20EN%20-%2006%2002%202026.pdf |
| Sweetened drinks, moderate sugar (5 grams or more but under 8 grams per 100ml) | AED 0.79 per litre | Tiered volumetric | same |
| Sweetened drinks, low sugar (under 5 grams per 100ml) | AED 0 per litre | Tiered volumetric; still registered and reported | same |
| Artificially sweetened only, or artificial sweetener plus <5 g qualifying sugar/other sweeteners per 100 ml | AED 0 per litre | Tiered volumetric; still registered and reported | same |

- **Classification first:** covered sweetened drinks need an added source of sugar/artificial or other sweetener, including ready-to-drink or convertible concentrates. Energy-drink classification takes precedence. Milk/milk-substitute, infant, special dietary/medical, open-container restaurant, personal noncommercial and natural-only juice/drink exclusions require their actual conditions; a zero sugar figure alone is not a general exemption. Artificial sweeteners are disregarded in the sugar calculation; natural sugar counts only with added sugar/other sweetener, excluding artificial sweetener.
- **Carbonated drinks** stopped being a separate excise good on 1 January 2026. From 1 October 2017 to 31 December 2025 they were taxed at 50%. From 1 December 2019 to 31 December 2025, sweetened drinks were taxed at 50% of the excise price. From 1 January 2026, first check whether a carbonated drink qualifies as an energy drink. If it meets both definitions, the energy-drink rules take priority. For other carbonated drinks, use the tiers above only if the product qualifies as a sweetened drink.
- **The sugar tier needs a MOIAT certificate.** The tier depends on a certificate from the Ministry of Industry and Advanced Technology (MOIAT), based on an accredited laboratory report showing the total sugar and sweeteners. The certificate is needed to register a sweetened drink or update its registration. Without it the drink is classified as High sugar (AED 1.09 per litre) until a certificate proves a lower tier or that the drink is not taxable. Transitional rule: for tax periods from 1 January 2026 to 30 June 2026, extra tax paid because a drink was classed as High sugar for lack of a certificate may be deducted once a valid certificate is provided, only with the valid MOIAT certificate, EmaraTax higher-rate declaration **and proof the goods were unsold when the right arose/certificate issued**. This transition applies only to periods starting on/after 1 January 2026 and ending by 30 June 2026; no general later reclassification deduction is promised.
- **Excise price.** For goods taxed by value, use the higher of the prescribed recommended retail price and the market-average retail price, both net of VAT, as the designated retail price. Remove included excise from that price. [Compare the result with the FTA list price and take the higher amount](https://tax.gov.ae/en/content/mechanism.for.registering.excise.aspx). Then check any applicable minimum.
- **From 1 September 2026**, the [Ministry of Finance](https://mof.gov.ae/ar/news/ministry-of-finance-announces-decision-introduces-a-minimum-excise-price-for-liquids-used-in-electronic-smoking-devices-effective-1-september-2026/) confirms a new minimum excise price of AED 1 per millilitre of liquid used in electronic smoking devices and tools. The minimum applies to the liquid. It does not set the price of the device. The Ministry also confirms that floors continue for cigarettes, water-pipe tobacco, ready-to-use tobacco and similar products.
- **Minimum excise prices now:** AED 0.40 per cigarette, AED 0.10 per gram of water-pipe tobacco, ready-to-use tobacco and similar products, and AED 1 per millilitre of liquid for electronic smoking devices. The two tobacco amounts were [set by Decision 55 of 2019, arts 1–2](https://tax.gov.ae/DataFolder/Files/Legislation/Decision%20no%2055%20of%202019%20%20%20excise%20price%20for%20tobbaco%20products.pdf), for ordinary and electrically heated cigarettes, and [applied from 1 December 2019](https://tax.gov.ae/DataFolder/Files/Pdf/EXTP003%20Amend%20-%20Stockpiling%20Excise%20Goods.pdf). The [FTA's February 2026 guide, section 6.3](https://tax.gov.ae/Datafolder/Files/Guides/Excisetax/Excisetax/Taxable%20Person%20Guide%20for%20Excise%20-%20ETGTP2%20-%20EN%20-%2006%2002%202026.pdf) repeats them, and the [Ministry's August 2026 notice](https://mof.gov.ae/en/news/ministry-of-finance-announces-decision-introduces-a-minimum-excise-price-for-liquids-used-in-electronic-smoking-devices-effective-1-september-2026/) says the existing minimum continues. A minimum is a floor, not the final price. The definitions in Decision No. 137 of 2026 were not read, so confirm which products are "similar". Check this point with one of our partner accountants.
- **Who registers:** anyone who imports excise goods into the UAE, produces them in the UAE, releases them from a Designated Zone, or stockpiles them for business in certain cases. "There is no registration threshold for Excise Tax." The person must notify the FTA within 30 days of the end of the month in which they started, or formed the intention to start, the activity, and is registered from the first day of that month.
- **Exception for occasional importers:** the FTA may except a person who does not import excise goods regularly ("regular" means more than once in a 6-month period or more than three times over a 24-month period), or who imports other than for business. Exception is discretionary and does not exempt import tax: pay where applicable, including the customs duty-free-limit qualification. Do not equate occasional activity with automatic exemption.
- **Returns:** the standard tax period is one calendar month, unless the FTA agrees or imposes a longer period. The return and payment are due by the 15th day of the following month (or the next working day).
- Buying excise goods in the UAE on which excise tax has already been paid is not one of the listed activities, so a shop that only does that is not caught by the purchase alone. Check the stockpiling rules if it holds unusually large stocks. Its sales are still subject to VAT.
- Detailed classification, Designated Zone warehousing, stock declarations and refunds are specialist work: refer out.

### Individuals: no personal income tax ([Cabinet Decision No. 49 of 2023](https://tax.gov.ae/DataFolder/Files/Legislation/05-06-2023/3/Cabinet%20Decision%20No.%2049%20of%202023%20-%20for%20publishing.pdf); [CTGTNP1: Taxation of natural persons](https://tax.gov.ae/Datafolder/Files/Guides/CT/Taxation%20of%20natural%20persons%20-%2025%2011%202023.pdf))

The UAE has no federal personal income tax. An individual pays UAE income tax only through Corporate Tax, and only on business income.

| Income | UAE tax on the individual in 2026 |
| --- | --- |
| Salary, wages, allowances and benefits under an employment contract | None, whatever the amount. The employer withholds no income tax |
| Director fees | Generally none; the FTA says they generally are not a business activity |
| Dividends, interest and gains on investments held for the person's own account | None, if not conducted through a licence, not needing one, and not a commercial business |
| Rent from UAE property, and gains on selling it | None, if not conducted through a licence and not needing one |
| Freelance, consultancy, trading or sole establishment income | Corporate Tax, but only if total business turnover is more than AED 1,000,000 in the calendar year |
| Foreign income unrelated to a UAE business | None |

- The Ministry of Finance lists VAT, Corporate Tax and the top-up tax as its federal taxes ([Ministry of Finance: Tax](https://mof.gov.ae/en/public-finance/tax/)); excise tax is administered by the FTA. None of these is a tax on an individual's wealth, inheritance or gifts, and the Ministry's list shows no such federal tax. That is what the list shows, not an official ruling. Check this point with one of our partner accountants. Check Emirate-level fees and any foreign country's tax separately.
- Pension and social contributions for employees (relevant mainly to UAE and GCC nationals) are not taxes administered by the FTA and are outside this skill. See ae-payroll-social.
- The individual may still owe tax to another country, for example because of citizenship or because they have not broken residence there. The UAE rules do not settle that.

### Tax residency and residency certificates ([Cabinet Decision No. 85 of 2022](https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/Cabinet%20Decision%2085%20of%202022%20-%20For%20publishing.pdf); [Tax Resident and TRC Guide](https://tax.gov.ae/Datafolder/Files/Guides/VAT/VAT%20Guides/Tax-Resident-and-TRC--18-10-2024.pdf); [FTA services fees, Cabinet Decision No. 65 of 2020 and amendments](https://tax.gov.ae/Datafolder/Files/Legislation/2025/Cabinet%20Decision%20No.%2065%20of%202020%20on%20FTA%20Services%20Fees%20and%20its%20amendments%20-%20for%20publishing%20%2003%2012%202025.docx.pdf))

A natural person is a UAE tax resident for a 12-month period if they meet **any one** of these tests:

| Test | Condition |
| --- | --- |
| Centre of life | Usual or primary place of residence **and** centre of financial and personal interests in the UAE |
| 183 days | Physically present in the UAE for 183 days or more within the relevant 12 consecutive months |
| 90 days | Physically present for 90 days or more within the relevant 12 consecutive months, **and** a UAE national, a GCC national or the holder of a valid UAE residence permit, **and** either a permanent place of residence in the UAE or employment or business in the UAE |

- A company is resident if it is incorporated in the UAE or, for a foreign company, effectively managed and controlled in the UAE. Residence for Corporate Tax is a separate question from the certificate tests for individuals; see ae-income-tax.
- **Certificate:** apply on EmaraTax. A domestic certificate applies the tests above. A certificate for a named double tax agreement applies that treaty's residence article. The period is a past or current period of no more than 12 months, never a future one.

| Tax residency certificate fee (current table) | Amount | Source |
| --- | --- | --- |
| Application submission, non-refundable | AED 50 | https://tax.gov.ae/Datafolder/Files/Legislation/2025/Cabinet%20Decision%20No.%2065%20of%202020%20on%20FTA%20Services%20Fees%20and%20its%20amendments%20-%20for%20publishing%20%2003%2012%202025.docx.pdf |
| Review and electronic certificate, applicant registered with the FTA | AED 500 | same |
| Review and electronic certificate, natural person not registered with the FTA | AED 1,000 | same |
| Review and electronic certificate, legal person (company) not registered with the FTA | AED 1,750 | same |
| Printed copy, each | AED 250 | same |

### Registration on EmaraTax ([FTA Decision No. 3 of 2024](https://tax.gov.ae/Datafolder/Files/Legislation/RE%20FTA%20Decision%20No.%203%20of%202024%20on%20Registration%20Timeline%20for%20Corporate%20Tax%20%20-%20For%20publishing.pdf); [VAT Executive Regulation](https://tax.gov.ae/Datafolder/Files/Legislation/2026/Law-No-8-of-2017-and-its-amendments--09-2026.pdf))

Each tax has its own registration and its own Tax Registration Number (TRN) on EmaraTax. Registering for VAT does not register the business for Corporate Tax.

| Registration | Deadline |
| --- | --- |
| Corporate Tax: UAE company, including a free zone company, set up in 2026 | 3 months from incorporation or establishment |
| Corporate Tax: foreign-incorporated resident effectively managed/controlled in UAE | 3 months from the end of its financial year (companies recognised on or after 1 March 2024; earlier ones had other dates) |
| Corporate Tax: non-resident company with a permanent establishment | 6 months from the date the permanent establishment exists (from 1 March 2024; 9 months for earlier ones). With a nexus only: 3 months |
| Corporate Tax: resident individual whose 2026 business turnover exceeds AED 1,000,000 | 31 March 2027 |
| Corporate Tax: business claiming Small Business Relief | Must register; the relief is elected on the return |
| VAT | Within 30 days of becoming required to register |
| Excise tax | Notify the FTA within 30 days of the end of the month in which the person starts, or forms the intention to start, an excise activity; registered from the first day of that month; no threshold (occasional or non-business importers may be excepted and pay at import) |
| Top-up tax | Within the timeline the FTA prescribes. The date could not be read here. An earlier version of this skill gave 30 November 2026 for an entity whose first fiscal year in scope ended before 30 April 2026. That could not be re-read. Treat registration as possibly overdue and check with the FTA now. Check this point with one of our partner accountants. |

The late registration penalty is AED 10,000 for Corporate Tax and AED 10,000 for VAT. For Corporate Tax, the first-period initiative requires the first return within seven months; it can cover a paid penalty by an EmaraTax account credit, without changing the ordinary nine-month tax-payment deadline ([Cabinet Decision No. 75 of 2023](https://tax.gov.ae/Datafolder/Files/Legislation/Cabinet%20Decision%20No.%2075%20of%202023%20and%20amendments%20-%20For%20Publishing.pdf); [CTP006](https://tax.gov.ae/Datafolder/Files/Pdf/2025/CTP006-Waiver-of-Late-Registration-Administrative-Penalty-02-07-2025.pdf); [VAT penalties, Cabinet Decision No. 40 of 2017 as amended](https://tax.gov.ae/Datafolder/Files/Legislation/2025/Cabinet%20Decision%20No.%2040%20of%202017%20and%20its%20amendments%20-%20publishing%2011%202025.pdf)).

**General deadline rule.** Count Gregorian periods under Tax Procedures 49; exclude the triggering day and move a non-Business last day to the next Business Day. Ordinary dates below do not override an FTA-directed period, valid extension or actual holiday. Reconcile statutory due date, return receipt and payment separately.

## Boundaries and exceptions

Sources for this section: [Cabinet Decision No. 49 of 2023](https://tax.gov.ae/DataFolder/Files/Legislation/05-06-2023/3/Cabinet%20Decision%20No.%2049%20of%202023%20-%20for%20publishing.pdf); [Cabinet Decision No. 116 of 2022](https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/Cabinet%20Decision%20No.%20116%20of%202022%20-%20for%20publishing.pdf); [VAT Executive Regulation](https://tax.gov.ae/Datafolder/Files/Legislation/2026/Law-No-8-of-2017-and-its-amendments--09-2026.pdf).

| Situation | Outcome |
| --- | --- |
| Individual with business turnover of exactly AED 1,000,000 | Not in Corporate Tax (the test is "exceeds") |
| Employee on a large salary who also owns rented flats, no licence | No UAE income tax and no Corporate Tax registration |
| Freelancer below the Corporate Tax threshold but with taxable supplies above AED 375,000 | No Corporate Tax, but must register for VAT. The two tests are independent |
| Company with taxable income of exactly AED 375,000 | Tax nil (0% on the portion not exceeding AED 375,000) |
| Company with revenue of exactly AED 3,000,000 in every period | Can still elect Small Business Relief (the test is "does not exceed") |
| Company whose revenue exceeded AED 3,000,000 in any earlier period | Small Business Relief never available again |
| Free zone company selling services to mainland businesses | Usually not qualifying income, unless the service is a listed Qualifying Activity; may be taxed at 9% |
| Qualifying Free Zone Person | No AED 375,000 band on non-qualifying income, and no Small Business Relief |
| Supplies of exactly AED 375,000 in the last 12 months | Mandatory VAT registration not triggered (the test is "exceeded"); voluntary registration possible |
| Carbonated drink with no added sugar or sweetener, 2026 | Not a sweetened drink, so no excise tax from 1 January 2026 (it was 50% until 31 December 2025) |
| Low-sugar sweetened drink | AED 0 per litre only if a MOIAT certificate proves the tier (otherwise taxed as High sugar at AED 1.09 per litre); the importer or producer must still register and report |
| Non-resident UAE-source income | Only the qualifying non-PE/non-nexus branch uses 0% withholding; actual PE/nexus income is separately allocated, not exempted by this row |

## Worked cases

Sources for this section: [Cabinet Decision No. 116 of 2022](https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/Cabinet%20Decision%20No.%20116%20of%202022%20-%20for%20publishing.pdf); [Excise Goods Guide ETGTP2](https://tax.gov.ae/Datafolder/Files/Guides/Excisetax/Excisetax/Taxable%20Person%20Guide%20for%20Excise%20-%20ETGTP2%20-%20EN%20-%2006%2002%202026.pdf).

The amounts are illustrations. Each case uses the calendar year 2026 unless stated.

1. **Freelancer under the Corporate Tax threshold.** A Dubai freelance designer invoices AED 800,000 in 2026, all standard-rated services to UAE clients. Corporate Tax: this is all her business turnover, and it does not exceed AED 1,000,000, so there is no Corporate Tax and no registration for it. VAT: her taxable supplies exceed AED 375,000, so she must apply for VAT registration within 30 days of crossing it and charge 5%.
2. **Mainland company above the relief threshold.** An Abu Dhabi trading LLC with a 31 December year end has revenue of AED 5,000,000 and taxable income of AED 1,000,000 for 2026. Small Business Relief is not available because revenue exceeds AED 3,000,000. It is not an exempt company. Tax: (AED 1,000,000 − AED 375,000) × 9% = AED 56,250, payable with the return by 30 September 2027.
3. **Small company electing relief.** A Sharjah consultancy has had revenue of AED 2,500,000 or less in every period since it started in 2024, and is not in a multinational group or a free zone. It registers for Corporate Tax and elects Small Business Relief on its 2026 return. Its taxable income is treated as nil, so it pays no Corporate Tax, but it files a return by 30 September 2027. VAT is tested separately: if its taxable supplies and imports exceeded AED 375,000 in the last 12 months, or will in the next 30 days, it must also be VAT registered. Ask for the figures, because revenue of AED 2,500,000 or less does not show this.
4. **Soft drinks importer.** In March 2026 a registered importer brings in 10,000 litres of a drink with 9 grams of added sugar per 100ml. If it is a covered ready-to-drink sweetened product rather than an energy drink/excluded product, the stated 9 g added sugar puts it in High sugar; the conditional excise illustration is 10,000 litres × AED 1.09 = AED 10,900. The excise return and payment for March are due by 15 April 2026. A covered zero-sugar version with artificial sweetener only uses AED 0/litre if its actual category and MOIAT evidence are established (without one it is taxed as High sugar), but must still be registered and reported.
5. **Tax residency certificate for a new arrival.** A non-GCC national with a UAE residence visa, a rented flat in Dubai and a UAE employment contract spends 120 days in the UAE in 2026. The 183-day test fails, but the 90-day test is met (90 days or more, a valid residence permit, and a permanent place of residence and employment). She is not registered with the FTA, so the electronic certificate costs AED 50 + AED 1,000 = AED 1,050. Meeting the domestic test does not by itself secure a certificate for a named treaty.
6. **Subsidiary of a large group.** A UAE subsidiary's group had consolidated revenue of EUR 800 million in 2023 and 2024. Revenue was EUR 750 million or more in at least two of the four fiscal years before 2026, so the subsidiary is in scope of the top-up tax for 2026, unless it is an excluded or investment entity or the group has no entity outside the UAE. It still pays Corporate Tax under its own rules. Top-up tax comes on top only where the group's UAE effective rate is below 15%, so it is not simply 15% less 9%. Refer the top-up tax work to a specialist ([Cabinet Decision No. 142 of 2024](https://tax.gov.ae/Datafolder/Files/Legislation/Cabinet-Decision-No-142-of-2024-on-Top-up-Tax-on-MNEs.pdf)).

```oa-check
name: Mainland company above the relief threshold, case 2 (2026)
inputs:
  taxable_income: 1000000
  band: 375000
  rate: 0.09
steps:
  - tax: (taxable_income - band) * rate
expected:
  tax: 56250.00
```

```oa-check
name: Soft drinks importer, case 4 (March 2026)
inputs:
  litres: 10000
  rate_per_litre: 1.09
steps:
  - excise: litres * rate_per_litre
expected:
  excise: 10900.00
```

## When to refuse or refer

- **The client's structure is unknown.** Stop until you know whether it is an individual, a company, a branch or a partnership.
- **Qualifying Free Zone Person status.** Never assume 0% because a company is in a free zone. Refer QFZP determinations to ae-corporate-tax and an FTA-registered tax agent. ([Free Zone Persons bulletin](https://tax.gov.ae/Datafolder/Files/Pdf/2024/CT%20Bulletin/Basic%20Tax%20Information%20bulletin-%20Free%20Zone%20Person-English.pdf))
- **Top-up tax** for groups with EUR 750 million or more of revenue: refer to a Pillar Two specialist. ([Cabinet Decision No. 142 of 2024](https://tax.gov.ae/Datafolder/Files/Legislation/Cabinet-Decision-No-142-of-2024-on-Top-up-Tax-on-MNEs.pdf))
- **Excise classification, Designated Zones, stock declarations and refunds**: refer to an excise specialist.
- **Tax groups, transfer pricing, restructuring relief, exempt persons, and non-resident permanent establishment questions**: refer, via ae-corporate-tax.
- **Dual residence or treaty tie-breakers**: the UAE tests do not settle a conflict with another country. Refer to an adviser who knows both countries.
- **Another country's tax on a UAE resident** (for example, citizenship-based tax): outside this skill.
- **Emirate-level fees, customs duty, and pension or labour questions**: not federal taxes administered by the FTA. Refer to the relevant authority.
- **Unfiled past periods, voluntary disclosures, audits and penalties disputes**: refer to an FTA-registered tax agent.

## Filing and payment

Sources for this section: [Corporate Tax Law, Article 53](https://mof.gov.ae/wp-content/uploads/2026/01/Federal-Decree-Law-No.-47-of-2022-and-its-amendments-en-v13.1.26.pdf); [VAT Executive Regulation, Article 64](https://tax.gov.ae/Datafolder/Files/Legislation/2026/Law-No-8-of-2017-and-its-amendments--09-2026.pdf); [Excise Tax Taxable Persons Guide ETGTP1](https://tax.gov.ae/Datafolder/Files/Pdf/2026/Guide/Taxable%20Person%20Guide%20for%20Excise%20Tax%20-%20EN%20-%20Jan%202026.pdf); [Cabinet Decision No. 142 of 2024](https://tax.gov.ae/Datafolder/Files/Legislation/Cabinet-Decision-No-142-of-2024-on-Top-up-Tax-on-MNEs.pdf).

All returns are filed and paid through EmaraTax.

| Tax | Return and payment due |
| --- | --- |
| Corporate Tax | No later than 9 months from the end of the tax period. A 31 December 2026 year end is due 30 September 2027 |
| Corporate Tax, Small Business Relief | Same deadline; the election is made in the return |
| VAT | Received by the FTA no later than the 28th day after the end of each tax period (usually quarterly) |
| Excise tax | By the 15th day of the month after each monthly tax period, or the next working day |
| Top-up tax | Return no later than 15 months after the end of the fiscal year (18 months for the first transition year). Payment date not settled here |

- For periods starting on or after 1 January 2025, audited financial statements are required for a Taxable Person that is not a Tax Group with revenue exceeding AED 50,000,000, and for every Qualifying Free Zone Person. Tax Groups have their own rule ([Ministerial Decision No. 84 of 2025](https://tax.gov.ae/Datafolder/Files/Pdf/2025/MD-No-84-of-2025.pdf)).
- Ordinary late-payment penalties use 14% per annum for each month or part on unsettled tax, from the day after the due date and the same date monthly; the VAT amended table applies from 14 April 2026, not retrospectively to every 2026 event ([Cabinet Decision No. 75 of 2023](https://tax.gov.ae/Datafolder/Files/Legislation/Cabinet%20Decision%20No.%2075%20of%202023%20and%20amendments%20-%20For%20Publishing.pdf); [Cabinet Decision No. 40 of 2017 as amended](https://tax.gov.ae/Datafolder/Files/Legislation/2025/Cabinet%20Decision%20No.%2040%20of%202017%20and%20its%20amendments%20-%20publishing%2011%202025.pdf)). Voluntary-disclosure/assessment clocks and earlier VAT liabilities are separate; an individual assessed penalty or relief is not calculated here. The detailed topics remain in ae-corporate-tax and uae-vat.
- Corporate Tax records are kept for 7 years after the end of the tax period.

### Returns being filed now: 2025 ([Corporate Tax Law, Article 53](https://mof.gov.ae/wp-content/uploads/2026/01/Federal-Decree-Law-No.-47-of-2022-and-its-amendments-en-v13.1.26.pdf); [Excise Goods Guide ETGTP2](https://tax.gov.ae/Datafolder/Files/Guides/Excisetax/Excisetax/Taxable%20Person%20Guide%20for%20Excise%20-%20ETGTP2%20-%20EN%20-%2006%2002%202026.pdf))

- **Corporate Tax for years ending 31 December 2025** is due by 30 September 2026. The same rates, the AED 375,000 band and the Small Business Relief conditions apply to 2025 periods.
- **Top-up tax:** where 2025 is the group's first transition year, the return for a year ended 31 December 2025 is due by 30 June 2027, 18 months after the year end ([Cabinet Decision No. 194 of 2026](https://mof.gov.ae/wp-content/uploads/2026/12/Cabinet-Decision-No.-194-of-2026-on-the-Amendment-of-Certain-Provisions-of-Cabinet-Decision-No.-142-of-2024-EN.pdf), Article 8.1.2). The registration deadline could not be read here. An earlier version of this skill gave 30 November 2026 for an entity whose first fiscal year in scope ended before 30 April 2026. That could not be re-read. Treat registration as possibly overdue and check with the FTA now. Check this point with one of our partner accountants.
- **Excise tax for periods up to December 2025** used the old rates: carbonated drinks 50% and sweetened drinks 50% of the excise price. Correct any 2025 error on the rules of 2025.
- **VAT** periods that ended before 1 January 2026 follow the VAT Law as it stood before that date (see uae-vat).

**Preparation limit.** Unsupported classifications, future-form availability and missing proof remain unresolved inputs. Do not turn a checklist tick into a filing, exemption or specialist determination.

## Completion checklist

- [ ] Person classified: individual (with or without a business), UAE company, free zone company or foreign company.
- [ ] Individuals: business turnover tested against the AED 1,000,000 threshold, excluding wages and investment income. ([Cabinet Decision No. 49 of 2023](https://tax.gov.ae/DataFolder/Files/Legislation/05-06-2023/3/Cabinet%20Decision%20No.%2049%20of%202023%20-%20for%20publishing.pdf))
- [ ] Companies: Small Business Relief tested on this and all earlier periods' revenue (AED 3,000,000), with the period ending on or before 31 December 2029; otherwise 0% up to AED 375,000 and 9% above. ([Ministerial Decision No. 131 of 2026](https://mof.gov.ae/wp-content/uploads/2026/08/Ministerial-Decision-No.-131-of-2026-Amending-Certain-Provisions-of-Ministerial-Decision-No.-73-of-2023-on-Small-Business-Relief-for-the-Purposes-of-Federal-Decree-Law-No.-47-of-2022-EN.pdf))
- [ ] Free zone status not assumed; QFZP referred to ae-corporate-tax.
- [ ] Group revenue checked against EUR 750 million for the top-up tax. ([Cabinet Decision No. 142 of 2024](https://tax.gov.ae/Datafolder/Files/Legislation/Cabinet-Decision-No-142-of-2024-on-Top-up-Tax-on-MNEs.pdf))
- [ ] VAT registration tested separately (more than AED 375,000 mandatory; AED 187,500 voluntary). ([VAT Executive Regulation](https://tax.gov.ae/Datafolder/Files/Legislation/2026/Law-No-8-of-2017-and-its-amendments--09-2026.pdf))
- [ ] E-invoicing: exclusions checked before applying the 2026 and 2027 dates.
- [ ] Cash purchases checked against the AED 100,000 and AED 1,000,000 limits for supplies from 1 January 2027.
- [ ] Excise activity checked (import, production, Designated Zone release, stockpiling); no threshold; FTA notified within 30 days of the end of the month the activity started; MOIAT certificate held for each sweetened drink below High sugar.
- [ ] Each registration made on EmaraTax by its own deadline.
- [ ] Residence tested if a certificate or treaty is needed; certificate type and period chosen.
- [ ] Return deadlines diarised: Corporate Tax 9 months, VAT by the 28th day, excise by the 15th day, top-up tax return 15 months (18 for the first transition year). Refer the top-up tax registration and payment dates.
- [ ] Detailed questions routed to ae-corporate-tax, uae-vat, ae-income-tax, ae-payroll-social or ae-company-formation.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Ministry of Finance, Tax pages: read for the list of UAE federal taxes and the Corporate Tax and VAT summaries | https://mof.gov.ae/en/public-finance/tax/ | 2026-11-14 |
| Ministry of Finance, Tax pages: read for the list of UAE federal taxes and the Corporate Tax and VAT summaries | https://mof.gov.ae/en/public-finance/tax/corporate-tax/ | 2026-11-14 |
| Cabinet Decision No. 49 of 2023: read for Art. 2 (natural person Taxable Person above AED 1,000,000 turnover) and the excluded income | https://tax.gov.ae/DataFolder/Files/Legislation/05-06-2023/3/Cabinet%20Decision%20No.%2049%20of%202023%20-%20for%20publishing.pdf | 2026-11-14 |
| VAT Executive Regulation, consolidated September 2026: read for Art. 7 (AED 375,000, 30 days), Art. 8 (AED 187,500) and the Cabinet Decision No. 149 of 2026 amendments effective 1 October 2026 | https://tax.gov.ae/Datafolder/Files/Legislation/2026/Law-No-8-of-2017-and-its-amendments--09-2026.pdf | 2026-11-14 |
| Ministerial Decision No. 73 of 2023: read for Art. 2 (AED 3,000,000 revenue limit) | https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/Ministerial%20Decision%20No.%2073%20of%202023%20-%20for%20publishing.pdf | 2026-11-14 |
| Cabinet Decision No. 116 of 2022: read for Art. 3 (AED 375,000 band) | https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/Cabinet%20Decision%20No.%20116%20of%202022%20-%20for%20publishing.pdf | 2026-11-14 |
| Cabinet Decision No. 142 of 2024 (top-up tax): read for the 15% minimum rate, the EUR 750 million test and fiscal years from 1 January 2025 | https://tax.gov.ae/Datafolder/Files/Legislation/Cabinet-Decision-No-142-of-2024-on-Top-up-Tax-on-MNEs.pdf | 2026-11-14 |
| Corporate Tax Law, consolidated January 2026: read for Art. 3 (9%), Art. 45 (0% withholding), Art. 53, Art. 56 (7 years records) | https://mof.gov.ae/wp-content/uploads/2026/01/Federal-Decree-Law-No.-47-of-2022-and-its-amendments-en-v13.1.26.pdf | 2026-11-14 |
| Ministerial Decision131/2026: SBR sunset amendment; historical source date retained | https://mof.gov.ae/wp-content/uploads/2026/08/Ministerial-Decision-No.-131-of-2026-Amending-Certain-Provisions-of-Ministerial-Decision-No.-73-of-2023-on-Small-Business-Relief-for-the-Purposes-of-Federal-Decree-Law-No.-47-of-2022-EN.pdf | 2026-11-14 |
| FTA Free Zone Person bulletin: read for the QFZP conditions and free zone branch points | https://tax.gov.ae/Datafolder/Files/Pdf/2024/CT%20Bulletin/Basic%20Tax%20Information%20bulletin-%20Free%20Zone%20Person-English.pdf | 2026-11-14 |
| Ministerial Decision No. 229 of 2025: read for the QFZP qualifying activities | https://tax.gov.ae/Datafolder/Files/Pdf/2025/MD-No-229.pdf | 2026-11-14 |
| FTA Decision No. 12 of 2026, historical reference only. Registration and deregistration deadlines remain unverified. | https://tax.gov.ae/Datafolder/Files/Pdf/2026/legislation/FTA%20Decision%20No.%2012%20of%202026%20on%20Registration%20and%20Deregistration%20Timelines%20-%2008%202026.pdf | Prior listing, 2026-11-14 |
| VAT Law, consolidated November 2025: read for Art. 3 (5%), Arts 13 and 17, Art. 50 | https://tax.gov.ae/Datafolder/Files/Legislation/2025/Federal%20Decree-Law%20No.%208%20of%202017%20and%20amendments%20-%20publishing%2028%2011%202025.pdf | 2026-11-14 |
| Ministry of Finance, Tax pages: read for the list of UAE federal taxes and the Corporate Tax and VAT summaries | https://mof.gov.ae/en/public-finance/tax/vat/ | 2026-11-14 |
| Cabinet Decision No. 149 of 2026: link returned 404 on 2026-11-14; its changes were read in the September 2026 consolidated VAT Executive Regulation instead | https://mof.gov.ae/wp-content/uploads/2026/09/Cabinet-Decision-No.-149-of-2026-Amending-Certain-Provisions-of-The-Executive-Regulation-of-VAT-EN.pdf | 2026-10-31 (earlier read; 404 when retried) |
| Ministerial Decision 197 of 2026, effective 1 October 2026. Read for VAT group definition, temporary exclusion and voluntary participation in amended Article 4 | https://mof.gov.ae/wp-content/uploads/2026/10/Ministerial-Decision-No.-197-of-2026-%E2%80%93-Amending-Certain-Provisions-of-Ministerial-Decision-No.-243-of-2025-on-the-Electronic-Invoicing-System_En.pdf | 2026-12-19 |
| Ministerial Decision No. 244 of 2025: read for Art. 5 e-invoicing phases (AED 50,000,000 revenue line, 1 July 2026 pilot, 1 July 2027 for others) | https://mof.gov.ae/wp-content/uploads/2025/09/Ministerial-Decision-No.-244-of-2025-on-the-Implementation-of-the-Electronic-Invoicing-System.pdf | 2026-11-14 |
| Ministerial Decision No. 66 of 2026: read for Art. 1 (30 October 2026 provider appointment, 1 January 2027 go-live at AED 50,000,000 or more) | https://mof.gov.ae/wp-content/uploads/2026/05/Ministerial-Resolution-No.-66-of-2026-Amending-Certain-Provisions-of-Ministerial-Resolution-No.-244-of-2025-Regarding-the-Implementation-of-the-Electronic-Invoicing-System-En-20260514.pdf | 2026-11-14 |
| Cabinet Decision No. 194 of 2026: read for Arts 8.1.2, 8.2.1.11, 8.2.4.27, 8.2.5.7, 13, 15.4 and 17 Bis (2), and Article Three (top-up tax return, safe harbours, registration, tax credits, start date) | https://mof.gov.ae/wp-content/uploads/2026/12/Cabinet-Decision-No.-194-of-2026-on-the-Amendment-of-Certain-Provisions-of-Cabinet-Decision-No.-142-of-2024-EN.pdf | 2026-12-24 |
| Ministerial Decision No. 243 of 2025, consolidated to 10 December 2026: read for Art. 4 (e-invoicing exclusions) | https://mof.gov.ae/wp-content/uploads/2026/12/Ministerial-Decision-No.-243-of-2025-and-its-amendments-%E2%80%93-Consolidated-version-En.pdf | 2026-12-24 |
| Ministerial Decision No. 269 of 2026: read for the new exclusions and Art. 4 (in force on publication) | https://mof.gov.ae/wp-content/uploads/2026/12/Ministerial-Decision-No.-269-of-2026-amending-MD-No.-243-of-2025-En.pdf | 2026-12-24 |
| Ministerial Decision No. 256 of 2026: read for the cash limits on input VAT | https://mof.gov.ae/wp-content/uploads/2026/12/Ministerial-Decision-No.-256-of-2026-On-the-Financial-Threshold-and-Controls-Relating-to-Disallowance-of-Input-Tax-Recovery-Where-the-Consideration-is-Paid-or-Intended-to-be-Paid-in-Cash-en.pdf | 2026-12-24 |
| Cabinet Decision No. 215 of 2025: read for the research and development tax credit | https://mof.gov.ae/wp-content/uploads/2026/03/Cabinet-Decision-No.-215-of-2025-on-Research-Development-Tax-Credit-en.pdf | 2026-12-24 |
| Ministerial Decision No. 24 of 2026: read for the research and development tax credit rates, staff tests and use | https://mof.gov.ae/wp-content/uploads/2026/03/Ministerial-Decision-No.-24-of-2026-on-the-Implementation-of-Certain-Provisions-of-Cabinet-Decision-No.-215-of-2025-on-Research-Development-Tax-Credit-en.pdf | 2026-12-24 |
| Ministry of Finance notice, 6 August 2026: read for the minimum excise prices | https://mof.gov.ae/en/news/ministry-of-finance-announces-decision-introduces-a-minimum-excise-price-for-liquids-used-in-electronic-smoking-devices-effective-1-september-2026/ | 2026-12-24 |
| FTA Excise Taxable Person guide ETGTP1, January 2026: read for the 100% rates and their start dates | https://tax.gov.ae/Datafolder/Files/Pdf/2026/Guide/Taxable%20Person%20Guide%20for%20Excise%20Tax%20-%20EN%20-%20Jan%202026.pdf | 2026-11-14 |
| FTA Excise Goods guide ETGTP2, February 2026: read for the sweetened drinks tiers (AED 1.09, AED 0.79, AED 0 per litre) | https://tax.gov.ae/Datafolder/Files/Guides/Excisetax/Excisetax/Taxable%20Person%20Guide%20for%20Excise%20-%20ETGTP2%20-%20EN%20-%2006%2002%202026.pdf | 2026-11-14 |
| Ministry of Finance, 25 August 2026, Pillar Two Information Return, filing population and route | https://mof.gov.ae/en/news/ministry-of-finance-issues-ministerial-decision-on-requirements-for-filing-pillar-two-information-return/ | 2026-12-21 |
| Ministry of Finance, 6 August 2026, second paragraph on minimum prices | https://mof.gov.ae/ar/news/ministry-of-finance-announces-decision-introduces-a-minimum-excise-price-for-liquids-used-in-electronic-smoking-devices-effective-1-september-2026/ | 2026-12-21 |
| FTA, targeted goods and excise price calculation | https://tax.gov.ae/en/content/mechanism.for.registering.excise.aspx | 2026-12-21 |
| Decision 55 of 2019, historical figures, FTA-hosted unofficial English translation | https://tax.gov.ae/DataFolder/Files/Legislation/Decision%20no%2055%20of%202019%20%20%20excise%20price%20for%20tobbaco%20products.pdf | 2026-12-21 |
| FTA stockpiling clarification EXTP003, pp. 3 and 11 | https://tax.gov.ae/DataFolder/Files/Pdf/EXTP003%20Amend%20-%20Stockpiling%20Excise%20Goods.pdf | 2026-12-21 |
| Cabinet Decision No. 137 of 2026, historical reference only. Full terms and current tobacco amounts remain unverified. | https://tax.gov.ae/Datafolder/Files/Legislation/2026/Cabinet%20Decision%20No.%20137%20of%202026%20on%20Excise%20Price%20for%20Tobacco%20Products%20and%20Liquids%20used%20in%20Electronic%20Smoking%20Devices%20and%20Tools%20-%2018%2008%202026.pdf | Prior listing, 2026-11-14 |
| FTA guide CTGTNP1, taxation of natural persons: read for wages, personal investment and real estate investment exclusions and cash basis | https://tax.gov.ae/Datafolder/Files/Guides/CT/Taxation%20of%20natural%20persons%20-%2025%2011%202023.pdf | 2026-11-14 |
| Cabinet Decision No. 85 of 2022: read for Art. 4 (centre of life, 183 days, 90 days tests) | https://tax.gov.ae/Datafolder/Files/Legislation/Corporate%20Tax/Cabinet%20Decision%2085%20of%202022%20-%20For%20publishing.pdf | 2026-11-14 |
| FTA guide TPGTR1, Tax Resident and TRC: read for certificate types, evidence and the 10 business day response | https://tax.gov.ae/Datafolder/Files/Guides/VAT/VAT%20Guides/Tax-Resident-and-TRC--18-10-2024.pdf | 2026-11-14 |
| Cabinet Decision No. 65 of 2020 and amendments (FTA fees), December 2025: read for items 6 to 10 (AED 50, 500, 1,750, 1,000, 250) | https://tax.gov.ae/Datafolder/Files/Legislation/2025/Cabinet%20Decision%20No.%2065%20of%202020%20on%20FTA%20Services%20Fees%20and%20its%20amendments%20-%20for%20publishing%20%2003%2012%202025.docx.pdf | 2026-11-14 |
| FTA Decision No. 3 of 2024: read for the registration timelines (3 months, 6 months, 31 March for natural persons) | https://tax.gov.ae/Datafolder/Files/Legislation/RE%20FTA%20Decision%20No.%203%20of%202024%20on%20Registration%20Timeline%20for%20Corporate%20Tax%20%20-%20For%20publishing.pdf | 2026-11-14 |
| Cabinet Decision No. 75 of 2023 and amendments (Corporate Tax penalties): read for the late registration (AED 10,000) and other penalty amounts | https://tax.gov.ae/Datafolder/Files/Legislation/Cabinet%20Decision%20No.%2075%20of%202023%20and%20amendments%20-%20For%20Publishing.pdf | 2026-11-14 |
| FTA public clarification CTP006 (July 2025): read for the late registration penalty waiver conditions | https://tax.gov.ae/Datafolder/Files/Pdf/2025/CTP006-Waiver-of-Late-Registration-Administrative-Penalty-02-07-2025.pdf | 2026-11-14 |
| Cabinet Decision No. 40 of 2017 and amendments (VAT penalties), November 2025: read for the late registration and late return penalties | https://tax.gov.ae/Datafolder/Files/Legislation/2025/Cabinet%20Decision%20No.%2040%20of%202017%20and%20its%20amendments%20-%20publishing%2011%202025.pdf | 2026-11-14 |
| Ministerial Decision No. 84 of 2025: read for the AED 50,000,000 audited financial statements test | https://tax.gov.ae/Datafolder/Files/Pdf/2025/MD-No-84-of-2025.pdf | 2026-11-14 |

Not yet confirmed: the effect of Cabinet Decision No. 149 of 2026 is taken from the September 2026 consolidated VAT Executive Regulation, because the Ministry of Finance link to the Decision itself returned 404 on 14 November 2026. The definitions in Cabinet Decision No. 137 of 2026 (minimum excise prices), the top-up tax registration deadline in FTA Decision No. 12 of 2026, the top-up tax payment date and the Official Gazette dates of Ministerial Decision No. 269 of 2026 and Cabinet Decision No. 194 of 2026 were not read. Check these points with one of our partner accountants.
