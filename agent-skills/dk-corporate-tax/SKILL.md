---
name: dk-corporate-tax
description: "Danish corporate income tax (selskabsskat) for companies resident in Denmark (A/S, ApS and other limited companies) and for permanent establishments of foreign companies, income year 2026. Covers the 22% rate (Selskabsskatteloven § 17) and the higher rate for financial companies, the taxable base, participation exemption for subsidiary and group shares, loss carry-forward with the DKK 21,830,700 limit and the 60% rule, mandatory national joint taxation (sambeskatning) and the administration company, the interest limitation rules, acontoskat in March and November, the restskattetillæg, the oplysningsskema deadline, exit tax and withholding on outbound dividends, interest and royalties. Trigger on: Danish corporate tax, selskabsskat, ApS tax, acontoskat, sambeskatning, underskudsfremførsel, rentefradragsbegrænsning, udbytteskat, Denmark 22%. Out of scope: individuals and the self-employed (dk-income-tax), shareholders' share income (dk-capital-gains), VAT (denmark-vat-return), payroll, t"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/dk-corporate-tax"
  jurisdiction: "DK"
  tax_year: "2026"
  last_updated: "2026-12-04"
---

# Denmark: corporate income tax (selskabsskat) v0.5
> **General reference only.** This Guide has not been reviewed for a particular company's facts, elections, deadlines or filings. Establish the applicable legal population and the company's facts before using a calculation.

Tax year: income year 2026 (indkomståret 2026). For a different financial year (forskudt indkomstår), use the calendar income year that it replaces (Selskabsskatteloven, SEL, § 29 A, stk. 1). Currency: DKK. Authority: Skattestyrelsen. The ordinary corporate provisions below use SEL, LBK nr. 984 of 15 October 2026. Source dates and the separate historical 2025 annual rates appear below.

See also: dk-income-tax (individuals and the self-employed), dk-capital-gains (individual share gains), denmark-vat-return (VAT).

## Who this applies to

**Resident companies.** SEL § 1 covers registered A/S and ApS and the other qualifying limited-liability, capital-participation entities. For the entities within § 1, stk. 6, Danish registration or the actual place of management establishes residence, subject to its treaty-residence exception. Compute income under the general tax rules, with SEL § 8's territorial exclusions for foreign permanent establishments and real property. Those exclusions have exceptions, including international joint taxation and CFC income; they are not a general foreign-income exemption.

**Foreign companies with Danish income.** Apply the actual SEL § 2 source and population tests:
- Danish permanent-establishment business, including construction or installation from its start under domestic law. Apply the treaty restriction where relevant. Fixed-place, preparatory/auxiliary, fragmentation and dependent-agent rules must be tested; a related entity or contract alone does not establish the result. Attribute only the income of the Danish establishment on the statutory independent-enterprise basis.
- Danish real property and its connected activity.
- Dividends, controlled-debt interest and royalties within the particular statutory taxable populations. Withholding and final tax are distinct; see Cross-border points.

**Transparent entities.** Establish the entity's actual classification first. SEL § 2 C can instead tax a Danish transparent entity or branch where the statutory related-owner/foreign-treatment gateway is met: **at least 50%** of votes, capital or profit rights, directly or indirectly and with the required aggregation. The law has alternative foreign-owner treatment tests, a collective-investment exception and a main-purpose qualification for the specified minority interests. Do not infer reclassification merely from a partnership label or foreign ownership.

**Out of scope here:** cooperative-tax computations, foundations, investment-company and investment-institution regimes, tonnage tax and hydrocarbon tax. SEL § 17 adds 3 percentage points to the ordinary corporate rate for the specified hydrocarbon income; this Guide does not calculate that separate regime.

## Rates, bands and thresholds

These amounts apply only after the population, deduction and group conditions in the following method are met.

| Item | Rate or amount | Tax year | Source |
|---|---|---|---|
| Ordinary corporate income tax | 22% of taxable income | 2026 | SEL § 17; https://www.retsinformation.dk/eli/lta/2026/984 |
| Financial companies within SEL § 17 A | Adjust positive and negative taxable income by 26/22; effective 26% on positive income, subject to the statutory allocation and exclusions | 2026 | SEL § 17 A; https://www.retsinformation.dk/eli/lta/2026/984 |
| Taxable-income rounding | Down to the nearest DKK 100 before calculating tax | 2026 | SEL § 22; https://www.retsinformation.dk/eli/lta/2026/984 |
| Municipal allocation | 14.24% of the collected corporate tax is allocated under SEL § 23, subject to its exceptions; it is not another company profit-tax charge | 2026 | SEL § 23; https://www.retsinformation.dk/eli/lta/2026/984 |
| Available loss: full offset threshold | DKK 21,830,700; indexed 2010 base DKK 15.9m | 2026 | SEL § 12; https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/selskabsskatteloven |
| Available loss above that threshold | Offset at most 60% of the income above the threshold | 2026 | SEL § 12; https://www.retsinformation.dk/eli/lta/2026/984 |
| Thin capitalisation | Controlled debt over DKK 10m and debt/equity over 4:1, with the full § 11 qualifications | 2026 | SEL § 11; https://www.retsinformation.dk/eli/lta/2026/984 |
| Asset-test safeguard | DKK 21.3m of otherwise qualifying net financing expenses | 2026 | SEL § 11 B; https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/selskabsskatteloven |
| Asset-test standard rate | 4.2% | 2026 | SEL § 11 B; https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/selskabsskatteloven |
| EBITDA limitation | 30% of taxable EBITDA; DKK 22,313,400 safeguard does not make otherwise disallowed costs deductible | 2026 | SEL § 11 C; https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/selskabsskatteloven |
| Ordinary acontoskat | Total 50% of the relevant average tax, divided into two equal instalments; statutory DKK 1,000 rounding and DKK 2,000 minimum | 2026 | SEL § 29 A, stk. 2; https://www.retsinformation.dk/eli/lta/2026/984 |
| Residual-tax surcharge | 6.6%, historical illustration only | 2025 | https://info.skat.dk/data.aspx?oid=2459998 |
| Overpayment compensation | 2.8%, historical illustration only | 2025 | https://info.skat.dk/data.aspx?oid=2459998 |
| Voluntary-payment adjustment after 20 March/by 20 November | 0.7%, historical illustration only | 2025 | https://info.skat.dk/data.aspx?oid=2459998 |
| Voluntary-payment adjustment after 20 November/by 1 February | 1.3%, historical illustration only | 2025 | https://info.skat.dk/data.aspx?oid=2459998 |
| Ordinary plant and machinery pool | Up to 25% of the actual depreciable pool | 2026 | Afskrivningsloven (AL) § 5; https://www.retsinformation.dk/eli/lta/2025/1222/xml |
| Small assets | DKK 36,000 limit, subject to the aggregation and use conditions | 2026 | AL § 6; https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/afskrivningsloven |
| Qualifying buildings/installations | Up to 3% straight line; qualifying pre-1 January 2023 acquisitions retain the 4% rule | 2026 | AL §§ 14–17; https://www.retsinformation.dk/eli/lta/2025/1222/xml |
| Late company return | DKK 400 per day, maximum DKK 10,000 per late company; statutory relief can apply | 2026 | SKL § 73 as amended; https://www.retsinformation.dk/eli/lta/2025/16 |
| Late-payment monthly basis | 0.1% | 2026 | https://info.skat.dk/data.aspx?oid=2459995 |
| Addition to monthly interest rate | 0.85 percentage points (0.85% rate component) | 2026 | https://www.retsinformation.dk/eli/lta/2024/1694#P1 |
| Late-payment monthly rate, computed | 0.1% basis + 0.85 percentage points = 0.95%; daily calculation, with the tax-account qualifications below | 2026 | https://info.skat.dk/data.aspx?oid=2459995 ; https://www.retsinformation.dk/eli/lta/2025/1793 ; https://www.retsinformation.dk/eli/lta/2024/1694#P1 |
| GloBE screening parameters | 15% minimum rate; EUR 750m revenue threshold in at least two of the four preceding financial years, with statutory scope/exclusions and short-period adjustment | 2026 | Minimumsbeskatningsloven §§ 1–4; https://www.retsinformation.dk/eli/lta/2025/1089 |
| Elective new-equipment pool | 108% basis; factory-new qualifying business equipment acquired 1 January 2025–31 December 2026; up to 25% depreciation; end-2030 merger with ordinary pool | 2026 | AL § 5 E; https://www.retsinformation.dk/eli/lta/2025/1222/xml |
| Older enhanced pool | 116% basis only within the closed § 5 D acquisition window, not a 2026 purchase | Historical window | AL § 5 D; https://www.retsinformation.dk/eli/lta/2025/1222/xml |
| Qualifying R&D enhanced deduction | 114% in 2026, 116% in 2027, 120% from 2028 within the ceiling; 110% above the ceiling from 2026 | As stated | LL § 8 B and AL § 6; https://www.retsinformation.dk/eli/lta/2025/1500 ; https://www.retsinformation.dk/eli/lta/2025/1222/xml |
| Joint enhanced-R&D ceiling | DKK 1,088.8m, with the statutory group and index-rounding rules | 2026 | https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/afskrivningsloven |
| R&D cash-credit loss ceiling | DKK 25m for 2026; DKK 35m from 2027, subject to the full credit conditions | As stated | LL § 8 X and Law 1691 § 9(6); https://www.retsinformation.dk/eli/lta/2025/1500 ; https://www.retsinformation.dk/eli/lta/2024/1691 |

**Small-company and minimum-tax boundaries.** Use the proved ordinary 22% population above. A reduced small-company rate or a separate minimum-tax outcome is not calculated here; the GloBE screen below is separate. The historical annual adjustments are **not 2026 settlement rates**. This Guide supplies neither a numerical 2026 annual settlement adjustment nor a claim that its notice has not been published.

**GloBE scope and commencement.** The revenue test uses the ultimate parent's consolidated accounts, includes excluded-entity revenue and is proportionately adjusted for a financial year other than twelve months. The entity exclusions in § 2 still have to be established, including their ownership/activity conditions and any relevant election. This screen does not establish a particular entity's coverage, top-up amount or special stateless/joint-venture treatment. Under § 71, the income-inclusion and domestic top-up framework applies to financial years beginning on or after 31 December 2023. Chapter 12's undertaxed-profits framework generally starts for financial years beginning on or after 31 December 2024, with the earlier-start exception for the specified ultimate-parent jurisdiction election. No entitlement to that exception, live GIR/XML execution or GloBE computation is supplied here.

## The taxable base

**Starting point.** Reconcile the accounting result to taxable income under SEL § 8, Statsskatteloven § 6(a), Ligningsloven (LL) and the relevant special acts. A book expense is not automatically a tax deduction: the general cost rule concerns expenditure to acquire, secure and maintain income. Keep the company's actual tax adjustments and evidence separately.

- **Depreciation.** Reverse accounting depreciation where replacing it with tax depreciation. For the ordinary plant pool, establish ownership, delivery, readiness for business use, additions and disposal proceeds before applying the elected rate up to 25%. The opening pool alone is not the end-year depreciable amount. Corporate rental-asset rules can defer deductions; the statute has particular exceptions and authority-permission conditions.
- **Small assets and buildings.** Apply the DKK 36,000 small-asset limit to assets that function together as a set as required by AL § 6; do not split a qualifying set into separate immediate deductions. Buildings must qualify under § 14 and installations under § 15, with the exclusions for specified uses, residential and mixed-use allocation. Start only when acquired and used for the qualifying purpose (§ 16). Apply § 17's acquisition-vintage and short-life rules; 3% or 4% is not a rate for every building.
- **Tax-related amounts.** Apply SEL § 29 B, stk. 13's specific exclusion of the listed interest, additions and compensation from taxable income/deductions, and the non-deduction rule for collection interest. A deduction or blanket accounting add-back rule for an own corporate-income-tax expense is not supplied here. Example 1 starts with profit **before tax**, so no such expense is an input to its bridge.
- **Interest limitation**, in this order:
  1. **Thin capitalisation (§ 11).** Test controlled debt over DKK 10m and the 4:1 ratio, including related guarantees/security and the statutory group aggregation and asset/equity valuation. Disallow the interest and capital losses attributable to excess controlled debt only under the actual rule. The independent-finance rebuttal, capital-maintenance period and specified reciprocal-tax/financial conditions cannot be presumed.
  2. **Asset test (§ 11 B).** Compute the statutory net-financing amount and qualifying tax-value asset base, including the adjustments and group allocation. Apply the 4.2% standard rate for 2026 with the DKK 21.3m safeguard. Do not treat every restricted amount alike: the law preserves the specified three-year debt/financial-contract loss carryover, oldest first, and the particular interest-swap carryover over the contract's remaining life. These are not a carryover of every disallowed interest expense.
  3. **EBITDA rule (§ 11 C).** Apply the 30% limitation to the statutory taxable EBITDA and otherwise deductible exceeding borrowing costs. The DKK 22,313,400 safeguard cannot revive costs already disallowed under another rule. Apply the period and joint-taxation allocation, the statutory financial-company exception only where its legal population is established, indefinite restricted-cost carryforward and five-year unused-capacity rules.
- **Equipment super-deduction (AL § 5 E).** Elect the separate 108% pool only for factory-new equipment used exclusively in business and acquired within 1 January 2025–31 December 2026. Exclude passenger cars, ships, software and equipment that runs or can run on fossil fuel. Apply the actual delivery/use rules, 108% disposal proceeds and maximum 25% annual rate; the same cost cannot also be immediately deducted under § 6. Merge the pool with § 5 at the end of 2030, with the ordinary rules thereafter. The older § 5 D 116% pool has its own closed acquisition window and end-2026 merger; it is not available for a 2026 acquisition.
- **Research and development.** LL § 8 B requires qualifying expenditure connected with the business. Its ordinary choice is immediate deduction or equal deductions over the expenditure year and the following four years. Apply its pre-start rules and special company/permission conditions; raw-material exploration has its separate rule, while qualifying machinery follows AL. The enhanced percentages and joint ceiling above apply to actual qualifying costs, with group allocation and index rounding, rather than every research-labelled expense. Under the software-wage rule introduced by Law 1000/2026, any actual LL § 8 N(6) deduction also reduces the corresponding AL software basis; no separate software-wage allowance is calculated here.
- **R&D cash credit (LL § 8 X).** A company may apply with the return for the tax value of the qualifying loss attributable to expenditure immediately deducted under the specified R&D rules. Do not include the enhanced additional deduction in that expense amount. Use the DKK 25m 2026 ceiling, proportional short-year limit and combined joint-taxation/common-controller cap. Reduce the loss carried forward by the loss paid out; preserve the tax-account setoff, recovery and excluded subsidised-expense conditions. The DKK 35m ceiling and the amended refund cross-reference start in 2027 under Law 1691 § 9(6), not in 2026.

**Participation exemption on dividends (SEL § 13, stk. 1).**
- **Subsidiary shares** under ABL § 4 A require at least 10% of capital **and** a qualifying issuer. For a foreign issuer, its corporate-tax and information-exchange conditions must be established. **Group shares** under § 4 B require the actual joint-taxation relationship. The intermediate-holding rules and exclusions for convertible/subscription rights still apply.
- For both the subsidiary/group and tax-free portfolio dividend exemptions, the recipient must be the beneficial owner. Exclude distributions deducted by the payer, and the specified lower-tier deducted distributions not matched by taxation at an intermediate level. The special dealing/investment-share exclusions also apply. Ownership percentage alone does not prove exemption.
- **Tax-free portfolio shares** under ABL § 4 C require less than 10% of capital, no trading on a regulated market or multilateral trading facility, a qualifying issuer and the statutory limit on listed portfolio assets relative to equity, including its look-through/valuation rules. The issuer's listed-asset value must not exceed 85% of equity under that test. These shares cannot simultaneously be subsidiary/group shares, and the life-insurance and convertible-right exclusions apply. For qualifying distributions from 1 January 2025, SEL § 13(1)(3) exempts the dividend subject to the beneficial-owner and anti-hybrid conditions above.
- **Listed portfolio dividends** outside an established exemption are included in ordinary taxable income. A listed holding below 10% is not, by itself, proof of its whole tax treatment.

**Participation exemption on gains (ABL § 8).** Ignore gains and losses on qualifying subsidiary, group and tax-free portfolio shares; own shares have their separate § 10 rule. For other ordinary corporate shares, apply § 9 and § 23. The general corporate method is mark-to-market, with acquisitions, disposals and other changes reconciled; a universal year-end-minus-opening formula is not supplied. The § 23(6) realisation election for eligible unlisted taxable shares has conditions concerning all relevant holdings, previous mark-to-market treatment, excluded shares and life insurers. For the § 23(6) realisation method, § 9(3)–(4) restricts qualifying losses to the specified gains on realisation-taxed shares, not dividends. Carry unused losses forward only when they cannot be absorbed in the relevant earlier net gains; on a change to mark-to-market, apply the stated net-gains rule. The § 23(7) election has the separate gains basket and corresponding carryforward rules in § 9(5)–(6). Preserve the § 9(7) exclusion and own-share rules; do not deduct every realised share loss against trading income. The separate newly listed seven-year election has its own timing, all-holdings and irrevocability rules and is not an automatic extension of the unlisted election.

**Losses (SEL § 12).** Start with legally available losses, oldest first. For 2026, offset income in full up to DKK 21,830,700, then at most 60% of the income above it; carry remaining available losses forward. This is a forward-offset method, not a carry-back computation. Before use, apply §§ 12 A–12 D's debt settlement, capital/debt conversion, ownership/control and empty-company restrictions and their exceptions, plus the joint-taxation continuity and restructuring rules. No exemption from a restriction is inferred from missing facts. Maintain and reconcile reported loss balances. SEL § 35's historical/digital-transition provisions do not establish the former blanket statement of a DKK 5,000 annual late-loss-reporting charge; **no such annual charge is calculated here**.

**Joint taxation (sambeskatning, SEL § 31).** National joint taxation is mandatory for the statutory Danish companies, Danish permanent establishments and Danish real-property activities that belong to the same group at any point in the year. Establish actual controlling influence under § 31 C: more than half the votes is a rebuttable route, not the only route; agreements, management powers, exercisable rights and the specified exclusions matter.
- Compute each company's income for the relevant group period under the normal rules, then combine it. A mid-year group entry/exit ordinarily requires a split-period computation and proportional depreciation; do not assume a full-year group merely from year-end ownership.
- Each profitable company first uses available own pre-group losses, then available own earlier losses from the joint taxation. Allocate current losses proportionately against remaining positive incomes, then eligible earlier losses of other group members proportionately. Use oldest losses first. A pre-group loss stays with its company; cross-company earlier losses require uninterrupted joint taxation between the relevant companies. Apply the restructuring restrictions.
- Apply the DKK 21,830,700/60% limitation once to the positive combined income and allocate the permitted use proportionately as required by § 31(3).
- Designate the highest Danish taxable parent as administration company, or a qualifying Danish sister where there is none. It reports and pays the combined corporate tax/acontoskat. Companies must use the administration company's income period. Apply the statutory tax-value compensation for used losses and the actual joint/several or proportionate liability rules; a group filing does not erase each company's obligations.
- **International joint taxation (§ 31 A)** is optional and has a ten-year binding period, foreign-scope and recapture consequences. This Guide does not execute that election or determine a particular foreign establishment's admission or recapture.

## Deadlines and filing

**The return.** File the oplysningsskema in TastSelv Selskabsskat (DIAS) through TastSelv Erhverv. Confirm the company's basic registration, actual group/restructuring data and relevant income year before completing the fields; stale registration can produce the wrong fields. Review the summary, accept and report, and retain the receipt. A draft is not a filed return. Before the deadline, a return reverted to draft must be accepted and filed again; after it, reopening must be requested.

The statutory ordinary deadline is **six months after the income-year end** (SKL § 12). For a year ending from 1 to 31 March it is **1 September** of that year. A calendar-year 2026 return therefore has the ordinary deadline **30 June 2027**. SKL § 13 also covers a deadline falling **the day before**, or on, a weekend/holiday: the deadline becomes 09:00 on the next weekday. Apply any actual extension decision under § 14. A company with no taxable income still reports the required information. The historical calendar-2025 ordinary date was 30 June 2026; it is not a live 2026 form-schema certification.

**Acontoskat (on-account tax), SEL § 29 A.**
- Ordinary acontoskat is **a total of 50% of the relevant average tax, paid in two equal instalments**. Use the latest three income years’ tax assessments, or the actual available assessments while three are not yet available, and the statutory rounding to DKK 1,000/minimum DKK 2,000. Do not halve each instalment again or infer a reduction.
- The two ordinary rates fall due on 1 March and 1 November; the last nominal payment dates are **20 March** and **20 November** of the income year. SEL § 24 moves a last payment date on a bank-closed day to the next bank day.
- A company that has been taxable for **two income years or less** is not charged ordinary instalments under § 29 A(4); it may pay voluntary amounts. Formation age alone is insufficient to establish this rule.
- Voluntary amounts can be declared and paid by 20 March, 20 November and **1 February** of the following year. Declare before paying. In the relevant DIAS adjustment, the amount entered is the change, not a replacement total. The guidance restricts correction/reduction to its stated period and deadline, including the rule where ordinary instalments were reduced; do not assume any voluntary amount can always be reversed.
- The administration company handles the group's acontoskat. A reduction of ordinary acontoskat requires a request under § 29 C where the expected income materially differs; it is not an automatic reduction.

**Final tax.** The annual assessment is ordinarily issued in October after the income year. Under SEL § 30, ordinary residual tax and its adjustment nominally fall due on 1 November, last on-time day 20 November. The full section has different timing for later assessments, changes and dissolution; use the actual bill/population, not a universal November deadline. Apply the bank-day rule. Under § 29 B, refund timing also distinguishes payments after 20 November, dissolution and the extra bank day when 20 November is a weekend. A credit reaches the tax account and can be set off before any transfer to NemKonto.

**Who must pay on account.** Preserve SEL § 30 A's legacy distinction: companies whose first income year began after 28 January 1992 enter the acontoskat regime; specified older companies are brought in by its DKK 10m/paid-in-capital tests or an election. The election, restructuring and group continuation rules must be checked before treating an older company as outside the regime. No original company is assumed to qualify for a legacy exclusion.

## Penalties and interest

- **Late filing.** For the ordinary company population, an unextended late or materially incomplete return triggers **DKK 400 per day, maximum DKK 10,000 per company** under SKL § 73 as amended by Law 16/2025. This remains per late company in joint taxation. Special statutory declaration populations and a decision granting full/partial relief are separate; missing facts do not establish relief. SKL § 74 permits an estimated assessment, with its request/control qualifications. Law 1783 § 2(4) places juridical-person filing additions on the tax account from 1 January 2026.
- **Late loss reporting.** Reconcile the actual loss register and required return information. The universal annual DKK 5,000 charge formerly stated here is withdrawn; no penalty outcome is supplied from that assertion.
- **Residual tax surcharge.** Use SEL § 29 B's distinct annual mechanisms and the applicable year's notice. Its residual-rate formula uses the specified Nationalbank average, tax adjustment, 480/360 factor and 2-point addition, capped at 10%. The ordinary overpayment rate and voluntary adjustments have their own formulas and caps. The historical 2025 values are 6.6%, 2.8%, 0.7% and 1.3% as labelled in the table. An early voluntary payment can receive the applicable credit; later ones can incur an adjustment. This Guide does not calculate a 2026 annual settlement adjustment from those historical percentages.
- **Late payment interest.** The independently announced 2026 basis is **0.1%**. Law 1694's **0.85-point** addition and Law 1783's tax-account amendment were brought into force on **1 January 2026 by BEK 1793**. Thus the monthly 2026 rate is **0.95%**, calculated daily. On the tax account it applies to the principal-and-fees component of the debit balance and is booked monthly; it does not make the interest component itself an interest base. The exception for that component being at most DKK 200 applies only **after the business cessation has been registered**. Collection interest is not deductible; a credit balance earns no interest. This is distinct from the annual residual-tax adjustment.
- **2026 change for late filers.** Law 1783 makes current SEL § 30's ordinary due-date rule apply to the specified late filers from 1 January 2026, replacing the former pre-bill monthly-interest rule. Retain the section's later-assessment/dissolution qualifications and the actual last payment date. The transition to the revised tax-account balance rule is supplied by BEK 1793, not assumed from the date of the amending Act.

## Cross-border points

**Withholding on outbound dividends.**
- KSL § 65 generally requires **27%** withholding for the listed Danish payer populations. Its exceptions include own shares and specified exempt distributions; eligible Danish corporate/foundation recipients may have **22%** withheld, subject to the required documentation. Under Law 1691's amendment, qualifying exempt domestic tax-free portfolio dividends have no withholding. Neither a holding percentage nor an issuer label alone establishes that exception.
- SEL § 2(8) sets the ordinary foreign corporate dividend tax at **22%**. Its **15%** rate requires the actual beneficial owner's information-exchange gateway and a holding below 10%; for an owner outside the EU, the related-party aggregate must also remain below 10%, subject to the stated EEA/treaty exception. The **0%** portfolio rate additionally requires actual ABL § 4 C qualification. Both require the statutory no-control condition unless the stated EU/treaty exception applies. The **44%** rule concerns the actual § 5 H listed-jurisdiction/beneficial-owner population, with the withholding law's proved-owner exception; this Guide supplies no current country-list classification.
- **Subsidiary/group shares and treaty/Directive claims:** Danish law has conditional exemptions, but this Guide does **not** determine a particular foreign recipient's Parent-Subsidiary Directive, treaty or group-share exemption, grant zero withholding, or execute an excess-withholding refund. The Directive's recipient/Annex requirements and the relevant treaty/procedure are not supplied. Keep the actual domestic/source-tax and withholding rules above; do not substitute an assumed legal entitlement for the missing branch.

**Interest.** KSL § 65 D requires **22%** withholding of the actual taxable controlled-debt interest under SEL § 2(1)(d). The payer rule is not limited to Danish-home-jurisdiction payers after Law 750/2025; a Danish authorised intermediary in the specified case is jointly responsible. Apply the full statutory related-debt and recipient gateways. The rule contains treaty/Interest-and-Royalties-Directive gateways and other exceptions, including the qualified foreign-parent/CFC-tax and foreign-interest-tax tests with their onward-payment condition. A foreign nominal rate or an unrelated-lender label does not by itself establish an exemption. No particular treaty/Directive exemption or payment procedure is granted here.

**Royalties.** KSL § 65 C requires **22%** withholding of royalties actually taxable under SEL § 2(1)(g), at payment or credit. Use the statutory rights/industrial-commercial-scientific-experience definition, not every service payment. Apply the amended payer/joint-intermediary rule. Danish law's treaty/associated-company relief gateways do not establish a particular recipient's one-year association, legal status or treaty entitlement. No recipient-specific reduced-rate or no-withholding outcome is supplied here.

**CFC rules (SEL § 32).** Test actual direct/indirect control of **more than 50% of votes, capital or profit rights**, with the related-person aggregation, joint-action rules and control period. The positive inclusion requires all six § 32(1) conditions: the adjusted CFC-income ratio exceeds one third; no international joint-taxation election; and the stated exclusions for investment-company holdings, holdings through an investment company, a § 13 F entity or the specified pension-taxed insurer do not apply. The ratio uses the statutory Danish-basis income, same-country controlled-subsidiary look-through and disposal/ownership-reduction adjustments, not gross accounting passive receipts.

Apply § 32's actual CFC-income categories, basis/depreciation, loss and ownership-period allocation. The ordinary inclusion follows the parent's average influence for the controlled period; the CFC-income-only election has its own five-year binding rule. Foreign tax credit is limited under the actual credit rules, not automatically equal to every foreign tax paid. Special financial-entity exceptions and historical intangible transitions require their full incorporated legal scope; this Guide awards neither from a label or a missing fact. There is no general low-foreign-tax gateway in § 32(1).

**Exit tax (SEL § 5(7), §§ 26–27).** Assets and liabilities leaving Danish taxation on residence/treaty-residence exit, or the specified internal transfer, are deemed disposed of at market value under the applicable provision. Deferral is confined to the actual eligible EU/EEA recovery-assistance scope and does not cover excluded mark-to-market items. Elect with the timely return, subject to the statutory late-election relief rule. Pay the balance in five annual instalments with interest one point over the Nationalbank discount rate, minimum 3%, on the statutory payment dates. Maintain the annual information and apply acceleration on the specified disposal, onward transfer, non-compliance or residence events; do not presume an election/approval or continuing eligibility.

**Transfer pricing.** LL § 2 requires the statutory related-party dealings to be at arm's length, using its actual ownership/control/aggregation rules and corresponding-adjustment conditions. The separate reporting/documentation/election procedure is not supplied here; see dk-transfer-pricing. This paragraph does not grant a documentation exemption.

## Worked examples

**Example 1: a simple trading company, income year 2026.** Nordlys ApS is a calendar-year trading company with no group. Its accounting profit **before tax** is DKK 2,412,345 and the accounts charge DKK 300,000 depreciation. Preserve the original DKK 1,000,000 opening plant pool, 25% rate and DKK 250,000 tax-depreciation input. That deduction is usable only after the actual end-year pool, additions/disposals and use conditions establish it; the opening amount alone does not do so.

The profit includes DKK 200,000 from a 40%-owned Danish subsidiary. That ownership alone does not certify an exemption. The following workpaper is conditional on establishing all qualifying issuer, beneficial-owner, anti-hybrid and share-category conditions **and** the stated tax-depreciation amount. It does not invent those missing facts. On those legal inputs, DKK 2,412,345 + 300,000 − 250,000 − 200,000 = DKK 2,262,345, rounded down to DKK 2,262,300, and tax at 22% is DKK 497,706.

The original prior tax amounts are DKK 420,000, DKK 460,000 and DKK 500,000. If these are the relevant available assessments under § 29 A, 50% of their DKK 460,000 average gives a **total** ordinary acontoskat of DKK 230,000, split into DKK 115,000 and DKK 115,000 at the nominal 20 March 2026 and 20 November 2026 dates. The DKK 267,706 residual is arithmetic before the actual applicable annual adjustment and payment-account reconciliation, not a certified amount to pay. The original nominal 20 November 2027 date is subject to the bank-day rule and actual § 30 bill population; no on-time payment on a bank-closed date is assumed. The ordinary calendar-year return date is 30 June 2027, subject to the filing rules above. No 2026 annual-rate publication date or numerical adjustment is certified.

The entire original block below is retained as that **conditional arithmetic workpaper**, not an independent determination of exemption, depreciation eligibility or final payment:

```oa-check
name: Example 1, Danish trading ApS, income year 2026
inputs:
  accounting_profit: 2412345
  book_depreciation: 300000
  tax_depreciation: 250000
  exempt_dividend: 200000
  tax_year1: 420000
  tax_year2: 460000
  tax_year3: 500000
steps:
  - taxable_before_rounding: accounting_profit + book_depreciation - tax_depreciation - exempt_dividend
  - taxable_income: floor(taxable_before_rounding / 100) * 100
  - corporate_tax: taxable_income * 0.22
  - ordinary_aconto: (tax_year1 + tax_year2 + tax_year3) / 3 * 0.50
  - instalment: ordinary_aconto / 2
  - residual_tax: corporate_tax - ordinary_aconto
expected:
  taxable_before_rounding: 2262345
  taxable_income: 2262300
  corporate_tax: 497706
  ordinary_aconto: 230000
  instalment: 115000
  residual_tax: 267706
```

**Example 2: losses brought forward and the 60% rule, income year 2026.** Vestkyst A/S has DKK 40,000,000 income before losses and DKK 35,000,000 brought-forward tax losses and is not in a group. The original computation below is conditional on those losses remaining available after the debt, capital, ownership/control and other statutory restrictions. No debt-settlement or ownership fact is invented.

With that qualification, full offset is DKK 21,830,700; income above it is DKK 18,169,300. Of the remaining DKK 13,169,300 losses, at most 60% of that excess income, DKK 10,901,580, can be used. Total use is DKK 32,732,280. Taxable income is DKK 7,267,720, rounded down to DKK 7,267,700, and 22% tax is DKK 1,598,894. DKK 2,267,720 remains for possible use in 2027, subject again to the law. The original counterfactual without the 60% restriction uses DKK 35,000,000 and gives DKK 1,100,000 tax, a DKK 498,894 timing difference. It is a counterfactual, not another available election.

```oa-check
name: Example 2, loss carry-forward with the DKK 21,830,700 limit and the 60% rule (2026)
inputs:
  income_before_losses: 40000000
  losses_brought_forward: 35000000
  full_offset_limit: 21830700
steps:
  - full_offset: min(losses_brought_forward, min(income_before_losses, full_offset_limit))
  - loss_remaining: losses_brought_forward - full_offset
  - income_above_limit: max(income_before_losses - full_offset_limit, 0)
  - partial_offset: min(loss_remaining, income_above_limit * 0.60)
  - loss_used: full_offset + partial_offset
  - taxable_before_rounding: income_before_losses - loss_used
  - taxable_income: floor(taxable_before_rounding / 100) * 100
  - corporate_tax: taxable_income * 0.22
  - loss_carried_forward: losses_brought_forward - loss_used
  - tax_without_limit: floor((income_before_losses - losses_brought_forward) / 100) * 100 * 0.22
  - tax_brought_forward_by_rule: corporate_tax - tax_without_limit
expected:
  full_offset: 21830700
  partial_offset: 10901580
  loss_used: 32732280
  taxable_income: 7267700
  corporate_tax: 1598894
  loss_carried_forward: 2267720
  tax_without_limit: 1100000
  tax_brought_forward_by_rule: 498894
```

## Ask the client first

1. **Group structure.** Direct/indirect ownership, votes, agreements, exercisable rights and changes during the year. Establish § 31 C control and actual § 31 membership/administration; a Danish holding alone is insufficient. Foreign entities also affect CFC, withholding and any international election.
2. **Income year and age.** Actual financial/income periods, formation date, years of taxability and the actual available prior income-year assessments. These determine the ordinary filing and acontoskat method without a formation-age shortcut.
3. **Losses and ownership changes.** Amounts, years, reported balances, uninterrupted joint-taxation history, debt settlements, conversions, ownership/control changes and restructuring.
4. **Shareholdings.** Capital/votes/profit rights, issuer legal/tax status, market/MTF status, beneficial owner, related/intermediate holdings, asset mix and deductible distributions at every relevant tier.
5. **Financing.** Related debt/guarantees, actual statutory net-financing amounts, tax-value assets, equity, group and period allocation and carryovers; also actual recipient/onward-payment facts for withholding.
6. **Sector.** Actual licence/activity and § 17 A population/exclusions, not simply a bank/insurer label. Establish any separate GloBE scope without treating the ordinary 22% computation as a top-up-tax return.

## Sources

The dates below are the completed selected readings used here, not a certification of every provision or future amendment. Historical source-index entries and old amendment work remain separate from these current selected scopes.

| Source and actual scope | URL | Read on |
|---|---|---|
| SEL984 §§ 1–2, 2 C, 8, 11–13, 17–17 A, 22–24, 26–32 and 35: selected ordinary clauses and full stated conditions | https://www.retsinformation.dk/eli/lta/2026/984 | 2026-12-04 |
| SEL §§ 11 B–11 C, 12, 17–17 A, 23 and 29 A: actual 2026/2027 indexed-rate columns | https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/selskabsskatteloven | 2026-12-04 |
| AL1222 §§ 1–3, 5–6, 14–17 and 46, including stated lettered subsections: ordinary equipment/building/R&D clauses | https://www.retsinformation.dk/eli/lta/2025/1222/xml | 2026-12-04 |
| AL §§ 6, 17 and 46: actual 2026/2027 small-asset, building and enhanced-cost ceiling table | https://svmn.dk/tal-og-metode/satser/satser-og-beloebsgraenser-i-lovgivningen/afskrivningsloven | 2026-12-04 |
| Law1000 § 3, § 2(4) and § 12: actual AL software-basis/LL wage-deduction changes and application | https://www.retsinformation.dk/eli/lta/2026/1000#P3 | 2026-12-04 |
| LL1500 §§ 2, 8 B, 8 N, 8 X and 33(1)/(7): selected arm's-length, R&D, credit and foreign-tax-credit clauses; future notes applied separately | https://www.retsinformation.dk/eli/lta/2025/1500 | 2026-12-04 |
| Law1691 §§ 5–6 and 9: selected dividend/credit amendment clauses and actual application dates | https://www.retsinformation.dk/eli/lta/2024/1691 | 2026-12-04 |
| ABL849 §§ 4 A–4 C, 6, 8–10 and 23: corporate share categories, exemption/loss and valuation/election clauses | https://www.retsinformation.dk/eli/lta/2026/849 | 2026-12-04 |
| SKL12 §§ 2, 4–5, 10–14 and 73–74: ordinary filing/extension/penalty clauses, with actual amendments below | https://www.retsinformation.dk/eli/lta/2024/12 | 2026-12-04 |
| Law16 §§ 2 and 4: doubled ordinary filing additions and commencement | https://www.retsinformation.dk/eli/lta/2025/16 | 2026-12-04 |
| Ordinary SKL § 73 guidance A.C.2.1.4.3.1: trigger, per-company calculation, extension/relief and appeal clauses | https://info.skat.dk/data.aspx?oid=2284578 | 2026-12-04 |
| KSL460 §§ 65, 65 C and 65 D: selected ordinary withholding clauses, corrected by actual amenders | https://www.retsinformation.dk/eli/lta/2024/460 | 2026-12-04 |
| Law750: payer/intermediary amendment §4 and application §7 | https://www.retsinformation.dk/eli/lta/2025/750#P4 | 2026-12-04 |
| Opkrævningsloven1040 §§ 7 and 16 c: selected ordinary interest clauses, with actual amendments/commencement below | https://www.retsinformation.dk/eli/lta/2024/1040 | 2026-12-04 |
| Law1694 § 1(6) and § 18: interest increment and commencement delegation | https://www.retsinformation.dk/eli/lta/2024/1694#P1 | 2026-12-04 |
| Law1783 §§ 2–3, 5–6: actual corporate-payment/tax-account amendment and transition clauses | https://www.retsinformation.dk/eli/lta/2025/1783#P5 | 2026-12-04 |
| BEK1793 §§ 1–3: actual commencement on 1 January 2026 | https://www.retsinformation.dk/eli/lta/2025/1793 | 2026-12-04 |
| SKM2025.720.SKTST: full operative Opkrævningsloven § 7(2) basis-rate clause for 2026 | https://info.skat.dk/data.aspx?oid=2459995 | 2026-12-04 |
| SKM2025.718.SKTST: full operative SEL § 29 B(8–11) annual-rate clauses for 2025 only | https://info.skat.dk/data.aspx?oid=2459998 | 2026-12-04 |
| Statsskatteloven § 6(a) and income-application paragraph: limited dated general-cost clauses | https://www.retsinformation.dk/eli/retsinfo/1988/18210 | 2026-12-04 |
| Read for ordinary DIAS filing through receipt, draft/refiling, basic registration and group/assessment/payment procedure | https://skat.dk/en-us/businesses/companies-and-foundations/companies-and-foundations/tax-return-for-companies-and-foundations | 2026-12-04 |
| Read for actual ordinary/voluntary payment periods, declaration-before-payment, delta-entry and correction restrictions | https://skat.dk/erhverv/selskaber-fonde-og-foreninger/selskaber-og-fonde/betal-acontoskat-og-selskabsskat | 2026-12-04 |
| GloBE §§ 1–3, 4(15) and 71: limited population/minimum-rate and commencement clauses | https://www.retsinformation.dk/eli/lta/2025/1089 | 2026-12-04 |
| Read for GloBE overview and ordinary population screen only; no GIR/XML execution method | https://skat.dk/erhverv/selskaber-fonde-og-foreninger/selskaber-og-fonde/global-minimumsskat-for-store-koncerner-globe | 2026-12-04 |

**Not yet confirmed / not supplied here.** This Guide does not supply a numerical 2026 annual settlement adjustment, a universal annual late-loss-register charge, a particular foreign recipient's Directive/treaty exemption or refund execution, or a special GloBE filing/computation. It makes no claim that an unquoted notice or future form is unavailable. R&D's 2026 percentages and the collection-interest commencement above are supported within their stated qualifying scopes.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-04. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `dk-corporate-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/dk-corporate-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
