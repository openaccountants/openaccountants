---
name: ny-pte-tax-ptet
description: "New York and NYC pass-through entity tax for 2026. Eligibility, elections, income pools, rates, Web File estimates, owner credits and 2027 planning dates."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ny-pte-tax-ptet"
  jurisdiction: "US-NY"
  tax_year: "2026"
  last_updated: "2026-12-19"
---

# New York pass-through entity tax (PTET) and New York City PTET, tax year 2026

> **Source-cited draft.** Built from the Tax Department's PTET page, its PTET and NYC PTET calculation pages, the PTET FAQ, the NYC PTET page, TSB-M-21(1)C, (1)I and TSB-M-22(1)C, (1)I, and IRS Notice 2020-75, read on 2026-12-19. No accountant has reviewed it. All outputs must be reviewed by a qualified tax professional before filing.

Eligible partnerships and New York S corporations can elect [State PTET](https://www.tax.ny.gov/bus/ptet/) each year. The 2026 election closed on Monday 16 March. Under the current calendar rules, 1 January through Monday 15 March 2027 is the next window. **15 March 2027 is also the ordinary deadline for the 2026 return and balance.** Treat the 2027 election and the prior year's filing as separate actions. Compare the entity payment, each owner's usable credits and the federal effect before deciding.

## Scope and who this is for

This Guide covers eligibility, the election, the resident and standard S corporation versions, PTE taxable income, the rate table, estimated payments, the annual return, the owner credit and add-back, the resident credit for other states' entity taxes, and the NYC PTET.

Not covered here, with the Guide to use instead:
- New York individual rates and the resident return: `ny-it-201-resident-return`.
- New York corporate franchise tax under Article 9-A: `ny-corporate-franchise-article-9a`.
- Federal SALT cap amounts and phase-down: `us-2026-federal-tax-changes`.
- Other states' elective entity taxes and whether an owner's home state credits New York PTET: `us-pte-state-matrix`.
- New York estimated tax for individuals (IT-2105): `ny-estimated-tax`.
- MCTMT: `ny-mctmt`.

Why the tax exists. Article 24-A was enacted in 2021 (Chapter 59 of the Laws of 2021, Part C, per [TSB-M-21(1)C, (1)I](https://www.tax.ny.gov/pdf/memos/ptet/m21-1c-1i.pdf)). The PTET is an optional tax for "tax years beginning on or after January 1, 2021" ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)). The entity pays the tax. Under IRS Notice 2020-75 the payment is deducted by the entity and is not counted against the owner's federal SALT cap (see the federal section below). The owner then takes a refundable New York credit for the tax paid.

## Ask the client first

- Who are the direct owners, and which of them are individuals, trusts or estates, as against corporations, partnerships or S corporations? Only direct owners taxable under Article 22 get a credit.
- For each direct individual partner or member of a partnership: New York resident for at least half of the year, or not? For a city election: New York City resident for at least half of the year, or not?
- For an S corporation: are all shareholders New York residents now, so it can certify as a resident S corporation when it elects? Are all of them city taxpayers?
- Does the entity expect positive New York income this year, and can it fund the quarterly estimates in cash? If estimates exceed the liability, claim the entity’s refund by check. Do not transfer payments to owners.
- Do any nonresident owners file through a group return (IT-203-GR or IT-203-S)? They cannot claim the credit there.
- What are the owner’s federal deductions and SALT position for 2026? Compare actual federal results with and without the election. The cap alone does not determine the savings. Refer the calculation to `us-2026-federal-tax-changes`.

## The method, step by step

### Rates, bands and thresholds

| Item | Amount, 2026 | Source |
| --- | --- | --- |
| PTET on PTE taxable income of USD 2 million or less | 6.85% of PTE taxable income | [Tax Department, calculating the PTET](https://www.tax.ny.gov/e-services/ptet/calculations.htm) |
| PTE taxable income over USD 2 million, not over USD 5 million | USD 137,000 plus 9.65% of the excess over USD 2 million | [Tax Department, calculating the PTET](https://www.tax.ny.gov/e-services/ptet/calculations.htm) |
| PTE taxable income over USD 5 million, not over USD 25 million | USD 426,500 plus 10.30% of the excess over USD 5 million | [Tax Department, calculating the PTET](https://www.tax.ny.gov/e-services/ptet/calculations.htm) |
| PTE taxable income over USD 25 million | USD 2,486,500 plus 10.90% of the excess over USD 25 million | [Tax Department, calculating the PTET](https://www.tax.ny.gov/e-services/ptet/calculations.htm) |
| NYC PTET on NYC PTE taxable income | 3.876% | [Tax Department, calculating the NYC PTET](https://www.tax.ny.gov/e-services/ptet/calculations-city.htm) |
| Election window | 1 January to 15 March of the PTET year (next business day if a weekend or holiday) | [Tax Department, PTET](https://www.tax.ny.gov/bus/ptet/) |
| Estimated payment, each quarter, share of the required annual payment | at least 25% | [Tax Department, PTET](https://www.tax.ny.gov/bus/ptet/) |
| Required annual payment, current-year test | 90% of the PTET for the taxable year | [Tax Department, PTET](https://www.tax.ny.gov/bus/ptet/) |
| Required annual payment, prior-year test (only if the entity elected for the prior year) | 100% of the PTET for the preceding taxable year | [Tax Department, PTET](https://www.tax.ny.gov/bus/ptet/) |
| Number of estimated payments allowed in the PTET year | up to 12 | [Tax Department, PTET](https://www.tax.ny.gov/bus/ptet/) |
| Entities with more than this many credit claimants upload a data file | 100 | [Tax Department, PTET](https://www.tax.ny.gov/bus/ptet/) |

The Department prints the same State table in [TSB-M-21(1)C, (1)I](https://www.tax.ny.gov/pdf/memos/ptet/m21-1c-1i.pdf) and the same city rate, from tax years beginning on or after 1 January 2022, in [TSB-M-22(1)C, (1)I](https://www.tax.ny.gov/pdf/memos/ptet/m22-1c-1i.pdf). The Department's pages print no end year for the PTET.

### Steps

1. Confirm the entity is eligible. It must be a partnership with a New York filing requirement under Tax Law § 658(c)(1) that is not publicly traded, or a New York S corporation subject to the fixed dollar minimum tax under § 209. See [Department PTET page](https://www.tax.ny.gov/bus/ptet/).
2. List every direct owner. Mark which ones are taxable under Article 22 (individuals, estates, non-grantor trusts). Corporate partners, partnership partners and S corporation partners get no credit. See [PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm).
3. For an S corporation, decide resident or standard. Resident status needs a certification at election time that all shareholders are New York residents. See [Department PTET page](https://www.tax.ny.gov/bus/ptet/).
4. Check the election window. The election runs from 1 January to 15 March of the PTET year, online only, made by an authorized person, not by the tax professional. The 2026 window has closed. See [Department PTET page](https://www.tax.ny.gov/bus/ptet/).
5. Estimate PTE taxable income on the Department's worksheet for the entity type, then apply the rate table. See [calculation page](https://www.tax.ny.gov/e-services/ptet/calculations.htm).
6. If any partner is a New York City resident, or a resident S corporation has only city taxpayer shareholders, consider the NYC PTET in the same online election. See [NYC PTET page](https://www.tax.ny.gov/bus/ptet/city.htm).
7. Pay quarterly estimates by ACH debit through Web File. See [Department PTET page](https://www.tax.ny.gov/bus/ptet/).
8. File the annual PTET return online by 15 March after the PTET year, listing every eligible credit claimant. See [Department PTET page](https://www.tax.ny.gov/bus/ptet/).
9. Give partners their IT-204-IP and shareholders their statements. Reconcile Form IT-653 to the entity return and check the separate State and City add-backs below.
10. Work the federal effect for each owner with `us-2026-federal-tax-changes`, using the deduction rule in [IRS Notice 2020-75](https://www.irs.gov/pub/irs-drop/n-20-75.pdf).

### Eligibility: who can elect

Eligible (both from the [Department PTET page](https://www.tax.ny.gov/bus/ptet/)):
- A partnership, including an LLC treated as a partnership for federal income tax purposes, that "has a filing requirement under Tax Law § 658(c)(1) and is not a publicly traded partnership". It may elect "even if it has partners that are not eligible for the PTET credit, including, but not limited to, corporate partners."
- A New York S corporation (including an LLC treated as an S corporation for New York and federal purposes) as defined by Tax Law § 208.1-A "that is subject to the fixed dollar minimum tax under Tax Law § 209." A federal S corporation with no nexus to New York is an ineligible corporation under § 620(b)(3)(B) and cannot elect.

Not eligible: "single-member LLCs (unless they elect to be treated as an S corporation for New York purposes)", sole proprietorships, trusts, non-profit corporations, and "corporations that are not New York S corporations" ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)). A single-member LLC that is disregarded cannot elect; one that elects S corporation treatment for New York purposes can ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)). So a single-shareholder New York S corporation can elect.

Owners who are not taxable under Article 22. A partnership that elects must include all partners taxable under Article 22, resident and nonresident. It cannot pick which partners take part ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)). Income flowing to a corporate partner, a partnership partner, an S corporation partner or any other owner not taxable under Article 22 is left out of PTE taxable income, and that owner gets no credit. A partnership owned only by a partnership and a corporation may elect, but "will not have any PTE taxable income or PTET credits to distribute" ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).

### Election mechanics

Who elects. "Only an authorized person may make this election on behalf of an eligible partnership or eligible S corporation". "Tax professionals may not make this election on behalf of their clients." For a partnership, an authorized person is a member, partner, owner or other individual with authority to bind the entity and sign returns under Tax Law § 653. For an S corporation, it is an officer, manager or shareholder authorized under state law or the organizational documents, who represents that authority under penalty of perjury. ([Department PTET page](https://www.tax.ny.gov/bus/ptet/))

When. "An eligible entity may opt in on or after January 1, but no later than March 15." If that date falls on a Saturday, Sunday or legal holiday, "the election is due on the next business day." ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)) For the 2026 PTET year, 15 March 2026 was a Sunday, so the last day was Monday 16 March 2026 under that rule. That window is closed: an entity that did not elect cannot elect for 2026. If the rules are unchanged, the 2027 window is 1 January 2027 to Monday 15 March 2027.

Every year. The election "must be made online on an annual basis". It does not carry over. ([Department PTET page](https://www.tax.ny.gov/bus/ptet/))

For State PTET, revoke through the entity account by the first estimated payment deadline. For the City, see the timing caution below. A zero return cannot cancel a valid election. Report the actual result even in a loss year.

No late election. Entities "formed after the annual election deadline" cannot opt in for that calendar year: "There are no tax law provisions to allow for a later opt-in deadline for newly formed entities." ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm))

Fiscal years. A calendar-year entity elects, files and pays on a calendar-year basis. A fiscal-year entity elects, files and pays "for the calendar year in which its fiscal year ends." An entity with more than one short tax year in a calendar year makes one election only, for the first short year that ends in that calendar year. ([Department PTET page](https://www.tax.ny.gov/bus/ptet/); [PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)) A 52/53-week filer uses the nearest calendar month end.

Reorganizations. After a federal F reorganization of an electing S corporation, the election stays in effect for the successor. For a partnership, it stays in effect only if the successor continues the original partnership, the original files no final return, and all the year's income is reported on the successor's return. ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)) If the EIN changed, reconcile the original EIN on the PTET return and IT-653 to successor K-1 amounts before filing.

### Resident against standard S corporation

Two kinds of electing S corporation ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)):
- Electing resident S corporation: one that "certifies at the time it elects to opt in to PTET that all of its shareholders are residents of New York State under Article 22."
- Electing standard S corporation: any other electing S corporation.

 The Department's test is a certification at the time of election that all shareholders are residents for Article 22 purposes. If shareholders may change residence during the year, refer the point (see the last section).

For the [S corporation worksheets](https://www.tax.ny.gov/e-services/ptet/calculations.htm), use Article 9-A New York source amounts for standard filers and full eligible K-1 amounts for resident filers. Include the New York franchise tax on line 13. On line 14 a standard filer includes all PTET paid to New York and apportions other federally deducted income or profits taxes. A resident filer includes the full applicable amounts. Reconcile depreciation and State adjustments on lines 15 and 16 using CT-34-SH and CT-399. Apply the CT-3-S business apportionment factor to these adjustments for a standard filer. Only a resident S corporation meeting the additional city tests can elect NYC PTET.

Partnerships have no separate resident election. They classify each partner instead (next section).

### PTE taxable income

General rule: PTE taxable income "includes all income, gain, loss, or deduction of an electing entity that flows through to a direct partner, member, or shareholder for New York State personal income tax purposes." A direct owner is one issued a federal Schedule K-1 by the entity; a K-1 issued to a disregarded entity counts as issued to the person who reports its activity. ([calculation page](https://www.tax.ny.gov/e-services/ptet/calculations.htm))

Partnerships. Each direct partner taxable under Article 22 is classified as resident or nonresident. "Members or partners may not be classified as part-year residents for PTET purposes." A partner is a resident "if they are a resident of New York for New York personal income tax purposes for at least half of the year." A trust is classified by its own residency, not its beneficiaries'. The partnership computes two pools and adds them ([calculation page](https://www.tax.ny.gov/e-services/ptet/calculations.htm)):
- Nonresident pool: New York source items of nonresident partners, under Article 22 sourcing rules.
- Resident pool: all items of resident partners.
Both pools are computed "without regard for any limitations" such as capital losses, passive activity losses and basis limits. Guaranteed payments are included "to the same extent they are taxable by New York at the individual partner level", and they count as special allocations. A loss in one pool offsets income in the other when totalling PTE taxable income; partners in a negative pool get no credit. ([calculation page](https://www.tax.ny.gov/e-services/ptet/calculations.htm); [PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm))

Add-backs in the base. When computing PTE taxable income, the entity adds back "all pass-through entity taxes paid and deducted for federal purposes in the current year, including taxes paid to New York or to other jurisdictions", and NYC UBT payments deducted federally. An S corporation adds back NYC general corporation tax if computed on the entire net income or alternative base. ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)) Exclude GCT computed on capital or the fixed dollar minimum. For partnerships assign deducted tax to the correct pool on line 14. Reconcile IT-204-IP additions and subtractions on lines 15 and 16 without including State or City PTET again. Obtain advice if a foreign jurisdiction’s tax does not fit the worksheet categories.

Separately stated items. "Other deductions" on the K-1 reduce PTE taxable income and go on the worksheet as negatives ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).

Sale of the business. Gain on an asset sale that flows through on the K-1 and is taxable to the owner is included. Gain on the sale of an owner's interest, which is not on the K-1, is not included ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).

Lines 17a and 17b of each worksheet "apply to tax years 2021 and 2022 only. For 2023 and later, leave these lines blank." ([calculation page](https://www.tax.ny.gov/e-services/ptet/calculations.htm))

### Applying the rate

Apply each fixed amount once and the marginal percentage only to the excess. An amount equal to the ceiling stays in that row. With a loss, check both pools. No estimates are required if the current liability is zero. File even if no tax is due.

### Estimated payments

Due dates. Payments "are due on or before March 15, June 15, September 15, and December 15 in the calendar year prior to the year in which the due date of the return falls", moved to the next business day if the date is a Saturday, Sunday or legal holiday ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)). For the 2026 PTET year the dates were Monday 16 March 2026 (15 March was a Sunday), Monday 15 June 2026, Tuesday 15 September 2026, and Tuesday 15 December 2026. See the [2026 Department calendar](https://www.tax.ny.gov/help/calendar/2026.htm). For a 2027 election, the [2027 calendar](https://www.tax.ny.gov/help/calendar/2027.htm) lists State and City estimates on 15 March, 15 June, 15 September and 15 December 2027.

Required annual payment. It is the lesser of the two tests in the table. "If the entity did not opt in to the PTET for the preceding year, the required annual payment is 90% of the tax reported on the PTET return for the taxable year." ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)) If the current year's PTE taxable income and PTET are zero or less, the lesser of the two tests is zero and no estimated payments are due. If the entity elected for the preceding year and that year's PTET was zero, the lesser of the two tests is also zero, and "no estimated PTET payments are due". Any unpaid PTET must be paid by 15 March following the close of the calendar year in which the tax year ends ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).

Penalties. Late or short payments bear penalty and interest "based on the rules in Article 22". Taxpayers "may not apply the annualized installment method under Tax Law § 685(c)(4)" to reduce the penalty. ([Department PTET page](https://www.tax.ny.gov/bus/ptet/))

How to pay. Authorized persons and tax professionals may both pay. Payments go through Web File "and pay by ACH debit". Entities "cannot pay by check or other methods." Up to 12 payments a year may be made; they can be scheduled ahead until 15 December, and payments from 16 to 31 December are allowed but cannot be scheduled ahead. "An electing entity cannot make estimated tax payments after filing a return." ([Department PTET page](https://www.tax.ny.gov/bus/ptet/))

Apply estimated payments only to the entity's State or City PTET. No transfers to other taxes, related entities or owner accounts. Reconcile both taxes on the same return, including in a loss year.

Overpayments. "Overpayments cannot be carried forward to future years and will automatically be reviewed and processed as a refund." The refund is a physical check to the entity's address of record. ([Department PTET page](https://www.tax.ny.gov/bus/ptet/))

Owners' own estimates. Owners may take the expected PTET credit into account when computing their own IT-2105 estimates ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)). An electing partnership must still make MCTMT estimated payments for nonresident partners on Form IT-2658-MTA ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).

### Annual return

Due date. "On or before March 15, an electing entity must file an annual PTET return using the online return application", on a calendar-year basis, next business day rule applying ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)). For the 2026 PTET year that is Monday 15 March 2027. An entity that elected must file even if it owes nothing ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).

Extension. For 2026, request the six-month extension online by 15 March 2027. The [Department calendar](https://www.tax.ny.gov/help/calendar/2027.htm) shows the extended return due on 15 September 2027. It "is an extension of time to file the annual return, not an extension of time to pay". Filing IT-370-PF or CT-5.4 does not extend the PTET return. With a valid extension the entity may make further PTET payments until it files or until the extended due date, whichever is first, with penalties and interest on payments after the original due date. ([Department PTET page](https://www.tax.ny.gov/bus/ptet/); [PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)) The extension does not move the next year's 15 March election date.

What it reports. The return lists every eligible credit claimant: name and ID number, any disregarded entity through which the claim is made, taxpayer type, ownership percentage, share of the PTET credit, and (for partnerships) resident or nonresident classification. Over 100 claimants requires a comma-delimited .txt or .csv upload. "The entity cannot change any of the reported information once the return is submitted." ([Department PTET page](https://www.tax.ny.gov/bus/ptet/))

Amending. The Tax Commissioner may consent to an amended return "in appropriate circumstances". Requests go through PTET Web File and "must be made within one year of the extended due date of the initial return", whether or not an extension was filed. A federal change does not require an amended PTET return. The entity still "would be required to report federal changes under Tax Articles 22 and 9-A, as applicable" ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).

Informing owners. Partnerships report each partner's resident or nonresident classification and direct share of the PTET on Form IT-204-IP. S corporations give each shareholder a statement with the direct share of the PTET. ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)) The PTET return is separate from the entity's IT-204 or CT-3-S. There is no separate extension form: the extension is requested online.

### Owner-level credit (Form IT-653)

Only eligible direct Article 22 owners can claim. A trust other than a disregarded trust claims its own IT-205 credit and cannot pass it to beneficiaries. For a disregarded grantor trust, test the individual grantor. Exclude partnership and corporate owners from the credit calculation.

Amount. The credit equals the owner's direct share of the PTET reported on the entity's annual return; credits from several entities are added together ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)). For an S corporation, each owner's credit is total PTET multiplied by that owner's ownership percentage. For a partnership, total PTET is split between the resident and nonresident pools in proportion to each pool's PTE taxable income, then within each pool by profit and loss ownership percentage, adjusted for special allocations such as guaranteed payments. If one pool is zero or less, its partners get nothing and the whole PTET goes to the other pool. ([calculation page](https://www.tax.ny.gov/e-services/ptet/calculations.htm); [TSB-M-21(1)C, (1)I](https://www.tax.ny.gov/pdf/memos/ptet/m21-1c-1i.pdf))

Refundable. The credit offsets all tax on Forms IT-201, IT-203 and IT-205. Any excess "is treated as an overpayment, to be credited or refunded without interest" under Tax Law § 606(kkk). ([Department PTET page](https://www.tax.ny.gov/bus/ptet/); [PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm))

Which year. The owner claims the credit on the return for the same tax year as the PTET annual return, whenever the PTET was paid. An owner who filed before receiving the share must amend. ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm))

How. Attach Form IT-653 to an individual return. Nonresident owners must file an individual IT-203. The credit cannot be claimed on the group returns, Form IT-203-GR or Form IT-203-S. ([Department PTET page](https://www.tax.ny.gov/bus/ptet/))

Use the [2026 IT-225 instructions](https://www.tax.ny.gov/forms/current-forms/it/it225i.htm). Add back the State credit claimed on IT-653 line 1 once under A-219. Add back the City credit on line 2 separately under A-222. For IT-203, calculate the New York allocated amount of each applicable modification, A-219 and A-222, under the income, loss or deduction method. For an individual partner or S corporation shareholder, report the distributive or pro rata share of federally deducted State or City estimates above actual liability under A-201 (§ 612(b)(3)). Exclude amounts already covered by A-219, A-220 or A-222. For an estate or trust use IT-205 line 64 for the A-201 adjustment if applicable. A later payment of a prior-year balance does not reduce the credit-year add-back. Check fiduciary instructions separately.

Order of credits. "The resident tax credit is non-refundable and must be applied before the PTET credit, which is fully refundable." ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm))

From 2021 a New York resident may qualify under § 620(b) for a substantially similar entity tax paid to another state, locality or DC on income sourced there and taxed under Article 22. Check partnership or New York S status, including deemed treatment for an ineligible S corporation to the applicable extent. The [jurisdiction list](https://www.tax.ny.gov/bus/ptet/substantially-similar.htm) covers legislation through 15 December 2023 and was updated 19 March 2024. Verify later changes separately. Add back the tax used for the IT-112-R resident credit under A-220. For individual filers, reconcile remaining federally deducted amounts under A-201 without duplication. A part-year resident cannot allocate the resident credit. Confirm any modification allocation separately.

Nonresident owners and their home state. Whether a nonresident's home state gives a credit for New York PTET is that state's rule. It is not on New York's pages. Use `us-pte-state-matrix` and the home state's own Guide.

### NYC PTET

The same rate is in [TSB-M-22(1)C, (1)I](https://www.tax.ny.gov/pdf/memos/ptet/m22-1c-1i.pdf), which applies it to tax years beginning on or after 1 January 2022.

Who can elect ([NYC PTET page](https://www.tax.ny.gov/bus/ptet/city.htm)). Only an entity that opts in to the State PTET for the same year, at the same time, in the same online application, and:
- a partnership: it "has at least one partner or member that is a city taxpayer"; or
- an S corporation: it is a resident S corporation for PTET purposes "and all shareholders are city taxpayers".
A standard S corporation cannot elect.

A city taxpayer is a city resident individual, trust or estate under § 1305. Classify each partner or member for the whole year. At least half the year as a city resident qualifies for the city resident pool. Keep the S corporation shareholder certification separate.

Base. "The NYC PTE taxable income only consists of items flowing through to direct partners, members, or shareholders that are city taxpayers." For a resident S corporation it equals the State PTE taxable income. For a partnership it is the items of the city resident partners only. ([calculation page, city](https://www.tax.ny.gov/e-services/ptet/calculations-city.htm)) Use the [City partnership worksheet](https://www.tax.ny.gov/e-services/ptet/calculations-city.htm) for eligible city residents. On line 14 include State and City PTET and substantially similar taxes paid elsewhere only to the extent paid and deducted federally in that tax year and included in those partners’ taxable income. On lines 15 and 16 reconcile IT-204-IP lines 21 and 23 respectively. Exclude State and City PTET from line 15 to prevent duplication.

Elect online together with State PTET. Use the same estimate dates and percentages, testing the City's prior election separately. File both taxes on one return for the same year. The City page specifies irrevocability after 15 March and also allows next-business-day election deadlines. The FAQ uses the first payment deadline for revocations. If those dates differ, resolve revocation with the Department before 15 March. Filing NYC GCT or UBT is not a condition for electing.

Owner credit. City resident owners claim it on Form IT-653 with their State return. The credit is refundable without interest under Tax Law § 1310(g), and the owner adds it back on Form IT-225. Owners not taxable under Article 30, corporate partners and partnership partners get none. ([NYC PTET page](https://www.tax.ny.gov/bus/ptet/city.htm)) For a partnership, each city resident partner's share is "based on the partner's ... relative share of NYC PTE taxable income" ([calculation page, city](https://www.tax.ny.gov/e-services/ptet/calculations-city.htm)).

### Federal treatment

[IRS Notice 2020-75](https://www.irs.gov/pub/irs-drop/n-20-75.pdf) describes intended regulations and permits reliance before their issuance. For payments from 9 November 2020, check that the partnership or S corporation pays its own qualifying income tax liability to a state, political subdivision or DC. Under that treatment the payment reduces nonseparately stated income in the payment year and stays outside the individual owner’s SALT limit.

Use the entity’s federal taxable year containing the payment. For a calendar-year entity, estimates paid during 2026 are deducted for 2026. A balance paid with the return in March 2027 is deducted for 2027, even though the owners' credit for it is a 2026 credit. The Department's FAQ works this split ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).

Check the applicable federal guidance and the owner’s current SALT position under the One Big Beautiful Bill Act separately. Do not extrapolate the old individual cap in the notice.

Compare actual federal outcomes, including the individual cap and phase-down, with `us-2026-federal-tax-changes`. This Guide does not calculate federal savings.

## Boundary and exception table

### When electing does not help

The first eight come from the Department's pages cited. The last two are federal and home-state questions that this Guide routes out.
- No owner taxable under Article 22. Income to corporations, partnerships and S corporations is outside the base; they get no credit ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).
- Tiered structures. A partner that is itself a partnership gets no credit and "cannot pass the PTET credit through to its partners" ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)). An electing upper-tier partnership includes in its own PTE taxable income the amounts flowing to its direct partners taxable under Article 22, "including any income received from a lower-tier partnership" ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).
- Trust owners whose beneficiaries bear the tax. A non-grantor trust keeps the credit; it cannot pass it to beneficiaries ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)).
- Nonresidents on a group return. The credit cannot be claimed on IT-203-GR or IT-203-S. Each must file an individual IT-203 ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).
- A loss year with excess payments. Estimates cannot be moved to the owners. The entity files and waits for a refund check; nothing carries forward ([Department PTET page](https://www.tax.ny.gov/bus/ptet/)).
- A standard S corporation with resident owners. Only the apportioned New York share enters the base, and the NYC PTET is not available ([calculation page](https://www.tax.ny.gov/e-services/ptet/calculations.htm); [NYC PTET page](https://www.tax.ny.gov/bus/ptet/city.htm)).
- Partners in a negative pool. "Partners in the negative pool will not receive any PTET credit" ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).
- A missed or late election. There is no late relief, including for new entities ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).
- An owner for whom the entity-level deduction may save little federal tax. That turns on the owner's own federal return; see the federal section above and `us-2026-federal-tax-changes`.
- A nonresident whose home state gives no credit for New York PTET. See `us-pte-state-matrix`.

### Defaults when a fact is missing

| Missing fact | Default, and flag it |
| --- | --- |
| Partner residence for PTET | Confirm at least half the year before assigning the resident pool. Check shareholder certifications separately. |
| Whether all S corporation shareholders can be certified as residents | Treat as a standard S corporation until certified |
| Prior election | Obtain the prior return before using the prior-year estimate test. |
| Owner's federal SALT position | Do not assume a federal saving; route to `us-2026-federal-tax-changes` |
| Whether a nonresident files a group return | Ask: the credit cannot be claimed on IT-203-GR or IT-203-S |

### Red flags

| Flag | Why it matters |
| --- | --- |
| Election planned after the adjusted deadline | No late election, even for new entities |
| Tax professional plans to make the election | Only an authorized person may elect |
| Loss year with estimates already paid | No transfer to owners; refund by check after the return |
| Owner is a partnership or a corporation | No credit; income is left out of the base |
| Standard S corporation with only New York resident shareholders | Base limited to the apportioned share; consider certifying as resident at the next election |

## Worked cases

All amounts are invented. The rates are from the table above.

**Case 1, a partnership with a city resident and a nonresident.** A calendar-year partnership elected State and City PTET for 2026 by 16 March 2026. It did not elect for 2025. Two individual partners share profit and loss equally. Partner A is a New York City resident all year. Partner B lives in New Jersey all year. No special allocations, no guaranteed payments. Partnership items for 2026 before any PTET deduction: 3,000,000 of ordinary income. Of B's half (1,500,000), 900,000 is New York source under Article 22 rules.

Step 1, pools. Resident pool (A, all items): 1,500,000. Nonresident pool (B, New York source only): 900,000. PTE taxable income: 1,500,000 + 900,000 = 2,400,000.

Step 2, State PTET. Income is over 2,000,000 and not over 5,000,000, so the second row applies: 137,000 + 9.65% × (2,400,000 − 2,000,000) = 137,000 + 9.65% × 400,000 = 137,000 + 38,600 = 175,600.

Step 3, credits. Resident pool share: 1,500,000 / 2,400,000 = 0.625, and 175,600 × 0.625 = 109,750. Nonresident pool share: 900,000 / 2,400,000 = 0.375, and 175,600 × 0.375 = 65,850. Check: 109,750 + 65,850 = 175,600. Each partner is alone in a pool, so A's credit is 109,750 and B's is 65,850.

Step 4, NYC PTET. The partnership has a city taxpayer partner, so it could elect the NYC PTET in the same election. NYC PTE taxable income is A's items only: 1,500,000. NYC PTET: 1,500,000 × 3.876% = 58,140. A's NYC credit is 58,140.

Step 5, estimates. The entity did not elect for 2025, so the required annual payment is 90% of the current-year tax. State: 175,600 × 90% = 158,040, at least 158,040 × 25% = 39,510 each quarter. City: 58,140 × 90% = 52,326, at least 52,326 × 25% = 13,081.50 each quarter. If the entity pays each instalment on its due date, ending 15 December 2026, the balances are 175,600 − 158,040 = 17,560 (State) and 58,140 − 52,326 = 5,814 (City), due by 15 March 2027.

Step 6, federal timing. The 158,040 + 52,326 = 210,366 paid in 2026 is deducted by the partnership for 2026. The 17,560 + 5,814 = 23,374 paid in March 2027 is deducted for 2027.

Step 7, owners. A files IT-201 with IT-653, claiming 109,750 (State) and 58,140 (City), and adds back the State credit with A-219 on IT-225, and the City credit with A-222. B files an individual IT-203 with IT-653, claiming 65,850 and applying the IT-203 allocation rule for A-219. Any excess over B's New York tax is refunded without interest. B's New Jersey treatment is a New Jersey question: see `us-pte-state-matrix`.

```oa-check
name: New York PTET and NYC PTET for a two-partner partnership, 2026
inputs:
  resident_pool: 1500000
  nonresident_pool: 900000
steps:
  - pte_taxable_income: resident_pool + nonresident_pool
  - state_ptet: 137000 + (pte_taxable_income - 2000000) * 0.0965
  - resident_credit: state_ptet * resident_pool / pte_taxable_income
  - nonresident_credit: state_ptet * nonresident_pool / pte_taxable_income
  - nyc_ptet: resident_pool * 0.03876
  - required_annual_payment: state_ptet * 0.9
  - quarterly_minimum: required_annual_payment * 0.25
expected:
  pte_taxable_income: 2400000
  state_ptet: 175600.00
  resident_credit: 109750.00
  nonresident_credit: 65850.00
  nyc_ptet: 58140.00
  required_annual_payment: 158040.00
  quarterly_minimum: 39510.00
```

**Case 2, a decision: resident or standard S corporation?** A calendar-year New York S corporation is planning for 2027 using the current rules. Assume all adjustments are included and the only difference is apportionment. Its owners' share of income is USD 1,000,000; its Article 9-A business apportionment factor is 60%. All three shareholders live in New York. If it certifies at election that all shareholders are New York residents (an electing resident S corporation), PTE taxable income is the full USD 1,000,000 and the PTET is 6.85% x USD 1,000,000 = USD 68,500. As a standard S corporation, only the apportioned share enters: USD 600,000, PTET USD 41,100. The resident calculation moves USD 27,400 more to the entity. Reconcile the direct credits, federal deduction and cash cost separately. Only the resident election can support NYC PTET, and every shareholder must also be a city taxpayer. For planning, consider certifying as a resident S corporation if every shareholder is a New York resident at election and expected to stay so; if any shareholder may move during the year, refer (the pages give only the certification test). If one shareholder lives in New Jersey, it cannot certify and is a standard S corporation.

```oa-check
name: PTET as a resident or a standard S corporation (decision)
inputs:
  owners_income: 1000000
  apportionment_factor: 0.60
steps:
  - resident_base: owners_income
  - standard_base: owners_income * apportionment_factor
  - ptet_resident: resident_base * 0.0685
  - ptet_standard: standard_base * 0.0685
  - extra_entity_tax_resident: ptet_resident - ptet_standard
expected:
  resident_base: 1000000
  standard_base: 600000.00
  ptet_resident: 68500.00
  ptet_standard: 41100.00
  extra_entity_tax_resident: 27400.00
```

## When to refuse or refer

- Refer any decision that turns on shareholder residence changing during the year for a resident S corporation. The pages give only the certification at election time.
- Refer special allocations, guaranteed payments to non-equity partners and negative-pool cases beyond the Department's examples.
- Refer an amended PTET return request, a notice or an assessment. Do not file an amended return to protest an assessment ([PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm)).
- Refer the federal savings estimate, QBI and self-employment tax effects to a federal Guide or a credentialed preparer.
- Refer a nonresident owner's home-state credit to that state's Guide and `us-pte-state-matrix`.
- Refuse to tell a client an election can still be made for 2026. The window closed on 16 March 2026.
- Refuse to treat a tax professional's own login as the election. The authorized person must sign.

## Filing and payment

- **Election:** online through the entity's Business Online Services account (Corporation tax or Partnership tax, PTET web file, "Pass-through entity tax (PTET) annual election"), 1 January to 15 March, by an authorized person who signs electronically. The NYC PTET election is made in the same application. For State PTET the first estimate deadline controls revocation. When the City dates differ, resolve its deadline with the Department before 15 March.
- **Estimates:** PTET web file, "Pass-through entity tax (PTET) estimated payment", by ACH debit only; 15 March, 15 June, 15 September and 15 December 2026 for the 2026 PTET year (16 March 2026, as 15 March was a Sunday). Tax professionals may pay.
- **Extension:** online by 15 March, six months to file, not to pay.
- **Annual return:** PTET web file, "Pass-through entity tax (PTET) annual return", by Monday 15 March 2027 for the 2026 PTET year, listing every eligible credit claimant. Correct mistakes through the amendment request process.
- **Owners:** IT-204-IP (partners) or a statement (shareholders) with each owner's direct share; owners attach Form IT-653 to IT-201, IT-203 or IT-205 and add back the credit on Form IT-225 (A-219 for State and A-222 for City).

Source for all of this section: [Tax Department, PTET](https://www.tax.ny.gov/bus/ptet/) and [PTET FAQ](https://www.tax.ny.gov/bus/ptet/faq.htm).

## Completion checklist

1. Eligibility: partnership with a § 658(c)(1) filing requirement and not publicly traded, or a New York S corporation subject to the § 209 fixed dollar minimum.
2. Classify partnership owners under the State and City half-year tests. Confirm each eligible claimant’s tax status.
3. S corporation: can it certify all shareholders as New York residents at election time?
4. Election by an authorized person by 15 March (next business day if a weekend or holiday); not by the tax professional. Diary it every year.
5. Check the first estimated payment due date for State revocation. For the City, resolve any conflicting dates before 15 March.
6. Estimates by ACH debit on the four dates; size them on the 90% or 100% tests.
7. Annual return by 15 March; online extension if needed, but pay by 15 March.
8. IT-204-IP or shareholder statements with each owner's direct share.
9. Owners: IT-653, A-219 and A-222 as applicable, individual IT-203 for nonresidents, resident credit and A-220 for other states' entity taxes.
10. Federal: deduct in the year paid; work owner effect with `us-2026-federal-tax-changes`.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Tax Department, Pass-through entity tax (PTET) (updated 3 April 2026). Read for eligibility, the election, revocation, estimates (25%, 90%, 100%, 12 payments, ACH), the annual return, extension, the credit and the resident tax credit. | https://www.tax.ny.gov/bus/ptet/ | 2026-12-19 |
| Tax Department, Calculating the PTE taxable income, the PTET, and the credit (updated 18 June 2025). Read for the three worksheets, the pools, the rate table and the credit pools. | https://www.tax.ny.gov/e-services/ptet/calculations.htm | 2026-12-19 |
| Tax Department, PTET frequently asked questions. Read for owners, tiered partnerships, add-backs, A-219, amended returns, late elections and federal timing. | https://www.tax.ny.gov/bus/ptet/faq.htm | 2026-12-19 |
| Tax Department, New York City pass-through entity tax (updated 3 April 2026). Read for who can elect the NYC PTET, city taxpayers and estimates. | https://www.tax.ny.gov/bus/ptet/city.htm | 2026-12-19 |
| Tax Department, Calculating the NYC PTE taxable income (updated 21 November 2024). Read for the 3.876% rate and the NYC credit. | https://www.tax.ny.gov/e-services/ptet/calculations-city.htm | 2026-12-19 |
| Tax Department, States with a tax substantially similar to PTET. Read for the list used for the resident tax credit. | https://www.tax.ny.gov/bus/ptet/substantially-similar.htm | 2026-12-19 |
| TSB-M-21(1)C, (1)I, Pass-Through Entity Tax. Read for the enactment and the rate table. | https://www.tax.ny.gov/pdf/memos/ptet/m21-1c-1i.pdf | 2026-12-19 |
| TSB-M-22(1)C, (1)I, New York City Pass-Through Entity Tax. Read for the 3.876% rate from 2022. | https://www.tax.ny.gov/pdf/memos/ptet/m22-1c-1i.pdf | 2026-12-19 |
| IRS Notice 2020-75. Read for the entity-level deduction in the year paid and exclusion from the owner's SALT limitation. | https://www.irs.gov/pub/irs-drop/n-20-75.pdf | 2026-12-19 |
| 2026 Form IT-225-I. State and city credit add-backs and resident credit. | https://www.tax.ny.gov/forms/current-forms/it/it225i.htm | 2026-12-19 |
| Department calendar. Read for the 2026 State and City estimate dates. | https://www.tax.ny.gov/help/calendar/2026.htm | 2026-12-19 |
| Department calendar. Read for the 2026 return, extension and 2027 State and City estimate dates. | https://www.tax.ny.gov/help/calendar/2027.htm | 2026-12-19 |

Not yet confirmed: whether the substantially-similar states list (last updated March 2024) reflects later state laws; the 2027 election window applies the current election rule. Confirm any later changes before relying on them.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-19. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ny-pte-tax-ptet` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ny-pte-tax-ptet. If neither is available, confirm every figure against the official source pages cited above before relying on it.
