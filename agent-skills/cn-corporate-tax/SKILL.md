---
name: cn-corporate-tax
description: "当被问及中国企业所得税（CIT）相关事宜时使用本技能。触发关键词包括：\"中国企业所得税\"、\"CIT 25%\"、\"小型微利企业\"、\"高新技术企业 15%\"、\"研发费用加计扣除 200%\"、\"年度汇算清缴企业所得税\"、\"季度预缴企业所得税\"、\"海南自贸港 15%\"、\"横琴粤澳 15%\"、\"非居民企业预提所得税\"、\"支柱二 全球最低税\"。覆盖《中华人民共和国企业所得税法》25%标准税率、小型微利企业优惠（符合条件且全年应纳税所得额不超过300万元的企业，全部应纳税所得额的实际税负为5%）、高新技术企业15%税率、技术先进型服务企业15%、研发费用加计扣除（一般及制造业100%加计、集成电路与工业母机120%加计）、区域性税率优惠（海南、横琴、前海、上海临港、西部大开发）、非居民企业预提所得税、反避税与转让定价、季度预缴与5月31日前年度汇算清缴。Trigger also on: \"China CIT\", \"China corporate income tax\", \"small low-profit enterprise China\", \"HNTE 15%\", \"R&D super deduction\", \"advanced technology service enterprise\", \"Hainan Free Trade Port 15%\", \"Hengqin 15%\", \"China withholding tax\", \"China Pillar Two GloBE\". 不在范围：个人所得税（见 china-pit）、增值税（见 cn-vat）、消费税、关税、契税、印花税、土地增值税、银行/保险/石油/采矿特殊行业、合并纳税、信托与合伙企业穿透、税收居民身份认定争议。在处理任何中国企业所得税事项前，必须先阅读本技能。"
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/cn-corporate-tax"
  jurisdiction: "CN"
  tax_year: "2026"
  last_updated: "2026-11-27"
---

# China Enterprise Income Tax (企业所得税): rates, small low-profit enterprises, HNTE and regional 15%, R&D super-deduction, withholding, losses and filing for 2026

## Who this applies to

### Scope and who this is for ([CIT Law](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [Implementation Regulations](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html))

This skill covers mainland China Enterprise Income Tax (CIT, 企业所得税) for tax year 2026, which is the calendar year 1 January to 31 December 2026. It is for companies and other enterprises, and for their advisers, who prepare or review quarterly prepayments, the annual settlement (汇算清缴) or withholding on payments to non-residents.

The legal base is the **Enterprise Income Tax Law (中华人民共和国企业所得税法)**, as last amended on 29 December 2018, and its **Implementation Regulations (企业所得税法实施条例, State Council Decree No. 512)**. Most of the reliefs that matter in practice sit in announcements from the Ministry of Finance (MOF) and the State Taxation Administration (STA). Several of them expire on 31 December 2027, so check the end date of every relief you apply.

Who pays:
- **Resident enterprises** are enterprises set up under Chinese law, or foreign-law enterprises whose place of effective management is in China. They pay tax on their worldwide income (Law Art. 2-3).
- **Non-resident enterprises with an establishment in China** pay tax on income connected with that establishment (Law Art. 3).
- **Non-resident enterprises without an establishment**, or whose income is not connected with one, pay on China-source income by withholding at source (Law Art. 3, 37).
- Sole proprietorships and partnerships are **not** CIT taxpayers (Law Art. 1). A partnership treats each partner as the taxpayer: natural-person partners pay IIT; legal-person and other-organisation partners pay CIT ([Caishui 2008 No. 159 §2](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5203416/content.html)). Determine the actual partner type before selecting the tax route.

Currency: tax is computed in renminbi. Income in foreign currency is converted to renminbi (Law Art. 56).

Out of scope: Hong Kong, Macao and Taiwan; individual income tax; VAT and surcharges; banks, insurers, securities firms, oil, gas and mining; cross-region consolidated filing by head offices and branches; special tax treatment of reorganisations; tax audits and disputes; and Pillar Two. See "When to refuse or refer".

### What is new or confirmed for 2026 ([MOF/STA announcement 2023 No. 12](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html); [MOF/STA announcement 2025 No. 16](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202601/t478898.html); [STA announcement 2025 No. 17](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202507/t477034.html); [Cai Shui 2025 No. 3](https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=103253))

| Topic | Position for 2026 | Source |
| --- | --- | --- |
| Standard rate | 25%, unchanged | [Law Art. 4](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html) |
| Small low-profit enterprise | Taxable income reduced to 25% and taxed at 20%. The announcement extends this to 2027-12-31 | [MOF/STA announcement 2023 No. 12 Art. 3](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html) |
| R&D super-deduction | Extra 100% of actual R&D cost, or 200% amortisation where an intangible asset is created, from 2023-01-01 with no end date | [MOF/STA announcement 2023 No. 7](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202304/t466643.html) |
| IC and machine-tool enterprises | Extra 120%, or 220% amortisation, from 2023-01-01 to 2027-12-31 | [MOF/STA announcement 2023 No. 44](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202309/t468737.html) |
| Western region | 15% for encouraged-industry enterprises from 2021-01-01 to 2030-12-31 | [MOF/STA/NDRC 2020 No. 23](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202005/t453507.html) |
| Hainan Free Trade Port | 15% for encouraged-industry enterprises with substantive operations. The current extension runs from 2025-01-01 to 2027-12-31 | [Cai Shui 2025 No. 3](https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=103253); [Caishui 2020 No. 31](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202009/t455145.html) |
| Advertising cap | New announcement from 2026-01-01 to 2027-12-31: 30% cap for cosmetics manufacturing or sales, pharmaceutical manufacturing and beverage manufacturing (excluding alcohol); related enterprises with a cost-sharing agreement may shift deductible amounts between them; tobacco advertising is never deductible | [MOF/STA announcement 2025 No. 16](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202601/t478898.html) |
| Prepayment return | Revised A-type monthly or quarterly prepayment return, used from 2025-10-01 | [STA announcement 2025 No. 17; Shanghai Tax Bureau Q&A](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202507/t477034.html) |

## Rates, bands and thresholds

### Rates for tax year 2026 ([CIT Law Art. 4, 28](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [Implementation Regulations Art. 91](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html))

| Who | Rate | Condition | Source |
| --- | --- | --- | --- |
| Resident enterprise (standard) | 25% | Default rate | [Law Art. 4 ("企业所得税的税率为25％")](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html) |
| Non-resident establishment, connected income | 25% | Income effectively connected with the establishment | [Law Art. 3-4](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html) |
| Non-resident without an establishment, China-source passive income | Statutory 20%, **reduced to 10%** | Dividends, interest, rent, royalties, property gains and similar income. A treaty may lower it further | [Law Art. 4, 27(5); Regulations Art. 91 ("减按10%的税率征收企业所得税")](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [Law Art. 4, 27(5); Regulations Art. 91 ("减按10%的税率征收企业所得税")](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html) |
| Small low-profit enterprise | Effectively 5% on all its taxable income (computed: 25% of income taxed at 20%) | All three size tests met, and not in a restricted or prohibited industry | [MOF/STA announcement 2023 No. 12](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html) |
| High and new technology enterprise (HNTE) | 15% | Valid certificate for the year | [Law Art. 28 ("减按15％的税率征收企业所得税")](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html) |
| Western region encouraged industry | 15% | 2021-2030; main business on the catalogue provides 60% or more of revenue | [MOF/STA/NDRC 2020 No. 23](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202005/t453507.html) |
| Hainan Free Trade Port encouraged industry | 15% | 2025-2027 extension; substantive operation in Hainan | [Cai Shui 2025 No. 3](https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=103253); [Caishui 2020 No. 31](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202009/t455145.html) |

Rate formula: tax payable = taxable income × applicable rate − reliefs − credits (Law Art. 22).

## The base

### The method, step by step

1. **Confirm the taxpayer type.** A resident enterprise is taxed on worldwide income at 25%. A non-resident without an establishment is taxed by withholding (step 9) ([CIT Law Art. 3-4](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html)).
2. **Start from accounting profit and build taxable income.** Taxable income = total income − non-taxable income − exempt income − deductions − losses allowed to be carried forward ([CIT Law Art. 5](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html)). Income is recognised on an accrual basis ([Implementation Regulations Art. 9](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html)).
3. **Remove non-taxable and exempt income.** Non-taxable income is fiscal appropriations, administrative fees and government funds, and other income the State Council designates (Law Art. 7). Exempt income includes treasury bond interest and qualifying dividends between resident enterprises (Law Art. 26). The dividend exemption does not cover shares of a listed resident company held continuously for less than 12 months, and it does not apply to distributions from partnerships or foreign enterprises ([Shanghai Tax Bureau Q&A, 2026](https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202604/t479958.html)).
4. **Apply the capped deductions.** See "Capped deductions and other income rules": business entertainment, advertising, donations and staff education.
5. **Add the R&D super-deduction** if the conditions are met (see "R&D super-deduction").
6. **Offset losses** from the previous 5 years (10 for HNTEs and technology-based SMEs, under the conditions below).
7. **Choose the rate.** Use the ordinary 25% rate unless a documented preference applies. The rate preferences covered here are small low-profit, HNTE, western region and Hainan. If alternative rates apply to the same income, use the eligible rate with the lowest tax.
8. **Deduct credits and reliefs**, such as foreign tax credits and equipment credits, then compare with the prepayments.
9. **Withholding on non-residents.** Establish the actual recipient, income category, Chinese source and establishment/effective-connection facts. For income within CIT Law Art. 3(3), apply the relevant base, domestic reduced rate, exemption or substantiated treaty relief. Pay over applicable withholding within seven days. If the nature or source is unresolved, stop the computation and obtain the facts; do not impose 10% merely because a payment crosses the border ([CIT Law Arts. 3,19,27,37–40](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [Implementation Regulations Arts. 7,91](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html); `cn-withholding`).
10. **File and pay.** Prepay within the applicable monthly or quarterly window. Settle calendar-year 2026 by 31 May 2027 under the ordinary five-month rule. See the official extensions in “Filing and payment”.

### Small low-profit enterprises (小型微利企业) ([MOF/STA announcement 2023 No. 12](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html); [STA announcement 2023 No. 6](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202303/t466615.html))

**The relief.** Taxable income is reduced to 25% of its amount and taxed at 20%. The effective rate is 25% × 20% = 5%. Announcement 2023 No. 12 Art. 3 continues this to 31 December 2027, so it covers tax years 2026 and 2027.

**Who qualifies.** The company must be in an industry that is not restricted or prohibited, **and** meet all three tests at the same time (Art. 5):
- annual taxable income **not over** 300万元 (three million yuan);
- headcount **not over** 300 people;
- total assets **not over** 5000万元 (fifty million yuan).

**It is all-or-nothing.** If taxable income is more than three million yuan, or either size test fails, the company is not a small low-profit enterprise. It then pays the normal rate on its **whole** income. There is no 5% band on the first three million yuan for a larger company.

**How the tests are measured.**
- Headcount includes employees under a labour contract **and** labour-dispatch workers the company uses.
- Headcount and total assets are the average of the four quarters. Each quarter's value = (value at the start of the quarter + value at the end) ÷ 2. The year's value = sum of the quarterly values ÷ 4.
- A company that starts or stops business during the year uses its actual period of operation as the year.
- The final test is the annual settlement. For CIT prepayments, a newly established company must also test cumulative taxable income together with headcount and assets under STA announcement 2023 No. 6 Art. 4. The last-month headcount/assets shortcut for a newly registered VAT general taxpayer in 2023 No. 12 Art. 5 applies to that announcement's Art. 2 six-taxes/two-fees relief, not its Art. 3 CIT relief.
- A company with branches that lack separate legal personality adds up the head office and those branches for all three small low-profit tests. A branch cannot claim the relief on its own ([STA announcement 2023 No. 6 Art. 1](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202303/t466615.html); [Shanghai Tax Bureau Q&A](https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202601/t478977.html)).

**How it is claimed.** The company claims by completing the prepayment and annual returns. No prior application is needed. This relief applies whether tax is assessed on the books or on a deemed basis (STA announcement 2023 No. 6 Art. 2-3). The R&D super-deduction is different: it is only for companies assessed on actual profit (see "R&D super-deduction").

**At prepayment.** Test the figures cumulatively to the end of the period. If a company qualifies part way through the year, it computes the relief cumulatively and sets any earlier overpayment against later prepayments. If it claimed the relief at prepayment but fails at the annual settlement, it pays the difference (Art. 4-6). Small low-profit enterprises prepay **quarterly**. A monthly filer that qualifies at the April, July or October filing moves to quarterly from the next period and stays quarterly for the rest of the year (Art. 7).

### High and new technology enterprises (HNTE, 高新技术企业) at 15% ([CIT Law Art. 28](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [HNTE Administrative Measures, Guokefahuo 2016 No. 32](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201603/t422248.html); [Shanghai Tax Bureau HNTE Q&A](https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202505/t476449.html))

An HNTE pays 15% instead of 25%. The status comes from a certificate that the provincial science, finance and tax authorities issue jointly. It is not self-assessed.

**Conditions for recognition (Measures Art. 11). All must be met:**
- registered for **at least one year** when it applies;
- owns intellectual property that gives core technical support to its main products or services;
- that technology falls within the State's key supported high-tech fields;
- science and technology staff are **not less than 10%** of total staff for the year;
- R&D spending over the last three accounting years, or the actual operating period if shorter, as a share of sales revenue over the same period, is not less than:
  - 5% where sales in the latest year are 5,000万元 (fifty million yuan) or less;
  - 4% where sales are over 5,000万元 and up to 2亿元 (two hundred million yuan);
  - 3% where sales are over 2亿元;
  - and R&D spent in China is not less than 60% of total R&D;
- revenue from high-tech products and services in the latest year is not less than 60% of total revenue;
- the innovation capability assessment meets the required standard;
- no major safety or quality incident and no serious environmental violation in the year before applying.

**Timing.** The certificate is valid for three years from its issue date, and the company then has to be recognised again. The 15% rate applies from the year in which the certificate is issued (Measures Art. 9-10).

**Every year.** The company must still meet the conditions in each year it claims the rate. If it stops meeting them, it cannot use 15% for that year. If the certificate expires during the year, the enterprise may provisionally prepay at 15% while it seeks renewal. If it has not regained recognition by year end, it must pay the shortfall. [STA 2017 No. 24](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194742/content.html)

Keep the evidence (staff ratios, R&D ratios and high-tech revenue) on file.

**HNTE and the small low-profit relief.** Both reduce the rate on the same income, so apply whichever gives the lower tax. For a company that meets the small low-profit tests, the effective 5% beats 15%.

### Regional 15% rates ([MOF/STA/NDRC 2020 No. 23](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202005/t453507.html); [Hainan substantive operations guidance](https://syipb.sanya.gov.cn/tzcjjsite/zcjd/202508/c93ca29e929141488681c6fc58e888f7.shtml); [Cai Shui 2025 No. 3](https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=103253); [Caishui 2020 No. 31](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202009/t455145.html))

**Western region (西部大开发).** From 1 January 2021 to 31 December 2030, an encouraged-industry enterprise located in the western region pays 15%. An encouraged-industry enterprise is one whose main business is a project in the *Catalogue of Encouraged Industries in the Western Region*, and whose main-business revenue is **60% or more** of total revenue. The western region is Inner Mongolia, Guangxi, Chongqing, Sichuan, Guizhou, Yunnan, Tibet, Shaanxi, Gansu, Qinghai, Ningxia, Xinjiang and the Xinjiang Production and Construction Corps. Xiangxi (Hunan), Enshi (Hubei), Yanbian (Jilin) and Ganzhou (Jiangxi) apply the same policy. When the catalogue is revised, the new version applies from its effective date.

**Hainan Free Trade Port (海南自由贸易港).** An encouraged-industry enterprise that is registered in the Hainan Free Trade Port and has substantive operations there pays 15%. The current extension runs from 1 January 2025 to 31 December 2027. The original notice (Caishui 2020 No. 31) set these conditions:
- main-business revenue from the Hainan encouraged-industry catalogue is 60% or more of total revenue;
- the place of effective management is in Hainan, with substantive, comprehensive control of production, staff, accounts and assets there.

If the head office is in Hainan, only the income of the Hainan head office and Hainan branches gets 15%. If the head office is outside Hainan, only a qualifying Hainan branch's income gets 15%. The outbound investment exemption through 31 December 2027 can apply to operating profits of a newly established foreign branch or qualifying dividends linked to new investment in a foreign subsidiary held at **20% or more**. The investor must be an eligible Hainan tourism, modern services or high-tech enterprise and the host jurisdiction's statutory enterprise income tax rate must be at least **5%**. Refer these cases.

**Other zones.** Eligible enterprises can qualify for 15% under separate regimes. Hengqin's notice applies from 1 January 2021. Qianhai's regime is extended through 31 December 2027. In Lingang, the rate applies for the first five years from establishment for eligible enterprises. Refer claims under these regimes. [Hengqin](https://www.hengqin.gov.cn/lab/zccx/gjzc/content/post_3510124.html) [Qianhai extension](https://qh.sz.gov.cn/gkmlpt/content/12/12636/mpost_12636690.html) [Lingang recognition measures](https://www.sheitc.sh.gov.cn/gg/20250731/beec0ee27c694f5c9a5c6e75cfdabf4d.html)

**Conservative default.** When the location, any required substantive operations or the 60% revenue test cannot be documented, use 25% unless another preference applies.

### R&D super-deduction (研发费用加计扣除) ([MOF/STA announcement 2023 No. 7](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202304/t466643.html); [MOF/STA announcement 2023 No. 44](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202309/t468737.html); [Caishui 2015 No. 119](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201511/t419949.html); [Caishui 2018 No. 64](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201807/t440577.html); [Shanghai Tax Bureau R&D Q&A](https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202111/t461170.html))

| Enterprise | R&D expensed in the year | R&D that creates an intangible asset | Period | Official provision |
| --- | --- | --- | --- | --- |
| All eligible enterprises | Actual cost deducted, **plus** an extra 100% of the actual cost | Amortised on 200% of the asset's cost | From 2023-01-01, no end date | [2023 No. 7 §1](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202304/t466643.html) |
| Qualifying IC and machine-tool enterprises under the applicable category conditions | Actual cost deducted, plus an extra 120% | Amortised on 220% of cost | 2023-01-01 to 2027-12-31 | [2023 No. 44 §§1–5](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202309/t468737.html) |

**Who may claim.** Only resident enterprises that keep sound accounts, are assessed on actual profit (查账征收, not on a deemed basis) and can collect R&D costs accurately may claim. Caishui 2015 No. 119 Part 5(1) says: "本通知适用于会计核算健全、实行查账征收并能够准确归集研发费用的居民企业". A company on deemed (核定) assessment cannot claim.

**Who cannot claim.** Industries on the negative list cannot claim: tobacco manufacturing; accommodation and catering; wholesale and retail; real estate; leasing and business services; entertainment; and any others MOF and STA designate (Caishui 2015 No. 119 Part 4).

**What is not R&D.** Routine upgrades of products or services, direct application of published research results, after-sales technical support, and similar routine work do not qualify (No. 119 Part 1(2)).

**Record-keeping.** Costs must be recorded separately for each project. Costs that cannot be separated from production costs do not qualify for the super-deduction (No. 119 Part 3).

**"Other related costs" cap.** Other related costs (literature, IP fees, travel, meetings and similar) may not exceed 10% of the total eligible R&D cost. Since 2021 the cap has been computed across all projects together: cap = (sum of the five main cost categories) × 10% ÷ (1 − 10%) ([Shanghai Tax Bureau Q&A on STA announcement 2021 No. 28](https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202111/t461170.html)). Include capitalised project costs in the common limit in the year the intangible asset is formed.

**R&D commissioned overseas.** Under [Caishui 2018 No. 64 §§1–3,6](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201807/t440577.html), 80% of the actual cost counts as the commissioning company's overseas R&D cost, eligible only up to two-thirds of eligible domestic R&D cost. R&D commissioned to overseas individuals is excluded. Apply the written contract, science-and-technology department registration and retained expenditure/project evidence requirements before claiming.

**IC and machine-tool enterprises.** The 120% extra deduction / 220% amortisation requires the applicable category conditions in [2023 No. 44 Arts. 2–3](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202309/t468737.html). Specified IC production/design and industrial-machine-tool enterprises use list management. IC equipment, materials, packaging and testing enterprises instead satisfy Art. 2(3)'s referenced qualification conditions; Art. 5 provides a verification mechanism for categories not managed by lists. Check the actual category, current qualification rules and, where applicable, the year's list.

**Conservative default.** If costs are not tracked by project, the industry is on the negative list, or tax is assessed on a deemed basis, do not claim.

### Losses carried forward ([CIT Law Art. 18](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [Caishui 2018 No. 76](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201807/t440878.html))

- **General rule.** A tax loss can be carried forward and set against later profits for up to 5 years. The Law says the carry-forward period "may not exceed five years" (Art. 18). A loss is taxable income below zero, computed under the Law (Regulations Art. 10). There is no carry-back.
- **HNTEs and technology-based SMEs.** From 2018, a company that holds HNTE or technology-based SME status **in a given year** may carry forward unused losses from the 5 years before that year for up to 10 years instead of 5. A technology-based SME must hold a registration number under the technology-based SME evaluation rules (Caishui 2018 No. 76).
- Offset losses that expire first. When expiry years match, use the older loss first. Keep each loss's origin, expiry and usage in the schedule. [Form A106000 instructions](https://12366.chinatax.gov.cn/UserFiles/0000000002021010600013.html)

### Capped deductions and other income rules ([Implementation Regulations Art. 43-44](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html); [MOF/STA announcement 2025 No. 16](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202601/t478898.html); [Caishui 2018 No. 15](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201803/t436949.html); [Caishui 2018 No. 51](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201805/t439366.html); [MOF/STA announcement 2023 No. 37](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202309/t468599.html))

| Item | Rule | Source |
| --- | --- | --- |
| Business entertainment | 60% of the amount spent, capped at 5‰ of sales (operating) revenue. No carry-forward | [Regulations Art. 43](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html) |
| Advertising and promotion (general) | Up to 15% of sales (operating) revenue. The excess carries forward to later years | [Regulations Art. 44](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html) |
| Advertising: cosmetics manufacturing or sales, pharmaceutical manufacturing, beverages (not alcohol) | Up to 30% of sales revenue, excess carried forward, for 2026-01-01 to 2027-12-31 | [MOF/STA announcement 2025 No. 16](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202601/t478898.html) |
| Tobacco advertising | Never deductible | [MOF/STA announcement 2025 No. 16](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202601/t478898.html) |
| Advertising: related enterprises with a cost-sharing agreement | One party may deduct its own advertising within its cap, or move part or all of it to the other party under the agreement. The other party leaves the amount received out of its own cap calculation | [MOF/STA announcement 2025 No. 16 Art. 2](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202601/t478898.html) |
| Wages paid to disabled employees | Actual wages deducted, plus an extra 100% of those wages if employment, social insurance and payment conditions are met | [Regulations Art. 96](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html); [Cai Shui 2009 No. 70](https://fgk.chinatax.gov.cn/zcfgk/c102416/c5203518/content.html) |
| Venture capital enterprise making a qualifying equity investment in an unlisted small or medium HNTE for 2 years or more | 70% of the investment may be set against the venture capital enterprise's taxable income in the year the holding reaches 2 years. Any unused amount carries forward | [Regulations Art. 97](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html) |
| Environmental protection, energy and water saving, or work safety equipment on the official catalogues | If the enterprise buys and actually uses qualifying equipment, it can credit 10% of eligible investment against tax payable. Any unused credit carries forward for 5 tax years. The credit is clawed back if the equipment is transferred or leased out within 5 tax years of purchase | [Regulations Art. 100](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html) |
| Charitable donations through qualifying bodies | Up to 12% of annual accounting profit. The excess carries forward three years | [Law Art. 9; Caishui 2018 No. 15](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [Law Art. 9; Caishui 2018 No. 15](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201803/t436949.html) |
| Staff education | Up to 8% of total wages. The excess carries forward | [Caishui 2018 No. 51](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201805/t439366.html) |
| Equipment bought 2024-01-01 to 2027-12-31 | An eligible fixed asset with unit value up to 500万元 (five million yuan), excluding houses and buildings, may be deducted in full in the tax year that includes the month after it enters use | [MOF/STA announcement 2023 No. 37](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202309/t468599.html); [STA 2018 No. 46](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194911/content.html) |
| Fines, penalties and late-payment surcharges | Not deductible | [Law Art. 10](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html) |
| Supporting documents | Generally obtain qualifying evidence before annual settlement. Eligible missed deductions may be claimed for the year of expenditure up to five years back with the required evidence. Check the alternative documentation and notice-triggered cure rules | [Shanghai Tax Bureau Q&A, April 2026](https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202604/t480124.html) |

### Anti-avoidance in brief ([CIT Law Ch. 6](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [Implementation Regulations Art. 118](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html))

- **Transfer pricing.** Related-party transactions must be at arm's length, or the tax bureau may adjust them (Art. 41). An annual related-party transaction report is filed with the annual return (Art. 43). Contemporaneous documentation duties depend on transaction thresholds: refer.
- **Controlled foreign companies.** Profits that a company controlled by resident enterprises (or by them together with Chinese residents) keeps in a country whose effective tax is clearly below the 25% rate, without a genuine business reason, can be taxed on the resident to the extent attributable to that enterprise. "Clearly below" means below 50% of the 25% rate (Law Art. 45; Regulations Art. 118).
- **Thin capitalisation.** Interest on related-party debt above the prescribed debt-to-equity ratio is generally not deductible. Check the arm's-length and domestic effective-tax-burden exceptions. [Cai Shui 2008 No. 121](https://liaoning.chinatax.gov.cn/art/2008/9/19/art_5869_6211.html)
- **General anti-avoidance.** Arrangements without a reasonable commercial purpose can be adjusted (Art. 47). An adjustment carries interest (Art. 48).

### Boundary and exception table

| Situation | Treatment | Source |
| --- | --- | --- |
| Taxable income exactly 300万元, 300 staff, assets 5000万元 | Qualifies: each test is "not over" | [MOF/STA announcement 2023 No. 12 Art. 5](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html) |
| Taxable income above 300万元 | Not a small low-profit enterprise. Whole income at 25% (or another preference) | [MOF/STA announcement 2023 No. 12 Art. 5](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html) |
| Company in a restricted or prohibited industry | No small low-profit relief, whatever its size | [MOF/STA announcement 2023 No. 12 Art. 5](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html) |
| Branch without legal personality | Cannot claim the small low-profit relief alone. Combine with head office | [STA announcement 2023 No. 6 Art. 1](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202303/t466615.html) |
| Claimed small low-profit at prepayment, fails at year end | Pay the difference at the annual settlement | [STA announcement 2023 No. 6 Art. 6](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202303/t466615.html) |
| HNTE certificate issued part way through 2026 | 15% from tax year 2026, the year of issue | [HNTE Measures Art. 10](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201603/t422248.html) |
| HNTE certificate expires | Provisional 15% prepayment may continue while renewing. If recognition is not regained by year end, settle the difference at the applicable final rate | [STA 2017 No. 24](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194742/content.html) |
| Western-region company, encouraged business below 60% of revenue | The western preference does not apply. Use 25% unless independently eligible for another preference | [MOF/STA/NDRC 2020 No. 23](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202005/t453507.html); [EIT Law](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html) art. 4 |
| Retailer runs an R&D project | No super-deduction (negative-list industry). The actual cost is still deductible | [Caishui 2015 No. 119](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201511/t419949.html) |
| Overseas R&D above two-thirds of domestic R&D | The excess gets no super-deduction | [Caishui 2018 No. 64](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201807/t440577.html) |
| Loss from 2020 still unused in 2026, ordinary company | Expired after 2025 (5 years) | [CIT Law Art. 18](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html) |
| Company is an HNTE in 2026, with an unused 2021 loss | May use it for up to 10 years from 2021 | [Caishui 2018 No. 76](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201807/t440878.html) |
| Dividend from a listed resident company held less than 12 months | Taxable, not exempt | [Shanghai Tax Bureau Q&A](https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202604/t479958.html) |
| Dividend from a partnership or foreign company | Not exempt resident-to-resident dividend income | Shanghai Tax Bureau Q&A |
| Royalty paid to a non-resident with no treaty claim | Withhold 10% on the gross amount | [Implementation Regulations Art. 91](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html) |

### When to refuse or refer

Refer to a Chinese certified tax agent or CPA, and do not finalise, when:
- the entity is a bank, insurer, securities firm, trust, oil or gas producer, or mining company, or is otherwise subject to industry-specific rules;
- head office and branches are in different provinces (cross-region consolidated filing), or the matter is group consolidation;
- the matter is a merger, division, share or asset acquisition claiming special tax treatment, or a reorganisation under [STA announcement 2026 No. 13](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202607/t480970.html);
- there is a tax audit, assessment, notice from the tax bureau, reconsideration or litigation;
- the matter is a permanent establishment, profit attribution, treaty relief or indirect transfer of Chinese property by a non-resident;
- the matter is transfer pricing documentation, an advance pricing arrangement, a CFC, thin capitalisation or a general anti-avoidance adjustment;
- a Hengqin, Qianhai, Lingang, TASE, software or IC tax holiday, or Hainan outbound-investment exemption is claimed;
- **Pillar Two / global minimum tax.** No MOF or STA rule implementing the income inclusion rule, the undertaxed profits rule or a domestic minimum top-up tax could be found on the official hosts at retrieval. If a multinational group within the OECD rules asks, say so and refer. Check the STA policy library for any later announcement;
- the company cannot show its financial statements, prior-year return or loss schedule;
- eligibility for a preference cannot be documented. In that case compute at 25% and flag the preference as pending.

### Completion checklist ([CIT Law](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [MOF/STA announcement 2023 No. 12](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html); [MOF/STA announcement 2023 No. 7](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202304/t466643.html); [Implementation Regulations](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html))

- [ ] Resident or non-resident status confirmed. Legal person or branch identified.
- [ ] Taxable income reconciled from accounting profit, with non-taxable and exempt income removed and caps applied.
- [ ] Small low-profit tests run on quarterly averages (headcount including dispatched workers), with the industry test and the all-or-nothing rule applied.
- [ ] HNTE certificate issue date and validity checked, and the 2026 ratios evidenced.
- [ ] Regional 15%: location, substantive operation and the 60% main-business test documented, with the period (western region to 2030, Hainan to 2027) checked.
- [ ] R&D: not a negative-list industry, costs tracked by project, other-costs cap and overseas limits applied, 100% (or 120% if the applicable category qualification/list conditions are met) used.
- [ ] Loss schedule by year. Expired losses removed. HNTE or technology-based SME ten-year rule checked year by year.
- [ ] Only one rate preference applied to the same income.
- [ ] Non-resident payments: category, Chinese source and establishment connection established; applicable base/rate or evidenced exemption/treaty claim recorded; actual withholding and seven-day payment checked.
- [ ] Prepayments reconciled: fifteen-day deadlines met; small low-profit enterprises on quarterly filing.
- [ ] Annual settlement for 2026 diarised for 31 May 2027. Any 2025 corrections filed.
- [ ] Referral items (Pillar Two, reorganisations, transfer pricing, special zones, audits) flagged and not finalised.

## Deadlines and filing

### Filing and payment ([CIT Law Art. 54-55](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [Implementation Regulations Art. 128-129](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html); [STA announcement 2025 No. 17](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202507/t477034.html); [Shanghai Tax Bureau settlement Q&A](https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202405/t471967.html); [Tax Collection Administration Law](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/swzsgl/200609/t284229.html))

**Prepayment (预缴).**
- CIT is prepaid monthly or quarterly, as the tax bureau decides. Small low-profit enterprises always prepay quarterly ([STA announcement 2023 No. 6 Art. 7](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202303/t466615.html)).
- File and pay **within fifteen days** after each month or quarter under art. 54, subject to the applicable filing calendar. The 2026 calendar sets the first three quarterly deadlines at **20 April, 15 July and 26 October 2026**. Check the 2027 calendar for the fourth-quarter deadline in January 2027. [STA 2026 calendar](https://guangdong.chinatax.gov.cn/gdsw/yjsw_yhssyshj2024_zcwj_tgfgzl/2026-01/04/content_041e058244f84e9b83e6414129d434b8.shtml)
- Prepay on actual profit to date. If that is difficult, the company may use one-twelfth or one-quarter of the previous year's taxable income, or another method the tax bureau approves. Once chosen, the method may not be changed at will within the year (Regulations Art. 128).
- Resident enterprises taxed on their books use the revised A-type monthly (quarterly) prepayment return, in use from 1 October 2025 (STA announcement 2025 No. 17; [Shanghai Tax Bureau Q&A](https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202511/t478219.html)).
- Claim small low-profit relief at prepayment when eligible. Claim qualifying R&D costs for the first half at the July filing or for the first three quarters at the October filing when they can be accurately measured. Claim remaining eligible amounts at annual settlement. [STA/MOF 2023 No. 11](https://fgk.chinatax.gov.cn/zcfgk/c100012/c5209840/content.html)

**Annual settlement (年度汇算清缴).**
- Within five months after the year end, file the annual return and settle the balance, whether the company made a profit or a loss and whether or not it is in a tax holiday (Law Art. 54; Regulations Art. 129). For tax year 2026 the deadline is **31 May 2027**. The Shanghai bureau's Q&A shows the same pattern for an earlier year: settlement "在2024年5月31日前" for tax year 2023.
- File the financial statements with the return. File the related-party transaction report where required (Law Art. 43).
- Preferences are self-assessed and claimed on the return. Supporting documents are kept for inspection, not filed in advance ([Shanghai Tax Bureau Q&A, April 2026](https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202604/t480124.html)).
- Apply promptly for a refund of an overpayment identified at annual settlement. Under STA announcement 2021 No. 34 Art. 2, it is not carried over to offset next year's CIT; this is separate from the in-year prepayment adjustment described above.
- A company that stops business during the year settles within 60 days of stopping (Law Art. 55; Shanghai settlement Q&A).

### Returns for tax year 2025 being filed or corrected now ([Shanghai Tax Bureau 2025 settlement Q&A](https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202604/t479958.html); [CIT Law Art. 54](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html))

The annual settlement for tax year 2025 was due by 31 May 2026. Every resident enterprise that operated in 2025 had to settle, including those that made a loss or were in a tax holiday. On 25 September 2026 that deadline has passed, so any 2025 work is either a correction of a filed return or a late filing:
- a missing 2025 settlement is late, so file at once and expect the daily surcharge and a possible penalty;
- if a 2025 return is wrong, file a correction. Underpaid tax carries the daily surcharge;
- the 2025 rules are the same as those in this skill for the small low-profit relief, the R&D super-deduction, the western and Hainan 15% rates, HNTE and losses. The advertising rule is different: for 2025 the earlier announcement (MOF/STA announcement 2020 No. 43) applied, and MOF/STA announcement 2025 No. 16 replaced it only from 1 January 2026.

## Penalties and interest

**Late payment and penalties** ([Tax Collection Administration Law Art. 32, 62, 63](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/swzsgl/200609/t284229.html)).
- Late payment: a surcharge of five ten-thousandths (万分之五) of the unpaid tax for each day, from the day the tax became overdue.
- Late filing: the bureau orders correction and may fine up to two thousand yuan. In serious cases the fine is two thousand to ten thousand yuan.
- Tax evasion (false returns, hidden income and the like): the tax and surcharge are recovered, plus a fine of half to five times the unpaid tax. Criminal liability applies where the conduct is a crime.
- Records: keep books, vouchers, returns and other tax records for ten years unless a law says otherwise ([Detailed Rules for the Tax Collection Administration Law, Art. 29](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/swzsgl/200402/t284445.html)).

## Cross-border points

### Withholding on non-residents (源泉扣缴) ([CIT Law Art. 3, 19, 27, 37-40](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [Implementation Regulations Art. 91](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html))

- **Who.** A non-resident enterprise without an establishment in China, or whose China-source income is not effectively connected with its establishment.
- **Rate.** The statutory rate is 20% (Law Art. 4), and Regulations Art. 91 reduces it to **10%**. A tax treaty may reduce it further. Confirm the treaty, the beneficial owner and the documents before applying a lower rate, and refer treaty claims.
- **Base.** For dividends, interest, rent and royalties the base is the gross amount. For property transfers it is the proceeds less the net value of the property (Law Art. 19).
- **Exempt.** Interest on loans from foreign governments to the Chinese government, interest on concessional loans from international financial organisations to the Chinese government and resident enterprises, and other income the State Council approves (Regulations Art. 91).
- **Mechanics.** For applicable non-resident EIT withholding, the payer withholds on actual payment or when the payment obligation arises, except dividends/distributions: the withholding obligation arises on actual payment under [STA 2017 No. 37 §7](https://guangdong.chinatax.gov.cn/gdsw/zjfg/2017-10/28/content_df86b31feecb433b9312a7c5e809a8b9.shtml). Report and pay within seven days of the date the withholding obligation arises. If the payer does not withhold, the non-resident follows its statutory payment duty (Law Arts. 37,39–40).
- **Unresolved payment.** Obtain the contract, transaction/source facts and recipient establishment information before computing. Refer the unresolved classification; no automatic 10% applies merely because its nature is unclear (Law Arts. 3,19,37; Regulations Art. 7).

## Two worked examples that recompute

### Worked cases ([MOF/STA announcement 2023 No. 12](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html); [CIT Law](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html); [MOF/STA announcement 2023 No. 7](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202304/t466643.html); [Implementation Regulations](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html))

All amounts are in yuan and relate to tax year 2026.

**Case 1: small low-profit enterprise.** A resident technology services company that is not in a restricted industry. Its quarterly-average headcount is 48 and its quarterly-average total assets are 12,000,000 yuan. Accounting profit is 2,600,000. Adjustments: entertainment over the cap +50,000; a non-qualifying donation +30,000; treasury bond interest (exempt) −20,000. Taxable income = 2,600,000 + 50,000 + 30,000 − 20,000 = 2,660,000. All three tests are met (not over three million yuan, 300 staff and fifty million yuan). Tax = 2,660,000 × 25% × 20% = 133,000, an effective 5%. Prepaid 60,000, so 73,000 is due with the annual settlement by 31 May 2027.

**Case 2: just over the income test.** Same company, but taxable income is 3,100,000. It is **not** a small low-profit enterprise. Tax = 3,100,000 × 25% = 775,000. No part of its income is taxed at 5%. If it has an HNTE certificate for 2026, tax = 3,100,000 × 15% = 465,000.

**Case 3: HNTE.** A company whose HNTE certificate was issued in October 2024 (valid until October 2027) has adjusted taxable income of 48,000,000. It still meets the staff, R&D and high-tech revenue ratios for 2026. Tax = 48,000,000 × 15% = 7,200,000. Prepaid 5,000,000, so 2,200,000 is due by 31 May 2027. The certificate is valid for three years from issue, so it lapses in October 2027. The company keeps 15% for tax year 2027 only if it is recognised again, so plan for that during 2027.

**Case 4: R&D super-deduction.** A manufacturing company (not on the negative list, not an HNTE) has accounting profit of 15,000,000, after expensing R&D of 8,000,000 tracked by project. No intangible asset was created. Extra deduction = 8,000,000 × 100% = 8,000,000. Taxable income = 15,000,000 − 8,000,000 = 7,000,000. Tax = 7,000,000 × 25% = 1,750,000. Without the super-deduction, tax would be 15,000,000 × 25% = 3,750,000, so the saving is 2,000,000.

**Case 5: royalty to a non-resident.** A Shanghai company pays a royalty of 1,000,000 to a foreign company that has no establishment in China and makes no treaty claim. Withholding = 1,000,000 × 10% = 100,000. The company pays it to the treasury within seven days of the withholding obligation arising and files the withholding report.

**Case 6: losses.** A company with standard five-year loss carry-forwards and no special extension has 2026 profit of 1,000,000 before losses. It has an unused 2020 loss of 300,000 and an unused 2022 loss of 400,000. The 2020 loss expired after 2025. The 2022 loss is used: taxable income = 1,000,000 − 400,000 = 600,000. If it meets the small low-profit tests, tax = 600,000 × 25% × 20% = 30,000.

### Executable checks for the preserved worked cases

These checks use the stated facts and eligibility conditions of the original cases above; they do not replace or remove the other prose cases.

```oa-check
name: China2026 small low-profit taxable-base reconciliation
inputs:
  accounting_profit: 2600000
  excess_entertainment: 50000
  nonqualifying_donation: 30000
  exempt_bond_interest: 20000
  prepaid: 60000
steps:
  taxable_income: accounting_profit + excess_entertainment + nonqualifying_donation - exempt_bond_interest
  tax: taxable_income * 0.25 * 0.20
  settlement: tax - prepaid
expected:
  taxable_income: 2660000
  tax: 133000
  settlement: 73000
```

```oa-check
name: China2026 expensed qualifying R&D extra deduction
inputs:
  accounting_profit_after_rd: 15000000
  eligible_rd_expensed: 8000000
steps:
  extra_deduction: eligible_rd_expensed * 1.00
  taxable_income: accounting_profit_after_rd - extra_deduction
  tax: taxable_income * 0.25
  saving: accounting_profit_after_rd * 0.25 - tax
expected:
  extra_deduction: 8000000
  taxable_income: 7000000
  tax: 1750000
  saving: 2000000
```

## Ask the client first

### Ask the client first

- **Residence and structure.** Is the entity a resident enterprise? Is it a legal person, or a branch? Branches without legal personality are combined with head office for the three small low-profit tests ([STA announcement 2023 No. 6 Art. 1](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202303/t466615.html)).
- **Industry.** Is the business in a restricted or prohibited industry (small low-profit test)? Is it in an R&D negative-list industry, such as tobacco, hotels and catering, wholesale and retail, real estate, leasing and business services, or entertainment ([Caishui 2015 No. 119](https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201511/t419949.html))?
- **Size, measured as quarterly averages for the year.** What are the headcount (employees plus labour-dispatch workers) and total assets? What is the expected taxable income for 2026?
- **Certificates and lists.** Does it hold an HNTE certificate, and what is the issue date on it? Is it a registered technology-based SME? Which IC or machine-tool category does it claim, and what qualification or required list evidence supports it?
- **Location.** Is it registered and substantively operating in a western-region province or in the Hainan Free Trade Port? What share of revenue does its encouraged-industry main business provide?
- **R&D records.** Are R&D costs kept in a separate ledger for each project? Were any R&D projects commissioned from overseas?
- **Losses.** What losses from each of 2021 to 2025 remain unused, and was the company an HNTE or technology-based SME in any of those years?
- **Cross-border payments.** Does it pay dividends, interest, royalties, rent or other China-source income to non-residents? Does the recipient claim a tax treaty?
- **Prepayments.** Is it on monthly or quarterly prepayment, how much has been prepaid for 2026, and which method does it use (actual profit or another approved method)?
- **Open matters.** Is there any audit, notice from the tax bureau, reorganisation, group consolidation or Pillar Two exposure? If yes, see "When to refuse or refer".

## Sources

| Source | Official URL | Read on |
| --- | --- | --- |
| CIT Law. Read for Scope and who this is for, What is new or confirmed for 2026, Rates for tax year 2026 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html | 2026-11-14 |
| Implementation Regulations. Read for Scope and who this is for, Rates for tax year 2026, The method, step by step | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html | 2026-11-14 |
| MOF/STA announcement 2023 No. 12. Read for What is new or confirmed for 2026, Rates for tax year 2026, Small low-profit enterprises (小型微利企业) | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html | 2026-11-14 |
| MOF/STA announcement 2025 No. 16. Read for What is new or confirmed for 2026, Capped deductions and other income rules | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202601/t478898.html | 2026-11-14 |
| STA announcement 2025 No. 17. Read for What is new or confirmed for 2026, Filing and payment | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202507/t477034.html | 2026-11-14 |
| Cai Shui 2025 No. 3. Read for the extension of Hainan preferences to 31 December 2027 | https://policy.mofcom.gov.cn/claw/clawContent.shtml?id=103253 | 2026-11-27 |
| Hainan 2025 No. 2 official explanation. Read for substantive operations | https://syipb.sanya.gov.cn/tzcjjsite/zcjd/202508/c93ca29e929141488681c6fc58e888f7.shtml | 2026-11-27 |
| STA announcement 2023 No. 6. Read for Small low-profit enterprises (小型微利企业), Boundary and exception table, Filing and payment | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202303/t466615.html | 2026-11-14 |
| Caishui 2015 No. 119. Read for R&D super-deduction (研发费用加计扣除), Boundary and exception table, Ask the client first | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201511/t419949.html | 2026-11-14 |
| Shanghai Tax Bureau Q&A, 2026. Read for The method, step by step, Boundary and exception table, Returns for tax year 2025 being filed or corrected now | https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202604/t479958.html | 2026-11-14 |
| Shanghai Tax Bureau Q&A. Read for Small low-profit enterprises (小型微利企业) | https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202601/t478977.html | 2026-11-14 |
| HNTE Administrative Measures, Guokefahuo 2016 No. 32. Read for High and new technology enterprises (HNTE, 高新技术企业) at 15%, Boundary and exception table | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201603/t422248.html | 2026-11-14 |
| Shanghai Tax Bureau HNTE Q&A. Read for the tests for high and new technology enterprises (HNTE, 高新技术企业); the 15% rate itself is in EIT Law art. 28 | https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202505/t476449.html ; https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html | 2026-11-14 |
| MOF/STA/NDRC 2020 No. 23. Read for What is new or confirmed for 2026, Rates for tax year 2026, Regional 15% rates | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202005/t453507.html | 2026-11-14 |
| Caishui 2020 No. 31. Read for Regional 15% rates | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202009/t455145.html | 2026-11-14 |
| MOF/STA announcement 2023 No. 7. Read for What is new or confirmed for 2026, R&D super-deduction (研发费用加计扣除), Completion checklist | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202304/t466643.html | 2026-11-14 |
| MOF/STA announcement 2023 No. 44. Read for What is new or confirmed for 2026, R&D super-deduction (研发费用加计扣除) | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202309/t468737.html | 2026-11-14 |
| Caishui 2018 No. 64. Read for R&D super-deduction (研发费用加计扣除), Boundary and exception table | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201807/t440577.html | 2026-11-14 |
| Shanghai Tax Bureau R&D Q&A. Read for R&D super-deduction (研发费用加计扣除) | https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202111/t461170.html | 2026-11-14 |
| Caishui 2018 No. 76. Read for Losses carried forward, Boundary and exception table | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201807/t440878.html | 2026-11-14 |
| Caishui 2018 No. 15. Read for Capped deductions and other income rules | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201803/t436949.html | 2026-11-14 |
| Caishui 2018 No. 51. Read for Capped deductions and other income rules | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/201805/t439366.html | 2026-11-14 |
| MOF/STA announcement 2023 No. 37. Read for Capped deductions and other income rules | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202309/t468599.html | 2026-11-14 |
| STA 2018 No. 46 and current STA explanation. Read for equipment deduction timing | https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194911/content.html ; https://www.chinatax.gov.cn/chinatax/n810356/n3255681/c5249544/content.html | 2026-11-27 |
| STA form A106000. Read for loss expiry ordering | https://12366.chinatax.gov.cn/UserFiles/0000000002021010600013.html | 2026-11-27 |
| STA 2026 calendar. Read for quarterly prepayment dates | https://guangdong.chinatax.gov.cn/gdsw/yjsw_yhssyshj2024_zcwj_tgfgzl/2026-01/04/content_041e058244f84e9b83e6414129d434b8.shtml | 2026-11-27 |
| STA/MOF 2023 No. 11. Read for R&D claims at prepayment | https://fgk.chinatax.gov.cn/zcfgk/c100012/c5209840/content.html | 2026-11-27 |
| Cai Shui 2022 No. 19, Cai Shui 2026 No. 3 and Shanghai Lingang recognition measures. Read for special-zone periods | https://www.hengqin.gov.cn/lab/zccx/gjzc/content/post_3510124.html ; https://qh.sz.gov.cn/gkmlpt/content/12/12636/mpost_12636690.html ; https://www.sheitc.sh.gov.cn/gg/20250731/beec0ee27c694f5c9a5c6e75cfdabf4d.html | 2026-11-27 |
| Shanghai Tax Bureau Q&A, April 2026. Read for Capped deductions and other income rules, Filing and payment | https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202604/t480124.html | 2026-11-14 |
| STA announcement 2026 No. 13. Read for When to refuse or refer | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202607/t480970.html | 2026-11-14 |
| Shanghai Tax Bureau settlement Q&A. Read for Filing and payment | https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202405/t471967.html | 2026-11-14 |
| Tax Collection Administration Law. Read for Filing and payment, Penalties and interest | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/swzsgl/200609/t284229.html | 2026-11-14 |
| Shanghai Tax Bureau Q&A. Read for Filing and payment | https://shanghai.chinatax.gov.cn/tax/zcfw/rdwd/202511/t478219.html | 2026-11-14 |
| Detailed Rules for the Tax Collection Administration Law, Art. 29. Read for Penalties and interest | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/swzsgl/200402/t284445.html | 2026-11-14 |

| 国家税务总局政策法规库. Read for Scope and who this is for | https://fgk.chinatax.gov.cn/zcfgk/c102416/c5203416/content.html | 2026-11-14 |
| 关于非居民企业所得税源泉扣缴有关问题的公告. Read for Withholding on non-residents (源泉扣缴) | https://guangdong.chinatax.gov.cn/gdsw/zjfg/2017-10/28/content_df86b31feecb433b9312a7c5e809a8b9.shtml | 2026-11-27 |
| STA announcement 2017 No. 24 on HNTE relief (国家税务总局公告2017年第24号). Read for the HNTE preferential-rate administration rules | https://fgk.chinatax.gov.cn/zcfgk/c100012/c5194742/content.html | 2026-11-14 |

Not yet confirmed: whether any relief that ends on 31 December 2027 will be extended (no extension notice was among the pages read on 14 Nov 2026); the 2026 annual settlement form screens, which this skill does not set out.

> **General reference only.** This Guide is general tax/accounting reference material for AI-assisted workflows. It has not been reviewed for any specific person's facts, documents, elections, deadlines, residency, filing status or local procedures. A qualified professional in the relevant jurisdiction must review the work before filing, paying or taking a tax position.

**Scope limits:** apply the preserved refusal, exception and historical-period conditions. Confirm taxpayer-specific eligibility and the current local procedure before using an election or treaty claim. Future form-screen coordinates are not established here.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-27. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `cn-corporate-tax` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/cn-corporate-tax. If neither is available, confirm every figure against the official source pages cited above before relying on it.
