---
name: pa-corporate-tax
description: "Use this skill for Pennsylvania corporate net income tax (CNIT) on Form RCT-101 for tax year 2026. It covers who must file (C corporations, LLCs taxed as corporations, PA S corporations with built-in gains, the $500,000 economic nexus presumption), the 7.49% rate for tax years beginning in 2026 on the scheduled phase-down to 4.99% in 2031, the starting point at federal taxable income before the NOL and special deductions, the main additions and deductions (bonus depreciation, Act 45 of 2025 research and qualified production property decoupling, the section 163(j) freeze), single sales factor apportionment, the net operating loss caps of 40% and 50%, due dates, extensions, estimated payments and penalties. Trigger on \"Pennsylvania corporate tax\", \"PA CNIT\", \"RCT-101\", \"corporate net income tax Pennsylvania\", \"PA corporate rate 2026\"."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/pa-corporate-tax"
  jurisdiction: "US-PA"
  tax_year: "2026"
  last_updated: "2026-12-24"
---

# Pennsylvania corporate net income tax (RCT-101), tax year 2026

> **Built from the law, not yet approved by an accountant.** Written from the Pennsylvania Department of Revenue (DOR) corporate net income tax page, the 2025 RCT-101 instructions (REV-1200), the 2025 RCT-103 and the DOR Tax Compendium, read on 13 November 2026. Review by a qualified professional before filing. The 22 December update checks the 2027 transition against the statutes. The 24 December update re-reads the 2025 instructions and adds the 2027 interest rate. Each source below shows its own reading date. All box references describe 2025 forms. Confirm the filing-year forms before submission.

**Quick reference, tax year 2026**

| Item | 2026 figure | Condition |
| --- | --- | --- |
| Rate | 7.49% | Tax years beginning 1 January 2026 to 31 December 2026 ([DOR CNIT page](https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax)) |
| Base | Federal taxable income (Form 1120 line 28, before NOL and special deductions), with PA additions and deductions | Separate company basis ([REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf)) |
| Apportionment | Single sales factor (100% sales) | Only if taxable in at least one other state ([REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf)) |
| NOL cap | 40% of taxable income for losses from before 2025; up to 50% in total once losses from 2025 on are used | 2026 tax years, [Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971) §401.1 and [Act 56 §7](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute%26txtType%3DPDF%26SessYr%3D2024%26SessInd%3D0%26ActNum%3D0056.%26chpt%3D000.%26subchpt%3D000.%26sctn%3D007.%26subsctn%3D000) |
| Return | RCT-101, e-filed through IRS MeF (Fed/State e-File) | Due the 15th day of the month after the federal due date ([REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf)) |
| Calendar 2026 due date | 17 May 2027 (15 May 2027 is a Saturday) | Assumes a 15 April federal deadline and ordinary business Monday. A granted federal extension extends filing only ([REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf)) |

## Scope and who this is for

- **In:** corporations subject to CNIT for 2026: domestic and foreign corporations doing business, carrying on activities, having capital or property employed or used in Pennsylvania, owning property here, or having substantial nexus. Federal corporate classification carries over, so an LLC taxed as a C corporation files ([DOR CNIT page](https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax)).
- **Also in:** PA S corporations with built-in gains, which file RCT-101 and pay CNIT on net recognized built-in gains under IRC 1374(d)(2) ([REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf)).
- **Exempt (DOR CNIT page):** certain qualifying not-for-profit organizations, homeowners' associations, membership organizations, agricultural cooperatives, business trusts, and non-PA companies that limit activity to solicitation of orders for tangible personal property; and corporations subject to bank and trust company shares tax, mutual thrift tax or title insurance company shares tax.
- **Out:** a federal S corporation that stays a PA S corporation pays no CNIT on ordinary income; its owners are taxed under `pa-income-tax`. The capital stock and foreign franchise tax was phased out for tax years beginning on or after 1 January 2016 (REV-1200). Gross receipts, gross premiums, bank shares and other corporate taxes are out of scope. Philadelphia's Business Income and Receipts Tax is a city tax and out of scope.
- **Federal starting figures** come from `us-form-1120-c-corp`; this skill does not restate them.

## Ask the client first

1. **Tax year and entity:** the first day of the tax year (it picks the rate), and whether the company files federal Form 1120, or is a federal S corporation that has elected out of PA S status on REV-976 or has built-in gains.
2. **Pennsylvania activity:** property, payroll or people in Pennsylvania, or current-year sales sourced to Pennsylvania of $500,000 or more (the economic nexus presumption). Solicitation of orders only?
3. **Other states:** is the company taxable in at least one other state? If not, it does not apportion.
4. **Sales by destination:** total sales everywhere and sales sourced to Pennsylvania, for the single sales factor.
5. **Federal items Pennsylvania adjusts:** bonus depreciation under IRC 168(k), qualified production property under 168(n), research expenditures under 174 or 174A, the 163(j) interest limit, taxes on income deducted federally, related-party intangible or interest expenses.
6. **Loss history:** PA net loss carryforwards by year of origin, split into losses from before 2025 and losses from 2025 on, and any section 381 or 382 limit.

## The method, step by step

1. **Decide whether the company files.** Test each nexus ground even below $500,000. Current-year PA sales of at least $500,000 create a rebuttable presumption even without physical presence ([Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971), §402(a)). Annual filing can still be required during inactivity. DOR asks solicitation-only companies and companies claiming exemption despite at least $500,000 of PA receipts to submit RCT-101, with REV-986 or explanatory statements as appropriate. Include identifying details, signature and enough information to determine potential liability. A company with no business activity and no assets anywhere files RCT-101-I instead. A company with activity outside Pennsylvania cannot use that form. Refer any special RCT-101D exception ([REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf), pp. 1, 6–7).
2. **Start from federal taxable income** on a separate company basis: the corporation’s own Form 1120 line 28 (DOR CNIT page), which is before the federal NOL deduction and special deductions (REV-1200, Section C, line 1). A company in a federal consolidated return files a pro forma 1120 for itself. A federal S corporation that opted out with REV-976 has no Form 1120 line 28. It includes its federal Form 1120-S and a schedule that adjusts its ordinary business income for the Schedule K pass-through items, so that income is similar to a C corporation’s, and enters the result on Section C line 1. Ordinary business income is line 22 of the [2025](https://www.irs.gov/pub/irs-prior/f1120s--2025.pdf) and [2026](https://www.irs.gov/pub/irs-pdf/f1120s.pdf) Form 1120-S. The DOR booklet still says line 21, which is now total deductions ([REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf), p. 6).
3. **Recalculate the interest limit.** For years beginning after 31 December 2024 use IRC §163(j) as in effect on that date. Adjust the pro forma 1120 once. If software blocks that route, the 2025 instructions list the adjustment on REV-860 Schedule OA as “Interest adjustment under IRC 163(j)”. Use line 3F on the 2025 form. The instructions carry the Schedule OA total there and say that line may include this adjustment. One passage says line 3D, which is the line for research costs from Schedule C-15. Both lines feed the same line 3 total, so the tax does not change. Never enter the adjustment twice. Check the 2026 form before filing ([Act 45 §§216–217](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?ActNum=0045.&SessInd=0&SessYr=2025&txtType=PDF), [DOR Act 45](https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax/act-45-of-2025), [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) pp. 10–12).
4. **Additions (RCT-101 Section C line 3):** taxes imposed on or measured by net income and deducted federally (with REV-860), including the net income portion of Philadelphia BIRT; federal bonus depreciation under 168(k) (REV-1834 Schedule C-8); 168(n) qualified production property depreciation (Schedule C-10); research expenditures deducted federally under 174, 174A, 59(e) or 481 (REV-1826 Schedule C-15); applicable affiliated intangible costs and related interest (Act 52 of 2013, REV-802 C-6). Refer exceptions and related credits. Complete REV-860 for federal tax expense even where the income-tax addback is zero ([REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf), pp. 11–12).
5. **Deductions (line 2).** Use the depreciation and research rules below. Reduce exempt US obligation interest by attributable expenses, including carrying costs. For domestic dividends follow the allowable federal deduction, with REV-798 C-2. Refer foreign dividends and §78 amounts. Deduct the reduction in wages or salary deductions due to the federal §§45B or 51 credits ([Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971), §401(3)1(b), (b.1), (c), [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) pp. 10–11).
6. **Apportion if taxable elsewhere.** Another state must impose a qualifying net income, franchise or corporate stock tax on the company or have jurisdiction to impose a net income tax. For ordinary businesses, divide PA sales by total sales on RCT-106, to six decimal places on C-1. Leave dividends, income from U.S. securities and receipts from sales of securities (unless the company is a securities dealer) out of both figures. For a partnership interest, including an LLC or business trust treated as a partnership or disregarded federally, add the company’s share of its total gross receipts to the denominator and its share of the Pennsylvania receipts to the numerator. Apply the factor to business income. Allocate nonbusiness income separately with REV-934. Skip lines 5–9 for entirely PA business. Refer special industries ([Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971), §401(3)2(a)(2)–(3), (9), (15), [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) pp. 9, 12, 14).
7. **Net operating loss deduction (line 11, RCT-103)** under the 2026 caps below.
8. **Tax.** In the 2025 layout deduct any separately verified line 13 amount from line 12 before applying the year’s rate (7.49% for 2026). Deduct allowed affiliated credits, then account for withholding, estimates, transferred credits and allowable restricted credits. Refer eligibility for special deductions and credits ([REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf), pp. 12–13).

### Adjustments to check before computing tax

- **Bonus depreciation.** Track amounts added back and unrecovered by asset. For §168(k) property placed in service before 28 September 2017, C-8 allows an extra 3/7 of ordinary §167 depreciation excluding bonus, up to the unrecovered balance. Recover the rest through C-9 on the earlier of full federal depreciation or disposal. From 28 September 2017 use §§167 and 168 without bonus, capped at the unrecovered balance. For these later assets use sale or other disposal for final recovery. The broader C-9 wording about full depreciation conflicts with §401(3)1(s)(2). Follow the statute ([Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971), §401(3)1(q)–(s), [REV-1834](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/rev-1834.pdf) C-8 and C-9, Acts 89 of 2002 and 72 of 2018).
- **Qualified production property.** Keep §168(n) amounts separate on C-10. Compute normal §§167 and 168 depreciation without §168(n), limited to amounts added back. On sale or disposal, C-11 feeds the unrecovered amount into C-10 after both prior and current deductions. This rule took effect immediately and can reach fiscal 2024 filers. Refer transfers and prior-year forms ([Act 45 §§216–217](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?ActNum=0045.&SessInd=0&SessYr=2025&txtType=PDF), §216(g)–(i), [REV-1834](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/rev-1834.pdf) C-10 and C-11, [DOR Act 45](https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax/act-45-of-2025)).
- **Research.** For years beginning after 2024 track domestic and foreign costs separately by vintage. Add back covered federal deductions. The annual 20% Pennsylvania deduction uses qualifying §174A expenditure or the remaining unamortized qualifying §174 or §59(e) pool as applicable. For §481 changes use only the covered 2022–24 research component and its remaining eligible §174 pool. Track recovery against the original pool and cumulative addbacks to avoid double relief. See C-15 and the transition below ([Act 45 §§216–217](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?ActNum=0045.&SessInd=0&SessYr=2025&txtType=PDF), §216(a)–(f), [DOR Act 45](https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax/act-45-of-2025)).

### Which sales go in the Pennsylvania numerator?

- **Goods and services.** For tangible goods use shipment or delivery to the purchaser in PA regardless of FOB terms. For services use delivery location and split by value delivered when multiple states are involved. If location cannot be established, use billing address for an individual who is not a sole proprietor. For others, including sole proprietors, use the customer’s usual ordering location, then billing address if ordering location is unknown ([Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971), §401(3)2(a)(16), (16.1)(C)).
- **Intangibles.** Source licenses, leases and sales or exchanges contingent on productivity, use or disposition by PA use. For sales of rights to operate in a specific area, use the extent of PA use or association. Check the separate securities, lending, card and interest rules before excluding residual intangible receipts from both parts of the factor. Refer uncertain use, unusual transactions and special apportionment ([Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971), §401(3)2(a)(17)(C)–(K)).

### Rates, bands and thresholds

| Item | Amount | Condition | Source |
| --- | --- | --- | --- |
| CNIT rate, tax years beginning in 2026 | 7.49% | Apply by tax-year start | [DOR CNIT page](https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax) |
| Rate, tax years beginning in 2025 | 7.99% | A fiscal year beginning in 2025 keeps 7.99% for its whole year | [DOR rates](https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax) |
| Scheduled rates after 2026 | 6.99% (2027), 6.49% (2028), 5.99% (2029), 5.49% (2030), 4.99% (2031 and later) | By tax-year start | [Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971) §402(b) |
| Sales factor weight | 100% | Every tax period from 2022 to 2031 in the DOR rate table | [REV-1200 rate table](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) |
| NOL cap, losses from before 2025 | 40% of taxable income | 2026 and every later year, subject to carryforward limits ([§401.1](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971)) | [DOR Tax Compendium 2025, NOL cap table](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/news-and-statistics/reportsstats/taxcompendium/documents/2025_tax_compendium.pdf) |
| NOL cap, adding losses from 2025 on | Bring total usage to 50% of taxable income | Tax year 2026; 60% in 2027, 70% in 2028, 80% in 2029 and later (Act 56 of 2024) | [Act 56 §7](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute%26txtType%3DPDF%26SessYr%3D2024%26SessInd%3D0%26ActNum%3D0056.%26chpt%3D000.%26subchpt%3D000.%26sctn%3D007.%26subsctn%3D000) |
| Economic nexus presumption | $500,000 of current-year sales sourced to PA | Rebuttable; [Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971) §402 and Corporation Tax Bulletin 2019-04 | [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) |
| Research expenditure deduction | 20% a year of the applicable qualifying pool | Tax years beginning after 31 December 2024 ([§216](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?ActNum=0045.&SessInd=0&SessYr=2025&txtType=PDF)) | [DOR Act 45 of 2025](https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax/act-45-of-2025) |
| Late filing penalty | $500 minimum, plus 1% of any determined liability over $25,000 | Per late report | [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) |
| Payment method | Use electronic payment from $1,000 | Certified or cashier’s check option subject to delivery rules below. An unapproved method costs 3% of the tax due, up to $500 | [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) pp. 6–7 |
| Interest on late tax, days in 2025 and 2026 | 7% a year (daily 0.000192) | Charged from 1 January 2025 to 31 December 2026 | [REV-1611](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/otherforms/documents/rev-1611.pdf) |
| Interest on late tax, days in 2027 | 8% a year (daily 0.000219) | Charged from 1 January to 31 December 2027. A calendar 2026 balance due in May 2027 starts at this rate | [REV-1611](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/otherforms/documents/rev-1611.pdf) |

Use the 2025 forms only to locate items. In particular, the [2025 RCT-103](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rct-103.pdf) 40% calculation cannot determine the full 2026 or 2027 deduction. Verify the return-year boxes and transmission instructions before filing.

### Net operating loss ordering for 2026

For 1998 and later losses the carryforward is 20 tax years, counting short periods. Use the oldest available losses first. In 2026 take eligible pre-2025 losses up to 40% of income. Then take eligible losses from years starting in 2025 or later up to 50% of income **less what was actually used**. With only newer losses the full 50% can be available ([Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971), §401(3)4, [Act 56 §7](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute%26txtType%3DPDF%26SessYr%3D2024%26SessInd%3D0%26ActNum%3D0056.%26chpt%3D000.%26subchpt%3D000.%26sctn%3D007.%26subsctn%3D000), §401.1(b), [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) p. 12).

**Years starting in 2027.** Keep the 40% older-loss ceiling. The combined ceiling rises to 60% when using newer losses, with the same subtraction for older losses actually taken. Apply 6.99% even when the year ends in 2028. A 2026 year filed in 2027 still uses the 2026 limits and 7.49% rate ([Act 56 §7](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute%26txtType%3DPDF%26SessYr%3D2024%26SessInd%3D0%26ActNum%3D0056.%26chpt%3D000.%26subchpt%3D000.%26sctn%3D007.%26subsctn%3D000), §401.1(c), [Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971) §402(b)).

## Boundary and exception table

| Situation | Rule | Source |
| --- | --- | --- |
| Fiscal year 1 July 2025 to 30 June 2026 | 7.99%: the rate follows the year the tax period begins | DOR CNIT page |
| Fiscal year beginning 1 February 2026 | 7.49% for the whole year | DOR CNIT page |
| No other state can tax the company | No apportionment; all business income is PA income | REV-1200 |
| Sales factor entered as 0/0 | A blank, 0/0 or “none” can reset apportionment to 100% PA. On an original or amended report, a company with no activity anywhere enters 0/1 | [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) pp. 8, 10, 14 |
| Federal S corporation, no REV-976 | PA S corporation: no CNIT except on built-in gains | REV-1200 |
| Federal S corporation wanting C treatment in PA | REV-976 signed by all shareholders, by the due date or extended due date of the first effective year, then locked for five years. Start from the adjusted Form 1120-S figure in method step 2. Refer subsidiaries and revocations | REV-1200 |
| Federal extension granted | Attach the request. PA filing extends to the 15th of the month after federal extension expiry. Payment stays due | [Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971) §405 |
| No federal extension | Request up to 60 days for cause on myPATH or REV-853, filed by the due date | REV-1200 |
| Bonus depreciation taken federally | Separate by placement date on C-8. Recover residual amounts on C-9 only on the applicable trigger above | [REV-1834](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/rev-1834.pdf) |
| 168(n) qualified production property | Add back; depreciate under 167 and 168 without 168(n) | [REV-1834](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/rev-1834.pdf) |
| Small business that re-expensed 2022 to 2024 domestic research federally | File RCT-128C within six months of the amended federal return | DOR Act 45 of 2025 |
| Other businesses with remaining domestic or foreign 2022 to 2024 research costs | Amortize for PA at 20% a year over five years from 2025 on the federally unamortized pool, even if federal recovery is accelerated | DOR Act 45 of 2025 |
| Pre-2025 NOL only, 2026 | Deduction capped at 40% | Tax Compendium |
| 2025 loss only, 2026 | Deduction capped at 50% | Tax Compendium |
| Report filed late | Wait for the assessment to pay the penalty; do not add it to RCT-101 | REV-1200 |
| Federal taxable income change | RCT-128C. Report a final federal government correction under oath or affirmation within six months of receipt. Include the relevant audit or filing date. For a change started by the federal government, leaving out the date brings interest plus a $5 a day penalty from the original due date. Refer other penalties separately | [Tax Reform Code, Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971) §406 and [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) pp. 8–9 |

## Worked cases

Illustrations with assumed facts; the rate and caps are the 2026 figures above.

**Case 1: all business in Pennsylvania, two layers of losses.** A calendar 2026 corporation has PA taxable income before the NOL of $1,000,000. It carries a $600,000 loss from 2023 and a $300,000 loss from 2025. Pre-2025 cap: 40% x $1,000,000 = $400,000, so $400,000 of the 2023 loss is used. Total cap: 50% = $500,000, so $100,000 of the 2025 loss is used. NOL deduction $500,000; PA taxable income $500,000; **tax $500,000 x 7.49% = $37,450.** Carried forward: $200,000 of the 2023 loss and $200,000 of the 2025 loss.

```oa-check
name: PA CNIT 2026, NOL caps 40% and 50%
inputs:
  income: 1000000
  nol_pre2025: 600000
  nol_2025: 300000
steps:
  - use_old: min(nol_pre2025, income * 0.40)
  - use_new: min(nol_2025, income * 0.50 - use_old)
  - taxable: income - use_old - use_new
  - tax: taxable * 0.0749
expected:
  use_old: 400000
  use_new: 100000
  taxable: 500000
  tax: 37450.00
```

**Case 2: multistate company, and which rate year applies.** A corporation taxable in several states has apportionable business income of $4,000,000, PA sales of $2,000,000 and sales everywhere of $8,000,000. Factor 25%; PA income $1,000,000; no losses. If its tax year began 1 January 2026, **tax is $1,000,000 x 7.49% = $74,900.** If instead its fiscal year began 1 July 2025, the whole year is at 7.99%: $79,900. The beginning date of the year, not the filing date, decides the rate, so the fiscal-year filer pays $5,000 more on the same income.

```oa-check
name: PA CNIT single sales factor, 2026 vs FY beginning 2025
inputs:
  income: 4000000
  pa_sales: 2000000
  all_sales: 8000000
steps:
  - factor: pa_sales / all_sales
  - pa_income: income * factor
  - tax_2026: pa_income * 0.0749
  - tax_fy2025: pa_income * 0.0799
  - difference: tax_fy2025 - tax_2026
expected:
  factor: 0.25
  pa_income: 1000000
  tax_2026: 74900.00
  tax_fy2025: 79900.00
  difference: 5000.00
```

**Case 1 continued into calendar 2027.** Assume another $1,000,000 before losses, no other adjustments or credits and the two $200,000 carryforwards from 2026. Use all $200,000 of the older balance. The combined ceiling of $600,000 leaves $400,000 of capacity, but only $200,000 of newer loss remains. Tax is ($1,000,000 − $400,000) × 6.99% = **$41,940**. Neither loss remains ([Act 56 §7](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute%26txtType%3DPDF%26SessYr%3D2024%26SessInd%3D0%26ActNum%3D0056.%26chpt%3D000.%26subchpt%3D000.%26sctn%3D007.%26subsctn%3D000), [DOR rates](https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax)).

## When to refuse or refer

- Unitary or nonbusiness income disputes, alternative apportionment petitions, and market sourcing of services or intangibles where the customer location is unclear.
- Related-party addback exceptions and the related party income election.
- Section 381 or 382 limited losses, mergers and liquidations (RCT-103 ML).
- Restricted credits (Keystone Opportunity Zone, research and development, manufacturing credits) and the Qualified Manufacturing Innovation and Reinvestment Deduction.
- Bank shares, mutual thrift, insurance premiums and gross receipts taxpayers.
- Assessments, Board of Appeals petitions and voluntary disclosure.
- Philadelphia BIRT and other local business taxes.

## Filing and payment

1. **Register** only if the account is missing. In myPATH, new customers use Pennsylvania Online Business Tax Registration. Existing customers sign in to Register New Business Tax Accounts and select Corporation Taxes ([DOR registration](https://www.pa.gov/services/revenue/register-my-business-for-taxes)).
2. **Prepare RCT-101** with the schedules that apply: complete copy of the federal return on a separate company basis (if none was filed, supply the information it would have contained under §403(a)(2)(ii)); [RCT-103](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rct-103.pdf) for losses; RCT-106 for the sales factor; REV-1834 Schedules C-8, C-9, C-10 and C-11; REV-1826 Schedule C-15; REV-860 for taxes deducted; REV-934 for nonbusiness income; REV-798 Schedule X for parent and subsidiary details ([REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) pp. 4–5).
3. **File** the RCT-101 through IRS Modernized e-File (Fed/State e-File) with approved software. Use myPATH for payments. It cannot transmit RCT-101 ([DOR CNIT page](https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax)).
4. **Due date.** Have an authorized officer file the annual report under oath or affirmation. If the company closes on a date other than 31 December and reports or would report federally on that basis, certify that fact to DOR. For an ordinary filer take the 15th of the month after the federal due date, moving a weekend or holiday to the next business day. For calendar 2026 with a federal due date of 15 April 2027, 15 May is Saturday so use Monday 17 May 2027 assuming it is a business day. Refer special filers such as a DISC ([Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971) §403, [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) p. 7).
5. **Extension.** Follow the table above. Without a federal extension request, apply for cause through myPATH or REV-853 by the original deadline. Keep the original payment date ([Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971) §405, [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) p. 7).
6. **Estimated payments.** Pay equal installments through myPATH or use REV-857 where permitted. The statutory dates are the 15th of months 3, 6, 9 and 12. For calendar 2026 these are 15 March (Sunday, schedule earlier under §3003.2(f)), 15 June, 15 September and 15 December. For calendar 2027 the corresponding dates are weekdays. Allow processing time. When revising an estimate, catch up cumulatively as if the revised figure applied from the start. In a short year pay installments falling within it and the balance by the unextended deadline ([Tax Reform Code §§3003.2–3003.3](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=30&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971), [Tax Update 226](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/news-and-statistics/taxupdate/documents/taxupdate_226.pdf) p. 4).
7. **Pay the balance by the original deadline.** Use electronic payment for $1,000 or more. DOR also lists certified or cashier’s checks delivered in person or by express mail courier. Confirm any check route before use, particularly for REV-853 payments over $1,000 where the instructions expressly direct electronic payment. Paying by an unapproved method brings a penalty of 3% of the tax due, up to $500. Request transfer, refund or both for an overpayment. No refunds of $1 or less ([REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) pp. 6–7, 13).
8. **After filing.** DOR assesses the late filing penalty and sends an interest notice. Keep both out of the return. Interest on ordinary unpaid balances runs from the original due date. For a federal authority’s increase, §403(c) instead starts interest on the additional tax 30 days after notice is received. Interest is unpaid tax × days × daily rate: 0.000192 for days in 2025 and 2026 (7% a year) and 0.000219 for days in 2027 (8% a year). Split a balance that runs across the year end ([REV-1611](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/otherforms/documents/rev-1611.pdf), [Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971), [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) pp. 7–8).

### Estimated tax interest and safe harbor

Use [Tax Reform Code §§3003.2–3003.3](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=30&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971) at each installment date. Keep the payment obligation separate from the interest test. DOR sums up the test as prepayments above 90% of the reported annual liability, or 100% of the liability from two years earlier, subject to current law ([Tax Compendium](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/news-and-statistics/reportsstats/taxcompendium/documents/2025_tax_compendium.pdf), p. 3). The statutory detail follows.

- **Current year.** Compare cumulative installments paid on time with cumulative installments based on 90% of annual reported tax. If total tax including assessments exceeds reported tax by at least 10%, use 90% of total tax. Recalculate for revisions. A shortfall of at least 25% of the cumulative requirement triggers 120% of the annual statutory interest rate on the entire shortfall for the substantial period. Otherwise use the ordinary rate. For each unpaid portion count from the installment deadline until payment or the 15th of the fourth month after year end, whichever comes first, subject to the separate safe harbor below.
- **Base year.** Normally use the second preceding year and annualize it if short. For a calendar 2027 filer with two previous full years, use 2025. With only one prior report use the first preceding year. Section 3003.2(b)(4.4) also specifies the annualized first preceding year if that year was short. Refer overlapping short-year rules before choosing a base. Require a filed base report showing tax liability. Recompute using current rates including any minimum, base facts and base law adjusted for changes enacted for the current year to §§401, 601, 602 and 1101. Cover the full cumulative installments on that basis by each due date to avoid interest. Late catch-up under §3003.3(d) runs to payment of the required amount.
- **Exceptions.** If base-year total tax exceeds the report by at least 10%, use total tax adjusted to the current rate. To avoid the incremental interest, bring cumulative payments up to that adjusted requirement within 45 days of the mailing date of each assessment. For a short current year multiply the base-year tax by the number of installments made in that short year divided by the number required in a full year. Refer missing reports, uncertain annualization, assessment disputes and any period with no published annual interest rate.

### Corrections and changes

Use RCT-128C for federal changes. Report a final federal correction under oath or affirmation within six months of receipt. DOR also applies a six-month reporting period to federal taxable income changes from amended returns for these years. The small-business research example above runs from filing the federal amendment. Confirm the trigger separately in other amended-return cases before setting a deadline. For an ordinary PA correction after an original report, generally file a complete year-specific amended RCT-101 under oath or affirmation with REV-1175 and supporting explanation within three years after the original or properly extended due date. Consent covers assessment until the later of three years from original filing or one year from amended filing. DOR generally must advise in writing within one year of amendment or the amendment is deemed accepted, subject to an extension requested or agreed by the taxpayer. Preserve appeal deadlines. Refer pending or decided issues, legal or policy challenges, tax-year or identifying changes and final-only claims before proceeding ([Article IV](https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971) §§406–406.1, [REV-1200](https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf) pp. 8–9).

## Completion checklist

- [ ] Nexus and exemption tested, including the $500,000 presumption.
- [ ] Rate picked from the first day of the tax year (7.49% for years beginning in 2026).
- [ ] Federal taxable income taken before NOL and special deductions, separate company basis, with 163(j) as in effect on 31 December 2024.
- [ ] Bonus, 168(n) and research adjustments made on the right schedules.
- [ ] Taxes on income added back with REV-860.
- [ ] Single sales factor used only if taxable in another state; no 0/0 factor.
- [ ] NOLs split by origin year. Pre-2025 limit 40%, combined limit with newer losses 50% for 2026 starts or 60% for 2027 starts.
- [ ] RCT-101 e-filed by the 15th of the month after the federal due date, or extended.
- [ ] 2027 estimates use the rate for the tax year’s start (6.99% for 2027 starts). Check the base year and payment dates separately.

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| DOR, Corporate Net Income Tax page. Read for the rate schedule 2023 to 2031 (7.49% for 2026), the base (Form 1120 line 28), exempt entities, the federal classification rule and MeF filing. | https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax | 2026-12-22 |
| DOR, Act 45 of 2025 CNIT provisions. Read for research expenditure addback and 20% deduction, 168(n) decoupling and the 163(j) freeze. | https://www.pa.gov/agencies/revenue/resources/tax-types-and-information/corporation-taxes/corporate-net-income-tax/act-45-of-2025 | 2026-12-22 |
| REV-1200, 2025 RCT-101 instructions. Read for the rate table and historical loss instructions, due date, extension, late filing penalty, interest, S corporations, $500,000 presumption, line 2 and 3 adjustments, apportionment, line 11 NOL and amended reports. | https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rev-1200.pdf | 2026-12-24 |
| 2025 RCT-103, Net Operating Loss Schedule. Read for the 40% limit line. | https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/2025/2025_rct-103.pdf | 2026-12-22 |
| IRS Form 1120-S, 2025. Read for lines 21 and 22. | https://www.irs.gov/pub/irs-prior/f1120s--2025.pdf | 2026-12-24 |
| IRS Form 1120-S, 2026. Read for lines 21 and 22. | https://www.irs.gov/pub/irs-pdf/f1120s.pdf | 2026-12-24 |
| DOR Tax Compendium, March 2025. Read for the CNIT tax base list, the NOL cap table (2026: 40% and 50%) and the prepayment test. | https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/news-and-statistics/reportsstats/taxcompendium/documents/2025_tax_compendium.pdf | 2026-12-24 |
| DOR 2026-27 Estimate Documentation. Read for Act 56 of 2024: loss usage rising ten points a year to 80% by 2029, effective for tax year 2026. | https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/news-and-statistics/reportsstats/estimatedoc/documents/2026_27_est_doc.pdf | 2026-11-13 |
| PA Tax Update No. 226. Read for the CNIT estimated payment dates and the 72 P.S. 10003.3 safe harbour reference. | https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/news-and-statistics/taxupdate/documents/taxupdate_226.pdf | 2026-12-22 |
| REV-1611 (12-26), interest rates. Read for 7% (0.000192 daily) for 2025 to 2026 and 8% (0.000219 daily) for 2027. | https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/otherforms/documents/rev-1611.pdf | 2026-12-24 |
| Tax Reform Code §§3003.2–3003.3, estimated payments and interest | https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=30&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971 | 2026-12-22 |
| Tax Reform Code Article IV, §§401–406.1, computation, filing and amendments | https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?act=002&chpt=4&iFrame=true&sessInd=0&smthLwInd=0&txtType=HTM&yr=1971 | 2026-12-22 |
| DOR REV-1834, C-8 through C-11, asset history and recovery | https://www.pa.gov/content/dam/copapwp-pagov/en/revenue/documents/formsandpublications/formsforbusinesses/corporationtax/documents/rev-1834.pdf | 2026-12-22 |
| Act 56 of 2024 §7, §401.1 loss layers | https://www.palegis.us/statutes/unconsolidated/law-information/view-statute%26txtType%3DPDF%26SessYr%3D2024%26SessInd%3D0%26ActNum%3D0056.%26chpt%3D000.%26subchpt%3D000.%26sctn%3D007.%26subsctn%3D000 | 2026-12-22 |
| Act 45 of 2025 §3, §§216–217, research, production property and interest | https://www.palegis.us/statutes/unconsolidated/law-information/view-statute?ActNum=0045.&SessInd=0&SessYr=2025&txtType=PDF | 2026-12-22 |
| DOR online registration for corporation taxes | https://www.pa.gov/services/revenue/register-my-business-for-taxes | 2026-12-22 |

Not yet confirmed: 2026 editions of RCT-101, REV-1200 and RCT-103, including the line for a §163(j) adjustment that software blocks. Stop before filing or choosing a disputed line. No interest rate is given here for days after 31 December 2027.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-24. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `pa-corporate-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/pa-corporate-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
