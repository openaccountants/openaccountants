---
name: cn-freelance-intake
description: "ALWAYS USE THIS SKILL when a user asks for help with Chinese tax compliance AND mentions freelancing, self-employment, software developer, contractor, individual industrial commercial household (个体工商户), limited liability company (有限公司), or WFOE in China. Trigger phrases (mixed Chinese + English) \"中国个税年度汇算\", \"中国 SME 税务\", \"上海公司报税\", \"深圳 freelancer 税务\", \"WFOE 报税\", \"金税四期 合规\", \"个体工商户经营所得\", \"China tax filing\", \"China freelance tax\", \"China comprehensive income annual reconciliation\", \"WFOE annual return\". REQUIRED entry point, downstream cn-iit, cn-corporate-tax, cn-vat, cn-fapiao-einvoice, cn-social-insurance, cn-withholding, cn-stamp-tax, cn-formation, cn-return-assembly. ALWAYS-read closer in Chinese 在开始任何中国税务工作流前必须先阅读本技能."
license: "AGPL-3.0-or-later (code) / OpenAccountants Guide License v1.0 (content)"
metadata:
  source: openaccountants
  openaccountants_url: "https://www.openaccountants.com/skills/cn-freelance-intake"
  jurisdiction: "CN"
  tax_year: "2026"
  last_updated: "2026-11-27"
---

# CN Freelance Intake

**中国：自由职业者与中小企业税务承接，技能 v2.1（2026 税年）**

## Scope

### 本文件用途

中国境内自由职业者、个体工商户、个人独资企业、有限责任公司（一般纳税人 / 小规模纳税人）及外商投资企业（WFOE）创始人的税务承接编排器。所有中国下游内容技能均依赖本技能先行产出结构化承接包。

工作职责：(1) 确认纳税人是否在范围内；(2) 判定税务居民身份（年度内累计 183 天或在中国境内有住所）；(3) 主体规模与税务身份分类（个体工商户 / 个独 / 有限公司一般纳税人 / 小规模纳税人 / WFOE）；(4) 识别需调用的下游技能；(5) 交付 `cn-return-assembly` 进行最终装配。最终成果面向具备资质的中国税务师（CTA）或注册会计师（CPA）复核签字, 本技能不是最终申报责任人。

## Rates, bands and thresholds

本表只列承接分流所需的门槛与税率；计算细节一律在下游技能（一个数字只有一个归属）。

| Item | Figure | Conditions | Source |
| --- | --- | --- | --- |
| 个人税务居民 | 183 天 | 无住所个人一个纳税年度内累计居住满 183 天；有住所者为居民（个人所得税法第一条） | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/201809/t441789.html |
| 经营所得税率 | 5% 至 35% 五级超额累进 | 个体工商户、个人独资、合伙企业个人投资者（税率表二） | same |
| 小规模纳税人门槛 | 年应征增值税销售额 500 万元 | 应征销售额按连续不超过 12 个月或 4 个季度累计。未超过标准且会计核算健全、能提供准确税务资料的，可办理一般纳税人登记（增值税法第九条；税务总局公告 2026 年第 2 号） | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/zzs/202412/t474694.html |
| 一般纳税人税率 | 百分之十三 / 百分之九 / 百分之六 / 零 (13, 9, 6 and 0 per cent) | 货物与有形动产租赁 百分之十三；交通、建筑、不动产等 百分之九；其余服务与无形资产 百分之六；出口货物和国务院规定范围内的跨境服务、无形资产适用零税率，另有规定的从其规定（增值税法第十条） | same |
| 小规模纳税人征收率 | 3% 减按 1% | 2026-01-01 至 2027-12-31，适用于符合条件的应税交易。销售、出租不动产或转让土地使用权除外（财政部 税务总局公告 2026 年第 10 号第三条第三项第 6 目） | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/zzs/202602/t479283.html |
| 小规模纳税人起征点 | 月销售额 10 万元；季度销售额 30 万元 | 低于对应计税期间起征点的免征，达到起征点的依法全额计税。小规模纳税人可按规定放弃全部或部分交易的免税（增值税法第二十三条；财政部 税务总局公告 2026 年第 10 号第一条；税务总局公告 2026 年第 4 号第一条） | same |
| 企业所得税基本税率 | 25% | 居民企业（企业所得税法第四条） | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html |
| 高新技术企业税率 | 15% | 国家需要重点扶持的高新技术企业（企业所得税法第二十八条） | same |
| 小型微利企业 | 应纳税所得额减按 25% 计入，按 20% 缴纳（实际 5%，computed: 25% × 20%） | 从事国家非限制和禁止行业，且年度应纳税所得额 ≤ 300 万元、从业人数 ≤ 300 人、资产总额 ≤ 5000 万元。人数及资产按全年季度平均值计算。延续至 2027-12-31（公告 2023 年第 12 号） | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html |
| 个体工商户减半征收 | 年应纳税所得额 200 万元以内部分减半征收个人所得税 | 2023-01-01 至 2027-12-31（同公告） | same |
| 非居民企业预提所得税 | 10% | 中国来源所得，未设境内机构、场所或所得与之无实际联系；协定可能更低（企业所得税法实施条例第九十一条） | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html |
| 研发费用加计扣除 | 加计 100%（形成无形资产按 200% 摊销） | 符合条件的研发活动及费用，自 2023-01-01 起。核查行业及项目排除条件（公告 2023 年第 7 号；财税〔2015〕119 号） | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202304/t466643.html |
| 外籍个人八项免税津贴 | 延续至 2027-12-31 | 符合居民个人条件的外籍个人与专项附加扣除二选一，当年不得变更（公告 2023 年第 29 号） | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468458.html |
| 股息、利息、财产转让等所得 | 20% | 个人所得税法第三条第三项 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/201809/t441789.html |

## Ask the client first

### 二、必备输入与拒绝清单

#### 2.1 必备输入

可从文件推断或在缺口阶段补问，承接前必须全部齐备：

- **身份与登记**：法定名称（营业执照 / 身份证）、统一社会信用代码（18 位）、纳税人识别号、主管税务机关（省 / 市 / 区税务局）、行业代码（GB/T 4754-2017）、注册地、经营地。
- **主体类型**：自然人 / 个体工商户 / 个人独资企业 / 合伙企业 / 有限责任公司（小规模 / 一般纳税人）/ 股份有限公司 / WFOE / 中外合资 / 分公司。
- **税务身份**：增值税纳税人资格（小规模 / 一般纳税人）、是否高新技术企业、是否小型微利企业、是否享受研发加计扣除、是否上市。
- **2026 年度收入**：营业收入（增值税口径不含税）、按月销售额明细、境内外收入区分、关联交易金额。
- **历史记录**：上一年度企业所得税申报表（A 类 / B 类）、个人所得税综合所得汇算清缴记录、是否有税务行政处罚、是否欠税。
- **运营情况**：员工人数、社保 / 公积金缴费基数、数电发票开具情况、外汇登记（如有跨境）。
- **专项附加扣除（自然人 / 个体工商户主）**：子女教育、继续教育、大病医疗、住房贷款利息、住房租金、赡养老人、3 岁以下婴幼儿照护。
- **文件资料**：银行流水 2026、销项发票 / 进项发票、银行回单、上一年度申报表、工资表、社保缴费凭证、外汇收支凭证（如有）。

### 五、问题清单（按 ask_user_input_v0 风格批量收集）

#### 5.1 第一批, 居民身份与主体性质（单次 `ask_user_input_v0` 调用，5 题）

- **Q1 税务居民身份 2026：** 居民个人（在中国境内有住所） | 居民个人（无住所但累计 ≥ 183 天） | 部分年度居民 / 非居民 | 不确定。
- **Q2 主体类型：** 自然人（无登记） | 个体工商户 | 个人独资企业 | 合伙企业 | 有限责任公司 | 股份有限公司 | WFOE / 外资 | 分公司 | 不确定。
- **Q3 注册地（省 / 市）：** 自由文本（影响地方附加税及优惠政策）。
- **Q4 增值税纳税人身份：** 小规模纳税人 | 一般纳税人 | 未登记（自然人） | 不确定。
- **Q5 是否享受以下优惠：** 高新技术企业（15%） | 小型微利企业（5%） | 研发费用加计扣除 | 软件企业"两免三减半" | 西部大开发 15% | 海南自贸港 15% | 无 | 不确定。

**路由表 5.1**

| 回答 | 行动 |
| --- | --- |
| Q1 居民个人 | 继续 |
| Q1 部分年度 / 非居民 | **拒绝**: 本技能仅覆盖居民个人；建议聘请国际税务师 |
| Q1 不确定 | 进入"3.1 居民身份测算"询问境内居住天数 |
| Q2 自然人 / 个体 / 个独 | 路由 `cn-iit`。按任职受雇关系、独立劳务和实际经营活动区分所得类别 |
| Q2 有限公司 / 股份 / WFOE | 路由 `cn-corporate-tax` |
| Q2 不确定 | 先路由 `cn-formation` |
| Q4 小规模 | 路由 `cn-vat` 核实计税期间、免税与减按征收条件 |
| Q4 一般纳税人 | 路由 `cn-vat`（13/9/6 进销项） |
| Q5 高新 / 小微 / 研发加计 | 在 `cn-corporate-tax` 中应用对应税率与扣除 |

#### 5.2 第二批, 营业规模与运营（单次调用，5 题）

- **Q6 2026 年度营业收入（不含税）：** 填报年度营业收入、实际计税期间及各月或各季应税销售额，并核实一般纳税人登记口径下的累计应征销售额。
- **Q7 员工人数：** 填报实际人数。需要时提供各季度期初和期末人数。
- **Q8 是否有跨境业务：** 无 | 出口商品 | 出口服务（适用零税率 / 免税） | 跨境付款（特许权 / 服务费 / 股息） | 多种。
- **Q9 研发活动：** 无 | 有但未申请加计扣除 | 已申请加计扣除（自 2023 年 1 月 1 日起所有符合条件的企业均按 100% 加计，财政部 税务总局公告 2023 年第 7 号） | 不确定。
- **Q10 是否上市 / Pre-IPO：** 否 | 新三板挂牌 | A 股上市 | 港股 / 美股上市 | Pre-IPO 重组中。

**路由表 5.2**

| 回答 | 行动 |
| --- | --- |
| Q6 低于相应起征点 | 核实小规模纳税人身份及是否放弃免税。通过 `cn-vat` 在适用栏次填报免税销售额 |
| Q6 达到相应起征点 | 通过 `cn-vat` 按税率、优惠及交易类别全额计税 |
| Q6 接近一般纳税人登记标准 | 核对登记状态和连续计税期间累计应征销售额 |
| Q6 > 5 亿元 | **拒绝**: 超出本承接流程范围 |
| Q7 ≥ 1 人 | 路由 `cn-iit`（工资薪金代扣代缴）+ `cn-social-insurance` |
| Q7 > 200 人 | **拒绝**: 超出本承接流程范围 |
| Q8 出口 / 跨境付款 | 路由 `cn-vat`（出口退税）+ `cn-withholding`（跨境预提） |
| Q9 加计扣除 | 在 `cn-corporate-tax` 中应用 R&D 加计 |
| Q10 上市 / Pre-IPO | **拒绝** |

#### 5.3 第三批, 发票与合规（单次调用，4 题）

- **Q11 发票开具：** 数电发票（全电）| 增值税专用发票（纸质 / 电子） | 增值税普通发票 | 不开具 | 不确定。
- **Q12 进项发票管理：** 全部认证抵扣 | 部分认证（有滞留） | 未开始管理 | 不适用（小规模）。
- **Q13 是否曾收到异常凭证 / 失控发票：** 否 | 是（已处理） | 是（未处理） | 不确定。
- **Q14 银行流水与申报收入差异：** 一致 | 流水大于申报（差 < 10%） | 流水大于申报（差 ≥ 10%） | 不确定。

**路由表 5.3**

| 回答 | 行动 |
| --- | --- |
| Q11 任意开票 | 路由 `cn-fapiao-einvoice`（按实际发票种类处理；数电发票已全国推广，纸质和电子发票具有同等法律效力） |
| Q12 部分认证 / 未管理 | 标记复核；可能错失抵扣或形成滞留 |
| Q13 异常凭证未处理 | **金税四期高风险**: 标记复核；不可忽略 |
| Q14 差 ≥ 10% | 内部复核提示。核对流水与应税收入差异并记录依据 |

#### 5.4 第四批, 专项附加扣除（仅自然人 / 个体业主，单次调用，1 题）

- **Q15 2026 适用的专项附加扣除（多选）：** 子女教育（每孩每月 2000 元） | 3 岁以下婴幼儿照护（每孩每月 2000 元） | 境内学历（学位）继续教育（每月 400 元，同一学历最多 48 个月）或职业资格继续教育（取得合格证书当年 3600 元） | 大病医疗（年度医保目录内报销后自付超过 15000 元的部分，限额 80000 元） | 首套住房贷款利息（每月 1000 元，最长 240 个月） | 住房租金（按主要工作城市及当地无自有住房等条件，800 / 1100 / 1500 元每月） | 赡养年满 60 周岁的父母等合资格老人（独生子女每月 3000 元，非独生子女分摊，每人每月不超过 1500 元） | 无。核实分配比例及适用月份（国发〔2018〕41 号、国发〔2023〕13 号及国发〔2022〕8 号）。

路由：传 `cn-iit` 用于综合所得汇算。没有综合所得的个人在经营所得汇算时扣除（个人所得税法实施条例第十五条）。

## The method, step by step

### 一、决策树速查

```
中国税务居民？（年度内累计 183 天 或 有住所） -> 否 = 拒绝
       |
主体类型？
       |
       +-- 个体工商户 / 个人独资
       |     -> cn-iit（经营所得 5 级累进 5%-35%）
       |     -> cn-vat（核实增值税登记及适用优惠）
       |     -> cn-social-insurance
       |
       +-- 有限公司, 小规模纳税人（核实登记及累计应征销售额）
       |     -> cn-corporate-tax（25% / 小型微利 5% / 高新技术 15%）
       |     -> cn-vat（核实免税及减按 1% 条件）
       |     -> cn-fapiao-einvoice（数电发票）
       |     -> cn-social-insurance
       |
       +-- 有限公司, 一般纳税人（超过标准依法登记，或符合条件自愿登记）
       |     -> cn-corporate-tax（25% / 5% / 15%）
       |     -> cn-vat（13% / 9% / 6% 进销项抵扣）
       |     -> cn-fapiao-einvoice（数电发票）
       |     -> cn-social-insurance
       |     -> cn-withholding（如有跨境付款）
       |
       +-- 外商投资企业（WFOE）
             -> cn-corporate-tax
             -> cn-vat
             -> cn-fapiao-einvoice
             -> cn-withholding（按收入性质、来源及适用协定核对扣缴）
             -> cn-social-insurance
             -> cn-formation（设立 / 外汇登记）
```

平行路由（与主体类型无关）：

- 雇佣员工 → 调用 `cn-iit`（工资薪金代扣代缴）+ `cn-social-insurance`（五险一金）。
- 开具发票 → 调用 `cn-fapiao-einvoice`（数电发票全面铺开）。
- 跨境付款（特许权使用费 / 服务费 / 股息） → 调用 `cn-withholding`。
- 签订合同 / 设立账簿 → 调用 `cn-stamp-tax`（印花税）。
- 主体不清或拟新设 → 调用 `cn-formation`。
- 始终最后 → `cn-return-assembly`。

### 三、税务居民判定

依据《中华人民共和国个人所得税法》（2018 修订）第一条、《中华人民共和国企业所得税法》第二条及《财政部 税务总局关于在中国境内无住所的个人居住时间判定标准的公告》（2019 年第 34 号）。

#### 3.1 自然人 / 个体工商户主

- **居民个人构成条件**: 在中国境内有住所（因户籍、家庭、经济利益关系而在中国境内习惯性居住），或无住所但在公历纳税年度内累计居住满 183 天。无住所个人仅计境内停留满 24 小时的日期。居民个人原则上就境内外所得纳税。无住所居民个人按第 8.1 节核实六年规则。无住所且该年度居住不满 183 天的为非居民个人，转介复核。依据个人所得税法第一条、实施条例第二条及财政部 税务总局公告 2019 年第 34 号。

#### 3.2 企业

- **居民企业构成条件**: 依法在中国境内成立的企业，或依外国（地区）法成立、实际管理机构在中国境内的企业。个人独资企业及合伙企业不适用企业所得税法。居民企业就境内外所得纳税。对非居民企业取得的中国来源所得，如在境内未设机构、场所，或该所得与其无实际联系，路由 `cn-withholding` 核实减按 10% 和协定待遇（企业所得税法第一至三条、实施条例第九十一条）。

#### 3.3 双重居民身份的协调

存在协定居民身份冲突时，适用具体协定的居民条款。个人条款通常先核对永久性住所、重要利益中心和习惯性居所；后续步骤及企业双重居民规则以该协定为准。复核师确认；本技能不作终局判定。

### 四、主体规模与税务身份

#### 4.1 个体工商户 / 个人独资企业

- **税务规则**: 不缴企业所得税，生产经营所得适用 5 级超额累进 5%-35%（个人所得税法附件二）。增值税：核实登记身份。小规模纳税人的标准征收率、临时减征和起征点见上表。按月低于 10 万元或按季低于 30 万元的免税；达到相应起征点的依法全额计税（增值税法第二十三条）。印花税：按印花税税目税率表核对应税凭证和税率。路由：`cn-iit` + `cn-vat` + `cn-fapiao-einvoice` + `cn-social-insurance` + `cn-stamp-tax`。  _(个人所得税法附件二；财政部 税务总局公告 2026 年第 10 号)_

#### 4.2 有限责任公司, 小规模纳税人

- **税务规则**: 核实一般纳税人登记状态及累计应征销售额是否超过 500 万元。增值税征收率及临时减征条件见上表。企业所得税 25%；符合上表全部条件的小型微利企业适用 5% 实际税率（财政部 税务总局公告 2023 年第 12 号，延续至 2027 年 12 月 31 日）。路由：`cn-corporate-tax` + `cn-vat` + `cn-fapiao-einvoice` + `cn-social-insurance` + `cn-stamp-tax`。  _(《增值税法》第九条；财政部 税务总局公告 2023 年第 12 号)_

#### 4.3 有限责任公司, 一般纳税人

- **税务规则**: 按实际登记状态及登记生效期适用一般计税。增值税税率见上表，合规且可抵扣的进项税额凭证按规定处理。出口业务按主体、交易及出口政策判定免抵退、免退、免税或征税（财政部 税务总局公告 2026 年第 11 号）。企业所得税 25%；高新技术企业 15%（科技部 财政部 税务总局国科发火[2016]32 号、税务总局公告 2017 年第 24 号）。路由：`cn-corporate-tax` + `cn-vat` + `cn-fapiao-einvoice` + `cn-social-insurance` + `cn-stamp-tax`（+ `cn-withholding` 如有跨境）。  _(国科发火[2016]32 号；税务总局公告 2017 年第 24 号)_

#### 4.4 外商投资企业（WFOE）

- **税务规则**: 《外商投资法》自 2020 年 1 月 1 日施行。外商投资企业依组织形式适用公司法、合伙企业法等，既有企业可在施行后 5 年过渡期保留原组织形式（外商投资法第三十一、四十二条及实施条例第四十四条）。税务身份与境内有限公司一致（小规模 / 一般纳税人）。跨境付款：符合第 3.2 节条件的中国来源股息、特许权使用费及利息减按 10% 征税（《企业所得税法实施条例》第九十一条；协定税率见 `cn-withholding`，须按现行协定文本个案核实）。属于备案范围且无例外的单笔对外支付超过等值 5 万美元时办理税务备案。同一合同多次支付按规定在首次应备案付汇前办理（税务总局 外汇局公告 2013 年第 40 号、2021 年第 19 号）。路由：`cn-corporate-tax` + `cn-vat` + `cn-fapiao-einvoice` + `cn-withholding` + `cn-social-insurance` + `cn-formation` + `cn-stamp-tax`。  _(《外商投资法》（自 2020 年 1 月 1 日起施行）)_

### 六、下游技能路由逻辑

```
cn-freelance-intake（本技能）
   │
   ├── 主体性质判定
   │     ├── 自然人 / 个体 / 个独 → cn-iit
   │     └── 有限公司 / 股份 / WFOE → cn-corporate-tax
   │
   ├── 增值税
   │     ├── 小规模纳税人 → cn-vat（核实免税及减征条件）
   │     └── 一般纳税人 → cn-vat（13/9/6 进销项）
   │
   ├── 发票 → cn-fapiao-einvoice（数电发票）
   ├── 员工 → cn-iit（工资薪金）+ cn-social-insurance
   ├── 跨境付款 → cn-withholding
   ├── 合同 / 账簿 → cn-stamp-tax
   ├── 新设主体 / 重组 → cn-formation
   │
   └── 最后装配 → cn-return-assembly
```

**触发条件对照表**

| 触发条件 | 必调用 | 可选 |
| --- | --- | --- |
| 个体工商户 / 个独 | cn-iit, cn-vat, cn-social-insurance, cn-stamp-tax | cn-fapiao-einvoice（如开票） |
| 有限公司（小规模） | cn-corporate-tax, cn-vat, cn-fapiao-einvoice, cn-social-insurance, cn-stamp-tax | cn-withholding |
| 有限公司（一般纳税人） | cn-corporate-tax, cn-vat, cn-fapiao-einvoice, cn-social-insurance, cn-stamp-tax | cn-withholding |
| WFOE | 全部 | 无 |

### 七、金税四期合规清单

2021 年税收征管改革意见提出推进以数治税和数据共享。以下是承接流程的内部复核事项。公开法律、公告和主管机关通知决定具体申报义务。

1. **发票流向异常**: 上下游异常名单、走逃户、虚开嫌疑、左手倒右手。
2. **银行流水与申报收入不匹配**: 个人卡收公款、对私转账高频高额、私户对公私混用。
3. **个税申报与社保基数不一致**: 工资薪金申报数远低于社保基数；劳务报酬异常拆分。
4. **增值税与企业所得税收入不匹配**: 核对两个税种的收入口径和差异。
5. **进销项严重不匹配**: 长期高税负或零税负、留抵异常累积、税负率显著偏离行业均值。
6. **跨境付款**: 核查该笔付款是否应办理税务备案或代扣税款。
7. **个人投资者向所投资的企业借款**: 纳税年度终了后未归还且未用于企业生产经营的余额，可视为股息按 20% 计征个税。个人独资企业和合伙企业除外（财税〔2003〕158 号第二条、个人所得税法第三条）。
8. **私车公用 / 私房公用未规范**: 无租赁合同、无发票。
9. **关联交易定价偏离**: 核实关联利息扣除和独立交易原则。关联债资比一般企业为 2:1、金融企业为 5:1，并核实独立交易原则证明和境内实际税负例外（财税〔2008〕121 号）。
10. **隐瞒境外所得 / 境外资产**: CRS 信息交换、居民个人境内外所得申报及无住所规则。

对每项触发点，本技能在承接包 `compliance_risk_flags` 字段中记录，由 `cn-return-assembly` 在最终复核简报中呈现。

### 八、外籍创始人特殊处理（WFOE / 个人税务）

#### 8.1 外籍居民个人

- **规则**: 无住所个人当年在境内累计居住满 183 天时，检查此前连续 6 个纳税年度（起始年度最早为 2019 年）。此前任一年居住未满 183 天或单次离境超过 30 天的，按规定备案后可免征境外来源且由境外单位或个人支付的所得。其余应税所得仍须申报（个人所得税法实施条例第四条、财政部 税务总局公告 2019 年第 34、35 号）。非居民个人一般仅就中国来源所得纳税，另行检查 90 天规则和协定。居民个人综合所得适用 3% 至 45% 七级税率，需办汇算的在次年 3 月 1 日至 6 月 30 日办理。符合条件的外籍居民个人至 2027 年 12 月 31 日可在专项附加扣除与符合凭证等条件的八项津补贴免税之间选择，同一纳税年度不得变更（财政部 税务总局公告 2023 年第 29 号；国税发〔1997〕54 号）。

#### 8.2 WFOE 跨境合规

- **规则**: 按实际持股结构审查协定、受益所有人、实质经营及备案。内地与香港安排的股息、特许权使用费按适用条文核对，由 `cn-withholding` 复核。非居民企业所得税一般在实际支付或到期应支付时扣缴，股息等权益性投资收益在实际支付时扣缴（企业所得税法第三十七条、税务总局公告 2017 年第 37 号第七条）。外商直接投资按资本项目外汇业务指引办理，37 号文用于境内居民通过境外特殊目的公司投融资及返程投资。转让定价、当地文档与备案按业务事实路由。

#### 8.3 个人所得税申报口径

- **规则**: 外籍高管和创始人的工资、董事费和股权激励，按任职受雇关系、境内外来源、支付或负担方、居民身份和协定分别判断申报扣缴。无住所个人按公告 2019 年第 35 号区分情形。符合优惠条件的股权激励核对公告 2023 年第 25 号等现行规则。居民个人的应税境外股息按 20% 单独计税，次年 3 月 1 日至 6 月 30 日申报，境外税额在限额内抵免（个人所得税法第三、七条及公告 2020 年第 3 号）。自 2026 年 9 月 1 日起，外商投资企业支付给外籍个人的股息红利适用 20% 国内税率，并核实协定待遇（财政部 税务总局公告 2026 年第 27 号）。

### 九、保守默认值

遇歧义先核实适用条件，按查证结果或明确的情景计算，并在 `conservative_defaults_applied` 字段记录。

**保守默认值表**

| 不确定情形 | 保守默认 |
| --- | --- |
| 主体性质不清 | 核对登记证件和一般纳税人登记信息；未确认时标记复核 |
| 居民身份临界（≈ 180 天） | 核查住所和满 24 小时的实际居住日数；按不足或满 183 天分别判断 |
| 年汇算清缴 | **全部综合所得一并申报**（工资薪金 + 劳务 + 稿酬 + 特许权） |
| 跨境付款是否享受税收协定 | 先核实所得类别、来源及扣缴义务，再计算适用的国内法税率并核查协定待遇 |
| 社保 / 公积金缴费基数 | 核实缴费地适用期间、工资口径及上下限；住房公积金一般按本人上年度月平均工资核定 |
| 增值税纳税人身份临界（年销售额 ≈ 500 万元） | 核查连续计税期间、登记状态和生效日期 |
| 小型微利企业判定临界 | 假设 **不享受** 5% 优惠；标记复核 |
| 高新技术企业资格期满 | 按 **25% 法定税率** 计算；标记复核续期 |
| 关联交易定价 | 按 **独立交易原则** 估算公允价格；标记同期资料义务 |
| 数电发票适用 | 假设 **数电发票全面铺开** → 路由 `cn-fapiao-einvoice` |
| 印花税适用 | 路由 `cn-stamp-tax` 核对应税凭证和税目 |
| 异常凭证 / 失控发票存在 | 按 **进项转出** 处理；标记复核 |
| 个人投资者从所投资企业借款 | 核查纳税年度终了还款情况、资金用途及企业类型 |
| 研发加计扣除资料完整性 | 假设 **资料不完整** → 不应用加计；标记复核归集 |

## Worked cases

**个体工商户，深圳，2026 年不含税应征销售额 80 万元，无员工，按季申报增值税。** 假定全部销售为符合减按 1% 征收条件的软件服务，且未放弃免税或减征。季度销售额低于 30 万元的免税，达到起征点的依法全额计税（增值税法第二十三条、财政部 税务总局公告 2026 年第 10 号）。情形 A：每季 20 万元，全年增值税为零。情形 B：前三季各 15 万元，第四季为 80 万元 − 3 × 15 万元 = 35 万元。前三季免税，第四季增值税为 35 万元 × 1% = 3500 元。

```oa-check
name: CN 2026 small-scale VAT, quarter over the 300,000 threshold
inputs:
  annual: 800000
  q1: 150000
  q2: 150000
  q3: 150000
  rate: 0.01
steps:
  - q4: annual - q1 - q2 - q3
  - even_quarter: annual / 4
  - vat_q4: q4 * rate
expected:
  q4: 350000
  even_quarter: 200000
  vat_q4: 3500
```

## When to refuse or refer

#### 2.2 拒绝清单（超出本技能范围）

- 部分年度居民 / 非税务居民个人 → 拒绝；建议聘请国际税务师。
- 上市公司、新三板挂牌公司、Pre-IPO 重组 → 拒绝。
- 集团并表、跨境重组、特殊性税务处理（财税〔2009〕59 号等现行规定） → 拒绝。
- 转让定价同期资料、国别报告（BEPS Action 13） → 拒绝。
- 海关 / 进出口退税复杂筹划 → 拒绝。
- 已被税务机关稽查或立案 → 拒绝。
- 外籍个人享受"六年豁免"（财政部 税务总局公告 2019 年第 34 号）需个案分析 → 标记复核，核实六年规则和境外支付条件后再判断所得范围。
- 年营业收入 > 5 亿元 / 员工 > 200 人 → 拒绝（本承接流程的转介标准）。

## Completion checklist

### 十一、与 cn-return-assembly 的衔接

完成缺口填补与自检后，输出简短交接信息：(a) 纳税人 + 主体类型 + 行业代码 + 纳税人识别号 + 注册地；(b) 选定的税务身份与适用税率（含引用条文）；(c) 下游技能运行顺序；(d) 明确不运行的技能与原因；(e) 复核提醒（税务师 CTA / 注册会计师 CPA 在电子税务局申报前签字）。然后调用 `cn-return-assembly` 并传递结构化承接包。

#### 11.1 结构化承接包（内部 JSON，传 cn-return-assembly）

```json
{
  "jurisdiction": "CN",
  "tax_year": 2026,
  "taxpayer": {
    "name": "",
    "uscc": "",
    "tax_id": "",
    "tax_authority": "",
    "industry_code": "",
    "registered_location_province": "",
    "registered_location_city": "",
    "entity_type": "natural_person|getihu|geren_duzi|partnership|llc_small|llc_general|joint_stock|wfoe|jv|branch",
    "residency_status": "resident_individual|resident_enterprise|non_resident",
    "is_foreign_founder": false
  },
  "tax_status": {
    "vat_taxpayer_type": "small_scale|general|exempt|none",
    "hnte_qualified": false,
    "small_micro_qualified": false,
    "rd_super_deduction_applied": false,
    "software_enterprise_holiday": false,
    "regional_preference": ""
  },
  "revenue": {
    "annual_revenue_cny": 0,
    "monthly_breakdown_available": false,
    "domestic_share_pct": 0,
    "export_share_pct": 0,
    "related_party_share_pct": 0
  },
  "operations": {
    "employee_count": 0,
    "has_cross_border_payments": false,
    "has_cross_border_receipts": false,
    "rd_activity": "none|partial|full",
    "listed_status": "private|nq|a_share|hk_us|pre_ipo"
  },
  "compliance_risk_flags": {
    "fapiao_anomaly": false,
    "bank_revenue_gap_over_10pct": false,
    "iit_socsec_mismatch": false,
    "vat_cit_revenue_mismatch": false,
    "input_output_imbalance": false,
    "cross_border_no_filing": false,
    "shareholder_loan_over_1y": false,
    "private_use_corporate_assets": false,
    "related_party_pricing_concern": false,
    "undisclosed_offshore_income": false
  },
  "foreign_founder": {
    "applicable": false,
    "days_in_china_2026": 0,
    "six_year_rule_applies": false,
    "holding_structure": "direct|hk|bvi|cayman|other",
    "transfer_pricing_doc_required": false
  },
  "iit_special_deductions": {
    "child_education": false,
    "infant_care": false,
    "continuing_education": false,
    "serious_illness": false,
    "mortgage_interest": false,
    "rent": false,
    "elderly_support": false
  },
  "documents_received": [],
  "downstream_skills_to_load": [],
  "open_flags": [],
  "refusals_triggered": [],
  "conservative_defaults_applied": []
}
```

#### 11.2 交接示例（个体工商户，深圳，年营业额 80 万元，无员工）

> 承接完成。纳税人为深圳个体工商户，主营应用软件开发（6513），2026 年不含税应征销售额 80 万元，居民个人，无员工。登记资料按实际证照核实。增值税按季申报，季度销售额低于 30 万元的免税，达到起征点的依法全额计税，符合条件的软件服务减按 1% 征收。个人所得税：经营所得先扣除允许扣除的成本、费用和损失。假定无综合所得，年度汇算时再扣除 6 万元费用及适用扣除。假定子女教育全额归本人、独生子女赡养老人条件均满足 12 个月，专项附加扣除合计（2000 元 + 3000 元）× 12 = 60000 元。经营所得适用 5% 至 35% 五级超额累进，实际税额须核实成本及其他扣除。路由 `cn-iit`、`cn-vat`、`cn-fapiao-einvoice`、`cn-social-insurance`、`cn-stamp-tax`、`cn-return-assembly`。由合资格专业人士复核。

#### 11.3 自检清单（承接前 14 项必过）

1. 使用 `ask_user_input_v0` 而非散文式提问完成 5.1 居民身份与主体批次。
2. 居民身份判定明确（居民个人 / 居民企业 / 非居民 + 拒绝）。
3. 主体类型已设定。
4. 增值税纳税人身份已设定（小规模 / 一般 / 免税 / 无）。
5. 2026 年营业收入档位已记录（CNY）。
6. 适用税率与优惠政策已附引用（公告号 / 法条号）。
7. 跨境业务标记已设定，触发 `cn-withholding` 路由。
8. 员工人数已设定，> 0 触发 `cn-social-insurance` + 工资薪金 IIT。
9. 数电发票路由 `cn-fapiao-einvoice` 已确认（除完全不开票自然人外均路由）。
10. 印花税路由 `cn-stamp-tax` 已确认（除完全无合同账簿外均路由）。
11. 金税四期风险点逐项检查并记录（10 项 `compliance_risk_flags`）。
12. 外籍创始人字段（如适用）已捕获，标记复核同期资料 / 协定备案义务。
13. 所有保守默认值已记录引用。
14. 开场陈述与交接信息中均包含复核提醒（CTA / CPA）。

## Sources

### 十、参考资料

主要法律法规与规范性文件（2026 年度，2026-11-27 核对）：

- **《中华人民共和国个人所得税法》**（2018 修订，自 2019 年 1 月 1 日起施行）及实施条例。
- **《中华人民共和国企业所得税法》**（2007 颁布，2017、2018 修订）及实施条例。
- **《中华人民共和国增值税法》**（自 2026 年 1 月 1 日起施行）及《增值税法实施条例》；原《增值税暂行条例》同日起废止；财税〔2016〕36 号的相关安排按现行衔接规定处理。
- **《中华人民共和国税收征收管理法》**（2015 修订）。
- **《中华人民共和国印花税法》**（自 2022 年 7 月 1 日起施行）。
- **《中华人民共和国发票管理办法》**（2023 修订）。
- **《中华人民共和国外商投资法》**（自 2020 年 1 月 1 日起施行）及实施条例。
- **《中华人民共和国公司法》**（2023 修订，自 2024 年 7 月 1 日起施行）。
- **财政部 税务总局公告 2023 年第 12 号**: 小型微利企业减按 25% 计入、按 20% 征收（实际 5%），延续至 2027 年底；个体工商户 200 万元以内减半征收个人所得税。
- **财政部 税务总局公告 2026 年第 10 号**: 2026 至 2027 年小规模纳税人减按 1%、月 10 万元 / 季 30 万元起征点。
- **财政部 税务总局公告 2023 年第 29 号**: 外籍个人八项免税津贴延续至 2027 年底。
- **财政部 税务总局公告 2019 年第 34 号**: 无住所个人居住时间判定。
- **财政部 税务总局公告 2019 年第 35 号**: 无住所个人所得税政策（六年豁免）。
- **财税[2018]164 号**: 个人所得税法修改后优惠政策衔接（年终奖、股权激励、外籍津贴）。
- **财税[2009]59 号**: 企业重组所得税处理（特殊性税务处理）。
- **国家税务总局公告 2014 年第 67 号**: 股权转让所得个人所得税管理办法。
- **国科发火[2016]32 号**: 高新技术企业认定管理办法。
- **国家税务总局公告 2024 年第 30 号**: 数电发票（全电发票）推行。
- **《关于进一步深化税收征管改革的意见》**（税收数据共享与以数治税）。

| Source | URL | Read on |
| --- | --- | --- |
| 个人所得税法，上海市税务局政策法规库。Read for 第一条居民、第三条税率、税率表二 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/201809/t441789.html | 2026-11-27 |
| 个人所得税法实施条例。Read for 第二条住所定义 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/201812/t443213.html | 2026-11-27 |
| 公告 2019 年第 34 号。Read for 六年规则与 30 天离境条件 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/201904/t444837.html | 2026-11-27 |
| 增值税法。Read for 第九条小规模纳税人门槛与第十条税率 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/zzs/202412/t474694.html | 2026-11-27 |
| 财政部 税务总局公告 2026 年第 10 号。Read for 1% 征收率与 10 万元 / 30 万元起征点 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/zzs/202602/t479283.html | 2026-11-27 |
| 企业所得税法。Read for 第四条 25%、第二十八条小微与高新技术企业 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286573.html | 2026-11-27 |
| 企业所得税法实施条例。Read for 第九十一条 10% 预提 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/200801/t286574.html | 2026-11-27 |
| 财政部 税务总局公告 2023 年第 12 号。Read for 小型微利企业条件与个体工商户减半 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468162.html | 2026-11-27 |
| 财政部 税务总局公告 2023 年第 7 号。Read for 研发费用 100% 加计扣除 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/qysds/202304/t466643.html | 2026-11-27 |
| 财政部 税务总局公告 2023 年第 29 号。Read for 外籍个人津贴延续至 2027 年底 | https://shanghai.chinatax.gov.cn/zcfw/zcfgk/grsds/202308/t468458.html | 2026-11-27 |

| 税务总局公告 2026 年第 2 号、2026 年第 4 号。一般纳税人登记、起征点操作及小规模申报表 | https://fgk.chinatax.gov.cn/zcfgk/c100012/c5246538/content.html · https://fgk.chinatax.gov.cn/zcfgk/c100012/c5247426/content.html · https://12366.chinatax.gov.cn/bzds/003/003.html | 2026-11-27 |
| 出口退（免）税，财政部 税务总局公告 2026 年第 11 号 | https://shanxi.chinatax.gov.cn/zdgk/detail/yq-11403110000-545-1817693 | 2026-11-27 |
| 专项附加扣除标准，国发〔2018〕41 号、国发〔2023〕13 号 | https://www.mof.gov.cn/zhengwuxinxi/caizhengxinwen/201812/t20181223_3102091.htm · https://fgk.chinatax.gov.cn/zcfgk/c102440/c5213594/content.html · https://shanxi.chinatax.gov.cn/zdgk/detail/sx-11400-545-1753066 | 2026-11-27 |
| 无住所个人所得税与 2019 年废止文件，财政部 税务总局公告 2019 年第 35 号 | https://12366.chinatax.gov.cn/bzds/081/081-5-10.html | 2026-11-27 |
| 个人投资者借款，财税〔2003〕158 号第二条；关联方利息扣除，财税〔2008〕121 号 | https://fgk.chinatax.gov.cn/zcfgk/c102416/c5202842/content.html · https://liaoning.chinatax.gov.cn/art/2008/9/19/art_5869_6211.html | 2026-11-27 |
| 跨境税务备案及非居民企业扣缴 | https://shanghai.chinatax.gov.cn/tax/bsfw/bszn/zngjss/201910/t448809.html · https://12366.chinatax.gov.cn/bzds/036/036-5-6.html | 2026-11-27 |
| 外商投资过渡期及资本项目外汇登记 | https://xzfg.moj.gov.cn/front/law/detail?LawID=448 · https://www.safe.gov.cn/safe/2024/0412/24230.html · https://www.safe.gov.cn/safe/2014/0714/5546.html | 2026-11-27 |
| 全国推广数电发票，税务总局公告 2024 年第 30 号及发票管理办法实施细则 | https://fgk.chinatax.gov.cn/zcfgk/c100012/c5236067/content.html · https://fgk.chinatax.gov.cn/zcfgk/c100011/c5221006/content.html | 2026-11-27 |
| 外籍个人股息，财政部 税务总局公告 2026 年第 27 号 | https://shanxi.chinatax.gov.cn/son/detail/jc-11405-545-1824111 | 2026-11-27 |
| 香港安排、住房公积金及行业分类 | https://www.ird.gov.hk/chs/tax/dta_china.htm · https://www.beijing.gov.cn/zhengce/zhengcefagui/qtwj/202305/t20230511_3101518.html · https://tjj.gz.gov.cn/stats_newtjyw/zjtj/tjbz/content/post_8540752.html | 2026-11-27 |

Not yet confirmed: 金税四期的量化预警阈值（如银行流水与收入差异 10%、增值税与企业所得税收入差异 10%），公开的征管改革文件未规定官方触发标准，仅可作内部复核提示；金税四期具体执法规则的推行时间表与预警算法；境外控股架构（香港或 BVI 控股、VIE、ODI 备案）的选择，须按实际股权、业务、准入限制与登记事实个案判断。

**免责声明**

本技能及其输出仅供信息和计算用途，不构成税务、法律或财务建议。OpenAccountants 及其贡献者对因使用本技能产生的任何错误、遗漏或后果不承担责任。所有输出在向中国税务机关（电子税务局）申报或据以行动之前，必须由具备资质的中国税务师（CTA）或注册会计师（CPA）复核签字。

最新经验证版本维护于 [openaccountants.com](https://openaccountants.com)。

---

*OpenAccountants, 面向 AI 的开源会计技能*
*本输出在申报或据以行动之前必须经具备资质的专业人士复核。*
*最新已验证技能：openaccountants.com | 错误反馈：github.com/openaccountants/openaccountants*

## Today's figures and who stands behind this skill

This file is an AI skill (tax rules your AI follows) from OpenAccountants, copied on 2026-11-27. Rates, thresholds and deadlines change. For the current version of this skill, its official sources and the named accountant (if any) who stands behind it, call `get_skill` with slug `cn-freelance-intake` on the OpenAccountants connector (https://www.openaccountants.com/connect), or read https://www.openaccountants.com/skills/cn-freelance-intake. If neither is available, confirm every figure against the official source pages cited above before relying on it.
