---
name: fo-individual-income-tax
description: >
  Prepare 2026 Faroese personal-tax working papers for employees, sole traders
  and investors. Establish residence, separate A-income from B-income and
  investment income, reconcile business expenses and pension deductions, and
  compute national and municipal tax, family credits and the statutory income-tax
  ceiling. Check the separate capital-income calculation, housing-interest
  support, rental election, preliminary payments and annual settlement. Use for
  Faroese personal income tax, self-employed profit, child tax credits, private
  investments, foreign work and individual tax returns. Shipping, part-year
  credits, treaty relief, benefits and specified implementation questions
  require additional work identified in Sources. This is tier-2 material
  accepted for partial draft publication after independent AI review; professional
  attestation remains pending.
jurisdiction: FO
category: international
tax_year: 2026
last_updated: 2026-12-24
version: "0.9"
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
type: computation
---

# Faroe Islands individual income tax v0.9

> **Checked against the law.** This Guide prepares income-year 2026 working papers. Selected current law and authority tables were read on 25 October 2026, with the church-tax, spouse and bounded part-year methods checked on 28 October; professional review is pending.

## Who this applies to

Faroese domestic full liability arises from a home under Tax Act §1(1)(1), or, without a home, a stay of at least **180 days in a twelve-month period**, interrupted or not, under §1(1)(4). Exactly 180 meets that stay test; fewer days do not disprove the separate home test. Other statutory routes include specified students/apprentices abroad and seafarers. Determine commencement/cessation and treaty residence separately. Fully liable persons start with worldwide income under §25; nonresidents are limited to §2 categories. [Tax Act §§1–2, 25][tax]

Employees, sole traders, partners, investors and landlords require different schedules. Spouses are individually assessed under §4; allocate a joint business by actual participation and spouse remuneration by actual work. The municipal allowance equalisation in §4(1) is not general joint national-rate taxation. Children are separately taxable subject to §5's family-business wage and gifted-asset-income rules. [Tax Act §§4–5][tax]

Do not import Danish tax bands, an automatic 183-day exemption or a universal net-pay percentage. Pensions, social charges and separate capital tax require their own bases.

## Rates, bands and thresholds

National tax on established annual ordinary taxable income `I`, in DKK:

| Income interval | National tax formula | Tax year / official source |
|---|---|---|
| Below 65,000 | 0 | 2026; [Assessment Act §1(1)(1)](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |
| 65,000 to below 180,000 | 13% × (I − 65,000) | 2026; [§1(1)(2)](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |
| 180,000 to below 330,000 | 14,950 + 15% × (I − 180,000) | 2026; [§1(1)(3)](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |
| 330,000 to below 450,000 | 37,450 + 20% × (I − 330,000) | 2026; [§1(1)(4)](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |
| 450,000 to below 600,000 | 61,450 + 25% × (I − 450,000) | 2026; [§1(1)(5)](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |
| At least 600,000 | 98,950 + 30% × (I − 600,000) | 2026; [§1(1)(6)](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |

[TAKS's dated 2026 table][national] confirms those amounts. Adjacent formulas agree at the boundaries; no step tax is imposed on the whole income.

| Other item | Rule | Tax year / official source |
|---|---|---|
| Municipal exempt amount | First DKK 30,000 of the statutory ordinary base | 2026; [Tax Act §46](https://www.logir.fo/Logtingslogarkunngerd/109-fra-19-09-2023-um-landsskatt-og-kommunuskatt) |
| Municipal rate / child credit | Exact municipality row; Tórshavnar 19% and DKK 9,000 per qualifying child | 2026; [TAKS municipal table](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/talva-yvir-kommunuskatt-kirkjuskatt-og-barnafradratt); [Tax Act §§46–47](https://www.logir.fo/Logtingslogarkunngerd/109-fra-19-09-2023-um-landsskatt-og-kommunuskatt) |
| Church tax | Combined rates for members only. Tórshavn/Ternuryggur 0.85%, Argir/Borðan/Nólsoy 0.90%; check exact locality footnotes elsewhere | 2026; [TAKS table, footnote 8](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/talva-yvir-kommunuskatt-kirkjuskatt-og-barnafradratt) and [Church Finance Act §§11–14](https://logir.fo/Logtingslog/61-fra-07-06-2007-um-figgjarvidurskifti-folkakirkjunnar) |
| National child credit | DKK 10,700 if child under 7 on 1 January; DKK 7,500 if 7–17 | 2026; [Assessment Act §2](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |
| Specified pensioner national credit | Married DKK 10,500 / single DKK 16,200 for specified early/disability pensions; old-age pension credit up to DKK 6,000 | 2026; [Assessment Act §3](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |
| National/municipal/church income-tax ceiling | 50% of statutory taxable income; proportional reduction of the excess | 2026; [Tax Act §54(2)](https://www.logir.fo/Logtingslogarkunngerd/109-fra-19-09-2023-um-landsskatt-og-kommunuskatt) |
| Separate individual capital tax | 35% of positive §14 net gain | 2026; [Capital Income Act §14](https://logir.fo/Logtingslog/164-fra-21-12-2001-um-skatting-av-kapitalvinningi-sum-seinast-broytt-vid-logtingslog-nr-173) |
| Eligible housing-interest support | 35% of qualifying interest; ordinary own-home interest base capped at DKK 100,000 per property, not per co-owner | 2026; [Interest Support Act §§3, 5](https://logir.fo/Logtingslog/148-fra-30-12-1996-um-studul-til-rentuutreidslur-av-lanum-sum-seinast-broytt-vid-logtingslog) |
| Qualifying residential gross-rental election | 25% above combined DKK 100,000 annual allowance; three-year binding election | 2026; [Assessment Act §8a](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |
| Specified limited-tax-liability A-income-only workers | 42% gross; qualifying FAS-equivalent shipping 35% under the stated tests | 2026; [Assessment Act §8(1)](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |
| Fully liable crew, A-income from work aboard FAS-registered ships or ships treated as equivalent | 35% of that income after pension contributions | 2026; [Assessment Act §8(2)](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |
| People living abroad paid Faroese pension under an international social security agreement | 10% of the gross amount | 2026; [Assessment Act §8(3)](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) |

**Tórshavnar kommuna in 2027.** The council retained the **19%** municipal rate and **DKK 9,000** per qualifying child. It rejected the proposed reduction at the final vote on 19 November 2026. Use the [adopted budget, pp. 2, 4 and 15](https://www.torshavn.fo/media/loeldgp4/figgjaraetlan-2027.pdf) for 2027 and the 2026 rate table for the examples below.

The 2026 calculations above use 2026 rates. For **2027 in Eysturkommuna only**, the council adopted a municipal rate of **19.9%** and a credit of **DKK 9,500 per qualifying child** on 30 November 2026. Establish the tax municipality and credit entitlement before using either figure. Check other rates, including church tax, separately. [Final municipal budget](https://www.eysturkommuna.fo/figgjaraetlanin-fyri-2027-endaliga-samtykt/)

## The base

### Ordinary income and deductions

Build separate schedules for wages/benefits, business profit, rents, foreign income and investments. Use the payroll Guide’s [dated 2026 benefit-value schedule](fo-payroll-contributions.md#ordinary-benefit-valuation) for ordinary housing, utilities, meals and cars, with its stated adjustment/exemption limits. A/B classification determines collection, not a new exemption. Tax Act §§57, 60–62 define the routes; doubt about classification is decided by TAKS under §62(2). Ordinary wage/A-income timing generally follows payment, with §28's backstop at the end of the following calendar year and acceleration when liability ceases. [Tax Act §§25, 28, 57, 60–62][tax]

For business profit, reconcile sales and expenses, remove private withdrawals/use, correct inventory and replace accounting depreciation with the statutory asset schedule. Section 31 permits expenses incurred to earn, secure and maintain business income but expressly excludes ordinary expenses of earning A-income/personal employment income. Do not deduct an employee's ordinary work costs as sole-trader costs. Business interest/finance costs follow §33(1)(1), including its unpaid-interest clawback. Pre-trading research expenditure has the separate §32 start-year/next-three-years rule. Carry business losses under §33a only when not usable earlier; debt-release loss reductions must be applied. [Tax Act §§26, 31–33a][tax]

Equipment depreciation requires the Depreciation Act classification, pool, disposal and private-use rules. The ordinary exclusive-business pool maximum is 30%; qualifying items or positive pool remainders of DKK 20,000 or less have separate immediate-deduction rules. Keep the underlying asset evidence; the corporate Guide's [asset schedules](fo-corporate-income-tax.md) explain these shared provisions, without applying its company rate to a person. [Depreciation Act §§1–8][depreciation]

Before finalising an individual's depreciation or investment-fund deduction, apply Tax Act §31(2)–(6)'s separate **personal-consumption floor**. If taxable income is below the statutory consumption computation, increase income toward that amount, but by no more than the depreciation/investment-fund deductions covered by the rule. Section 31(4) excludes year-bound depreciation that would otherwise be lost. Under §31(5), the denied depreciation is treated as not taken in that year; preserve it in the asset records instead of losing it or deducting it twice. For spouses, the statutory consumption calculation includes both spouses' full-year income and opening/closing assets and liabilities. This floor is distinct from an asset's private-use adjustment. Obtain the actual consumption working paper before confirming the base. [Tax Act §31(2)–(6)][tax]

Regulation 98/1987 §1 gives the ordinary indirect consumption calculation: opening net assets plus taxable income, asset increases outside taxable income, deductions that did not reduce assets and nontaxable valuation increases; subtract non-consumption asset reductions not deducted in arriving at income, taxable income that did not increase assets, nondeductible valuation decreases and closing net assets. Reconcile each component. A direct calculation is permitted where acceptable annual accounts include all income/expenses and opening/closing assets/liabilities. Apply §2's particular spouse, separation and death rules rather than mechanically combining every household. [Regulation 98/1987 §§1–3][consumption]

Eligible paid pension contributions have deduction/exclusion under Pension Act §12(3)–(4) in the year contributed, including the specified voluntary payments. This includes qualifying personal insurance and voluntary §2(3) contributions. Do not deduct the same payment twice. Under [§12(5)][pension], a loss can carry forward to a later income year to the extent earlier taxable income could not absorb it. From **28 February 2026**, a transfer before the payout date to another existing or new Faroese pension arrangement for the same saver counts as neither a payout nor a new contribution. Do not deduct the transferred balance again. [Act 23/2026 §1(16), §2](https://logir.fo/Logtingslog/23-fra-26-02-2026-um-broyting-i-logtingslog-um-eftirlon-Eftirlonarlogin) and [Pension Act §15(1)][pension]

The pension contribution itself has a separate pension tax under §12(2)/annex 1, with provisional 40% withholding and final income-linked rates; a personal income-tax deduction does not make the pension payment tax-free. For contributions paid directly to the provider outside the employer system, the provider withholds and remits pension tax to TAKS. Check provider payments under a contribution waiver separately before applying the ordinary rule. Where foreign earnings require a Faroese contribution, identify income tax paid abroad on that contribution for credit against pension tax. Keep this separate from ordinary foreign-income relief and verify the credit amount before claiming. [Pension Act §12(2), (9)][pension]

Mandatory contribution funding, exceptions and collection are in the [payroll Guide](fo-payroll-contributions.md). [Pension Act §§2, 12 and annex 1][pension]

**Small exempt amounts.** Leave out income from home crafts where yearly sales are at most DKK 50,000 ([Tax Act §29(31)][tax]). Leave out pay to referees, linesmen, sports coaches, and leaders and helpers at sports clubs where it is at most DKK 50,000 a year. Someone who uses that rule cannot also receive tax-free expense payments under §29(7) for the same activity, except for work travel abroad ([Tax Act §29b][tax]). This rule does not name athletes.

### Family, municipality and ceiling

For a full-year cohabiting spouse case under §4, first establish each spouse's own taxable income. Where the lower nonnegative income is below DKK 30,000 and the other is above it, the ordinary adjustment transfers the unused amount: `transfer = 30,000 − lower income`; raise the lower income to DKK 30,000 and reduce the higher income by that transfer. TAKS expressly illustrates DKK 20,000 / 300,000 becoming DKK 30,000 / 290,000, and DKK 0 / 300,000 becoming DKK 30,000 / 270,000, automatically at year-end. Keep the spouses separately assessed on the adjusted bases. This bounded method does not settle negative-income, separation, death or part-year spouse cases. Nor does it settle a higher income so close to DKK 30,000 that the transfer would take it below that amount. Check this point with one of our partner accountants. [Tax Act §4][tax]; [TAKS spouse adjustment][spouse]

**When spouses live apart.** Attribute income from each spouse’s own assets to that spouse. Legal separation or divorce ends tax cohabitation when it occurs. If spouses simply part, tax cohabitation ends at the close of that income year. It resumes immediately if they live together again and ends if either loses §1 liability. [Tax Act §4(2), (4)–(7)][tax]

**Who receives the national child credit?** The claimant must be fully liable under Tax Act §1(1), points 1–5, and have a fixed home in the Faroes or be posted abroad as a diplomat. Check the child’s age on 1 January and residence in the Faroes or retained full liability while studying abroad. The credit normally goes to the custody holder. If the child lives elsewhere, the person providing the child’s home may qualify instead. Entitlement ends when the child welfare board takes over care. [Assessment Act §2(1)][rate]

The statutory default for married couples is the husband. Spouses living together may choose the recipient. If they live apart, the spouse with whom the child lives receives the credit from the move-out date. Suppose the husband receives it and moves out on **1 July 2026**, the child stays with the other spouse, both remain fully liable and there is no formal separation, divorce or reconciliation. The recipient changes on **1 July** even though tax cohabitation under §4 ends on **31 December 2026**. Keep the two dates separate. [Assessment Act §2(2)][rate] and [Tax Act §4(5)][tax]

Reduce the national credit proportionately if the recipient is liable for only part of the calendar year. Deduct it from tax. Any excess is paid after the annual assessment when overpaid tax is refunded. If the child alternates between homes but only one parent has custody, that parent keeps the credit in full. For a transfer or split between eligible recipients, send TAKS the preliminary registration form with the agreement signed by both parties. Record the allocation only once. [Assessment Act §2(1)–(3)][rate] and [TAKS child credit][child]

**Which municipality receives the tax?** For 2027, start with the taxpayer’s fixed home for the household on **1 December 2026**. A provider working in another municipality who maintains the household at home remains taxable there. A hospital stay, imprisonment or public duty elsewhere does not change the municipality if another qualifying home remains. [Tax Act §§41(2), 42][tax]

A stay shorter than three months normally does not establish a tax municipality. Include a resumed stay at the same place if the periods together reach three months. If no municipality meets the three-month test during the tax year, each municipality with a qualifying stay of at least one month can tax in proportion to the stay. Refer seafarers and people who continually move for the separate §41(4)–(5) tests. [Tax Act §41][tax]

If liability starts during the year, use the qualifying home at commencement. A start from **1 to 31 December** also fixes the following year’s municipality. For example, assume liability first begins on **15 December 2026** at an established qualifying home in Tórshavnar kommuna that continues throughout 2027. Tax goes to that municipality for the initial period and for 2027. For an existing taxpayer moving between municipalities during the year, at least three continuous months at the new qualifying home triggers sharing of the assessed tax between councils. Do not charge a second full bill. The new municipality’s share runs from the start of the quarter after the move in. If the person moves away again, it ends with the quarter in which that happens. A move on the first day of a quarter counts as the day of moving away. A person who leaves the Faroes pays the municipality where they were liable on leaving until their liability ends. The §1(1)(5) cases have a separate rule. [Tax Act §§43(2), 44][tax]

A taxpayer may challenge the municipality within three months after receiving notice. An unresolved dispute may go to the finance minister. The taxpayer has four weeks after notification of the minister’s ruling to go to court. [Tax Act §43(1)][tax]

Check the municipal child credit separately. For 2027, a council choosing to grant it had to adopt the amount **before 1 December 2026** and set its municipal tax rate **by 1 December 2026**. Confirm credit eligibility separately for a December arrival. Apply any unused qualifying national pensioner credit against municipal tax only up to the amount of that tax. [Tax Act §§46(2), 47(1)–(2)][tax] and [Assessment Act §§2–3][rate]

For municipal calculation, §47 directs rounding taxable income down to a multiple of DKK 100 before computing the tax. Keep that rounding distinct from payment rounding. Compute each national/municipal/church component, eligible credits and the §54(2) proportional ceiling adjustment in a traceable schedule. The ceiling does not establish a 50% limit on every tax, contribution and pension outflow together. Use the bounded part-year method below; unusual credit/ceiling interactions require the additional checks listed in Sources. [Tax Act §§24(2), 46–47, 54(2)][tax]

**Church tax.** Members pay a national rate of at most 0.65%. A parish charge of up to 0.30% may be authorised for a specific need and period. Both rates are set to two decimal places. A non-member may notify the tax authority of a wish to pay the national charge. Check for that election separately and do not infer a local charge from it. All calculations below that exclude church tax assume neither membership nor a voluntary election. [Church Finance Act §§11–14][church]

For an ordinary full-year church member, calculate church tax on the ordinary municipal income base **after the DKK 30,000 exempt amount**, using the actual parish rate. Church Finance Act §§11–13 separates national and local church rates and uses the municipal collection rules. The official 2024 audit report expressly confirms that TAKS calculates church tax in the same way as municipal tax, deducting the municipal exempt amount first. Read with Tax Act §§46–47, the working-paper base is `max(income rounded down to DKK 100 − 30,000, 0)`. Apply the church rate to that base separately; a municipal child credit does not reduce the base. The report also records the Finance Ministry's explanation that the special 42%/35% limited-liability gross levy does not attract an additional church charge. This full-year method does not settle changes of membership during a year, part-year allowances or final sub-krone settlement rounding. [Church Finance Act §§11–14][church]; [Tax Act §§46–47][tax]; [Landsgrannskoðanin, 2024 report §4.10, pp. 44–46][church-audit]; [2026 parish rates][municipal]

### Ordinary arrival and departure during the year

Liability continues while the statutory residence/source conditions are met. Acquiring a home without actually taking up residence does not itself start the home-based route; the 180-day stay route instead starts retrospectively from the first qualifying arrival. Preserve the actual home, arrival/departure and presence evidence. A registration date alone does not decide tax residence. A home retained after departure requires the actual facts to be assessed. [Tax Act §§1, 6–8][tax]; [TAKS VLS C.1][residence]

For a bounded 2026 ordinary resident period with no credits, church membership, foreign relief, spouse transfer or special-rate income, §24(2) requires conversion to full-year income. The TAKS 2026 calculator demonstrates the administrative sequence: actual taxable income × `365 / taxable days`, rounded down to DKK 100; compute the current full-year national and municipal taxes on that annualised base, then multiply their sum by `taxable days / 365`. The municipal exempt amount is applied in the annual calculation before this reduction. Treat this as the observed calculator working-paper method, not an express statutory rounding rule for every component. [Tax Act §§24(2), 46–47][tax]; [TAKS calculator guidance][calculator-info]; [TAKS 2026 calculator][calculator]

**Observed control, not a client assessment:** for DKK 150,000 income over 180 taxable days in Tórshavn, without church tax or any credit, the official calculator shows annualised income DKK 304,100, gross annual tax DKK 85,644 and reduced tax DKK 42,235.40; its final income-tax display is DKK 42,235. The unrounded annual equivalent is DKK 304,166.67. This recomputes as national DKK 33,565 plus municipal DKK 52,079, then ×180/365. Its separately displayed 3% AM charge is DKK 4,500 on actual income. The calculator is expressly indicative. Its displayed child-credit amount differs from the current Assessment Act, so no child-credit result is adopted from it. Part-year credits, spouse cases, changing church membership and final settlement rounding remain separate questions. [Assessment Act §§1–2][rate]; [TAKS calculator][calculator]

### Capital income, rentals and interest support

Separate non-business securities/claims/debt/options/dividends/interest under the Capital Income Act. Securities gains generally use realised proceeds less acquisition basis and FIFO for equal-right shares; business-related investments instead follow §3's ordinary-income route, subject to its irrevocable mark-to-market election. For individuals, §6(4)'s DKK 1,000 annual claim/debt-gain threshold and listed-instrument loss condition are specific rules, not a general allowance against all share gains. Private interest income enters the separate §14 computation under §10, subject to express exemptions. [Capital Income Act §§1, 3–10][capital]

Aggregate eligible §14 categories, carry unused capital losses to the earliest available future capital net gains, and apply 35% to a positive balance. Do not deduct a private capital loss against salary. Reconcile dividend/bank-interest withholding and the separate assessment under §§15–18 instead of taxing the same receipt twice. Pension-scheme investments excluded by §1(5) are not an ordinary private portfolio. Gifts, inheritance and family succession have separate §§11–13 rules. [Capital Income Act §§1, 11–18][capital]

Residential rent can follow ordinary accounts or the §8a gross election. The DKK 100,000 allowance is combined where there are co-owners, and the election binds for three years. TAKS requires qualifying direct residential letting for at least three months with the tenant actually resident; do not extend the election to short-stay tourism. Rent taxed as ordinary income under §8a(2) does not get the DKK 100,000 allowance. Ordinary rental accounts require their own expense and asset schedules. [Assessment Act §8a][rate]; [TAKS housing/rents][rent]

For personal housing/student/other specified borrowing, the separate Interest Support Act supplies relief instead of a general private-interest deduction. Establish full liability and the actual loan purpose/date, qualifying own home and ownership. Home support is capped per property and commissions are excluded. Mixed home/business property is expressly treated under this Act by §2a; mixed-purpose loans must first be split. Negative loan interest reduces eligible expense, and double reimbursement is prohibited. Apply on the required form with bank evidence; the ordinary own-home formula is min(eligible interest, 100,000) × 35%, subject to all eligibility rules. Student loans and older borrowing do not automatically share that property cap. [Interest Support Act §§1–8][support]

**Applying for interest support.** Use the special form. Provide the applicant’s name, address and personal number. Describe the loan, including any increase or refinancing. Give its original amount, start date, first repayment date, final instalment date, loan type and bank account number. For foreign loans also provide the previous year’s interest credited to the loan, including accrued student-loan interest where applicable, the previous year-end balance, the loan type and this year’s estimated interest. Attach the supporting evidence. For an agreement before 18 January 1991, prove the borrowing date. For an own-home loan under §2, item 2(a), prove the cadastral number. [Regulation 101/1997 §§1–4](https://www.logir.fo/Kunngerd/101-fra-11-06-1997-um-skjalprogv-ta-sokt-verdur-um-rentustudul)

**Ordinary own-home loans from 18 January 1991.** Check purchase, construction, repair or conversion of the applicant’s own home in the Faroes. Verify full tax liability, borrower status, registered ownership and occupation of the property with the strongest personal and financial ties. From 1 January 2018, compulsory housing imposed by work can satisfy the residence condition if the applicant does not let the home. [Interest Support Act §§1–3, note 7](https://logir.fo/Logtingslog/148-fra-30-12-1996-um-studul-til-rentuutreidslur-av-lanum-sum-seinast-broytt-vid-logtingslog)

[TAKS](https://www.taks.fo/fo/borgari/studul/rentustudul-til-bustadarlan) pays one person per parcel even with joint ownership. The annual maximum is DKK 35,000 (35% of DKK 100,000). Treat an owner-occupied apartment as a parcel. For construction, attach the loan statement. Only the last two years of construction interest before moving in can qualify, with payment after completion and occupation. Support covers only one home for the same period, including for cohabitants. [Act §§2–5](https://logir.fo/Logtingslog/148-fra-30-12-1996-um-studul-til-rentuutreidslur-av-lanum-sum-seinast-broytt-vid-logtingslog)

- **Application and changes.** On Vangin select Tænastuveitarar → TAKS → Rentustuðul til bústaðarlán or submit the [TAKS form](https://www.taks.fo/fo/borgari/studul/rentustudul-til-bustadarlan) by post or email. Use the same form to notify changes to the loan, home or ownership.
- **Foreign lender.** Each January send TAKS estimated interest for that year. For 2027, send the estimate in January 2027 and report actual interest at year-end. [Support stops if the estimate is missing](https://www.taks.fo/fo/borgari/studul/rentustudul-til-bustadarlan). Verify the payment date. [Section 6(2)](https://logir.fo/Logtingslog/148-fra-30-12-1996-um-studul-til-rentuutreidslur-av-lanum-sum-seinast-broytt-vid-logtingslog) says early each month, while TAKS lists the last working day.
- **DIS seafarers.** [TAKS requires annual confirmation](https://www.taks.fo/fo/borgari/studul/rentustudul-til-bustadarlan) from Udligningskontoret of no other interest reimbursement. Missing confirmation stops support. If an existing recipient starts under DIS, support stops from registration pending that evidence.
- **Other loans.** For qualifying student loans check interest accrued before repayment starts and during repayment. For loans from 18 January 1991 used to pay a guarantee under §33 no. 2 of the Tax Act, the guarantee must have been agreed before 3 December 1994. [Act §§2 and 4](https://logir.fo/Logtingslog/148-fra-30-12-1996-um-studul-til-rentuutreidslur-av-lanum-sum-seinast-broytt-vid-logtingslog)

**Papers for guarantee, education and cooperative-housing loans.** The regulation still uses the Act’s old letters, so match by type of loan. For its guarantee item, [§4(5)](https://www.logir.fo/Kunngerd/101-fra-11-06-1997-um-skjalprogv-ta-sokt-verdur-um-rentustudul) asks for four papers:

- the guarantee document or similar evidence;
- confirmation that the claim was made against the guarantor;
- confirmation that the claim was paid;
- confirmation that the loss is established.

These fit loans used to pay a guarantee, now item (d) in [§2(1)(2) of the Act](https://logir.fo/Logtingslog/148-fra-30-12-1996-um-studul-til-rentuutreidslur-av-lanum-sum-seinast-broytt-vid-logtingslog). Regulation §4(4) asks for the payment agreement for the old item (b). The Act now lists cooperative housing under (b) and education under (c), and no source read says which of them that paper is for. Check this point with one of our partner accountants.

### Special work categories

For 2026, first identify taxable income earned in money or in kind during the income year from work abroad or aboard a foreign ship. Exclude remuneration within Article 15(4) of the Nordic treaty, Faroese envoys abroad and crews on FAS, DIS or other Faroese-registered vessels from the §25b route. Establish treaty treatment separately. [Tax Act §25b][tax]

Deduct 30% of taxable §25b(1) income up to the applicable annual limit. Use the higher transitional limit only with evidence of **both** §25b(1) income in 2024 and relief under Article 25(2)(c) of the Nordic treaty for that year. The limits are alternatives. [Tax Act §33(1)(13) and (2)][tax]

| Income year | Ordinary limit (DKK) | Transitional limit (DKK) |
|---|---:|---:|
| 2025 | 72,000 | 120,000 |
| 2026 | 48,000 | 96,000 |
| 2027 | 48,000 | 72,000 |
| From 2028 | 48,000 | 48,000 |

For 2026, deduct the compulsory pension contribution where the worker is liable for it, without duplicating any deduction already taken. Apply 35% to the remaining §25b income after the deductions. Allocate half the tax to the municipality and half to the state. [Assessment Act §1(2)][rate]

The separate foreign-work expense deduction excludes §25b(1) income. Check additional costs for food, rent, travel, transport or sickness and accident insurance from income-earning work abroad or aboard a foreign ship. Within a twelve-month period the work-related stay abroad must last two continuous months or total at least 100 days. From 2026, allow DKK 120 per qualifying day up to taxable foreign income. [Tax Act §33(1)(12)][tax]

The statutory fishing-income deduction is 14% of qualifying catch income up to DKK 300,000 under §33(1)(17). Qualifying apprentices have up to DKK 50,000 annual deduction, proportional to qualifying days, under §33(1)(19); an ordinary student internship is not an apprenticeship. FAS/DIS, frontier work, overseas public service and treaty exemptions still require their own facts and authority. [Tax Act §33(1)(17), (19)][tax]

**Fully liable crew on FAS ships.** A-income from work aboard a FAS-registered ship, or one treated as equivalent, is taxed at 35% after pension contributions. Include it in the ordinary tax base too, then take off the part of the income tax that falls on it. The effect is that it can raise the rate on other income without being taxed twice. The 35% tax goes to the national treasury. [Assessment Act §8(2)][rate]

### Commuting and a second household

Keep both support applications separate from the foreign-work deduction above.

**Commuting.** Under [TAKS guidance](https://www.taks.fo/fo/borgari/studul/ferdastudul), screen employees for travel costs, Faroese residence and full tax liability. Count the round trip between home and work. The usual minimum is 30 km in total per day, with support for up to 220 working days per year. Sea travel and subsea tunnels can qualify below that distance. Air travel is excluded. For a second household, check the trip from the rented home to work separately.

Apply online at ferdastudul.taks.fo once the calendar year has ended, for the entire previous year. [TAKS gives 31 December of the following year](https://www.taks.fo/fo/borgari/studul/ferdastudul) as the deadline. That means 31 December 2026 for 2025 costs and 31 December 2027 for 2026 costs under the current guidance. Recheck before filing. Hold the final amount and special routes for review.

**Second household.** Under [Act 95/1997 §§1–2 and 5](https://logir.fo/Logtingslog/95-fra-06-06-1997-um-studul-til-dupult-husarhald-sum-broytt-vid-logtingslog-nr-174), check Faroese residence and work-related costs of keeping two households in the Faroes. From 1 January 2019 the family test requires marriage or an established long-term cohabiting relationship. Applicants receiving other reimbursement for second-household costs are ineligible. [Regulation 43/2025 §§1–4 and 6](https://logir.fo/Kunngerd/43-fra-27-03-2025-um-studul-til-dupult-husarhald) also bars support where the applicant is entitled to other reimbursement for travel or the second household. Use the prescribed form, get landlord confirmation of the dwelling and rental period and apply through [Vangin or on paper](https://www.taks.fo/fo/borgari/studul/studul-til-dupult-husarhald).

From 29 March 2025, the [regulation](https://logir.fo/Kunngerd/43-fra-27-03-2025-um-studul-til-dupult-husarhald) sets DKK 488 per month for rent and DKK 20.50 per working day for extra food costs. Check one domestic round trip a week under the separate travel rules. For each January–June and July–December period, the applicant bears DKK 850. Only expenses above the minimum qualify. [TAKS illustrates](https://www.taks.fo/fo/borgari/studul/studul-til-dupult-husarhald) 12 × 488 + 220 × 20.50 = DKK 10,366, without showing that minimum. Verify both periods and any travel overlap before quoting a net award.

For household support, [§3](https://logir.fo/Logtingslog/95-fra-06-06-1997-um-studul-til-dupult-husarhald-sum-broytt-vid-logtingslog-nr-174) provides for bank payment no later than the end of July and January. [TAKS](https://www.taks.fo/fo/borgari/studul/studul-til-dupult-husarhald) lists Friday payouts. Do not promise a specific payment date. For either scheme, file a [written, reasoned appeal](https://logir.fo/Kunngerd/43-fra-27-03-2025-um-studul-til-dupult-husarhald) with Føroya Kærustovn within four weeks of receiving the decision notice.

## Deadlines and filing

**Filing for 2026.** The ordinary individual deadline is **1 May 2027**, a Saturday. The separate **1 July 2027** deadline in [§100(3)][tax] covers specified estates and entities. The text also cites §2. Do not rely on nonresidence alone to defer an individual filing. [TAKS][returns] gives 1 May for ordinary and self-employed individuals. Resolve uncertain status before that date. For a required return, check receipt by TAKS or posting by the applicable date. Keep the receipt and plan ahead of the weekend. Do not assume a Monday extension. A return submitted through TAKS self-service counts as signed under §102. Check the applicable channel, particularly for accounts.

**Individual extension.** [TAKS][returns] requires a valid reason and a written application by post for one person at a time. All previous ordinary and capital gains returns, accounts and property statements must have been filed before 30 April. This is a condition on earlier filings. Check approval and the actual extended deadline. [Section 105][tax] sets an outer limit of **15 August**.

**Check the annual assessment.** Under [§101][tax], an individual can omit the separate ordinary return only if the tax authority’s annual assessment arrives before the filing deadline expires and the taxpayer is satisfied that the underlying information is correct and complete. If the statement is wrong, file a return with the correct information. Check benefits against the worker’s copy of the employer report under §118(6). Neither that copy nor an overview provided to the employer replaces the individual assessment. A missing form does not excuse filing.

**Underassessment.** If the individual filed no return and the §101(2) assessment is too low, notify the assessment authority within **four weeks** of receipt. The clock starts no earlier than expiry of the filing deadline. Correct known gaps before that deadline. The four weeks do not extend it. Intentional or grossly negligent breach can bring a fine, with more serious sanctions for evasion. [Section 139a][tax]

**Accounts.** Attach the applicable property statement. For a self-employed person required to keep books, include the income statement and opening and closing balance sheets. Use the appropriate TAKS Excel template and submit the accounts with the return on Borgaragluggin. The postal option for an ordinary return does not cover these accounts. Missing the mandatory accounts invalidates the return. The authority may set a deadline and impose DKK 100 a day from expiry until it receives the material. [Tax Act §§100(5), 103][tax] and [TAKS returns][returns]

Update preliminary registration where expected income changes. If you move to the Faroes mid-year and know what you will earn during the rest of the year, you can [register that estimate with TAKS](https://www.taks.fo/fo/borgari/bolkar/at-flyta-heim). Keep this estimate separate from the final allocation of credits. B-tax is ordinarily due on the first of each month, payable through the 20th, with weekend/public-holiday extension; if annual B-tax is **below** DKK 1,000, two instalments fall on 1 June and 1 December under §74. Extra voluntary preliminary payment can be made by **31 January** of the assessment year under §76. [Tax Act §§67–76][tax]

Reconcile final tax with A/B and voluntary payments under §77. Ordinary residual tax carries a **4% supplement**; the usual assessed schedule is three equal instalments due 1 May/June/July, payable through the 20th, with the small-balance and later-issued assessment rules in §78. A balance including supplement of DKK 100 or less is not collected; DKK 1,000 or less uses the specified single-instalment route. Follow the actual assessment rather than inventing monthly deductions after year-end. [Tax Act §§77–80][tax]

**If you paid too much.** The surplus is repaid if it comes to DKK 25 or more including the supplement. The supplement is 4% of the surplus. Money paid in voluntarily under §76 gets no supplement. Repayment is due before 1 October of the assessment year. After that date, interest is 0.7% for each month begun from 1 October. Any personal tax you still owe, with interest, is taken off first. Only whole krónur are paid. [Tax Act §79][tax]

**Capital income.** Check the capital statement independently of the ordinary annual assessment. Report the §14 amount digitally or on the TAKS form by the applicable ordinary return deadline. No additional form is required if the capital statement received is correct and complete. A missing or late required complete capital return leads to an estimated assessment. A residual balance of DKK 500 or less is not collected. A refund below DKK 50 is not paid. Both are settlement thresholds. Tax falls due on the first of the month after issue of the assessment and is payable through the 20th. [Capital Income Act §18][capital]

## Penalties and interest

A missing/late complete ordinary return permits estimated assessment, a DKK 1,000–5,000 fine, and tax increases of 2% if less than seven days late or 5% if at least seven days late. Section 104(3) permits relief on supported application, not automatically. Late tax/preliminary tax carries **0.7% per commenced month** from the due date under §135. Separate capital-return/payment rules are in Capital Income Act §18, including the corresponding late-return fine and increases. For late capital tax, charge 0.7% per commenced month from the due date, also on booked interest. The interest is not deductible under the Tax Act. [Tax Act §§104, 135][tax]; [Capital Income Act §18][capital]

False/misleading information with evasion intent is subject to Tax Act §139 fine, detention or up to two years' imprisonment, with separate gross-negligence treatment. Sections 139a–141 cover specified statement corrections, nonfiling and information/control failures. No fixed offence fine is invented here. Distinguish the §78 residual-tax supplement from late-payment interest or an offence penalty. [Tax Act §§78, 139–141][tax]

## Cross-border points

Classify domestic versus treaty residence, work location, payer, actual days, income article and relief evidence. The 42% A-income-only nonresident rule does not govern every foreign person's Faroese property/business income. A stay below 180 days does not itself prove treaty exemption. Tax Act §1(3) restricts deductions for a treaty-foreign resident to expenses concerning income the Faroes may tax. [Tax Act §§1–2][tax]; [Assessment Act §§1, 8][rate]

Capital Income Act §19 permits capped foreign-tax credit for capital income from a country **without** a double-tax treaty. Tax Act §154 supplies the separate ordinary-income credit; it applies only where no treaty has been made with the other country, and it cannot exceed the Faroese tax that falls on that income; the [cross-border Guide’s bounded method](fo-cross-border-payments.md#ordinary-foreign-tax-credit) explains source expenses, the positive-base fraction and credit ordering. Treaty credits/exemptions, nonpositive bases and the other stated limits require their own authority; do not use §19 as a universal credit rule. Individual securities departure/entry and deferral are covered in the [cross-border Guide](fo-cross-border-payments.md). [Capital Income Act §§2a–2f, 19][capital]

[Church calculation and its supporting arithmetic](../../evidence/ledgers/faroe-islands-2026-evidence/fo-individual-income-tax-supplementary-controls.md) is retained in supplementary research.

## Two worked examples that recompute

### 1. Ordinary full-year resident

Assume a full-year adult resident in Tórshavnar, no church membership, child/pensioner credit or special income, and established ordinary taxable income DKK 300,000 after base adjustments. National tax is DKK 32,950 and municipal tax DKK 51,300, total DKK 84,250. This is income tax, not take-home pay or total pension/social charges. [Assessment Act §1][rate]; [Tax Act §46][tax]; [2026 municipality row][municipal]

```oa-check
name: Faroese ordinary full-year resident income tax
inputs:
  base: 300000
steps:
  national: 14950 + (base - 180000) * 0.15
  municipal: (base - 30000) * 0.19
  income_tax: national + municipal
expected:
  national: 32950
  municipal: 51300
  income_tax: 84250
```

### 2. Sole trader, child credit and private investments

Assume a full-year eligible non-church Tórshavnar resident, with DKK 600,000 business revenue, DKK 260,000 deductible non-private costs, and an ordinary exclusive-business opening equipment pool DKK 200,000 with no additions/disposals. Electing 30% depreciation gives DKK 60,000. An independently eligible DKK 40,000 pension payment made in 2026 is deducted once, leaving ordinary income DKK 240,000. Assume the independently verified statutory personal-consumption computation is DKK 200,000, so the §31 floor requires no increase; this is a case input, not a statutory fixed allowance. The resident is the sole eligible recipient of the full-year credits for one child aged five on 1 January. National tax DKK 23,950 less DKK 10,700 credit is DKK 13,250; municipal DKK 39,900 less DKK 9,000 is DKK 30,900. Separate non-business share gains DKK 40,000, fully eligible share loss DKK 5,000 and bank interest DKK 5,000 give DKK 40,000 capital net gain and DKK 14,000 capital tax. Combined ordinary/capital income tax is DKK 58,150, before withholding credits. Pension contribution tax and social charges are separate. Assume no prior capital losses, foreign credit, private-use adjustment, special regime or other deduction. [Tax Act §§31, 46][tax]; [Assessment Act §§1–2][rate]; [Pension Act §12][pension]; [Depreciation Act §2][depreciation]; [Capital Income Act §§4, 10, 14][capital]; [municipal row][municipal]

```oa-check
name: Faroese sole trader deductions credits and separate capital result
inputs:
  revenue: 600000
  costs: 260000
  equipment_pool: 200000
  depreciation_rate: 0.30
  eligible_paid_pension: 40000
  verified_personal_consumption: 200000
  national_child_credit: 10700
  municipal_child_credit: 9000
  share_gain: 40000
  eligible_share_loss: 5000
  bank_interest: 5000
steps:
  depreciation: equipment_pool * depreciation_rate
  base_before_consumption_floor: revenue - costs - depreciation - eligible_paid_pension
  consumption_floor_increase: min(max(verified_personal_consumption - base_before_consumption_floor, 0), depreciation)
  ordinary_base: base_before_consumption_floor + consumption_floor_increase
  national_before_credit: 14950 + (ordinary_base - 180000) * 0.15
  municipal_before_credit: (floor(ordinary_base / 100) * 100 - 30000) * 0.19
  national_tax: national_before_credit - national_child_credit
  municipal_tax: municipal_before_credit - municipal_child_credit
  capital_net: share_gain - eligible_share_loss + bank_interest
  capital_tax: capital_net * 0.35
  income_tax: national_tax + municipal_tax + capital_tax
expected:
  depreciation: 60000
  consumption_floor_increase: 0
  ordinary_base: 240000
  national_before_credit: 23950
  municipal_before_credit: 39900
  national_tax: 13250
  municipal_tax: 30900
  capital_net: 40000
  capital_tax: 14000
  income_tax: 58150
```

## Ask the client first

- Where was the home, tax residence and actual presence, with dates of arrival, departure and any municipality move?
- Which receipts are employment, business, rental, pension, investment or foreign-work income, and what was paid/withheld when?
- What costs, asset registers, private use, carried losses and pension payments support the ordinary base?
- What are the children's ages on 1 January, custody/home/residence, credit allocation and relevant pensioner status?
- Which securities, acquisition bases, bank-interest statements, foreign taxes and migration events need a separate capital schedule?
- What preliminary registrations, final statements, returns, extension decisions, loan-support approvals and payment receipts exist?

## Sources

| Source | Provisions / purpose | Read on |
|---|---|---|
| [Tax Act][tax] | §§4(1), 29(31), 29b, 44, 79 and 154 | 2026-12-24 |
| [Assessment Act][rate] | §§8(2)–(3) and 8a(2) | 2026-12-24 |
| [Regulation 101/1997](https://www.logir.fo/Kunngerd/101-fra-11-06-1997-um-skjalprogv-ta-sokt-verdur-um-rentustudul) and [Interest Support Act][support] | Regulation §4, Act §2(1), papers by type of loan | 2026-12-24 |
| [Tax Act §§4, 41–44, 46–47](https://www.logir.fo/Logtingslogarkunngerd/109-fra-19-09-2023-um-landsskatt-og-kommunuskatt) | Spouse dates, tax municipality, December commencement, council decisions and appeals | 2026-12-22 |
| [Assessment Act §2](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) | National child credit, move-out date, proportional reduction and refund | 2026-12-22 |
| [Church Finance Act §§11–14](https://logir.fo/Logtingslog/61-fra-07-06-2007-um-figgjarvidurskifti-folkakirkjunnar) | National election, parish permission and rate limits. Retained official text checked again on 22 December 2026 | 2026-10-28 |
| [TAKS home loans](https://www.taks.fo/fo/borgari/studul/rentustudul-til-bustadarlan) | Eligibility, application, foreign estimates, DIS, changes and payment timing | 2026-12-21 |
| [Act 148/1996](https://logir.fo/Logtingslog/148-fra-30-12-1996-um-studul-til-rentuutreidslur-av-lanum-sum-seinast-broytt-vid-logtingslog) | §§1–6, note 7, housing and guarantee conditions, student interest and payment timing | 2026-12-21 |
| [Act 95/1997](https://logir.fo/Logtingslog/95-fra-06-06-1997-um-studul-til-dupult-husarhald-sum-broytt-vid-logtingslog-nr-174) | §§1–5, 7–8, amendment notes | 2026-12-21 |
| [Regulation 43/2025](https://logir.fo/Kunngerd/43-fra-27-03-2025-um-studul-til-dupult-husarhald) | §§1–6, effective date and reimbursement restrictions | 2026-12-21 |
| [TAKS household support](https://www.taks.fo/fo/borgari/studul/studul-til-dupult-husarhald) | Application and example before reconciling the minimum | 2026-12-21 |
| [TAKS commuting support](https://www.taks.fo/fo/borgari/studul/ferdastudul) | Conditions, transport, annual filing and deadline | 2026-12-21 |
| [Tórshavnar kommuna](https://www.torshavn.fo/media/loeldgp4/figgjaraetlan-2027.pdf) | 2027 municipal rate and credit, case 26/04948, final vote | 2026-12-20 |
| [TAKS on returning home](https://www.taks.fo/fo/borgari/bolkar/at-flyta-heim) | Mid-year preliminary registration | 2026-12-20 |
| [Eysturkommuna](https://www.eysturkommuna.fo/figgjaraetlanin-fyri-2027-endaliga-samtykt/) | Final 2027 budget, published 1 December 2026 | 2026-12-19 |
| [Tax Act][tax] and [Assessment Act][rate] | Retained statutory texts, §§25b and 33 and Assessment Act §1(2), including the enacted deduction schedule | 2026-12-19 |
| [Tax Act][tax], [TAKS returns][returns] and [Capital Income Act][capital] | §§100–103, 105, 118 and 139a and separate capital reporting under §18 | 2026-12-21 |
| [Current Tax Act](https://www.logir.fo/Logtingslogarkunngerd/109-fra-19-09-2023-um-landsskatt-og-kommunuskatt) | §§1–5, 24–34, 41–47, 54, 57–80, 100–105, 135, 139–141; selected personal-tax provisions | 2026-10-25 |
| [Assessment Act](https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170) | §§1–3, 8–8a; bands, credits, special categories and rental election | 2026-10-25 |
| [Capital Income Act](https://logir.fo/Logtingslog/164-fra-21-12-2001-um-skatting-av-kapitalvinningi-sum-seinast-broytt-vid-logtingslog-nr-173) | §§1–19, selected ordinary/private classification and individual computation provisions | 2026-10-25 |
| [Regulation 98/1987](https://logir.fo/Kunngerd/98-fra-14-12-1987-um-uppgerd-av-skattligu-eginnytsluni) | §§1–3; statutory personal-consumption working paper and household cases | 2026-10-25 |
| [Depreciation Act](https://logir.fo/Logtingslog/52-fra-29-12-1971-um-skattligar-avskrivingar-vm-sum-seinast-broytt-vid-logtingslog-nr-174) | §§1–8; equipment deduction used in the example | 2026-10-25 |
| [Pension Act](https://logir.fo/Logtingslog/49-fra-14-05-2013-um-eftirlonarsamansparing-og-skatt-af-eftirlon-og-rentutryggingum) | §§1–3, 12, 17, annex 1; eligible paid contributions and separate pension taxation | 2026-10-25 |
| [Regulation 101/1997](https://www.logir.fo/Kunngerd/101-fra-11-06-1997-um-skjalprogv-ta-sokt-verdur-um-rentustudul) | Application and foreign-loan evidence, §§1–4 | 2026-12-19 |
| [Interest Support Act](https://logir.fo/Logtingslog/148-fra-30-12-1996-um-studul-til-rentuutreidslur-av-lanum-sum-seinast-broytt-vid-logtingslog) | §§1–8; loan purposes, property cap, rate and application | 2026-10-25 |
| [TAKS 2026 national table](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/talva-yvir-landsskatt) | Cross-check statutory bands | 2026-10-25 |
| [TAKS 2026 municipal/church/child table](https://www.taks.fo/fo/borgari/gjoeld-og-agodar/talva-yvir-kommunuskatt-kirkjuskatt-og-barnafradratt) | Current municipality rates, credits and locality footnotes | 2026-10-25 |
| [TAKS child credit](https://www.taks.fo/fo/borgari/fradrattur/barnafradrattur) | Allocation/application/refund procedure | 2026-10-25 |
| [Church Finance Act](https://logir.fo/Logtingslog/61-fra-07-06-2007-um-figgjarvidurskifti-folkakirkjunnar) | §§11–15; membership, national/local church tax and municipal collection rules | 2026-10-28 |
| [Landsgrannskoðanin 2024 annual report](https://lg.fo/download/file/f3e290b4e758ae966b65955f9beb36e8c540831d.pdf) | §4.10, pp. 44–46; TAKS's actual church-tax base and limited-liability explanation | 2026-10-28 |
| [TAKS spouse adjustment](https://www.taks.fo/fo/borgari/fradrattur/hjunafradrattur) | Explicit full-year 0/300,000 and 20,000/300,000 adjustment examples; Tax Act §4 checked with them | 2026-10-28 |
| [TAKS VLS C.1](https://www.taks.fo/fo/log/vegleidingarskriv-vls-2015/c-subjektiv-skattskylda-likamligir-personar-tviskatting) | Selected residence commencement/cessation discussion, cross-checked against current §§6–8; obsolete examples excluded | 2026-10-28 |
| [TAKS calculator](https://www.eskatt.fo/sjtp/sjtpsim.aspx) and [guidance](https://www.taks.fo/fo/borgari/skattur/skattaroknarin) | Actual 2026 synthetic no-credit/no-church 365-day and 180-day runs at DKK 150,000; indicative observed method, child-credit display excluded | 2026-10-28 |
| [TAKS housing/rents](https://www.taks.fo/fo/borgari/skattur/skattur-og-husaleiga) | Gross-rental eligibility and ordinary-accounts distinction | 2026-10-25 |
| [TAKS return procedure](https://www.taks.fo/en/individuals/tax/tax-return) | Statements, accounts, returns and extensions | 2026-10-25 |

Not yet confirmed. Check this point with one of our partner accountants. The open points are: exact part-year credit calculations and spouse adjustments on changed facts, part-year or membership-change church calculations and final sub-krone settlement rounding, unusual ceiling/credit interaction, benefit part-year/payment adjustments and full exemption implementation, foreign-credit nonpositive bases, tax changes, unused-credit treatment and treaty relief, overseas and shipping cases beyond the §25b and expense methods above, special business/asset regimes, papers for cooperative-housing and education loans, other loan filing exceptions and precise payment timing. Hold special travel routes, overlap, final amounts and household form details pending further evidence. Those are remaining ordinary/special-case gaps, not exemptions; the personal-tax domain remains partial. Independent whole-pack AI review accepted the previous v0.4 material for partial tier-2 draft publication on 25 October 2026; this update requires fresh review. Professional attestation remains pending.

[tax]: https://www.logir.fo/Logtingslogarkunngerd/109-fra-19-09-2023-um-landsskatt-og-kommunuskatt
[rate]: https://logir.fo/Logtingslog/87-fra-01-09-1983-um-aseting-av-skatti-sum-seinast-broytt-vid-logtingslog-nr-170
[capital]: https://logir.fo/Logtingslog/164-fra-21-12-2001-um-skatting-av-kapitalvinningi-sum-seinast-broytt-vid-logtingslog-nr-173
[consumption]: https://logir.fo/Kunngerd/98-fra-14-12-1987-um-uppgerd-av-skattligu-eginnytsluni
[depreciation]: https://logir.fo/Logtingslog/52-fra-29-12-1971-um-skattligar-avskrivingar-vm-sum-seinast-broytt-vid-logtingslog-nr-174
[pension]: https://logir.fo/Logtingslog/49-fra-14-05-2013-um-eftirlonarsamansparing-og-skatt-af-eftirlon-og-rentutryggingum
[support]: https://logir.fo/Logtingslog/148-fra-30-12-1996-um-studul-til-rentuutreidslur-av-lanum-sum-seinast-broytt-vid-logtingslog
[national]: https://www.taks.fo/fo/borgari/gjoeld-og-agodar/talva-yvir-landsskatt
[municipal]: https://www.taks.fo/fo/borgari/gjoeld-og-agodar/talva-yvir-kommunuskatt-kirkjuskatt-og-barnafradratt
[child]: https://www.taks.fo/fo/borgari/fradrattur/barnafradrattur
[church]: https://logir.fo/Logtingslog/61-fra-07-06-2007-um-figgjarvidurskifti-folkakirkjunnar
[church-audit]: https://lg.fo/download/file/f3e290b4e758ae966b65955f9beb36e8c540831d.pdf
[rent]: https://www.taks.fo/fo/borgari/skattur/skattur-og-husaleiga
[returns]: https://www.taks.fo/en/individuals/tax/tax-return
[spouse]: https://www.taks.fo/fo/borgari/fradrattur/hjunafradrattur
[residence]: https://www.taks.fo/fo/log/vegleidingarskriv-vls-2015/c-subjektiv-skattskylda-likamligir-personar-tviskatting
[calculator-info]: https://www.taks.fo/fo/borgari/skattur/skattaroknarin
[calculator]: https://www.eskatt.fo/sjtp/sjtpsim.aspx

<!-- openaccountants-cta-block -->

---

## Talk to an accountant

Find the current Guide and professional-review status at [OpenAccountants](https://www.openaccountants.com).
