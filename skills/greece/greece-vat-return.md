---
name: greece-vat-return
description: >
  Greek VAT (ΦΠΑ) for 2026 under the VAT Code ratified by ν. 5144/2024, which replaced ν. 2859/2000.
  Covers who is a taxable person, the 24%, 13%, 6% and 4% rates and the 30% island reduction from
  1 January 2026, the EUR 10,000 small business exemption and the EU SME scheme (EUR 100,000 Union
  turnover), monthly and quarterly periodic returns, payment and the two-instalment option, input
  VAT and blocked costs, the reverse charge, intra-EU supplies and acquisitions, recapitulative
  statements, EU distance sales and OSS, refunds to foreign businesses, and explicit
  boundaries for penalties and filing procedures not established here. Trigger on "Greek VAT", "ΦΠΑ", "periodic VAT return Greece",
  "myAADE VAT", "Greek VAT rates 2026", "small business exemption Greece", "reverse charge Greece",
  "Greek island VAT". Out of scope: e-invoicing and myDATA transmission (greece-einvoice), company
  set-up (gr-company-formation), income tax (gr-income-tax), the country overview (gr-tax-overview),
  cross-border income (gr-cross-border). gr-vat-return points here.
version: 2.5
type: filing-howto
jurisdiction: GR
tax_year: 2026
last_updated: 2026-12-02
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: vat-gst
---

# Greece VAT (ΦΠΑ), 2026: rates, returns, reverse charge and penalty boundaries (v2.5)

Tax year: calendar 2026. Authority: AADE (Ανεξάρτητη Αρχή Δημοσίων Εσόδων). Law: the VAT Code (Κώδικας ΦΠΑ) ratified by ν. 5144/2024 (ΦΕΚ Α' 162/11.10.2024), read here in the Ministry of Finance administrative codification current to ν. 5313/2026 (in force to 18.9.2026). The old code, ν. 2859/2000, is repealed (VAT Code art. 71(5)); a reference to it in another law now means the matching article of the new code (art. 71(1)). Current fines, interest and their procedures are not determined here; see the boundary under Penalties and interest. Article numbers below are VAT Code articles unless marked TPC. Sub-points keep the Greek letters of the law (α, β, γ, δ, ε, στ, ζ, η, θ).

Load this skill with eu-vat-directive (EU rules) and vat-workflow-base (the return workflow).

## Who this applies to

- **Taxable persons.** Anyone who carries on an economic activity independently, wherever established, is a taxable person (arts. 3 and 4). Tax is charged on supplies of goods and services in Greece for consideration, intra-EU acquisitions and imports (art. 2).
- **Who pays.** Normally the supplier established in Greece (art. 40(1)(α)). The qualifying recipient pays instead in the reverse-charge cases under "Cross-border points". Article 45(1)-(2) also covers listed scrap supplied to another taxable person and intended for recycling; it is not a blanket rule for every scrap sale.
- **Registration.** The VAT number is the ordinary Greek tax number (ΑΦΜ) issued under the TPC (art. 41(2)). For intra-EU services it is used with the prefix EL (art. 41(5)(α), (6)(α)).
- **Out (small businesses).** A business with its business seat in Greece can opt for exemption if its Greek turnover in the previous and the current year does not exceed EUR 10,000 (art. 44α(1)). It then charges no VAT, writes "χωρίς φόρο προστιθέμενης αξίας-απαλλαγή μικρών επιχειρήσεων" on its invoices, and cannot deduct input VAT (art. 44α(8)). The exemption is not available to farmers in the special scheme, for new means of transport, or for occasional property supplies (art. 44α(2)). It may leave the exemption voluntarily during the year and rejoin in the next year, subject again to the eligibility conditions (art. 44α(4), 44δ).
- **EU SME scheme.** From 1 January 2025 a business with its business seat in another member state can use the Greek exemption if its Greek turnover is not over EUR 10,000 and its Union turnover is not over EUR 100,000, in the current and previous year, after notifying its home state and getting an "EX" number (art. 44β(1)). For its qualifying exempt SME transactions, it needs no Greek VAT number and files no Greek VAT returns (art. 44ε(1)); failure to comply with home-state quarterly reporting triggers Greek registration and return obligations under art. 44ε(2). A Greek business can use the same scheme in other member states through AADE (arts. 44γ, 44στ).
- **Out (exempt only).** A person making only exempt supplies without deduction files no return (art. 41(3)(β)), except for periods in which it makes intra-EU acquisitions or receives reverse-charge supplies (art. 43(8)).
- **Not covered in this skill.** Farmers' flat-rate scheme (arts. 48-49), travel agents (art. 50), margin schemes (arts. 52-53), investment gold (art. 54), the lump-sum scheme (art. 47), property supplies under art. 8. Refer these.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Standard rate | 24% | 2026 | VAT Code art. 26(1): https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| Reduced rate, goods and services in Annex III | 13% (for example hotel stays, passenger transport, restaurants and cafés within Annex III B.9, excluding entertainment centres and the listed drinks, water supply) | 2026 | art. 26(1) and Annex III: https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| Lower rate where Annex III says so | 6% (for example the specified books, human-use medicines, electricity/gas and theatre/cinema tickets, subject to the specific exceptions in art. 26(1)) | 2026 | art. 26(1) and Annex III: https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| Additional Annex III rate | 4% (contract works exclusively intended to overcome or remove architectural barriers limiting disabled people’s mobility in the buildings specified in Annex III B.14) | 2026 | art. 26(1) and Annex III: https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| Island reduction, automatic | Rates cut by 30% on the islands of the North Aegean Region, Samothrace and the Dodecanese with a population of up to 20,000 at the latest census: 24% to 17%, 13% to 9%, 6% to 4%, 4% to 3% | From 1.1.2026 (ν. 5246/2025 arts. 11 and 47(5)) | art. 26(4A), (5), (6): https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf; ν. 5246/2025 (ΦΕΚ Α' 198/11.11.2025): https://www.aade.gr/sites/default/files/2025-11/%CE%91%CE%A0%CE%9F%CE%A3%CE%A0%CE%91%CE%A3%CE%9C%CE%91%20%CE%A6%CE%95%CE%9A%20%CE%91%20198_2025%20%CE%9D%205246_2025.pdf |
| Island reduction, by ministerial decision | Article 26(4) permits a 30% reduction for Lesvos, Kos, Samos and Chios, subject to the actual ministerial decision, certified operation of the specified reception centre/structure and transaction conditions. This Guide does not determine whether the required decision/certification is currently operative; do not infer an automatic reduction on those islands | 2026 framework | VAT Code art. 26(4): https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| Individual island lookup | Apply the statutory regional/latest-census test or the separate decision/certification route. The earlier circular-annex list is not certified here; no island-specific eligibility outcome is supplied | 2026 | art. 26(4), (4A): https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| Island reduction does not apply | Tobacco products and means of transport | 2026 | art. 26(4B): https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| Small business exemption, Greek turnover | EUR 10,000 (previous and current year) | From 1.1.2025 | art. 44α(1): https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| EU SME scheme, Union turnover | EUR 100,000 (previous and current year) | From 1.1.2025 | arts. 44β(1), 44δ(2): https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| EU distance sales and e-services threshold | EUR 10,000 a year, all member states together | 2026 | art. 19(1): https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| Net VAT payable carried forward instead of paid | Up to EUR 30 | 2026 | art. 43(6): https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| Two interest-free instalments allowed | Tax due over EUR 100 on a return filed on time | 2026 | art. 43(6): https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |
| Partial-exemption annual de-minimis amount allocated to non-creditable transactions | Up to EUR 30 a year | 2026 | art. 36(8): https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf |

The item examples do not replace the actual Annex III classification and conditions. Annex III C applies the normal rate to goods/services outside the Annex or whose inclusion is doubtful.

Rounding on islands: the reduced rate is rounded to the nearest whole number, with 0.5 rounded up (art. 26(6)). So 6% x 0.7 = 4.2% gives 4%, and 4% x 0.7 = 2.8% gives 3%. The reduction covers goods that, when the tax becomes chargeable, (βα) are on those islands and are supplied by a taxable person established there, (ββ) are sold from anywhere in Greece to a taxable person or a non-taxable legal person established there, (βγ) are acquired from another member state by such a person established there, or (βδ) are imported into those islands (art. 26(4)(β), applied to the art. 26(4A) islands by art. 26(4A)). It also covers services physically performed there by a business established there (art. 26(5)). Establishment must be established for the actual transaction; this Guide does not treat an island branch address alone as sufficient. A private consumer does not meet the taxable-person/non-taxable-legal-person buyer condition of the mainland-to-island route in art. 26(4)(ββ); check the other statutory routes rather than infer a reduction from the destination alone.

Earlier island lookup names, retained as inputs rather than an eligibility list: Agathonisi, Agios Efstratios, Astypalaia, Ikaria, Kalymnos, Karpathos, Kasos, Kos, Leipsoi, Leros, Lesvos, Limnos, Megisti, Nisyros, Oinousses, Patmos, Samothrace, Samos, Symi, Tilos, Fournoi, Chalki, Chios, Psara and Rhodes. The earlier assertion that Rhodes was excluded is not a determination here.

## The taxable base

- **Base.** For the ordinary consideration-based transaction, use the consideration without VAT under art. 24(1), (4)-(5); this does not determine the special valuation rules for other transactions. The rate is the one in force when the tax becomes chargeable (art. 26(2)).
- **Input VAT.** Deductible on costs used for taxable supplies and for exempt supplies with credit, such as exports and intra-EU supplies (art. 35). The business must have registered its start of activity and hold a valid invoice (art. 37(1)).
- **Blocked costs (art. 35(4)).** No deduction for: tobacco; alcohol intended for non-taxable transactions; receptions, entertainment and hospitality; housing, food, drink, travel and entertainment for staff or representatives; private passenger cars up to 9 seats, motorcycles, private leisure boats and aircraft, and their fuel, repair, maintenance, hire and running costs. The transport-means block does not apply where those means are intended for sale, hire or paid passenger transport.
- **Partial exemption (art. 36).** Common input VAT is deducted at the ratio of taxable (with credit) turnover to total turnover. Subsidies not in the taxable base go in the denominator. The percentage is rounded up to the next whole number (art. 36(2)). Sales of fixed assets and incidental property and financial transactions are left out (art. 36(3)). The ratio for the year is used for the final figure for that year and provisionally for the next year's returns (art. 36(4)).
- **Capital goods.** Article 38(2) provides a five-year adjustment from the year of use, one fifth each year according to changes in deduction entitlement. The opted-taxable leased-property branch has a ten-year period/one tenth; it is not a blanket ten-year rule for all assets. Apply the actual disposal/cessation, non-use and investment-asset conditions in art. 38(3)-(5); no adjustment outcome is inferred without those facts.
- **Leaving or joining the exemption (art. 44α(5)-(7)).** On moving into the normal regime, VAT on stock held the day before is deducted; on moving into the exemption, VAT deducted on stock is repaid. Capital goods still inside the adjustment period are adjusted too. A stock declaration is filed within 2 months of the change. The deduction is claimed on the return for the period in which the stock declaration is filed.

## Deadlines and filing

- **Tax period.** Article 43(1) supplies the base monthly rule for double-entry businesses, but its single-entry quarterly text must not be used without the modifying decisions. The original A.1049/2025 source returned HTTP 403, and this Guide does not provide a usable start-cohort or election method. Establish the actual applicable period from the accepted AADE record/decision before using a monthly or quarterly timetable. Do not infer quarterly filing from single-entry books alone. No cohort cut-off, election window or lock-in period is determined here.
- **Return deadline (art. 43(4)).** The last working day for public services of the month after the period ends. A return is filed for each applicable period under art. 43(1), subject to the exemption and declared dormancy/suspension rules (art. 43(3), (8)). On permanent cessation with relocation of the business activity outside Greece, returns and tax are due at cessation; AADE may request an additional guarantee (art. 43(4)).
- **Payment (art. 43(6)).** Net VAT over EUR 30 is paid by the same day as the return is due. Up to EUR 30 is carried to the next period. A negative balance is carried forward or refunded under art. 39.
- **Two instalments (art. 43(6)).** If the tax due is over EUR 100 and the return is on time, the business may pay in two equal interest-free instalments; the second is due by the last working day of the month after the return is filed.
- **2026 return dates (computed from art. 43(4)).** June 2026 return: Friday 31 July 2026. Q3 2026 return: Friday 30 October 2026 (31 October is a Saturday). December 2026 and Q4 2026 returns: Friday 29 January 2027 (31 January is a Sunday). Check AADE for any extension (art. 43(12)(β)).
- **Annual-filing boundary.** This Guide determines the quoted periodic-return method and relevant input-tax adjustment rules; it makes no blanket determination that every annual filing obligation is absent. The special-scheme return in art. 43(2) is outside the ordinary method.
- **Recapitulative statements (art. 41(4)-(7)).** Filed for intra-EU supplies of goods, intra-EU acquisitions, B2B services supplied to EU customers under the general rule, and B2B services received from EU suppliers. Each transaction goes into the period in which the tax becomes chargeable. Intrastat is filed monthly (art. 41(4)(γ)).
- **Invoices and books.** Article 41(3)(α) supplies the ordinary Greek accounting-record/invoice duty and its exception for a person established in another member state without a Greek establishment. For myDATA and e-invoicing, load `greece-einvoice`. This Guide supplies no independent mandate date, revenue cohort, channel or invoice penalty.
- **Electronic filing and payment procedure.** Article 41(14) permits electronic-file submission and delegates mandatory format/procedure to a decision; it does not by itself establish the current myAADE/TAXISnet workflow. Obtain the actual AADE filing/payment instructions and retain the accepted return and payment records. This Guide supplies no portal-button sequence or payment reference.


## Penalties and interest

This Guide does not determine a current fine or interest amount. Its original late/missing tax-due return, nil return, non-filing, late amendment, inaccurate return, unregistered activity and non-issued e-invoice penalty topics remain boundaries for separate verified procedure/assessment analysis. No fixed amount, percentage, repeat-offence outcome, amended-return exemption or current interest computation is supplied here. The original late-OSS penalty question also remains unresolved. Do not use the former figures as a default; use the actual applicable assessment and legal basis.

## Cross-border points

- **B2B services received from abroad.** Where the place of supply is Greece under the general rule (art. 18(2)(α)) and the supplier is not established in Greece, the Greek business customer pays the VAT (art. 40(1)(στ)). It declares output VAT and, if it has full deduction, the same amount as input VAT. For the qualifying EU-supplier services it files a recapitulative statement; the obligation does not apply to services exempt in Greece (art. 41(6)). Determine whether the general place-of-supply rule actually applies before using this method. A Greek fixed establishment of the supplier that does not intervene in the transaction is treated under art. 40(2).
- **Goods from non-established suppliers.** The qualifying taxable customer pays on triangular onward supplies only with the art. 20(3)/40(1)(ε)(εα) conditions, including the required invoice statement and VAT numbers. Article 40(1)(ε)(εβ) also covers supplies located in Greece under art. 17(3), whose own energy/network/reseller-or-consumption conditions must be established.
- **Intra-EU acquisitions.** Taxed in Greece; the acquirer pays (arts. 14 and 40(1)(θ)). Same self-assessment as above.
- **Intra-EU supplies of goods.** For the ordinary art. 33(1)(α) route, actual movement to another member state, the qualifying recipient and its notified other-state VAT number are required. The recap must be correct, subject to the properly justified omission rule in art. 33(2). The art. 14(2), margin-scheme and SME exclusions must also be checked; no exemption is inferred just from the buyer’s address. Input credit follows art. 35(2)(γ); reporting follows art. 41(4).
- **B2B services supplied to EU customers.** Place of supply is the customer's state under art. 18(2)(α); invoice without Greek VAT under that general rule and list on the recapitulative statement where art. 41(5) applies; that reporting obligation excludes services exempt in the recipient state.
- **Exports.** Qualifying goods exported outside the EU by the supplier/agent, or under the non-established-buyer conditions and exceptions in art. 29(1)(α)-(β), are exempt; credit follows art. 35(2)(γ). The traveller/refund sub-route is not determined by this ordinary summary.
- **Distance sales and e-services to EU consumers.** The EUR 10,000 combined VAT-exclusive current/previous-year threshold in art. 19 requires the supplier to be established/resident in Greece and not also another member state, with the specified cross-border B2C transactions. A destination-tax election can apply below the threshold and binds for at least two calendar years. Above the threshold, the destination rules apply from the crossing point. An applicable OSS scheme may be used subject to its population and registration conditions; OSS is not automatically mandatory. Articles 56, 57 and 58 cover distinct non-Union, Union and import schemes; no unverified registration, return deadline or penalty outcome is supplied here.
- **Non-established businesses.** For a person not permanently established in Greece or another member state who is itself liable for Greek VAT, art. 41(3)(δ) requires a representative before the taxable activity, subject to the applicable art. 40 exceptions, including the specified import-suspension route. An EU business without a Greek establishment may appoint one (art. 41(3)(ε)); determine the actual liable person and exception before requiring a representative.
- **Refunds to foreign businesses (art. 39(2)-(8)).** An EU business with no Greek establishment and no Greek supplies (other than listed exceptions) claims Greek VAT back through its home state's electronic portal, subject to eligible use, home-state deduction entitlement and the art. 39(3)-(4) exclusions. A claim normally covers 3 months to 1 calendar year, with an exception for the remainder of a calendar year (art. 39(5), (6)). A non-EU claim also needs the same applicable conditions and reciprocity, and is submitted to the competent Greek authority (art. 39(8)). The actual claimant facts and procedural deadlines must be established separately.
- **Imports.** VAT is collected by customs; the rate is the domestic rate for the same goods (arts. 26(3), 67).

## Worked examples

The original arithmetic and financial inputs are preserved. Apply the illustrated VAT classifications only after establishing the actual place of supply, VAT-exclusive price basis, credit entitlement and applicable period; these examples are not actual filing determinations.

### Example 1: Athens company, monthly return for June 2026

An ΙΚΕ in Athens keeps double-entry books, so it files monthly. In June 2026 it sells goods for EUR 40,000 at 24% and food products for EUR 10,000 at 13%. It buys goods for EUR 5,000 from a German supplier who invoices it without VAT (an intra-EU acquisition). Its Greek purchase invoices carry EUR 6,000 of VAT, all on costs for taxable sales. It also paid EUR 300 of VAT on a client dinner.

Output VAT: 40,000 x 24% = 9,600 and 10,000 x 13% = 1,300. The acquisition is self-assessed at 24%: 5,000 x 24% = 1,200 output and 1,200 input. The dinner VAT is blocked (art. 35(4)(γ)) and is left out. Total output is 12,100; deductible input is 6,000 + 1,200 = 7,200; net payable is 4,900. The return and payment are due by Friday 31 July 2026. If the return is filed on time in July and the tax is over EUR 100, the company may pay 2,450 by 31 July and 2,450 by Monday 31 August 2026. The acquisition also goes on the recapitulative statement. An actual Intrastat filing obligation is not determined from this case’s EUR 5,000 acquisition alone; establish the applicable statistical-filing requirements separately.

```oa-check
name: Athens company, June 2026 monthly VAT return
inputs:
  sales_24: 40000
  sales_13: 10000
  eu_acquisition: 5000
  domestic_input_vat: 6000
steps:
  - output_24: pct(sales_24, 24)
  - output_13: pct(sales_13, 13)
  - acquisition_vat: pct(eu_acquisition, 24)
  - total_output: output_24 + output_13 + acquisition_vat
  - total_input: domestic_input_vat + acquisition_vat
  - net_payable: total_output - total_input
  - each_instalment: net_payable / 2
expected:
  output_24: 9600
  output_13: 1300
  acquisition_vat: 1200
  total_output: 12100
  total_input: 7200
  net_payable: 4900
  each_instalment: 2450
```

### Example 2: sole trader crosses the EUR 10,000 small business limit in September 2026

A graphic designer in Thessaloniki keeps single-entry books and uses the small business exemption. The earlier illustration assumed a start by 31 December 2023 and no monthly election under A.1049/2025 art. 3; these were not supplied client facts, and the legal cohort/election method is not established here. Preserve them as earlier scenario assumptions, not a filing determination. The quarter-labelled amounts below are unchanged arithmetic working papers: establish the actual applicable AADE period before using any quarterly return or deadline. Her 2025 turnover was EUR 8,000. From 1 January to 19 September 2026 she invoices EUR 9,400. On 20 September 2026 she issues an invoice for EUR 1,500. In Q4 2026 she invoices a further EUR 3,000 and pays EUR 150 of input VAT on supplies. On the day before she left the exemption she held stock on which she had paid EUR 480 of VAT; she files the stock declaration in November 2026.

The 20 September invoice takes her to 9,400 + 1,500 = 10,900, which is 900 over the limit. Under art. 44α(3) she enters the normal regime from that invoice, for its whole value, so it carries 1,500 x 24% = 360 of VAT. The original Q3-labelled working paper has 360 of output VAT; Friday 30 October 2026 is the derived deadline only if a valid Q3 period applies, not an actual filing determination here. In Q4, output is 3,000 x 24% = 720. For the recorded stock VAT of 480, the stock declaration is due within two months of the change (art. 44α(7)); the actual November filing day was not supplied. Credit belongs to the actual declaration-filing period when otherwise allowable; this Guide does not determine the effects of late filing or infer automatic forfeiture. Only with that entitlement and a valid Q4 period does the arithmetic 480 + 150 = 630 leave 90, with a derived deadline of Friday 29 January 2027. Those conditions are required before treating the Q4 working paper as a payable/filing result. Because she exceeded EUR 10,000 in 2026, she cannot use the exemption in 2027 (art. 44δ(1)).

**Non-usable filing result until the missing facts are established.** The following original block is arithmetic only: its `q4_deductible` and `q4_net_payable` labels do not establish an allowable credit, accepted period, actual tax payable or filed return.

```oa-check
name: Sole trader leaves the small business exemption (2026)
inputs:
  sales_to_19_sep: 9400
  crossing_invoice: 1500
  q4_sales: 3000
  threshold: 10000
  stock_vat: 480
  q4_input_vat: 150
steps:
  - turnover_after_crossing: sales_to_19_sep + crossing_invoice
  - excess_over_limit: turnover_after_crossing - threshold
  - q3_output: pct(crossing_invoice, 24)
  - q4_output: pct(q4_sales, 24)
  - q4_deductible: stock_vat + q4_input_vat
  - q4_net_payable: q4_output - q4_deductible
  - turnover_2026: turnover_after_crossing + q4_sales
expected:
  turnover_after_crossing: 10900
  excess_over_limit: 900
  q3_output: 360
  q4_output: 720
  q4_deductible: 630
  q4_net_payable: 90
  turnover_2026: 13900
```

## Ask the client first

1. Double-entry or single-entry books, actual business-start date, any pre-formation period, and accepted VAT-period elections with effective dates? The applicable period is a required input: this Guide does not settle the blocked cohort/election procedure. Do not infer monthly or quarterly status solely from an unverified assumption.
2. Where is the business established, and where are the goods or the services physically supplied? Establish the art. 26(4)/(4A)/(5) decision/certification, latest-census, establishment and transaction conditions; the earlier island list is not an eligibility determination.
3. Turnover in 2025 and 2026 so far, in Greece and across the EU? This decides the small business exemption and the EU SME scheme (arts. 44α, 44β).
4. Does it buy or sell across borders: EU goods, EU or non-EU services, sales to EU consumers? This brings in the reverse charge, recapitulative statements, Intrastat and OSS.
5. Does it make any exempt supplies, or receive subsidies? This decides partial exemption (art. 36).
6. Which costs are cars, fuel, meals, travel or entertainment? These are blocked (art. 35(4)).

## Sources

The earlier reading records below retain their actual dates and scope: #712 was a substantive review on 23 October 2026; #2091 reviewed only the filing-cohort/election correction on 16 November. Retained native A.1049 quotations are fragments, and its original PDF returned HTTP 403 in this assessment; no body was recovered. Seven other AADE units with unresolved individual access-history metadata were not requested. No new read or full proof is claimed for them. The VAT Code is a distinct source from the refused income-tax codification.

| Earlier source / recorded scope | URL | Earlier read date |
|---|---|---|
| AADE A.1049/2025, arts. 1-4, read in full for the bounded monthly/cohort/election correction and Example 2 timing assumption; unchanged VAT claims below were not legally reverified in this pass | https://www.aade.gr/sites/default/files/2025-04/a1049_2025fek.pdf | 2026-11-16 |
| VAT Code (ν. 5144/2024), Ministry of Finance administrative codification to ν. 5313/2026, arts. 2-4, 18, 19, 24, 26, 29, 33, 35-41, 43, 44 to 44ζ, 45, 56-58, 67, 71 and Annex III | https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf | 2026-10-23 |
| Ministry of Finance page publishing that codification (12.10.2026) | https://minfin.gov.gr/koinopoiisi-dioikitikis-kodikopoiisis-tou-n-5144-2024-gia-ton-kodika-tou-forou-prostithemenis-axias-symfona-me-tin-par-55-tou-arthr-83-tou-n-5104-2024/ | 2026-10-23 |
| Tax Procedure Code (ν. 5104/2024), AADE codification Ε.2109/2025 (to ν. 5259/2025), arts. 52-54 and 57; not reopened on 14 Nov (aade.gr refuses scripted reads), read date kept | https://www.aade.gr/sites/default/files/2025-12/e2109_2025.pdf | 2026-10-23 |
| ν. 5246/2025 (ΦΕΚ Α' 198/11.11.2025), art. 11 (amends VAT Code art. 26) and art. 47(5) (in force 1.1.2026), copy hosted by AADE; not reopened on 14 Nov (aade.gr refuses scripted reads), read date kept | https://www.aade.gr/sites/default/files/2025-11/%CE%91%CE%A0%CE%9F%CE%A3%CE%A0%CE%91%CE%A3%CE%9C%CE%91%20%CE%A6%CE%95%CE%9A%20%CE%91%20198_2025%20%CE%9D%205246_2025.pdf | 2026-10-23 |
| AADE circular Ε.2113/31.12.2025 on the 30% island reduction (art. 26(4)-(5)), with the annex of islands; not reopened on 14 Nov (aade.gr refuses scripted reads), read date kept | https://www.aade.gr/sites/default/files/2026-01/e2113_2025.pdf | 2026-10-23 |
| ν. 5301/2026 (ΦΕΚ Α' 74/15.05.2026), art. 37 (amends TPC art. 53), copy hosted by AADE; not reopened on 14 Nov (aade.gr refuses scripted reads), read date kept | https://www.aade.gr/sites/default/files/2026-05/%CE%BD%205301_2026.pdf | 2026-10-23 |
| AADE, decision Α.1128/2025 on mandatory e-invoicing; not reopened on 14 Nov (aade.gr refuses scripted reads), read date kept | https://www.aade.gr/egkyklioi-kai-apofaseis/mydata-diataxeis/1128-15-09-2025 | 2026-10-23 |
| AADE, decision Α.1197/2026 (second period moved to 2.11.2026); not reopened on 14 Nov (aade.gr refuses scripted reads), read date kept | https://www.aade.gr/egkyklioi-kai-apofaseis/1197-30-09-2026 | 2026-10-23 |
| AADE press release 17.2.2026 (e-invoicing dates and fines); not reopened on 14 Nov (aade.gr refuses scripted reads), read date kept | https://www.aade.gr/deltia-typoy-anakoinoseis/deltio-typoy-17022026 | 2026-10-23 |

| Newly completed limited reading / access outcome | Original URL | Date |
|---|---|---|
| VAT Code: full selected ordinary-population, rate/island criteria, input-credit, return/payment, SME, cross-border and refund provisions and their relevant version/commencement notes; codification expressly as of 18 September 2026. No whole-document read claimed. | https://minfin.gov.gr/wp-content/uploads/2026/10/Κοινοποίηση-Διοικητικής-Κωδικοποίησης-του-ν.5144-2024-γι.pdf | 2026-12-02 |
| A.1049/2025 original PDF: HTTP 403, no body read; exact unit stopped, no alternate retrieval. | https://www.aade.gr/sites/default/files/2025-04/a1049_2025fek.pdf | 2026-12-02 attempt only |

Not yet confirmed: the actual applicable single-entry filing period and election procedure, portal/payment-reference workflow, current penalties/interest, the active decision/certification for the ministerial island route and the earlier circular-annex island list, actual Intrastat filing requirements, domestic refund procedure/timing and foreign-claim filing deadlines. This Guide supplies no operative outcome for those matters. Obtain the actual accepted period and relevant official records before using a timetable. Case 2's quarterly filing outcomes and stock credit remain conditional as stated; no start, election or November filing date has been invented.
