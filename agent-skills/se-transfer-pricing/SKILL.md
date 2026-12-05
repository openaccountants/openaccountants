---
name: se-transfer-pricing
description: "Swedish transfer pricing (internprissättning) for companies with cross-border related-party transactions, tax year 2026. Covers the arm's length rule in Inkomstskattelagen 14 kap. 19-20 §§ (korrigeringsregeln) and what counts as ekonomisk intressegemenskap; the documentation duty in Skatteförfarandelagen 39 kap. 15-16 f §§ and Skatteförfarandeförordningen 9 kap. 9-19 §§ (group part and company part, the 250 employees / SEK 450 million / SEK 400 million exemption, the SEK 5 million immaterial-transaction rule, timing, language, seven-year retention); country-by-country reports (SFL 33 a kap., SEK 7 billion, twelve months, notification); prissättningsbesked (APA) fees; MAP and the EU dispute law 2019:601; skattetillägg and reopening periods. Trigger on: internprissättning, transfer pricing Sweden, armlängdsprincipen, korrigeringsregeln, master file, local file, land-för-land-rapport, CbCR Sweden, prissättningsbesked, APA Sweden, ömsesidig överenskommelse. Out of scope: corporate tax comp"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/se-transfer-pricing"
  jurisdiction: "SE"
  tax_year: "2026"
  last_updated: "2026-12-02"
---

# Sweden: transfer pricing (internprissättning), tax year 2026

Built from the law. Not yet approved.

Sweden taxes related-party prices through one adjustment rule in Inkomstskattelagen (1999:1229), "IL" below, and a documentation duty in Skatteförfarandelagen (2011:1244), "SFL" below, filled in by Skatteförfarandeförordningen (2011:1261), "SFF" below. The 23 October 2026 review record is historical. This revision uses the selected completed readings dated in Sources; it does not certify every provision or an entire amendment chain. The tax authority is Skatteverket. Amounts are in Swedish kronor (SEK).

See also, in this pack: `se-corporate-tax` (the 20.6% rate, the taxable base, the interest limitation rules in IL 24 kap., filing dates, kostnadsränta), `se-cross-border` (non-residents, treaties, exit tax), `sweden-bookkeeping` (annual accounts). This skill does not repeat them.

## Who this applies to

- **The adjustment rule (IL 14 kap. 19 §).** Where terms that independent parties would not have agreed lower a business's result, the result is computed as if those terms did not exist (the law says "ska": the adjustment is mandatory), when all three conditions hold:
  1. the counterparty that gains from the terms is not taxed on that gain in Sweden, under IL or because of a tax treaty;
  2. there are probable reasons (sannolika skäl) to assume ekonomisk intressegemenskap between the parties; and
  3. the circumstances do not show that the terms arose for reasons other than that community of interest.
- Condition 1 makes the rule cross-border in practice. Prices between two Swedish taxpayers are dealt with under the withdrawal (uttag) and other rules covered in `se-corporate-tax`, not under 14 kap. 19 §.
- **Ekonomisk intressegemenskap (IL 14 kap. 20 §)** exists when one business, directly or indirectly, takes part in the management or control of the other or owns part of its capital, or when the same persons do so in both. The provision states no numerical ownership floor. Establish the listed participation in management/control or capital; do not substitute a merely informal link for those facts.
- **Who must document (SFL 39 kap. 16 §).**
  1. An unlimited-tax-liable legal person with transactions with a limited-tax-liable enterprise in intressegemenskap;
  2. a Swedish handelsbolag with such transactions, where its result is taxed in Swedish-resident legal persons in intressegemenskap with it and the foreign company;
  3. an unlimited-tax-liable legal person with a permanent establishment (fast driftställe) abroad;
  4. a Swedish handelsbolag with a fast driftställe abroad, where its result is taxed in Swedish-resident legal persons in intressegemenskap with it; and
  5. a foreign legal person taxed on income from a fast driftställe in Sweden.
- For the documentation rules, intressegemenskap means parent and subsidiary, or companies under mainly common management (SFL 39 kap. 2 a §). This definition is distinct from IL 14 kap. 20 §. For the master-file group term in 16 b §, the parent must not be a natural person; do not confuse that definition with the separate CbC consolidated-group definition. A company outside the documentation duty can still be adjusted under IL 14 kap. 19 §.
- **Individuals are out of scope** of the documentation duty: it applies to legal persons and handelsbolag only.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Tax on an upward transfer pricing adjustment | 20.6% corporate income tax on the extra income (see `se-corporate-tax`) | 2026 | IL 65 kap. 10 §, https://data.riksdagen.se/dokument/sfs-1999-1229.text |
| Exemption from documentation: employees | Group (intressegemenskap) has fewer than 250 employees in the year before the tax year | 2026 | SFL 39 kap. 16 a §, https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Exemption from documentation: size | And either turnover of not more than SEK 450,000,000 (in words on the page: “450 miljoner kronor”) or a balance sheet total of not more than SEK 400,000,000 (in words on the page: “400 miljoner kronor”), for the whole group, in the year before the tax year | 2026 | SFL 39 kap. 16 a §, https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Immaterial transactions, local file | Transactions with one non-resident related company (or attributable to one fast driftställe) totalling less than SEK 5,000,000 in the financial year always count as immaterial. Does not cover licensing or transfer of intangibles that matter to the business | 2026 | SFL 39 kap. 16 c §, https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Documentation languages | Swedish, Danish, Norwegian or English | 2026 | SFL 39 kap. 16 e §, https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Retention of documentation | Seven years after the end of the calendar year in which the tax year ended | 2026 | SFF 9 kap. 19 §, https://data.riksdagen.se/dokument/sfs-2011-1261.text |
| Country-by-country report: threshold | Groups with consolidated revenue of SEK 7,000,000,000 (in words on the page: “7 miljarder kronor”) or more in the year before the reported year. A Swedish group member of a foreign-parented group is exempt if the parent is exempt at home because revenue is below EUR 750 million or the local equivalent | 2026 | SFL 33 a kap. 6 §, https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Country-by-country report: deadline | Within 12 months after the end of the reported financial year | 2026 | SFL 33 a kap. 11 §, https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Country-by-country notification | Before the end of the reported financial year | 2026 | SFL 33 a kap. 12 §, https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| APA fee, new application | SEK 150,000 per foreign state covered | 2026 | Förordning (2009:1295) 7-8 §§, https://data.riksdagen.se/dokument/sfs-2009-1295.text |
| APA fee, renewal | SEK 100,000 per foreign state | 2026 | Förordning (2009:1295) 7-8 §§, https://data.riksdagen.se/dokument/sfs-2009-1295.text |
| APA fee, renewal with changes | SEK 125,000 per foreign state | 2026 | Förordning (2009:1295) 7-8 §§, https://data.riksdagen.se/dokument/sfs-2009-1295.text |
| APA term | Three to five tax years, unless special reasons | 2026 | Lag (2009:1289) 15 §, https://data.riksdagen.se/dokument/sfs-2009-1289.text |
| EU dispute resolution request | Within three years of being notified of the measure causing the dispute | 2026 | Lag (2019:601) 2 kap. 2 §, https://data.riksdagen.se/dokument/sfs-2019-601.text |
| Skattetillägg on an incorrect return | 40% of the tax that would have been avoided; 10% if the error only puts income in the wrong year | 2026 | SFL 49 kap. 11 §, 13 §, https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Ordinary reassessment period (to the taxpayer's detriment) | Ordinary two-year window from calendar-year end; assess any applicable extension before setting an actual case date | 2026 | SFL 66 kap. 21 §, https://data.riksdagen.se/dokument/sfs-2011-1244.text |
| Extended reassessment (efterbeskattning) | Six-year statutory window only for the listed grounds, subject to66 kap. 28–29 §§ bars/shorter period; no actual case deadline inferred | 2026 | SFL 66 kap. 27 §, https://data.riksdagen.se/dokument/sfs-2011-1244.text |

## The taxable base

**The adjustment.** When IL 14 kap. 19 § applies, the result is recomputed as if arm's length terms had been agreed. The adjustment is the difference between the agreed price and the arm's length price. It is added to taxable income and taxed at 20.6% with the rest of the company's income (`se-corporate-tax`). The rule only raises a Swedish result. It never lowers one.

**Burden.** Skatteverket needs "probable reasons" for intressegemenskap (condition 2). The taxpayer escapes the rule if the circumstances show the terms were set for other reasons (condition 3).

**What the documentation must show (SFL 39 kap. 15 §).** Enough to judge whether terms between related companies, or between a company and its fast driftställe, depart from arm's length terms, lead to income being exempted or foreign tax being credited, and whether the right income has been attributed to the fast driftställe.

**Two parts (SFL 39 kap. 16 b §).**
- **Group part (koncerngemensam del, the master file).** An overview of the group and its business (SFF 9 kap. 9-14 §§): ownership chart; value drivers; supply chain for the five largest products or services and any above 5% of group turnover; main markets; non-R&D shared service functions and how they are priced; a short functional analysis; restructurings; intangibles strategy, owners and key agreements; intra-group financing; the consolidated accounts; and a list of the group's APAs and other rulings on profit allocation.
- **Company part (företagsspecifik del, the local file).** The company and each important type of related-party transaction (SFF 9 kap. 15-17 §§): management structure; business strategy, restructurings and intangible transfers/licences during the last two years and their impact; competitors; transaction descriptions and amounts; parties; copies of key contracts; functional and comparability analysis; the method chosen and why; the tested party; key assumptions, reasons for a multi-year analysis where used; comparables and search; adjustments; why the result is at arm's length; the annual report and a reconciliation of the financial data used; and foreign APAs touching the transactions. Information already in the group part need not be repeated; a cross-reference is enough (SFF 9 kap. 18 §). Do not use the historical SEK 25 million simplified-documentation figure as an alternative to the proved population, exemption and immateriality tests here.

**What can be left out of the company part (SFL 39 kap. 16 c §).** Immaterial transactions. Transactions with one non-resident related company totalling less than SEK 5,000,000 in the financial year always count as immaterial. The same SEK 5,000,000 test applies to transactions attributed to a fast driftställe. The carve-out does not apply to licensing or transfer of an intangible unless the intangible itself is immaterial to the business.

**Interest on related-party debt.** Test the price under IL 14 kap. 19 § separately from deduction eligibility. The general negative-net-interest rule permits the applicable 30% tax-basis limit or the shared SEK 5 million simplification, with the statutory group/open-allocation conditions; it is not simply 30% of accounting EBITDA. Targeted intragroup debt restrictions are not implemented as a usable deduction test here. An arm's length price or unused general capacity alone does not establish a deduction. See `se-corporate-tax`; no actual debt-deduction outcome is supplied by this Guide.

## Deadlines and filing

- **Company part:** must be ready when the company's income tax return (Inkomstdeklaration 2) is due, or, for a handelsbolag in cases 2 and 4 above, when its special information is due (SFL 39 kap. 16 d §). Filing dates by year end are in `se-corporate-tax`.
- **Group part:** must be ready no later than the date the parent company must file its own income tax return (SFL 39 kap. 16 d §).
- **Not filed with the return.** The documentation is handed to Skatteverket on request (SFL 39 kap. 16 f §). That provision gives no fixed delivery period: obtain and comply with the actual request rather than inventing a number of days.
- **Country-by-country report:** the reporting year is the parent's annual accounting period. Apply the 33 a kap. 2–3 §§ consolidated-group/multinational/unit definitions, including materiality-excluded entities and qualifying separately-accounted permanent establishments, not the documentation association definition. A Swedish parent files unless6 § exempts the group. A Swedish non-parent unit files under5 § if the parent's state requires no report, lacks an effective exchange agreement with Sweden at the12-month filing deadline, or Skatteverket has notified systemic failure. Several liable Swedish units may designate one; it must seek full parent information and cannot report for others if its report is incomplete. A qualifying foreign surrogate removes the local duty only if7 §'s timely complete-report, exchange/no-system-failure, surrogate-notification and Swedish9 § notification conditions all hold. File within 12months after the reported year ends. No actual foreign reporting/exchange status is assumed.
- **Country-by-country notification:** every Swedish entity of an in-scope group tells Skatteverket, before the end of the reported financial year, whether it is the parent or surrogate parent or must report, or else which group entity reports and where it is resident. A parent-refusal/incomplete-report notice under9 § second paragraph has the distinct12-month/no-later-than-report deadline in12 §; it is not the ordinary year-end notice (SFL33 a kap. 8–12 §§).
- **APA (prissättningsbesked):** a written application to Skatteverket must contain the information prescribed in Förordning 2009:1295, 5 §, including four copies, party identifiers, years/states, relevant foreign rulings, organisation/activity, transactions, functional/comparability analyses, selected method and reasons/assumptions. Pay the fee on application; nonpayment after a specified-time notice carrying the rejection warning leads to rejection (9 §). The applicant and transactions must satisfy Lag 2009:1289, 8 and 12 §§: relevant Swedish tax/treaty scope, a non-simple/non-minor question, separable transactions, sufficient applicant/foreign information and an arm's length capable method. A pre-filing meeting is available unless special reasons oppose it (9 §). An APA requires a concluded mutual agreement with a stated treaty partner and terms matching the application or accepted by the applicant (13 §); 6 § has a separate statutory Taiwan-agreement branch, whose applicability must be established. The decision states its assumptions, conditions and period; ordinarily three to five tax years, with special-reasons exceptions (14–15 §§). Skatteverket may waive all or part of the fee for special reasons (24 §). Decisions under this Act cannot be appealed (25 §).

## Penalties and interest

- **Documentation and assessment:** no automatic fee, estimated tax or surcharge is computed merely because a file is missing. Identify the actual assessment ground, deficient information and applicable statutory decision first. The former blanket statement that no separate documentation penalty can exist is withdrawn; it is not a zero-penalty instruction.
- **Skattetillägg.** 40% of the tax that would have been avoided if an oriktig uppgift (incorrect information) in the return had been accepted (SFL 49 kap. 4, 11 §§); 10% where the error only shifts income to the wrong year (49 kap. 13 §); 40% on final-tax amounts within the estimated-assessment base in49 kap. 15 §, net of the prescribed written information/reconciliation information; an included incorrect-information correction instead follows11–14 §§. Unused current-year deficits use a quarter-deficit base, not an assumed tax charge (14/16 §§), and reassessment of an estimated assessment follows17 §.
- **When there is no oriktig uppgift.** Information is not oriktig if, together with the other information given, it was enough for a correct decision (SFL 49 kap. 5 § second paragraph). So if the return and its attachments set out the related-party transaction openly and the dispute is only about the arm's length price, the 40% does not follow automatically. Ask what was disclosed before applying it.
- **Other exits.** Apply the 49 kap. 10 § exclusion for matching available reconciliation information, own-initiative correction or an insignificant amount. A correction is not on the company’s own initiative where Skatteverket has announced a general control, the correction is connected to that control and it is made only after two months from the end of the announcement month; establish all three conditions before applying that bar. Skatteverket must remit it in full or in part where charging it in full would be unreasonable, for example where the error came from a misjudgement of a rule or of the facts (SFL 51 kap. 1 §).
- **Reopening.** Skatteverket may reassess to the company's detriment within two years from the end of the calendar year in which the tax year ended (SFL 66 kap. 21 §). The six-year later-assessment window requires a listed66 kap. 27 § ground, such as a decision made wrong or omitted because of incorrect information, or the stated APA/changed-APA decision. Under28 § it cannot be used where Skatteverket already decided afterassessment on the same question or where it is obviously unreasonable;27 § items1–3 also exclude insignificant tax/fees. The death-related shorter period in29 § is separate. These are statutory windows, not a finding of an actual reassessment right or deadline; check any applicable late/missing-return or other extension before fixing a case date.
- **Interest.** Establish the tax type and original due date. For reassessment/court tax,65 kap. 8 § starts cost interest the day after the original due date, through the payment date required by that decision. For final tax and the specified late-debited preliminary tax,9 § instead uses the 13th of the second month after year end, subject to4 §'s grace for amounts up toSEK 30,000 through the 3rd of the fifth month; its listed yield-tax cases use8 §. Low interest ordinarily equals the variable base rate. Actual displayed rates on 2 December2026 are2.5% low/base and17.5% high, not a future fixed rate. High interest runs from the day after nonpayment at due date until registration for enforcement, then the base rate applies (13 §). Calculate daily on the tax-account balance and post monthly; cost interest is not deductible. No case-specific interest amount/date is invented.

## Cross-border points

- **Mutual agreement procedure (MAP) and corresponding relief.** Obtain the actual countries, treaty, adjustment, notice dates, foreign tax and pending proceedings. The Guide does not implement a country-specific MAP deadline, free-application conclusion, unilateral/corresponding adjustment, return/surcharge correction, secondary-adjustment exclusion or deferral outcome. The original authority page returned404 on 2 December; no alternative route was used. Those historical topics remain in Sources, with affected outcomes non-usable until complete applicable authority is available. A foreign adjustment alone does not determine the Swedish reduction or an actual refund.
- **Inside the EU: Lag 2019:601.** For a person resident under an EU state's tax law and directly affected by a Sweden/other-EU-state treaty dispute, the written application goes to Skatteverket within three years after receipt of the decision/notice giving or expected to give rise to the dispute (2 kap. 1–2 §§). Supply every 2 kap. 3 § item: states, identifiers, years, facts, treaty/national provisions, grounds, relevant decisions, cooperation assurance, proceedings and any parallel request, including the assurance that the similar proceeding will end. The Act also identifies duties to give documents to foreign authorities (1 kap. 5 §); those external duties must be established before treating an application as complete.
- **EU procedure clocks:** a completion notice within three months gives three months to respond. Acceptance is decided within six months of the later application/completion receipt, but an appealed underlying decision moves the clock to finality or a stay (2 kap. 4–7 §§). All competent authorities must accept before the mutual-agreement stage. The two-year negotiation clock, extendable to at most three, runs from the latest acceptance, with the same court-finality/stay qualification. After notice of non-agreement, a written advisory-commission request under 4 kap. 1–2 §§ has a 50-day clock from the latest listed notification/decision; partial-rejection cases have their own finality/appeal bars and are not an automatic right. Agreement acceptance/waiver or withdrawal of other legal measures and proof are required within 60days before implementation (3 kap. 4–5 §§). The Act applies to years beginning after 31December2017 and requests after 30June2019. The EU Arbitration Convention remains a separate historical topic, not an implemented alternative outcome here.
- **Permanent establishments.** Profit attribution between a Swedish company and its fast driftställe abroad, or a foreign company and its Swedish fast driftställe, falls within the documentation duty (SFL 39 kap. 15-16 §§).
- **Pillar Two.** Separately screen Lag (2023:875): at least EUR 750 million consolidated revenue in at least two of the four preceding financial years, proportionally adjusted for non-twelve-month periods; excluded entities have their own qualification, although their revenue remains in the threshold. This is not a filing or top-up computation; see `se-corporate-tax`.

## Worked examples

**Example 1: an above-arm's-length management fee.** Fjällvik AB, Stockholm, is wholly owned by a German GmbH. In calendar year 2026 it pays the parent a management fee of SEK 6,000,000, deducted in full. Its benchmarking shows independent parties would have paid SEK 3,500,000 for the same services. The parent is not taxed in Sweden on the fee and owns Fjällvik's capital. For the conditional computation, all three IL 14 kap. 19 § conditions must hold, including that the circumstances do not show independent reasons for the terms; foreign ownership alone does not establish that last condition. Skatteverket adds SEK 2,500,000 to taxable income. At 20.6%, if the full adjustment is taxable after all other applicable deductions/losses, the conditional extra tax is SEK 515,000; the price difference alone does not establish that final tax base. Where the statutory 40%incorrect-information ground applies and no exclusion or reduction changes it, the supplied 40%scenario gives SEK 206,000 on SEK 515,000 (SFL 49 kap. 4–5/10–11 §§ and 51 kap. 1 §). Omission alone does not establish that all exclusions/relief are unavailable; this is a gross conditional illustration, not an actual penalty decision. If the return and its attachments set out the fee and its basis well enough for a correct decision, the information is not oriktig on that ground (SFL 49 kap. 5 § second paragraph); other assessment/surcharge grounds must be considered separately; so ask what was disclosed before applying the 40%. Kostnadsränta comes on top. The German parent must establish an admissible corresponding-relief route; no German or treaty refund is assumed. The EU procedure above is conditional, and the MAP outcomes remain non-usable here.

```oa-check
name: SE TP example 1, management fee above arm's length, 2026
inputs:
  fee_paid: 6000000
  arm_length_fee: 3500000
  corporate_rate_pct: 20.6
  skattetillagg_pct: 40
steps:
  - adjustment: fee_paid - arm_length_fee
  - extra_tax: pct(adjustment, corporate_rate_pct)
  - skattetillagg: pct(extra_tax, skattetillagg_pct)
  - total_if_incorrect_return: extra_tax + skattetillagg
expected:
  adjustment: 2500000
  extra_tax: 515000
  skattetillagg: 206000
  total_if_incorrect_return: 721000
```

**Example 2: does a mid-size group need documentation, and what goes in the local file?** Nordbro AB is the Swedish subsidiary of a Danish-parented group. For 2025 (the year before tax year 2026) the whole group had 180 employees, turnover of SEK 520,000,000 and a balance sheet total of SEK 380,000,000. The SEK 450 million turnover test fails, but the balance sheet is not more than SEK 400 million and there are fewer than 250 employees, so the group is exempt for 2026 (SFL 39 kap. 16 a §). The arm's length rule still applies.

Suppose instead the group had 260 employees. Then no exemption. In 2026 Nordbro has these transactions: SEK 4,200,000 of IT services from a Danish sister company; SEK 12,000,000 of goods bought from the Danish parent; and a SEK 1,500,000 royalty to the parent for a trade mark that is central to its sales. The IT services total less than SEK 5,000,000 with that company and count as immaterial. For the supplied local-file scenario, the goods purchases are treated as an important transaction type. Establish that materiality independently: reaching SEK 5,000,000 alone does not prove it, because 16 c § also has the general immateriality rule. The royalty is also paid to the parent, so the parent's total is SEK 13,500,000, above SEK 5,000,000; and even alone it would not be immaterial, because a licence of an important intangible is outside the carve-out (SFL 39 kap. 16 c §). On that important-goods assumption, the conditional local-file total is SEK 13,500,000 of SEK 17,700,000. The original figures below are retained; they are not an automatic documentation conclusion from the threshold alone.

In the check block, a test result of 1 means "met" and 0 means "not met". Each test uses whole kronor or whole employees. The block's materiality flag tests only the automatic numerical safe harbour; it does not determine general materiality or an intangible's importance. Establish those facts separately before using the conditional documented amount.

```oa-check
name: SE TP example 2, documentation exemption test and local-file scope, 2026
inputs:
  employees: 180
  turnover: 520000000
  balance_sheet: 380000000
  employees_alt: 260
  it_services_sister: 4200000
  goods_parent: 12000000
  royalty_parent: 1500000
steps:
  - employees_test: clamp(250 - employees, 0, 1)
  - turnover_test: clamp(450000000 - turnover + 1, 0, 1)
  - balance_test: clamp(400000000 - balance_sheet + 1, 0, 1)
  - exempt: employees_test * max(turnover_test, balance_test)
  - exempt_alt: clamp(250 - employees_alt, 0, 1) * max(turnover_test, balance_test)
  - parent_total: goods_parent + royalty_parent
  - sister_material: clamp(it_services_sister - 5000000 + 1, 0, 1)
  - documented: parent_total + it_services_sister * sister_material
  - total_related: parent_total + it_services_sister
expected:
  employees_test: 1
  turnover_test: 0
  balance_test: 1
  exempt: 1
  exempt_alt: 0
  parent_total: 13500000
  sister_material: 0
  documented: 13500000
  total_related: 17700000
```

## Ask the client first

1. Which related companies abroad does the Swedish company deal with, how is each related (shares, management), and where is each resident? This decides whether IL 14 kap. 19 § and the documentation duty apply.
2. For the year before the tax year: the whole group's employees, turnover and balance sheet total. This decides the SFL 39 kap. 16 a § exemption.
3. The value of each year's transactions with each related company, and whether any involve licensing or selling an intangible. This sets the SEK 5,000,000 carve-out.
4. The group's consolidated revenue for the prior year, who the ultimate parent is and where. This decides country-by-country reporting and the notification.
5. When the parent files its own return. The group part must exist by then.
6. Has any foreign tax authority adjusted the same transactions, or is an APA in place or wanted? This decides whether MAP, the EU route or an APA is the next step.

## Sources

| Source | URL | Read on |
|---|---|---|
| Inkomstskattelag (1999:1229), consolidated to SFS 2026:1393 (14 kap. 19-20 §§, 24 kap. 10 a-10 f, 16-19 a §§, 65 kap. 10 §) | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-11-14 |
| Skatteförfarandelag (2011:1244), consolidated to SFS 2026:1305 (33 a kap.; 39 kap. 2 a, 15-16 f §§; 49 kap. 4-15 §§; 51 kap. 1 §; 65 kap. 3-4, 8-9, 13 §§; 66 kap. 21, 27 §§) | https://data.riksdagen.se/dokument/sfs-2011-1244.text | 2026-11-14 |
| Skatteförfarandeförordning (2011:1261), consolidated to SFS 2026:1570 (9 kap. 9-19 §§) | https://data.riksdagen.se/dokument/sfs-2011-1261.text | 2026-11-14 |
| Read for APA term: Lag (2009:1289) om prissättningsbesked vid internationella transaktioner | https://data.riksdagen.se/dokument/sfs-2009-1289.text | 2026-11-14 |
| Förordning (2009:1295) om prissättningsbesked vid internationella transaktioner (7-9 §§, fees) | https://data.riksdagen.se/dokument/sfs-2009-1295.text | 2026-11-14 |
| Read for EU dispute resolution request: Lag (2019:601) om tvistlösningsförfarande i ärenden som rör skatteavtal inom Europeiska unionen | https://data.riksdagen.se/dokument/sfs-2019-601.text | 2026-11-14 |
| Read for the points the body cites to it: Skatteverket: Internprissättning och vinstallokering | https://www.skatteverket.se/foretag/internationellt/internprissattningochvinstallokering.4.3dfca4f410f4fc63c8680005982.html | 2026-11-14 |
| Read for the points the body cites to it: Skatteverket: Ansökan om prissättningsbesked | https://www.skatteverket.se/foretag/internationellt/ansokanomprissattningsbesked.4.58d555751259e4d661680003946.html | 2026-11-14 |

Not yet confirmed: how many days Skatteverket gives to hand over documentation on request in practice (the law sets no period); which treaties lack a three-year MAP deadline; the Swedish statute implementing the EU Arbitration Convention (90/436/EEC) was not read.

Historical non-usable topics: the old MAP source described a free application, many treaties' three-year request period (with exceptions), a pending-court-case interaction, unilateral and corresponding adjustments, no new return/proportional surcharge reduction, secondary adjustments outside MAP, and deferral after foreign tax payment. Those complete applicable conditions are not retained as native proof; the exact original page returned404 on 2 December2026. No rate, deadline, correction or relief outcome is supplied from that old summary. The EU Arbitration Convention implementation and treaty-specific no-three-year exceptions remain unimplemented; obtain the actual country/treaty/proceeding facts before using a route. The historical SEK25million documentation figure, the historical SFS2018:1206 repeal citation for24:10a–10f, targeted24:18–19a debt deduction and blanket no-documentation-penalty conclusion are not operative eligibility/zero-penalty methods here.

| Read for selected full IL14:19/20 and65:10 from the coordinator's healthy native RAM; consolidationthrough2026:1929, no new HTTP by this lane | https://data.riksdagen.se/dokument/sfs-1999-1229.text | 2026-12-02 |
| Read for selected full SFL39:2a/15–16f;33a:1–12;49:4/5/10/11/13–17;51:1;65:2–4/8/9/13;66:21/27 and 28–29 bars; coordinator completed native RAM, no whole-Act certification | https://data.riksdagen.se/dokument/sfs-2011-1244.text | 2026-12-02 |
| Read for complete SFF9:9–19, consolidationthrough2026:2113, one normal original request | https://data.riksdagen.se/dokument/sfs-2011-1261.text | 2026-12-02 |
| Read for APA1–15/24–25 and displayed commencement, consolidationthrough2018:837, one normal original request | https://data.riksdagen.se/dokument/sfs-2009-1289.text | 2026-12-02 |
| Read for complete APA regulation1–9, one normal original request | https://data.riksdagen.se/dokument/sfs-2009-1295.text | 2026-12-02 |
| Read for EUdispute1kap1–5,2kap1–8,3kap1–6,4kap1–2 and complete commencement only, one normal original request; no linked Directive/treaty/framework body read | https://data.riksdagen.se/dokument/sfs-2019-601.text | 2026-12-02 |
| Reused complete general-interest/PillarTwo qualification quotes from canonical corporate rowsSE28/29/56; no targeted-debt outcome inferred from its ReferredSE32 | https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/inkomstskattelag-19991229_sfs-1999-1229/ ; https://www.riksdagen.se/sv/dokument-och-lagar/dokument/svensk-forfattningssamling/lag-2023875-om-tillaggsskatt_sfs-2023-875/ | 2026-11-27 |
| Reused the complete current displayed interest/calculation paragraphs, actual2December read by employee writer; variable not a future-rate guarantee | https://www.skatteverket.se/rantapaskattekontot | 2026-12-02 |

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-02. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `se-transfer-pricing` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/se-transfer-pricing. If neither is available, confirm every figure against the official source pages cited above before relying on it.
