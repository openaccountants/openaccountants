---
name: my-corporate-income-tax
description: "Calculate Malaysian corporate income tax for YA 2026, test the SME rates and reconcile CP204 instalments with Form e-C. Covers foreign income, dividends, withholding tax, unlisted share disposals and Pillar Two screening."
jurisdiction: MY
category: international
tax_year: 2026
tax_year_notes: "Year of Assessment (YA) 2026; Income Tax Act 1967 as at 1 January 2026 (including Finance Act 2024 and Finance Act 2025)."
last_updated: 2026-12-12
version: "2.0"
type: computation
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
reviewed_by: "MUHAMMAD HANIS MAT HUSSIN"
reviewed_on: 2026-11-03
tier: 1
domain: income-tax
---

# Malaysia Corporate Income Tax

## Scope

Calculate a company's Malaysian income tax for the Year of Assessment (YA) 2026 in ringgit (RM). The ordinary rate is **24%**. A qualifying resident company incorporated in Malaysia pays **15%, 17% and 24%** on successive bands of chargeable income. Test eligibility before using the bands. Keep tax on domestic capital disposals and tax withheld for payees separate from the company's annual balance.

Use the [Income Tax Act 1967 (ITA), Act 53, as at 1 January 2026](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf), including Finance (No. 2) Act 2023 [Act 851], Finance Act 2024 [Act 862] and Finance Act 2025 [Act 874]. Check each amendment's commencement date. The [Finance Act 2025, ss 3(5)–(6), 14 and 15](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3276537_BI/Act%20874%20-%20FINANCE%20ACT%202025.pdf) phases in the change to company instalments after YA 2026.

## Ask the client first

1. Where was the company incorporated? Where and when did the directors exercise management and control? Obtain minutes, the start date of operations, accounting dates and any change of year-end.
2. What was the opening paid-up ordinary share capital? Trace direct and indirect holdings in both directions, common owners, each company's place of incorporation and each individual's citizenship. What was gross income from all business sources?
3. Can the company provide the financial statements, income by source, expense analysis, fixed asset register, unused allowances and losses by YA, approved gifts and any incentive approvals?
4. Which foreign receipts reached Malaysia, when and from where? Obtain dividend vouchers, foreign assessments, remittance records and evidence of local activities, staff and expenditure. Identify payments or credits to non-residents and the work locations.
5. Did the company dispose of shares or other assets? Obtain the investment or trading purpose, listing status, agreements, approval dates, consideration, costs, valuations and any earlier disposal losses.
6. What were the prior and current CP204 estimates, revisions, directions and instalments paid? Obtain the company tax identification number (TIN) and, for a multinational group, consolidated revenue for each of the preceding 4 financial years.

## The method, step by step

### 1. Fix the period, residence and source [ITA ss 3, 4, 8, 12 and 21A](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)

For established operations, use the 12 months of accounts ending in 2026. For example, 1 July 2025 to 30 June 2026 falls in YA 2026. For first accounts spanning year-ends, apply s 21A(4)–(6) before allocating a YA. A change of closing date can require notice under s 21A(3A) at least 30 days before the earlier of the new and original closing dates.

A company carrying on business is resident if it exercises management and control of any of its businesses in Malaysia at any time in the basis year. For a company without a business, test where its directors or other controlling authority manage and control its affairs. Incorporation alone does not establish residence.

Include Malaysian-source income wherever paid. Attribute business receipts to the operations that earned them, including profits attributable to a Malaysian place of business. Include income from goods manufactured, grown, mined, produced or harvested in Malaysia and sold abroad under s 12(1)(b). For a non-resident, check treaty protection and separate income subject to final withholding before applying the ordinary rate.

### 2. Separate dividends and foreign receipts [ITA ss 3, 14 and 108, Schedule 6 paras 12B and 28](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)

**Malaysian dividends.** Exclude a single-tier dividend received by a corporate shareholder and disregard the related deductions. A company paying a dividend deducts no withholding tax, including on payments to non-residents. For Malaysian-source dividends to individual shareholders, including through nominees, issue the s 108(2) certificate showing the gross amount and the amount paid or credited, or market value for property.

From YA 2025, an individual's Malaysian dividend income above RM100,000 attracts 2% on the chargeable income attributable to the excess. Apply the prescribed allocation if the individual has other income (Schedule 1 Part XXII). From YA 2026, a separate 2% rule applies to the chargeable portion of Malaysian limited liability partnership profits distributed to an individual partner above RM100,000 ([Act 874, ss 3(1), 9, 17 and 18](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3276537_BI/Act%20874%20-%20FINANCE%20ACT%202025.pdf)). Both are recipient liabilities.

**Foreign income.** Since 1 January 2022, a resident company generally includes foreign income brought or transferred into Malaysia, including by electronic transfer. Schedule 6 para 28 exempts non-residents. Record the source, receipt date, amount and foreign tax separately. A foreign customer or bank account alone does not make income foreign-source.

For foreign dividends received in Malaysia by a resident company from 1 January 2022 to 31 December 2026, apply [P.U. (A) 235/2022 as amended by P.U. (A) 157/2024, guidelines paras 1.4–1.5 and 5.2.1](https://www.hasil.gov.my/wp-content/uploads/20240620-guidelines-tax-treatment-in-relation-to-income-received-from-abroad-amendment-june-2024.pdf). Exclude companies carrying on banking, insurance or sea or air transport. Document either route to exemption.

- **Participation exemption.** The dividend meets the subject-to-tax test in the country of origin and that country's headline corporate tax rate is at least 15%. Check withholding, underlying tax and the specified deemed-taxed cases. The headline rate is the highest corporate rate, which can differ from the amount withheld.
- **Economic substance.** Show adequate qualified employees and operating expenditure in Malaysia for the specified activities. For an investment holding company, document who manages the investments and makes strategic decisions. Check supervision and resources if activities are outsourced.

Declare exempt receipts and retain the evidence under para 5.2.4. If neither route applies, include the taxable receipt and test foreign tax credit relief at step 4.

**Foreign capital gains.** A resident company must declare foreign capital gains received in Malaysia in its **annual Form e-C** for the YA of receipt, whether taxable or exempt. For disposals on or after **1 January 2024**, include non-exempt gains in the company’s annual income tax computation at **prevailing corporate tax rates** (no domestic 60-day e-CKM filing). The exemption under P.U. (A) 75/2024 requires [economic substance in Malaysia, foreign capital gains guidelines paras 1.1–1.5, 6.1–6.2 and 8–9](https://www.hasil.gov.my/wp-content/uploads/Guidelines-Tax-Treatment-On-Gains-From-The-Disposal-Of-Foreign-Capital-Assets-Received-In-Malaysia-From-Outside-Malaysia-Amendment.pdf). This exemption does **not** apply to a resident carrying on the business of **banking, insurance or sea or air transport**, and it excludes gains from disposing of **intellectual property rights** the company owns or licenses, which are disregarded in ascertaining exempt gains under the Order ([P.U. (A) 75/2024, paras 3–4](https://lom.agc.gov.my/ilims/upload/portal/akta/outputp/2045820/PUA75_2024.pdf)). [P.U. (A) 275/2026, paras 1–3](https://lom.agc.gov.my/ilims/upload/portal/akta/outputp/3632407/PUA275_2026.pdf) extends its end date from 31 December 2026 to 31 December 2030 with effect from 1 January 2027. The extension does not change the dividend test.

### 3. Reconcile profit to chargeable income [ITA ss 24, 33, 39 and 42–45, Schedule 3](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)

1. Start with profit before tax. Split out each business and other sources such as interest, rent and royalties. Remove exempt income and accounting gains or losses on disposals dealt with separately. Bring in taxable receipts omitted from the accounts and match business debts to the period required by s 24.
2. Find **adjusted income or loss** for each business. Allow expenses wholly and exclusively incurred to produce that source's gross income, subject to statutory restrictions. Add back private costs, capital expenditure charged to profit, book depreciation and disallowed payments, including expenses caught by s 39(1)(f) or (j) for unpaid withholding tax.
3. Find **statutory business income** for each source under s 42(1). Start with `max(0, adjusted result)` and add any Schedule 3 balancing charges, agriculture charges and forest charges. A balancing charge produces statutory income before allowances even in an adjusted-loss year. Then deduct eligible capital allowances, including balancing allowances, up to the available amount. Carry unused allowances against the same business under paras 75 and 75A. Keep them separate from business losses.
4. Deduct available brought-forward business losses from aggregate statutory business income, limited to that income. Add other taxable statutory income and any Schedule 4 additions to reach **aggregate income** (s 43).
5. Deduct current-year adjusted business losses separately and only once, up to aggregate income (s 44(2)). Then apply Schedule 4 or 4B deductions, qualifying gifts within their limits and any further relief in s 44(1) order. Carry unused YA 2026 business losses forward for the next 10 consecutive YAs, through YA 2036 (s 44(5F)). Check ownership continuity under s 44(5A)–(5C) and Schedule 3 para 75A before using carried amounts.
6. Deduct any further amounts permitted by s 45 from total income to obtain **chargeable income**. For an ordinary company without further relief, total income is chargeable income. Keep the calculation and loss and allowance schedules with the return.

### 4. Apply the ordinary or small company rates [ITA s 2(9), s 6 and Schedule 1 Part I paras 2–2C](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)

Before applying the small and medium enterprise (SME) bands, **establish a genuine business source** (para 2A). A passive company earning only non-business rent or deposit interest has no business source and cannot qualify. A business that temporarily suspends operations but continues to incur allowable business expenses can still qualify with nil gross business income ([Public Ruling No. 8/2025, para 5.3.2, examples 4 and 6](https://www.hasil.gov.my/wp-content/uploads/pr-8-2025-tax-treatment-for-micro-small-and-medium-companies.pdf)). Applying 15% instead of 24% to RM150,000 of chargeable income understates tax by **RM13,500**.

The company must be **both resident and incorporated in Malaysia**. Paid-up ordinary share capital must be at most RM2,500,000 at the beginning of the basis period. Gross income from all business sources combined must not exceed RM50,000,000 for that period. Section 2(9) excludes business trusts and companies established to issue asset-backed securities in a securitisation approved by the Securities Commission.

**Check both ownership tests before applying a band.**

- Under paras 2B(a)–(c) and 2C, a related company has opening paid-up ordinary share capital **over RM2,500,000**. Reject the bands if it owns more than 50% of the applicant, the applicant owns more than 50% of it or another company owns more than 50% of each. Trace direct and indirect ownership of paid-up ordinary share capital.
- From YA 2024, para 2B(d) also excludes a company if **more than 20%** of its opening paid-up ordinary share capital is owned directly or indirectly by one or more companies incorporated outside Malaysia or by one or more non-citizens. Exactly 20% does not trigger this exclusion. Check citizenship separately from residence.

The Act sets the YA 2026 rates. The tax authority's [company rate table](https://www.hasil.gov.my/en/syarikat/kadar-cukai-syarikat/) shows the same amounts under YA 2023–24. Apply each qualifying rate only to the income in its band.

| Company | YA 2026 chargeable income | Rate | Official figures |
|---|---|---|---|
| Ordinary company outside the SME bands | All | 24% | [Company rates](https://www.hasil.gov.my/en/syarikat/kadar-cukai-syarikat/) |
| Qualifying SME | First RM150,000 | 15% | [Company rates](https://www.hasil.gov.my/en/syarikat/kadar-cukai-syarikat/) |
| Qualifying SME | RM150,001 to RM600,000 | 17% | [Company rates](https://www.hasil.gov.my/en/syarikat/kadar-cukai-syarikat/) |
| Qualifying SME | RM600,001 and above | 24% | [Company rates](https://www.hasil.gov.my/en/syarikat/kadar-cukai-syarikat/) |

Add the band amounts to find tax charged. For taxable foreign income, calculate the Malaysian limit as tax before credit × foreign statutory income ÷ total income. Under ss 132–133 and Schedule 7 paras 1–6, 9 and 13–14, cap bilateral relief at the lower of eligible foreign tax and that limit. For unilateral relief, use the lower of half the foreign tax payable and the Malaysian limit. Total credits cannot exceed Malaysian tax payable before credits. Claim in writing within 2 years after the end of the YA, retain proof and give no credit for exempt income. See the [foreign income guidelines, paras 5.1.3–5.1.6](https://www.hasil.gov.my/wp-content/uploads/20240620-guidelines-tax-treatment-in-relation-to-income-received-from-abroad-amendment-june-2024.pdf).

Report chargeable income and tax payable after allowable relief and credits in Form e-C. Deduct actual instalments paid to find the balance due or overpayment. Use assessed tax before instalments for the CP204 shortfall test.

### 5. Compute capital gains tax on shares separately [ITA ss 2, 4(aa), 4B, 15C and 65C–65F, Schedule 1 Part XXI](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)

For shares already held as trading stock, apply ss 4(a) and 24. For capital investments, check unlisted shares in a Malaysian-incorporated company and shares caught by s 15C. The domestic capital gains tax (CGT) rules took effect on 1 January 2024. P.U. (A) 410/2023 and 57/2024 exempted disposals from 1 January to 29 February 2024, so the charge applies from 1 March 2024.

From **1 January 2026**, also screen for a reduction of share capital, conversion of shares, redemption of shares, a company purchasing its own shares (buyback), extinguishment of rights on dissolution or winding-up and any other event that ends ownership (ITA ss 65C and 65F, [Act 874, ss 3(4), 10 and 12](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3276537_BI/Act%20874%20-%20FINANCE%20ACT%202025.pdf)).

Taking investment shares into trading stock counts as a disposal at market value on the transfer date (s 65F(6)). Check the 60-day deadline then, even if the company has yet to sell the shares. From 1 January 2026, attribute a nominee's acts to the company holding the beneficial interest. Disregard transfers between that company and its nominee (s 76A, Act 874 ss 3(4) and 13).

1. For a foreign-incorporated controlled company, test whether the defined value of Malaysian real property, qualifying shares of another controlled company or both is at least 75% of total tangible asset value at acquisition. A later acquisition crossing that threshold can reset the acquisition date and cost. Check s 15C(2)–(5) for subsequent disposals of those assets and pre-2024 real property company shares. A fall in value alone does not end the deemed Malaysian source.
2. Use the written agreement date. Where government approval is required, use the approval date or the date the last condition is met (s 65F(4)). From 1 January 2026, if there is no written agreement, the **earlier** of the following dates starts the 60-day e-CKM period (s 65F(3)–(3A)).
   - The date ownership transfers or ends or rights are extinguished on dissolution or winding-up. The event is deemed to occur when all requirements under any written law for that event have been met.
   - The date the disposer receives full consideration in cash or in kind.
3. Compute each disposal separately. Reduce consideration by qualifying enhancement, title defence and incidental disposal costs. Deduct acquisition consideration plus allowable incidental acquisition costs, adjusted for compensation, insurance recoveries and forfeited deposits. Check market value for connected parties and other s 65E(8) cases.
4. Apply an adjusted loss only against later qualifying disposal income in that basis period. Carry unused losses forward against that source for the next 10 consecutive YAs. Keep them out of ordinary business income (s 65E(5)–(7)).
5. For shares acquired **before 1 January 2024**, compare **10% of chargeable gain** with **2% of gross disposal price**. The gross election allows no cost deduction. For acquisitions on or after that date, use only 10% of chargeable gain. Record the choice and file separately under the [unlisted shares guidelines, paras 1.2, 6–10, 12 and 15–16](https://www.hasil.gov.my/wp-content/uploads/Guidelines-on-Capital-Gains-Tax-for-Unlisted-Shares.pdf).

## Boundary and exception table

### Payments to non-residents [ITA ss 4A, 15, 15A, 109 and 109B, Schedule 1 Parts II and V](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)

Determine the source before withholding. Check who bears the payment and which income or Malaysian business bears the expense. For a resident borrower, check the use of the funds and any Malaysian security. For interest or royalties attributable to the payee's Malaysian business, review the s 109 exclusion. Check exempt interest, including approved loans. Use a treaty rate only after verifying the article, the payee's entitlement and written confirmation of residence from its tax authority.

| Malaysian-source payment to a non-resident | Domestic rate on gross payment | Form and official source |
|---|---|---|
| Taxable interest | 15% | [CP 37, interest](https://www.hasil.gov.my/en/perundangan/cukai-pegangan/) |
| Royalty, including consideration for the right to use covered intellectual property | 10% | [CP 37, royalties](https://www.hasil.gov.my/en/perundangan/cukai-pegangan/) |
| Services connected with use of the payee's property or rights, installation or operation of equipment bought from the payee, or qualifying technical or management assistance, to the extent performed in Malaysia | 10% | [CP 37D, special classes](https://www.hasil.gov.my/en/perundangan/cukai-pegangan/) |
| Rent or other payment for use of moveable property | 10% | [CP 37D, special classes](https://www.hasil.gov.my/en/perundangan/cukai-pegangan/) |

Deduct withholding tax (WHT) on payment or credit. Use e-WHT in MyTax and remit within one month of that event, even if the company failed to deduct. Late remittance increases unpaid WHT by 10% and can delay the expense deduction. Check s 39 before reclaiming it. For recurring small payments, the [WHT guidance on small-value payments](https://www.hasil.gov.my/en/perundangan/cukai-pegangan/) permits deferral where WHT is at most RM500 per transaction and payments occur more than once in the relevant period. Use CP 37 (CP 37S for deferred payments) for interest and royalties under s 109 and CP 37D (CP 37DS for deferred payments) for special classes under s 109B. Remit December to May amounts by 30 June and June to November amounts by 31 December.

### Multinational groups [ITA Part XI, ss 157–160 and 201–202](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)

For financial years beginning on or after 1 January 2025, screen for Pillar Two if consolidated group revenue reached EUR 750 million in at least 2 of the 4 preceding financial years. Adjust for non-standard years and check excluded entities. The minimum effective rate is 15% by jurisdiction. Domestic Top-up Tax (DTT) applies to low-taxed Malaysian constituent entities. Check Multinational Top-up Tax (MTT) for Malaysian parent entities under the income inclusion rules.

Refer the group calculation separately. Check who files the information return or notification and the Malaysian top-up tax return. The normal filing period is 15 months after the reporting year, extended to 18 months for the first filing transition year ([global minimum tax guidelines, paras 1.4, 5 and 6](https://www.hasil.gov.my/wp-content/uploads/guideline-on-the-implementation-of-gmt-in-malaysia_12092025.pdf)).

## Worked cases

### Case 1. Does foreign ownership change the tax on RM800,000?

A resident Sdn Bhd incorporated in Malaysia has RM1,000,000 of opening paid-up ordinary share capital, RM12,000,000 of gross business income and RM800,000 of chargeable income. Malaysian citizens own 100% of the shares. Neither group control nor any special regime applies. Assume no credits.

The first RM150,000 at 15% costs RM22,500. The next RM450,000 at 17% costs RM76,500. The remaining RM200,000 at 24% costs RM48,000. Total tax is **RM147,000**.

Change only the opening ownership. A foreign-incorporated company now owns 25% and Malaysian citizens own the balance. The holding exceeds the 20% limit in para 2B(d). The full RM800,000 at 24% costs **RM192,000**. Losing the bands adds **RM45,000** to tax. There is no separate ownership penalty.

```oa-check
name: YA 2026 company tax with and without the SME bands
inputs:
  income: 800000
  first_limit: 150000
  second_limit: 600000
steps:
  - first_tax: min(income, first_limit) * 0.15
  - second_tax: max(0, min(income, second_limit) - first_limit) * 0.17
  - balance_tax: max(0, income - second_limit) * 0.24
  - sme_tax: first_tax + second_tax + balance_tax
  - ordinary_tax: income * 0.24
  - extra_tax: ordinary_tax - sme_tax
expected:
  first_tax: 22500
  second_tax: 76500
  balance_tax: 48000
  sme_tax: 147000
  ordinary_tax: 192000
  extra_tax: 45000
```

### Case 2. Which CGT basis costs less, and is the CP204 estimate sufficient?

In 2026 a company sells unlisted shares in a Malaysian company for RM2,000,000 at arm's length. It acquired them as an investment before 1 January 2024. Acquisition and allowable incidental costs total RM1,400,000. There are no other adjustments, losses or exemptions.

The chargeable gain is RM600,000. At 10% the tax is RM60,000. Electing 2% of gross proceeds gives **RM40,000**, saving **RM20,000**. Report the disposal on e-CKM.

Separately, actual tax payable for CP204 purposes is RM240,000 and the final revised estimate is RM140,000. Section 107C(11C) excludes the share gain. The RM100,000 shortfall exceeds 30% of actual tax (RM72,000) by RM28,000. The 10% increase on that excess is **RM2,800**.

```oa-check
name: Pre-2024 share election and separate CP204 underestimation
inputs:
  proceeds: 2000000
  allowable_cost: 1400000
  actual_tax: 240000
  revised_estimate: 140000
steps:
  - net_gain: proceeds - allowable_cost
  - net_tax: net_gain * 0.10
  - gross_tax: proceeds * 0.02
  - cgt_payable: min(net_tax, gross_tax)
  - saving: net_tax - cgt_payable
  - shortfall: actual_tax - revised_estimate
  - margin: actual_tax * 0.30
  - excess: max(0, shortfall - margin)
  - increase: excess * 0.10
expected:
  net_gain: 600000
  net_tax: 60000
  gross_tax: 40000
  cgt_payable: 40000
  saving: 20000
  shortfall: 100000
  margin: 72000
  excess: 28000
  increase: 2800
```

## When to refuse or refer

- Withhold a final SME calculation if the ownership chain, opening capital, gross income or residence is unresolved. Show both outcomes and state which evidence decides the rate.
- Do not claim treaty relief, a foreign income exemption or a credit without the supporting facts. Refer dual residence, permanent establishment disputes and uncertain source or substance to a Malaysian tax adviser.
- Refer special regimes, investment holding companies, related-party pricing, interest restrictions and group relief before using the ordinary computation (ITA ss 44A, 60F, 140A and 140C). Check s 107A separately for non-resident contractors.
- Refer unclear trading status, connected-party valuations, reorganisations, s 15C changes and direct disposals of Malaysian real property. Do not apply the unlisted share election to a land sale.

## Filing and payment

### Plan the estimate and instalments [ITA s 107C](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)

Confirm the company's TIN under s 66A and its filing access in MyTax. For an existing company, submit **Form CP204** electronically at least 30 days before the basis period starts. The estimate must be at least 85% of the preceding YA's revised estimate, or its original estimate if never revised. Exclude gains from capital asset disposals under s 107C(11C).

- **YA 2026.** Divide the estimate equally over the number of months in the basis period. Pay by the 15th of each month starting in month 2. For a calendar-year company, 12 instalments run from 15 February 2026 to 15 January 2027 ([company payment guidance](https://www.hasil.gov.my/en/syarikat/pembayaran-cukai-syarikat/pembayaran-cukai/)).
- **Later years.** For a regular 12-month basis period, YA 2027 has 11 instalments starting in month 2. From YA 2028 instalments start in month 1. These dates apply to estimates under s 107C(2) ([Act 874, ss 3(5)–(6), 14 and 15](https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3276537_BI/Act%20874%20-%20FINANCE%20ACT%202025.pdf)).
- **New operations.** Apply the business trust and securitisation exclusions in s 2(9)(a). Retest eligibility for start-up CP204 relief under s 107C(4A)–(4C) for each qualifying YA. A newly operating company resident and incorporated in Malaysia with opening paid-up ordinary share capital of at most RM2,500,000 can qualify for estimate relief in its first YA and the next, subject to the statutory group and foreign ownership exclusions. Apply the special timing rules if an initial YA has no basis period. Otherwise, for a first basis period of at least 6 months, submit within 3 months of commencing operations and start instalments in month 6 (s 107C(4) and (6)).
- **Dormant companies.** Under [filing programme guide note 3](https://www.hasil.gov.my/wp-content/uploads/rf-filing-programme-for-2026.pdf), only a company that **has not commenced operation** need not furnish Form CP204. A company that has ceased operations must still check its Form CP204 obligations under ITA s 107C(1). Dormant companies must still file the annual return (Form e-C) and Form e-E. Holding shares, real properties, fixed deposits or similar investments precludes dormant treatment.

Revise electronically in month 6, 9 or 11, including all 3 if needed. Spread the revised estimate less instalments already payable equally over the remaining instalments. Stop if nothing remains. Reconcile any direction from the Director General under s 107C(8).

A late instalment attracts **10% of the unpaid amount** under s 107C(9). For underestimation, take the latest revised or deemed revised estimate, or the original if neither exists. Under s 107C(10), the increase is **10% × max(0, assessed tax − estimate − 30% × assessed tax)**. Exactly 30% shortfall attracts no increase. If a required estimate is missing, no instalment direction or prosecution follows and tax is payable, s 107C(10A) imposes 10% of that tax.

### File each domestic disposal [ITA ss 77A(1B) and 103(12)(aa)](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)

Submit **e-CKM** for each reportable domestic disposal, including shares caught by s 15C, and pay CGT within **60 days of disposal**. Record acquisition and disposal prices, gain or loss, chargeable income, tax payable and any required valuer's market value. Keep the acknowledgement and payment evidence. Do not wait for Form C or apply its grace period ([CGT guidelines, paras 1.3–2.2 and 16](https://www.hasil.gov.my/wp-content/uploads/Guidelines-on-Capital-Gains-Tax-for-Unlisted-Shares.pdf)). Exclude ordinary foreign capital gains from e-CKM and declare them on annual Form e-C as set out in step 2.

### File the annual return and settle the balance [ITA ss 77A, 82B, 90 and 103](https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf)

1. In MyTax e-Filing, select **Form C (e-C)** for YA 2026. Enter the accounting and basis periods. Reconcile the financial statements to statutory income by source, losses, chargeable income, tax charged, credits and tax payable. Compare instalments paid with tax payable and check the balance or overpayment.
2. File within **7 months** from the day after the accounting period closes and pay the balance by the last day of that seventh month. The [2026 filing programme, part C and guide note 1](https://www.hasil.gov.my/wp-content/uploads/rf-filing-programme-for-2026.pdf) allows **one month's grace** for e-C and the balance paid under s 103(1). For a 31 December 2026 close, check the **2027 filing programme** before relying on any grace beyond the statutory deadline of **31 July 2027**. If the grace period is missed, the original due date governs.
3. Save the electronic acknowledgement. The return operates as a deemed assessment on filing. Furnish the information and documents specified under s 82B electronically through the Malaysian Income Tax Reporting System (MITRS) within **30 days after the return due date**. Check the separate MITRS programme before relying on any concession.
4. A late balance generally increases by 10% of the unpaid tax (s 103(3)). An appeal does not suspend payment. Without prosecution, the Director General may impose 3 times the tax before set-off, repayment or relief for failure to file (s 112(3)), or a penalty equal to tax undercharged or potentially undercharged for incorrect reporting (s 113(2)).
5. If an error adds tax, check s 77B. An eligible company can amend electronically once after the filing deadline and within 6 months of it, unless a s 91 assessment has intervened. Pay the additional tax and 10% increase on filing the amendment (ss 77B and 103(1A)).

## Completion checklist

- [ ] Verify the TIN, basis period, residence, ownership evidence and applicable rates.
- [ ] Reconcile profit to chargeable income and track unused losses and allowances by source and YA.
- [ ] Support dividend exemptions, foreign tax credits, treaty claims and WHT remittances. Record the Pillar Two assessment.
- [ ] Reconcile each e-CKM separately from the CP204 schedule, revisions, increases and e-C balance.
- [ ] Save filing receipts, MITRS submissions and payment confirmations. Keep business records and supporting documents for 7 years from the end of the relevant year or YA. For a late return, count from the end of the year of filing (ITA ss 82 and 82A).

## Sources

| Source | URL | Read on |
|---|---|---|
| Income Tax Act 1967, Act 53, as at 1 January 2026. Sections 2–4B, 6, 8, 12–15C, 21A, 24, 33, 39, 42–45, 65C–66A, 76A–77B, 82–82B, 90, 103, 107A–109B, 112–113 and 132–133, Part XI and Schedules 1, 3, 6 and 7 | https://www.hasil.gov.my/wp-content/uploads/Income-Tax-Act-1967-online-version-as-at-1-January-2026.pdf | 2026-12-12 |
| Finance Act 2025, Act 874, ss 3, 9, 10, 12, 14–15 and 17–18. Disposal scope and dates, instalments and partnership distributions | https://lom.agc.gov.my/ilims/upload/portal/akta/outputaktap/3276537_BI/Act%20874%20-%20FINANCE%20ACT%202025.pdf | 2026-12-12 |
| Public Ruling No. 8/2025, Tax Treatment for Micro, Small and Medium Companies, para 5.3.2. Business sources and temporary cessation | https://www.hasil.gov.my/wp-content/uploads/pr-8-2025-tax-treatment-for-micro-small-and-medium-companies.pdf | 2026-12-12 |
| Inland Revenue Board of Malaysia, Tax Rate of Company. YA 2023–24 figures cross-checked against Schedule 1 Part I for YA 2026 | https://www.hasil.gov.my/en/syarikat/kadar-cukai-syarikat/ | 2026-12-12 |
| Company tax payment. CP204 instalments, balance and increases under ss 103 and 107C | https://www.hasil.gov.my/en/syarikat/pembayaran-cukai-syarikat/pembayaran-cukai/ | 2026-12-12 |
| Return Form Filing Programme for 2026, part C and guide notes 1 and 3. Form e-C, payment grace period and dormant companies | https://www.hasil.gov.my/wp-content/uploads/rf-filing-programme-for-2026.pdf | 2026-12-12 |
| Withholding tax under ss 109 and 109B. Rates, forms, treaty evidence, payment deadlines and enforcement | https://www.hasil.gov.my/en/perundangan/cukai-pegangan/ | 2026-12-12 |
| Guidelines on Capital Gains Tax for Unlisted Shares, paras 1.2–2.2, 4–10, 12 and 15–16. Scope, dates, costs, losses, rates and e-CKM | https://www.hasil.gov.my/wp-content/uploads/Guidelines-on-Capital-Gains-Tax-for-Unlisted-Shares.pdf | 2026-12-12 |
| Tax Treatment on Gains from the Disposal of Foreign Capital Assets Received in Malaysia from Outside Malaysia (Amendment), paras 8–9. Economic substance and annual reporting | https://www.hasil.gov.my/wp-content/uploads/Guidelines-Tax-Treatment-On-Gains-From-The-Disposal-Of-Foreign-Capital-Assets-Received-In-Malaysia-From-Outside-Malaysia-Amendment.pdf | 2026-12-12 |
| Tax Treatment in Relation to Income Received from Abroad, June 2024 amendment, paras 1.1–1.5, 4.2, 5.1, 5.2.1 and 5.2.4. Foreign dividends, evidence and credits | https://www.hasil.gov.my/wp-content/uploads/20240620-guidelines-tax-treatment-in-relation-to-income-received-from-abroad-amendment-june-2024.pdf | 2026-12-12 |
| Income Tax (Exemption) (No. 3) Order 2024, P.U. (A) 75/2024, paras 2–4. Exemption, conditions, intellectual property rights exclusion and non-application | https://lom.agc.gov.my/ilims/upload/portal/akta/outputp/2045820/PUA75_2024.pdf | 2026-12-14 |
| Income Tax (Exemption) (No. 3) Order 2024 (Amendment) Order 2026, P.U. (A) 275/2026, paras 1–3. Commencement and extension of P.U. (A) 75/2024 | https://lom.agc.gov.my/ilims/upload/portal/akta/outputp/3632407/PUA275_2026.pdf | 2026-12-12 |
| Guideline on the Implementation of Global Minimum Tax in Malaysia, paras 1.4, 5 and 6. Part XI scope, revenue test and filing obligations | https://www.hasil.gov.my/wp-content/uploads/guideline-on-the-implementation-of-gmt-in-malaysia_12092025.pdf | 2026-12-12 |

Not yet confirmed: YA 2026 e-C box numbers and the separate MITRS document list. Check the live form and the applicable document filing programme before submission.
