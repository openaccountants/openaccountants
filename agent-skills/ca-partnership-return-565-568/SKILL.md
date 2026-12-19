---
name: ca-partnership-return-565-568
description: "Prepare the California partnership return for tax year 2026, the state side of federal Form 1065. Which return applies (Form 565 for general partnerships, LPs, LLPs and REMICs; Form 568 for multi-member LLCs classified as partnerships), how to carry the federal Form 1065 and Schedule K-1 into Schedule K (565 or 568) and California Schedule K-1 columns (b) to (e), California law adjustments, Schedule R apportionment for nonresident partners, the $800 annual tax for LPs and LLPs, FTB 3832 nonresident member consent and Schedule T nonconsenting member tax, Form 592 withholding on nonresident and foreign partners, the per-partner late filing penalty, due dates, extensions, e-file and what partners do next. Trigger on \"California partnership return\", \"Form 565\", \"Form 568 multi-member LLC\", \"Schedule K-1 (565)\", \"Schedule K-1 (568)\", \"Form 1065 California\", \"K-1 California\", \"FTB 3832\", \"nonconsenting nonresident member\", \"Form 592-PTE\"."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/ca-partnership-return-565-568"
  jurisdiction: "US-CA"
  tax_year: "2026"
  last_updated: "2026-12-03"
  reviewed_by: "Raz Gasparyan"
---

# California partnership return: Form 565, multi-member Form 568 and Schedule K-1 (tax year 2026)

> **Source-cited, accountant-approved.** Built from the FTB's 2025 Form 565 and Form 568 booklets (both revised 03/2026), the 2025 Form 565 and Form 568, FTB 3832, FTB 3537 and FTB 3538, the 2025 Form 592 and 592-PTE instructions, FTB Pub. 1017 (revised 02/2026) and FTB Pub. 3556, read on 2026-12-03. The FTB had not published the 2026 Form 565 or 568 booklets on that date, so form sides, lines and columns below follow the 2025 layout. Reviewed and approved by Raz Gasparyan on 2026-12-03.

**Answer first.** A partnership that does business in California or has California-source income files **Form 565** (general partnerships, LPs, LLPs, REMICs); an LLC classified as a partnership files **Form 568** instead. For calendar 2026 both are due **March 15, 2027**, with an automatic **seven-month** extension to **October 15, 2027** that does not extend payment. Start from the federal Form 1065: Schedule K (565 or 568) shows federal amounts in column (b), California law adjustments in column (c) and California worldwide amounts in column (d), and each partner's California Schedule K-1 adds column (e), the California-source (apportioned) share that a nonresident partner reports. An LP or LLP pays the **$800** annual tax with the return; a general partnership pays none. A multi-member LLC must get **FTB 3832** signed by each nonresident member or pay that member's tax itself on **Schedule T** (12.3% for an individual in the 2025 Schedule T table, the same as the 2026 top individual rate; the 2026 table is not yet issued) by the original due date. Late or incomplete returns cost **$18 per partner per month**, up to 12 months, with no small-partnership exception.

## Scope and who this is for

For the preparer of a California partnership return for a 2026 taxable year: a general partnership, LP, LLP or REMIC on Form 565, or a multi-member LLC classified as a partnership on Form 568, and the partners who receive the California Schedule K-1.

Out of scope, and where it lives:

- The federal Form 1065 and federal Schedule K-1 themselves: [us-form-1065-partnership](../../federal/us-form-1065-partnership.md). This skill starts from the finished federal return.
- The LLC annual tax, the LLC fee, Schedule IW, the estimated fee and the doing-business thresholds: [ca-llc-fee-and-tax](ca-llc-fee-and-tax.md). A single-member LLC: `ca-smllc-form-568`.
- The pass-through entity elective tax (Form 565 line 25, Form 568 line 4): `ca-pte-elective-tax`.
- The general late filing and late payment penalties, interest and relief: `ca-deadlines-penalties-interest`.
- The partner's own return: `ca-540-individual-return` (residents) and `ca-residency-leaving-california` (Form 540NR); the tax rates: `ca-income-tax`.
- A publicly traded partnership taxed as a corporation (Form 100) and any LLC classified as a corporation (Form 100 or 100S).

This Guide provides information and computations for professional review before filing. For any federal point that touches it, [Circular 230 §10.37](https://www.ecfr.gov/current/title-31/subtitle-A/part-10/subpart-B/section-10.37) requires the advice to rest on the client's actual facts and documents; do not assume a return will escape examination.

## Ask the client first

1. **What is the entity under state law, and how is it classified?** General partnership, LP, LLP, REMIC, or LLC; where it was formed; whether it is registered with the California Secretary of State (SOS); any federal Form 8832 election.
2. **What ties it to California?** Activity in California, California-source income, and its sales, property and payroll inside and outside California (for the doing-business test and Schedule R).
3. **The finished federal Form 1065**, with federal Schedules K and K-1, and the depreciation detail (California figures depreciation on FTB 3885P for Form 565, FTB 3885L for Form 568).
4. **Every partner or member** during the year: name, SSN or FEIN, entity type, general or limited, state or country of residence or commercial domicile, profit, loss and capital percentages, and whether any partner is a partnership, LLC or disregarded entity.
5. **For an LLC with nonresident members:** which nonresident members have signed or will sign FTB 3832.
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
| Failure to file on time, or a return or Schedules K-1 missing required information | $18 times the number of partners (or members) at any time in the year, for each month or part month the failure continues, up to 12 months. Interest runs on the penalty from the notice date. The federal small-partnership exception does not apply (R&TC 19172). Unless reasonable cause | [2025 Form 565 booklet, General Information G](https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html); [2025 Form 568 booklet, General Information G](https://www.ftb.ca.gov/forms/2025/2025-568-booklet.html) |
| Nonconsenting nonresident member tax (Form 568, Schedule T) | The member's distributive share of California-source income times the Schedule T rate (2025 table: 12.3% individual, partnership, LLC, estate or trust; 8.84% C corporation; 1.5% S corporation; the 2026 table is not yet issued), less tax the LLC already withheld for that member and reported on Form 592-B; not below zero. Due by the original due date, March 15, 2027 | [2025 Form 568 booklet, Schedule T](https://www.ftb.ca.gov/forms/2025/2025-568-booklet.html); [FTB Pub. 3556](https://www.ftb.ca.gov/forms/misc/3556.html) |
| Withholding on domestic nonresident partners (R&TC 18662) | 7% of distributions of California-source income, the California share estimated by a reasonable ratio (the prior year's ratio is generally accepted). Optional on the first $1,500 a calendar year; required once California-source payments for the year exceed $1,500. None on a return of capital | [2025 Form 565 booklet, General Information Q](https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html); [2025 Form 592-PTE instructions](https://www.ftb.ca.gov/forms/2025/2025-592-pte-instructions.html) |
| Withholding on foreign (non-US) partners (IRC 1446 as modified by R&TC 18666) | On California trade or business income allocable to the foreign partner: 8.84% for a C corporation, 12.3% for individuals, partnerships and fiduciaries, plus 1% on a non-corporate partner's taxable income over $1 million. Paid with Form 592-A on the 15th day of the 4th, 6th, 9th and 12th months of the partnership's year; reported on Form 592-F | [2025 Form 565 booklet, General Information Q](https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html); [FTB Pub. 1017, Q122](https://www.ftb.ca.gov/forms/misc/1017.html) |
| Domestic withholding payment dates (Form 592-Q) and annual return (Form 592-PTE) | Withholding for January to March paid by April 15; April to May by June 15; June to August by September 15; September to December by January 15. Form 592-PTE due January 31 after the year; for 2026 that is Sunday, so Monday February 1, 2027 | [FTB Pub. 1017, Q121](https://www.ftb.ca.gov/forms/misc/1017.html); [2025 Form 592-PTE instructions](https://www.ftb.ca.gov/forms/2025/2025-592-pte-instructions.html) |
| Late Form 592-PTE schedule of payees | Per payee: $40 if 1 to 30 days late, $80 if 31 days to 6 months, $130 if more than 6 months | [2025 Form 592-PTE instructions, E](https://www.ftb.ca.gov/forms/2025/2025-592-pte-instructions.html) |
| Question P (Form 565) short form | 2025 Form 565 Question P: if total receipts are under $250,000, total assets at year end are under $1 million, and Schedules K-1 (Form 1065) are filed with the return and furnished to the partners by the due date with extensions, skip Schedules L, M-1, M-2, Item G and Schedule K-1 (565) Item J | [2025 Form 565 booklet, Question P](https://www.ftb.ca.gov/forms/2025/2025-565-booklet.html) |

### Step 1: pick the return

1. **Form 565** if the entity is a general partnership, LP, LLP or REMIC classified as a partnership and it engages in a trade or business in California or has California-source income. An LP or LLP that is registered with the SOS files even if it does no business here. A registered LP that neither does business in California nor has California-source income may use the reduced filing program: complete Form 565 with all supplemental schedules, attach Schedules K-1 (565) only for partners with California addresses, write "SB 1106 Filing" at the top of Side 1 and enter the total number of partners at Question L.
2. **Form 568** if the entity is an LLC classified as a partnership that does business in California, is organized in California, is registered with the SOS, or has California-source income. Exception: a nonregistered foreign LLC (organized outside California) that is not doing business here but has California-source income, or is filing to report an election for a California resident, files **Form 565**.
3. **No California partnership return** if the partnership is not organized or registered in California, does not do business here and has no California-source income. A California resident partner of such a partnership may still need to provide the federal Form 1065.
4. **Not this skill:** a single-member LLC (`ca-smllc-form-568`), an LLC that elected corporate status (Form 100 or 100S), a publicly traded partnership taxed as a corporation (Form 100). A joint venture that validly elected out under IRC 761(a) files Form 565 only for the election year, with its operating agreement attached.
5. **Doing business** includes a nonregistered foreign LLC or partnership that is a general partner of a partnership doing business in California, or a member of an LLC doing business here with any authority to take part in its management. Those owners file their own Form 568 or 565. The sales, property and payroll test is in [ca-llc-fee-and-tax](ca-llc-fee-and-tax.md).

### Step 2: carry the federal return into Form 565 or 568 at California amounts

1. Use worldwide amounts under California law. Form 565 Side 1 lines 1 to 23 carry only trade or business income and deductions; rental activity and portfolio items go only to Schedule K (565). Form 565 lines 4 to 11 now take gross gains and gross losses on separate lines, not net amounts.
2. Figure California depreciation and amortization on FTB 3885P and enter it on Form 565 line 17a (or federal Form 8825, line 14, as appropriate). Do not put an IRC 179 deduction on line 17a: it passes to the partners on Schedule K line 12.
3. Watch the federal differences the booklet lists: California does not conform to IRC 199A, IRC 951A (GILTI), the opportunity zone deferral and exclusion, or the IRC 1045 and 1202 small business stock rules; it differs on IRC 168(k) bonus depreciation; it allows no deduction for taxes paid to other states; it does not adopt the federal required payment of IRC 7519. California generally does not conform to the federal One Big Beautiful Bill Act.
4. Charitable contributions pass through on Schedule K lines 13a and 13b with an itemized list by 50%, 30% and 20% limits; the California limit for cash gifts to public charities is 50%.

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
| A single trade or business inside and outside California | Business income times the sales factor from Schedule R (except a business described in R&TC 25128(b)), attached to the return |

Nonbusiness rents, royalties and gains from real or tangible property in California are California-source. Nonbusiness income from intangibles is sourced at the partner level, so it goes only in Table 1 of the K-1, never in column (e). Complete Schedule R before the Schedules K-1. An investment partnership (at least 90% of asset cost in qualifying investment securities, deposits and needed office assets, and at least 90% of gross income from interest, dividends and gains on those securities) produces income that is generally not California-source for a nonresident partner, subject to the booklet's exceptions; answer Form 565 Question V (Form 568 Question L).

### Step 5: the California Schedule K-1 for each partner

1. One California Schedule K-1 (565) or (568) per partner, attached to the return. Do not attach federal Schedules K-1 (1065). The number of K-1s must equal the number of partners at Question L (Form 565) or members at Question K (Form 568). A computer-generated substitute needs FTB approval.
2. Questions A to L: entity type (an exempt organization checks box 10; a disregarded entity partner shows its owner's name and TIN), foreign partner, percentages in decimal form with four decimal places (50.0000), Item L tax-basis capital using California amounts.
3. Columns (b) to (d) as on Schedule K. Column (e): the partner's California-source or apportioned amounts and California credits. If the partnership knows the partner is a resident individual, answer "Yes" to Question I on Schedule K-1 (565) or Question H on Schedule K-1 (568) and complete column (d) only; complete column (e) for all other partners.
4. Table 1: nonbusiness intangible income. Table 2: Parts A to C for unitary partners (or where unity is uncertain), Part C (California property, payroll and sales) for every non-unitary partner other than an individual. Table 3: for partners that are partnerships or LLCs, the California cost of goods sold, deductions and gross rents they need for their own LLC fee.
5. Line 15a withholding is reported to the partner on Form 592-B; the partner cannot claim withholding from the K-1. Line 15e on a Schedule K-1 (568) shows nonconsenting member tax the LLC paid for that member.
6. Give each partner the K-1 and the Partner's Instructions for Schedule K-1 by the return's due date.

### Step 6: multi-member LLC only, FTB 3832 and Schedule T

1. Attach FTB 3832 for the first taxable period the LLC became subject to tax with nonresident members, and for any period in which a nonresident member has not signed. The LLC keeps a signed FTB 3832 for every nonresident member; separate forms per member are allowed. Members who left during the year sign in the second part of the form.
2. For each nonresident member who has not signed, complete Schedule T on Side 4: column (c) the member's California-source distributive share, column (d) the rate, (e) = (c) times (d), (f) tax the LLC withheld on that member and reported on Form 592-B, (g) = (e) minus (f), not below zero. Carry the total to Side 1 line 5, the line labeled for Schedule T. The 2025 Schedule T footer says "Side 1, line 4", but line 4 is the PTE elective tax line.
3. Side 1 of the 2025 Form 568: line 1 total income from Schedule IW, line 2 LLC fee, line 3 annual tax, line 4 PTE elective tax, line 5 nonconsenting members' tax, line 6 partnership level tax, line 7 total (lines 2 to 6), line 8 payments with FTB 3537, 3522 and 3536, line 11 withholding on payments to the LLC, line 16 tax and fee due.
4. Signing FTB 3832 or paying Schedule T does not satisfy the member's own California filing requirement, and does not end the LLC's duty to withhold 7% on distributions to that nonresident member. An LLC that pays the tax for all nonconsenting members may ask the FTB for a withholding waiver.

### Step 7: tax and payment lines on Form 565

Line 24: the $800 annual tax (LP, LLP, REMIC). Line 25: PTE elective tax from FTB 3804. Line 26: partnership level tax after a federal centralized audit (usually on an amended return). Line 28: withholding on payments to the partnership (attach Form 592-B or 593); the partnership may claim part, up to the tax due, and allocate the rest to all partners, or allocate all of it. Line 29: amount paid with FTB 3538. Line 30: PTE elective tax payments, kept separate from other payments. Line 32: use tax, only if the partnership need not report it directly to the CDTFA. Payments go first to use tax.

### Step 8: withholding on nonresident partners during the year

1. **Domestic nonresident partners** (nonresident individuals; corporations not qualified in California or without a permanent place of business here; nonresident estates, trusts, LLCs and partnerships without a permanent place of business here): withhold 7% of each distribution of California-source income. Remit with Form 592-Q by period, file Form 592-PTE with its schedule of payees by January 31 (February 1, 2027 for 2026), and give each payee Form 592-B. Taxable income of the nonresident partner is the distributive share of California-source income, not the amount distributed.
2. **Foreign partners**: withhold on allocable California trade or business income at the R&TC 18666 rates, pay with Form 592-A, report on Form 592-F. File domestic and foreign withholding separately because their dates differ.
3. A partnership that was itself withheld upon allocates that credit to all its partners, residents included, on Form 592-PTE.
4. Reduced withholding or a waiver: ask the FTB in writing (a Form 588 waiver or a Form 589 reduced rate request, also online) before relying on it.

### Step 9: answer the other questions and sign

1. Question I: three questions on changes in control or ownership of entities owning California real property. Any "Yes" requires form BOE-100-B with the Board of Equalization within 90 days of the event, or penalties apply.
2. Form 565 letters: Question U (withholding), Question V (investment partnership), Question X (attach federal Form 8886 for a reportable transaction); on Form 568 these are Questions P, L and V. Also on Form 565: Questions CC and DD (deferred income), EE (DBA names), FF (prior entity types in the last five years), GG (first year in California), JJ (at-risk aggregation or passive grouping).
3. Final year: check Item H(2) on Form 565 and Item H(1) on each K-1 and attach a statement explaining the termination. Short year: write "Short Period" at the top of Side 1.
4. A general partner must sign Form 565 or it is not a valid return. A paid preparer signs with a PTIN and gives the partnership a copy. On the 2025 return, the "Yes" box lets the FTB talk to that preparer until the due date, without extensions, of the following year's return.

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
| Nonresident member of an LLC who will not sign FTB 3832 | LLC pays Schedule T tax by March 15, 2027; still withholds 7% on distributions unless the FTB waives it |
| Partner is a partnership or LLC | Complete Table 3 and the K-1 for that partner; its own owners get a share of any line 15e credit |
| Partnership received Form 592-B (it was withheld upon) | Claim up to the tax due on Form 565 line 28 (or Form 568 line 11) and allocate the rest on Form 592-PTE; neither form refunds withholding to the entity (FTB Pub. 1017, Q99) |
| IRS changes the federal return for any reason, including an examination or BBA audit | Form 565: file an amended return within six months of the final federal adjustments. Form 568: within six months of the final federal determination if the LLC fee or tax a member owes is affected. Partnership level tax on Form 565 line 26 or Form 568 line 6 |
| Amended return | Check Form 565 Item H(3) and K-1 Item H(2), give each affected partner an amended K-1, explain each change; amend any group Form 540NR filed |
| Return filed after the extended due date | The extension is lost and penalties run from the original due date (stated for Form 568 in its booklet); the $18 per partner per month penalty applies on both forms |

### Red flags to raise with the client

- Federal K-1s sent to partners as if they were the California K-1: the FTB requires the California form, and a return without required K-1 information draws the $18 per partner penalty.
- A nonresident member's FTB 3832 that was never signed in a prior year: Schedule T exposure for that year.
- Distributions to nonresident partners above $1,500 with no Form 592-Q payments.
- A change in control of an entity owning California real property with no BOE-100-B filed.

## Worked cases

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
3. **By March 15, 2027:** the return, or, if extending, the $800 for an LP or LLP with FTB 3538, and for an LLC any unpaid LLC fee with FTB 3536 and all Schedule T tax with FTB 3537 (FTB 3537 is not for the annual tax or fee). **By October 15, 2027:** the extended return.
4. **After filing:** give each partner the California K-1 and instructions; send Forms 592-B; partners file Form 540 or 540NR (or join a group nonresident Form 540NR under R&TC 18535, which may include partners with over $1,000,000 of California taxable income, who owe the extra 1%; see FTB Pub. 1067). Corporate partners may have their own filing duty.
5. **Ending an LP or LLP:** file a timely final Form 565 and pay the $800 for that year, file the SOS cancellation, and do no business afterwards. If the SOS filing is made within 12 months of the timely final return, no annual tax is owed for later years.

## Completion checklist

- [ ] Return type confirmed (565, 568, or neither) and the annual tax decided
- [ ] Federal Form 1065 final; FTB 3885P (565) or FTB 3885L (568) and other California adjustments made
- [ ] Schedule K columns (b), (c), (d) tie to the federal return and California law
- [ ] Schedule R completed before the K-1s, if apportioning
- [ ] One California K-1 per partner; count equals Question L (565) or Question K (568); percentages to four decimals; column (e) for every non-resident-individual partner; Tables 1 to 3 as needed
- [ ] FTB 3832 signed by every nonresident member, or Schedule T computed and paid by March 15, 2027
- [ ] Form 592-Q payments, Form 592-PTE (and 592-A and 592-F for foreign partners) and Forms 592-B issued
- [ ] Form 565 Questions I, L, P, U, V, X (Form 568: its own letters, including K, L, P, V) answered; BOE-100-B filed if needed
- [ ] Signed by a general partner (or LLC manager or member); e-filed; payment confirmation kept
- [ ] K-1s and instructions given to partners by the due date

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

Statutes named above (R&TC 17951-4 regulation, 18535, 18622.5, 18662, 18666, 19172, 25128) were read through the FTB booklets that cite them; the leginfo pages returned a security check on 2026-12-03 and were not read directly.

Not yet confirmed: the 2026 Form 565 and Form 568 booklets, forms, FTB 3832, FTB 3537 and FTB 3538 returned "not found" on 2026-12-03, so the 2026 side, line and column numbers, the 2026 Schedule T rates and any 2026 change to the Question P limits are not confirmed; the ending date of the paid preparer authorization on the 2026 return; FTB Pub. 1067 (group nonresident return) and the Partner's Instructions for Schedule K-1 (565) were not read; FTB Pub. 3556 still says a six-month extension for LLCs, while the 2025 Form 568 booklet and FTB 3537 say seven months for LLCs classified as partnerships, and this skill follows the booklet.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `ca-partnership-return-565-568` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/ca-partnership-return-565-568. If neither is available, confirm every figure against the official source pages cited above before relying on it.
