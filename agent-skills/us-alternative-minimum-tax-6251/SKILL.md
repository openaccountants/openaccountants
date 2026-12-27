---
name: us-alternative-minimum-tax-6251
description: "Work out the 2026 US individual alternative minimum tax on Form 6251. Covers alternative minimum taxable income (the standard deduction or state and local taxes added back, incentive stock option exercises, private activity bond interest and other adjustments), the 2026 exemptions of USD 90,100 single, USD 140,200 joint and USD 70,100 separate, the phase-out from USD 500,000 and USD 1,000,000 at the new 50% rate under the One Big Beautiful Bill Act, the 26% and 28% rates with the USD 244,500 breakpoint, the AMT maximum-tax calculation for capital gains, and the conditional minimum tax credit on Form 8801. Trigger on \"AMT\", \"alternative minimum tax\", \"Form 6251\", \"ISO exercise AMT\", \"incentive stock options tax\", \"AMT exemption 2026\", \"Form 8801\", \"AMT credit\". Federal only, individuals only."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/us-alternative-minimum-tax-6251"
  jurisdiction: "US"
  tax_year: "2026"
  last_updated: "2026-12-04"
---

# US alternative minimum tax for individuals (Form 6251), tax year 2026

> **Source-cited draft.** Uses the selected official provisions and form editions identified below, read on 4 December 2026. The 2024 Code text is read with the specific Public Law 119-21 amendment; form line references below describe the 2025 Form 6251 model. They do not certify a 2026 filing layout. No accountant has reviewed it. All outputs must be reviewed by a qualified tax professional before filing.

**Answer first.** AMT is the positive excess of tentative minimum tax over regular tax as defined for AMT. For 2026 the exemption is **USD 90,100** for unmarried individuals other than surviving spouses, **USD 140,200** for joint returns and surviving spouses, and **USD 70,100** for separate returns. It falls by **50 cents per dollar** of AMTI above **USD 500,000** for unmarried/separate categories or **USD 1,000,000** for joint/survivor categories, with a zero floor. Ordinary taxable excess is taxed at 26% through **USD 244,500** (**USD 122,250** separate), then 28%; preferred gains, foreign-income stacking and credits require the additional steps below. ISO exercises can produce an adjustment without cash from a sale. [Sources: section 55](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm), [section 70107](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm), [Rev. Proc. 2025-32, section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf).

## Scope and who this is for

In scope: an individual's 2026 AMT calculation, the ordinary standard-deduction/tax, qualifying ISO and specified-bond adjustments, the exemption including the MFS add-on, the capital-gain maximum-tax calculation, and the section 53 credit/carry method. Filing category, employee status and qualifying ISO status must already be established independently. This Guide does not determine filing-status, dependent, senior-deduction or worker eligibility. Applicable AMT depreciation, passive-loss, NOL, foreign-credit and other source workpapers are inputs requiring their own completed computations; missing amounts are not zero.

Out of scope, and where it goes:

| Topic | Skill |
| --- | --- |
| Regular tax: brackets, standard deduction, filing status | `us-federal-income-tax-return-1040`; supply established category and regular-tax records, without assuming that route is proven by this Guide |
| Capital gains rates and the 0% / 15% / 20% breakpoints | `us-capital-gains` for underlying gain classification; the AMT method and 2026 numeric ceilings below remain necessary |
| Restricted stock units, NSOs and the ISO disqualifying disposition in detail | `us-equity-compensation-restricted-stock-units-and`; no other-option or restricted-stock election result is supplied here |
| Qualified small business stock exclusion | `us-section-1202-qsbs`; no exclusion eligibility or amount determined here |
| Foreign tax credit, including the AMT foreign tax credit | `us-foreign-tax-credit-1116`; bring the separately computed applicable AMT credit, not an assumed copy of regular FTC |
| Estates and trusts (Schedule I, Form 1041) | Check this point with one of our partner accountants. This individual method does not compute their tax |
| State AMT (for example California) | The state's income tax Guide; federal completion does not determine state liability |

## Ask the client first

1. **Independently established filing category** and regular-tax records: AGI, taxable income, itemized/standard deductions, any enhanced-senior amount already properly claimed, regular tax and credit/recapture records. The line references below are the 2025 model.
2. **If itemizing:** the actual Schedule A tax deduction and whether recovered taxes had previously been subject to AMT addback. Identify taxes deductible in computing AGI and any generation-skipping transfer tax on income distributions; do not treat every tax as an addback.
3. **Qualifying ISOs exercised in 2026:** grant, acquisition/exercise and transfer/vesting dates, actual shares and stock/option costs, FMV at the controlling date without lapse restrictions, and actual dispositions. Obtain the documents establishing section 422 qualification; do not infer it from an option's name or from the spread.
4. **Prior-year Form 8801/AMT returns**, exclusion-only recomputations and carry records; a prior AMT payment alone does not establish a usable credit.
5. **Specified private activity bonds and funds:** issuer statements, any statutory exception and related deductible expenses, not merely total tax-exempt interest.
6. **AMT source workpapers:** depreciation, passive/at-risk amounts, NOL, capital-loss/basis differences and complete K-1 records with their applicable instructions. Also identify any Form 2555 exclusion/housing amount and separately calculated AMTFTC. No current issuer box/schema is certified here. [Sources: 2025 instructions, pages 1–4, 9–10 and 13](https://www.irs.gov/pub/irs-pdf/i6251.pdf), [sections 56](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec56.htm), [422](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapD-partII-sec422.htm) and [53](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partIV-subpartG.htm).

## The method, step by step

### Rates, bands and thresholds

| Item | Amount, 2026 | Source |
| --- | --- | --- |
| Exemption, married filing jointly and surviving spouses | USD 140,200 | [Rev. Proc. 2025-32, section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Exemption, unmarried individuals (other than surviving spouses) | USD 90,100 | [Rev. Proc. 2025-32, section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Exemption, married filing separately | USD 70,100 | [Rev. Proc. 2025-32, section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Phase-out threshold, joint returns and surviving spouses (exemption gone at USD 1,280,400) | USD 1,000,000 | [Rev. Proc. 2025-32, section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Phase-out threshold, unmarried individuals (exemption gone at USD 680,200) | USD 500,000 | [Rev. Proc. 2025-32, section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Phase-out threshold, married filing separately (exemption gone at USD 640,200) | USD 500,000 | [Rev. Proc. 2025-32, section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Phase-out rate (from 2026; 25% before) | 50% | [Public Law 119-21, section 70107(c)](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm) |
| Lower AMT rate | 26% | [26 U.S.C. 55(b)(1)(A)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm) |
| Higher AMT rate | 28% | [26 U.S.C. 55(b)(1)(A)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm) |
| Excess above which 28% applies, all other taxpayers | USD 244,500 | [Rev. Proc. 2025-32, section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Excess above which 28% applies, married filing separately | USD 122,250 | [Rev. Proc. 2025-32, section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Section 59(j) earned-income exemption cap | Does not apply within section 55(d)(4)'s covered years, including 2026. Do not apply the USD 9,750 amount printed in Rev. Proc. 2025-32 section 4.11. | [26 U.S.C. 55(d)(4)(A)(iii)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm), [Public Law 119-21, section 70107](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm), [Rev. Proc. 2025-32, section 4.11](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |

The ordinary-rate shortcut above the breakpoint is base times 28% minus USD 4,890 for 2026 (2% of USD 244,500), or USD 2,445 separate. These are arithmetic on the sourced breakpoints, not separately published figures. Do not use this shortcut for the entire computation when the preferred-gain maximum or foreign-income stacking applies.

### Part I: alternative minimum taxable income (AMTI)

The following line names identify the **2025 Form 6251 model**, parameterized here with the sourced 2026 tax amounts; they are not a statement of live 2026 fields.

1. **Line 1.** The model starts with AGI (Form 1040 line 11b) **minus** model line 1a. Model line 1a is Form 1040 line 14 deductions minus the enhanced-senior deduction already properly claimed on Schedule 1-A line 37. The latter is treated as a personal exemption added back for AMT; this Guide does not establish eligibility for it. Do not add back every Schedule 1-A deduction. A negative starting amount remains negative. [2025 Form 6251](https://www.irs.gov/pub/irs-pdf/f6251.pdf), [2025 instructions, pages 1–2](https://www.irs.gov/pub/irs-pdf/i6251.pdf), [section 56(b)(1)(D)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec56.htm).
2. **Line 2a.** Add the regular standard deduction if used, or the applicable itemized taxes. Section 56(b)(1)(A)(ii) does **not** disallow tax amounts allowable in computing AGI; the model instructions also exclude generation-skipping transfer taxes on income distributions. A regular standard-deduction user cannot instead take AMT itemized deductions. If Schedule A was filed solely to claim an increased standard deduction for an already-established net qualified disaster loss, the model puts zero on line 2a and includes the standard deduction before that increase on line 3; this does not establish loss eligibility. [Section 56(b)(1)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec56.htm), [instructions, page 2](https://www.irs.gov/pub/irs-pdf/i6251.pdf).
3. **Line 2b.** Exclude a tax recovery included in regular income only to the extent it recovered a tax to which the AMT tax-deduction disallowance applied. Do not subtract every refund. [Section 56(b)(1)(C)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec56.htm), [instructions, page 2](https://www.irs.gov/pub/irs-pdf/i6251.pdf).
4. **Line 2g.** Add specified private activity bond interest, including the attributable fund distribution, **net of expenses that would have been deductible had the interest been taxable**, not below zero. The guidance generally defines the population as tax-exempt private activity bonds issued after 7 August 1986, generally excludes 2009–2010 issues, and excludes the listed qualified New York Liberty, Gulf Opportunity, Midwestern disaster and Hurricane Ike disaster bonds. This is not a determination that every issue meets a stated exception. Check the actual issue/exception and fund allocation from issuer records; tax-exempt interest alone does not prove a preference. [Instructions, pages 3–4](https://www.irs.gov/pub/irs-pdf/i6251.pdf).
5. **Line 2i, incentive stock options.** For an independently established qualifying ISO, generally add the positive excess of stock FMV, without lapse restrictions, **when rights first become transferable or cease to be subject to a substantial risk of forfeiture**, over the stock price plus any amount paid for the option. Exercise-date FMV controls only when those conditions then hold. Form 3921 may help; it is not always enough. A restricted-stock early-inclusion election is a separate matter whose execution/eligibility is not provided here. If acquisition and disposition occur in the same year, the instructions state that regular and AMT treatment are the same and no ISO adjustment is required. Do not say the entire spread is necessarily ordinary compensation: section 422(c)(2) limits compensation to actual gain where its disqualifying sale/exchange and loss-recognition conditions apply. Section 56(b)(3) applies that limit for AMT only when disposition and inclusion are in the same tax year. Record the adjustment in AMT basis and retain both basis records. [Section 56(b)(3)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec56.htm), [section 422(a)–(d)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapD-partII-sec422.htm), [instructions, page 4](https://www.irs.gov/pub/irs-pdf/i6251.pdf).
6. **Lines 2c to 3.** Include all other applicable AMT adjustments from completed source workpapers, including AMT investment interest, depreciation, passive/at-risk limits, NOL, K-1, capital-loss and related income-based adjustments. Recompute related limits consistently and avoid counting an adjustment twice. Mortgage interest is not automatically unchanged: section 56(e)'s qualified-housing definition requires qualifying acquisition/construction/substantial-improvement debt on the prescribed residence/dwelling; refinancing qualifies only to the extent its debt does not exceed the refinanced debt immediately before refinancing. A qualified dwelling is a house, apartment, condominium or mobile home not used transiently, with appurtenant property. Section 56(e)(3) separately includes qualifying residence interest on debt incurred before 1 July 1982, secured by property that was then the taxpayer’s principal residence or a qualified dwelling used by the taxpayer or a family member; do not impose the ordinary acquisition/improvement test on that grandfather limb. Investment-interest limits use AMT income/expense amounts. This Guide does not award an asset, loss or credit entitlement from missing workpapers. [Section 56](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec56.htm), [instructions, pages 1–3 and 9](https://www.irs.gov/pub/irs-pdf/i6251.pdf).
7. **Line 4, AMTI.** Total those components. For **2026 MFS**, let B be AMTI **before** the last-sentence addition in section 55(d)(2). Add **min(50% × max(B − USD 640,200, 0), USD 70,100)**, then use that resulting AMTI in the remaining steps. The 50% substitution in section 70107 applies when applying paragraph (2), including this addition; do not import the 2025 model's 25% addition. [Section 55(d)(2), (4)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm), [section 70107](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm), [Rev. Proc. 2025-32, section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf).

### Part II: exemption and tentative minimum tax

8. **Line 5, exemption.** Use **max(full exemption − 50% × max(AMTI − phase-out threshold, 0), 0)** for the established category. For MFS use AMTI after the preceding statutory addition. Section 59(j)'s earned-income limitation does not apply within section 55(d)(4)'s covered years, including 2026; the printed Rev. Proc. section 4.11 amount is not awarded. [Section 55(d)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm), [section 70107](https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm), [Rev. Proc. section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf).
9. **Line 6, taxable excess** = max(AMTI minus exemption, 0). For an independently established nonresident alien with actual U.S. real-property-interest gain, the 2025 model requires a special test: if that net gain and AMTI both exceed tentative taxable excess, replace taxable excess by the smaller of the net gain and AMTI; otherwise leave it unchanged. This does not establish nonresident or property-interest status. A zero base gives no AMT, but it does not by itself settle every attachment/credit-record requirement. [Section 55(b)(1)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm), [instructions, pages 1–2 and 10](https://www.irs.gov/pub/irs-pdf/i6251.pdf).
10. **Line 7, tax before AMTFTC.** For all-ordinary income without foreign-income stacking: 26% of taxable excess through USD 244,500 (USD 122,250 separate), plus 28% of the balance. With qualified dividends or net capital gain, compute the **lesser** of ordinary tax on the entire excess and the section 55(b)(3) maximum-tax calculation, using AMT-adjusted basis, gains/losses and gain categories. The 2025 Part III model refigures the applicable capital-gain worksheets; it does not simply apply regular-tax rates to an unchanged gain. Its ordinary component includes the appropriate 28%-rate-gain treatment, and unrecaptured section 1250 gain can require the separate 25% component. Use the actual 2026 ceilings below, with the worksheet's regular-income stacking/AMT adjustments, rather than subtracting a ceiling from AMT income indiscriminately. [Section 55(b)(1), (3)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm), [2025 Form, Part III](https://www.irs.gov/pub/irs-pdf/f6251.pdf), [instructions, pages 13–14](https://www.irs.gov/pub/irs-pdf/i6251.pdf).

| Independently established category | 2026 maximum zero-rate amount / maximum 15%-rate amount | Source |
| --- | --- | --- |
| Joint returns and surviving spouses | USD 98,900 / USD 613,700 | [Rev. Proc. 2025-32, section 4.03](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Separate returns | USD 49,450 / USD 306,850 | [Rev. Proc. 2025-32, section 4.03](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Head of household | USD 66,200 / USD 579,600 | [Rev. Proc. 2025-32, section 4.03](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |
| Other individuals | USD 49,450 / USD 545,500 | [Rev. Proc. 2025-32, section 4.03](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf) |

For a numeric implementation of the preferred-gain maximum, use the actual refigured worksheet outputs corresponding to the 2025 model: **X** = taxable excess; **G** = model line 13; **U** = model line 14; **H** = model line 15 (G if no Schedule D Tax Worksheet applies, otherwise the smaller of G + U and the refigured Schedule D Tax Worksheet line 10). G/H are the prescribed AMT worksheet amounts, not an unclassified gross sale gain. Let **O = X − min(X, H)** and **P = min(X, G)**. Obtain the regular-tax worksheet amounts corresponding to model lines 20 and 27 as **R0** and **R15**; they can differ and cannot be replaced by X. With the applicable 2026 zero/15% ceilings **C0/C15** above:
- Available zero-rate room **A = max(C0 − R0, 0)**; zero-rate part **Z = min(A, P)**.
- Fifteen-percent part **F = min(P − Z, max(C15 − (A + R15), 0))**; twenty-percent part **W = P − Z − F**.
- Tax O at the ordinary AMT rates. Add **15% × F + 20% × W** and, where the model's unrecaptured-gain branch applies, **25% × (X − O − Z − F − W)**. Follow the actual worksheet's branch/skip conditions; its 28%-rate-gain amounts remain in the ordinary component.
- Take the smaller of that total and ordinary AMT tax on X. Retain the AMT gain/basis worksheets and the regular-tax stacking inputs. If those classifications or worksheets are missing, no preferred-gain tax is supplied by substituting the original gain or inventing a zero.
This is the section 55(b)(3)/2025 Part III computation with the sourced 2026 numeric parameters, not certification of 2026 fields. [2025 Form 6251, Part III](https://www.irs.gov/pub/irs-pdf/f6251.pdf), [instructions, pages 13–14](https://www.irs.gov/pub/irs-pdf/i6251.pdf).

If an independently applicable Form 2555 exclusion/housing deduction exists, use the stacking worksheet: its net excluded amount is the prescribed exclusion/housing total minus deductions/exclusions denied because related to excluded income, floored at zero. Calculate tax on taxable excess **plus** that net amount (with the required preferred-gain modifications), then subtract ordinary AMT tax on the net amount. This does not establish exclusion eligibility. [Instructions, page 10 and capital modifications on pages 13–14](https://www.irs.gov/pub/irs-pdf/i6251.pdf).

11. **Line 8, AMTFTC; line 9, TMT.** Subtract the separately computed allowable AMTFTC from the preceding tax. Do not copy regular FTC automatically. In the 2025 model, if the proper regular-tax comparison is at least the tax before AMTFTC, AMT is zero, but attachment triggers and any AMTFTC carry records still need checking. Without the applicable foreign-credit computation, no final credit-adjusted amount is supplied. [Section 55(b)(1)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm), [instructions, page 10](https://www.irs.gov/pub/irs-pdf/i6251.pdf).
12. **Line 10, regular tax; line 11, AMT.** Use section 55(c)'s regular-tax liability less regular FTC, preserving its stated recapture exclusions and **without section 1301 farm/fishing income averaging**. The 2025 Form 6251 model starts from Form 1040 line 16 minus Form 4972 tax, plus Schedule 2 line 1z, then subtracts regular FTC and the absolute value of a negative Form 8978 line 14 amount, with a zero floor. Refigure Schedule J tax without averaging for this comparison. **AMT = max(TMT − that regular-tax comparison, 0)**. The actual 2025 model transfers it to Schedule 2 **line 2**, not line 1; no 2026 field is certified. [Section 55(c)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm), [2025 Form](https://www.irs.gov/pub/irs-pdf/f6251.pdf), [instructions, page 13](https://www.irs.gov/pub/irs-pdf/i6251.pdf).

### The minimum tax credit (Form 8801)

13. **Compute the credit, do not infer it from a sale.** For an individual, section 53's adjusted net minimum tax is actual AMT less the AMT that would have arisen using **only exclusion items**. These include the section 56(b)(1) adjustments and section 57(a)(1), (5) and (7) preferences; the instructions include the standard deduction, applicable itemized deductions, specified interest, depletion, QSBS and their related adjustments. AMT caused by deferral items can therefore generate credit; exclusion-only AMT cannot. Do not allocate a prior AMT payment to an ISO simply by its size.

   Available minimum-tax credit is max(cumulative adjusted net minimum tax for prior tax years beginning after 1986 less credit allowable in those prior years, 0). A nonpositive available balance gives no credit. The current allowance cannot exceed **max(regular tax liability − credits under the specified other subparts − current TMT, 0)**; use the smaller of that cap and the available credit. Retain the unused balance and prior-year exclusion/basis/carry computations; sale of ISO shares may change AMT gain/loss but does not guarantee credit availability, refund or recovery year. [Section 53(a)–(d)](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partIV-subpartG.htm), [2025 Form 8801 instructions, pages 1 and 4](https://www.irs.gov/pub/irs-pdf/i8801.pdf).

   The actual **2026 Form 8801** first recomputes **2025** exclusion-only AMT using prior-year parameters and any required preferred-gain calculation; Part II then combines the prior AMT, exclusion-only result and carry records, and applies the **2026** regular-tax/other-credit/TMT cap, with carryforward to 2027. Do not replace its prior-year parameters with 2026 exemptions or use the 2025 instructions' 2024 figures. The 2025 instructions also identify a separate legacy unallowed electric-vehicle-credit input; this Guide supplies no new eligibility for it. [2026 Form 8801, Parts I–III](https://www.irs.gov/pub/irs-pdf/f8801.pdf), [2025 instructions](https://www.irs.gov/pub/irs-pdf/i8801.pdf).

## Boundary and exception table

| Situation | Treatment |
| --- | --- |
| ISO shares exercised and sold in the same calendar year | No ISO AMT adjustment under the admitted acquisition/disposition rule; regular compensation is subject to the actual section 422(c)(2) conditions/actual-gain cap, not always the entire spread |
| ISO shares exercised in 2026, sold in 2027 | Apply actual acquisition/vesting facts in 2026, retain dual basis, and refigure the later sale. No automatic 2027 gain reduction, refund or credit award without actual sale and section 53 computations |
| AMTI between USD 1,000,000 and USD 1,280,400 (joint) | While exemption remains positive, each additional dollar of otherwise unchanged all-ordinary AMTI adds USD 1.50 to taxable excess. Other adjustment, preferred-gain and credit effects can change final liability |
| AMTI at or above USD 1,280,400 (joint) or USD 680,200 (single) | No exemption for the independently established category |
| Child subject to the kiddie tax | No section 59(j) earned-income cap within section 55(d)(4)'s covered years, including 2026; this does not determine child/dependent status |
| Married filing separately with AMTI above USD 640,200 | Use the full 2026 statutory addition in Part I above, not a generic referral or the 2025 25% model |
| Itemized deductions other than taxes (mortgage interest, charity) | No blanket unchanged allowance: apply section 56's housing/investment-interest/personal-exemption/miscellaneous-deduction rules and related AMT adjustments; actual charitable deduction inputs must already be established |

### Defaults when a fact is missing

| Missing fact | Default, and flag it |
| --- | --- |
| Fair market value at ISO exercise | No estimate or automatic Form 3921-only result: obtain the controlling transfer/vesting-date valuation and actual option/stock costs |
| Whether ISO shares were sold in the same year | Do not assume held. Obtain acquisition/disposition records before supplying the affected adjustment or final amount |
| Prior-year Form 8801 | Do not assume zero credit. Obtain the 2025 return and relevant earlier AMT/exclusion/carry records before any credit-adjusted final liability |
| K-1 AMT items | Do not assume none. Obtain the complete applicable K-1 AMT package and workpapers |

### Red flags to raise with the client

| Flag | Why it matters |
| --- | --- |
| ISO exercise late in the year with shares still held | A qualifying adjustment can produce tax without sale proceeds. Same-year sale consequences require actual facts; no automatic exercise/sale recommendation |
| Joint AMTI near or above USD 1,000,000 | With otherwise fixed all-ordinary facts and positive exemption, 50% phase-out gives local marginal AMT arithmetic of 39% or 42%; these are not universal final net-tax rates |
| Share price fell after an ISO exercise | A later fall does not itself replace the controlling AMT valuation. Actual sale/basis/compensation/credit computations are needed; selling is not a guaranteed fix |
| Large private activity bond holdings | Check specified preference status, exceptions and deductible expense allocation rather than treating all tax-exempt interest as taxable for AMT |

The boundary, missing-fact and red-flag tables apply the conditions in Parts I–II and section 53 above; they do not supply additional eligibility or waive missing records.

## Worked cases

**Case 1, a decision: how many ISOs can be exercised in 2026 without AMT?** The original supplied facts are a single employee with wages of USD 180,000, a standard deduction of USD 16,100, taxable income of USD 163,900, and ISOs with a USD 100,000 spread being considered for exercise and holding. The numeric 2026 single bracket calculation gives regular tax of USD 31,934 (USD 17,966 plus 24% of USD 58,200). The USD 16,100 basic deduction and bracket parameters come from [Rev. Proc. 2025-32, sections 4.14(1) and 4.01 Table 3](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf); they do not establish deduction/category eligibility.

**Conditional worksheet only:** IF the independently established ISO/valuation facts make that USD 100,000 the actual AMT adjustment, IF the supplied deduction and regular-tax figures properly apply, and IF there are no other AMT adjustments, foreign-income stacking, AMTFTC or credit/regular-comparison changes affecting this model, THEN AMTI is USD 163,900 + USD 16,100 + USD 100,000 = USD 280,000. Exemption is USD 90,100; base USD 189,900; all-ordinary tax before AMTFTC is USD 49,374. Under those same conditions the model AMT is USD 49,374 minus USD 31,934 = USD 17,440. The algebraic spread at which 26% of (USD 89,900 plus spread) equals that supplied regular tax is USD 31,934 divided by 26%, minus USD 89,900 = USD 32,923.08. USD 32,900 remains an illustrative below-threshold amount, **not an exercise recommendation**. The original suggestion of exercising the rest in later years or selling in the same year is not an operational recommendation, and no later credit is guaranteed. These IF premises are not additional facts about the employee. The complete original block below records that conditional arithmetic. [Sections 55](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm), [56](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec56.htm), [422](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapD-partII-sec422.htm) and [53](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partIV-subpartG.htm).

```oa-check
name: ISO exercise and the AMT break-even spread, single (2026)
inputs:
  taxable_income: 163900
  standard_deduction: 16100
  iso_spread: 100000
  exemption: 90100
  regular_tax: 31934
steps:
  - amti: taxable_income + standard_deduction + iso_spread
  - base: max(amti - exemption, 0)
  - tmt: min(base, 244500) * 0.26 + max(base - 244500, 0) * 0.28
  - amt: max(tmt - regular_tax, 0)
  - breakeven_spread: regular_tax / 0.26 - (taxable_income + standard_deduction - exemption)
expected:
  amti: 280000
  tmt: 49374.00
  amt: 17440.00
  breakeven_spread: 32923.08
```

**Case 2, phase-out and the 28% band, joint.** Preserve the supplied facts: joint AMTI of USD 1,100,000, all ordinary income. Exemption is USD 140,200 minus 50% of (USD 1,100,000 minus USD 1,000,000) = USD 90,200. Base is USD 1,009,800. The ordinary tax calculation is 26% of USD 244,500 = USD 63,570, plus 28% of USD 765,300 = USD 214,284, total USD 277,854 (USD 1,009,800 times 28% minus USD 4,890 gives the same). IF no applicable foreign-income stacking or other adjustments change those supplied inputs, this is the tax **before AMTFTC**. Only IF the applicable AMTFTC is zero does it also equal TMT. Actual AMT requires the proper regular-tax comparison, which is not supplied; an available section 53 credit requires its separate records/calculation. No such facts are invented. The original block is the conditional ordinary-rate arithmetic, not an actual final liability. [Section 55](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm), [Rev. Proc. section 4.10](https://www.irs.gov/pub/irs-drop/rp-25-32.pdf), [section 53](https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partIV-subpartG.htm).

```oa-check
name: Joint AMTI 1,100,000 with exemption phase-out (2026)
inputs:
  amti: 1100000
  exemption_full: 140200
  phaseout_start: 1000000
steps:
  - exemption: max(exemption_full - 0.5 * max(amti - phaseout_start, 0), 0)
  - base: amti - exemption
  - tmt: min(base, 244500) * 0.26 + max(base - 244500, 0) * 0.28
  - shortcut: base * 0.28 - 4890
expected:
  exemption: 90200.00
  base: 1009800.00
  tmt: 277854.00
  shortcut: 277854.00
```

## When to refuse or refer

| Code | Situation | Action |
| --- | --- | --- |
| R-AMT-TRUST | Estate or trust AMT (Form 1041 Schedule I) | Check this point with one of our partner accountants. This is a separate taxpayer method |
| R-AMT-NOL | Alternative tax NOL with loss-vintage/carryover computations | Check this point with one of our partner accountants. Obtain the completed applicable alternative-NOL computation before the affected AMT result; no assumed-zero loss |
| R-AMT-DEPR | Large AMT depreciation or passive activity differences with no workpapers | Ordinary missing-input stop: obtain the actual asset/passive/at-risk AMT workpapers. Do not issue the affected final tax by assuming no difference |
| R-AMT-FTC | AMT foreign tax credit with more than one category | Use the separately completed AMT-credit computation from `us-foreign-tax-credit-1116`; this Guide does not award it. Without that amount the affected final credit-adjusted result is unavailable |
| R-AMT-MFS | Married filing separately with AMTI above USD 640,200 | Apply the established-category statutory 2026 MFS method above; this ordinary rule is not closed by referral |

## Filing and payment

The **2025 model instructions** require attaching Form 6251 if: model line 7 exceeds line 10; a claimed general business credit has the specified positive Form 3800 line 6 (Part I) or line 25; the qualified electric vehicle credit (Form 8834), the personal-use part of alternative fuel vehicle refueling property credit (Form 8911), or prior-year minimum-tax credit (Form 8801) is claimed; or negative model lines 2c through 3 would otherwise conceal the line 7-over-line 10 test. Follow the actual applicable form/credit instructions; no modern schema is certified by this model. Form 8801's credit and carry computations likewise require the actual prior/current-year records. [2025 instructions, Who Must File](https://www.irs.gov/pub/irs-pdf/i6251.pdf), [2026 Form 8801](https://www.irs.gov/pub/irs-pdf/f8801.pdf).

The original **15 April 2027** return date and operational estimated-payment timing/amount are not established by this packet and are **not usable filing or payment instructions here**. Those topics remain with the applicable return calendar and `us-quarterly-estimated-tax`; no assumed due date, extension, safe-harbour amount or live e-filing field is supplied. This limitation does not change the calculation method above.

## Completion checklist

- Use the actual 2026 exemption, 50% phase-out, ordinary breakpoints and statutory MFS addition; no operational section 59(j) cap or 2025 parameter substitution.
- Identify the actual standard/itemized deduction, AGI-level tax exclusion and recovered-tax addback history.
- Confirm qualifying ISO/controlling valuation/option costs and actual same-year dispositions; Form 3921 alone may be insufficient.
- Apply the AMT preferred-gain maximum, AMT-adjusted categories and any applicable foreign-income stacking/AMTFTC; no assumed zero missing item.
- Record both ISO bases and the complete section 53 exclusion/cap/carry computation; no automatic later-sale credit.
- Keep the original worksheets as conditional arithmetic until all applicable facts and current filing requirements are independently established.

## Sources

The original source index recorded 13 November 2026 for the six original links. Those historical entries do not certify a complete instrument or later amendment chain. The completed selected reading below is **4 December 2026**. The Code links are the actual **2024 edition**, read with the specific admitted amender; the form editions differ as stated.

| Source and actual selected scope | URL | Completed scoped read |
| --- | --- | --- |
| Read for Rev. Proc. 2025-32: 4.10 AMT parameters, 4.11 conflicting child-cap paragraph, 4.03 individual capital ceilings; 4.14(1) basic deduction and 4.01 Table 3 numeric Case 1 band only | https://www.irs.gov/pub/irs-drop/rp-25-32.pdf | 2026-12-04 |
| Read for Public Law 119-21, section 70107 and its effective clause only: sunset removal, inflation change and 50% substitution | https://www.govinfo.gov/content/pkg/PLAW-119publ21/html/PLAW-119publ21.htm | 2026-12-04 |
| Read for 26 U.S.C. 55, 2024 edition: selected individual rates, capital-gain maximum, regular-tax comparison and exemption provisions with amendment/effective context | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec55.htm | 2026-12-04 |
| Read for 26 U.S.C. 56, 2024 edition: selected adjustments, ISO and housing-interest/alternative-NOL context; no current research-expense entitlement determined | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partVI-sec56.htm | 2026-12-04 |
| Read for 26 U.S.C. 422, 2024 edition: operative qualification, holding/disposition, actual-gain and annual limitation conditions plus selected effective notes | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapD-partII-sec422.htm | 2026-12-04 |
| Read for Form 6251, actual 2025 model, both pages | https://www.irs.gov/pub/irs-pdf/f6251.pdf | 2026-12-04 |
| Read for Form 6251 instructions, actual 2025 edition: pages 1–4, 9–10 and 13–14 only | https://www.irs.gov/pub/irs-pdf/i6251.pdf | 2026-12-04 |
| Read for 26 U.S.C. 53, 2024 edition: individual credit, cumulative amount, exclusion-only recomputation/current cap, selected effective notes | https://www.govinfo.gov/content/pkg/USCODE-2024-title26/html/USCODE-2024-title26-subtitleA-chap1-subchapA-partIV-subpartG.htm | 2026-12-04 |
| Read for Form 8801 instructions, actual 2025 edition: pages 1 and 4 only; their prior-year parameters are not transplanted into 2026 | https://www.irs.gov/pub/irs-pdf/i8801.pdf | 2026-12-04 |
| Read for Form 8801, actual 2026 edition, Parts I–III: prior-2025 recomputation/current-2026 credit and carryforward | https://www.irs.gov/pub/irs-pdf/f8801.pdf | 2026-12-04 |

Not yet confirmed: actual 2026 Form 6251 field/filing availability, the applicable return/payment calendar, and any unexamined amendment/eligibility chain outside the selected scopes. No absence conclusion is inferred from this reading. Missing actual ISO, AMT source-workpaper, foreign-credit or prior-credit facts leave the corresponding final result non-usable; the supplied conditional arithmetic does not establish them.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-04. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `us-alternative-minimum-tax-6251` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/us-alternative-minimum-tax-6251. If neither is available, confirm every figure against the official source pages cited above before relying on it.
