---
name: lithuania-vat-return
description: "Use this skill for Lithuanian VAT (pridėtinės vertės mokestis, PVM) in tax year 2026. It covers the 21% standard rate, the 12% and 5% reduced rates and the end of the 9% rate on 31 December 2025 (heating, firewood, books, accommodation, transport and culture moved), the EUR 45,000 small business scheme and when VAT starts once it is passed, the incoming EU small business scheme, the EUR 14,000 acquisitions threshold, tax periods, FR0600 and SVS PVM101 returns and payment by the 25th, i.SAF invoice data by the 20th, the EU sales list (FR0564), reverse charge on services and goods from foreign suppliers and on construction work, blocked input VAT on representation and cars, the quoted audit-fine framework and dated late payment interest (0.028% a day from 1 November 2026). Trigger on: Lithuanian VAT, PVM, FR0600, i.SAF, PVM mokėtojas, Lithuania VAT registration, 12% PVM. Out of scope: corporate income tax (lt-corporate-income-tax), personal income tax (lithuania-pit), payroll (lt-payroll"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/lithuania-vat-return"
  jurisdiction: "LT"
  tax_year: "2026"
  last_updated: "2026-12-03"
---

# Lithuania: VAT (2026) v2.6

This Guide supplies a regular Lithuanian VAT (pridėtinės vertės mokestis, PVM) method for 2026: registration, the quoted domestic rates, qualified input VAT and ordinary return/register/payment duties. It supplies no detailed exemption/export entitlement, special-scheme, refund, full return-box or future-year method. The law is the Law on VAT No. IX-751 (Pridėtinės vertės mokesčio įstatymas, PVMĮ). The 2026 rules below use the operative provisions reproduced in VMI’s commentary updated 25 November 2026; older commentary explicitly marked as applying before a change must not override those provisions. The private historical record retains the January/July 2026 versions and June 2025 rate amendments; it does not establish the rules from January 2027. Fines and late payment interest come from the Law on Tax Administration No. IX-2112 (Mokesčių administravimo įstatymas, MAĮ). The tax authority is the State Tax Inspectorate (VMI).

The biggest change for 2026: the 9% reduced rate ended on 31 December 2025. From 1 January 2026, accommodation, scheduled passenger transport and culture admissions are at 12%, books are at 5%, and heating, hot water and firewood for homes are no longer on a reduced rate.

## Who this applies to

- **Taxable persons supplying in Lithuania.** Anyone who supplies goods or services in Lithuania must register and charge VAT (PVMĮ art. 71(1)), unless the small business scheme applies or the only supplies are ones where the buyer accounts for the VAT under art. 95(2) to (4).
- **Small business scheme (smulkiojo verslo schema).** A Lithuanian taxable person need not register or charge VAT if its domestic supplies were not above **EUR 45,000** in the previous calendar year and are not expected to pass it in the current year (art. 71(2)). A new business qualifies if it does not expect to pass EUR 45,000 in its first year.
- **Related companies are counted together.** Where one person (alone or with related persons) controls several legal persons, apply art. 71(7) to their combined consideration and that person’s own economic activity, testing the previous and current calendar years (only the current year for newly established persons), rather than treating each entity’s limit separately. This does not apply if they prove that no member of their management bodies is the same person and that their activities are not of the same kind and they do not act in each other's interest (art. 71(7)).
- **Cross-border services trigger registration below EUR 45,000.** A business that buys services from a foreign supplier for which it must account for the VAT under art. 95(2) (for example advertising from Google or Facebook, or platform fees from Booking or Bolt), or that supplies general-rule B2B services in another member state that are neither exempt nor zero-rated there, must register for VAT regardless of its domestic turnover (art. 71-1(2)). It can still use the small business scheme if all art. 71(2)/(2-1) conditions are met (art. 71-1(9)); registration for the foreign transaction does not itself permit domestic VAT deduction.
- **Businesses from other EU states.** A business established in another member state can use the Lithuanian small business scheme if its Lithuanian supplies did not exceed EUR 45,000 in the previous calendar year and are not expected to exceed it in the current year, and its EU-wide supplies did not exceed **EUR 100,000** in the previous year and are not expected to exceed it in the current year. New businesses apply the current-year expectation tests. It needs its home state’s EX identifier authorising the Lithuanian exemption and applies it from the date notified by that state (art. 71(2-1)); merely applying is insufficient.
- **Buyers of goods from other EU states.** A flat-rate farmer, a business whose activity gives no right to deduct VAT, or a legal person that is not a taxable person, if otherwise outside compulsory/voluntary ordinary registration, can use the art. 71-1(1) acquisition exception only if qualifying acquisitions, excluding the other state’s VAT, did not exceed **EUR 14,000** in the previous calendar year and are not expected to exceed it in the current year. The whole acquisition that crosses the limit is taxable (art. 71-1(3)), not only the excess. New vehicles and excise goods are excluded from that count but can carry separate tax obligations under art. 71-1(8); they are not generally tax-free.
- **Non-EU businesses.** A business established outside the EU, or with only a branch in some member state, that is required to register normally does so through its Lithuanian establishment, or if it has none, a fiscal agent. The fiscal-agent requirement has exceptions for qualifying mutual-assistance jurisdictions and the specified special schemes, which permit direct registration. Art. 71(3) also contains activity-based exceptions: establish the actual supply and registration gateway before applying the default (art. 71(1), (3)).
- **Counting the threshold.** Exclude consideration for the art. 71(2-2) non-deductible activities, disposals of business fixed assets, advances, and incidental immovable-property/financial transactions where the person does not normally conduct that business. Apply the separate aggregation rules above.
- **Not registering does not remove the tax.** A person who should have registered must still compute and pay the VAT (art. 71(4)).

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Standard rate | 21% | 2026 | https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 (art. 2(32), 19(1)) |
| Reduced rate: accommodation under tourism law; scheduled passenger transport and baggage; admission to arts and culture venues and events where art. 23 does not exempt it | 12% (9% until 31 Dec 2025) | 2026 | https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 (art. 19(3)); https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 |
| Reduced rate: qualifying reimbursed medicines, medical aids and special medical food, non-reimbursed prescription medicines subject to art. 19(5); disability aids and repair; qualifying books (conditions below) | 5% (books 9% until 31 Dec 2025) | 2026 | https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 (art. 19(4)) |
| Heating energy and hot water for homes; firewood for households | Not on any reduced rate in art. 19 from 1 Jan 2026, so 21% (9% until 31 Dec 2025) | 2026 | https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 |
| Small business scheme limit (domestic supplies) | EUR 45,000: previous year and current-year expectation | 2026 | https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 (art. 71(2)) |
| EU small business scheme: EU-wide limit | EUR 100,000 EU-wide: previous year and current-year expectation; EX identifier | 2026 | https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 (art. 71(2-1)) |
| Acquisitions from other EU states, registration threshold | EUR 14,000 acquisition exception: previous year and current-year expectation; specified persons only | 2026 | https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 (art. 71-1) |
| Quarterly returns allowed (not for individuals) | Income up to EUR 300,000 in the previous year, on request and subject to art. 84(7) | 2026 | https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 (art. 84(2)) |
| Representation: input VAT not deductible | 50% blocked for qualifying representation; an individual must satisfy the income-tax representation rule | 2026 | https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 (art. 62(2)(1)) |
| Electric M1 car: input VAT block does not apply | Value up to EUR 50,000 including VAT | 2026 | https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 (art. 62(2)(3)) |
| Late payment interest | 0.027% a day from 1 Aug to 31 Oct 2026; 0.028% from 1 Nov 2026 | 2026 | https://www.vmi.lt/evmi/delspinigiai-baudos-ir-atleidimas-nuo-ju-96-100-str.-138-143-str.- |

## The taxable base

- **What is taxed.** Supplies of goods and services in Lithuania for consideration in an economic activity, qualifying acquisitions of goods from other member states and imports are distinct VAT subjects (PVMĮ art. 3; registration/acquisition gateways above). This Guide does not determine a specific chapter IV/V exemption, import exemption or chapter VI zero-rate entitlement. No output-VAT conclusion or blanket denial of input VAT follows from an unclassified transaction; establish its actual treatment before using the regular method.
- **Which rate.** 21% unless art. 19 names a lower rate. The 12% list in art. 19(3) has three items only: accommodation provided under tourism law, passenger transport on regular routes set by the Ministry of Transport or municipalities (with baggage), and admission to arts and culture venues and events where art. 23 does not exempt it. Ordinary restaurant and catering supplies are at 21%; the historical restaurant 9% period ending 31 December 2023 does not authorise a reduced rate in 2026.
- **Books.** The 5% rate covers printed and electronic books and non-periodical information publications, including textbooks, maps and sheet music, but not calendars or notebooks, and not publications more than 4/5 advertising or mainly music or video (art. 19(4)(4)).
- **Medicines, disability aids and periodicals.** The medical 5% branch requires the statutory reimbursement/prescription conditions; disability aids and their repair must actually qualify. No periodical-rate determination is supplied here: the retained exclusion fragment does not establish the complete positive category or entitlement.
- **Input VAT.** Apply art. 57 eligibility and art. 58 qualifying use; taxable/zero-rated activity does not remove the specific blocks. Keep the required invoices and reverse-charge declarations under art. 64. Mixed use requires direct allocation where possible before apportioning shared inputs (art. 59).
- **Blocked input VAT (art. 62(2)).**
  - Representation: deduct no more than 50% where the expense qualifies as representation for corporate profit tax; for an individual, apply the corresponding income-tax qualification. The VAT rule is not reduced again by the income-tax 2% turnover cap. Do not assume a meal automatically qualifies; mixed-use limitations still apply.
  - Passenger cars for up to 8 passengers plus the driver, and off-road vehicles, and their hire: not deductible unless the car is resold, leased out or used for paid passenger transport. M1 electric cars worth up to EUR 50,000 including VAT, and special-purpose vehicles, are not blocked.
  - Taxi-type passenger transport in such cars: not deductible unless the buyer acts as an undisclosed agent.
- **Small business scheme.** Under the domestic scheme no VAT is charged on qualifying domestic supplies and ordinary input VAT is not deductible. The separate art. 58(2) new-transport-to-another-member-state exception prevents treating that as an absolute rule for every transaction. When domestic supplies pass EUR 45,000, VAT is charged from the month the limit was passed, on the supplies by which it was passed (art. 71(2)).
- **Annual adjustment.** Where the deduction must be adjusted after the year end (chapter VIII), an annual VAT return is due by 1 October of the next year (art. 87(1)).

## Deadlines and filing

- **Registration.** Apply to VMI electronically through My VMI (art. 76). Where registration is compulsory, apply without delay once the obligation arises; VMI normally decides within 3 working days of receiving the application, but if additional documents/data are needed, the 3-working-day decision period runs from the working day after all supplementary/corrected material is received (VMI answer KM0738). Registration takes effect on the date in the decision. PVMĮ sets no fixed number of days. A voluntary applicant applies at least 3 working days before the date from which it wants to be registered (VMI). VAT is due from the month the EUR 45,000 limit was passed, whether or not registration is complete (art. 71(2) and (4)).
- **Tax period (art. 84).**
  - Default: the calendar month.
  - Quarter: on request, for a VAT payer (other than an individual) whose income from economic activity was not above EUR 300,000 last year, or a new payer expecting to stay under it. A change back is possible only after the quarter ends.
  - Half-year: normally for individuals unless they request monthly periods; a voluntary change operates from the next half-year.
  - **Mandatory monthly exception (art. 84(7)).** The quarter/half-year/other-period provisions in art. 84(2)–(6) do not apply to payers acquiring goods from other member states or services supplied by another member state’s VAT payer for which the buyer owes art. 95(2) VAT, or to domestic SVS payers. Confirm the actual supplier status and effective period change; being an individual alone is insufficient.
- **Return: FR0600.** Due by the **25th** of the month after a monthly period, or by the 25th of the first month after a quarter or half-year (art. 85(1), (1-1) and (2)). VMI sets the form (art. 86). VMI's i.SAF service prepares a draft FR0600 from invoice data.
- **Payment.** Ordinary period VAT is due by the same date as the return (art. 90(1)); a non-working deadline moves to the following working day. Special schemes have their own rules.
- **i.SAF invoice data.** VAT payers send the data from their issued and received invoice registers to VMI (art. 78; VMI Order VA-55). Companies send it **every month by the 20th** of the next month, even if their VAT period is a quarter. Individuals send it on their return period: by the 20th of the next month, or by the 20th of the first month of the next half-year. Payers on the small business scheme do not send it (VMI).
- **EU sales list: FR0564.** Payers supplying goods to other member states, or general-rule B2B services whose place of supply is another member state, file a report by the **25th** of the next month, every month (art. 88-1), excluding services exempt from VAT or taxed at 0% in that destination state. Small business scheme payers file it for qualifying services subject to the same exclusion.
- **Small business scheme payers** registered for VAT use **PVM101**, not an ordinary FR0600, for a month in which VAT became payable and/or qualifying general-rule B2B services were supplied in another member state. File through EDS and pay by the following month’s 25th; the domestic SVS return has no ordinary input-VAT deduction field (art. 85(7), current VMI commentary).

## Penalties and interest

- **Late payment interest (delspinigiai).** For ordinary declared tax within MAĮ art. 96(1)(1), interest starts on the day after its due date under art. 97(1). No audit-specific interest start, duration or amount is supplied; the ordinary next-day rule must not be transplanted to that different calculation. The Minister sets a non-negative rate by reference to the previous quarter’s last working-day secondary-market yield on the government security nearest a 12-month maturity, plus 7 percentage points. The last ministerial rate continues if no replacement is set (MAĮ art. 99). The dated rate was **0.027% a day from 1 August through 31 October 2026** and is **0.028% a day from 1 November 2026** (VMI KM2633 and Finance Ministry rate table). Do not apply a November rate retrospectively to August–October, or assume a future quarter’s rate.
- **Fine on understated VAT.** VAT found understated in a tax audit, or a lower rate wrongly applied, carries a fine of **20% to 100%** of the shortfall (MAĮ art. 139(1)). VMI starts from the midpoint and adjusts for mitigating and aggravating circumstances (art. 140). The art. 139(3) repeat rule doubles the calculated fine only where a fine for violating the same tax law was already imposed within the art. 68(4) limitation-period condition; it is not a doubling of every late-payment charge. Special tax-law provisions and the budget-institution/Bank of Lithuania exception must also be checked.
- **Voluntary correction.** The art. 139(1)/(3) fines do not apply if the missing/corrected return is submitted before the audit order is issued (MAĮ art. 139(4)); this is not immunity from every separate administrative offence.
- **Relief.** For fine relief under MAĮ art. 141, establish a statutory ground and payment/offset/collection or formal deferral/instalment of the related tax; the competent administrator/dispute body decides, and refusal may be appealed. Interest relief is a separate art. 100 assessment. Its gateway includes a special tax-law provision or an art. 141(1) ground; it does not automatically incorporate the art. 141(2) principal-payment condition. The distinct economic/social recovery ground is for individuals only. The competent administrator/dispute body decides, and refusal may be appealed; an actual relief entitlement must still be established.
- **Not registering.** The VAT is still due from the month the limit was passed (PVMĮ art. 71(2)), with late payment interest from its due date.

## Cross-border points

- **Services from foreign suppliers (reverse charge).** A taxable buyer in Lithuania accounts for VAT on general-rule B2B services from a supplier not established here, subject to art. 95(1): the supply must be Lithuanian-taxable, neither exempt nor zero-rated, and the supplier must not apply SVS in Lithuania (art. 95(2)). The buyer declares the output VAT and, if entitled, deducts it on the same return.
- **Goods from foreign suppliers.** A VAT-registered buyer (including one on the small business scheme) accounts for VAT on gas, electricity, heat and cooling, and on goods installed or assembled in Lithuania, supplied by a supplier not established here (art. 95(3)).
- **Domestic reverse charge (art. 96).** The buyer, if a VAT payer, accounts for the VAT on: construction work as defined in the Construction Law supplied to a taxable VAT-paying customer for its economic activity; assets received as a capital contribution or on a reorganisation; transfers of major building improvements. The buyer shows the VAT as payable and deducts it only under the normal eligibility rules (art. 96(3)). No outcome is supplied for the additional Government-list cases; do not extend these quoted branches to scrap metal, electronics or another unclassified transaction.
- **Intra-EU supplies of goods.** FR0564 reporting has its separate quoted rule above. This Guide supplies no zero-rate entitlement: removal and buyer-registration evidence under art. 56 alone do not establish all the eligibility conditions.
- **Acquisitions from other EU states.** Taxed in Lithuania. Apply the specified-person, prior-year/current-expectation EUR 14,000 exception and whole-crossing-acquisition rule above; it is not a universal allowance for every non-registered buyer (art. 71-1).
- **Non-EU businesses.** Apply the establishment/fiscal-agent default and direct-registration/activity exceptions above (art. 71(3)); do not assume every foreign supply needs an agent.
- **EU small business scheme.** The incoming Lithuanian scheme has the quoted conditions above. No exemption or reporting outcome is supplied for a Lithuanian business seeking another state’s scheme; incoming EX conditions cannot determine that separate route.
- **One-stop shop (OSS) and import one-stop shop.** No OSS/IOSS entitlement, distance-sales threshold, return, payment or registration method is supplied. The ordinary FR0600 rules must not be used as that special-scheme method.

## Worked examples

### Example 1: a hotel company's monthly return for October 2026

A UAB runs a hotel and is a monthly VAT payer. In October 2026 it sells EUR 80,000 of room nights and EUR 20,000 of restaurant meals, both net of VAT. It has EUR 6,000 of deductible input VAT on purchases. It also paid EUR 400 of VAT on a client dinner that counts as a representation cost for profit tax.

The original client facts do not themselves establish every invoice or deduction requirement. **If** the room supply qualifies under tourism law, the representation cost meets the stated profit-tax qualification, the purchase evidence and deduction/declaration requirements are satisfied and these purchases are fully used in eligible taxable activity, **then** the following worksheet applies. Otherwise it supplies no actual deduction or return liability. These are premises, not additional client facts.

1. Qualifying rooms on those premises: 12% (art. 19(3)(1)). 80,000 x 12% = EUR 9,600. In 2025 this would have been 9%.
2. Restaurant meals are not on any reduced list: 21%. 20,000 x 21% = EUR 4,200.
3. Output VAT: 9,600 + 4,200 = EUR 13,800.
4. Representation: half the VAT is blocked (art. 62(2)(1)), so EUR 200 is deductible.
5. Input VAT: 6,000 + 200 = EUR 6,200.
6. Conditional VAT-payable worksheet: 13,800 - 6,200 = EUR 7,600. The FR0600 and payment are due by 25 November 2026 (art. 85(1), 90(1)). The i.SAF invoice data for October is due by 20 November 2026.

```oa-check
name: Hotel UAB, October 2026 return with the 12% rate and representation
inputs:
  accommodation_sales: 80000
  restaurant_sales: 20000
  input_vat: 6000
  representation_vat: 400
steps:
  - vat_accommodation: accommodation_sales * 12 / 100
  - vat_restaurant: restaurant_sales * 21 / 100
  - output_vat: vat_accommodation + vat_restaurant
  - representation_deductible: representation_vat * 50 / 100
  - total_input: input_vat + representation_deductible
  - vat_payable: output_vat - total_input
expected:
  vat_accommodation: 9600
  vat_restaurant: 4200
  output_vat: 13800
  representation_deductible: 200
  total_input: 6200
  vat_payable: 7600
```

### Example 2: a freelancer passes EUR 45,000 in September 2026

**The entire scenario and worksheet are conditional:** if actual SVS eligibility through crossing is independently established, including the applicable current-year expectation and aggregation conditions, and the documentary/service premises below are met, then the following arithmetic illustrates that scenario. No forecast, control or other eligibility fact is supplied. In particular, this Guide does not determine an actual September VAT start or client filing result.

An individual designer in Lithuania had supplies of EUR 38,000 in 2025. The original scenario assumed she started 2026 on the small business scheme; that is an unproved scenario premise, not a result established by that prior-year amount alone. By the end of August 2026 her supplies were EUR 41,000. In September she invoices a Lithuanian client EUR 7,000, taking her to EUR 48,000; the contract says the price is net of VAT and the client pays any VAT on top. She registers. From October to December she invoices Lithuanian clients EUR 12,000, net of VAT. In October she also buys EUR 2,000 of design software services from a supplier in Ireland, used fully for her taxable work.

1. On those premises, her supplies pass EUR 45,000 in September. VAT is illustrated from September, on the supplies by which the limit was passed: the whole September invoice of EUR 7,000 (art. 71(2)). She must apply to register without delay (VMI answer KM0738). 7,000 x 21% = EUR 1,470.
2. October to December sales: 12,000 x 21% = EUR 2,520.
3. The Irish service: **conditional worksheet** assuming art. 95(1)–(2) applies, the supplier does not use Lithuanian SVS, and the invoice/declaration conditions for full taxable-use deduction are met. Output 2,000 x 21% = EUR 420; the matching deductible input is EUR 420. Those legal and documentary facts must be established, not inferred merely from the supplier’s Irish address.
4. Total output VAT across these transactions (not necessarily one return): 1,470 + 2,520 + 420 = EUR 4,410. Input VAT: EUR 420.
5. Hypothetical aggregate net VAT on those assumptions: EUR 3,990. This is not a determination that the original client has a EUR 420 deduction, EUR 3,990 payable balance, assigned return or filing date.
6. **No client-specific period, return or filing output is supplied.** Art. 84(7) excludes the half-year rule on its actual EU VAT-payer service/reverse-charge conditions. Supplier status, effective period assignment and the October/November/December allocation of the unchanged EUR 12,000 are absent. Obtain those records; do not put EUR 3,990 into one return or select a form/date from this worksheet. The original **25 January 2027** return/payment and **20 January 2027** i.SAF dates survive only as rejected historical assumptions, not conditional filing instructions. The ordinary period rules above remain separate.

```oa-check
name: Freelancer crosses EUR 45,000 in September 2026 with a reverse charge service
inputs:
  sales_to_august: 41000
  september_invoice: 7000
  sales_oct_dec: 12000
  irish_service: 2000
  threshold: 45000
steps:
  - total_supplies: sales_to_august + september_invoice + sales_oct_dec
  - over_threshold_in_september: sales_to_august + september_invoice - threshold
  - vat_september: september_invoice * 21 / 100
  - vat_oct_dec: sales_oct_dec * 21 / 100
  - reverse_charge_output: irish_service * 21 / 100
  - reverse_charge_input: reverse_charge_output
  - output_vat: vat_september + vat_oct_dec + reverse_charge_output
  - vat_payable: output_vat - reverse_charge_input
expected:
  total_supplies: 60000
  over_threshold_in_september: 3000
  vat_september: 1470
  vat_oct_dec: 2520
  reverse_charge_output: 420
  output_vat: 4410
  vat_payable: 3990
```

## Historical scenarios and remaining filing detail

These are the original recorded fact patterns and historical labels, not validated tax classifications. Their old automatic exemptions, blocked-input labels, form boxes, foreign VAT conclusions and refund outcomes are withdrawn. Preserve and inspect the actual invoices and activity/transaction facts; this table supplies no missing fact or filing result. Use only a separately proved regular rule above when its premises are established.

| Earlier scenario (original historical label; no current classification) | Original financial facts / tax subject retained |
|---|---|
| EC1 -- EU hotel / restaurant / taxi booked abroad | PVM-registered client pays for hotel in Poland. Invoice shows Polish VAT at 8%. |
| EC2 -- Subscription software from non-EU provider (e.g., AWS, Google Cloud) | Monthly charge from US company, no VAT shown on invoice. |
| EC3 -- Passenger car purchase (fully blocked) | PVM-registered client purchases a car for EUR 25,000 + PVM EUR 5,250 (21%) for mixed business/private use. |
| EC4 -- Passenger car for taxi business (exception) | Licensed taxi operator purchases vehicle for EUR 20,000 + PVM EUR 4,200 (21%), used exclusively for passenger transport. |
| EC5 -- Entertainment expense (fully blocked) | PVM-registered client hosts entertainment event for clients, EUR 1,000 gross, PVM EUR 174 (21%), net EUR 826. |
| EC6 -- Construction services (domestic reverse charge) | Lithuanian construction company provides renovation services to another LT PVM-registered business, EUR 50,000. |
| EC7 -- Scrap metal purchase (domestic reverse charge) | PVM-registered client purchases scrap metal from another Lithuanian company, EUR 5,000, invoice shows 0% PVM. |
| EC8 -- Credit notes received | Client receives a credit note from a Lithuanian supplier for returned goods. |
| EC9 -- i.SAF / FR0600 reconciliation mismatch | VMI system flags discrepancy between FR0600 totals and i.SAF invoice-level data. |
| EC10 -- EU B2B service supply | PVM-registered client provides IT consulting to German company at 0%. |
| EC11 -- Small business scheme client purchasing from EU | Small business (under EUR 45,000, not PVM-registered) purchases goods from EU supplier exceeding EUR 14,000 cumulative in calendar year. |
| EC12 -- Deferred import PVM | Client is approved for deferred import PVM scheme. Imports goods from China, customs value EUR 20,000. |
| EC13 -- Accommodation sale at 12% (from 2026) | Lithuanian hotel charges guest EUR 112 gross, PVM EUR 12 (12%), net EUR 100. |
| EC14 -- Transport waybill (i.VAZ) requirement | Client transports goods within Lithuania valued at EUR 500. |
| Test 1 -- Standard domestic purchase, 21% PVM | Lithuanian supplier, office supplies, gross EUR 242, PVM EUR 42, net EUR 200, PVM-registered taxpayer. |
| Test 2 -- EU service, reverse charge | German supplier, consulting EUR 1,000, no VAT on invoice, PVM-registered taxpayer. |
| Test 3 -- Passenger car purchase (blocked) | PVM-registered client purchases car EUR 25,000 + PVM EUR 5,250 (21%), mixed use. |
| Test 4 -- Entertainment expense (blocked) | Lithuanian restaurant, client entertainment EUR 500 gross, PVM EUR 87 (21%), net EUR 413. |
| Test 5 -- EU B2B sale of goods | PVM-registered client sells goods to Latvian company EUR 5,000, 0% PVM, Latvian VAT number verified on VIES. |
| Test 6 -- Small business, purchase | Small business (under EUR 45,000, not PVM-registered) purchases supplies including PVM. |
| Test 7 -- Non-EU software, reverse charge | US supplier (Notion), EUR 20/month, no VAT, PVM-registered taxpayer. |
| Test 8 -- Accommodation sale at 12% (2026) | Lithuanian hotel (the client), room charge EUR 112 gross, PVM EUR 12 (12%), net EUR 100. |
| Test 9 -- Construction services, domestic reverse charge | PVM-registered client receives renovation services from Lithuanian construction company, EUR 30,000, invoice shows 0% PVM with "Atvirkstinis apmokestinimas" noted. |
| Test 10 -- Import of goods from USA | PVM-registered client imports machinery from USA, customs value EUR 15,000, import PVM assessed at customs EUR 3,150 (21%), SAD document obtained. |
| Test 11 -- Intra-EU acquisition of goods | PVM-registered client purchases raw materials from Polish supplier for EUR 8,000, invoice shows 0% VAT, valid VIES. |
| Test 12 -- EU hotel (local consumption exception) | PVM-registered client stays at hotel in Latvia, EUR 300 including Latvian PVN EUR 36 (12%). |
| Test 13 -- Taxi business, car purchase (exception) | Licensed taxi company (PVM-registered) purchases vehicle EUR 18,000 + PVM EUR 3,780 (21%), used exclusively for taxi services. |
| Supplier Example 1 - Non-EU SaaS reverse charge | `NOTION LABS INC ; DEBIT ; EUR 14.68` |
| Supplier Example 2 - EU service reverse charge (Google) | `GOOGLE IRELAND ; DEBIT ; EUR 850` |
| Supplier Example 3 - Representation expense | `RESTORANAS STIKLIAI ; DEBIT ; EUR 200` |
| Supplier Example 4 - Heating at reduced rate | `VILNIAUS ŠILUMOS TINKLAI ; DEBIT ; EUR 109` |
| Supplier Example 5 - EU B2B service sale | `STUDIO KREBS GMBH (DE) ; CREDIT ; EUR 3,500` |
| Supplier Example 6 - Motor vehicle | `UAB AUTOCENTRAS ; DEBIT ; car lease ; EUR 650` |

For the historical EUR 109 heating purchase, the old 9% calculation (EUR 100 net/EUR 9 VAT) is not a 2026 outcome: at a 21% VAT-inclusive price the arithmetic is EUR 90.08 net/EUR 18.92 VAT. For the hotel EUR 112 gross/EUR 100 net case, 12% still gives EUR 12, subject to the tourism-law qualification and tax point. Where EUR 1,000 gross and EUR 174 VAT/EUR 826 net, or EUR 500 gross and EUR 87 VAT/EUR 413 net, were rounded assumptions, exact 21% gross-price arithmetic gives EUR 173.55/EUR 826.45 and EUR 86.78/EUR 413.22; representation eligibility must be established separately. The Latvian hotel example’s EUR 300 gross and EUR 36 stated VAT are preserved facts, but they do not mathematically establish a 12% VAT-inclusive invoice; obtain the actual invoice rather than substituting a foreign rate or declaring the tax irrecoverable.

The earlier EU service-sale “zero rate” shortcut does not establish a Lithuanian zero-rated supply: determine the place of supply and reporting first. A supplier charging foreign VAT does not by itself settle whether Lithuanian reverse charge is due. A supplier/bank/utility name does not prove the actual transaction’s tax treatment, and neither an unknown country nor an unknown rate may be replaced with a domestic/21% default.

No execution method or output is supplied for the following original topics: complete FR0600 fields/derived box totals; i.SAF XML/API/data-field and i.MAS/i.APS modules; credit-note correction fields; VAT-number formats; voluntary-registration minimum duration and deregistration; domestic refund/offset eligibility or timing; full capital-goods/pro-rata rules; Intrastat arrivals/dispatches thresholds or dates; i.VAZ transport-waybill duties; specific exemptions; fuel/repair/parking/residential input treatment; and foreign VAT recovery. Reconcile source documents and retain any claimed prior credit, but do not file, reclaim, classify or calculate one of those outcomes from this Guide. The historical transport input of EUR 500 remains in EC14 without an i.VAZ conclusion. The Malta comparison and old Latvian/Estonian vehicle/recovery comparisons supply no tax answer for those countries.

The working-paper topic survives as a reconciliation instruction: obtain invoices, distinguish goods/services and economic/private use, reconcile output/reverse-charge VAT and eligible inputs to the assigned return and invoice registers, and retain prior credits. The earlier risk-score defaults (EUR 3,000 transaction, EUR 200 delta, 40% concentration, more than 4 defaults, EUR 5,000 net position), supplier-pattern guesses and spreadsheet column-H mapping are not statutory thresholds or filing authority.

## Ask the client first

1. What were your supplies in Lithuania in 2025, and in 2026 so far, month by month? Did you pass EUR 45,000, and in which month? Do you or your owners control other companies with the same kind of activity?
2. What do you sell, exactly? Accommodation, transport, culture admissions, books, medicines, heating or firewood each need a rate check against the 2026 art. 19 list.
3. Are you a company or an individual, what is your prior-year/forecast economic-activity income, and do EU goods/services or SVS trigger art. 84(7)? Confirm the assigned period and any effective change before choosing monthly, quarterly or half-yearly filing.
4. Do you buy services or goods from suppliers outside Lithuania, or construction work from Lithuanian contractors?
5. Do you supply goods or services to businesses in other EU states, or sell to consumers there?
6. Do you have client entertainment, passenger cars or mixed exempt and taxable activity?

## Sources

Recorded 24 October entries below are historical provenance, not fresh whole-source reads. The usable rules rely on the selected 28 November and 1 December VMI/Finance Ministry quotations. The private ledger retains the exact stopped statutory URLs and historical edition record; none is recovered or treated as a current source read here. This 3 December edit makes no new primary-source read claim.

| Source | URL | Read on |
|---|---|---|
| Read for the 2026 rate of each reduced-rate item: VMI, reduced 9% VAT rate page (marked "relevant until 2025-12-31") | https://www.vmi.lt/evmi/lengvatinis-9-proc.-pvm-tarifas-19-str.- | 2026-10-24 |
| Read for i.SAF data submission and correction: VMI page | https://www.vmi.lt/evmi/duomenu-teikimas-tikslinimas | 2026-10-24 |
| Read for answers KM0738 (when to apply for registration; decision within 3 working days) and KM3566 (registration when buying services from foreign platforms): VMI, VAT payers | https://www.vmi.lt/evmi/pvm-moketojai | 2026-10-24 |
| Read for VAT payer registration, deregistration and data changes: VMI page | https://www.vmi.lt/evmi/pvm-moketojo-registravimas-isregistravimas-duomenu-keitimas | 2026-10-24 |
| Read for answer KM2633 (0.027% a day from 1 August 2026): VMI, late payment interest | https://www.vmi.lt/evmi/delspinigiai-baudos-ir-atleidimas-nuo-ju-96-100-str.-138-143-str.- | 2026-10-24 |

| Source | URL | Read on |
|---|---|---|
| VMI VAT-law commentary, actual edition 25 November 2026: current paragraph text and selected filing/deduction commentary | https://www.vmi.lt/evmi/documents/20142/390965/PVM%C4%AE%2Bkomentaras%2B%28aktuali%2Bredakcija%2B2026-11-25%29.pdf/f6d2b91a-2a6b-19fe-8606-8a163daddb36?t=1795614042457 | 2026-11-28 (reused quoted overview scope); 2026-12-01 (additional selected paragraphs) |
| VMI current i.SAF and registration guidance: conditions and supplementary-data timing | https://www.vmi.lt/evmi/duomenu-teikimas-tikslinimas ; https://www.vmi.lt/evmi/pvm-moketojai ; https://www.vmi.lt/evmi/pvm-moketojo-registravimas-isregistravimas-duomenu-keitimas | 2026-12-01 |
| VMI MAĮ commentary, edition 24 November 2026: art. 139–141 selected fine/relief conditions | https://www.vmi.lt/evmi/documents/20142/1866649/MA%C4%AE%2Bkomentaras%2B2026-11-24.pdf/516e3e39-a70e-f3b4-4d28-de774f135258?t=1795587939069 | 2026-12-01 |
| Finance Ministry dated daily tax-interest table; VMI KM2633 current November rate | https://finmin.lrv.lt/lt/aktualus-valstybes-finansu-duomenys/palukanos-ir-delspinigiai/delspinigiai-uz-nesumoketa-arba-paveluotai-sumoketa-mokesti/ ; https://www.vmi.lt/evmi/delspinigiai-baudos-ir-atleidimas-nuo-ju-96-100-str.-138-143-str.- | 2026-12-01 |

Not yet confirmed: methods not supplied. No outcome is supplied for: the VAT treatment of a threshold-crossing price that cannot be increased; accommodation paid in 2025 but supplied in 2026; separate administrative/criminal form or registration fines; additional Government-list reverse charge; specific exemptions/export or intra-EU zero-rate entitlement; outbound foreign SME exemption/reporting; OSS/IOSS or distance sales; domestic/foreign refunds; the designer’s actual period transition, monthly allocation and filing; audit-specific interest; or 2027 rules/forms. The 2025/2026 timing question and original 2027 dates remain recorded topics, not a rate or calendar conclusion. The supported ordinary VAT method above does not decide any of these omitted outcomes.

> Contributed by OpenAccountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-03. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `lithuania-vat-return` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/lithuania-vat-return. If neither is available, confirm every figure against the official source pages cited above before relying on it.
