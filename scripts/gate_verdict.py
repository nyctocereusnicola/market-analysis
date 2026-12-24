#!/usr/bin/env python3
"""gate_verdict.py — deterministic scoreboard + verdict for the market-analysis skill.

Usage:
    python gate_verdict.py input.json
    python gate_verdict.py input.json --out verdict.md
    python gate_verdict.py --demo

Input JSON (all keys except gates are optional):
{
  "market": "Saudi Arabia",
  "category": "baby diapers",
  "as_of": "2026-12-24",
  "gates": {
    "G1": {"verdict": "PASS", "confidence": "中", "evidence": "SAM $120-180M, CAGR 7%"},
    "G2": {"verdict": "CONDITIONAL", "confidence": "低", "evidence": "CAC 未验证"},
    "G3": {"verdict": "PASS", "confidence": "中", "evidence": "CR5 45%"},
    "G4": {"verdict": "PASS", "confidence": "高", "evidence": "SASO/SFDA 可走"},
    "G5": {"verdict": "PASS", "confidence": "中", "evidence": "回本 14 个月"}
  },
  "killer_assumption": "如果 CAC 高于 SAR 60，单位经济不成立"
}

Rules (mirrors SKILL.md Phase 3):
  - Unknown / missing gate            -> INSUFFICIENT DATA
  - G4 FAIL                           -> NO-GO (policy veto, checked first)
  - any other FAIL                    -> NO-GO
  - no FAIL and >= 2 CONDITIONAL      -> CONDITIONAL GO
  - all PASS                          -> GO
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PASS, COND, FAIL, UNK = "PASS", "CONDITIONAL", "FAIL", "UNKNOWN"
VALID = {PASS, COND, FAIL, UNK}
ORDER = ["G1", "G2", "G3", "G4", "G5"]
DEFAULT_NAMES = {
    "G1": "市场够大且在增长",
    "G2": "客户愿意付钱、CAC 算得过来",
    "G3": "竞争格局有可站位置",
    "G4": "政策合规无否决项",
    "G5": "投入与回报周期可接受",
}
ALIASES = {
    "PASS": PASS, "YES": PASS, "GO": PASS, "通过": PASS,
    "CONDITIONAL": COND, "COND": COND, "PARTIAL": COND, "条件": COND, "有条件": COND,
    "FAIL": FAIL, "NO": FAIL, "NO-GO": FAIL, "NOGO": FAIL, "不通过": FAIL, "失败": FAIL,
    "UNKNOWN": UNK, "UNK": UNK, "INSUFFICIENT": UNK, "数据不足": UNK, "": UNK,
}

ICON = {PASS: "✅ PASS", COND: "🟡 CONDITIONAL", FAIL: "❌ FAIL", UNK: "⚪ UNKNOWN"}


def _norm(v) -> str:
    if v is None:
        return UNK
    return ALIASES.get(str(v).strip().upper(), ALIASES.get(str(v).strip(), UNK))


def evaluate(gates: dict) -> tuple[str, str, dict]:
    """Return (verdict, one_line_reason, details)."""
    norm = {g: _norm((gates.get(g) or {}).get("verdict")) for g in ORDER}
    for g in gates:  # tolerate extra keys like G1_xxx
        if g not in norm and g[:2] in norm:
            norm[g[:2]] = _norm(gates[g].get("verdict"))

    missing = [g for g in ORDER if norm[g] == UNK]
    fails = [g for g in ORDER if norm[g] == FAIL]
    conds = [g for g in ORDER if norm[g] == COND]
    details = {"norm": norm, "missing": missing, "fails": fails, "conditionals": conds}

    if missing:
        return ("INSUFFICIENT DATA",
                f"无法判定：{', '.join(missing)} 数据不足，先补这三个数再谈进不进。",
                details)
    if norm["G4"] == FAIL:
        return ("NO-GO", "G4 政策合规一票否决 → 直接 NO-GO（先于经济性讨论）。", details)
    if fails:
        return ("NO-GO", f"{', '.join(fails)} 为 FAIL → 总体 NO-GO（除非给出翻盘条件）。", details)
    if len(conds) >= 2:
        return ("CONDITIONAL GO",
                f"无 FAIL，但 {', '.join(conds)} 为 CONDITIONAL → 条件准入 + 90 天验证冲刺。",
                details)
    if conds:
        return ("CONDITIONAL GO", f"仅 {conds[0]} 为 CONDITIONAL，其余 PASS → 条件准入（补齐该项即可）。", details)
    return ("GO", "五道 Gate 全部 PASS → 可进入。", details)


def render(data: dict) -> str:
    gates = data.get("gates", {}) or {}
    verdict, reason, d = evaluate(gates)
    md = []
    title = " ".join(x for x in [data.get("market"), data.get("category")] if x) or "Market"
    md.append(f"# Gate Scoreboard — {title}")
    md.append("")
    if data.get("as_of"):
        md.append(f"*as of {data['as_of']}*")
        md.append("")
    md.append(f"## VERDICT: **{verdict}**")
    md.append("")
    md.append(f"- 依据：{reason}")
    if data.get("killer_assumption"):
        md.append(f"- 致命假设：{data['killer_assumption']}")
    md.append("")
    md.append("| Gate | 维度 | 判定 | 置信度 | 核心证据 |")
    md.append("|---|---|---|---|---|")
    for g in ORDER:
        item = gates.get(g, {}) or {}
        name = item.get("name") or DEFAULT_NAMES[g]
        v = d["norm"][g]
        conf = item.get("confidence", "-")
        ev = str(item.get("evidence", "-")).replace("|", "/").replace("\n", " ")
        md.append(f"| {g} | {name} | {ICON[v]} | {conf} | {ev} |")
    md.append("")
    if d["fails"]:
        md.append("**FAIL 项与翻盘路径（必须逐条写）**")
        md.append("")
        for g in d["fails"]:
            md.append(f"- {g}：翻盘路径 = _____ ｜ 需要 = _____ ｜ 成功概率 = _____")
        md.append("")
    if d["conditionals"]:
        md.append("**CONDITIONAL 项（90 天内要验证的假设）**")
        md.append("")
        for g in d["conditionals"]:
            md.append(f"- {g}：验证方式 = _____ ｜ kill criteria = _____")
        md.append("")
    if d["missing"]:
        md.append("**数据缺口**：" + "、".join(d["missing"]) + " 尚未判定。")
        md.append("")
    return "\n".join(md)


DEMO = {
    "market": "Saudi Arabia",
    "category": "baby diapers",
    "as_of": "2026-12-24",
    "killer_assumption": "如果 CAC 高于 SAR 60，单位经济不成立（示例数据，仅演示格式）",
    "gates": {
        "G1": {"verdict": "PASS", "confidence": "中", "evidence": "SAM 约 $120–180M，CAGR ~7%（示例）"},
        "G2": {"verdict": "CONDITIONAL", "confidence": "低", "evidence": "付费者存在，CAC 未验证（示例）"},
        "G3": {"verdict": "PASS", "confidence": "中", "evidence": "CR5 约 45%，中端价格带存在空隙（示例）"},
        "G4": {"verdict": "PASS", "confidence": "高", "evidence": "SASO/SFDA 路径可走（示例）"},
        "G5": {"verdict": "PASS", "confidence": "中", "evidence": "回本约 14 个月（示例）"},
    },
}


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

    ap = argparse.ArgumentParser(description="Market-analysis gate scoreboard & verdict")
    ap.add_argument("input", nargs="?", help="path to input JSON")
    ap.add_argument("--out", help="write markdown to this file")
    ap.add_argument("--demo", action="store_true", help="run the built-in example")
    args = ap.parse_args()

    if args.demo:
        data = DEMO
    elif args.input:
        try:
            data = json.loads(Path(args.input).read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            print(f"ERROR: cannot read JSON: {exc}", file=sys.stderr)
            return 1
    else:
        ap.print_help()
        return 1

    md = render(data)
    if args.out:
        Path(args.out).write_text(md, encoding="utf-8")
        print(f"written: {args.out}")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
