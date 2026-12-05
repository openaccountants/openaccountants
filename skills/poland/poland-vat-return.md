---
name: poland-vat-return
description: "Polish VAT (podatek od towarów i usług) for tax year 2026: who must register, the 23%, 8%, 5% and 0% rates, the small-business exemption of PLN 240,000 (raised from PLN 200,000 on 1 January 2026) and the EU SME scheme, the JPK_V7M and JPK_V7K files due on the 25th, conditional 40-day refunds, KSeF structured e-invoicing (mandatory from 1 February 2026 for businesses with 2024 sales over PLN 200 million, from 1 April 2026 for the rest, with a PLN 10,000 a month carve-out to the end of 2026), split payment above PLN 15,000 for Annex 15 goods, the white list, reverse charge, conditional additional liabilities and dated late-interest rates. Trigger on: Polish VAT, JPK_V7, KSeF, zwolnienie podmiotowe, MPP, biała lista, VAT-R. Out of scope: KSeF schema detail (poland-einvoice), income tax (pl-income-tax, pl-cit-corporate-tax), cross-border income (pl-cross-border)."
version: 2.5
jurisdiction: PL
tax_year: 2026
last_updated: 2026-12-05
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: vat-gst
type: filing-howto
---

# Poland VAT return (2026)

This skill covers Polish VAT for a business registered in Poland: when to register, the rates, the monthly or quarterly JPK_V7 file, KSeF e-invoicing, split payment and the white list. It links to the other Poland skills and does not repeat them:

- [poland-einvoice](poland-einvoice.md): the FA(3) structured invoice, KSeF access, offline modes.
- [pl-income-tax](pl-income-tax.md) and [pl-cit-corporate-tax](pl-cit-corporate-tax.md): income tax of sole traders and companies, including the cost rules tied to the white list.
- [pl-cross-border](pl-cross-border.md): income tax for people moving in or out of Poland.
- EU rules on place of supply, intra-EU supplies and OSS are in [eu-vat-directive](../eu/eu-vat-directive.md); the general return workflow is in [vat-workflow-base](../global/methods/vat-workflow-base.md).

**Which text of the law.** VAT Act (ustawa z dnia 11 marca 2004 r. o podatku od towarów i usług), consolidated text Dz.U. 2026 poz. 1263, the law as at 26 August 2026. Amending act Dz.U. 2026 poz. 1270 generally takes effect on 1 January 2027, with exceptions. Its art. 1 pkt 13 lit. b applies from 1 December 2026: new art. 41 ust. 14i taxes the deposit-value difference under art. 29a ust. 12c at the product's rate on the last day of the year concerned. Other deposit-scheme calculations are not supplied here. Tax Ordinance, Dz.U. 2026 poz. 622.

**November amendment.** Dz.U. 2026 poz. 1446 generally took effect on 18 November 2026. It removed the active-VAT registration certificate from art. 33a's documentary gateway, without removing the requirement to be an active VAT taxpayer, and changed export evidence under art. 41. The export definition/evidence changes apply where the export return deadline had not expired before that date. The new advance-payment rule also applies to earlier advances where export occurs on or after that date. The act's separate next-day exceptions are not treated as the commencement of every amendment.

**Payment rules.** Income-tax cost deductions, VAT deductions and joint liability are separate tests. Apply the 2026 PIT and CIT payment-cost rules below within Business Law art. 19, including their branch-specific exceptions. The interest method uses the rate for each actual accrual period; the historical notice is not a fixed current rate.

## Who this applies to

- **Taxable persons.** Anyone carrying on a business independently, whatever its purpose or result (VAT Act art. 15). Taxable supplies are supplies of goods and services for consideration in Poland, exports, imports, intra-EU acquisitions and intra-EU supplies (art. 5).
- **Registration.** A business must file the VAT-R registration form with its tax office before its first taxable supply (art. 96 ust. 1). A business that only makes exempt supplies, or uses the small-business exemption, may register but need not (art. 96 ust. 3).
- **Small-business exemption (zwolnienie podmiotowe).** A business seated in Poland whose sales, without VAT, did not exceed PLN 240,000 in the previous year and do not exceed it in the current year is exempt (art. 113 ust. 1, amended by Dz.U. 2025 poz. 896 from 1 January 2026). A business that starts during the year uses the limit in proportion to the part of the year it trades (art. 113 ust. 9). The exemption is lost from the sale that crosses the limit (art. 113 ust. 5 and 10).
- **Who cannot use the exemption.** Sellers of goods in Annex 12, most excise goods, new buildings, building land, new means of transport, certain goods sold at a distance online, and car parts; and providers of legal services, advisory services (except agricultural advice), jewellery services and debt collection, including factoring (art. 113 ust. 13). Check the exact item and the statutory exceptions, including the excise exceptions and the listed distance-sale goods. They cannot rely on the turnover exemption merely because sales are low.
- **EU businesses (SME scheme).** A business seated in another EU state needs previous- and current-year EU turnover within EUR 100,000, the applicable previous/current Polish limit (pro-rated on starting), no excluded activity, and home-state confirmation of the Polish EX exemption (art. 113a). Exemption starts on confirmation, not mere application; the crossing transaction loses exemption when either applicable cap is exceeded. A Polish business needs prior notice and EX identification plus the actual host-state exemption conditions under art. 113b; EUR 100,000 alone does not grant every state's exemption.
- **Small taxpayer (mały podatnik).** A business whose sales including VAT were not over EUR 2,000,000 in the previous year (art. 2 pkt 25). For 2026 this is PLN 8,517,000 at the NBP rate of 1 October 2025 (4.2586), rounded to PLN 1,000. The separate commission/remuneration branch for specified agents and intermediaries has a EUR 45,000 limit, not EUR 2,000,000. Quarterly filing and the cash method have their own notice and exclusion conditions (art. 21, art. 99 ust. 2-3).
- **Out of scope.** VAT groups, the margin schemes, flat-rate farmers, fiscal representatives and OSS or IOSS returns.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Standard rate | 23% (the base rate of 22% in art. 41 ust. 1 is raised by art. 146ef while defence spending is above 3% of GDP; the statutory end depends on that condition and a ministerial announcement; no absence of an announcement is established here) | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf (art. 41 ust. 1, art. 146ef ust. 1) |
| Reduced rate, Annex 3 goods and services | 8% | 2026 | same, art. 41 ust. 2, art. 146ef ust. 1 pkt 2 |
| Reduced rate, PKWiU 56 food services, excluding the statutory non-listed drinks, unprocessed goods and specified meals | 8% | 2026 | VAT Act art. 41 ust. 12f and art. 146ef; https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf |
| Reduced rate, Annex 10 goods (basic foods, books, some hygiene goods) | 5% | 2026 | same, art. 41 ust. 2a |
| Intra-EU supply of goods; export of goods | 0%, subject to the applicable evidence and timing conditions described below | 2026 | same, art. 41 ust. 3, 4, 6; https://api.sejm.gov.pl/eli/acts/DU/2026/1446/text.pdf |
| Small-business exemption: sales without VAT, previous and current year | PLN 240,000 | 2026 | same, art. 113 ust. 1; https://www.podatki.gov.pl/podatki-firmowe/vat/stawki-i-limity |
| Businesses with 2025 sales over PLN 200,000 and up to PLN 240,000 | may use the exemption in 2026 | 2026 | Dz.U. 2025 poz. 896 art. 2, quoted in the notice to Dz.U. 2026 poz. 1263; https://api.sejm.gov.pl/eli/acts/DU/2025/896/text.pdf |
| EU SME scheme: EU-wide turnover cap | EUR 100,000 | 2026 | VAT Act art. 113a ust. 1, art. 113b ust. 1; https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf |
| Small taxpayer: previous-year sales including VAT | EUR 2,000,000 = PLN 8,517,000 | 2026 | VAT Act art. 2 pkt 25; https://api.nbp.pl/api/exchangerates/rates/a/eur/2025-10-01/?format=json |
| Split payment (MPP) compulsory: Annex 15 goods or services on an invoice with a gross total over | PLN 15,000 | 2026 | VAT Act art. 108a ust. 1a; https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf |
| Payment between entrepreneurs must go through a payment account if one transaction is over | PLN 15,000 | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2025/1480/text.pdf (Business Law art. 19) |
| Input VAT on cars used also privately | 50% | 2026 | VAT Act art. 86a ust. 1; https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf |
| KSeF: last month a business may issue paper or PDF invoices if 2024 sales with VAT were up to PLN 200,000,000 | March 2026 | 2026 | VAT Act art. 145l; https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf |
| KSeF: invoices outside KSeF still allowed if invoices issued in the month total PLN 10,000 or less with VAT | to 31 December 2026 | 2026 | VAT Act art. 145m; https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf |
| Refund of excess input VAT | Normally 40 days from filing, subject to verification extensions; conditional 25-day route; 180 days where art. 87 ust. 5a applies | 2026 | VAT Act art. 87 ust. 2, 6; https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf |
| Late payment interest | Ordinary rate = twice the NBP lombard rate + 2 percentage points, minimum 8%; split at rate changes. The historical M.P. 269 notice printed 10.50%, 5.25% and 15.75%, not a certified rate for every later period | Actual accrual period | https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf (arts. 56–56d); https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf |

## The taxable base

- **Output VAT.** The base includes everything the seller has received or is to receive from the buyer, recipient or a third party, including directly price-linked subsidies; VAT itself is excluded (art. 29a ust. 1 and 6). The tax point is generally the supply of the goods or the completion of the service (art. 19a). A qualifying small taxpayer that elects the cash method by written notice before the relevant month accounts on receipt, proportionately for part payments. For buyers other than active VAT payers the ordinary deadline is at most the 180th day after supply; art. 21 contains transaction exceptions and minimum election/exit conditions.
- **Input VAT.** VAT on purchases used for taxed sales can be deducted (art. 86). Art. 88 blocks accommodation and restaurant services, with express exceptions for ready meals bought by passenger carriers for passengers and accommodation bought for taxable resale under art. 8 ust. 2a. A vague 'package' is not an exception. Non-existent suppliers, unperformed supplies and false invoice amounts are blocked to the statutory extent. For cars used also privately only 50% is deductible, including fuel and running costs; Exclusive-business treatment needs the art. 86a evidence appropriate to the vehicle: business-use rules excluding private use and a mileage log where required; construction-based and resale/rental exceptions differ. Where VAT-26 is required, submit it by the 25th of the following month after the first expense, no later than filing the relevant records. Late notice generally establishes exclusive use only from the filing month.
- **Exempt supplies.** Art. 43 exemptions depend on the exact activity and provider: qualifying medical care must serve the listed health purposes and provider conditions; education has specified institution/teacher and course conditions; residential property rental on own account must be exclusively for housing or the statutory social-rental agency. Insurance and listed financial transactions have their own exclusions. Do not exempt an entire sector from its label. For mixed supplies, allocate input VAT directly first; only common input that cannot be separated uses the art. 90 annual turnover proportion.
- **Reverse charge.** The Polish buyer accounts for the VAT when:
  - it buys services satisfying the supplier and recipient tests in art. 17 ust. 1 pkt 4; art. 28b normally locates B2B services at the recipient's seat or the receiving fixed establishment, subject to the listed special-place and private-use exceptions;
  - it acquires goods moved between EU states within art. 9's ownership, business-use and supplier/recipient conditions, subject to art. 10 exclusions;
  - it buys domestic goods satisfying all art. 17 ust. 1 pkt 5 conditions. The supplier's non-registration test does not apply identically to network energy and the listed voucher cases; recipient status and distance-sale exclusions also matter. An uninvolved Polish fixed establishment does not by itself prevent these rules (art. 17 ust. 1a).
  Output and input VAT on the same purchase usually cancel out, if the buyer has full deduction.
- **Excess input VAT** may be carried forward or refunded under art. 87. The ordinary 40-day domestic-account period can be extended for verification. A period with no domestic taxable transactions or art. 86 ust. 8 pkt 1 transactions generally has the 180-day route (security can alter it). The 25-day route in art. 87 ust. 6 requires all its invoice-payment, PLN 15,000 other-invoice aggregate, PLN 3,000 brought-forward balance, payment-evidence and preceding 12-month active-registration/return conditions; it is not an unconditional accelerated refund.
- **Rounding.** Tax amounts in the return are in whole złoty (Tax Ordinance art. 63).

## Deadlines and filing

| What | When | Rule |
|---|---|---|
| Registration (VAT-R) | before the first taxable supply | VAT Act art. 96 ust. 1 |
| Monthly JPK_V7M (return and VAT records in one file) and payment | 25th of the following month | art. 99 ust. 1, 11c; art. 103 ust. 1; art. 109 ust. 3b |
| Quarterly JPK_V7K and payment (small taxpayers on notice, or on the cash method) | return and payment by the 25th after the quarter; the records for months 1 and 2 by the 25th of the next month | art. 99 ust. 2-3, art. 103 ust. 2, art. 109 ust. 3c |
| Notice to switch to quarterly filing | by the 25th of the second month of the first quarter | art. 99 ust. 3 |
| Correction of a JPK file the business finds wrong | within 14 days of finding the error | art. 109 ust. 3e |
| Response to a tax office notice of errors in the JPK file | within 14 days of delivery | art. 109 ust. 3g |
| KSeF structured invoices, businesses with 2024 sales over PLN 200,000,000 | from 1 February 2026 | art. 106ga, art. 145l |
| KSeF structured invoices, other businesses within art. 106ga | from 1 April 2026, subject to statutory exclusions; art. 145m permits qualifying outside-KSeF invoices totalling at most PLN 10,000 gross monthly through 31 December, losing the concession from the crossing invoice | art. 145l, art. 145m |
| Invoices from cash registers and receipts treated as invoices | allowed outside KSeF until 31 December 2026 | art. 145n |
| Invoice deadline | normally by the 15th of the month after the supply, subject to art. 106i ust. 2–9 exceptions | art. 106i ust. 1 |

Quarterly filing excludes the first 12 months from active VAT registration and the art. 99 ust. 3a cases: Annex 15 supplies over PLN 50,000 in any relevant month (with the specified fuel/gas exceptions), art. 33a imports and payment-instrument breaches. The month/quarter when monthly filing begins or eligibility returns follows ust. 3c–4b, not an automatic universal switch. Business Law art. 19a's instrument duty excludes entrepreneurs not required to use cash registers. KSeF exclusions include consumers, a foreign supplier without a Polish seat/fixed establishment, a Polish establishment not involved in the supply, and specified SME/special-procedure cases (art. 106ga). Ordinary returns and their records are electronic under art. 99 ust. 11b–11c; this does not establish one exclusive website for submission. If a statutory deadline falls on Saturday or a public holiday, Tax Ordinance art. 12 § 5 normally moves it to the next day that is neither.

## Penalties and interest

- **Additional VAT liability.** If an audit finds VAT understated or a refund overstated, the tax office sets an additional liability of up to 30% of the difference (art. 112b ust. 1). The up-to-20% route requires the qualifying post-control correction and payment by its filing date; up to 15% applies to the specific customs-control correction under KAS art. 62 ust. 4, also paid by filing, not every correction after customs control (art. 112b ust. 2, 2a). It is 100% of the input VAT on a fake or false invoice used knowingly (art. 112c). It does not apply if the business corrects and pays with interest before an audit starts, or within the statutory obvious-error/wrong-period exceptions. Individuals punished under the Fiscal Penal Code for the same act are excluded; the authority considers the proportionality factors in art. 112b ust. 2b.
- **Split payment.** Paying an Annex 15 invoice over PLN 15,000 without split payment can produce additional liability of 30% of the VAT attributable to the Annex 15 items, not automatically all VAT on a mixed invoice. The full-supplier-payment and same-act individual fiscal-penal exceptions apply (art. 108a ust. 7–8); qualifying set-off and PPP payments have separate exceptions. Income-tax cost treatment is a separate test below.
- **White list.** For a transaction within Business Law art. 19, an invoice from an active VAT supplier paid by transfer to an account absent from the list on the order date can make the buyer jointly liable for the corresponding seller VAT arrears (Tax Ordinance art. 117ba). Exceptions include split payment, the notice to the buyer's competent tax office within 7 days of ordering the first payment to that account, specified notified bank collection/factoring accounts, and the listed acquisition/import/recipient-liability invoices. The separate income-tax cost test is not established by this joint-liability provision.
- **Separate PIT cost rule.** For business transactions within Business Law art. 19, PIT art. 22p excludes the paid portion from costs if payment bypasses a payment account, goes to an unlisted account for an invoiced active-VAT supplier, or bypasses compulsory MPP despite the statutory invoice wording. If already deducted, reduce costs or, if that is impossible, increase revenue in the payment/order month. It also covers fixed assets and intangibles; post-cessation or tax-regime changes have the special year adjustment in ust. 3. For the unlisted-account branch, ust. 4 allows the first-payment seven-day notice to the buyer's office, specified bank/credit-union accounts notified as such, MPP, and the listed acquisition/import/recipient-liability invoices. These are exceptions to that branch, not a universal cure for cash or missing MPP.
- **Separate CIT cost rule (art. 15d).** For Business Law art. 19 transactions, exclude the paid portion from costs where payment bypasses a payment account, goes to an unlisted account for an invoiced active-VAT supplier, or bypasses compulsory MPP despite the invoice wording specified by the statute. If already deducted, reduce costs or, if that is impossible, increase revenue in the applicable payment/order month. The rules also cover fixed assets and intangibles; a payment after changing to tonnage tax has the preceding-year adjustment in ust. 3. For the unlisted-account branch, ust. 4 permits the first-payment notice within seven days to the buyer’s competent office, specified notified bank/credit-union collection accounts, MPP, and the listed acquisition/import/recipient-liability invoices. These exceptions do not generally cure cash payments or missing compulsory MPP.
- **2027 payment transition.** Act 1371 changes PIT art. 22p and CIT art. 15d from 1 January 2027. Payments arising from invoices issued before that date retain the old provisions under art. 3 ust. 2, including when paid later. [CIT art. 15d](https://api.sejm.gov.pl/eli/acts/DU/2026/554/text/U/D20260554Lj.pdf); [Act 1371 arts. 2–3 and 6](https://api.sejm.gov.pl/eli/acts/DU/2026/1371/text.pdf).
- **JPK errors.** The tax office may charge PLN 500 for each error the business fails to correct or explain within 14 days of a tax office notice (art. 109 ust. 3h). Not charged to an individual who is liable under the Fiscal Penal Code for the same act.
- **KSeF.** Fines of up to 100% of the VAT on an invoice issued outside KSeF, or up to 18.7% of the total on an invoice without VAT, apply only from 1 January 2027 (art. 106ni).
- **Late payment interest.** The ordinary formula is 200% of the NBP lombard rate plus 2 points, at least 8% (Tax Ordinance art. 56). M.P. 2026 poz. 269 records annual rates of 10.50%, 5.25% and 15.75%; these are dated notice values. The unsupported 5 March commencement and indefinitely current-rate assertion are withdrawn. Apply the ordinary formula to the lombard rate for each actual accrual period and split when the rate changes (art. 56c); no fixed current rate is certified. Art. 56a permits 50% of the ordinary rate only with a legally effective correction within 6 months, payment within 7 days and no listed control/checking exclusion. Art. 56b's 150% rate has distinct control/correction and failure-to-file conditions; where applicable its understatement test is over 25% and over five minimum wages at the specified date. Art. 56ba excludes that enhanced rate where art. 112b or 112c additional VAT liability is set.
- **Fiscal Penal Code.** A false return or failure to file that puts tax at risk can lead to a fine of up to 720 daily rates or prison (art. 54, 56). Persistent late payment is a petty offence (art. 57). Not issuing an invoice, or issuing a faulty one, carries a fine of up to 180 daily rates (art. 62). Art. 16a protects the relevant corrected return/book offence only if its valid-correction, prompt-payment and pre-existing preparatory-proceeding/discovery conditions are met; it is not blanket immunity. Smaller-amount and petty-offence branches in arts. 54 and 56 differ from their maximum penalties.

## Cross-border points

- **Services from abroad.** For the ordinary art. 28b B2B branch, identify the recipient's seat or receiving fixed establishment, any private-use or special-place exception, and art. 17's recipient-liability conditions before applying Polish reverse charge. They appear in the JPK file as import of services, as output and input tax.
- **Goods within the EU.** Ordinary intra-EU goods supplies need the buyer's valid EU identifier supplied to the seller, timely dispatch/delivery proof, the seller's VAT-EU registration when filing and compliance with the recapitulative-statement requirements or the statutory written justification (arts. 41 and 42). VIES alone is insufficient. Intra-EU acquisitions are taxed by the Polish buyer (art. 9). Recapitulative statements and OSS are covered in [eu-vat-directive](../eu/eu-vat-directive.md).
- **Exports.** From the applicable 18 November transition, art. 41 requires evidence of exit from the EU received before the return deadline. Customs documents remain a route; new ust. 6c also accepts the specified carrier/forwarder delivery document, postal proof, or foreign customs import document together with the buyer's written delivery declaration. Without timely proof, defer to the next period under ust. 7; if still absent by that deadline, use the domestic rate under ust. 7a. Later evidence permits correction in the period received. Advance-payment 0% normally requires export within six months from the end of the receipt month and evidence within that period; the statutory justified longer-delivery exception differs (art. 41 ust. 9a–9b). Use the earlier law where the transition does not apply.
- **Imports.** Art. 33a allows an active VAT taxpayer to settle import VAT in the return for the import tax-point period. Present certificates issued no earlier than six months before import, or equivalent declarations with the statutory criminal-liability wording, showing no social-contribution or individual budget-tax arrears exceeding 3% of the amount due for that period. Current documents already held by the competent customs-tax office need not be resubmitted. The office is determined by the taxpayer's seat/residence; for neither in Poland, it is the Lower Silesian customs-tax office in Wrocław. From 18 November the separate active-registration certificate is repealed, but active status remains necessary. A direct or indirect customs representative is normally required; AEO status or the specified art. 166/182 customs authorisation provides the exception. If VAT was missed, the ordinary correction window is four months counted from the following month; art. 166 simplification plus AEO can extend it, no later than one month after the supplementary-declaration deadline. Missing the applicable deadline loses return settlement for the affected customs declaration, with VAT and interest payable to the competent collection office. Representative joint liability and its AEO/authorisation exceptions follow ust. 8–8a. Indirect representation does not transfer the entitlement away from the importer.
- **Foreign businesses.** A foreign supplier's registration must be assessed against recipient-liability and exemption rules; not every Polish transaction requires registration. The art. 106ga foreign-seat/fixed-establishment and uninvolved-establishment exclusions govern KSeF. EU businesses may use the conditional SME scheme above. For a foreign refund, art. 89 and the regulation Dz.U. 2021 poz. 1982 require the relevant absence of a Polish seat/involved establishment, home-country VAT registration and no Polish sales other than the listed exceptions, including qualifying recipient-liability and special-scheme transactions. Purchases must support deductible activities; partial deductible use limits recovery proportionately, and wrongly charged or locally non-deductible VAT is excluded. Third-country recovery normally requires reciprocity, with the stated OSS/IOSS exception limited to its related purchases.
- **Foreign-refund procedure.** EU applicants apply electronically through their home authority; third-country applicants use the Polish paper form and the required home-status certificate, subject to its statutory exceptions. Both apply to the Second Tax Office Warszawa-Śródmieście by 30 September of the following year. The claim period is normally three months to a year, or the remaining shorter year-end period; minimum refund is EUR 400 for a shorter period of at least three months, EUR 50 for an annual or final-period claim, converted by the preceding-working-day invoice/customs-document NBP rate. For periods from 1 January 2026 in applications filed from 6 June 2026, amendment Dz.U. 2026 poz. 736 introduces KSeF invoice identifiers with fallback invoice evidence. EU attachment thresholds remain EUR 1,000 taxable base, or EUR 250 for fuel, with the prescribed conversion; customs evidence and third-country documents have their own requirements. Earlier-period or already-filed applications retain the old rules. The ordinary decision period is four months with complete documents; information requests can extend it to six/eight months, with a one-month response period. Payment follows within ten working days of the decision, to a qualifying account. This is separate from the domestic 40-day return refund.
- **EU B2C boundary.** The EUR 10,000 threshold (PLN 42,000 for a Poland-only established supplier) combines the relevant intra-EU distance goods sales and cross-border telecom/broadcast/electronic services without VAT, in both the current and preceding year. It is not a threshold for every B2C service or every supplier: the single-member-state establishment and destination tests in arts. 22a and 28k must hold. Destination taxation begins with the crossing transaction; an eligible below-threshold supplier can elect destination taxation for at least two years, with the Polish notice by the tenth of the following month and the statutory reversion notice. Goods delivery evidence also matters. OSS is a separate way to remit eligible consumption-state VAT, not inclusion in the domestic JPK return; use the linked EU Guide for its registration and return procedure.
- **From 1 January 2027.** Dz.U. 2026 poz. 1270 adds art. 17 ust. 1k for supplies exempt under art. 43 ust. 1, art. 113a ust. 1 or delegated art. 82 ust. 3 rules, and amends deregistration. These future branches are not applied to the 2026 examples. The separate deposit-rate amendment effective 1 December 2026 is identified above.

## Worked examples

### Example 1: a company's monthly JPK_V7M

Alfa sp. z o.o. files monthly. In March 2026 it sells goods for PLN 100,000 net at 23% and catering for PLN 20,000 net at 8%. It buys software from an Irish supplier for PLN 5,000 (reverse charge, 23%). Domestic purchase invoices show input VAT of PLN 9,200. Its director's car is also used privately; the fuel and service invoices show VAT of PLN 1,000, of which 50% is deductible.

Output VAT: 23,000 + 1,600 + 1,150 (reverse charge) = PLN 25,750. Input VAT: 1,150 (reverse charge) + 9,200 + 500 (car) = PLN 10,850. Assuming valid invoices, the correct deduction period, qualifying 8% catering and ordinary fully taxable business use, Alfa pays PLN 14,900 by **27 April 2026**, with the March JPK_V7M: 25 April is Saturday, so art. 12 § 5 moves the deadline to Monday.

```oa-check
name: Alfa sp. z o.o., JPK_V7M March 2026
inputs:
  sales_23: 100000
  sales_8: 20000
  saas_eu: 5000
  domestic_input: 9200
  car_vat: 1000
steps:
  - out_23: sales_23 * 0.23
  - out_8: sales_8 * 0.08
  - rc: saas_eu * 0.23
  - car_input: car_vat * 0.5
  - output_vat: out_23 + out_8 + rc
  - input_vat: rc + domestic_input + car_input
  - payable: output_vat - input_vat
expected:
  output_vat: 25750
  input_vat: 10850
  payable: 14900
```

### Example 2: a new sole trader crosses the pro-rata exemption limit

Ewa starts a graphic design business on 1 April 2026 and uses the small-business exemption. Design is not on the excluded list. Her limit for 2026 is PLN 240,000 in proportion to the 275 days from 1 April to 31 December: PLN 180,821.92. By mid-November her sales total PLN 178,000. Her next invoice, for PLN 6,000 net to a business client, takes her to PLN 184,000. The exemption ends with that invoice (art. 113 ust. 10). She charges 23% on it and on the PLN 20,000 she invoices for the rest of the year, and must file VAT-R **before the day exemption is lost**, not after issuing the crossing invoice (art. 96 ust. 5 pkt 2). This assumes the initial forecast qualified for the pro-rata exemption.

VAT due: 6,000 x 23% = PLN 1,380, plus 20,000 x 23% = PLN 4,600, total PLN 5,980. As a new registrant she files monthly for her first 12 months (art. 99 ust. 3a pkt 1).

```oa-check
name: Ewa, start 1 April 2026, exemption lost mid-November
inputs:
  annual_limit: 240000
  days_trading: 275
  days_in_year: 365
  sales_before: 178000
  crossing_sale: 6000
  later_sales: 20000
steps:
  - limit: round(annual_limit * days_trading / days_in_year, 2)
  - total_after: sales_before + crossing_sale
  - over: total_after - limit
  - vat_crossing: crossing_sale * 0.23
  - vat_later: later_sales * 0.23
  - vat_due: vat_crossing + vat_later
expected:
  limit: 180821.92
  total_after: 184000
  over: 3178.08
  vat_due: 5980
```

## Ask the client first

1. What were sales without VAT in 2025, and to date in 2026? When did the business start? (Exemption, small-taxpayer status.)
2. What does the business sell? Anything on the art. 113 ust. 13 list, in Annex 15, or at 8% or 5%?
3. Monthly or quarterly filing, cash method, and since when? Was the business registered in the last 12 months?
4. Are invoices issued in KSeF, and from what date? What were 2024 sales including VAT? How much is invoiced each month outside KSeF?
5. Any purchases or sales with other EU states or outside the EU? Any foreign software or advertising suppliers?
6. Cars: used only for business with a mileage log and VAT-26 notice, or also privately? Payments over PLN 15,000: by split payment, and to accounts on the white list?

## Sources

Primary passages actually read on 1 December 2026: [VAT Act 1263](https://api.sejm.gov.pl/eli/acts/DU/2026/1263/text.pdf), [amending Act 1270](https://api.sejm.gov.pl/eli/acts/DU/2026/1270/text.pdf), [Tax Ordinance 622](https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf), [Business Law 1480](https://api.sejm.gov.pl/eli/acts/DU/2025/1480/text.pdf) and the [historical NBP EUR JSON](https://api.nbp.pl/api/exchangerates/rates/a/eur/2025-10-01/?format=json). Matching completed 1 December quotations from the [Fiscal Penal Code 633](https://api.sejm.gov.pl/eli/acts/DU/2025/633/text.pdf), Tax Ordinance and [M.P. 269 notice](https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf) were reused for their stated clauses. The 2025 exemption transition is quoted in the notice to Act 1263.

Additional primary passages read on 5 December 2026: [amendment 1446](https://api.sejm.gov.pl/eli/acts/DU/2026/1446/text.pdf), VAT Act arts. 22a, 28k, 33a, 89, 106e and 130a, [PIT Act art. 22p](https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf), [foreign-refund regulation 1982](https://api.sejm.gov.pl/eli/acts/DU/2021/1982/text.pdf) and [its 2026 amendment 736](https://api.sejm.gov.pl/eli/acts/DU/2026/736/text.pdf). The [official 2026 JPK brochure](https://podatki.gov.pl/media/wgbkrejs/broszura-jpk_vat-z-deklaracj%C4%85-od-1-lutego-2026-r.pdf), selected pages 3–5, 19–23, 26–29, 31–34 and 43–46, and the [V7M(3) schema](http://crd.gov.pl/wzor/2025/12/19/14090/schemat.xsd) support the fields below. These are selected passage reads, not a claim to have read every page of every source.

Not yet confirmed: an individual arrears calculation needs its actual payment period and applicable rate history. Use the statutory interest framework with those inputs; the historical notice is not an indefinite current rate. The PLN 8,517,000 limit is a computation from the statutory FX rule and the actual historical NBP rate, not a quoted Ministry PLN figure. CIT art. 15d and the payment transition were read on 5 December 2026; the NBP XML was not reread. The rates-and-limits webpage reader returned a rewritten summary, so that output is not treated as an exact authority quotation. Current operative EU SME conditions are stated above; no historical first-commencement claim is needed to apply them.

## Earlier workflow and case destinations

The earlier bank-classification version also covered supplier patterns, refusal routing, workbook fields and six April 2026 transaction cases. Preserve those inputs; bank descriptions and vendor names alone do not prove VAT treatment. Use the following evidence and current-field tests before filing.

- **Supplier/workflow topics:** banks, statutory bodies, utilities, insurance, post/logistics, domestic transport, food retail, EU/non-EU SaaS, payment processors, professional services, payroll/social security, property/rent and own transfers all remain evidence-gathering categories. Obtain the actual invoice, supply, business purpose, legal supplier and tax point. Do not automatically exempt a bank's every service, exclude every government payment, block all food, classify every incoming individual payment as a 23% sale, or treat every owner transfer/cash withdrawal as a drawing. Mixed phone/internet, foreign hotels, rental and KSeF availability need their actual facts. Restaurant/catering classification is not established merely by delivery or eating on premises.
- **Working paper:** keep Transactions, Box Summary, GTU and MPP columns; retain invoice-to-source reconciliation and the recalculation step in the companion workflow. V7M(3)/V7K(3) apply from February 2026; January uses version 2. Monthly files include declaration and records; quarterly months 1 and 2 contain records, with the quarter declaration and final month's records in month 3. A bank CSV is an input to reconciliation, not a universal filing format. Use the actual XML schema and the official brochure for the relevant period and all fields; the case fields below do not replace the complete schema. NIP and counterparty-ID fields use the schema's specified types, which do not prove current VAT registration. Ask for entity type, VAT status, NIP, period, industry, employees, exempt supplies, brought-forward credit, customer country/status and vehicle evidence rather than inferring them from a bank statement.
- **Field destinations:** K_10 is domestic exempt sales; K_11 is eligible outside-Poland supplies with the specified deduction/document link, with qualifying art. 100 ust. 1 pkt 4 EU services also in K_12. Domestic 0% uses K_13, with the visitor-refund subset K_14; 5%, 8% and 23% use K_15/16, K_17/18 and K_19/20 respectively. Art. 33a import VAT uses K_25/26. Ordinary imported services use K_27/28, except art. 28b services from an EU VAT taxpayer, which use K_29/30. K_31/32 is a different domestic-goods recipient-liability branch. Capital-asset purchases use K_40 net and K_41 deductible VAT; other purchases use K_42 net and K_43 deductible VAT. The net purchase value is not halved simply because car input VAT is limited. The brochure also specifies KSeF invoice identifiers and the lawful outside-system/other-document markers; use the actual document status.
- **GTU:** use invoice-level sales flags, allowing multiple applicable codes, not a tax allocation per flag. GTU_01 covers the specified alcohol; 02 art. 103 ust. 5aa goods; 03 specified oils/lubricants; 04 tobacco-related products; 05 specified waste; 06 specified electronics and stretch film; 07 CN 8701–8708 vehicles/parts; 08 specified metals; 09 the notified medicinal/medical products; 10 property; 11 emission allowances; 12 only the listed intangible-service PKWiU groups; 13 transport/storage PKWiU 49.4/52.1. Apply the exact CN, Annex or PKWiU lists in the brochure, not these category labels alone. Do not apply GTU to RO/WEW collective records or purchases producing output VAT such as WNT/import/reverse charge. IT consultancy gets GTU_12 only if it falls within a listed group, including PKWiU 62.02.1 or 62.02.2; not every IT service qualifies. MPP payment/invoice tests remain separate from GTU.
- **Routing:** VAT groups, special zones, fiscal representatives, margin/farmer schemes and OSS/IOSS remain separate work; apply the EU B2C threshold and place-of-supply tests above, not an automatic domestic-rate default. Special-scheme returns are not completed by this domestic worksheet.
- **Foreign currency:** art. 31a's ordinary NBP rule uses the last working day before the tax point, not automatically before a bank transaction. It permits the specified ECB alternative. An invoice before the tax point normally uses the preceding working day's rate relative to that invoice. The elected income-tax FX method applies only to transactions covered by that taxpayer's income-tax rules, with at least 12 months for election and reversion; uncovered transactions revert to the VAT rule. Import goods use the customs conversion rules (art. 31a ust. 2–3).

| Original transaction input (unchanged) | Conditional arithmetic / current destination |
|---|---|
| 03.04.2026; NOTION LABS INC; DEBIT; Monthly subscription; USD 16.00; PLN 64.32 | If PLN 64.32 is the verified net tax base and ordinary 23% non-EU art. 28b reverse charge applies: K_27 net 64.32/K_28 output 14.79; ordinary purchase K_42 net 64.32/K_43 deductible VAT 14.79 only if eligible in that period. Prove the supplier, tax point and USD conversion; the bank amount alone is not proof. No purchase GTU. |
| 10.04.2026; GOOGLE IRELAND LIMITED; DEBIT; Google Ads April 2026; −PLN 3,800.00 | If this is art. 28b from the EU VAT supplier and verified net PLN 3,800, 23% gives K_29 net 3,800/K_30 output 874; ordinary purchase K_42 net 3,800/K_43 VAT 874 only if deductible. K_31/32/K_41 was the wrong default. No purchase GTU. |
| 15.04.2026; RESTAURACJA POD SAMSONEM; DEBIT; Client dinner; −PLN 450.00 | A restaurant service within art. 88 ust. 1 pkt 4 is blocked, subject to its express exceptions; no assumption that delivery alone makes it deductible catering. No unproved VAT component is invented. |
| 18.04.2026; DELL POLSKA; DEBIT; FV/2026/04/41 Laptop; −PLN 7,995.00 | At the original assumed 23% gross price: net PLN 6,500.00 and VAT PLN 1,495.00. If classified as a capital asset, K_40 net 6,500/K_41 eligible VAT 1,495; otherwise K_42/43. The invoice alone is below the MPP threshold; a larger single transaction can still matter for the white list. GTU_06 is not a buyer's purchase flag. |
| 22.04.2026; STUDIO KREBS GMBH; CREDIT; PL-2026-018 IT consultancy; +PLN 16,500.00 | If art. 28b locates the B2B service at the German recipient, it is outside Polish territorial VAT, **not a Polish 0% supply**. Subject to the K_11 deduction/document conditions, enter net 16,500 there and also K_12 if art. 100 ust. 1 pkt 4 applies. GTU_12 needs an actual listed PKWiU classification. Where the recipient must account for VAT, art. 106e ust. 1 pkt 18 requires the invoice wording “odwrotne obciążenie”. |
| 28.04.2026; TOYOTA LEASING POLSKA; DEBIT; Car lease May; −PLN 2,200.00 | At the original assumed 23%: net PLN 1,788.62, VAT PLN 411.38 and mixed-use deductible VAT PLN 205.69. An ordinary non-capital lease purchase uses K_42 net 1,788.62/K_43 eligible VAT 205.69, not K_40. Exclusive-use evidence follows art. 86a's actual vehicle branch; prove the invoice and deduction period rather than using the bank date alone. |
