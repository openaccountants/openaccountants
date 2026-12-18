---
name: ca-partnership-return-565-568
description: Prepare the California partnership return for tax year 2026, the state side of federal Form 1065. Which return applies (Form 565 for general partnerships, LPs, LLPs and REMICs; Form 568 for multi-member LLCs classified as partnerships), how to carry the federal Form 1065 and Schedule K-1 into Schedule K (565 or 568) and California Schedule K-1 columns (b) to (e), California law adjustments, Schedule R apportionment for nonresident partners, the $800 annual tax for LPs and LLPs, FTB 3832 nonresident member consent and Schedule T nonconsenting member tax, Form 592 withholding on nonresident and foreign partners, the per-partner late filing penalty, due dates, extensions, e-file and what partners do next. Trigger on "California partnership return", "Form 565", "Form 568 multi-member LLC", "Schedule K-1 (565)", "Schedule K-1 (568)", "Form 1065 California", "K-1 California", "FTB 3832", "nonconsenting nonresident member", "Form 592-PTE".
version: "1.1"
jurisdiction: US-CA
tax_year: 2026
last_updated: 2026-12-11
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 1
reviewed_by: "Raz Gasparyan"
reviewed_on: 2026-12-03
domain: income-tax
type: filing-howto
---

# California partnership return: Form 565, multi-member Form 568 and Schedule K-1 (tax year 2026)

> **Historical review record.** The original Guide records review and approval by Raz Gasparyan on 2026-12-03. Its source history below remains dated to the actual original reads. This 11 December backfill is a changed candidate for professional review, not a new attestation by that accountant. The original tier, reviewer and review date remain unchanged. The FTB 2025 booklets, revised 03/2026, supply the historical form layout; they do not prove an issued 2026 form or every 2026 legal treatment.

**Answer first.** Establish the legal entity, tax classification and California filing trigger before choosing **Form 565** or **Form 568**. A partnership-classified LLC ordinarily uses Form 568, but the nonregistered foreign-LLC exception below uses Form 565. For an ordinary calendar-2026 partnership return the third-month rule gives **March 15, 2027**; a qualifying seven-month filing extension gives **October 15, 2027**, without extending payment. Start from the federal Form 1065, compute California law adjustments separately from California sourcing, and issue the California K-1. Test the annual-tax trigger, member consent and withholding separately. The partnership information penalty is **$18 per partner per month or part month**, at most 12 months, **unless reasonable cause applies**; a small federal partnership is not automatically exempt. [2025 Form 565 booklet, D–G](https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html); [2025 Form 568 booklet](https://www.ftb.ca.gov/forms/2025/2025-568-booklet.html).

**Non-usable 2026 form boundary.** All side, line, question, table and column labels below are explicitly the **2025-layout reference**, including the worked cases; they are not certified 2026 filing instructions. The recorded 2026 booklet/form/3832/3537/3538 not-found outcomes remain unresolved and were not retried. Hold the final 2026 form transfers and Schedule T numerical assessment until the applicable issued form and legally operative rate are established. A bank amount withheld is not proof it was paid to the FTB. The ordinary method remains usable only on its stated legal and factual conditions; an unresolved material condition stops the affected result. Check this point with one of our partner accountants.

## Scope and who this is for

For the preparer of a California partnership return for a 2026 taxable year: a general partnership, LP, LLP or REMIC on Form 565, or a multi-member LLC classified as a partnership on Form 568, and the partners who receive the California Schedule K-1.

Out of scope, and where it lives:

- The federal Form 1065 and federal Schedule K-1 themselves: [us-form-1065-partnership](../../federal/us-form-1065-partnership.md). This skill starts from the finished federal return.
- The LLC annual tax, the LLC fee, Schedule IW, the estimated fee and the doing-business thresholds: [ca-llc-fee-and-tax](ca-llc-fee-and-tax.md). A single-member LLC: `ca-smllc-form-568`.
- The pass-through entity elective tax (Form 565 line 25, Form 568 line 4): `ca-pte-elective-tax`.
- The general late filing and late payment penalties, interest and relief: `ca-deadlines-penalties-interest`.
- The partner's own return: `ca-540-individual-return` (residents) and `ca-residency-leaving-california` (Form 540NR); the tax rates: `ca-income-tax`.
- A publicly traded partnership taxed as a corporation (Form 100) and any LLC classified as a corporation (Form 100 or 100S).

This Guide provides information and computations for professional review before filing. For a federal point, the original [Circular 230 §10.37](https://www.ecfr.gov/current/title-31/subtitle-A/part-10/subpart-B/section-10.37) cross-reference remains a separate professional-advice topic, not an implemented compliance finding here. Use the actual facts and documents and do not assume a return will escape examination. Check this point with one of our partner accountants.

## Ask the client first

1. **What is the entity under state law, and how is it classified?** General partnership, LP, LLP, REMIC, or LLC; where it was formed; whether it is registered with the California Secretary of State (SOS); any federal Form 8832 election.
2. **What ties it to California?** Activity in California, California-source income, and its sales, property and payroll inside and outside California (for the doing-business test and Schedule R).
3. **The finished federal Form 1065**, with federal Schedules K and K-1, and the depreciation detail (California figures depreciation on FTB 3885P for Form 565, FTB 3885L for Form 568).
4. **Every partner or member** during the year: name, SSN or FEIN, entity type, general or limited, state or country of residence or commercial domicile, profit, loss and capital percentages, and whether any partner is a partnership, LLC or disregarded entity.
5. **For an LLC with nonresident members:** which agreements were actually and timely filed with the FTB, with filing dates/evidence; distinguish a signature or intention to sign from a timely filed FTB 3832 agreement.
6. **Distributions** made to each nonresident partner during 2026, with dates, and any Form 592-B received by the partnership from entities it owns.
7. **Payments already made:** the $800 annual tax (LP or LLP via FTB 3538; LLC via FTB 3522), the LLC estimated fee (FTB 3536), withholding remitted on Form 592-Q or 592-A, PTE elective tax payments.
8. **Events:** a change in control of an entity holding California real property, a final year, a conversion, a federal audit adjustment, reportable transactions.

## The method, step by step

### Rates, bands and thresholds

| Item | Rule for a calendar 2026 return | Official source |
|---|---|---|
| Return due date (Form 565; Form 568 for an LLC classified as a partnership) | 15th day of the 3rd month after the year ends: March 15, 2027. Weekend or holiday: next business day | [2025 Form 565 booklet, General Information E](https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html); [2025 Form 568 booklet, General Information E](https://www.ftb.ca.gov/forms/2025/2025-568-booklet.html) |
| Automatic extension | Seven months, no form to file: to the 15th day of the 10th month, October 15, 2027. Not an extension to pay. An LLC that is suspended or forfeited gets no extension | [2025 FTB 3538](https://www.ftb.ca.gov/forms/2025/2025-3538.pdf); [2025 FTB 3537](https://www.ftb.ca.gov/forms/2025/2025-3537.pdf); [2025 Form 568 booklet, E](https://www.ftb.ca.gov/forms/2025/2025-568-booklet.html) |
| Annual tax, LP, LLP or REMIC | $800 if doing business in California, registered with the SOS or organized in California. Paid with Form 565 (line 24) or with FTB 3538 by March 15, 2027. Not deductible by the partnership or from a partner's share. None for a general partnership, and none for an LP filing only to report California-source income that is not doing business, registered or organized in California | [2025 Form 565 booklet, General Information F](https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html); [2025 Form 565, line 24](https://www.ftb.ca.gov/forms/2025/2025-565.pdf) |
| Annual tax and fee, LLC on Form 568 | $800 annual tax due in the 4th month of the taxable year on FTB 3522, plus the LLC fee on California total income; figures and dates in [ca-llc-fee-and-tax](ca-llc-fee-and-tax.md) | [2025 Form 568 booklet, General Information F](https://www.ftb.ca.gov/forms/2025/2025-568-booklet.html) |
| Failure to file on time, or a return or Schedules K-1 missing required information | $18 times the number of partners (or members) at any time in the year, for each month or part month the failure continues, up to 12 months. The 2025 Form 565 booklet describes penalty interest from the notice date to the filing date; an actual notice, applicable accrual endpoint and balance need separate determination. The federal small-partnership exception does not apply (R&TC 19172). Unless reasonable cause | [2025 Form 565 booklet, General Information G](https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html); [2025 Form 568 booklet, General Information G](https://www.ftb.ca.gov/forms/2025/2025-568-booklet.html) |
| Nonconsenting nonresident member tax (Form 568, Schedule T) | The member's distributive share of California-source income times the Schedule T rate (2025 table: 12.3% individual, partnership, LLC, estate or trust; 8.84% C corporation; 1.5% S corporation; the actual 2026 table and operative rate are not verified here), less tax previously withheld **and paid** by the LLC for that member, supported by remittance evidence and Form 592-B; not below zero. Establish whether the required agreement was timely filed, not merely signed. Due by the original due date, March 15, 2027 | [2025 Form 568 booklet, Schedule T](https://www.ftb.ca.gov/forms/2025/2025-568-booklet.html); [FTB Pub. 3556](https://www.ftb.ca.gov/forms/misc/3556.html) |
| Withholding on domestic nonresident partners (R&TC 18662) | 7% of distributions of California-source income, the California share estimated by a reasonable ratio (the prior year's ratio is generally accepted). Excluding backup withholding, optional on the first $1,500 a calendar year; withholding must begin as soon as California-source payments for the year exceed $1,500. No withholding on a genuine return of capital or a distribution not representing taxable current/prior-year income. Establish any applicable exemption or actual FTB direction before using it. | [2025 Form 565 booklet, General Information Q](https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html); [2025 Form 592-PTE instructions](https://www.ftb.ca.gov/forms/2025/2025-592-pte-instructions.html) |
| Withholding on foreign (non-US) partners (IRC 1446 as modified by R&TC 18666) | The 2025 booklet describes withholding on California trade or business income allocable to the foreign partner: 8.84% for a C corporation, 12.3% for individuals, partnerships and fiduciaries, plus 1% on a non-corporate partner's taxable income over $1 million. These are retained historical rate references, not an independently established 2026 foreign-partner assessment; hold an actual rate/base/treaty result for the specialist review below. Paid with Form 592-A on the 15th day of the 4th, 6th, 9th and 12th months of the partnership's year; reported on Form 592-F | [2025 Form 565 booklet, General Information Q](https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html); [FTB Pub. 1017, Q122](https://www.ftb.ca.gov/forms/misc/1017.html) |
| Domestic withholding payment dates (Form 592-Q) and annual return (Form 592-PTE) | Withholding for January to March paid by April 15; April to May by June 15; June to August by September 15; September to December by January 15. Form 592-PTE due January 31 after the year; for 2026 that is Sunday, so Monday February 1, 2027 | [FTB Pub. 1017, Q121](https://www.ftb.ca.gov/forms/misc/1017.html); [2025 Form 592-PTE instructions](https://www.ftb.ca.gov/forms/2025/2025-592-pte-instructions.html) |
| Late Form 592-PTE schedule of payees | Per payee: $40 if 1 to 30 days late, $80 if 31 days to 6 months, $130 if more than 6 months | [2025 Form 592-PTE instructions, E](https://www.ftb.ca.gov/forms/2025/2025-592-pte-instructions.html) |
| Question P (Form 565) short form | 2025 Question P lists receipts under $250,000, year-end assets under $1 million, and timely filed/furnished federal K-1s, then names L/M-1/M-2/Item G and K-1 Item J. The same booklet's L/M instructions also mention domestic partnerships with 10 or fewer partners and refer to K-1 Item L. Do not turn the clipped Question P list into a universal schedule exemption; the operative domestic/partner-count and Item J/L qualifications, and the 2026 layout, remain non-usable pending resolution. Check this point with one of our partner accountants. | [2025 Form 565 booklet, Question P](https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html) |

### Step 1: pick the return

1. **Form 565** if the entity is a general partnership, LP, LLP or REMIC classified as a partnership and it engages in a trade or business in California or has California-source income. An LP or LLP that is registered with the SOS files even if it does no business here. A registered LP that neither does business in California nor has California-source income may use the reduced filing program: complete Form 565 with all supplemental schedules, attach Schedules K-1 (565) only for partners with California addresses, write "SB 1106 Filing" at the top of Side 1 and enter the total number of partners at Question L.
2. **Form 568** if the entity is an LLC classified as a partnership that does business in California, is organized in California, is registered with the SOS, or has California-source income. Exception: a nonregistered foreign LLC (organized outside California) that is not doing business here but has California-source income, or is filing to report an election for a California resident, files **Form 565**.
3. **No California partnership return** if the partnership is not organized or registered in California, does not do business here and has no California-source income. A California resident partner of such a partnership may still need to provide the federal Form 1065.
4. **Not this skill:** a single-member LLC (`ca-smllc-form-568`), an LLC that elected corporate status (Form 100 or 100S), a publicly traded partnership taxed as a corporation (Form 100). A qualifying joint venture that validly elected out under IRC 761(a) files Form 565 only for the election year; attach a copy of the operating agreement **and all amendments**, unless a copy has previously been filed with the FTB. The actual qualifying election must be established.
5. **Doing business, with distinct owner populations.** A nonregistered foreign LLC that is a general partner of a **limited partnership** doing business in California files its own Form 568. A nonregistered foreign partnership that is a general partner of a partnership doing business here files Form 565. For either such foreign owner that is a member of an LLC doing business in California, establish whether it has **any ability OR authority, directly OR indirectly, to influence OR participate in the management OR operation** of that LLC. Under the booklet's rule that owner is doing business and files its own Form 568 (the LLC) or Form 565 (the partnership). Do not require a formal management title, or transplant one owner/entity population into the other. The sales, property and payroll test is in [ca-llc-fee-and-tax](ca-llc-fee-and-tax.md).

### Step 2: carry the federal return into Form 565 or 568 at California amounts

1. Use worldwide amounts under California law. Form 565 Side 1 lines 1 to 23 carry only trade or business income and deductions; rental activity and portfolio items go only to Schedule K (565). The original note that Form 565 lines 4 to 11 use separate gross gains/losses is retained as an unresolved historical form-mapping topic, not a usable 2026 transfer instruction. Establish the actual fields and gross/net rule before posting. Check this point with one of our partner accountants.
2. Figure California depreciation and amortization on FTB 3885P and enter it on Form 565 line 17a (or federal Form 8825, line 14, as appropriate). Do not put an IRC 179 deduction on line 17a: it passes to the partners on Schedule K line 12.
3. Watch the federal differences the booklet lists: California does not conform to IRC 199A, IRC 951A (GILTI), the opportunity zone deferral and exclusion, or the IRC 1045 and 1202 small business stock rules; it differs on IRC 168(k) bonus depreciation; the other-state-tax deduction and federal required-payment rule of IRC 7519 need their own operative confirmation before an adjustment is used. California generally does not conform to all OBBBA changes; do not treat that as a conclusion on every provision. These are a 2025-booklet differences checklist, not a computed 2026 adjustment or a substitute for the applicable law of the particular item. Check unresolved conformity items with one of our partner accountants.
4. In the 2025 layout, charitable cash/noncash contributions pass through on Schedule K lines 13a/13b with an itemized list for the 50%, 30% and 20% limitations. The booklet's cash-gift comparison expressly describes a federal period ending before 1 January 2026 and a California 50% limit. It does not by itself settle every 2026 partner deduction, organization classification, substantiation or percentage limit; keep that actual deduction non-usable until established. Check this point with one of our partner accountants.

### Step 3: Schedule K (565 or 568)

1. Column (b): amounts from the federal Schedule K (1065).
2. Column (c): only adjustments for differences between California and federal law, line by line. Not adjustments for California source.
3. Column (d): column (b) plus column (c), the worldwide total under California law.
4. Do **not** apply the apportionment formula on Schedule K. Line 14 (federal self-employment) has no California line. California credit lines differ from the federal: 15a withholding (K-1 only), 15b low-income housing, 15c and 15d rental credits, 15e nonconsenting member tax, 15f other credits with a statement.

### Step 4: apportion or source for nonresident partners (Schedule R)

| If the partnership conducts | California-source business income is |
|---|---|
| A trade or business wholly within California | All of it |
| A business inside and outside California whose California part is separate and distinct and can be separately accounted for | Only that separate California income |
| A single trade or business inside and outside California | For an independently established ordinary sales-factor case, business income times the lawful sales factor from Schedule R, attached to the return. The actual statutory business/partner classification and special-factor rules must first be established; a sales ratio alone is insufficient |

Nonbusiness rents, royalties and gains from real or tangible property in California are California-source. Nonbusiness income from intangibles is sourced at the partner level, not entered in column (e), and ordinarily reported in Table 1 **net of related expenses**. If the partnership knows the partner is a resident individual, it **need not** complete Table 1 for that partner; this is permission not to complete it, not a prohibition. If an income item mixes subclasses, such as short- and long-term capital gain, attach a supplemental breakdown of each subclass. Complete Schedule R before the Schedules K-1. An investment partnership (at least 90% of asset cost in qualifying investment securities, deposits and needed office assets, and at least 90% of gross income from interest, dividends and gains on those securities) produces income that is generally not California-source for a nonresident partner, subject to the booklet's exceptions; answer Form 565 Question V (Form 568 Question L).

### Step 5: the California Schedule K-1 for each partner

1. One California Schedule K-1 (565) or (568) per partner, attached to the return. Do not attach federal Schedules K-1 (1065). The number of K-1s must equal the number of partners at Question L (Form 565) or members at Question K (Form 568). A computer-generated substitute needs FTB approval.
2. Questions A to L: entity type (an exempt organization checks box 10; a disregarded entity partner shows its owner's name and TIN), foreign partner, percentages in decimal form with four decimal places (50.0000), tax-basis capital using California amounts (2025 K-1 (565) Item L versus K-1 (568) Item K).
3. Columns (b) to (d) as on Schedule K. Column (e): the partner's California-source or apportioned amounts and California credits. If the partnership knows the partner is a resident individual, answer "Yes" to Question I on Schedule K-1 (565) or Question H on Schedule K-1 (568) and complete column (d) only; complete column (e) for all other partners.
4. Table 1: nonbusiness intangible income, net of related expenses, with the known-resident-individual noncompletion exception and mixed-subclass breakdown in Step 4. Table 2: Parts A to C for unitary partners (or where unity is uncertain), Part C (California property, payroll and sales) for every non-unitary partner other than an individual. Table 3: for partners that are partnerships or LLCs, the California cost of goods sold, deductions and gross rents they need for their own LLC fee.
5. Line 15a withholding is reported to the partner on Form 592-B; the partner cannot claim withholding from the K-1. Line 15e on a Schedule K-1 (568) shows nonconsenting member tax the LLC paid for that member.
6. Give each partner the K-1 and the Partner's Instructions for Schedule K-1 by the return's due date.

### Step 6: multi-member LLC only, FTB 3832 and Schedule T

1. The booklet calls for FTB 3832 for the first taxable period the LLC became subject to tax with nonresident members and any period with an unsigned nonresident member; keep a signed form for each member, with separate forms permitted. For the payment decision, establish whether each required agreement was **timely filed with the FTB** under the applicable agreement rules. A signature, or signing before an eventually filed return, does not establish timely filing. If the actual legal timeliness or filing evidence is unresolved, hold that member's consent/payment outcome. Check this point with one of our partner accountants. The original departed-member/second-part note is retained as a form-completion question; actual required signatures and the issued form must be established, not inferred from that note. Check this point with one of our partner accountants.
2. For each nonresident member for whom the required agreement was not timely filed, apply the statutory nonconsenting-member payment method, subject to the actual legal conditions above. On the historical 2025 Schedule T, Side 4: column (c) the member's California-source distributive share, column (d) the rate, (e) = (c) times (d), (f) tax previously withheld **and paid** by the LLC for that member, supported by the remittance and Form 592-B, (g) = (e) minus (f), not below zero. Carry the total to Side 1 line 5, the line labeled for Schedule T. The original 2025 footer/line-4 discrepancy is retained as a historical warning: use the actually verified destination labeled for Schedule T, not an unverified footer or projected 2026 line.
3. Side 1 of the 2025 Form 568: line 1 total income from Schedule IW, line 2 LLC fee, line 3 annual tax, line 4 PTE elective tax, line 5 nonconsenting members' tax, line 6 partnership level tax, line 7 total (lines 2 to 6), line 8 payments with FTB 3537, 3522 and 3536, line 11 withholding on payments to the LLC, line 16 tax and fee due.
4. A consent agreement or Schedule T payment does not satisfy the member's own California filing requirement, and does not itself end the LLC's domestic nonresident withholding duty. Apply the $1,500 trigger, taxable-income distribution scope and actual exemption/waiver conditions separately; not every distribution automatically incurs 7%. An LLC that pays the tax for all nonconsenting members may ask the FTB for a withholding waiver.

### Step 7: tax and payment lines on Form 565

Line 24: the $800 annual tax (LP, LLP, REMIC). Line 25: PTE elective tax from FTB 3804. Line 26: partnership level tax after a federal centralized audit (usually on an amended return). Line 28: withholding on payments to the partnership (attach Form 592-B or 593); the partnership may claim part, up to the tax due, and allocate the rest to all partners, or allocate all of it. Line 29: amount paid with FTB 3538. Line 30: PTE elective tax payments, kept separate from other payments. Line 32: use tax, only if the partnership need not report it directly to the CDTFA. Payments go first to use tax.

### Step 8: withholding on nonresident partners during the year

1. **Domestic nonresident partners** (nonresident individuals; corporations not qualified in California or without a permanent place of business here; partnerships/LLCs without a permanent place of business here; a trust without a resident grantor, beneficiary or trustee; an estate whose decedent was not a California resident): establish the actual payee classification under the applicable withholding rules. Under the ordinary rule, excluding backup withholding, the first $1,500 of California-source payments in the calendar year is optional; begin withholding as soon as the total exceeds $1,500. Apply 7% to the taxable California-source distribution, including property, subject to the actual exemption or FTB direction. A genuine return of capital or non-taxable distribution is excluded. Do not apply domestic rules to a foreign partner. Remit with Form 592-Q by period, file Form 592-PTE with its schedule of payees by January 31 (February 1, 2027 for 2026), and give each payee Form 592-B. Taxable income of the nonresident partner is the distributive share of California-source income, not the amount distributed.
2. **Foreign partners**: withhold on allocable California trade or business income at the R&TC 18666 rates, pay with Form 592-A, report on Form 592-F. File domestic and foreign withholding separately because their dates differ.
3. A partnership that was itself withheld upon follows the entity-offset/remaining-credit method in Step 7, then allocates the remaining credit to all partners, residents included, in accordance with their interests on Form 592-PTE. A general partnership allocates the entire amount. The PTE cannot obtain a refund of excess withholding. Keep this withholding distinct from a Schedule T payment/line 15e credit. [FTB Pub. 1017, Q98–101](https://www.ftb.ca.gov/forms/misc/1017.html).
4. Reduced withholding or a waiver: ask the FTB in writing (a Form 588 waiver or a Form 589 reduced rate request, also online) and establish the FTB's actual authorization before relying on it; a request alone is not a waiver.

### Step 9: answer the other questions and sign

1. Question I: three questions on changes in control or ownership of entities owning California real property. Any "Yes" requires form BOE-100-B with the Board of Equalization within 90 days of the event, or penalties apply.
2. Form 565 letters: Question U (withholding), Question V (investment partnership), Question X (attach federal Form 8886 for a reportable transaction); on Form 568 these are Questions P, L and V. Also on Form 565: Questions CC and DD (deferred income), EE (DBA names), FF (prior entity types in the last five years), GG (first year in California), JJ (at-risk aggregation or passive grouping).
3. Final year: check Item H(2) on Form 565 and Item H(1) on each K-1 and attach a statement explaining the termination. Short year: write "Short Period" at the top of Side 1.
4. A general partner must sign Form 565; if a receiver, trustee in bankruptcy or assignee controls the property/business, that person signs under the booklet's exception. A paid preparer signs with a PTIN and gives the partnership a copy. On the 2025 return, the "Yes" box lets the FTB talk to that preparer until the due date, without extensions, of the following year's return. The required Form 568 signer/authority has not been established from a readily known completed native clause in this packet. Do not transplant Form 565's general-partner rule or assume any manager/member can sign; keep the actual Form 568 signature and filing-completion decision non-usable. Check this point with one of our partner accountants.

## Boundary and exception table

| Situation | Treatment |
|---|---|
| General partnership with California-source income but no SOS filing | Files Form 565; no $800 annual tax |
| LP registered with the SOS, no California business, no California-source income | Files Form 565 under the "SB 1106 Filing" reduced program; still pays the $800 |
| LP filing only to report California-source income, not doing business, not registered, not organized in California | Files Form 565; no annual tax |
| Nonregistered foreign LLC, not doing business, with California-source income | Files Form 565, not Form 568 |
| Nonregistered foreign LLC that is a general partner of an LP doing business in California | Doing business: files its own Form 568 |
| Series LLC whose series are separate under home-state law | Each series registered or doing business in California files its own Form 568 and pays its own annual tax and fee |
| Partner is a California resident individual | K-1 (565) Question I or K-1 (568) Question H "Yes"; column (d) only; any credit for tax paid to another state is the partner's (Schedule S) |
| Nonresident LLC member for whom the required agreement was not timely filed with the FTB | Establish actual legal timeliness; a signature alone does not settle it. Apply the ordinary original-due-date Schedule T payment rule, subject to the unverified 2026 rate/layout hold; still tests domestic withholding independently, including the $1,500 trigger, taxable distribution and actual exemption/FTB direction |
| Partner is a partnership or LLC | Complete Table 3 and the K-1 for that partner; its own owners get a share of any line 15e credit |
| Partnership received Form 592-B (it was withheld upon) | Claim up to the tax due on Form 565 line 28 (or Form 568 line 11) and allocate the rest on Form 592-PTE; neither form refunds withholding to the entity (FTB Pub. 1017, Q99) |
| IRS changes the federal return for any reason, including an examination or BBA audit | Form 565: file an amended return within six months of the final federal adjustments. Form 568: within six months of the final federal determination if the LLC fee or tax a member owes is affected. Partnership level tax on Form 565 line 26 or Form 568 line 6 |
| Amended return | Check Form 565 Item H(3) and K-1 Item H(2), give each affected partner an amended K-1, explain each change; amend any group Form 540NR filed |
| Return filed after the extended due date | Establish the applicable penalty statute and failure period. The precise start-date rule for the $18 partnership information penalty is not verified here; do not automatically count it from the original date or treat an ordinary tax-based penalty's timing as its authority. The separately proved $18/month-or-part-month, partner-count, 12-month cap and reasonable-cause conditions remain. Hold the actual timing/assessment. Check this point with one of our partner accountants. |

### Red flags to raise with the client

- Federal K-1s sent to partners as if they were the California K-1: the FTB requires the California form, and a return without required K-1 information draws the $18 per partner penalty.
- A required nonresident agreement not timely filed with the FTB in a prior year: investigate Schedule T exposure and actual payment conditions; a signed but untimely/unfiled agreement is not a free pass.
- Distributions to nonresident partners above $1,500 with no Form 592-Q payments.
- A change in control of an entity owning California real property with no BOE-100-B filed.

## Worked cases

**Original case inputs and output history retained.** These fictional worksheets preserve every original financial input and output below. They are conditional computations using the historical 2025 layout, not ready-to-file 2026 results. Case 1 requires a lawful ordinary sales-factor classification and actual partner-level treatment. Case 2 has not established the issued 2026 Schedule T rate/layout or that the $3,500 merely described as withheld/reported was also paid to the FTB. Its $11,260 output is therefore non-usable as an actual 2026 assessment. Case 2 also has not established that M2's consent agreement was timely filed with the FTB. Its Way B zero cannot follow merely from signing before the actual return is filed; that original signature-only decision and both conditional outputs remain historical, not a new timely-filing fact or an actual liability award. Do not invent a payment fact to retain it. If the stipulated 12.3% illustration is used but the $3,500 was not paid, that credit cannot reduce the illustrative $14,760 gross amount. Actual 2026 outcomes remain held. Check this point with one of our partner accountants.

### Case 1: LP on Form 565 with nonresident partners

Sierra Ridge Partners LP is a California LP registered with the SOS, calendar year 2026. It runs one business inside and outside California. The federal Schedule K (1065) line 1 ordinary business income is $280,000. California depreciation on FTB 3885P is $20,000 lower than federal, so Schedule K (565) line 1 column (c) is +$20,000 and column (d) is $300,000. Schedule R: California sales $1,200,000 of $2,000,000 total, a sales factor of 60%.

Partners: a general partner who is a California resident individual (10%), a Nevada resident individual limited partner A (60%), and a Delaware C corporation limited partner B with no California permanent place of business (30%).

- **K-1 for the resident GP:** Question I "Yes", column (d) $30,000 only.
- **K-1 for A:** column (d) $180,000, column (e) $300,000 × 60% × 60% = $108,000. A reports $108,000 on Form 540NR.
- **K-1 for B:** column (d) $90,000, column (e) $54,000, plus Table 2 Part C (its share of California property, payroll and sales).
- **Withholding:** the partnership distributed $60,000 to A and $30,000 to B in 2026. Using last year's California ratio of 60%, 7% withholding is $2,520 for A and $1,260 for B. Paid with Form 592-Q by the period dates, reported on Form 592-PTE by February 1, 2027, with Form 592-B to each.
- **Tax:** line 24 $800, line 27 $800. The partnership will extend, so it pays $800 with FTB 3538 by March 15, 2027 (line 29) and files by October 15, 2027: line 35 tax due $0.
- **If the return or K-1s were late or incomplete:** $18 × 3 partners = $54 a month, at most $648.

```oa-check
name: CA Form 565 LP, 2026, Schedule R 60%, two nonresident partners
inputs:
  fed_line1: 280000
  ca_adjustment: 20000
  ca_sales: 1200000
  total_sales: 2000000
  share_a: 0.60
  share_b: 0.30
  dist_a: 60000
  dist_b: 30000
  prior_year_ratio: 0.60
  annual_tax: 800
  paid_with_3538: 800
  partners: 3
steps:
  - col_d_total: fed_line1 + ca_adjustment
  - sales_factor: ca_sales / total_sales
  - col_e_total: col_d_total * sales_factor
  - col_d_a: col_d_total * share_a
  - col_e_a: col_e_total * share_a
  - col_e_b: col_e_total * share_b
  - withholding_a: round(dist_a * prior_year_ratio * 0.07, 2)
  - withholding_b: round(dist_b * prior_year_ratio * 0.07, 2)
  - line_27_total_tax: annual_tax
  - line_35_tax_due: line_27_total_tax - paid_with_3538
  - late_penalty_per_month: 18 * partners
  - late_penalty_max: 18 * partners * 12
expected:
  col_d_total: 300000
  sales_factor: 0.6
  col_e_total: 180000
  col_d_a: 180000
  col_e_a: 108000
  col_e_b: 54000
  withholding_a: 2520
  withholding_b: 1260
  line_27_total_tax: 800
  line_35_tax_due: 0
  late_penalty_per_month: 54
  late_penalty_max: 648
```

### Case 2: multi-member LLC, a nonresident member who will not sign FTB 3832 (decision)

Rates and lines follow the 2025 Form 568; confirm the 2026 Schedule T rate before filing.

Coastline Studio LLC is organized in California, classified as a partnership, calendar 2026, with all its business in California. Members: a California resident individual (50%), an Oregon resident individual M2 (30%), and a Delaware C corporation (20%) that signs FTB 3832. Schedule IW total income is $900,000, so the LLC fee is $2,500 (band in [ca-llc-fee-and-tax](ca-llc-fee-and-tax.md)). The LLC paid the $800 annual tax on FTB 3522 on April 15, 2026 and the $2,500 estimated fee on FTB 3536 on June 15, 2026. California-source ordinary income is $400,000; M2's share is $120,000. The LLC distributed $50,000 to M2 and withheld 7%, $3,500, reported on M2's Form 592-B.

**Way A, M2 does not sign.** Schedule T: $120,000 × 12.3% = $14,760, less $3,500 withheld = $11,260. Side 1: line 2 $2,500, line 3 $800, line 5 $11,260, line 7 $14,560; line 8 $3,300; line 16 tax and fee due $11,260, payable by March 15, 2027 even if the LLC extends (with FTB 3537). M2's Schedule K-1 (568) line 15e shows $11,260, a payment on M2's behalf that M2 claims on Form 540NR by attaching the K-1.

**Way B, M2 signs FTB 3832 before the return is filed.** Line 5 is $0, line 7 is $3,300 and line 16 is $0. The LLC still withholds 7% on distributions to M2. M2 files Form 540NR and pays its own tax.

**What decides it:** $11,260 of LLC cash on March 15, 2027 in Way A, computed at the top individual rate on M2's whole California share. Way A suits a member who cannot be reached or will not consent; the operating agreement should say how the LLC recovers the payment from M2's distributions. M2 must file a California return in both ways.

```oa-check
name: CA Form 568, Schedule T for one nonconsenting nonresident individual, worked both ways
inputs:
  m2_ca_share: 120000
  individual_rate: 0.123
  m2_withheld: 3500
  llc_fee: 2500
  annual_tax: 800
  paid_3522: 800
  paid_3536: 2500
steps:
  - schedule_t_e: m2_ca_share * individual_rate
  - schedule_t_g: max(schedule_t_e - m2_withheld, 0)
  - line_7_not_signed: llc_fee + annual_tax + schedule_t_g
  - line_8_payments: paid_3522 + paid_3536
  - line_16_not_signed: line_7_not_signed - line_8_payments
  - line_7_signed: llc_fee + annual_tax
  - line_16_signed: line_7_signed - line_8_payments
  - cash_difference: line_16_not_signed - line_16_signed
expected:
  schedule_t_e: 14760
  schedule_t_g: 11260
  line_7_not_signed: 14560
  line_8_payments: 3300
  line_16_not_signed: 11260
  line_7_signed: 3300
  line_16_signed: 0
  cash_difference: 11260
```

## When to refuse or refer

- **Unitary partners and combined reports:** a corporate partner whose business is unitary with the partnership combines its share of factors; Table 2 is only the input. Refer the partner's return.
- **Tiered structures:** upper-tier partnerships, line 15e credits passing through several tiers, and withholding allocated through more than one Form 592-PTE.
- **Federal centralized audit (BBA) adjustments,** push-out elections and the California partnership level tax under R&TC 18622.5.
- **Foreign partners** where the federal IRC 1446 position, treaty claims or the extra 1% apply.
- **A suspended or forfeited entity**, a conversion between entity types, or cancellation of an LP (Form LP-4/7) or LLP (Form LLP-4) at the SOS.
- **Investment partnership status** that changes a nonresident partner's sourcing, and any income interrelated with the partner's other California business.
- **Disputed classification**, including the pre-1997 California corporate-classification exception (FTB 3574).

## Filing and payment

1. **Portal:** a return prepared with tax software must be e-filed with the FTB (business e-file). Pay through Web Pay for Businesses at ftb.ca.gov/pay (immediate or scheduled up to a year ahead), by credit card through ACI Payments (fee charged), or by electronic funds withdrawal in software. Paying electronically means no FTB 3587 (Form 565) or FTB 3588 (Form 568) voucher.
2. **Paper:** Form 565 or 568 with a payment to Franchise Tax Board, PO Box 942857, Sacramento, CA 94257-0501; without a payment or paid electronically, or requesting a refund, to PO Box 942857, Sacramento, CA 94257-0500; a voucher for an e-filed return to PO Box 942857, Sacramento, CA 94257-0531. Write the FEIN, SOS file number and "2026 Form 565" or "2026 Form 568" on the check.
3. **By March 15, 2027:** the ordinary calendar partnership return, or the applicable original-due-date payments if filing on a valid extension: $800 for an LP or LLP via the appropriate FTB 3538 route; an LLC's fee balance via FTB 3536 and Schedule T payment via FTB 3537. Distinguish the already separately due LLC annual tax and estimated fee; do not use FTB 3537 for either. Establish the issued 2026 vouchers, identifiers and actual payment instructions before remitting; the blocked/missing documents are not silently replaced. **By October 15, 2027:** the extended return.
4. **Partner delivery and filing:** furnish each partner's K-1 by the applicable return due date; do not wait for a later actual filing. Give each partner the California K-1 and instructions; send Forms 592-B; partners file Form 540 or 540NR (or join a group nonresident Form 540NR under R&TC 18535, which may include partners with over $1,000,000 of California taxable income, who owe the extra 1%; see FTB Pub. 1067). Corporate partners may have their own filing duty.
5. **Ending an LP or LLP:** file a timely final Form 565 and pay the $800 for that year, file the SOS cancellation, and do no business afterwards. If the SOS filing is made within 12 months of the timely final return, no annual tax is owed for later years.

## Completion checklist

- [ ] Return type confirmed (565, 568, or neither) and the annual tax decided
- [ ] Federal Form 1065 final; FTB 3885P (565) or FTB 3885L (568) and other California adjustments made
- [ ] Schedule K columns (b), (c), (d) tie to the federal return and California law
- [ ] Schedule R completed before the K-1s, if apportioning
- [ ] One California K-1 per partner; count equals Question L (565) or Question K (568); percentages to four decimals; column (e) for every non-resident-individual partner; Tables 1 to 3 as needed
- [ ] Required nonresident agreements actually and timely filed with the FTB, or the applicable Schedule T payment properly established; signature alone, an unverified 2026 rate or an assumed remittance does not complete this check
- [ ] Form 592-Q payments, Form 592-PTE (and 592-A and 592-F for foreign partners) and Forms 592-B issued
- [ ] Form 565 Questions I, L, P, U, V, X (Form 568: its own letters, including K, L, P, V) answered; BOE-100-B filed if needed
- [ ] Required signature/authority established: the proved Form 565 general-partner/receiver exception is distinct; actual Form 568 signer remains a non-usable hold pending its operative clause. Filing/payment confirmations must also be established
- [ ] K-1s and instructions given to partners by the due date

## Mistakes to avoid

- 2026-12-11: a historical 2025 form map is not an issued 2026 return. Keep the foreign-LLC Form 565 exception, $1,500 domestic-withholding trigger, withheld-AND-paid credit condition, entity-offset versus pass-through credit distinction, and actual waiver conditions; a bank narrative or request does not establish payment or approval. Preserve historical cases while holding unsupported 2026 outcomes.

## Sources

| Source | URL | Read on |
|---|---|---|
| FTB, 2025 Instructions for Form 565, Partnership Tax Booklet (revised 03/2026). Read for General Information A, D (who must file, SB 1106 reduced filing, Form 565 or 568), E (due date, seven-month extension, addresses), F (annual tax), G ($18 penalty, R&TC 19172), J (amended returns and federal changes), N (group returns, R&TC 18535), O (investment partnerships), P (LP and LLP cancellation), Q (withholding, R&TC 18662 and 18666), the federal/state differences, line instructions 17a and 24 to 37, Questions I, J, L, P, U, V, X, CC to JJ, and the Schedule K and K-1 (565) instructions including column (e), Tables 1 to 3 and lines 15a and 15e | https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html | 2026-12-03 |
| FTB, 2025 Form 565, Partnership Return of Income. Read for Side 1 lines 22 to 38 and Question J boxes | https://www.ftb.ca.gov/forms/2025/2025-565.pdf | 2026-12-03 |
| FTB, 2025 Instructions for Form 568, Limited Liability Company Tax Booklet (revised 03/2026). Read for General Information D, E (due dates, seven-month extension for LLCs classified as partnerships), F (series LLCs, nonconsenting members' tax), G (penalties), J (federal changes), Questions K, L, P and V, line 17a (FTB 3885L), Schedule K-1 (568) Question H, P (nonresident members, FTB 3832), the Side 1 line 5 instructions, Schedule T and Schedule K-1 (568) line 15e | https://www.ftb.ca.gov/forms/2025/2025-568-booklet.html | 2026-12-03 |
| FTB, 2025 Form 568, Limited Liability Company Return of Income. Read for Side 1 lines 1 to 21 and Schedule T columns (a) to (g) | https://www.ftb.ca.gov/forms/2025/2025-568.pdf | 2026-12-03 |
| FTB, 2025 FTB 3832, Limited Liability Company Nonresident Members' Consent | https://www.ftb.ca.gov/forms/2025/2025-3832.pdf | 2026-12-03 |
| FTB, 2025 FTB 3538, Payment for Automatic Extension for LPs, LLPs, and REMICs. Read for the seven-month extension to the 15th day of the 10th month and the $800 payment date | https://www.ftb.ca.gov/forms/2025/2025-3538.pdf | 2026-12-03 |
| FTB, 2025 FTB 3537, Payment for Automatic Extension for LLCs. Read for the seven-month extension and payment of nonconsenting members' tax (not the annual tax or fee) | https://www.ftb.ca.gov/forms/2025/2025-3537.pdf | 2026-12-03 |
| FTB, 2025 Instructions for Form 592-PTE. Read for who files, the $1,500 threshold, payment periods and the $40, $80 and $130 per-payee penalties | https://www.ftb.ca.gov/forms/2025/2025-592-pte-instructions.html | 2026-12-03 |
| FTB, 2025 Instructions for Form 592. Read for the 7% rate and payment periods | https://www.ftb.ca.gov/forms/2025/2025-592-instructions.html | 2026-12-03 |
| FTB Pub. 1017, Resident and Nonresident Withholding Guidelines (revised 02/2026). Read for Q29 and Q30 (withholding on members who signed or did not sign FTB 3832), Q97, Q99 (no refund of withholding credits to a PTE), Q120 to Q122 (forms, Form 592-PTE due January 31, payment periods, foreign partner dates) | https://www.ftb.ca.gov/forms/misc/1017.html | 2026-12-03 |
| FTB Pub. 3556, Limited Liability Company Filing Information. Read for the nonconsenting member tax base (distributive share of California-source income, less withholding, at the highest marginal rate) | https://www.ftb.ca.gov/forms/misc/3556.html | 2026-12-03 |
| FTB, 2026 California Tax Rate Schedules. Read for the 12.30% top rate on Schedules X, Y and Z | https://www.ftb.ca.gov/forms/2026/2026-540-tax-rate-schedules.pdf | 2026-12-03 |


| FTB 2025 Form 565 booklet: newly read ordinary filing/annual tax/deadline/extension, California amounts and K/K-1 sourcing, credit allocation, signatures, amended/final returns and specified 2025 mapping; no complete 2026 form or protected-statute read claimed | https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html | 2026-12-11 |
| FTB 2025 Form 568 booklet: newly read nonconsenting-member consent/payment/credit, Schedule T and resident-column conditions and specified 2025 mapping; issued 2026 layout/rates remain held | https://www.ftb.ca.gov/forms/2025/2025-568-booklet.html | 2026-12-11 |
| FTB Pub. 1017, revised 02/2026: newly read Q98–101 and Q120–122, entity offset/no-refund/pass-through and domestic/foreign form/date distinctions; other publication topics not adopted | https://www.ftb.ca.gov/forms/misc/1017.html | 2026-12-11 |
| 2025 Form 592-PTE instructions: newly read payee/PTE definitions, $1,500 first-payments gateway, annual/reporting and specified penalties; no issued 2026 form claim | https://www.ftb.ca.gov/forms/2025/2025-592-pte-instructions.html | 2026-12-11 |

Statutes named above (R&TC 17951-4 regulation, 18535, 18622.5, 18662, 18666, 19172, 25128) were read through the FTB booklets that cite them; the leginfo pages returned a security check on 2026-12-03 and were not read directly.

Not yet confirmed: the 2026 Form 565 and Form 568 booklets, forms, FTB 3832, FTB 3537 and FTB 3538 returned "not found" on 2026-12-03, so the 2026 side, line and column numbers, the 2026 Schedule T rates and any 2026 change to the Question P limits are not confirmed; the ending date of the paid preparer authorization on the 2026 return; FTB Pub. 1067 (group nonresident return) and the Partner's Instructions for Schedule K-1 (565) were not read; FTB Pub. 3556 still says a six-month extension for LLCs, while the 2025 Form 568 booklet and FTB 3537 say seven months for LLCs classified as partnerships, and this skill follows the booklet.


**Remaining non-usable positions.** The 2025 Question P versus L/M domestic/partner-count/Item J–L qualifications, gross-gain/loss fields, departed-member signatures, all issued-2026 form transfers/rates/authorization end dates, timely-filed-consent rules/evidence, actual Form 568 signer and the $18 information-penalty start date, complete partner/group-return instructions (including Pub. 1067), special apportionment/investment/unitary/foreign/BBA cases, current provision-specific conformity/charitable limits, actual waivers/payment evidence and professional-advice duties must be established before the affected treatment is used. The recorded leginfo security checks and missing 2026 documents remain source-access holds; unread or missing-law questions are not called client facts. Check this point with one of our partner accountants.
