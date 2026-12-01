---
name: pl-capital-gains
description: "Polish tax on investment income and capital gains of individuals for tax year 2026: the 19% flat tax on interest and dividends (PIT Act art. 30a) and on gains from shares, securities, derivatives and fund units (art. 30b), 19% on crypto-asset gains with unused costs carried forward without limit (art. 30b ust. 1a), losses on securities over five years, 19% on property sold within five years of the end of the year of purchase (art. 30e) and the housing relief (art. 21 ust. 1 pkt 131), credit for foreign tax (art. 30a ust. 9, art. 30b ust. 5a and 5e), the 4% solidarity levy, and the PIT-38 and PIT-39 returns due 30 April 2027. Trigger on: Belka tax, podatek od zysków kapitałowych, PIT-38, PIT-39, PIT-8C, kryptowaluty podatek, sprzedaż mieszkania przed 5 latami, ulga mieszkaniowa. Out of scope: business income (pl-income-tax), non-residents and exit tax (pl-cross-border), companies (pl-cit-corporate-tax)."
version: 1.4
jurisdiction: PL
tax_year: 2026
last_updated: 2026-12-01
category: international
license: AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)
tier: 2
domain: income-tax
type: computation
---

# Poland: capital gains and investment income of individuals (2026)

This skill covers the flat 19% taxes on an individual's savings, investments, crypto-assets and private property sales. It links to the other Poland skills and does not repeat them:

- [pl-income-tax](pl-income-tax.md): the scale, the flat tax on business income, ryczałt, residence basics and the solidarity levy return (DSF-1).
- [pl-cross-border](pl-cross-border.md): non-residents, withholding on payments abroad, treaty relief and the individual exit tax.
- [pl-cit-corporate-tax](pl-cit-corporate-tax.md): companies, including dividends paid by a Polish company.

**Which text of the law.** PIT Act (ustawa o podatku dochodowym od osób fizycznych), consolidated text Dz.U. 2026 poz. 592. Tax Ordinance, Dz.U. 2026 poz. 622.

**Source holds.** Do not use the unverified residence/business gateways, FIFO and investment-category exceptions, the full foreign-dividend/treaty treatment, solidarity levy, current interest-rate timing or nominal PIT-8C calendar deadline as established filing outcomes. Some retained rules have only a historical form quotation and the earlier review's matching 2026 statutory scope; those quotations do not establish final 2026 form box numbers. Anna's property tax output is specifically held pending acquisition-cost indexation and any other required basis adjustment. The readable Ministry guidance supports the bounded property, share and fund rules below; the stopped statutory source has not been recovered.

## Who this applies to

- **Residents.** Individuals resident in Poland pay on worldwide investment income and gains (PIT Act art. 3 ust. 1). Residence tests are in [pl-income-tax](pl-income-tax.md).
- **Non-residents.** They pay only on Polish-source income, subject to treaties. A treaty rate or exemption needs a certificate of residence (art. 30b ust. 3). See [pl-cross-border](pl-cross-border.md).
- **Private investors only.** Gains on shares and securities made in a business are business income, not art. 30b income (art. 30b ust. 4). Property sold in a business, or by a developer, is outside art. 30e (art. 30e ust. 6).
- **Out of scope.** Individual savings accounts (IKE, IKZE, PPK), CFC income (art. 30f), the exit tax on unrealised gains (art. 30da) and inheritance and gift tax.

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source |
|---|---|---|---|
| Interest, bond discount, deposit income, dividends, fund distributions | 19% of the revenue, no costs | 2026 | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf (art. 30a ust. 1 pkt 1-5) |
| Gains on securities, derivatives, shares, cooperative shares, contributions in kind, fund units | 19% of income (revenue minus costs) | 2026 | same, art. 30b ust. 1-2 |
| Gains on crypto-assets (waluty wirtualne) | 19% of income | 2026 | same, art. 30b ust. 1a-1b |
| Private sale of property or property rights within five years from the end of the year of purchase or building | 19% of income | 2026 | same, art. 10 ust. 1 pkt 8, art. 30e ust. 1 |
| Private sale of other things (for example a car) within six months from the end of the month of purchase | taxed on the scale with other income | 2026 | same, art. 10 ust. 1 pkt 8 lit. d |
| Housing relief: time to spend the sale proceeds on own housing | the year of sale and the next three years | 2026 | same, art. 21 ust. 1 pkt 131 |
| Loss carry-forward, securities and shares | 5 years; at most 50% of the loss a year, or one deduction up to PLN 5,000,000 | 2026 | same, art. 9 ust. 3, 6 |
| Solidarity levy (danina solidarnościowa) | 4% of income above PLN 1,000,000, art. 30b income included | 2026 | same, art. 30h ust. 1-2 |
| Late payment interest | March 2026 notice: 10.50% ordinary / 5.25% reduced; start and later applicability held | 2026 | https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf; Tax Ordinance art. 56 § 1 |

## The taxable base

**Interest and dividends (art. 30a).** Tax is 19% of the gross amount; no costs are deducted. Where the Polish payer has correctly withheld the final tax, the ordinary withholding mechanism applies. Do not treat this as a universal exemption from reporting: unwithheld tax and foreign receipts require separate assessment. Interest, dividends and fund distributions from abroad are reported in the PIT-38, with the foreign tax credited up to 19% (art. 30a ust. 9 and 11, art. 45 ust. 3b-3c).

**Securities, shares and funds (art. 30b).** Income is the year's total revenue from disposals minus the costs of acquiring what was sold (art. 30b ust. 2, art. 22 ust. 1f, art. 23 ust. 1 pkt 38). Fees and commissions count as costs. Where the units sold cannot be identified, the earliest bought are treated as sold first (FIFO), separately for each investment account (art. 30b ust. 7-7a). This income is not added to scale or flat-tax income (art. 30b ust. 5). Losses on securities, shares, derivatives and fund units are carried forward five years under art. 9 ust. 3 and 6 against income of the same source. A broker may issue PIT-8C, but the absence of that information does not remove the investor's own filing duty. Qualifying IPO and older-share exemptions have specific eligibility and reporting treatment. Fund redemption losses first enter the shared income/loss system from 2024; a pre-2024 redemption loss cannot simply be carried into that system.

**Crypto-assets (art. 30b ust. 1a).** Income is revenue from exchanging crypto for money, goods, services or other property rights, minus documented acquisition and disposal costs (art. 17 ust. 1f, art. 22 ust. 14). Crypto-to-crypto swaps are not a disposal and give no cost (art. 23 ust. 1 pkt 38d). Costs not used in the year (because they exceed revenue) are carried to the next year with no time limit (art. 22 ust. 16); there is no "loss" in the art. 9 sense (art. 9 ust. 3a pkt 2). Crypto income is taxed separately from other art. 30b income (art. 30b ust. 5d), but both go on the PIT-38. Costs must be reported even in a year with no crypto revenue (art. 30b ust. 6a).

**Property sold within five years (art. 30e).** The ordinary five-year clock runs from the end of the acquisition/building year. For inherited property it uses the deceased's acquisition/building year, not automatically the heir's inheritance year. Revenue is the contract price minus the costs of sale, such as agent and notary fees (art. 19 ust. 1). The income calculation subtracts allowable documented acquisition/building costs and qualifying improvements, then ADDS BACK depreciation already taken; depreciation does not increase the deductible cost. Do not equate an unadjusted cash purchase price with the final allowable tax basis: acquisition-cost indexation and its applicable year/indices must be resolved. For inherited property the deceased's documented acquisition/building expenditure and the proportionate estate burdens can also count. Gift and inheritance cases can include the proportionate inheritance/gift tax paid and evidenced value-increasing improvements (art. 22 ust. 6c–6d; the specific indexation dependency remains held). Losses on property cannot be carried forward (art. 9 ust. 3a pkt 1).

**Housing relief (art. 21 ust. 1 pkt 131).** The exempt part of the income is income x (housing spending / revenue). Qualifying spending is made from the day of sale to the end of the third year after the year of sale on buying or building a home or land for one, renovating one's own home, or repaying a housing loan taken before the sale, in the EU, EEA or Switzerland (art. 21 ust. 25-30a). The holiday-home and pre-sale loan eligibility conditions require their full statutory gateway; do not infer every housing-labelled expenditure qualifies. Foreign EU/EEA/Swiss spending also requires the tax authority to be able to obtain tax information under the applicable agreements. If the money is not spent as declared, the seller files a correction and pays tax with interest (art. 30e ust. 7).

**Rounding.** The general rule rounds bases and tax to whole złoty, 50 grosze and above up. Tax Ordinance art. 63 § 1a instead rounds the art. 30a ust. 1 pkt 1–3 interest-type bases and tax UP to whole grosze; do not apply the whole-złoty rule to every investment receipt. Allocation of payments/overpayments/refunds and local fees also have statutory exceptions.

## Deadlines and filing

| What | When | Rule |
|---|---|---|
| PIT-8C from Polish brokers and other payers | nominal end of February 2027; 28 February is a Sunday, so do not use it as an established final deadline without applying the working-day rule | PIT Act art. 39 ust. 3, art. 42g ust. 1 |
| PIT-38 for 2026 (securities, shares, funds, crypto, foreign dividends and interest) and payment | 15 February to 30 April 2027 | art. 45 ust. 1, 1a pkt 1, ust. 4 pkt 2 |
| PIT-39 for 2026 (property sold within five years), including a sale fully covered by the housing relief, and payment | 15 February to 30 April 2027 | art. 30e ust. 4, art. 45 ust. 1a pkt 3, ust. 4 pkt 4 |
| Solidarity levy (DSF-1) and payment | 30 April 2027 | art. 30h ust. 4 |
| Withholding on Polish interest and dividends | at payment, by the payer | art. 41 ust. 4 |

The Ministry describes electronic and paper filing options. Its current property page lists the e-US mobile app and e-Deklaracje; do not assume PIT-39 has the same Twój e-PIT workflow as PIT-38. The current share/fund pages also list Twój e-PIT. Spouses cannot file PIT-38 or PIT-39 jointly; each files their own share (art. 6 ust. 1; joint filing in art. 6 ust. 2 covers scale income only, and art. 30b ust. 5 and art. 30e ust. 5 keep this income separate).

## Penalties and interest

- **Late payment interest.** The March notice publishes 10.50% ordinary and 5.25% reduced annual rates; the original 5 March start and continued applicability remain held. The general formula is 200% of the lombard rate plus 2 points, minimum 8%, changing on the lombard change date. The 50% reduction requires a legally effective correction within 6 months and payment within 7 days of that correction, subject to the specified alternative-settlement and audit/checking exclusions (Tax Ordinance art. 56–56d).
- **Housing relief not used.** Tax on the part that was claimed exempt, plus interest from the day after the original payment deadline (art. 30e ust. 7).
- **Fiscal Penal Code.** Evasion by non-disclosure or missing return, or false-return conduct, has amount-dependent criminal or petty-offence treatment where it endangers tax (Fiscal Penal Code art. 54, 56). Art. 56 § 4 separately addresses late or improperly electronic returns. Correction and voluntary disclosure have separate gateways: art. 16a requires a legally effective relevant correction, timely payment and no disqualifying preparatory proceedings; art. 16 requires material disclosure and payment/forfeiture conditions, with official-knowledge/investigative and organiser exclusions. Simply acting before an authority action does not guarantee immunity.

## Cross-border points

- **Foreign gains.** Gains through a foreign broker are added to Polish gains; foreign tax is credited up to the Polish tax on that part (art. 30b ust. 5a-5b; for crypto ust. 5e-5f). No specific treaty result or general frequency assumption is established here; determine the actual instrument and treaty before treating foreign tax as creditable.
- **Foreign dividends and interest.** Polish tax is 19% of the gross amount, less foreign tax paid, capped at 19% (art. 30a ust. 9). Where the foreign country withheld more than the treaty rate, the excess is claimed back there, not in Poland.
- **Foreign property.** Gains on property abroad sold within five years are taxed in Poland unless a treaty exempts them; foreign tax is credited proportionally (art. 30e ust. 8-9).
- **Currency.** The retained art. 11a rule converts each revenue, cost and foreign-tax payment using its own preceding business day's NBP average rate. The quoted form publication is expressly for 2025; a final 2026 form or box mapping is not asserted.
- **Moving abroad.** Unrealised gains may be taxed under the individual exit tax; see [pl-cross-border](pl-cross-border.md).

## Worked examples

### Example 1: shares, a carried loss and a US dividend

Piotr, a Polish resident, sold shares in 2026 for PLN 120,000. They cost PLN 90,000 including fees. He has a PLN 10,000 loss on shares from 2024 that he has not used yet. As the loss is under PLN 5,000,000 he deducts all of it in one go (art. 9 ust. 3 pkt 2). He also received a US dividend of PLN 2,000 gross through a foreign broker; the US withheld 15%, PLN 300.

Income on shares: 120,000 - 90,000 - 10,000 = PLN 20,000. Tax at 19%: PLN 3,800. On the dividend, Polish tax is 19% of 2,000 = PLN 380, less the US tax of PLN 300: PLN 80 more. Piotr pays PLN 3,880 with his PIT-38 by 30 April 2027.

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

**Property output held.** The original cash purchase price, dates and worksheet remain unchanged below. The property part uses PLN 500,000 without acquisition-cost indexation. It therefore demonstrates the original arithmetic, not an established final tax liability. Resolve the applicable indexation/basis adjustment before using PLN 15,200 or any replacement figure in a return.

Anna bought crypto in 2025 for PLN 8,000 and sold nothing that year, so she reported PLN 8,000 of unused costs. In 2026 she buys more for PLN 20,000 and sells crypto for PLN 50,000. Income: 50,000 - 20,000 - 8,000 = PLN 22,000, tax PLN 4,180 on her PIT-38.

She also sells a flat bought in 2023 for PLN 500,000. The five years end on 31 December 2028, so the 2026 sale is taxed. The price is PLN 720,000; agent and notary fees are PLN 20,000, so revenue is PLN 700,000 and income PLN 200,000. By 2029 she spends PLN 420,000 on a new home. The exempt part is 200,000 x 420,000 / 700,000 = PLN 120,000. The taxable PLN 80,000 bears PLN 15,200 at 19%, due with her PIT-39 by 30 April 2027.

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
steps:
  - crypto_income: crypto_revenue - crypto_costs_2026 - crypto_costs_carried
  - crypto_tax: round(crypto_income * 0.19, 0)
  - property_revenue: price - sale_costs
  - property_income: property_revenue - purchase_cost
  - exempt: property_income * min(housing_spend, property_revenue) / property_revenue
  - taxable: round(property_income - exempt, 0)
  - property_tax: round(taxable * 0.19, 0)
expected:
  crypto_income: 22000
  crypto_tax: 4180
  exempt: 120000
  taxable: 80000
  property_tax: 15200
```

## Ask the client first

1. Were they resident in Poland for all of 2026? Any foreign brokers, exchanges or bank accounts?
2. The PIT-8C forms received, and for foreign accounts a list of every disposal with dates, proceeds, costs and currency.
3. Losses on securities from 2021-2025 already used, and crypto costs carried from 2025.
4. For property: the year of purchase or building (or of inheritance), the price, sale costs and improvements; was it used in a business?
5. Do they plan to spend the proceeds on a home, or repay a housing loan, by the end of 2029?
6. Total 2026 income above PLN 1,000,000 across scale, flat-tax and capital income (solidarity levy)?

## Sources

| Source | URL | Read on |
|---|---|---|
| Ministry own current property-sale guidance (including inheritance, depreciation, housing conditions and PIT-39) | https://podatki.gov.pl/podatki-osobiste/pit/informacje-podstawowe/co-jest-opodatkowane/zbycie-nieruchomosci | 2026-12-01 |
| Ministry own current share-sale guidance | https://podatki.gov.pl/podatki-osobiste/pit/informacje-podstawowe/co-jest-opodatkowane/zbycie-akcji | 2026-12-01 |
| Ministry own current fund-redemption guidance | https://podatki.gov.pl/podatki-osobiste/pit/informacje-podstawowe/co-jest-opodatkowane/zbycie-jednostek-uczestnictwa-w-funduszu-kapitalowym | 2026-12-01 |
| Ministry own loss-relief guidance | https://podatki.gov.pl/ulgi-i-odliczenia/odliczenie-straty-pit | 2026-12-01 |
| Historical PIT-38 brochure for tax year 2025, selected statutory definitions only; not final 2026 form instructions | https://www.podatki.gov.pl/media/11079/broszura-do-pit-38-za-2025-r.pdf | 2026-12-01 |
| Historical PIT-39 brochure for tax year 2025, selected basis/credit clauses; current-year indexation remains held | https://www.podatki.gov.pl/media/qjxbmjh1/broszura-do-pit-39-za-2025-r.pdf | 2026-12-01 |
| PIT Act, consolidated text Dz.U. 2026 poz. 592 (art. 3, 9, 10, 11a, 17, 19, 21 ust. 1 pkt 131 and ust. 25-30a, 22, 23, 30a, 30b, 30e, 30h, 39, 41, 42g, 45) | https://api.sejm.gov.pl/eli/acts/DU/2026/592/text.pdf | 2026-10-23 |
| Tax Ordinance, Dz.U. 2026 poz. 622 (art. 56, 56a, 63) | https://api.sejm.gov.pl/eli/acts/DU/2026/622/text.pdf | 2026-10-23 |
| Minister of Finance notice on late payment interest, M.P. 2026 poz. 269 | https://api.sejm.gov.pl/eli/acts/MP/2026/269/text.pdf | 2026-10-23 |
| Fiscal Penal Code, Dz.U. 2025 poz. 633 (art. 16, 16a, 54, 56) | https://api.sejm.gov.pl/eli/acts/DU/2025/633/text.pdf | 2026-10-23 |
| NBP base rates archive (lombard rate 4.25% from 5 March 2026) | https://static.nbp.pl/dane/stopy/stopy_procentowe_archiwum.xml | 2026-10-23 |
| PIT Act amendments after poz. 592: Dz.U. 2026 poz. 779, 846, 1079 (none touches art. 9, 21 ust. 1 pkt 131, 22 ust. 14-16, 30a, 30b, 30e or 45) | https://api.sejm.gov.pl/eli/acts/DU/2026/592/references | 2026-10-23 |
| Ministry of Finance, PIT forms (PIT-38, PIT-39) | https://www.podatki.gov.pl/podatki-osobiste/pit/formularze-pit | 2026-10-23 |

Not yet confirmed: the held residence/business and investment-category gateways, FIFO, crypto-swap cost rule, full current foreign-dividend/treaty relief, solidarity levy, PIT-8C working-day deadline and current interest chain require complete operative proof. The 2025 PIT-39 brochure describes acquisition-cost indexation, but its complete 2026 applicability and required indices have not been established here; Anna's final property output is non-usable. Historical PIT-38/PIT-39 form quotations retain their 2025 scope and are not represented as final 2026 forms.
