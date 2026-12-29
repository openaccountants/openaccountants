---
name: lv-cross-border
description: "Hub skill for crossing the Latvian border in tax year 2026. Covers tax residence for individuals (declared home, or 183 days in any 12-month period, Law On Taxes and Fees section 14) and companies (incorporated under Latvian law); permanent establishment, including services over 30 days in any 6 months; Latvian-source income of non-residents; corporate income tax withholding on payments to non-residents (20% on management and consulting fees, 3% on real estate sales, 5% on real estate rent, 20% on all payments to low-tax or no-tax jurisdictions); treaty relief and the non-resident's net-basis refund report; foreign tax credit; the exit charge when assets leave Latvian taxing rights. Trigger on: moving to Latvia, leaving Latvia, non-resident, nerezidents, withholding tax Latvia, management fee withholding, low-tax jurisdiction, residence certificate, permanent establishment, exit tax. Out of scope: personal income tax detail (latvia-income-tax), corporate income tax (lv-corporate-income"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/lv-cross-border"
  jurisdiction: "LV"
  tax_year: "2026"
  last_updated: "2026-12-24"
---

# Latvia: cross-border tax for people and companies (2026) v0.4

> **Source-cited draft.** No accountant has reviewed this Guide yet. Use the 2026 working papers with the source and treaty limits below. The dates for annual filings in 2027 concern 2026 income.

This is the hub for the Latvian cross-border (XB) domain. It summarises and links rather than repeating other skills:

- Personal income tax, rates and the annual declaration: [latvia-income-tax](latvia-income-tax.md).
- Corporate income tax on distributed profit: [lv-corporate-income-tax](lv-corporate-income-tax.md).
- Social contributions: [latvia-social-contributions](latvia-social-contributions.md). Payroll: [latvia-payroll](latvia-payroll.md).
- VAT: [latvia-vat-return](latvia-vat-return.md). Overview: [lv-tax-overview](lv-tax-overview.md). Entity choice: [lv-company-formation](lv-company-formation.md).

Those skills are also for 2026. If one of them disagrees with this skill, check the law text cited here.

The laws are the Corporate Income Tax Law (Uzņēmumu ienākuma nodokļa likums, "CIT Law"), the Law On Personal Income Tax (likums "Par iedzīvotāju ienākuma nodokli", "PIT Law") and the Law On Taxes and Fees (likums "Par nodokļiem un nodevām", "LTF"). The tax authority is the State Revenue Service (Valsts ieņēmumu dienests, VID). Currency: euro.

## Who this applies to

**Individuals.** A person is Latvian resident if any one of these is true (LTF section 14(2)):

- their declared place of residence is in Latvia; or
- they stay in Latvia for 183 days or more in any 12-month period that starts or ends in the tax year; or
- they are a Latvian citizen employed abroad by the Latvian government.

**Part year under the 183-day test** (LTF section 14(3)):

- A person who was not resident in the previous year becomes resident from the date they first arrived in Latvia.
- A person who will not be resident in the following year stops being resident after the departure date. This only applies if after that date they have closer ties with another country than with Latvia: property owned abroad, family living abroad, or social insurance paid abroad.

A resident is taxed on income from Latvia and abroad. A non-resident is taxed only on income earned in Latvia (PIT Law section 2; LTF section 14(5)). Where a treaty sets a different rule, the treaty applies (PIT Law section 24(1)).

**Requesting a change of residence.** Registering an overseas address alone does not settle tax residence. Give [VID](https://www.vid.gov.lv/lv/rezidences-statusa-noteiksana) the requested date, travel dates for the relevant rolling twelve-month periods, evidence of closer personal and economic ties abroad and a certificate or equivalent confirmation of tax residence from the foreign tax authority. Exactly 183 days meets the domestic presence test even though the application guidance asks about stays longer than 183 days. Check treaty residence separately.

VID gives ten working days for registration or an update. This is a processing period. [VID’s departure guidance](https://www.vid.gov.lv/lv/latvijas-rezidenti-arvalstis) describes recognition on departure or on the foreign authority’s certified start date after review. Reconcile the recorded date with the domestic rule above for the period after departure. Resolve any discrepancy with VID before splitting income between periods.

For proof of Latvian residence, generate the [EDS certificate](https://www.vid.gov.lv/lv/latvijas-rezidenti-arvalstis) for the current year or an earlier year. For example, request a 2027 certificate from 2027 onwards. Recipients can verify the QR code or use the verification code with the registration number or personal code.

For treaty exemption or a reduced rate abroad, the EDS certificate identifies the person or company, calendar year and treaty country. It is valid without an electronic signature. If the foreign competent authority or payer requires it, obtain a signed, stamped paper certificate from VID. Non-EDS users can request a certificate from VID. [Regulation 178, paragraphs 17¹–17³](https://likumi.lv/ta/id/14132-kartiba-kada-piemerojami-starptautiskajos-ligumos-par-nodoklu-dubultas-uzliksanas-un-nodoklu-nemaksasanas-noversanu)

**Companies.** A taxpayer other than an individual is resident if it was, or had to be, formed and registered under Latvian law (LTF section 14(4)). Anyone else is a non-resident (section 14(5)). The CIT Law taxes three groups (CIT Law section 2(1)):

- domestic companies;
- permanent establishments of non-residents;
- foreign companies and other persons earning income in Latvia ("non-residents").

**Permanent establishment.** A permanent establishment of a non-resident is treated as a separate domestic taxpayer for every tax law. It must register with VID (LTF section 14(6)). It exists in either of two cases.

- **Fixed place test** (section 14(7)). All three conditions are met at once: the non-resident uses a specific place of business in Latvia, it is used permanently or set up to be, and it is used for business.
- **Activity test** (section 14(8)). The non-resident does at least one of these in Latvia, whether or not there is a fixed place:
  - uses a building site, or does construction, assembly or installation work, or supervises or advises on it;
  - uses equipment, rigs or special vessels to explore or extract natural resources, or supervises or advises on that;
  - provides services, including consulting, management and technical services, through its own staff or hired personnel, for more than 30 days in total in any 6-month period;
  - uses a person who holds, and regularly uses (more than once in a tax period), authority to conclude contracts in its name. The bill falls on the agent instead of the principal where the principal is in a low-tax or no-tax jurisdiction, or in a country outside the EU with no tax treaty in force with Latvia. In that case the person who holds and regularly uses the authority is the taxpayer ([LTF s. 14(8.1)](https://likumi.lv/ta/id/33946-par-nodokliem-un-nodevam)).

A treaty can give a narrower definition; read the treaty article before relying on section 14(8).

## Rates, bands and thresholds

| Item | Rate or amount | Year | Source URL |
|---|---|---|---|
| Corporate income tax rate on distributed and deemed distributed profit | 20% of the base; the taxable object is first divided by 0.8 | 2026 | [CIT Law ss. 3(1), 4(9)](https://likumi.lv/ta/id/292700-uznemumu-ienakuma-nodokla-likums) |
| Alternative rate on dividends of a company whose members are all individuals in the tax period in which the dividends are calculated (by choice) | 15%; object divided by 0.85; PIT of 6% withheld from the dividend. Covers calculated dividends only (s. 4(2)(1)(a)); deemed distributions stay at 20% after the 0.8 gross-up | 2026 (new, in force 1 January 2026) | CIT Law ss. 3(5), 4.2, 16(5); [PIT Law s. 15(5.1)](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli) |
| Withholding on fees for management and consulting services paid to a non-resident | 20% of the fee | 2026 | CIT Law s. 5(1)(1), (5); https://likumi.lv/ta/id/292700-uznemumu-ienakuma-nodokla-likums |
| Withholding on payment for sale of Latvian real estate by a non-resident (includes shares in a company more than 50% of whose assets are Latvian real estate) | 3% of the payment | 2026 | CIT Law s. 5(1)(2), (2); https://likumi.lv/ta/id/292700-uznemumu-ienakuma-nodokla-likums |
| Withholding on rent or lease of Latvian real estate paid to a non-resident | 5% of the payment | 2026 | CIT Law s. 5(1)(4); https://likumi.lv/ta/id/292700-uznemumu-ienakuma-nodokla-likums |
| Withholding on all payments and dividends to persons in low-tax or no-tax jurisdictions (except goods and listed EU or EEA securities bought at market price) | 20% | 2026 | CIT Law s. 5(6); https://likumi.lv/ta/id/292700-uznemumu-ienakuma-nodokla-likums |
| Withholding on interest and on intellectual property payments to persons in low-tax or no-tax jurisdictions | 20% each | 2026 | CIT Law s. 5(8); https://likumi.lv/ta/id/292700-uznemumu-ienakuma-nodokla-likums |
| Payer that failed to withhold: its own extra CIT | base ÷ 0.8 × the withholding rate | 2026 | CIT Law s. 5(11); https://likumi.lv/ta/id/292700-uznemumu-ienakuma-nodokla-likums |
| Non-resident's optional net-basis report on management fees, real estate sale or rent | 20% on income less proven costs; report within 12 months of the transaction | 2026 | CIT Law ss. 5(4), 17(17); https://likumi.lv/ta/id/292700-uznemumu-ienakuma-nodokla-likums |
| Personal income tax rate, progressive income up to the EUR 105,300 social insurance ceiling | 25.5% | 2026 | [Social Insurance Law §14(5)](https://likumi.lv/ta/id/45466-par-valsts-socialo-apdrosinasanu), PIT Law s. 15(2)(1); https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli |
| Personal income tax rate, progressive income above that ceiling | 33% | 2026 | PIT Law s. 15(2)(2); https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli |
| Additional rate on total annual income above EUR 200,000 | 3%, leaving out for 2025 to 2027 gains taxed at 20% on old unfinished deals (transitions 196 and 222) | 2026 | PIT Law s. 15.1(1); https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli |
| PIT on capital income and capital gains | 25.5% | 2026 | PIT Law s. 15(5); https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli |
| PIT on interest a non-resident individual earns in Latvia, unless exempt (see the list below) | 25.5% | 2026 | [PIT Law ss. 3(3)(11), 15(5), 17(12)](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli) |
| PIT on interest a Latvian-resident payer pays to an EU or EEA individual, where all three conditions in section 15(7.2) below are met | 5% | 2026 | [PIT Law s. 15(7.2)](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli) |
| PIT withheld from a non-resident individual's sale of Latvian real estate or other capital assets taxed under s. 3(3)(7.1), where the payer withholds | 3% of the payment | 2026 | PIT Law ss. 3(3)(7.1), 15(7), 17(12), (12.2); https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli |
| PIT on a non-resident artist's, athlete's or coach's income, and on author's fees for literary, scientific or artistic works, discoveries, inventions and industrial designs | 25.5% | 2026 | PIT Law ss. 3(3)(3), (12)(a), 15(7.1); https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli |
| PIT on other intellectual property payments to a non-resident individual | 5% | 2026 | PIT Law ss. 3(3)(12)(b), 15(8); https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli |
| PIT withheld on low-tax payments by resident individuals or non-residents required to file in Latvia, subject to the origin-of-goods exception and VID permission in §17(17)–(18) | 25.5% | 2026 | PIT Law s. 17(17); https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli |
| Optional rate for a foreign remote worker on a long-stay visa under Immigration Law s. 11(5), working for an employer or business registered in an OECD state | 15%, for 365 days from becoming resident | 2026 | PIT Law s. 15(19.2); https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli |
| Permanent establishment through services | more than 30 days in any 6-month period | 2026 | [LTF s. 14(8)(3)](https://likumi.lv/ta/id/33946-par-nodokliem-un-nodevam) |
| Individual residence day count | 183 days in any 12-month period starting or ending in the tax year | 2026 | LTF s. 14(2)(2); https://likumi.lv/ta/id/33946-par-nodokliem-un-nodevam |
| Late payment interest | 0.05% of the unpaid principal per day | 2026 | LTF s. 29(2); https://likumi.lv/ta/id/33946-par-nodokliem-un-nodevam |
| Penalty on tax understated, found in a tax audit | 20% if the understatement is 15% or less of the tax due; 30% if more; halved if conditions in s. 32(7) are met | 2026 | LTF s. 32(4), (5), (7); https://likumi.lv/ta/id/33946-par-nodokliem-un-nodevam |

## The taxable base

**Residents: income from Latvia and abroad.** An individual resident is taxed on worldwide income at the PIT Law rates; see [latvia-income-tax](latvia-income-tax.md). A Latvian company pays CIT only when it distributes profit or makes a deemed distribution (CIT Law section 4(2)). Profit earned abroad and kept in the company is not taxed until it is distributed.

**Non-resident individuals: income from Latvia only** (PIT Law section 3(3)). The main items:

- employment income for work in Latvia, including work for a foreign employer with no Latvian permanent establishment, and work abroad for a Latvian employer;
- professional services provided to Latvian residents or Latvian permanent establishments, in Latvia or abroad;
- income of artists, athletes and coaches from performing in Latvia, whoever receives it;
- board and council fees from a company registered in Latvia;
- income from using or selling Latvian real estate. For a share sale, test whether Latvian property directly or indirectly exceeds 50% of asset value at the start of the sale year or the previous year. If a property disposal taken into taxable income changed the proportion in the previous year, use only the sale-year opening balance. Exclude publicly traded financial instruments under §3(3)(7¹) before applying §3(4);
- income from disposing of other capital assets under section 11.9. Leave out publicly traded financial instruments and the government and municipal debt securities of Latvia or another EU or EEA state ([section 3(3)(7.1)](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli)). Shares in an ordinary Latvian company are an example. The rate is explained below;
- dividends and intellectual property payments, unless exempt under section 9;
- interest and similar income, unless exempt under section 9. Interest is outside Latvian tax where it comes from government or municipal securities of Latvia or another EU or EEA state, or from publicly traded financial instruments ([section 3(3)(11)](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli));
- Latvian pensions.

**Rate on real estate and other capital assets.** Where the payer withholds under section 17(12) or (12.2), the tax is 3% of the full payment, not of the gain ([section 15(7)](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli)). A resident individual who buys withholds only if they run a business and the payment belongs to it (section 17(12.2)). Where no tax was withheld, the seller must file a return (section 20(3)(2)). The tax is then 25.5% of the gain (sections 3(5), 11.9 and 15(5)). The capital gains return is due by the 15th of the month after the income (section 19(5.2)). For example, if a payer that must withhold pays EUR 50,000 for shares in an ordinary Latvian company, it withholds EUR 1,500. Check the treaty first.

**Publicly traded crypto.** From 1 January 2025 to 31 December 2027 a non-resident pays no Latvian tax on income from disposing of publicly traded cryptoassets ([PIT Law transition 203](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli)). Establish the date residence ended before using this for someone who has left Latvia.

**Interest at 5%.** The 5% rate in [section 15(7.2)](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli) needs all of the following. Other taxable interest pays 25.5%.

- The payment goes through an investment service provider, which includes a central securities depository. It is for a financial instrument whose issue was organised by an investment service provider supervised by the financial market supervisor.
- The recipient is resident in another EU or EEA state and is not acting as a business.
- The financial instrument is not publicly traded.

The payer withholds PIT from most of these items and pays it over by the 23rd of the following month (PIT Law section 17(12)). Latvian employers withhold on wages through payroll; see [latvia-payroll](latvia-payroll.md).

**Non-resident companies: income from Latvia** (CIT Law section 5(1)). Tax is withheld by Latvian residents (other than individuals) and by permanent establishments. It is withheld only where PIT has not been withheld from the same payment. Withholding applies to four groups of payment:

1. **Management and consulting fees: 20%.** These are services a non-resident provides, directly or through hired staff, to run a Latvian company or permanent establishment, or to advise it (section 5(5)).
2. **Real estate sale proceeds: 3%.** Where the buyer has no duty to withhold, the non-resident reports and pays 3% of the transaction value to VID within 30 days of the sale (section 5(3)).
   For corporate share disposals, use the opening balance sheet for the disposal reporting year and the previous reporting year. A direct or indirect Latvian property share above 50% in either year qualifies. Exclude §18 reorganisation transfers and EU or EEA publicly traded securities from that look-through rule. Check the separate fund and pension fund exceptions in CIT Law §5(7¹)–(7³).
3. **Real estate rent: 5%.**
4. **Payments to low-tax or no-tax jurisdictions: 20%** (section 5(6) and (8)). This applies to any payment, dividend, interest or royalty, including payments to a representative, to a third party's bank account, or by set-off. It does not apply to goods, or to listed EU or EEA securities, bought at market price. VID may allow a payer not to withhold under section 5(6) if the payer proves the payment is not made to reduce Latvian tax (section 5(9)). Check the operative jurisdiction list for the payment date before relying on this rule. The [Finance Ministry notice](https://likumi.lv/ta/id/366990-par-aktualo-zemu-nodoklu-vai-beznodoklu-valstu-un-teritoriju-sarakstu-) applies from 1 April 2026 and cannot establish the list for March. The permission in §5(9) covers §5(6) payments. Section 5(8) interest and IP withholding is separate and subject to the PIT withholding exception.

**Which list applies in 2026?** For the March case, the [earlier notice](https://www.vestnesis.lv/op/2024/207.28) and [Finance Ministry chronology](https://www.fm.gov.lv/lv/zemu-nodoklu-vai-beznodoklu-valstu-un-teritoriju-aktualais-saraksts) give Anguilla, Guam, American Samoa, the US Virgin Islands, Fiji, Russia, Palau, Panama, Samoa, Trinidad and Tobago, and Vanuatu. On 1 April remove Fiji, Samoa and Trinidad and Tobago, and add the Turks and Caicos Islands and Vietnam. American Samoa stayed on the list. [From 1 November](https://likumi.lv/ta/id/371710-par-aktualo-zemu-nodoklu-vai-beznodoklu-valstu-un-teritoriju-sarakstu) remove Panama and Vietnam too. Check for later notices before using the list in 2027.

Other payments to non-residents, such as ordinary dividends, interest and royalties to a company in a country not on the low-tax list, are not on the section 5(1) list. Latvia does not withhold CIT on them.

**Net-basis option.** A non-resident from an EU state or a treaty state that received a management fee, real estate proceeds or rent may file a report with VID. The report shows the costs related to that income, and tax is then charged at 20% on the net income (CIT Law section 5(4)). The report is due within 12 months of the transaction (section 17(17)). VID refunds the difference.

**Arriving.** An arriving individual is taxed at the normal rates from the date residence starts. One option is the optional 15% rate for foreign remote workers on the long-stay visa under Immigration Law section 11(5). It covers income from remote work for an employer registered in another OECD state, or from a business registered in an OECD state. It applies for 365 days from becoming resident (PIT Law section 15(19.2)). Income taxed at 15% gets no non-taxable minimum and no dependant or other personal relief (sections 12(9) and 13(3)). Compare it with the normal rates before choosing.

**Leaving: individuals.** We found no exit charge on individuals in the PIT Law. Check this point with one of our partner accountants. Check actual disposals and outstanding obligations separately. After residence ends, only Latvian-source income stays taxable. That includes Latvian rent, the sale of Latvian real estate, and the sale of shares in a real estate rich company. It also includes the sale of other capital assets under section 3(3)(7.1), such as shares in an ordinary Latvian company, with the exceptions listed above. From 1 January 2027 a resident who becomes non-resident and has income to settle through the annual return files in the ordinary windows under Deadlines below ([section 19(5.6)](https://likumi.lv/ta/id/373076-grozijumi-likuma-par-iedzivotaju-ienakuma-nodokli)).

**Leaving: companies (exit charge).** A transfer of assets out of Latvian taxing rights is a deemed distribution taxed at 20% after the 0.8 gross-up (CIT Law section 4(2)(2)). It covers three cases:

- **(i) Transfer to a foreign permanent establishment.** A Latvian taxpayer transfers an asset to its own permanent establishment abroad, and Latvia loses the right to tax that asset. If the book value is not the market value, market value is used (section 4(8.2)). If the asset is a fixed asset and the company keeps separate accounts for the establishment, its value enters the base gradually, as its depreciation is attributed to the establishment, and is taxed in the period in which the company distributes profit (section 4(8.2)). The company reports these assets in the return for the last month of the reporting year (section 16(4)).
- **(j) Transfer by a Latvian permanent establishment.** A non-resident's Latvian permanent establishment transfers an asset to its head office or to another permanent establishment abroad, and Latvia loses the right to tax that asset. Where the establishment moves a line of business abroad, the base is the market value of the transferred assets at the transfer date less the related liabilities transferred with them, excluding accrued liabilities for future expenses (section 4(13.1)).
- **(g) Stopping CIT.** A company that stops paying Latvian CIT without being liquidated, other than in a reorganisation where the assets stay in use in Latvia, is taxed as if it had been liquidated (sections 4(8.1), 17(20)). Start with the positive excess of equity over member contributions. On cessation without liquidation also include profit allocated to provisions and profit recorded off balance sheet (§4(8)–(8¹)).

The (i) and (j) items go into the base of the last tax period of the reporting year (section 4(5)). Temporary transfers of up to 12 months are excluded where the assets serve as securities financing, collateral, prudential capital or liquidity management (section 4(11.1)). We found no five-year instalment option for the exit charge in the CIT Law or LTF section 24. Check this point with one of our partner accountants. LTF §24(1)(3) allows up to five years only for tax, late interest and penalties assessed after a tax authority check. Under LTF §24(1)(1), the tax authority may agree a written payment schedule of up to one year from application. Submit a reasoned written request no later than five working days after the due date. A legal entity producing annual accounts must attach its balance sheet and profit and loss account as of the first day of the application month.

**EU exit-tax check.** Under [Directive 2016/1164, Articles 2(8), 5 and 11(4)–(5)](https://publications.europa.eu/resource/cellar/029ea67e-4d76-11e6-89bd-01aa75ed71a1.0006.03/DOC_1), the exit provisions apply from 1 January 2020. A transfer from a permanent establishment to its head office in another EU state that ends the first state’s right to tax the assets engages Article 5(1)(b). The Directive measures market value less tax value and provides a right to instalments over five years under Article 5(2)(b). For a business transfer under Article 2(8), the taxpayer must cease to have taxable presence in one state and acquire it in another without becoming tax resident there. If that transfer ends the first state’s right to tax the assets, Article 5(1)(d) and (2)(d) provide the same measure and five-year instalment right for an EU destination. The Article 11(4) derogation names Estonia. For an EEA destination outside the EU check the recovery-assistance condition. Check interest, guarantees and immediate recovery triggers under Article 5(3)–(4) before using any schedule. The limited temporary-transfer exclusion requires planned return within 12 months and a qualifying purpose under Article 5(7).

## Deadlines and filing

- **CIT withholding.** Withhold at payment and pay the tax into the single tax account by the 23rd of the following month (CIT Law section 16(1)). The Cabinet sets the form and deadlines for reporting payments and tax withheld to VID under section 16(2). The payment deadline alone does not establish when the report is due.
- **Report to VID.** Where Latvian CIT is withheld at payment to a non-resident company, [VID identifies Annex 6](https://www.vid.gov.lv/lv/media/20571/download?attachment=) as the payer’s report under Regulation 677. Select [UIeN pārskats par nerezidenta gūtajiem ienākumiem](https://www.vid.gov.lv/lv/nerezidentu-ienakumu-apliksana-ar-uin) under corporate income tax documents in EDS. Check that the status is **Pieņemts** (accepted). Confirm the applicable filing deadline separately. Keep the report distinct from the Annex 7 certificate of income and tax paid. VID requires matching figures and full payment before confirming the certificate.
- **Payments without withholding.** For a non-resident legal person paid amounts outside withholding under CIT Law section 5(1), [VID requires the annual Annex 6 report](https://www.vid.gov.lv/lv/biezak-uzdotie-jautajumi-katalogs/uznemumu-ienakuma-nodoklis) with the final month’s CIT return when that recipient’s total for the income type exceeds **EUR 5,000** in the reporting year. For example, ordinary dividends totalling exactly EUR 5,000 do not trigger this report for that income. Check the recipient and low-tax rules first. Do not apply this threshold to a payment subject to withholding or confuse it with the small-payment treaty documentation procedure below.
- **PIT withholding** from non-resident individuals: paid by the 23rd of the month after the payment month (PIT Law section 17(12)). The payer gives the non-resident a statement of the income and tax for the year (section 17(12.1)).
- **Real estate sold by a non-resident company to a buyer who does not withhold.** The seller reports and pays 3% within 30 days of the sale (CIT Law section 5(3)).
- **Net-basis report** by a non-resident: within 12 months of the transaction (CIT Law section 17(17)).
- **Monthly CIT return** (also for permanent establishments): by the 20th of the month after the tax period. Tax is paid by the 23rd (CIT Law section 17(1), (7)). A return for the last month of the reporting year is always required (section 17(3)).
- **Permanent establishment accounts.** Its reporting year is the calendar year. It files its balance sheet and profit and loss account within 4 months of the year end (CIT Law section 17(9)). If it stops trading, it files the return, balance sheet and profit and loss account within 20 days (section 17(10)).
- **Individual annual income declaration.** For 2026 income file from 1 March to 1 June 2027. Use 1 April to 1 July 2027 only if income under section 15(2) exceeds EUR 105,300. The 3% surcharge uses a separate total above EUR 200,000 that includes capital gains and the exempt section 9(1)(2¹) and (2²) amounts (PIT Law §§15¹ and 19(5)). It leaves out the old-deal gains described below. Apply the special non-resident filing rules first.
  - A non-resident who stops Latvian employment for an employer that is non-resident or has no Latvian permanent establishment and is not expected to return before year end files before leaving Latvia (section 19(5¹)).
  - A non-resident who stops earning Latvian income assessed through a return or takes a one-off payment and simultaneously ends economic ties files within 30 days after income ends. Capital gains without §20(3) relief have a separate return by the following month’s 15th (section 19(5²)).

For those two special declarations, pay non-capital tax by the 23rd of the filing month, or the following month’s 23rd when filed after the 20th in compliance with the rule. For capital returns use the 23rd of the filing month (§19(3²)).

**Payment dates for 2026 income.** For tax above EUR 1 on the annual return, the statutory dates are 23 June 2027 for progressive income up to EUR 105,300 and 23 July 2027 above it. Payment moves to the next working day if a deadline falls on a rest day or public holiday. Both 23 and 24 June are public holidays, so the first payment falls on **Friday 25 June 2027** under the ordinary calendar. The Cabinet deferred the proposal to move working days. Check for any later order before using that Friday. This adjustment concerns payment. [PIT Law §19(3)](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli), [LTF §29(3¹)](https://likumi.lv/ta/id/33946-par-nodokliem-un-nodevam), [Holidays Law §1](https://likumi.lv/ta/id/72608-par-svetku-atceres-un-atzimejamam-dienam) and [Cabinet minutes §44](https://www.vestnesis.lv/op/2026/121.4).

If the annual tax due exceeds EUR 640, the taxpayer may instead pay three equal amounts. Use 25 June under that calendar, 23 July and 23 August 2027 for the lower window, or 23 July, 23 August and 23 September 2027 for the upper window. [PIT Law §19(3)](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli)

**Old deals and the surcharge.** For 2025, 2026 and 2027, a gain taxed at 20% because the deal started by 31 December 2024 and was reported as unfinished does not count towards the EUR 200,000. This comes from a law of 10 December 2026, in force from 1 January 2027 ([transition 222](https://likumi.lv/ta/id/373076-grozijumi-likuma-par-iedzivotaju-ienakuma-nodokli), read with [PIT Law transition 196](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli)). Paragraph 39.19 of the [Form D instructions](https://likumi.lv/ta/id/302688-noteikumi-par-iedzivotaju-ienakuma-nodokla-deklaracijam-un-to-aizpildisanas-kartibu) still adds declared capital gains to line 21 without this exception. Check that EDS has left the gain out. If a 2025 return counted it, ask VID about a correction.

**Foreign income on a resident’s return.** When filing, include foreign income even if the person could have omitted the return with only qualifying EU wages. Under [VID’s instructions](https://www.vid.gov.lv/lv/latvijas-rezidenti-arvalstis), use D2 for ordinary progressive or exempt foreign income, including exempt EU wages. Foreign employment income from work aboard a ship used in international transport goes on D2¹. The ordinary foreign wage exemption does not cover that work. For reduced-rate foreign income with no minimum or reliefs, such as qualifying interest, use D1¹. Report foreign capital gains through the separate capital gains return for the period.

**Part-year residence.** For the 2026 return filed in 2027, use the [Form D instructions, paragraphs 39.19–39.20 and 68](https://www.vestnesis.lv/op/2025/205.15). If the person was non-resident for even one day, include in line 21 only the specified income arising during Latvian residence. Check each amount’s date under [PIT §16¹](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli). Receipt is the general rule, with exceptions. Establish the residence dates first. Do not assume a prorated threshold.

**Foreign wages on line 21.** The [general VID guidance, pp. 2–3](https://www.vid.gov.lv/lv/media/27931/download) includes certain exempt dividends and liquidation payments and generally excludes other exempt income. But paragraph 39.19 specifically includes foreign wages reported in D2 and exempt in Latvia when computing the excess, with a floor of zero. Reconcile this with [PIT §15¹](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli), the treaty and [VID’s foreign-income guidance](https://www.vid.gov.lv/lv/media/34181/download). Check the income type and send certified income and tax evidence to VID for review of any adjustment to the base or tax. Do not infer the final charge from the EDS calculation. Check this point with one of our partner accountants.

**Before submitting Form D.** [Paragraphs 39.18–39.21](https://likumi.lv/ta/id/302688-noteikumi-par-iedzivotaju-ienakuma-nodokla-deklaracijam-un-to-aizpildisanas-kartibu) put tax on professional sports wages on line 20 and the surcharge excess on line 21. Paragraph 39.21 nevertheless points to line 20 for the tax on line 22. [PIT §15¹(1)](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli) sets the surcharge at 3% of the excess over EUR 200,000, so work out line 22 as 3% of line 21, once line 21 leaves out any amount that should not be there. If EDS shows another figure, ask VID before submitting.

**Foreign tax on line 23.** For an ordinary D2 credit, confirm that §24(7) does not exempt the wages and that no treaty applies, treaty provisions were not applied or the treaty uses the credit method. Under [paragraphs 39.22.2 and 39.24](https://likumi.lv/ta/id/302688-noteikumi-par-iedzivotaju-ienakuma-nodokla-deklaracijam-un-to-aizpildisanas-kartibu), compare foreign tax paid in column 7 with tax on the foreign income in column 9 for each country. Include the lower amount in line 23. Latvia does not refund the part of an overpayment paid abroad. Check any surcharge adjustment separately.

**Tax withheld abroad.** Attach both the [document certified by the foreign tax authority and its Latvian translation](https://www.vid.gov.lv/lv/latvijas-rezidenti-arvalstis). The document must show the income type, amount and foreign tax paid. Confirm the taxable amount before claiming credit. The ordinary credit cannot exceed the Latvian tax on the corresponding foreign income. Check the treaty and any surcharge adjustment separately.

**Solidarity tax.** Use only the excess of the relevant annual Latvian social insurance base over EUR 105,300. Check Latvian cover for employers, workers including the specified foreign-employer cases, and self-employed people. A large capital gain or annual progressive income alone cannot establish that excess. Apply the person's contribution rate during the year. The final rate is 25%, of which 1 percentage point funds health, 14 go to pensions and 10 go to PIT. VSAA calculates overpayments by 1 June 2027 for 2026. VID refunds by 1 September 2027, to the employer alone where contributions are split. If the contribution rate was below 25%, settle the difference through the annual PIT return. For a matching PIT base, count the amount actually transferred to PIT as tax already paid and reduce the deductible contributions by that same amount. If a solidarity base is outside PIT, reduce the transfer shown on D line 7 accordingly and do not subtract that excluded part from line 6 ([Regulation 662 paragraphs 39.6–39.7](https://likumi.lv/ta/id/302688-noteikumi-par-iedzivotaju-ienakuma-nodokla-deklaracijam-un-to-aizpildisanas-kartibu)). [Solidarity Tax Law §§3–5, 6¹–7, 8¹](https://likumi.lv/ta/id/278636-solidaritates-nodokla-likums), [Social Insurance Law §14(5)](https://likumi.lv/ta/id/45466-par-valsts-socialo-apdrosinasanu) and [PIT Law §§1(3), 10(1¹⁰), 19(2⁵)](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli)

**EU/EEA non-resident pensions.** For income from 1 January 2025, test either more than 75% of total income earned in Latvia or worldwide income of the kinds Latvia taxes progressively no higher than the residence country's personal exemption or similar threshold. For the EUR 12,000 annual pension minimum, VSAA provisionally applies one twenty-fourth per relevant month (EUR 500). Claim the remaining eligible amount through the annual return with proof. The separate §13(4) relief exception also covers recipients of pensions awarded under Latvian law. [PIT Law §§12(5)–(5¹), (12⁴)–(12⁵), 13(4), 19(6), 20(3) and transition 209](https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli)

**Treaty relief on pensions paid by VSAA.** Check treaty entitlement separately from the pension minimum. For residents of another EU state, confirm residence under Regulations 883/2004 and 987/2009 through the competent institution’s E 202, E 203 or E 204 form or electronic P 2000, P 2100 or P 2200 document. For residents of countries with a bilateral social security agreement with Latvia, check the residence confirmation procedure in that agreement. [Regulation 178, paragraphs 16¹–16²](https://likumi.lv/ta/id/14132-kartiba-kada-piemerojami-starptautiskajos-ligumos-par-nodoklu-dubultas-uzliksanas-un-nodoklu-nemaksasanas-noversanu)

**Latvian residents claiming treaty exemption in Latvia.** Give VID written details of the income, the treaty provision and evidence that the exemption applies. Within 30 days of receipt VID must confirm in writing or give written reasons for refusal. For foreign pensions check the specific treaty, including any public service provision, and the [annual filing rules](latvia-income-tax.md). [Regulation 178, paragraph 17](https://likumi.lv/ta/id/14132-kartiba-kada-piemerojami-starptautiskajos-ligumos-par-nodoklu-dubultas-uzliksanas-un-nodoklu-nemaksasanas-noversanu) and [VID, foreign pensions, pp. 6–9](https://www.vid.gov.lv/lv/media/1921/download?attachment=)

## Penalties and interest

- **Late payment interest (nokavējuma nauda):** 0.05% of the unpaid principal for each day late, unless a specific tax law sets another rate (LTF section 29(2)). For taxes paid through the single tax account, it is calculated twice a month, on the 1st and the 15th. It is not charged if the late tax arrives by the last day of the month in which it fell due (section 29(2.1), (2.2)). It stops growing once it reaches two fifths of the late tax (section 29(7)). During an agreed payment schedule under section 24(1)(1) it runs at one quarter of the usual rate. Anything unpaid when the schedule ends goes back to the full rate for the whole period (section 24(7)).
- **Failure to withhold.** A payer that should have withheld CIT from a non-resident and did not must pay it as its own tax. The amount is the payment ÷ 0.8 × the withholding rate (CIT Law section 5(11)). Late withholding or late reporting also makes the payer liable under the LTF (CIT Law section 19(2)).
- **Understatement found in an audit.** The tax, interest to the audit start date and a penalty (LTF section 32(1)). The penalty is 20% of the undeclared tax where the understatement is 15% or less of the tax that should have been declared, and 30% where it is more (section 32(4), (5)). It is halved where the taxpayer met filing and payment deadlines, cooperated, and this is not a repeat breach (section 32(7)). Amounts assessed in an audit are due within 30 days of notification of the decision (section 32(8)).
- **Late returns** (LTF section 141). For 2026 multiply the statutory units by EUR 5 per unit under Administrative Liability Law §16(2). The [VID explanation](https://www.vid.gov.lv/lv/jaunums/10-junija-stasies-speka-grozijumi-tiesibu-aktos-kas-paredz-administrativo-atbildibu-par-sankciju-parkapsanu) and [Economics Ministry footnote 1](https://www.em.gov.lv/lv/autoru-darbu-izmantosanas-kartiba) confirm the unit value. The late-return bands and exception come from LTF §141.
  - 3 to 10 days late: warning, or 5 to 14 units (EUR 25 to 70). No penalty for one monthly or quarterly return filed up to 5 days late in the VID electronic system within 12 months;
  - 11 to 20 days late: 15 to 30 units (EUR 75 to 150);
  - 21 to 30 days late: 31 to 56 units (EUR 155 to 280);
  - more than 30 days late, or not filed: 57 to 140 units (EUR 285 to 700).

## Cross-border points

- **Treaty relief.** Check the specific treaty, dual-residence rule, article, entitlement and any limitation on benefits before applying an exemption or lower rate. A management fee qualifies as business profits only if the applicable treaty supports that classification and its permanent-establishment conditions are met. Follow [Cabinet Regulation 178](https://likumi.lv/ta/id/14132-kartiba-kada-piemerojami-starptautiskajos-ligumos-par-nodoklu-dubultas-uzliksanas-un-nodoklu-nemaksasanas-noversanu) for the procedure below.
  - **Ordinary relief.** The recipient certifies residence at payment and supplies Annex 1 by the payer’s annual report or PIT filing deadline. Paragraph 9¹ also allows Annex 1 parts I–IV with an equivalent foreign certificate meeting paragraph 14, including recipient identification, competent-authority confirmation of residence and entitlement, the relevant period, and English or a Latvian translation. The payer normally sends the evidence by EDS within one month after that deadline. If no annual report or PIT return is required, the respective limits are four and five months after reporting year end (paragraphs 3–5). Following approval apply relief from the requested date, ordinarily valid for five years unless shortened. An ineligible reduction can leave the payer liable for the shortfall and interest (paragraphs 5²–9, 13).
  - **Small amounts.** Where the single payment or cumulative payments to that recipient in the tax year do not exceed EUR 5,000, use the other state’s residence certificate or equivalent identifying the recipient and period. Under paragraphs 8 and 9³–9⁴ the payer attaches a copy to the return. No separate VID approval or Annex 1 is needed. The period is at most one year from issue.
  - **Refund.** If domestic withholding occurred without treaty relief, the recipient submits Annex 2 to VID within three years of payment. If the foreign authority cannot certify the form, submit completed parts I–IV and its qualifying alternative under paragraph 14. Answer a VID request for additional evidence within one month of notification or risk refusal (paragraphs 10–12).
  - **No permanent establishment under the treaty.** Where relief depends on a non-resident conducting Latvian business without a treaty establishment, submit certified Annex 3 in triplicate to VID within ten days of starting in Latvia. For the alternative in paragraph 12³ use parts I–III with the competent authority’s qualifying substitute if that authority cannot certify Annex 3 (paragraphs 12¹–12³).
- **Check domestic low-tax rules and the treaty separately.** The 20% under CIT Law section 5(6) and (8) applies "regardless of any provision of this law". Check the Cabinet list on the payment date, and check whether a treaty with that jurisdiction applies.
- **Foreign tax credit, individuals.** Latvian tax is reduced by the foreign tax paid, proved by documents confirmed by the foreign tax authority. The credit cannot exceed the Latvian tax on that foreign income (PIT Law section 24(3), (4)).
- **Employment abroad, individuals.** For ordinary employment outside the international shipboard rule, a resident’s wages are exempt in Latvia if all three are true (PIT Law section 24(7)):
  - the work is done in another EU or EEA state, or a treaty state;
  - the wages are subject to income tax there;
  - the worker is not personnel leased to a Latvian resident or to a Latvian permanent establishment.

  If the employer is Latvian, it must confirm to VID in writing, before the work abroad starts, that the wages are taxed abroad (section 24(7.1)).
- **Foreign tax credit, companies.** CIT on dividends is reduced by foreign tax paid on the foreign income in those dividends, proved by confirmed foreign documents (CIT Law section 15(1)). The credit is capped at the Latvian CIT on the foreign income, worked out country by country (section 15(2), (3)). Excess credit carries forward in date order (section 15(6)). A company may also reduce dividends in the base by income received from a foreign permanent establishment that was taxed abroad. This needs separate accounts for that establishment (section 15(4), (4.1)). It does not apply to an establishment in a low-tax jurisdiction (section 15(5)).
- **Controlled foreign companies.** A Latvian taxpayer includes in its base the profit of a foreign company it controls that comes from non-genuine arrangements (CIT Law section 6.1). Detail is in [lv-corporate-income-tax](lv-corporate-income-tax.md).
- **Transfer pricing.** Transactions with persons in low-tax jurisdictions are treated as related-party transactions for deemed distributions (CIT Law section 4(10)). The ordinary audit period is three years from the statutory payment deadline. Transfer-pricing and hybrid-mismatch checks use five years, including other taxes simultaneously checked and affected by those adjustments. Check the §16¹(2) exception (LTF §23(1)).
- **Social security.** For EU, EEA and Swiss cases under Regulations 883/2004 and 987/2009, establish the applicable system separately from tax residence. A [Latvian A1 certificate](https://www.vsaa.gov.lv/lv/sertifikata-vai-dokumenta-sociali-apdrosinatas-personas-statusa-saglabasanai-latvija-izsniegsana) confirms that Latvian rules apply and contributions are due in Latvia. Check its dates and any withdrawal or invalidation. See [latvia-social-contributions](latvia-social-contributions.md).

### Working in more than one country

Separate regular work in several EU states from a temporary posting. For [ordinary employment in multiple states](https://employment-social-affairs.ec.europa.eu/policies-and-activities/moving-working-europe/eu-social-security-coordination/frequently-asked-questions/faq-social-security-which-rules-apply-me_en), notify the institution where the worker resides. Assess the expected next 12 months. At least 25% of working time or pay in the residence state indicates substantial work there. Consider the whole pattern, especially if time and pay point to different results.

- Under the [Latvian agency’s guidance](https://www.vsaa.gov.lv/lv/darbibas-veiksana-divas-vai-vairak-es-dalibvalstis-vienlaicigi-vai-parmainus), substantial work in the residence state points to its system. Otherwise, for one employer, use the state of its registered office or place of business. Check where it makes key decisions and runs its central administration. Refer multiple employers, special occupations and exceptions for a separate determination.
- For regular self-employment in several EU states, assess substantial activity in the residence state using turnover, working time, number of services and remuneration. If substantial, use that state. Otherwise determine the centre of interest from the permanent registered business address, usual activity, duration, number of services provided and intentions in context. Refer mixed statuses.
- For temporary work in another covered EU or EEA state or Switzerland with continued Latvian insurance, [obtain A1 before work begins](https://www.vsaa.gov.lv/lv/sertifikata-vai-dokumenta-sociali-apdrosinatas-personas-statusa-saglabasanai-latvija-izsniegsana). For a posted employee, the employer applies. For self-employment, the worker applies. For regular employment in several states, follow VSAA’s application instructions when Latvia handles the request. The single employer applies for work on its behalf. Workers with multiple employers apply themselves.
- [A1 applications through Latvija.gov.lv](https://www.vsaa.gov.lv/lv/sertifikata-vai-dokumenta-sociali-apdrosinatas-personas-statusa-saglabasanai-latvija-izsniegsana) require an activated official e-address. If the portal cannot be used, the agency accepts securely signed email, post to its Contributions Department or in-person filing at a service centre. Ask the competent institution to decide which system applies.

## Worked examples

### Example 1: a Latvian SIA pays a German consulting company without a residence certificate

A Latvian SIA contracts for and pays a German GmbH a consulting fee of EUR 10,000 in March 2026. Assume the transaction and payment occur on the same day. The GmbH has no Latvian permanent establishment. It does not send a residence certificate before payment. Germany was outside the March list. Assume no treaty relief has been established at payment.

1. The fee is for consulting services to a Latvian company, so it falls under CIT Law section 5(1)(1) and (5).
2. The SIA withholds 20%: EUR 2,000. It pays EUR 8,000 to the GmbH and pays the EUR 2,000 to VID by 23 April 2026.
3. Had the SIA failed to withhold, its own extra CIT would be 10,000 ÷ 0.8 × 20% = EUR 2,500 (section 5(11)).
4. The GmbH is resident in an EU state. Within 12 months of the transaction it files the section 5(4) report, showing EUR 6,000 of costs related to the contract. Tax on the net income at 20% is EUR 800. The resulting domestic refund claim is EUR 1,200, subject to acceptance of the costs and report.
5. Check whether the fee is solely for ordinary consulting. For a treaty-entitled German enterprise earning that fee with no Latvian permanent establishment, Article 7 leaves tax on those profits to Germany. The alternative potential refund is EUR 2,000 in total. The EUR 5,000 shortcut is unavailable. Establish entitlement and follow Regulation 178 paragraph 10 within three years of payment. Do not combine the two claims.

**Treaty check for this example.** [The agreement, Articles 4, 5, 7, 12 and 14, and Protocol points 1 and 6](https://likumi.lv/ta/lv/starptautiskie-ligumi/id/788) distinguish ordinary technical, consulting or management services from payments for know-how. Separate any licence or information component. If payment depends on production, sales, demonstration or similar conditions linked to use of the information, review Article 12 before treating it as services. Article 14 concerns individuals. Check fixed places and agents habitually exercising authority to conclude contracts in the enterprise’s name under Article 5, including its exceptions. Withholding relief follows domestic law and the applicable procedures agreed by the two competent authorities.

Confirm treaty residence beyond mere source taxation. A dual-resident company needs competent-authority agreement to obtain residence-based relief. For dual-resident individuals under this treaty test permanent home, centre of vital interests if both, habitual abode if unresolved or neither, nationality if both or neither habitual abode, then mutual agreement if nationality does not resolve it.

For payments [from 1 January 2025](https://www.bundesfinanzministerium.de/Content/DE/Standardartikel/Themen/Steuern/Internationales_Steuerrecht/Staatenbezogene_Informationen/Laender_A_Z/Lettland/1998-04-06-Lettland-Abkommen-DBA.html) apply [Article 26A, inserted by the amending protocol, Articles 7–9](https://likumi.lv/ta/en/en/starptautiskie-ligumi/id/2027). Deny the benefit if all relevant facts reasonably indicate that obtaining it was a principal purpose of an arrangement or transaction producing it directly or indirectly, unless it is established that granting the benefit in those circumstances accords with the object and purpose of the relevant treaty provisions.

```oa-check
name: Consulting fee EUR 10,000 to a non-resident company (2026)
inputs:
  fee: 10000
  costs: 6000
steps:
  - withheld: fee * 0.20
  - net_paid: fee - withheld
  - payer_charge_if_not_withheld: fee / 0.8 * 0.20
  - tax_net_basis: (fee - costs) * 0.20
  - refund_net_basis: withheld - tax_net_basis
expected:
  withheld: 2000
  net_paid: 8000
  payer_charge_if_not_withheld: 2500
  tax_net_basis: 800
  refund_net_basis: 1200
```

### Example 2: a Finnish company's Riga branch moves its business line to Helsinki

A Finnish Oy has a registered permanent establishment in Riga. On 30 September 2026 it moves its whole software support line to the head office in Helsinki. The assets moved have a market value of EUR 300,000 at the transfer date. Liabilities of EUR 50,000 go with them, none of them provisions for future costs. After the move, Latvia can no longer tax those assets.

1. This is a transfer by a Latvian permanent establishment to its head office abroad, with loss of Latvian taxing rights. It is a deemed distribution (CIT Law section 4(2)(2)(j)).
2. Because a business line moves, the object is market value less the liabilities transferred: 300,000 − 50,000 = EUR 250,000 (section 4(13.1)).
3. Gross-up: 250,000 ÷ 0.8 = EUR 312,500 (section 4(9)).
4. CIT at 20%: EUR 62,500 (section 3(1)). This is the domestic computation. Test the asset transfer under [Directive 2016/1164](https://publications.europa.eu/resource/cellar/029ea67e-4d76-11e6-89bd-01aa75ed71a1.0006.03/DOC_1), Article 5(1)(b) and (2)(b). Moving one line to an existing head office does not establish that the company ceased to have taxable presence in Latvia and acquired it in Finland under Article 2(8). The EUR 50,000 of liabilities does not establish tax value under Article 5. Obtain the tax values and resolve the EU instalment issue before quoting a final payment amount or schedule.
5. The item goes in the return for the last tax period of the reporting year, December 2026, since a permanent establishment's year is the calendar year (sections 4(5), 17(9)). That return is due by 20 January 2027 (section 17(1)). Under the ordinary domestic timetable, tax falls due on 23 January 2027 (section 17(7)), a Saturday, so the payment day is the next working day, Monday 25 January 2027 (LTF section 29(3.1)). If the branch stops trading altogether, it files within 20 days of stopping (section 17(10)).

```oa-check
name: Branch moves business line abroad, market value EUR 300,000 (2026)
inputs:
  market_value: 300000
  liabilities: 50000
steps:
  - taxable_object: market_value - liabilities
  - grossed_up_base: taxable_object / 0.8
  - cit: grossed_up_base * 0.20
expected:
  taxable_object: 250000
  grossed_up_base: 312500
  cit: 62500
```

## Ask the client first

1. For a person: the declared place of residence, the exact arrival or departure date, the days in Latvia in each 12-month window, and where the family, property and social insurance are.
2. Which other country treats the person or company as resident, and which treaty applies.
3. For a payment abroad: what the payment is for (management or consulting, real estate, interest, royalty, goods), where the recipient is resident, and whether it holds a residence certificate in the Cabinet form before payment.
4. Whether the recipient or its jurisdiction is on the Cabinet low-tax list on the payment date.
5. For a foreign company: how many days its staff work in Latvia in any 6-month period, whether there is a site or office, and whether anyone signs contracts for it in Latvia.
6. For a company moving assets or a business abroad: what moves, its market value at the transfer date, the liabilities going with it, and whether Latvia keeps the right to tax it.

## Sources

| Source | URL | Read on |
|---|---|---|
| Regulation 178, paragraphs 16¹–17³, pension residence and treaty claims | https://likumi.lv/ta/id/14132-kartiba-kada-piemerojami-starptautiskajos-ligumos-par-nodoklu-dubultas-uzliksanas-un-nodoklu-nemaksasanas-noversanu | 2026-12-22 |
| VID, foreign pensions, pp. 6–9, updated 13 January 2026 | https://www.vid.gov.lv/lv/media/1921/download?attachment= | 2026-12-22 |
| Cabinet 615 amending 662, paragraphs 39.18–39.24 and 68 | https://www.vestnesis.lv/op/2025/205.15 | 2026-12-21 |
| PIT §§15¹, 16¹(1) and Cabinet 662 paragraphs 39.18–39.24 | https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli • https://likumi.lv/ta/id/302688-noteikumi-par-iedzivotaju-ienakuma-nodokla-deklaracijam-un-to-aizpildisanas-kartibu | 2026-12-21 |
| VID, general surcharge guidance pp. 2–3 and foreign-income adjustments | https://www.vid.gov.lv/lv/media/27931/download • https://www.vid.gov.lv/lv/media/34181/download | 2026-12-21 |
| VID, residents abroad, annual return and evidence, updated 10 September 2026 | https://www.vid.gov.lv/lv/latvijas-rezidenti-arvalstis | 2026-12-21 |
| Law of 10 December 2026 amending the PIT Law, in force from 1 January 2027: s. 19(5.6), transition 222 | https://likumi.lv/ta/id/373076-grozijumi-likuma-par-iedzivotaju-ienakuma-nodokli | 2026-12-24 |
| PIT Law ss. 3(3)(7.1), (11), 3(5), 12(9), 13(3), 15(5), (7), (7.2), 15.1, 17(12), (12.2), 19(5.2), 20(3), transitions 196 and 203 | https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli | 2026-12-24 |
| LTF ss. 14(8.1), 24(1), (7), 29(7) | https://likumi.lv/ta/id/33946-par-nodokliem-un-nodevam | 2026-12-24 |
| Cabinet Regulation 662, paragraphs 39.18–39.21 | https://likumi.lv/ta/id/302688-noteikumi-par-iedzivotaju-ienakuma-nodokla-deklaracijam-un-to-aizpildisanas-kartibu | 2026-12-24 |
| VID, tax residence status and processing time | https://www.vid.gov.lv/lv/rezidences-statusa-noteiksana | 2026-12-21 |
| VID, corporate income tax FAQ, Izmaksas nerezidentiem and 2026 dividend example | https://www.vid.gov.lv/lv/biezak-uzdotie-jautajumi-katalogs/uznemumu-ienakuma-nodoklis | 2026-12-20 |
| VID, non-resident CIT reporting in EDS, updated 8 October 2026 | https://www.vid.gov.lv/lv/nerezidentu-ienakumu-apliksana-ar-uin | 2026-12-20 |
| VID, Apliecinājuma apstiprināšana, II.2–3 and III, pp. 3–4 | https://www.vid.gov.lv/lv/media/20571/download?attachment= | 2026-12-20 |
| Social Insurance Law §14(5) and §18(1), annual ceiling and ordinary contribution rates | https://likumi.lv/ta/id/45466-par-valsts-socialo-apdrosinasanu | 2026-12-19 |
| Cabinet Regulation 662, paragraphs 39.6–39.7, solidarity adjustment | https://likumi.lv/ta/id/302688-noteikumi-par-iedzivotaju-ienakuma-nodokla-deklaracijam-un-to-aizpildisanas-kartibu | 2026-12-19 |
| Solidarity Tax Law §§3–5, 6¹–7, 8¹, insured excess, reconciliation and allocation | https://likumi.lv/ta/id/278636-solidaritates-nodokla-likums | 2026-12-19 |
| Holidays Law §1, Līgo and Jāņi | https://likumi.lv/ta/id/72608-par-svetku-atceres-un-atzimejamam-dienam | 2026-12-19 |
| Cabinet minutes §44, proposal 26-TA-1023 deferred | https://www.vestnesis.lv/op/2026/121.4 | 2026-12-19 |
| Law On Taxes and Fees §§14, 23–24, 29, 32 and 141, residence, payment dates, audit and penalties | https://likumi.lv/ta/id/33946-par-nodokliem-un-nodevam | 2026-12-19 |
| PIT Law §§1, 3, 10, 12, 13, 15, 15¹, 19, 20, 24 and transition 209, selected individual tests | https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli | 2026-12-19 |
| Cabinet Regulation 178, paragraphs 3–14, relief, payment evidence and refund procedure | https://likumi.lv/ta/id/14132-kartiba-kada-piemerojami-starptautiskajos-ligumos-par-nodoklu-dubultas-uzliksanas-un-nodoklu-nemaksasanas-noversanu | 2026-12-19 |
| EU exit tax, Articles 2(8), 5 and 11 | https://publications.europa.eu/resource/cellar/029ea67e-4d76-11e6-89bd-01aa75ed71a1.0006.03/DOC_1 | 2026-12-28 |
| Latvia–Germany treaty and original Protocol | https://likumi.lv/ta/lv/starptautiskie-ligumi/id/788 | 2026-12-20 |
| Amending protocol and German Finance Ministry commencement | https://likumi.lv/ta/en/en/starptautiskie-ligumi/id/2027 • https://www.bundesfinanzministerium.de/Content/DE/Standardartikel/Themen/Steuern/Internationales_Steuerrecht/Staatenbezogene_Informationen/Laender_A_Z/Lettland/1998-04-06-Lettland-Abkommen-DBA.html | 2026-12-20 |
| Finance Ministry, March list and change dates | https://www.vestnesis.lv/op/2024/207.28 • https://www.fm.gov.lv/lv/zemu-nodoklu-vai-beznodoklu-valstu-un-teritoriju-aktualais-saraksts | 2026-12-20 |
| Finance Ministry notice effective 1 November 2026 | https://likumi.lv/ta/id/371710-par-aktualo-zemu-nodoklu-vai-beznodoklu-valstu-un-teritoriju-sarakstu | 2026-12-20 |
| Finance Ministry low-tax notice effective 1 April 2026 | https://likumi.lv/ta/id/366990-par-aktualo-zemu-nodoklu-vai-beznodoklu-valstu-un-teritoriju-sarakstu- | 2026-12-19 |
| CIT Law §§3–5, 6¹, 15–17, selected non-resident payments, property, credits, exit and reporting tests | https://likumi.lv/ta/id/292700-uznemumu-ienakuma-nodokla-likums | 2026-12-19 |
| Corporate Income Tax Law (Uzņēmumu ienākuma nodokļa likums), consolidated text with amendments to 3 December 2025: ss. 1, 2, 3, 4, 4.2, 5, 6.1, 15, 16, 17, 19 | https://likumi.lv/ta/id/292700-uznemumu-ienakuma-nodokla-likums | 2026-10-24 |
| Law On Personal Income Tax (Par iedzīvotāju ienākuma nodokli), consolidated text with amendments to 3 December 2025: ss. 2, 3, 15, 15.1, 17, 19, 24 | https://likumi.lv/ta/id/56880-par-iedzivotaju-ienakuma-nodokli | 2026-10-24 |
| Law On Taxes and Fees (Par nodokļiem un nodevām), consolidated text: ss. 14, 23, 24, 29, 32, 141 | https://likumi.lv/ta/id/33946-par-nodokliem-un-nodevam | 2026-10-24 |
| VID and Economics Ministry, fine unit only | https://www.vid.gov.lv/lv/jaunums/10-junija-stasies-speka-grozijumi-tiesibu-aktos-kas-paredz-administrativo-atbildibu-par-sankciju-parkapsanu • https://www.em.gov.lv/lv/autoru-darbu-izmantosanas-kartiba | 2026-12-20 |
| Administrative Liability Law (Administratīvās atbildības likums), version in force from 1 January 2026: s. 16 | https://likumi.lv/ta/id/303007 | 2026-10-24 |

likumi.lv (the official legal acts portal of the publisher Latvijas Vēstnesis) and vid.gov.lv refused connections from our network on 23 and 24 October 2026 (direct requests and a browser both timed out). The original October texts were read from Internet Archive (web.archive.org) copies of the likumi.lv pages: the CIT Law captured on 4 October 2026, the LTF on 18 September 2026, the PIT Law on 1 September 2026, and the Administrative Liability Law (version from 1 January 2026) on 13 October 2025.

Not yet confirmed: later low-tax list changes after the November notice, whether Latvia gives the ATAD article 5(2) exit-tax instalments anywhere outside the CIT Law and LTF section 24 (none found in those texts); the remaining Cabinet reporting rules and deadlines outside the VID procedures described above; how VID applies the surcharge to exempt foreign wages and part-year residents; later amendments outside the selected current clauses and any subsequent Cabinet order moving the June working day; other treaty rates and tie-breakers, actual residence and the character of any mixed contract. Check this point with one of our partner accountants.

> Contributed by OpenAccountants.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-24. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `lv-cross-border` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/lv-cross-border. If neither is available, confirm every figure against the official source pages cited above before relying on it.
