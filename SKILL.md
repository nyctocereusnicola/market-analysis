---
name: market-analysis
description: "Single-market analysis for one market x one category: sizes TAM/SAM/SOM, checks growth, customer willingness to pay and CAC, competitive concentration, policy/compliance veto, entry cost and payback, then returns a GO / CONDITIONAL GO / NO-GO verdict with the one killer assumption to test. Use when asked 'is this market worth entering', market sizing, market entry assessment, 市场规模, 市场调研, 这个市场能不能进, 某个国家或地区某品类值不值得做, TAM/SAM/SOM, 市场进入评估, 单一市场分析. Not for brand or category diagnosis (use brand-analysis) or competitor teardown (use competitor-analysis)."
agent_created: true
---

# Market Analysis — 单一市场分析（进入决策）

## 这个 skill 交付什么

对「一个市场 × 一个品类」做**进入决策级**分析，输出：**裁决先行**（GO / CONDITIONAL GO / NO-GO / 数据不足）+ 五个 Gate 的计分板 + **那一个可能让生意不成立的致命假设** + 验证计划 + 若不停怎么翻盘。

> 它不产出"行业前景广阔"式的报告。它产出一个能被老板/客户拿去做"进不进"决定的结论。

## 路由：确认是这个问题

| 用户真正想问 | 用哪个 skill |
|---|---|
| 这个国家/市场值不值得进？多大？能回本吗？ | **market-analysis（本 skill）** |
| 这个品牌/品类怎么样？价格带和利润在哪？ | brand-analysis |
| 对手是谁？他们怎么打？空隙在哪？ | competitor-analysis |
| 三个都要 | 先 market-analysis 定"进不进" → competitor-analysis 定"打谁" → brand-analysis 定"站哪" |

## 七条不可妥协（动手前先记住）

1. **裁决先行**：先给结论，再给证据。不能以"五个维度都挺好"收尾。
2. **每个数字有来源锚点**：`[确认]`（有 URL+日期）/ `[推断]`（写出算式）/ `[不确定]`（标验证方式）/ `[数据缺口]`。**禁止把模型记忆当事实，禁止编造数字。**
3. **不给单点数字**：给区间 + 假设 + 方法 + 置信度（高/中/低）。
4. **口径先钉**：市场定义句 + 单位（营收/GMV/出货量）+ 币种 + 年份 + 名义或实际增速。
5. **TAM 不进结论**：决策看 SAM 与 SOM；TAM 只作天花板与叙事。
6. **必须找到"致命假设"**：如果只能验证一件事，验证什么、怎么验、多少钱、多久、什么结果算失败（kill criteria）。
7. **任一 Gate 是 FAIL → 总体不得为 GO**。FAIL 必须附「不停的话怎么翻盘」（换细分/换渠道/换模式/降规模/找伙伴）。

## 工作流

### Phase 0 — 锁定范围（未锁定不搜索）

用户没说清时，只问最关键的 4 项（一句短问，尽量给默认值）：

1. **市场**：国家/地区/城市（单一市场，不写 "MENA""东南亚"）
2. **品类**：包含什么、不包含什么（边界）
3. **谁的生意**：我方角色（品牌方 / 贸易商 / 工厂 / 服务商）+ 现有资源（预算、团队、供应链、渠道）
4. **决策窗**：什么时候要决定、能接受多长回本周期、用途（进入/选品/客户提案/投决）

用户说"你自己判断"→ 自行假设，并在报告第 1 节标注 **假设**。

写出 **市场定义句**（一句）：

> `[buyer]` 在 `[geo]` 通过 `[channel]` 以 `[price band]` 购买 `[use case]` 的 `[category]`，以 `[unit]` 计，`[year]` 年数据。

再写一行 **out of scope**（明确不包含的相邻市场/人群/价格带）。

### Phase 1 — 三环数据采集（固定顺序，勿倒置）

| 环 | 内容 | 典型来源 |
|---|---|---|
| **A 权威/统计** | 官方统计、贸易数据、监管文件、上市公司披露 | 国家统计局、海关/HS 编码贸易数据（UN Comtrade、ITC Trade Map）、央行、监管机构、行业协会、上市公司年报/招股书、World Bank / IMF / WTO / OECD |
| **B 行业/商业** | 咨询与平台数据、价格带、渠道、搜索热度 | Euromonitor、Nielsen、Statista、Mintel、Kantar、Bain/BCG/McKinsey/Kearney、Google Trends、平台类目页（Amazon/Shopee/Lazada/TikTok Shop/Mercado Libre/noon）、关键词工具 |
| **C 行为/口碑** | 需求质感、真实语言、差评、替代方案 | Reddit、XHS、TikTok、YouTube、本地论坛 → agent-reach + ScrapeCreators |

**采集规则**
- 每种数据用 **英文 + 本地语言** 各搜一轮（阿拉伯语/土耳其语/葡萄牙语/西语/泰语/印尼语/越南语/印地语…）。
- 单个数据点最多换 3 种问法；找不到就标 `[数据缺口]`，**不用记忆补**。
- 社媒/内容数据只用于**需求信号与语言**，不得用于市场规模。
- 原始摘录落盘：`<workspace>/market-analysis/<market>-<category>/<YYYY-MM-DD>/raw-notes.md`；报告里每个数字可回溯到此目录。

**可用命令（示例，完整参数见 agent-reach / scrapecreators-api 两个 skill 的文档）**

```bash
# 网页搜索（中/英/本地语言各跑一轮）
mcporter call 'exa.web_search_exa(query: "Indonesia baby diaper market size 2025", numResults: 5)'
mcporter call 'exa.web_search_exa(query: "市场规模 纸尿裤 印尼 2025", numResults: 5)'

# 任意网页正文
curl -s "https://r.jina.ai/https://example.com/report"

# 社媒口碑
xhs search "纸尿裤 红屁屁"
rdt search "diaper rash" --limit 10
twitter search "diaper" --limit 10

# ScrapeCreators（需 SCRAPECREATORS_API_KEY）
curl -s "https://api.scrapecreators.com/v1/tiktok/profile?handle=example" \
  -H "x-api-key: $SCRAPECREATORS_API_KEY"
```

### Phase 2 — 五个 Gate（按序，逐项给 判定 + 证据 + 置信度）

每个 Gate 的判定只能是 `PASS` / `CONDITIONAL` / `FAIL`；写清"为什么"和"如果 FAIL 怎么翻盘"。细则、公式、阈值见 `references/methodology.md`。

#### G1 市场够大且在增长吗？

| 必答 | 怎么算 |
|---|---|
| TAM / SAM / SOM | top-down（行业总量 × 细分占比 × 地理占比）与 bottom-up（目标买家数 × 年均支出 × 可达比例）**双路交叉**；两法差 > 3× → 先找坏假设 |
| 增速 | 近 3–5 年 CAGR；名义→实际（剔通胀与汇率）；与 GDP 增速/品类基准对比 |
| 需求端体量 | 目标人群数、企业/门店数、订单量、渗透率 |
| 供给端体量 | 行业营收、产量、产能、产能利用率 |

判定参考：SAM 能覆盖我方 3 年目标且增速跑赢大盘 → PASS；规模够但增速平 / 增长快但 SAM 小 → CONDITIONAL（缩窄切入）；SAM 装不下目标或连续负增长 → FAIL。
翻盘：换细分人群/换价格带/换渠道/降目标。

#### G2 客户真的愿意为这个痛点付钱吗？获客成本算得过来吗？

| 必答 | 看什么 |
|---|---|
| 支付意愿 | 竞品价格带、可接受溢价、替代方案成本（含"什么都不做"） |
| 决策链 | 谁拍板、谁使用、谁付钱；B2B 采购流程/审批周期 |
| 购买行为 | 频次、复购周期、渠道偏好、价格敏感度 |
| 单位经济 | 客单价、贡献毛利率（扣渠道佣金/履约/退货/支付费）、CAC、LTV、LTV/CAC、回本周期（月） |

判定参考（经验线，非铁律，按行业校准）：有明确付费者 + 价格带可接受 + LTV/CAC 过线（B2C 订阅约 ≥3；中小 B 约 ≥2.5–3）且回收期可接受 → PASS；付费者存在但 CAC 未知 → CONDITIONAL；免费替代品足够好/价格敏感到覆盖不了成本 → FAIL。
翻盘：换人群、换场景、换商业模式、先用最小实验测"愿付溢价"。

#### G3 竞争格局里有没有我能站的位置？

| 必答 | 看什么 |
|---|---|
| 集中度 | CR3/CR5、HHI（用份额估算，标注估算） |
| 对手画像 | 定位、价格带、产品差异、渠道、融资/营收、扩张动作 |
| 新进入者 | 近 24 个月新品牌数 + 失败案例（**失败者为什么死**） |
| 壁垒 | 技术/配方、牌照、网络效应、品牌、供应链、渠道关系、规模效应 |
| 空隙 | 价格带空隙、人群空隙、场景空隙、渠道空隙、未被满足的差评需求 |

判定：CR5 低（如 < 50%）或高集中但存在清晰未覆盖细分 → PASS；高集中但有缝隙待验证 → CONDITIONAL；CR3 > 70–80% 且无缝隙、我方无成本/渠道优势 → FAIL。
翻盘：换细分/换渠道/换价格带/做供应链侧。

#### G4 政策/合规有没有一票否决项？（VETO GATE）

| 检查项 | 例子（以官方最新为准） |
|---|---|
| 准入与牌照 | 进口许可、经营许可、品类注册/备案 |
| 外资与本地化 | 外资持股上限、本地代理要求、本地成分 |
| 认证与标准 | CE / FDA / HALAL / SASO / SFDA / BPOM / KKM / Thai FDA / TISI / SNI / ANVISA / COFEPRIS / INVIMA / BIS / CDSCO / FSSAI / NAFDAC / KEBS / GMP |
| 标签与广告 | 强制标识、语言、健康/功效宣称限制、广告法 |
| 关税与贸易 | 关税、增值税、反倾销、配额、制裁/出口管制 |
| 其他 | 数据合规、EPR/包装回收、外汇管制、价格管制 |

判定：无禁止项 → PASS；有可解项（需时间/钱/本地伙伴）→ CONDITIONAL；法律上禁入 / 牌照不可得 / 本地成分结构性排除 → **FAIL**。
翻盘：本地合作/合规结构（需律师确认合法性）、换市场、改产品形态/成分。

#### G5 投入和回报周期能接受吗？

| 必答 | 怎么算 |
|---|---|
| 启动成本 | 注册、合规、认证、本地团队、渠道建设、营销预算、最小库存 |
| 盈亏平衡与回本 | 固定成本 ÷ 单位贡献毛利 = 盈亏平衡销量；回本月数 |
| 单位经济 | 毛利率、LTV/CAC、回收期 |
| 三情景 | bear / base / bull，写清触发变量 |
| 退出成本 | 沉没投入、库存、合约、退出障碍 |

判定：回本 ≤ 决策者可接受窗口且最坏情景可承受 → PASS；需分阶段投入/需更低成本结构 → CONDITIONAL；回本超窗或 worst case 不可承受 → FAIL。
翻盘：轻资产（OEM/分销/代理）、缩小首期规模、找本地伙伴、分阶段里程碑。

### Phase 3 — 裁决逻辑（确定性）

```
任一 Gate = FAIL            → NO-GO（或 "NO-GO until <条件>"），不得写成 PASS
G4 = FAIL                   → 直接 NO-GO（先于经济性）
无 FAIL 且 ≥2 个 CONDITIONAL → CONDITIONAL GO + 90 天验证冲刺
全部 PASS                   → GO
关键数据缺失（无法判定 ≥1 Gate）→ INSUFFICIENT DATA（列出要补的 3 个数据 + 哪里拿）
```

可用 `python scripts/gate_verdict.py input.json` 跑计分板与裁决；不跑脚本时按同一套规则手工判。

### Phase 4 — 输出报告（骨架见 `references/report-template.md`）

```
0. 裁决框：VERDICT + 一句话原因 + 致命假设 + 置信度 + 决策前还需多久
1. 市场定义与口径（含 out of scope）
2. Gate 计分板（表：Gate | 判定 | 核心证据 | 置信度 | 关键缺口）
3. G1–G5 详述（每节：结论 → 证据 → 数字 → 含义；不超过 5 行/节）
4. 致命假设与验证计划（验什么 / 怎么验 / 成本 / 时间 / kill criteria）
5. 若不停：翻盘路径（针对 FAIL / CONDITIONAL 的 Gate）
6. 90 天行动清单（3–5 条，可执行、有负责人/预算量级）
7. 来源清单（机构 + URL + 日期）
附录：关键计算过程（bottom-up 算式、CAC/LTV 算式、份额估算）
```

### 输出标准（交付前逐条勾）

- [ ] 首屏有 VERDICT，且不是"五个维度都挺好"
- [ ] 每个数字带 `[确认]/[推断]/[不确定]/[数据缺口]` + 来源
- [ ] 数字带年份、币种、单位、口径
- [ ] TAM 未被当作需求证据
- [ ] 用了至少两种 sizing 方法并做了 3× 交叉检验（或说明为何只做一种）
- [ ] 写了致命假设 + kill criteria
- [ ] 每个 FAIL/CONDITIONAL 都有翻盘路径
- [ ] 没有"前景广阔/潜力巨大/值得关注"这类空话
- [ ] 社媒声量与销售数据严格区分
- [ ] 来源清单有 URL 和日期，快照式数据标注 as-of

## 语言与交付

- 分析过程与默认报告：**中文为主**，关键术语保留英文（TAM、SAM、CAGR、CAC、LTV）。
- 交付给客户/外方的版本：**EN-first，中文对照**（先英文后中文；英文按母语者口吻重写，不用 Chinglish，不用 kindly/please note）。
- 报告文件：Markdown；需要时另存一份到 `<workspace>/market-analysis/<market>-<category>-<YYYY-MM-DD>.md`。

## 相关 skill

- 数据层：`agent-reach`（Exa 搜索 / Jina 阅读 / 小红书 / Reddit / X / YouTube）、`scrapecreators-api`（社媒与广告库 API）
- 方法参考：`marketing-plan`（其 `references/market-sizing.md` 的 TAM/SAM/SOM 与三角校验方法）、`pricing`（价格带与支付意愿）
- 下游：`competitor-analysis`（竞争深挖）、`brand-analysis`（品牌与品类诊断）

## Resources

- `references/methodology.md` — 五个 Gate 的细则、公式、阈值、判定标准
- `references/data-sources.md` — 来源目录（按区域/品类）、合规一票否决清单、平台矩阵、检索式
- `references/report-template.md` — 报告骨架
- `scripts/gate_verdict.py` — 计分板与裁决脚本（读入 JSON，输出 markdown 计分板 + verdict）
