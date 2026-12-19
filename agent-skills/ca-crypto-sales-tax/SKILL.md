---
name: ca-crypto-sales-tax
description: "Use this skill for California sales and use tax on transactions involving cryptocurrency and other digital assets, for sales dated in 2026 and the change that starts on January 1, 2027. It covers buying, selling and swapping crypto (treated as outside sales tax on the reading that a digital asset is not tangible personal property, which CDTFA has not confirmed for 2026; from 2027 a digital asset is expressly not a \"digital product\"), goods sold for crypto (taxed on gross receipts valued in money, R&TC 6012 and Regulation 1654), hardware wallets and mining equipment (ordinary tangible goods), NFTs, crypto-related software sold for crypto (not taxed when downloaded in 2026, taxed as a digital product from 2027), and flags marketplaces that provide a virtual currency for referral. Rates, nexus, permits and use tax returns are in california-sales-tax. Trigger on \"California sales tax crypto\", \"bitcoin payment sales tax California\", \"CDTFA crypto\", \"accept crypto California store\", \"NFT sal"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ca-crypto-sales-tax"
  jurisdiction: "US-CA"
  tax_year: "2026"
  last_updated: "2026-12-04"
  reviewed_by: "Raz Gasparyan"
---

# California sales and use tax on crypto and digital assets (2026 and from January 1, 2027)

> **Source-cited, accountant-approved.** Built from the CDTFA Business Taxes Law
> Guide text of R&TC sections 6012, 6016 and 6016.1 and Regulations 1502, 1654
> and 1684.5; CDTFA Special Notice L-1036 (September 2026); the CDTFA Tax
> Guide for Retailers and Purchasers of Digital Products; the CDTFA notice of
> proposed emergency digital products regulations and proposed Regulation 1600
> text; the CDTFA general information page on sales and use tax; CDTFA Special
> Notice L-1049 (November 2026); and the Definitions and Retailers pages of the
> CDTFA digital products guide, read on 2026-12-04. Reviewed and approved by
> Raz Gasparyan on 2026-12-04.
> All outputs must be reviewed by a qualified tax professional before anything
> is filed. Under
> [Circular 230 §10.37](https://www.ecfr.gov/current/title-31/subtitle-A/part-10/subpart-B/section-10.37),
> written advice must consider the taxpayer's actual facts.

## Scope

This skill is for a business or individual in California, or selling into
California, that buys, sells or accepts cryptocurrency, stablecoins, NFTs or
other digital assets, or sells goods or software connected with them. It
answers one question: does California sales or use tax apply, and on what
amount? It works by transaction date, because SB 122 (Stats. 2026, ch. 23)
changes the definition of tangible personal property on January 1, 2027.

It does not restate the general rules. Rates, district tax, nexus, seller's
permits, resale certificates, use tax and returns are in california-sales-tax.
The income tax on disposing of crypto, including crypto spent at a store, is
in us-crypto-tax and ca-crypto-income-tax.

What the pages read for this skill support:

- **Sales tax reaches tangible personal property.** CDTFA: sales tax "generally
  applies to the retailers' gross receipts from their retail sales of tangible
  personal property made within California." Until December 31, 2026, R&TC
  6016 defines tangible personal property as property that "may be seen,
  weighed, measured, felt, or touched, or which is in any other manner
  perceptible to the senses."
- **From January 1, 2027, digital products are added, but digital assets are
  not.** R&TC 6016, as amended by SB 122, adds "A digital product and any
  copyright or patent interests associated therewith." R&TC 6016.1(b)(1)
  excludes "A digital asset", defined as "a digital representation of value
  that is recorded on a cryptographically secured distributed ledger or any
  similar technology, as specified by the Secretary of the Treasury of the
  United States." CDTFA Special Notice L-1036 lists "Digital assets (such as
  cryptocurrency)" among the items that are not digital products.
- **Paying in crypto does not change the tax on goods.** Gross receipts are
  the sale price "valued in money, whether received in money or otherwise"
  (R&TC 6012), and sale includes "exchange and barter", with gross receipts
  including "the amount allowed by a retailer to his customer for property or
  services of any kind" (Regulation 1654(a)).

None of the CDTFA pages read for this skill states in terms that a sale of
crypto for money or for other crypto is outside sales tax in 2026; this skill
reaches that result from the R&TC 6016 definition. See Not yet confirmed.

Out of scope, refer: the full SB 122 digital products regime (place of sale,
the $5,000,000 purchaser threshold, exemptions for software representing a
service, custom software and out-of-state use), crypto exchange and platform
service fees, the partial exemption for manufacturing equipment, and local
business or gross receipts taxes.

## Ask the client first

- What exactly was sold or bought: crypto or stablecoins, an NFT, a physical
  item (hardware wallet, mining rig, graphics cards, merchandise), software
  (downloaded, on a storage device, or used online), or a service?
- What was the date of each sale: before or on or after January 1, 2027? For
  a subscription or licence, what period does it cover and when was it billed?
- Who paid with what: did the client receive crypto as payment for goods or
  software, or pay crypto to buy them?
- What dollar price or amount allowed did the seller record for the crypto
  received, and how was it set (price list in dollars, exchange rate at
  checkout, price stated only in crypto)?
- Where was the item delivered or used, and does the seller hold a seller's
  permit or a Certificate of Registration - Use Tax (california-sales-tax)?
- Does an NFT come with, or give a right to, a physical item?
- Does the client run a marketplace on which other sellers sell, and does it
  provide a token or credits buyers use to pay?

## The method, step by step

1. **Classify what is transferred.** Crypto, stablecoins and other digital
   assets: go to step 2. A physical item: step 3. Software: step 4. An NFT:
   step 5. A service with nothing tangible transferred: no sales tax in 2026
   (CDTFA general information); from January 1, 2027, first check whether it
   is remote access to prewritten software (a digital product, step 4); refer
   if anything is delivered with it.
2. **Crypto bought, sold or swapped.** Before 2027, a digital asset is not
   perceptible to the senses, so a sale of it is not a retail sale of
   tangible personal property under R&TC 6016 (CDTFA's own restatement: before
   2027, tangible personal property "is defined only to mean personal property
   that may be seen, weighed, measured, felt, or touched"; see Not yet
   confirmed). From January 1, 2027, the added category in R&TC 6016(a)(2) is
   "digital product", which by R&TC 6016.1(b)(1) does not include a digital
   asset; the perceptible-to-the-senses limb in R&TC 6016(a)(1) rests on the
   same reading as before 2027 (see Not yet confirmed). No sales or use tax
   either way; this applies to a crypto kiosk or ATM operator
   selling coins, to an exchange, and to a person swapping one coin for
   another. The income tax on the disposal is separate (ca-crypto-income-tax).
3. **Goods sold for crypto.** The sale is taxed exactly as if paid in dollars.
   The measure is the gross receipts valued in money (R&TC 6012(a)), that is
   the amount the retailer allows for the crypto (Regulation 1654(a)). Where
   the price is set in dollars, this skill reads that amount as fixed at the
   sale, so a later rise or fall in the coin does not change it (inference;
   see Not yet confirmed). Refer an allowance below the coin's market value:
   Regulation 1654(b)(1) presumes market value where a trade-in allowance is
   below it, and no page read applies that to virtual currency. Apply the rate for the place of sale or use (california-sales-tax).
   Hardware wallets, mining rigs and graphics cards are ordinary tangible
   goods: the seller collects tax, or the California buyer reports use tax if
   the seller did not (california-sales-tax). Regulation 1684.5 once said that
   tax on a sale paid in virtual currency is measured under Regulation 1654;
   that sentence was in the emergency regulation and left out of the permanent
   regulation filed August 28, 2023 (see Not yet confirmed).
4. **Software connected with crypto** (wallet apps, trading bots, portfolio
   or tax software, node software).
   - Sold in 2026: prewritten software transferred electronically, with no
     tangible storage media, is not taxable (Regulation 1502(f)(1)(D)); on a
     USB drive or other media it is taxable (california-sales-tax).
   - Sold on or after January 1, 2027: prewritten software transferred on
     media, transferred electronically or accessed remotely is a digital
     product (R&TC 6016.1(a)) and so tangible personal property; taxable
     unless an exemption in L-1036 applies (refer those). For local and
     district tax, the place of sale of software transferred electronically or
     accessed remotely is generally the customer's address (L-1036): for a
     remote sale, the purchaser's known California address, and for an
     in-person sale, the seller's place of business (CDTFA digital products
     guide, Retailers page). Paying in crypto changes
     nothing: step 3 measures it.
5. **NFTs.** An NFT that is only a token is a digital asset: no sales tax in
   2026 (step 2) and none from 2027 (R&TC 6016.1(b)(1); the CDTFA digital
   products guide and proposed Regulation 1600 give "cryptocurrency or other
   non-fungible digital assets" as examples). A token is also not prewritten
   computer software, so it is not a digital product under R&TC 6016.1(a) in
   any case. Digital artwork is separately excluded from 2027 as a "digital
   visual work" (R&TC 6016.1(b)(7)). An NFT sold with, or redeemable for, a
   physical item: refer.
6. **Marketplaces.** Under Regulation 1684.5(a)(10)(A)(iii), "Providing a
   virtual currency that buyers are allowed or required to use to purchase
   products from the seller" is one of the activities that, with one of the
   activities in (a)(10)(B), makes a person a marketplace facilitator, if the
   person also contracts with marketplace sellers to facilitate, for
   consideration, sales through a marketplace it or a related person operates
   (Regulation 1684.5(a)(10)). Refer the facilitator's registration and
   liability analysis to california-sales-tax.
7. **Record the dollar value.** For every taxable sale paid in crypto, keep
   the dollar price or amount allowed, the coin and quantity, and the time of
   the sale, so the return and any audit can tie gross receipts to dollars.

## Rates, bands and thresholds

| Rule | Value | Source |
| --- | --- | --- |
| Tangible personal property (through December 31, 2026) | Personal property that may be seen, weighed, measured, felt, or touched, or is in any other manner perceptible to the senses | [R&TC 6016](https://cdtfa.ca.gov/lawguides/vol1/sutl/6016.html) |
| Tangible personal property (operative January 1, 2027) | Adds "A digital product and any copyright or patent interests associated therewith" | [R&TC 6016](https://cdtfa.ca.gov/lawguides/vol1/sutl/6016.html) |
| Digital product (operative January 1, 2027) | Prewritten computer software transferred on tangible storage media, transferred electronically, or accessed remotely | [R&TC 6016.1](https://cdtfa.ca.gov/lawguides/vol1/sutl/6016-1.html) |
| Digital asset excluded (operative January 1, 2027) | A digital asset is not a digital product: "a digital representation of value that is recorded on a cryptographically secured distributed ledger or any similar technology"; a digital visual work is also excluded | [R&TC 6016.1](https://cdtfa.ca.gov/lawguides/vol1/sutl/6016-1.html) and [CDTFA Special Notice L-1036](https://cdtfa.ca.gov/formspubs/l1036.pdf) |
| Measure when paid in property | Gross receipts are the price "valued in money, whether received in money or otherwise" | [R&TC 6012](https://cdtfa.ca.gov/lawguides/vol1/sutl/6012.html) |
| Barter and exchange | Sale includes exchange and barter; gross receipts include the amount allowed by a retailer for property of any kind | [Regulation 1654(a)](https://cdtfa.ca.gov/lawguides/vol1/sutr/1654.html) |
| Virtual currency | A digital representation of value that functions as a medium of exchange, a unit of account, or a store of value, without legal tender status in any jurisdiction; not retailer coupons or gift cards | [Regulation 1684.5(a)(23)](https://cdtfa.ca.gov/lawguides/vol1/sutr/1684-5.html) |
| Software downloaded in 2026 | Not taxable if the purchaser obtains no tangible personal property, such as storage media | [Regulation 1502(f)(1)(D)](https://cdtfa.ca.gov/lawguides/vol1/sutr/1502.html) |

## Boundary and exception table

| Situation | What happens |
| --- | --- |
| Client buys, sells or swaps bitcoin, ether or stablecoins | No sales or use tax in 2026 (R&TC 6016, this skill's reading; see Not yet confirmed) or from 2027 (excluded from digital product by R&TC 6016.1(b)(1); R&TC 6016(a)(1) on the same reading); income tax only |
| Crypto kiosk or ATM operator sells coins for cash | No sales tax on the coins; the kiosk machine bought by the operator is tangible property, taxed on purchase or subject to use tax |
| Store sells a mining rig or hardware wallet for crypto | Taxable on the dollar amount allowed for the crypto (Case 1) |
| Price stated only in crypto, with no dollar price | Taxable; the dollar value must still be set; how and on which date is not confirmed, refer |
| Customer pays a California retailer in crypto for a taxable item | Parting with the coin is not a taxable sale by the customer (sales tax is imposed on retailers, and the coin is not tangible personal property on this skill's reading; see Not yet confirmed); the retailer owes tax on the item, measured by the dollar amount allowed for the coin; the customer has an income tax disposal (us-crypto-tax, ca-crypto-income-tax) |
| Prewritten crypto software downloaded in 2026 | Not taxable (Regulation 1502(f)(1)(D)) (Case 2) |
| Prewritten crypto software downloaded or used online from January 1, 2027 | Digital product, taxable unless exempt (Case 2) |
| Subscription or licence billed in 2026 for a period running into 2027 | No transition rule found in the pages read; refer |
| NFT that is only a token, or NFT digital artwork | No sales tax in 2026 or 2027 |
| NFT sold with, or redeemable for, a physical item | Refer |
| Marketplace provides its own token or credits for buyers to pay | One of the marketplace facilitator activities in Regulation 1684.5(a)(10)(A)(iii); refer |
| Mining business buying equipment, claiming the manufacturing partial exemption | Refer |

## Worked cases

The facts below are fabricated to show the mechanics. Each rate stands for
the result of a CDTFA address lookup on the date of sale; look up the real
address and date in california-sales-tax.

### Case 1: what is sold decides (2026)

A shop in California accepts bitcoin. Its address lookup gives an assumed
9.50%. In one week it makes two sales, both paid in bitcoin.

Worked one way, a customer buys a mining rig priced at $4,000 and pays in
bitcoin; the shop allows $4,000 for the coin at checkout. The rig is tangible
personal property, so the shop owes sales tax on $4,000 of gross receipts
valued in money: 4,000 x 9.50% = $380. If bitcoin falls 10% before the shop
converts it, the measure on this skill's reading (step 3) is still $4,000. Worked the other way, the shop's
kiosk sells $4,000 of bitcoin to a customer for cash: bitcoin is not tangible
personal property, so the sales tax is $0. The figure that decides is the
thing sold, not the payment method: the same $4,000 of gross receipts is
taxed at $380 when it buys a rig and not at all when it buys a coin.

```oa-check
name: CA crypto sales tax 2026, Case 1 mining rig against bitcoin, paid the same way
inputs:
  amount_allowed: 4000
  rate_pct: 9.5
  coin_drop_pct: 10
steps:
  - rig_tax: round(pct(amount_allowed, rate_pct), 2)
  - coin_value_after_drop: amount_allowed - pct(amount_allowed, coin_drop_pct)
  - rig_measure_after_drop: amount_allowed
  - rig_tax_after_drop: round(pct(rig_measure_after_drop, rate_pct), 2)
  - coin_sale_tax: 0
  - difference: rig_tax - coin_sale_tax
expected:
  rig_tax: 380.00
  coin_value_after_drop: 3600.00
  rig_measure_after_drop: 4000.00
  rig_tax_after_drop: 380.00
  coin_sale_tax: 0.00
  difference: 380.00
```

### Case 2: the same software sale on either side of January 1, 2027

A California developer sells a perpetual licence to prewritten crypto
portfolio software for $1,200, downloaded with no storage media, to a
California business, which pays in USDC. The customer's address lookup gives
an assumed 7.75%. The developer holds a seller's permit.

Worked one way, the sale is made on December 15, 2026: the purchaser obtains
no tangible personal property, so the sale is not taxable (Regulation
1502(f)(1)(D)), and the tax is $0. Worked the other way, the sale is made on
January 15, 2027: the software is a digital product transferred
electronically, so it is tangible personal property, and with no exemption the
tax is 1,200 x 7.75% = $93, sourced to the customer's address. On the same
day in 2027 the customer also buys a $500 NFT from the developer: a digital
asset, not a digital product, so no tax. The figure that decides is the date
of sale: $0 in December 2026 against $93 in January 2027. Paying in USDC
changes neither result; the measure is the $1,200 allowed.

```oa-check
name: CA crypto sales tax, Case 2 downloaded software in 2026 against 2027, plus an NFT
inputs:
  licence_price: 1200
  nft_price: 500
  rate_pct: 7.75
steps:
  - tax_2026: 0
  - tax_2027_software: round(pct(licence_price, rate_pct), 2)
  - tax_2027_nft: 0
  - tax_2027_total: tax_2027_software + tax_2027_nft
  - taxable_gross_receipts_2027: licence_price
  - change_from_2026: tax_2027_total - tax_2026
expected:
  tax_2026: 0.00
  tax_2027_software: 93.00
  tax_2027_nft: 0.00
  tax_2027_total: 93.00
  taxable_gross_receipts_2027: 1200.00
  change_from_2026: 93.00
```

## When to refuse or refer

Refer to a qualified California sales and use tax professional when:

- a price is stated only in crypto, or the amount allowed for the crypto is
  disputed or was set at a time other than the sale;
- a subscription, licence or maintenance contract for software spans January
  1, 2027, or software is bundled with hardware or services;
- an exemption in L-1036 may apply to a digital product (software
  representing a service other than SaaS, custom software, reproduction and
  distribution rights, use solely outside California), or the $5,000,000
  purchaser threshold may shift tax to the purchaser;
- an NFT comes with, or can be redeemed for, a physical item, or a token is
  sold together with goods for one price;
- a crypto exchange, wallet provider or platform charges fees and the client
  asks whether those fees are a taxable digital product from 2027;
- a mining or staking business claims the partial exemption for
  manufacturing equipment, or buys equipment out of state;
- the client runs a marketplace with its own token or credits;
- the client relies on a CDTFA opinion letter or ruling not published on the
  CDTFA site.

## Sources

Each page below was downloaded from the CDTFA site and read on the date
shown, for the provisions listed. The cases use fabricated facts and assumed
lookup rates; they are not a filing position.

| Official source | Provisions used | Read on |
| --- | --- | --- |
| https://cdtfa.ca.gov/lawguides/vol1/sutl/6016.html | Read for the definition of tangible personal property through December 31, 2026, and the SB 122 text operative January 1, 2027 adding digital products | 2026-12-04 |
| https://cdtfa.ca.gov/lawguides/vol1/sutl/6016-1.html | Read for the digital product definition, the exclusions in (b) including a digital asset and a digital visual work, and the digital asset definition in (c)(4), operative January 1, 2027 | 2026-12-04 |
| https://cdtfa.ca.gov/lawguides/vol1/sutl/6012.html | Read for gross receipts "valued in money, whether received in money or otherwise" | 2026-12-04 |
| https://cdtfa.ca.gov/lawguides/vol1/sutr/1654.html | Read for subdivision (a), barter and exchange and the amount allowed by a retailer for property of any kind | 2026-12-04 |
| https://cdtfa.ca.gov/lawguides/vol1/sutr/1684-5.html | Read for the virtual currency definition in (a)(23), the marketplace facilitator activities in (a)(10), and the history note recording the 2023 deletion of the sentence that measured tax on sales paid in virtual currency under Regulation 1654 | 2026-12-04 |
| https://cdtfa.ca.gov/lawguides/vol1/sutr/1502.html | Read for subdivision (f)(1)(D), prewritten programs transferred electronically with no storage media not taxable | 2026-12-04 |
| https://cdtfa.ca.gov/formspubs/l1036.pdf | Read for digital products from January 1, 2027, "Digital assets (such as cryptocurrency)" not digital products, the exemptions, the $5,000,000 threshold, the place of sale and SB 122 (Stats. 2026, ch. 23) signed June 29, 2026 | 2026-12-04 |
| https://cdtfa.ca.gov/industry/retailers-and-purchasers-of-digital-products/ | Read for the start date of January 1, 2027 and the scope of the digital products tax | 2026-12-04 |
| https://cdtfa.ca.gov/industry/retailers-and-purchasers-of-digital-products/definitions.htm | Read for digital assets "such as cryptocurrency or other non-fungible digital assets" in CDTFA's published guide | 2026-12-04 |
| https://cdtfa.ca.gov/industry/retailers-and-purchasers-of-digital-products/retailers.htm | Read for the place of sale of digital products transferred electronically or accessed remotely, and the $5,000,000 threshold (2027 calendar year; current or preceding year from 2028) | 2026-12-04 |
| https://cdtfa.ca.gov/formspubs/L1049.pdf | Read for the status of the digital products emergency regulations ("being drafted", November 2026) and "Digital assets (such as cryptocurrency)" not digital products | 2026-12-04 |
| https://cdtfa.ca.gov/taxes-and-fees/noticeofemergency-digitalproducts.pdf | Read for the status of the digital products regulations (proposed emergency rulemaking, including new Regulation 1600) and CDTFA's restatement that before January 1, 2027 tangible personal property "is defined only to mean personal property that may be seen, weighed, measured, felt, or touched" | 2026-12-04 |
| https://cdtfa.ca.gov/taxes-and-fees/reg1600-emergency-text.pdf | Read for the proposed Regulation 1600 text giving "cryptocurrency or other non-fungible digital assets" as examples of digital assets | 2026-12-04 |
| https://www.cdtfa.ca.gov/industry/wayfair/general-information.htm | Read for sales tax on gross receipts from retail sales of tangible personal property, no tax on services, and no tax on digital products transferred electronically without tangible property | 2026-12-04 |

Not yet confirmed: a CDTFA statement that a sale or swap of crypto is not a
sale of tangible personal property, for 2026 and, under R&TC 6016(a)(1), from
2027 (secondary sources cite a CDTFA opinion on cryptocurrency that was not
found by searches of the CDTFA site or the Business Taxes Law Guide annotation
indexes and is not relied on; this skill relies on the R&TC 6016 definition);
how the dollar value of crypto received is set, and on which date and rate,
where the price is stated only in crypto or the amount allowed is below the
coin's market value, now that the Regulation 1684.5 sentence pointing to
Regulation 1654 has been deleted (the regulation's history note does not say
why; Regulation 1654(b)(1), (c)(2)(A) and (d) value trade-ins, commodity
exchanges and foreign currency, and none names virtual currency); whether
Regulation 1600 is adopted as proposed (CDTFA Special Notice L-1049, November
2026, says the emergency regulations are being drafted, and the Business Taxes
Law Guide had no page for Regulation 1600 on the read date), and so whether its
"non-fungible digital assets" wording is final (CDTFA's digital products guide
already uses it); which Treasury definition R&TC 6016.1(c)(4) refers to; the
treatment of an NFT with a physical redemption right; transition rules for
software subscriptions and licences that span January 1, 2027; and whether
crypto exchange or wallet service fees are digital products from 2027.

> Contributed by Raz Gasparyan.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-04. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ca-crypto-sales-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ca-crypto-sales-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
