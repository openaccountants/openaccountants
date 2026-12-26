---
name: uk-scottish-income-tax
description: "Scottish income tax for UK resident individuals, tax year 2026/27 (6 April 2026 to 5 April 2027), with the 2025/26 bands for returns filed now. Covers who is a Scottish taxpayer (Scotland Act 1998 ss 80D to 80F: close connection, main home, midnight days count), the six Scottish rates and band limits set by the Scottish Rate Resolution 2026-27, why savings and dividends stay on UK rates and the UK basic rate limit, the Personal Allowance taper, how the SA100 computes it, Gift Aid and relief-at-source pension extensions of the Scottish limits, and PAYE S codes (S1257L, SBR, SD0 to SD3). Trigger phrases: Scottish taxpayer, Scottish income tax, intermediate rate 21%, S tax code, live in Scotland tax return, moving to Scotland tax. Out of scope: UK-wide rules and allowances (uk-income-tax-sa100), self-employment profits (uk-self-employment-sa103), National Insurance (uk-national-insurance), payroll running (uk-payroll), residence (uk-statutory-residence-test)."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/uk-scottish-income-tax"
  jurisdiction: "GB"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# Scottish income tax on the SA100 (2026/27, with 2025/26)

> **Source-cited draft.** Drafted from the Scotland Act 1998, the Income Tax Act 2007, the Finance Act 2004, the Scottish Rate Resolution 2026-27 as agreed by the Scottish Parliament, and HMRC and Scottish Government pages, all read on 2026-10-23. No accountant has reviewed it. Do not file from it without review by a qualified UK professional.

This skill adds Scottish taxpayers to the UK individual income tax method. Use it with `uk-income-tax-sa100`, which holds the UK-wide steps (who files, allowances, savings and dividend rates, Marriage Allowance, Child Benefit charge, payments on account). Where this skill is silent, the UK rule in that skill applies unchanged. Self-employed profits come from `uk-self-employment-sa103`, National Insurance from `uk-national-insurance`, PAYE mechanics from `uk-payroll`.

Tax year: 6 April to 5 April. Authority: HM Revenue and Customs (HMRC) collects Scottish income tax; the Scottish Parliament sets the rates and bands. Currency: pound sterling (GBP).

## Who this applies to

A Scottish taxpayer for a tax year is an individual who is **resident in the UK** for that year and meets condition A, B or C (Scotland Act 1998 s 80D(1)):

- **Condition A: close connection with Scotland** (s 80D(2), s 80E).
  - One place of residence in the UK: it is in Scotland and they live there for at least part of the year (s 80E(2)).
  - Two or more places of residence in the UK: their main place of residence is in Scotland for at least part of the year, for more of the year than in each other part of the UK, and they live at a place in Scotland for at least part of the year (s 80E(3)).
- **Condition B: days count** (s 80D(3), s 80F). They have no close connection with England, Wales or Northern Ireland, and they are in Scotland at the end of the day (midnight) on more days than in each of England, Wales and Northern Ireland. A day in transit (arrive as a passenger, leave the next day, no activities to a substantial extent unrelated to the journey) does not count as a day in the UK (s 80F(2)).
- **Condition C: office.** A Member of the Scottish Parliament, or an MP for a Scottish constituency, for any part of the year (s 80D(4)).

Status is for the **whole tax year**. There is no split between Scottish and other UK rates inside a year. Apply the statutory close-connection test first, rather than substituting a simple nights count for a main-home decision. A person who moves to Scotland and meets that test pays Scottish income tax for the year, and HMRC backdates the change to 6 April ([Scottish Income Tax: if you move](https://www.gov.uk/scottish-income-tax/if-you-move-to-or-from-scotland)).

**Main home.** HMRC treats the main home as usually where the person lives and spends most time, whether owned, rented or free. It may be the home where they spend less time if that is where most possessions are, where a spouse or civil partner lives, where they are registered with bank, GP or car insurance, or where they belong to clubs ([more than one home](https://www.gov.uk/scottish-income-tax/if-you-live-in-more-than-one-home)).

**Who is out:**
- Non-UK residents. They cannot be Scottish taxpayers (s 80D(1)(a)) and their ordinary non-savings income uses the default UK rates, subject to the special-rate provisions in ITA 2007 s 11C(4). See `uk-non-resident-sa109`.
- Welsh parliamentarians (s 80D(4A)), who are Welsh taxpayers.

## Rates, bands and thresholds

Scottish rates apply to **non-savings income only**: employment, pensions, trading profits, property income and most other income (ITA 2007 s 11A(1A)). Savings and dividend income use UK rates and the UK bands ([Scottish Income Tax](https://www.gov.uk/scottish-income-tax)).

The Scottish Rate Resolution sets limits on income **above the Personal Allowance**. The GOV.UK table restates them as total income for someone with the standard £12,570 allowance.

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Personal Allowance (UK-wide) | £12,570 | 2026/27 | https://www.gov.uk/scottish-income-tax |
| Starter rate | 19% on taxable income up to £3,967 (total income £12,571 to £16,537) | 2026/27 | https://www.parliament.scot/chamber-and-committees/votes-and-motions/S6M-20844; https://www.gov.uk/scottish-income-tax |
| Scottish basic rate | 20% above £3,967 up to £16,956 (total £16,538 to £29,526) | 2026/27 | https://www.parliament.scot/chamber-and-committees/votes-and-motions/S6M-20844; https://www.gov.uk/scottish-income-tax |
| Intermediate rate | 21% above £16,956 up to £31,092 (total £29,527 to £43,662) | 2026/27 | https://www.parliament.scot/chamber-and-committees/votes-and-motions/S6M-20844; https://www.gov.uk/scottish-income-tax |
| Higher rate | 42% above £31,092 up to £62,430 (total £43,663 to £75,000) | 2026/27 | https://www.parliament.scot/chamber-and-committees/votes-and-motions/S6M-20844; https://www.gov.uk/scottish-income-tax |
| Advanced rate | 45% above £62,430 up to £125,140 (total £75,001 to £125,140) | 2026/27 | https://www.parliament.scot/chamber-and-committees/votes-and-motions/S6M-20844; https://www.gov.uk/scottish-income-tax |
| Top rate | 48% above £125,140 | 2026/27 | https://www.parliament.scot/chamber-and-committees/votes-and-motions/S6M-20844; https://www.gov.uk/scottish-income-tax |
| Starter rate, total income | £12,571 to £15,397 at 19% | 2025/26 | https://www.gov.uk/scottish-income-tax/2025-to-2026-tax-year |
| Basic rate, total income | £15,398 to £27,491 at 20% | 2025/26 | https://www.gov.uk/scottish-income-tax/2025-to-2026-tax-year |
| Intermediate rate, total income | £27,492 to £43,662 at 21% | 2025/26 | https://www.gov.uk/scottish-income-tax/2025-to-2026-tax-year |
| Higher, advanced, top, total income | £43,663 to £75,000 at 42%; £75,001 to £125,140 at 45%; over £125,140 at 48% | 2025/26 | https://www.gov.uk/scottish-income-tax/2025-to-2026-tax-year |
| Personal Allowance taper | £1 lost for every £2 of adjusted net income over £100,000; nil at £125,140 | 2026/27 | https://www.gov.uk/income-tax-rates |
| UK basic rate limit (used for savings and dividends) | £37,700 | 2026/27 | https://www.legislation.gov.uk/ukpga/2007/3/section/10 |
| Dividend allowance; ordinary, upper, additional rates | £500; 10.75%, 35.75%, 39.35% | 2026/27 | https://www.legislation.gov.uk/ukpga/2007/3/section/8 |
| Relief-at-source pension relief given by the scheme | Scottish basic rate, 20% | 2026/27 | https://www.legislation.gov.uk/ukpga/2004/12/section/192; https://www.gov.uk/scottish-income-tax |

The Scottish Parliament agreed the 2026-27 resolution (motion S6M-20844) on 19 February 2026, 93 for and 29 against. It is set under Scotland Act 1998 s 80C, applies for one tax year only (s 80C(3)), and is made "for the purposes of section 11A of the Income Tax Act 2007". The figures above use the agreed resolution, rather than the earlier draft motion.

**Personal Allowance taper.** The taper is a UK rule and applies to Scottish taxpayers in the same way. In an ordinary all-non-savings case without band extensions or other relief interactions, between £100,000 and £125,140 of adjusted net income each extra £1 is taxed at the 45% advanced rate and removes 50p of allowance, which is also taxed at 45%. The illustrative marginal rate is therefore 45% + 22.5% = 67.5%. The statutory allowance is rounded up to a whole pound, so this is not a promise about every extra penny. The top taxable-income limit is £125,140; in this unextended case the allowance is also nil at that total income.

## The taxable base

Run the `uk-income-tax-sa100` method. Change these steps only.

1. **Total income and reliefs** are the same as for any UK taxpayer. Trading profit, property profit, employment income and pensions are worked out under UK law.
2. **Personal Allowance and taper** are UK rules. For 2025/26 and 2026/27, allocate reliefs and allowances to give the greatest reduction in income tax, subject to the statutory restrictions (ITA 2007 s 25). Using the allowance against non-savings income gives that result in the two simple examples below; it is not a universal allocation rule for mixed income. Non-usable hold for a disputed mixed-income allocation: refer to an OpenAccountants partner accountant before calculating or filing.
3. **Split taxable income** into non-savings, savings and dividends in the normal order (ITA 2007 s 16, applied by s 11A(6)).
4. **Charge non-savings income at the Scottish bands** (s 11A(1A)): 19%, 20%, 21%, 42%, 45%, 48% on the limits above.
5. **Charge savings and dividends at UK rates**, placing them in the UK bands by reference to the UK basic rate limit of £37,700 and the higher rate limit of £125,140. ITA 2007 s 13 charges dividends at the ordinary rate where they "would otherwise be charged at the basic rate", and s 13(5) reads that test for a Scottish taxpayer as income that would be charged at that rate "if the individual were not a Scottish taxpayer". The UK basic rate limit under s 10, not a Scottish limit, decides the dividend rate. So a Scottish taxpayer can pay 42% on salary and still pay the dividend ordinary rate on dividends.
6. **Extend the Scottish limits for Gift Aid.** For a qualifying donation entitled to Gift Aid relief, the grossed-up gift increases the UK basic and higher rate limits and, for a Scottish taxpayer, "the upper limit for the Scottish basic rate and the limits for any Scottish rates above the Scottish basic rate" (ITA 2007 s 414(2)(b)). The gift is still treated as made after deduction of tax at the UK basic rate of 20% (s 414(2)(a)), so the charity claims at 20%. The starter limit is not extended. Check donation eligibility and the donor’s tax-cover position in the UK method; if not established, this Guide gives no usable Gift Aid relief result: refer to an OpenAccountants partner accountant before calculating or filing.
7. **Extend the Scottish limits for relief-at-source pension contributions.** For an eligible relievable member contribution to a registered scheme operating relief at source, the relevant rate under FA 2004 s 192(1A) is the Scottish basic rate if HMRC notifies the administrator, otherwise the UK basic rate; both are 20% in 2026/27. The administrator needs the required information and declarations. If any income is charged at a Scottish rate above the Scottish basic rate, a claim increases the Scottish basic rate limit and every higher Scottish limit by the gross contribution (s 192(4A)). To the extent the contribution relieves income actually charged at the relevant higher rate, the extra relief over the scheme’s 20% is 1% at the intermediate rate, and 22%, 25% or 28% at the higher, advanced and top rates. It is not automatically the highest percentage on the whole contribution. The starter limit is not extended. A starter-rate taxpayer keeps the 20% relief; HMRC does not recover the 1% difference ([PTM044220](https://www.gov.uk/hmrc-internal-manuals/pensions-tax-manual/ptm044220)).
8. **Tax reducers, charges and tax paid** follow the UK steps. PAYE deducted under an S code counts as tax paid.

**PAYE codes.** A Scottish taxpayer's code starts with S. The standard code is S1257L. S0T means the Scottish allowance is used up or not known. SBR, SD0, SD1, SD2 and SD3 tax all pay from that job at the Scottish basic, intermediate, higher, advanced and top rate ([tax codes](https://www.gov.uk/tax-codes)). The S prefix tells the employer or pension provider to deduct tax at Scottish rates ([who pays](https://www.gov.uk/scottish-income-tax/who-pays)). The 2026/27 PAYE bands are in `uk-payroll`.

**Losses** are UK rules. A valid claim for trading-loss relief against general income is dealt with before applying the Scottish bands under the UK method. This Guide does not establish a particular loss claim’s eligibility, restrictions or cap. Non-usable hold for an unproved loss, reducer or charge: refer to an OpenAccountants partner accountant before calculating or filing.

## Deadlines and filing

The following are the ordinary annual Self Assessment deadlines in `uk-income-tax-sa100`, not a separate Scottish filing regime. A late statutory notice can change the return deadline; the balance can also have a different deadline where timely notification is followed by a late notice (TMA 1970 ss 8 and 59B). Check the actual notice before treating these dates as final. This table does not establish any MTD quarterly obligation or penalty regime.

| Item | Date |
|---|---|
| Notify HMRC if required for a first or reactivated 2025/26 return | 5 October 2026 |
| Paper return, 2025/26 | 31 October 2026 |
| Online return and balancing payment, 2025/26; first payment on account 2026/27 | 31 January 2027 |
| Second payment on account 2026/27 | 31 July 2027 |
| Online return and balancing payment, 2026/27 | 31 January 2028 |

Source: [Self Assessment deadlines](https://www.gov.uk/self-assessment-tax-returns/deadlines), [TMA s 8](https://www.legislation.gov.uk/ukpga/1970/9/section/8), [TMA s 59B](https://www.legislation.gov.uk/ukpga/1970/9/section/59B) and [payments on account](https://www.gov.uk/understand-self-assessment-bill/payments-on-account).

- **Tell HMRC on the return.** The online SA100 has a box to say the person pays Scottish Income Tax ([who pays](https://www.gov.uk/scottish-income-tax/who-pays)).
- **Tell HMRC about a move.** A person who moves to or from Scotland must tell HMRC of the new address, or tax may be taken at the wrong rate ([if you move](https://www.gov.uk/scottish-income-tax/if-you-move-to-or-from-scotland)).
- **Payments on account** are normally half the preceding year’s relevant liability after tax deducted at source and the applicable adjustments. They include Class 4 NIC, but exclude capital gains tax, Class 2 NIC and Self Assessment student/postgraduate loan repayments. They are not required if that preceding relevant amount is below £1,000 or more than 80% of the assessed tax was paid outside Self Assessment; exactly 80% does not meet that exception. The usual dates are 31 January and 31 July. Reconcile excluded charges and credits in the balance. See `uk-payments-on-account`.

## Penalties and interest

For an ordinary annual Self Assessment return, the UK regime applies ([penalties](https://www.gov.uk/self-assessment-tax-returns/penalties)).

- **Late return:** an initial £100. After 3 months, daily penalties require HMRC’s decision and notice specifying the start date: £10 per day for up to 90 days (£900). After 6 months, the greater of 5% of the liability that would be shown in the return and £300. After 12 months, the ordinary non-deliberate category adds the greater of 5% of that liability and £300; deliberate withholding can have different consequences. These are filing penalties, so paying tax does not by itself remove them ([FA 2009 Sch 55 paras 3–6 and 17](https://www.legislation.gov.uk/ukpga/2009/10/schedule/55)).
- **Late payment:** 5% of the tax unpaid at 30 days, 6 months and 12 months.
- **Late payment interest:** Bank of England base rate plus 4% from 6 April 2025. The rate was 7.75% from 9 January to 23 November 2026 and is 8.00% from 24 November 2026, as checked on 30 November 2026. Apply the rates for the actual overdue period, without assuming this rate will still apply at a future payment date ([HMRC interest rates](https://www.gov.uk/government/publications/rates-and-allowances-hmrc-interest-rates-for-late-and-early-payments/rates-and-allowances-hmrc-interest-rates)).
- **Failure to notify:** no usable penalty calculation or automatic liability test is provided here. Non-usable hold: refer to an OpenAccountants partner accountant before calculating or filing.
- **Wrong status.** Filing as a rest-of-UK taxpayer when the person is Scottish (or the reverse) understates or overstates the tax. Check the available correction route and time limit; this Guide does not certify that an amendment remains available. Non-usable hold for correction deadlines, inaccuracy or deliberate-withholding penalties, MTD penalties, appeals, reasonable excuse or payment arrangements: refer to an OpenAccountants partner accountant before calculating or filing.

## Cross-border points

- **Non-residents are never Scottish taxpayers.** Scottish status needs UK residence for the year (s 80D(1)(a)). Decide residence first with `uk-statutory-residence-test`.
- **Split year.** Scottish status still applies for the whole tax year. In a year the person becomes or stops being UK resident, split-year treatment under the statutory residence test decides how much of that year's income is charged at Scottish rates ([STTG4100](https://www.gov.uk/hmrc-internal-manuals/scottish-taxpayer-technical-guidance/sttg4100)). Non-usable hold for the actual split-year income allocation: refer to an OpenAccountants partner accountant before calculating or filing.
- **Moving within the UK.** Status is all or nothing for the year (s 80E(3)(c) and s 80F compare time or days across the whole year; HMRC's example of a mid-year move from Birmingham to Aberdeen is in [STTG4400](https://www.gov.uk/hmrc-internal-manuals/scottish-taxpayer-technical-guidance/sttg4400)). Example: a person whose only home is in Edinburgh until 30 November 2026 and in London from 1 December 2026 had a Scottish main home for more of 2026/27 than an English one, so is a Scottish taxpayer for the whole of 2026/27.
- **Treaties.** Scottish status requires UK domestic tax residence; it does not establish treaty residence, resolve dual residence or determine withholding or foreign tax credits. Keep the UK routes in `uk-non-resident-sa109` and `uk-dividends`. Non-usable hold for the treaty/foreign-credit outcome: refer to an OpenAccountants partner accountant before calculating or filing.
- **Offshore and mobile workers** use the days test only if the statutory no-close-connection conditions are met: where they were at midnight ([more than one home](https://www.gov.uk/scottish-income-tax/if-you-live-in-more-than-one-home)). A night on the UK continental shelf, such as on a North Sea rig, is not a day in any part of the UK; Scottish territorial waters (to 12 nautical miles) count as Scotland ([STTG4500](https://www.gov.uk/hmrc-internal-manuals/scottish-taxpayer-technical-guidance/sttg4500)).

## Worked examples

### Example 1: Scottish employee on a salary of GBP 50,000 (2026/27)

Morag lives in Glasgow, her only home. Assume UK residence and Scottish status for the year. She earns £50,000, has the standard allowance and code S1257L, and has no other income. Taxable income is £50,000 − £12,570 = £37,430, all non-savings.

- Starter: £3,967 × 19% = £753.73.
- Basic: (£16,956 − £3,967) = £12,989 × 20% = £2,597.80.
- Intermediate: (£31,092 − £16,956) = £14,136 × 21% = £2,968.56.
- Higher: (£37,430 − £31,092) = £6,338 × 42% = £2,661.96.
- Income tax: £8,982.05.

A rest-of-UK employee on the same pay would pay £37,430 × 20% = £7,486.00, so Morag pays £1,496.05 more. The original annual NI illustration is retained conditionally: for ordinary category A liability with a genuine full-year annual earnings period, 8% of (£50,000 − £12,570) = £2,994.40 (`uk-national-insurance`). Under those conditions, between £43,663 and £50,270 the marginal illustration is 42% tax plus 8% NIC, 50%. Ordinary monthly or weekly pay uses its own earnings period and thresholds; salary alone does not establish actual annual NIC. Morag’s payment frequency and NI category were not supplied. The `employee_nic` check below verifies only this conditional illustration. Non-usable hold for her actual payroll NIC: refer to an OpenAccountants partner accountant before calculating or filing. [2026/27 NIC thresholds](https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027); [earnings periods](https://www.gov.uk/hmrc-internal-manuals/national-insurance-manual/nim08020).

```oa-check
name: Scottish employee, salary GBP 50,000, 2026/27
inputs:
  salary: 50000
  pa: 12570
steps:
  - taxable: salary - pa
  - starter: min(taxable, 3967) * 0.19
  - basic: (min(taxable, 16956) - 3967) * 0.20
  - intermediate: (min(taxable, 31092) - 16956) * 0.21
  - higher: (min(taxable, 62430) - 31092) * 0.42
  - scottish_tax: starter + basic + intermediate + higher
  - ruk_tax: taxable * 0.20
  - extra_vs_ruk: scottish_tax - ruk_tax
  - employee_nic: (min(salary, 50270) - 12570) * 0.08
expected:
  taxable: 37430
  starter: 753.73
  basic: 2597.80
  intermediate: 2968.56
  higher: 2661.96
  scottish_tax: 8982.05
  ruk_tax: 7486.00
  extra_vs_ruk: 1496.05
  employee_nic: 2994.40
```

### Example 2: Scottish sole trader, profit GBP 40,000 plus GBP 5,000 dividends (2026/27)

Callum lives in Aberdeen. His 2026/27 trading profit is £40,000 and he receives £5,000 of UK dividends. No PAYE, no pension or Gift Aid. For this illustration assume UK residence, Scottish status throughout, entitlement to the full Personal Allowance, ordinary taxable trading profit and dividends, and no other reliefs, credits or charges; his Aberdeen address alone does not certify the statutory status test.

- **Non-savings first.** The allowance is set against the profit: £40,000 − £12,570 = £27,430 taxable at Scottish rates.
  - Starter £753.73; basic £2,597.80; intermediate (£27,430 − £16,956) = £10,474 × 21% = £2,199.54.
  - Scottish tax on profit: £5,551.07.
- **Dividends at UK rates in the UK bands.** The UK basic rate band is £37,700. The profit uses £27,430 of it, leaving £10,270. All £5,000 of dividends fit in it. The first £500 is the dividend allowance at 0%; £4,500 × 10.75% = £483.75.
- **Edge case.** His total taxable income of £32,430 is above the Scottish higher rate limit of £31,092, yet none of it is taxed at 42%. The dividends sit in the UK basic rate band, and the profit alone (£27,430) stops in the intermediate band.
- **Class 4 NIC:** conditional on ordinary Class 4 liability and no age/other exemption or contribution-maximum adjustment, 6% of (£40,000 − £12,570) = £1,645.80. The original facts do not establish those conditions. [SSCBA 1992 s 15](https://www.legislation.gov.uk/ukpga/1992/4/section/15).
- **Total Self Assessment liability:** £5,551.07 + £483.75 + £1,645.80 = £7,680.62. If these Class 4 assumptions hold, the relevant POA base is the same £7,680.62, and the ordinary filing/payment deadlines and POA gateway apply. If he had no payments on account or other credits, the illustrative balance is due by 31 January 2028, plus a first 2027/28 payment on account of £3,840.31, with a second £3,840.31 by 31 July 2028. The `class4`, `total_sa` and `poa_each` checks below are conditional arithmetic, not a determination of an unspecified exemption or payment notice. Non-usable hold if those conditions are unproved: refer to an OpenAccountants partner accountant before calculating or filing.

```oa-check
name: Scottish sole trader, profit 40,000 and dividends 5,000, 2026/27
inputs:
  profit: 40000
  dividends: 5000
  pa: 12570
steps:
  - nsi_taxable: profit - pa
  - starter: min(nsi_taxable, 3967) * 0.19
  - basic: (min(nsi_taxable, 16956) - 3967) * 0.20
  - intermediate: (min(nsi_taxable, 31092) - 16956) * 0.21
  - scottish_tax: starter + basic + intermediate
  - uk_basic_room: 37700 - nsi_taxable
  - div_in_basic: min(dividends, uk_basic_room)
  - div_tax: (div_in_basic - 500) * 0.1075
  - class4: (min(profit, 50270) - 12570) * 0.06
  - total_sa: scottish_tax + div_tax + class4
  - poa_each: total_sa / 2
expected:
  nsi_taxable: 27430
  scottish_tax: 5551.07
  uk_basic_room: 10270
  div_tax: 483.75
  class4: 1645.80
  total_sa: 7680.62
  poa_each: 3840.31
```

## Ask the client first

1. Where was your only or main home during the tax year, and did that change? Give the dates of any move.
2. Do you have homes in more than one part of the UK? Where do your partner, possessions, GP and bank registration sit?
3. If you have no fixed home (offshore, mobile or student), roughly how many midnights did you spend in Scotland and in each other part of the UK?
4. Were you UK resident for the whole year, or did you arrive or leave?
5. What does your tax code start with (S, C or neither)?
6. Did you pay into a personal pension under relief at source, or make Gift Aid donations? (Check qualifying donations, eligible relief-at-source contributions and the required relief claims.)

## Sources

Read dates distinguish the original source citations from later primary reads reused for this update and the specific provisions re-read.

| Source | URL | Read on |
|---|---|---|
| Scotland Act 1998 s 80C (Scottish rate resolution) | https://www.legislation.gov.uk/ukpga/1998/46/section/80C | 2026-11-30 |
| Scotland Act 1998 s 80D (Scottish taxpayers) | https://www.legislation.gov.uk/ukpga/1998/46/section/80D | 2026-11-30 |
| Scotland Act 1998 s 80E (close connection) | https://www.legislation.gov.uk/ukpga/1998/46/section/80E | 2026-11-30 |
| Scotland Act 1998 s 80F (days in Scotland) | https://www.legislation.gov.uk/ukpga/1998/46/section/80F | 2026-11-30 |
| Scottish Parliament, motion S6M-20844, Scottish Rate Resolution 2026-27 (agreed) | https://www.parliament.scot/chamber-and-committees/votes-and-motions/S6M-20844 | 2026-11-26 (reused) |
| Scottish Government, Scottish Rate Resolution 2026 to 2027: draft motion | https://www.gov.scot/publications/scottish-rate-resolution-2026-2027-draft-motion-explanatory-note/pages/2/ | 2026-10-23 |
| Scottish Government, Scottish Income Tax rates and bands 2026 to 2027 | https://www.gov.scot/publications/scottish-income-tax-rates-and-bands/pages/2026-to-2027/ | 2026-10-23 |
| Income Tax Act 2007 s 11A (income charged at Scottish rates) | https://www.legislation.gov.uk/ukpga/2007/3/section/11A | 2026-11-30 |
| Income Tax Act 2007 s 10 (UK basic, higher, additional rates) | https://www.legislation.gov.uk/ukpga/2007/3/section/10 | 2026-11-26 (reused) |
| Income Tax Act 2007 s 13 (dividend rates; s 13(5) for Scottish taxpayers) | https://www.legislation.gov.uk/ukpga/2007/3/section/13 | 2026-11-30 |
| Income Tax Act 2007 s 8 (dividend ordinary, upper and additional rates) | https://www.legislation.gov.uk/ukpga/2007/3/section/8 | 2026-10-23 |
| GOV.UK, Scottish Income Tax: who pays (S codes, SA return box) | https://www.gov.uk/scottish-income-tax/who-pays | 2026-11-30 |
| Income Tax Act 2007 s 25 (2025/26 and 2026/27 allocation) | https://www.legislation.gov.uk/ukpga/2007/3/section/25 | 2026-11-30 |
| Income Tax Act 2007 s 414 (Gift Aid relief) | https://www.legislation.gov.uk/ukpga/2007/3/section/414 | 2026-11-30 |
| Finance Act 2004 s 192 (relief at source) | https://www.legislation.gov.uk/ukpga/2004/12/section/192 | 2026-11-30 |
| HMRC Scottish Taxpayer Technical Guidance STTG4100, STTG4400, STTG4500 | https://www.gov.uk/hmrc-internal-manuals/scottish-taxpayer-technical-guidance/sttg4100 | 2026-11-30 (4100 and 4500); 2026-10-23 (4400 historical) |
| HMRC Pensions Tax Manual PTM044220 | https://www.gov.uk/hmrc-internal-manuals/pensions-tax-manual/ptm044220 | 2026-11-30 |
| GOV.UK, Scottish Income Tax (2026/27 and 2025/26 tables, who pays, main home, moving) | https://www.gov.uk/scottish-income-tax | 2026-11-26 (rates reused); 2026-11-30 (status/home/move) |
| GOV.UK, Tax codes | https://www.gov.uk/tax-codes | 2026-11-30 |
| HMRC, Rates and thresholds for employers 2026 to 2027 | https://www.gov.uk/guidance/rates-and-thresholds-for-employers-2026-to-2027 | 2026-11-26 (reused) |
| GOV.UK, Self Assessment penalties | https://www.gov.uk/self-assessment-tax-returns/penalties | 2026-11-26 (reused) |
| GOV.UK, Payments on account | https://www.gov.uk/understand-self-assessment-bill/payments-on-account | 2026-11-26 (reused) |
| HMRC interest rates for late and early payments | https://www.gov.uk/government/publications/rates-and-allowances-hmrc-interest-rates-for-late-and-early-payments/rates-and-allowances-hmrc-interest-rates | 2026-11-30 |
| GOV.UK, Income Tax rates and Personal Allowances (taper) | https://www.gov.uk/income-tax-rates | 2026-11-26 (reused) |
| Finance Act 2026 s 4 (dividend ordinary and upper rates from 2026-27) | https://www.legislation.gov.uk/ukpga/2026/11/section/4 | 2026-11-26 (reused) |

Not yet confirmed (non-usable): HMRC’s online Scottish-status question is confirmed, but this Guide does not assign a numbered SA100/notes box or certify a future form. The original 2027/28 separate-property-rate question under s 80C(2B) is outside this 2026/27 computation: do not carry these bands into that year or assume its property rates. For either unresolved form detail or a 2027/28 property-rate outcome, refer to an OpenAccountants partner accountant before calculating or filing. The rest of the Scottish Taxpayer Technical Guidance has not been reviewed wholesale; the specific statutory tests above govern.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `uk-scottish-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/uk-scottish-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
