---
name: ie-non-dom
description: "Use this skill for any question about Ireland's non-dom tax rules. Trigger on: \"Ireland non-dom\", \"Irish non-domiciled\", \"remittance basis Ireland\", \"move to Ireland tax\", \"Irish tax foreign income\", \"Ireland domicile tax\", \"not domiciled Ireland\", \"Irish resident non-dom\", \"Ireland foreign dividends tax\", \"Irish non-dom CGT\". Covers residence and ordinary residence, non-dom eligibility, the remittance basis for foreign income and foreign gains, Irish-source income treatment, CGT for non-doms (33% for disposals up to 6 October 2026, 31% from 7 October 2026, under Financial Resolution No. 3, subject to statutory cessation and any enacted replacement), and the domicile levy for Irish domiciled individuals. Tax year 2026. It does not compare Ireland with the UK regime."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ie-non-dom"
  jurisdiction: "IE"
  tax_year: "2026"
  last_updated: "2026-12-01"
---

# Ireland: tax for people who are not domiciled in Ireland

This skill covers how Ireland taxes an individual who is resident or ordinarily resident in Ireland but not domiciled here. It sets out the residence and ordinary residence tests, the remittance basis for foreign income and foreign gains, what the remittance basis does not cover, and the domicile levy (which applies only to people who ARE Irish domiciled). Figures are for tax year 2026. The Irish tax year is the calendar year, 1 January to 31 December.

## Scope

Who can use the remittance basis in Ireland for tax year 2026, how foreign income and foreign gains are taxed when brought in, residence and ordinary residence, and the domicile levy for Irish domiciled individuals.

### Quick reference

| Item | Position | Where it is proven |
| --- | --- | --- |
| Who can use the remittance basis | An individual who satisfies Revenue that he or she is not domiciled in Ireland | TDM Part 05-01-21A, table below |
| What it covers | Foreign income chargeable under Case III of Schedule D, and gains on assets situated outside the State | TDM Part 05-01-21A and TDM Part 02-01-03, tables below |
| What it never covers | Irish source income; employment income for duties performed in Ireland (taxed under Schedule E and PAYE); income chargeable under Case IV | TDM Part 05-01-21A, table below |
| UK income and gains | Can use the remittance basis: UK income arising on or after 1 January 2008, UK gains on disposals on or after 20 November 2008 | TDM Part 05-01-21, table below |
| Irish citizenship/non-ordinary residence alone | No longer an alternative income-remittance gateway from 2010; a citizen who independently proves non-Irish domicile is not excluded merely by citizenship | TDM Part 05-01-21A, table below |
| Domicile levy | Only for Irish domiciled individuals who meet all four conditions | TDM Part 18C-00-01, table below |
| Law | Taxes Consolidation Act 1997: section 71 (remittance basis for income), section 29 (CGT charge and its subsection 4), sections 819 and 820 (residence and ordinary residence), Part 18C (domicile levy) | Revenue Tax and Duty Manuals cited below |

## Residence: who is resident in Ireland for a tax year

| Item | Value | Note (verbatim, revenue.ie) | Source |
| --- | --- | --- |---|
| Days test, one year | 183 days or more in the tax year | "183 days or more in a tax year or" | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx |
| Days test, two years | 280 days or more across the current and preceding tax year together | "280 days or more in total, taking the current tax year plus the preceding tax year together." | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx |
| Short stay | 30 days or less: not resident under the days tests; check a valid residence election separately | "You will not be resident in Ireland if you are here for 30 days or less in a tax year." | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx |
| A day | Present for any part of a day | "You will be present in Ireland for a day if you are here for any part of a day." | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx |

- The two days tests are joined by OR. Apply the 30-day rule and any valid election as well. A part-day rule does not dispense with Revenue's airside-transit and exceptional force-majeure conditions; do not exclude days merely because travel was delayed.
- The two-year test has a floor. TDM Part 34-00-01 says that if an individual is present for not more than 30 days in a tax year, "that individual will not be resident for that tax year", and "such days are ignored for the purposes of (b) above" (the 280-day test). Source: https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-01.pdf
- Election (often in the year of arrival, section 819(3) of the Taxes Consolidation Act 1997): an individual who is not resident on days can elect to be resident for the year if they are present "with the intention of being resident in the following tax year" AND "barring unforeseen circumstances, you will be resident in Ireland in the following tax year". The election must be made to Revenue in writing. TDM Part 34-00-01 adds: "there is no provision for withdrawal of an election." Source: https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx
- Split-year treatment (section 822 of the Taxes Consolidation Act 1997) is for employment income only. TDM Part 34-00-01: "Split Year Treatment (SYT) applies only to income from an employment." It does not split the year for investment income or gains.

## Ordinary residence

| Item | Value | Note (verbatim, revenue.ie) | Source |
| --- | --- | --- |---|
| Becoming ordinarily resident | After three consecutive tax years of residence, from the beginning of the fourth tax year | "you become ordinarily resident from the beginning of the fourth tax year" | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx |
| Ceasing after leaving | A year ceases to be ordinarily resident once each of its three preceding tax years was non-resident; count tax years, not three anniversaries of departure | "you continue to be ordinarily resident for three consecutive tax years" | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx |
| Other foreign income limit while ordinarily resident but not resident | EUR 3,810 | "If it is more than" this amount, "the full amount is taxable" | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx |

- WHO: an individual who has left Ireland, is no longer resident, but is still ordinarily resident.
- WHAT: subject also to the qualifying non-dom remittance basis and any treaty relief, that individual is within the worldwide-income charge EXCEPT (i) income from a trade or profession no part of which is carried on in Ireland, (ii) income from an office or employment where all the duties (except merely incidental duties) (TDM Part 34-00-01 section 2, which also says that performing the duties in Ireland "for less than 30 days in any tax year may generally be regarded as incidental") are performed outside Ireland, and (iii) other foreign income, such as investment income, of EUR 3,810 or less.
- CLIFF, not allowance within that charge: the limit in the table above is a cliff. The page says "If it is more than €3,810, the full amount is taxable." Above the limit, all of the other foreign income enters the charge, not only the excess; then apply any independently available remittance basis or treaty limitation. Source: https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx
- TDM Part 34-00-01 says a person who becomes ordinarily resident does so "regardless of the individual's residence position for the fourth year", and ceases to be ordinarily resident if "non-resident for three consecutive tax years". TDM Part 34-00-01 adds that a double taxation agreement with the country where the individual is resident "may affect the taxation of such income".
- The same TDM says an individual who is ordinarily resident "is taxable on his/her worldwide gains in that tax year, irrespective of his/her residency status", subject to the remittance basis for a non-domiciled individual's foreign gains (section 29(4), see the CGT section below).
- This rule is separate from domicile. A non-domiciled individual who is ordinarily resident but not resident can still use the remittance basis on foreign income that qualifies (TDM Part 34-00-01 paragraph 4.2: the remittance basis applies to an individual who "although tax resident and/or ordinarily resident in the State, is not Irish domiciled for that tax year").

## Domicile

Domicile is a concept of general law, not a days test. Revenue (domicile page and TDM Part 34-00-01 paragraph 4.1):

- Everyone has a domicile of origin at birth, "usually the domicile of the father".
- "You keep your domicile of origin unless you choose to gain a new domicile."
- To gain a new domicile of choice there must be "clear evidence that the individual has demonstrated a positive intention of permanent residence in the new country and has abandoned the idea of ever returning to live in the" country of the domicile of origin.
- An Irish domicile of origin is hard to lose. TDM Part 34-00-01 gives the example of an individual with an Irish domicile of origin who lives abroad for a number of years and returns: that individual "would not be regarded as ever having abandoned his or her Irish domicile of origin."

Sources: https://www.revenue.ie/en/jobs-and-pensions/tax-residence/domicile-domicile-levy.aspx and https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-01.pdf

## The remittance basis for foreign income

| Item | Position | Note (verbatim, TDM Part 05-01-21A) | Source |
| --- | --- | --- |---|
| Who | A person who satisfies Revenue that he or she is not domiciled in the State | "provides that section 71(1) shall not apply to any person who satisfies Revenue that he or she is not domiciled in the State" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf |
| What is taxed | Foreign income from foreign securities and possessions, on the actual sums received in the State in the tax year | "computed on the full amount of the actual sums received in the State" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf |
| Domicile only, from 2010 | The former citizenship/non-ordinary-residence alternative ended; non-domicile remains the statutory gateway, including for a citizen who proves it | "for 2010 and subsequent tax years, the remittance basis of assessment no longer applies in respect of the foreign income of an Irish citizen not ordinarily resident in the State" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf |
| Not for Irish duties | Foreign employment income for duties performed in Ireland, from 1 January 2006 | "the remittance basis of assessment no longer applies to such income" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf |
| Not for Case IV | Foreign income chargeable under Case IV of Schedule D | "it does not apply to income chargeable under Case IV of Schedule D" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf |
| UK income | UK source income arising on or after 1 January 2008 can use the remittance basis | "the remittance basis may apply to UK source income arising on or after that date to individuals who are non-domiciled in the State" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf |

Rules an assistant gets wrong:

- **The test is domicile, not ordinary residence or nationality alone.** Finance Act 2010 s.9 replaced s.71(2) with the non-domicile-only gateway for 2010 and later years; it did not bar an independently qualifying non-domiciled Irish citizen. Since 2010 the remittance basis applies "only in respect of persons who are not domiciled in the State" (TDM Part 05-01-21A paragraph 2). Revenue's domicile web page still describes it as being for someone "Irish tax resident, but non-ordinarily resident and not domiciled". The TDM is the detailed authority and its own worked example (Mr Brown, resident AND ordinarily resident, US domiciled) applies the remittance basis. Use the TDM rule.
- **Income stays income.** Foreign income that is invested or accumulated is still income when it is later remitted. TDM paragraph 5.3: "the accumulation of income remains income and that it does not cease to be income merely because it is allowed to accumulate."
- **Pre-arrival savings: a Revenue practice with a date.** Strictly, foreign income accumulated before the individual became resident is taxable if remitted after. TDM paragraph 5.4 records "a long-standing Revenue practice" that, for individuals moving to Ireland for the first time (or Irish citizens returning who were non-resident and non-ordinarily resident when the income was earned), "funds accumulated from income earned abroad prior to 1 January in the year that the individual becomes Irish resident will not be liable to income tax even if remitted after that date." The cut-off is 1 January of the year of residence, not the arrival date.
- **Capital is not income.** "a remittance of income is liable to income tax, but a remittance of capital is not liable to income tax (but may be liable to a capital tax)" (paragraph 5.2).
- **Mixed accounts.** "Any remittances out of an account containing capital and income are treated as first coming out of the income part of the fund until such income is fully remitted" (paragraph 5.6). Where the account also holds foreign employment income taxed under Schedule E, a remittance "may be treated as coming in the first instance" from that Schedule E income.
- **Loans repaid abroad.** Section 72 reaches qualifying foreign income applied abroad to an Irish loan/interest, an overseas loan brought into Ireland, or replacement debt. Check its residence/ordinary-residence gateway and loan date: for money loaned on or after 20 February 1997 the rule extends to persons resident OR ordinarily resident. Earlier repayment before importing the loan and arrangements leaving income with the lender can also be caught; do not treat a loan label as proof of clean capital.
- **Transfers to a spouse or civil partner.** Where a qualifying non-domiciled individual uses foreign income abroad to lend/transfer money, or acquire property later transferred, to a spouse or civil partner, sums derived from it received in Ireland on or after 13 February 2013 are attributed to the original individual. The enacted s.71(3B)(b) attaches that date to the Irish receipt, not to the earlier transfer. Thus "the individual (rather than the spouse or civil partner) who made the transfer will be treated as if he or she made the subsequent remittance" (paragraph 3.4, section 6 Finance Act 2013).
- **Section 825B is not the remittance basis** and applied only for tax years 2009 to 2012 (claims first made in 2011 could run to 2015). Do not offer it for 2026.

## The remittance basis for foreign gains (CGT)

| Item | Position | Note (verbatim, Revenue TDM) | Source |
| --- | --- | --- |---|
| Charge | A person resident or ordinarily resident is chargeable on gains accruing in a year of assessment (section 29(2) of the Taxes Consolidation Act 1997) | "a person who is resident or ordinarily resident in the State is chargeable to CGT on gains accruing in a year of assessment" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-01-03.pdf |
| Remittance basis | Section 29(4) disapplies that charge for gains on assets "situated outside the State" accruing to a non-domiciled individual | "disapplies subsection (2) where the gain accrues from the disposal of assets “situated outside the State” to an individual who is not domiciled in the State" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-01-03.pdf |
| Crypto-assets and uncertain situs | Prove that the relevant asset was situated outside Ireland before relying on the remittance basis; do not invent a situs or a final arising-basis charge from missing evidence | "the onus is on the taxpayer to prove where the gain accrued" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-01-03.pdf |

- Irish assets within the charge: non-dom ownership does not confer remittance relief. For someone neither resident nor ordinarily resident, apply the specified-asset scope rather than taxing every Irish asset.
- Foreign losses: under s.29(4)(c), losses on assets situated outside Ireland within this remittance provision are not allowable CGT losses. Under s.29(5), amounts paid, used, enjoyed or brought into Ireland can count, and s.72 loan rules also apply to gains; a bank transfer is not the only possible remittance.
- UK assets: TDM Part 05-01-21 says the remittance basis "applies to UK source chargeable gains arising from disposals made on or after 20 November 2008". Source: https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21.pdf
- Irish citizenship/non-ordinary residence was never an alternative CGT remittance gateway. Section 29(4) requires non-Irish domicile; citizenship alone neither proves it nor excludes an independently qualifying non-domiciled person.
- Sale of a foreign home before arrival: TDM Part 34-00-01 says if the property was disposed of in a tax year when the individual was "neither resident nor ordinarily resident in the State, there will not be a liability to Irish tax when the proceeds from the sale are brought into the State."

### CGT figures for gains that are taxed

| Item | Value | Note (verbatim, revenue.ie) | Source |
| --- | --- | --- |---|
| CGT rate, most gains, disposals on or after 7 October 2026 (provisional) | 31% | "The rate of CGT is 31% for most gains." "Rates for most gains changed on 7 October 2026 to 31%." | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/how-to-calculate-cgt.aspx |
| CGT rate, most gains, disposals up to 6 October 2026 | 33% | "6 October 2026 33%" (historic rates table) | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/how-to-calculate-cgt.aspx |
| CGT rate, development land (unchanged) | 33% | "33% for gains from development land." | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/how-to-calculate-cgt.aspx |

| Item | Value | Note (verbatim, revenue.ie) | Source |
| --- | --- | --- |---|
| Personal exemption, each tax year, after losses | EUR 1,270 | "of your gain or gains (after deducting losses) are exempt from CGT" | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/what-is-exempt-from-cgt.aspx |

| Item | Value | Note (verbatim, revenue.ie) | Source |
| --- | --- | --- |---|
| Revised Entrepreneur Relief rate | 10% | "on gains from the disposal of chargeable business assets" | https://www.revenue.ie/en/gains-gifts-and-inheritance/cgt-reliefs/revised-entrepreneur-relief.aspx |
| Lifetime limit, gains on or after 1 January 2026 | EUR 1,500,000 | "For gains arising on or after 1 January 2026, the lifetime limit increases" | https://www.revenue.ie/en/gains-gifts-and-inheritance/cgt-reliefs/revised-entrepreneur-relief.aspx |
| Lifetime limit, gains 1 January 2016 to 31 December 2025 | EUR 1,000,000 | "of gains arising between 1 January 2016 and 31 December 2025" | https://www.revenue.ie/en/gains-gifts-and-inheritance/cgt-reliefs/revised-entrepreneur-relief.aspx |

The 31% rate comes from Financial Resolution No. 3 of 6 October 2026, which amends section 28(3) of the Taxes Consolidation Act 1997 for "disposals of assets made on or after 7 October 2026" ([Dáil record, 6 October 2026](https://data.oireachtas.ie/akn/ie/debateRecord/dail/2026-10-06/debate/mul@/main.xml)). It has statutory effect under the Provisional Collection of Taxes Act 1927, subject to the earliest statutory cessation event and any enacted replacement. The completed 27 November source check recorded Bill 98 with no Act, Fifth Stage completed on 25 November and the unchanged rate in as-passed clause 41 (formerly clause 36). That is dated evidence, not a claim that Act status was checked on 1 December. Do not assume cessation automatically and retrospectively retaxes earlier disposals at 33%; [ie-cgt](ie-cgt.md) retains the detailed rule. A later disposal/remittance or filing needs the operative position for its relevant dates.

**Remitted foreign gains: the rate follows the disposal date, not the remittance date.** Section 29(4)(b) treats the amounts received in Ireland "as gains accruing when they are received in the State" ([section 29 as enacted](https://www.irishstatutebook.ie/eli/1997/act/39/section/29/enacted/en/html)). That moves the year the gain is charged, not the date of the disposal. The rate change applies only to "disposals of assets made on or after 7 October 2026" (the resolution, and as-passed clause 41(2), formerly clause 36(2), of the [Finance (No. 2) Bill 2026](https://data.oireachtas.ie/ie/oireachtas/bill/2026/98/eng/ver_b/b98b26d.pdf)), and under a contract the disposal is made when the contract is made, or when a conditional contract's condition is met ([section 542 as enacted](https://www.irishstatutebook.ie/eli/1997/act/39/section/542/enacted/en/html)). Revenue's rate table is keyed to the "Date of disposal" ([how to calculate CGT](https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/how-to-calculate-cgt.aspx)). On that operative wording, the 7 October disposal-date boundary governs the 33%/31% comparison; a later cash transfer does not itself change the disposal date. Do not promise either rate for every future remittance regardless of subsequent legislation. Check this point with one of our partner accountants if the operative provision for the actual dates is unresolved.

The EUR 1,270 exemption is per individual and cannot be transferred to a spouse/civil partner. It is after allowable losses, allocated first to higher-rate gains where rates differ, and is not given where relief under s.598 or s.599 is allowed. Do not deduct it twice or treat a disallowed foreign loss as available.

Entrepreneur Relief is conditional: the 2026 EUR 1.5m aggregate counts relevant earlier gains (the 2016–2025 contribution is capped at EUR 1m), not a new allowance on top of them. A sole-trade asset ordinarily needs three continuous ownership years in the preceding five; qualifying shares have a separate 5%/three-continuous-year test, and the managerial/technical director or employee test requires at least 50% working time for three continuous years in five. Investment/land-letting/development exclusions and group conditions must be established. Do not grant the 10% rate merely because an asset is called a business asset. Use [ie-cgt](ie-cgt.md) for the full CGT computation, the provisional status of the 31% rate, reliefs and pay and file dates.

## The domicile levy (Irish domiciled individuals only)

| Item | Value | Note (verbatim, TDM Part 18C-00-01) | Source |
| --- | --- | --- |---|
| Levy, per year | EUR 200,000 | "and is payable annually" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-18c/18c-00-01.pdf |
| Condition 2: world-wide income in the tax year must be more than | EUR 1,000,000 | "an individual must have “world-wide income” in excess of" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-18c/18c-00-01.pdf |
| Condition 3: liability to Irish income tax in the tax year must be less than | EUR 200,000 | "whose liability to Irish income tax in the tax year is less than" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-18c/18c-00-01.pdf |
| Condition 4: market value of Irish property on 31 December in the tax year must be more than | EUR 5,000,000 | "Irish property to which the individual is beneficially entitled in possession on 31 December in the tax year must exceed" | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-18c/18c-00-01.pdf |

- WHO: a "relevant individual" is an individual who meets ALL four conditions, joined by AND in TDM paragraph 2.1: domiciled in Ireland in the tax year; world-wide income above the income figure in the table above; Irish income tax liability below the tax figure in the table above; and Irish property on 31 December above the property figure in the table above. A non-domiciled individual is never liable.
- Residence does not matter: "residence or ordinary residence status is not a factor in determining whether they are considered to be a" relevant individual (TDM Part 34-00-01 paragraph 4.3).
- World-wide income uses the s.531AA definition, not simply taxable income after reliefs: income from all sources as estimated under the Tax Acts with the specified exempt/disregarded amounts restored and statutory adjustments. Capital allowances and losses are not deducted; the specified maintenance deductions require their own conditions. It is worked out "on the basis that the individual is resident in the State for the year, regardless of their actual tax residence status for that year".
- Irish property is valued with no deduction for debts. TDM: "no deduction shall be made from the market value for any debts or encumbrances". Shares in a company that wholly or mainly carries on a trade (or in a holding company that derives its value from such subsidiaries) are excluded (Revenue domicile page). Shares in non-Irish incorporated companies "do not constitute Irish property" unless "the whole or greater part of the market value of the shares in such companies is attributable, directly or indirectly to property situate in the State", in which case "those shares will be deemed to be Irish properties", subject to the condition that the non-Irish company would be a close company if incorporated in Ireland (TDM paragraph 4.2).
- Credit: Irish income tax paid for the year is a credit against the levy "but only to the extent that such income tax has been paid at the same time as, or before, the domicile levy for that year is paid" (section 531AC of the Taxes Consolidation Act 1997). USC and PRSI cannot be offset against the levy, and neither is included in the EUR 200,000 income-tax-liability test. For that liability test, use Irish income tax before the relevant foreign tax credit; for the levy credit, use the qualifying Irish income tax actually paid at or before payment of the levy.
- Anti-avoidance: property transferred on or after 18 February 2010 for less than market value to a spouse, civil partner, minor children (or the minor children of their civil partner), a discretionary trust or a foundation is treated as the transferor's property on each valuation date.
- Pay and file: Form DL1, on a self-assessment basis, "on or before 31 October in the year following the valuation date". The valuation date is 31 December. The administrative extension is for someone paying the relevant income-tax balance through ROS who wishes to avail of its credit against the levy. Use only the published extension for the relevant year; no 2027 ROS date is supplied here.

The older comparison with UK non-dom/FIG, UK CGT exemption and Malta minimum-tax claims is not a basis for an Irish answer. Do not infer a blanket zero minimum charge or exemption from other Irish taxes from non-dom status. Check this point with one of our partner accountants. UK and Malta outcomes require their separate jurisdictional Guides.

## Ask the client first

- Which tax years were you present in Ireland, and how many days in each, including the year before arrival?
- Where were you born, where was your father domiciled at your birth, and do you intend to stay in Ireland permanently or to return to another country?
- Are you an Irish citizen, and have you ever been Irish domiciled?
- What foreign income and foreign assets do you have, where are they located, and which bank accounts hold income, capital or a mix of both?
- What money or property have you brought into Ireland in the year, from which account, and have you transferred foreign funds to a spouse or civil partner or used them to repay a loan?
- Do you work for a foreign employer, and on how many days did you perform the duties in Ireland?

## The method, step by step

1. Fix the tax year (calendar year) and count days present in Ireland for that year and the year before, under section 819 of the Taxes Consolidation Act 1997. Apply the 183-day test OR the 280-day test, ignoring a year of 30 days or less. Check whether an election under section 819(3) was made in writing for the year of arrival. Source: https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx
2. Fix ordinary residence under section 820 of the Taxes Consolidation Act 1997: three consecutive resident years make the individual ordinarily resident from the start of the fourth; three consecutive non-resident years end it. Source: https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx
3. If neither resident nor ordinarily resident, use the appropriate non-resident income rules and the specified Irish-asset CGT scope, not a blanket charge on every asset called Irish. The CGT categories include Irish land/minerals, specified branch/agency assets, relevant unquoted land-rich shares and continental-shelf rights. Hand off to `ie-income-tax-form11` or `ie-cgt` for the actual liability.
4. Establish domicile from the facts (domicile of origin, any domicile of choice, evidence of intention). The individual must satisfy Revenue that he or she is not domiciled in Ireland. An Irish citizen is not excluded by citizenship alone, but non-ordinary residence no longer gives the remittance basis (from 2010). Source: https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-01.pdf
5. Sort each income source. Irish source income: taxed in full. Employment income for duties performed in Ireland: Schedule E and PAYE, taxed in full even if the employer is foreign. Case IV income: taxed in full. Foreign income under Case III (foreign investment income, foreign rents, the part of a foreign employment performed outside Ireland): remittance basis. Source: https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf
6. Trace the money brought into Ireland in the tax year. Treat mixed accounts as income first. Apply the 1 January pre-residence practice to income earned before the year of residence. Check section 72 loans and transfers to a spouse or civil partner. Source: https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf
7. Sort each gain within the established chargeability and asset classification. A qualifying resident/ordinarily resident non-dom's foreign gain is charged on amounts received under s.29(4)/(5); establish disposal date and the operative rate, available losses and exemption. Irish assets do not acquire remittance relief merely from non-dom ownership. Do not grant a crypto/uncertain-situs result without evidence. Check this point with one of our partner accountants. Source: https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-01-03.pdf
8. If the individual IS Irish domiciled, test the four domicile levy conditions together and, if all are met, file Form DL1 and pay by the date above, after crediting Irish income tax already paid. Source: https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-18c/18c-00-01.pdf
9. If the individual has left Ireland but is still ordinarily resident, apply the three income exceptions and the EUR 3,810 cliff, together with independently available non-dom remittance treatment and the actual double taxation agreement. Source: https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx

## Worked cases

### Case 1: foreign income, remittance basis

Assume non-Irish domicile, residence and ordinary foreign-rental Case III classification are established, with no special regime or untraced mixed-fund receipt. The individual resident in Ireland in 2026 has the given EUR 100,000 of foreign rental income (Case III) and brings EUR 30,000 of it into Ireland in the year. On the remittance basis (section 71 TCA 1997) only the EUR 30,000 remitted is taxed in Ireland; the other EUR 70,000 is not taxed while it stays abroad. Irish employment income would be taxed in full whatever is remitted.

```oa-check
name: Ireland 2026 remittance basis foreign income
inputs:
  foreign_income: 100000
  remitted: 30000
steps:
  - taxable_in_ireland: min(remitted, foreign_income)
  - kept_abroad_untaxed: foreign_income - taxable_in_ireland
expected:
  taxable_in_ireland: 30000
  kept_abroad_untaxed: 70000
```

### Case 2: a foreign gain remitted, disposal after 7 October 2026

The same person sells ordinary foreign shares on 1 December 2026 for the given gain of EUR 50,000 and remits all of the proceeds. Assume the shares are proved situated outside Ireland, the gain is within ordinary CGT rather than a special fund regime, no relief or available loss changes it, the full personal exemption remains unused, and the stated provisional rate is operative for the disposal. The financial inputs are unchanged. The remitted gain is chargeable; after the EUR 1,270 personal exemption, CGT at 31% (the provisional rate for disposals from 7 October 2026 under Financial Resolution No. 3) is EUR 15,106.30. Had the disposal been on 6 October 2026, the rate would be 33% (EUR 16,080.90). The disposal date decides the rate.

```oa-check
name: Ireland 2026 remitted foreign gain CGT before and after 7 October
inputs:
  gain: 50000
  exemption: 1270
steps:
  - chargeable: gain - exemption
  - cgt_31: round(chargeable * 0.31, 2)
  - cgt_33: round(chargeable * 0.33, 2)
expected:
  chargeable: 48730
  cgt_31: 15106.30
  cgt_33: 16080.90
```

## When to refuse or refer

- Domicile is disputed, or the client claims to have acquired or abandoned an Irish domicile. Do not determine domicile from passport, birthplace, property purchase or years abroad alone. Check this point with one of our partner accountants.
- Crypto-assets, trusts, offshore companies or foundations, uncertain asset situs, or funds whose income/capital character cannot be traced: do not supply a specific remittance or arising-basis result. Check this point with one of our partner accountants.
- Possible domicile levy cases: use the supported four-condition screen and credit/payment rules above, but do not infer disputed valuations, trading-company exclusions or a final liability from incomplete facts. Check this point with one of our partner accountants.
- Double taxation agreement relief, split-year employment claims and foreign employment income partly performed in Ireland. Route the computation to `ie-income-tax-form11` and refer treaty positions.
- Gift and inheritance questions for non-domiciled individuals: route to `ie-cat`.
- Questions about the UK regime: this skill covers Ireland only. Do not compare figures with the UK from this skill.

## Sources

Matching 14 November source quotations and the 23 October independent review are retained for unchanged rules; the completed 27 November CGT ledger supplies matching operative rate, exemption and relief clauses. Selected missing remittance, ordinary-residence and levy conditions were actually read on 1 December 2026. A URL alone or an unavailable status response is not treated as a completed read.

| Source | What was read | URL | Read on |
|---|---|---|---|
| Revenue, How to know if you are resident for tax purposes | Read for the 183 and 280 day tests, 30 days, part of a day | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx | 2026-11-14 |
| Revenue, How to know if you are ordinarily resident for tax purposes | Read for three years in and out, EUR 3,810 limit | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx | 2026-11-14 |
| Revenue, What is domicile and the domicile levy? | Read for domicile and the levy overview | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/domicile-domicile-levy.aspx | 2026-11-14 |
| Revenue TDM Part 34-00-01, Provisions Relating to Residence of Individuals | Read for residence rules | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-34/34-00-01.pdf | 2026-12-01 (selected clauses) |
| Revenue TDM Part 05-01-21A, The Remittance Basis of Assessment | Read for the remittance basis: who, what it covers, Irish citizens from 2010 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf | 2026-12-01 (selected clauses) |
| Revenue TDM Part 05-01-21, The remittance basis as regards UK source income and gains | Read for UK income from 1 January 2008, UK gains from 20 November 2008 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21.pdf | 2026-11-14 |
| Revenue TDM Part 02-01-03, Taxation of Crypto-Asset Transactions (section 8, remittance basis) | Read for section 8, crypto and the remittance basis | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-02/02-01-03.pdf | 2026-11-14 |
| Revenue TDM Part 18C-00-01, Domicile Levy | Read for the levy of EUR 200,000 and its four conditions (EUR 1,000,000, EUR 200,000, EUR 5,000,000) | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-18c/18c-00-01.pdf | 2026-12-01 (selected clauses) |
| Revenue, How to calculate CGT | Read for 31% from 7 October 2026, 33% before, development land 33% | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/how-to-calculate-cgt.aspx | 2026-11-14 |
| Revenue, What is exempt from CGT | Read for the EUR 1,270 personal exemption | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/what-is-exempt-from-cgt.aspx | 2026-11-14 |
| Revenue, Revised Entrepreneur Relief | Read for 10% and the EUR 1,500,000 and EUR 1,000,000 lifetime limits | https://www.revenue.ie/en/gains-gifts-and-inheritance/cgt-reliefs/revised-entrepreneur-relief.aspx | 2026-11-14 |
| Dáil Éireann debate, 6 October 2026, Financial Resolution No. 3 (Capital Gains Tax) | Read for Financial Resolution No. 3 (31% CGT from 7 October 2026) | https://data.oireachtas.ie/akn/ie/debateRecord/dail/2026-10-06/debate/mul@/main.xml | 2026-11-14 |
| Taxes Consolidation Act 1997, section 29 as enacted | Read for section 29(4) remittance of gains | https://www.irishstatutebook.ie/eli/1997/act/39/section/29/enacted/en/html | 2026-12-01 (selected clauses) |
| Taxes Consolidation Act 1997, section 542 as enacted (time of disposal) | Read for time of disposal | https://www.irishstatutebook.ie/eli/1997/act/39/section/542/enacted/en/html | 2026-11-14 |
| Finance (No. 2) Bill 2026 (Bill 98 of 2026), as initiated, section 36 | Read for section 36 (31% rate) of the Bill as initiated | https://data.oireachtas.ie/ie/oireachtas/bill/2026/98/eng/initiated/b9826d.pdf | 2026-11-14 |
| Oireachtas, Finance (No. 2) Bill 2026 (Bill 98) page | Historical 14 November reading only: Committee Stage information then; superseded by the dated 27 November status evidence below | https://www.oireachtas.ie/en/bills/bill/2026/98/ | 2026-11-14 |
| Finance Act 2010 s.9 | Read actual non-domicile-only replacement of s.71(2), applicable from 2010 onwards | https://www.irishstatutebook.ie/eli/2010/act/5/section/9/enacted/en/html | 2026-12-01 |
| TCA 1997 ss.71/72/820 | Read selected income-remittance, loan and ordinary-residence clauses alongside operative amendments | https://www.irishstatutebook.ie/eli/1997/act/39/section/71/enacted/en/html; https://www.irishstatutebook.ie/eli/1997/act/39/section/72/enacted/en/html; https://www.irishstatutebook.ie/eli/1997/act/39/section/820/enacted/en/html | 2026-12-01 |
| Finance Act 2013 s.6 | Read actual s.71(3B) spouse/civil-partner rule; date attaches to Irish receipt | https://www.irishstatutebook.ie/eli/2013/act/8/section/6/enacted/en/html | 2026-12-01 |
| Finance (No.2) Act 2008 s.42 | Read deletion of UK exclusion in s.29(4), disposal-date commencement | https://www.irishstatutebook.ie/eli/2008/act/25/section/42/enacted/en/html | 2026-12-01 |
| CGT rate and Bill status: completed canonical proof reused | Actual 27 November API: no Act; Fifth Stage 25 November; as-passed clause 41, not a fresh 1 December status read | https://api.oireachtas.ie/v1/legislation?bill_year=2026&bill_no=98&limit=1; https://data.oireachtas.ie/ie/oireachtas/bill/2026/98/eng/ver_b/b98b26d.pdf | 2026-11-27 |
| CGT exemption/relief operative amendments: completed canonical proof reused | 601(3)/(5), euro amount; s.597AA current 2026 cap and qualification | https://www.irishstatutebook.ie/eli/1997/act/39/section/601/enacted/en/html; https://www.irishstatutebook.ie/2025/en/act/pub/0018/sec0051.html | 2026-11-27 |

Not yet confirmed: **specific nonusable outcomes** include disputed domicile, untraceable mixed funds or asset situs, treaty/split-year application, a disputed levy valuation/classification, and an operative rate for a later remittance or filing where the statutory position cannot be established. Check this point with one of our partner accountants. No automatic retrospective 33% fallback or fresh Act-status assertion is made. The core income-remittance method and conditional gain examples remain available on their stated facts.

> **Working paper only.** Irish domicile determination is fact-specific and can have significant gift and inheritance tax implications in addition to income tax. Engage a qualified Irish tax adviser.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-01. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ie-non-dom` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ie-non-dom. If neither is available, confirm every figure against the official source pages cited above before relying on it.
