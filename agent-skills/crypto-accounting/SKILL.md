---
name: crypto-accounting
description: "How to build a defensible cryptoasset transaction ledger for UK individual clients in tax year 2026/27, before any Capital Gains Tax or income tax computation. Covers collecting exchange and wallet data, the record HMRC expects for each transaction, stripping out transfers between the client's own wallets, crypto-to-crypto swaps as disposals, the same-day, 30-day and section 104 matching order, consistent sterling valuation, reconciling units to balances, how long to keep records, and what the Cryptoasset Reporting Framework means from 1 January 2026. The tax computation itself is in uk-crypto-tax."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/crypto-accounting"
  jurisdiction: "GB"
  tax_year: "2026"
  last_updated: "2026-11-30"
---

# Crypto Accounting in United Kingdom: Bookkeeping and Record-Keeping for Crypto Transactions, how I do it

This Guide covers what a UK-based accountant needs to build and maintain a defensible transaction record for a client's cryptoasset activity, ahead of any CGT or income tax computation, for tax year 2026/27 (6 April 2026 to 5 April 2027). HMRC CRYPTO10400 puts transaction-record responsibility on the individual because exchange histories can be short-lived or unavailable. The ledger supports the later computation; a reconciled file alone does not establish the tax treatment.

## Scope

This applies to accountants building or reviewing the underlying transaction ledger for individual clients holding, trading, or earning cryptoassets: the data layer that CGT (SA108) and income tax computations are built on top of.

The matching and CGT illustrations below concern fungible personal-investment tokens held by the same beneficial owner in the same capacity. Establish residence and any treaty status before applying the 30-day rule. Do not assume that every activity is an investment or apply these pools to separately identifiable NFTs.

The full tax computation (disposal gains, staking and mining income, DeFi classification) remains in `uk-crypto-tax`. Corporate crypto accounting under UK GAAP or IFRS is outside this individual ledger method; no standard-specific accounting treatment is supplied here.

Clients whose exchange history spans defunct or unregulated offshore platforms with no exportable data, or whose wallet activity cannot be reconciled to any fiat on or off-ramp, are flagged for a specialist crypto forensic review before a normal bookkeeping build (see When to refuse or refer).

## Ask the client first

- Which exchanges, brokers and wallets have they used, going back to their very first crypto transaction, not just the ones they use now?
- Can they export full transaction history (CSV or API) from each platform, including deposits, withdrawals, trades and any staking or rewards activity, rather than a current balance snapshot?
- Do they hold assets in self-custodied (hot or cold) wallets, and can they give the public wallet addresses so activity can be cross-checked against the blockchain?
- Have they used any platform that has since closed, been hacked, or stopped serving UK customers? These are the gaps to plug first, while any trace of the data may still exist.
- Have they made any crypto-to-crypto trades, or only fiat to crypto and back? Record swaps explicitly: exchanging one token type for another is a disposal of the token given up, even without a fiat withdrawal.
- Are they carrying on any trade, profession or business, or acting only as a non-business investor? Establish the applicable retention duty, return timing and any enquiry, as well as whether the crypto activity itself is a trade.

## The method, step by step

1. **Build the master transaction list first, before any tax classification.** Pull every exportable record from every exchange and wallet the client has ever used: deposits, withdrawals, trades, transfers between their own wallets, staking rewards, airdrops. Getting this list complete before classifying anything prevents a rebuild later; classifying as you go means redoing the file every time a missing exchange turns up.
2. **Record, for each transaction, what HMRC lists:** the type of cryptoasset, the date, whether it was bought or sold, the number of units, the value in pound sterling at the date of the transaction, and the cumulative total of the investment units held, plus bank statements and wallet addresses. A wallet download or blockchain link on its own is not enough without the sterling value at the transaction date, since that is what feeds the gain or loss computation.
3. **Identify internal transfers without deleting the records.** Retain and link both legs, addresses, transaction references and any fees. Exclude the principal from the disposal computation only where beneficial ownership of those tokens remains with the individual throughout. A familiar address or a CSV "send" label alone does not establish that. Tag supported movements as "internal transfer" and keep them in the unit reconciliation. Tokens used to pay a fee are a separate disposal; whether that service cost is deductible needs its own test, not the principal-transfer label.
4. **Mark actual disposals and relief flags separately.** Sales, exchanges for another token type, spending and gifts can be disposals. An ordinary investment-asset transfer between spouses/civil partners living together is a disposal at no gain/no loss under TCGA s.58, not an event to delete: preserve the transfer and tax-cost history. Special gift/charity, separation/divorce and trading-stock cases require their own treatment. Check this point with one of our partner accountants before using an unsupported relief result.
5. **Apply the matching order:** for fungible tokens of the same type, person and capacity, aggregate same-day acquisitions/disposals first; then match qualifying acquisitions in the next 30 days, earliest disposal first; then use the available section 104 pool (TCGA ss.104, 105, 106A). The 30-day rule does not apply to an acquisition made while the person is non-UK resident or UK resident but treaty non-resident. Each fungible type has its own pool; separately identifiable NFTs do not use this matching method. If a disposal is not covered by priority acquisitions and the existing pool, do not invent a negative pool or assume day 31 resolves it: the later-acquisition rule needs separate review. Check this point with one of our partner accountants.
6. **Value consistently.** Record sterling values at the transaction time and the evidence, exchange rate and methodology used. For a non-sterling transaction, establish an appropriate conversion rate. HMRC CRYPTO23000 requires reasonable care and consistent methodology, with methodology details retained; it does not prescribe one price provider for every asset/transaction. As a working-paper control, reconcile recorded fill prices or explain a defensible alternative source and any change. Keep fees distinct from gross consideration rather than forcing all swap legs/net amounts to the same number.
7. **Reconcile units to balances.** Total units held per asset in the ledger must match the units actually in the client's wallets and exchange balances at the reconciliation date. Only then hand the ledger off for the CGT or income tax computation in `uk-crypto-tax`. Do not hand off a ledger with unresolved balance mismatches.
8. **Keep the records for the applicable period** (table below), including any later statutory enquiry deadline. As a continuing evidence policy, preserve acquisition/pool-cost history while it remains needed for later disposals; do not destroy it merely because an earlier return's ordinary retention period ended.

### Rates, bands and thresholds

Tax year 2026/27 unless stated.

| Item | Rule or figure | Applies | Official source |
| --- | --- | --- | --- |
| Who must keep crypto records | The individual: exchanges may keep records only for a short period, or may no longer exist | All individuals with cryptoassets | https://www.gov.uk/hmrc-internal-manuals/cryptoassets-manual/crypto10400 |
| Record content per transaction | Type of cryptoasset; date; bought or sold; number of units; value in pound sterling at the transaction date; cumulative total held | Each transaction | same |
| What is a disposal | Sale/swap/spending/gift can be disposals; living-together spouse/civil-partner investment transfers can be no gain/no loss, not non-disposals. Principal own-wallet movements require retained beneficial ownership throughout | CGT | https://www.gov.uk/hmrc-internal-manuals/cryptoassets-manual/crypto22100 |
| Matching order | Same day, qualifying next-30-day acquisitions, then available pool; same type/person/capacity and acquisition-date residence conditions apply | CGT on fungible tokens; NFTs excluded | https://www.gov.uk/hmrc-internal-manuals/cryptoassets-manual/crypto22200 |
| Record retention, individuals (not self-employed) | HMRC ordinary guidance: at least 22 months after the tax year for an on-time return; at least 15 months after a late return. Statutory later enquiry/record duties still apply | Investors, savings, capital gains | https://www.gov.uk/keeping-your-pay-tax-records/how-long-to-keep-your-records |
| Record retention, self-employed | At least 5 years after the relevant 31 January deadline, subject to later statutory requirements; very-late returns need their own retention check | A taxpayer carrying on a trade, profession or business; not every investor | https://www.gov.uk/self-employed-records/how-long-to-keep-your-records ; https://www.legislation.gov.uk/ukpga/1970/9/section/12B |
| Cryptoasset Reporting Framework | From 1 January 2026, in-scope reporting providers collect required customer details; first calendar-2026 report due 31 May 2027 | Provider definition, nexus, reportable-user/UK-user rules and exemptions matter; not every wallet/platform with a UK customer | https://www.legislation.gov.uk/uksi/2025/744/regulation/6/made ; https://www.legislation.gov.uk/ukpga/2026/11/section/275 |
| CGT rates used in the worked cases | Ordinary 18% within available taxable basic band, 24% above; individual annual exemption GBP 3,000 if entitled and unused, after current losses | Individuals, gains from 6 April 2026 | https://www.gov.uk/capital-gains-tax/rates |

## Boundary and exception table

| Situation | Treatment |
| --- | --- |
| Transfer from an exchange to the client's own cold wallet | No principal disposal only if beneficial ownership remains throughout; retain both movement legs and fees; no pool-cost removal for that principal |
| Mixer or tumbler returning the same type of token | HMRC CRYPTO22100 distinguishes same-type return (no principal disposal) from token A exchanged for token B (disposal); assess fees separately |
| Crypto-to-crypto swap | Disposal of the token given up and an acquisition of the new type; record both quantities, appropriate sterling valuations and separate fees, rather than treating the movement as internal |
| Gift to a spouse or civil partner | Investment-asset disposal at no gain/no loss where s.58 living-together conditions apply; record date, units and transferred tax-cost history; special cases held above |
| Disposal and reacquisition within 30 days | Same-day priority first; match qualifying later acquisitions with same type/person/capacity and the residence condition before the pool |
| Exchange that has closed or purged history | Rebuild from bank statements, wallet addresses and the blockchain; if it cannot be rebuilt, refer |

### The traps

- Treating an exchange's current balance snapshot as sufficient records: an exchange may retain transaction history only briefly or cease to exist, and a client who only pulls data when asked may find the platform has already purged it.
- Missing crypto-to-crypto trades because the client only reported fiat conversions in their own summary.
- Recording an internal wallet-to-wallet transfer as a disposal, which manufactures a taxable event and a gain or loss that never happened.
- Applying the section 104 pool without first taking out same-day and 30-day matched acquisitions, corrupting the cost basis for any disposal made shortly after a new purchase.
- Letting the client's DIY spreadsheet be the only record, with no underlying export or blockchain reference to support it if HMRC opens an enquiry: the spreadsheet is a summary, not the audit trail.
- Disposing of the client's records too early. Check the taxpayer's business/non-business duty, return timing and enquiry status (table). Preserve the history needed for continuing pool costs under the evidence policy.

## Worked cases

All amounts are illustrations, not client data.

The cases assume personal investment treatment and evidenced inputs; they do not classify trading or income receipts.

**Case 1: the matching order.** A client holds a section 104 pool of 10 BTC. On 1 June 2026 she buys 2 BTC for GBP 110,000 and later that day sells 3 BTC for GBP 165,000. On 15 June 2026 she buys 1 BTC for GBP 52,000. Assume the same beneficial owner/capacity, UK residence without treaty non-residence at the later acquisition, no fees or competing matches, and an existing valid 10 BTC pool. Same-day rule first: 2 of the 3 BTC sold are matched with the 2 bought that day, proceeds 2/3 of GBP 165,000 = GBP 110,000, cost GBP 110,000, gain nil. The third BTC is matched with the 15 June purchase under the 30-day rule: proceeds GBP 55,000, cost GBP 52,000, gain GBP 3,000. The 10 BTC pool is untouched.

```oa-check
name: Same-day then 30-day matching, 3 BTC sold on 1 June 2026
inputs:
  proceeds_total: 165000
  units_sold: 3
  same_day_units: 2
  same_day_cost: 110000
  thirty_day_cost: 52000
steps:
  - proceeds_per_unit: proceeds_total / units_sold
  - same_day_gain: proceeds_per_unit * same_day_units - same_day_cost
  - thirty_day_gain: proceeds_per_unit * (units_sold - same_day_units) - thirty_day_cost
  - total_gain: same_day_gain + thirty_day_gain
expected:
  same_day_gain: 0.00
  thirty_day_gain: 3000.00
  total_gain: 3000.00
```

**Case 2 (decision): internal transfer or disposal?** The client's exchange CSV shows a "send" of 0.5 BTC worth GBP 27,500 on the day. Her section 104 pool cost averages GBP 20,000 per BTC. The receiving address is her own cold wallet (she gives the public address and it matches). Assume beneficial ownership of this same 0.5 BTC remains hers throughout, with no separate fee, reward, wrapping or rights exchange. For the incorrect-disposal counterfactual only, assume no priority matching and that all the hypothetical gain would fall at the ordinary 24% rate. Recorded wrongly as a disposal, it would show a gain of GBP 27,500 less GBP 10,000 = GBP 17,500 and, for a higher rate taxpayer with the annual exempt amount already used, CGT of GBP 4,200 at 24%. Recorded correctly, there is no disposal or CGT on that principal transfer. Decide from evidence of beneficial ownership throughout, not the CSV label or address alone. A third-party/custodial address can still hold for the same beneficial owner; an own-address interaction can change rights. Establish any actual sale, payment or gift and separate fees before classifying it.

```oa-check
name: Mislabelled internal transfer, tax overstated if booked as a disposal
inputs:
  units: 0.5
  value_on_day: 27500
  pool_cost_per_unit: 20000
  cgt_higher_rate: 0.24
steps:
  - allowable_cost: units * pool_cost_per_unit
  - wrong_gain: value_on_day - allowable_cost
  - wrong_tax: wrong_gain * cgt_higher_rate
  - correct_tax: 0
  - overstatement: wrong_tax - correct_tax
expected:
  allowable_cost: 10000.00
  wrong_gain: 17500.00
  wrong_tax: 4200.00
  overstatement: 4200.00
```

## When to refuse or refer

- Exchange history on defunct or unregulated offshore platforms with no exportable data, or wallet activity that cannot be reconciled to supporting records: preserve bank/wallet/blockchain evidence and identify the unreconstructed transactions. Do not invent costs, balances or classifications. Check this point with one of our partner accountants for specialist forensic review before treating the affected ledger as complete.
- A ledger whose units do not reconcile to wallet and exchange balances: do not hand it off for computation.
- Staking, mining, lending, DeFi or NFT classification, and the full gain/income computation: hand to `uk-crypto-tax`. If beneficial ownership, asset identity, valuation or an uncommon later-acquisition result cannot be proved, hold that outcome. Check this point with one of our partner accountants; unaffected record collection may continue.
- Company-held cryptoassets and UK GAAP or IFRS accounting: out of scope.
- An HMRC compliance check or a "nudge" letter about crypto, or an uncertain final retention/destruction date: preserve the records and hold the unsupported response/deadline. Check this point with one of our partner accountants.

## Filing and payment

This Guide files nothing. The ledger feeds the SA108 capital gains pages and any income entries on the client's Self Assessment return, prepared with `uk-crypto-tax`. Deadlines, payment and penalties for that return are in `uk-income-tax-sa100` and `uk-capital-gains-sa108`.

## Completion checklist

- Every platform and wallet the client has used is listed, with a full export or a recorded reason it is missing.
- Each transaction carries type, date, bought or sold, units and sterling value at the date.
- Supported principal internal transfers are tagged, retained for reconciliation and excluded from disposals; fee-token disposals remain separate.
- Crypto-to-crypto swaps are recorded as disposals.
- Eligible same-day and 30-day matches precede the pool, with token type, owner/capacity, residence and any unmatched quantities checked.
- A reasonable, consistent valuation methodology is documented; pricing sources and justified changes are evidenced.
- Units in the ledger agree to wallet and exchange balances at the reconciliation date.
- The applicable retention period and any enquiry extension are noted; continuing pool-cost evidence is preserved.

*Working-paper delivery policy: this builds the transaction record. Have the resulting computation reviewed and signed off before filing; that is a workflow control, not a declaration that this ledger establishes the tax position.*

CARF does not replace the individual's own records or tax computation. The original first-report date is now supported by SI 2025/744 regulation 6: the first report covers 1 January to 31 December 2026 and is due by 31 May 2027. Apply the actual UK reporting-provider and user scope, including Finance Act 2026 s.275; do not infer coverage just from a UK customer. The individual information includes name, date of birth, normal address/country and applicable tax-residence/TIN details; a TIN is not required where the person is not eligible for one. The precise provider/user obligations, exemptions and foreign reporting outcome need their own check if not established. Check this point with one of our partner accountants before giving an unsupported compliance conclusion.

## Sources

Sources below state the actual scope and distinguish fresh reads from completed proof reused for unchanged conditions.

| Source | Actual scope | Read date |
|---|---|---|
| https://www.gov.uk/hmrc-internal-manuals/cryptoassets-manual/crypto10400 | Record responsibility, transaction fields, bank/wallet and valuation evidence | 2026-11-30 |
| https://www.gov.uk/hmrc-internal-manuals/cryptoassets-manual/crypto22100 | Principal disposals and retained-beneficial-ownership boundary; same/different-type service example | 2026-11-30; also completed UK proof read 2026-11-27 |
| https://www.gov.uk/hmrc-internal-manuals/cryptoassets-manual/crypto22200 | Fungible pools, NFT exclusion, same-day/30-day outline; statutory residence condition read with source below | 2026-11-30 |
| https://www.legislation.gov.uk/ukpga/1992/12/section/104 ; https://www.legislation.gov.uk/ukpga/1992/12/section/105 ; https://www.legislation.gov.uk/ukpga/1992/12/section/106A | Same type/person/capacity, priority matching, residence exception and later-acquisition boundary | 2026-11-27; completed UKCR-15/16 proof reused, applicability checked 2026-11-30 |
| https://www.legislation.gov.uk/ukpga/1992/12/section/58 | Living-together investment-asset transfer at no gain/no loss; special cases held | 2026-11-27; completed UKCR-09 proof reused |
| https://www.gov.uk/hmrc-internal-manuals/cryptoassets-manual/crypto22280 ; https://www.legislation.gov.uk/ukpga/1992/12/section/38 | Fee-token disposal separate from service-cost deductibility | 2026-11-27; completed UKCR-14 proof reused |
| https://www.gov.uk/hmrc-internal-manuals/cryptoassets-manual/crypto23000 | Sterling conversion, reasonable care, consistent methodology and methodology record | 2026-11-30 |
| https://www.gov.uk/keeping-your-pay-tax-records/how-long-to-keep-your-records ; https://www.gov.uk/self-employed-records/how-long-to-keep-your-records ; https://www.legislation.gov.uk/ukpga/1970/9/section/12B | Ordinary guidance periods and statutory business/enquiry retention conditions | 2026-11-30; unchanged business rule also reused from UKBK-07, read 2026-11-26 |
| https://www.legislation.gov.uk/uksi/2025/744/made ; https://www.legislation.gov.uk/uksi/2025/744/regulation/6/made ; https://www.legislation.gov.uk/ukpga/2026/11/section/275 | CARF commencement/provider scope, calendar-year report deadline and UK-user extension | 2026-11-27; completed UKCR-35/36 proof reused |
| https://www.gov.uk/guidance/information-youll-need-to-give-to-uk-cryptoasset-service-providers ; https://www.gov.uk/guidance/reporting-cryptoasset-user-and-transaction-data | Individual information/TIN exception and first-report period | 2026-11-27; completed UKCR-36/37 proof reused |
| https://www.legislation.gov.uk/ukpga/1992/12/section/1H ; https://www.legislation.gov.uk/ukpga/1992/12/section/1I ; https://www.legislation.gov.uk/ukpga/1992/12/section/1K ; https://www.gov.uk/capital-gains-tax/rates | Ordinary rates, available taxable band and conditional individual annual exemption | 2026-11-27; completed UKCG-03/05/08 and UKCR-03/04/05 proof reused |

Not yet confirmed: an affected client-specific ownership, asset identity, unsupported valuation, special relief, uncovered matching, retention/destruction or CARF compliance outcome is not usable until proved. Check this point with one of our partner accountants. The first calendar-2026 provider-report deadline itself is confirmed above; this does not certify a particular provider's filing or any foreign exchange-of-information date.

> Contributed by Nadir Khan.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `crypto-accounting` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/crypto-accounting. If neither is available, confirm every figure against the official source pages cited above before relying on it.
