# market-analysis

**面向 AI Agent 的单一市场进入分析 skill —— 五道 Gate，一个裁决：`GO` / `CONDITIONAL GO` / `NO-GO` / `INSUFFICIENT DATA`。**

[English](README.md) | 简体中文

三个 skill 家族之一：**market-analysis** · [brand-analysis](https://github.com/nyctocereusnicola/brand-analysis) · [competitor-analysis](https://github.com/nyctocereusnicola/competitor-analysis)

适用于 WorkBuddy / Claude Code / Codex 以及其他支持 [Agent Skills](https://agentskills.io) 规范的 agent。

---

## 它回答什么

一家公司该不该进**这个市场 × 这个品类**？能不能回本？

它按顺序过五道 Gate，输出一个裁决、一张计分板、一个必须验证的致命假设，以及每一道 FAIL 的翻盘路径：

| Gate | 问题 | 看什么 |
|---|---|---|
| **G1** 市场规模与增速 | 够大吗？还在涨吗？ | TAM/SAM/SOM（top-down × bottom-up 双路交叉）、3–5 年 CAGR、需求端与供给端体量、渗透率 |
| **G2** 支付意愿与 CAC | 客户愿意为痛点付钱吗？获客算得过来吗？ | 价格带、决策链、购买行为、贡献毛利率、CAC、LTV、回收期 |
| **G3** 竞争位置 | 有没有我能站的位置？ | CR3/CR5、对手画像、失败案例、壁垒、空隙 |
| **G4** 政策与合规 | 有没有一票否决项？ | 准入牌照、外资限制、认证要求、标签、关税、制裁 |
| **G5** 进入成本与回报 | 进得去吗？回本周期能接受吗？ | 启动成本、盈亏平衡、bear/base/bull 三情景、退出成本 |

**裁决规则（确定性）**：任一 FAIL → NO-GO · G4 FAIL → 直接 NO-GO（先于经济性）· 无 FAIL 且 ≥2 个 CONDITIONAL → CONDITIONAL GO + 90 天验证冲刺 · 全部 PASS → GO · 无法判定任一 Gate → INSUFFICIENT DATA。

---

## 与普通"市场报告模板"的区别

- **裁决先行，不许"五个维度都挺好"。** 那样写等于没做判断。每道 Gate 给 PASS / CONDITIONAL / FAIL，每个 FAIL 必须附「不停的话怎么翻盘」。
- **每个数字都带收据。** `[确认]` / `[推断]` / `[不确定]` / `[数据缺口]` + 来源 + 日期；不用模型记忆填数。
- **给区间，不给假精确。** TAM/SAM/SOM 双路交叉，两法差 >3× 说明有坏假设要找，不是取平均。
- **政策合规是一票否决，不是背景信息。** 跨境市场先查门槛，再谈经济性。
- **必须有致命假设。** 如果只能验证一件事，是哪件、怎么验、多少钱、多久、什么结果算失败（kill criteria）。

---

## 什么时候触发

- 「沙特婴儿纸尿裤市场值不值得进」
- 「算一下印尼护肤品的 TAM/SAM/SOM」
- 「[国家] × [品类] 的市场进入评估」
- English: "is [market] [category] worth entering", "market sizing", "market entry assessment"

---

## 里面有什么

```
market-analysis/
├── SKILL.md                  主流程：锁口径 → 三环采集 → 五道 Gate → 裁决 → 报告
├── references/
│   ├── methodology.md        Gate 细则、公式（TAM/SAM/SOM、CAC/LTV、CR3/HHI）、阈值、反模式
│   ├── data-sources.md       按区域的来源目录、合规核查清单、平台矩阵、检索式
│   └── report-template.md    报告骨架（裁决框 + 计分板 + 五段详述 + 来源）
└── scripts/
    └── gate_verdict.py       确定性计分板 + 裁决（读 JSON）
```

---

## 安装

1. 把 `market-analysis/` 文件夹拷进你的 agent 的 skills 目录：

| Agent | 全局（用户级） | 单项目 |
|---|---|---|
| **WorkBuddy** | `~/.workbuddy/skills/` | `.workbuddy/skills/` |
| **Claude Code** | `~/.claude/skills/` | `.claude/skills/` |
| **Codex / 其他 Agent Skills agent** | 见对应 agent 文档 | 同上 |

2. 重载 skill。用自然语言说需求，或直接 `/market-analysis`。

### 可选数据层

本仓库只有 Markdown 和一个 Python 脚本 —— **不含任何 API key、不含凭证**。用内置网页搜索即可运行。要拿社媒实时数据时引用两个可选配套 skill（需另行安装）：

- `agent-reach` —— 网页搜索、网页阅读、小红书 / Reddit / X / YouTube 检索
- `scrapecreators-api` —— 社媒平台 API（需要你自己设置 `SCRAPECREATORS_API_KEY`）

没装也不影响运行：skill 会标 `[数据缺口]`，而不是猜。

---

## 裁决脚本

`gate_verdict.py` 把五道 Gate 的判定变成计分板和一致的裁决。

```bash
python scripts/gate_verdict.py --demo
python scripts/gate_verdict.py input.json --out verdict.md
```

最小输入：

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
  "killer_assumption": "If CAC exceeds SAR 60, unit economics breaks"
}
```

支持 `PASS` / `CONDITIONAL` / `FAIL` / `UNKNOWN`（及常见同义词）。输出 markdown 计分板：FAIL 项带空白翻盘位，CONDITIONAL 项带验证位。

---

## 输出语言

skill 指令用中文书写、保留英文术语（TAM、SAM、CAGR、CAC、LTV…）。报告可以纯中文交付，也可以 **英文在前、中文对照** 交付客户。

---

## 致谢

方法改编自三个 MIT 开源 skill 库：[coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)、[ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills)、[Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach)。详见 [CREDITS.md](CREDITS.md)。

## 许可

[MIT](LICENSE) © 2026 nyctocereusnicola
