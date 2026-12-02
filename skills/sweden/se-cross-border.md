---
name: se-cross-border
description: "Use when a person or company crosses the Swedish border for tax. Covers unlimited tax liability for individuals (living in Sweden, a stay of six months in a row, or an essential connection after leaving, presumed for five years for citizens and people who lived here ten years), company residence by registration, the expert tax relief (25% of pay tax-free for up to seven years, 2026 pay floor SEK 88,801 a month, apply within three months), SINK at 22.5% for non-residents in 2026 (20% from 2027) and the option to be taxed as a resident, the ten-year rule on shares for people who leave, company exit taxation and the EEA payment deferral, kupongskatt at 30% on dividends, and EU social security. Tax year 2026. Trigger on: moving to Sweden, leaving Sweden, non-resident, expat, expertskatt, SINK, kupongskatt, exit tax Sweden, väsentlig anknytning, A1. Out of scope: se-income-tax, se-capital-gains, sweden-payroll, se-social-contributions."
version: 0.6
jurisdiction: SE
tax_year: 2026
last_updated: 2026-12-02
category: cross-border
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: cross-border
type: situation-rules
---

# Sweden: cross-border tax for people and companies v0.6 (2026)

Built from the law. Not yet approved.

This skill is the hub for what changes when a person or a company comes into or leaves Sweden. It summarises the rules and points to the detailed skills in this pack. The Swedish income year is the calendar year. The authority is Skatteverket (the Swedish Tax Agency). The main laws are the Income Tax Act (inkomstskattelagen 1999:1229, IL), the Act on Special Income Tax for Non-Residents (lag 1991:586 om särskild inkomstskatt för utomlands bosatta, SINK), the Withholding Tax on Dividends Act (kupongskattelagen 1970:624) and the Tax Procedure Act (skatteförfarandelagen 2011:1244, SFL).

Detail lives elsewhere. Read [se-income-tax](se-income-tax.md) for income tax on a sole trader, [se-capital-gains](se-capital-gains.md) for gains, [sweden-payroll](sweden-payroll.md) for withholding on pay, [se-social-contributions](se-social-contributions.md) for self-employed contributions, and [se-corporate-tax](se-corporate-tax.md) for corporate income tax.

## Who this applies to

### Individuals: unlimited and limited tax liability

The ordinary tests below are subject to the special limited-liability rules in 3 kap. 17 § 2–4 IL for non-Swedish foreign mission or career-consulate personnel who were limited taxable when taking that role, their non-Swedish spouse and children under 18 living with them, and non-Swedish personal servants living with them. Establish those conditions before applying an ordinary residence conclusion. Swedish residence is not decided by a single annual day count. A person is unlimited taxable (obegränsat skattskyldig) if they (3 kap. 3 § IL):

1. are resident (bosatt) in Sweden: Skatteverket reads this as having their real home here, and such a person should be registered in the population register;
2. stay in Sweden on a lasting basis (stadigvarande vistelse): Skatteverket's rule is a stay of at least six months in a row, and short trips home do not break it; or
3. have an essential connection (väsentlig anknytning) to Sweden and lived here before.

([Skatteverket: skattskyldighet](https://www.skatteverket.se/privat/skatter/arbeteochinkomst/sabeskattasdinlon/skattskyldighet.4.65fc817e1077c25b8328000206.html))

**Essential connection after leaving (3 kap. 7 § IL).** Skatteverket weighs: Swedish citizenship, how long the person lived here, whether they are settled in one place abroad, whether they are abroad to study or for health, a year-round home in Sweden, family in Sweden (spouse and children under 18), a business here, holdings that give significant influence over a business here, and real property here. One factor alone can be enough. For five years from the day of departure, a Swedish citizen, or anyone who lived or stayed in Sweden for at least ten years, is presumed to have an essential connection unless they show they do not. After five years the burden moves to Skatteverket. ([Skatteverket: har du flyttat från Sverige?](https://www.skatteverket.se/privat/internationellt/bosattutomlands/harduflyttatfransverige.4.7459477810df5bccdd4800030036.html))

Everyone else is limited taxable (begränsat skattskyldig, 3 kap. 17 § IL).

**Arrival and departure during the year.** Liability runs from the day a person becomes resident or starts a lasting stay, and ends when they are no longer resident and have no essential connection. Income before arrival or after departure is taxed only if it is Swedish-source income caught by the limited liability rules. Employment abroad for at least six months can qualify to the extent the pay is taxed in the work country, provided that taxation does not contravene that country’s law or the treaty. For at least one year in the same country, the exemption can also apply where non-taxation follows local law or administrative practice or an agreement other than a tax treaty; this one-year rule excludes employment by the state, regions, municipalities or Church of Sweden parishes except service exports; it also excludes European Parliament mandates. Qualifying temporary breaks must not fall at the start or end of the foreign employment; Swedish breaks are limited to six days per complete month or 72 days in an employment year (3 kap. 9–10 §§ IL).

### Companies

A legal person is unlimited taxable if it counts as Swedish by registration or, without registration, by the seat of its board or a similar fact (6 kap. 3 § IL). Sweden has no place-of-management test in its domestic law. Foreign legal persons are limited taxable (6 kap. 7 § IL).

## Rates, bands and thresholds

| Item | Amount | Tax year | Source |
|---|---|---|---|
| SINK on pay, pensions and board fees of non-residents | 22.5% of gross taxable income (Lag 2025:1355) | 2026 (income received after 31 Dec 2025) | [SINK 7 §](https://data.riksdagen.se/dokument/sfs-1991-586.text); [Skatteverket: SINK](https://www.skatteverket.se/privat/internationellt/bosattutomlands/sinksarskildinkomstskattforutomlandsbosatta.4.6fdde64a12cc4eee23080002583.html) |
| Ordinary SINK from 2027 | 20% (Lag 2025:1356, in force 1 Jan 2027, for income received after 31 Dec 2026) | 2027 | [SINK 7 §](https://data.riksdagen.se/dokument/sfs-1991-586.text) |
| SINK on qualifying seamen's income | 15% (also remains 15% from 2027) | 2026 | [SINK 7 §](https://data.riksdagen.se/dokument/sfs-1991-586.text) |
| SINK monthly allowance on qualifying social-insurance pension, sickness and activity benefits (child pension is outside the charge) | SEK 3,799 a month (1/12 of 0.77 price base amount) | 2026 | [Skatteverket: belopp och procent 2026](https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html) |
| Non-resident opting to be taxed under IL: municipal tax | 32.38% (average municipal rate) | 2026 | [Skatteverket: belopp och procent 2026](https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html) |
| State income tax on earned income | 20% above taxable earned income of SEK 643,000 (skiktgräns) | 2026 | [Skatteverket: belopp och procent 2026](https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html) |
| Basic deduction (under 66 at the start of the income year) | SEK 17,400 at high incomes, up to SEK 45,600 | 2026 | [Skatteverket: belopp och procent 2026](https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html) |
| Tax on capital income (including ten-year gains assessed as capital and Swedish private-housing rental income) | 30% | 2026 | [Skatteverket: belopp och procent 2026](https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html) |
| Expert tax relief | 25% of pay tax-free, for up to 7 years | 2026 | [11 kap. 22-23 §§ IL](https://data.riksdagen.se/dokument/sfs-1999-1229.text); [Forskarskattenämnden](https://forskarskattenamnden.se/andra-sprak/taxation-of-research-workers-board/about-tax-relief) |
| Expert relief pay floor | more than 1.5 x price base amount a month: at least SEK 88,801 for work starting in 2026 (price base amount SEK 59,200); SEK 89,401 for 2027 starts | 2026 | [Forskarskattenämnden: remuneration rate](https://forskarskattenamnden.se/andra-sprak/taxation-of-research-workers-board/conditions-for-tax-relief/remuneration-rate) |
| Company income tax (also the rate on company exit gains) | 20.6% | 2026 | [65 kap. 10 § IL](https://data.riksdagen.se/dokument/sfs-1999-1229.text); [Skatteverket: belopp och procent 2026](https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html) |
| Kupongskatt on dividends from Swedish shares to non-residents | 30% (treaty may reduce) | 2026 | [Kupongskattelagen 5 §](https://data.riksdagen.se/dokument/sfs-1970-624.text) |
| Interest paid to non-residents | No standalone withholding on passive interest merely because the payer is Swedish; interest attributable to a Swedish permanent establishment follows its assessed business-income rules | 2026 | [3 kap. 18 § and 6 kap. 11 § IL](https://data.riksdagen.se/dokument/sfs-1999-1229.text) |
| Royalties paid to non-residents | No withholding. Taxed by assessment as income of a Swedish permanent establishment if paid from a Swedish business; exempt for qualifying associated EU companies (6 a kap. IL) | 2026 | [6 kap. 11 § and 6 a kap. IL](https://data.riksdagen.se/dokument/sfs-1999-1229.text) |

Under SINK 7 §, fractional kronor (öre) are discarded when computing the tax. The ordinary rate applies to income received after 31 December 2025 at 22.5%, and after 31 December 2026 at 20%; the qualifying seamen’s rate remains 15% in both versions.

Departure alone does not charge unrealised gains on an individual's private holdings. Business assets and deferred transactions require their own exit-tax screen. The departure rule for individuals is the ten-year rule on shares (see the base).

## The taxable base

**Unlimited taxpayers** are taxed on worldwide income (3 kap. 8 § IL). There is no remittance basis.

**Limited taxpayers (individuals)** are taxed in Sweden on, among others (3 kap. 18 § IL and SINK 5 §):

- qualifying employment or assignment income from Swedish activity, Swedish public employment income, fees for membership or alternate membership of boards or similar organs of Swedish legal persons wherever performed, and the pensions and benefits specified in SINK 5 §: ordinarily SINK at 22.5%, subject to the exemptions and IL election. Apply the specific insurance and prior-employment conditions for pensions; a Swedish payer alone does not establish that every pension is taxable;
- income of a Swedish permanent establishment or Swedish real property (business income);
- current income from, and gains on, Swedish private housing and tenant-owner flats (capital income);
- dividends from Swedish companies: through kupongskatt, not SINK.

For work in a Swedish company, a foreign company’s Swedish permanent establishment or the qualifying labour-hire arrangement, SINK 5 § treats business trips abroad as Swedish activity; it also treats other foreign work as Swedish activity if that work is at most half the person’s total working time in the activity in each twelve-month period. Advances on the employment, board and seamen’s income categories are included. Only income that would have been taxable for an unlimited taxpayer is taxable under SINK.

**SINK exemptions (SINK 6, 6 a and 6 b §§).** For non-public employment, the 183-day exemption requires no more than 183 days in Sweden in a twelve-month period, payment by or on behalf of an employer not resident in Sweden, and no charge to its Swedish permanent establishment. The labour-hire exclusion requires work under the client’s control and direction and a client in the listed categories: a business-income taxpayer, a Swedish partnership or foreign fiscally transparent entity with one or more partners unlimited taxable for that income or otherwise taxable for Swedish-permanent-establishment income, or the Swedish state, a municipality or a region. Work for at most 15 consecutive days is outside that labour-hire definition only to the extent Swedish work does not exceed 45 days in the calendar year.

For temporary Swedish employment, employer reimbursement of travel to Sweden at the start, travel home at the end and lodging during the Swedish work is exempt. Qualifying members’ or alternates’ travel for boards or comparable bodies to and from an assignment and related lodging paid by the Swedish legal person have their own exemption. Other expense-reimbursement exemptions require the separate SFL/IL conditions cross-referenced in 6 §; do not extend the travel and lodging rule to every allowance.

SINK also excludes the specified income taxed under the separate A-SINK artist regime, income exempt under a treaty, and Swedish-state employment pay or pension for a citizen of the work country hired by a Swedish authority abroad or abroad for a bilateral-aid field project. These are separate conditions, not a general exemption for all public pay abroad.

**Choosing IL instead of SINK (SINK 4 §).** A non-resident can ask to be taxed under IL for the year. They then pay the average municipal rate (32.38% for 2026) and state tax. The basic deduction uses the earned-income-surplus test in 63 kap. 2 § IL, not gross receipts. The job tax credit has its own applicable earned-income conditions; Skatteverket states that at least 90% of total earned income must be assessed under IL and included in a Swedish final-tax decision. ([Skatteverket: belopp och procent 2026](https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html)) How those are computed is in [se-employee-income-tax](se-employee-income-tax.md).

**The ten-year rule (3 kap. 19 § IL).** A limited taxpayer is taxed on a gain on shares and similar rights (delägarrätter, 48 kap. 2 § IL) and on interests in Swedish partnerships, if they lived in Sweden or stayed here on a lasting basis at any time in the calendar year of the sale or the ten calendar years before. Units in investment funds and special funds are outside the rule, and so are shares held in an investment savings account (ISK), with narrow exceptions set out in 3 kap. 19 §. Interests in foreign fiscally transparent legal persons are also covered. Foreign-issued rights and foreign fiscally transparent interests normally require acquisition while unlimited taxable; replacement rights retain the original acquisition time. That acquisition restriction does not apply to foreign rights or interests replacing Swedish rights or Swedish partnership interests. The ten-year rule applies regardless of income class, so classify the gain before applying the 30% capital-income rate. A tax treaty can limit or remove the right to tax.

**Expert tax relief (11 kap. 22-23 a §§ IL).** For specialist or qualified research/development work that is hard to recruit for in Sweden, or a company-management/key-person role, the person does not take up:

- 25% of pay, fees and benefits from the work; and
- employer reimbursement of moving to and from Sweden, up to two trips a year per person between Sweden and the former home country, and children's school fees (compulsory and upper secondary).

Conditions: the employer is Swedish or a foreign company with a permanent establishment here; the employee is not a Swedish citizen; they were not resident or on a lasting stay in Sweden in the five calendar years before the year work starts; and the stay is meant to last at most seven years. If pay for the work in Sweden is more than 1.5 times the price base amount a month (2026: at least SEK 88,801), the conditions on the work are treated as met. Bonuses and other pay not set as a monthly amount do not count towards the floor. The relief runs for at most seven years from the start of the stay. Forskarskattenämnden (the Taxation of Research Workers Board) decides eligibility. Employer social contributions are also charged on 75% of pay only. ([Forskarskattenämnden: about tax relief](https://forskarskattenamnden.se/andra-sprak/taxation-of-research-workers-board/about-tax-relief); [conditions](https://forskarskattenamnden.se/andra-sprak/taxation-of-research-workers-board/conditions-for-tax-relief))

**Company exit taxation (22 kap. 5 and 7 §§ IL).** Withdrawal taxation (uttagsbeskattning) treats assets as sold at market value when, among other cases, tax liability for the income of a business stops in full or in part (5 § 2), or a treaty means the income is no longer taxed in Sweden (5 § 4), or assets move to a part of the business a treaty exempts (5 § 5). This catches a company that moves its registered seat abroad, and a permanent establishment that moves assets or its business abroad. The gain is taxed at 20.6%.

**Foreign companies' dividends (kupongskattelagen 4 §).** Kupongskatt does not apply to an EU company holding 10% or more under the Parent-Subsidiary Directive, or to a foreign company equivalent to a Swedish company receiving dividends on qualifying business-related shares (näringsbetingade andelar), subject to the equivalent Swedish exemption conditions. The one-year-at-payment condition applies where the holding-time rule in IL 24 kap. 40 § applies to listed shares; do not impose it on every unlisted holding. The EU-parent branch also requires the recipient to meet article 2 of Directive 2011/96/EU, not only the 10% holding. It also does not apply to dividends that belong to a Swedish permanent establishment.

## Deadlines and filing

- **Arrival, population register:** the rule for a person expected to spend their daily rest in Sweden regularly for at least one year is subject to the express exceptions in 4, 5 and 5 a §§ (folkbokföringslagen 1991:481, 3 §). Check any required right of residence or residence permit and the temporary-protection, diplomatic/international-body and foreign-military/NATO category rules before concluding that registration is mandatory. If those conditions are unresolved, hold the registration-eligibility conclusion rather than treating one year alone as sufficient.
- **Arrival, work of six months or more without registration:** the person files a notification for preliminary A tax instead of a SINK application. ([Skatteverket: SINK](https://www.skatteverket.se/privat/internationellt/bosattutomlands/sinksarskildinkomstskattforutomlandsbosatta.4.6fdde64a12cc4eee23080002583.html))
- **SINK:** apply through Skatteverket's e-service (an email address is enough) or form SKV 4350, or the employer applies. A new application is needed for each income year, using one application per payer; Skatteverket handles applications for the next year from December at the earliest. Do not assume an earlier decision covers a changed employment period: obtain the decision and confirm the required update. A person with a SINK decision does not file an income tax return for that income. Without a decision, the employer uses 110% of the applicable preliminary A-tax table deduction, not the SINK percentage. When the decision arrives, apply it to later payments without rewriting the earlier reported withholding. [Skatteverket: employer SINK instructions](https://www.skatteverket.se/foretag/arbetsgivare/internationellanstallning/anstallautlandskarbetskraftforarbeteisverige/sinksarskildinkomstskattforutomlandsbosatta.4.1657ce2817f5a993c3a5b98.html); [SKV 4350, one application per payer](https://www.skatteverket.se/privat/etjansterochblanketter/blanketterbroschyrer/blanketter/info/4350.4.3810a01c150939e893fbe71.html)
- **Expert tax relief:** the application (forms FSN 1220 or FSN 1226) must reach Forskarskattenämnden within three months after work in Sweden starts. A late application is rejected, even by one day. Either the employee or the employer may apply. A change of employer needs a new application. ([Forskarskattenämnden: apply](https://forskarskattenamnden.se/andra-sprak/taxation-of-research-workers-board/apply-for-tax-relief))
- **Departure, population register:** a registered person who will live abroad for a year or more notifies Skatteverket of the move, at least one week before, through the e-service or form SKV 7665. ([Skatteverket: moving away from Sweden](https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/individualsandemployees/movingfromsweden/movingawayfromsweden.4.6bef7d451695d90def41857.html)) The e-service has eligibility restrictions, including married people, people with protected registration data or registered minor children, and moves within the Nordics; use the relevant notification route instead. The English paper form is SKV 7665b. Leaving the register does not end tax liability by itself.
- **Income tax return (individuals, including limited taxpayers with Swedish income outside SINK):** by 2 May the year after the income year (SFL 32 kap. 1 §). When 2 May is a Saturday, Sunday or public holiday the return can be filed on the next weekday (Lag 1930:173, 2 §), so for income year 2026 the date is Monday 3 May 2027. An unlimited taxpayer reports all income, Swedish and foreign.
- **Company exit tax:** the gain is reported in the company's income return for the year of the exit. That return is due by 1 July after a financial year ending 31 December, 1 November after one ending 30 April, 15 December after one ending 30 June, and 1 March after one ending 31 August; a return filed electronically may come in one month later (SFL 32 kap. 2 §). See [se-corporate-tax](se-corporate-tax.md). The payment deferral (anstånd) is granted only on application (SFL 63 kap. 2 §); see Penalties and interest and Cross-border points for how it runs.

## Penalties and interest

([Skatteverket: belopp och procent 2026](https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html))

- **Late income tax return (förseningsavgift):** each fee is SEK 1,250 for individuals and others, and SEK 6,250 for aktiebolag and economic associations (SFL 48 kap. 6 §). A second fee of the same amount is charged if the return is still missing three months after the deadline, and a third after two more months (SFL 48 kap. 7 §). So an individual pays SEK 1,250, then SEK 2,500 in total, then SEK 3,750 in total; a company SEK 6,250, SEK 12,500 and SEK 18,750 in total.
- **Tax surcharge (skattetillägg) for an incorrect statement:** 40% of the tax that would have been understated on final tax; 20% on other taxes (for example VAT and employer contributions); 10% for a timing error on final tax (5% or 2% on other taxes). The same 40% and 20% apply on a discretionary assessment. Where tax should have been withheld and was not, the surcharge is 5% of the amount that should have been withheld.
- **Interest on the tax account (kostnadsränta):** both rates follow the base rate (basränta), which is 125% of the six-month Treasury bill rate with a floor of 1.25% (SFL 65 kap. 3 §). The low rate equals the base rate (65 kap. 4 §); the high rate is the base rate plus 15 percentage points (65 kap. 13 §). The base rate has been 2.5% since 1 December 2024, so the low rate is 2.5% and the high rate 17.5%. The previous source record checked these on 22 October 2026; Skatteverket still showed them when reread on 16 November 2026. The low rate applies to deferred tax (anstånd) and to final tax up to the due date; the high rate to amounts unpaid after the due date through the day when a decision to send the amount to Kronofogden for collection or execution of payment security is registered there. After that registration day, the base rate applies instead (SFL 65 kap. 13 §). The interest is not deductible. ([Skatteverket: ränta på skattekontot](https://www.skatteverket.se/privat/skatter/skattekontobetalaochfatillbaka/rantapaskattekontot.4.18e1b10334ebe8bc80002582.html))
- **Deferred company exit tax:** carries the low cost interest while deferred; on a renewed deferral, interest runs from the day after it is granted (SFL 65 kap. 7 §). Skatteverket may withdraw or reduce the deferral if circumstances change materially (SFL 63 kap. 22 §).

## Cross-border points

**Treaty tie-breaker.** Where a person is unlimited taxable in Sweden and resident in a treaty state, the treaty decides which state is the residence state, and Skatteverket says residence under the treaty decides where most income is taxed. An unlimited taxpayer still reports all income to Skatteverket, even income a treaty exempts. ([Skatteverket: har du flyttat från Sverige?](https://www.skatteverket.se/privat/internationellt/bosattutomlands/harduflyttatfransverige.4.7459477810df5bccdd4800030036.html))

**Double tax relief.** Sweden gives a credit for qualifying foreign tax against Swedish state and municipal tax under the Act on Credit for Foreign Tax (lag 1986:468 om avräkning av utländsk skatt), subject to the Swedish-tax limitation and the treaty branch in 2 kap. 1-2 and 8-10 §§. Do not credit the whole foreign bill without that computation. Treaties can also exempt income outright. Pay for work abroad of six months or more can be exempt under the six-month rule or the one-year rule (3 kap. 9-10 §§ IL).

**Company exit deferral (SFL 63 kap. 14 and 17 §§).** Where the exit taxation arises only under 22 kap. 5 § 2, 4 or 5 IL, and the assets or business move to an EEA state that is in the EU or has a debt-recovery assistance agreement with Sweden, Skatteverket grants deferral of the tax on application. For a 22 kap. 5 § 2 exit, establish the qualifying transfer of still-owned assets from a Swedish permanent establishment, its business, or the registered seat to the EEA. For the treaty branches, the treaty must be with an EEA state. In every case the asset remains in an EEA business and the relevant business has not ceased. Each deferral runs for one year and can be renewed. The maximum deferred amount falls by one fifth each year, so the tax is paid over five years. The deferral cannot exceed the tax on the assets still in the business, so a sale of an asset brings its share of the tax forward.

**Kupongskatt and treaties.** Kupongskatt at 30% is withheld at payment. For a company whose shares are registered with a central securities depository (avstämningsbolag), the depository withholds unless the information it holds shows the recipient is not liable (7 §). For other companies, the payer ordinarily withholds unless the recipient's declaration shows plainly that they are not liable. However, 14 § requires withholding whenever the dividend is paid abroad, even where that ordinary declaration exception would otherwise apply. This payer-withholding duty is separate from final tax liability and any refund entitlement. Where more was withheld than a treaty allows, or from someone not liable, Skatteverket refunds the excess on application (27 §). The rules are in [kupongskattelagen](https://data.riksdagen.se/dokument/sfs-1970-624.text).

**EU social security.** Under Regulation (EC) 883/2004, a person is covered by one country's social security at a time. An employee posted from Sweden to another EU or EEA state, Switzerland or the UK stays in Swedish social insurance for up to 24 months if they were covered in Sweden at least one month before, do not replace another posted worker, and the employer keeps its business in Sweden and the person remains its employee throughout the posting. The employer and employee notify Försäkringskassan before the work starts, and Försäkringskassan issues certificate A1 (forms 6220 and 6221). An extension to 24 months must be applied for before the first period ends; after a posting ends, a new posting to the same country needs a two-month gap. For private employment, someone living in Sweden and working in two or more states normally follows residence-state legislation if at least 25% of working time or pay is there. Below that, employer-seat rules apply and differ for one or several employers. Public employment, mixed employment/self-employment, flight crew and an approved cross-border telework exception have separate branches; obtain the A1 determination rather than applying 25% universally. ([Försäkringskassan: employee who will work abroad](https://www.forsakringskassan.se/english/for-employers/employee-who-will-work-abroad); [Försäkringskassan: jobba i flera länder](https://www.forsakringskassan.se/privatperson/flytta-jobba-studera-eller-fa-vard-utomlands/jobba-utomlands/jobba-i-flera-lander-inom-eu-ees-eller-i-schweiz-och-storbritannien))

**Other skills.** Withholding on pay, SINK decisions in payroll and A1 records are in [sweden-payroll](sweden-payroll.md). Gains on Swedish property and shares are in [se-capital-gains](se-capital-gains.md). Self-employed contributions are in [se-social-contributions](se-social-contributions.md). Company exit and the corporate return are in [se-corporate-tax](se-corporate-tax.md).

## Worked examples

### Example 1: an expert moves to Stockholm in 2026

Lena is a German software architect with no earlier link to Sweden. A Swedish company hires her from 1 February 2026 for four years at SEK 100,000 a month. She had no job in January. Her pay is above the SEK 88,801 floor, so Forskarskattenämnden grants the expert relief on an application made within three months of her start. She becomes resident in February. She earns SEK 1,100,000 from the Swedish job in 2026 and has no other income. She is under 66.

- Exempt part: 25% of 1,100,000 = SEK 275,000.
- Taxable pay: SEK 825,000. She is unlimited taxable for only part of 2026, but all her earned income is Swedish, so the full-year basic deduction applies (63 kap. 4 § second paragraph IL): SEK 17,400 at this level. Taxable earned income: SEK 807,600.
- State income tax: 20% of (807,600 minus 643,000) = SEK 32,920.
- Municipal tax at the 2026 average rate of 32.38%: SEK 261,500.88. Her actual municipality's rate applies, and the job tax credit and other credits come off; see [se-employee-income-tax](se-employee-income-tax.md).
- Without the relief, taxable earned income would be SEK 1,082,600 and state tax SEK 87,920. The relief cuts state tax by SEK 55,000 and the municipal tax base by SEK 275,000.
- Had her earned-income surplus abroad in January been sufficient that the Swedish surplus was not exclusively or almost exclusively her total Swedish and foreign earned-income surplus, her basic deduction would instead be one twelfth of 0.293 price base amount for each calendar month or part-month of unlimited liability (63 kap. 4 § IL). The foreign pay would be outside Swedish tax only if it was not independently caught by the limited-liability source rules. No January amount or new tax result is assumed.

```oa-check
name: Expert relief, SEK 100,000 a month from 1 February 2026
inputs:
  pay: 1100000
  relief_rate: 0.25
  basic_deduction: 17400
  skiktgrans: 643000
  municipal_rate: 0.3238
steps:
  - exempt: pay * relief_rate
  - taxable_pay: pay - exempt
  - taxable_earned: taxable_pay - basic_deduction
  - state_tax: max(taxable_earned - skiktgrans, 0) * 0.20
  - municipal_tax: taxable_earned * municipal_rate
  - state_tax_without_relief: max(pay - basic_deduction - skiktgrans, 0) * 0.20
  - state_tax_saved: state_tax_without_relief - state_tax
expected:
  exempt: 275000.00
  taxable_earned: 807600.00
  state_tax: 32920.00
  municipal_tax: 261500.88
  state_tax_without_relief: 87920.00
  state_tax_saved: 55000.00
```

### Example 2: a non-resident works four months in Sweden under SINK

Tomasz lives in Poland and keeps his home and family there. A Swedish company employs him on a project in Gothenburg from March to June 2026 at SEK 60,000 a month. He stays in Sweden for four months, so he has no lasting stay and is limited taxable. The employer is Swedish, so the 183-day exemption does not apply. Skatteverket issues a SINK decision. The employer also pays his flight to Sweden in March, his flight home in June and his lodging, which are exempt under SINK 6 § 1.

- Taxable pay: 4 x 60,000 = SEK 240,000.
- SINK at 22.5%: SEK 54,000, withheld by the employer. He files no Swedish return for this pay.
- The same pay received in 2027 would bear SINK at 20%: SEK 48,000.
- Whether Poland also taxes the pay, and gives a credit, follows the Sweden-Poland treaty and Polish law.

```oa-check
name: SINK 2026, four months at SEK 60,000
inputs:
  monthly_pay: 60000
  months: 4
  sink_2026: 0.225
  sink_2027: 0.20
steps:
  - pay: monthly_pay * months
  - sink_tax: pay * sink_2026
  - sink_tax_if_2027: pay * sink_2027
expected:
  pay: 240000.00
  sink_tax: 54000.00
  sink_tax_if_2027: 48000.00
```

## Ask the client first

1. Dates in and out of Sweden, where they sleep, and whether any stay in Sweden lasts six months in a row.
2. Citizenship, and how long they lived in Sweden before leaving (ten years or citizenship triggers the five-year presumption).
3. What ties remain in Sweden after leaving: a year-round home, spouse or children under 18, a business, significant shareholdings, real property.
4. For an arrival: who employs them, the contracted monthly pay, the start date (the three-month expert relief deadline runs from it), and whether they lived in Sweden in the five calendar years before.
5. For someone leaving: shares or partnership interests they hold and may sell within ten years, and the treaty with the new country.
6. For a company: where it is registered, and whether it will move its seat, a branch, or assets out of Sweden, and to which state.

## Sources

| Source and scope | URL | Read on |
|---|---|---|
| Read for Inkomstskattelag (1999:1229), as amended to SFS 2026:1393 (3 kap. 3-23 §§, 6 kap. 3-18 §§, 6 a kap., 11 kap. 22-23 a §§, 22 kap. 5 and 7 §§, 63 kap. 3-4 §§, 65 kap. 10 §) | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-11-16 |
| Read for Lag (1991:586) om särskild inkomstskatt för utomlands bosatta, as amended to SFS 2025:1356 (4, 5, 6, 6 a, 6 b and 7 §§, and the transitional rules of 2025:1355 and 2025:1356) | https://data.riksdagen.se/dokument/sfs-1991-586.text | 2026-11-16 |
| Read for Kupongskattelag (1970:624) | https://data.riksdagen.se/dokument/sfs-1970-624.text | 2026-11-16 |
| Read for Skatteförfarandelag (2011:1244), as amended to SFS 2026:1305 (32 kap. 1-2 §§, 48 kap. 6-7 §§ (previous source record dated 2026-10-23; provisions reread 2026-11-16), 63 kap. 2, 14, 17 and 22 §§, 65 kap. 3, 4, 7 and 13 §§) | https://data.riksdagen.se/dokument/sfs-2011-1244.text | 2026-11-16 |
| Read for Lag (1986:468) om avräkning av utländsk skatt | https://data.riksdagen.se/dokument/sfs-1986-468.text | 2026-11-16 |
| Read for Folkbokföringslag (1991:481), 3 § with the required-status and special-category exceptions in 4, 5 and 5 a §§ | https://data.riksdagen.se/dokument/sfs-1991-481.text | 2026-11-16 |
| Read for Lag (1930:173) om beräkning av lagstadgad tid, 2 § (previous source record dated 2026-10-23; provisions reread 2026-11-16) | https://data.riksdagen.se/dokument/sfs-1930-173.text | 2026-11-16 |
| Read for Skatteverket, belopp och procent inkomstår 2026 | https://www.skatteverket.se/privat/skatter/beloppochprocent/2026.4.1522bf3f19aea8075ba21.html | 2026-12-02 |
| Read for Skatteverket, skattskyldighet | https://www.skatteverket.se/privat/skatter/arbeteochinkomst/sabeskattasdinlon/skattskyldighet.4.65fc817e1077c25b8328000206.html | 2026-12-02 |
| Read for Skatteverket, har du flyttat från Sverige? | https://www.skatteverket.se/privat/internationellt/bosattutomlands/harduflyttatfransverige.4.7459477810df5bccdd4800030036.html | 2026-12-02 |
| Read for Skatteverket, moving away from Sweden | https://www.skatteverket.se/servicelankar/otherlanguages/englishengelska/individualsandemployees/movingfromsweden/movingawayfromsweden.4.6bef7d451695d90def41857.html | 2026-11-16 |
| Read for Skatteverket, SINK | https://www.skatteverket.se/privat/internationellt/bosattutomlands/sinksarskildinkomstskattforutomlandsbosatta.4.6fdde64a12cc4eee23080002583.html | 2026-12-02 |
| Read for Skatteverket, ränta på skattekontot | https://www.skatteverket.se/privat/skatter/skattekontobetalaochfatillbaka/rantapaskattekontot.4.18e1b10334ebe8bc80002582.html | 2026-11-16 |
| Read for Forskarskattenämnden, about tax relief | https://forskarskattenamnden.se/andra-sprak/taxation-of-research-workers-board/about-tax-relief | 2026-11-16 |
| Read for Forskarskattenämnden, conditions for tax relief | https://forskarskattenamnden.se/andra-sprak/taxation-of-research-workers-board/conditions-for-tax-relief | 2026-11-16 |
| Read for Forskarskattenämnden, remuneration rate | https://forskarskattenamnden.se/andra-sprak/taxation-of-research-workers-board/conditions-for-tax-relief/remuneration-rate | 2026-11-16 |
| Read for Forskarskattenämnden, apply for tax relief | https://forskarskattenamnden.se/andra-sprak/taxation-of-research-workers-board/apply-for-tax-relief | 2026-11-16 |
| Read for Försäkringskassan, employee who will work abroad | https://www.forsakringskassan.se/english/for-employers/employee-who-will-work-abroad | 2026-11-16 |
| Read for Försäkringskassan, jobba i flera länder inom EU/EES eller i Schweiz och Storbritannien | https://www.forsakringskassan.se/privatperson/flytta-jobba-studera-eller-fa-vard-utomlands/jobba-utomlands/jobba-i-flera-lander-inom-eu-ees-eller-i-schweiz-och-storbritannien | 2026-11-16 |
| Read for the year-bound decision and one application per payer | https://www.skatteverket.se/privat/etjansterochblanketter/blanketterbroschyrer/blanketter/info/4350.4.3810a01c150939e893fbe71.html | 2026-11-16 |
| Read for 110% table withholding before a SINK decision and applying the decision prospectively | https://www.skatteverket.se/foretag/arbetsgivare/internationellanstallning/anstallautlandskarbetskraftforarbeteisverige/sinksarskildinkomstskattforutomlandsbosatta.4.1657ce2817f5a993c3a5b98.html | 2026-11-16 |

| Read for the separately completed native IL 3 kap. 3, 7–10, 17–19 §§; 63 kap. 2–5 §§, including both explicitly dated 3 a versions; and 65 kap. 3–5, 7, 8, 10 §§ in the consolidation through SFS 2026:1929. Selected clauses only, not a whole-Act read; the future 67-age version is not applied in 2026 | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-12-02 |

| Read for the separately completed full SINK 5, 6, 6 a, 6 b and both 7 § versions, plus the 2020:951 and 2025:1355/1356 commencement provisions. Consolidation through SFS 2025:1356; no whole-Act read claimed | https://data.riksdagen.se/dokument/sfs-1991-586.text | 2026-12-02 |

| Read for the separately completed full SFL 32 kap. 1–2 §§ filing deadlines, consolidation through SFS 2026:1305; no broader new SFL read claimed | https://data.riksdagen.se/dokument/sfs-2011-1244.text | 2026-12-02 |

| Read for the separately completed Credit Act 1 kap. 2, 3, 6, 7 §§; 2 kap. 1, 1 a, 2, 7–11 §§ including 10 a–b; and 2024:1127/2025:1354 commencement. Consolidation through SFS 2025:1354; selected ordinary qualification and cap conditions only, not a whole-Act or treaty read | https://data.riksdagen.se/dokument/sfs-1986-468.text | 2026-12-02 |

Not yet confirmed: whether a changed work period for the same payer requires a replacement SINK application in every case (the old text imposed that universally); treaty rates on dividends for specific countries (read the treaty); the treaty tie-breaker order, which is the OECD model wording and must be read in each treaty; the events that end a company exit deferral beyond SFL 63 kap. 17 and 22 §§.

Not yet confirmed for a filing outcome: complete applicable conditions for the expert exemption, remuneration floor and application; the Lena illustration assumes a granted decision. Also retain a non-usable hold on company residence and exit events/deferral, foreign dividend/royalty exemptions and payer duties, registration exceptions, transaction-specific foreign-tax eligibility and additional regime-specific relief conditions, SINK expense exemptions depending on separate SFL/IL tests not implemented here, filing/interest conditions and A1 special-category rules until their complete applicable conditions are established. The ordinary residence tests, SINK/IL election and rates supported by the separately dated authority guidance remain available within that scope; no individual treaty, immigration or social-insurance determination is inferred.
