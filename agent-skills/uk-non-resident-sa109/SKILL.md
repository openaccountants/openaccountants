---
name: uk-non-resident-sa109
description: "UK income tax and capital gains tax for individuals who are not UK resident but have UK income or sell UK land, for tax year 2026/27 (6 April 2026 to 5 April 2027) and 2025/26 returns due by 31 January 2027. Covers what a non-resident is taxed on, the default rates, the limit on liability for disregarded income (ITA 2007 s.811), who can claim a Personal Allowance, the SA109 pages, the Non-resident Landlord Scheme and NRL1, non-resident CGT on UK property with 2015 and 2019 rebasing and the 60-day return, UK work days and treaty relief, deadlines and penalties. Trigger phrases: non-resident, non-resident landlord, NRL1, SA109, live abroad UK rental, expat selling UK flat, UK income while living abroad, disregarded income, 60-day return non-resident. Out of scope: the residence test itself (uk-statutory-residence-test), the FIG regime (uk-non-dom), relocation plans (uk-to-uae-relocation-tax, uk-to-italy-flat-tax-relocation)."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/uk-non-resident-sa109"
  jurisdiction: "GB"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# UK non-residents with UK income (SA109)

Tax year 2026/27 runs from 6 April 2026 to 5 April 2027. The annual returns currently being filed are for 2025/26. Default non-savings and savings rates match in those two years; dividend rates differ as shown below. Form editions are not interchangeable.

This is the non-resident method for the UK pack. Use `uk-statutory-residence-test` for residence/split years, `uk-non-dom` for FIG and historic remittance-basis issues, `uk-rental-sa105` for rental profits, `uk-capital-gains-sa108` for general CGT, `uk-income-tax-sa100` for income-tax computation, `uk-dividends` for dividends and `uk-national-insurance` for NIC. Planned moves remain in `uk-to-uae-relocation-tax` and `uk-to-italy-flat-tax-relocation`.

## Who this applies to

- Individuals non-resident for the whole tax year under FA 2013 Schedule 45. Establish the SRT result first; do not infer it from living abroad.
- A split year is a UK-resident year. The overseas part affects particular charging rules; the s.811 limit is unavailable for that part (HMRC SAIM1170). Scottish/Welsh status can still apply in a split year.
- Scottish and Welsh taxpayer definitions require UK residence for the year (Scotland Act s.80D; Government of Wales Act s.116E). A full-year non-resident instead uses ITA s.11C default rates for income not assigned a separate rate; savings, dividend and other statutory exceptions remain separate.
- The Non-resident Landlord Scheme (NRLS) tests usual place of abode outside the UK, not SRT residence. The populations can differ. Apply the agent/tenant rules below, rather than treating six months abroad as a substitute residence test.
- Companies and trusts are outside this individual computation. Route company UK property income/land gains to `uk-corporation-tax`; do not apply the individual allowance or this s.811 working to them.

## Rates, bands and thresholds

| Item | Figure | Tax year / condition | Source |
|---|---|---|---|
| Default non-savings rates | 20%, 40%, 45% | 2026/27 and 2025/26; taxable bands and separate-rate exceptions apply | https://www.legislation.gov.uk/ukpga/2026/11/section/3 ; https://www.legislation.gov.uk/ukpga/2025/8/section/3/enacted |
| Savings rates | 20%, 40%, 45% | Both years, subject to starting/savings nil rates | https://www.legislation.gov.uk/ukpga/2026/11/section/3 ; https://www.legislation.gov.uk/ukpga/2025/8/section/3/enacted |
| Property rates | 22%, 42%, 47% | Enacted for 2027/28 only; not the 2026/27 rental rates or an indefinite rate guarantee | https://www.legislation.gov.uk/ukpga/2026/11/section/6 ; https://www.legislation.gov.uk/ukpga/2026/11/section/7 |
| Dividend ordinary, upper, additional | 10.75%, 35.75%, 39.35%; 2025/26: 8.75%, 33.75%, 39.35% | Normal computation before any s.811 ceiling | https://www.legislation.gov.uk/ukpga/2026/11/section/4 ; https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past |
| Standard taxable band widths | GBP 37,700 basic; next GBP 87,440 higher (derived: 125,140 − 37,700); additional above GBP 125,140 (derived: 100,000 + 2 × 12,570) | 2025/26 and 2026/27, absent band extensions; not gross-income ranges granting an allowance at high income | https://www.legislation.gov.uk/ukpga/2007/3/section/10 ; https://www.legislation.gov.uk/ukpga/2026/11/section/10 |
| Personal Allowance | GBP 12,570 if entitled; reduced by GBP 1 per GBP 2 of adjusted net income above GBP 100,000, nil at GBP 125,140 | Both years; claim and s.56/treaty conditions required | https://www.legislation.gov.uk/ukpga/2007/3/section/35 ; https://www.legislation.gov.uk/ukpga/2007/3/section/56 ; https://www.gov.uk/income-tax-rates |
| Personal Savings Allowance | GBP 1,000 basic-rate, GBP 500 higher-rate, nil additional-rate | Determine the statutory income category including nil-rated income; no separate residence condition | https://www.legislation.gov.uk/ukpga/2007/3/section/12B |
| Starting rate for savings | 0% on up to GBP 5,000 | Reduce the starting band for non-savings/non-dividend income above the available allowance; not a universal exemption | https://www.legislation.gov.uk/ukpga/2007/3/section/12 ; https://www.legislation.gov.uk/ukpga/2026/11/section/9 |
| NRLS withholding | Basic rate, currently 20%, on quarter rent less deductible expenses paid in the quarter | Agent generally operates regardless of rent; written HMRC gross-payment authority changes withholding | https://www.gov.uk/guidance/paying-tax-on-rent-to-landlords-abroad |
| Direct-paying tenant threshold | Over GBP 100 a week | At GBP 100 or below, normally no scheme unless HMRC directs; paying a non-agent UK representative can also be covered | https://www.gov.uk/tax-uk-income-live-abroad/rent ; https://www.gov.uk/guidance/paying-tax-on-rent-to-landlords-abroad |
| Ordinary individual CGT | 18% within available basic band; 24% above | 2026/27 and 2025/26; these ordinary main rates have applied since 30 October 2024, subject to relief-specific rules | https://www.legislation.gov.uk/ukpga/1992/12/section/1H ; https://www.legislation.gov.uk/ukpga/1992/12/section/1I |
| Individual CGT annual exemption | GBP 3,000 | Both years, only if entitled; apply current-year losses first and the exemption before brought-forward losses | https://www.legislation.gov.uk/ukpga/1992/12/section/1K |
| Residential rebasing reference | Market value at 5 April 2015 | Schedule 4AA Part 3 conditions, not every property containing residential space | https://www.legislation.gov.uk/ukpga/1992/12/schedule/4AA |
| Other-land / indirect-disposal rebasing reference | Market value at 5 April 2019 | Schedule 4AA Part 2 conditions; mixed-use/change-of-use needs separate treatment | https://www.legislation.gov.uk/ukpga/1992/12/schedule/4AA |
| Property-rich indirect disposal | At least 75% gross asset value from UK land; normally at least a 25% investment including relevant connected persons during the 2-year lookback | Not merely the holding on the sale date; collective-investment/special exceptions require review | https://www.gov.uk/hmrc-internal-manuals/capital-gains-manual/cg73936 |
| Reportable UK property return/payment | Normally within 60 days of completion | Excluded disposals and ordinary-return timing exceptions must be checked; payment only for the amount legally due | https://www.legislation.gov.uk/ukpga/2019/1/schedule/2 |
| Temporary non-residence | Temporary period 5 years or less, with sole UK residence in at least 4 of the 7 tax years before departure | Statutory residence periods and qualifying split years, not a travel-date shortcut | https://www.legislation.gov.uk/ukpga/2013/29/schedule/45/paragraph/110 ; https://www.legislation.gov.uk/ukpga/2013/29/schedule/45/paragraph/111 |

## The taxable base

**Ordinary non-resident charges.** UK-source savings/investment income is within ITTOIA Part 4 only to the extent stated in its non-resident source rule (s.368(2), HMRC SAIM1170). General employment earnings for UK duties remain chargeable under ITEPA s.27; UK rental profits remain within the UK charge, subject to allowances/reliefs. TCGA s.1A(3) covers relevant UK branch/agency assets, UK land and qualifying property-rich indirect disposals. Check treaty relief and special charging rules rather than assuming every receipt from a UK payer is taxable or every other receipt is exempt.

**The limit on liability (ITA s.811).** For a full-year non-resident individual, the ceiling is A + B:

- A: tax actually deducted, or treated as deducted or paid, on disregarded income.
- B: normal income tax calculated without the disregarded income and without the specified s.811(6) reliefs arising under s.56(3), s.460(3) or a treaty. This includes the Personal/Blind Person's Allowances and the married-couple/civil-partner reduction; it is not a withdrawal of every kind of treaty relief.

Compare the normal liability with that ceiling and use the smaller. The 2025/26 HS300 comparison uses working-sheet box 28 against Tax Calculation Summary box A297; those are not confirmed 2026/27 software fields. HS300 does not provide for partnership dividend income: do not force that case through this working.

Disregarded income categories are in ss.813–814 and 825–826:

- UK bank/building-society and other qualifying interest; UK-company dividends/stock dividends; purchased life annuities, deeply discounted securities, transactions in deposits and unauthorised-unit-trust income within the specified charges (s.825), excluding relevant foreign income where that subsection requires it.
- Annual payments within s.826, including its specified intellectual-property, telecommunications and other annual-payment charges, only where not relevant foreign income.
- State/social-security pensions under ITEPA s.577; the dependants'/non-registered-scheme/recognition-of-services annuities in ss.609–611; and the narrow registered-scheme exception. That exception requires both FA 2004 Schedule 36 paragraph 1(1)(f) and a pre-6 April 2006 retirement annuity contract formerly within ITEPA s.605.
- Taxable Table A benefits under ITEPA s.660, excluding income support and jobseeker's allowance.
- Qualifying transaction income through UK brokers/investment managers under s.814. The independent-broker/manager tests and transaction definitions in ss.817–828 must all fit; they are not established merely by using a UK intermediary. For that specialist classification, partnership investment income or a UK representative, do not treat the receipt as disregarded without resolving the statutory conditions. Check this point with one of our partner accountants.

Section 813(2) excludes income for which there is a UK representative for the relevant statutory Chapter. Rent, employment earnings and ordinary trading profits are not turned into disregarded income by this list; ordinary registered-scheme pensions do not qualify merely because they are pensions. A = nil is a fact to establish, not an automatic consequence of being abroad. The ceiling is not a stand-alone exemption for interest/dividends/State Pension and does not require surrendering an otherwise lower normal computation, as Ana's example shows.

**Who gets a Personal Allowance.** An individual must claim and satisfy s.56. For a non-resident, s.56(3) can be met at any time in the year by UK/EEA nationality; Isle of Man/Channel Islands residence; prior UK residence followed by residence abroad for the individual's health or that of a co-resident family member; current/former Crown employment; employment in a protected territory's service or by a missionary society; or a late spouse/civil partner's Crown service.

A treaty can provide entitlement independently. For the **2025/26 form only**, SA109 notes box 15 distinguishes nationality, nationality-plus-residence and residence routes. Examples include nationality-plus-residence in Australia, Canada, India, Japan, New Zealand, South Africa or Switzerland, and residence in Ireland, the Netherlands or Portugal. The notes exclude Kenya/Mauritius residents, and non-citizen residents of Belgium/Luxembourg/Portugal/Switzerland, where income consists solely of dividends, interest and/or royalties. Keep a residence certificate covering the claim period and nationality evidence where needed. Apply the actual treaty, not a country-name inference. An unresolved treaty allowance entitlement is not a usable claim basis. Check this point with one of our partner accountants. The s.56 nationality branch in Ana's example is separate.

The ordinary claim is through the relevant annual return; a person outside Self Assessment may use the applicable R43 route. Do not use a repayment form to ignore an issued return or an existing Self Assessment obligation. For an uncertain standalone R43 entitlement/procedure, Check this point with one of our partner accountants.

**Employment duties in the UK.** ITEPA s.27 is the domestic starting point. The common treaty short-visit screen asks about presence of no more than 183 days in the treaty's specified reference period, a non-UK employer and remuneration not borne by its UK permanent establishment/fixed base. All conditions and treaty-residence/benefit requirements must fit the actual treaty. Article 15 is the OECD-model reference, not every treaty's numbering. Treaty days are not automatically SRT midnights; HMRC DT1921 normally counts part days and distinguishes tax-year/12-month tests.

Formal foreign employment alone is insufficient: DT1922 considers the practical employer and UK cost recharge. An Appendix 4 short-term-business-visitor arrangement is a separate agreed PAYE administration route, not automatic relief from withholding. Its 183-day screen and extra 60-day conditions are not its complete operation rules. Before exempting actual pay or switching off PAYE, Check this point with one of our partner accountants. Supported UK-duty earnings remain reportable while that point is held.

**Gains on UK land.** Schedule 4AA starts with the first relevant disposal of an asset held on 5 April 2019. For the ordinary individual cases:

- Part 3: direct interest held throughout 6 April 2015 to disposal and fully residential throughout the relevant pre-6 April 2019 period. Default market value is 5 April 2015 (paras 6–7). Compare the retrospective whole-ownership election (para 8) and straight-line election (para 9); only one can be made. The latter uses days from 6 April 2015 through disposal divided by days from acquisition (or 31 March 1982 if later) through disposal, including endpoints.
- Part 2: indirect disposals and direct land with no dwelling day in the relevant pre-6 April 2019 period use the 5 April 2019 default (paras 2–3). A para 4 whole-period election is available; an indirect-disposal loss resulting from it is not allowable.
- Mixed use/change of use can fall in Part 4 and is not safely computed by simply splitting residential value at 2015 and the rest at 2019. Part 4, special held/reorganisation cases, valuations, election timing and restricted losses need their own supported computation. Check this point with one of our partner accountants. Schedule 4AA para 21 requires elections in a relevant return; comparing figures is not itself an election.

Former-home Private Residence Relief remains a separate eligibility/occupation question in `uk-capital-gains-sa108`; do not assume a non-resident can claim it. Loss use, claims and carry-forward restrictions for non-resident UK-land gains must be established before offsetting them. For an unresolved relief/loss claim, Check this point with one of our partner accountants. Ordinary 18%/24% allocation uses the available taxable UK income band, after supported reliefs/losses and annual exemption.

**Temporary non-residence.** The period must follow sole UK residence; at least 4 of the 7 tax years before departure must qualify, including the specified split-year residence periods, and the temporary non-sole-residence period must be 5 years or less. Under TCGA ss.1M–1N, relevant gains can accrue in the period of return, with exclusions for certain assets acquired while away and preservation of ordinary UK charges; a treaty does not prevent the s.1M charge. Use the statutory periods, not just calendar anniversaries.

Specified material-participator/associate close-company distributions can also be charged on return: the departure-year UK part or 3 earlier years' participation matters. For return to UK residence on/after 6 April 2026 the charge includes distributions from profits earned while away. Particular pension lump sums and other temporary-non-residence income charges require separate tests. Check this point with one of our partner accountants before using a pension or other unproved income-charge result.

## Deadlines and filing

- **2025/26 pages:** SA109 accompanies SA100. Residence/split-year fields are 1–14; allowance/nationality-residence codes 15–17; other residence/treaty fields 18–22. HS302 relates to treaty residence and HS304 to other treaty provisions. Online SA109 requires commercial software or an authorised professional agent; do not attach the pages to HMRC's free online return. Paper remains a route subject to its deadline.
- **2025/26 ordinary dates:** notify/register where required by 5 October 2026; paper 31 October 2026; online 31 January 2027; ordinary balancing payment 31 January 2027. The October dates have passed as at this revision. Notification depends on actual chargeability/registration history, not merely absence of an issued return.
- **2026/27 ordinary dates:** paper 31 October 2027, online 31 January 2028 and ordinary balance 31 January 2028. These follow TMA ss.8/59B, not a guess about an unpublished page. Late-issued notices, late notification, exact payments on account, unusual payment dates and any MTD-specific return obligations require separate treatment. Check this point with one of our partner accountants.
- **2026/27 fields/MTD:** the available SA109 2026 and HS300 2026 editions relate to 2025/26. Do not transplant their box maps into 2026/27. Screen MTD status using the actual prior-year qualifying turnover, exemptions and applicable route: current net rent alone does not decide it. The 2026/27 map and individual MTD/penalty application are non-usable holds until supported. Check this point with one of our partner accountants.
- **NRLS:** agents register on NRL4; covered tenants register with HMRC. In withholding cases, include quarter rent and landlord-directed third-party payments, subtract deductible expenses actually paid that quarter and apply the basic rate. Pay within 30 days after quarters ending 30 June, 30 September, 31 December and 31 March. Send NRLY to HMRC/the landlord and NRL6 to the landlord by 5 July.
- **NRL1:** an individual can apply online or sign/print/post. Gross-payment approval requires HMRC's notice and its effective date; applying is not approval. HMRC checks a complete/correct application and compliance and may refuse/withdraw approval. Gross payment does not remove an otherwise required Self Assessment return. Special agents, disputed compliance or appeal/withdrawal procedure: Check this point with one of our partner accountants.
- **UK property disposals:** normally report a chargeable non-resident direct/indirect UK-land disposal within 60 days after completion, including reportable nil-tax/loss cases. First exclude no-gain/no-loss transfers, specified arm's-length no-premium leases, charity/pension disposals and the Schedule 2 ordinary-return timing exception. Pay only the statutory amount due by the applicable filing date. Ordinary Self Assessment is also required where applicable. The **2025/26** non-resident SA108 section is 52.1–52.5: 52.4 records tax already charged on the property returns, not merely cash paid; include property-return references in box 54. Do not reuse this as a 2026/27 map.
- **Treaty relief at source**, including pensions: identify the exact country-specific form, treaty entitlement and residence-certification route. Do not stop UK deduction just because a form was submitted. Check this point with one of our partner accountants where that claim is not proved.

## Penalties and interest

These are ordinary non-MTD baseline penalties, not a quote for every taxpayer. A valid obligation/deadline, tax base, reasonable-excuse/special-reduction issues and any deliberate withholding must be checked. Individual MTD penalties or a disputed/higher penalty calculation remain a non-usable hold: Check this point with one of our partner accountants.

| Failure | Ordinary baseline / condition | Source |
|---|---|---|
| SA return late | GBP 100 initially; after 3 months GBP 10/day up to GBP 900 subject to HMRC's statutory decision/notice; after 6 months greater of 5% tax or GBP 300; ordinary non-deliberate 12-month case repeats that greater amount | https://www.gov.uk/self-assessment-tax-returns/penalties ; https://www.legislation.gov.uk/ukpga/2009/10/schedule/55/paragraph/4 ; https://www.legislation.gov.uk/ukpga/2009/10/schedule/55/paragraph/6 |
| SA tax paid late | Ordinary 5% of tax remaining unpaid at 30 days, 6 months and 12 months; interest is separate | https://www.gov.uk/self-assessment-tax-returns/penalties |
| Reportable 60-day property return late | Schedule 55 baseline GBP 100, conditional GBP 10/day for up to 90 days after 3 months, then greater of 5% relevant tax or GBP 300 at 6 months and ordinary non-deliberate 12 months | https://www.legislation.gov.uk/ukpga/2009/10/schedule/55 |
| Late notification | Can arise after 5 October if tax remains unpaid at 31 January; amount depends on unpaid tax and conduct, not a universal flat fee | https://www.gov.uk/self-assessment-tax-returns/penalties |
| Late-payment interest | 7.75% from 9 January to 23 November 2026; 8.00% from 24 November 2026. Use the rate for each actual overdue period, not an old Bank Rate inference or a future-rate promise | https://www.gov.uk/government/publications/rates-and-allowances-hmrc-interest-rates-for-late-and-early-payments/rates-and-allowances-hmrc-interest-rates |
| NRLS late quarterly payment | HMRC may charge interest; resolve the agent/tenant's actual withholding liability separately | https://www.gov.uk/guidance/paying-tax-on-rent-to-landlords-abroad |

## Cross-border points

- **Treaty tie-breaker:** SRT residence and treaty treatment are separate. Sole UK residence for temporary-non-residence purposes excludes treaty non-residence. For the actual tie-breaker, benefit entitlement, foreign credit/exemption and treaty-land claim, read the operative treaty/foreign rules; do not use a universal higher-of-two-rates result. Check this point with one of our partner accountants before computing an unsupported foreign/treaty outcome. HS302 and the 2025/26 SA109 treaty fields remain the reporting route where applicable.
- **Rates beyond 2026/27:** Finance Act 2026 ss.5 and 7 set savings/property rates of 22%, 42%, 47% for **2027/28**. The property-rate structure continues, but those sections do not fix rates for every later year. NRLS withholding is a separate rate question; do not substitute the property rate for the scheme's required deduction. Future scheme amendments/application: Check this point with one of our partner accountants. The s.811 comparison still requires the actual statutory classification and period rates, not a generic tax-free label.
- **Social security:** tax-treaty employment relief does not decide NIC. Work pattern, UK rules and applicable agreement/TCA certificate must be assessed via `uk-national-insurance`; a non-resident UK workday is not automatically NIC-free. For an uncovered contribution/certificate result, Check this point with one of our partner accountants.
- **Companies:** UK property income/land gains of companies remain routed to `uk-corporation-tax`, outside this individual computation.

## Worked examples

### Example 1: non-resident landlord, s.811 limit against full liability (2026/27)

Ana lives in Portugal all year and is not UK resident under the SRT. She lets a London flat through a UK agent. Net rent after allowable expenses, all paid through the agent, is GBP 18,000. She also has GBP 2,000 of UK bank interest, paid gross. She has no NRL1 approval, so the agent deducted 20% of the net rent: GBP 3,600.

Assume the rental profit and NRL deduction are correctly computed, all the interest is disregarded UK bank interest with no tax deducted or treated as paid, she has no UK representative for it, and there is no other income, loss, relief, band extension or credit. The two allowance branches below are alternatives, not findings about her actual nationality or treaty entitlement. Portugal residence may itself support a treaty allowance route; lack of EEA nationality alone does not establish the no-allowance branch.

**If she can claim a Personal Allowance** (for example as an EEA national under s.56(3)(za)):

- Normal liability: rent GBP 18,000 less the allowance GBP 12,570 leaves GBP 5,430 at the 20% default basic rate, which is GBP 1,086.
- Interest: her non-savings taxable income is above the GBP 5,000 starting rate limit, so there is no starting rate band. The first GBP 1,000 is covered by the Personal Savings Allowance. The other GBP 1,000 is taxed at 20%, which is GBP 200.
- Normal liability is GBP 1,286. The s.811 limit (tax on the rent with no allowance, interest left out) is GBP 3,600.
- She pays the lower, GBP 1,286. With GBP 3,600 already deducted, she is due a repayment of GBP 2,314.

**If she cannot claim an allowance** (for example a national of a country with no s.56 or treaty entitlement):

- Normal liability is GBP 18,000 at 20% (GBP 3,600) plus GBP 1,000 of interest at 20% (GBP 200), so GBP 3,800.
- The s.811 limit is still GBP 3,600, because the interest is disregarded and nothing was deducted from it.
- She pays GBP 3,600, which is covered exactly by the NRL deduction.

```oa-check
name: Non-resident landlord, net rent 18,000 and interest 2,000, s.811 limit against full liability (2026/27)
inputs:
  rent: 18000
  interest: 2000
  personal_allowance: 12570
  psa: 1000
  nrl_deducted: 3600
steps:
  - with_pa_rent_tax: (rent - personal_allowance) * 0.20
  - with_pa_interest_tax: max(interest - psa, 0) * 0.20
  - with_pa_full: with_pa_rent_tax + with_pa_interest_tax
  - s811_limit: rent * 0.20 + 0
  - with_pa_due: min(with_pa_full, s811_limit)
  - with_pa_repayment: nrl_deducted - with_pa_due
  - no_pa_full: rent * 0.20 + max(interest - psa, 0) * 0.20
  - no_pa_due: min(no_pa_full, s811_limit)
  - no_pa_balance: no_pa_due - nrl_deducted
expected:
  with_pa_full: 1286.00
  s811_limit: 3600.00
  with_pa_due: 1286.00
  with_pa_repayment: 2314.00
  no_pa_full: 3800.00
  no_pa_due: 3600.00
  no_pa_balance: 0.00
```

The `+ 0` in `s811_limit` is amount A: no tax was deducted from the interest. Both rent figures fall inside the GBP 37,700 basic rate band, so 20% is the only rate. Ana reports through the applicable SA100/SA105/SA109 route, subject to the MTD check above. The published 2025/26 reference is SA109 box 1 and, for an entitled non-treaty allowance claimant, boxes 16/17; NRL tax is SA105 box 21. Those are not a verified 2026/27 box map. Do not file her 2026/27 figures into an earlier year's boxes. Check this point with one of our partner accountants.

### Example 2: non-resident sells a UK buy-to-let flat bought before April 2015 (2026/27)

Ben has lived in Dubai since 2012 and is not UK resident. He has no UK income. He bought a UK flat on 1 July 2010 for GBP 200,000 including costs and let it throughout. He never lived in it. Its market value at 5 April 2015 was GBP 260,000. He exchanged contracts on 2 September 2026 and completed on 30 September 2026. The sale price was GBP 340,000, with GBP 5,000 of selling costs.

Assume sole beneficial ownership throughout, a dwelling throughout 6 April 2015 to 5 April 2019, an arm's-length unconditional contract on the stated exchange date, supported valuations/allowable costs, no improvements, losses, reliefs, other disposals or band extensions, and full GBP 3,000 annual-exemption entitlement. This is the first relevant disposal of his interest held on 5 April 2019.

**The three ways to compute the gain:**

- **Whole gain:** net proceeds GBP 335,000 less cost GBP 200,000 is GBP 135,000.
- **Rebasing (the default):** GBP 335,000 less GBP 260,000 is GBP 75,000. The GBP 60,000 of growth before 6 April 2015 is outside the charge.
- **Time apportionment:** the ownership period from 1 July 2010 to 2 September 2026 is 5,908 days, and 4,168 of them fall from 6 April 2015, counting both endpoints as Schedule 4AA paragraph 9 specifies. GBP 135,000 × 4,168 / 5,908 is GBP 95,240.35.

He keeps the rebasing default, the lowest gain. Less the GBP 3,000 annual exempt amount, the taxable gain is GBP 72,000. With no UK income, the whole GBP 37,700 basic rate band is free. GBP 37,700 at 18% plus GBP 34,300 at 24% is GBP 15,018. He reports the disposal and pays within 60 days of completion, by 29 November 2026. The disposal date for the day count is the exchange date. The 60 days run from completion.

```oa-check
name: Non-resident sells UK flat, rebased gain against time apportionment (2026/27)
inputs:
  proceeds: 340000
  selling_costs: 5000
  cost: 200000
  mv_2015: 260000
  days_total: 5908
  days_post: 4168
  aea: 3000
  basic_band: 37700
  uk_taxable_income: 0
steps:
  - net_proceeds: proceeds - selling_costs
  - whole_gain: net_proceeds - cost
  - rebased_gain: net_proceeds - mv_2015
  - pre_2015_part: whole_gain - rebased_gain
  - time_apportioned: round(whole_gain * days_post / days_total, 2)
  - chosen_gain: min(rebased_gain, time_apportioned, whole_gain)
  - taxable_gain: chosen_gain - aea
  - band_left: max(basic_band - uk_taxable_income, 0)
  - at_18: min(taxable_gain, band_left) * 0.18
  - at_24: max(taxable_gain - band_left, 0) * 0.24
  - cgt: at_18 + at_24
expected:
  whole_gain: 135000.00
  rebased_gain: 75000.00
  pre_2015_part: 60000.00
  time_apportioned: 95240.35
  chosen_gain: 75000.00
  taxable_gain: 72000.00
  cgt: 15018.00
```

If Ben had UK income, his taxable UK income would use up the basic rate band first and more of the gain would fall at 24%. A possible return must be tested using the statutory residence-period rules, not just a travel-date anniversary. On the stated continuous non-residence since 2012, his period abroad already exceeds 5 years, so the temporary-non-residence rule does not apply to this example. A later 2026/27 SA108 box map remains unconfirmed; the 60-day return obligation in this reportable sale is separate.

## Ask the client first

1. Were you non-resident for the **whole** tax year, or is it a split year? The s.811 limit requires a full non-resident year; a split year requires its own charging and Scottish/Welsh-status analysis. The SRT result comes from `uk-statutory-residence-test`.
2. What is your nationality, where are you resident, and have you ever been in Crown service? Establish the claimed Personal Allowance under s.56 or a treaty before comparing normal liability with s.811.
3. What UK income do you have, by type? Rent, interest, dividends, State Pension, private or workplace pensions, UK employment days. Has any UK tax been deducted, including by an NRL agent or tenant?
4. Do you have NRL1 approval to receive rent gross, and who collects the rent?
5. For a UK property sale: dates of purchase, exchange and completion; cost; any improvement costs and their dates; the value at 5 April 2015 (residential) or 5 April 2019 (other land); whether you ever lived there.
6. When did each UK/overseas residence period begin/end, what were the prior 7 tax years, and could the temporary non-residence period be 5 years or less?

## Sources

Sources below distinguish this return edition and current rules from future provisions. Reused read dates refer to earlier completed source checks whose applicability was checked for this revision.

| Actual scope | Official source | Read date / reuse |
|---|---|---|
| ITA s.811 ceiling; ss.813/825/826 definitions | https://www.legislation.gov.uk/ukpga/2007/3/section/811 ; https://www.legislation.gov.uk/ukpga/2007/3/section/813 ; https://www.legislation.gov.uk/ukpga/2007/3/section/825 ; https://www.legislation.gov.uk/ukpga/2007/3/section/826 | 2026-11-30 |
| Default rates and intermediary scope | https://www.legislation.gov.uk/ukpga/2007/3/section/11C/data.xml ; https://www.legislation.gov.uk/ukpga/2007/3/section/814/data.xml | 2026-11-30 |
| Current default/savings rates; prior-year comparison | https://www.legislation.gov.uk/ukpga/2026/11/section/3 ; https://www.legislation.gov.uk/ukpga/2025/8/section/3/enacted | 2026-11-30 |
| Future savings/property rates and commencement | https://www.legislation.gov.uk/ukpga/2026/11/section/5/data.xml ; https://www.legislation.gov.uk/ukpga/2026/11/section/6/data.xml ; https://www.legislation.gov.uk/ukpga/2026/11/section/7/data.xml | 2026-11-30 |
| Dividend rates and historic comparison | https://www.legislation.gov.uk/ukpga/2026/11/section/4/data.xml ; https://www.gov.uk/government/publications/rates-and-allowances-income-tax/income-tax-rates-and-allowances-current-and-past | 2026-11-27; reused uk-dividends |
| Allowance entitlement; bands, taper and savings rules | https://www.legislation.gov.uk/ukpga/2007/3/section/56 ; https://www.legislation.gov.uk/ukpga/2007/3/section/35 ; https://www.legislation.gov.uk/ukpga/2007/3/section/10 ; https://www.legislation.gov.uk/ukpga/2007/3/section/12 ; https://www.legislation.gov.uk/ukpga/2007/3/section/12B | s.56/10 read 2026-11-30; other unchanged proof read 2026-11-26 in uk-income-tax-sa100 |
| Residence and split-year charging distinction | https://www.legislation.gov.uk/ukpga/2013/29/schedule/45/paragraph/2 ; https://www.legislation.gov.uk/ukpga/2013/29/schedule/45/paragraph/43 | 2026-11-27; reused uk-statutory-residence-test |
| Scottish/Welsh UK-residence gateway | https://www.legislation.gov.uk/ukpga/1998/46/section/80D ; https://www.legislation.gov.uk/ukpga/2006/32/section/116E | 2026-11-30 |
| UK income and full-year ceiling scope | https://www.gov.uk/hmrc-internal-manuals/savings-and-investment-manual/saim1170 ; https://www.gov.uk/government/publications/non-residents-and-investment-income-hs300-self-assessment-helpsheet/hs300-non-residents-and-investment-income-2026 | 2026-11-30; HS300 2026 means 2025/26 |
| SA109 form and notes, pages/fields actually cited | https://assets.publishing.service.gov.uk/media/69c2ab5fbd142c66ffe4437a/SA109-2026.pdf ; https://assets.publishing.service.gov.uk/media/6ab6778c8cb3c0580e5011fb/sa109_notes_2026.pdf | 2026-11-30; 2025/26 edition only |
| NRLS scope/method; registration, quarterly payment and annual reports | https://www.gov.uk/guidance/paying-tax-on-rent-to-landlords-abroad ; https://www.gov.uk/tax-uk-income-live-abroad/rent | 2026-11-30; unchanged scope/method proof also reused from uk-rental-sa105, read 2026-11-26 |
| NRL1 application/notice conditions | https://www.gov.uk/guidance/apply-as-an-individual-to-receive-uk-rental-income-without-uk-tax-deducted | 2026-11-30 |
| UK-duty earnings and treaty screening | https://www.legislation.gov.uk/ukpga/2003/1/section/27 ; https://www.gov.uk/hmrc-internal-manuals/double-taxation-relief/dt1921 ; https://www.gov.uk/hmrc-internal-manuals/double-taxation-relief/dt1922 ; https://www.gov.uk/hmrc-internal-manuals/double-taxation-relief/dt1923 ; https://www.gov.uk/hmrc-internal-manuals/paye-manual/paye82000 | 2026-11-30; ITEPA proof reused from uk-to-uae-relocation-tax |
| CGT territory and rebasing/election/day-count rules | https://www.legislation.gov.uk/ukpga/1992/12/section/1A/data.xml ; https://www.legislation.gov.uk/ukpga/1992/12/schedule/4AA | 2026-11-30; Schedule 4AA paragraphs 1–9, 12–14, 21 |
| Ordinary CGT rates, exemption, band and contract date | https://www.legislation.gov.uk/ukpga/1992/12/section/1H ; https://www.legislation.gov.uk/ukpga/1992/12/section/1I ; https://www.legislation.gov.uk/ukpga/1992/12/section/1K ; https://www.legislation.gov.uk/ukpga/1992/12/section/28 | 2026-11-27; applicable unchanged uk-capital-gains-sa108 proof reused |
| Indirect-disposal substantial-interest conditions | https://www.gov.uk/hmrc-internal-manuals/capital-gains-manual/cg73936 | 2026-11-30; reused uk-to-uae-relocation-tax |
| Property return exclusions/deadline/payment and SA108 fields | https://www.legislation.gov.uk/ukpga/2019/1/schedule/2 ; https://assets.publishing.service.gov.uk/media/6a02e5df4fb0713aa63ea77c/SA108-Notes-2026.pdf | Schedule 2 read 2026-11-27, reused UKCG-39; SA108 read 2026-11-30, 2025/26 fields only |
| Temporary non-residence periods/gains/distributions | https://www.legislation.gov.uk/ukpga/2013/29/schedule/45/paragraph/110 ; https://www.legislation.gov.uk/ukpga/2013/29/schedule/45/paragraph/111 ; https://www.legislation.gov.uk/ukpga/1992/12/section/1M ; https://www.gov.uk/hmrc-internal-manuals/residence-and-fig-regime-manual/rfig21600 ; https://www.legislation.gov.uk/ukpga/2026/11/schedule/3 | 2026-11-30; unchanged completed uk-to-uae-relocation-tax proof reused |
| Ordinary filing/payment dates | https://www.legislation.gov.uk/ukpga/1970/9/section/8 ; https://www.legislation.gov.uk/ukpga/1970/9/section/59B ; https://www.gov.uk/self-assessment-tax-returns/deadlines | 2026-11-26; reused uk-income-tax-sa100/uk-rental-sa105/uk-non-dom; late-notice branches held |
| Penalty baselines and MTD distinction | https://www.gov.uk/self-assessment-tax-returns/penalties ; https://www.legislation.gov.uk/ukpga/2009/10/schedule/55 ; https://www.legislation.gov.uk/ukpga/2009/10/schedule/55/paragraph/4/data.xml ; https://www.legislation.gov.uk/ukpga/2009/10/schedule/55/paragraph/5/data.xml ; https://www.legislation.gov.uk/ukpga/2009/10/schedule/55/paragraph/6/data.xml | 2026-11-30; actual exceptional penalty/MTD outputs held |
| Current/overdue-period HMRC interest | https://www.gov.uk/government/publications/rates-and-allowances-hmrc-interest-rates-for-late-and-early-payments/rates-and-allowances-hmrc-interest-rates | 2026-11-30; confirms existing uk-dividends/uk-non-dom proof |

Not yet confirmed: no affected final filing field, foreign/treaty credit, specialist intermediary classification, mixed-use rebasing, pension-charge, MTD or disputed-penalty outcome may be used without the evidence identified above. Check this point with one of our partner accountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `uk-non-resident-sa109` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/uk-non-resident-sa109. If neither is available, confirm every figure against the official source pages cited above before relying on it.
