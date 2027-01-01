---
name: ca-income-tax
description: California personal income tax figures for tax year 2026, the one home for the numbers the California resident return uses. The 2026 FTB tax rate schedules X, Y and Z (1% to 12.3%), the 1% Behavioral Health Services Tax on taxable income over $1,000,000 (combined 13.3% only where the 12.3% band also applies), exemption credits, the standard deduction, the AGI limits that reduce exemption credits and itemized deductions, the alternative minimum tax exemptions, the California section 179 limit, the excess business loss limit, the NOL suspension, and the renter's credit, CalEITC and Young Child Tax Credit amounts. Verified 2026 amounts are separated from tax-year 2025 reference figures. A 2025 figure is never a fallback for a 2026 return; unresolved 2026 amounts and eligibility outcomes are held. Trigger on "California tax brackets", "California income tax rate", "CA tax rate 2026", "California standard deduction", "California exemption credit", "mental health tax", "Behavioral Health Services Tax", "CalEITC amount". Load ca-540-individual-return for the method.
version: "1.3"
jurisdiction: US-CA
tax_year: 2026
last_updated: 2026-12-11
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 1
reviewed_by: "Raz Gasparyan"
reviewed_on: 2026-12-04
domain: income-tax
type: rates-card
---

# California personal income tax figures, tax year 2026

> **Source and review history.** Built from the 2026 California Tax Rate Schedules, the 2026 Form 540-ES instructions, the 2025 Form 540 and its booklet, the 2025 Schedule CA (540), Schedule P (540) and form FTB 3885A instructions, FTB Pub. 1001 (2025), the FTB renter's credit and CalEITC pages, and California Revenue and Taxation Code (R&TC) sections 17024.5, 17041 and 17043, read on 2026-11-13; and FTB Tax News, October 2026 (2026 indexing), read on 2026-12-03; and the FTB What's New with Tax Forms page (SB 122), read on 2026-12-04. The earlier recorded review was by Raz Gasparyan on 2026-12-04; that historical statement is not a new attestation of this update. All outputs must be reviewed by a qualified tax professional before filing.

**Answer first.** California taxes a resident's whole taxable income at nine rates from 1% to 12.3%. For 2026 the 12.3% rate starts above **$768,213** for a single filer (Schedule X), **$1,536,426** for a joint return (Schedule Y) and **$1,044,771** for head of household (Schedule Z). A separate 1% Behavioral Health Services Tax applies to taxable income over **$1,000,000** for every filing status, so the combined marginal rate is 13.3% only where both the 12.3% regular band and the separate 1% tax apply. It is not 13.3% on every joint-return dollar above $1,000,000. Taxable income of $100,000 or less uses the FTB tax table instead of the schedules. For 2026 the standard deduction is **$5,900** (single or separate) or **$11,800** (joint, surviving spouse or head of household), the personal exemption credit **$158** ($316 joint) and the dependent exemption credit **$491** ([FTB Tax News, October 2026](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html)). Only the actual 2026 amounts verified below are usable for that year. The blind and senior credits, exemption-credit phase-out, itemized limitation, AMT indexed amounts, excess business loss threshold, renter's credit amount, CalEITC, YCTC and FYTC amounts remain unverified for 2026 here. Their separately labelled 2025 reference figures cannot populate a 2026 return. The October announcement is dated context, not proof that any document is currently unpublished.

This card holds figures only. The method (Schedule CA (540), what California does not follow, the line-by-line Form 540) is in `ca-540-individual-return`. Estimated tax is in `ca-estimated-tax-540es`, the health coverage penalty in `ca-form-3853-coverage`, and part-year and nonresident rules in `ca-residency-leaving-california`. Employee SDI on wages is in `ca-payroll`. Federal figures are not restated here.

| Field | Value |
| --- | --- |
| Jurisdiction | California (US-CA) |
| Tax authority | [Franchise Tax Board (FTB)](https://www.ftb.ca.gov/) |
| Legislation | Revenue and Taxation Code, Part 10 (from section 17001) |
| Primary form | Form 540 (residents); Form 540NR (part-year and nonresidents) |
| Filing deadline | Ordinary calendar-year 2026 return: April 15, 2027; automatic extension to FILE to October 15, 2027, with no extension application. Tax remains due April 15, 2027, without regard to the filing extension. Special relief, nonresident and other exceptional deadlines need their own established method. [R&TC 18566](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=18566.); [R&TC 19001](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19001.); [FTB extension](https://www.ftb.ca.gov/file/when-to-file/extension-to-file.html) |

## Rates, bands and thresholds

### 2026 tax rate schedules (taxable income over $100,000; Form 540 line 19 to line 31)

**Schedule X: single or married/RDP filing separately (2026)**

| Over | But not over | Tax | Source |
| --- | --- | --- | --- |
| $0 | $11,456 | 1.00% | [2026 California Tax Rate Schedules](https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf) |
| $11,456 | $27,157 | $114.56 + 2.00% of the excess over $11,456 | same |
| $27,157 | $42,861 | $428.58 + 4.00% of the excess over $27,157 | same |
| $42,861 | $59,498 | $1,056.74 + 6.00% of the excess over $42,861 | same |
| $59,498 | $75,197 | $2,054.96 + 8.00% of the excess over $59,498 | same |
| $75,197 | $384,109 | $3,310.88 + 9.30% of the excess over $75,197 | same |
| $384,109 | $460,927 | $32,039.70 + 10.30% of the excess over $384,109 | same |
| $460,927 | $768,213 | $39,951.95 + 11.30% of the excess over $460,927 | same |
| $768,213 | and over | $74,675.27 + 12.30% of the excess over $768,213 | same |

**Schedule Y: married/RDP filing jointly or qualifying surviving spouse/RDP (2026)**

| Over | But not over | Tax | Source |
| --- | --- | --- | --- |
| $0 | $22,912 | 1.00% | [2026 California Tax Rate Schedules](https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf) |
| $22,912 | $54,314 | $229.12 + 2.00% of the excess over $22,912 | same |
| $54,314 | $85,722 | $857.16 + 4.00% of the excess over $54,314 | same |
| $85,722 | $118,996 | $2,113.48 + 6.00% of the excess over $85,722 | same |
| $118,996 | $150,394 | $4,109.92 + 8.00% of the excess over $118,996 | same |
| $150,394 | $768,218 | $6,621.76 + 9.30% of the excess over $150,394 | same |
| $768,218 | $921,854 | $64,079.39 + 10.30% of the excess over $768,218 | same |
| $921,854 | $1,536,426 | $79,903.90 + 11.30% of the excess over $921,854 | same |
| $1,536,426 | and over | $149,350.54 + 12.30% of the excess over $1,536,426 | same |

**Schedule Z: head of household (2026)**

| Over | But not over | Tax | Source |
| --- | --- | --- | --- |
| $0 | $22,927 | 1.00% | [2026 California Tax Rate Schedules](https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf) |
| $22,927 | $54,316 | $229.27 + 2.00% of the excess over $22,927 | same |
| $54,316 | $70,018 | $857.05 + 4.00% of the excess over $54,316 | same |
| $70,018 | $86,654 | $1,485.13 + 6.00% of the excess over $70,018 | same |
| $86,654 | $102,356 | $2,483.29 + 8.00% of the excess over $86,654 | same |
| $102,356 | $522,385 | $3,739.45 + 9.30% of the excess over $102,356 | same |
| $522,385 | $626,864 | $42,802.15 + 10.30% of the excess over $522,385 | same |
| $626,864 | $1,044,771 | $53,563.49 + 11.30% of the excess over $626,864 | same |
| $1,044,771 | and over | $100,786.98 + 12.30% of the excess over $1,044,771 | same |

The schedules say: use them only when Form 540 line 19 is more than $100,000; at $100,000 or less use the tax table. The published example rounds the percentage calculation to two decimals, adds the band's base tax, then rounds the result to whole dollars for line 31; do not transfer the cents intermediate. FTB's October 2026 announcement measures the June 2025-to-June 2026 CCPI increase at 3.4%; use its published 2026 amounts rather than independently indexing another year's figures. The current operative indexing subsection was not newly verified here. [2026 rate schedule](https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf); [October indexing announcement](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html).

### Behavioral Health Services Tax (formerly the Mental Health Services Tax)

| Item | Figure | Conditions | Source |
| --- | --- | --- | --- |
| Rate and threshold | 1% of taxable income in excess of $1,000,000 | Same $1,000,000 for every filing status: not doubled on a joint return. Credits cannot reduce it. Form 540 line 62 | [R&TC 17043](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17043) |
| Estimated tax worksheet line | Worksheet line A minus $1,000,000, times 1%, carried to line 17 | Taxable income or nonresident California-source taxable income over $1,000,000 | [2026 Form 540-ES instructions](https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.pdf) |

### Standard deduction and exemption credits (verified 2026 amounts; separate 2025 references)

| Item | Amount | Conditions | Source |
| --- | --- | --- | --- |
| Standard deduction, single or married/RDP filing separately (2026) | $5,900 | Ordinary filer; a dependent filer uses the dependent worksheet, and a separate filer whose spouse/RDP itemizes must itemize. 2025: $5,706, which is also the figure the 2026 Form 540-ES worksheet prints, so do not copy the 540-ES worksheet amount into a 2026 return | [FTB Tax News, October 2026](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html); [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf); [2026 Form 540-ES instructions](https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.pdf) |
| Standard deduction, joint, head of household or qualifying surviving spouse/RDP (2026) | $11,800 | Same conditions. 2025: $11,412 | [FTB Tax News, October 2026](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html); [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Personal exemption credit (2026) | $158 single, married/RDP filing separately or head of household; $316 joint or surviving spouse (the notice gives $316 as the "personal and senior" amount for joint filers) | One credit for single, married/RDP filing separately or head of household; two for married/RDP filing jointly or qualifying surviving spouse/RDP (Form 540 line 7: box 1, 3 or 4 enter 1; box 2 or 5 enter 2). If someone can claim you as a dependent (line 6 checked), follow the line 7 instructions instead. 2025: $153 each, $306 joint | [FTB Tax News, October 2026](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html); [2025 Form 540](https://www.ftb.ca.gov/forms/2025/2025-540.pdf) |
| Blind and senior exemption credit, each (tax year 2025 only) | $153 | One more credit for each blind or 65-or-older person. The actual 2026 per-person amounts have not been verified here; do not use $153 for 2026. Eligibility, dependency, age and blindness must be established, not inferred from the amount | [2025 Form 540](https://www.ftb.ca.gov/forms/2025/2025-540.pdf) |
| Dependent exemption credit, each (2026) | $491 | Each dependent listed. 2025: $475 | [FTB Tax News, October 2026](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html); [2025 Form 540](https://www.ftb.ca.gov/forms/2025/2025-540.pdf) |
| AGI above which exemption credits shrink (tax year 2025 only) | $252,203 single or separate; $504,411 joint or surviving spouse; $378,310 head of household | Federal AGI (2025 Form 540 line 13; RDPs use the required recalculation). For positive excess, divide by $2,500 ($1,250 separate), round UP to a whole number, then multiply by $6. Multiply that reduction by the number of personal/blind/senior exemptions, subtract from that group's dollar total and floor at zero; separately do the same for the dependent count and dependent dollar total, floor at zero, then add the two results. Do not reduce a single combined pool below zero. Actual 2026 thresholds/worksheet are unverified and unusable here | [2025 Form 540 booklet, line 32](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Itemized deduction limitation (tax year 2025 reference; UNVERIFIED METHOD) | Recorded reference: same 2025 AGI levels as the exemption-credit row, smaller of 6% of excess AGI or 80% of deductions subject to the limit | This formula and the eligible deduction base have not been verified in usable operative context here; the cited instructions have a recorded access refusal. It is not a usable deduction calculation for either year. Hold the limitation and the dependent deduction/tax, rather than apply these figures; check this point with one of our partner accountants | [2025 Schedule CA (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html) |

### Business and loss limits

| Item | Figure | Conditions | Source |
| --- | --- | --- | --- |
| California section 179 limit | $25,000, reduced dollar for dollar by qualifying property placed-in-service cost over $200,000, floor zero | R&TC 17255 sets these limits for any taxable year; aggregate all qualifying assets, not each separately. Actual California-qualified property and election, elected cost, business-income cap, California basis reduction and income-disallowed carryforward must also be established; a federal software/qualified-real-property expansion does not automatically apply. The 2025 FTB 3885A worksheet illustrates the method, not a 2026 line map or an automatic $25,000 deduction | [R&TC 17255](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17255.); [2025 FTB 3885A instructions](https://www.ftb.ca.gov/forms/2025/2025-3885a-instructions.html) |
| Excess business loss (tax year 2025 only) | Net losses from all trades or businesses over $313,000 ($626,000 joint) | Noncorporate California limit, 2025 form FTB 3461; disallowed excess carries as an excess business loss, not an NOL. These are 2025 amounts and field references, not verified 2026 limits or fields | [FTB Pub. 1001 (2025)](https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf) |
| NOL carryover suspension | Statutory default: taxable years beginning in 2024, 2025 and 2026 | R&TC 17276.24 excludes a taxpayer if EITHER net business income OR statutory modified AGI is less than $1,000,000; the latter is federal AGI determined without the IRC 172 deduction. Disaster carryovers are separate. The statute also conditions nonapplication on the Director of Finance's determination by May 14, 2026 AND annual Budget Act legislation. That actual 2026 condition has not been established here, so do not award or deny an actual deduction from the default period alone. NOL computation/carry and actual allowable deduction remain distinct; check an unresolved applicability or carryover outcome with one of our partner accountants | [R&TC 17276.24](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17276.24); [2025 Schedule P (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html) |
| Business credit limit | Business credits cannot reduce net tax by more than $5,000,000 | Taxable years beginning on or after January 1, 2024 and before January 1, 2030 (SB 122, the 2026 budget trailer bill, extended the original 2024 to 2026 period); the optional irrevocable election must be made annually on form FTB 3870 attached to an original timely filed return, for future annual refundable credit amounts, not an immediate automatic refund. Apply business credits before other credits; Low-Income Housing, PTE Elective Tax and prior-year AMT credits are excluded from this limitation. Actual credit qualification, carryover and election remain required | [FTB What's New with Tax Forms](https://www.ftb.ca.gov/forms/whats-new.html); [2025 Schedule P (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html) |

### Alternative minimum tax (tax year 2025 only)

| Item | Figure | Conditions | Source |
| --- | --- | --- | --- |
| AMT exemption | $92,749 single or head of household; $123,667 joint or surviving spouse; $61,830 separate | Schedule P (540) | [2025 Schedule P (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html) |
| Exemption phase-out starts (tax year 2025 only) | AMTI over $347,808 single or head of household; $463,745 joint or surviving spouse; $231,868 separate | Subtract 25% of positive excess from the ordinary exemption, floor zero. Certain children under 24 have an additional earned-income-plus-$9,750 cap: under 18; age 18 with earned income not more than half support; or a full-time student over 18 and under 24 with earned income not more than half support. The child's joint return or both parents deceased exceptions and the 2025 January 1 birthday rules require the actual worksheet. Separate-filer adjustments also require that worksheet. Actual 2026 indexed amounts/child calculation remain unverified; no 2025 default | [2025 Schedule P (540) instructions](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html) |
| AMT fixed statutory rate | 7% for taxable years beginning on or after January 1, 2011 | R&TC 17062; this is not 7% of ordinary taxable income and is not a complete 2026 AMT computation. Actual adjustments, exemption, regular-tax comparison and credit treatment still matter | [R&TC 17062](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17062.) |
| Small-business AMTI exclusion | Ownership/ownership interest AND aggregate gross receipts, less returns and allowances, strictly below $1,000,000 from all owned businesses | Include the proportionate pass-through share: profit interest at year end for a profit entity, loss interest at year end for a loss entity, capital-account interest at sale/liquidation. The threshold is per return, not doubled jointly. Exclude only the attributable business income/adjustments/preferences; this is not exemption from all AMT or from tax on other items. Full legal/business classification and actual receipts remain prerequisites | [R&TC 17062](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17062.); [2025 Schedule P (540), General Information G](https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html) |

### Personal credits (verified 2026 limits; separate tax-year 2025 references)

**2025 resident renter's-credit qualification.** The Form 540 record requires full-year California residence, qualifying principal-residence rent for at least half the year, and the applicable AGI limit. Being claimable as a dependent disqualifies under that record only when the person also lived in the claimant's home for more than half the year. Renting property exempt from property tax for more than half the year disqualifies, with the stated possessory-interest-tax exception. A homeowner's exemption received by either spouse/RDP bars the ordinary route, subject to the actual all-year separate-residence/other-spouse exemption exception; both claiming it does not qualify. Use the record's complete questions, not just a rent receipt or the amount table. This is the 2025 resident Form 540 route; other-year and Form 540NR outcomes remain outside this screen. [2025 qualification record](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf).

| Credit | Figure | Conditions | Source |
| --- | --- | --- | --- |
| Nonrefundable renter's credit, income limit (2026) | California AGI $55,830 or less (single); $111,660 or less (married/RDP filing jointly) | The actual October 2026 announcement verifies these two limits only, not the complete 2026 qualification record, amount or limits for other statuses. Do not grant a 2026 credit from this row alone. For 2025, the single limit also applies to separate filers and the joint limit to head of household/surviving spouse. The 2025 joint boundary remains conflicted: $107,987 on the web page, $107,988 in the booklet/announcement; hold an outcome depending on that difference | [FTB Tax News, October 2026](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html); [FTB renter's credit](https://www.ftb.ca.gov/file/personal/credits/nonrefundable-renters-credit.html); [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Nonrefundable renter's credit, amount (tax year 2025 only) | $60 single or married/RDP filing separately; $120 joint, head of household or surviving spouse, subject to the exceptions | Actual eligibility first. Separate filers in the same rental may put $120 on one return or $60 on each ONLY if BOTH qualify. A qualifying separate filer living apart all year gets $60; a joint return gets $60 in the booklet's all-year-separate-residences/one-homeowner-exemption exception. These amounts and 2025 Form 540 line 46 are not verified 2026 defaults | [2025 Form 540 booklet, renter's credit record question 11](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| CalEITC income screen (tax year 2025 only) | Earned income at least $1 and BOTH earned income AND federal AGI strictly below $32,901 | Age 18 or a qualifying child, valid SSN/ITIN, California residence more than half the year, and the actual dependency, qualifying-child, nonresident and foreign-income conditions of FTB 3514. A separate spouse needs a qualifying child living with them more than half the year AND either living apart in the last six months or the specified legal-separation/end-year-apart route. This is a screen, not proof of every qualifying-child or credit-computation condition | [2025 FTB 3514 booklet](https://www.ftb.ca.gov/forms/2025/2025-3514-booklet.html); [FTB CalEITC eligibility](https://www.ftb.ca.gov/file/personal/credits/caleitc/eligibility-and-credit-information.html) |
| CalEITC maximum (tax year 2025 only) | $302 (no child); $2,016 (1); $3,339 (2); $3,756 (3 or more) | Form FTB 3514 | same |
| CalEITC investment income limit (tax year 2025 only) | No credit if investment income is more than $4,814 | The 2025 worksheet prints this amount; actual eligibility depending on its relationship to the statutory modification is HELD, not cleared by the table. Do not use the federal limit: per the FTB's October 2026 notice, SB 1435 keeps California's modification to the disqualified investment income amount at $3,400 regardless of federal changes, for taxable years beginning on or after January 1, 2025. How that $3,400 relates to the $4,814 worksheet figure is on the Not yet confirmed line | [2025 FTB 3514 booklet](https://www.ftb.ca.gov/forms/2025/2025-3514-booklet.html); [FTB Tax News, October 2026](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html) |
| Young Child Tax Credit (tax year 2025 only) | Up to $1,189; phases out above $27,425 of earned income and is gone at $32,901 | Qualifying child under 6 at year end AND either allowed CalEITC OR would otherwise be allowed CalEITC but for earned income of zero or less, with net losses and wages/employee compensation each not over $35,640. Nonpositive earnings alone never qualify; actual remaining FTB 3514 conditions must be established. These are 2025 amounts, not 2026 defaults | [2025 FTB 3514 booklet](https://www.ftb.ca.gov/forms/2025/2025-3514-booklet.html) |
| Foster Youth Tax Credit (tax year 2025 only) | Up to $1,189 per qualifying taxpayer; same phase-out | Aged 18 to 25, allowed CalEITC, in California foster care at 13 or older | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |

### Conformity date

| Item | Rule | Source |
| --- | --- | --- |
| Internal Revenue Code date | For taxable years beginning on or after January 1, 2025, the general specified date is January 1, 2025, unless specifically provided otherwise; it is not blanket conformity to every federal provision | [R&TC 17024.5](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17024.5); [FTB October 2026 notice: SB 711 changed the date; SB 1435 made related technical changes](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html) |
| One Big Beautiful Bill Act (July 2025) | General FTB statement: California does not conform to the OBBBA; each particular deduction or credit still needs its own California rule. No complete 2026 federal-change/return-line map is supplied here | [FTB Pub. 1001 (2025)](https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf); original [2025 Schedule CA (540) citation](https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html), currently held |

## Worked example

### Single filer, 2026 taxable income $150,000

Schedule X, the $75,197 to $384,109 band: $3,310.88 plus 9.30% of $74,803 is $10,267.56. Less one 2026 personal exemption credit of $158, the decimal intermediate before other credits is $10,109.56. These original intermediate values and the check below are preserved; they are NOT the whole-dollar Form 540 filing values. Stipulate an ordinary adult using Schedule X, a valid single status and unreduced personal credit, and no special child-tax computation. Actual federal AGI must support the unreduced credit; the 2026 phase-out threshold is unverified here, so this is an illustration, not an actual eligibility decision. Taxable income is under $1,000,000, so Behavioral Health Services Tax is zero. Applying the published whole-dollar transfer rule gives line 31 tax **$10,268** and **$10,110** after the stipulated $158 credit, before any other credits, AMT or other taxes. [2026 FTB rate schedule](https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf).

```oa-check
name: CA 2026 Schedule X, single, taxable income 150,000
inputs:
  ti: 150000
  exemption_credit: 158
steps:
  - tax: 3310.88 + (ti - 75197) * 0.093
  - net: tax - exemption_credit
  - bhst: max(ti - 1000000, 0) * 0.01
expected:
  tax: 10267.56
  net: 10109.56
  bhst: 0
```

## Mistakes to avoid

- **11 December 2026:** A tax-year 2025 reference is not a 2026 default. Round the schedule result to whole dollars before the Form 540 transfer, apply BOTH income tests for CalEITC, and do not infer renter eligibility, all-AMT exemption or an actual NOL result from a headline amount.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| 2026 California Tax Rate Schedules (FTB). Read for Schedules X, Y and Z and the $100,000 tax-table rule. | https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf | 2026-11-13 |
| 2026 Instructions for Form 540-ES. Read for the Behavioral Health Services Tax worksheet and worksheet line 2b standard deduction. | https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.pdf | 2026-11-13 |
| 2025 Form 540. Read for lines 7 to 10 exemption credit amounts ($153, $475). | https://www.ftb.ca.gov/forms/2025/2025-540.pdf | 2026-11-13 |
| 2025 California 540 Personal Income Tax Booklet. Read for line 18 standard deduction, line 32 AGI limitation worksheet, the renter's credit record, the YCTC and FYTC notes and the AMT gross receipts test. | https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf | 2026-11-13 |
| 2025 Schedule CA (540) instructions. Read for the IRC date (January 1, 2025), the OBBBA statement and the itemized deduction limitation. | https://www.ftb.ca.gov/forms/2025/2025-540-ca-instructions.html | 2026-11-13 |
| 2025 Schedule P (540) instructions. Read for the AMT exemption and phase-out amounts, the NOL suspension and the $5,000,000 business credit limit. | https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html | 2026-11-13 |
| 2025 FTB 3885A instructions. Read for the $25,000 section 179 limit and $200,000 threshold. | https://www.ftb.ca.gov/forms/2025/2025-3885a-instructions.html | 2026-11-13 |
| FTB What's New with Tax Forms. Read for the SB 122 extension of the $5,000,000 business credit limit and annual refundable credit election through taxable years beginning before January 1, 2030, and the form FTB 3870 election. | https://www.ftb.ca.gov/forms/whats-new.html | 2026-12-04 |
| FTB Pub. 1001 (2025). Read for the excess business loss amounts ($313,000 and $626,000) and the bonus depreciation and section 174 statements. | https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf | 2026-11-13 |
| FTB nonrefundable renter's credit page. Read for the income limits and conditions. | https://www.ftb.ca.gov/file/personal/credits/nonrefundable-renters-credit.html | 2026-11-13 |
| FTB CalEITC eligibility and credit information. Read for the $32,900 limit and the maximum credit table. | https://www.ftb.ca.gov/file/personal/credits/caleitc/eligibility-and-credit-information.html | 2026-11-13 |
| 2025 FTB 3514 booklet. Read for the $4,814 investment income test and the YCTC amounts. | https://www.ftb.ca.gov/forms/2025/2025-3514-booklet.html | 2026-11-13 |
| FTB Tax News, October 2026 ("2026 Indexing" and "Senate Bill 1435"). Read for the 2026 standard deduction ($5,900; $11,800), personal ($158; $316) and dependent ($491) exemption credits, renter's credit AGI limits ($55,830; $111,660), the 2026 rate schedules (match the 2026 schedule PDF), the late-December release of the complete 2026 tax rates and exemption amounts, the CalEITC $3,400 investment-income statement and SB 1435 as Chapter 233, Statutes of 2026. | https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html | 2026-12-03 |
| R&TC 17041 (California Legislative Information, through Firecrawl). Read for subdivision (h) bracket indexing. | https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17041 | 2026-11-13 |
| R&TC 17043. Read for the 1% tax on taxable income over $1,000,000 and the exclusions in (c). | https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17043 | 2026-11-13 |
| R&TC 17024.5. Read for (a)(1)(Q), the January 1, 2025 specified date, and the SB 1435 history note. | https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17024.5 | 2026-11-13 |

| Additional 11 December FTB reads: exact 2026 schedules/rounding and October indexing cells. Actual source bodies read, not a fresh statute read. | https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf ; https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/10.html | 2026-12-11 |
| Additional 11 December 2025 own Form 540 booklet scope: standard deduction/line 32 and renter qualification record ONLY; embedded Schedule CA instructions were not used. | https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf | 2026-12-11 |
| Additional 11 December reads: 2025 Schedule P business exclusion, exemptions/child limits and credit election; 3514 income/YCTC/FYTC conditions; 3885A limit worksheet; Pub.1001 EBL. These retain actual 2025 scope. | https://www.ftb.ca.gov/forms/2025/2025-540-p-instructions.html ; https://www.ftb.ca.gov/forms/2025/2025-3514-booklet.html ; https://www.ftb.ca.gov/forms/2025/2025-3885a-instructions.html ; https://www.ftb.ca.gov/forms/2025/2025-1001-publication.pdf | 2026-12-11 |
| SB 122 extended credit-limit period; additional current FTB notice read. | https://www.ftb.ca.gov/forms/whats-new.html | 2026-12-11 |
| Fixed statutes and ordinary filing/payment distinction reused from completed 27 November native proof: R&TC 17255, 17062, 17276.24, 18566 and 19001. No new statute body request. | https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17255. ; https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17062. ; https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=17276.24 ; https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=18566. ; https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19001. | 2026-11-27 |

Not yet confirmed: the actual 2026 per-person blind/senior amounts, credit and itemized-limitation thresholds, AMT indexed exemption/phase-out/child amounts, excess business loss limit, renter's credit amounts and limits for the statuses not named in the October notice, and CalEITC/YCTC/FYTC amounts and complete qualifications. These are non-usable holds: do not populate a 2026 return from the 2025 references, and check this point with one of our partner accountants. No claim is made that any current form or amount is unpublished. The 2026 return's full fields, Schedule CA map and federal-change effects are likewise unverified here.

The 2025 itemized-limitation formula/base is non-usable here because complete operative context was not established; the original Schedule CA instructions have a recorded refusal. The 2025 renter's joint AGI boundary conflicts ($107,987 web versus $107,988 booklet/October notice); hold an outcome depending on that dollar. The CalEITC investment-income worksheet prints $4,814 while the October notice states the statutory modification as $3,400; the indexing/legal bridge is unproved, so hold eligibility depending on it. The earlier failed R&TC 17052 read remains stopped. The October notice identifies SB 1435 as Chapter 233, while an older reading recorded Chapter 236; that historical citation discrepancy is not resolved by inventing a new statute reading. The prior R&TC 17024.5 bot-check record remains, and the 11 December direct 17041/17043 attempts returned tool errors only, with no body or HTTP status. No stopped document was retried through another format or consumer. Unchanged completed 27 November native statute readings are reused for their exact fixed-rule scope, not described as new access.

The fixed 7% AMT rate is supported by that retained R&TC 17062 reading, but it does not settle a complete 2026 AMT calculation. Actual NOL applicability still needs the Finance/Budget condition, statutory income tests and carryover facts; no automatic deduction or denial is offered. The fresh SB 122 credit-limit extension does not itself settle NOL applicability. Actual current forms, elections, qualification, return preparation, special residence/age rules and any held legal outcome require the appropriate supported method; check this point with one of our partner accountants.
