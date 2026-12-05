---
name: hr-corporate-income-tax
description: "Use this Guide for Croatian profit tax (porez na dobit) in tax year 2026 using the identified Profit Tax Act and Rulebook editions and their actual operative conditions. It covers who pays and residence (art. 2 and 3), the 10% and 18% rates split at EUR 1,000,000 of revenue in the period (art. 28), the base and the main add-backs (50% of representation and of passenger car costs, fines, donations above 2%), depreciation rates and the car cap, bad debts, provisions, losses carried forward for 5 years, thin capitalisation (art. 8) and the 30% EBITDA interest limit (art. 30.a), monthly advances, the PD return due 30 April, and fines. Trigger on: Croatia corporate tax, porez na dobit 2026, PD obrazac, d.o.o. tax Croatia, predujam poreza na dobit, 10% or 18% profit tax. Out of scope: transfer pricing (hr-transfer-pricing), withholding and treaties in depth (cross-border skill), VAT (croatia-vat-return), individuals (croatia-income-tax)."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/hr-corporate-income-tax"
  jurisdiction: "HR"
  tax_year: "2026"
  last_updated: "2026-12-05"
---

# Croatia: profit tax (2026) v0.6

> **Working draft.** This Guide prepares Croatian profit-tax working papers using the stated source editions and selected operative clauses below. Apply the actual taxpayer, period, transaction and evidence conditions before using a result.

This is the corporate income tax (IT-CORP) Guide for the Croatian pack. It links rather than repeats:

- Transfer pricing, the independently established applicable related-party loan rate or arm's-length method (art. 14), PD-IPO and APAs: [hr-transfer-pricing](hr-transfer-pricing.md). The original case's 2.65% remains its numerical input; this Guide does not certify that it equals an actual published 2026 rate. Where art. 14 produces non-deductible interest and withholding tax has actually been paid, Rulebook art. 37(5) requires its proportionate paid-withholding adjustment; a nominal withholding calculation is not proof of payment.
- VAT: [croatia-vat-return](croatia-vat-return.md). Individuals and sole traders on income tax: [croatia-income-tax](croatia-income-tax.md). Setting up a company: [hr-company-formation](hr-company-formation.md). Overview: [hr-tax-overview](hr-tax-overview.md).

The sources are the Tax Administration's Profit Tax Act (Zakon o porezu na dobit, "ZPD") consolidation through NN 151/25, stated effect 1 January 2026, and Profit Tax Rulebook consolidation through NN 39/26, stated effect 16 April 2026, plus the cited General Tax Act (OPZ) scopes. These are identified editions, not a certificate that no later rule can affect a transaction. Amounts are euro (EUR). The normal period is calendar 2026; a different period requires Tax Administration approval, lasts no more than 12 months and normally cannot be changed for three years (art. 29(1)–(2)).

## Who this applies to

**Profit taxpayers (ZPD art. 2).**

- Companies and other resident legal and natural persons that carry on business independently, permanently and for profit (art. 2(1)).
- A non-resident's domestic business unit is a taxpayer (art. 2(2)); the actual PE/business-unit determination follows the incorporated general-tax rules and any applicable treaty. A company registration or payment label alone does not establish that gateway.
- An individual with an independently valid election pays profit tax instead of self-employment PIT (art. 2(3)); the mandatory threshold is total receipts **above EUR 1,000,000 in the preceding tax period**, not the current year (art. 2(4)). Art. 29(5)–(6) governs the following-period start and three-year retention, subject to the authority's justified shorter-period decision. The PIT Guide handles the distinct election/intake method.
- Art. 2(5)–(7)'s public bodies and listed non-profit/similar entities are normally outside profit tax, but a qualifying economic activity whose non-taxation would confer an unjustified market advantage requires registration within eight days of starting that activity. If they do not register, the authority may determine the liability by decision. Do not treat the entity label as an unconditional exemption.
- Qualifying pension and investment funds without legal personality must be formed and operate under the applicable special law for art. 2(8)'s exclusion. Art. 2(9)'s exception concerns an **investment fund** found to exploit a tax advantage or otherwise unable to use the exclusion; it is not worded as an automatic exception for every pension fund. Actual fund qualification and its delegated implementing determination are not supplied here. Art. 2(10)'s residual untaxed entrepreneur/successor gateway also applies on its actual conditions.

**Residence (ZPD art. 3).** Legal and natural persons are resident where their seat is entered in the Croatian court/other register, or effective management and business supervision is in Croatia. Individual entrepreneurs also have art. 3(1)'s domicile/habitual-residence and registered-activity limb. Non-residence is determined under art. 3(2), including the special-law/treaty qualification. Residents' base covers domestic and foreign profit; non-residents' base covers domestic profit (art. 5(2)–(3)). Establish those facts before calculation.

**Scope boundaries.** Transfer-pricing pricing/APA execution, treaty/Directive withholding relief, tonnage tax, CFC computation and Investment Promotion/Tourism Act benefit applications are separate determinations, not outcomes supplied by this Guide. Assisted-area rules and the separate global minimum tax below are qualified statutory references; no aid, group coverage, top-up amount or special-benefit entitlement is awarded from a label.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| Profit tax rate, revenue in the period up to EUR 1,000,000 | 10% | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 28(1)) |
| Profit tax rate, revenue in the period above EUR 1,000,000 | 18% | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 28(2)) |
| Revenue tested for the rate | Published PD instruction: total revenue (line 1) less ONLY the qualifying line 28 amounts: art. 6(6) special-circumstance support and the specified art. 9(6) waived obligation. Do not exclude every grant or debt write-off. | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/pravilnik-o-porezu-na-dobit-redakcijski-procisceni-tekst/1642 (art. 47(3), points 1, 28, 43); https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (arts. 6(6)–(7), 9(5)–(6), 28) |
| Cash-basis option: prior-period revenue not above | EUR 1,000,000 | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 5(7)) |
| Representation costs added back | 50% | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 7(1)(3)) |
| Passenger car and other personal transport costs added back (not insurance or interest; only where no salary benefit is assessed) | 50% | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 7(1)(4)) |
| Qualifying promotional items, distinct from representation | EUR 22 each excluding VAT for the art. 7(6) consumer-advertising branch; the required branding/use and own-product "not for sale" branches differ | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (art. 7(6)); https://porezna-uprava.gov.hr/Propisi/Propis/pravilnik-o-porezu-na-dobit-redakcijski-procisceni-tekst/1642 (arts. 23–24) |
| Qualifying domestic public-benefit donations | Normally up to 2% of revenue of the preceding OR current period, with actual purpose/recipient/evidence and exceptions below; do not add both periods' limits | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (art. 7(7)–(9)); https://porezna-uprava.gov.hr/Propisi/Propis/pravilnik-o-porezu-na-dobit-redakcijski-procisceni-tekst/1642 (art. 30) |
| Fixed asset threshold | cost above EUR 665 and life over 1 year | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 12(3)) |
| Depreciation, buildings and ships over 1,000 GRT | 5% (20 years) | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 12(5)) |
| Depreciation, basic herd and passenger cars | 20% (5 years) | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 12(5)) |
| Depreciation, intangibles, equipment, vehicles other than cars, machinery | 25% (4 years) | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 12(5)) |
| Depreciation, computers, hardware, software, mobile phones, network equipment | 50% (2 years) | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 12(5)) |
| Depreciation, other assets | 10% (10 years) | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 12(5)) |
| Doubling of the depreciation rates | allowed | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 12(6)) |
| Car depreciation cap per vehicle (unless used only for a registered rental or transport business) | EUR 54,000 of cost | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 12(13)) |
| Bad debt write-down: days past due at period end | more than 60 days, and unpaid by the 15th day before the return is filed | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 9(1)) |
| Write-off of small time-barred debts from unrelated business debtors | up to EUR 665 per debtor per period | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 9(4)) |
| Tax-loss carry-forward supplied here | Five subsequent years, oldest first, subject to the statutory loss-preservation conditions. No carry-back/refund outcome is supplied by this method. | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (art. 17); https://porezna-uprava.gov.hr/Propisi/Propis/pravilnik-o-porezu-na-dobit-redakcijski-procisceni-tekst/1642 (art. 38) |
| Ownership-change loss restriction | More than 50% change PLUS the specified prior inactivity or subsequent substantial activity change; actual rescue/job-preservation exception and evidence apply | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (art. 17(5)–(8)); https://porezna-uprava.gov.hr/Propisi/Propis/pravilnik-o-porezu-na-dobit-redakcijski-procisceni-tekst/1642 (art. 38) |
| Thin capitalisation: shareholder holding | at least 25% of shares, capital or votes | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 8(1)) |
| Thin capitalisation: loans above which interest is not deductible | 4 times the shareholder's share of capital | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 8(1) and (3)) |
| Exceeding borrowing costs | Higher of 30% of the statutory EBITDA and EUR 3,000,000, with the actual exemptions, art. 8/14 overlap and combined current/carried-cost ceiling below; eligible excess carries for three subsequent periods | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (art. 30.a); https://porezna-uprava.gov.hr/Propisi/Propis/pravilnik-o-porezu-na-dobit-redakcijski-procisceni-tekst/1642 (art. 39.a) |
| Advances | Relevant prior-return tax BEFORE the foreign-credit deduction (published PD line 53), divided by ACTUAL business months; ordinary monthly payment by next month-end. New amount fixed on the filing-deadline day; no first changed March/April instalment is supplied here. | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (art. 34); https://porezna-uprava.gov.hr/Propisi/Propis/pravilnik-o-porezu-na-dobit-redakcijski-procisceni-tekst/1642 (arts. 47(3) point 59, 48) |
| PD return and payment | 4 months after period end: 30 April 2027 for calendar 2026 | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 35(1) and (2)) |
| Ordinary statutory withholding reference: qualifying interest and IP royalties paid to foreign non-individuals | 15%, subject to the actual source/payer/category, exceptions and separately determined treaty/Directive treatment below | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (art. 31); https://porezna-uprava.gov.hr/Propisi/Propis/pravilnik-o-porezu-na-dobit-redakcijski-procisceni-tekst/1642 (arts. 49–50) |
| Statutory withholding reference: dividends/profit shares; specified foreign-performer contract branch | 10%, only within the different statutory populations and conditions below | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (art. 31(7), (10)); https://porezna-uprava.gov.hr/Propisi/Propis/pravilnik-o-porezu-na-dobit-redakcijski-procisceni-tekst/1642 (art. 50) |
| Non-cooperative-jurisdiction withholding branch | 25% on the statutory categories and listed market-research/tax or business-advice/audit services, only with the actual location, payment-day EU-list and no-applicable-treaty conditions | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (art. 31(12)); https://porezna-uprava.gov.hr/Propisi/Propis/pravilnik-o-porezu-na-dobit-redakcijski-procisceni-tekst/1642 (art. 50(10)) |
| Fine: base not determined, tax or advance not paid on time (legal person) | EUR 260 to EUR 26,540; responsible person EUR 260 to EUR 2,650 | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 (ZPD art. 38(1) and (2)) |
| Fine: return not filed on time or not filed electronically (legal person) | EUR 660 to EUR 39,810; responsible person EUR 390 to EUR 3,980 | 2026 | https://porezna-uprava.gov.hr/Propisi/Propis/opci-porezni-zakon-redakcijski-procisceni-tekst/3155 (OPZ art. 193(1)(9), (11) and (4)) |

The source cells identify the actual published law/Rulebook bodies and completed clauses. Read each amount with the operative population, exceptions and ordering below; a rate table alone does not establish a client's liability.

## The taxable base

**Start from accounting profit.** Art. 5 starts with accounting revenue less expenses before profit tax, then applies the statutory increases/reductions. Non-business costs are not deductible. A prior-period revenue not above EUR 1,000,000 is only the cash-basis entry threshold: a VAT payer must also use VAT cash accounting; notify within 15 days of the period's start and retain the method for at least three qualifying periods. Art. 5(8)–(10)'s reconciliation is mandatory: add back relevant non-cash write-downs/provisions/unrealised FX/other non-cash expenses, decreases in operating/interest receivables and inventories, and increases in operating/interest payables; deduct the converse statutory movements and non-cash income. Track later realisation so an item is neither taxed nor deducted twice. This is a reconciled statutory cash method, not permission to replace accounting profit with bank receipts minus payments. Apply each actual adjustment, not an assumed zero.

**Main reductions (ZPD art. 6(1)).**

- Dividend/profit-share income may reduce the base only with art. 6(1)(1.1)'s actual payer-tax, comparable legal-form/tax-method and non-deduction conditions. The EU alternative has its specified tax/form, EU residence and no-third-country-treaty-residence conditions in 1.2; actual listed-form/tax qualification is an independently established input, not awarded by an EU address.
- Reverse unrealised share gains previously included in the tax base, and recoveries of written-off receivables previously included and not deducted, under art. 6(1)(2)–(3). Prior inclusion is not an assumption that cash tax was paid.
- Previously disallowed depreciation reduces the base only within art. 12's limits. Published PD point 33 requires the asset to have been fully depreciated and caps the later deduction at the art. 12(6) amount; do not claim an unrestricted catch-up deduction.
- **2026 sponsorship topic:** art. 6(1)(6)/(8) requires a qualifying domestic public-benefit purpose, the specified recipient/activity and a competent minister's recipient decision with prior Finance Minister consent. General advertising sponsorship is distinct from a donation under Rulebook art. 30(8). This Guide supplies no named-recipient decision, actual additional sponsorship deduction or external aid entitlement. Obtain independent qualification/evidence before any such adjustment; ordinary business-cost treatment is a separate question.

**Main add-backs (ZPD art. 7(1); PD lines 5 to 25).**

- Representation: normally add back 50% of the defined business-partner costs (art. 7(1)(3); PD line 6). A partner includes an existing or expected business relationship. Gifts require the Rulebook art. 23(2) absence of a legal obligation/other service connection; properly documented statutory tips have their own art. 23(3) treatment. Art. 7(6)'s own-stock products labelled "not for sale" and qualifying advertising items are separate exceptions; consumer advertising items require the statutory branding/use and EUR 22 excluding-VAT limit. Do not classify every small gift as deductible advertising.
- Personal transport: normally add back 50% of the defined staff/management own or hired vehicle costs where no salary benefit is assessed. Exclude insurance, acquisition-related interest, vehicle/vessel tax and compulsory registration fees as Rulebook art. 25(1) specifies. Its exclusive direct-business-use and qualifying employer-organised field-worker transport branches must actually apply; the latter requires seven or eight passenger seats in addition to the driver and exclusive use. The cost calculation also covers the art. 25(3)/22(3) non-deductible-depreciation branch. These are not exemptions for every company car.
- Fines imposed by an authority (point 7; PD line 11), and costs of enforced collection of tax (point 6).
- Default interest between related persons (point 8). Interest that is not deductible under the Act, including thin capitalisation and art. 14 (point 11; PD lines 15 and 16).
- Donations: the normal domestic purpose/recipient limit is 2% of the preceding OR current period's revenue, with actual evidence; amounts benefiting the taxpayer/related person are added back. Above-limit strategic gifts require the specified ministry/Government decision and recipient certificate; food gifts have their own external statutory qualification/evidence route. The actual health-cost branch requires unmet insurance/personal financing, payment to the recipient/health institution's account and credible records. Report the required totals/recipient amounts under Rulebook arts. 30 and 47(5). No strategic/food/special recipient entitlement is supplied here from a pointer.
- Hidden profit distributions and private withdrawals found in an audit, with the VAT, income tax and contributions on them (point 12).
- Add back shortages above the applicable chamber limits where the statutory conditions apply, and other costs not directly connected with earning profit. This Guide supplies no unquoted chamber shortage percentage or actual loss valuation.
- Art. 7.a disallows improper rewards, gifts or other benefits that can be sanctioned under criminal law, regardless of value. A mere accounting label does not determine that criminal-law predicate.

Where PIT is properly computed AND paid on the item, art. 7(2) removes the relevant add-back except for points 9 and 12. Do not infer this exception merely from describing a payment as a benefit.

**Depreciation (ZPD art. 12).** Use straight-line acquisition cost asset by asset. The table gives statutory rates, which may be doubled; if lower depreciation is actually booked, that lower amount is the recognised expense. Start on the first day of the month after use begins; on disposal/destruction, apply the statutory end-of-use-month and unamortised-cost/revaluation rules. Do not depreciate land, forests/similar renewable resources, financial assets, cultural monuments/art, written-off assets or assets not used for the business. The EUR 54,000 personal-transport cost cap has only its exclusive registered-rental/transport exception. For the defined leisure boats/aircraft/apartments/holiday homes, registration and annual revenue of at least 7%/5% of cost are separate mandatory gates; failure adds back depreciation AND related costs. Fully depreciated assets retain the operating-cost gate; leased qualifying assets require revenue at least equal to rental costs or rent/related costs are added back. Apply the statutory asset definitions/exceptions and revaluation limits. No client asset classification or missing revenue is invented.

**Bad debts, stock, provisions (ZPD art. 9 to 11).**

- Trade-receivable write-downs require the debt to have been booked as income, more than 60 days past due at period-end and unpaid by the 15th day before filing. Take the required prudent collection steps: lawsuit/enforcement/bankruptcy claim or a settlement with an unrelated debtor under the special bankruptcy, arbitration or mediation rules. Restore a previously deducted write-down when limitation arrives without the required steps. The unrelated time-barred business-debtor exception is EUR 665 TOTAL per debtor per period, not EUR 665 for every invoice; the non-business individual branch is EUR 40 with its total year-end-debt condition. Art. 9(8) separately permits the write-off only for a receivable booked as revenue FROM AN UNRELATED PERSON, with proof that the specified collection-proceeding costs exceed the debt or that prudent collection actions established final uncollectibility. Credit-institution waivers and consumer/systemic insolvency write-offs have their own actual statutory conditions; no such entitlement is awarded from this general rule. Keep the Rulebook art. 33 evidence and add back excess write-offs.
- Art. 10 recognises stock/financial-asset value-reduction expense in the period the asset is sold or otherwise used. Stock shortages have art. 10(2)'s actual chamber-limit/VAT conditions; this Guide supplies no unquoted shortage percentage or standalone destruction procedure. Statutory bad-debt/financial-write-off exceptions require their actual art. 9/Rulebook art. 33 conditions. Do not turn the general realisation rule into a prohibition of every qualifying debt write-off or a deduction for every unrealised financial loss.
- Provisions are deductible only within art. 11, not because a contract uses that label. Warranty provisions need the contract/experience or supported estimated-cost basis, no third-party recovery right and reversal on expiry. Litigation provisions require proceedings against the taxpayer started by the 15th day before filing, the sued amount plus qualifying litigation costs excluding interest, and reversal on final judgment, arbitral award or settlement IN MEDIATION; the specified statutory arbitration/mediation branches also apply. Resource-restoration provisions remain the distinct law/contract-conditioned art. 11(2) category; no project-specific restoration calculation is supplied here. Severance follows the established next-period plan. Qualifying unused-leave provisions reverse in the next period; use/reversal must not tax or deduct the same item twice. Bank/insurance special limits require independently established special-law qualification.

**Losses (ZPD art. 17; Rulebook art. 38).**

- A negative tax base is a loss. Use the five SUBSEQUENT years, oldest first, preserving the original loss vintage; a 2021 loss's ordinary window is 2022–2026, whereas 2020's ended after 2025. Legal-successor and changed-period rules in Rulebook art. 38 apply; a transition period shorter than six months and the new period count as one year. This method supplies no carry-back or associated refund outcome.
- More than 50% ownership change does not cancel losses alone: the specified two-period prior inactivity OR substantial activity change within two periods after must also apply. Actual activity change is not limited to a registered classification change. Apply the statutory reversal in the period the right ends. The rescue/job-preservation exception requires credible supporting records; no actual rescue finding is invented.

**Thin capitalisation (ZPD art. 8; Rulebook art. 32).** The actual shareholder/member must hold at least 25% of capital/shares/votes, with third-party guaranteed and related-person loans included. Test excess above four times that holder's relevant capital share at any time in the loan period. Use the statutory AVERAGE of paid-up capital, retained earnings and reserves at the last day of each month of the tax period (art. 8(3)), with the holder's relevant share and Rulebook art. 32(2)–(3)'s loan-period/changing-share calculation; one year-end balance is insufficient. The financial-organisation lender, capital-PIT and domestic profit-taxpayer exceptions must actually apply. Use the loan amounts/duration and actual deductible interest; no lender qualification or cash-tax fact is assumed.

**Interest limitation (ZPD art. 30.a; Rulebook art. 39.a).**

- Exceeding costs are total statutory borrowing costs above taxable interest/equivalent income, floored at zero. Costs include the art. 30.a(3) financing equivalents, fees, capitalised interest/depreciation, related FX/hedges and guarantees where applicable. The ceiling is the higher of 30% of the statutory EBITDA and EUR 3,000,000.
- Art. 30.a(4) uses only TAXABLE income in the EBITDA calculation: profit before tax plus tax-recognised depreciation and TOTAL borrowing costs. Remove non-taxable income as required without removing it twice; do not silently relabel the original accounting-profit input as a proved tax-adjusted base or assume unprovided components are zero.
- The standalone exception requires no accounting consolidation group, no associated person under the incorporated 25% direct/indirect/common vote/capital/profit tests, no PE and no loans to/from members. The financial-company exception has the statutory regulated-entity population. Qualifying long-term public infrastructure can exclude its loans only with all project/operator/cost/asset/income EU conditions and exclusion of the corresponding project income from EBITDA. No regulated status or infrastructure benefit is awarded from a label.
- Calculate the art. 30.a excess, then subtract the amounts already added back under arts. 8/14 so the same cost is not disallowed twice, floored at zero. Carry eligible excess for the next three periods only within the combined current/carried-cost annual ceiling. Keep the actual vintage/unused-cost schedule and required written calculation explanation; no unquoted FIFO rule for interest is invented.

**Tax due.** Apply the actual 10%/18% revenue test to the positive base after eligible losses. Published PD order is liability (44), properly qualified reliefs (52), tax BEFORE foreign credit (53), eligible foreign credit (54), tax payable floored at zero (55), then ACTUALLY paid advances (56) and balance/refund (57/58). The statute's Vukovar zero-tax and development-group-I 50%-of-prescribed-rate references require activity location, more than five indefinite employees, over 50% with actual domicile AND stay in the qualifying areas, and the statutory minimum nine months' qualifying employment/residence/stay in that period; de-minimis and implementing qualifications remain mandatory. No actual area/Investment Promotion/Tourism aid entitlement is supplied here without independent full qualification. A refund remains subject to the proper request/account-record/OPZ procedure, not an automatic cash award.

## Deadlines and filing

- **Registration:** establish the actual tax-register record and relevant taxpayer/activity status before filing. This Guide does not establish automatic tax enrolment merely from company registration. Art. 2(7)'s specified public/non-profit economic-activity population must register within eight days of starting that activity; the authority's determination branch is separate. Company formation/registration execution belongs with [hr-company-formation](hr-company-formation.md).
- **Advances:** ordinary monthly payment is due by month-end for the preceding month. Use the relevant prior-return tax BEFORE foreign credit (published PD line 53), divided by ACTUAL business months, not an automatic twelve or the post-credit balance. Rulebook art. 48(1) fixes the return amount on the last filing-deadline day (30 April for this calendar-year reference). The specific first changed March/April instalment is not supplied here: establish the actual applicable calendar/account determination before paying that instalment. An authority decision may alter amount/payment period and binds until the next return; seasonal schedules preserve the total. A new business has no compulsory advance until its first return, but individual PIT-to-profit-tax transitions have their separate prior-PIT-advance rule. Bankruptcy/liquidation and independently qualified exemption branches have their stated exceptions; actual loss-right expiry can invoke an assessed amount. Reduction requests need reasons/current-prior financials or the specified force-majeure evidence; no request approval is promised.
- **PD return (Prijava poreza na dobit).** Filed within 4 months after the period ends: by **30 April 2027** for calendar 2026 (ZPD art. 35(1)). The tax shown is due on the last day of that deadline (art. 35(2); art. 32(2) as amended by NN 151/25). Cash-basis taxpayers file form PD-NN instead (Rulebook art. 46(1)).
- **Electronic filing for everyone.** From 2026 every taxpayer must file the PD return electronically through e-Porezna. NN 151/25 deleted the words that limited this duty to large and medium-sized businesses (ZPD art. 35(3); Rulebook art. 46(3)).
- **Attachments:** submit the balance sheet/P&L and the actual applicable relief, overpayment-direction, related-party, CFC, contribution and other statutory reports. Timely FINA delivery can count as delivery, but the authority may still request the statements. The defined non-profit partial-activity population has its own reporting basis. Actual excess-interest carry deductions require the unused-cost schedule and written explanation. A form/report pointer is not proof of a substantive benefit or future live schema.
- **Overpaid advances:** the balance is determined at the statutory filing-deadline day. A request or valid next-period direction follows art. 35(5)/published PD 58 and the actual tax-account/OPZ procedure; no refund amount or payment date is awarded without those records.
- **Short periods:** identify the actual art. 29(3) event. Art. 35(7)'s 30-day branch references merger/division and the specified bankruptcy-opening event; it does not supply the old blanket 30-day outcome for opening liquidation here. End-of-liquidation/other cessation under points 7/8 has the eight-day branch and the Rulebook art. 46(6)–(7) actual cessation-date evidence. The return for the period before that event must precede or accompany the event-period return, with tax due on the last relevant return's deadline unless already due earlier. Art. 29(4)'s specified outbound-seat/merger-or-division/ending-liquidation/cessation procedures require 30-day advance notice and adviser details if involved; art. 39(1)'s later eight-day change notice is a separate duty. An opening-liquidation calendar not established by these clauses must be independently determined; this Guide supplies no such dated outcome.
- **No return filed:** the authority may estimate using the statutory available prior revenue/liabilities/assets/bank data. Where the actual objective non-entrepreneur behaviour gateway applies, art. 35(9) permits its cessation-style estimate. No liability is inferred from a bank balance alone.

## Penalties and interest

- **Late-payment interest:** use the full OPZ art. 130 ordinary due-day/audit branch and its actual exceptions. This Guide supplies no actual 2026 tax-debt interest percentage or amount; obtain the legally applicable rate/period and actual payment/assessment data before calculating it. A historical private-law or obsolete decree rate is not substituted.
- **Profit Tax Act fines:** art. 38 applies EUR 260–26,540 to the actual legal/natural profit taxpayer for its enumerated base/withholding/tax/advance/change-notice offences, with EUR 260–2,650 for the responsible person in a legal entity. Its repeated-offence branch is EUR 390–39,810 and EUR 390–3,980 respectively. Establish the actual capacity, offence and repeated-offence predicate; these are not amounts to add automatically.
- **OPZ fines:** art. 193(1)(9)/(10)/(11)/(14) covers the actual late-return, missing-attachment, electronic-filing and requested-data offences. The legal-person range is EUR 660–39,810 and responsible-person range EUR 390–3,980; actual repeated offences carry EUR 1,060–53,080 and EUR 660–6,630 respectively. The full statute distinguishes other natural/business-person populations. No automatic or combined fine is awarded.
- The stated offence ranges are selected case by case; interest, estimation and fines are distinct consequences. This Guide supplies no additional percentage surcharge or general assertion that no other statutory consequence can apply.

## Cross-border points

- **Non-residents:** the actual Croatian business-unit gateway and domestic attributable profit must be established under the incorporated general-tax/treaty rules. Art. 5(3) does not itself prove a PE or its attributable amount; see [hr-transfer-pricing](hr-transfer-pricing.md) and [hr-cross-border](hr-cross-border.md).
- **Withholding framework:** the statutory ordinary 15% interest/IP and 10% dividend/profit-share rates concern actual taxable non-resident profit and the defined foreign non-individual/payer populations. Apply the trade-credit-for-business-goods, foreign-bank/financial-institution, corporate/government-bond and finance-lease interest exceptions where actually qualified. Exclude VAT from the royalty base as prescribed; software acquisition for use differs from the protected-right distribution/development branch. Non-cash settlement can be payment. Domestic-PE attribution, foreign-performer agency/contract/payer and eight-day data rules have their own branches. The 25% service branch requires the actual payment-day EU list and no applicable treaty; this Guide does not determine list membership or treaty/Directive relief/execution. Do not apply blanket advisory/audit 15% or infer that a service label proves an exemption. The payer's annual payment/tax/recipient schedule accompanies its profit return.
- **Foreign tax:** art. 30 requires the qualifying foreign PE's books/return/payment, positive base included in the SAME period and the actual-paid/no-refund certificate gateway. Apply the domestic-rate-on-foreign-base, total Croatian liability and actual-paid caps. Treaty withholding concerns INCLUDED income in the same period and the treaty conditions. Where the actual foreign withholding/other income tax concerns income INCLUDED in this base and is outside a treaty's coverage or no treaty exists, art. 30(5) permits a SAME-period base deduction, not a second credit. Rulebook art. 52 requires the certified foreign return, certified translation and payment proof for the PE; excess credit cannot reduce the base, total credits across countries cannot exceed domestic liability, and a later foreign-authority tax change must be notified within 30 days. Actual treaty, tax paid, refund rights and missing amounts are not assumed.
- **Anti-abuse:** art. 5.a denies the specified domestic/treaty benefits where a main purpose is that advantage and the arrangement lacks valid commercial reasons reflecting economic reality. CFC income/reporting and hybrid/exit rules are distinct determinations outside the supplied computation; a PD-line pointer is not a client inclusion or exclusion finding.

### Large groups: the separate minimum global profit tax

The separate 15% minimum-global-profit-tax regime is a boundary to this ordinary PD method, not a top-up calculation. Establish actual group/entity coverage, jurisdiction, exclusions/elections, governing accounting/data and external implementing qualifications independently before applying it; a company's own revenue alone does not settle the group test.

- **Scope reference:** art. 5 tests UPE consolidated group revenue, INCLUDING excluded-entity revenue, of at least EUR 750,000,000.00 in at least two of the four immediately preceding fiscal years, with proportionate adjustment for short/long tested years. Art. 4's actual/counterfactual consolidated-group, constituent, PE and UPE definitions and art. 5(3) excluded-entity/95%/85% purpose/income/election gateways also apply. This is not an actual fund/entity exemption or group-coverage award. The statutory minimum is 15%; QDMTT's actual low-effective-rate population/priority is distinct from IIR/UTPR allocation. [Law arts. 4–5, 13](https://narodne-novine.nn.hr/clanci/sluzbeni/2023_12_155_2362.html), [2025 amender](https://narodne-novine.nn.hr/clanci/sluzbeni/2025_12_151_2260.html).
- **Effective-period reference:** general fiscal years begin from 31 December 2023; the UTPR branch normally begins from 31 December 2024, with art. 56(1)'s specified six-year-deferral Member-State exception for the fiscal year beginning 31 December 2023. Its amended filing-designation/zero-UTPR-percentage conditions must actually apply; no foreign deferral election is invented. [Arts. 56, 61](https://narodne-novine.nn.hr/clanci/sluzbeni/2023_12_155_2362.html); [2025 amender art. 10](https://narodne-novine.nn.hr/clanci/sluzbeni/2025_12_151_2260.html).
- **CIT non-deductibility:** the top-up tax liability cannot reduce the profit-tax base under new art. 5(7). Do not add an amount twice if it never reduced the starting accounting/base figure. No actual top-up liability is supplied here. [2025 amender art. 1](https://narodne-novine.nn.hr/clanci/sluzbeni/2025_12_151_2260.html).
- **Filing/payment references:** the information-return/notice duty normally uses 15 months after fiscal year-end, with actual qualified foreign/substitute filing and notification conditions, and the amended responsible-RH-subgroup designation/combined-return rules. Statutory DP1 is due within that period and paid within 30 days after its deadline; DP2 is due 30 days after that period and paid within 30 days after its own deadline. The jurisdiction's FIRST in-scope transition year instead uses 18 months for DP1/relevant notice and 30 days thereafter for DP2. Apply the actual responsible entity, correction, joint-liability and data-availability conditions; no live form, foreign exchange availability, actual filing deadline or payment amount is awarded. [Law arts. 46, 48–49, 53(1), 58](https://narodne-novine.nn.hr/clanci/sluzbeni/2023_12_155_2362.html); [2025 amendments](https://narodne-novine.nn.hr/clanci/sluzbeni/2025_12_151_2260.html); [2026 Ordinance arts. 1–13](https://narodne-novine.nn.hr/clanci/sluzbeni/2026_05_53_665.html).
- **Fine reference:** EUR 3,000.00–100,000.00 applies only to the specified responsible/constituent subject and enumerated failure to file the art. 48/49 returns properly/on time, determine/pay the required liability, or appoint the responsible subject by the actual deadline. It is not a general automatic charge on every group entity. [2025 amender art. 8](https://narodne-novine.nn.hr/clanci/sluzbeni/2025_12_151_2260.html).
- **Carve-out percentage reference:** for the particular fiscal-year-start category specified in art. 54's 2026 row (beginning from 31 December 2026), the published payroll/tangible-asset percentages are 9.4% / 7.4%, replacing the 5% end-state reference. Do not apply that row automatically to a calendar year starting 1 January 2026. Actual eligible bases, exclusions, elections and external implementing rules are not supplied here; no carve-out amount is computed. [Art. 54](https://narodne-novine.nn.hr/clanci/sluzbeni/2023_12_155_2362.html).

Effective-rate/top-up formulas, safe-harbour applications, actual eligible-base calculations and external OECD/administrative-cooperation/form execution are outside this Guide's supplied method. The statutory percentages and filing references above do not turn the ordinary PD tax into a proved top-up liability or a group-compliance determination.

## Worked examples

### Example 1: small d.o.o. at 10% with add-backs and a loss

A Croatian d.o.o. has 2026 revenue of EUR 600,000 and accounting profit of EUR 80,000. Its books show EUR 4,000 of representation (client lunches and gifts), EUR 6,000 of fuel, servicing and depreciation on the director's car with no salary benefit assessed, and a EUR 500 traffic fine. It has a EUR 10,000 tax loss from 2023. Its 2024 and 2025 returns each showed tax of EUR 6,000; the original scenario stipulates that every 2026 advance was EUR 500. These original financial facts are unchanged. The following worksheet is conditional on the stated car/representation classification, a still-available qualifying loss, the correct revenue test, twelve ACTUAL business months for the new-advance denominator, the stated advances ACTUALLY paid, and no other required base adjustments, reliefs or credits changing the result. The books, prior returns and calendar-year label alone do not establish those conditions.

1. Representation add-back: 50% of EUR 4,000 = EUR 2,000 (ZPD art. 7(1)(3); PD line 6).
2. Car add-back: 50% of EUR 6,000 = EUR 3,000 (art. 7(1)(4); line 7). No insurance or interest is in the EUR 6,000.
3. Fine: EUR 500 in full (art. 7(1)(7); line 11).
4. Base before losses: EUR 80,000 + 2,000 + 3,000 + 500 = EUR 85,500. Less the 2023 loss, still inside 5 years: EUR 75,500 (art. 17(2)).
5. Revenue is up to EUR 1,000,000, so the rate is 10% (art. 28). Tax: EUR 7,550.
6. On the original stipulated paid-advance facts, 12 × EUR 500 = EUR 6,000. If all preceding conditions hold, the conditional EUR 7,550 tax less those payments gives EUR 1,550 payable by the calendar-year filing deadline, 30 April 2027 (art. 35(2) and (4)); the actual tax-account record and applicable deadline remain required.
7. If the original model's twelve months are the ACTUAL business months and EUR 7,550 is the relevant prior-return tax BEFORE foreign credit (PD line 53), its new-monthly-advance workpaper is EUR 7,550 / 12 = EUR 629.17 displayed to two decimals (art. 34(1); PD line 59). Rulebook art. 48(1) fixes the return amount on 30 April 2027 for this calendar-year reference. The two-decimal display is not a proved assessment-rounding rule, and this calculation supplies no actual first changed March/April instalment calendar.

```oa-check
name: Croatian d.o.o., revenue EUR 600,000, profit EUR 80,000, 2023 loss EUR 10,000 (2026, 10% rate)
inputs:
  profit: 80000
  representation: 4000
  car_costs: 6000
  fine: 500
  loss_bf: 10000
  monthly_advance: 500
steps:
  - add_representation: representation * 50 / 100
  - add_car: car_costs * 50 / 100
  - base_before_loss: profit + add_representation + add_car + fine
  - base: base_before_loss - loss_bf
  - tax: base * 10 / 100
  - advances_paid: monthly_advance * 12
  - balance_due: tax - advances_paid
  - new_monthly_advance: round(tax / 12, 2)
expected:
  add_representation: 2000
  add_car: 3000
  base_before_loss: 85500
  base: 75500
  tax: 7550
  advances_paid: 6000
  balance_due: 1550
  new_monthly_advance: 629.17
```

### Example 2: 18% company with a thin-capitalised loan from a foreign parent

A Croatian d.o.o. with 2026 revenue of EUR 5,000,000 and accounting profit of EUR 400,000 is wholly owned by an Austrian parent. The parent lent it EUR 2,000,000, outstanding all year at the original stipulated 2.65%, so interest is EUR 53,000. The original 2.65% remains a financial input; this Guide does not establish equality with the actual published related-party rate or an actual zero art. 14 adjustment. Establish that treatment independently under the published-rate or properly supported arm's-length route (see [hr-transfer-pricing](hr-transfer-pricing.md)). The company's capital, retained earnings and reserves are EUR 300,000 at each month end. It also booked EUR 10,000 of representation. The following original block is a conditional arithmetic model: lender/loan qualification, actual rate treatment, all statutory financing costs and taxable-interest offsets, tax-recognised EBITDA components, other adjustments and credits are not invented from these facts. Accounting profit remains the original EUR 400,000 input; it is not silently relabelled a proved tax-adjusted interest-limit base.

1. The parent's 100% holding exceeds the art. 8 threshold of at least 25%, but the actual loan/lender and statutory exceptions must still be established. Foreign residence alone does not exclude the financial-organisation or other applicable art. 8/Rulebook art. 32 exceptions. The following EUR 21,200 thin-cap arithmetic applies only if this loan actually falls within that disallowance.
2. Allowed loan: 4 x EUR 300,000 = EUR 1,200,000. Excess loan: EUR 800,000 (art. 8(1) and (3)).
3. Interest on the excess: EUR 53,000 x 800,000 / 2,000,000 = EUR 21,200, added on PD line 15.
4. Art. 30.a must be assessed separately. Group membership alone does not prove every operative condition or exclude all statutory exceptions. The known EUR 53,000 is gross interest, not a proved complete net-exceeding-cost figure. IF it comprises all relevant statutory borrowing costs, any actual non-negative taxable-interest offset leaves that component below EUR 3,000,000; unprovided other costs, carry-forwards or qualification are not assumed zero. Only after the full current/carried-cost and applicable-ceiling calculation can an actual additional disallowance be settled. Subtract the already disallowed EUR 21,200 under art. 8 from any overlapping art. 30.a excess under paragraph 11, floored at zero, rather than disallowing it twice. The original block below assumes no additional art. 14/30.a amount; it does not establish that legal result.
5. Representation: 50% of EUR 10,000 = EUR 5,000.
6. Conditional on the actual thin-cap disallowance above, no additional art. 14/30.a or other base adjustment and no differing relief/credit, the unchanged arithmetic is EUR 400,000 + 21,200 + 5,000 = EUR 426,200. With the proper rate-test revenue above EUR 1,000,000, 18% gives EUR 76,716. This is not an assessed company liability or evidence that unprovided inputs are zero.
7. The original non-bank interest-payment branch gives the nominal arithmetic EUR 53,000 × 15% = EUR 7,950 BEFORE any EU Directive or treaty relief. It is usable only IF the actual foreign non-individual recipient, taxable source/payment, payer/PE attribution and absence of every applicable art. 31 interest exception are independently established. Being a foreign parent or not a bank does not itself settle financial-institution or other exemptions. No actual withheld payment, treaty/Directive eligibility, beneficial treatment or missing document is invented; establish the full cross-border method before paying.

The original loan and capital remain constant all year. With actual changes, apply the statutory anytime loan-excess test and the statutory AVERAGE of the relevant month-end paid-up capital, retained earnings and reserves, retaining Rulebook art. 32(2)–(3)'s loan-period/changing-share calculation; do not test changing loans only at year-end (art. 8; Rulebook art. 32).

```oa-check
name: 18% company, EUR 2,000,000 loan from 100% foreign parent, capital EUR 300,000 (2026)
inputs:
  profit: 400000
  loan: 2000000
  rate_pct: 2.65
  capital: 300000
  representation: 10000
steps:
  - interest: loan * rate_pct / 100
  - allowed_loan: capital * 4
  - excess_loan: max(loan - allowed_loan, 0)
  - thin_cap_addback: interest * excess_loan / loan
  - add_representation: representation * 50 / 100
  - base: profit + thin_cap_addback + add_representation
  - tax: base * 18 / 100
  - wht_before_relief: interest * 15 / 100
expected:
  interest: 53000
  allowed_loan: 1200000
  excess_loan: 800000
  thin_cap_addback: 21200
  add_representation: 5000
  base: 426200
  tax: 76716
  wht_before_relief: 7950
```

## Ask the client first

1. Obtain actual total/current and preceding-period revenue, the specific qualifying support/waived-debt amounts and their bases; use the proper rate-test and cash-basis thresholds, not every grant/write-off.
2. Establish accrual or valid cash-basis election/retention, VAT cash qualification if applicable, and the full movement/non-cash reconciliation. Obtain actual business months, prior tax BEFORE foreign credit, paid advances and any authority payment/adjustment decision; do not infer them from a calendar-year address.
3. Preserve every loss vintage, prior use, period length, ownership/activity changes and any actually documented rescue/job-preservation exception.
4. Obtain the business-purpose/benefit and expense records, car cost/depreciation/use/qualification, paid insurance/interest/registration costs, actual donation/sponsorship recipient/decision/evidence, and provision calculation/reversal evidence. Do not infer that an amount qualifies because it appears in the books.
5. Obtain all relevant loans/guarantees, lender/member categories, actual dates/balances/rates, month-end equity/share changes, net taxable interest/equivalents, statutory borrowing-cost/depreciation/EBITDA components and carry vintages. The original 2.65% is not a source of current market-rate qualification.
6. Obtain actual foreign income/payment/PE/treaty/beneficial treatment, included base, foreign tax paid/refund rights and certified evidence; separately establish any special-area/investment/tourism/sponsorship aid qualification. For the separate global-minimum boundary obtain the UPE/group tree and relevant prior-year consolidated/first-in-scope data; no group liability is inferred from the two examples.

## Sources

| Source | URL | Read on |
|---|---|---|
| Profit Tax Act, publisher consolidation through NN 151/25, stated effect 1 Jan 2026; selected operative ordinary CIT clauses and direct incorporated definitions | https://porezna-uprava.gov.hr/Propisi/Propis/zakon-o-porezu-na-dobit-redakcijski-procisceni-tekst/1641 | 2026-12-05 |
| NN 151/2025-2261, full arts. 1–13/effect, ordinary 2026 changes | https://narodne-novine.nn.hr/clanci/sluzbeni/2025_12_151_2261.html | 2026-12-05 |
| Profit Tax Rulebook, publisher consolidation through NN 39/26, stated effect 16 Apr 2026; selected arts. 22(3), 23–25, 30, 32–33, 36–38, 39.a, 46–48, 49–50, 52 | https://porezna-uprava.gov.hr/Propisi/Propis/pravilnik-o-porezu-na-dobit-redakcijski-procisceni-tekst/1642 | 2026-12-05 |
| Minimum-global-tax Law NN 155/2023: selected scope/definitions/13/46/48–49/53(1)/54/56–58/61 BOUNDARY clauses, not top-up computation | https://narodne-novine.nn.hr/clanci/sluzbeni/2023_12_155_2362.html | 2026-12-05 |
| Minimum-tax amender NN 151/2025-2260, full arts. 1–12/current changes/effect | https://narodne-novine.nn.hr/clanci/sluzbeni/2025_12_151_2260.html | 2026-12-05 |
| Minimum-tax Ordinance NN 53/2026, full arts. 1–13, printed DP1/DP2/reference timing; external formulas/data/form execution not supplied | https://narodne-novine.nn.hr/clanci/sluzbeni/2026_05_53_665.html | 2026-12-05 |
| OPZ, publisher consolidation through NN 151/25: completed 4/74–74.a/130 reused; newly completed full 193; ZUP 80–81 deadline-counting scope reused | https://porezna-uprava.gov.hr/Propisi/Propis/opci-porezni-zakon-redakcijski-procisceni-tekst/3155; https://narodne-novine.nn.hr/clanci/sluzbeni/2009_04_47_1065.html | 2026-12-05 |

Not yet confirmed: this Guide supplies no actual 2026 tax-debt interest rate, specific first changed advance-instalment calendar, current published related-party-rate equality, actual external-benefit/recipient qualification or live future filing schema. These are explicit boundaries in the relevant methods, not substitutes for them. The official return page read here expressly concerns 2025 income/2026 filing, not a future 2027 service: https://porezna-uprava.gov.hr/hr/prijava-poreza-na-dobit-pd/3958.

> Contributed by OpenAccountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-05. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `hr-corporate-income-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/hr-corporate-income-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
