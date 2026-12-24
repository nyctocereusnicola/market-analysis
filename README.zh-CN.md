# market-analysis

面向 AI Agent 的市场进入分析。输入一个市场和一个品类，按顺序过五道 Gate，给出一个裁决：`GO`、`CONDITIONAL GO`、`NO-GO` 或 `INSUFFICIENT DATA`。

[English](README.md) | 简体中文

同组另外两个 skill：[brand-analysis](https://github.com/nyctocereusnicola/brand-analysis) · [competitor-analysis](https://github.com/nyctocereusnicola/competitor-analysis)

适用于 WorkBuddy、Claude Code、Codex，以及任何遵循 [Agent Skills](https://agentskills.io) 规范的 agent。

## 怎么跑

五道 Gate，按固定顺序。每一道的结论只有三种：PASS、CONDITIONAL、FAIL。

| Gate | 问题 | 看什么 |
|---|---|---|
| **G1** 市场规模与增速 | 够不够大？还在不在涨？ | TAM/SAM/SOM、3–5 年 CAGR、需求端与供给端体量、渗透率 |
| **G2** 支付意愿与 CAC | 客户愿不愿意付钱？获客能不能回本？ | 价格带、决策链、购买行为、贡献毛利、CAC、LTV、回收期 |
| **G3** 竞争位置 | 有没有我们的位置？ | CR3/CR5、对手画像、失败案例、壁垒、空隙 |
| **G4** 政策与合规 | 有没有明令禁止的项？ | 牌照、外资限制、认证、标签、关税、制裁 |
| **G5** 成本与回本 | 进得去吗？钱什么时候回来？ | 启动成本、盈亏平衡、三情景、退出成本 |

裁决由 Gate 直接推出，不靠综合印象：

- 任一 FAIL：NO-GO
- G4 FAIL：NO-GO，先于经济性讨论
- 无 FAIL，且有两个及以上 CONDITIONAL：CONDITIONAL GO，配 90 天验证冲刺
- 全部 PASS：GO
- 有 Gate 无法判定：INSUFFICIENT DATA

## 报告里有什么

- 每个数字标注 `[确认]`、`[推断]`、`[不确定]` 或 `[数据缺口]`，附来源与日期。找不到就记缺口，不补数。
- 市场规模用 top-down 与 bottom-up 两种方法各算一遍；两者相差超过 3 倍，先找算错的假设，再把数字写进报告。
- 每个判定都带证据和置信度。
- 每个 FAIL 必须附翻盘路径：要改变什么、验证要花多少、成功率多高。
- 整份报告只留一个致命假设：它错了结论就翻，写明怎么验、什么结果算停。

## 什么时候用

- 「沙特婴儿纸尿裤市场值不值得进」
- 「算一下印尼护肤品的 TAM/SAM/SOM」
- 「[国家] × [品类] 的市场进入评估」
- English: "is [market] [category] worth entering", "market sizing", "market entry assessment"

## 目录

```
market-analysis/
├── SKILL.md                  主流程：锁范围 → 采集 → 五道 Gate → 裁决 → 报告
├── references/
│   ├── methodology.md        Gate 细则、公式（TAM/SAM/SOM、CAC/LTV、CR3/HHI）、阈值、常见错误
│   ├── data-sources.md       按区域的来源目录、合规核查清单、平台矩阵、检索式
│   └── report-template.md    报告骨架
└── scripts/
    └── gate_verdict.py       读入 JSON，输出计分板与裁决
```

## 安装

把 `market-analysis/` 文件夹拷进你的 agent 的 skills 目录：

| Agent | 全局（用户级） | 单项目 |
|---|---|---|
| **WorkBuddy** | `~/.workbuddy/skills/` | `.workbuddy/skills/` |
| **Claude Code** | `~/.claude/skills/` | `.claude/skills/` |
| **Codex / 其他 Agent Skills agent** | 见对应 agent 文档 | 同上 |

重载 skill，然后用自然语言说需求，或直接 `/market-analysis`。

### 可选数据层

本仓库只有 Markdown 和一个 Python 脚本，不含 API key，也不需要：用内置网页搜索就能跑。涉及社媒实时数据时，会引用两个另行安装的配套 skill：

- `agent-reach`：网页搜索、网页阅读、小红书、Reddit、X、YouTube
- `scrapecreators-api`：社媒平台 API（`SCRAPECREATORS_API_KEY` 由使用者自己设置）

配套 skill 没装时，标 `[数据缺口]`，不猜。

## 裁决脚本

`gate_verdict.py` 把五道 Gate 的判定转成计分板和裁决，规则与 skill 一致。

```bash
python scripts/gate_verdict.py --demo
python scripts/gate_verdict.py input.json --out verdict.md
```

```json
{
  "market": "Saudi Arabia",
  "category": "baby diapers",
  "as_of": "2026-12-24",
  "gates": {
    "G1": {"verdict": "PASS", "confidence": "medium", "evidence": "SAM $120-180M, CAGR ~7%"},
    "G2": {"verdict": "CONDITIONAL", "confidence": "low", "evidence": "CAC not verified"},
    "G3": {"verdict": "PASS", "confidence": "medium", "evidence": "CR5 ~45%"},
    "G4": {"verdict": "PASS", "confidence": "high", "evidence": "SASO/SFDA route available"},
    "G5": {"verdict": "PASS", "confidence": "medium", "evidence": "payback ~14 months"}
  },
  "killer_assumption": "If CAC exceeds SAR 60, unit economics do not hold"
}
```

接受的值：`PASS`、`CONDITIONAL`、`FAIL`、`UNKNOWN`，以及若干常见同义词。

## 输出语言

skill 指令用中文写，技术术语保留英文，与作者日常工作方式一致。报告可以中文交付，也可以英文为主、中文对照交付客户。

## 致谢

方法改编自三个 MIT 开源 skill 库：[coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)、[ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills)、[Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)。详见 [CREDITS.md](CREDITS.md)。

## 许可

[MIT](LICENSE) © 2026 nyctocereusnicola
