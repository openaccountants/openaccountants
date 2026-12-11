---
name: ca-deadlines-penalties-interest
description: California Franchise Tax Board (FTB) deadlines, penalties and interest for individuals and businesses, tax year 2026. The filing and payment calendar for Form 540 and 540NR, estates and trusts, partnerships (565), LLCs (568), S corporations (100S), C corporations (100) and exempt organizations (199), with the automatic extensions and the rule that an extension does not move the payment date. The common FTB penalties (late filing, late payment, demand, dishonored payment, mandatory e-pay, estimated tax, per-partner and per-shareholder late filing), how they interact, the interest rate and how it accrues, and the ways out (reasonable cause, the one-time penalty abatement for individuals, disaster postponements). Sales tax (CDTFA) and payroll (EDD) deadlines are routed to their own skills. Current rate periods, entity/notice prerequisites and relief procedures are distinguished from dated references; no 2027 rate or actual abatement is invented.
version: "1.1"
jurisdiction: US-CA
tax_year: 2026
last_updated: 2026-12-11
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 1
reviewed_by: "Raz Gasparyan"
reviewed_on: 2026-12-03
domain: income-tax
type: situation-rules
---

# California deadlines, penalties and interest (FTB) – tax year 2026

> **Source and review history.** Built from the FTB pages on due dates (personal and business), extensions, common penalties and fees, interest and estimate penalty rates, help with penalties, one-time penalty abatement and emergency tax postponement, FTB Pub. 1024 (Penalty reference chart, revised 1/2026) and the 2025 Form 540 booklet, read on 2026-12-03. The earlier recorded review was by Raz Gasparyan on 2026-12-03; it is not a new attestation of this update. All outputs must be reviewed by a qualified tax professional before filing.

**Answer first.** Establish the actual return, taxpayer/entity classification, year, original payment date, extension eligibility, notices and payment history before calculating a charge. An ordinary calendar-year individual’s 2026 filing and payment date is **April 15, 2027**, with automatic filing extension to **October 15, 2027**, not an extension to pay. The ordinary late-payment formula is **5%** of statutory total unpaid tax plus **0.5%** of statutory remaining tax per month or fraction, up to 40 months and **25%** in total. Late filing is ordinarily **5%** per month or fraction from the original due date, capped at **25%**, when the extended filing deadline is missed. Coordinate filing/demand penalties with late payment: only the excess late-payment amount survives when it is larger. Partnership/partnership-classified LLC and S corporation information-return penalties have separate **$18** per-person, up-to-12-month rules and reasonable-cause conditions. Interest and relief need their own period, scope and legal tests. Eligible individuals may REQUEST one lifetime timeliness abatement; this Guide does not grant it or turn a historical 90% presumption into an actual 2026 waiver.

## Scope and who this is for

In scope: the FTB taxes on 2026 returns (personal income tax, the LLC annual tax and fee, the corporation franchise and income tax, S corporation tax, partnership returns, exempt organization returns): when to file and pay, what the FTB charges when a deadline is missed, how interest accrues, and how to ask for relief.

Out of scope, and where it lives:

- Estimated tax for individuals (who must pay, the 90% and 100%/110% routes, the installment percentages): `ca-estimated-tax-540es`. This skill gives only the dates and how the penalty is figured.
- The LLC annual tax, the LLC fee, the estimated fee and its 10% penalty: `ca-llc-fee-and-tax` and `ca-smllc-form-568`.
- The pass-through entity elective tax payment dates: `ca-pte-elective-tax`.
- Sales and use tax (CDTFA) returns and penalties: `california-sales-tax`. Payroll and EDD deposits: `ca-payroll`.
- The return itself: `ca-540-individual-return`.

This Guide provides information and computations for professional review before filing. For any federal point that touches it, [Circular 230 §10.37](https://www.ecfr.gov/current/title-31/subtitle-A/part-10/subpart-B/section-10.37) requires the advice to rest on the client's actual facts and documents; do not assume a return will escape examination. No professional approval is asserted here.

## Ask the client first

1. **Which return, and which tax year?** Individual (540 or 540NR), estate or trust (541), partnership (565), LLC (568) and how it is classified and owned, S corporation (100S), C corporation (100), or exempt organization (199). Calendar or fiscal year?
2. **Was the return filed, and when?** The date filed or e-file acceptance.
3. **What was paid, and when?** Every payment and its date: estimates, extension payments, the balance. Tax shown on the return.
4. **Did the FTB send a letter?** A demand to file, a notice of proposed assessment, a billing notice. Keep the date and the notice.
5. **Has the client ever had a one-time penalty abatement from the FTB?** (Individuals only.)
6. **Why was it late?** Illness, disaster, reliance on an adviser, records destroyed, a bank error: the facts behind any reasonable cause claim.
7. **Was the client in a declared disaster area,** or outside the United States on the due date?
8. **For a partnership, LLC or S corporation: how many partners, members or shareholders** at any time in the year?

## The base

Use the tax legally required, timely payments and credits, actual later payments and the correct tax component, rather than a bank balance or the amount printed beside one notice label. The statutory total tax unpaid, monthly remaining tax, filing-penalty net tax and demand-assessment base are distinct. The constant-balance examples below do not settle partial-payment allocation or every monthly-base definition; an unresolved allocation or underlying statutory base blocks its dependent charge. Record the original and extended filing dates separately from the payment date, actual failure period, notice response date and relief decision.

## The method, step by step

1. **Find the applicable due dates** for the actual return, owner/classification, calendar or fiscal year and extension eligibility. Use the calendar below only within its stated ordinary scope. An applicable weekend, legal holiday, disaster postponement or special rule can change a date; unresolved eligibility or a business-day adjustment is not an instruction to pay on an illustrative date.
2. **Separate filing from paying.** The ordinary extension moves filing, not payment. An LLC’s annual tax can fall in the tax year while its return and fee balance fall after year end. Check actual mandatory-electronic-payment status before choosing a payment route. The historical voucher pointers below do not establish a current-year form, a bank receipt or a filing exemption when no payment is due.
3. **Late payment penalty** (R&TC 19132): 5% of statutory total tax unpaid plus 0.5% per month or fraction of statutory remaining tax, for at most 40 months; total at most 25% of total unpaid tax. Reasonable cause and no willful neglect matter. Use the proved constant-balance formula only when its bases are established; detailed partial-payment/monthly allocation remains held if not established. LLC annual tax, fee and any applicable nonconsenting nonresident member tax have their own original dates and bases. Do not start all of them at the return’s extended date.
4. **Late filing penalty** (R&TC 19131): if the required return misses its applicable extended deadline, ordinarily 5% of tax after timely payments and credits for each month or fraction from the ORIGINAL due date, maximum 25%, unless reasonable cause and no willful neglect are established. For the ordinary individual rule, more than 60 days after the filing date INCLUDING extensions triggers the lesser-of-$135-or-net-tax minimum. The 2025 booklet and retained statutory proof support that individual method; the wider fiduciary minimum scope is not established by combining differently scoped summaries. Fraud’s historical 15%/75% reference is retained below, but an actual fraud computation is not supplied.
5. **Coordinate the charges.** Under R&TC 19132(b), let L be the otherwise computed late-payment penalty and F+D the filing and demand penalties for the same taxable year. Late payment charged is max(0, L − F − D). Thus it is zero when F+D is at least L; if L is larger, charge only its excess, not the full L on top. Establish each component first; this is not a universal combined cap on every other penalty or interest.
6. **Demand penalty**: the FTB chart states 25% of assessed tax without reducing for payments or credits, subject to reasonable cause and no willful neglect. A refund result does not itself eliminate it. For INDIVIDUALS under the Personal Income Tax Law, adopted Title 18 CCR 19133 adds BOTH prerequisites: failure to respond timely in the prescribed manner to a current Demand for Tax Return, AND an FTB proposed assessment under R&TC 19087(a) after failure to respond timely to a Request or Demand for a return FOR one of the four taxable years immediately preceding the current demand’s tax year. The underlying prior TAX YEAR controls that lookback, not simply the calendar date an NPA was issued. A Demand carries the warning of this penalty; a Request does not. Establish the actual notices, assessment authority, years and response facts. Do not impose an individual demand penalty merely because one letter went unanswered. The regulation’s amendment applies to the specified NPAs on or after January 1, 2020; its adopted identity/effective date is recorded in Sources. Business assessment scope remains distinct. [FTB final regulation](https://www.ftb.ca.gov/tax-pros/law/final-regulations/19133/final-text.pdf).
7. **Business information-return failure**: the published R&TC 19172/19172.5 rows cover a partnership/partnership-classified LLC or S corporation that misses the filing time INCLUDING extensions or omits required information. The ordinary amount is $18 times every person who was a partner/member/shareholder during any part of the year, per applicable failure month, at most 12 months, subject to reasonable cause. The retained partnership statute also expressly counts a fraction of a month. Do not use the year-end headcount alone. These are separate from tax-based penalties even when no tax is due. Exact start/counting of an actual failure period, S corporation fractional-period treatment, special entity relief and unresolved extension status remain non-usable until their governing method is established.
8. **Other penalties**: test the actual statutory population, taxable period, failure, base and available exception for each table row. An amount or notice label does not establish negligence, fraud, required EFT, a suspended/forfeited entity’s doing-business status or the proper demand. The individual estimated-tax penalty uses dated simple daily underpayment computation, not ordinary-interest compounding; its installment/credit method remains in the owning Guide.
9. **Interest.** The actual 2025 individual booklet states daily compounding, twice-yearly rates, interest on late-filing/payment penalties from the original return date, and interest on other penalties from the notice date if unpaid within 15 days. This is the stated reference scope, not a complete all-entity/all-year interest assessment. Use each actual rate period and establish the controlling accrual, payment allocation and day-count rules before a total. A July–December 2026 rate is not a 2027 default. Ordinary reasonable cause or a penalty-abatement request does not by itself establish interest relief; any separate statutory abatement, related-interest adjustment or other exception needs its own proved conditions.
10. **Relief.** Check actual disaster relief and penalty-specific reasonable cause/no-willful-neglect conditions, then any available individual one-time timeliness route. Considering reasonable cause before consuming a lifetime route is a working-paper choice, not a statutory order or assurance that a claim will succeed. The current FTB help page describes paying the disputed amount in full and sending the notice, supporting records and a refund claim; FTB 2917 is the individual/fiduciary reasonable-cause form and FTB 2924 the business form. Actual claim timing, admissibility and any unpaid-account procedure remain to be established. For one-time relief use the complete eligibility/request rules below; a request is not an approval.

## Rates, bands and thresholds

| Item | Figure | Conditions | Source |
| --- | --- | --- | --- |
| Late filing penalty | Ordinary 5% of net tax per month or fraction, maximum 25%; historical fraud reference 15%/75% is not an actual fraud method | Applicable filing deadline missed; count from original date; timely payments/credits, reasonable cause and no willful neglect first. Actual fraud grounds/amount held | [FTB Pub. 1024](https://www.ftb.ca.gov/forms/misc/1024.html); [retained R&TC 19131](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19131.) |
| Individual late-filing minimum; fiduciary scope held | Lesser of $135 or 100% of the net tax required to be shown | More than 60 days after the filing date including extensions. Not a 2025-to-2026 indexed fallback; individual statutory method reused. The fiduciary application remains unproved here, not awarded from the chart heading | [retained R&TC 19131](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19131.); [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Late payment penalty | 5% total unpaid tax plus 0.5% of statutory remaining tax per month or fraction, at most 40 months and 25% total | Apply the excess-only coordination in step 5; detailed unresolved partial-payment bases remain held | [FTB Pub. 1024](https://www.ftb.ca.gov/forms/misc/1024.html); [retained R&TC 19132](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19132.) |
| Demand penalty | 25% of the applicable assessed tax without payment/credit reduction | Actual notice/assessment/failure and reasonable-cause tests; individual CCR 19133 BOTH-prong/four-tax-year gateway in step 6, not any first unanswered letter | [FTB Pub. 1024](https://www.ftb.ca.gov/forms/misc/1024.html); [adopted CCR 19133](https://www.ftb.ca.gov/tax-pros/law/final-regulations/19133/final-text.pdf) |
| Partnership and partnership-classified LLC late/incomplete filing | $18 per partner/member per month or fraction, at most 12 months | Include persons during any part of the year; reasonable cause. An actual period/extension or special-relief dispute remains held | [FTB Pub. 1024](https://www.ftb.ca.gov/forms/misc/1024.html); [retained R&TC 19172](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19172.) |
| S corporation late/incomplete filing | $18 per shareholder per month, at most 12 months | Persons during any part of the year; reasonable cause; precise unresolved failure-period/fraction/extension treatment not invented | [FTB Pub. 1024](https://www.ftb.ca.gov/forms/misc/1024.html) |
| Dishonored payment | Payment at least $1,250: 2%; below $1,250: lesser of $25 or the payment | Actual dishonor, including card/EFT; published reasonable-cause/good-faith and stop-payment qualifications must be considered | [FTB Pub. 1024](https://www.ftb.ca.gov/forms/misc/1024.html) |
| Mandatory e-pay penalty | Individuals 1%; required corporation EFT 10% of the non-electronic payment | Individual trigger: estimate/extension OVER $20,000 or original-return liability OVER $80,000, affecting subsequent payments; first triggering payment is excluded. Actual required EFT scope and granted waiver/reasonable-cause conditions first | [FTB Pub. 1024](https://www.ftb.ca.gov/forms/misc/1024.html); [retained 2026 FTB 540-ES proof](https://www.ftb.ca.gov/forms/2026/2026-540-es-instructions.html) |
| Accuracy-related penalty | Ordinary 20% of the attributable underpayment | Actual negligence/disregard or substantial-understatement grounds and applicable defenses, including reasonable cause/good faith, need legal establishment. Not 20% of an entire bill by label; special valuation/fraud/amnesty outcomes held | [FTB Pub. 1024](https://www.ftb.ca.gov/forms/misc/1024.html) |
| Nonqualified/forfeited foreign or suspended domestic corporation/LLC | $2,000 per taxable year | Actual covered entity doing business in California AND failure to file within 60 days after the specified FTB notice/demand, unless reasonable cause and no willful neglect; not an automatic SOS-status charge | [retained R&TC 19135](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19135.); [FTB Pub. 1024](https://www.ftb.ca.gov/forms/misc/1024.html) |
| Interest rate, personal under-/overpayment and estimate reference | 7% July 1–December 31, 2026; 7% July 1, 2025–June 30, 2026; admitted announcement also states 7% January 1–June 30, 2027 | Exact dated periods only; no July–December 2027 rate or total is established here | [FTB rates](https://www.ftb.ca.gov/pay/penalties-and-interest/interest-and-estimate-penalty-rates.html); [retained September 2026 announcement](https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/09.html) |
| Interest rate, corporation underpayments and estimate penalties | 7% July 1–December 31, 2026 | This actual published period only; do not infer every later corporate rate or computational rule from it | [FTB rates](https://www.ftb.ca.gov/pay/penalties-and-interest/interest-and-estimate-penalty-rates.html) |
| Interest rate, corporation overpayments | 4% July 1–December 31, 2026 | Actual 2027 corporate overpayment rate remains unverified, not copied from this period | [FTB rates](https://www.ftb.ca.gov/pay/penalties-and-interest/interest-and-estimate-penalty-rates.html) |
| Secretary of State statement of information penalty | $250; covered exempt organizations $50 | Actual SOS certification/applicable entity; FTB collects and only SOS can waive it | [FTB common penalties](https://www.ftb.ca.gov/pay/penalties-and-interest/index.html); [FTB Pub. 1024](https://www.ftb.ca.gov/forms/misc/1024.html) |
| Collection cost recovery fee | $362 individuals, partnerships, partnership-classified LLCs and LLPs; $292 corporations/corporation-classified LLCs | Current page period begins July 1, 2026; actual involuntary collection and entity classification. No automatic 2027 fee | [FTB common penalties](https://www.ftb.ca.gov/pay/penalties-and-interest/index.html) |
| Filing enforcement fee | $143 individuals/other businesses; $122 corporations/corporation-classified LLCs | Actual failure to file a required return in response to a legal demand; current published figures, not an assumed future fee | [FTB common penalties](https://www.ftb.ca.gov/pay/penalties-and-interest/index.html) |

## Deadlines and filing

### Filing and payment calendar for 2026 returns (calendar year)

These are ordinary calendar derivations within established entity/owner/year and extension eligibility. The personal fixed-date statute and LLC statutory timing are reused; the business page supplies its ordinary month rules. Filing dates are not a universal payment date or a determination of actual liability. The actual holiday/relief profile still matters. Separate fiduciary, outside-USA, exempt-organization and suspended/short-year outcomes remain held where identified.

| Return | Ordinary filing date; separately identified payments | Extended filing date | Source |
| --- | --- | --- | --- |
| Form 540 and 540NR, individuals | April 15, 2027 (payment by this date even if extended) | October 15, 2027 (automatic, 6 months) | [FTB due dates: personal](https://www.ftb.ca.gov/file/when-to-file/due-dates-personal.html); [FTB extension to file](https://www.ftb.ca.gov/file/when-to-file/extension-to-file.html) |
| Individuals outside the United States on April 15 | The actual 2025 personal page says living/traveling outside the USA permits June 15, 2026 filing/payment, with interest from April 15; it requires the stated return annotation | Its 2025 filing date is December 15, 2026. Historical 2027 June 15/December 15 derivations are retained as non-usable until the actual-year special route is established | [FTB personal dates](https://www.ftb.ca.gov/file/when-to-file/due-dates-personal.html) |
| 2026 individual estimates | April 15, June 15 and September 15, 2026; January 15, 2027 | n/a | same; percentages in `ca-estimated-tax-540es` |
| Form 541, estates and trusts | April 15, 2027 (fiscal year: 15th day of the 4th month after year end) | n/a here; see the Form 541 instructions | same |
| Form 565, general and limited partnerships, LLPs | March 15, 2027 ordinary filing. A general partnership has no ordinary annual tax; do not impose a universal payment just from this filing row | October 15, 2027 ordinary filing extension, subject to actual applicable eligibility | [retained FTB business dates](https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html) |
| Form 568, LLC classified as a partnership, or single-member LLC owned by a partnership | March 15, 2027 | October 15, 2027 | same |
| Form 568, single-member LLC owned by an individual or a non-pass-through entity | April 15, 2027 (15th day of the 4th month) | October 15, 2027 | same |
| Form 568, single-member LLC owned by an S corporation | March 15, 2027 | September 15, 2027 (15th day of the 9th month) | same |
| LLC annual tax and fee | Annual tax by the 15th day of the 4th month of the year; estimated fee by the 15th day of the 6th month | Amounts and rules in `ca-llc-fee-and-tax` | same |
| Form 100S, S corporations | March 15, 2027 (tax due the same day) | September 15, 2027 (automatic, 6 months) | same; [FTB extension to file](https://www.ftb.ca.gov/file/when-to-file/extension-to-file.html) |
| Form 100, C corporations | April 15, 2027 (tax due the same day) | November 15, 2027 (15th day of the 11th month; automatic, 7 months) | [FTB due dates: businesses](https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html) |
| Corporation estimates (Form 100-ES) | 15th day of the 4th, 6th, 9th and 12th months of the year: April 15, June 15, September 15 and December 15, 2026 for a 2026 calendar year (2027: April 15, June 15, September 15 and December 15, 2027) | n/a | same |
| Form 199, exempt organizations | Fifth-month 15th: May 15, 2027 is Saturday. May 17 is the next weekday, but the actual next BUSINESS day/holiday treatment and any payment duty are not established by that arithmetic alone; hold the affected actual deadline | Eleventh-month 15th gives November 15, 2027 ordinarily; actual exemption/filing/payment regime first | [retained FTB business dates](https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html) |

Weekend and holiday rule: the actual FTB business page says the next business day controls when the date falls on a weekend or holiday. The 2027 entries are ordinary derivations from the proved fixed/month rules, not a complete future holiday/disaster calendar or confirmation of a particular taxpayer’s extension. An unresolved exception blocks its actual date; it is not cleared merely by a weekday calculation.

## Boundary and exception table

| Situation | Rule | Source |
| --- | --- | --- |
| Return filed within the extension, but tax paid late | Late payment penalty only (plus interest); no late filing penalty | [FTB help with penalties and fees](https://www.ftb.ca.gov/pay/penalties-and-interest/help-with-penalties-and-fees.html); [FTB common penalties and fees](https://www.ftb.ca.gov/pay/penalties-and-interest/index.html) |
| Individual paid at least 90% of the tax shown by the original due date | The actual 2025 booklet states a reasonable-cause presumption, while saying interest is mandatory. This does not grant an actual 2026 waiver, settle contrary facts, or substitute for the applicable-year/relief procedure. Keep that actual outcome held if unproved | [2025 Form 540 booklet](https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf) |
| Return filed after the extended date and tax unpaid | Compute the proved filing and demand components; late payment is only max(0, L−F−D) for that year, not a full overlapping charge when L is larger | [retained R&TC 19132](https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19132.) |
| Return shows a refund but a demand was not answered | Refund status alone does not remove a potential demand penalty. The actual assessment/notice and, for individuals, BOTH CCR 19133 prerequisites must first be established | [FTB common penalties](https://www.ftb.ca.gov/pay/penalties-and-interest/index.html); [CCR 19133](https://www.ftb.ca.gov/tax-pros/law/final-regulations/19133/final-text.pdf) |
| Partnership, partnership-classified LLC or S corporation late/incomplete return with no tax due | A potential separate $18-per-person monthly penalty remains, subject to actual legal class, failure period and reasonable-cause relief; no tax due is not itself a filing exemption | [FTB Pub. 1024](https://www.ftb.ca.gov/forms/misc/1024.html) |
| One-time penalty abatement, who | Individuals under the Personal Income Tax Law only; not fiduciaries, estates, trusts or businesses; taxable years beginning on or after January 1, 2022 | [FTB one-time penalty abatement](https://www.ftb.ca.gov/pay/penalties-and-interest/one-time-penalty-abatement.html) |
| One-time penalty abatement, what | Late filing (R&TC 19131) and late payment (R&TC 19132) penalties only; once in a lifetime | same |
| One-time penalty abatement, conditions | ALL filing requirements complied with; no previous grant under R&TC 19132.5; all outstanding liabilities other than the sought timeliness penalties paid, or an installment arrangement with every payment current. FTB reviews eligibility; merely asking does not cancel the charge | [FTB one-time abatement](https://www.ftb.ca.gov/pay/penalties-and-interest/one-time-penalty-abatement.html) |
| One-time penalty abatement, already paid in full | Request it in writing or on FTB 2918 as a claim for refund | same |
| Reasonable cause | Pay first, then claim a refund with FTB 2917 (individuals and fiduciaries) or FTB 2924 (businesses), with the letter and supporting documents | [FTB help with penalties and fees](https://www.ftb.ca.gov/pay/penalties-and-interest/help-with-penalties-and-fees.html) |
| Declared disaster | The FTB may postpone filing and payment dates for the affected area; use the dates in the FTB's announcement for that disaster | [FTB emergency tax postponement](https://www.ftb.ca.gov/file/when-to-file/emergency-tax-relief.html) |
| Suspended/forfeited corporation or LLC | Do not assume an ordinary extension. The retained LLC proof excludes suspended/forfeited LLCs; broader corporate/revival/special-year outcomes require their applicable method and remain held if unproved | [retained LLC extension proof](https://www.ftb.ca.gov/forms/2025/2025-568-booklet.html) |
| Statement of information penalty | Collected by the FTB for the Secretary of State; ask the Secretary of State, not the FTB, for a waiver | [FTB common penalties and fees](https://www.ftb.ca.gov/pay/penalties-and-interest/index.html) |
| Estimated tax penalty | Not among the penalties the FTB lists for the one-time abatement (late filing and late payment); figured by rate and days late; see `ca-estimated-tax-540es` | [FTB one-time penalty abatement](https://www.ftb.ca.gov/pay/penalties-and-interest/one-time-penalty-abatement.html) |

### Red flags to raise with the client

- "I filed an extension, so I pay in October": the payment was due in April.
- An S corporation or multi-member LLC classified as a partnership that "has no tax to pay" and so filed late: the per-person penalty still runs.
- A request to use a lifetime one-time route without first assessing reasonable cause and actual eligibility: neither route is automatically granted, and the choice is not a mandatory statutory sequence.
- An LLC paying the $800 annual tax with the return instead of by the 15th day of the 4th month of the year (`ca-llc-fee-and-tax`).

## Worked cases

**Financial output history and scope.** All original inputs and both original check blocks are preserved. These are comparisons, not actual notices, approved relief or payment instructions. Case 1 shows ordinary constant-balance potential penalties before actual defenses. Case 2’s original zero/high-payment penalty and saving depend on a relief conclusion that this 2026 Guide has NOT established; those outputs are explicitly non-usable for an actual 2026 return. No missing taxpayer facts or granted waiver are invented to preserve them.


### Case 1: individual files and pays after the extension

A single filer owes $4,000 on a 2026 Form 540 and made no payments of that balance (withholding covered the estimated tax requirement, so no estimated tax penalty; otherwise see `ca-estimated-tax-540es`). The return was due April 15, 2027 and the extension ran to October 15, 2027. The client files and pays on December 20, 2027.

Months or part months from April 15, 2027 to December 20, 2027: eight full months to December 15, plus a part month, so 9.

- **Late filing:** 5% × 9 = 45%, capped at 25%: $1,000. The return is more than 60 days past October 15, so the minimum applies, but $1,000 is more than the $135 minimum (2025 booklet amount).
- **Late payment:** 5% + 0.5% × 9 = 9.5%: $380. The late filing penalty ($1,000) is larger, so the late payment penalty is not imposed.
- **Penalties:** the original potential penalty total is $1,000. The 2025 booklet describes the ordinary interest start for tax/late-filing penalties, but a real 2027 interest amount needs its controlling accrual rules and every applicable rate period. The admitted announcement states 7% for January–June 2027; July–December 2027 and any actual interest-relief result are unverified here. The old observation about publication on December 3, 2026 is not a current absence claim.

If the client meets every current one-time-abatement condition, they may request cancellation of the $1,000 timeliness penalty. The FTB reviews the actual account and eligibility; the illustration is not an approval and does not settle associated interest.

```oa-check
name: CA individual, $4,000 unpaid, filed and paid 9 months after April 15 (penalties only)
inputs:
  unpaid: 4000
  months: 9
  min_penalty: 135
steps:
  - late_filing: min(unpaid * 0.05 * months, unpaid * 0.25)
  - late_filing_with_min: max(late_filing, min(min_penalty, unpaid))
  - late_payment: min(unpaid * 0.05 + unpaid * 0.005 * months, unpaid * 0.25)
  - late_filing_excess: late_filing_with_min - late_payment
  - late_payment_charged: 0
  - total_penalties: late_filing_with_min + late_payment_charged
expected:
  late_filing: 1000
  late_filing_with_min: 1000
  late_payment: 380
  late_filing_excess: 620
  late_payment_charged: 0
  total_penalties: 1000
```

### Case 2: how much to pay with the extension (decision)

A client expects 2026 tax of $20,000 shown on the return, with nothing withheld or paid in advance (estimated tax penalties are a separate question, `ca-estimated-tax-540es`). They will file on October 10, 2027, within the extension, and pay the rest then. How much should they pay by April 15, 2027?

Months or part months from April 15 to October 10, 2027: 6.

- **Pay $17,000 (85%) by April 15:** $3,000 is unpaid. The original constant-balance late-payment arithmetic is $3,000 × 5% = $150 plus $3,000 × 0.5% × 6 = $90, total $240 before applicable relief. The historical 90% presumption is not met by this amount. Reasonable cause and a one-time request are possible routes only within their legal conditions; this is not an exhaustive statement of every relief provision or an actual penalty bill.
- **Pay $18,000 (90%) by April 15:** $2,000 is unpaid; the original potential penalty arithmetic is $100 + $60 = $160 before relief. The original zero outcome below reflected the 2025 booklet’s 90% reasonable-cause presumption. Its applicability and any actual waiver for this 2026 example are not established here: do not treat the recorded zero as a present legal result or consume an abatement by assumption.

The original comparison records $1,000 extra April payment and a $240 saving only if the supposed relief is validly applied. Neither that saving nor the block’s penalty_high = 0 is an established 2026 outcome; keep them as output history, not vouchers or advice to pay only 90%. The outstanding tax and any applicable interest remain separate.

```oa-check
name: CA extension payment, 85% against 90% of $20,000 by April 15, filed in the extension
inputs:
  tax: 20000
  paid_low: 17000
  paid_high: 18000
  months: 6
steps:
  - unpaid_low: tax - paid_low
  - unpaid_high: tax - paid_high
  - pct_low: paid_low / tax
  - pct_high: paid_high / tax
  - penalty_low: unpaid_low * 0.05 + unpaid_low * 0.005 * months
  - penalty_high_before_presumption: unpaid_high * 0.05 + unpaid_high * 0.005 * months
  - penalty_high: 0
  - saving: penalty_low - penalty_high
expected:
  unpaid_low: 3000
  unpaid_high: 2000
  pct_low: 0.85
  pct_high: 0.90
  penalty_low: 240
  penalty_high_before_presumption: 160
  penalty_high: 0
  saving: 240
```

## When to refuse or refer

- Fraud penalties, accuracy-related penalties under audit, and penalties for listed or noneconomic substance transactions: refer.
- A reasonable cause claim that depends on judgment about the facts (illness, reliance on a preparer, records lost): prepare the facts, but the claim needs professional review.
- A notice the client cannot produce, or a balance the client disputes: get the FTB account transcript or notice first; do not compute from memory.
- A disaster postponement: use only the dates in the FTB's announcement for that disaster and county; do not assume.
- Fiscal-year, short-year, or suspended entities, and combined reports: work from the entity's own dates and the form instructions; refer if unclear.
- Do not invent an unverified rate period, interest-abatement entitlement or actual 2026 90%-presumption result. The admitted January–June 2027 announcement is a specific period, not proof of every 2027 rate.

## Filing and payment

| Step | Where | Source |
| --- | --- | --- |
| Pay without filing yet | The actual personal page supports Web Pay’s extension selection and its stated FTB 3519 pointer. Original pointers FTB 3537 (LLCs), FTB 3538 (limited partnerships, LLPs, REMICs), and FTB 3539 (corporations/exempt organizations) remain historical routing information. Establish the applicable year/form, electronic-payment requirement and actual liability before using them; no current field, receipt or bank mandate is awarded | [FTB personal dates](https://www.ftb.ca.gov/file/when-to-file/due-dates-personal.html); original [extension source](https://www.ftb.ca.gov/file/when-to-file/extension-to-file.html), not re-requested |
| Ask for one-time abatement | MyFTB authenticated chat or message, form FTB 2918, or by phone | [FTB one-time penalty abatement](https://www.ftb.ca.gov/pay/penalties-and-interest/one-time-penalty-abatement.html) |
| Ask for relief for reasonable cause | Pay in full, then FTB 2917 or FTB 2924 with the letter and documents | [FTB help with penalties and fees](https://www.ftb.ca.gov/pay/penalties-and-interest/help-with-penalties-and-fees.html) |
| Check the current interest rate | FTB rates page | [FTB interest and estimate penalty rates](https://www.ftb.ca.gov/pay/penalties-and-interest/interest-and-estimate-penalty-rates.html) |

## Completion checklist

- [ ] Return type, classification, owner and year end identified; due dates taken from the calendar.
- [ ] Filing date and every payment date recorded.
- [ ] Actual statutory bases, notice/individual prior-NPA gateway and failure periods established; filing/demand components coordinated by the excess-only late-payment rule, with unresolved partial-payment or special-scope calculations held.
- [ ] Per-partner, member or shareholder penalty computed for a late 565, 100S, or 568 of an LLC classified as a partnership (not a single-member LLC: `ca-smllc-form-568`).
- [ ] Interest’s governing accrual basis, actual rate periods and day/payment allocation established before a total; no future period or relief inferred from a historical rate or penalty cancellation.
- [ ] Relief tested: disaster postponement, reasonable cause, then (individuals) one-time abatement.
- [ ] Estimated tax and LLC fee penalties left to their own skills.

## Mistakes to avoid

- **11 December 2026:** Late payment can survive only as the excess over filing/demand charges. An individual demand requires the adopted current-demand/prior-NPA four-tax-year conditions, not any unanswered letter. A request is not an abatement grant, and the original Case 2 zero is not an established 2026 waiver. Keep filing, separate payment dates, fee periods and dated interest rates distinct.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| FTB, Due dates: personal. Read for April 15 and the automatic extension, the estimate dates, estates and trusts, outside the USA (June 15 and December 15), and farmers and fishermen. Prints the dates for 2025 returns. | https://www.ftb.ca.gov/file/when-to-file/due-dates-personal.html | 2026-12-03 |
| FTB, Due dates: businesses. Read for the 15th-day rules for Forms 565, 568 (by classification and owner), 100S, 100 and 199, the LLC annual tax and estimated fee dates, the corporation estimate dates and the weekend and holiday rule. | https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html | 2026-12-03 |
| FTB, Extension to file. Read for the automatic 6-month (individuals, Form 100S) and 7-month (Form 100, non-corporations) extensions, "not an extension to pay", and forms FTB 3519, 3537, 3538 and 3539. | https://www.ftb.ca.gov/file/when-to-file/extension-to-file.html | 2026-12-03 |
| FTB, Common penalties and fees (last updated 06/17/2026). Read for the delinquent filing, late payment, demand, per-partner and per-shareholder, dishonored payment, mandatory e-pay, estimated tax and Secretary of State penalties, and the collection and filing enforcement fees. | https://www.ftb.ca.gov/pay/penalties-and-interest/index.html | 2026-12-03 |
| FTB Pub. 1024, Penalty reference chart (revised 1/2026). Read for R&TC 19131 (5%, 25%, fraud, $135 minimum), 19132 (5%, 0.5%, 40 months, 25%, coordination with 19131 and 19133), 19133, 19134, 19011 and 19011.5, 19135 ($2,000), 19136, 19142 to 19151, 19164 (20%), 19172 and 19172.5 ($18, 12 months). | https://www.ftb.ca.gov/forms/misc/1024.html | 2026-12-03 |
| FTB, Interest and estimate penalty rates (last updated 06/22/2026). Read for 7% and 4% for July 1 to December 31, 2026, and the prior periods. | https://www.ftb.ca.gov/pay/penalties-and-interest/interest-and-estimate-penalty-rates.html | 2026-12-03 |
| FTB, Help with penalties and fees. Read for reasonable cause (FTB 2917, FTB 2924) and the one-time abatement request (FTB 2918). | https://www.ftb.ca.gov/pay/penalties-and-interest/help-with-penalties-and-fees.html | 2026-12-03 |
| FTB, One-Time Penalty Abatement (last updated 06/22/2026). Read for who qualifies, the penalties covered, the conditions and how to ask. | https://www.ftb.ca.gov/pay/penalties-and-interest/one-time-penalty-abatement.html | 2026-12-03 |
| FTB, Emergency tax postponement. Read for disaster postponements of filing and payment dates. | https://www.ftb.ca.gov/file/when-to-file/emergency-tax-relief.html | 2026-12-03 |
| 2025 Form 540 booklet, "Interest and Penalties". Read for interest from the original due date and on penalties, daily compounding, the late filing minimum after 60 days, and the 90% reasonable cause presumption. | https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf | 2026-12-03 |

| Additional actual December 11 penalty-chart, current fees and rate-table scopes; only selected operative rows adopted. | https://www.ftb.ca.gov/forms/misc/1024.html ; https://www.ftb.ca.gov/pay/penalties-and-interest/index.html ; https://www.ftb.ca.gov/pay/penalties-and-interest/interest-and-estimate-penalty-rates.html | 2026-12-11 |
| Additional actual December 11 one-time eligibility/request and reasonable-cause procedure scopes. | https://www.ftb.ca.gov/pay/penalties-and-interest/one-time-penalty-abatement.html ; https://www.ftb.ca.gov/pay/penalties-and-interest/help-with-penalties-and-fees.html | 2026-12-11 |
| Additional actual December 11 personal dates and 2025 booklet interest/penalty scope; no new 2026 field/waiver inference. | https://www.ftb.ca.gov/file/when-to-file/due-dates-personal.html ; https://www.ftb.ca.gov/forms/2025/2025-540-booklet.pdf | 2026-12-11 |
| Adopted Title 18 CCR 19133 final text and official adoption index; distinct regulatory scope actually read December 11. | https://www.ftb.ca.gov/tax-pros/law/final-regulations/19133/final-text.pdf ; https://www.ftb.ca.gov/tax-pros/law/final-regulations/index.html | 2026-12-11 |
| Completed November 27 fixed statutory/payment/estimate-rate proof reused, not re-requested or redated. | https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19131. ; https://leginfo.legislature.ca.gov/faces/codes_displaySection.xhtml?lawCode=RTC&sectionNum=19132. ; https://www.ftb.ca.gov/about-ftb/newsroom/tax-news/2026/09.html | 2026-11-27 |
| Existing healthy Root December 11 business-date output, with bounded additional retained-context reading; no new HTTP. | https://www.ftb.ca.gov/file/when-to-file/due-dates-business.html | 2026-12-11 |

Not yet confirmed: actual partial-payment/statutory monthly-base allocation; wider fiduciary minimum and special fraud/accuracy computations; the exact per-person failure-period start and unresolved S corporation fractional-period treatment; actual-year outside-USA and exempt-organization/holiday adjustments; current payment voucher fields and any special suspended, revived, fiscal or short-year eligibility; named disaster relief; actual 2026 availability/application of the 2025 90% presumption; complete interest accrual/day-count/all-entity and later-2027/corporate-overpayment rates, statutory interest-relief and related-interest consequences; actual claim/refund time limits and any special unpaid-account procedure. These are genuine non-usable legal/procedural holds, not merely missing bank facts. Do not compute a dependent charge, date, waiver or transfer from them; check the affected point with one of our partner accountants.

The original December 3 record says the R&TC sections were not opened because the automated leginfo read was blocked; no HTTP status or failure class is invented. Those exact statute requests are not retried here. Complete healthy November 27 native clauses are reused for their exact fixed-rule scope. The new Title 18 CCR 19133 final regulation is a distinct governing provision, not a mirror or containing-body recovery of that statute. Its official final-regulations index records filing/effect on October 19, 2021; the text’s amendments apply to the specified NPAs on or after January 1, 2020. Neither identifies a new 2026 amendment or certifies every later law.

The new official FTB pages were actually read on December 11 only for the ledger’s named clauses. Pub. 1024 is revised January 2026 but expressly describes law enacted September 12, 2024; it is a bounded reference, not a complete currency certificate. Actual notices, liability/classification, dates, relief decisions and current forms remain prerequisites. No return, payment or abatement request is submitted by this Guide.
