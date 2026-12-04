---
name: ie-freelance-intake
description: "ALWAYS USE THIS SKILL when a user asks for help preparing an Irish tax return AND mentions freelancing, self-employment, sole trader, LTD, contractor, or PSC in Ireland. Trigger on phrases like \"Ireland tax return\", \"Form 11 Ireland\", \"Form 12 Ireland\", \"Irish sole trader\", \"Irish LTD CT1\", \"ROS Revenue Online Service\", \"self-assessment Ireland\", \"preliminary tax Ireland\", \"PRSI Class S\", \"USC Ireland\", \"Irish VAT registration\", \"Pillar Two QDMTT Ireland\", or any similar phrasing where the user is an Irish tax resident self-employed individual, sole trader, partner, or small LTD director-shareholder. This is the REQUIRED entry point for the Irish freelance / SME workflow , every downstream skill in the stack (ie-income-tax-form11, ie-preliminary-tax, ie-prsi-class-s, ie-usc, ie-vat-return, ie-corporation-tax, ie-paye, ie-payroll, ie-cgt, ie-cat, ie-formation, ie-return-assembly) depends on this skill running first. Uses ask_user_input_v0-style structured questions. Irish tax residents "
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ie-freelance-intake"
  jurisdiction: "IE"
  tax_year: "2026"
  last_updated: "2026-12-02"
---

# Ireland freelance and small business tax intake

This skill is the first step for an Irish-resident self-employed person, sole trader, partner, or director-shareholder of a small private company limited by shares (LTD), including a one-person service company. It asks the questions that decide which Irish return applies and which other skills to load, then hands a structured intake package to `ie-return-assembly`. Figures are for tax year 2026. The Irish tax year is the calendar year, 1 January to 31 December. The historical autumn-2026 package concerned the 2025 Form 11/balance and 2026 preliminary tax; its 31 October and qualifying 18 November 2026 dates are past at this read. The ordinary 2026 return/balance and 2027 preliminary-tax date is 31 October 2027; no future ROS extension is assumed. Establish the return and payment years separately. This skill holds only the few figures that decide routing. Rates, bands and credits live in the sibling skills named below, so they are not repeated here.

## Scope

The intake orchestrator for Irish-resident self-employed individuals, sole traders, partners, and small LTD director-shareholders, including personal service companies. Produce the applicable structured intake package; reuse a complete existing intake rather than forcing every returning taxpayer through these questions again.

Job: (1) confirm the taxpayer is Irish tax resident, (2) capture domicile, which decides whether the remittance basis is possible, and ordinary residence, which `ie-non-dom` needs for other rules, (3) classify the regime (sole trader or partnership: Form 11 income tax, PRSI Class S and USC; LTD: Corporation Tax for the company plus the director's own return), (4) list the downstream skills to run, (5) hand off to `ie-return-assembly`. Outputs are addressed to a qualified Irish tax professional (for example a Chartered Tax Adviser of the Irish Tax Institute, an ACA, ACCA or CPA, or an AITI-qualified agent registered on ROS). That professional signs off. This skill is not the preparer of record.

Sibling destinations (the catalogue confirmation dated 2 October 2026 is historical, not a new live check): `ie-income-tax-form11`, `ie-usc`, `ie-prsi-class-s`, `ie-preliminary-tax`, `ie-vat-return`, `ie-corporation-tax`, `ie-payroll`, `ie-cgt`, `ie-cat`, `ie-non-dom`, `ie-formation`, `ie-return-assembly`.

## Ask the client first

These answers change routing. Read the available record and documents first; ask only for missing or contradictory facts.

- How many days were you in Ireland in the tax year, and in the year before? Did you arrive in or leave Ireland during the year?
- Where were you born and where is your permanent home? Have you been tax resident in Ireland for each of the last three tax years?
- Do you trade in your own name, in a partnership, or through a company? If a company, what share do you own or control, including through a holding company?
- Which tax year are we working on: the 2025 return being filed now, the 2026 year, or both?
- What was your qualifying turnover excluding VAT in the current and previous calendar years, with the goods/services split? Capture linked suppliers, acquisitions and received foreign services separately.
- Do you have employees, pay subcontractors in construction, forestry or meat processing, or work mainly for one client?

## Section 1: Quick reference, the routing figures

Only the figures that decide routing are here. Each table is one official page.

### Revenue, Who should register for Income Tax self-assessment?

| Item | Value | Note (verbatim from the page) |
| --- | --- | --- |
| Source | all figures below | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/register-it-self-assessment.aspx |
| Must register for self-assessment if TAXABLE non-PAYE income is more than | EUR 5,000 | "You must register for self-assessment if: your taxable non-PAYE income exceeds €5,000 or your gross non-PAYE income exceeds €30,000." Source: https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/register-it-self-assessment.aspx |
| OR must register if GROSS non-PAYE income is more than | EUR 30,000 | "your gross non-PAYE income exceeds €30,000. Note To declare non-PAYE income that does not exceed the above amounts, please submit a Form 12 online using myAccount" Source: https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/register-it-self-assessment.aspx |

The two tests are joined by OR: crossing either one means the person must register for self-assessment. Both say "exceeds", so income exactly at a limit does not trigger that test. Below both limits, PAYE side income must also be actually collected through adjusted credits/rate band or fully taxed at source under the DIRT rule. Check the director/jointly assessed spouse or civil-partner exception, including effectively dormant companies. Nil profits after allowances/reliefs do not automatically remove chargeability; the threshold definition excludes social welfare payments/pensions and legally enforceable maintenance. Limits alone do not prove Form 12 eligibility. The same page also says a person "should" register if they are self-employed, or if their only or main income is rental, investment, foreign income (including foreign pensions), maintenance, PAYE-exempt fees, or profits from share options or share incentives ([Revenue, register for self-assessment](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/register-it-self-assessment.aspx)). So the page says a self-employed person "should" register, and the "must" limits in the table catch anyone whose non-PAYE income passes either of them. A self-employed client below both limits: flag for the reviewer rather than assume Form 12. Route every self-assessed client to `ie-income-tax-form11`.

### Revenue, domestic VAT threshold gateways

| Item | Value | Note (verbatim from the page) | Official source |
| --- | --- | --- | --- |
| Source | all figures below | https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/persons-required-register-goods-services-abroad.aspx | https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/persons-required-register-goods-services-abroad.aspx |
| Threshold, persons supplying services only | EUR 42,500 | "€42,500 in the case of persons supplying services only." | same |
| Threshold, goods at the reduced or standard rate that the person manufactured or produced from zero-rated materials (same amount as services) | EUR 42,500 | "€42,500 for persons supplying goods liable at the reduced or standard rates which they have manufactured or produced from zero rated materials." | same |
| Threshold, persons supplying goods | EUR 85,000 | "€85,000 for persons supplying goods." | same |
| Threshold, goods and services together where goods are at least the share of turnover in the next row (other than the zero-rated-materials goods above) | EUR 85,000 | "€85,000 for persons supplying both goods and services where 90% or more of the turnover is from the supplies of goods" | same |
| Share of turnover from goods needed for the goods threshold to apply to a mixed business | 90% | "90% or more of the turnover is from the supplies of goods other than goods referred to above." | same |
| Distance-sales/TBE gateway: establishment, current/prior-year, place-of-supply and OSS conditions go to the VAT Guide; EUR 10,000 alone is insufficient | EUR 10,000 | "€10,000 for taxable persons making mail-order or intra-Community distance sales of goods and cross-border Telecommunications, Broadcasting and Electronic (TBE) services into the State." | https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/elect-register-vat.aspx |
| Eligible otherwise non-accountable acquisitions: actual/likely continuous 12-month test; new transport/excise goods and statutory exceptions excluded | EUR 41,000 | "€41,000 for persons making acquisitions from other European Union (EU) Member States." | https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/elect-register-vat.aspx |

How to read the VAT table:

- Subject to supply, current/prior-year and separate-gateway conditions below, registration is obligatory when qualifying annual turnover "exceeds" the threshold. Below it, the person "may elect to register for VAT" ([Revenue, VAT thresholds](https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/persons-required-register-goods-services-abroad.aspx)).
- For the ordinary domestic small-supplier exception, turnover must not have exceeded the applicable threshold in either the current calendar year or the previous calendar year. Annual turnover excludes VAT and disposals of tangible/intangible capital assets; it includes the specified taxable/property/financial/insurance supplies, with the incidental-transaction exception. Controlled suppliers' same-class goods or same-nature services can require aggregation ([Revenue, VAT thresholds](https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/persons-required-register-goods-services-abroad.aspx)).
- A mixed business uses the goods threshold only if goods are 90% or more of turnover (the share in the table above). Otherwise the services threshold applies.
- VAT establishment is distinct from individual tax residence. Do not infer a non-established supplier's exemption or VAT SME eligibility from turnover alone; route actual establishment, domestic/Union thresholds and transaction conditions ([Revenue, non-established businesses](https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/option-to-tax-lettings.aspx)). This skill refuses non-residents anyway (Section 8).
- For start-up costs or a potential voluntary election, establish registration and deduction eligibility with the VAT Guide; an election does not itself prove a recoverable amount ([Revenue, Who should register for VAT?](https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/index.aspx)).
- An exempt/non-accountable business still needs acquisitions and received-services gateways checked. There is no registration threshold for received services taxable in Ireland; accountability does not itself give input-tax deduction entitlement ([Revenue, Who should register for VAT?](https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/index.aspx)).

Route every VAT question, including rates, VAT3 returns and the reverse charge, to `ie-vat-return`.

### Department of Social Protection, SW14 PRSI Contribution Rates and User Guide, January 2026

| Item | Value | Note (verbatim from the page) | Official source |
| --- | --- | --- | --- |
| Source | all figures below | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf |
| Self-employed contributors pay Class S if annual income is this amount or more | EUR 5,000 | "Self-employed contributors with annual income of €5,000 or over pay Class S PRSI" | same |

The income floor says "or over", but age, reckonable base, class/excluded populations and applicable-country coverage must also be established; EUR 5,000 alone does not establish liability. That is a different direction from the self-assessment test above, which says "exceeds". The two tests share a number but are different rules. Route the Class S rate and minimum contribution to `ie-prsi-class-s`.

### Department of Social Protection, PRSI and Family Employment

| Item | Value | Note (verbatim from the page) | Official source |
| --- | --- | --- | --- |
| Source | all figures below | https://www.gov.ie/en/department-of-social-protection/publications/prsi-and-family-employment/ | https://www.gov.ie/en/department-of-social-protection/publications/prsi-and-family-employment/ |
| Shareholding at or above which a proprietary director is classified as self-employed for PRSI (directly or indirectly) | 50% | "From 1 July 2013 proprietary directors who own or control 50% or more of the shareholding of a company, either directly or indirectly e.g., through a holding company, are classified as self-employed and liable to pay PRSI at Class S." | same |

A director who owns or controls 50% or more (the share in the table above), counting shares held through a holding company, meets this director classification; confirm age, contribution base and coverage before determining liability. A director below that share is not classified by this rule: refer the classification to `ie-prsi-class-s` and the reviewer.

### Revenue, Tax and Duty Manual Part 42-04-13, PAYE Taxpayers and Self-Assessment

| Item | Value | Note (verbatim from the page) | Official source |
| --- | --- | --- | --- |
| Source | all figures below | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-42/42-04-13.pdf | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-42/42-04-13.pdf |
| Share of a company's share capital above which a director (controlling it directly or indirectly) is a proprietary director and a chargeable person who files Form 11 | 15% | "A proprietary director is a director who can control, either directly or indirectly, more than 15% of the share capital of a company. All proprietary directors are ‘chargeable persons’ and must be set up on Revenue’s record for the issue of a self-assessment return." | same |

This is the income tax test for which directors must file Form 11. It is a different rule from the PRSI Class S shareholding test in the table above: see Section 4.5. A director above the share in this table is a proprietary director and a chargeable person; route the director's own return to `ie-income-tax-form11`. A director at or below it still needs the other chargeability and collection conditions checked; Form 12 is not automatic.

### Revenue, What is preliminary tax?

| Item | Value | Note (verbatim from the page) | Official source |
| --- | --- | --- | --- |
| Source | all figures below | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/preliminary-tax.aspx | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/preliminary-tax.aspx |
| Option 1: share of the tax due for the CURRENT tax year | 90% | "90% of the tax due for that tax year" | same |
| Option 2: share of the tax due for the immediately PREVIOUS tax year | 100% | "100% of the tax due for the immediately previous tax year" | same |
| Option 3: conditional qualifying-scheme comparator for the PRE-PRECEDING year, excluding a nil comparator | 105% | "105% of the tax due for the tax year preceding the immediately previous tax year" | same |
| Due date | 31 October of the tax year in question | "You must pay this by 31 October of the tax year in question." | same |

Preliminary tax covers Income Tax, USC and applicable PRSI. Use the lowest applicable statutory comparator, with joint-assessment and special-relief adjustments. The 105% option requires the qualifying statutory direct-debit scheme and a non-nil actual/deemed pre-preceding comparator, not just a bank debit. The scheme-condition conflict retained by the completed preliminary-tax Guide is not decided by intake. Check this point with one of our partner accountants. In the first year in self-assessment the client can choose either the previous-year option (usually nil, so generally nothing to pay) or the current-year option ([Revenue, preliminary tax](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/preliminary-tax.aspx)). Route the calculation to `ie-preliminary-tax`.

### Revenue eBrief No. 034/26, Pay and File Extension Date 2026

| Item | Value | Note (verbatim from the page) | Official source |
| --- | --- | --- | --- |
| Source | all figures below | https://www.revenue.ie/en/tax-professionals/ebrief/2026/no-0342026.aspx | https://www.revenue.ie/en/tax-professionals/ebrief/2026/no-0342026.aspx |
| Extended date for the 2025 Form 11 balance and 2026 preliminary tax, ONLY if the 2025 Form 11 is filed AND the payment is made through ROS | 18 November 2026 | "the due date is extended to Wednesday 18 November 2026." | same |
| Date where the client does not both file and pay through ROS | 31 October 2026 | "the required date to submit both returns and payments is no later than 31 October 2026." | same |

By 31 October in a tax year the client must pay preliminary tax for that year, file the self-assessment return for the previous year, and pay any balance for the previous year ([Revenue, pay and file](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx)). A late return carries a surcharge. Route surcharge and interest questions to `ie-income-tax-form11` and `ie-preliminary-tax`.

### Revenue, When and how do you pay and file CGT?

| Item | Value | Note (verbatim from the page) | Official source |
| --- | --- | --- | --- |
| Source | all figures below | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/when-and-how-do-you-pay-and-file-cgt.aspx | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/when-and-how-do-you-pay-and-file-cgt.aspx |
| Pay date, disposals 1 January to 30 November (initial period) | 15 December of the same year | "1 January and 30 November (the initial period), you must pay CGT by 15 December of the same year" | same |
| Pay date, disposals 1 December to 31 December (later period) | 31 January of the next year | "1 December and 31 December (the later period), you must pay CGT by 31 January of the next year." | same |
| CGT return | by 31 October of the following year | "You must file your CGT Return on, or before, 31 October of the year that follows the date of disposal." | same |

CGT is paid on its own dates, not with the Income Tax balance ([Revenue, pay and file](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx)). A self-assessed client reports gains in the CGT panel of Form 11; a person who does not need to make an Income Tax return can use Form CG1 ([Revenue, forms to complete](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/forms-to-complete.aspx)). Route to `ie-cgt`.

### Regime decision tree at a glance

~~~
Irish tax resident for the year?  -> NO = REFUSE
   183 days or more in the tax year, OR 280 days or more over the
   tax year plus the preceding tax year taken together
   (30 days or less in a tax year: not resident on the 280-day test;
   see Section 4.1)
       |
Arrived in or left Ireland during the year?  -> YES = REFER (Section 8)
       |
Domiciled in Ireland?  Ordinarily resident?
       |
       +- Not domiciled in Ireland, or unclear
       |       -> remittance basis may be possible: flag, route ie-non-dom
       |
       +- Otherwise -> worldwide income basis
       |
Entity?
       |
       +- Sole trader / partner
       |       -> Form 11: ie-income-tax-form11
       |          + ie-prsi-class-s (Class S income test, Section 1)
       |          + ie-usc
       |          + ie-preliminary-tax
       |
       +- LTD (trading or investment)
       |       -> company: ie-corporation-tax
       |          + director's own return: ie-income-tax-form11
       |            (more than 15% proprietary-control test plus the applicable director/joint-spouse, dormant-company and PAYE conditions; no automatic Form 12 below 15%)
       |
       +- Large group in scope of Pillar Two -> REFUSE, refer to specialist
~~~

Parallel routing (independent of entity):

- Apply current and previous calendar-year turnover, supply/aggregation and separate transaction gateways (Section 1) → route `ie-vat-return`. A below-current-year amount alone does not remove other gateways. Route potential elections and effective-date questions as well.
- Employees or director remuneration → route `ie-payroll`.
- Disposal of a chargeable asset → route `ie-cgt`.
- Gift or inheritance received → route `ie-cat`.
- Foreign domicile, or doubt about ordinary residence → route `ie-non-dom`.
- Entity unclear or not yet formed → route `ie-formation`.
- Always last → `ie-return-assembly`.

## Section 2: Workflow runbook (order of operations)

Strict order. Do not narrate steps.

1. **Opening.** State the task and professional-review reminder, then reuse existing intake and documents before asking missing scope questions.
2. **Refusal sweep.** Use the five Section 5.1 questions only for unresolved facts, in supported batches.
3. **Document dump.** Ask the user to upload everything at once: bank statements, sales invoices, purchase invoices, prior Form 11 or CT1, ROS notices of assessment, payroll registers, VAT3 returns, RCT records if construction, forestry or meat processing. Do not insist on bank statements alone.
4. **Inference pass.** Parse every document; extract turnover, expenses, PAYE withheld, prior preliminary tax, VAT collected and reclaimed.
5. **Regime classification.** Apply the Section 4 decision tree using inferred turnover and the sweep answers.
6. **Confirmation.** Show the inferred summary, the proposed regime and the downstream skill list; invite corrections.
7. **Gap filling.** Use the available structured-question tool only for items documents cannot answer (domicile, ordinary residence, PPSN or tax reference number, marital status and assessment basis, ROS access).
8. **Handoff.** Produce the Section 6 summary and invoke `ie-return-assembly`.

Operating principles: use supported structured questions or concise fallback text; free text is also available for explanations that the suggested options cannot capture. Batch up to 3 related independent questions. Never re-ask facts the documents already show. Put Irish terms in parentheses on first mention (for example "Personal Public Service Number (PPSN)"). All amounts in EUR.

## Section 3: Required inputs

Some are inferred from documents; the rest are gap-filled. All are needed before handoff.

- **Identity and registration:** legal name, PPSN (individuals; a sole trader uses their own PPSN for business correspondence with Revenue) or tax reference number (a partnership or company receives one from Revenue on registration), date of birth, marital or civil partnership status and assessment basis, ROS access (yes or no). Source for PPSN and tax reference number use: [Revenue, registering your business](https://www.revenue.ie/en/starting-a-business/starting-a-business/registering.aspx).
- **Residence and domicile:** days present in Ireland in the tax year and in the preceding tax year, domicile of origin and any domicile of choice, whether the person has been tax resident for three consecutive tax years (ordinary residence), year of arrival or departure.
- **Entity:** sole trader (own name or registered business name), partnership, LTD (CRO number, incorporation date, accounting year end), DAC or CLG. One-person service company indicators: single director-shareholder, services to one main client, and doubt about whether the relationship is really employment (Section 4.3).
- **Turnover:** current/prior calendar-year qualifying amounts excluding VAT; goods/services mix, capital-asset/incidental items, controlled suppliers and domestic/EU-business/EU-consumer/non-EU supplies. Capture acquisitions over their actual/likely continuous 12 months and foreign services separately.
- **Tax history:** prior Form 11, Form 12 or CT1; outstanding preliminary tax or balances; losses carried forward; capital allowances.
- **Operational:** employee count, VAT registration status, RCT position (principal contractor or subcontractor in construction, forestry or meat processing), Local Property Tax position.
- **Documents:** bank statements, sales and purchase invoices, prior returns, ROS notices of assessment, employment detail summary if also employed, payroll register if an employer, VAT3 returns, RCT deduction summaries.

## The method, step by step

1. **Residence.** Count days present in Ireland in the tax year and the preceding tax year. A person can be resident with 183 days in the year or 280 across current/preceding years; a year with no more than 30 days is excluded from that combined test. An independently qualifying written residence election needs its actual intention/next-year circumstances. Any part-day generally counts, subject to airside and unforeseen/unavoidable exceptional circumstances ([Revenue, resident for tax purposes](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx)). Not resident: refuse.
2. **Arrival or departure year.** If the client arrived in or left Ireland during the year, refer. Split-year treatment "applies to employment income only", so it does not help a self-employed client ([Revenue, split-year treatment in your year of arrival](https://www.revenue.ie/en/life-events-and-personal-circumstances/moving-to-or-from-ireland/moving-or-returning-to-ireland/split-year-treatment-in-your-year-of-arrival.aspx)).
3. **Domicile and ordinary residence.** Record general-law domicile and residence history. Ordinary residence does not itself bar independently qualifying non-dom remittance treatment; eligibility and income source remain essential. Irish duties/Irish-source receipts are not exempt merely because a person is non-dom. Route unresolved Case III/foreign-gain/remittance treatment to ie-non-dom, which also handles property/value/credit and deemed remittances ([Revenue TDM05-01-21A](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf)).
4. **Self-assessment and the return.** A self-employed person files Form 11 on ROS and makes the self-assessment in its panel, covering Income Tax, PRSI and USC ([Revenue, forms to complete](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/forms-to-complete.aspx)). A PAYE worker with side income applies the two tests in the self-assessment table in Section 1 ([Revenue, register for self-assessment](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/register-it-self-assessment.aspx)). Route `ie-income-tax-form11` and `ie-usc`.
5. **PRSI Class S.** Apply the Class S income test in the SW14 table and the director shareholding test in the PRSI and Family Employment table ([DSP, SW14](https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf); [DSP, PRSI and Family Employment](https://www.gov.ie/en/department-of-social-protection/publications/prsi-and-family-employment/)). Route `ie-prsi-class-s`.
6. **Preliminary tax and dates.** Record which of the three preliminary tax options in the Section 1 table the client can use, whether they pay by direct debit, and whether this is their first year in self-assessment ([Revenue, preliminary tax](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/preliminary-tax.aspx)). Record whether they will both file and pay through ROS, which decides the date in the eBrief table ([Revenue eBrief No. 034/26](https://www.revenue.ie/en/tax-professionals/ebrief/2026/no-0342026.aspx)). Route `ie-preliminary-tax`.
7. **VAT.** For the ordinary domestic small-supplier exception, turnover must not have exceeded the applicable supply/materials threshold in either the current calendar year or the previous calendar year. Check aggregation and separate transaction gateways; set a conclusion only when supported ([Revenue, VAT thresholds](https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/persons-required-register-goods-services-abroad.aspx)). Route `ie-vat-return` if registered, obliged to register, or electing.
8. **Company.** For an LTD, route the company to `ie-corporation-tax` and the director to `ie-income-tax-form11` where the director controls more than the share in the TDM table; a director at or below it still needs the other chargeability and PAYE collection conditions checked; Form 12 is not automatic. Revenue describes Form 12 as the return "for employees, pensioners and non-proprietary directors" ([Revenue, pay and file CGT, forms list](https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/when-and-how-do-you-pay-and-file-cgt.aspx)).
9. **RCT.** Determine the actual principal/relevant-contract gateway first: not every person buying sector work is a principal (the guidance excludes someone whose only construction work is on property for their own or employees' use), with all RCT transactions through ROS ([Revenue, RCT for principal contractors](https://www.revenue.ie/en/self-assessment-and-self-employment/rct/rct-principal-contractors.aspx)). Flag it for the reviewer.
10. **Capital events and employees.** Disposal → `ie-cgt` (record the disposal date, which decides the payment date in the CGT table). Gift or inheritance → `ie-cat`. Employees → `ie-payroll`.
11. **Hand off** the Section 6.2 package to `ie-return-assembly`.

## Section 4: Regime decision tree, conditions and sources

### 4.1 Residency gate

- **Residence test.** Resident for a tax year with 183 days or more present in that year, OR 280 days or more in total over that year and the preceding year taken together. A person "will not be resident in Ireland if you are here for 30 days or less in a tax year". A day counts if the person is in Ireland "for any part of a day", with narrow exceptions for remaining airside and for being prevented from leaving by unforeseen and unavoidable circumstances ([Revenue, resident for tax purposes](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx)).
- **Electing to be resident.** A person who arrives with the intention of being resident in the following tax year, and who will be resident then barring unforeseen circumstances, can choose to be tax resident in the year of arrival, and must tell Revenue in writing ([Revenue, resident for tax purposes](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx)). This is an arrival-year case: refer (Section 8).
- **Split-year treatment.** Available on employment income only, in the year of arrival (and in the year of departure for someone leaving Ireland permanently to take up employment abroad) ([Revenue, split-year treatment in your year of arrival](https://www.revenue.ie/en/life-events-and-personal-circumstances/moving-to-or-from-ireland/moving-or-returning-to-ireland/split-year-treatment-in-your-year-of-arrival.aspx); [Revenue, moving to or from Ireland](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/moving-to-from-ireland.aspx)). A self-employed client in an arrival or departure year: refer.
- Full-year resident → continue. Not resident → refuse.

### 4.2 Domicile and ordinary residence gate

- **Domicile.** Domicile "broadly means living in a country with the intention of living there permanently". Everyone has a domicile of origin at birth and keeps it unless they gain a new one, which needs clear evidence of intending to live permanently in the new country and not to return ([Revenue, domicile and the domicile levy](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/domicile-domicile-levy.aspx)).
- **Remittance basis.** A qualifying non-dom may have remittance treatment within its legal scope even when ordinarily resident. Do not equate bank transfers with every remittance, treat all foreign receipts as Case III, or exempt Irish employment duties. Record facts and route ie-non-dom rather than impose arising-basis tax/no credit as an invented default ([Revenue TDM05-01-21A](https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf)).
- **Ordinary residence.** Three consecutive tax years of residence make a person ordinarily resident from the start of the fourth; cessation requires the three preceding tax years actually to have been non-resident, not simply three anniversaries of departure ([Revenue, ordinarily resident](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx)).
- If domicile is foreign or unclear: flag `remittance_basis_review`, route `ie-non-dom`. Do not assume.

### 4.3 Entity gate

- **Sole trader.** Registers with Revenue and uses their own PPSN for all business correspondence. Trading-name and Revenue tax registrations are separate; use the actual CRO naming requirements and Form RBN1 route ([Revenue, registering your business](https://www.revenue.ie/en/starting-a-business/starting-a-business/registering.aspx)). Return: Form 11. Route `ie-income-tax-form11`, `ie-prsi-class-s`, `ie-usc`, `ie-preliminary-tax`.
- **Partnership.** Revenue issues the partnership a Tax Reference Number. Each partner uses their own PPSN for personal returns; the partnership number is used for employer, VAT and RCT returns. A trading name different from the partners' names must be registered with the CRO on Form RBN1A ([Revenue, registering your business](https://www.revenue.ie/en/starting-a-business/starting-a-business/registering.aspx)). Route each partner as a sole trader for their own return, and flag the partnership return, Form 1 (Firms), for the reviewer ([Revenue, forms to complete](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/forms-to-complete.aspx)).
- **Company (LTD, DAC, CLG).** Revenue issues the company a Tax Reference Number. The company must give Revenue a Statement of Particulars within 30 days of trading, on Form 11F CRO ([Revenue, registering your business](https://www.revenue.ie/en/starting-a-business/starting-a-business/registering.aspx)). Route the company to `ie-corporation-tax`. Route the director's own return to `ie-income-tax-form11` where the director controls more than the share in the TDM table; a director at or below it still needs the other chargeability and PAYE collection conditions checked; Form 12 is not automatic; Form 12 is listed for "non-proprietary directors" ([Revenue, pay and file CGT, forms list](https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/when-and-how-do-you-pay-and-file-cgt.aspx)).
- **Employee or self-employed?** Where a one-person company or contractor works mainly for one client, the question is whether the relationship is really employment. Revenue applies the Supreme Court's Karshan judgment, which sets five questions: Is there an exchange of a wage or other remuneration for work? Has the worker agreed to provide their services personally, with very limited or no option to delegate? Does the business control what, how, when and where the work is done? What do the facts and circumstances say about the true nature of the relationship? Is there any legislation that would change the answers? ([Revenue, RCT for principal contractors](https://www.revenue.ie/en/self-assessment-and-self-employment/rct/rct-principal-contractors.aspx)). Flag `employment_status_review` for the reviewer; do not decide it here.
- **Entity unclear or not yet formed:** route `ie-formation`.
- **Out of scope at this gate:** LTDs with more than 50 employees; groups with an Irish parent and overseas subsidiaries; large multinational groups in scope of the Pillar Two minimum tax rules. Refuse and refer (Section 8). These are scope limits of this skill, not legal thresholds.

### 4.4 VAT registration gate

For the ordinary domestic small-supplier exception, turnover must not have exceeded the applicable VAT-table threshold in either the current calendar year or the previous calendar year. Check qualifying supplies/materials, controlled-supplier aggregation and separate acquisitions/received-services gateways. Current turnover alone does not establish an election or absence of accountability. Route voluntary/effective-date and start-up deduction questions to the VAT Guide ([Revenue, VAT thresholds](https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/persons-required-register-goods-services-abroad.aspx); [Revenue, Who should register for VAT?](https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/index.aspx)). Rates, returns and cross-border rules: `ie-vat-return`.

### 4.5 PRSI Class S gate

Use the SW14 table (income test) and the PRSI and Family Employment table (director shareholding) in Section 1. Check the Class S floor together with age, base and statutory class/coverage. The 50% director classification does not override those conditions; below 50% requires individual classification rather than automatic Class A. The rate changed during 2026; take it from `ie-prsi-class-s`, never from this skill. The 50% PRSI test and the 15% income tax test are different rules with different directions ('50% or more' and 'more than 15%'); a director between them files Form 11 and is referred to `ie-prsi-class-s` for class.

### 4.6 USC gate

USC is part of the Form 11 self-assessment ([Revenue, forms to complete](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/forms-to-complete.aspx)). Route bands, the exemption limit, reduced rates and the surcharge on non-PAYE income to `ie-usc`. Record whether non-PAYE income is large, so `ie-usc` checks the surcharge.

### 4.7 Preliminary tax gate

Use the preliminary tax and eBrief tables in Section 1. Capture: prior-year tax due, pre-preceding-year tax due, direct debit (yes or no), first year in self-assessment (yes or no), filing and paying through ROS (yes or no). Route `ie-preliminary-tax`.

### 4.8 Employer gate

Employees or director remuneration → route `ie-payroll`, including a company with no other employees. Capture employer registration before first pay and payroll reporting on or before payment.

### 4.9 CGT gate

Disposal of a chargeable asset (shares, a second property, crypto, a business) → route `ie-cgt`. Capture the disposal date: the CGT table in Section 1 shows that a disposal in December is paid by 31 January of the next year, not 15 December.

### 4.10 CAT gate

Gift or inheritance received → route `ie-cat`; capture benefit/valuation dates, prior benefits and relationship. The eBrief's CAT extension for the year ended 31 August 2026 is historical and required both ROS filing and payment; do not make it the deadline for every benefit ([Revenue eBrief No. 034/26](https://www.revenue.ie/en/tax-professionals/ebrief/2026/no-0342026.aspx)).

### 4.11 ROS channel

The Form 11 return and self-assessment are made through ROS ([Revenue, forms to complete](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/forms-to-complete.aspx)). RCT compliance, filing and payment is conducted online through ROS ([Revenue, RCT](https://www.revenue.ie/en/self-assessment-and-self-employment/rct/index.aspx)). The 18 November extension applies only when the client both files and pays through ROS ([Revenue eBrief No. 034/26](https://www.revenue.ie/en/tax-professionals/ebrief/2026/no-0342026.aspx)). If the client has no working ROS access, flag it in `open_flags`: without it they cannot use the extended date.

## Section 5: Questions to ask the user

Use available structured questions where supported; otherwise concise ordinary questions. Batch only independent missing facts.

### 5.1 Refusal sweep (five questions, batched to fit the available tool)

- **Q1 Residence for the tax year:** 183 days or more in the year | Fewer than 183 days but 280 days or more over this year and last year together (and more than 30 days this year) | Arrived in or left Ireland during the year | Not resident | Not sure.
- **Q2 Domicile and ordinary residence:** Irish-domiciled | Foreign domicile of origin, tax resident in Ireland for each of the last three years | Foreign domicile of origin, not resident for all of the last three years | Not sure.
- **Q3 Entity:** Sole trader (own name) | Sole trader (registered business name) | Partnership | LTD, single director-shareholder | LTD, several directors or employees | DAC or CLG | Not sure.
- **Q4 Qualifying turnover excluding VAT in current and previous calendar years, compared with the VAT table; capture separate acquisition/service gateways:** Below the threshold for my type of supply | Above the services threshold but below the goods threshold | Above the goods threshold | Not sure (infer from documents).
- **Q5 Activity mix:** Services only | Goods only | Goods and services, goods 90% or more of turnover (the share in the VAT table) | Goods and services, goods less than that share | Construction, forestry or meat processing (RCT) | Financial services or investment funds.

**Routing table**

| Answer | Action | Official source |
| --- | --- | --- |
| Q1 183 days, or 280-day test met | continue | Routing step, no figure |
| Q1 arrived or left during the year | **REFER**: split-year treatment is for employment income only | Routing step, no figure |
| Q1 not resident | **REFUSE** | Routing step, no figure |
| Q1 not sure | ask for day counts; do not assume residence | Routing step, no figure |
| Q2 Irish-domiciled | worldwide income basis; continue | Routing step, no figure |
| Q2 foreign domicile, resident each of last three years | record ordinarily resident = yes; flag `remittance_basis_review`; route `ie-non-dom`; reviewer confirms | Routing step, no figure |
| Q2 foreign domicile, not resident all three years, or not sure | flag `remittance_basis_review`; route `ie-non-dom`; reviewer confirms | Routing step, no figure |
| Q3 sole trader or partnership | route `ie-income-tax-form11` + `ie-prsi-class-s` + `ie-usc` + `ie-preliminary-tax` | Routing step, no figure |
| Q3 LTD single director-shareholder | route `ie-corporation-tax` + `ie-income-tax-form11` (director); flag `employment_status_review`; director's own return: Form 11 if more than 15% of share capital | Routing step, no figure |
| Q3 LTD several directors, DAC or CLG | route `ie-corporation-tax`; if more than 50 employees **REFUSE** | Routing step, no figure |
| Q3 not sure | route `ie-formation` first | Routing step, no figure |
| Q4 below the threshold for the supply type | Current amount alone insufficient; check previous year and separate gateways; refer election/effective date | Routing step, no figure |
| Q4 above services but below goods threshold, and services only or goods less than the share | registration obligatory; route `ie-vat-return` | Routing step, no figure |
| Q4 above services but below goods threshold, and goods only or goods at or above the share | Check qualifying-goods/materials share, previous year and separate gateways before concluding registration is elective | Routing step, no figure |
| Q4 above the goods threshold | registration obligatory; route `ie-vat-return` | Routing step, no figure |
| Q5 RCT | flag RCT; ask whether principal contractor or subcontractor | Routing step, no figure |
| Q5 financial services or funds | **REFUSE** | Routing step, no figure |

### 5.2 Secondary batched questions

- **Q6 Marital status and assessment:** Single | Married or civil partners, jointly assessed | Married or civil partners, separately assessed | Married or civil partners, single treatment | Widowed or surviving civil partner | Single parent.
- **Q7 Employees in the year:** None | 1 to 5 | 6 to 20 | More than 20.
- **Q8 VAT registration status:** Registered | Not registered, below threshold | Not registered, above threshold | Cancelled during the year | Not sure.
- **Q9 Preliminary tax for the year:** Paid in full by the due date | Paid in part | Not paid | First year in self-assessment | Not sure.

**Routing table**

| Answer | Action | Official source |
| --- | --- | --- |
| Q6 jointly assessed | partner's PPSN required; `ie-income-tax-form11` applies joint bands and credits | Routing step, no figure |
| Q6 separately assessed or single treatment | flag for reviewer; each spouse's position checked in `ie-income-tax-form11` | Routing step, no figure |
| Q7 one or more employees | route `ie-payroll` | Routing step, no figure |
| Q7 more than 20 | flag (larger payroll; confirm scope) | Routing step, no figure |
| Q8 not registered and Q4 above threshold | flag **VAT registration overdue**; reviewer registers through ROS | Routing step, no figure |
| Q8 cancelled | flag for reviewer (final VAT3 and annual return) | Routing step, no figure |
| Q9 not paid, part paid or first year | flag `preliminary_tax_open`; route `ie-preliminary-tax` | Routing step, no figure |

### 5.3 Capital events question

- **Q10 In the year did you:** Dispose of a chargeable asset (shares, second property, crypto, business) | Receive a gift or inheritance | Both | Neither | Not sure.

**Routing table**

| Answer | Action | Official source |
| --- | --- | --- |
| Q10 disposal | route `ie-cgt`; capture the disposal date (1 January to 30 November, or December) | Routing step, no figure |
| Q10 gift or inheritance | route `ie-cat`; capture relationship to the giver and the valuation date | Routing step, no figure |
| Q10 both | route both | Routing step, no figure |
| Q10 neither | skip | Routing step, no figure |

### 5.4 Foreign income question

- **Q11 In the year did you have any foreign-source income, foreign bank accounts, foreign rental property, foreign pension or foreign shares?** Yes (one item) | Yes (several) | No | Not sure.

Any "Yes" → flag `foreign_source_income`. Foreign income is a reason Revenue says a person should register for self-assessment ([Revenue, register for self-assessment](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/register-it-self-assessment.aspx)). The reviewer confirms double taxation agreement treatment, foreign tax credit, and remittance basis where Section 4.2 allows it. Route `ie-non-dom` where domicile is foreign.

### 5.5 ROS access

- **Q12 ROS access?** Yes, active | Yes, but not used for a long time | No, never registered | Started but hit problems.

Anything other than "Yes, active" → flag in `open_flags`. The 18 November extension needs both filing and payment through ROS (eBrief table, Section 1).

### 5.6 Onboarding fallback: no PPSN or tax reference number yet

If the user has no PPSN (individual) or the entity has no tax reference number, the workflow cannot complete. Flag `no_ppsn_trn`:

- Individual without a PPSN → refer; the client must obtain one before Revenue registration.
- Sole trader not yet registered → register through Revenue's eRegistration service, or on parts A and B of Form TR1 for Income Tax self-assessment ([Revenue, register for self-assessment](https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/register-it-self-assessment.aspx)). Route `ie-formation` for registration detail.
- Partnership or company not yet registered with Revenue → route `ie-formation`; Revenue issues the Tax Reference Number on registration ([Revenue, registering your business](https://www.revenue.ie/en/starting-a-business/starting-a-business/registering.aspx)).
- Company director identification requirements for CRO filings → route `ie-formation` and the reviewer.

## Section 6: Intake output template

### 6.1 Human-readable confirmation (shown to user)

~~~
INTAKE SUMMARY: Ireland, tax year [2025 return | 2026 year | both]

Taxpayer: [Name] | PPSN: [on file | missing] | Tax reference: [if entity]
Marital and assessment: [single | jointly assessed | separately assessed | single treatment]
Entity: [Sole trader | Partnership | LTD | DAC | CLG]
ROS: [active | dormant | not registered | problems]

RESIDENCE AND DOMICILE
  - Residence: 183-day test | 280-day test
  - Domicile: Irish | foreign
  - Ordinary residence: yes | no | unclear
  - Remittance basis review: yes | no

REGIME: [Form 11 | company plus director's Form 11]
  - Qualifying turnover, current/previous calendar years excluding VAT: [amounts; unknown if missing]
  - Activity: services | goods | mixed (goods share) | RCT
  - VAT: registered | registration overdue | below threshold | electing
  - PRSI Class S: applies | does not apply | director classification to confirm
  - USC: part of Form 11; surcharge check flagged [yes | no]
  - Preliminary tax: option used; direct debit [yes | no]; first year [yes | no]
  - Return year and payment period: [separate]
  - Applicable statutory deadline and proven extension conditions: [date; historical 2026 dates are past]
  - Employees: [count]
  - CGT: [disposal yes or no; disposal date]
  - CAT: [gift or inheritance yes or no; relationship; valuation date]

DOWNSTREAM GUIDES:
  ie-income-tax-form11 [sole trader, partner, director],
  ie-preliminary-tax [self-assessed],
  ie-prsi-class-s [self-employed or proprietary director],
  ie-usc [self-assessed],
  ie-vat-return [registered, obliged or electing],
  ie-corporation-tax [LTD, DAC, CLG],
  ie-payroll [employees or director remuneration],
  ie-cgt [disposal],
  ie-cat [gift or inheritance],
  ie-non-dom [foreign domicile],
  ie-formation [entity unclear or not registered],
  ie-return-assembly [always last].

OPEN FLAGS, REFUSALS TRIGGERED, CONSERVATIVE DEFAULTS APPLIED: listed below.

Confirm or correct anything above.
~~~

### 6.2 Structured intake package (internal JSON for ie-return-assembly)

This is a template, not collected facts. Null means unknown; set false/zero only from evidence. Add current/prior turnover and period-specific due dates or open flags. Keep the 2025 return and 2026/2027 preliminary periods distinct.

~~~json
{
  "jurisdiction": "IE",
  "tax_year": 2026,
  "return_year_being_filed": 2025,
  "taxpayer": {
    "name": "", "ppsn": "", "tax_reference_number": "",
    "marital_status": "single|married_joint|married_separate|married_single_treatment|widowed|single_parent",
    "ros_access": "active|dormant|none|problems"
  },
  "residence_domicile": {
    "residence_test": "183_day|280_day|not_resident|unclear",
    "arrival_or_departure_year": null,
    "domicile": "irish|foreign|unclear",
    "ordinarily_resident": "yes|no|unclear",
    "remittance_basis_flag": null
  },
  "entity": {
    "type": "sole_trader|partnership|ltd|dac|clg",
    "cro_number": "",
    "incorporation_date": "",
    "accounting_year_end": "",
    "director_shareholding_band": "at_or_above_class_s_share|below|na",
    "employment_status_flag": null
  },
  "turnover": {
    "calendar_year_turnover_ex_vat_eur": null,
    "previous_calendar_year_turnover_ex_vat_eur": null,
    "controlled_supplier_aggregation_checked": null,
    "received_foreign_services_flag": null,
    "activity_mix": "services|goods|mixed_goods_majority|mixed_services|rct",
    "goods_share_of_turnover": null,
    "rct_role": "principal|subcontractor|none",
    "intra_eu_b2b_supplies": null,
    "eu_consumer_sales": null,
    "exports_outside_eu": null
  },
  "vat": {
    "registered": null,
    "threshold_row_used": "",
    "registration_overdue_flag": null,
    "elective_registration": null
  },
  "prsi_usc": {
    "prsi_class_s_applicable": null,
    "usc_surcharge_check": null
  },
  "self_assessment": {
    "registered": null,
    "non_paye_test_met": null,
    "first_year": null
  },
  "preliminary_tax": {
    "prior_year_tax_due": null,
    "pre_preceding_year_tax_due": null,
    "direct_debit": null,
    "due_date": null,
    "ros_file_and_pay": null,
    "extended_date_if_ros": null
  },
  "employment": {
    "has_employees": null, "employee_count": null
  },
  "capital_events": {
    "cgt_disposal": null,
    "cgt_disposal_date": "",
    "cat_received": null,
    "cat_relationship": "",
    "cat_valuation_date": ""
  },
  "foreign_income_flag": null,
  "documents_received": [],
  "downstream_guides_to_load": [],
  "open_flags": [],
  "refusals_triggered": [],
  "conservative_defaults_applied": []
}
~~~

## Section 7: Conservative defaults

When facts are uncertain, record the affected provisional result. Do not turn a guessed stricter figure, class, legal entity or tax denial into a fact. All defaults are visible to the reviewer in `conservative_defaults_applied`.

**Conservative defaults table**

| Ambiguity | Conservative default | Official source |
| --- | --- | --- |
| Residence borderline, no day count for the preceding year | Do not assume residence; ask for day counts; refuse if still unproven | Routing step, no figure |
| Domicile unclear | Assume foreign domicile is possible; flag `remittance_basis_review`; keep residence/source/remittance treatment and affected liability explicitly provisional until determined | Routing step, no figure |
| Ordinary residence unclear | Record as unclear; it does not decide the remittance basis; `ie-non-dom` and the reviewer decide | Routing step, no figure |
| Turnover close to the VAT threshold for the supply type | Obtain exact current/prior qualifying turnover and transaction facts; registration remains unresolved, not automatically overdue | Routing step, no figure |
| Goods share of a mixed business close to the share in the VAT table | Obtain the actual qualifying-goods/materials share; do not invent a lower share | Routing step, no figure |
| Director shareholding close to the Class S share, or held through a holding company | Capture actual direct/indirect ownership/control and age/class/coverage; keep class unresolved until determined | Routing step, no figure |
| Contractor working mainly for one client | Flag `employment_status_review` with the five Karshan questions | Routing step, no figure |
| Sole trader or partnership unclear (shared trade) | Establish the entity; preserve possible Form 1 (Firms) and partners' returns as pending routes | Routing step, no figure |
| Preliminary tax base unclear | Flag for `ie-preliminary-tax`; do not use the pre-preceding-year option unless direct debit is confirmed and that year's tax was not nil | Routing step, no figure |
| CGT disposal date unclear | Ask; the payment date depends on whether it fell in December | Routing step, no figure |
| Self-employed income close to the Class S amount | Obtain actual reckonable income and class conditions; keep liability pending without fabricating a threshold crossing | Routing step, no figure |
| Foreign income, treaty position unclear | Keep source/residence/treaty treatment and any credit/net balance provisional; do not invent tax or deny relief permanently | Routing step, no figure |
| ROS access unknown | Record access as unknown; use the correct year's statutory date until an applicable extension and its conditions are established | Routing step, no figure |

## Worked cases

### Case 1: PAYE worker with a side income

Gross non-PAYE income is EUR 28,000 and expenses are EUR 22,000. Gross is under EUR 30,000, but taxable income of EUR 6,000 exceeds EUR 5,000, so the person must register for self-assessment.

```oa-check
name: Self-assessment test, gross EUR 28,000, expenses EUR 22,000
inputs:
  gross: 28000
  expenses: 22000
steps:
  - taxable: gross - expenses
  - over_taxable_limit: max(taxable - 5000, 0)
  - over_gross_limit: max(gross - 30000, 0)
expected:
  over_taxable_limit: 1000.00
  over_gross_limit: 0.00
```

### Case 2: Which VAT threshold applies to a mixed business

Goods of EUR 80,000 with services of EUR 5,000 are 94.12% goods. The EUR 85,000 threshold applies only if these are qualifying goods rather than the standard/reduced-rate goods manufactured wholly or mainly from zero-rated materials and turnover of EUR 85,000 does not exceed it. This establishes only the current-year amount test. The previous-year turnover and separate accountability gateways determine whether registration is compulsory or optional; they do not impose a separate prohibition on registering. Where the small-supplier exception applies, an election can waive it, subject to the actual election and effective-date procedure. The original case supplies no previous-year amount, so none is invented. With services of EUR 12,000 the goods share is 86.96%, below 90%, so the goods threshold does not apply and turnover of EUR 92,000 is above every threshold in the table: registration is obligatory.

```oa-check
name: Goods share of turnover, two service levels
tolerance: 0.01
inputs:
  goods: 80000
steps:
  - share_low_services: goods / (goods + 5000) * 100
  - share_high_services: goods / (goods + 12000) * 100
  - headroom_low: 85000 - (goods + 5000)
expected:
  share_low_services: 94.12
  share_high_services: 86.96
  headroom_low: 0.00
```

### Historical 2025 handoff: Aoife Ní Bhriain

The original illustration retains its year and inputs: Aoife Ní Bhriain, sole trader in IT consultancy; illustrative PPSN 1234567T, Revenue district Dublin City Centre, ROS active; full-year Irish resident and Irish-domiciled in 2025; service turnover EUR 92,000; already VAT-registered; 2024 Form 11 for the proposed 100% prior-year preliminary comparator. The ordinary 2025 preliminary date was 31 October 2025; its old “mid-November ROS” phrase does not establish a particular extension or compliance.

Retain the individual, preliminary-tax, Class S, USC, VAT and assembly routes (old ireland-vat-return is now ie-vat-return). The original illustration did not run corporation tax, separate employment/payroll, CGT, CAT or formation: confirm the actual facts before omitting an applicable destination. It supplied turnover, not taxable profit, age or coverage; no final PRSI amount or USC surcharge outcome follows from turnover alone. The old 4.1% Class S shorthand was not the ordinary 2025 self-assessed annual blend; the completed rate source states 4.125% for that method, subject to its conditions. Preserve 2025's 20%/40% income-tax and 0.5%/2%/3%/8% ordinary USC rate references as historical upstream inputs, not a 2026 computation. Professional review is a workflow requirement here, not a statutory monopoly for one named institute.

## When to refuse or refer

Protocol: mark the specific unsupported determination nonusable, state the scope reason and refer to a qualified Irish practitioner. Independent draft collection may continue; do not call the affected return final or substitute a guessed result. These are this Guide's workflow limits, not statutory prohibitions on every arrival-year return or a legal monopoly for a professional body.

- **Not resident** for the tax year: refuse.
- **Arrival or departure year** for a self-employed client: refer. Split-year treatment is limited to qualifying employment income, with office/director and Irish-duty conditions; it does not split self-employment income.
- **Remittance basis** claimed or possible: refer to the reviewer after routing `ie-non-dom`.
- **Employment status doubt** (one main client, personal service, client control): refer with the five Karshan questions.
- **LTD with more than 50 employees**, groups with an Irish parent and overseas subsidiaries, and large multinational groups in scope of the Pillar Two minimum tax rules: refuse.
- **Financial services or regulated investment funds:** refuse.
- **Charities, trusts and estates:** refuse; separate regimes.
- **No PPSN or tax reference number:** stop until registration is done.

Sample: "Stop. You arrived in Ireland during the year, so this is your year of arrival. Revenue's split-year treatment applies to employment income only, not to self-employment income, so I cannot prepare your Form 11 for this year alone. You need a Chartered Tax Adviser to handle the arrival year."

## Section 8: Refusal handling

Refusals fire from the refusal sweep or during the inference pass. The list in "When to refuse or refer" above is the in-scope refusal list. These are scope limits of this skill. Where a refusal rests on a rule of law (residence, split-year treatment, remittance basis), the rule and its source are in Section 4.

### Reviewer escalation templates

~~~
REVIEWER FLAG
Client: [name]
Situation: [description]
Issue: [what is ambiguous]
Options: [possible treatments]
Recommended: [most likely correct treatment and why]
Action Required: Qualified practitioner must confirm before advising client.
~~~

~~~
ESCALATION REQUIRED
Client: [name]
Situation: [description]
Issue: [outside Guide scope]
Action Required: Do not advise. Refer to qualified practitioner. Document gap.
~~~

## Section 9: Self-checks before handoff

Run all 14 before finalising the handoff; flag incomplete results in a draft before invoking `ie-return-assembly`. Any unresolved material failure prevents a final-ready label; a clearly incomplete draft can still be passed with its missing inputs.

1. Missing scope questions used supported batches or concise fallback text; already recorded facts were not asked again.
2. Residence confirmed on the 183-day or 280-day test; arrival or departure year referred.
3. Domicile AND ordinary residence captured; remittance basis flag set wherever domicile is foreign or unclear.
4. Entity type set; employment status flag set for a single director-shareholder or contractor with one main client.
5. Current/prior calendar-year qualifying turnover and goods/services split recorded, with separate acquisitions/received-services and aggregation checks.
6. VAT threshold row from the Section 1 table chosen to fit the supply type; registration or overdue flag set.
7. Class S applicability supported by actual income, age, class/coverage and director control; unknown is not false or automatically liable.
8. USC routed to `ie-usc`; surcharge check flagged where non-PAYE income is large.
9. Preliminary tax option recorded, with direct debit and first-year status.
10. Employee count set; `ie-payroll` in the downstream list for staff or director remuneration.
11. CGT disposal date and CAT relationship and valuation date captured.
12. Foreign income flagged where applicable.
13. ROS access and actual pay-and-file conditions captured separately; correct return/payment year and statutory deadline used; PPSN/TRN gaps flagged.
14. All conservative defaults recorded; reviewer reminder present in opening and handoff.

## Section 10: Final handoff to ie-return-assembly

Once gap-filling and self-checks pass, output a short handoff message naming (a) taxpayer, entity and ROS status, (b) the regime selected, (c) downstream skills in run order, (d) Guides not running and why, (e) a reviewer reminder (qualified Irish tax professional sign-off before ROS submission). Then invoke `ie-return-assembly` with the Section 6.2 package.

Example (hypothetical: sole trader, services only, single, no employees):

> Intake complete. Sole trader, IT consultancy, ROS active. Resident on the 183-day test, Irish-domiciled. Calendar-year turnover is above the services-only VAT threshold, so VAT registration is obligatory and the client is registered. Regime: Form 11 with PRSI Class S and USC. The previous-year comparator must be established from the actual return; access alone grants no extension and the historical 2026 ROS conditions must all have been met. Running: ie-income-tax-form11, ie-preliminary-tax, ie-prsi-class-s, ie-usc, ie-vat-return, ie-return-assembly. Not running: ie-corporation-tax, ie-payroll, ie-cgt, ie-cat, ie-non-dom, ie-formation. Needs sign-off by a qualified Irish tax professional before ROS submission. Handing off now.

## Section 11: Cross-Guide references

**Inputs:** user documents and answers. **Output:** the Section 6.2 package consumed by `ie-return-assembly`.

Downstream Skills (through `ie-return-assembly`):

- `ie-income-tax-form11`: Form 11 self-assessment, income tax bands and credits, surcharges, the director's return.
- `ie-preliminary-tax`: the three preliminary tax options, first-year rules, interest on late payment.
- `ie-prsi-class-s`: Class S rate for 2026, minimum contribution, director classification.
- `ie-usc`: USC bands, exemption limit, reduced rates, surcharge on non-PAYE income.
- `ie-vat-return`: VAT rates, VAT3, annual return of trading details, reverse charge.
- `ie-corporation-tax`: company rates, CT1, close company surcharges, Pillar Two scope.
- `ie-payroll`: payroll, employer PRSI, PAYE and USC deductions.
- `ie-cgt`: CGT computation, annual exemption, reliefs, payment dates.
- `ie-cat`: gift and inheritance tax, group thresholds, returns.
- `ie-non-dom`: domicile, remittance basis, domicile levy.
- `ie-formation`: sole trader, partnership or company; CRO and Revenue registration.
- `ie-return-assembly`: final orchestrator (working paper, reviewer brief, action list).

## Section 12: Legislation named in the legacy Guide

The legacy Guide cited sections of the 1997 Taxes Consolidation Act, the Value-Added Tax Consolidation Act 2010, the Capital Acquisitions Tax Consolidation Act 2003, the Social Welfare Consolidation Act 2005 and the Companies Act 2014. Revenue's own pages, cited throughout, are the authority this skill relies on. Revenue's residence pages point to the Tax and Duty Manual for Part 34 of the 1997 Taxes Consolidation Act (residence of individuals) ([Revenue, resident for tax purposes](https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx)). For the employment status test, Revenue points to Tax and Duty Manual Part 05-01-30 ([Revenue, RCT for principal contractors](https://www.revenue.ie/en/self-assessment-and-self-employment/rct/rct-principal-contractors.aspx)).

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Revenue, Who should register for Income Tax self-assessment?. Read for who must register for self-assessment. | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/register-it-self-assessment.aspx | 2026-10-31 |
| Revenue, What forms do you need to complete?. Read for which return form a freelancer files. | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/forms-to-complete.aspx | 2026-10-31 |
| Revenue, Pay and file system. Read for the pay and file dates. | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/pay-file-system.aspx | 2026-10-31 |
| Revenue, What is preliminary tax?. Read for the preliminary tax rule. | https://www.revenue.ie/en/self-assessment-and-self-employment/guide-to-self-assessment/preliminary-tax.aspx | 2026-10-31 |
| Revenue, eBrief No. 034/26. Read for the 2026 ROS extension date. | https://www.revenue.ie/en/tax-professionals/ebrief/2026/no-0342026.aspx | 2026-12-01 (CAT clause; income-tax clause reused) |
| Revenue, What are the VAT thresholds?. Read for the VAT registration thresholds. | https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/persons-required-register-goods-services-abroad.aspx | 2026-10-31 |
| Revenue, Who should register for VAT?. Read for when VAT registration is required. | https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/index.aspx | 2026-10-31 |
| Revenue, How to know if you are resident for tax purposes. Read for the 183 and 280 day residence tests. | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/resident-for-tax-purposes.aspx | 2026-10-31 |
| Revenue, How to know if you are ordinarily resident for tax purposes. Read for ordinary residence. | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/ordinarily-resident-tax-purposes.aspx | 2026-10-31 |
| Revenue, What is domicile and the domicile levy?. Read for domicile and the domicile levy. | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/domicile-domicile-levy.aspx | 2026-10-31 |
| Revenue, Tax and Duty Manual Part 05-01-21 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21.pdf | 2026-10-31 |
| Revenue, Tax and Duty Manual Part 42-04-13 | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-42/42-04-13.pdf | 2026-10-31 |
| Revenue, Moving to or from Ireland during the tax year. Read for moving to or from Ireland mid-year. | https://www.revenue.ie/en/jobs-and-pensions/tax-residence/moving-to-from-ireland.aspx | 2026-10-31 |
| Revenue, Split-year treatment in your year of arrival. Read for split-year treatment on arrival. | https://www.revenue.ie/en/life-events-and-personal-circumstances/moving-to-or-from-ireland/moving-or-returning-to-ireland/split-year-treatment-in-your-year-of-arrival.aspx | 2026-10-31 |
| Revenue, Registering your business. Read for registering a business with Revenue. | https://www.revenue.ie/en/starting-a-business/starting-a-business/registering.aspx | 2026-12-01 |
| Revenue, Relevant Contracts Tax. Read for when RCT applies. | https://www.revenue.ie/en/self-assessment-and-self-employment/rct/index.aspx | 2026-10-31 |
| Revenue, RCT for principal contractors. Read for principal contractor duties under RCT. | https://www.revenue.ie/en/self-assessment-and-self-employment/rct/rct-principal-contractors.aspx | 2026-12-01 |
| Revenue, When and how do you pay and file CGT?. Read for the CGT pay and file dates. | https://www.revenue.ie/en/gains-gifts-and-inheritance/transfering-an-asset/when-and-how-do-you-pay-and-file-cgt.aspx | 2026-10-31 |
| DSP, SW14 PRSI Contribution Rates and User Guide, January 2026. Read for the 2026 PRSI rates. | https://assets.gov.ie/static/documents/cb168977/PRSI_C20260116_Contribution_Rates_and_User_Guide_-_SW_14_-_English_Version_-_January_2026_.pdf-web.pdf | 2026-10-31 |
| DSP, PRSI and Family Employment. Read for PRSI on family members working in the business. | https://www.gov.ie/en/department-of-social-protection/publications/prsi-and-family-employment/ | 2026-10-31 |
| Revenue, Other VAT thresholds. Read for the other VAT thresholds. | https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/elect-register-vat.aspx | 2026-10-31 |
| Revenue, Non-established businesses. Read for VAT for non-established businesses. | https://www.revenue.ie/en/vat/vat-registration/who-should-register-for-vat/option-to-tax-lettings.aspx | 2026-10-31 |
| Revenue TCA Part41A chargeability and PAYE collection conditions | https://www.revenue.ie/en/tax-professionals/documents/notes-for-guidance/tca/part41a.pdf | 2026-11-27 |
| FA2014s86 PAYE collection/chargeable-person conditions | https://www.irishstatutebook.ie/eli/2014/act/37/section/86/enacted/en/html | 2026-11-27 |
| Revenue remittance/employment-source operative conditions | https://www.revenue.ie/en/tax-professionals/tdm/income-tax-capital-gains-tax-corporation-tax/part-05/05-01-21a.pdf | 2026-12-01 (completed non-dom clauses reused) |
| TCA820 ordinary-residence cessation | https://www.irishstatutebook.ie/eli/1997/act/39/section/820/enacted/en/html | 2026-12-01 (completed non-dom clauses reused) |
| Revised VAT Act6 current/prior-year thresholds and aggregation | https://revisedacts.lawreform.ie/eli/2010/act/31/section/6/revised/en/html | 2026-11-26 |
| Revised VAT Act92B annual-turnover definition | https://revisedacts.lawreform.ie/eli/2010/act/31/section/92B/revised/en/html | 2026-11-26 |
| Revised VAT Act9 acquisitions conditions | https://revisedacts.lawreform.ie/eli/2010/act/31/section/9/revised/en/html | 2026-11-26 |
| Revenue received-services no-threshold gateway | https://www.revenue.ie/en/vat/vat-on-services/exceptions-general-place-supply-rules-services/received-services/index.aspx | 2026-11-26 |
| SW74 director classification only, January2025publication | https://assets.gov.ie/38671/0aa2cf3d831a4076b1b6208e1287d9f9.pdf | 2026-12-01 (completed Class S clauses reused) |
| FA2012Schedule4 preliminary-tax and specified-return conditions | https://www.irishstatutebook.ie/eli/2012/act/9/schedule/4/enacted/en/html | 2026-12-01 (completed preliminary-tax clauses reused) |
| Revenue employer registration, director-payroll/reporting | https://www.revenue.ie/en/employing-people/becoming-an-employer-and-ongoing-obligations/registration-of-employers-for-paye-purposes/index.aspx | 2026-11-27 |

Not yet confirmed: disputed director/class/coverage outcomes; uncertain domicile, treaty/remittance/foreign-credit treatment; voluntary/backdated VAT registration and non-established/SME or distance-sales eligibility; unresolved direct-debit scheme conditions; any future extension or unpublished year-specific process. Those specific outcomes are nonusable as settled advice. Check this point with one of our partner accountants. Supported ordinary routing methods above remain usable.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. OpenAccountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified Irish tax professional (a Chartered Tax Adviser of the Irish Tax Institute, an ACA, ACCA or CPA, or an AITI-qualified agent registered on ROS) before filing with Revenue via ROS or acting upon.

The most up-to-date version of this skill is maintained on the OpenAccountants website.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-02. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ie-freelance-intake` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ie-freelance-intake. If neither is available, confirm every figure against the official source pages cited above before relying on it.
