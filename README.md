# market-analysis

**A single-market entry skill for AI agents — five gates, one verdict: `GO` / `CONDITIONAL GO` / `NO-GO` / `INSUFFICIENT DATA`.**

English | [简体中文](README.zh-CN.md)

Part of a three-skill family: **market-analysis** · [brand-analysis](https://github.com/nyctocereusnicola/brand-analysis) · [competitor-analysis](https://github.com/nyctocereusnicola/competitor-analysis)

Built for WorkBuddy / Claude Code / Codex and other agents that support the [Agent Skills](https://agentskills.io) spec.

---

## What it answers

Should a company enter **this market × this category** — and can it pay back?

It works through five gates in order and returns a verdict, a scoreboard, the one killer assumption to test, and a fallback for every gate that fails:

| Gate | Question | What it checks |
|---|---|---|
| **G1** Market size & growth | Is it big enough and still growing? | TAM/SAM/SOM (top-down × bottom-up), 3–5y CAGR, demand & supply volume, penetration |
| **G2** Willingness to pay & CAC | Will customers pay for the pain, and does acquisition math work? | price bands, decision chain, purchase behaviour, contribution margin, CAC, LTV, payback |
| **G3** Competitive position | Is there a spot I can stand in? | CR3/CR5, rival profiles, failure cases, barriers, white space |
| **G4** Policy & compliance | Is there a veto item? | licensing, foreign ownership, certifications, labelling, tariffs, sanctions |
| **G5** Entry cost & payback | Can I get in, and does it pay back in time? | start-up cost, break-even, bear/base/bull scenarios, exit cost |

**Verdict logic (deterministic):** any FAIL → NO-GO · G4 FAIL → immediate NO-GO (before economics) · no FAIL and ≥2 CONDITIONAL → CONDITIONAL GO + a 90-day validation sprint · all PASS → GO · a gate that cannot be judged → INSUFFICIENT DATA.

---

## What makes it different

- **Verdict first, no "all five dimensions look good".** A report that ends that way has not made a decision. Every gate gets PASS / CONDITIONAL / FAIL, and every FAIL comes with a way back in ("if you don't stop here, here is how to make it work").
- **Every number carries its receipt.** `[Confirmed]` / `[Inferred]` / `[Uncertain]` / `[Gap]`, plus source and date. No figure from model memory.
- **Ranges, not fake precision.** TAM/SAM/SOM are triangulated top-down vs bottom-up; a >3× divergence means a broken assumption to find, not two numbers to average.
- **Policy is a veto, not background.** For cross-border markets, compliance is checked before economics — whether it's an entry barrier or a deal-breaker.
- **A killer assumption is mandatory.** If only one thing can be tested before committing, say which one, how, how much, how long — and the kill criteria.

---

## When it triggers

- "Is the Saudi baby-diaper market worth entering?"
- "Size TAM/SAM/SOM for skincare in Indonesia"
- "Market entry assessment for [country] [category]"
- 中文：「这个市场能不能进」「市场规模 / 市场调研」「这个国家某品类值不值得做」「TAM/SAM/SOM」

---

## What's inside

```
market-analysis/
├── SKILL.md                  workflow: lock scope → three-ring data collection → 5 gates → verdict → report
├── references/
│   ├── methodology.md        gate rubrics, formulas (TAM/SAM/SOM, CAC/LTV, CR3/HHI), thresholds, anti-patterns
│   ├── data-sources.md       source directory by region, compliance checklist, platform matrix, query patterns
│   └── report-template.md    report skeleton (verdict box + scoreboard + five sections + sources)
└── scripts/
    └── gate_verdict.py       deterministic scoreboard & verdict from JSON
```

---

## Install

1. Copy the `market-analysis/` folder into your agent's skills directory:

| Agent | User-wide | Per project |
|---|---|---|
| **WorkBuddy** | `~/.workbuddy/skills/` | `.workbuddy/skills/` |
| **Claude Code** | `~/.claude/skills/` | `.claude/skills/` |
| **Codex / other Agent Skills agents** | see your agent's docs | same pattern |

2. Reload skills. Ask in plain language, or call `/market-analysis`.

### Optional data layer

This repo ships Markdown and one Python script — **no API keys, no credentials**. It runs on built-in web search out of the box. For live social data it references two optional companion skill sets (install separately):

- `agent-reach` — web search, page reading, Xiaohongshu / Reddit / X / YouTube retrieval
- `scrapecreators-api` — social platform APIs (set `SCRAPECREATORS_API_KEY` yourself)

Missing companions never block a run: the skill records a data gap instead of guessing.

---

## The verdict script

`gate_verdict.py` turns five gate judgments into a scoreboard and a consistent verdict.

```bash
python scripts/gate_verdict.py --demo
python scripts/gate_verdict.py input.json --out verdict.md
```

Minimal input:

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

Accepts `PASS` / `CONDITIONAL` / `FAIL` / `UNKNOWN` (and a few synonyms). Output: markdown scoreboard that lists FAIL items with a blank fallback row and CONDITIONAL items with validation slots.

---

## Output & language

Skill instructions are written in Chinese with English technical terms (TAM, SAM, CAGR, CAC, LTV…) — the author's daily working style. Reports can be delivered in Chinese, or **English-first with Chinese alongside** for client-facing use.

---

## Credits

Methods adapted from three MIT-licensed open-source skill libraries: [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills), [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach). See [CREDITS.md](CREDITS.md).

## License

[MIT](LICENSE) © 2026 nyctocereusnicola
