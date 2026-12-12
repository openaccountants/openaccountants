---
name: taiwan-vat
description: "Use this skill whenever asked to prepare, review or classify transactions for a Taiwan Business Tax (營業稅) return, handle uniform invoice (統一發票) compliance or advise on VAT registration and filing in Taiwan. Trigger on phrases like \"營業稅\", \"Taiwan business tax\", \"統一發票\", \"uniform invoice\", \"401 return\", \"申報營業稅\" or any Taiwan VAT/business tax request. Tax year 2026. Built from the law, not reviewed by an accountant."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/taiwan-vat"
  jurisdiction: "TW"
  tax_year: "2026"
  last_updated: "2026-12-12"
---

# Taiwan VAT

## Scope

### Section 1, Quick reference

**Quick reference**

| Field | Value |
| --- | --- |
| Country | Taiwan (中華民國 / Republic of China) |
| Tax | 營業稅 (Yíngyèshuì, Business Tax / VAT) |
| Currency | NTD (New Taiwan Dollar / 新台幣 NT$) |
| Tax year | Calendar year (1 Jan - 31 Dec) |
| Standard rate | 5% |
| Zero rate | 0% (exports; services related to exports or supplied in Taiwan but used abroad; international transport; bonded areas) (VAT Act art. 7) |
| Exempt | Qualifying medical and educational services, land sales and other supplies listed in VAT Act art. 8 |
| Tax registration | Every business registers before it starts trading (VAT Act art. 28); physical shops even below the threshold |
| Small business (小規模營業人) | Average monthly sales under NT$200,000: assessed by the bureau at 1% each quarter, no uniform invoices; monthly sales under NT$100,000 (goods) or NT$50,000 (services) are below the threshold and pay no business tax (from 1 January 2025) |
| Tax authority | 財政部國稅局 (Ministry of Finance, National Tax Administration / NTA) |
| Return form | 401 (general taxpayers); 403 (general taxpayers who also make exempt sales or use special methods); small businesses file no return (bureau assessment) |
| Filing portal | eTax (https://www.etax.nat.gov.tw) |
| Filing frequency | Bimonthly (每二月為一期) by the 15th day of the next period; zero-rated businesses may elect monthly |
| Deadline | 15th of month following reporting period (e.g., Jan-Feb period → 15 March) |
| Uniform invoice (統一發票) | Mandatory for B2B and B2C; government-issued invoice numbers |
| Contributor | Open Accountants Community |
| Skill version | 3.1 |

#### Key 401 return boxes

**Key 401 return boxes**

| Box | Meaning |
| --- | --- |
| 401-1 | Sales amount, taxable at 5% (課稅銷售額) |
| 401-2 | Output tax at 5% (銷項稅額) |
| 401-3 | Zero-rated sales (零稅率銷售額) |
| 401-4 | Exempt sales (免稅銷售額) |
| 401-5 | Total input tax (進項稅額合計) |
| 401-6 | Disallowed input tax (不得扣抵進項稅額) |
| 401-7 | Net input tax (進項稅額 − 不得扣抵) |
| 401-8 | Tax payable (應納稅額 = 401-2 − 401-7) |
| 401-9 | Excess credit carried forward (留抵稅額) |
| 401-10 | Net payable after prior credit |
| 74 | Full payment for foreign services (購買國外勞務), even when no tax is due. See Section 3.7. |

## Rates, bands and thresholds

| Item | Figure | Conditions | Source |
| --- | --- | --- | --- |
| General business tax rate | 5% | The Executive Yuan sets the rate within the 5% to 10% range in VAT Act art. 10 | https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0340080 |
| Zero rate | 0% | Exports, export-related services and services used abroad, duty-free shops, bonded areas, international transport (art. 7) | same |
| Small business and listed special cases | 1% | Small businesses assessed by the bureau (art. 13); farm produce sellers in wholesale markets 百分之零點一 (one tenth of one per cent) | same |
| Bank and insurance core business | 5% | Chapter IV Section 2 special regime (arts. 11 and 21). The rate is 1% for reinsurance premiums and 2% for sales under art. 11(1)(3) | same |
| Bimonthly return | By the 15th day of the next period | Every two months, whether or not there are sales (art. 35); zero-rated businesses may elect monthly, by the 15th of the next month | same |
| Late filing surcharge, up to 30 days | 1% of tax due per 2 days; 新臺幣一千二百元 to 一萬二千元 (1.2 thousand to 12 thousand NT dollars) | 新臺幣一千二百元 if no tax due (art. 49) | same |
| Late filing, over 30 days | 30% of assessed tax; 新臺幣三千元 to 三萬元 (3 thousand to 30 thousand NT dollars) | 新臺幣三千元 if no tax due (art. 49) | same |
| Missing or under-issued uniform invoices | Up to 5 times the tax, capped at 新臺幣一百萬元 (1 million NT dollars) | Suspension after 3 findings in a year (art. 52) | same |
| Evasion | Up to 5 times the evaded tax | art. 51 | same |
| Small business assessment limit | Average monthly sales under 20萬元 (200 thousand NT dollars) | 1% assessment, ordinary receipts allowed | https://www.mof.gov.tw/singlehtml/384fb3077bb349ea973e7fc6f13b6974?cntId=90e4c55bc36d4054a5209f65e749f901 |
| Small business threshold, goods | 10萬元 (100 thousand NT dollars) a month | Below it no business tax; raised from 1 January 2025 | https://www.mof.gov.tw/singlehtml/384fb3077bb349ea973e7fc6f13b6974?cntId=4e040848cb7044ce8d2c8540bd628f5f |
| Small business threshold, services | 5萬元 (50 thousand NT dollars) a month | Same, raised from 1 January 2025 | same |
| Foreign e-service suppliers to individuals | Register above 新臺幣六十萬元 (600 thousand NT dollars) of annual sales | Previously 新臺幣四十八萬元 | https://law-out.mof.gov.tw/LawContent.aspx?id=GL011581 |
| Late payment surcharge | 1% per 3 days, up to 10% | Tax Collection Act art. 20 | https://www.ntbt.gov.tw/singlehtml/2dbb2b6ec3714b469267299f687be37c?cntId=6047d2df3fb144a6abb413dd828da9b7 |

## Ask the client first

### Section 2, Required inputs and refusal catalogue

#### Required inputs

- **Minimum viable**: bank statement for the bi-monthly period in CSV, PDF or pasted text. Confirmation of taxpayer type (general 一般 or small business 小規模).
- **Recommended**: uniform invoices (統一發票) for all sales, purchase invoices for all input credits claimed above NTD 10,000, business registration certificate (統一編號 8-digit business ID).
- **Ideal**: complete invoice register, 進項憑證 (input vouchers), prior period return and credit carried forward (留抵稅額), export documentation.
- **Refusal if minimum missing**: SOFT WARN. No bank statement = hard stop. "Input tax credits require uniform invoices (統一發票 or 電子發票). All credits are provisional pending invoice confirmation."

### Section 9, Onboarding fallback

If the client provides a bank statement but cannot answer all questions immediately:

1. Classify all transactions using the pattern library (Section 3)
2. Apply conservative defaults (Section 1)
3. Mark Tier 2 items as "PENDING, reviewer must confirm"
4. Generate working paper with flags

```
TAIWAN BUSINESS TAX ONBOARDING, MINIMUM QUESTIONS
1. Are you a general taxpayer (一般納稅義務人) or small business (小規模)?
2. Your 統一編號 (8-digit business number)?
3. Filing period: which bi-monthly period does this bank statement cover?
4. Do you have any export sales (paid in foreign currency from foreign clients)?
5. Any vehicle expenses? Business-use percentage?
6. Who billed each SaaS or payment service? Do you have the uniform invoice or foreign supplier's invoice?
7. Do you make any exempt sales (such as land sales)? Which supplies do the services support?
8. Prior period excess credit (留抵稅額) carried forward amount?
```

## The method, step by step

### Section 3, Supplier pattern library

Match by case-insensitive substring on counterparty or reference. Most specific match wins. Fall through to Section 5 if no match.

#### 3.1 Taiwanese banks, interest and fees

If the statement shows only a bank name, 手續費, 帳管費 or 匯費, check the agreement and invoice to identify the service.

| Pattern | Treatment | Notes |
| --- | --- | --- |
| 利息 (loan interest), core banking fees | No input credit | The bank pays 5% under the Chapter IV Section 2 special regime (VAT Act arts. 11 and 21). Article 8 does not exempt these charges. |
| 代理收付款項手續費 | Non-core, 5% | Agency collection and payment fees (non-core revenue regulations art. 3(1)(1)) |
| 轉帳卡及信用卡支付業務手續費 | Non-core, 5% | Debit and credit card payment handling fees (art. 3(1)(4) of the same regulations) |
| 利息收入, 存款利息 | Check the source | For deposit interest received by a non-bank business, see Example 6. |

Non-core fees attract the general 5% rate (VAT Act arts. 10 and 11(1)(1)). A bank may apply to use Chapter IV Section 1 for qualifying fees (art. 24). For fees billed under Section 1, a general taxpayer can claim 5% input tax for taxable business use with a valid uniform invoice showing the buyer's 統一編號 (art. 33).

Bank name patterns include 中華郵政 (CHUNGHWA POST BANK), 台灣銀行 (BANK OF TAIWAN, BOT), 合作金庫 (TAIWAN COOPERATIVE BANK, TCB), 第一銀行 (FIRST COMMERCIAL BANK), 兆豐銀行 (MEGA BANK, MEGA INTERNATIONAL), 玉山銀行 (E.SUN BANK), 國泰世華 (CATHAY UNITED BANK), 富邦銀行 (TAIPEI FUBON BANK), 永豐銀行 (SINOPAC BANK) and 中信銀行 (CTBC BANK, 中國信託).

#### 3.2 Taiwanese government and statutory (exclude)

**3.2 Taiwanese government and statutory (exclude)**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| 財政部, 國稅局, NTA | EXCLUDE | Tax payment, not a supply |
| 營業稅, 綜所稅, 所得稅 | EXCLUDE | Tax remittance |
| 勞保, 健保, 勞工保險, 全民健康保險 | EXCLUDE | Social insurance, out of scope |
| 勞動部, 勞工局 | EXCLUDE | Government authority fees |
| 公路監理, 地方稅 | EXCLUDE | Licensing/local tax, not a supply |
| 中華民國專利局, 智財局 | EXCLUDE | Government IP fees |

#### 3.3 Taiwanese utilities (taxable at 5%)

**3.3 Taiwanese utilities (taxable at 5%)**

| Pattern | Treatment | Rate | Notes |
| --- | --- | --- | --- |
| 台灣電力, TAIWAN POWER, TAIPOWER | Input 5% | 5% | Electricity, taxable |
| 台灣自來水, TAIWAN WATER | Input 5% | 5% | Water, taxable |
| 中華電信, CHUNGHWA TELECOM, CHT | Input 5% | 5% | Telecom/broadband, taxable |
| 台灣大哥大, TAIWAN MOBILE | Input 5% | 5% | Mobile, taxable |
| 遠傳電信, FAR EASTONE | Input 5% | 5% | Mobile, taxable |
| 台灣之星, TAIWAN STAR (now TWM) | Input 5% | 5% | Mobile, taxable |
| 台灣固網, TFIX | Input 5% | 5% | Fixed-line, taxable |

#### 3.4 Transport and logistics (taxable at 5%)

**3.4 Transport and logistics (taxable at 5%)**

| Pattern | Treatment | Rate | Notes |
| --- | --- | --- | --- |
| 台灣高鐵, THSR, 高鐵 | Input 5% | 5% | High-speed rail, taxable |
| 台灣鐵路, TRA, 台鐵 | Input 5% | 5% | Rail, taxable |
| 台北捷運, TAIPEI MRT, 北捷 | Input 5% | 5% | Metro, taxable |
| 高雄捷運, KAOHSIUNG MRT | Input 5% | 5% | Metro, taxable |
| 統聯客運, UBUS | Input 5% | 5% | Long-distance bus, taxable |
| 中華航空, CHINA AIRLINES, CAL | Check route | 0%/5% | International 0%; domestic 5% |
| 長榮航空, EVA AIR | Check route | 0%/5% | Same |
| 黑貓宅急便, YAMATO TAIWAN | Input 5% | 5% | Domestic courier, taxable |
| 新竹物流, HSINCHU TRANSPORT | Input 5% | 5% | Domestic freight, taxable |
| 大榮貨運, GREAT WALL TRANSPORT | Input 5% | 5% | Freight, taxable |
| 台灣宅配通, TAIWAN DELIVERY | Input 5% | 5% | Courier, taxable |

#### 3.5 Food and retail

VAT Act art. 19(1)(3)–(4) bars input credits for social entertainment (交際應酬), ordinary staff meals and employee welfare or personal benefits. Article 19(1)(2) excludes non-business purchases.

A meal at a genuine business-review meeting (業務檢討會 or 業務會報) can qualify for input VAT credit if the facts establish a business purpose and the buyer holds a valid uniform invoice showing its 統一編號. See [MOF eTax Q&A 9321](https://www.etax.nat.gov.tw/etwmain/tax-info/understanding/tax-q-and-a/national/business-tax/calculation/rEJ0o8r), citing Tai-Shui Er Fa No. 7523449.

| Pattern | Treatment | Rate | Notes |
| --- | --- | --- | --- |
| 7-ELEVEN TAIWAN, 統一超商, 全家便利商店, FAMILY MART TAIWAN, 萊爾富, HI-LIFE, OK MART | Conditional input credit | 5% | Claim only for verified taxable business supplies on a valid uniform invoice showing the buyer's 統一編號. Exclude entertainment and staff perks. |
| 全聯福利中心, PX MART, 大潤發, RT-MART TAIWAN, 家樂福, CARREFOUR TAIWAN, 愛買, JASON'S | Conditional input credit | 5% | Check each item. Claim only for verified taxable business supplies on a valid uniform invoice showing the buyer's 統一編號. Exclude entertainment and staff perks. |
| 餐廳, 飲食 (eat-in) | Conditional input credit | 5% output VAT | Check the purpose of the meal and the invoice. Exclude social entertainment, ordinary staff meals and employee benefits. |

#### 3.6 SaaS, local Taiwanese suppliers (5%)

**3.6 SaaS, local Taiwanese suppliers (5%)**

| Pattern | Treatment | Rate | Notes |
| --- | --- | --- | --- |
| 104人力銀行, 104 JOB BANK | Input 5% | 5% | HR platform, taxable |
| 1111人力銀行 | Input 5% | 5% | HR platform, taxable |
| 鼎新電腦, DIGIWIN | Input 5% | 5% | Taiwanese ERP, taxable |
| 資通電腦, ARES | Input 5% | 5% | Taiwanese software, taxable |
| LINE (Taiwan entity) | Input 5% | 5% | If billed via Taiwan entity |

#### 3.7 SaaS, international suppliers

Check the billing entity on the invoice for GOOGLE (Workspace, Ads, Cloud), MICROSOFT (365, Azure), ADOBE, META, FACEBOOK ADS, SLACK, ZOOM, NOTION, ANTHROPIC, CLAUDE, OPENAI, CHATGPT, GITHUB and AWS.

If a Taiwan entity bills the buyer, a general taxpayer can claim 5% input tax for taxable business use with a valid uniform invoice showing the buyer's 統一編號 (VAT Act arts. 19 and 33).

If the foreign supplier has no fixed place of business in Taiwan, apply VAT Act art. 36. By the 15th of the next filing period after payment, Chapter IV Section 1 buyers must report the full payment in [box 74](https://www.mof.gov.tw/singlehtml/384fb3077bb349ea973e7fc6f13b6974?cntId=b9c8de4604954264957d1d2c3dc96515) (營業稅申報書第74欄位) and pay any tax due. Use Form 401 for a fully taxable business or Form 403 for a mixed business. Report the payment even when the tax is zero.

For a mixed business (兼營營業人), check which method it uses under the [Mixed Business Calculation Regulations](https://law.moj.gov.tw/LawClass/LawAll.aspx?PCode=G0340085) (兼營營業人營業稅額計算辦法). For a business with only taxable and exempt sales, the period's non-deductible ratio is net exempt sales ÷ total net sales. Exclude land, government bonds and securities subject to securities transaction tax from both figures. Article 3 does not require truncation to a whole percentage.

In the annual adjustment table, [MOF e-filing directions, point 23(5)](https://law-out.mof.gov.tw/LawContent.aspx?id=GL009478) require the annual non-deductible ratio (全年度不得扣抵比例) as a whole percentage. Discard the decimal places (小數點以下不計入).

| Buyer | Art. 36 tax on the payment |
| --- | --- |
| Fully taxable Chapter IV Section 1 buyer using the service solely for taxable supplies | NT$0 payable (免予繳納). No input credit arises. |
| Mixed buyer using the proportional deduction method (比例扣抵法, art. 6) | Payment × 5% × non-deductible ratio. |
| Mixed buyer using the direct deduction method (直接扣抵法, arts. 8-1 and 8-2) | Use the records to separate payments by use. Pay NT$0 for exclusively taxable use and the full 5% for exclusively exempt use. Apply the non-deductible ratio to 5% of the payment only for shared taxable and exempt use. |
| Wholly exempt buyer, buyer outside Section 1 or non-business buyer | Pay the full 5%, subject to the B2C e-services rule below. |

For B2C e-services supplied to individuals in Taiwan, the foreign supplier registers and charges 5% when its annual sales to those individuals exceed NT$600,000 (arts. 2-1, 28-1 and 36).

#### 3.8 Payment processors

Declare the full gross sales price, even if the processor deducts a fee before settlement. Exclude the sale's own VAT from taxable sales. Record the fee separately as an expense and never deduct it from sales (VAT Act arts. 14 and 16, NTBNA response of 20 April 2026).

| Pattern | Treatment | Notes |
| --- | --- | --- |
| LINE PAY 手續費 | Domestic, 5% | Electronic payment handling fee |
| 街口支付, JKOPAY 手續費 | Domestic, 5% | Electronic payment handling fee |
| 先買後付, BNPL merchant service fees | Domestic, 5% | The provider invoices the merchant separately for the service fee (Kaohsiung NTB, 25 March 2026). |
| STRIPE (transaction fees), PAYPAL (fees) | Art. 36 if billed by a foreign entity with no fixed place in Taiwan | For Form 401 or 403, report the fee in box 74. Apply Section 3.7 for the buyer's status, deduction method and use. |

Domestic third-party payment, e-payment and BNPL merchant fees are taxable at 5% under Chapter IV Section 1 (VAT Act arts. 10 and 14). The provider issues a triplicate uniform invoice or B2B e-invoice. A general taxpayer can claim 5% input tax for taxable business use with a valid uniform invoice showing the merchant's 統一編號 (art. 33). Article 8 does not exempt domestic or foreign payment processing fees.

#### 3.9 Internal transfers and exclusions

**3.9 Internal transfers and exclusions**

| Pattern | Treatment | Notes |
| --- | --- | --- |
| 帳戶轉帳, 內部轉帳 | EXCLUDE | Internal movement |
| 借款, 還款, 貸款 | EXCLUDE | Loan principal, out of scope |
| 薪資, 工資 | EXCLUDE | Payroll, outside business tax scope |
| 股利, 股息 | EXCLUDE | Dividend, outside scope |
| 押金, 保證金 | EXCLUDE | Deposit, out of scope until applied |
| ATM提款 | Tier 2, ask | Default exclude; ask purpose |

### Section 5, Tier 1 rules (compressed)

#### 5.1 Standard rate 5%

- **Standard rate**: 5%

#### 5.2 Zero rate, exports

- **Zero rate**: Exports of goods; services related to exports or supplied in Taiwan but used abroad; duty-free shop sales to departing travellers; sales to bonded-area businesses; international transport (VAT Act art. 7). Evidence: customs export declaration for goods; contracts and foreign-exchange receipts for services.  _(VAT Act art. 7)_

#### 5.3 Exempt supplies

- VAT Act art. 8 exempts land sales, qualifying medical, educational and cultural services, specified securities and certain postal services. Financial services qualify only where art. 8 specifically lists them. See Sections 3.1 and 3.8 for bank and payment fees. Exempt sales carry no output tax. Costs attributable to them carry no input credit.

#### 5.4 Uniform invoice (統一發票)

- **Uniform invoice requirements**: All taxable sales must be evidenced by a uniform invoice (統一發票) with a government-issued sequential number. Required fields: seller's business number (統一編號), buyer's business number (for B2B), transaction date, description, taxable amount, tax amount. Electronic invoices (電子發票) allowed if registered on the e-invoice platform.

#### 5.5 Input credit rules

- Claim input tax only for taxable business use with a valid uniform invoice or other approved voucher showing the buyer's 統一編號 (art. 33). Article 19 blocks undocumented or non-business purchases and passenger cars for own use. Apply Section 3.5 to meals, entertainment and employee benefits. Mixed businesses use proportional or direct deduction.

#### 5.6 Cross-border electronic services

- For **business buyers**, check the billing entity (Section 3.7). On Form 401 or 403, report the full art. 36 payment in box 74 even if no tax is due. Under proportional deduction, mixed buyers multiply 5% of each payment by the non-deductible ratio. Under direct deduction, apply that ratio only to shared use. Pay NT$0 for taxable use only and 5% for exempt use only.
- For **sales to individuals in Taiwan**, the foreign supplier with no fixed place in Taiwan registers and charges 5% once annual sales of those e-services exceed NT$600,000 (previously NT$480,000). See VAT Act arts. 2-1, 6(4), 28-1 and 36 and the MOF threshold ruling.

#### 5.7 Small business tax (小規模營業人)

- **Small business tax**: Small businesses (average monthly sales under NT$200,000) are assessed by the National Taxation Bureau at 1% of the assessed sales, with quarterly tax bills; they file no return, may issue ordinary receipts instead of uniform invoices (art. 32) and claim no input credit (qualifying input vouchers can reduce the assessed tax by a set fraction). Below NT$100,000 a month (goods) or NT$50,000 (services) no business tax is due (from 1 January 2025). Correction: the old file said NT$80,000 / 40,000 and a quarterly Form 403.

#### 5.8 Filing deadlines

**Filing deadlines**

| Filer | Period | Due date |
| --- | --- | --- |
| General taxpayer (bi-monthly) | Jan-Feb, Mar-Apr, May-Jun, Jul-Aug, Sep-Oct, Nov-Dec | 15th of following month |
| Small business | Assessed quarterly by the bureau | Pay the quarterly tax bill; no return |
| Zero-rate business that elected monthly | Each month | 15th of the following month |

#### 5.9 Penalties

**Penalties**

| Offence | Penalty |
| --- | --- |
| Late filing, up to 30 days (滯報金) | 1% of the tax due for every 2 days, minimum NT$1,200, maximum NT$12,000 (NT$1,200 if no tax due) (art. 49) |
| Late filing, over 30 days (怠報金) | 30% of the assessed tax, minimum NT$3,000, maximum NT$30,000 (NT$3,000 if no tax due) (art. 49) |
| Late payment (滯納金) | 1% for every 3 days, up to 10%, then interest (Tax Collection Act art. 20; VAT Act art. 50) |
| Failure to issue or under-issuing uniform invoices | Tax on the missing sales plus a fine up to 5 times that tax, capped at NT$1,000,000; business suspended after 3 findings in a year (art. 52) |
| Tax evasion | Up to 5 times the evaded tax and possible suspension (art. 51) |

### Section 7, Excel working paper template

**Form 401 only.** The ordinary output and input VAT calculation in A1–B6 and C1–C2 applies only to purely taxable Chapter 4 Section 1 businesses.

For a mixed business (兼營營業人, Form 403), F1–F4 and C1 cover art. 36 only. Do not deduct the full balance after art. 19 exclusions. Apportion ordinary input tax under the [Dual-Status Business Entities Computation Regulations](https://law.moj.gov.tw/LawClass/LawAll.aspx?PCode=G0340085) using the proportional deduction method (art. 4) or the direct deduction method (arts. 8-1 and 8-2). Add the non-deductible share to B5 so B6 includes only deductible input tax. Include the annual adjustment in C2 for the final filing period (Nov–Dec for bimonthly filers) under art. 7 or 8-2.

```
TAIWAN BUSINESS TAX WORKING PAPER, 營業稅計算表
Period: ____________  Entity: ____________  統一編號: ____________

A. OUTPUT TAX (銷項稅額)
  A1. Sales at 5% before fees, excluding VAT  ___________
  A2. Output tax at 5% (A1 × 5%)              ___________
  A3. Zero-rated exports (net)                ___________
  A4. Exempt sales (net)                      ___________

B. INPUT TAX (進項稅額)
  B1. Domestic purchases, 5% (net)           ___________
  B2. Input tax at 5% (B1 × 5%)               ___________
  B3. Import business tax paid                ___________
  B4. Total input tax (B2 + B3)               ___________
  B5. Disallowed input (art. 19)              ___________
  B6. Net input (B4 − B5)                     ___________

FOREIGN SERVICES (art. 36)
  F1. Total payments for foreign services     ___________  (Form 401 box 74 or Form 403 box 74, even if C1 is zero)
  F2. Non-deductible ratio if needed          ___________  (Section 3.7)
  F3. Exempt-only payments (direct method)    ___________
  F4. Shared payments (direct method)         ___________

C. NET PAYABLE
  C1. Art. 36 tax on foreign services         ___________
      Fully taxable Section 1 buyer = NT$0
      Mixed buyer, proportional deduction = F1 × 5% × F2
      Mixed buyer, direct deduction = F3 × 5% + F4 × 5% × F2 (taxable use only = NT$0)
      Wholly exempt or non-Section 1 business = F1 × 5%
  C2. Net tax (A2 + C1 − B6)                  ___________
  C3. Prior period credit carried forward     ___________
  C4. Net payable / (excess credit) (C2 − C3) ___________

REVIEWER FLAGS:
  [ ] All uniform invoices (統一發票) confirmed?
  [ ] Export FX evidence available for zero-rated sales?
  [ ] Vehicle use percentage confirmed?
  [ ] Billing entity, business use and art. 36 treatment confirmed for SaaS and processor fees?
  [ ] Gross sales reconciled to payouts plus fees withheld?
  [ ] Mixed buyer's method, use and any required ratio confirmed?
```

### Section 8, Bank statement reading guide

#### Common Taiwanese bank CSV formats

**Common Taiwanese bank CSV formats**

| Bank | Key columns | Date format | Amount |
| --- | --- | --- | --- |
| 玉山銀行 E.SUN | 交易日期, 摘要, 交易金額, 餘額 | YYYY/MM/DD | NTD integer or decimal |
| 國泰世華 Cathay | 交易日, 說明, 存入, 提出, 餘額 | YYYY/MM/DD | NTD |
| 中信銀行 CTBC | 交易日期, 交易說明, 轉入金額, 轉出金額, 餘額 | YYYY-MM-DD | NTD |
| 富邦銀行 Fubon | 交易日期, 交易種類, 金額, 餘額 | YYYYMMDD | NTD |
| 台灣銀行 BOT | 交易日, 摘要, 借方金額, 貸方金額, 餘額 | YYYY/MM/DD | NTD |
| 中華郵政 Chunghwa Post | 日期, 說明, 取款, 存款, 餘額 | YYYY/MM/DD | NTD |

#### Key Taiwanese banking terms

**Key Taiwanese banking terms**

| Chinese | Meaning | Classification hint |
| --- | --- | --- |
| 轉帳收入 / 入款 | Incoming transfer | Potential revenue |
| 轉帳支出 / 扣款 | Outgoing transfer / debit | Potential expense |
| 自動扣款 | Auto-debit / standing order | Recurring expense |
| 外匯入款 | Foreign currency receipt | Potential export |
| 手續費 | Handling fee | Identify the service and billing entity (Sections 3.1 and 3.8) |
| 利息收入 | Interest income | Check for deposit interest received (Example 6) |
| 餘額 | Balance | Running balance, ignore |
| 摘要 / 說明 | Description / narrative | Key classification field |
| ATM提款 | ATM withdrawal | Tier 2, ask |
| 薪資 | Salary | Out of scope |

## Boundary and exception table

#### Conservative defaults

**Conservative defaults**

| Ambiguity | Default |
| --- | --- |
| Unknown rate on a sale | 5% |
| Unknown counterparty country | Domestic Taiwan |
| Unknown B2B vs B2C for foreign customer | B2C, charge 5% |
| Unknown business-use % (vehicle, phone) | 0% credit |
| Unknown invoice type | No input credit until uniform invoice confirmed |
| Unknown whether exempt or taxable service | Taxable at 5% |
| Unknown export documentation | Not zero-rated, 5% default |

#### Red flag thresholds

**Red flag thresholds**

| Threshold | Value |
| --- | --- |
| HIGH single transaction | NTD 300,000 |
| HIGH tax delta on single default | NTD 15,000 |
| MEDIUM counterparty concentration | >40% of output or input |
| MEDIUM conservative default count | >4 per period |
| LOW absolute net tax position | NTD 100,000 |

### Section 6, Tier 2 catalogue

#### 6.1 Vehicle expenses, business-use percentage

- **Vehicle expenses, business-use percentage**: **What it shows:** Fuel, tolls, parking or vehicle lease payment. **What's missing:** Proportion of business vs. personal use. **Conservative default:** 0% input credit. **Question to ask:** "Is this vehicle used exclusively for business? If mixed, what is the estimated business-use percentage? Is a mileage log kept?"

#### 6.2 Export qualification for services

- **Export qualification for services**: **What it shows:** Revenue from a foreign customer. **What's missing:** Whether payment was received in foreign currency and the service was consumed outside Taiwan. **Conservative default:** Taxable at 5%. **Question to ask:** "Was payment received in foreign currency? Was the service entirely consumed by a foreign entity outside Taiwan?"

#### 6.3 International SaaS, billing entity and use

**Keep the classification pending** until the buyer confirms who issued the invoice and how it uses the service. A missing Taiwan business number alone does not trigger self-assessment.

- If a Taiwan entity billed the buyer, claim 5% input tax for eligible business use with a valid uniform invoice showing the buyer's 統一編號.
- If the foreign supplier has no fixed place in Taiwan, report the full payment in box 74 of Form 401 or 403 (Section 3.7). A fully taxable Section 1 buyer owes NT$0.
- For a mixed buyer, confirm the deduction method. With proportional deduction, multiply 5% of the payment by the non-deductible ratio. With direct deduction, verify actual use. Pay NT$0 for taxable use only, the full 5% for exempt use only and 5% × the non-deductible ratio for shared use.

#### 6.4 Mixed residential/commercial property rent

- **Mixed residential/commercial property rent**: **What it shows:** Rent payment. **What's missing:** Whether commercial (taxable) or residential (depends, residential land exempt but building portion taxable in some cases). **Conservative default:** Taxable at 5% if commercial; check for exempt status. **Question to ask:** "Is this rent for commercial office space or residential? Does the landlord issue a uniform invoice?"

#### 6.5 ATM cash withdrawals

- **ATM cash withdrawals**: **What it shows:** Cash withdrawal. **What's missing:** What the cash was spent on. **Conservative default:** Exclude. **Question to ask:** "What was this cash used for? Do you have receipts?"

## Worked cases

### Section 4, Worked examples

Six classifications from a hypothetical Taipei-based IT consultant. Format: 玉山銀行 (E.SUN Bank) CSV.

#### Example 1, Domestic B2B revenue (5%)

**Input line:**
`2026/04/15  轉帳收入  中信工程顧問股份有限公司  統一發票: WX12345678  +525,000  NT$`

**Reasoning:**
Incoming NTD 525,000 from a Taiwan company for IT consulting. Business tax at 5%. Gross NTD 525,000 includes 5% tax. Net = NTD 500,000 (課稅銷售額) + NTD 25,000 output tax. A uniform invoice (統一發票) must be issued with the 8-digit business number of the buyer. Report on Form 401 box 401-1.

**Classification:** Output tax 5%, NTD 25,000. Net sales: NTD 500,000.

#### Example 2, Export service (zero-rated, paid in foreign currency)

**Input line:**
`2026/04/22  外匯入款  ACME CORPORATION USA  Consulting Invoice TW-2026-018  +USD 10,000 (NTD 312,000)`

**Reasoning:**
USD payment from a US company for consulting services. Services provided to a foreign business paid in foreign currency qualify for zero-rating under the Business Tax Act. Evidence: contract, foreign wire transfer record. Report NTD 312,000 on box 401-3 (zero-rated). No output tax. Confirm: (a) service consumed by a foreign company; (b) payment received in foreign currency.

**Classification:** Zero-rated export, NTD 312,000. Output tax: NTD 0.

#### Example 3, Utility expense (5%, input credit)

**Input line:**
`2026/04/10  自動扣款  台灣電力股份有限公司  電費 2026年3月  -4,200  NT$`

**Reasoning:**
Monthly electricity bill from Taiwan Power (Taipower). Standard 5% business tax. NTD 4,200 gross. Net = NTD 4,000 + NTD 200 input tax. Taipower issues a uniform invoice, input credit of NTD 200 is claimable. Report on 401-5 (total input tax).

**Classification:** Input tax 5%, NTD 200. Net expense: NTD 4,000.

#### Example 4, International SaaS under art. 36 (Google Ads)

**Input line:**
`2026/04/08  扣款  GOOGLE ASIA PACIFIC PTE  Google Ads April 2026  -31,500  NT$`

**Reasoning:**
Assume the Singapore supplier has no fixed place of business in Taiwan. Consider the same NT$31,500 payment for 2 buyers under VAT Act art. 36.

- **Buyer A**, the consultant, is a fully taxable Chapter IV Section 1 buyer and uses the ads solely for taxable supplies. Reverse-charge tax payable is NT$0 and the input credit is NT$0. Buyer A must still report **NT$31,500 in Form 401 box 74** by the 15th of the next filing period (15 May 2026).
- **Buyer B** uses the ads for both taxable and exempt supplies and applies the proportional deduction method. Buyer B reports **NT$31,500 in Form 403 box 74** by the same date. With an illustrative non-deductible ratio of 40%, tax payable is NT$31,500 × 5% × 40% = **NT$630**.

Under the **direct deduction method**, Buyer B would still report the full payment. Buyer B would pay NT$0 for exclusively taxable use or NT$31,500 × 5% = NT$1,575 for exclusively exempt use. Only shared use would give NT$630 at the same 40% ratio.

```oa-check
name: TW 2026 art. 36 tax on a foreign service, fully taxable vs partly exempt buyer
inputs:
  fee: 31500
  exempt_share: 0.40
steps:
  - full_rate_tax: fee * 0.05
  - buyer_a: 0
  - buyer_b: full_rate_tax * exempt_share
expected:
  full_rate_tax: 1575
  buyer_a: 0
  buyer_b: 630
```

#### Example 5, Blocked input (personal vehicle)

**Input line:**
`2026/04/05  扣款  中油加油站  加油費  -3,000  NT$`

**Reasoning:**
Fuel from CPC (China Petroleum Corporation / 中油). Vehicle expenses. Input tax on purchases for a passenger car for own use (自用乘人小汽車) is not creditable at all (VAT Act art. 19(1)(5)), whatever the business use; trucks and vehicles held for sale or hire are not caught. Correction: the old file allowed full credit for a "dedicated business vehicle". Ask what vehicle it is.

**Classification:** Passenger car: no input credit. Other vehicle: credit if used for taxable business. Default: no input credit until the vehicle type is confirmed.

#### Example 6, Bank deposit interest received

**Input line:**
`2026/04/01  利息收入  玉山銀行  存款利息 2026年3月  +1,250  NT$`

**Reasoning:**
The bank credited NT$1,250 of deposit interest to the consultant. The consultant made no sale in return. Distinguish this receipt from interest a bank charges on a loan (Section 3.1).

**Classification:** Exclude the deposit interest from the consultant's sales. No output tax arises.

For Buyer A's March–April return, NT$25,000 output tax less NT$200 input tax and no prior credit leaves NT$24,800 payable. Report the NT$31,500 payment separately in box 74.

```oa-check
name: TW 2026 bimonthly 401 return from the examples
inputs:
  b2b_gross: 525000
  utility_gross: 4200
  prior_credit: 0
steps:
  - output_tax: round(b2b_gross / 1.05 * 0.05, 0)
  - input_tax: round(utility_gross / 1.05 * 0.05, 0)
  - payable: output_tax - input_tax - prior_credit
expected:
  output_tax: 25000
  input_tax: 200
  payable: 24800
```

## When to refuse or refer

#### Refusal catalogue

- **R-TW-1, Small business (小規模) with input credit claims**: Small businesses (小規模營業人) are taxed on a simplified basis and cannot claim input credits. They file no return: the bureau assesses 1% of sales quarterly. This skill can compute the assessed tax but cannot process input credits for small businesses.  _(R-TW-1)_
- **R-TW-2, Special industry taxpayers**: Banks, insurance companies and certain financial institutions have different business tax calculation methods. Out of scope.  _(R-TW-2)_
- **R-TW-3, Partial exemption**. Refer to a 會計師 if the method is unclear, the records do not support direct deduction or a required period or annual ratio is missing.  _(R-TW-3)_
- **R-TW-4, Cross-border electronic services (B2C)** registration falls outside domestic filing. Foreign suppliers with no fixed place in Taiwan must register and charge 5% when annual e-service sales to individuals in Taiwan exceed NT$600,000.  _(R-TW-4)_
- **R-TW-5, Land transactions**: Sales of land are exempt from business tax. If this forms a significant portion of transactions, proration rules apply, escalate.  _(R-TW-5)_

### Prohibitions

- NEVER claim input credit without a valid uniform invoice (統一發票)
- NEVER zero-rate a service without evidence that it is export-related or used abroad (and foreign-exchange receipts)
- NEVER allow small business taxpayers to claim input credits
- Do not omit a foreign-service payment from box 74 because no tax is due. Apply Section 3.7 to mixed buyers and check the B2C exception.
- NEVER treat a bank name or payment fee as evidence of an art. 8 exemption. Check the service and invoice.
- NEVER reduce sales by payment handling fees.
- Exclude ordinary staff meals, employee welfare or personal benefits and social entertainment. Assess genuine business-review meals on the facts (Section 3.5).
- NEVER present calculations as definitive, direct to a licensed 會計師 (CPA) for confirmation

## Completion checklist

### Section 10, Reference material

#### Key legislation

**Key legislation**

| Topic | Reference |
| --- | --- |
| Business Tax Act | 加值型及非加值型營業稅法 |
| Standard rate | Business Tax Act Article 10 |
| Zero rate | Business Tax Act Article 7 |
| Exemptions | Business Tax Act Articles 8-9 |
| Uniform invoice | 統一發票使用辦法 |
| Cross-border e-services | VAT Act arts. 2-1, 6(4), 28-1 and 36. MOF ruling on the B2C registration threshold |
| Small business | Business Tax Act Article 13 |
| Penalties | VAT Act arts. 45 to 52; Tax Collection Act art. 20 |

#### Known gaps

- Refer unresolved mixed-use allocations or missing ratios to a 會計師
- Financial institution special calculation, escalate
- Non-resident B2C e-service registration, out of scope
- Land transaction exemption interaction, verify with 會計師

#### Self-check before filing

- [ ] All uniform invoices issued for taxable sales
- [ ] Export FX documentation held for zero-rated sales
- [ ] Input tax correctly split: taxable vs. exempt vs. blocked
- [ ] SaaS and processor fees checked against the billing entity and invoice. Full art. 36 payments reported in box 74 on Form 401 or 403 and tax calculated separately
- [ ] Sales reported in full before payment handling fees
- [ ] Prior period credit (留抵稅額) correctly carried forward
- [ ] Blocked vehicle costs, social entertainment, ordinary staff meals and employee benefits excluded. Business-review meals supported by the facts and a valid invoice

#### Changelog

**Changelog**

| Version | Date | Change |
| --- | --- | --- |
| 1.0 | 2024 | Initial release |
| 2.0 | April 2026 | Full v2.0 rewrite: pattern library, worked examples, no inline tier tags |
| 3.0 | 14 November 2026 | World standard: method headings, linked rates table, VAT Act articles checked, small business, art. 36, vehicle and penalty rules corrected |
| 3.1 | 12 December 2026 | Corrected art. 36 calculations and the working paper. Clarified meal and retail credits, bank and processor fees and gross sales reporting. |

## Sources

| Source | URL | Read on |
| --- | --- | --- |
| Value-added and Non-value-added Business Tax Act, Ministry of Justice. Arts. 2-1, 3, 6, 7, 8, 10, 11, 13, 14, 16, 19, 21, 24, 28, 28-1, 32, 33, 35, 36 and 49 to 52 | https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0340080 | 2026-12-12 |
| MOF, National Taxation Bureau of the Central Area, 10 July 2026. Box 74 reporting and payment deadline for cross-border electronic services | https://www.mof.gov.tw/singlehtml/384fb3077bb349ea973e7fc6f13b6974?cntId=b9c8de4604954264957d1d2c3dc96515 | 2026-12-12 |
| Regulations for Computation of Business Tax by Dual-Status Business Entities (兼營營業人營業稅額計算辦法), arts. 3, 6, 8-1 and 8-2. Non-deductible ratio, proportional deduction and direct deduction | https://law.moj.gov.tw/LawClass/LawAll.aspx?PCode=G0340085 | 2026-12-12 |
| MOF, business tax e-filing directions, points 21 and 23. Forms 401 and 403 and the whole percentage used for the annual adjustment | https://law-out.mof.gov.tw/LawContent.aspx?id=GL009478 | 2026-12-12 |
| MOF eTax Q&A 9321, citing Tai-Shui Er Fa No. 7523449. Input tax on business-review meeting meals | https://www.etax.nat.gov.tw/etwmain/tax-info/understanding/tax-q-and-a/national/business-tax/calculation/rEJ0o8r | 2026-12-12 |
| Regulations determining non-core revenue of banks, insurers and other financial institutions, art. 3(1)(1) and (4). Agency collections, agency payments and debit and credit card handling fees | https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=G0380086 | 2026-12-12 |
| MOF, National Taxation Bureau of Kaohsiung, 25 March 2026. Separate triplicate uniform invoice for the BNPL merchant service fee | https://www.mof.gov.tw/singlehtml/384fb3077bb349ea973e7fc6f13b6974?cntId=0e2b2d1635ff457396111f08f3103ace | 2026-12-12 |
| National Taxation Bureau of the Northern Area (NTBNA), 20 April 2026. Third-party handling fees cannot reduce sales under VAT Act arts. 14 and 16 | https://www.ntbna.gov.tw/forum/forumResponseMain?svcId=9a0a8e7a6bb24d2cbaff2cfbff4f45aa&ewpt313UUID=bec38af9da8b41efa6e6cd43a28b197d | 2026-12-12 |
| MOF ruling on the registration threshold for foreign e-service suppliers. Read for NT$600,000 and the former NT$480,000 | https://law-out.mof.gov.tw/LawContent.aspx?id=GL011581 | 2026-11-14 |
| MOF news, small business thresholds raised from 1 January 2025. Read for NT$100,000 goods and NT$50,000 services | https://www.mof.gov.tw/singlehtml/384fb3077bb349ea973e7fc6f13b6974?cntId=4e040848cb7044ce8d2c8540bd628f5f | 2026-11-14 |
| MOF news on small businesses and uniform invoices. Read for the NT$200,000 monthly limit and the 1% assessment | https://www.mof.gov.tw/singlehtml/384fb3077bb349ea973e7fc6f13b6974?cntId=90e4c55bc36d4054a5209f65e749f901 | 2026-11-14 |
| Taipei National Taxation Bureau, surcharge calculation. Read for 1% per 3 days and the 10% cap | https://www.ntbt.gov.tw/singlehtml/2dbb2b6ec3714b469267299f687be37c?cntId=6047d2df3fb144a6abb413dd828da9b7 | 2026-11-14 |

Not yet confirmed: the Form 401 box numbers in Section 1 other than box 74, the bank statement patterns and supplier list (practice guidance) and the red flag thresholds (internal review heuristics).

**Disclaimer**

This skill and its outputs are provided for informational and computational purposes only and do not constitute tax, legal or financial advice. Open Accountants and its contributors accept no liability for any errors, omissions or outcomes. All outputs must be reviewed by a qualified professional (會計師 or equivalent) before filing.

The most up-to-date version is maintained at openaccountants.com.

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-12-12. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `taiwan-vat` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/taiwan-vat. If neither is available, confirm every figure against the official source pages cited above before relying on it.
