---
name: ca-crypto-income-tax
description: "Use this skill for the California personal income tax side of cryptocurrency and other digital assets for a California resident individual, tax year 2026. It starts from the federal computation in us-crypto-tax and covers what changes on the California return: the Form 540 starts from federal AGI, there is no lower California rate for capital gains, so crypto gains are taxed at the ordinary rates of 1% to 12.3% plus the 1% Behavioral Health Services Tax on taxable income over $1,000,000, California basis and Schedule D (540), and the largest difference, the personal theft loss deduction that California allows for scam losses with no profit motive (romance and kidnapping scams), which federal law disallows. Moving out of California and nonresident sourcing are pointers to ca-residency-leaving-california. Trigger on \"California crypto tax\", \"bitcoin California\", \"crypto Form 540\", \"crypto scam California deduction\", \"pig butchering California\", \"romance scam theft loss California\", \"Sche"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ca-crypto-income-tax"
  jurisdiction: "US-CA"
  tax_year: "2026"
  last_updated: "2026-12-04"
  reviewed_by: "Raz Gasparyan"
---

# California personal income tax on crypto and digital assets (Form 540)

> **Source-cited, accountant-approved.** Built from the FTB capital gains page,
> the 2025 Form 540 instructions, the 2025 Schedule CA (540) and Schedule D
> (540) instructions, FTB Pub. 1001, 1031 and 1100 (2025), the 2026 California
> tax rate schedules, the 2025 Form 540 booklet, the 2025 IRS Form 4684 and
> its instructions, IRS Chief Counsel Advice 202511015, and Public Law 119-21,
> section 70109, read on 2026-12-04. Reviewed and approved by Raz Gasparyan
> on 2026-12-04. All outputs must be reviewed by a qualified tax professional
> before anything is filed. Under
> [Circular 230 §10.37](https://www.ecfr.gov/current/title-31/subtitle-A/part-10/subpart-B/section-10.37),
> written advice must consider the taxpayer's actual facts.

## Scope

This skill is for a California resident individual filing Form 540 who buys,
sells, swaps, spends, stakes, mines or receives crypto and other digital
assets, or who lost crypto or cash to a scam. It does not restate the federal
rules: work out the federal result first with us-crypto-tax (and us-nft-tax
for NFTs), then apply this skill.

What the FTB pages read for this skill support:

- **The California return starts from federal AGI.** Form 540, line 13 is
  federal AGI from Form 1040, line 11b, and Schedule CA (540) lists the
  California adjustments. The 2025 Schedule CA (540) instructions do not name
  digital assets or crypto among the adjustments, so the federal crypto figures
  carry over unless another listed difference applies (California basis, a
  personal theft loss, a residency change, the California capital loss
  carryover on Schedule D (540) line 6, and the miscellaneous itemized
  deductions California still allows on Schedule CA (540) lines 19 to 22, for
  example investment-related fees and tax preparation fees).
- **No lower rate for gains.** FTB: "California does not have a lower rate for
  capital gains. All capital gains are taxed as ordinary income." A long-term
  crypto gain taxed at the federal long-term capital gain rates (us-crypto-tax)
  is taxed in California at the ordinary rates, up to 12.3%, plus 1% on taxable income over $1,000,000.
- **Personal theft losses.** For 2026, federal law allows a personal casualty
  or theft loss only to the extent of personal casualty gains or where it is
  attributable to a federally declared disaster or a State declared disaster
  (IRC 165(h)(5), made permanent and extended by Public Law 119-21, section
  70109; see us-crypto-tax). The 2025 Schedule CA (540) instructions say
  California "does not conform" and "allows personal casualty and theft loss
  and disaster loss deductions." This is the main California difference for
  victims of crypto scams with no profit motive.

None of the FTB pages read for this skill gives a rule for crypto, virtual
currency or digital assets; the 2025 Schedule CA (540) form only carries line
8v for digital assets received as ordinary income. See Not yet confirmed.

Out of scope, refer: part-year residents and nonresidents beyond the pointers
below (ca-residency-leaving-california); crypto held in an LLC, partnership or
corporation (ca-llc-fee-and-tax, ca-smllc-form-568; refer partnerships);
mining or staking run as a business beyond its federal Schedule C result;
crypto sales tax; and amended returns.

## Ask the client first

- Was the client a California resident for all of 2026? Any move in or out,
  or long absences abroad? If so, which dates, and when was each crypto sale?
- What is the federal result from us-crypto-tax: short- and long-term gains
  and losses on Form 8949 and Schedule D, and ordinary income from staking,
  mining, airdrops and rewards?
- Was any crypto inherited, received as a gift, or acquired while the client
  was not a California resident? Was any basis reduced for a California credit?
- Expected California taxable income for 2026, and whether a large sale could
  be split across tax years.
- Did the client lose crypto or cash to a scam, hack, rug pull or failed
  platform? For each loss: what the client was told, why the client sent the
  funds (to invest, or for a personal reason such as helping a romantic
  contact), the basis and value of what was sent, the date the theft was
  discovered, and any prospect of recovery or claim.
- Does the client itemize for California, and is federal AGI above the
  itemized deduction limitation level (ca-income-tax)?
- Does the client have a capital loss carryover from earlier years (and was
  any of it generated while a nonresident), or investment-related fees,
  custodial fees or tax preparation fees that California may still allow as
  itemized deductions?

## The method, step by step

1. **Finish the federal computation** with us-crypto-tax: every disposal on
   Form 8949 and income items at fair market value on receipt. us-crypto-tax
   refers profit-motive theft claims, so classify each scam loss under step 5
   and have the federal result confirmed.
2. **Carry federal AGI** to Form 540, line 13.
3. **Check for a California adjustment.** Use Schedule CA (540). The 2025
   form carries line 8v, "Digital assets received as ordinary income not
   reported elsewhere", but the instructions give no adjustment for it or any
   other digital asset item. Check lines 19 to 22 for miscellaneous itemized
   deductions California still allows. Prepare Schedule D (540) only
   if the California treatment of a capital gain or loss differs, for example
   where the California basis differs (enter the California basis) or where a
   California capital loss carryover on line 6 differs from the federal one.
4. **Apply the ordinary rates.** There is no California capital gains rate.
   Use the 2026 rate schedules in ca-income-tax. If taxable income on Form 540,
   line 19 is more than $1,000,000, add the 1% Behavioral Health Services Tax on
   the excess (line 62). Large gains also drive estimated tax: see
   ca-estimated-tax-540es.
5. **Scam and theft losses.** Follow IRS Chief Counsel Advice 202511015 to
   classify each loss. The loss must be theft under applicable state law, with
   no reasonable prospect of recovery at year end, and is taken in the year of
   discovery. Where the client authorized the transfer with a profit motive (an
   investment scam, including a romance contact who steers the client into a
   fake investment, CCA footnote 16; or a compromised-account scam where the
   client moved funds to safeguard and reinvest them, Taxpayer 1), or where
   investment holdings were taken without the client's authorization (phishing
   or a hacked account, Taxpayer 3 and footnote 15), the CCA treats it as a
   theft loss in a transaction entered into for profit under IRC 165(c)(2),
   reported on Form 4684, Section B. The 2025 Schedule CA (540) instructions
   name no adjustment for such a loss, so the federal amount carries to Form
   540 (see Not yet confirmed). Where there
   was no profit motive (a romance or kidnapping scam), the loss is a personal
   casualty loss under IRC 165(c)(3): federally disallowed, but allowed in
   California. Complete a second federal Form 4684 with California amounts
   (the smaller of basis and the decrease in value, less $100 per casualty,
   less 10% of AGI) and enter the difference on Schedule CA (540), line 15.
   The deduction only helps a client who itemizes for California, and
   itemized deductions are reduced above the limitation level in
   ca-income-tax.
6. **Moves and nonresidents.** If the client moved in or out, use
   ca-residency-leaving-california. No page read for this skill says whether
   crypto is intangible property for sourcing; refer any large gain near a
   move.
7. **Entities and businesses.** Crypto held in an LLC or other entity, or a
   mining or staking business, goes to the entity skills; refer.

## Rates, bands and thresholds

| Rule | Value | Source |
| --- | --- | --- |
| Capital gains rate | California does not have a lower rate for capital gains; all capital gains are taxed as ordinary income | [FTB capital gains and losses](https://www.ftb.ca.gov/file/personal/income-types/capital-gains-and-losses.html) |
| Ordinary rates (2026) | 1% to 12.3%; brackets in ca-income-tax | [2026 California tax rate schedules](https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf) |
| Behavioral Health Services Tax | 1% of taxable income (Form 540, line 19) over $1,000,000, in whole dollars, on line 62 | [2025 Form 540 instructions](https://www.ftb.ca.gov/forms/2025/2025-540-instructions.html) |
| Starting point | Form 540, line 13 is federal AGI from Form 1040 or 1040-SR, line 11b | [2025 Form 540 instructions](https://www.ftb.ca.gov/forms/2025/2025-540-instructions.html) |
| Federal conformity | For taxable years beginning on or after January 1, 2025, California conforms to the IRC as of January 1, 2025, with continuing differences; in general California does not conform to the One Big Beautiful Bill Act | [2025 Schedule CA (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html) |
| California basis | Enter the cost or adjusted basis for California purposes; file Schedule D (540) if federal and California treatment of capital gains differ | [2025 Schedule D (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-d-instructions.html) and [FTB capital gains and losses](https://www.ftb.ca.gov/file/personal/income-types/capital-gains-and-losses.html) |
| Personal casualty and theft losses | Federal law allows them only to the extent of personal casualty gains or for a federally declared disaster and, for taxable years beginning after December 31, 2025, a State declared disaster; California does not conform and allows them; complete another Form 4684 with California amounts and enter the difference on Schedule CA (540), line 15 | [Public Law 119-21, section 70109](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm), [2025 Schedule CA (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html) and [FTB Pub. 1001 (2025)](https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf) |
| Miscellaneous itemized deductions | Federal deduction for items subject to the 2% floor is suspended; California does not conform; Schedule CA (540) lines 19 to 22, including tax preparation fees (line 20) and amounts paid to produce or collect taxable income and manage or protect property held for earning income (line 21) | [2025 Schedule CA (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html) |
| California capital loss carryover | Schedule D (540) line 6; if a nonresident year generated part of it, recalculate as if a California resident for all prior years | [2025 Schedule D (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-d-instructions.html) |
| Digital asset ordinary income line | Schedule CA (540) line 8v, "Digital assets received as ordinary income not reported elsewhere" | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Form 4684 personal loss limits | Loss is the smaller of basis (line 2) and the decrease in fair market value (line 7); less $100 per casualty (line 11); less 10% of AGI (line 17) | [2025 IRS Form 4684](https://www.irs.gov/pub/irs-pdf/f4684.pdf) and [2025 Form 4684 instructions](https://www.irs.gov/pub/irs-pdf/i4684.pdf) |
| Profit motive test for scam losses | Funds sent with a profit motive, or investment holdings taken without authorization: theft loss under IRC 165(c)(2), reported on Form 4684, Section B, limited to basis; no profit motive (romance, kidnapping scams): personal casualty loss under IRC 165(c)(3) | [IRS CCA 202511015](https://www.irs.gov/pub/irs-wd/202511015.pdf) |
| Conditions for a scam theft loss | Criminal conduct classified as theft under applicable state law; no reasonable prospect of recovering the stolen funds | [2025 Form 4684 instructions](https://www.irs.gov/pub/irs-pdf/i4684.pdf) |

## Boundary and exception table

| Situation | What happens |
| --- | --- |
| Long-term crypto gain | Same gain as federal, but taxed at California ordinary rates; no California rate break |
| Taxable income pushed over $1,000,000 by a crypto sale | 1% Behavioral Health Services Tax on the excess (Case 1) |
| Staking, mining, airdrop or reward income on the federal return | Flows into federal AGI and so onto Form 540. Schedule CA (540) line 8v ("Digital assets received as ordinary income not reported elsewhere") has no line instruction giving an adjustment. A mining or staking business with equipment: depreciation differences go on Schedule CA line 3 through form FTB 3885A; refer |
| Investment scam: client bought fake crypto or sent funds to a fake platform to earn returns | IRC 165(c)(2) theft loss federally, Form 4684, Section B; the Schedule CA (540) instructions name no adjustment (Case 2) |
| Romance or kidnapping scam where the client paid the scammer for a personal reason (a relative's bills, a ransom), in crypto or cash | Personal casualty loss under IRC 165(c)(3): federally disallowed; California deduction on a second Form 4684 and Schedule CA (540), line 15 (Case 2). If the romance contact steered the client into a fake investment, the CCA (footnote 16) treats it like the investment scam: use that row |
| Hacked wallet, exchange failure, rug pull, lost keys | Refer; the CCA treats a hacked account like a phishing scam, but recovery prospects, timing and classification need a professional |
| Client moved in or out of California in 2026 | ca-residency-leaving-california; the $200,000 intangible income bar on the employment-contract safe harbor (FTB Pub. 1031) and intangible installment sourcing (FTB Pub. 1100) apply only if crypto is intangible property, which is not confirmed; no page read for this skill says whether it is, so refer large gains |
| Crypto held in an LLC or partnership | Entity skills; the LLC annual tax and fee are in ca-llc-fee-and-tax |
| Crypto inherited or received as a gift | Use the California basis rules in Schedule D (540); refer if federal and California basis may differ |

## Worked cases

The facts below are fabricated to show the mechanics.

### Case 1: a large crypto gain in one year or split across two (2026)

A California resident, single, has $150,000 of California taxable income
before any crypto sale. They plan to sell bitcoin with a $1,100,000 long-term
gain. Federally the gain is taxed at long-term capital gain rates; in
California it is ordinary income.

Worked one way, they sell everything in 2026: taxable income is $1,250,000 and
the Behavioral Health Services Tax is 1% of $250,000, $2,500, on top of the
regular tax at rates up to 12.3%. Worked the other way, they sell half in
December 2026 and half in January 2027, with the same other income in each
year: taxable income is $700,000 in each year and there is no Behavioral
Health Services Tax. The figure that decides is the $250,000 of taxable income
above $1,000,000 in the one-year sale, which costs $2,500. The regular tax also
changes with the split (fewer dollars at the top rates), and the price risk of
waiting is the client's; compute the regular tax with ca-income-tax.

```oa-check
name: CA crypto 2026, Case 1 Behavioral Health Services Tax, one year against two
inputs:
  other_taxable: 150000
  gain: 1100000
  bhst_threshold: 1000000
  bhst_rate: 1
steps:
  - taxable_one_year: other_taxable + gain
  - bhst_one_year: pct(max(taxable_one_year - bhst_threshold, 0), bhst_rate)
  - taxable_each_split_year: other_taxable + gain / 2
  - bhst_each_split_year: pct(max(taxable_each_split_year - bhst_threshold, 0), bhst_rate)
  - bhst_saved_by_split: bhst_one_year - 2 * bhst_each_split_year
expected:
  taxable_one_year: 1250000.00
  bhst_one_year: 2500.00
  taxable_each_split_year: 700000.00
  bhst_each_split_year: 0.00
  bhst_saved_by_split: 2500.00
```

### Case 2: a scam loss with and without a profit motive (2026)

A California resident, single, sold ether with a $30,000 basis for $45,000 in
2026, recognizing a $15,000 gain, and then wired the $45,000 of cash to a
scammer. Federal AGI and California AGI are both $150,000, including the
gain, below the itemized deduction limitation level in ca-income-tax. The theft was
discovered in 2026 with no prospect of recovery.

Worked one way, the scammer ran a fake crypto investment platform and the
client sent the money to invest: under CCA 202511015 this is a theft loss in a
transaction entered into for profit (IRC 165(c)(2)), reported on Form 4684,
Section B. The $45,000 is deductible federally as an itemized deduction,
without the $100 and 10% reductions that apply to personal losses in Section
A; the Schedule CA (540) instructions name no adjustment, so the federal
amount carries to Form 540. Worked the other way, the scammer posed
as a romantic partner and the client sent the money to pay a relative's
"medical bills": no profit motive, so it is a personal casualty loss (IRC
165(c)(3)). Federally it is disallowed for 2026 (no personal casualty gain
and no federal or State declared disaster; IRC 165(h)(5) as amended by Public
Law 119-21, section 70109). In California the second Form 4684
gives $45,000 less $100 less $15,000 (10% of AGI), $29,900, entered on
Schedule CA (540), line 15. The figure that decides is the profit motive: it
moves the federal deduction from $45,000 to nothing, and the California
deduction from $45,000 to $29,900. The $15,000 gain on the ether is taxed
either way.

```oa-check
name: CA crypto 2026, Case 2 scam loss with and without a profit motive
inputs:
  basis_of_cash_sent: 45000
  value_decrease: 45000
  agi: 150000
  per_casualty_floor: 100
  agi_floor_pct: 10
  gain_on_ether: 15000
steps:
  - loss_amount: min(basis_of_cash_sent, value_decrease)
  - profit_federal: loss_amount
  - profit_california: loss_amount
  - profit_schedule_ca_adjustment: profit_california - profit_federal
  - personal_federal: 0
  - personal_california: max(loss_amount - per_casualty_floor - pct(agi, agi_floor_pct), 0)
  - personal_schedule_ca_adjustment: personal_california - personal_federal
  - gain_taxed_either_way: gain_on_ether
expected:
  loss_amount: 45000.00
  profit_federal: 45000.00
  profit_california: 45000.00
  profit_schedule_ca_adjustment: 0.00
  personal_federal: 0.00
  personal_california: 29900.00
  personal_schedule_ca_adjustment: 29900.00
  gain_taxed_either_way: 15000.00
```

## When to refuse or refer

Refer to a qualified California tax professional when:

- the client moved into or out of California, or was abroad for a long
  period, in a year with crypto sales or large crypto income;
- the client is a nonresident with crypto activity connected to California,
  or trades actively enough that it may be a business;
- a loss came from a hacked wallet, an exchange or lending platform failure, a
  rug pull, lost keys, or a scam where the client's motive is mixed or unclear;
- a recovery claim, lawsuit or bankruptcy distribution may return part of a
  loss;
- the loss came from a Ponzi-type scheme where the Rev. Proc. 2009-20 safe
  harbor (Form 4684, Section C) may apply, which needs a lead figure charged
  by indictment, information or complaint (CCA 202511015);
- the client wants to deduct a personal theft loss in a year other than the
  year of discovery, or on an amended return;
- federal and California basis may differ (inheritance, gifts, crypto
  acquired before becoming a resident, credits that reduced basis);
- the crypto is held in an LLC, partnership, corporation or trust;
- the client relies on a tax position that differs from the federal rules in
  us-crypto-tax.

## Sources

Each page below was downloaded from the agency's own site and read on the date
shown, for the provisions listed. The cases use fabricated facts; they are not a
filing position.

| Official source | Provisions used | Read on |
| --- | --- | --- |
| https://www.ftb.ca.gov/file/personal/income-types/capital-gains-and-losses.html | Read for "California does not have a lower rate for capital gains. All capital gains are taxed as ordinary income." and when to file Schedule D (540) | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2025/2025-540-instructions.html | Read for line 13 (federal AGI from Form 1040, line 11b) and line 62 (Behavioral Health Services Tax, 1% over $1,000,000); searched for crypto, virtual currency and digital asset, none found | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html | Read for the IRC conformity date, the OBBBA statement, line 15 personal casualty and theft losses ("does not conform"), lines 19 to 22 miscellaneous itemized deductions ("California law does not conform"), and line 3 depreciation through FTB 3885A; no line instruction for line 8v or other digital asset items | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf | Read for the 2025 Schedule CA (540) form, line 8v, "Digital assets received as ordinary income not reported elsewhere" | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2025/2025-540-d-instructions.html | Read for column (c), cost or other basis for California purposes, basis differences, and line 6, the California capital loss carryover recalculated as if a resident for all prior years | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf | Read for the casualty and theft loss difference | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2025/2025-1031-publication.pdf | Read for the $200,000 intangible income bar on the employment-contract safe harbor and the sourcing rules for residents and nonresidents | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2025/2025-1100-publication.pdf | Read for the part-year tax method and installment gains on intangible property sourced to the state of residence at the time of the sale | 2026-12-04 |
| https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf | Read for the 2026 rates, 1% to 12.3% (brackets kept in ca-income-tax) | 2026-12-04 |
| https://www.irs.gov/pub/irs-pdf/f4684.pdf | Read for the 2025 Form 4684 lines 2, 7, 8, 11 and 17 ($100 per casualty, 10% of AGI, smaller of basis and decrease in value) | 2026-12-04 |
| https://www.irs.gov/pub/irs-pdf/i4684.pdf | Read for the $100 and 10% of AGI rules for personal casualty and theft losses and, under Losses From Financial Scams, the theft under state law and no reasonable prospect of recovery conditions (2025 instructions) | 2026-12-04 |
| https://www.irs.gov/pub/irs-wd/202511015.pdf | Read for the profit-motive test for scam losses under IRC 165(c)(2) and (c)(3), the compromised-account scam (Taxpayer 1), the crypto investment scam (Taxpayer 2), the phishing scam (Taxpayer 3), the romance scam (Taxpayer 4), hacked accounts treated like phishing scams (footnote 15), a romance contact who steers the victim into an investment (footnote 16), the basis limit, footnote 12 (profit-motive theft losses on Form 4684, Section B) and the Rev. Proc. 2009-20 Ponzi safe harbor | 2026-12-04 |
| https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm | Read for section 70109: IRC 165(h)(5) made permanent and extended to State declared disasters, for taxable years beginning after December 31, 2025 | 2026-12-04 |

Not yet confirmed: an FTB statement that California follows the federal
treatment of crypto as property (secondary sources report a 2018 FTB
instruction on virtual currency; it was not found on the FTB site and is not
relied on; this skill relies only on the return starting from federal AGI and
on the Schedule CA (540) instructions giving no adjustment for line 8v or
other digital asset items); whether California follows the federal IRC
165(c)(2) classification of a profit-motive scam loss with no adjustment;
whether FTB treats crypto as intangible property
for sourcing a nonresident's gain or for the $200,000 intangible income bar;
whether FTB follows CCA 202511015, which is IRS legal advice that may not be
cited as precedent, in classifying scam losses; which AGI the 10% floor uses
on the California Form 4684 when federal and California AGI differ; whether
line 15 losses keep their exclusion in the California itemized deductions
worksheet (line 2 refers to federal Schedule A line 15); whether
the 2026 Schedule CA (540) instructions keep the personal casualty and theft
loss difference (the 2026 instructions are not yet published); and the 2026
itemized deduction limitation levels and standard deduction (see
ca-income-tax).

> Contributed by Raz Gasparyan.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-04. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ca-crypto-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ca-crypto-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
