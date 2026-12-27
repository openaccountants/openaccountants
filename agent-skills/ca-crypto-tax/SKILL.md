---
name: ca-crypto-tax
description: "Use this skill whenever asked about Canadian cryptocurrency taxation. Trigger on phrases like \"crypto tax Canada\", \"CRA crypto\", \"Bitcoin capital gains Canada\", \"crypto business income CRA\", \"adjusted cost base crypto\", \"ACB crypto\", \"mining tax Canada\", \"staking tax Canada\", \"GST HST crypto\", \"crypto inclusion rate Canada\", or any question about how cryptocurrency is taxed by the CRA. This skill covers capital gains vs business income treatment, the 50% inclusion rate, ACB tracking, mining/staking as business income, GST/HST on crypto payments, and record-keeping requirements. ALWAYS read this skill before touching any Canadian crypto tax work."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ca-crypto-tax"
  jurisdiction: "CA"
  tax_year: "2025"
  last_updated: "2026-11-30"
  reviewed_by: "Nathan Wiebe"
---

# CA Crypto Tax

## Canada Crypto Tax -- Capital Gains & Business Income Skill v1.1

This Guide retains the **2025 tax year**. Determine the taxpayer, beneficial ownership, capital/business character and actual transaction before calculating an amount. Read the available records first; missing character, cost or dates remain unresolved, not zero. The individual federal bands below are not corporate/trust rates or a complete provincial/territorial tax calculation.

## Rates and thresholds

> Reviewed against the cited tax authorities by **Nathan Wiebe** on 2026-06-21.
> Items flagged for further clarification are tracked separately and excluded here.
> This block is generated from verified `skill_facts` — edit the facts, not the prose.

### Crypto Tax (CA)

- **CRA treatment:** crypto-assets are property whose transaction character must be established; cryptocurrency is not government-issued currency. Using it as payment can be barter.
- **Cost basis:** ordinary identical capital properties use the ITA section 47 average of remaining adjusted cost, not wallet-specific FIFO or lifetime purchases divided by current holdings. Business inventory requires its own method.
- **Capital inclusion:** ordinary 2025 taxable capital gains are one half of the capital gain under section 38(a), subject to the statute's exceptions. Individuals, corporations and trusts do not acquire a $250,000 breakpoint merely from the cancelled proposal. Do not promise that every special gain or donation has the same inclusion.
- **Historical proposal:** the proposed 66.67% inclusion above $250K, including the proposed corporate/trust increase, is not the operative ordinary rule. The [official cancellation announcement](https://www.pm.gc.ca/en/news/news-releases/2025/03/21/prime-minister-mark-carney-cancels-proposed-capital-gains-tax-increase) is dated 21 March 2025; the operative calculation follows the law, not a proposal.
- **Disposition:** fiat sales, swaps, payments for goods/services and ownership gifts/donations can dispose of crypto. A transfer between wallets of the same beneficial owner is not itself such a disposal; fees require separate analysis.
- **Gifts and death:** ordinary FMV rules have statutory exceptions. Actual spousal/trust rollovers, residency, elections and estate conditions must be established; see sections 2.2 and 6.6.
- **Superficial loss:** both the 30-days-before/30-days-after acquisition test and end-of-period ownership/right test matter. A denied loss is not unconditionally recoverable in every affiliate or registered-plan case.
- **Staking/mining:** distinguish business mining earned income, centralized-platform reward crediting, and unresolved protocol/property/hobby arrangements. No universal line-13000 or $0 ACB default.
- **GST/HST:** a qualifying virtual payment instrument (VPI), the underlying goods/services bought with it, statutory mining activity and exchange-platform services are different supplies/rules.
- **Records:** ordinary minimum retention is six years from the end of the **last** relevant tax year, subject to longer statutory periods; keep acquisition evidence that supports later ACB.

## Section 1 -- Quick Reference

| Field | Value |
| --- | --- |
| Country | Canada |
| Tax | Income Tax -- Cryptocurrency / Digital Assets |
| Currency | CAD (all gains/income reported in CAD) |
| Tax year | 1 January -- 31 December 2025 |
| Primary legislation | Income Tax Act (Canada), Sections 3, 9, 38, 39, 54 |
| Supporting guidance | CRA Guide T4037 (Capital Gains); IT-479R (archived -- Transactions in Securities); CRA crypto guidance page |
| Tax authority | Canada Revenue Agency (CRA) |
| Filing portal | CRA My Account / NETFILE / paper T1 |
| Filing deadline | Ordinary 2025 individual return: 30 April 2026; qualifying self-employed/cohabiting spouse: 15 June 2026, subject to the business tax-shelter-cost exception. Ordinary balance: 30 April 2026. Death, non-residence and other special returns need their own method. https://www.canada.ca/en/revenue-agency/services/tax/individuals/topics/important-dates-individuals.html |
| Skill version | 1.1; version-value metadata corroboration only: https://github.com/openaccountants/openaccountants/blob/4c3707f5574c8751e2738fe7b4044ff067245e0a/skills/canada/ca-crypto-tax.md#L4 |

### Capital Gains Inclusion Rate (2025)

| Taxpayer / rule | Inclusion | Source |
| --- | --- | --- |
| Ordinary individual capital gain, including the former first $250,000 / above-$250,000 comparison | 50%; no proposed breakpoint | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-38.html |
| Ordinary corporation/trust capital gain | 50%, subject to actual statutory exceptions; not a company/trust return calculation | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-38.html |
| Historical proposed increase | 66.67% proposal cancelled 21 March 2025; do not apply it as law | https://www.pm.gc.ca/en/news/news-releases/2025/03/21/prime-minister-mark-carney-cancels-proposed-capital-gains-tax-increase |

### Federal Tax Rates (2025)

Annual individual marginal rates before credits; apply them to taxable income, not directly to gross crypto proceeds or every gross gain. Provincial/territorial tax is separate. The 2025 annual first rate is 14.5%, not 15% or the later-year 14%.

| Taxable Income (CAD) | Rate | Source |
| --- | --- | --- |
| Up to 57,375 | 14.5% | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf |
| Over 57,375 through 114,750 | 20.5% | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf |
| Over 114,750 through 177,882 | 26% | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf |
| Over 177,882 through 253,414 | 29% | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf |
| Over 253,414 | 33% | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf |

The 2025 application of the annual first rate is established by [2026, c. 2, section 2](https://laws-lois.justice.gc.ca/eng/annualstatutes/2026_2/page-1.html); do not read a later-year consolidated 14% as the 2025 rate. Fractional-dollar income does not fall into gaps between whole-dollar labels.

### Conservative Defaults

| Missing fact | Action |
| --- | --- |
| Capital or business character | No lower-inclusion default; obtain the facts and apply all relevant indicators. Even an isolated adventure in trade can be business income |
| ACB | Obtain acquisition, prior disposal and adjustment records. Unknown is not $0 established cost; a maximum-gain illustration is not a usable final calculation |
| Acquisition date | Preserve the uncertainty and obtain evidence for timing, CAD cost and classification; do not invent a holding-period benefit |
| FMV / price / exchange rate | Retain dated transaction and valuation evidence; unknown value is not an established zero or an automatically accepted exchange quote |

An outcome dependent on an unresolved input is non-usable. Check this point with one of our partner accountants.

## Section 2 -- Classification Rules

### 2.1 Capital Gains vs Business Income

The [CRA transaction guidance](https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/cryptocurrency-guide/income-crypto-transactions.html) requires a case-by-case assessment. Frequency, ownership period, market knowledge, time spent, debt financing and advertising are indicators; the nature and purpose of holding the assets also require actual facts. They are not fixed counts, mandatory minimum holding periods or safe harbours. An isolated transaction can be an adventure or concern in the nature of trade.

| Established character | Method |
| --- | --- |
| Capital investor | Ordinary gain after actual ACB and selling costs; one-half inclusion subject to section 38 exceptions. Allowable capital losses ordinarily offset taxable capital gains, not wages or other income |
| Business/trader | Full **net profit**, not gross proceeds, enters business income after the applicable inventory and eligible-expense method. Do not automatically offset an alleged business loss against every income category without establishing the source and deduction restrictions |

### 2.2 Disposition Events

| Event | Treatment |
| --- | --- |
| Sell for fiat; swap for another crypto-asset; use crypto for goods/services | Disposal candidate: establish the actual asset, consideration, CAD value and capital/business character |
| Gift ownership | Subject to express exceptions, section 69(1)(b) deems FMV proceeds. Do not apply that default without checking a possible section 73 rollover |
| Transfer to spouse/common-law partner | For ordinary non-depreciable capital property of an individual other than a trust, section 73(1) requires a qualifying transfer and **both parties resident in Canada at transfer**; absent the transferor's election out in the transfer-year return, the ordinary proceeds/acquisition cost are the transferor's immediately preceding ACB. Qualifying trusts require their actual statutory terms, not just a spouse named as beneficiary |
| Donate to registered charity / qualified donee | No general zero-inclusion exception for ordinary cryptocurrency merely because the recipient qualifies. Section 38's special property/gift conditions must actually apply. Receipt, eligible gift amount, valuation and credit are separate; unresolved outcomes are non-usable. Check this point with one of our partner accountants |
| Transfer between own wallets | No disposal merely from moving the same beneficially owned asset. Preserve the lot/pool history; fees and any separately spent payment asset are unresolved until analysed |
| Death | Ordinary capital-property FMV rule has rollover/election exceptions; see section 6.6. Inventory and special estate property do not automatically use the ordinary capital method |

A qualifying section 73 spouse trust must satisfy the applicable rights to income and restrictions on others' use of income/capital; other trust branches have additional conditions. Attribution, election choice, actual trust qualification and final transfer outcomes not established here are non-usable. Check this point with one of our partner accountants.

### 2.3 Adjusted Cost Base (ACB) Tracking

For ordinary identical **capital** properties, section 47 pools the adjusted cost of the identical units the taxpayer still owns; this is not a separate pool for each wallet and not universal business-inventory accounting.

1. Reconcile opening units and remaining total ACB across the taxpayer's wallets/platforms for the same identical property.
2. Add the new units' actual eligible acquisition cost, including supported acquisition outlays once. Recompute average ACB = remaining pooled ACB / pooled units.
3. On a partial disposal, allocate average ACB immediately before disposal × units disposed. Reduce both units and pooled ACB; do not divide lifetime purchases by the reduced units still held.
4. Apply actual statutory adjustments, including a supported superficial-loss addition where available.

Proceeds less disposed units' ACB less eligible selling outlays = ordinary capital gain/loss. CAD conversion of proceeds, acquisition cost and expenses uses their respective transaction dates. Price, spread and fees need reconciliation: a spread already embedded in the paid price is not a second cost. Incoming gas, own-wallet transfers and network fees paid in crypto have no universal ACB/deduction treatment from their labels; an unresolved fee/basis outcome is non-usable. Check this point with one of our partner accountants.

### 2.4 Superficial Loss Rule (ITA s. 40(2)(g)(i))

Check the actual section 54 definition and statutory exceptions. In the ordinary case, during the period from **30 days before to 30 days after** the disposition the taxpayer or an affiliated person acquires or has a right to acquire the same/identical substituted property, **and at the end of that period** the taxpayer or affiliate owns or has a right to acquire it. Both tests matter; repurchase alone is insufficient.

The superficial loss is denied under section 40(2)(g)(i). In the ordinary same-taxpayer reacquirer case, the denied loss can usually increase the substituted property's ACB under section 53(1)(f). It is not an unconditional addition for every affiliated purchaser, partial replacement, corporation/partnership/trust deferral or registered-plan case. Those unestablished outcomes are non-usable. Check this point with one of our partner accountants.

### 2.5 Staking Rewards

[CRA mining/staking guidance](https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/cryptocurrency-guide/income-crypto-mining-staking-activities.html) now expressly says centralized-exchange staking rewards are **generally income when credited to the taxpayer's platform wallet**. The original categorical claim of no definitive CRA staking guidance is withdrawn.

Determine actual rights, when income is earned/credited, business/property character, valuation and subsequent basis. An active business uses its actual business-income method; a passive label does not automatically establish line 13000. Universal receipt-time income and matching FMV ACB for every protocol, validator or lending arrangement are not established here. These final character/timing/basis/return-line outcomes are non-usable until supported. Check this point with one of our partner accountants.

### 2.6 Mining

For a crypto-asset mining **business**, CRA requires the value received for mining activities in business income **when earned**. Business character depends on facts; scale alone is not the complete legal test. Establish the applicable inventory, eligible current/capital expense and equipment methods, rather than deduct every cost or count every payout twice.

Hobby/non-business mining's actual income-source, timing and basis require their own facts. No universal $0 ACB rule is established. A final unsupported hobby result is non-usable. Check this point with one of our partner accountants. GST/HST statutory mining activity is a separate question (section 2.8).

### 2.7 Airdrops and Hard Forks

Keep the original distinct events: free airdrop, airdrop for a service/reward, action/governance/claim condition, and new tokens from a hard fork. Establish rights, consideration, income source, timing and basis for the actual arrangement. None has a universal $0 ACB or immediate-FMV-income conclusion from its label. Unsupported outcomes are non-usable. Check this point with one of our partner accountants.

### 2.8 GST/HST on Crypto

| Transaction / activity | Rule and boundary |
| --- | --- |
| Sale of a qualifying VPI, including an established qualifying token sold for fiat | For an ordinary exempt financial-service supply, GST/HST does not apply and related ITCs are generally unavailable. Confirm actual supply/special-case rules; do not infer that every crypto-asset is a VPI |
| Non-VPI utility/security/NFT or other token | Determine actual rights, supply classification/exemptions, place/registration and any zero-rating. No automatic taxable or exempt outcome; unresolved result is non-usable. Check this point with one of our partner accountants |
| Crypto used to pay for taxable goods/services | The payment medium does not exempt the underlying supply. A registrant accepting it uses transaction-time FMV to calculate the applicable GST/HST and retains valuation evidence |
| Statutory mining activity / mining payments | ETA section 188.2 generally treats the activity and related inputs as outside commercial activity, and the mining activity/payment as not a supply; this differs from an income-tax mining business. Do not impose automatic registration or ITC entitlement |
| Known-recipient mining exception | Section 188.2(5) requires the actual known-recipient, mining-group-operator and, where relevant, non-arm's-length non-resident onward-supply conditions. Merely knowing a pool operator's identity is insufficient. Individual collection/ITC outcomes remain non-usable until established. Check this point with one of our partner accountants |
| Business mining/staking sale of a token | Test the token's actual supply/VPI status separately from the activity/payment. No blanket exemption or input-credit rule for every mined token |
| Exchange services / platform fees / digital-economy supplies | Actual services, financial-service exclusions, supplier/recipient scope and registration matter. No universal taxable-fee rule is established. An unresolved result is non-usable. Check this point with one of our partner accountants |

The VPI definition requires a digital representation of value functioning as a medium of exchange and existing only at a digital address of a publicly distributed ledger. It excludes the specified redemption/conversion-right property, gaming/affinity/rewards-program property and prescribed property. The VPI amendment was enacted in 2021 with deemed effect from **18 May 2019**; enactment and effective dates differ. A later proposal is not an enacted rule for 2025.

## Section 3 -- Transaction Pattern Library

A transaction string is an investigation prompt, not proof of its tax result. Reconcile exchange records, beneficial ownership, CAD consideration and actual fees.

### 3.1 Common Exchange Patterns (Canadian Exchanges)

| Original pattern | Evidence and method |
| --- | --- |
| NEWTON BUY / SHAKEPAY BUY; BITBUY PURCHASE / COINSMART BUY; KRAKEN BUY (CAD pair); WEALTHSIMPLE CRYPTO BUY | If an actual acquisition is established, record eligible CAD acquisition cost once; do not automatically add a second spread or fee from the label |
| SELL ORDER (any exchange) | Establish disposal proceeds/costs and capital/business character |
| CONVERT / SWAP / TRADE | Reconcile both disposal and acquisition legs and actual CAD values |
| CAD WITHDRAWAL / CAD DEPOSIT | Ordinary movement of the taxpayer's own cash is not a new crypto disposal; find any separate earlier sale or income transaction |

### 3.2 Income Events

| Original pattern | Action |
| --- | --- |
| STAKING REWARD | Apply section 2.5 to the actual platform/protocol and timing |
| MINING PAYOUT | Apply section 2.6; do not decide business status, earned timing or hobby basis from a payout label |
| REFERRAL BONUS (crypto); EARN / LENDING INTEREST; CASHBACK REWARD (crypto) | Read the contract, consideration/rebate/return-of-capital facts and income source. No universal property income or receipt rule; final unsupported classification/timing/basis is non-usable. Check this point with one of our partner accountants |

### 3.3 Non-Taxable Movements

TRANSFER TO COLD WALLET and TRANSFER BETWEEN EXCHANGES require proof of the same beneficial owner; carry the existing cost history. FIAT DEPOSIT / WITHDRAWAL requires reconciliation to the underlying events. A transfer's network fee is not automatically deductible or capitalized.

## Section 4 -- Computation Method

1. **Classify activity** from actual evidence as capital or business; hold unresolved classification.
2. **Build the ACB/inventory ledger:** use the applicable method, with remaining identical capital properties pooled across wallets and actual adjustments.
3. **Calculate each disposal:** ordinary capital proceeds minus allocated immediately preceding ACB and eligible disposal costs; business profit requires its separate inventory/expense method.
4. **Check superficial loss:** window, substituted property, affiliation, end ownership/right and statutory exceptions; confirm any ACB recovery separately.
5. **Apply the ordinary inclusion:** one half of ordinary capital gains under section 38; business net profit is fully included under its method. Apply actual statutory special rules, not the cancelled proposal.
6. **Handle rewards separately:** earned/credited and contract/source conditions; do not duplicate receipts and subsequent disposal profit or assign universal zero basis.
7. **Report actual 2025 individual character:** ordinary capital gains use Schedule 3 and resulting taxable capital gains flow to T1 line 12700; a self-employed individual uses T2125 and its appropriate business/professional line. Company/trust returns require their own method. An unspecified non-business receipt is not automatically line 13000. Particular reward/lending/airdrop lines remain non-usable until established. Check this point with one of our partner accountants.

### Hypothetical checks of the existing methods (2025)

The original published Guide had no numerical client cases. These explicitly synthetic arithmetic checks exercise the existing wrap/formula and remaining-pool methods; they do not establish a real wrap disposition, actual token identity, eligibility, tax liability or client facts. The first preserves the earlier audit's conditional counterexample. The second uses stipulated aggregate balances to check the previously recorded average-cost outputs.

**Conditional wrap diagnostic:** assume only for arithmetic an ordinary capital disposition with proceeds CAD 2,000, actual allocated ACB CAD 1,000 and selling costs zero. Gain is CAD 1,000; ordinary taxable capital gain CAD 500. Equal FMVs on the two exchanged assets do not make historical ACB equal proceeds. Whether an actual wrap is a disposition remains held.

```oa-check
name: CA 2025 conditional disposal diagnostic, equal swap FMVs do not erase historical gain
inputs:
  proceeds: 2000
  allocated_acb: 1000
  selling_costs: 0
steps:
  - gain: proceeds - allocated_acb - selling_costs
  - taxable_gain: gain * 0.5
expected:
  gain: 1000
  taxable_gain: 500
```

**Remaining-pool diagnostic:** stipulate three identical capital units still held, aggregate established ACB CAD 1,800; dispose of one for CAD 900 with zero selling costs. Average ACB CAD 600, allocated ACB CAD 600, gain CAD 300, ordinary taxable gain CAD 150. Remaining two units carry total ACB CAD 1,200. These aggregate inputs are a labelled fixture, not a recovered historical acquisition record.

```oa-check
name: CA 2025 remaining identical-property pool after a partial disposal
inputs:
  units_before: 3
  pool_acb: 1800
  units_sold: 1
  proceeds: 900
  selling_costs: 0
steps:
  - average_acb: pool_acb / units_before
  - allocated_acb: average_acb * units_sold
  - gain: proceeds - allocated_acb - selling_costs
  - taxable_gain: gain * 0.5
  - units_remaining: units_before - units_sold
  - acb_remaining: pool_acb - allocated_acb
expected:
  average_acb: 600
  gain: 300
  taxable_gain: 150
  units_remaining: 2
  acb_remaining: 1200
```

## Section 5 -- Record-Keeping Requirements

Keep units/type, date/time, CAD value, nature/purpose/counterparty, wallet addresses, opening/closing units and cost, actual platform, acquisition/disposal/transfer ledgers and ACB adjustments. Mining also needs equipment/expense evidence, pool contracts and activity records. Preserve receipts and the valuation method; regularly export platform records. CRA does not endorse a particular tracking product, and platform records can become inaccessible.

ITA section 230 ordinarily requires at least **six years from the end of the last taxation year to which the records relate**; acquisition records can support a much later disposal. Prescribed records, late/unfiled returns, objections/appeals and ministerial demands can require longer retention. Electronic records must remain electronically readable unless exempted. Do not destroy cost evidence merely six years after purchase. A particular unresolved expiry/destruction date is non-usable. Check this point with one of our partner accountants.

## Section 6 -- Edge Cases

### 6.1 Crypto-to-Crypto Swaps

Treat an actual transfer for another asset as a disposal/acquisition candidate. Establish both CAD values and actual costs; equal exchanged FMVs do not determine the old asset's gain. Source evidence must support the valuation, and the original asset's ACB remains relevant.

### 6.2 DeFi Lending

Beneficial ownership, rights and protocol contracts determine whether a deposit/withdrawal transfers property or creates income, and what its timing/basis is. Do not impose a default FMV disposal/reacquisition or universal property-income yield from the DeFi label. An unresolved result is non-usable. Check this point with one of our partner accountants.

### 6.3 NFTs

Preserve acquisition, sale and creator/business scenarios. A token can raise distinct inventory, capital, personal-use and rights questions; it is not automatically treated identically to every payment token. No particular NFT character, basis or income/loss result is established here. That outcome is non-usable. Check this point with one of our partner accountants.

### 6.4 Wrapped Tokens

ETH to WETH and other wraps require the actual rights/beneficial-ownership assessment. No actual disposition conclusion is established. If a capital disposition is stipulated, proceeds minus historical ACB and selling costs still governs; the original "no gain/loss" conclusion merely from equal FMVs was wrong. The actual wrap outcome is non-usable. Check this point with one of our partner accountants.

### 6.5 Emigration from Canada

Section 128.1's deemed FMV disposition/reacquisition rules have exceptions; not all crypto is automatically sold for tax or immediately payable at departure. Preserve Canadian-permanent-establishment business-property exceptions and the qualifying arrival-owned/later-inherited property route for an individual other than a trust resident in Canada for **not more than 60 of the preceding 120 months**. Actual property/residence/excluded-rights conditions matter. A departure-tax payment-deferral election may be available subject to the actual election/security requirements; it is not automatic. Use the Canadian tax-residency method. An unestablished departure gain, reporting, election or payment outcome is non-usable. Check this point with one of our partner accountants.

### 6.6 Death

For ordinary capital property to which ITA section 70(5) applies, the deceased is deemed to dispose immediately before death at FMV, and the death-related acquirer ordinarily takes that FMV cost. This is not a universal rule for every type of crypto income/property or every estate transfer.

Section 70(6)'s ordinary non-depreciable capital rollover requires a transferor resident in Canada immediately before death and a spouse/common-law partner resident in Canada immediately before death, or a will-created trust resident in Canada immediately after indefeasible vesting. Under that trust, the spouse must be entitled to all income before their death and no other person may receive or use its income/capital during that lifetime. Indefeasible vesting must be shown within **36 months**, or the longer period allowed following a written application made within that period. Ordinary rollover proceeds/acquisition cost are the deceased's ACB, not automatic FMV. The legal representative's section 70(6.2) election out must be considered in the proper death-year return. Actual estate/trust qualification, elections, timing and final beneficiary basis not established here are non-usable. Check this point with one of our partner accountants.

## Section 7 -- Prohibitions

- Do not apply the cancelled 66.67%/$250K proposal to ordinary 2025 capital gains, or mistake one-half inclusion for a final 50% income-tax rate.
- Do not impose wallet-specific FIFO/specific selection on ordinary identical capital property or use lifetime cost divided by remaining units.
- Do not ignore either superficial-loss test or promise every denied loss becomes a recoverable ACB addition.
- Do not ignore actual swaps/payments, invent a zero unknown basis, or assign capital character simply for lower inclusion.
- Do not claim business losses without a substantiated business and actual deduction method.
- Do not grant blanket GST exemption, registration or ITCs from a crypto/mining/business label.
- Do not automatically assign airdrops, forks, rebates, staking or mining the same receipt timing, basis or return line.
- Keep all unresolved facts visible; do not present a conditional arithmetic check as a completed client's tax calculation.

## Sources

Completed applicable Canadian proof dated 26–27 November 2026 is reused for unchanged 2025 rates/deadlines, ordinary capital computation/pooling, superficial losses, records and departure conditions. The saved 21 November forty-group audit and parked correction findings were reused to identify defects; they did not retain exact words for every rule. Missing original-language official passages were read on 30 November. No German rules or unrelated country material establish these Canadian outcomes.

| Source / scope | Official URL | Read date / provenance |
| --- | --- | --- |
| Ordinary inclusion and special gift exceptions, ITA38 | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-38.html | Completed Canadian capital-gains proof reused: 2026-11-27 |
| Capital computation, cost and remaining identical properties, ITA40/47/T4037 | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-47.html; https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4037/capital-gains.html | Completed proof reused: 2026-11-27 |
| 2025 federal annual bands and first-rate application | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5006-r/5006-r-25e.pdf; https://laws-lois.justice.gc.ca/eng/annualstatutes/2026_2/page-1.html | Completed T1 proof reused: 2026-11-27 |
| Dated cancellation announcement | https://www.pm.gc.ca/en/news/news-releases/2025/03/21/prime-minister-mark-carney-cancels-proposed-capital-gains-tax-increase | Missing exact words read: 2026-11-30 |
| Dispositions/classification and net-business/capital distinctions | https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/cryptocurrency-guide/income-crypto-transactions.html | Missing exact words/conditions read: 2026-11-30 |
| Mining earned / centralized staking credited | https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/cryptocurrency-guide/income-crypto-mining-staking-activities.html | Missing exact words/conditions read: 2026-11-30 |
| 2025 gift default and rollover conditions | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-69-20170101.html; https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-73.html | Read: 2026-11-30; dated69version covers2025;73lastamended2016 |
| Superficial loss, ITA54/40/53 and T4037 | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-54.html; https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/t4037/capital-gains.html | Completed proof reused: 2026-11-27; complete54/40 passages read: 2026-11-30 |
| GST/HST activity/supply distinctions and mining188.2 | https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/cryptocurrency-guide/gst-hst-crypto-transactions.html; https://laws-lois.justice.gc.ca/eng/acts/E-15/section-188.2.html | Read: 2026-11-30 |
| VPI definition and2021enactment/2019deemed effect | https://laws-lois.justice.gc.ca/eng/AnnualStatutes/2021_23/page-12.html | Relevant100(3)/(4)/(6) read: 2026-11-30 |
| Records, ITA230 and crypto records | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-230.html; https://www.canada.ca/en/revenue-agency/programs/about-canada-revenue-agency-cra/compliance/cryptocurrency-guide/books-records-crypto.html | 230 proof reused 2026-11-26; missing CRA exact words read 2026-11-30 |
| Departure conditions/deferral, ITA128.1/220 and T1244 | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-128.1.html; https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t1244.html | Completed residency proof reused: 2026-11-27 |
| 2025 individual reporting, Schedule3/T2125 | https://www.canada.ca/content/dam/cra-arc/formspubs/pbg/5000-s3/5000-s3-25e.pdf; https://www.canada.ca/en/revenue-agency/services/forms-publications/forms/t2125.html | Schedule3 proof reused: 2026-11-27; T2125 form purpose read: 2026-11-30 |
| Ordinary death/qualified rollover/election, ITA70 | https://laws-lois.justice.gc.ca/eng/acts/I-3.3/section-70.html | Selected70(5)/(6)/(6.2) read 2026-11-30; sectionlastamended2016 |

Not yet confirmed: actual protocol-specific reward/basis/return-line results; hobby/airdrop/fork zero-basis assertions; individual fee/DeFi/NFT/wrap outcomes; exceptional superficial-loss recovery; actual GST registration/ITC, departure and estate outcomes. These remain non-usable where stated. Check this point with one of our partner accountants.

## Disclaimer

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal, or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions, or outcomes arising from the use of this skill. All outputs must be reviewed and signed off by a qualified professional (such as a CPA, CGA, or equivalent licensed practitioner in your jurisdiction) before filing or acting upon.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-30. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ca-crypto-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ca-crypto-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
