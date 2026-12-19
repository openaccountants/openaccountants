---
name: dk-capital-gains
description: "Danish capital gains for individuals, income year 2026. Covers share gains and dividends as share income (27% up to DKK 79,400, 42% above; DKK 158,800 for married couples living together), the average-cost method, listed and unlisted share losses and the 1 July purchase-reporting condition, investment funds and ETFs (mark-to-market lagerbeskatning for investment companies, realisation for minimum-tax funds), the aktiesparekonto at 17% with the DKK 174,200 deposit ceiling, bonds and currency gains with the DKK 2,000 threshold, property gains and the parcelhusreglen (house land-area test: 1,400 m2), property losses, holiday homes, cooperative flats, crypto routing, exit tax on shares and return fields. Trigger on: Denmark capital gains, aktieindkomst, aktieavance, sell shares Denmark, ETF Denmark lager, aktiesparekonto, parcelhusreglen, sell house Denmark tax, Danish crypto tax. Out of scope: companies (dk-corporate-tax), self-employed business income (dk-income-tax), moving in or out of"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/dk-capital-gains"
  jurisdiction: "DK"
  tax_year: "2026"
  last_updated: "2026-12-05"
---

# Denmark capital gains: individual investors and home sales, 2026

Tax year: 2026 (calendar income year).

## Who this applies to

This skill is for an individual fully liable to Danish tax who sells or holds shares, funds, ETFs, bonds, crypto or property privately, outside a pension scheme. It works out the gain or loss for each asset, puts it in the right income category, applies the loss rules and names the return field.

Danish gains do not share one rate. Sort each item first:

- **Share income (aktieindkomst):** gains and dividends on shares, share-based funds and share-based investment companies. Taxed at 27% and 42% (Personskatteloven § 8 a, as amended by lov nr. 1691 of 30 December 2024).
- **Capital income (kapitalindkomst):** taxable property gains, bond and currency gains, bond-based funds and bond-based investment companies. Taxed with the taxpayer's other income under the ordinary rates in dk-income-tax.
- **Personal income:** private crypto gains (SKAT practice).
- **Separate 17% tax:** returns inside an aktiesparekonto, outside both share income and the annual return.

Out of scope: companies (dk-corporate-tax), business assets and depreciated property, trading as a business, employee shares and options, derivatives, pension wrappers, gifts and inheritance, reorganisations, and the detailed rules for arrival and departure (dk-cross-border). Refer these.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Share income up to the band | 27% on the first DKK 79,400 | 2026 | https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-af-aktier |
| Share income above the band | 42% | 2026 | https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-af-aktier |
| Band for spouses married and living together at year end | DKK 158,800 combined | 2026 | https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-af-aktier |
| Statutory base of the band (indexed each year) | DKK 57,800 at 2010 level for 2026 (DKK 51,500 for 2025; DKK 63,400 from 2027) | 2026 | https://www.retsinformation.dk/eli/lta/2024/1691 (§ 4, amending PSL § 8 a) |
| Aktiesparekonto tax on the return | 17% | 2026 | https://www.retsinformation.dk/eli/lta/2025/281 (§ 14) |
| Aktiesparekonto deposit ceiling (net deposits) | DKK 174,200 | 2026 | https://skat.dk/borger/aktier-og-andre-vaerdipapirer/aktiesparekonto |
| Charge on unlawful excess deposits | 3% p.a. on actual excess; tax-payment deposits and the statutory net-deposit measurement must be applied | 2026 | https://www.retsinformation.dk/eli/lta/2025/281 |
| Bond, debt and currency gains: threshold for individuals | Whole eligible combined net amount only if its absolute yearly total exceeds DKK 2,000; asset/loss/reporting conditions apply | 2026 | https://www.retsinformation.dk/eli/lta/2025/1176 (KGL §§ 14, 23) |
| Home exemption land-area test for one- and two-family houses | Under 1,400 m2; statutory subdivision/value-loss alternatives, qualifying residential use and exceptions apply. Ordinary owner-occupied flats do not inherit this house land-area test. | 2026 | https://www.retsinformation.dk/eli/lta/2019/132 (EBL § 8) |
| Property cost: annual addition | DKK 10,000 a year owned (not the sale year, unless bought and sold in the same year) | 2026 | https://www.retsinformation.dk/eli/lta/2019/132 (EBL § 5) |
| Property improvements added to cost | Eligible amount above DKK 10,000 per calendar year; coowner/partial-sale apportionment and deduction/subsidy exclusions apply | 2026 | https://www.retsinformation.dk/eli/lta/2019/132 (EBL § 5, stk. 2) |
| Exit tax on shares: holding threshold | DKK 100,000 or more; § 38 tax-history and succession/employee-share/negative-cost exceptions apply | 2026 | https://www.retsinformation.dk/eli/lta/2026/849 (ABL § 38) |
| Ordinary speculative private crypto | Gains: personal income without AM-bidrag; losses: separate deduction. Compute actual 2026 tax under dk-income-tax; the authority page's illustrative 53%/26% is not a taxpayer-specific 2026 tax calculation. | 2026 | https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-paa-krypto-kend-reglerne-saa-du-undgaar-et-skattesmaek/beregn-og-oplys-gevinst-og-tab-paa-krypto |

The 2025 band was DKK 67,500 (DKK 135,000 for couples). The 2025 aktiesparekonto ceiling was DKK 166,200.

## The taxable base

### Shares

Ordinary shares are taxed when sold (realisation principle, Aktieavancebeskatningsloven § 23). Gain is sale proceeds less the average cost of the shares sold (§ 26). Pool every share in the same company across all Danish and foreign accounts. Adjust for splits and other corporate actions. Do not use a broker's first-in cost. Remove tax-exempt legacy holdings from the pool before calculating; mixed pre-reform holdings need the transitional rules.

"Admitted to trading" means a regulated market or a multilateral trading facility. Check the share's actual status for each year of ownership, not the broker's label. A share that was admitted at any time while owned keeps the admitted-share loss rules.

Dividends and gains are added together as share income. For couples married and living together at year end the band doubles. Unmarried partners and spouses living apart each use their own DKK 79,400.

### Share losses

- **Admitted shares (ABL § 13 A):** eligible losses offset share-income dividends/gains from admitted ordinary shares, admitted share-based investment companies and the specified legacy-share dividends. Use the taxpayer's own eligible income first; transfer excess against a spouse's eligible net income only when cohabiting at year end, then carry forward in the required order. They do not offset salary. Shares admitted at any time in the ownership period remain in this loss regime. [ABL §§ 13–14](https://www.retsinformation.dk/eli/lta/2026/849)
- **Purchase reporting:** ordinarily SKAT must receive the identity, quantity, acquisition date and acquisition cost by the following 1 July, with the statutory weekend/holiday rule. Verify receipts, including Danish-bank reports; foreign custody normally requires the investor's own submission. A foreign dealer reporting by agreement uses the authority's stated 20 January deadline, moved to Monday if it is a weekend. Qualifying obliged reporters may subsequently correct or supplement reports, and the statute also protects demonstrated incorrect reports: a missed investor deadline is not an unconditional permanent-loss rule. No discretionary dispensation or ordinary reopening substitutes for satisfying the applicable reporting condition. [ABL § 14](https://www.retsinformation.dk/eli/lta/2026/849), [reporting conditions and exact channels](https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-af-aktier/betingelser-for-fradrag-for-tab-paa-aktier-og-investeringsbeviser)
- **Special reporting dates:** gifts ordinarily use 1 July after transfer; an estate distribution can use the estate-inventory submission date when that inventory is submitted after the ordinary deadline. An arrival holding or a newly admitted share has its own § 14(3)–(4) reporting route. Pre-July-2012 purchases use the authority's dated transition table, including its pre-2010 holding-report alternative; do not apply today's purchase deadline retrospectively. Keep evidence that an actual loss was reported in the loss year where required to preserve carry-forward from 2015 onward. [ABL § 14(3)–(5)](https://www.retsinformation.dk/eli/lta/2026/849), [transition and loss-year reporting table](https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-af-aktier/betingelser-for-fradrag-for-tab-paa-aktier-og-investeringsbeviser)
- **Unlisted ordinary shares:** first offset losses against the taxpayer's other share income; a cohabiting year-end spouse's positive share income absorbs the negative share income before a negative tax value is calculated. Apply PSL § 8 a(5)–(6), including its doubled band for the remaining married-couple negative amount, own/spouse tax offsets and ordered carry-forward. Keep this tax-value balance separate from restricted admitted-share loss balances. [PSL § 8 a](https://www.retsinformation.dk/eli/lta/2021/1284), [current share guidance](https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-af-aktier)
- **Funds:** share-based minimum-tax and other accumulating association units use the specified admitted-share ring-fence. Share-based investment-company losses instead enter share income under § 19 B, but both share- and bond-based investment-company losses require § 19 D purchase reporting, with its reporter, arrival and estate exceptions. A non-ring-fenced loss is not automatically an unconditional deduction. [ABL §§ 19 B–22](https://www.retsinformation.dk/eli/lta/2026/849)

### Funds and ETFs (lagerbeskatning)

Get the fund's Danish classification for the year before calculating:

- **Investment company (investeringsselskab, ABL § 19):** taxed every year on the change in value, sold or not (lagerprincippet). Gain = closing value less opening value; use cost for units bought in the year and proceeds for units sold in the year. Verify that the vehicle falls within § 19, including its exclusions. Share-based status under § 19 B requires notification to Skattestyrelsen and the statutory asset test: at least 50% on average in each calendar year in qualifying share securities, with the remainder in securities, applying the look-through and underlying-asset rules. Check SKAT's list for the relevant year alongside the actual notification, asset and reporting status; failure to notify or loss of the qualifying status brings the company within the bond-based § 19 C rules. Share-based returns are share income; bond-based returns are capital income. Most foreign ETFs fall within the investment-company regime; never assume.
- **Minimum-tax investment institution (udloddende):** taxed on sale with the average method. Share-based: share income. Bond-based: capital income, inside the DKK 2,000 test below.
- **Accumulating Danish association that is not an investment company:** taxed on sale, share income.

Use the individual's applicable tax year. Under ABL § 23(8), where the individual's income year differs from the calendar year and the shares are either not admitted to a regulated market or multilateral trading facility, or not registered in a securities depository, calculate closing less opening value for the calendar year. Substitute acquisition cost for the opening value of units acquired during that calendar year and disposal proceeds for the closing value of units disposed of during it; exclude proceeds taxable under LL § 16 B(1). Value investment-company units at market price, but use the statutory § 19(1), no. 2 repurchase value if market price cannot be established or is lower than that repurchase value. Do not use the investment company's accounting year solely because a unit is unlisted: the older authority description of an issuer-year method does not replace the operative statutory text. A status change or a valid mark-to-market election on listed bonds can also change the minimum-tax-fund method; apply §§ 23–24 before calculating. [ABL §§ 23–24](https://www.retsinformation.dk/eli/lta/2026/849)

### Aktiesparekonto

Only an individual fully liable under KSL § 1 and not treaty-resident abroad can open an aktiesparekonto. One owner and one tax-valid account are permitted; an actual authority decision can exceptionally validate a later account. Verify the institution and actual account agreement under ASK § 3, including qualifying registered foreign EU/EEA providers. An ordinary foreign savings account does not become a Danish aktiesparekonto merely through its label. [ASK §§ 1–5](https://www.retsinformation.dk/eli/lta/2025/281)

For the fully taxable period, the bank calculates the base as closing assets minus opening assets, minus deposits plus withdrawals, with the statutory tax-payment/refund adjustments; it charges 17%. The return is excluded from ordinary taxable/share income under § 19, and the bank reports/pays the account tax under §§ 20–21. A negative tax is used in the earliest eligible periods and carried forward; closing the account loses unused negative tax, while a qualifying transfer to another institution continues the original account and its negative-tax balance. [ASK §§ 11–21](https://www.retsinformation.dk/eli/lta/2025/281), [account guidance](https://skat.dk/borger/aktier-og-andre-vaerdipapirer/aktiesparekonto)

The 2026 ceiling is DKK 174,200, measured using the 31 December 2025 total account value plus 2026 net deposits. A spouse's unused room cannot be transferred. A withdrawal does not create deposit room while that measured value remains above the ceiling; only the part bringing it below the ceiling can be replaced. Deposits specifically for account tax are allowed above the ceiling in the year that tax falls due. Withdraw an excess promptly; the excess is subject to 3% p.a., not a charge merely because investments appreciated above the ceiling. [ASK § 9](https://www.retsinformation.dk/eli/lta/2025/281), [dated ceiling table and boundary examples](https://skat.dk/borger/aktier-og-andre-vaerdipapirer/aktiesparekonto)

Admitted eligible shares and qualifying ABL §§ 20(2)/21 or negotiable § 19 B units may be held, subject to ASK § 5 exclusions (including main-shareholder/trading interests, bond-based funds and convertibles) and its corporate-action rule. Distinguish an asset never eligible for entry from an initially eligible asset that later changes status: § 6 prescribes its deemed-distribution date. Refer an actual ineligible asset, corporate action or move abroad for the complete account treatment before an output. [ASK §§ 5–6 and 16–17](https://www.retsinformation.dk/eli/lta/2025/281)

### Bonds, debt and currency (Kursgevinstloven)

For ordinary private claims, KGL § 14 and foreign-currency debt under § 23 feed capital income. Combine the eligible yearly net amounts with bond-based minimum-tax-fund gains/losses: only an absolute net total above DKK 2,000 counts, and then the whole eligible amount counts. This is a threshold, separately for each spouse, not an allowance. Bond-based investment-company amounts sit outside that threshold. [KGL §§ 14 and 23](https://www.retsinformation.dk/eli/lta/2025/1176), [ABL §§ 19 C and 22](https://www.retsinformation.dk/eli/lta/2026/849)

For claims use proceeds/redemption less acquisition value; for debt use its value when incurred less the value on discharge, applying partial repayments and actual currency values. Realisation is the ordinary method; a valid KGL § 25(2) mark-to-market election applies collectively to its specified population and cannot be reversed without permission. Same-code/same-terms private claims use § 26(5) FIFO. Do not substitute the ordinary-share average-cost method. Losses on claims against specified relatives or controlled companies are restricted, as are treaty-exempt claims; admitted-bond losses also require the § 15 purchase-reporting condition and its exceptions. Older pre-27-January-2010 holdings, related-party FX components, debt relief, structured products and financial contracts require their specific rules before use. Check those points with one of our partner accountants. [KGL §§ 12–26](https://www.retsinformation.dk/eli/lta/2025/1176)

### Crypto

First establish the asset and acquisition purpose. SKAT ordinarily treats private crypto trading as speculation, with an actual overall assessment in doubtful cases. For ordinary speculative disposals, keep gains and losses separate; gains are personal income without AM-bidrag and losses use their separate deduction. Compute the actual 2026 tax using dk-income-tax; do not turn the general authority page's 53%/26% illustrations into an individual tax cap or fixed tax saving. Use FIFO for each same-type holding across exchanges and wallets; exchanging one type for another is a disposal of the type given up. Direct acquisition/disposal costs belong to that trade; transfers between own wallets and general tax-report expenses are not the same trade costs. [SKAT crypto computation guidance](https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-paa-krypto-kend-reglerne-saa-du-undgaar-et-skattesmaek/beregn-og-oplys-gevinst-og-tab-paa-krypto)

The authority permits netting only for its narrow single-purchase/same-type/no-intervening-purchase sequence of disposals within the same income year; do not net unrelated trades or different types. Report gains in field 20 and losses in field 58, using the actual ordinary-return versus information-return deadline. Do not apply a proposal as operative law. Staking, mining, stablecoins, NFTs and disputed non-speculative holdings need their own legal classification: check these points with one of our partner accountants. [same official instructions and exception](https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-paa-krypto-kend-reglerne-saa-du-undgaar-et-skattesmaek/beregn-og-oplys-gevinst-og-tab-paa-krypto)

### Property (Ejendomsavancebeskatningsloven)

**Parcelhusreglen (EBL § 8).** A gain on a one- or two-family house or owner-occupied flat is exempt only if it was a real home for the owner or household during ownership while the exemption conditions held. For a one- or two-family house, the total land must ordinarily be under 1,400 m2; that house land-area test is not automatically imposed on an owner-occupied flat. With 1,400 m2 or more it is still exempt if the municipality confirms the land cannot be subdivided for separate building, or a Vurderingsstyrelsen statement shows subdivision would cut the value of the rest by more than 20%. A loss on an exempt sale is not deductible. The same Danish conditions apply to a home abroad.

The gain is taxable where the home was bought to resell at a profit, nobody in the household ever lived there (such as a pure rental), or it is business property. A property with more than two independent dwellings cannot be sold exempt as a whole. After a two-family house is split into flats, only the flat lived in after the split qualifies. Where separately saleable parcels are not legally joined, only the home parcel can qualify; a vacant building plot does not. A small farm valued as a one-family house can qualify.

Home with a business in it (such as a clinic or salon): a sale on or after 1 July 2025 is normally exempt if the property is valued as an owner-occupied home at the sale date and the residence and area tests are met. This follows lov nr. 562 of 27 May 2025 § 6, in force 1 July 2025, which made the property valuation category at the sale date decide whether EBL § 9 applies; an owner whose property was under the old § 9 and is now valued as an owner-occupied home can elect § 9 treatment only if its statutory conditions hold, including no reassessment resulting from owner-initiated changes (EBL § 9(8)). For a sale before 1 July 2025, the older test applies: it must look like a one-family house, and the home part must be at least 50% of value and 50% of area.

Holiday homes qualify only if the owner or household used them privately during part or all of the ownership period while the property met the exemption conditions. The land must be under 1,400 m2 unless the same subdivision exceptions apply; purely let-out holiday homes are taxable. For a cooperative flat (andelsbolig), ABL § 15 and EBL § 8(4) exempt gain and loss when the qualifying residential-use conditions hold; the land-area alternatives apply if a specific plot belongs to the flat. If the ordinary cooperative membership interest is taxable, the authority directs the gain/loss to capital income in field 39, not ordinary share-income field 67. [cooperative-flat instructions](https://skat.dk/borger/bolig-og-ejendomme/salg-af-bolig/salg-af-andelsbolig)

**Taxable property gain.** Use the year of the binding sale agreement. Convert both acquisition and disposal consideration to cash-equivalent values under EBL § 4(2) and (4), including where consideration is noncash or financed: add the cash element to the market value of the relevant debt at acquisition or disposal, applying § 4(4)'s special valuation for qualifying older non-callable loans. Then compute proceeds less sale costs, minus adjusted cost: purchase price plus purchase costs, plus DKK 10,000 for the purchase year and each later calendar year owned except the sale year (one addition if bought and sold in the same year; pro rata for part-owners), plus maintenance and improvement spend above DKK 10,000 in each calendar year (EBL § 5). Exclude costs that were deductible or immediately deducted/depreciated, tax-free-funded expenditure and the other § 5 exclusions; do not rely only on whether a deduction was actually claimed. Apply the coowner/partial-sale thresholds and costs, rather than an automatic full DKK 10,000 threshold per coowner. The gain is capital income. Use property losses against the taxpayer's eligible property gains in the required year order, then the qualifying year-end cohabiting spouse route. EBL § 6(6) separately permits its qualifying later partial-sale losses against the stated earlier partial-sale gain; check this special branch before treating every loss as forward-only. Exempt-property losses are not deductible. [EBL §§ 4–6 and 8](https://www.retsinformation.dk/eli/lta/2019/132)

## Deadlines and filing

- **Annual return:** the SKL § 10(1) annual-assessment population has a statutory 1 May following-year deadline; the § 10(2)/§ 11 information-return populations have 1 July. Under § 13, a deadline on or the day before a weekend/public holiday moves to the first following weekday at 09:00. Thus do not treat Saturday 1 May 2027 as an unadjusted filing date. Apply the actual return population and any granted/published extension; use dk-income-tax for the full method. [SKL §§ 10–14](https://www.retsinformation.dk/eli/lta/2024/12)
- **Share fields:** listed shares in Danish custody and Danish listed shares abroad: field 66 (often prefilled). Foreign listed shares abroad: 454, own calculation. Danish unlisted shares: 67. Foreign unlisted shares: 451. Foreign custody also needs the year-end value in DKK.
- **Fund fields:** share-based minimum-tax fund: 66 (foreign 454). Bond-based minimum-tax fund: 30 (foreign 434). Share-based investment company: 345 (foreign 375). Bond-based investment company: 38 (foreign 422).
- **Property:** Danish taxable gain field 39; loss field 84; foreign property gain 425 with eligible foreign tax in 495K. Update the preliminary assessment after a sale.
- **Crypto:** gains 20, losses 58.
- **Purchase reporting for loss relief:** 1 July of the year after purchase (see above).
- **Aktiesparekonto:** nothing to file; the bank pays the 17% tax.
- **Corrections:** the 2025 return can be changed until 1 May 2029 and the 2024 return until 1 May 2028. After the ordinary period, establish an actual SFL § 27 ground and its six-month knowledge-based request limit, including any applicable statutory exception; forgetting a deduction is not itself a qualifying ground. [SFL §§ 26–27](https://www.retsinformation.dk/eli/lta/2025/1228)

## Penalties and interest

- A missed applicable purchase-reporting condition can deny loss relief. Apply the statutory reporter-correction, incorrect-report, estate, arrival, newly-admitted and historical exceptions before concluding that relief is lost; a late ordinary reopening request is not a substitute. [ABL §§ 14 and 19 D](https://www.retsinformation.dk/eli/lta/2026/849)
- For the ordinary timely-assessment branch, residual tax (restskat) carries its applicable surcharge and the balance outside the indexed carry-forward amount is ordinarily collected in three August–October instalments; actual assessment-date/population exceptions apply. The figures and the late-filing rules sit in dk-income-tax; use those.
- Aktiesparekonto over-deposits: 3% a year on the excess until withdrawn.
- Suspected incorrect reporting or criminal sanctions: check this point with one of our partner accountants before giving a penalty conclusion.

## Cross-border points

- **Exit tax on shares (ABL § 38):** when Danish taxing rights over the shares end, other than by death, apply deemed realisation only after § 38's scope/history tests. The ordinary DKK 100,000 holding threshold and seven taxable years within the preceding ten have specified employee-share, negative-cost and succession/spousal exceptions. Deferral is conditional on timely information/inventory and, where required, security; it is not automatic. See dk-cross-border for the method.
- **Arrival:** shares held on becoming Danish taxable must be reported before 1 July of the year after liability starts to keep listed-share loss relief.
- **Foreign brokers and dividends:** foreign custody is the taxpayer's own calculation. Reconcile gross dividends and foreign tax separately; credit for foreign tax is not automatically everything the broker withheld.
- **Foreign homes:** Danish parcelhus conditions decide the Danish exemption, whatever the other country does.

## Worked examples

These preserve the original stipulated financial inputs. Before applying either result to a taxpayer, establish the relevant eligibility, reporting and basis conditions above. In the rental-flat case, the DKK 310,000 result depends on the stated improvement being eligible for capitalisation and not excluded by deduction, subsidy, depreciation, ownership or other basis rules; the fictional arithmetic does not establish those missing real-world facts.


**Example 1: single investor with DKK 100,000 share income.** A single person sells listed shares in Danish custody for a gain of DKK 85,000 and receives DKK 15,000 of dividends. Share income is DKK 100,000. The first DKK 79,400 is taxed at 27% (DKK 21,438). The remaining DKK 20,600 is taxed at 42% (DKK 8,652). Share-income tax is DKK 30,090, before credit for dividend tax withheld. If the person were married and living with a spouse with no share income at year end, the couple's band would be DKK 158,800 and all DKK 100,000 would be taxed at 27% (DKK 27,000).

```oa-check
name: Single investor, share income DKK 100,000 (2026 band)
inputs:
  gains: 85000
  dividends: 15000
  band: 79400
  couple_band: 158800
steps:
  - share_income: gains + dividends
  - low: min(share_income, band) * 0.27
  - high: max(share_income - band, 0) * 0.42
  - tax_single: low + high
  - tax_couple: min(share_income, couple_band) * 0.27 + max(share_income - couple_band, 0) * 0.42
expected:
  share_income: 100000
  low: 21438.00
  high: 8652.00
  tax_single: 30090.00
  tax_couple: 27000.00
```

**Example 2: rental flat sold in the year (sale-year addition excluded).** A person bought a flat in January 2024 for DKK 1,500,000 plus DKK 50,000 purchase costs and let it out; nobody in the household lived there, so the parcelhusreglen does not apply. In 2025 they spent DKK 30,000 on improvements. They sell in 2026 for DKK 2,000,000 with DKK 100,000 sale costs. The annual addition is given for 2024 and 2025 but not 2026, the sale year: DKK 20,000. Only the 2025 spend above DKK 10,000 counts: DKK 20,000. Adjusted cost is DKK 1,590,000. Net proceeds are DKK 1,900,000. The taxable gain is DKK 310,000, capital income for field 39. It is taxed with the person's other income, not at the share rates.

```oa-check
name: Rental flat, bought 2024, sold 2026 (EBL section 5)
inputs:
  price: 2000000
  sale_costs: 100000
  purchase: 1500000
  purchase_costs: 50000
  years_with_addition: 2
  improvements_2025: 30000
steps:
  - net_proceeds: price - sale_costs
  - additions: years_with_addition * 10000
  - improvements_counted: max(improvements_2025 - 10000, 0)
  - adjusted_cost: purchase + purchase_costs + additions + improvements_counted
  - gain: net_proceeds - adjusted_cost
expected:
  net_proceeds: 1900000
  additions: 20000
  improvements_counted: 20000
  adjusted_cost: 1590000
  gain: 310000
```

## Ask the client first

1. Were you fully liable to Danish tax all year, and are you married and living with your spouse on 31 December?
2. For each holding: what is it (share, fund, ETF, bond, crypto), is it admitted to trading, where is it held, and is it in an aktiesparekonto?
3. For any fund or ETF: is it on SKAT's list of share-based investment companies for 2026?
4. For loss-making listed shares bought through a foreign broker: did SKAT receive the purchase details by 1 July of the following year? Do you have proof?
5. For a property: did you or your household ever live there, what is the land area, what did it cost with costs and improvements by year, and when was the sale agreement signed?
6. Are you planning to leave Denmark, and is your share holding worth DKK 100,000 or more?

## Sources

Read 5 December 2026 in RAM or the publisher's normal browser unless marked as completed 4 December evidence reused on 5 December. Only the stated portions were qualified; no raw source files were saved. An asset's actual classification and future portal edition must still match the taxpayer's facts and filing year.

| Source | URL | Read on |
|---|---|---|
| Aktieavancebeskatningsloven LBK 849/2026: identity, amendment metadata and §§ 1, 5, 7, 12–15, 19–26, 37–39 B and 44–46; ordinary investor branches only | https://www.retsinformation.dk/eli/lta/2026/849 | 2026-12-05 |
| Personskatteloven LBK 1284/2021: selected §§ 4–4 a and 8 a with completed reform chain; reused current personal-tax computation, not an unamended-consolidation claim | https://www.retsinformation.dk/eli/lta/2021/1284 | 2026-12-04, reused 2026-12-05 |
| LOV 1691/2024 § 4 and § 9(1)–(2): enacted share-income bases and application | https://www.retsinformation.dk/eli/lta/2024/1691 | 2026-12-04, reused 2026-12-05 |
| Ministry indexed table: 2025/2026 share bands, column identity and rounding note; no unrelated allowance certification | https://svmn.dk/tal-og-metode/satser/regulering-af-beloebsgraenser/beloebsgraenser-i-skattelovgivningen-der-reguleres-efter-personskattelovens-20-2025-2026 | 2026-12-04, reused 2026-12-05 |
| Kursgevinstloven LBK 1176/2025: identity and selected ordinary §§ 12–15, 17–18, 20–26; historical, debt-relief and structured-contract positions not cleared | https://www.retsinformation.dk/eli/lta/2025/1176 | 2026-12-05 |
| Ejendomsavancebeskatningsloven LBK 132/2019: identity/later-amendment list and §§ 4–6 and 8–9; later amendments below, not a whole-law currentness certificate | https://www.retsinformation.dk/eli/lta/2019/132 | 2026-12-05 |
| LOV 1578/2019 § 1: seller-mortgage special regime screened, not adopted for ordinary private rental sale | https://www.retsinformation.dk/eli/lta/2019/1578 | 2026-12-05 |
| LOV 1580/2019 § 2: EBL § 9 cross-reference correction | https://www.retsinformation.dk/eli/lta/2019/1580 | 2026-12-05 |
| LOV 369/2025 § 5: gift/estate valuation branch screened; gifts/inheritance remain referred | https://www.retsinformation.dk/eli/lta/2025/369 | 2026-12-05 |
| LOV 562/2025 § 6 and § 17: mixed-use owner-home status/election and commencement | https://www.retsinformation.dk/eli/lta/2025/562 | 2026-12-05 |
| LOV 615/2026 § 7 and § 16: property-category amendments apply from 2027; not imported into a 2026 disposal | https://www.retsinformation.dk/eli/lta/2026/615 | 2026-12-05 |
| Aktiesparekontoloven LBK 281/2025: identity, §§ 1–6, 9–22, ordinary fully-taxable-account conditions | https://www.retsinformation.dk/eli/lta/2025/281 | 2026-12-05 |
| SKAT shares: complete rates, loss/reporting and return-field guidance; dated 2026 versus 2027 bands distinguished | https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-af-aktier | 2026-12-05 |
| SKAT aktiesparekonto: complete ceiling, deposit/withdrawal, asset and loss/transfer guidance | https://skat.dk/borger/aktier-og-andre-vaerdipapirer/aktiesparekonto | 2026-12-05 |
| SKAT investment-fund guidance: complete classification/method/fields; issuer-year text qualified against operative ABL § 23 | https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-af-investeringsbeviser-udstedt-af-investeringsforeninger-og-investeringsselskaber | 2026-12-05 |
| SKAT owner-home sale: complete selected residence/status, cost, field and filing sections | https://skat.dk/borger/bolig-og-ejendomme/salg-af-bolig/salg-af-ejerbolig | 2026-12-05 |
| SKAT ordinary speculative-crypto computation: complete text, exception, costs and fields; illustrative tax percentages not adopted as a 2026 taxpayer calculation | https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-paa-krypto-kend-reglerne-saa-du-undgaar-et-skattesmaek/beregn-og-oplys-gevinst-og-tab-paa-krypto | 2026-12-05 |
| SKAT purchase reporting: complete dates/transition table, required data, reporter corrections, estate and loss-year reporting | https://skat.dk/borger/aktier-og-andre-vaerdipapirer/skat-af-aktier/betingelser-for-fradrag-for-tab-paa-aktier-og-investeringsbeviser | 2026-12-05 |
| SKAT IFPA: 2026 list existence, whole-year scope and publication identity only; no actual fund/ISIN or downloadable list rows classified | https://skat.dk/erhverv/ekapital/vaerdipapirer/beviser-og-aktier-i-investeringsforeninger-og-selskaber-ifpa | 2026-12-05 |
| SKAT holiday-home sale: complete residential-use/area and reporting sections | https://skat.dk/borger/bolig-og-ejendomme/salg-af-bolig/salg-af-sommerhus | 2026-12-05 |
| SKAT cooperative-flat sale: complete exemption and taxable capital-income field 39 instructions | https://skat.dk/borger/bolig-og-ejendomme/salg-af-bolig/salg-af-andelsbolig | 2026-12-05 |
| SKAT foreign-home sale: complete exemption, currency-cost and fields 425/495K/84 instructions; no treaty-specific credit entitlement awarded | https://skat.dk/borger/bolig-og-ejendomme/salg-af-bolig/salg-af-bolig-i-udlandet | 2026-12-05 |
| SKAT correcting old returns: complete ordinary dates, procedure and extraordinary grounds/knowledge deadline | https://skat.dk/borger/aarsopgoerelse/se-og-ret-dine-gamle-aarsopgoerelser | 2026-12-05 |
| SKL LBK 12/2024 selected §§ 10–14 with actual completed population/application reading | https://www.retsinformation.dk/eli/lta/2024/12 | 2026-12-04, reused 2026-12-05 |
| SFL LBK 1228/2025 selected §§ 26–27; ordinary reopening and extraordinary knowledge limit, no generic dispensation. Later LOV 1779/2025 § 3 and LOV 615/2026 § 13 were screened and amend separate valuation provisions | https://www.retsinformation.dk/eli/lta/2025/1228 | 2026-12-05 |
| LOV 1779/2025 selected §§ 3, 6 and 7: valuation and earlier-amendment commencement screen, no change to the adopted ordinary reopening or mixed-use-sale clauses | https://www.retsinformation.dk/eli/lta/2025/1779 | 2026-12-05 |

Not yet confirmed: actual taxpayer facts, fund/ISIN eligibility, broker/bank data, applicable foreign-tax treaty limits and future filing-portal editions. Pre-July-2025 mixed-use sales retain only the authority's historical 50%-value/area screen; the full historical legal/assessment chain is not cleared for an actual amended filing: check that point with one of our partner accountants. Pre-2010 bonds, gifts/inheritance, derivatives, complex corporate actions, non-speculative/special crypto and actual account status changes require their specific specialist treatment. The ordinary current methods above must not be used to bypass an applicable unresolved special branch. Current residual-tax computations remain in dk-income-tax rather than being copied here.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-05. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `dk-capital-gains` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/dk-capital-gains. If neither is available, confirm every figure against the official source pages cited above before relying on it.
