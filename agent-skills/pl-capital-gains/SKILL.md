---
name: pl-capital-gains
description: "Polish tax on investment income and capital gains of individuals for tax year 2026: the 19% flat tax on interest and dividends (PIT Act art. 30a) and on gains from shares, securities, derivatives and fund units (art. 30b), 19% on crypto-asset gains with unused costs carried forward without limit (art. 30b ust. 1a), losses on securities over five years, 19% on property sold within five years of the end of the year of purchase (art. 30e) and the housing relief (art. 21 ust. 1 pkt 131), credit for foreign tax (art. 30a ust. 9, art. 30b ust. 5a and 5e), the 4% solidarity levy, and the PIT-38 and PIT-39 returns due 30 April 2027. Trigger on: Belka tax, podatek od zysków kapitałowych, PIT-38, PIT-39, PIT-8C, kryptowaluty podatek, sprzedaż mieszkania przed 5 latami, ulga mieszkaniowa. Out of scope: business income (pl-income-tax), non-residents and exit tax (pl-cross-border), companies (pl-cit-corporate-tax)."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/pl-capital-gains"
  jurisdiction: "PL"
  tax_year: "2026"
  last_updated: "2026-12-05"
---

# Poland: capital gains and investment income of individuals (2026)

This skill covers the flat 19% taxes on an individual's savings, investments, crypto-assets and private property sales. It links to the other Poland skills and does not repeat them:

- [pl-income-tax](pl-income-tax.md): the scale, the flat tax on business income, ryczałt, residence basics and the solidarity levy return (DSF-1).
- [pl-cross-border](pl-cross-border.md): non-residents, withholding on payments abroad, treaty relief and the individual exit tax.
- [pl-cit-corporate-tax](pl-cit-corporate-tax.md): companies, including dividends paid by a Polish company.

**Which text of the law.** PIT Act (ustawa o podatku dochodowym od osób fizycznych), consolidated text Dz.U. 2026 poz. 592. Tax Ordinance, Dz.U. 2026 poz. 622.

**Use the correct period and category.** The methods below distinguish gross investment receipts, net disposal income and private-property income. Current statutory passages now support the previously held gateways and indexation; historical brochures do not establish final 2026 form box numbers. Actual interest rates must match the overdue days. Anna's property calculation below applies the statutory indexation while retaining the original case inputs.

## Who this applies to

- **Residents.** Polish residence follows the centre-of-interests or more-than-183-days test; residents normally pay on worldwide income, subject to treaty priority (arts. 3 and 4a). See [pl-income-tax](pl-income-tax.md).
- **Non-residents.** Only Polish-source income is within the domestic scope, subject to the actual treaty. Applying a treaty rate or non-taxation under arts. 30a ust. 2 or 30b ust. 3 requires a residence certificate. Neither nationality nor a foreign broker alone determines the result. See [pl-cross-border](pl-cross-border.md).
- **Category first.** Art. 30b ust. 4 excludes the listed share, securities, derivative and fund disposals carried out in business; art. 10 ust. 4 can instead allocate employee-derived instrument benefits to their original income source. The virtual-currency rule in art. 17 ust. 1g differs, with a separate business branch for the specified exchange/intermediation/custody activities. For property, developer construction/sales and the art. 30e ust. 6 business-income cases differ from a residential property merely used in business: art. 10 ust. 3 expressly retains its private-property gateway. Business withdrawal and specified post-business asset sales have six-year rules in art. 10 ust. 2; do not replace them with the ordinary private six-month rule.
- **Out of scope.** Individual savings accounts (IKE, IKZE, PPK), CFC income (art. 30f), the exit tax on unrealised gains (art. 30da) and inheritance and gift tax.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Ordinary interest, bond discount, deposit income, dividends and specified non-redemption fund distributions | 19%; gross/no-cost rule subject to the statutory exceptions below | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 30a ust. 1 pkt 1-5, ust. 6) |
| Issuer redemption of a bond carrying periodic benefits | 19% of the defined income, not automatically its gross redemption proceeds | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 30a ust. 1 pkt 2a; art. 24 ust. 24) |
| Gains on securities, derivatives, shares, cooperative shares, contributions in kind, fund units | 19% of income (revenue minus costs) | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 30b ust. 1-2) |
| Gains on crypto-assets (waluty wirtualne) | 19% of income | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 30b ust. 1a-1b) |
| Private sale of property or property rights within five years from the end of the year of purchase or building | 19% of income | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 10 ust. 1 pkt 8, art. 30e ust. 1) |
| Private sale of other things (for example a car) within six months from the end of the month of purchase | taxed on the scale with other income | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 10 ust. 1 pkt 8 lit. d) |
| Housing relief: time to spend the sale proceeds on own housing | the year of sale and the next three years | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 21 ust. 1 pkt 131) |
| Loss carry-forward, securities and shares | 5 years; at most 50% of the loss a year, or one deduction up to PLN 5,000,000 | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 9 ust. 3, 6) |
| Solidarity levy (danina solidarnościowa) | 4% of the excess above PLN 1,000,000 of the specified art. 30h ust. 2 income basket after its permitted deductions; not all capital income | 2026 | [PIT Act art. 30h ust. 1–2](https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf) |
| Late payment interest | 200% of the NBP lombard rate + 2 percentage points, at least 8%; calculate separately when the rate changes | Actual overdue period | https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf (arts. 56 and 56c); historical notice only: https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf |

## The taxable base

**Interest and dividends (art. 30a).** The ordinary gross/no-cost rule applies to the categories listed in ust. 6, with its express art. 24 distribution/basis exceptions; general-partner and specified company-profit credits also have separate rules. It does not turn every investment payment into gross taxable interest. For issuer redemption under ust. 1 pkt 2a, art. 24 ust. 24 uses redemption proceeds together with the last-period benefit, less the taxpayer's or deceased predecessor's subscription/acquisition expenditure; the specified tax-free or untaxed purchased-interest amounts are excluded from that expenditure.

Covered domestic payers withhold under art. 41 ust. 4, with the securities-account intermediary branch in ust. 4d. Correct ordinary withholding is not a universal exemption from reporting: unwithheld tax, foreign receipts and the resident unidentified-omnibus-account case have separate duties (arts. 30a ust. 9 and 11, 45 ust. 3b–3c). Keep the actual income category and payer/account status.

**Securities, shares and funds (art. 30b).** Match the income category in ust. 1–2 to its statutory cost rule: securities/derivative rights, shares, cooperative shares, non-cash contributions and fund redemption do not all have the same basis. Ordinary disposal income is annual revenue less allowable acquisition costs and eligible fees/commissions (arts. 22 and 23); an employee-derived instrument or business disposal first needs the category tests above. Where disposed/redeemed units cannot be identified, use the earliest acquired first, separately per investment account; ust. 7a extends that FIFO rule to the other specified art. 30b income, including crypto income. Ordinary art. 30b income is separate from scale/flat-tax income; crypto is also separate from the other art. 30b category.

Losses on securities, shares, derivatives and fund units use five consecutive years against the same source: at most 50% of the original loss annually, or one deduction up to PLN 5,000,000 with the remainder subject to the 50% rule in the remaining years. A broker's missing PIT-8C does not eliminate the investor's own filing duty. Qualifying IPO and older-share exemptions have their specific eligibility/reporting treatment. Fund redemption losses first enter the shared income/loss system from 2024; a pre-2024 redemption loss cannot simply be carried into it.

**Crypto-assets (art. 30b ust. 1a).** Disposal includes exchanging crypto for legal tender, goods, services or a property right other than virtual currency, and settling another obligation with it (art. 17 ust. 1f). Deduct the eligible documented direct acquisition/disposal costs under art. 22 ust. 14–16. Crypto-to-crypto exchange does not itself create disposal revenue; expenses of that exchange are non-deductible under art. 23 ust. 1 pkt 38d. This does not erase eligible original acquisition costs already reported or carried forward. Excess costs carry into the next year without the ordinary five-year loss limit; there is no art. 9 loss (ust. 3a pkt 2). Crypto income remains separate from other art. 30b, scale and flat-tax income, and costs must be reported even with no crypto revenue (art. 30b ust. 5d and 6a).

**Property sold within five years (art. 30e).** The ordinary five-year clock runs from the end of the acquisition/building year. For inherited property it uses the deceased's acquisition/building year, not automatically the heir's inheritance year. Revenue is the contract price minus the costs of sale, such as agent and notary fees (art. 19 ust. 1). Subtract allowable documented acquisition/building costs and qualifying improvements, then ADD BACK depreciation already taken; depreciation does not increase the deductible cost. Apply the acquisition/building-cost indexation below. For inherited property the deceased's documented acquisition/building expenditure and proportionate estate burdens can also count. Gift and inheritance cases can include the proportionate inheritance/gift tax paid and evidenced value-increasing improvements (art. 22 ust. 6c–6d). Losses on property cannot be carried forward (art. 9 ust. 3a pkt 1).

Art. 22 ust. 6f increases qualifying acquisition/building costs annually from the year after acquisition/building through the year before sale, using the GUS first-three-quarters price-growth notices published in Monitor Polski. It does not index every expense merely because it appears in a property worksheet. For Anna's 2023 purchase and 2026 sale, the relevant years are 2024 and 2025: factors 1.033 and 1.04, from M.P. 2024 poz. 876 and M.P. 2025 poz. 1061. No 2026 factor is used.

For private other things within the six-month gateway, art. 24 ust. 6 uses sale revenue less acquisition cost and improvements, not gross proceeds as income. Apply the business/withdrawal exceptions above before treating a former business asset as an ordinary private car sale.

**Housing relief (art. 21 ust. 1 pkt 131).** Exempt income is income x (eligible housing expenditure / sale revenue), with eligible expenditure counted only up to that revenue. Spend from the sale date through the end of the third year after the sale year on eligible own-housing purposes in the EU, EEA or Switzerland. Art. 21 ust. 25 lists:
- acquisition of a residential building/part/share or a separately owned residential flat/share, with associated land or perpetual-usufruct rights;
- acquisition of the specified cooperative ownership right to a residential flat or a single-family home in a housing cooperative, including shares in those rights;
- qualifying building land, including construction in progress, or other land converted to residential-building land within the relief period;
- construction, extension, upward extension, rebuilding or renovation of one's own residential building/part or flat, and extension, rebuilding or adaptation of one's own non-residential building/part, premises or room for residential use;
- the value of qualifying residential buildings/flats, cooperative housing rights or building land/associated land received in an exchange under ust. 25 pkt 3.

For works under ust. 25 pkt 1 lit. d–e, “own” means owned/co-owned property or the specified cooperative flat/single-family-home right or a share in it. Ust. 26 also covers acquisition of that required ownership/right within the relief period where not previously held. Acquisition under ust. 25 pkt 1 lit. a–c and the required land designation must meet the statutory deadline (ust. 25a–26). Recreational property is excluded. Foreign expenditure also needs the legal tax-information-exchange basis in ust. 27.

Loan repayment requires the taxpayer's qualifying loan taken before receipt of the sale revenue, including the listed refinancing chain, with an eligible EU/EEA/Swiss bank or credit union. Mixed-purpose loans and interest are apportioned under ust. 29. Ust. 30 prevents the specified reuse of other income-tax relief; ust. 30a expressly permits the qualifying loan on the property being sold, including the corresponding acquisition expenditure already recognised in the sale-income calculation. Do not turn a general double-use warning into a denial of that express rule. Failure to fulfil the declared conditions requires a corrected return, tax and interest under art. 30e ust. 7.

**Rounding.** The general rule rounds bases and tax to whole złoty, 50 grosze and above up. Tax Ordinance art. 63 § 1a instead rounds the art. 30a ust. 1 pkt 1–3 interest-type bases and tax UP to whole grosze; do not apply the whole-złoty rule to every investment receipt. Allocation of payments/overpayments/refunds and local fees also have statutory exceptions.

## Deadlines and filing

| What | When | Rule |
|---|---|---|
| PIT-8C from covered brokers and other information providers for 2026 | to the tax office by 1 February 2027; taxpayer by 1 March 2027. The statutory January/February month-ends fall on Sundays; apply the separate early-cessation rule where relevant | PIT Act art. 39 ust. 3, art. 42g; Tax Ordinance art. 12 § 5; holiday Act Dz.U. 2025 poz. 296 |
| PIT-38 for 2026 (securities, shares, funds, crypto, foreign dividends and interest) and payment | 15 February to 30 April 2027 | art. 45 ust. 1, 1a pkt 1, ust. 4 pkt 2 |
| PIT-39 for 2026 (property sold within five years), including a sale fully covered by the housing relief, and payment | 15 February to 30 April 2027 | art. 30e ust. 4, art. 45 ust. 1a pkt 3, ust. 4 pkt 4 |
| Solidarity levy (DSF-1) and payment | 30 April 2027; use the return-deadline window below | [PIT Act art. 30h ust. 3–4](https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf) |
| Withholding on Polish interest and dividends | at payment, by the payer | art. 41 ust. 4 |

**Solidarity levy: income basket and reporting window.** Art. 30h ust. 2 includes income taxed under art. 27 ust. 1, 9 and 9a, art. 30b, art. 30c and art. 30f, reduced by the art. 26 ust. 1 pkt 2/2a and art. 30c ust. 2 pkt 2 contributions actually deducted from those incomes, and the specified art. 30f ust. 5 deductions. Art. 30a dividends/interest and art. 30e property income are excluded. Under ust. 3, use income/deductions shown in the specified annual returns whose filing deadlines fall after the previous calendar year's DSF deadline and no later than the current year's deadline. The art. 34 ust. 7 annual payer calculation counts only where its tax is the tax due. The levy is 4% of the resulting excess above PLN 1,000,000, rather than 4% of all receipts.

The Ministry describes electronic and paper filing options. Its current property page lists the e-US mobile app and e-Deklaracje; do not assume PIT-39 has the same Twój e-PIT workflow as PIT-38. The current share/fund pages also list Twój e-PIT. Spouses cannot file PIT-38 or PIT-39 jointly; each reports their established ownership share, presumed equal where contrary evidence is absent (arts. 6 and 8). Art. 30b ust. 5 and art. 30e ust. 5 keep these incomes outside the scale joint-filing calculation.

## Penalties and interest

- **Late payment interest.** Use 200% of the NBP lombard rate plus 2 percentage points, at least 8%, with the rate changing on the lombard change date. Split overdue days across actual rate periods; no frozen March percentage is a current or future payment-period input. The 50% rate requires a legally effective correction filed no later than 6 months from the filing deadline, and payment within 7 days of that correction. Alternative settlement by overpayment/refund credit, set-off or transfer of property/rights under art. 66 requires an application within 7 days of the correction. Excluded are corrections filed after service of an audit-intention notice (or after tax-audit completion where no notice is required), after service of customs/fiscal-audit authorisation, or as a result of checking activities (Tax Ordinance art. 56a).
- **Housing relief not used.** Tax on the part that was claimed exempt, plus interest from the day after the original payment deadline (art. 30e ust. 7).
- **Fiscal Penal Code.** Evasion by non-disclosure or missing return, or false-return conduct, has amount-dependent criminal or petty-offence treatment where it endangers tax (arts. 54 and 56). Art. 56 § 4 separately addresses late or improperly electronic returns. Correction and voluntary disclosure have separate gateways: art. 16a requires a legally effective relevant correction, timely payment and no disqualifying preparatory proceedings. Art. 16 requires material disclosure, payment/forfeiture and timely notification before the specified official knowledge/investigation. Directing execution, ordering through another person's dependence and targeted instigation are separate § 6 exclusions. The group-organiser/director exclusion in pkt 3 has an exception only for notification with all group/association members. Simply acting before an authority action does not guarantee immunity.

## Cross-border points

- **Foreign gains.** Gains through a foreign broker are added to Polish gains; foreign tax is credited up to the Polish tax on that part (art. 30b ust. 5a-5b; for crypto ust. 5e-5f). No specific treaty result or general frequency assumption is established here; determine the actual instrument and treaty before treating foreign tax as creditable.
- **Foreign dividends and interest.** Apply the actual income category and treaty alongside art. 30a ust. 9: credit foreign income tax actually paid, up to the Polish 19% tax on that receipt, and disclose the amounts under ust. 11. This Polish credit rule does not itself establish a foreign refund entitlement or procedure. Keep evidence of the payment and assess any foreign recovery separately; do not infer a universal refund outcome from the difference between two rates.
- **Foreign property.** Gains on property abroad sold within five years are taxed in Poland unless a treaty exempts them; foreign tax is credited proportionally (art. 30e ust. 8-9).
- **Currency.** Art. 11a converts revenue, costs, deductible amounts/expenditure and foreign tax using each item's own preceding working-day NBP average rate. Establish the statutory recognition/payment date first, rather than using a bank settlement date for every item. No final 2026 form box mapping is asserted.
- **Moving abroad.** Unrealised gains may be taxed under the individual exit tax; see [pl-cross-border](pl-cross-border.md).

## Worked examples

### Example 1: shares, a carried loss and a US dividend

Piotr, a Polish resident, sold shares in 2026 for PLN 120,000. They cost PLN 90,000 including fees. He has a PLN 10,000 loss on shares from 2024 that he has not used yet. As the loss is under PLN 5,000,000 he deducts all of it in one go (art. 9 ust. 3 pkt 2). He also received a US dividend of PLN 2,000 gross through a foreign broker; the US withheld 15%, PLN 300.

Income on shares: 120,000 - 90,000 - 10,000 = PLN 20,000. Tax at 19%: PLN 3,800. On the dividend, Polish tax is 19% of 2,000 = PLN 380, less the US tax of PLN 300: PLN 80 more. Piotr pays PLN 3,880 with his PIT-38 by 30 April 2027.

The US PLN 300 is given tax paid. Its 15% fits the ordinary 1974 treaty art. 11 ust. 2 lit. b branch, subject to treaty residence, saving-clause and connected-establishment conditions; it is not a universal US withholding rate.

```oa-check
name: Piotr, PIT-38 2026, shares with carried loss and US dividend
inputs:
  revenue: 120000
  costs: 90000
  loss_2024: 10000
  dividend: 2000
  us_tax: 300
steps:
  - income: revenue - costs
  - loss_used: min(loss_2024, 5000000, income)
  - base: round(income - loss_used, 0)
  - tax_shares: round(base * 0.19, 0)
  - pl_div_tax: dividend * 0.19
  - div_extra: pl_div_tax - min(us_tax, pl_div_tax)
  - total: tax_shares + div_extra
expected:
  base: 20000
  tax_shares: 3800
  div_extra: 80
  total: 3880
```

### Example 2: crypto with carried costs, and a flat sold within five years

**Apply the statutory indexation.** Keep the original financial inputs and years. This worked calculation assumes documented purchase costs, no other improvements/depreciation or basis adjustments, and qualifying own-housing expenditure/ownership completed within the statutory period.

Anna bought crypto in 2025 for PLN 8,000 and sold nothing that year, so she reported PLN 8,000 of unused costs. In 2026 she buys more for PLN 20,000 and sells crypto for PLN 50,000. Income: 50,000 - 20,000 - 8,000 = PLN 22,000, tax PLN 4,180 on her PIT-38.

She also sells a flat bought in 2023 for PLN 500,000. The five years end on 31 December 2028, so the 2026 sale is within the taxable period. The price is PLN 720,000; agent and notary fees are PLN 20,000, leaving revenue of PLN 700,000. Indexed acquisition cost is 500,000 x 1.033 x 1.04 = PLN 537,160. Income is therefore PLN 162,840. By 2029 she spends PLN 420,000 on a new home meeting the listed own-housing-purpose, title and deadline conditions above. Exempt income is 162,840 x 420,000 / 700,000 = PLN 97,704; the taxable PLN 65,136 gives PLN 12,376 tax after whole-złoty rounding, due with PIT-39 by 30 April 2027.


```oa-check
name: Anna, 2026, crypto with carried costs and a flat with housing relief
inputs:
  crypto_revenue: 50000
  crypto_costs_2026: 20000
  crypto_costs_carried: 8000
  price: 720000
  sale_costs: 20000
  purchase_cost: 500000
  housing_spend: 420000
  index_2024: 103.3
  index_2025: 104.0
steps:
  - crypto_income: crypto_revenue - crypto_costs_2026 - crypto_costs_carried
  - crypto_tax: round(crypto_income * 0.19, 0)
  - property_revenue: price - sale_costs
  - indexed_cost: round(purchase_cost * index_2024 / 100 * index_2025 / 100, 2)
  - property_income: property_revenue - indexed_cost
  - exempt: property_income * min(housing_spend, property_revenue) / property_revenue
  - taxable: round(property_income - exempt, 0)
  - property_tax: round(taxable * 0.19, 0)
expected:
  crypto_income: 22000
  crypto_tax: 4180
  indexed_cost: 537160
  property_income: 162840
  exempt: 97704
  taxable: 65136
  property_tax: 12376
```

## Ask the client first

1. Were they resident in Poland for all of 2026? Any foreign brokers, exchanges or bank accounts?
2. The PIT-8C forms received, and for foreign accounts a list of every disposal with dates, proceeds, costs and currency.
3. Losses on securities from 2021-2025 already used, and crypto costs carried from 2025.
4. For property: the year of purchase or building (or of inheritance), the price, sale costs and improvements; was it used in a business?
5. Do they plan to spend the proceeds on a home, or repay a housing loan, by the end of 2029?
6. Does the art. 30h ust. 2 basket (art. 27 ust. 1/9/9a, 30b, 30c and 30f), after its specified contributions/deductions, exceed PLN 1,000,000 in the applicable return-deadline window? Exclude art. 30a dividends/interest and art. 30e property income.

## Sources

| Source | URL | Read on |
|---|---|---|
| Ministry own current property-sale guidance (including inheritance, depreciation, housing conditions and PIT-39) | https://podatki.gov.pl/podatki-osobiste/pit/informacje-podstawowe/co-jest-opodatkowane/zbycie-nieruchomosci | 2026-12-01 |
| Ministry own current share-sale guidance | https://podatki.gov.pl/podatki-osobiste/pit/informacje-podstawowe/co-jest-opodatkowane/zbycie-akcji | 2026-12-01 |
| Ministry own current fund-redemption guidance | https://podatki.gov.pl/podatki-osobiste/pit/informacje-podstawowe/co-jest-opodatkowane/zbycie-jednostek-uczestnictwa-w-funduszu-kapitalowym | 2026-12-01 |
| Ministry own loss-relief guidance | https://podatki.gov.pl/ulgi-i-odliczenia/odliczenie-straty-pit | 2026-12-01 |
| Historical PIT-38 brochure for tax year 2025, selected statutory definitions only; not final 2026 form instructions | https://www.podatki.gov.pl/media/11079/broszura-do-pit-38-za-2025-r.pdf | 2026-12-01 |
| Historical PIT-39 brochure for tax year 2025, selected basis/credit clauses; not final 2026 form instructions | https://www.podatki.gov.pl/media/qjxbmjh1/broszura-do-pit-39-za-2025-r.pdf | 2026-12-01 |
| PIT Act, consolidated text Dz.U. 2026 poz. 592 (art. 3, 9, 10, 11a, 17, 19, 21 ust. 1 pkt 131 and ust. 25-30a, 22, 23, 30a, 30b, 30e, 30h, 39, 41, 42g, 45) | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf | 2026-10-23 |
| Tax Ordinance, Dz.U. 2026 poz. 622 (art. 56, 56a, 63) | https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf | 2026-10-23 |
| Minister of Finance notice on late payment interest, M.P. 2026 poz. 269 | https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf | 2026-10-23 |
| Fiscal Penal Code, Dz.U. 2025 poz. 633 (art. 16, 16a, 54, 56) | https://api.sejm.gov.pl/eli/acts/DU/2025/633/text.pdf | 2026-10-23 |
| NBP base rates archive, historical locator only; no current numeric rate or March start certified here | https://static.nbp.pl/dane/stopy/stopy_procentowe_archiwum.xml | 2026-10-23 |
| PIT Act amendments after poz. 592: Dz.U. 2026 poz. 779, 846, 1079 (none touches art. 9, 21 ust. 1 pkt 131, 22 ust. 14-16, 30a, 30b, 30e or 45) | https://api.sejm.gov.pl/eli/acts/DU/2026/592/references | 2026-10-23 |
| Ministry of Finance, PIT forms (PIT-38, PIT-39) | https://www.podatki.gov.pl/podatki-osobiste/pit/formularze-pit | 2026-10-23 |

Additional passages read on 5 December 2026: [PIT592](https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf) residence/category rules, arts. 10, 11a, 17, 21 ust. 25–30a, 22 ust. 6f, 23 ust. 1 pkt 38d, 24 ust. 6 and 24, 30a–30b, 30e, 30h, 39, 41, 42g and 45. The completed PIT-amending sections of poz. 779, 846, 1079, 1098, 1123, 1287, 1347, 1354 and 1371 were checked for these dependencies; this does not certify every provision in those Acts or future form boxes. The already-quoted Fiscal Penal Code art. 16 organiser exception was applied without re-dating its earlier source read.

The indexation parameters come from the actual complete [GUS notice M.P. 2024 poz. 876](https://api.sejm.gov.pl/eli/acts/MP/2024/876/text.pdf) and [GUS notice M.P. 2025 poz. 1061](https://api.sejm.gov.pl/eli/acts/MP/2025/1061/text.pdf), read on 5 December. The corresponding GUS 2025 communication was also checked. Calendar rollovers use the actually read [holiday Act Dz.U. 2025 poz. 296](https://api.sejm.gov.pl/eli/acts/DU/2025/296/text.pdf) and the completed Tax Ordinance art. 12 § 5 quotation.

The limited US-dividend example uses the [Polish text of the 1974 treaty](https://podatki.gov.pl/media/fygbbhi0/19741008_usa_konwencja_tekst_polski.pdf), arts. 4, 5, 11 and 20 read on 5 December, and the selected US entry in the [Ministry treaty list](https://podatki.gov.pl/podatkowa-wspolpraca-miedzynarodowa/wykaz-umow-o-unikaniu-podwojnego-opodatkowania), updated 2 December. It does not establish a foreign refund procedure or an individual's unprovided treaty facts.

Not yet confirmed: final 2026 form box mappings and the actual interest percentage for a particular future payment period are not supplied. The original March/current-rate inference is withdrawn; use the statutory changing-rate method with the actual overdue-period rates. The historical 2025 brochures retain their stated year. Anna's original financial inputs are retained; her property formula and derived outputs now include the mandatory indexation.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-05. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `pl-capital-gains` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/pl-capital-gains. If neither is available, confirm every figure against the official source pages cited above before relying on it.
