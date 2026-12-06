---
name: no-vat-return
description: "Use this skill for Norwegian VAT (merverdiavgift, MVA) for 2026: registration, rates, deductions and the VAT return (skattemelding for merverdiavgift). It covers the NOK 50,000 registration limit (NOK 140,000 for charities, NOK 3 million for sports tickets), pre-registration, the 25% standard rate and the 15%, 12% and 11.11% reduced rates, exempt and zero-rated supplies, input VAT and the blocked items (entertainment, serving, passenger cars, staff benefits), the NOK 10,000 bank-payment rule, two-monthly and annual periods and their deadlines, imports, remote services bought from abroad, VOEC for low-value goods, corrections, enforcement fines, additional tax and interest. Norway is in the EEA but not the EU: there are no intra-community supplies. Trigger on: MVA, mva-melding, merverdiavgift, Norwegian VAT, VAT return Norway, VOEC, reverse charge Norway, import VAT Norway. Out of scope: no-income-tax, no-corporate-income-tax, no-employer-payroll, no-social-contributions, no-transfer-pricing; VAT compensation for public bodies and property adjustment are flagged only."
version: 2.4
jurisdiction: "NO"
tax_year: 2026
last_updated: 2026-12-06
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: vat-gst
type: filing-howto
---

# Norway: VAT (merverdiavgift) for 2026

This skill covers Norwegian value added tax (merverdiavgift, MVA) for 2026. The law is the VAT Act (merverdiavgiftsloven, lov 2009-06-19-58) and the VAT Regulation (merverdiavgiftsforskriften, FOR-2009-12-15-1540). The Storting sets the rates each year: for 2026 in the decision on VAT (Stortingsvedtak om merverdiavgift for 2026, FOR-2025-12-18-2752). Returns, deadlines and penalties are in the Tax Administration Act (skatteforvaltningsloven) and its regulation; due dates and interest in the Tax Payment Act (skattebetalingsloven). Skatteetaten administers VAT; Norwegian Customs handles imports for businesses not registered. Amounts are in Norwegian kroner (NOK).

Norway is part of the EEA but not the EU and not the EU VAT area. There are no intra-community supplies or acquisitions and no EU VAT number checks that change Norwegian treatment. Goods from an EU country are imports like goods from anywhere else.

Read [no-income-tax](no-income-tax.md) and [no-corporate-income-tax](no-corporate-income-tax.md) for income tax, [no-employer-payroll](no-employer-payroll.md) for payroll and [no-transfer-pricing](no-transfer-pricing.md) for related-party pricing. This Guide owns the VAT rate/classification and special-scheme reference. [norway-mva](norway-mva.md) provides the complementary VAT preparation/reconciliation workflow, registration transition, access and correction controls.

## Who this applies to

- **Registration duty.** A business or public body must register once supplies and withdrawals within the Act exceed NOK 50,000 over any rolling twelve months; qualifying charitable/non-profit institutions use NOK 140,000 (§ 2-1(1)). Standard, reduced and zero-rated supplies count; supplies outside the Act do not.
- **Sports tickets.** The threshold for rights to watch sporting events is NOK 3 million. The two highest men's football divisions and highest men's ice-hockey division instead use § 2-1(1)'s ordinary threshold (§ 2-1(2)).
- **Pre-registration.** Keep the two § 2-4 routes separate. Significant acquisitions directly linked to later taxable sales must be at least NOK 250,000 including VAT; business activity and normal turnover substantially above the registration limit must be predominantly likely. That acquisition route is unavailable if the limit is expected to be reached in less than four months from the application (§ 2-4-1). The other route is expected taxable turnover exceeding the limit no later than three weeks after sales start (§ 2-4(1)(b)); the four-month restriction is not its test. Skatteetaten may ask for a budget; refunded VAT must be repaid if the expected business does not materialise.
- **Foreign businesses.** A taxable person without a place of business or home in the Norwegian VAT area registers through a representative established there. The duty is waived for a person resident in an EEA state or the UK only where that state must exchange information and assist Norwegian VAT recovery under an agreement (§ 2-1(6)). Foreign sellers meeting § 14-4's conditions may choose VOEC for their qualifying consumer supplies; the ordinary registration threshold still governs the compulsory duty, while earlier simplified registration is permitted.
- **Out of scope here.** Joint registration, municipal/public-body VAT compensation, capital-goods/property adjustment, voluntary property registration, petroleum and Svalbard are identified but not computed. The exact unverified special steps in the final hold remain non-usable.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Standard rate | 25% | 2026 | Stortingsvedtak om merverdiavgift 2026 § 2; https://lovdata.no/dokument/STV/forskrift/2025-12-18-2752 |
| Food (næringsmidler), and water from waterworks and wastewater services | 15% | 2026 | same decision § 3; merverdiavgiftsloven §§ 5-2, 5-12 |
| Passenger transport and the specified admissions, accommodation and transport supplies | 12%, only within §§ 5-3–7 and 5-9–11: see category conditions below | 2026 | Stortingsvedtak 2026 § 4; VAT Act chapter 5; https://lovdata.no/dokument/STV/forskrift/2025-12-18-2752 ; https://lovdata.no/dokument/NL/lov/2009-06-19-58 |
| Wild marine resources (§ 5-8) | 11.11%, for fishers’ sales to/through statutory fish sales associations and the association’s mediation/approval of those sales | 2026 | Stortingsvedtak 2026 § 5; VAT Act § 5-8; https://lovdata.no/dokument/STV/forskrift/2025-12-18-2752 ; https://lovdata.no/dokument/NL/lov/2009-06-19-58 |
| Registration limit | Over NOK 50,000 in twelve months | 2026 | merverdiavgiftsloven § 2-1 first paragraph; https://lovdata.no/lov/2009-06-19-58/§2-1 |
| Registration limit, charities and non-profits | NOK 140,000 | 2026 | § 2-1 first paragraph; https://lovdata.no/lov/2009-06-19-58/§2-1 |
| Registration limit, sports event tickets | NOK 3 million | 2026 | § 2-1 second paragraph; https://lovdata.no/lov/2009-06-19-58/§2-1 |
| Pre-registration: significant acquisitions route | At least NOK 250,000 including VAT; unavailable where the threshold is expected in less than four months from application. Keep the separate three-week sales route distinct | 2026 | VAT Act § 2-4; VAT Regulation § 2-4-1; https://lovdata.no/dokument/NL/lov/2009-06-19-58 ; https://lovdata.no/forskrift/2009-12-15-1540/§2-4-1 |
| Bank-payment rule for input VAT | No deduction unless paid through a bank or payment provider, or the total payment is under NOK 10,000 | 2026 | merverdiavgiftsloven § 8-8; https://lovdata.no/lov/2009-06-19-58/§8-8 |
| Gifts and advertising items of "insignificant value" | NOK 200 or less | 2026 | merverdiavgiftsforskriften § 1-3-6; https://lovdata.no/forskrift/2009-12-15-1540/§1-3-6 |
| Low-value goods (VOEC) | Under NOK 3,000 per item, excluding transport and insurance | 2026 | merverdiavgiftsforskriften § 1-3-8; https://lovdata.no/forskrift/2009-12-15-1540/§1-3-8 |
| Non-registered business buying remote services | VAT due only when purchases in a quarter exceed NOK 2,000 excluding VAT | 2026 | merverdiavgiftsloven § 11-3 first paragraph; https://lovdata.no/lov/2009-06-19-58/§11-3 |
| Shared-purchase small-share rules | On purchases used both inside registered business and for other purposes: ordinarily no deduction where registered turnover normally does not exceed 5% of annual total turnover, except mainly § 3-6 financial-service businesses; full deduction where exempt turnover normally does not exceed 5%. These are not blanket rules for exclusively taxable purchases | 2026 | VAT Act § 8-2(3)–(4); https://lovdata.no/lov/2009-06-19-58/§8-2 |
| Annual period, low turnover | Calendar year if VAT-able sales and withdrawals are no more than NOK 1 million in the year, with consent | 2026 | skatteforvaltningsforskriften § 8-3-3; https://lovdata.no/forskrift/2016-11-23-1360 |
| Late-payment interest | 12% from 1 January 2026; 12.25% from 1 July 2026 | 2026 | skattebetalingsloven § 11-1; https://www.skatteetaten.no/satser/forsinkelsesrenter/ |
| Court fee used in the fine illustrations | NOK 1,345 | 2026 | https://www.brreg.no/en/submission-of-annual-accounts/late-filing-penalty/how-much-is-the-late-filing-penalty/ |
| Enforcement fine for a late VAT return | Ordinarily half a court fee per day, maximum 50 court fees. COMPUTED illustrations: NOK 672.50 = 1,345 × 0.5 per day; NOK 67,250 = 1,345 × 50 maximum. Apply the decision/waiver conditions below and the fee actually applicable when the fine runs | 2026 fee illustrations; no 2027 fee assumed | Tax Administration Act § 14-1; regulation § 14-1-1; https://lovdata.no/dokument/NL/lov/2016-05-27-14 ; https://lovdata.no/dokument/SF/forskrift/2016-11-23-1360 |
| Additional tax | Ordinarily 20% of the tax advantage; use the statutory 10% branch where the specified information also supplied by employer/third party/partnership qualifies. Aggravated tax adds 20% or 40% only with the required conduct and awareness tests; exclusions apply | 2026 | Tax Administration Act §§ 14-3–6; https://lovdata.no/dokument/NL/lov/2016-05-27-14 |

## The taxable base

**What is taxed.** Apply the Act to taxable supplies, withdrawals and imports; the standard rate is the default unless a reduced rate, zero rate or exclusion actually applies (§§ 1-1, 3-1, 5-1, 11-1). A registered business calculates output VAT and deducts only eligible documented input VAT. A private-use label alone does not establish every statutory withdrawal condition; establish the particular withdrawal provision before an award.

**Exempt supplies (chapter 3).** Establish the actual exclusion before coding a sale outside the Act. Examples include qualifying healthcare under § 3-2, teaching and its covered ancillary supplies under § 3-5, financial services under § 3-6 (financial leasing is excluded from that exclusion), and property under § 3-11. Healthcare has provider/service conditions; cosmetic surgery/treatment ordinarily also needs medical grounds and public funding, with the stated dental exception, and alternative treatment has the integrated publicly funded care/authorised-person/no-separate-charge conditions. Property's exceptions include hotel/conference accommodation, serving venues, commercial parking, advertising space, storage boxes, separately sold standing crops/trees, extraction and hunting/fishing rights, airport/rail-network/municipal-port use, covered voluntary registration and specified sports meeting rooms. Do not automatically exempt these exceptions.

Certain cultural admissions/performances, sports activities/events and charitable supplies have their own conditions (§§ 3-7, 3-8, 3-12), rather than a general sector exemption. For example, an isolated sports event must not recur more than once in a year or in consecutive years, and the organiser must not already be registration-liable for sports admissions; a charity's kiosk/serving exception requires an event and unpaid labour. Other category-specific cases remain under the final scope hold. For supplies actually outside the Act: no output VAT, no contribution to the registration threshold, and no input deduction on costs attributable to them. Keep shared purchases separate under § 8-2.

**Zero-rated supplies (chapter 6).** These remain within the Act: they count towards registration and are reported, with eligible input VAT deductible under the ordinary restrictions. Do not code them as supplies outside the Act. Named examples are qualifying newspapers (§ 6-1), qualifying books (§ 6-4), goods exports (§ 6-21) and qualifying services abroad (§ 6-22).

For newspapers, require a predominantly text/still-image publication and the regulation's editor-controlled weekly-or-more-frequent broad news/current-affairs or in-depth limited-field journalism test (§ 6-1-1). Books/e-books are zero-rated at the final sales stage; parallel audio editions qualify, but a publication forming a combined unit with another kind of product does not. Apply §§ 6-4-1–3: newspapers/periodicals and the listed forms, small prints, rules/legal texts, records, plans, calendars, programmes, tables/directories, music publications other than songbooks, transport timetables, loose covers, largely uncaptioned picture collections, non-atlas maps, advertising and internal job-printing are not automatically books. E-books must be predominantly text/still images and not electronic news services or periodicals, with the same content exclusions. Printing has § 6-4(3)'s separate free-distribution/small-onward-sale conditions. Keep the separate accounts/codes and inventory/customer records required by §§ 6-4-4 and 6-3-8. Export conditions and evidence are below; other zero-rate categories are not awarded here.

**Food.** Food/drink for human consumption excludes medicines, tobacco, alcohol and waterworks water (§ 5-2). Food supplied as a serving service is 25%, otherwise qualifying food is 15%; waterworks water has its own 15% provision (§ 5-12). Serving requires circumstances arranged for consumption on site; catering is serving where it also supplies serving staff, table-setting/clearing and similar services. Food not intended for consumption there, and traditional kiosk goods even when consumed there, are not serving under § 5-2-5. Do not treat all catering as 25% merely because it is delivered food.

**Accommodation and other 12% categories.** Hotel/similar rooms, camping property and holiday cabins/apartments/property qualify, as do conference/meeting rooms let by those businesses and mediation of those supplies (§ 5-5). A room-price bundle uses this rule only for otherwise outside-the-Act goods/services that are a natural part of the accommodation and have no separate consideration; it does not make every included item 12%.

Other § 5 categories include passenger transport/mediation; a vehicle in use when boarded/disembarked on a ferry or vessel linking the domestic road network (also its carried goods); cinema admissions; state subsidies funding public-service broadcasting and withdrawal of those services; admissions/mediation to museum/gallery exhibitions, amusement parks/experience centres and sports events. Specified meeting rooms let by registration-liable sports venues also qualify. These are the defined supplies in §§ 5-3–7, 5-9–11, not all broadcasting, boat transport or cultural sales.

**Electric passenger cars.** From 1 January 2026 the sale of an exclusively battery-electric passenger car, rechargeable from an external source, is zero-rated up to and including NOK 300,000; VAT is due on the excess (§ 6-8). Qualifying leasing requires a written rental period of at least 30 days. It is zero-rated at a lessor cost of NOK 300,000 or less; above that, taxable rent is rent × (cost − 300,000) / cost. For a car delivered to the lessee before 1 January 2026, the same cost/rent test instead uses NOK 500,000, including a transfer of the lease to a new lessee (LOV-2025-12-22-121 III). This output-VAT treatment does not remove the input-VAT passenger-car restrictions.

**Bad debts.** Correct previously charged output VAT only where the receivable is finally lost because the debtor cannot pay (§ 4-7). Under § 4-7-1, evidence can be failed enforcement/collection; a customer debt unpaid six months after due date despite at least three normally spaced reminders and appropriate creditor activity; insolvency/estate proceedings showing no cover; or otherwise clear inability to pay. It is not lost to the extent adequately secured by collateral/guarantee. For related-party receivables, the 24-month limit starts when VAT was invoiced or should have been invoiced and is extended during public debt negotiations, bankruptcy-estate administration or reconstruction. Related means the § 4-7-2 90%-ownership test at any time in the debt’s life, including the specified indirect/aggregated/common-owner links. The new limit applies to VAT periods from 2026; earlier periods retain the former law (LOV-2025-12-22-121 III). Cancellation of a purchase/sale requires its separate base correction (§ 4-7(2)).

**Input VAT.** Deduct documented VAT on acquisitions for the registered business (§§ 8-1, 15-10), with partial deduction only for their expected registered-business use where also used for other purposes (§ 8-2). Keep exclusively attributable purchases separate from shared ones and apply the shared-purchase 5% rules and financial-services exception in the table. For common operating costs, the previous accounting year’s taxable-turnover/withdrawals share may be used only where it reasonably reflects use (§ 8-2-2). The public-body rule in § 8-2(2) restricts the relevant deduction to acquisitions sold to others. The following § 8-3 restrictions still apply even where a cost serves the business:

- serving (restaurant meals, catering) and hire of function rooms in connection with serving;
- art and antiques, unless the buyer trades in the same kind of goods or runs a museum-type business;
- food for, and benefits in kind to, the owner, management, employees and pensioners;
- entertainment of business contacts (representasjon);
- gifts and goods or services handed out for advertising, unless the value is insignificant (NOK 200 or less); goods exported for use outside Norway stay deductible;
- building, maintaining, renting and running property that meets housing or welfare needs, including furniture and equipment. Building and maintaining a staff canteen, with its loose furniture, stays deductible.

The blocked goods in this list stay deductible when they are for use on an aircraft in foreign traffic, or on a vessel of at least 15 metres carrying goods or passengers for payment in foreign traffic (§ 8-3 second paragraph).

**Passenger cars.** Input VAT on acquiring, operating or maintaining passenger vehicles is blocked except stock for sale, professional rental vehicles, or vehicles used for paid passenger transport (§ 8-4). § 1-3-1 covers registered passenger cars, class-1 vans, qualifying mopeds/motorcycles/snowmobiles, tracked vehicles registered for more than two people including the driver, camper vans, registered camping trailers, buses under six metres with at most 17 seats, and mainly passenger-carrying non-motor vehicles. The regulation has the one-snowmobile exception, with the 24-month replacement/write-off rules, and specified reindeer-industry exceptions; do not apply a generic class label over those exceptions. These special-use classifications require the actual registration and use facts.

**Bank-payment rule.** Input VAT requires payment through a bank or authorised payment provider unless the aggregate payment is less than NOK 10,000 (§ 8-8). Aggregate payments for the same delivery, service or contract; for ongoing/periodic supplies aggregate costs deductible in the same year. If a deduction was taken before payment and later payment fails this rule, reverse it in the payment period. The statutory special-exception powers do not establish an exemption for a particular cash payment.

**Purchases before registration.** For ordinary acquisitions directly linked to the registered business, the retrospective claim covers purchases up to three years before registration that were not resold before registration; claim within three years after registration (§ 8-6). It covers acquisitions before the two-month registration period, including for annual filers (§ 8-6-1); acquisitions in that registration period follow ordinary deduction rules. Keep vouchers and apply use, blocked-input and bank-payment controls. The Act has a separate real-property capital-goods lookback/claim-start rule; voluntary property registration and its extra conditions are not awarded by this ordinary-equipment method.

**Imports.** For ordinary goods, use the customs-value base under vareførselsloven §§ 6-2 onwards plus customs duty and other import taxes (§ 4-11); the cited guidance describes the customs declaration’s statistical value plus duties/taxes in item 47. Apply the statutory special bases where relevant: art/collectibles/antiques use 20% of that base; specified dental products may use separately established material/component costs; returned processed/repaired goods use work and return-shipping costs, with a zero base for free repairs; pre-clearance damage/deterioration reduces the base proportionately. A registered business self-assesses import VAT in the return, including non-deductible imports; a non-registered importer pays through Customs/the forwarder under the applicable import-payment rules.

## Deadlines and filing

| Period | What | Deadline | Source |
|---|---|---|---|
| Ordinary periods | Six two-month periods: Jan-Feb, Mar-Apr, May-Jun, Jul-Aug, Sep-Oct, Nov-Dec | One month and ten days after each period: 10 April, 10 June, 31 August (fixed for May-Jun), 10 October, 10 December, 10 February | skatteforvaltningsforskriften §§ 8-3-1, 8-3-10 first paragraph |
| Annual period, low turnover | Calendar year, with consent | Two months and ten days after the year: 10 March | §§ 8-3-3, 8-3-10 second paragraph |
| Primary industries under § 8-3-7 | Annual fishing; forestry/agriculture producing and selling own products; the stated § 2-3(2)/(4) voluntary registrations. Processing/marketing businesses use ordinary periods; linked ancillary work has the own-use/not-independent conditions below | Three months and ten days after the year: 10 April, subject to the general weekend rule | Tax Administration Regulation §§ 8-3-7, 8-3-10(3); https://lovdata.no/dokument/SF/forskrift/2016-11-23-1360 |
| Special return | Non-registered remote-service buyers and the specified emission-allowance/gold recipients only for periods in which liability arises; apply § 11-1’s recipient, NOK 2,000 and gold-fineness conditions | Quarters; one month and ten days after the quarter, with 31 August for April–June, subject to the general weekend rule | Tax Administration Act § 8-3; VAT Act §§ 11-1, 11-3; regulation §§ 8-3-9–10; https://lovdata.no/dokument/NL/lov/2016-05-27-14 ; https://lovdata.no/dokument/NL/lov/2009-06-19-58 |
| VOEC (simplified scheme) | Quarters | 20 days after the quarter | §§ 8-3-9, 8-3-10 fourth paragraph |
| Payment | For ordinary return VAT: the filing deadline, including the general weekend adjustment; the scheduled 1 January 2027 amendment retains this rule | Altinn payment information; import collection outside registered self-assessment has separate rules | Tax Payment Act §§ 10-2, 10-30; https://lovdata.no/dokument/NL/lov/2005-06-17-67 ; https://lovdata.no/dokument/LTI/lov/2026-06-19-41 |
| Correction of own return | Normally within three years of the filing deadline, but not a self-amendment of authority-set amounts or after notice of control for that tax base; apply § 9-4’s gateway. Use the retained contact-form route for the specified older periods below | | Tax Administration Act § 9-4; https://lovdata.no/dokument/NL/lov/2016-05-27-14 ; https://www.skatteetaten.no/en/business-and-organisation/vat-and-duties/vat/vat-return/ |

- **Every period, including nil returns.** Registered/registration-liable businesses file even without taxable turnover/withdrawals. The authority can grant an individual waiver for one or more periods; special-return buyers under § 8-3(1)(b)–(d) file only for periods with a liability. This is not a self-elected nil-return exemption (§ 8-3).
- **Deadline adjustments.** Under § 5-5(2) and domstolloven § 149, a deadline ending on a Saturday, holiday or equivalent statutory day moves to the next working day. Payment has the corresponding § 10-2 rule. Listed dates are the statutory calendar dates before an applicable adjustment.
- **Annual period.** With consent, taxable turnover/withdrawals excluding VAT must not exceed NOK 1 million. Ordinarily require at least twelve months’ ordinary-period registration and compliance with filing/payment duties. The first-sentence twelve-month/prior-compliance requirement does not apply to other business run by a taxpayer on § 8-3-7(1)'s primary-industry annual route; cap, application and approval remain (§ 8-3-3(2)). Apply by receipt on 1 February for that year; the authority's application window is 10 December–1 February. Tell Skatteetaten immediately when the year’s turnover is expected to exceed the cap. Refusal/withdrawal can follow filing/payment failures, substantial other breaches or excess turnover; withdrawal lasts at least two following calendar years and can affect the breach year where substantial. At least 25% excess turnover that should have been foreseen is a substantial breach. A voluntary return to ordinary periods also lasts at least two following calendar years (§§ 8-3-4–6).
- **Primary industries.** The annual route covers fishing; forestry/agriculture and listed ancillary production/sale of own products; and the stated voluntary registrations. Businesses aimed at marketing/processing those products use ordinary periods. For services to others using significant operating assets, or rental of those assets, preserve § 8-3-7(5)'s linked/not-independent activity and at-least-60%-own-use conditions. Notify Skatteetaten of other taxable revenue above NOK 30,000; otherwise eligible other-business turnover may be included under the stated rule.
- **Shorter-period options — non-usable hold.** The original monthly/weekly options and misconduct-period override remain unresolved for application here. Retained prior-review inputs are 25%/50% input-over-output, periods down to one week, and the stated two-year/up-to-twelve-month constraints; do not use these inputs to select a period for a live case. An actual URL-policy refusal stopped the attempted § 8-3-2 navigation before egress; § 8-3-8's full native conditions were not captured. No alternative-route recovery was attempted. Use the established ordinary/approved annual periods pending this specific hold.
- **Invoicing at registration.** Do not charge VAT before registration. For a post-threshold sale invoiced before registration, issue a credit note without VAT and a replacement invoice with VAT. Late registration can bring interest and additional tax under their actual statutory conditions.
- **Who can submit.** “Value added tax” and “Accountant with signing rights” access packages can complete and submit; “Auditor in charge”, “Assistant auditor” and “Accountant without signing rights” can complete only. Until 31 December 2026 the listed legacy roles still work; from 1 January 2027 the appropriate access package is required. Verify the actual delegation, not the role label alone.
- **Import dates and codes.** Use the invoice date for the accounts, but the Customs-registered shipping date for the import-VAT reporting period. Preserve codes 81/82 (high rate, deductible/non-deductible), 83/84 (medium rate, deductible/non-deductible), and 85 (zero rate); proportional deduction uses 81/83. Apply ordinary deduction restrictions and retain the declarations. The cited guidance places temporary zero-rated imports in item 85; it does not award a particular temporary-import exemption.
- **Records.** VAT sales documentation cannot precede delivery, subject to the statutory delegated exceptions; preserve vouchers and evidence (§ 15-10). Under bokføringsloven § 13, primary reporting/specification/audit-trail/balance records and the stated auditor communications normally remain in Norway for five years after the accounting year; the listed secondary agreements/correspondence/dispatch slips/price lists use three years and six months. Keep them ordered, secure, readable, printable and available for control; longer/special periods can apply. The scheduled § 13(2) amendment retains those periods and requires an electronic invoice to remain in its original format; this is not a claim that every e-invoicing duty begins on that date.

## Penalties and interest

- **Enforcement fine.** The authority may impose a daily fine for missing required information or obvious defects, from the date in its decision until compliance; ordinarily half a court fee daily, maximum 50 court fees for this information duty. Special cases can use a lower/higher rate within the three-court-fee daily limit. Preserve reduction/waiver for special reasons and the impossibility exception where the cause is not attributable to the responsible person (§ 14-1; § 14-1-1). The table separates the literal 2026 court fee from the computed illustrations; use the fee applicable when the fine runs, including a 2027 fine.
- **Additional tax.** Wrong/incomplete/omitted information capable of a VAT advantage ordinarily gives 20%; § 14-5 has its specified 10% third-party/employer/partnership-information branch. Apply excusable circumstances and all relevant § 14-4 exclusions: the qualifying booked-sale/full-buyer-deduction-or-compensation case; correct/complete prefilled information; obvious arithmetic/writing errors; qualifying voluntary correction not prompted by actual/planned control or third-party information; less than NOK 1,000 per matter; and death. Voluntary correction does not remove an earlier additional-tax charge. Apply statutory net advantage for qualifying timing errors and offset the relevant fine for the same non-filing.
- **Aggravated additional tax.** An extra 20% or 40% requires intent/gross negligence AND understanding, or reason to understand, the tax-advantage risk. Preserve the § 14-4 exclusions and statutory computation rules; the conduct label alone is insufficient (§ 14-6).
- **Interest.** Ordinary late-payment interest runs from the due date until payment, subject to the incorporated creditor-caused-delay exception (§ 11-1; forsinkelsesrenteloven § 2 second paragraph). The retained 2026 table gives 12% from 1 January and 12.25% from 1 July; do not carry those rates into 2027 without the applicable decision. Interest on an increased assessment/self-correction is a separate § 11-2/§ 11-6(2) calculation, normally original due date to decision/receipt of the correction, ending earlier if paid. Overpaid VAT refunds/compensation instead run from payout to the decision (§ 11-2(5)–(6)). Establish the actual period, rate and branch before a monetary interest award.
- **Reopening.** The ordinary window is five years after the tax period; the ten-year branch includes the statutory aggravated-tax/criminal-referral/qualifying-voluntary-correction cases. Preserve the decision-falls-away predicate, the post-death two-year/estate exception and the four-month adverse-reopening limit without new information under § 12-6. A generic allegation of missing documentation does not itself select the extended window.

## Cross-border points

- **Goods from abroad, including the EU.** Norwegian import treatment applies: retain the customs declaration, reconcile supplier/forwarder records, self-assess registered-business import VAT and deduct only where eligible. Ask Customs/the forwarder to correct an incorrect declaration. Import collection for non-registered importers is separate.
- **Remote services bought from abroad.** Apply §§ 3-30 and 11-3 to taxable remote services: the business/public-body buyer with the required Norwegian connection self-assesses; private consumers and non-commercial non-profits do not use this buyer reverse-charge scheme. A registered buyer reports ordinary output VAT and eligible input VAT; an unregistered buyer reports/pays on the special quarterly return only above NOK 2,000 excluding VAT in the period. Typical services are consultancy, accounting, electronic services and labour hire where their nature is remotely deliverable. Use Customs' delivery-date conversion rate under § 4-12(2); do not substitute the separate VOEC goods-value FX rule.
- **Mid-year same-entity change.** Before 1 July 2026, apply the retained prior § 3-30(2): Norwegian business/public-body use could be taxable despite delivery to a foreign-resident recipient, with the documented foreign-VAT exception. From 1 July, the foreign recipient and Norwegian user must be the same legal entity; the duty does not apply where use wholly qualifies for input deduction, or where foreign VAT was charged and is shown not deductible/refundable (§ 3-30(2)–(3), amended by LOV-2026-06-23-70). Establish actual entity, use and dates; do not apply the new exceptions retrospectively. The ordinary document-period method remains usable; any optional budget method under § 15-9-4 requires its complete controls before use.
- **Services physically tied to Norway.** Work that by its nature must be done on Norwegian property/goods is not a remote-service classification. Test the foreign supplier's actual registration obligation and applicable exceptions rather than automatically calling every foreign service reverse charge.
- **VOEC consumer supplies.** A qualifying foreign seller without a Norwegian place/home may choose simplified registration for eligible low-value goods and remote services to consumers. Compulsory registration uses the ordinary rolling NOK 50,000 threshold; earlier VOEC registration is permitted, and simultaneous ordinary registration is not allowed (§§ 2-1(3), 14-4). Goods must be under NOK 3,000 per item excluding transport/insurance, and exclude food, special-permit and excise goods (§ 3-1(2), § 1-3-8). Preserve a consistent permitted published FX rate and the rule's timing relative to accepted payment; a foreign-currency value is not awarded without the actual rate/publication/payment inputs. Returns are quarterly, due twenty days after the quarter subject to the general deadline rule. There is no chapter-8 input deduction in VOEC; any § 10-1(2) refund needs its own eligibility/procedure proof. Keep the required transaction overview for five years, electronically available within three weeks of request (§§ 14-6, 15-10(4)).
- **Exports.** Goods leaving the VAT area are zero-rated except goods in the specified aggregate settlement (§ 6-21). Retain sales document, declaration and export certificate, or the specified alternative for declaration-exempt goods (§ 6-21-1). Services wholly used abroad, and remote services to a foreign-resident buyer, have § 6-22's zero rate; electronic-communications services instead follow the fixed-terminal exception. Retain the sales document plus evidence of wholly foreign use, or the buyer's foreign address for the remote-service branch (§ 6-22-1). Work on goods also needs the export evidence. Do not award the zero rate on a foreign invoice address alone where the statutory branch requires more.
- **Remote services used abroad — specific non-usable step.** From 1 July 2026 §§ 8-9 and 10-5 provide the stated deduction/refund routes for the registered taxpayer or Norwegian-resident business/public body using remote services abroad. The applicable implementing eligibility and refund procedure have not been fully proved here; do not claim an actual deduction/refund through those routes from this Guide. This hold does not remove the proved ordinary Norwegian-use reverse-charge and input-VAT method above.

Both worked cases retain all original inputs and arithmetic. They assume their stated taxable/food classification and eligible input VAT; a live claim still needs the actual registration period, business link, no prior resale, vouchers and payment/use controls. The takeaway label in example 1 assumes the food is not supplied as an on-site serving service.

## Worked examples

### Example 1: two-month return for a shop with a café counter

A registered shop sells standard-rated goods of NOK 200,000 and food to take away of NOK 40,000 in January and February 2026, all amounts excluding VAT. Output VAT is NOK 50,000 at 25% and NOK 6,000 at 15%, together NOK 56,000. Deductible input VAT on stock and costs is NOK 18,000. A restaurant lunch with a supplier carried NOK 500 of VAT, which is serving and entertainment and cannot be deducted. Net VAT payable is NOK 38,000, due with the return on 10 April 2026.

```oa-check
name: NO two-month VAT return, Jan-Feb 2026
inputs:
  standard_sales: 200000
  food_sales: 40000
  input_vat_deductible: 18000
  input_vat_blocked: 500
steps:
  - output_standard: pct(standard_sales, 25)
  - output_food: pct(food_sales, 15)
  - output_total: output_standard + output_food
  - net_payable: output_total - input_vat_deductible
expected:
  output_standard: 50000.00
  output_food: 6000.00
  output_total: 56000.00
  net_payable: 38000.00
```

### Example 2: crossing the limit and claiming back pre-registration VAT

A sole proprietor's VAT-able sales over the last twelve months are NOK 48,000. A new sale of NOK 5,000 takes the total to NOK 53,000, over the NOK 50,000 limit, so the business must register. Eight months earlier it bought equipment for NOK 40,000 plus NOK 10,000 VAT, paid by bank, for use in the business. In its first return it reports sales of NOK 30,000 at 25%, output VAT NOK 7,500, and deducts the NOK 10,000 on the equipment under § 8-6. The return shows NOK 2,500 to be paid back to the business.

```oa-check
name: NO registration crossing and pre-registration input VAT (2026)
inputs:
  rolling_sales: 48000
  new_sale: 5000
  limit: 50000
  first_period_sales: 30000
  equipment_vat: 10000
steps:
  - rolling_total: rolling_sales + new_sale
  - over_limit: rolling_total - limit
  - output_vat: pct(first_period_sales, 25)
  - net: output_vat - equipment_vat
expected:
  rolling_total: 53000.00
  over_limit: 3000.00
  output_vat: 7500.00
  net: -2500.00
```

## Ask the client first

- Are you registered for VAT? From what date, and with two-monthly, annual or another period? Who has the Altinn access package to submit?
- What were your VAT-able sales in the last twelve months (excluding VAT and exempt sales)? Are you a charity or non-profit?
- What do you sell, and does any of it fall under the 15%, 12% or 11.11% rates, an exemption or a zero rate (exports, books, newspapers)? Do you sell food as part of serving?
- Do you import goods or buy services from abroad? Do you have the customs declarations?
- Do your costs include meals, entertainment, gifts, staff benefits, art, housing, or passenger cars? Was anything paid in cash at NOK 10,000 or more?
- Is any purchase used partly outside the VAT-able business?

## Sources

| Source | URL | Read on |
|---|---|---|
| Stortingsvedtak om merverdiavgift for 2026, FOR-2025-12-18-2752 (§§ 1 to 5) | https://lovdata.no/dokument/STV/forskrift/2025-12-18-2752 | 2026-12-06 |
| Merverdiavgiftsloven, lov 2009-06-19-58 (§§ 1-3, 2-1, 2-4, 3-1, 3-30, 4-7, 4-11, 4-12, 5-2, 5-5, 5-12, 6-8, 6-21, 6-22, 8-1 to 8-4, 8-6, 8-8, 8-9, 10-5, 11-1, 11-3, 14-4, 15-10) | https://lovdata.no/lov/2009-06-19-58 | 2026-12-06 selected operative clauses; completed MVA reads reused for the other cited clauses |
| Lov om endringer i merverdiavgiftsloven, LOV-2025-12-22-121 (parts I to III: in force 1 January and 1 July 2026) | https://lovdata.no/dokument/LTI/lov/2025-12-22-121 | 2026-12-06 I–III; completed 5 December foreign-service contexts reused |
| Lov om endring i endringslov til merverdiavgiftsloven, LOV-2026-06-23-70 (§ 3-30 third paragraph, from 1 July 2026) | https://lovdata.no/dokument/LTI/lov/2026-06-23-70 | Completed 2026-12-05 read reused |
| Merverdiavgiftsforskriften, FOR-2009-12-15-1540 (§§ 1-3-1, 1-3-6, 1-3-8, 2-4-1) | https://lovdata.no/forskrift/2009-12-15-1540 | 2026-12-06 selected definitions, bad-debt, publication, export and allocation clauses; prior pre-registration/serving reads reused |
| Skatteforvaltningsloven, lov 2016-05-27-14 (§§ 8-3, 9-4, 12-6, 14-1, 14-4 to 14-6) | https://lovdata.no/lov/2016-05-27-14 | 2026-12-06 §§ 8-3/5-5; completed administrative and self-amendment reads reused |
| Skatteforvaltningsforskriften, FOR-2016-11-23-1360 (§§ 8-3-1 to 8-3-10, 14-1-1) | https://lovdata.no/forskrift/2016-11-23-1360 | Completed 2026-12-05 §§ 8-3-1,3–7,9–10 and § 14-1-1 reads reused; shorter-period scopes held |
| Skattebetalingsloven, lov 2005-06-17-67 (§§ 10-30, 11-1, 11-2) | https://lovdata.no/lov/2005-06-17-67 | 2026-12-06 selected VAT payment/interest clauses; completed general interest reads reused |
| Bokføringsloven, lov 2004-11-19-73 (§ 13) | https://lovdata.no/lov/2004-11-19-73/§13 | 2026-12-06 |
| Skatteetaten, Register, change or delete (VAT) | https://www.skatteetaten.no/en/business-and-organisation/vat-and-duties/vat/register-change-delete/ | Completed 2026-12-05 read reused |
| Skatteetaten, VAT return: view, change and submit | https://www.skatteetaten.no/en/business-and-organisation/vat-and-duties/vat/vat-return/ | Completed 2026-12-05 read reused |
| Skatteetaten, Calculating and reporting VAT on goods imports | https://www.skatteetaten.no/en/business-and-organisation/vat-and-duties/vat/foreign/import/calculating-and-reporting-vat-on-goods-imports/ | Completed 2026-12-05 read reused |
| Skatteetaten, VAT on services purchased from abroad | https://www.skatteetaten.no/en/rates/vat-rates-for-purchases-of-services-from-abroad-svalbard-and-jan-mayen/ | Completed 2026-12-05 read reused |
| Skatteetaten, Paying VAT | https://www.skatteetaten.no/en/business-and-organisation/vat-and-duties/vat/paying-vat/ | Completed 2026-12-05 read reused |
| Skatteetaten, Enforcement fines | https://www.skatteetaten.no/en/business-and-organisation/start-and-run/deadlines-certificates-and-accounting/enforcement-fines/ | 2026-10-30 prior completed read/review retained; current operative fine law/fee evidence separately linked |
| Skatteetaten, Forsinkelsesrenter | https://www.skatteetaten.no/satser/forsinkelsesrenter/ | Completed 2026-12-05 actual 2026 half-year table read reused |
| 2026 court-fee operand for computed fine illustrations | https://www.brreg.no/en/submission-of-annual-accounts/late-filing-penalty/how-much-is-the-late-filing-penalty/ | Completed 2026-12-05 corporate-tax read reused |
| Tax Payment Act scheduled VAT payment-day amendment, § 26-2 point 5 | https://lovdata.no/dokument/LTI/lov/2026-06-19-41 | 2026-12-06, selected VAT dependencies only |
| Bookkeeping Act scheduled § 13(2) retention/original-format amendment | https://lovdata.no/dokument/LTI/lov/2026-06-19-39 | 2026-12-06, selected record-retention dependency only |
| General filing-weekend rule incorporated by Tax Administration Act § 5-5(2) | https://lovdata.no/lov/1915-08-13-5/§149 | Completed 2026-11-27 read/proof reused; VAT applicability checked 2026-12-06 |

Not usable pending the specific missing conditions: the shorter monthly/weekly-period options and misconduct-period override (exact § 8-3-2 URL-policy navigation STOP, no retry; § 8-3-8 full native conditions not captured); an actual deduction/refund under §§ 8-9/10-5 and its implementing eligibility/procedure; VOEC foreign-currency valuation without confirmed permitted rate and publication/payment dates; category-specific exemption/zero-rate cases beyond the named proved conditions; joint registration, public-body compensation, voluntary property registration and property/capital-goods adjustments. Do not infer a usable result for those steps. The previously unresolved general weekend rule is now supported by § 5-5/domestic court deadline law; the pre/post-1-July service rules are distinguished from admitted operative texts, subject to the actual entity/use/date inputs.
