# market-analysis

Market entry analysis for AI agents. Give it one market and one category; it checks five gates and returns a verdict: `GO`, `CONDITIONAL GO`, `NO-GO`, or `INSUFFICIENT DATA`.

English | [简体中文](README.zh-CN.md)

Other skills in this set: [brand-analysis](https://github.com/nyctocereusnicola/brand-analysis) · [competitor-analysis](https://github.com/nyctocereusnicola/competitor-analysis)

Works with WorkBuddy, Claude Code, Codex and any agent that follows the [Agent Skills](https://agentskills.io) spec.

## How it works

Five gates, in order. Each one ends in PASS, CONDITIONAL or FAIL.

| Gate | Question | Checks |
|---|---|---|
| **G1** Market size and growth | Is the market big enough, and still growing? | TAM/SAM/SOM, 3–5 year CAGR, demand and supply volume, penetration |
| **G2** Willingness to pay and CAC | Will buyers pay, and does acquisition pay for itself? | price bands, decision chain, purchase behaviour, contribution margin, CAC, LTV, payback |
| **G3** Competitive position | Is there room for us? | CR3/CR5, rival profiles, failed entrants, barriers, white space |
| **G4** Policy and compliance | Is anything barred outright? | licences, foreign ownership, certifications, labelling, tariffs, sanctions |
| **G5** Cost and payback | Can we get in, and when does the money come back? | start-up cost, break-even, three scenarios, exit cost |

The verdict follows from the gates:

- any FAIL: NO-GO
- G4 FAIL: NO-GO, decided before economics are discussed
- no FAIL, two or more CONDITIONAL: CONDITIONAL GO, with a 90-day validation sprint
- all PASS: GO
- a gate that cannot be judged: INSUFFICIENT DATA

## What goes into the report

- Every figure is tagged `[Confirmed]`, `[Inferred]`, `[Uncertain]` or `[Gap]`, with source and date. Missing data is recorded as a gap, not filled in.
- Market size is estimated two ways, top-down and bottom-up. If the two differ by more than 3×, the skill looks for the assumption that is off before it puts a number in the report.
- Each judgement carries its evidence and a confidence level.
- Every FAIL has to carry a way back in: what would have to change, what it costs to test, and how likely it is to work.
- The report names one killer assumption: the claim that, if wrong, overturns the verdict, plus how to test it and the result that would mean stop.

## When to use it

- "Is the Saudi baby-diaper market worth entering?"
- "Size TAM/SAM/SOM for skincare in Indonesia"
- "Market entry assessment for [country] [category]"
- 中文：「这个市场能不能进」「市场规模」「这个国家某品类值不值得做」

## Contents

```
market-analysis/
├── SKILL.md                  workflow: scope → data collection → five gates → verdict → report
├── references/
│   ├── methodology.md        gate rubrics, formulas (TAM/SAM/SOM, CAC/LTV, CR3/HHI), thresholds, common mistakes
│   ├── data-sources.md       source directory by region, compliance checklist, platform matrix, search patterns
│   └── report-template.md    report skeleton
└── scripts/
    └── gate_verdict.py       scoreboard and verdict from a JSON file
```

## Install

Copy the `market-analysis/` folder into your agent's skills directory:

| Agent | User-wide | Per project |
|---|---|---|
| **WorkBuddy** | `~/.workbuddy/skills/` | `.workbuddy/skills/` |
| **Claude Code** | `~/.claude/skills/` | `.claude/skills/` |
| **Codex / other Agent Skills agents** | see your agent's docs | same pattern |

Reload the skills, then ask in plain language or call `/market-analysis`.

### Optional data layer

This repo is Markdown and one Python script. It holds no API keys and needs none: built-in web search is enough to run. For live social data it refers to two companion skills, installed separately:

- `agent-reach`: web search, page reading, Xiaohongshu, Reddit, X, YouTube
- `scrapecreators-api`: social platform APIs (you supply `SCRAPECREATORS_API_KEY`)

If a companion is not installed, the skill records a data gap instead of guessing.

## The verdict script

`gate_verdict.py` turns five gate judgements into a scoreboard and a verdict with the same rules as the skill.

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

Values accepted: `PASS`, `CONDITIONAL`, `FAIL`, `UNKNOWN`, plus a few common synonyms.

## Output language

Skill instructions are written in Chinese with English technical terms, matching how the author works day to day. Reports can be delivered in Chinese, or in English with Chinese alongside for client use.

## Credits

Methods adapted from three MIT-licensed skill libraries: [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills), [ScrapeCreators/social-media-research-skills](https://github.com/ScrapeCreators/social-media-research-skills), [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach). Details in [CREDITS.md](CREDITS.md).

## License

[MIT](LICENSE) © 2026 nyctocereusnicola
